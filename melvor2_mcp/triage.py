"""Autonomous Failure-Accumulation Watchdog & Agent Triage Launcher.

Monitors the Melvor Idle 2 PlanScheduler (`GET /plan/status` with offline
`melvor2_plan.json` fallback). When failed steps accumulate beyond configured
thresholds (consecutive or total, or when the bridge raises `triage_requested`
/ aborts a plan), pauses runaway execution, writes a structured failure report
(`melvor2_failure_report.json`), and wakes an Agent (`agy.exe` CLI, Antigravity
`ConversationService`, DeepSeek Harness `dsh headless`, or custom command) to
diagnose the root cause and submit a revised plan via `validate_plan` /
`set_action_plan`.
"""

from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import threading
import time
import urllib.request
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

WORKSPACE_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_BRIDGE_PORT = int(os.environ.get("MELVOR2_BRIDGE_PORT", "17817"))

_WATCHDOG_LOCK = threading.Lock()
_WATCHDOG_THREAD: threading.Thread | None = None
_WATCHDOG_STOP = threading.Event()


def _utc_now() -> datetime:
    return datetime.now(timezone.utc)


def _utc_iso(dt: datetime | None = None) -> str:
    return (dt or _utc_now()).isoformat()


def _parse_iso(val: str | None) -> datetime | None:
    if not val:
        return None
    try:
        dt = datetime.fromisoformat(val.replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except Exception:
        return None


def data_dir() -> Path:
    """Per-platform data folder (same convention as save_io.saves_root)."""
    if sys.platform == "darwin":
        return Path.home() / "Library" / "Application Support" / "Games By Malcs" / "Melvor Idle 2"
    appdata = os.environ.get("APPDATA", "")
    base = Path(appdata) if appdata else Path.home() / "AppData" / "Roaming"
    return base / "Games By Malcs" / "Melvor Idle 2"


def config_path() -> Path:
    return data_dir() / "melvor2_triage_config.json"


def state_path() -> Path:
    return data_dir() / "melvor2_triage_state.json"


def report_path() -> Path:
    return data_dir() / "melvor2_failure_report.json"


def prompt_path() -> Path:
    return data_dir() / "melvor2_triage_prompt.txt"


def lock_path() -> Path:
    return data_dir() / "melvor2_triage.lock"


def logs_dir() -> Path:
    return data_dir() / "logs"


def resolve_agy_executable(configured: str | None = None) -> str | None:
    """Find the Antigravity CLI (`agy.exe` / `agy`) executable."""
    if configured and Path(configured).is_file():
        return str(Path(configured))
    found = shutil.which("agy")
    if found:
        return found
    localapp = os.environ.get("LOCALAPPDATA", "")
    for cand in (
        Path(localapp) / "agy" / "shim" / "agy.exe" if localapp else None,
        Path(localapp) / "Programs" / "Antigravity" / "agy.exe" if localapp else None,
    ):
        if cand and cand.is_file():
            return str(cand)
    return None


def resolve_dsh_executable(configured: str | None = None) -> str | None:
    """Find the DeepSeek Harness CLI (`dsh`) used for headless triage agents.

    Lookup order: explicit config -> $MELVOR2_DSH_PATH -> `dsh` on PATH ->
    the standard macOS app bundle location.
    """
    if configured and Path(configured).is_file():
        return str(Path(configured))
    env_path = os.environ.get("MELVOR2_DSH_PATH", "")
    if env_path and Path(env_path).is_file():
        return env_path
    found = shutil.which("dsh")
    if found:
        return found
    for cand in (
        Path("/Applications/DeepSeek Harness.app/Contents/Resources/runtime/cli/bin/dsh"),
        Path.home() / "Applications/DeepSeek Harness.app/Contents/Resources/runtime/cli/bin/dsh",
    ):
        if cand.is_file():
            return str(cand)
    return None


def dsh_profile_dir(profile: str = "melvor-triage") -> Path:
    """Location of a DSH profile used for headless triage runs."""
    home = os.environ.get("DSH_HOME") or (Path.home() / ".dsh")
    return Path(home) / "profiles" / profile


def ensure_dsh_triage_profile(profile: str = "melvor-triage") -> dict[str, Any]:
    """Create an isolated DSH profile for headless triage agents.

    The profile is a copy of the shipped `web` template plus the Melvor MCP
    server entry, so a triage agent gets the same `melvor-idle-2` tools as the
    interactive session. The headless bundle itself is only installed when the
    caller explicitly opts in, because that writes into `~/.dsh`.
    """
    target = dsh_profile_dir(profile)
    if (target / "package.json").is_file():
        return {"ok": True, "created": False, "profile_dir": str(target)}
    source = dsh_profile_dir("web")
    if not (source / "package.json").is_file():
        return {"ok": False, "error": f"template profile not found: {source}"}
    target.parent.mkdir(parents=True, exist_ok=True)
    try:
        shutil.copytree(source, target)
    except Exception as exc:
        return {"ok": False, "error": f"copy failed: {exc}"}
    return {"ok": True, "created": True, "profile_dir": str(target)}


def dsh_headless_command(prompt: str, profile: str = "melvor-triage") -> list[str]:
    """Command that answers one task with a headless DSH agent and exits."""
    dsh = resolve_dsh_executable()
    if not dsh:
        raise FileNotFoundError("dsh CLI not found")
    return [dsh, "--profile", profile, "headless", prompt]


def launcher_available(cfg: dict[str, Any]) -> bool:
    """Whether any agent launcher backend is usable right now.

    The watchdog calls this before triggering, so a machine without any
    launcher (e.g. macOS without the Antigravity CLI and without DSH) does not
    spin in a failure loop.
    """
    mode = str(cfg.get("launcher_mode") or "auto").strip().lower()
    if mode == "command" and cfg.get("command_template"):
        return True
    if mode == "dsh_headless":
        return bool(resolve_dsh_executable(cfg.get("dsh_path")))
    if mode == "conversation_api":
        return bool(os.environ.get("ANTIGRAVITY_LS_ADDRESS"))
    if resolve_agy_executable(cfg.get("agy_path")):
        return True
    if resolve_dsh_executable(cfg.get("dsh_path")):
        return True
    return bool(os.environ.get("ANTIGRAVITY_LS_ADDRESS"))


def _launch_dsh_headless(
    prompt: str,
    cfg: dict[str, Any],
    ws: str,
    prompt_file: Path,
    log_file: Path,
    dry_run: bool,
) -> dict[str, Any]:
    """Wake a headless DeepSeek Harness agent to fix the failed plan."""
    dsh_exe = resolve_dsh_executable(cfg.get("dsh_path"))
    profile = str(cfg.get("dsh_profile") or "melvor-triage")
    if not dsh_exe:
        return {
            "ok": False,
            "error": "DeepSeek Harness CLI (dsh) not found",
            "prompt_file": str(prompt_file),
            "report_file": str(report_path()),
        }
    args = [dsh_exe, "--profile", profile, "headless", prompt]
    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "mode": "dsh_headless",
            "executable": dsh_exe,
            "profile": profile,
            "prompt_file": str(prompt_file),
            "log_file": str(log_file),
        }
    log_file.parent.mkdir(parents=True, exist_ok=True)
    out_fh = open(log_file, "w", encoding="utf-8", errors="replace")
    proc = subprocess.Popen(
        args,
        cwd=ws,
        stdout=out_fh,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        start_new_session=True,
    )
    out_fh.close()
    return {
        "ok": True,
        "mode": "dsh_headless",
        "pid": proc.pid,
        "executable": dsh_exe,
        "profile": profile,
        "prompt_file": str(prompt_file),
        "log_file": str(log_file),
    }


def _atomic_write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    tmp.replace(path)


def default_triage_config() -> dict[str, Any]:
    return {
        "enabled": True,
        "max_consecutive_failures": 5,
        "max_total_failures": 10,
        "trigger_on_plan_failed": True,
        "pause_plan_on_trigger": True,
        "poll_interval_seconds": 10,
        "cooldown_seconds": 300,
        "max_auto_revisions": 3,
        "launcher_mode": "auto",  # "auto" | "agy_cli" | "conversation_api" | "command" | "dsh_headless"
        "agy_path": resolve_agy_executable() or "",
        "dsh_path": resolve_dsh_executable() or "",
        "dsh_profile": "melvor-triage",
        "model": "",
        "command_template": "",
        "workspace_dir": str(WORKSPACE_ROOT),
        "python_exe": sys.executable,
        "bridge_auto_spawn": True,
    }


def load_triage_config(persist_defaults: bool = False) -> dict[str, Any]:
    cfg = default_triage_config()
    p = config_path()
    loaded: dict[str, Any] = {}
    if p.is_file():
        try:
            loaded = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            loaded = {}
    if isinstance(loaded, dict):
        cfg.update({k: v for k, v in loaded.items() if v is not None})
    # Keep environment pointers valid for bridge-side fallback
    if not cfg.get("agy_path") or not Path(str(cfg["agy_path"])).is_file():
        cfg["agy_path"] = resolve_agy_executable() or ""
    if not cfg.get("workspace_dir") or not Path(str(cfg["workspace_dir"])).is_dir():
        cfg["workspace_dir"] = str(WORKSPACE_ROOT)
    if not cfg.get("python_exe") or not Path(str(cfg["python_exe"])).is_file():
        cfg["python_exe"] = sys.executable

    if persist_defaults and (not p.is_file() or loaded != cfg):
        try:
            _atomic_write_json(p, cfg)
        except Exception:
            pass
    return cfg


def save_triage_config(updates: dict[str, Any]) -> dict[str, Any]:
    cfg = load_triage_config(persist_defaults=False)
    for k, v in updates.items():
        if v is not None:
            cfg[k] = v
    _atomic_write_json(config_path(), cfg)
    return cfg


def load_triage_state() -> dict[str, Any]:
    p = state_path()
    if p.is_file():
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            if isinstance(d, dict):
                return d
        except Exception:
            pass
    return {
        "watchdog_heartbeat_utc": None,
        "last_launch_utc": None,
        "last_triaged_plan_created_at": None,
        "last_triaged_history_len": 0,
        "revisions_for_plan": 0,
        "launches": [],
    }


def save_triage_state(state: dict[str, Any]) -> None:
    try:
        _atomic_write_json(state_path(), state)
    except Exception:
        pass


@contextmanager
def _acquire_triage_lock(timeout_sec: float = 1.0):
    p = lock_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    fh = open(p, "a+b")
    locked = False
    deadline = time.monotonic() + timeout_sec
    try:
        if os.name == "nt":
            import msvcrt

            while True:
                try:
                    fh.seek(0)
                    msvcrt.locking(fh.fileno(), msvcrt.LK_NBLCK, 1)
                    locked = True
                    break
                except OSError:
                    if time.monotonic() >= deadline:
                        raise TimeoutError("Could not acquire melvor2_triage.lock")
                    time.sleep(0.05)
        yield
    finally:
        if locked and os.name == "nt":
            import msvcrt

            try:
                fh.seek(0)
                msvcrt.locking(fh.fileno(), msvcrt.LK_UNLCK, 1)
            except OSError:
                pass
        fh.close()


def _http_get_json(url: str, timeout: float = 3.0) -> dict[str, Any] | None:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def _http_post_json(url: str, payload: dict[str, Any], headers: dict[str, str] | None = None, timeout: float = 5.0) -> dict[str, Any] | None:
    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json; charset=utf-8", **(headers or {})},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception:
        return None


def fetch_plan_status(bridge_port: int = DEFAULT_BRIDGE_PORT) -> tuple[dict[str, Any] | None, bool]:
    live = _http_get_json(f"http://127.0.0.1:{bridge_port}/plan/status", timeout=2.5)
    if isinstance(live, dict) and "status" in live:
        return live, True
    pf = data_dir() / "melvor2_plan.json"
    if pf.is_file():
        try:
            disk = json.loads(pf.read_text(encoding="utf-8"))
            if isinstance(disk, dict):
                return disk, False
        except Exception:
            pass
    return None, False


def _is_failure_entry(entry: dict[str, Any]) -> bool:
    return entry.get("outcome") in ("failed", "safety_blocked", "safety_stopped")


def evaluate_failure_trigger(
    plan_status: dict[str, Any] | None,
    cfg: dict[str, Any],
    state: dict[str, Any],
    force: bool = False,
) -> dict[str, Any]:
    if not plan_status or not isinstance(plan_status.get("plan"), dict):
        return {"trigger": False, "reason": "no_active_plan"}

    history = plan_status.get("history") or []
    plan_created = str(plan_status.get("created_at_utc") or "")
    same_plan = bool(plan_created and plan_created == state.get("last_triaged_plan_created_at"))
    watermark = int(state.get("last_triaged_history_len") or 0) if same_plan else 0
    revisions = int(state.get("revisions_for_plan") or 0) if same_plan else 0

    fresh_history = history[watermark:] if watermark <= len(history) else history
    total_since = sum(1 for h in fresh_history if _is_failure_entry(h))

    consec = 0
    for h in reversed(fresh_history):
        if _is_failure_entry(h):
            consec += 1
        elif h.get("outcome") == "done":
            break

    status = str(plan_status.get("status") or "")
    bridge_flagged = bool(plan_status.get("triage_requested"))
    max_consec = int(cfg.get("max_consecutive_failures") or 5)
    max_total = int(cfg.get("max_total_failures") or 10)
    trigger_on_failed = bool(cfg.get("trigger_on_plan_failed", True))

    trigger_reasons: list[str] = []
    if force:
        trigger_reasons.append("forced_by_user")
    if bridge_flagged and (len(history) > watermark or force):
        trigger_reasons.append("bridge_triage_requested")
    if max_consec > 0 and consec >= max_consec:
        trigger_reasons.append(f"consecutive_failures={consec}>={max_consec}")
    if max_total > 0 and total_since >= max_total:
        trigger_reasons.append(f"total_failures={total_since}>={max_total}")
    if trigger_on_failed and status == "failed" and len(history) > watermark:
        trigger_reasons.append("plan_aborted_failed")

    if not trigger_reasons:
        return {
            "trigger": False,
            "reason": "below_threshold",
            "consecutive_failures": consec,
            "total_failures_since_watermark": total_since,
        }

    if not force:
        max_revs = int(cfg.get("max_auto_revisions") or 3)
        if max_revs > 0 and revisions >= max_revs:
            return {
                "trigger": False,
                "reason": f"max_auto_revisions_reached ({revisions}/{max_revs})",
                "consecutive_failures": consec,
                "total_failures_since_watermark": total_since,
            }
        cooldown = int(cfg.get("cooldown_seconds") or 300)
        last_dt = _parse_iso(state.get("last_launch_utc"))
        if last_dt is not None:
            elapsed = (_utc_now() - last_dt).total_seconds()
            if elapsed < cooldown:
                return {
                    "trigger": False,
                    "reason": f"cooldown_active ({int(cooldown - elapsed)}s remaining)",
                    "consecutive_failures": consec,
                    "total_failures_since_watermark": total_since,
                }

    return {
        "trigger": True,
        "reasons": trigger_reasons,
        "consecutive_failures": consec,
        "total_failures_since_watermark": total_since,
        "history_len": len(history),
        "plan_created_at_utc": plan_created,
        "revisions_for_plan": revisions,
    }


def build_failure_report(
    plan_status: dict[str, Any],
    trigger_info: dict[str, Any] | None = None,
    bridge_online: bool = False,
    bridge_port: int = DEFAULT_BRIDGE_PORT,
) -> dict[str, Any]:
    plan = plan_status.get("plan") or {}
    steps = plan.get("steps") or []
    cur_idx = int(plan_status.get("current_index") or 0)
    history = plan_status.get("history") or []
    failed_steps = [h for h in history if _is_failure_entry(h)][-30:]
    remaining = [
        {
            "index": i,
            "op": s.get("op"),
            "label": s.get("label"),
            "params": s.get("params"),
            "until": s.get("until"),
        }
        for i, s in enumerate(steps[cur_idx : cur_idx + 20], start=cur_idx)
    ]

    state_snap = _http_get_json(f"http://127.0.0.1:{bridge_port}/state") if bridge_online else None
    health_snap = _http_get_json(f"http://127.0.0.1:{bridge_port}/health") if bridge_online else None
    log_tail: list[str] = []
    bp = logs_dir() / "melvor2_bridge.log"
    if bp.is_file():
        try:
            log_tail = bp.read_text(encoding="utf-8", errors="replace").splitlines()[-40:]
        except Exception:
            pass

    report = {
        "report_id": f"{plan_status.get('created_at_utc') or 'plan'}:{len(history)}",
        "generated_at_utc": _utc_iso(),
        "bridge_online": bridge_online,
        "bridge_port": bridge_port,
        "plan_name": plan.get("name"),
        "plan_created_at_utc": plan_status.get("created_at_utc"),
        "status": plan_status.get("status"),
        "status_reason": plan_status.get("status_reason"),
        "current_index": cur_idx,
        "total_steps": len(steps),
        "trigger_info": trigger_info or {},
        "failed_steps": failed_steps,
        "remaining_steps_preview": remaining,
        "live_currencies": (state_snap or {}).get("currencies"),
        "live_active_actions": (state_snap or {}).get("active_actions"),
        "bridge_health": (health_snap or {}).get("compatibility_status"),
        "bridge_log_tail": log_tail,
    }
    _atomic_write_json(report_path(), report)
    return report


def build_triage_prompt(report: dict[str, Any], cfg: dict[str, Any]) -> str:
    ws = cfg.get("workspace_dir") or str(WORKSPACE_ROOT)
    rpath = str(report_path())
    ts_slug = _utc_now().strftime("%Y%m%d_%H%M%S")
    out_md = str(logs_dir() / f"triage_{ts_slug}.md")
    failed_lines = "\n".join(
        f"- step[{f.get('step_index')}] {f.get('op')} | {f.get('label')} | {f.get('reason')}"
        for f in (report.get("failed_steps") or [])[-12:]
    )
    return (
        f"Melvor Idle 2 自主计划调度器检测到累计失败并已触发自动排查任务。\n\n"
        f"- 计划名称: {report.get('plan_name')}\n"
        f"- 当前进度: step {report.get('current_index')}/{report.get('total_steps')} (status={report.get('status')}, reason={report.get('status_reason')})\n"
        f"- 触发原因: {json.dumps(report.get('trigger_info') or {}, ensure_ascii=False)}\n"
        f"- 完整失败报告文件: {rpath}\n"
        f"- 项目工作目录: {ws}\n"
        f"- 桥接地址: http://127.0.0.1:{report.get('bridge_port', DEFAULT_BRIDGE_PORT)}\n\n"
        f"最近失败步骤摘录:\n{failed_lines or '(none)'}\n\n"
        f"请你严格执行以下排查与修订流程:\n"
        f"1. 读取 {rpath} 与桥接实时接口 (/plan/status, /state, /bank, /shop, /quests, /astrology, /passive, /health)；若桥接未启动则从最新存档读取状态。\n"
        f"2. 分析每个失败步骤的真实根因（例如技能等级不足、缺前置道具/前置商店购买、配方切停失败、材料在下游步骤中被提前消耗、或游戏热修兼容问题）。\n"
        f"3. 基于当前游戏进度保留剩余有价值的后续步骤，移除/修复/补齐前置依赖，构造修订后的完整后续 Plan JSON。\n"
        f"4. 使用 melvor2_mcp 的 validate_plan_dict / validate_plan 对修订计划做严格静态+实时上下文校验，确保 errors == []。\n"
        f"5. 通过 set_action_plan（或 POST /plan/set）提交修订计划使其立即恢复安全挂机（避免长时间空转）。\n"
        f"6. 将简要排查根因与修订前后步骤对比写入 {out_md}，并简短总结结果。\n"
    )


def _try_conversation_api(prompt: str, title: str, model: str) -> dict[str, Any] | None:
    ls_addr = os.environ.get("ANTIGRAVITY_LS_ADDRESS")
    csrf = os.environ.get("ANTIGRAVITY_CSRF_TOKEN")
    if not ls_addr or not csrf:
        return None
    payload: dict[str, Any] = {
        "title": title,
        "tags": ["melvor2-auto-triage"],
        "prompt": [{"text": prompt}],
    }
    proj = os.environ.get("ANTIGRAVITY_PROJECT_ID")
    if proj:
        payload["projectId"] = proj
    if model:
        payload["model"] = model
    resp = _http_post_json(
        f"http://{ls_addr}/product.v1.ConversationService/CreateConversation",
        payload,
        headers={
            "Connect-Protocol-Version": "1",
            "x-antigravity-csrf-token": csrf,
        },
        timeout=6.0,
    )
    if resp and "conversation" in resp:
        return {"ok": True, "mode": "conversation_api", "conversation": resp["conversation"]}
    return None


def launch_triage_agent(
    report: dict[str, Any],
    cfg: dict[str, Any],
    dry_run: bool = False,
) -> dict[str, Any]:
    prompt = build_triage_prompt(report, cfg)
    pp = prompt_path()
    pp.parent.mkdir(parents=True, exist_ok=True)
    pp.write_text(prompt, encoding="utf-8")

    mode = str(cfg.get("launcher_mode") or "auto").strip().lower()
    ws = str(cfg.get("workspace_dir") or WORKSPACE_ROOT)
    model = str(cfg.get("model") or "").strip()
    ts = _utc_now().strftime("%Y%m%d_%H%M%S")
    logs_dir().mkdir(parents=True, exist_ok=True)
    log_file = logs_dir() / f"triage_agent_{ts}.log"

    if mode == "dsh_headless":
        return _launch_dsh_headless(prompt, cfg, ws, pp, log_file, dry_run)

    if mode in ("conversation_api", "auto"):
        # If explicitly conversation_api, or if caller chose conversation_api
        if mode == "conversation_api":
            if dry_run:
                return {"ok": True, "dry_run": True, "mode": "conversation_api", "prompt_file": str(pp)}
            conv_res = _try_conversation_api(prompt, f"Melvor2 自动排查: {report.get('plan_name') or 'Plan'}", model)
            if conv_res:
                return conv_res

    if mode == "command" and cfg.get("command_template"):
        cmd = str(cfg["command_template"]).format(
            report_path=str(report_path()),
            prompt_file=str(pp),
            workspace_dir=ws,
            log_file=str(log_file),
        )
        if dry_run:
            return {"ok": True, "dry_run": True, "mode": "command", "command": cmd, "prompt_file": str(pp)}
        proc = subprocess.Popen(cmd, shell=True, cwd=ws)
        return {"ok": True, "mode": "command", "pid": proc.pid, "command": cmd, "log_file": str(log_file)}

    agy_exe = resolve_agy_executable(cfg.get("agy_path"))
    if not agy_exe:
        # Fall back to the DeepSeek Harness CLI before giving up. This is the
        # backend that makes the recovery tools usable on macOS, where the
        # Antigravity CLI does not exist.
        if mode == "auto" and resolve_dsh_executable(cfg.get("dsh_path")):
            return _launch_dsh_headless(prompt, cfg, ws, pp, log_file, dry_run)
        # Last-resort fallback to ConversationService if LS env exists
        if not dry_run:
            conv_res = _try_conversation_api(prompt, f"Melvor2 自动排查: {report.get('plan_name') or 'Plan'}", model)
            if conv_res:
                return conv_res
        return {
            "ok": False,
            "error": "No agent launcher available: agy.exe not found, dsh not found and ConversationService unreachable.",
            "prompt_file": str(pp),
            "report_file": str(report_path()),
        }

    args = [
        agy_exe,
        "-p",
        prompt,
        "--mode",
        "auto",
        "--dangerously-skip-permissions",
        "--add-dir",
        ws,
    ]
    if model:
        args.extend(["--model", model])

    if dry_run:
        return {
            "ok": True,
            "dry_run": True,
            "mode": "agy_cli",
            "executable": agy_exe,
            "args_preview": args[:6] + ["..."],
            "prompt_file": str(pp),
            "log_file": str(log_file),
        }

    creationflags = 0
    if os.name == "nt":
        creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0) | getattr(subprocess, "DETACHED_PROCESS", 0)

    out_fh = open(log_file, "w", encoding="utf-8", errors="replace")
    proc = subprocess.Popen(
        args,
        cwd=ws,
        stdout=out_fh,
        stderr=subprocess.STDOUT,
        stdin=subprocess.DEVNULL,
        creationflags=creationflags,
    )
    out_fh.close()
    return {
        "ok": True,
        "mode": "agy_cli",
        "pid": proc.pid,
        "executable": agy_exe,
        "prompt_file": str(pp),
        "log_file": str(log_file),
    }


def check_and_run_triage(
    force: bool = False,
    dry_run: bool = False,
    bridge_port: int = DEFAULT_BRIDGE_PORT,
    from_watchdog: bool = False,
) -> dict[str, Any]:
    """Check current plan failures and launch triage agent if threshold is reached."""
    cfg = load_triage_config(persist_defaults=True)
    if from_watchdog and not cfg.get("enabled", True):
        return {"ok": True, "triggered": False, "reason": "disabled"}
    if from_watchdog and not launcher_available(cfg):
        # Nothing on this machine can run a triage agent. Bail out instead of
        # retrying every poll interval and filling the log with failures.
        return {"ok": True, "triggered": False, "reason": "no_launcher_available"}

    plan_status, bridge_online = fetch_plan_status(bridge_port=bridge_port)

    try:
        with _acquire_triage_lock(timeout_sec=1.5):
            state = load_triage_state()
            if from_watchdog:
                state["watchdog_heartbeat_utc"] = _utc_iso()
                save_triage_state(state)

            trig = evaluate_failure_trigger(plan_status, cfg, state, force=force)
            if not trig.get("trigger"):
                return {"ok": True, "triggered": False, **trig}

            if bridge_online and cfg.get("pause_plan_on_trigger", True) and not dry_run:
                if (plan_status or {}).get("status") == "running":
                    _http_post_json(f"http://127.0.0.1:{bridge_port}/plan/control", {"action": "pause"})
                    plan_status["status"] = "paused"
                    plan_status["status_reason"] = f"triage_paused ({','.join(trig.get('reasons') or [])})"

            report = build_failure_report(
                plan_status or {},
                trigger_info=trig,
                bridge_online=bridge_online,
                bridge_port=bridge_port,
            )
            launch_res = launch_triage_agent(report, cfg, dry_run=dry_run)

            if not dry_run and launch_res.get("ok"):
                plan_created = trig.get("plan_created_at_utc") or ""
                same_plan = bool(plan_created and plan_created == state.get("last_triaged_plan_created_at"))
                state["last_launch_utc"] = _utc_iso()
                state["last_triaged_plan_created_at"] = plan_created
                state["last_triaged_history_len"] = trig.get("history_len", 0)
                state["revisions_for_plan"] = (int(state.get("revisions_for_plan") or 0) + 1) if same_plan else 1
                launches = list(state.get("launches") or [])
                launches.append({
                    "at_utc": state["last_launch_utc"],
                    "plan_name": report.get("plan_name"),
                    "reasons": trig.get("reasons"),
                    "launch": launch_res,
                })
                state["launches"] = launches[-20:]
                save_triage_state(state)

            return {
                "ok": bool(launch_res.get("ok")),
                "triggered": True,
                "report_path": str(report_path()),
                "trigger_info": trig,
                "launch": launch_res,
            }
    except TimeoutError as e:
        return {"ok": False, "triggered": False, "error": str(e)}


def get_recovery_status(bridge_port: int = DEFAULT_BRIDGE_PORT) -> dict[str, Any]:
    cfg = load_triage_config(persist_defaults=True)
    state = load_triage_state()
    plan_status, bridge_online = fetch_plan_status(bridge_port=bridge_port)
    trig = evaluate_failure_trigger(plan_status, cfg, state, force=False)
    rep = None
    if report_path().is_file():
        try:
            rep = json.loads(report_path().read_text(encoding="utf-8"))
        except Exception:
            pass
    hb = _parse_iso(state.get("watchdog_heartbeat_utc"))
    hb_age = round((_utc_now() - hb).total_seconds(), 1) if hb else None
    triage_logs = sorted((p.name for p in logs_dir().glob("triage_*")), reverse=True)[:10] if logs_dir().is_dir() else []
    return {
        "config": cfg,
        "state": state,
        "watchdog_running": bool(_WATCHDOG_THREAD and _WATCHDOG_THREAD.is_alive()),
        "watchdog_heartbeat_age_seconds": hb_age,
        "bridge_online": bridge_online,
        "current_evaluation": trig,
        "latest_failure_report_path": str(report_path()) if report_path().is_file() else None,
        "latest_failure_report_summary": {
            "report_id": rep.get("report_id"),
            "generated_at_utc": rep.get("generated_at_utc"),
            "plan_name": rep.get("plan_name"),
            "failed_count": len(rep.get("failed_steps") or []),
            "status_reason": rep.get("status_reason"),
        } if isinstance(rep, dict) else None,
        "recent_triage_logs": triage_logs,
    }


def _watchdog_loop(bridge_port: int) -> None:
    while not _WATCHDOG_STOP.is_set():
        poll = 10
        try:
            cfg = load_triage_config(persist_defaults=True)
            poll = max(3, int(cfg.get("poll_interval_seconds") or 10))
            check_and_run_triage(force=False, dry_run=False, bridge_port=bridge_port, from_watchdog=True)
        except Exception:
            pass
        _WATCHDOG_STOP.wait(poll)


def start_watchdog_in_background(bridge_port: int = DEFAULT_BRIDGE_PORT) -> bool:
    """Start the idempotent background failure-triage watchdog thread."""
    if os.environ.get("MELVOR2_DISABLE_WATCHDOG") == "1":
        return False
    global _WATCHDOG_THREAD
    with _WATCHDOG_LOCK:
        if _WATCHDOG_THREAD is not None and _WATCHDOG_THREAD.is_alive():
            return False
        _WATCHDOG_STOP.clear()
        load_triage_config(persist_defaults=True)
        _WATCHDOG_THREAD = threading.Thread(
            target=_watchdog_loop,
            args=(bridge_port,),
            name="Melvor2FailureTriageWatchdog",
            daemon=True,
        )
        _WATCHDOG_THREAD.start()
        return True


def main(argv: list[str] | None = None) -> int:
    import argparse

    ap = argparse.ArgumentParser(description="Melvor Idle 2 Failure Accumulation Watchdog & Agent Triage")
    ap.add_argument("--watch", action="store_true", help="Continuously poll plan status and launch triage on threshold")
    ap.add_argument("--once", action="store_true", help="Evaluate once and launch triage if triggered")
    ap.add_argument("--force", action="store_true", help="Force launch even if below threshold / in cooldown")
    ap.add_argument("--dry-run", action="store_true", help="Build report & prompt without spawning agent process")
    ap.add_argument("--status", action="store_true", help="Print triage config, state, and current evaluation")
    ap.add_argument("--port", type=int, default=DEFAULT_BRIDGE_PORT, help="Bridge HTTP port (default 17817)")
    args = ap.parse_args(argv)

    if args.status:
        print(json.dumps(get_recovery_status(bridge_port=args.port), ensure_ascii=False, indent=2))
        return 0
    if args.watch:
        print(f"Melvor2 failure triage watchdog watching port {args.port} ...", flush=True)
        start_watchdog_in_background(bridge_port=args.port)
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            _WATCHDOG_STOP.set()
            return 0
    res = check_and_run_triage(force=args.force, dry_run=args.dry_run, bridge_port=args.port)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    return 0 if res.get("ok", True) else 1


if __name__ == "__main__":
    raise SystemExit(main())

"""Prepare and launch a local Apple Silicon Godot project using the Steam installation."""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import http.client
import json
import os
import platform
import secrets
import shutil
import socket
import subprocess
import sys
import tempfile
import time
from pathlib import Path

from .save_io import saves_root

ROOT = Path(__file__).resolve().parents[1]
SUPPORT = Path.home() / "Library/Application Support/MelvorIdle2-MCP/mac"
RUNNER = SUPPORT / "macos-arm64"
ASSEMBLY = "GamesByMalcs.Melvor2"
DATA = "data_MelvorMac_macos_arm64"
PORT = 17817


def key_path() -> Path:
    if os.environ.get("MELVOR2_TEST_DIR"):
        return Path(os.environ["MELVOR2_TEST_DIR"]) / ".key-17819"
    return SUPPORT / ".key-17817"


def fingerprint(game: Path) -> str:
    digest = hashlib.sha256()
    for path in (game / "MacOS/Melvor2", game / f"Resources/data_{ASSEMBLY}_macos_arm64/{ASSEMBLY}.dll"):
        with path.open("rb") as stream:
            for block in iter(lambda: stream.read(1024 * 1024), b""):
                digest.update(block)
    return digest.hexdigest()


def prepare(game: Path, dest: Path) -> None:
    """Create a fresh layout, never writing through an existing link or into Steam."""
    assets = game / "Resources"
    managed = assets / f"data_{ASSEMBLY}_macos_arm64"
    data = dest / DATA
    data.mkdir(parents=True)
    exe = dest / "Melvor2"
    shutil.copy2(game / "MacOS/Melvor2", exe)
    subprocess.run(["/usr/bin/codesign", "--force", "--sign", "-", "--identifier", "local.melvor2.mcp", exe],
                   check=True)
    (dest / "Melvor2.pck").symlink_to(assets / "Melvor2.pck")
    for file in managed.iterdir():
        if not file.name.startswith("MelvorMac."):
            (data / file.name).symlink_to(file)
    shutil.copyfile(ROOT / "macos/bin/Release/net10.0/MelvorMac.dll", data / "MelvorMac.dll")
    shutil.copyfile(managed / f"{ASSEMBLY}.runtimeconfig.json", data / "MelvorMac.runtimeconfig.json")

    deps = json.loads((managed / f"{ASSEMBLY}.deps.json").read_text())
    target = deps["targets"][deps["runtimeTarget"]["name"]]
    version = next(k.split("/")[1] for k in target if k.startswith(ASSEMBLY + "/"))
    target["MelvorMac/1.0.0"] = {
        "dependencies": {ASSEMBLY: version}, "runtime": {"MelvorMac.dll": {}},
    }
    deps["libraries"]["MelvorMac/1.0.0"] = {"type": "project", "serviceable": False, "sha512": ""}
    (data / "MelvorMac.deps.json").write_text(json.dumps(deps))
    (dest / "override.cfg").write_text('config_version=5\n[dotnet]\nproject/assembly_name="MelvorMac"\n')
    (dest / "steam-build.txt").write_text(fingerprint(game))


def setup(app: Path) -> None:
    game = app.resolve() / "Contents"
    managed = game / f"Resources/data_{ASSEMBLY}_macos_arm64"
    if not (managed / "GodotSharp.dll").is_file() or not (game / "Resources/Melvor2.pck").is_file():
        sys.exit(f"Missing Apple Silicon Steam game files in {app}. Check MELVOR2_APP.")
    for script, *args in [
        ("knowledge/extract_offline.py", "--exe", game / "Resources/Melvor2.pck"),
        ("knowledge/generate.py",),
        ("bridge/gen_zh_map.py",),
    ]:
        subprocess.run([sys.executable, script, *args], cwd=ROOT, check=True)
    subprocess.run(["dotnet", "build", "macos/MelvorMac.csproj", "-c", "Release", f"-p:GamePath={managed}"],
                   cwd=ROOT, check=True)
    with tempfile.TemporaryDirectory(dir=SUPPORT) as tmp:
        staging = Path(tmp) / "new"
        previous = Path(tmp) / "old"
        prepare(game, staging)
        if RUNNER.exists():
            RUNNER.rename(previous)
        try:
            staging.rename(RUNNER)
        except OSError:
            if previous.exists():
                previous.rename(RUNNER)
            raise
    config = {"mcpServers": {"melvor-idle-2": {"command": str(ROOT / "macos/mcp.sh")}}}
    (ROOT / "mcp_config.local.json").write_text(json.dumps(config, indent=2) + "\n")
    print("Ready. Launch the game with macos/Launch.command. MCP config: mcp_config.local.json")


def start_bridge(runner: Path, port: int, key: Path, log: Path, env: dict, args: list[str]) -> subprocess.Popen:
    with socket.socket() as sock:
        if sock.connect_ex(("127.0.0.1", port)) == 0:
            sys.exit(f"Port {port} already in use.")
    token = secrets.token_hex(32)
    with tempfile.NamedTemporaryFile(mode="w", dir=key.parent, delete=False) as file:
        file.write(token)
    os.replace(file.name, key)
    env["MELVOR2_LOCAL_KEY"] = token
    with log.open("wb") as output:
        app = subprocess.Popen([runner / "Melvor2", *args], cwd=runner, env=env,
                               stdin=subprocess.DEVNULL, stdout=output, stderr=output, start_new_session=True)
    for _ in range(90):
        if app.poll() is not None:
            sys.exit(f"Game exited during startup. See {log}")
        time.sleep(0.2)
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=1)
        try:
            conn.request("GET", "/health")
            if json.load(conn.getresponse()).get("bridge_version"):
                return app
        except (OSError, http.client.HTTPException, ValueError):
            pass
        finally:
            conn.close()
    sys.exit(f"Bridge did not respond. See {log}")


def launch() -> None:
    if not (RUNNER / "steam-build.txt").is_file():
        sys.exit("Run macos/Setup.command first.")
    game = (RUNNER / "Melvor2.pck").resolve().parents[1]
    if not (RUNNER / "Melvor2.pck").is_file() or fingerprint(game) != (RUNNER / "steam-build.txt").read_text():
        sys.exit("Steam installation changed. Check compatibility and rerun macos/Setup.command.")
    if subprocess.run(["/usr/bin/pgrep", "-x", "steam_osx"], stdout=subprocess.DEVNULL).returncode:
        sys.exit("Please start Steam and sign in first.")
    for save in saves_root().glob("steam/*/saves/*.sav"):
        backup = SUPPORT / "backup" / save.relative_to(saves_root())
        if not backup.exists():
            backup.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(save, backup)
    env = dict(os.environ, SteamAppId="3218350", SteamGameId="3218350")
    env.pop("MELVOR2_SMOKE_TEST", None)
    start_bridge(RUNNER, PORT, key_path(), SUPPORT / "launch.log", env, [])
    print(f"Ready. Enter your save. Dashboard: http://127.0.0.1:{PORT}/")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--setup", action="store_true")
    args = parser.parse_args()
    if sys.platform != "darwin" or platform.machine() != "arm64":
        sys.exit("Requires native Apple Silicon Python.")
    if os.environ.get("MELVOR2_TEST_DIR"):
        sys.exit("Use the separate smoke test for an isolated launch.")
    SUPPORT.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (SUPPORT / ".launcher-17817").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if (not args.setup or RUNNER.exists()) and subprocess.run(
            ["/usr/bin/pgrep", "-x", "Melvor2"], stdout=subprocess.DEVNULL
        ).returncode == 0:
            sys.exit("Save and close Melvor Idle 2 first.")
        if args.setup:
            default = "~/Library/Application Support/Steam/steamapps/common/Melvor Idle 2/Melvor2.app"
            setup(Path(os.environ.get("MELVOR2_APP", default)).expanduser())
        else:
            launch()


if __name__ == "__main__":
    main()

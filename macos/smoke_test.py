"""Run from the repo root with .venv/bin/python -m macos.smoke_test after Setup."""
import asyncio
import http.client
import json
import os
import tempfile
from pathlib import Path

import brotli
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from melvor2_mcp.macos import ROOT, RUNNER, prepare, start_bridge
from melvor2_mcp.save_io import decompress


async def check_mcp(folder: Path) -> None:
    server = StdioServerParameters(command=str(ROOT / "macos/mcp.sh"),
                                   cwd=str(folder), env={"MELVOR2_TEST_DIR": str(folder)})
    async with stdio_client(server) as (reader, writer), ClientSession(reader, writer) as client:
        await client.initialize()

        async def call(name, **kwargs):
            result = await client.call_tool(name, kwargs)
            return json.loads(result.content[0].text)

        tools = {t.name for t in (await client.list_tools()).tools}
        assert {"get_game_state", "get_live_state", "execute_game_op", "set_action_plan"} <= tools
        assert "trigger_agent_triage" not in tools
        health = await call("get_bridge_health")
        if health["status"] != "waiting_for_save" or not Path(health["report_file"]).is_relative_to(folder):
            raise RuntimeError("Not connected to the isolated bridge")
        assert not (await call("list_saves"))
        plan = {"name": "smoke", "auto_start": False,
                "steps": [{"op": "wait", "until": {"duration_seconds": 2}}]}
        assert (await call("validate_plan", plan=plan))["valid"]
        assert (await call("set_action_plan", plan=plan))["status"] == "paused"
        for action, expected in [("resume", "running"), ("pause", "paused"), ("cancel", "cancelled")]:
            assert (await call("control_plan", action=action))["status"] == expected
        assert json.loads((folder / "melvor2_plan.json").read_text())["status"] == "cancelled"
        print(f"PASS: {len(tools)} MCP tools, isolated queue and controls")


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="melvor-mac-") as tmp:
        folder = Path(tmp).resolve()
        sample = folder / "sample.sav"
        raw = b"test data" * 50000
        encoder = brotli.Compressor()
        sample.write_bytes(encoder.process(raw) + encoder.flush())
        assert decompress(sample) == raw

        game = (RUNNER / "Melvor2.pck").resolve(strict=True).parents[1]
        runner = folder / "game"
        prepare(game, runner)
        (runner / "blank.gd").write_text("extends Node\n")
        (runner / "blank.tscn").write_text('[gd_scene format=3]\n[node name="Test" type="Node"]\n')
        with (runner / "override.cfg").open("a") as config:
            config.write(f"""[application]
config/name="MelvorMCPTest"
config/custom_user_dir_name="MelvorIdle2-MCP/Isolated"
config/project_settings_override=""
run/main_scene="{runner}/blank.tscn"
[autoload]
SmartFormatConfig="{runner}/blank.gd"
CloudConfigurationUpdater="{runner}/blank.gd"
LoggingLoader="{runner}/blank.gd"
""")
        env = dict(os.environ, MELVOR2_SMOKE_TEST="1", MELVOR2_TEST_DIR=str(folder))
        args = ["--headless", "--max-fps", "60", "--quit-after", "900", "--log-file", str(folder / "godot.log")]
        proc = start_bridge(runner, 17819, folder / ".key-17819", folder / "launch.log", env, args)
        try:
            for method, path, headers in [
                ("GET", "/state", {"Origin": "https://example.com"}),
                ("GET", "/plan/pause", {}),
                ("POST", "/op", {}),
            ]:
                conn = http.client.HTTPConnection("127.0.0.1", 17819, timeout=3)
                conn.request(method, path, headers=headers)
                assert conn.getresponse().status == 403
                conn.close()
            asyncio.run(check_mcp(folder))
        finally:
            proc.terminate()
            proc.wait(timeout=5)


if __name__ == "__main__":
    main()

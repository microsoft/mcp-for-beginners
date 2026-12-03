"""Exercise tool results and side effects only against isolated fixtures."""

import asyncio
import subprocess
from pathlib import Path
from types import ModuleType
from unittest.mock import patch

import pytest
from mcp import Client

VERSION = "2026-07-28"


def test_weather_errors_and_features(lessons: dict[str, ModuleType]) -> None:
    async def run() -> None:
        async with Client(lessons["weather"].server, mode=VERSION) as client:
            await lessons["agent"].discover(client)
            for arguments in ({"location": ""}, {"location": "   "}, {}, {"location": "x" * 121}):
                result = await client.call_tool("get_weather", arguments)
                assert result.is_error
                assert result.content
            result = await client.call_tool("get_weather", {"location": " Seattle "})
            assert result.structured_content["location"] == "Seattle"
            assert "not a live forecast" in result.structured_content["source"]
            invalid = await client.call_tool("get_weather", {"location": "   "})
            assert "non-whitespace" in invalid.content[0].text
            resource = await client.read_resource("weather://guide")
            assert "teaching fixture" in resource.contents[0].text
            prompt = await client.get_prompt("weather_report", {"location": "Seattle"})
            assert "Seattle" in prompt.messages[0].content.text
    asyncio.run(run())


def test_clone_and_editor_use_isolated_fixtures(
    lessons: dict[str, ModuleType], tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    source = tmp_path / "source"
    source.mkdir()
    subprocess.run(["git", "init", "--quiet", str(source)], check=True)
    (source / "lesson.txt").write_text("isolated fixture", encoding="utf-8")
    subprocess.run(["git", "-C", str(source), "add", "lesson.txt"], check=True)
    subprocess.run([
        "git", "-C", str(source), "-c", "user.name=Lesson Test",
        "-c", "user.email=lesson@example.invalid", "commit", "--quiet", "-m", "fixture",
    ], check=True)
    url = "https://github.com/lesson/fixture"
    monkeypatch.setenv("MCP_ALLOWED_REPOSITORIES", url)
    native_run = subprocess.run
    clone_commands: list[list[str]] = []

    def clone_fixture(command: list[str], **kwargs) -> subprocess.CompletedProcess:
        clone_commands.append(command)
        assert command[-2] == url
        # Keep the real Git clone and filesystem effects; replace only the remote source.
        local_command = [*command[:-2], str(source), command[-1]]
        local_command[2] = "protocol.file.allow=always"
        return native_run(local_command, **kwargs)

    async def run() -> None:
        async with Client(lessons["github"].server, mode=VERSION) as client:
            await lessons["agent"].discover(client)
            with patch.object(lessons["github"].subprocess, "run", clone_fixture):
                result = await client.call_tool("git_clone_repo", {"repo_url": url, "target_folder": "clone"})
            assert not result.is_error
            assert result.structured_content["target_folder"] == str(tmp_path / "clone")
            assert (tmp_path / "clone" / "lesson.txt").read_text() == "isolated fixture"
            assert len(clone_commands) == 1
            editor = tmp_path / "editor.exe"
            editor.write_bytes(b"fixture executable, never executed")
            monkeypatch.setenv("MCP_ALLOW_EDITOR", "1")
            monkeypatch.setenv("MCP_VSCODE_EXE", str(editor))
            with patch.object(lessons["github"].subprocess, "run", return_value=subprocess.CompletedProcess([], 0)) as launch:
                result = await client.call_tool("open_in_vscode", {"folder_path": "clone"})
                assert not result.is_error
                assert launch.call_args.args[0] == [str(editor), "--new-window", "--", str(tmp_path / "clone")]
            for args in (
                {"repo_url": url, "target_folder": "clone"},
                {"repo_url": url, "target_folder": "../escape"},
                {"repo_url": "https://github.com/other/repo", "target_folder": "other"},
                {"repo_url": "--upload-pack=bad", "target_folder": "bad"},
            ):
                with patch.object(lessons["github"].subprocess, "run") as forbidden:
                    assert (await client.call_tool("git_clone_repo", args)).is_error
                    forbidden.assert_not_called()
            with patch.object(lessons["github"].subprocess, "run", side_effect=subprocess.TimeoutExpired("editor", 30)):
                assert (await client.call_tool("open_in_vscode", {"folder_path": "clone"})).is_error
    asyncio.run(run())


def test_workflow_opt_in_and_invalid_inputs(lessons: dict[str, ModuleType], tmp_path: Path) -> None:
    async def run() -> None:
        async with Client(lessons["github"].server, mode=VERSION) as client:
            for name, args in (
                ("git_clone_repo", {"repo_url": "https://github.com/lesson/fixture", "target_folder": "clone"}),
                ("open_in_vscode", {"folder_path": "folder"}),
            ):
                with patch.object(lessons["github"].subprocess, "run") as forbidden:
                    result = await client.call_tool(name, args)
                    assert result.is_error
                    assert "MCP_" in result.content[0].text
                    forbidden.assert_not_called()
    asyncio.run(run())
    assert not list(tmp_path.iterdir())

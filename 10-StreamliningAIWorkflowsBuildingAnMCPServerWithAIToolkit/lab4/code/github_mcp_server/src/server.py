"""Explicitly authorized GitHub cloning and editor launch inside a dedicated workspace."""

import asyncio
import logging
import os
import re
import shutil
import subprocess
from pathlib import Path

from mcp import types
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel

server = MCPServer("github_mcp_server", version="1.0.0")
logger = logging.getLogger(__name__)


class CloneResult(BaseModel):
    """The successfully cloned folder."""

    target_folder: str
    repo_url: str


class EditorResult(BaseModel):
    """The editor process was launched, not proof the GUI rendered."""

    folder_path: str
    editor: str


def workspace_path(folder: str) -> Path:
    """Resolve a relative path under a separately configured, existing workspace."""
    configured = os.environ.get("MCP_WORKSPACE")
    if not configured:
        raise ToolError("Set MCP_WORKSPACE to a dedicated existing directory before using this tool.")
    try:
        root = Path(configured).resolve(strict=True)
    except FileNotFoundError as exc:
        raise ToolError("MCP_WORKSPACE doesn't exist. Create a dedicated workspace first.") from exc
    if not root.is_dir():
        raise ToolError("MCP_WORKSPACE must be a directory.")
    relative = Path(folder)
    if not folder.strip() or relative.is_absolute() or relative.drive or ":" in folder:
        raise ToolError("Use a nonempty relative folder path inside MCP_WORKSPACE.")
    target = (root / relative).resolve()
    if target == root or not target.is_relative_to(root):
        raise ToolError("The folder must be strictly inside MCP_WORKSPACE.")
    return target


@server.tool(annotations=types.ToolAnnotations(
    readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True
))
async def git_clone_repo(repo_url: str, target_folder: str) -> CloneResult:
    """Clone an explicitly allowlisted HTTPS GitHub repository into a new workspace folder."""
    if not re.fullmatch(r"https://github\.com/[A-Za-z0-9_-]+/[A-Za-z0-9_.-]+", repo_url):
        raise ToolError("Use an HTTPS github.com owner/repository URL without credentials or query parameters.")
    allowed = {url.strip() for url in os.environ.get("MCP_ALLOWED_REPOSITORIES", "").split(",")}
    if repo_url not in allowed:
        raise ToolError("Repository is not in MCP_ALLOWED_REPOSITORIES. Ask the operator to authorize it.")
    target = workspace_path(target_folder)
    if target.exists():
        raise ToolError("Target folder already exists; choose a new folder.")
    if not target.parent.is_dir():
        raise ToolError("The target's parent directory must already exist.")
    git = shutil.which("git")
    if not git:
        raise ToolError("Git is not installed or isn't on PATH.")
    try:
        await asyncio.to_thread(
            subprocess.run,
            [git, "-c", "protocol.file.allow=never", "-c", "core.hooksPath=",
             "clone", "--no-recurse-submodules", "--", repo_url, str(target)],
            check=True, capture_output=True, text=True, timeout=120,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
    except subprocess.TimeoutExpired as exc:
        raise ToolError("Clone timed out. Inspect the partial target before retrying.") from exc
    except subprocess.CalledProcessError as exc:
        logger.error("Git clone failed: %s", exc.stderr.strip())
        raise ToolError(f"Git clone failed (exit {exc.returncode}). Check the server stderr.") from exc
    return CloneResult(target_folder=str(target), repo_url=repo_url)


@server.tool(annotations=types.ToolAnnotations(
    readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=True
))
async def open_in_vscode(folder_path: str, use_insiders: bool = False) -> EditorResult:
    """Open an existing workspace folder only when desktop launch was explicitly enabled."""
    if os.environ.get("MCP_ALLOW_EDITOR") != "1":
        raise ToolError("Set MCP_ALLOW_EDITOR=1 only after approving desktop application launches.")
    folder = workspace_path(folder_path)
    if not folder.is_dir():
        raise ToolError("The requested folder doesn't exist or isn't a directory.")
    # Configure the native executable, not code.cmd: no shell or file association dispatch.
    configured = os.environ.get("MCP_VSCODE_INSIDERS_EXE" if use_insiders else "MCP_VSCODE_EXE")
    if not configured:
        raise ToolError("Set MCP_VSCODE_EXE (or MCP_VSCODE_INSIDERS_EXE) to a trusted native executable.")
    try:
        editor = Path(configured).resolve(strict=True)
    except FileNotFoundError as exc:
        raise ToolError("The configured editor executable doesn't exist.") from exc
    if not editor.is_file() or editor.suffix.lower() in {".cmd", ".bat", ".ps1", ".sh"}:
        raise ToolError("The configured editor must be a native executable, not a shell script.")
    try:
        await asyncio.to_thread(
            subprocess.run, [str(editor), "--new-window", "--", str(folder)],
            check=True, capture_output=True, text=True, timeout=30,
        )
    except subprocess.TimeoutExpired as exc:
        raise ToolError("Editor launch timed out; inspect desktop state before retrying.") from exc
    except subprocess.CalledProcessError as exc:
        logger.error("Editor launch failed: %s", exc.stderr.strip())
        raise ToolError(f"Editor launch failed (exit {exc.returncode}). Check the server stderr.") from exc
    return EditorResult(folder_path=str(folder), editor=str(editor))

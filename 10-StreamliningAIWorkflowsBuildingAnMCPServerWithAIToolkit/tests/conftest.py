"""Load each standalone lesson without conflating the two server.py modules."""

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

import pytest

MODULE = Path(__file__).resolve().parents[1]
SCRIPTS = {
    "browser": MODULE / "lab2" / "code" / "browser_server.py",
    "weather": MODULE / "lab3" / "code" / "weather_mcp" / "src" / "__init__.py",
    "github": MODULE / "lab4" / "code" / "github_mcp_server" / "src" / "__init__.py",
}


def load(name: str, path: Path) -> ModuleType:
    """Load a lesson by path so it also works outside a package installation."""
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(str(path))
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


@pytest.fixture(scope="session")
def lessons() -> dict[str, ModuleType]:
    """Import sample sources under unique names."""
    return {
        "browser": load("lesson_browser", SCRIPTS["browser"]),
        "weather": load("lesson_weather", SCRIPTS["weather"].with_name("server.py")),
        "github": load("lesson_github", SCRIPTS["github"].with_name("server.py")),
        "agent": load("lesson_agent", MODULE / "lab2" / "code" / "agent.py"),
    }


@pytest.fixture(autouse=True)
def isolate_operator_settings(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Never use the operator's Git/editor authorization in a test."""
    monkeypatch.setenv("MCP_WORKSPACE", str(tmp_path))
    for name in (
        "MCP_ALLOWED_REPOSITORIES", "MCP_ALLOW_EDITOR",
        "MCP_VSCODE_EXE", "MCP_VSCODE_INSIDERS_EXE",
    ):
        monkeypatch.delenv(name, raising=False)

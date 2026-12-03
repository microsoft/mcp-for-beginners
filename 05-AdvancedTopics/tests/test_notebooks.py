"""Compile every notebook cell and execute the credential-free replacement."""

import ast
import asyncio
import inspect
import json
from pathlib import Path

import pytest

MODULE = Path(__file__).parents[1]
LESSON = MODULE / "mcp-foundry-agent-integration"


@pytest.mark.parametrize("name", ["mcp_support_local.ipynb", "mcp_support_python.ipynb"])
def test_notebook_cells_compile_without_saved_outputs(name):
    notebook = json.loads((LESSON / name).read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    for cell in notebook["cells"]:
        if cell["cell_type"] == "code":
            assert cell["outputs"] == [] and cell["execution_count"] is None
            compile("".join(cell["source"]), name, "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)


@pytest.mark.parametrize("directory", [MODULE.parent, MODULE, LESSON])
def test_offline_notebook_runs_from_supported_directories(directory, monkeypatch):
    monkeypatch.chdir(directory)
    notebook = json.loads((LESSON / "mcp_support_local.ipynb").read_text(encoding="utf-8"))

    async def execute():
        namespace = {}
        for cell in notebook["cells"]:
            if cell["cell_type"] == "code":
                code = compile("".join(cell["source"]), cell["id"], "exec", flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT)
                result = eval(code, namespace)
                if inspect.isawaitable(result):
                    await result

    asyncio.run(asyncio.wait_for(execute(), timeout=20))

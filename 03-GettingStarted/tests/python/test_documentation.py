"""Check edited Python snippets and execute complete, offline doc examples."""

import ast
import re
import textwrap

from mcp import Client
import pytest

from conftest import MODULE, VERSION, discover

FENCE = re.compile(r"(?m)^([ \t]*)```python[^\n]*\n(.*?)^\1```", re.S)
SHARED = [
    "01-first-server/README.md", "02-client/README.md", "03-llm-client/README.md",
    "05-stdio-server/README.md", "06-http-streaming/README.md",
    "07-aitk/README.md", "07-aitk/solution/README.md", "08-testing/README.md",
    "10-advanced/README.md", "11-simple-auth/README.md",
    "13-mcp-inspector/README.md",
    "16-foundry-toolbox/README.md",
]


def snippets(relative):
    text = (MODULE / relative).read_text(encoding="utf-8-sig")
    return [textwrap.dedent(match.group(2)) for match in FENCE.finditer(text)]


@pytest.mark.parametrize("relative", SHARED)
def test_python_fences_compile(relative):
    blocks = snippets(relative)
    assert blocks, relative
    for index, code in enumerate(blocks, 1):
        compile(
            code, f"{relative}:python-block-{index}", "exec",
            flags=ast.PyCF_ALLOW_TOP_LEVEL_AWAIT,
        )


@pytest.mark.anyio
async def test_testing_lesson_example_runs():
    namespace = {"__name__": "documentation_test"}
    exec(snippets("08-testing/README.md")[0], namespace)
    await namespace["test_modern_tools"]()


@pytest.mark.anyio
async def test_tool_description_exercise_compares_constraints():
    namespace = {"__name__": "documentation_test"}
    exec(snippets("08-testing/README.md")[1], namespace)
    await namespace["test_tool_inputs_and_named_results"]()


@pytest.mark.anyio
async def test_toolkit_calculator_solution_runs():
    namespace = {"__name__": "documentation_test"}
    exec(snippets("07-aitk/solution/README.md")[0], namespace)
    async with Client(namespace["server"], mode=VERSION) as client:
        await discover(client)
        expected = {"add", "subtract", "multiply", "divide", "sqrt"}
        assert {tool.name for tool in (await client.list_tools()).tools} == expected
        for name, args, value in [
            ("add", {"a": 5, "b": 3}, 8),
            ("subtract", {"a": 5, "b": 3}, 2),
            ("multiply", {"a": 5, "b": 3}, 15),
            ("divide", {"a": 6, "b": 3}, 2),
            ("sqrt", {"a": 9}, 3),
        ]:
            result = await client.call_tool(name, args)
            assert not result.is_error
            assert result.structured_content == {"result": value}
        assert (await client.call_tool("divide", {"a": 1, "b": 0})).is_error
        assert (await client.call_tool("sqrt", {"a": -1})).is_error

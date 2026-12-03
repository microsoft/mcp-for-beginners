"""Keep source-linked lessons, local links, and fenced examples coherent."""

import ast
import json
import re
from pathlib import Path
from urllib.parse import unquote

import pytest
from jsonschema import Draft202012Validator
from pglast import parse_sql

SOLUTION = Path(__file__).resolve().parents[1]
MODULE = SOLUTION.parent
DOCUMENTS = sorted(MODULE.glob("*/README.md")) + [MODULE / "README.md"]
FENCE = re.compile(r"^```([a-z0-9-]*)\n(.*?)^```", re.MULTILINE | re.DOTALL)


def test_all_thirteen_lessons_have_target_objectives_and_source_links():
    lessons = [p for p in DOCUMENTS if p.parent != MODULE and p.parent.name[:2].isdigit()]
    assert len(lessons) == 13
    for path in lessons:
        text = path.read_text(encoding="utf-8")
        assert "https://modelcontextprotocol.io/specification/2026-07-28" in text, path
        assert "3.13.17" in text and "2.3.0" in text and "2.17.0" in text, path
        assert "## Learning objectives" in text and "## What you learned" in text, path
        assert "../solution/" in text, path


def heading_slug(heading):
    return re.sub(r"[^\w -]", "", heading.strip().lower()).replace(" ", "-")


def test_relative_document_links_and_anchors_exist():
    documents = list(DOCUMENTS) + list(SOLUTION.glob("*.md"))
    for path in documents:
        text = path.read_text(encoding="utf-8")
        for target in re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text):
            if "://" in target or target.startswith("mailto:"):
                continue
            relative, _, anchor = unquote(target).partition("#")
            destination = (path.parent / relative).resolve() if relative else path
            assert destination.exists(), (path, target)
            if anchor and destination.suffix == ".md":
                headings = re.findall(r"^#{1,6}\s+(.+)$", destination.read_text(encoding="utf-8"), re.MULTILINE)
                assert anchor in {heading_slug(h) for h in headings}, (path, target)


def test_python_fences_are_exact_tested_source_excerpts():
    source = (SOLUTION / "server.py").read_text(encoding="utf-8")
    for path in DOCUMENTS:
        for language, code in FENCE.findall(path.read_text(encoding="utf-8")):
            if language == "python":
                ast.parse(code)
                assert code.strip() in source, path


def test_sql_files_queries_and_fences_parse():
    for path in SOLUTION.glob("*.sql"):
        assert parse_sql(path.read_text(encoding="utf-8")), path
    for path in DOCUMENTS:
        for language, code in FENCE.findall(path.read_text(encoding="utf-8")):
            if language == "sql":
                assert parse_sql(code), path
    for name in ("retail.py", "ingest.py"):
        tree = ast.parse((SOLUTION / name).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                if re.match(r"^\s*(SELECT|INSERT)\s", node.value):
                    assert parse_sql(node.value), (name, node.lineno)


@pytest.mark.anyio
async def test_json_fences_match_tool_or_host_configuration_shapes():
    from retail import Principal
    from server import create_server
    from tests.fakes import FakeEmbedder, FakeRepository

    tools = await create_server(
        FakeRepository(), FakeEmbedder(), Principal(frozenset({"seattle"})),
    ).list_tools()
    schemas = {tool.name: tool.input_schema for tool in tools}
    for path in DOCUMENTS:
        for language, code in FENCE.findall(path.read_text(encoding="utf-8")):
            if language != "json":
                continue
            value = json.loads(code)
            if path.parent.name == "06-Tools":
                Draft202012Validator(schemas[value["name"]]).validate(value["arguments"])
            elif path.parent.name == "07-Semantic-Search":
                Draft202012Validator(schemas["search_products"]).validate(value)
            elif path.parent.name == "09-VS-Code":
                assert set(value) == {"mcpServers"}
                config = value["mcpServers"]["zavaRetail"]
                assert config["type"] == "stdio"
                assert config["command"] == "${MCP_BEG_PYTHON}"
                assert config["args"] == ["${MCP_BEG_SERVER}"]
                assert config["env"] == {
                    "DATABASE_URL": "${RETAIL_DATABASE_URL}",
                    "ALLOWED_STORES": "seattle",
                }
                assert "initializationOptions" not in config
            else:
                pytest.fail(f"Unclassified JSON fence: {path}")

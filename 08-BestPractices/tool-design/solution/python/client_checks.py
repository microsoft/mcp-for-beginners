"""Client-side checks to run before a tool definition, schema or result is trusted.

The MCP 2026-07-28 basic specification asks implementations not to fetch
network ``$ref`` values and to bound composition keywords. The SDK client in
``mcp`` 2.3.0 already resolves ``$ref`` only inside the document, but it doesn't
bound schema depth or size, so this module adds those checks. It also pins each
reviewed tool definition by hash, so a changed or injected description is
refused before the tool is offered to a model or called.
"""

import hashlib
import json
import re
from collections.abc import Iterable, Iterator, Mapping
from typing import Any
from urllib.parse import unquote

from jsonschema import Draft202012Validator, SchemaError
from mcp import Client, types
from referencing import Registry
from referencing.exceptions import Unresolvable

DIALECT_2020_12 = "https://json-schema.org/draft/2020-12/schema"
TOOL_NAME_PATTERN = re.compile(r"^[A-Za-z0-9_.-]{1,128}$")

# Practice values, not specification numbers: the spec asks for "reasonable bounds"
# without fixing them. Choose limits that fit your client and the servers it uses.
MAX_DEPTH = 16
MAX_SUBSCHEMAS = 256
MAX_SCHEMA_BYTES = 64 * 1024

_SCHEMA_MAPS = ("$defs", "definitions", "properties", "patternProperties", "dependentSchemas")
_SCHEMA_LISTS = ("allOf", "anyOf", "oneOf", "prefixItems")
_SCHEMA_VALUES = (
    "items", "additionalItems", "additionalProperties", "unevaluatedItems",
    "unevaluatedProperties", "contains", "propertyNames", "not", "if", "then", "else",
)
_REF_KEYWORDS = ("$ref", "$dynamicRef")


class SchemaRejected(ValueError):
    """The schema is unsafe or unsupported, so the client won't use it."""


def tool_name_problems(name: str) -> list[str]:
    """Return reasons ``name`` breaks the specification's tool-name guidance."""
    if TOOL_NAME_PATTERN.fullmatch(name):
        return []
    if not name or len(name) > 128:
        return [f"Tool names should be 1-128 characters; this one has {len(name)}."]
    bad = sorted({char for char in name if not TOOL_NAME_PATTERN.fullmatch(char)})
    return [f"Tool names should use only A-Z, a-z, 0-9, _, - and .; found {bad}."]


def _subschemas(schema: dict[str, Any]) -> Iterator[Any]:
    for key in _SCHEMA_MAPS:
        value = schema.get(key)
        if isinstance(value, dict):
            yield from value.values()
    for key in _SCHEMA_LISTS:
        value = schema.get(key)
        if isinstance(value, list):
            yield from value
    for key in _SCHEMA_VALUES:
        if key in schema:
            value = schema[key]
            yield from value if isinstance(value, list) else [value]


def _check_local_ref(root: dict[str, Any], keyword: str, ref: Any) -> None:
    if not isinstance(ref, str) or not ref.startswith("#"):
        raise SchemaRejected(f"{keyword} {ref!r} isn't local to this schema; remote references aren't fetched.")
    if not ref.startswith("#/"):
        return  # "#" or a plain-name anchor; the validator resolves it inside the document.
    target: Any = root
    for raw in ref[2:].split("/"):
        part = unquote(raw).replace("~1", "/").replace("~0", "~")
        if isinstance(target, dict) and part in target:
            target = target[part]
        elif isinstance(target, list) and part.isdigit() and int(part) < len(target):
            target = target[int(part)]
        else:
            raise SchemaRejected(f"{keyword} {ref!r} doesn't resolve inside this schema.")


def check_schema(
    schema: Any,
    *,
    max_depth: int = MAX_DEPTH,
    max_subschemas: int = MAX_SUBSCHEMAS,
    max_bytes: int = MAX_SCHEMA_BYTES,
) -> None:
    """Raise ``SchemaRejected`` unless ``schema`` is bounded, local and valid 2020-12."""
    if not isinstance(schema, dict | bool):
        raise SchemaRejected("A schema must be a JSON object or a boolean.")
    size = len(json.dumps(schema, separators=(",", ":")).encode())
    if size > max_bytes:
        raise SchemaRejected(f"Schema is {size} bytes; the limit is {max_bytes}.")
    if isinstance(schema, dict):
        dialect = schema.get("$schema", DIALECT_2020_12)
        if not isinstance(dialect, str) or dialect.rstrip("#") != DIALECT_2020_12:
            raise SchemaRejected(f"Unsupported dialect {dialect!r}; this client supports JSON Schema 2020-12.")

    count = 0
    stack: list[tuple[Any, int]] = [(schema, 1)]
    while stack:
        node, depth = stack.pop()
        count += 1
        if count > max_subschemas:
            raise SchemaRejected(f"Schema has more than {max_subschemas} subschemas.")
        if depth > max_depth:
            raise SchemaRejected(f"Schema nests deeper than {max_depth} levels.")
        if isinstance(node, dict):
            for keyword in _REF_KEYWORDS:
                if keyword in node:
                    _check_local_ref(schema, keyword, node[keyword])  # type: ignore[arg-type]
            stack.extend((child, depth + 1) for child in _subschemas(node))

    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as exc:
        raise SchemaRejected(f"Not a valid JSON Schema 2020-12 document: {exc.message}") from exc


def schema_errors(schema: Any, instance: Any) -> list[str]:
    """Check ``schema``, then return every way ``instance`` fails it (empty means valid)."""
    check_schema(schema)
    # An empty registry: $ref resolves only inside this document and nothing is fetched.
    validator = Draft202012Validator(schema, registry=Registry())
    try:
        errors = sorted(validator.iter_errors(instance), key=lambda error: error.json_path)
    except Unresolvable as exc:
        raise SchemaRejected(f"A $ref didn't resolve inside this schema: {exc}") from exc
    return [f"{error.json_path}: {error.message}" for error in errors]


def review_tool(tool: types.Tool) -> list[str]:
    """Return reasons not to offer ``tool`` to a model (empty means it passed)."""
    problems = tool_name_problems(tool.name)
    if not isinstance(tool.input_schema, dict) or tool.input_schema.get("type") != "object":
        problems.append('inputSchema: the root must be {"type": "object"}.')
    for label, schema in (("inputSchema", tool.input_schema), ("outputSchema", tool.output_schema)):
        if schema is None:
            continue
        try:
            check_schema(schema)
        except SchemaRejected as exc:
            problems.append(f"{label}: {exc}")
    return problems


def needs_confirmation(tool: types.Tool, *, trusted_server: bool) -> bool:
    """Decide whether to ask the user before calling ``tool``.

    Annotations are hints. Only a server the user already trusts can skip the
    prompt, and only for a tool it marks read-only. Skipping a prompt is a
    convenience; the server must still authorize every call.
    """
    hints = tool.annotations
    return not (trusted_server and hints is not None and hints.read_only_hint is True)


class ToolRefused(RuntimeError):
    """The client won't offer or call this tool."""


# Everything a model reads or a client acts on. A change to any of them needs a fresh review.
_PINNED_FIELDS = {"name", "title", "description", "input_schema", "output_schema", "annotations"}


def tool_fingerprint(tool: types.Tool) -> str:
    """Return a SHA-256 hash of the tool's reviewed fields in canonical JSON."""
    reviewed = tool.model_dump(mode="json", by_alias=True, exclude_none=True, include=_PINNED_FIELDS)
    canonical = json.dumps(reviewed, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def pin_tools(tools: Iterable[types.Tool]) -> dict[str, str]:
    """Map each tool name to its fingerprint, in server order."""
    return {tool.name: tool_fingerprint(tool) for tool in tools}


def gate_tools(
    tools: Iterable[types.Tool], pins: Mapping[str, str]
) -> tuple[list[types.Tool], dict[str, str]]:
    """Split tools into the approved ones and a map of refused names to reasons.

    A pin proves a definition hasn't changed since someone reviewed it. It
    doesn't prove the reviewed text was safe, so read descriptions before you pin them.
    """
    approved: list[types.Tool] = []
    refused: dict[str, str] = {}
    for tool in tools:
        pinned = pins.get(tool.name)
        if pinned is None:
            refused[tool.name] = "Not pinned. Review the definition before you use it."
        elif pinned != tool_fingerprint(tool):
            refused[tool.name] = "Definition changed since it was pinned. Review it again before you use it."
        elif problems := review_tool(tool):
            refused[tool.name] = " ".join(problems)
        else:
            approved.append(tool)
    return approved, refused


async def call_reviewed_tool(
    client: Client, pins: Mapping[str, str], name: str, arguments: dict[str, Any]
) -> types.CallToolResult:
    """Call ``name`` only if its current definition passes ``gate_tools``."""
    approved, refused = gate_tools((await client.list_tools()).tools, pins)
    if name in refused:
        raise ToolRefused(f"{name}: {refused[name]}")
    if name not in {tool.name for tool in approved}:
        raise ToolRefused(f"{name}: the server doesn't offer this tool.")
    return await client.call_tool(name, arguments)

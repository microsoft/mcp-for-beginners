"""Look up simple Python symbols in an explicitly selected local fixture."""

import ast
import os
from pathlib import Path

from mcp.server import MCPServer
from mcp.types import ToolAnnotations
from pydantic import BaseModel

server = MCPServer("local-code-lookup")
MAX_BYTES = 64 * 1024


class Definition(BaseModel):
    line: int
    source: str


class CallSite(BaseModel):
    line: int
    caller: str | None
    source: str


class LookupResult(BaseModel):
    file: str
    symbol: str
    definitions: list[Definition]
    calls: list[CallSite]


@server.tool(annotations=ToolAnnotations(
    readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False,
))
def find_symbol(symbol: str) -> LookupResult:
    """Find definitions and direct name calls in the selected example.py."""
    if not symbol.isidentifier():
        raise ValueError("symbol must be a Python identifier")
    root = Path(os.environ["LOOKUP_REPO"])
    if not root.is_dir():
        raise ValueError("LOOKUP_REPO must name an existing directory")
    source = root / "example.py"
    if source.is_symlink() or not source.is_file():
        raise ValueError("example.py must be a regular, non-symlink file")
    with source.open("rb") as file:
        content = file.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise ValueError("example.py exceeds the 64 KiB limit")
    text = content.decode("utf-8")
    tree = ast.parse(text, filename="example.py")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    definitions = []
    calls = []

    class Finder(ast.NodeVisitor):
        def __init__(self) -> None:
            self.functions = []

        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            if node.name == symbol:
                definitions.append({"line": node.lineno, "source": lines[node.lineno - 1]})
            for field, value in ast.iter_fields(node):
                if field == "body":
                    self.functions.append(node.name)
                    for statement in value:
                        self.visit(statement)
                    self.functions.pop()
                elif isinstance(value, list):
                    for child in value:
                        if isinstance(child, ast.AST):
                            self.visit(child)
                elif isinstance(value, ast.AST):
                    self.visit(value)

        visit_AsyncFunctionDef = visit_FunctionDef

        def visit_Call(self, node: ast.Call) -> None:
            if isinstance(node.func, ast.Name) and node.func.id == symbol:
                calls.append({
                    "line": node.lineno,
                    "caller": self.functions[-1] if self.functions else None,
                    "source": lines[node.lineno - 1],
                })
            self.generic_visit(node)

    Finder().visit(tree)
    return LookupResult(file="example.py", symbol=symbol, definitions=definitions, calls=calls)


if __name__ == "__main__":
    server.run(transport="stdio")

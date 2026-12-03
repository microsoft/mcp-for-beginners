"""Local, read-only MCP document lookup with a fixed demonstration identity."""

from __future__ import annotations

import logging
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated, Literal

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)
Category = Literal["guide", "reference"]
ResultLimit = Annotated[int, Field(strict=True, ge=1, le=20)]
DEMO_CALLER = "local-reader"


class Document(BaseModel):
    """Public fields returned by document lookup."""

    document_id: int
    title: str


class SearchResult(BaseModel):
    """A bounded page, not a count of all matching records."""

    matches: list[Document]
    returned_count: int


def create_demo_database(path: Path) -> None:
    """Create fictional records in a fresh exercise database."""
    with closing(sqlite3.connect(path)) as connection, connection:
        connection.execute(
            "CREATE TABLE documents ("
            "id INTEGER PRIMARY KEY, owner_id TEXT NOT NULL, "
            "category TEXT NOT NULL, title TEXT NOT NULL)"
        )
        connection.executemany(
            "INSERT INTO documents VALUES (?, ?, ?, ?)",
            [
                (1, DEMO_CALLER, "guide", "Build your first tool"),
                (2, DEMO_CALLER, "guide", "Test your tool"),
                (3, DEMO_CALLER, "reference", "Reader's reference"),
                (4, "another-reader", "guide", "Another reader's document"),
            ],
        )


def query_documents(
    database: Path, *, caller_id: str, category: str, limit: int = 5
) -> SearchResult:
    """Execute one fixed query, scoped to a trusted caller identity."""
    if not caller_id:
        raise ValueError("A trusted caller identity is required")
    if category not in ("guide", "reference"):
        raise ValueError("Category must be guide or reference")
    if type(limit) is not int or not 1 <= limit <= 20:
        raise ValueError("Limit must be an integer from 1 to 20")
    uri = database.resolve().as_uri() + "?mode=ro"
    with closing(sqlite3.connect(uri, uri=True, timeout=1.0)) as connection:
        rows = connection.execute(
            "SELECT id, title FROM documents "
            "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
            (caller_id, category, limit),
        ).fetchall()
    matches = [
        Document(document_id=document_id, title=title)
        for document_id, title in rows
    ]
    return SearchResult(matches=matches, returned_count=len(matches))


def build_server(database: Path) -> MCPServer:
    """Register a tool without exposing database paths or caller arguments."""
    server = MCPServer("Document practices", version="1.0.0")

    @server.tool()
    def search_documents(
        category: Category, limit: ResultLimit = 5
    ) -> SearchResult:
        """List local demo documents by category, returning at most 20 records.

        Args:
            category: Choose guide for tutorials or reference for lookup material.
            limit: Maximum records to return, from 1 to 20. Defaults to 5.
        """
        try:
            return query_documents(
                database, caller_id=DEMO_CALLER, category=category, limit=limit
            )
        except sqlite3.Error as error:
            logger.exception("Document lookup failed")
            raise ToolError("Document lookup unavailable; contact the operator") from error

    return server


def main() -> None:
    """Serve fictional data over stdio; no remote service is contacted."""
    logging.basicConfig(level=logging.INFO)
    with TemporaryDirectory(prefix="mcp-document-practices-") as directory:
        database = Path(directory) / "documents.sqlite3"
        create_demo_database(database)
        build_server(database).run()


if __name__ == "__main__":
    main()

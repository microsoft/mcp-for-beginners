"""A bounded, local CSV contribution example using the official MCP SDK."""

import csv
import io
from typing import Annotated, Any, Literal

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from pydantic import Field

MAX_BYTES = 16_384
MAX_ROWS = 100
MAX_COLUMNS = 32
PREVIEW_ROWS = 5

mcp = MCPServer("Community CSV example", version="1.0.0")


def parse_csv(csv_data: str) -> tuple[list[str], list[dict[str, str]]]:
    """Parse bounded CSV text without network or filesystem access."""
    if len(csv_data.encode("utf-8")) > MAX_BYTES:
        raise ToolError(f"CSV input must be at most {MAX_BYTES} UTF-8 bytes")
    try:
        records = csv.reader(io.StringIO(csv_data, newline=""), strict=True)
        columns = next(records, [])
        if not columns or any(not name.strip() for name in columns):
            raise ToolError("CSV requires nonblank column headers")
        if len(columns) > MAX_COLUMNS:
            raise ToolError(f"CSV must have at most {MAX_COLUMNS} columns")
        if len(set(columns)) != len(columns):
            raise ToolError("CSV column headers must be unique")
        rows = []
        for record in records:
            if len(record) != len(columns):
                raise ToolError("Every CSV row must match the header width")
            if len(rows) >= MAX_ROWS:
                raise ToolError(f"CSV must have at most {MAX_ROWS} data rows")
            rows.append(dict(zip(columns, record, strict=True)))
    except csv.Error as error:
        raise ToolError(f"Invalid CSV: {error}") from error
    return columns, rows


@mcp.tool()
def csv_processor(
    csv_data: Annotated[str, Field(max_length=MAX_BYTES)],
    operation: Literal["summary", "filter", "convert"],
    filter_column: str | None = None,
    filter_value: str | None = None,
) -> dict[str, Any]:
    """Summarize, literally filter, or convert bounded CSV text to JSON records.

    CSV values remain strings. Filter matches a case-sensitive substring.
    No URLs or file paths are read, and no files are written.
    """
    columns, rows = parse_csv(csv_data)
    if operation != "filter" and (
        filter_column is not None or filter_value is not None
    ):
        raise ToolError("Filter arguments are only valid for the filter operation")
    if operation == "summary":
        return {
            "columns": columns,
            "columnCount": len(columns),
            "rowCount": len(rows),
            "sampleRows": rows[:PREVIEW_ROWS],
        }
    if operation == "filter":
        if filter_column not in columns:
            raise ToolError("filter_column must name an existing column")
        if filter_value is None:
            raise ToolError("filter_value is required for the filter operation")
        matches = [row for row in rows if filter_value in row[filter_column]]
        return {
            "originalRowCount": len(rows),
            "filteredRowCount": len(matches),
            "data": matches,
        }
    return {"columns": columns, "rowCount": len(rows), "data": rows}


if __name__ == "__main__":
    mcp.run(transport="stdio")

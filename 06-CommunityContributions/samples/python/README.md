# Local CSV contribution example

This curriculum-authored server uses the official Python SDK to demonstrate
a useful contribution without a database, model, API key, or network service.
It targets MCP `2026-07-28`, `mcp==2.3.0`, and CPython `3.13.17`
(checked 2026-12-03). The SDK's minimum Python version is 3.10; other runtimes
are **UNVERIFIED** for this sample.

## Set up and run

From this directory, create an isolated environment. Package installation
requires network access; running the sample doesn't.

On Windows PowerShell, with the selected CPython on `PATH`:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

On macOS or Linux:

```bash
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

The PowerShell workflow was exercised on Windows with CPython `3.13.17`.
The POSIX command sequence is **UNVERIFIED** as an execution on macOS/Linux.
For runtime-only use, install `requirements.txt` instead.

The client launches `csv_server.py` with the same interpreter, sends actual
`server/discover`, checks and adopts its result, lists the tool, and calls all
three operations. It pins the modern revision; it doesn't fall back to a
legacy initialization handshake. Failures propagate rather than being printed
as successful results. The server writes protocol messages only to stdout;
SDK diagnostics go to stderr.

The JSON output includes `protocol: "2026-07-28"`, a tool named
`csv_processor`, a summary with `rowCount: 2`, a filter returning Grace in
New York, and two converted records. `supported_versions` is the actual
server's advertised list, not a hardcoded expectation that it supports
only one revision.

## Tool contract

All calls require `csv_data` (CSV text) and `operation`.

| Operation | Additional arguments | Structured result |
| --- | --- | --- |
| `summary` | None | Columns, counts, first five sample rows |
| `filter` | `filter_column`, `filter_value` | Counts and matching records |
| `convert` | None | `columns`, `rowCount`, all rows in `data` |

Summary fields are `columns`, `columnCount`, `rowCount`, and `sampleRows`.
Filter fields are `originalRowCount`, `filteredRowCount`, and `data`.

Filtering is a case-sensitive **literal substring** match, not a regular
expression. An empty filter value matches every row. Filter arguments on
another operation are errors. Conversion preserves values as strings,
including identifiers such as `"001"`. A header-only CSV is valid and returns
no data rows.

The server accepts at most 16,384 UTF-8 bytes, 100 data rows, and 32 columns.
Headers must be nonblank and unique, and every record must match the header
width. Quoted commas and newlines are supported. Blank records with no fields
are rejected as width mismatches. Missing inputs, unsupported operations,
malformed CSV, and exceeded limits produce visible error tool results.

The server doesn't accept URLs, open files, evaluate formulas, or infer
numeric data types. Conversion returns JSON-compatible records; it doesn't
export a spreadsheet. These are application-level limits, not transport-level
message-size or rate limits. A host should still bound incoming messages,
concurrency, and total process resources. Remote HTTP deployment,
authentication, registry publication, and host UI integration are
**UNVERIFIED** and outside this local exercise.

## Tests

`python -m pytest -q` exercises the installed official SDK with real subprocess
stdio, not a mocked transport. It covers discovery, the generated input
schema, all three operations, literal filtering, quoted fields, preserved
string values, empty results, malformed input, exact limits and limit
violations, and the documented client. A raw-wire test verifies modern
metadata, complete result envelopes, and unsupported-version rejection
without sending `initialize`.

There is no compilation/build step for these Python source files. Installation,
imports, tests, and an end-to-end client run are the relevant executable
checks; this isn't a packaged distribution build.

## Source provenance

The CSV behavior is original curriculum code, not copied from an SDK bug
report or a claimed MCP standard library. The API patterns were checked
against `modelcontextprotocol/python-sdk@v2.3.0`:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, type-derived schemas, and official package name.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  tool registration and stdio serving.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` for visible application failures.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  pinned client mode and typed discovery/list/call results.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` and `adopt`.

Protocol reference:
[MCP versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

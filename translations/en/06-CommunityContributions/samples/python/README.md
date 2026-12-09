# Local CSV contribution example

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–90 minutes, excluding setup and
dependency downloads.

This curriculum-authored server uses the official Python SDK to demonstrate
a useful contribution without a database, model, API key, or network service.
It uses `mcp==2.3.0` and CPython `3.13.17`. The SDK's minimum Python version
is 3.10; other runtimes haven't been fully validated for this sample.

## What you'll do

Run a client that starts a local server, discovers its tool, and asks it to
summarize, filter, and convert CSV (comma-separated values) text. Then change
the client's filter and predict the result. You'll need basic Python, JSON,
terminal, and MCP tool-call knowledge from the
[community lesson](../../README.md).

You'll need a local copy of this repository, CPython `3.13.17`, a terminal,
and network access to install the pinned packages. No account or API key is
needed. Use synthetic data: don't put personal or confidential CSV data in
example code, public issues, or logs.

## Set up and run

From the repository root, enter the sample directory and create an isolated
Python environment. Package installation requires network access; running the
sample doesn't.

On Windows PowerShell, with the selected CPython on `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

On macOS or Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Check the version output before continuing. The tests and client have run on
Linux with CPython `3.13.17`. The exact fresh virtual-environment steps and
CPython `3.13.17` on macOS and Windows are **UNVERIFIED** because they haven't
been run. On Windows with CPython `3.13.14`, intermittent discovery and
shutdown timeouts occurred; these don't necessarily indicate a setup mistake.
For runtime-only use, install `requirements.txt` instead; the test command
needs `requirements-test.txt`.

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

## Try a different filter

1. Open `client.py` in a text editor. Find `filter_value="York"` and change
   `York` to `London`. Save the file.
2. From the sample directory, rerun the client using the same interpreter:
   `.\.venv\Scripts\python.exe client.py` in PowerShell, or
   `.venv/bin/python client.py` on macOS/Linux.
3. In `results.filter`, expect `filteredRowCount` to be `1` and `data` to
   contain Ada in London instead of Grace in New York. The summary and
   conversion still contain both records.
4. Change `London` back to `York` and save. Rerun the client and tests to
   restore and verify the original example.

Why did the filter match London? It checks whether the filter value occurs
as a case-sensitive literal substring in the `city` field.

## Troubleshooting

- **Python version differs or the command isn't found:** install CPython
  `3.13.17` and ensure the versioned interpreter is on your terminal's path.
  Recreate the virtual environment with that interpreter.
- **Package installation fails:** check network access and rerun the install
  command from this directory. The test requirements also install the SDK.
- **`No module named mcp` or `pytest`:** use the virtual environment's Python
  shown above and install `requirements-test.txt` into that environment.
- **`server/discover` times out:** confirm the virtual environment uses the
  documented Python version and dependencies, then retry. The client waits
  ten seconds for a response; a slow server startup can exceed that limit.
- **An error about CSV headers or row width:** supply unique, nonblank headers
  and the same number of fields in each row. See the limits below.
- **The client or tests fail after the filter experiment:** restore `York` in
  `client.py`; the documented-client test expects the original example.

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
concurrency, and total process resources. This local exercise doesn't
demonstrate remote HTTP deployment, authentication, registry publication,
or host UI integration.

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

## References

The CSV behavior is curriculum code, not a built-in MCP standard library.
To explore the SDK APIs used here, see:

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

## Key takeaways

The client discovers a local tool and calls it with CSV text. The server
returns structured results, preserves strings, and rejects invalid input.

## What's next

Return to the [community lesson](../../README.md), or continue to
[Lessons from early adoption](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
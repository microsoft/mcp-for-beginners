# Example of local CSV contribution

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Intermediate. **Estimated time:** 45–90 minutes, no include setup and
dependency downloads.

Dis server wey curriculum author use official Python SDK to show
one useful contribution wey no need database, model, API key, or network service.
E dey use `mcp==2.3.0` and CPython `3.13.17`. The minimum Python version wey SDK need
na 3.10; dem never fully check am with other runtimes.

## Wetin you go do

Run client wey start local server, find im tool, and ask am make e
make summary, filter, and convert CSV (values wey comma separate) text. Then change
the filter for client and guess wetin go come out. You go need basic Python, JSON,
terminal, and basic knowledge of MCP tool calls wey you learn from di
[community lesson](../../README.md).

You go need local copy of dis repository, CPython `3.13.17`, terminal,
and network access to install the pinned packages. You no need account or API key.
Use synthetic data: no put personal or confidential CSV data inside
example code, public issues, or logs.

## Set am up and run am

From repository root, go inside the sample directory and create isolated
Python environment. You need network access to install packages; you no need am to run
the sample.

For Windows PowerShell, with the selected CPython on `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

For macOS or Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Check wetin the version output show before you continue. Dem don run the tests and client for
Linux with CPython `3.13.17`. Dem never
CPython `3.13.17` on macOS and Windows get **UNVERIFIED** because dem never
run am. For Windows with CPython `3.13.14`sometimes discovery and
shutdown timeouts happen; this no necessarily mean say setup get problem.
For runtime-only use, install `requirements.txt` instead; the test command
need am. `requirements-test.txt`.

The client dey launch `csv_server.py` with the same interpreter, send actual
`server/discover`, check and use im result, list the tool, and call all
three operations. E pin the modern revision; e no fall back to an
old initialization handshake. Errors go pass through instead of dem being shown
as successful results. The server dey write protocol messages to stdout only;
SDK diagnostics go to stderr.

The JSON output get `protocol: "2026-07-28"`, one tool wey dem name
`csv_processor`, one summary with `rowCount: 2`, one filter wey return Grace for
New York, and two converted records. `supported_versions` na the actual
list wey server advertise, e no be hardcoded expectation say e only support
one revision.

## Try another filter

1. Open `client.py` inside text editor. Find `filter_value="York"` and change
   `York` to `London`. Save the file.
2. From the sample directory, run the client again with the same interpreter:
   `.\.venv\Scripts\python.exe client.py` for PowerShell, or
   `.venv/bin/python client.py` for macOS/Linux.
3. For `results.filter`, expect say `filteredRowCount` go be `1` and `data` go
   get Ada for London instead of Grace for New York. The summary and
   conversion still go get both records.
4. Change `London` back to `York` and save. Run the client and tests again to
   restore and check the original example.

Why the filter match London? E check whether the filter value dey appear
as case-sensitive literal substring inside the `city` field.

## How to fix common problems

- **Python version dey different or command no dey work:** install CPython
  `3.13.17` and make sure say the versioned interpreter dey for your terminal path.
  Create the virtual environment again with that interpreter.
- **Package installation no work:** check network access and run the install
  command again from this directory. The test requirements go install the SDK too.
- **`No module named mcp` or `pytest`:** use the Python wey dey inside the virtual environment
  wey dem show above and install `requirements-test.txt` inside that environment.
- **`server/discover` time out:** confirm say the virtual environment dey use the
  Python version and dependencies wey dem document, then try again. The client dey wait
  ten seconds for response; server fit take pass that time to start if e slow.
- **Error about CSV headers or row width:** provide headers wey no blank and no repeat
  and make every row get the same number of fields. See the limits below.
- **The client or tests fail after the filter experiment:** restore `York` inside
  `client.py`; the documented-client test dey expect the original example.

## Tool agreement

Every call need `csv_data` (CSV text) and `operation`.

| Operation | Other arguments | Structured result |
| --- | --- | --- |
| `summary` | None | Columns, counts, first five sample rows |
| `filter` | `filter_column`, `filter_value` | Counts and matching records |
| `convert` | None | `columns`, `rowCount`, every row inside `data` |

Summary fields na `columns`, `columnCount`, `rowCount`, and `sampleRows`.
Filter fields na `originalRowCount`, `filteredRowCount`, and `data`.

Filtering na a case-sensitive **literal substring** match, e no be regular
expression. Empty filter value go match every row. Filter arguments wey dem use for
another operation go cause error. Conversion dey keep values as strings,
including identifiers like `"001"`. CSV wey get header only dey valid and e go return
no data rows.

The server dey accept maximum of 16,384 UTF-8 bytes, 100 data rows, and 32 columns.
Headers no suppose blank or repeat, and every record suppose match the header
width. Quoted commas and newlines dey work. Dem go reject blank records wey no get fields
as width mismatches. Missing inputs, operations wey dem no support,
bad CSV, and limits wey dem pass go produce visible error tool results.

The server no dey accept URLs, open files, evaluate formulas, or guess
numeric data types. Conversion dey return records wey JSON fit use; e no dey
export spreadsheet. These na application-level limits, no be transport-level
message-size or rate limits. Host still suppose limit incoming messages,
concurrency, and total process resources. Dis local exercise no dey
show remote HTTP deployment, authentication, registry publication,
or host UI integration.

## Tests

`python -m pytest -q` dey test the installed official SDK with real subprocess
stdio, no be mocked transport. E cover discovery, the generated input
schema, all three operations, literal filtering, quoted fields, preserved
string values, empty results, bad input, exact limits and when dem pass limits,
and the documented client. One raw-wire test dey check modern
metadata, complete result envelopes, and rejection of unsupported versions
without sending `initialize`.

No compilation/or build step dey for these Python source files. Installation,
imports, tests, and one end-to-end client run na the executable
checks wey matter; this no be packaged distribution build.

## References

The CSV behavior na curriculum code, e no be built-in MCP standard library.
If you wan explore the SDK APIs wey dem use here, see:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schemas wey type dey determine, and the official package name.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  tool registration and stdio serving.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` for application failures wey you fit see.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  pinned client mode and typed discovery/list/call results.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` and `adopt`.

Protocol reference:
[MCP versioning and compatibility](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Main points

The client dey discover local tool and call am with CSV text. The server
dey return structured results, keep strings, and reject invalid input.

## Wetin come next

Go back to the [community lesson](../../README.md), or continue go
[Lessons from early adoption](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
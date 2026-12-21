# Tasks for Python

Dis lesson na for [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opt in to di `io.modelcontextprotocol/tasks` extension, save one task handle,
restart, and poll di same handle make e reach im result. Read di
[lesson overview](../../README.md) first.

## Wetin you need before you start and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am with `source .venv/bin/activate` instead.
Na only MCP SDK 2.3.0 get pin. Python come with SQLite.

## Files

| File | Wetin e dey do |
| --- | --- |
| `server.py` | Di report server. `TasksExtension` e dey serve di Tasks wire contract and store tasks for SQLite. |
| `client.py` | Di Tasks models, `TaskClient`, `TasksClientExtension`, and one stdio demo wey restart for middle of task. |
| `wire_trace.py` | E dey run di server over in-memory Streamable HTTP with two demo callers and record di wire. |
| `fixtures/wire-trace-2026-07-28.json` | Di wire trace wey dem commit. |
| `test_tasks.py` | 21 tests, one for each behavior for di [lesson](../../README.md#verify-the-behavior). |

## Run

```powershell
python -W error client.py
```

Di client start `server.py` three times over stdio. Each server process
dey share one SQLite file, so di third process fit continue one task wey di second
process create. Di client print one JSON report. Compare am with di
[expected output](../../README.md#run-the-lab).

Di client dey delete im state directory (`.task-state`) when e comot. To keep
`tasks.db` and `handle.json` make you fit inspect dem, run
`python -W error client.py --keep-state`.

## Check di wire trace

```powershell
python -W error wire_trace.py --check
```

Expect one line wey start with `Checked 8 exchanges` and end with
`every request sent 2026-07-28.` Di check still confirm say every
`tasks/*` request carry im task ID for di `Mcp-Name` header.

Di fixture record di SDK own client name and version. After you upgrade
di SDK, generate am again with `python -W error wire_trace.py` and check di
diff before you commit am.

## Verify

```powershell
python -W error -m unittest -v test_tasks
```

Expect 21 tests to pass. Most of dem run against one in-memory Streamable HTTP server
with fake clock, so nothing dey sleep and nothing dey listen for port. Di
restart test dey close one server and client, then open new server and client
for di same SQLite file. Di documented-client test dey run `client.py` as one
subprocess.

You fit still run di same tests with pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Expect `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
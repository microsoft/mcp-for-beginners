# Tasks in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opt in to the `io.modelcontextprotocol/tasks` extension, save a task handle,
restart, and poll the same handle to its result. Read the
[lesson overview](../../README.md) first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
The only pin is MCP SDK 2.3.0. SQLite comes with Python.

## Files

| File | What it does |
| --- | --- |
| `server.py` | The report server. `TasksExtension` serves the Tasks wire contract and stores tasks in SQLite. |
| `client.py` | The Tasks models, `TaskClient`, `TasksClientExtension`, and a stdio demo that restarts mid-task. |
| `wire_trace.py` | Runs the server over in-memory Streamable HTTP with two demo callers and records the wire. |
| `fixtures/wire-trace-2026-07-28.json` | The committed wire trace. |
| `test_tasks.py` | 21 tests, one per behavior in the [lesson](../../README.md#verify-the-behavior). |

## Run

```powershell
python -W error client.py
```

The client starts `server.py` three times over stdio. Each server process
shares one SQLite file, so the third process can resume a task the second
one created. The client prints a JSON report. Compare it with the
[expected output](../../README.md#run-the-lab).

The client deletes its state directory (`.task-state`) when it exits. To keep
`tasks.db` and `handle.json` so you can inspect them, run
`python -W error client.py --keep-state`.

## Check the wire trace

```powershell
python -W error wire_trace.py --check
```

Expect a line that starts with `Checked 8 exchanges` and ends with
`every request sent 2026-07-28.` The check also confirms that every
`tasks/*` request carried its task ID in the `Mcp-Name` header.

The fixture records the SDK's own client name and version. After you upgrade
the SDK, regenerate it with `python -W error wire_trace.py` and review the
diff before you commit it.

## Verify

```powershell
python -W error -m unittest -v test_tasks
```

Expect 21 passing tests. Most run against an in-memory Streamable HTTP server
with a fake clock, so nothing sleeps and nothing listens on a port. The
restart test closes one server and client, then opens a new server and client
on the same SQLite file. The documented-client test runs `client.py` as a
subprocess.

You can also run the same tests with pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Expect `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
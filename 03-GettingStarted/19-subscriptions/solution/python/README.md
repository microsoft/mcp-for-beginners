# Subscriptions in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Listen for board changes, refetch on each event, and recover after the server
closes the stream. Read the [lesson overview](../../README.md) first.

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
The only pin is MCP SDK 2.3.0.

## Run

```powershell
python -W error client.py
```

The client starts `server.py` over stdio, walks through one subscription
lifecycle, and prints a JSON report. Compare it with the
[expected output](../../README.md#run-the-lab).

## Verify

```powershell
python -W error -m unittest -v test_subscriptions
```

Expect seven passing tests. They run the server in the same process, except
the last one, which runs the documented client as a subprocess.

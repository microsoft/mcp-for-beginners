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

Expect eight passing tests. Most connect directly to an in-process server.
The transport-loss test instead runs the SDK's JSON-RPC dispatcher over memory
streams, closes the server's output without a completion result, and opens a
new connection. It checks `SubscriptionLost`, re-listening, a fresh snapshot
after a missed change, no event replay, and delivery of new events.
The documented-client test runs the stdio client as a subprocess.

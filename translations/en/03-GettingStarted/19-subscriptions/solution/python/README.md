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

Expect 14 passing tests. Most connect directly to an in-process server.
The transport-loss test instead runs the SDK's JSON-RPC dispatcher over memory
streams, closes the server's output without a completion result, and opens a
new connection. It checks `SubscriptionLost`, re-listening, a fresh snapshot
after a missed change, no event replay, and delivery of new events.
The retry tests route the server through `recording_relay` from
`wire_recorder.py`, drop the first `add_task` reply, and retry with and without
an `operation_key`. The documented-client test runs the stdio client as a
subprocess with `--record`, then checks the recorded trace.

## Record a wire trace

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

To record any stdio server, in any language, put the recorder in front of its
command: `python wire_recorder.py --out trace.jsonl -- <server command>`.
See [Tell the listen stream from the call stream](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
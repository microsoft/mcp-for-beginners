# Subscriptions for Python

Dis lesson target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Listen for board changes, fetch again for each event, and recover after di server
close di stream. Read di [lesson overview](../../README.md) first.

## Wetin you need before setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am with `source .venv/bin/activate` instead.
Na only MCP SDK 2.3.0 dem pin.

## Run

```powershell
python -W error client.py
```

Di client start `server.py` over stdio, waka through one subscription
lifecycle, and print one JSON report. Compare am with di
[expected output](../../README.md#run-the-lab).

## Verify

```powershell
python -W error -m unittest -v test_subscriptions
```

Expect 14 tests to pass. Most connect straight to an in-process server.
Instead, di transport-loss test run di SDK JSON-RPC dispatcher over memory
streams, close di server output without completion result, and open
new connection. E check `SubscriptionLost`, listening again, fresh snapshot
after e miss one change, no event replay, and delivery of new events.
Di retry tests route di server through `recording_relay` from
`wire_recorder.py`, drop di first `add_task` reply, and retry with and without
one `operation_key`. Di documented-client test run di stdio client as one
subprocess with `--record`, then check di recorded trace.

## Record wire trace

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

To record any stdio server, for any language, put di recorder for front of e
command: `python wire_recorder.py --out trace.jsonl -- <server command>`.
See [Tell di listen stream apart from di call stream](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
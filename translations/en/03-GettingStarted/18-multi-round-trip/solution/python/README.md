# Multi-round-trip input in Python

This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn to return `input_required`, protect state, obtain a user decision, and
retry with an exact state echo. Read the
[lesson's identity and replay boundaries](../../README.md#protect-continuation-state).

## Prerequisites and setup

Use Python 3.13.17. In this directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS/Linux, activate with `source .venv/bin/activate` instead.
Pins are MCP SDK 2.3.0, Uvicorn 0.54.0, and httpx2 2.17.0.
The SDK support floor is 2.0.0; this sample uses the newer repository target.

## Run

```powershell
python -W error client.py
```

Expect `input_required: original request has ended`. Type `brief` when
prompted, then expect `complete: brief note about MCP`. Repeat with `decline`
or `cancel`; expect no note. The client never automatically supplies consent.

For HTTP, keep this server running:

```powershell
python -W error server.py --http
```

In another terminal with the same environment:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

The interaction is the same. Stop the server with Ctrl+C.

## Run the URL-mode lab

`url_server.py` exposes `demo_forecast`, which collects a made-up API key on
its own loopback page. `url_client.py` shows the exact URL, asks before it
opens a browser, never fetches the URL itself, and retries the original call
for the outcome. Read the
[lesson walkthrough](../../README.md#ask-in-the-browser-without-exposing-credentials)
first.

```powershell
python -W error url_client.py
```

Type `open`, sign in to the page as `local-process`, enter a key such as
`demo-key-12345`, then press Enter in the terminal. Expect
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Type `decline` instead to see
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Add `--no-browser` to print the URL instead of opening a browser.

For HTTP, keep `python -W error url_server.py --http` running, then run:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Sign in to the page as `local-alice`, the identity this client sends.

Both clients reject a `resultType` they don't recognize instead of treating it
as complete; see
[Check resultType before you act](../../README.md#check-resulttype-before-you-act).

## Verify

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Expect five passing protocol tests, `Ran 27 tests` with `OK` for the URL-mode
and `resultType` tests, and the `preview_note` tool. Tests launch and stop
their own servers and wait for each HTTP server to answer before they start.
Inspector checks discovery; the SDK client tests exercise the full round trip.
See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
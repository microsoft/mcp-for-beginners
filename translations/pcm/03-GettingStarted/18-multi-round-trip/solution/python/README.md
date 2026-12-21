# Input wey need plenty back-and-forth for Python

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Learn how to return `input_required`, protect state, get user decision, and
try again wit exact state echo. Read di
[identity and replay boundaries for di lesson](../../README.md#protect-continuation-state).

## Wetin you need before you start and setup

Use Python 3.13.17. For dis directory:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS/Linux, activate am wit `source .venv/bin/activate` instead.
Pins na MCP SDK 2.3.0, Uvicorn 0.54.0, and httpx2 2.17.0.
Di SDK support floor na 2.0.0; dis sample dey use di newer repository target.

## Run

```powershell
python -W error client.py
```

Expect `input_required: original request has ended`. Type `brief` when
e prompt you, then expect `complete: brief note about MCP`. Do am again wit `decline`
or `cancel`; expect say no note go show. Di client no dey ever give consent automatically.

For HTTP, make dis server continue to run:

```powershell
python -W error server.py --http
```

For another terminal wey get di same environment:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Di interaction na di same. Stop di server wit Ctrl+C.

## Run di URL-mode lab

`url_server.py` dey show `demo_forecast`, wey collect make-believe API key on
e own loopback page. `url_client.py` dey show di exact URL, ask before e
open browser, e no ever fetch di URL by itself, and e try di original call again
for di result. Read di
[lesson walkthrough](../../README.md#ask-in-the-browser-without-exposing-credentials)
first.

```powershell
python -W error url_client.py
```

Type `open`, sign in to di page as `local-process`, enter key like
`demo-key-12345`, then press Enter for di terminal. Expect
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Type `decline` instead to see
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Add `--no-browser` to print di URL instead of opening browser.

For HTTP, make `python -W error url_server.py --http` continue to run, then run:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Sign in to di page as `local-alice`, na di identity wey dis client dey send.

Both clients dey reject any `resultType` wey dem no recognize instead of treating am
as complete; see
[Check resultType before you act](../../README.md#check-resulttype-before-you-act).

## Verify

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Expect say five protocol tests go pass, `Ran 27 tests` wit `OK` for di URL-mode
and `resultType` tests, and di `preview_note` tool. Tests start and stop
dem own servers and wait make each HTTP server answer before dem start.
Inspector dey check discovery; SDK client tests dey test di full round trip.
See [API sources and evidence](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
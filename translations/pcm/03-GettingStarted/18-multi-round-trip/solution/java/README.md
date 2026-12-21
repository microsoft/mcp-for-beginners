# URL-mode elicitation client for Java

> Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dis na Java port of `url_client.py`, di client from di lesson
[URL-mode lab](../../README.md#run-the-url-mode-lab). E dey use only di modern
API (`io.modelcontextprotocol.modern`) wey dey inside di official
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
an e dey tok to di Python `url_server.py`. No Java server dey for dis lab.

Di client dey show di server name, di full URL, and di destination host, den
e ask before e open anything. E no dey ever send request to di URL itself, and
e only dey learn di result by retrying di original `tools/call`.

## Wetín you need before you start

- Temurin JDK 25 (wey dem check wit 25.0.5.1+2) and Maven 3.9.x.
- Di [Python solution](../python/README.md) environment, wey dey run
  `url_server.py` and di parity check.

## Build and test

Inside `solution/java`:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` and
`BUILD SUCCESS`. Di build dey write `target/url-client.jar`.

## Run

For STDIO, di client dey start `../python/url_server.py` wit `python` from
your `PATH`. Activate di Python environment, den for `solution/java`:

```powershell
java -jar target/url-client.jar
```

Add `--python <path>` to use another interpreter, `--no-browser` to print di
URL instead of opening browser, or `--city` to change di city.

Type `open`. Your default browser go open di page. Sign in as `local-process`,
put one made-up key like `demo-key-12345`, and select **Connect**. Go back to
di terminal and press Enter.

For HTTP, start di server for `solution/python` wit its environment active:

```powershell
python -W error url_server.py --http
```

Den, for another terminal inside `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Di client dey send `Bearer local-alice`, so sign in to di page as `local-alice`.
Dis run use `--no-browser`, and dem press Enter once before di browser
step finish. Di port and link ID dey different every time:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Start di server again, run di client again, and type `decline` to see one clear
non-success:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Check parity wit di Python client

Wit di Python environment active, inside `solution/java`, after di build:

```powershell
python -W error parity_check.py
```

Expect `Ran 6 tests` and `OK`. Each scenario dey start one fresh `url_server.py`,
because di server dey remember one connected key. Di script dey type di person
answers and act like di browser: e load di page, den e post di form wit
di page own `Origin`. No real browser go open. Di tests dey prove say:

- `test_http_open_connect_and_retry`: once dem hide ports and link IDs, di
  Java and Python transcripts dey identical. Both show consent, one early
  retry, di browser step, and den `complete:`.
- `test_http_decline`: identical transcripts wey end wit `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identical transcripts; one
  answer wey e no recognize dey cancel and neva open di browser.
- `test_stdio_open_connect_and_retry`: identical transcripts over STDIO, wit
  di `local-process` sign-in.
- `test_unknown_result_type_is_invalid_not_complete`: one proxy dey change di
  final `resultType` go `mystery`, and di Java client dey fail instead of
  printing result.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: one proxy dey remove
  di final `resultType`, and di Java client dey accept di result as complete.
  See [Wetín di Java SDK dey do and no dey do for here](#what-the-java-sdk-does-and-doesnt-do-here).

Di JUnit tests inside `UrlClientTest` dey check URL inspection, control character escaping
and look-alike characters, consent, and say e no open one link twice.

## Exercise steps and evidence

Na these six steps dey make up di lesson Java parity exercise.

1. **Advertise `elicitation.url` for each request.** Di client dey register only
   one URL handler wit `ToolSpec.urlElicitation`, and di SDK dey build each
   request client capabilities from di handlers wey dem register. `url_server.py`
   dey reject request wey no get `elicitation.url` wit `-32021` before e create
   one link, so di first call and di early retry both dey prove am.
2. **Show di server, full URL, and host, den ask.** See
   `UrlModeUser.consent`; di transcripts dey match di Python client own.
3. **Open only after `open`.** Only `open` dey call `java.awt.Desktop.browse` (or
   dey print di URL wit `--no-browser`). Di client no get any code path wey dey send
   request to di URL. `onlyOpenStartsTheBrowser` dey check di consent rule.
4. **Retry di original call.** Each `callOnce()` dey send one new JSON-RPC request
   wit new ID. Di retry dey keep di same arguments, di exact `requestState`,
   and `inputResponses.connect`. Di server dey accept di sealed state wey e
   bind to di caller and arguments, and e complete am.
5. **Reject unknown `resultType`.** Di SDK dey do dis, as
   `test_unknown_result_type_is_invalid_not_complete` dey show. One missing
   `resultType` na one known gap, wey dem explain next.
6. **Print di same lines as di Python client.** Di four transcript tests
   dey compare di full output, including di `complete:` and `error: decline:` lines.

## Wetín di Java SDK dey do and no dey do for here

- **E dey:** `ToolSpec.callOnce()` dey return either one `CallToolResult` or one
  `InputRequiredResult`, so di client dey run di rounds by itself and print each
  `input_required` line, just like di Python client. `call()` go run di rounds
  for you through di handler wey dem register; see
  [Run Di Rounds By Yourself](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **E dey:** Each request dey declare only di elicitation modes wey get one
  handler. Dis client dey declare URL mode only. Di Python client dey declare form
  and URL together, because its SDK dey advertise both for one callback.
- **E no dey:** reject one missing `resultType`. From 2026-07-28, one result
  dey include `resultType`, and di client dey treat one missing value as `complete` only
  for servers wey dey use older revisions. Java SDK 2.2.0 dey decode one missing value as
  `complete` for every server, and di decoded records no dey tell whether e
  no dey there, so dis client no fit add di check. `url_client.py` dey reject am.
- **E different by design:** When you reach di end of di terminal input, e count as `cancel`.
  Di Python client dey stop wit one `EOFError`.
- **E different by design:** Di client dey parse URLs wit `java.net.URI`, wey
  strict pass Python `urlsplit`. E dey cancel any URL wey `URI` no fit parse.
  E dey read di host from di raw authority, so even non-ASCII hosts go get di
  Punycode warning.
- **UNVERIFIED:** Opening real browser wit `Desktop.browse`. Di automated
  checks dey use `--no-browser`, so no browser dey start.
- **No dey cover:** One Java URL-mode server, form mode, Tasks, and other
  extensions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
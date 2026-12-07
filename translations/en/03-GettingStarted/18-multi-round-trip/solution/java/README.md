# URL-mode elicitation client in Java

> This lesson targets [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

This is a Java port of `url_client.py`, the client from the lesson's
[URL-mode lab](../../README.md#run-the-url-mode-lab). It uses only the modern
API (`io.modelcontextprotocol.modern`) of the official
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
and talks to the Python `url_server.py`. There's no Java server for this lab.

The client shows the server name, the full URL, and the destination host, then
asks before it opens anything. It never sends a request to the URL itself, and
it learns the outcome only by retrying the original `tools/call`.

## Prerequisites

- Temurin JDK 25 (checked with 25.0.5.1+2) and Maven 3.9.x.
- The [Python solution](../python/README.md) environment, which runs
  `url_server.py` and the parity check.

## Build and test

In `solution/java`:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` and
`BUILD SUCCESS`. The build writes `target/url-client.jar`.

## Run

Over STDIO, the client starts `../python/url_server.py` with `python` from
your `PATH`. Activate the Python environment, then in `solution/java`:

```powershell
java -jar target/url-client.jar
```

Add `--python <path>` to use another interpreter, `--no-browser` to print the
URL instead of opening a browser, or `--city` to change the city.

Type `open`. Your default browser opens the page. Sign in as `local-process`,
enter a made-up key such as `demo-key-12345`, and select **Connect**. Return to
the terminal and press Enter.

For HTTP, start the server in `solution/python` with its environment active:

```powershell
python -W error url_server.py --http
```

Then, in another terminal in `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

The client sends `Bearer local-alice`, so sign in to the page as `local-alice`.
This run used `--no-browser`, and Enter was pressed once before the browser
step was finished. The port and link ID differ on each run:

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

Restart the server, run the client again, and type `decline` to see a clear
non-success:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Verify parity with the Python client

With the Python environment active, in `solution/java`, after the build:

```powershell
python -W error parity_check.py
```

Expect `Ran 6 tests` and `OK`. Each scenario starts a fresh `url_server.py`,
because the server remembers a connected key. The script types the person's
answers and acts as the browser: it loads the page, then posts the form with
the page's own `Origin`. No real browser opens. The tests prove:

- `test_http_open_connect_and_retry`: once ports and link IDs are masked, the
  Java and Python transcripts are identical. Both show consent, an early
  retry, the browser step, and then `complete:`.
- `test_http_decline`: identical transcripts that end with `error: decline:`.
- `test_http_unrecognized_answer_cancels`: identical transcripts; an
  unrecognized answer cancels and never opens the browser.
- `test_stdio_open_connect_and_retry`: identical transcripts over STDIO, with
  the `local-process` sign-in.
- `test_unknown_result_type_is_invalid_not_complete`: a proxy changes the
  final `resultType` to `mystery`, and the Java client fails instead of
  printing a result.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: a proxy removes
  the final `resultType`, and the Java client accepts the result as complete.
  See [What the Java SDK does and doesn't do here](#what-the-java-sdk-does-and-doesnt-do-here).

The JUnit tests in `UrlClientTest` cover URL inspection, escaping of control
and look-alike characters, consent, and not opening a link twice.

## Exercise steps and evidence

These are the six steps of the lesson's Java parity exercise.

1. **Advertise `elicitation.url` on each request.** The client registers only
   a URL handler with `ToolSpec.urlElicitation`, and the SDK builds each
   request's client capabilities from the registered handlers. `url_server.py`
   refuses a request without `elicitation.url` with `-32021` before it creates
   a link, so the first call and the early retry both prove it.
2. **Show the server, full URL, and host, then ask.** See
   `UrlModeUser.consent`; the transcripts match the Python client's.
3. **Open only after `open`.** Only `open` calls `java.awt.Desktop.browse` (or
   prints the URL with `--no-browser`). The client has no code path that sends
   a request to the URL. `onlyOpenStartsTheBrowser` checks the consent rule.
4. **Retry the original call.** Each `callOnce()` sends a new JSON-RPC request
   with a new ID. The retry keeps the same arguments, the exact `requestState`,
   and `inputResponses.connect`. The server accepts the sealed state, which it
   binds to the caller and arguments, and completes.
5. **Reject an unknown `resultType`.** The SDK does this, as
   `test_unknown_result_type_is_invalid_not_complete` shows. An absent
   `resultType` is a known gap, described next.
6. **Print the same lines as the Python client.** The four transcript tests
   compare full output, including the `complete:` and `error: decline:` lines.

## What the Java SDK does and doesn't do here

- **Does:** `ToolSpec.callOnce()` returns either a `CallToolResult` or an
  `InputRequiredResult`, so the client runs the rounds itself and prints each
  `input_required` line, like the Python client. `call()` would run the rounds
  for you through the registered handler; see
  [Running the Rounds Yourself](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Does:** Each request declares only the elicitation modes that have a
  handler. This client declares URL mode only. The Python client declares form
  and URL together, because its SDK advertises both for one callback.
- **Doesn't:** Reject an absent `resultType`. From 2026-07-28, a result
  includes `resultType`, and a client treats an absent value as `complete` only
  for servers on earlier revisions. Java SDK 2.2.0 decodes an absent value as
  `complete` for every server, and the decoded records don't say whether it
  was absent, so this client can't add the check. `url_client.py` rejects it.
- **Different by design:** End of input on the terminal counts as `cancel`.
  The Python client stops with an `EOFError`.
- **Different by design:** The client parses URLs with `java.net.URI`, which
  is stricter than Python's `urlsplit`. It cancels a URL that `URI` can't parse.
  It reads the host from the raw authority, so non-ASCII hosts still get the
  Punycode warning.
- **UNVERIFIED:** Opening a real browser with `Desktop.browse`. The automated
  checks use `--no-browser`, so no browser starts.
- **Not covered:** A Java URL-mode server, form mode, Tasks, and other
  extensions.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
This document has been translated using AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). While we strive for accuracy, please be aware that automated translations may contain errors or inaccuracies. The original document in its native language should be considered the authoritative source. For critical information, professional human translation is recommended. We are not liable for any misunderstandings or misinterpretations arising from the use of this translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
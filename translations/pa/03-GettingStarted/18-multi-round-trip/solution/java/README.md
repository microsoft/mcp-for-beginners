# Java ਵਿੱਚ URL-mode elicitation ਕਲਾਇੰਟ

> ਇਹ ਪਾਠ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ਇਹ Java ਪੋਰਟ ਹੈ `url_client.py`, ਇਸ ਪਾਠ ਦੇ
[URL-mode ਲੈਬ](../../README.md#run-the-url-mode-lab)ਦੇ ਕਲਾਇੰਟ ਦਾ। ਇਹ ਸਿਰਫ਼ ਆਧੁਨਿਕ
API (`io.modelcontextprotocol.modern`) ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ, ਜੋ ਅਧਿਕਾਰਤ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ਤੋਂ ਹੈ ਅਤੇ Python ਨਾਲ ਗੱਲ ਕਰਦਾ ਹੈ `url_server.py`। ਇਸ ਲੈਬ ਲਈ ਕੋਈ Java ਸਰਵਰ ਨਹੀਂ ਹੈ।

ਕਲਾਇੰਟ ਸਰਵਰ ਦਾ ਨਾਮ, ਪੂਰਾ URL ਅਤੇ ਮੰਜ਼ਿਲ ਹੋਸਟ ਦਿਖਾਉਂਦਾ ਹੈ, ਫਿਰ
ਕੁਝ ਵੀ ਖੋਲ੍ਹਣ ਤੋਂ ਪਹਿਲਾਂ ਪੁੱਛਦਾ ਹੈ। ਇਹ ਕਦੇ ਵੀ URL ਨੂੰ ਬੇਨਤੀ ਨਹੀਂ ਭੇਜਦਾ, ਅਤੇ
ਨਤੀਜਾ ਸਿਰਫ਼ ਮੂਲ `tools/call`.

## ਪੂਰਵ-ਲੋੜਾਂ

- Temurin JDK 25 (25.0.5.1+2 ਨਾਲ ਜਾਂਚਿਆ ਗਿਆ) ਅਤੇ Maven 3.9.x।
- ਇਹ [Python ਹੱਲ](../python/README.md) ਵਾਤਾਵਰਣ, ਜੋ ਚਲਾਉਂਦਾ ਹੈ
  `url_server.py` ਅਤੇ ਸਮਾਨਤਾ ਜਾਂਚ।

## ਬਿਲਡ ਅਤੇ ਜਾਂਚ

ਵਿੱਚ `solution/java`:

```powershell
mvn -B -ntp verify
```

ਇਹ ਉਮੀਦ ਕਰੋ `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ਅਤੇ
`BUILD SUCCESS`। ਬਿਲਡ ਇਹ ਲਿਖਦਾ ਹੈ `target/url-client.jar`.

## ਚਲਾਓ

STDIO ਉੱਤੇ, ਕਲਾਇੰਟ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ `../python/url_server.py` ਦੇ ਨਾਲ `python` ਵਿੱਚੋਂ
ਆਪਣੇ `PATH`। Python ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਕਰੋ, ਫਿਰ `solution/java`:

```powershell
java -jar target/url-client.jar
```

ਜੋੜੋ `--python <path>` ਕਿਸੇ ਹੋਰ ਇੰਟਰਪ੍ਰੀਟਰ ਦੀ ਵਰਤੋਂ ਕਰਨ ਲਈ, `--no-browser` URL ਛਾਪਣ ਲਈ
ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਣ ਦੀ ਬਜਾਏ, ਜਾਂ `--city` ਸ਼ਹਿਰ ਬਦਲਣ ਲਈ।

ਟਾਈਪ ਕਰੋ `open`। ਤੁਹਾਡਾ ਮੂਲ ਬ੍ਰਾਊਜ਼ਰ ਸਫ਼ਾ ਖੋਲ੍ਹਦਾ ਹੈ। ਇਸ ਤਰ੍ਹਾਂ ਸਾਈਨ ਇਨ ਕਰੋ `local-process`,
ਕੋਈ ਮਨਘੜਤ ਕੁੰਜੀ ਦਾਖ਼ਲ ਕਰੋ, ਜਿਵੇਂ `demo-key-12345`, ਅਤੇ ਚੁਣੋ **ਕਨੈਕਟ ਕਰੋ**. ਵਾਪਸ ਜਾਓ
ਟਰਮੀਨਲ ਵਿੱਚ ਅਤੇ Enter ਦਬਾਓ।

HTTP ਲਈ, ਸਰਵਰ ਸ਼ੁਰੂ ਕਰੋ `solution/python` ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਹੋਣ ਦੇ ਨਾਲ:

```powershell
python -W error url_server.py --http
```

ਫਿਰ, ਕਿਸੇ ਹੋਰ ਟਰਮੀਨਲ ਵਿੱਚ `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ਕਲਾਇੰਟ ਭੇਜਦਾ ਹੈ `Bearer local-alice`, ਇਸ ਲਈ ਸਫ਼ੇ ਉੱਤੇ ਇਸ ਤਰ੍ਹਾਂ ਸਾਈਨ ਇਨ ਕਰੋ `local-alice`.
ਇਸ ਵਾਰ ਵਰਤਿਆ ਗਿਆ `--no-browser`, ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ
ਦਾ ਪੜਾਅ ਪੂਰਾ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ Enter ਇੱਕ ਵਾਰ ਦਬਾਇਆ ਗਿਆ ਸੀ। ਹਰ ਵਾਰ ਪੋਰਟ ਅਤੇ ਲਿੰਕ ID ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ:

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

ਸਰਵਰ ਮੁੜ ਚਾਲੂ ਕਰੋ, ਕਲਾਇੰਟ ਦੁਬਾਰਾ ਚਲਾਓ ਅਤੇ ਟਾਈਪ ਕਰੋ `decline` ਇੱਕ ਸਪਸ਼ਟ
ਗੈਰ-ਸਫਲਤਾ ਵੇਖਣ ਲਈ:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python ਕਲਾਇੰਟ ਨਾਲ ਸਮਾਨਤਾ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ

Python ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਹੋਣ ਦੇ ਨਾਲ, `solution/java`ਵਿੱਚ, ਬਿਲਡ ਤੋਂ ਬਾਅਦ:

```powershell
python -W error parity_check.py
```

ਇਹ ਉਮੀਦ ਕਰੋ `Ran 6 tests` ਅਤੇ `OK`। ਹਰ ਦ੍ਰਿਸ਼ ਇੱਕ ਨਵਾਂ `url_server.py`,
ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਸਰਵਰ ਜੁੜੀ ਹੋਈ ਕੁੰਜੀ ਨੂੰ ਯਾਦ ਰੱਖਦਾ ਹੈ। ਸਕ੍ਰਿਪਟ ਵਿਅਕਤੀ ਦੇ
ਜਵਾਬ ਟਾਈਪ ਕਰਦੀ ਹੈ ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ ਵਾਂਗ ਕੰਮ ਕਰਦੀ ਹੈ: ਇਹ ਸਫ਼ਾ ਲੋਡ ਕਰਦੀ ਹੈ, ਫਿਰ ਫਾਰਮ ਨੂੰ ਉਸੇ ਸਫ਼ੇ ਦੇ
ਨਾਲ ਪੋਸਟ ਕਰਦੀ ਹੈ `Origin`। ਕੋਈ ਅਸਲੀ ਬ੍ਰਾਊਜ਼ਰ ਨਹੀਂ ਖੁੱਲ੍ਹਦਾ। ਜਾਂਚਾਂ ਇਹ ਸਾਬਤ ਕਰਦੀਆਂ ਹਨ:

- `test_http_open_connect_and_retry`: ਪੋਰਟਾਂ ਅਤੇ ਲਿੰਕ ID ਨੂੰ ਓਹਲੇ ਕਰਨ ਤੋਂ ਬਾਅਦ,
  Java ਅਤੇ Python ਦੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਇਕੋ ਜਿਹੇ ਹਨ। ਦੋਵੇਂ ਸਹਿਮਤੀ, ਸ਼ੁਰੂਆਤੀ
  ਮੁੜ-ਕੋਸ਼ਿਸ਼, ਬ੍ਰਾਊਜ਼ਰ ਪੜਾਅ ਅਤੇ ਫਿਰ `complete:`.
- `test_http_decline`: ਇਕੋ ਜਿਹੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਜੋ ਇੱਥੇ ਖ਼ਤਮ ਹੁੰਦੇ ਹਨ `error: decline:`.
- `test_http_unrecognized_answer_cancels`: ਇਕੋ ਜਿਹੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ; ਇੱਕ
  ਅਣਪਛਾਤਾ ਜਵਾਬ ਰੱਦ ਕਰਦਾ ਹੈ ਅਤੇ ਬ੍ਰਾਊਜ਼ਰ ਕਦੇ ਨਹੀਂ ਖੋਲ੍ਹਦਾ।
- `test_stdio_open_connect_and_retry`: STDIO ਉੱਤੇ ਇਕੋ ਜਿਹੇ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ, ਜਿਨ੍ਹਾਂ ਵਿੱਚ
  ਦਾ `local-process` ਸਾਈਨ-ਇਨ।
- `test_unknown_result_type_is_invalid_not_complete`: ਇੱਕ ਪ੍ਰੌਕਸੀ
  ਅੰਤਿਮ `resultType` ਨੂੰ `mystery`ਵਿੱਚ ਬਦਲਦੀ ਹੈ, ਅਤੇ Java ਕਲਾਇੰਟ
  ਨਤੀਜਾ ਛਾਪਣ ਦੀ ਬਜਾਏ ਅਸਫਲ ਹੋ ਜਾਂਦਾ ਹੈ।
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ਇੱਕ ਪ੍ਰੌਕਸੀ
  ਅੰਤਿਮ `resultType`ਨੂੰ ਹਟਾਉਂਦੀ ਹੈ, ਅਤੇ Java ਕਲਾਇੰਟ ਨਤੀਜੇ ਨੂੰ ਪੂਰਾ ਮੰਨ ਲੈਂਦਾ ਹੈ।
  ਵੇਖੋ [ਇੱਥੇ Java SDK ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕੀ ਨਹੀਂ](#what-the-java-sdk-does-and-doesnt-do-here).

ਵਿੱਚ JUnit ਜਾਂਚਾਂ `UrlClientTest` ਕੰਟਰੋਲ ਅੱਖਰਾਂ
ਅਤੇ ਮਿਲਦੇ-ਜੁਲਦੇ ਅੱਖਰਾਂ ਦੀ ਜਾਂਚ, ਸਹਿਮਤੀ ਅਤੇ ਲਿੰਕ ਨੂੰ ਦੋ ਵਾਰ ਨਾ ਖੋਲ੍ਹਣ ਦੀ ਜਾਂਚ ਕਰਦੀਆਂ ਹਨ।

## ਅਭਿਆਸ ਦੇ ਪੜਾਅ ਅਤੇ ਸਬੂਤ

ਇਹ ਪਾਠ ਦੇ Java ਸਮਾਨਤਾ ਅਭਿਆਸ ਦੇ ਛੇ ਪੜਾਅ ਹਨ।

1. **ਇਸ਼ਤਿਹਾਰ ਦਿਓ `elicitation.url` ਹਰ ਬੇਨਤੀ ਉੱਤੇ.** ਕਲਾਇੰਟ ਸਿਰਫ਼
   ਇੱਕ URL ਹੈਂਡਲਰ ਰਜਿਸਟਰ ਕਰਦਾ ਹੈ `ToolSpec.urlElicitation`ਨਾਲ, ਅਤੇ SDK ਰਜਿਸਟਰ ਕੀਤੇ ਹੈਂਡਲਰਾਂ ਤੋਂ ਹਰ
   ਬੇਨਤੀ ਦੀਆਂ ਕਲਾਇੰਟ ਸਮਰੱਥਾਵਾਂ ਬਣਾਉਂਦਾ ਹੈ। `url_server.py`
   ਬੇਨਤੀ ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ, ਜੇ ਉਸ ਵਿੱਚ `elicitation.url` ਨਾਲ `-32021` ਲਿੰਕ ਬਣਾਉਣ ਤੋਂ ਪਹਿਲਾਂ
   ਨਾ ਹੋਵੇ, ਇਸ ਲਈ ਪਹਿਲੀ ਕਾਲ ਅਤੇ ਸ਼ੁਰੂਆਤੀ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਦੋਵੇਂ ਇਸ ਗੱਲ ਦਾ ਸਬੂਤ ਦਿੰਦੇ ਹਨ।
2. **ਸਰਵਰ, ਪੂਰਾ URL ਅਤੇ ਹੋਸਟ ਦਿਖਾਓ, ਫਿਰ ਪੁੱਛੋ.** ਵੇਖੋ
   `UrlModeUser.consent`; ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ Python ਕਲਾਇੰਟ ਵਾਲਿਆਂ ਨਾਲ ਮੇਲ ਖਾਂਦੇ ਹਨ।
3. **ਤੋਂ ਬਾਅਦ ਹੀ ਖੋਲ੍ਹੋ `open`.** ਸਿਰਫ਼ `open` ਕਾਲਾਂ ਕਰਦਾ ਹੈ `java.awt.Desktop.browse` (ਜਾਂ
   URL ਨੂੰ ਇਸ ਨਾਲ ਛਾਪਦਾ ਹੈ `--no-browser`)। ਕਲਾਇੰਟ ਵਿੱਚ ਅਜਿਹਾ ਕੋਈ ਕੋਡ ਰਸਤਾ ਨਹੀਂ ਜੋ
   URL ਨੂੰ ਬੇਨਤੀ ਭੇਜੇ। `onlyOpenStartsTheBrowser` ਸਹਿਮਤੀ ਦੇ ਨਿਯਮ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ।
4. **ਮੂਲ ਕਾਲ ਦੀ ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਕਰੋ.** ਹਰ `callOnce()` ਇੱਕ ਨਵੀਂ JSON-RPC ਬੇਨਤੀ ਭੇਜਦਾ ਹੈ
   ਨਵੀਂ ID ਨਾਲ। ਮੁੜ-ਕੋਸ਼ਿਸ਼ ਵਿੱਚ ਉਹੀ ਆਰਗੂਮੈਂਟ, ਬਿਲਕੁਲ ਉਹੀ `requestState`,
   ਅਤੇ `inputResponses.connect`ਰਹਿੰਦੇ ਹਨ। ਸਰਵਰ ਸੀਲ ਕੀਤੀ ਸਥਿਤੀ ਨੂੰ ਸਵੀਕਾਰ ਕਰਦਾ ਹੈ, ਜਿਸਨੂੰ ਇਹ
   ਕਾਲ ਕਰਨ ਵਾਲੇ ਅਤੇ ਆਰਗੂਮੈਂਟਾਂ ਨਾਲ ਜੋੜਦਾ ਹੈ, ਅਤੇ ਕੰਮ ਪੂਰਾ ਕਰਦਾ ਹੈ।
5. **ਅਣਜਾਣ `resultType`.** ਨੂੰ ਰੱਦ ਕਰੋ
   `test_unknown_result_type_is_invalid_not_complete` SDK ਇਹ ਕਰਦਾ ਹੈ, ਜਿਵੇਂ
   `resultType` ਦਿਖਾਉਂਦਾ ਹੈ। ਗੈਰ-ਮੌਜੂਦ
6. **ਇੱਕ ਜਾਣੀ-ਪਛਾਣੀ ਕਮੀ ਹੈ, ਜਿਸਦਾ ਵਰਣਨ ਅੱਗੇ ਹੈ।.** Python ਕਲਾਇੰਟ ਵਾਲੀਆਂ ਹੀ ਲਾਈਨਾਂ ਛਾਪੋ
   ਚਾਰ ਟ੍ਰਾਂਸਕ੍ਰਿਪਟ ਜਾਂਚਾਂ `complete:` ਪੂਰੇ ਆਉਟਪੁੱਟ ਦੀ ਤੁਲਨਾ ਕਰਦੀਆਂ ਹਨ, ਜਿਸ ਵਿੱਚ `error: decline:` ਅਤੇ

## ਲਾਈਨਾਂ ਸ਼ਾਮਲ ਹਨ।

- **ਇੱਥੇ Java SDK ਕੀ ਕਰਦਾ ਹੈ ਅਤੇ ਕੀ ਨਹੀਂ:** `ToolSpec.callOnce()` ਕੀ ਇਹ `CallToolResult` ਜਾਂ
  `InputRequiredResult`ਵਾਪਸ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਕਲਾਇੰਟ ਖੁਦ ਰਾਊਂਡ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਹਰ
  `input_required` ਲਾਈਨ ਛਾਪਦਾ ਹੈ, Python ਕਲਾਇੰਟ ਵਾਂਗ। `call()` ਰਾਊਂਡ ਚਲਾਉਂਦਾ
  ਤੁਹਾਡੇ ਲਈ ਰਜਿਸਟਰ ਕੀਤੇ ਹੈਂਡਲਰ ਰਾਹੀਂ; ਵੇਖੋ
  [ਰਾਊਂਡ ਖੁਦ ਚਲਾਉਣਾ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ਕੀ ਇਹ:** ਹਰ ਬੇਨਤੀ ਵਿੱਚ ਸਿਰਫ਼ ਉਹੀ elicitation ਮੋਡ ਦਰਜ ਕਰਦਾ ਹੈ ਜਿਸਦਾ
  ਹੈਂਡਲਰ ਮੌਜੂਦ ਹੋਵੇ। ਇਹ ਕਲਾਇੰਟ ਸਿਰਫ਼ URL ਮੋਡ ਦਰਜ ਕਰਦਾ ਹੈ। Python ਕਲਾਇੰਟ ਫਾਰਮ
  ਅਤੇ URL ਦੋਵੇਂ ਦਰਜ ਕਰਦਾ ਹੈ, ਕਿਉਂਕਿ ਇਸਦਾ SDK ਇੱਕੋ callback ਲਈ ਦੋਵੇਂ ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿੰਦਾ ਹੈ।
- **ਨਹੀਂ ਕਰਦਾ:** ਗੈਰ-ਮੌਜੂਦ `resultType`ਨੂੰ ਰੱਦ। 2026-07-28 ਤੋਂ, ਨਤੀਜੇ ਵਿੱਚ
  ਸ਼ਾਮਲ ਹੁੰਦਾ ਹੈ `resultType`, ਅਤੇ ਕਲਾਇੰਟ ਗੈਰ-ਮੌਜੂਦ ਮੁੱਲ ਨੂੰ `complete` ਸਿਰਫ਼
  ਪੁਰਾਣੇ ਸੰਸਕਰਣਾਂ ਵਾਲੇ ਸਰਵਰਾਂ ਲਈ ਮੰਨਦਾ ਹੈ। Java SDK 2.2.0 ਗੈਰ-ਮੌਜੂਦ ਮੁੱਲ ਨੂੰ
  `complete` ਹਰ ਸਰਵਰ ਲਈ ਡੀਕੋਡ ਕਰਦਾ ਹੈ, ਅਤੇ ਡੀਕੋਡ ਕੀਤੇ ਰਿਕਾਰਡ ਇਹ ਨਹੀਂ ਦੱਸਦੇ ਕਿ ਇਹ
  ਗੈਰ-ਮੌਜੂਦ ਸੀ, ਇਸ ਲਈ ਇਹ ਕਲਾਇੰਟ ਜਾਂਚ ਸ਼ਾਮਲ ਨਹੀਂ ਕਰ ਸਕਦਾ। `url_client.py` ਇਸਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ।
- **ਡਿਜ਼ਾਇਨ ਮੁਤਾਬਕ ਵੱਖਰਾ:** ਟਰਮੀਨਲ ਵਿੱਚ ਇਨਪੁੱਟ ਦਾ ਅੰਤ ਹੋਣਾ `cancel`.
  ਦੇ ਬਰਾਬਰ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ। Python ਕਲਾਇੰਟ ਇੱਕ `EOFError`.
- **ਨਾਲ ਰੁਕਦਾ ਹੈ:** ਡਿਜ਼ਾਇਨ ਮੁਤਾਬਕ ਵੱਖਰਾ `java.net.URI`ਕਲਾਇੰਟ URL ਪਾਰਸ ਕਰਦਾ ਹੈ
  , ਜੋ `urlsplit`Python ਦੇ `URI` ਨਾਲੋਂ ਵਧੇਰੇ ਸਖ਼ਤ ਹੈ। ਇਹ ਉਸ URL ਨੂੰ ਰੱਦ ਕਰਦਾ ਹੈ ਜੋ
  ਪਾਰਸ ਨਾ ਹੋ ਸਕੇ।
  ਇਹ ਹੋਸਟ ਨੂੰ ਕੱਚੇ authority ਹਿੱਸੇ ਤੋਂ ਪੜ੍ਹਦਾ ਹੈ, ਇਸ ਲਈ ਗੈਰ-ASCII ਹੋਸਟਾਂ ਲਈ ਵੀ
- **Punycode ਚੇਤਾਵਨੀ ਮਿਲਦੀ ਹੈ।:** ਪੁਸ਼ਟੀ ਨਹੀਂ ਕੀਤੀ ਗਈ `Desktop.browse`ਇੱਕ ਅਸਲੀ ਬ੍ਰਾਊਜ਼ਰ ਖੋਲ੍ਹਣਾ
  ਨਾਲ। ਸਵੈਚਾਲਿਤ `--no-browser`ਜਾਂਚਾਂ ਵਰਤਦੀਆਂ ਹਨ
- **, ਇਸ ਲਈ ਕੋਈ ਬ੍ਰਾਊਜ਼ਰ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦਾ।:** ਕਵਰ ਨਹੀਂ ਕੀਤਾ
  Java URL-mode ਸਰਵਰ, form mode, Tasks ਅਤੇ ਹੋਰ extensions।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
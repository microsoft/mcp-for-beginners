# Java ನಲ್ಲಿನ URL-mode elicitation ಕ್ಲೈಂಟ್

> ಈ ಪಾಠವು [MCP specification 2026-07-28 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸುತ್ತದೆ](https://modelcontextprotocol.io/specification/2026-07-28).

ಇದು `url_client.py`, ಪಾಠದ
[URL-mode ಪ್ರಯೋಗದ](../../README.md#run-the-url-mode-lab). ಇದು ಆಧುನಿಕ
API (`io.modelcontextprotocol.modern`) ಅಧಿಕೃತ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ಮತ್ತು Python `url_server.py`ಜೊತೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ. ಈ ಪ್ರಯೋಗಕ್ಕೆ Java ಸರ್ವರ್ ಇಲ್ಲ.

ಕ್ಲೈಂಟ್ ಸರ್ವರ್ ಹೆಸರು, ಪೂರ್ಣ URL ಮತ್ತು ಗುರಿ ಹೋಸ್ಟ್ ಅನ್ನು ತೋರಿಸಿ, ನಂತರ
ಏನನ್ನಾದರೂ ತೆರೆಯುವ ಮೊದಲು ಅನುಮತಿ ಕೇಳುತ್ತದೆ. ಅದು URL ಗೆ ಎಂದಿಗೂ ನೇರವಾಗಿ ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುವುದಿಲ್ಲ; ಫಲಿತಾಂಶವನ್ನು ಅದು ಮೂಲ
ಅನ್ನು ಮರುಪ್ರಯತ್ನಿಸುವ ಮೂಲಕವೇ ತಿಳಿದುಕೊಳ್ಳುತ್ತದೆ `tools/call`.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Temurin JDK 25 (25.0.5.1+2 ಆವೃತ್ತಿಯೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ) ಮತ್ತು Maven 3.9.x.
- ಇದರ [Python ಪರಿಹಾರದ](../python/README.md) ಪರಿಸರವು
  `url_server.py` ಮತ್ತು ಸಮಾನತೆಯ ಪರಿಶೀಲನೆಯನ್ನು ನಡೆಸುತ್ತದೆ.

## ನಿರ್ಮಿಸಿ ಮತ್ತು ಪರೀಕ್ಷಿಸಿ

ನಲ್ಲಿ `solution/java`:

```powershell
mvn -B -ntp verify
```

ನಿರೀಕ್ಷಿಸಿ `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ಮತ್ತು
`BUILD SUCCESS`. ನಿರ್ಮಾಣವು `target/url-client.jar`.

## ಚಲಾಯಿಸಿ

STDIO ಮೂಲಕ, ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸುವುದು `../python/url_server.py` ಜೊತೆ `python` ನಿಂದ
ನಿಮ್ಮ `PATH`ನಲ್ಲಿ. Python ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ, ನಂತರ `solution/java`:

```powershell
java -jar target/url-client.jar
```

ಬೇರೆ ಇಂಟರ್ಪ್ರಿಟರ್ ಬಳಸಲು `--python <path>` ಸೇರಿಸಿ, `--no-browser` ಮುದ್ರಿಸಲು
ಬ್ರೌಸರ್ ತೆರೆಯುವ ಬದಲು URL ಅನ್ನು, ಅಥವಾ `--city` ನಗರವನ್ನು ಬದಲಾಯಿಸಲು.

ಟೈಪ್ ಮಾಡಿ `open`. ನಿಮ್ಮ ಡೀಫಾಲ್ಟ್ ಬ್ರೌಸರ್ ಪುಟವನ್ನು ತೆರೆಯುತ್ತದೆ. ಹೀಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-process`,
ಕಲ್ಪಿತ ಕೀ ಅನ್ನು ನಮೂದಿಸಿ; ಉದಾಹರಣೆಗೆ `demo-key-12345`, ಮತ್ತು ಆಯ್ಕೆಮಾಡಿ **ಸಂಪರ್ಕಿಸು**. ಗೆ ಹಿಂತಿರುಗಿ
ಟರ್ಮಿನಲ್‌ಗೆ ಹೋಗಿ Enter ಒತ್ತಿ.

HTTP ಗಾಗಿ, ಸರ್ವರ್ ಅನ್ನು `solution/python` ನಲ್ಲಿ ಅದರ ಪರಿಸರ ಸಕ್ರಿಯವಾಗಿರುವಾಗ ಪ್ರಾರಂಭಿಸಿ:

```powershell
python -W error url_server.py --http
```

ನಂತರ, ಇನ್ನೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವುದು `Bearer local-alice`, ಆದ್ದರಿಂದ ಪುಟಕ್ಕೆ ಹೀಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-alice`.
ಈ ಚಾಲನೆಯಲ್ಲಿ ಬಳಸಿದ್ದು `--no-browser`, ಮತ್ತು ಬ್ರೌಸರ್
ಹಂತ ಮುಗಿಯುವ ಮೊದಲು Enter ಅನ್ನು ಒಮ್ಮೆ ಒತ್ತಲಾಯಿತು. ಪ್ರತಿ ಚಾಲನೆಯಲ್ಲೂ ಪೋರ್ಟ್ ಮತ್ತು ಲಿಂಕ್ ID ಬದಲಾಗುತ್ತವೆ:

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

ಸರ್ವರ್ ಅನ್ನು ಮರುಪ್ರಾರಂಭಿಸಿ, ಕ್ಲೈಂಟ್ ಅನ್ನು ಮತ್ತೆ ಚಲಾಯಿಸಿ, ಮತ್ತು ಟೈಪ್ ಮಾಡಿ `decline` ಸ್ಪಷ್ಟವಾದ
ಯಶಸ್ವಿಯಲ್ಲದ ಫಲಿತಾಂಶವನ್ನು ನೋಡಲು:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ ಸಮಾನತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Python ಪರಿಸರ ಸಕ್ರಿಯವಾಗಿರುವಾಗ, `solution/java`ನಲ್ಲಿ, ನಿರ್ಮಾಣದ ನಂತರ:

```powershell
python -W error parity_check.py
```

ನಿರೀಕ್ಷಿಸಿ `Ran 6 tests` ಮತ್ತು `OK`. ಪ್ರತಿಯೊಂದು ಸನ್ನಿವೇಶವೂ ಹೊಸ `url_server.py`,
ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಸರ್ವರ್ ಸಂಪರ್ಕಿತ ಕೀಯನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುತ್ತದೆ. ಸ್ಕ್ರಿಪ್ಟ್ ವ್ಯಕ್ತಿಯ
ಉತ್ತರಗಳನ್ನು ಟೈಪ್ ಮಾಡಿ ಬ್ರೌಸರ್‌ನಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ: ಅದು ಪುಟವನ್ನು ಲೋಡ್ ಮಾಡಿ, ನಂತರ ಫಾರ್ಮ್ ಅನ್ನು ಪುಟದ ಸ್ವಂತ
ಅನ್ನು ಬಳಸಿ ಪೋಸ್ಟ್ ಮಾಡುತ್ತದೆ `Origin`. ನಿಜವಾದ ಬ್ರೌಸರ್ ತೆರೆಯುವುದಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಇವುಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ:

- `test_http_open_connect_and_retry`: ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ಲಿಂಕ್ ID ಗಳನ್ನು ಮರೆಮಾಡಿದಾಗ,
  Java ಮತ್ತು Python ನ ಪ್ರತಿಲಿಪಿಗಳು ಒಂದೇ ಆಗಿರುತ್ತವೆ. ಎರಡೂ ಅನುಮತಿ, ಆರಂಭಿಕ
  ಮರುಪ್ರಯತ್ನ, ಬ್ರೌಸರ್ ಹಂತ, ನಂತರ `complete:`.
- `test_http_decline`: ಕೊನೆಯಲ್ಲಿ `error: decline:`.
- `test_http_unrecognized_answer_cancels`ಇರುವ ಒಂದೇ ರೀತಿಯ ಪ್ರತಿಲಿಪಿಗಳು
  ಗುರುತಿಸಲಾಗದ ಉತ್ತರವು ರದ್ದುಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಬ್ರೌಸರ್ ಅನ್ನು ಎಂದಿಗೂ ತೆರೆಯುವುದಿಲ್ಲ.
- `test_stdio_open_connect_and_retry`: STDIO ಮೂಲಕ ಒಂದೇ ರೀತಿಯ ಪ್ರತಿಲಿಪಿಗಳು;
  ಇದರ `local-process` ಸೈನ್-ಇನ್‌ನೊಂದಿಗೆ.
- `test_unknown_result_type_is_invalid_not_complete`: ಪ್ರಾಕ್ಸಿಯು
  ಅಂತಿಮ `resultType` ಅನ್ನು `mystery`ಗೆ ಬದಲಾಯಿಸುತ್ತದೆ; Java ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶವನ್ನು
  ಮುದ್ರಿಸುವ ಬದಲು ವಿಫಲವಾಗುತ್ತದೆ.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ಪ್ರಾಕ್ಸಿಯು
  ಅಂತಿಮ `resultType`ಅನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ; Java ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶವನ್ನು ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಸ್ವೀಕರಿಸುತ್ತದೆ.
  ನೋಡಿ [ಇಲ್ಲಿ Java SDK ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ](#what-the-java-sdk-does-and-doesnt-do-here).

ನಲ್ಲಿನ JUnit ಪರೀಕ್ಷೆಗಳು `UrlClientTest` ನಿಯಂತ್ರಣ ಮತ್ತು ಹೋಲುವ ಅಕ್ಷರಗಳ ತಪ್ಪಿಸಿಕೆ, ಅನುಮತಿ, ಮತ್ತು ಲಿಂಕ್ ಅನ್ನು ಎರಡು ಬಾರಿ ತೆರೆಯದಿರುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.
ಮತ್ತು ಹೋಲುವ ಅಕ್ಷರಗಳು, ಅನುಮತಿ, ಹಾಗೂ ಲಿಂಕ್ ಅನ್ನು ಎರಡು ಬಾರಿ ತೆರೆಯದಿರುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.

## ಅಭ್ಯಾಸದ ಹಂತಗಳು ಮತ್ತು ಸಾಕ್ಷ್ಯ

ಇವು ಪಾಠದ Java ಸಮಾನತಾ ಅಭ್ಯಾಸದ ಆರು ಹಂತಗಳು.

1. **ಪ್ರಕಟಿಸಿ `elicitation.url` ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ.** ಕ್ಲೈಂಟ್ ನೋಂದಾಯಿಸುವುದು
   ಒಂದು URL ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಮಾತ್ರ `ToolSpec.urlElicitation`ಜೊತೆಗೆ; ನೋಂದಾಯಿತ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ SDK ಪ್ರತಿ
   ವಿನಂತಿಯ ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ. `url_server.py`
   ಇಲ್ಲದ ವಿನಂತಿಯನ್ನು ನಿರಾಕರಿಸುತ್ತದೆ `elicitation.url` ಇದರೊಂದಿಗೆ `-32021` ಅದನ್ನು ರಚಿಸುವ ಮೊದಲು
   ಲಿಂಕ್, ಆದ್ದರಿಂದ ಮೊದಲ ಕರೆ ಮತ್ತು ಆರಂಭಿಕ ಮರುಪ್ರಯತ್ನ ಎರಡೂ ಇದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ.
2. **ಸರ್ವರ್, ಪೂರ್ಣ URL ಮತ್ತು ಹೋಸ್ಟ್ ತೋರಿಸಿ, ನಂತರ ಕೇಳಿ.** ನೋಡಿ
   `UrlModeUser.consent`; ಪ್ರತಿಲಿಪಿಗಳು Python ಕ್ಲೈಂಟ್‌ನ ಪ್ರತಿಲಿಪಿಗಳೊಂದಿಗೆ ಹೊಂದುತ್ತವೆ.
3. **ನಂತರ ಮಾತ್ರ ತೆರೆಯಿರಿ `open`.** ಮಾತ್ರ `open` ಕರೆ ಮಾಡುತ್ತದೆ `java.awt.Desktop.browse` (ಅಥವಾ
   URL ಅನ್ನು ಇದರೊಂದಿಗೆ ಮುದ್ರಿಸುತ್ತದೆ `--no-browser`). URL ಗೆ
   ವಿನಂತಿ ಕಳುಹಿಸುವ ಕೋಡ್ ಕ್ಲೈಂಟ್‌ನಲ್ಲಿಲ್ಲ. `onlyOpenStartsTheBrowser` ಅನುಮತಿಯ ನಿಯಮವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
4. **ಮೂಲ ಕರೆಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸಿ.** ಪ್ರತಿ `callOnce()` ಹೊಸ ID ಯೊಂದಿಗೆ ಹೊಸ JSON-RPC ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ
   ಹೊಸ ID ಯೊಂದಿಗೆ. ಮರುಪ್ರಯತ್ನವು ಅದೇ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು, ನಿಖರವಾದ `requestState`,
   ಮತ್ತು `inputResponses.connect`ಅನ್ನು ಉಳಿಸಿಕೊಳ್ಳುತ್ತದೆ. ಸರ್ವರ್ ಮುಚ್ಚಿದ ಸ್ಥಿತಿಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ; ಅದನ್ನು ಅದು
   ಕರೆ ಮಾಡುವವರು ಮತ್ತು ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೆ ಜೋಡಿಸಿ ಪೂರ್ಣಗೊಳಿಸುತ್ತದೆ.
5. **ಅಪರಿಚಿತ `resultType`.** ಅನ್ನು SDK ನಿರ್ವಹಿಸುತ್ತದೆ; ಇದನ್ನು
   `test_unknown_result_type_is_invalid_not_complete` ತೋರಿಸುತ್ತದೆ. ಇಲ್ಲದ
   `resultType` ಮುಂದೆ ವಿವರಿಸಿರುವ ತಿಳಿದಿರುವ ಕೊರತೆಯಾಗಿದೆ.
6. **Python ಕ್ಲೈಂಟ್‌ನಂತೆಯೇ ಸಾಲುಗಳನ್ನು ಮುದ್ರಿಸಿ.** ನಾಲ್ಕು ಪ್ರತಿಲಿಪಿ ಪರೀಕ್ಷೆಗಳು
   ಸೇರಿದಂತೆ ಪೂರ್ಣ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಹೋಲಿಸುತ್ತವೆ `complete:` ಮತ್ತು `error: decline:` ಸಾಲುಗಳನ್ನು.

## ಇಲ್ಲಿ Java SDK ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ

- **ಮಾಡುತ್ತದೆ:** `ToolSpec.callOnce()` ಯಾವುದಾದರೂ ಒಂದು `CallToolResult` ಅಥವಾ
  `InputRequiredResult`ಅನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಕ್ಲೈಂಟ್ ಸುತ್ತುಗಳನ್ನು ತಾನೇ ನಡೆಸಿ ಪ್ರತಿ
  `input_required` ಸಾಲನ್ನು Python ಕ್ಲೈಂಟ್‌ನಂತೆ ಮುದ್ರಿಸುತ್ತದೆ. `call()` ಸುತ್ತುಗಳನ್ನು ನಡೆಸುತ್ತದೆ
  ನೋಂದಾಯಿತ ಹ್ಯಾಂಡ್ಲರ್ ಮೂಲಕ ನಿಮ್ಮ ಪರವಾಗಿ; ನೋಡಿ
  [ಸುತ್ತುಗಳನ್ನು ನೀವೇ ನಡೆಸುವುದು](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ಮಾಡುತ್ತದೆ:** ಪ್ರತಿ ವಿನಂತಿಯು ಹ್ಯಾಂಡ್ಲರ್ ಹೊಂದಿರುವ elicitation ಮೋಡ್‌ಗಳನ್ನು ಮಾತ್ರ ಘೋಷಿಸುತ್ತದೆ. ಈ ಕ್ಲೈಂಟ್ URL ಮೋಡ್ ಅನ್ನು ಮಾತ್ರ ಘೋಷಿಸುತ್ತದೆ. Python ಕ್ಲೈಂಟ್ ಫಾರ್ಮ್
  ಮತ್ತು URL ಎರಡನ್ನೂ ಘೋಷಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಅದರ SDK ಒಂದೇ callback ಗಾಗಿ ಎರಡನ್ನೂ ಪ್ರಕಟಿಸುತ್ತದೆ.
  ಮತ್ತು URL ಎರಡನ್ನೂ ಘೋಷಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಅದರ SDK ಒಂದೇ callback ಗಾಗಿ ಎರಡನ್ನೂ ಪ್ರಕಟಿಸುತ್ತದೆ.
- **ಮಾಡುವುದಿಲ್ಲ:** ಇಲ್ಲದ `resultType`ಅನ್ನು ತಿರಸ್ಕರಿಸುವುದಿಲ್ಲ. 2026-07-28ರಿಂದ, ಫಲಿತಾಂಶವು
  ಅನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ `resultType`, ಮತ್ತು ಮೌಲ್ಯ ಇಲ್ಲದಿದ್ದರೆ ಕ್ಲೈಂಟ್ ಅದನ್ನು `complete` ಎಂದು ಪರಿಗಣಿಸುತ್ತದೆ
  ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಗಳ ಸರ್ವರ್‌ಗಳಿಗೆ ಮಾತ್ರ. Java SDK 2.2.0 ಇಲ್ಲದ ಮೌಲ್ಯವನ್ನು
  `complete` ಎಂದು ಡಿಕೋಡ್ ಮಾಡುತ್ತದೆ; ಡಿಕೋಡ್ ಮಾಡಿದ ದಾಖಲೆಗಳಲ್ಲಿ ಅದು
  ಇಲ್ಲದಿತ್ತೇ ಎಂಬ ಮಾಹಿತಿ ಇರುವುದಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ ಕ್ಲೈಂಟ್ ಆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಲಾರದು. `url_client.py` ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.
- **ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ವಿಭಿನ್ನ:** ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ ಇನ್‌ಪುಟ್ ಮುಗಿಯುವುದನ್ನು `cancel`.
  ಎಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ. Python ಕ್ಲೈಂಟ್ `EOFError`.
- **ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ವಿಭಿನ್ನ:** ಕ್ಲೈಂಟ್ URL ಗಳನ್ನು `java.net.URI`ಬಳಸಿ ಪಾರ್ಸ್ ಮಾಡುತ್ತದೆ; ಇದು
  Python ನ `urlsplit`ಗಿಂತ ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ. ಪಾರ್ಸ್ `URI` ಆಗದ URL ಅನ್ನು ಅದು ರದ್ದುಗೊಳಿಸುತ್ತದೆ.
  ಇದು ಹೋಸ್ಟ್ ಅನ್ನು ಕಚ್ಚಾ authority ಯಿಂದ ಓದುತ್ತದೆ, ಆದ್ದರಿಂದ ASCII ಅಲ್ಲದ ಹೋಸ್ಟ್‌ಗಳಿಗೂ
  Punycode ಎಚ್ಚರಿಕೆಯನ್ನು ತೋರಿಸುತ್ತದೆ.
- **ಪರಿಶೀಲಿಸಲಾಗಿಲ್ಲ:** ನೈಜ ಬ್ರೌಸರ್ ತೆರೆಯುವುದು `Desktop.browse`ಜೊತೆಗೆ. ಸ್ವಯಂಚಾಲಿತ
  ಪರೀಕ್ಷೆಗಳು `--no-browser`ಅನ್ನು ಬಳಸುತ್ತವೆ, ಆದ್ದರಿಂದ ಬ್ರೌಸರ್ ಪ್ರಾರಂಭವಾಗುವುದಿಲ್ಲ.
- **ಒಳಗೊಂಡಿಲ್ಲ:** Java URL-mode ಸರ್ವರ್, ಫಾರ್ಮ್ ಮೋಡ್, Tasks ಮತ್ತು ಇತರ
  ವಿಸ್ತರಣೆಗಳು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
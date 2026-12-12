# Java ನಲ್ಲಿ URL-mode elicitation ಕ್ಲೈಂಟ್

> ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಇದು `url_client.py`ಗೆ ಸೇರಿದ ಕ್ಲೈಂಟ್‌ನ Java ಪೋರ್ಟ್
[URL-mode ಲ್ಯಾಬ್](../../README.md#run-the-url-mode-lab)ಇದನ್ನು ಬಳಸುತ್ತದೆ. ಇದು ಅಧಿಕೃತ
API (`io.modelcontextprotocol.modern`) ನ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ಮತ್ತು Python `url_server.py`ಜೊತೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ. ಈ ಲ್ಯಾಬ್‌ಗೆ Java ಸರ್ವರ್ ಇಲ್ಲ.

ಕ್ಲೈಂಟ್ ಸರ್ವರ್‌ನ ಹೆಸರು, ಪೂರ್ಣ URL ಮತ್ತು ಗುರಿ ಹೋಸ್ಟ್ ಅನ್ನು ತೋರಿಸುತ್ತದೆ, ನಂತರ
ಏನನ್ನಾದರೂ ತೆರೆಯುವ ಮೊದಲು ಕೇಳುತ್ತದೆ. ಅದು URL‌ಗೆ ಎಂದಿಗೂ ವಿನಂತಿ ಕಳುಹಿಸುವುದಿಲ್ಲ, ಮತ್ತು
ಮೂಲ `tools/call`.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

- Temurin JDK 25 (25.0.5.1+2 ನೊಂದಿಗೆ ಪರಿಶೀಲಿಸಲಾಗಿದೆ) ಮತ್ತು Maven 3.9.x.
- ಇದರ [Python ಪರಿಹಾರದ](../python/README.md) ಪರಿಸರವು, ಇದನ್ನು ನಡೆಸುತ್ತದೆ
  `url_server.py` ಮತ್ತು parity ಪರಿಶೀಲನೆಯನ್ನು.

## ಬಿಲ್ಡ್ ಮಾಡಿ ಪರೀಕ್ಷಿಸಿ

ಇದರಲ್ಲಿ `solution/java`:

```powershell
mvn -B -ntp verify
```

ನಿರೀಕ್ಷಿಸಬೇಕಾದದ್ದು `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ಮತ್ತು
`BUILD SUCCESS`. ಬಿಲ್ಡ್ ಇದನ್ನು ಬರೆಯುತ್ತದೆ `target/url-client.jar`.

## ಚಲಾಯಿಸಿ

STDIO ಮೂಲಕ, ಕ್ಲೈಂಟ್ ಪ್ರಾರಂಭಿಸುತ್ತದೆ `../python/url_server.py` ಇದರೊಂದಿಗೆ `python` ಇಂದ
ನಿಮ್ಮ `PATH`. Python ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ, ನಂತರ `solution/java`:

```powershell
java -jar target/url-client.jar
```

ಇದನ್ನು ಸೇರಿಸಿ `--python <path>` ಬೇರೆ interpreter ಬಳಸಲು, `--no-browser` ಮುದ್ರಿಸಲು
ಬ್ರೌಸರ್ ತೆರೆಯುವ ಬದಲು URL, ಅಥವಾ `--city` ನಗರವನ್ನು ಬದಲಾಯಿಸಲು.

ಟೈಪ್ ಮಾಡಿ `open`. ನಿಮ್ಮ ಡೀಫಾಲ್ಟ್ ಬ್ರೌಸರ್ ಪುಟವನ್ನು ತೆರೆಯುತ್ತದೆ. ಈ ಹೆಸರಿನಲ್ಲಿ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-process`,
ಮತ್ತು `demo-key-12345`ನಂತಹ ಕಲ್ಪಿತ ಕೀಲಿಯನ್ನು ನಮೂದಿಸಿ, ನಂತರ ಆಯ್ಕೆಮಾಡಿ **ಸಂಪರ್ಕಿಸಿ**. ಮರಳಿ
ಟರ್ಮಿನಲ್‌ಗೆ ಹೋಗಿ Enter ಒತ್ತಿರಿ.

HTTP ಗಾಗಿ, ಸರ್ವರ್ ಅನ್ನು ಇದರಲ್ಲಿ ಪ್ರಾರಂಭಿಸಿ `solution/python` ಅದರ ಪರಿಸರ ಸಕ್ರಿಯವಾಗಿರುವಾಗ:

```powershell
python -W error url_server.py --http
```

ನಂತರ, ಇನ್ನೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವುದು `Bearer local-alice`, ಆದ್ದರಿಂದ ಪುಟಕ್ಕೆ ಈ ಹೆಸರಿನಲ್ಲಿ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-alice`.
ಈ ರನ್‌ನಲ್ಲಿ ಬಳಸಿದ್ದು `--no-browser`, ಮತ್ತು ಬ್ರೌಸರ್ ಹಂತ
ಮುಗಿಯುವ ಮೊದಲು Enter ಅನ್ನು ಒಮ್ಮೆ ಒತ್ತಲಾಗಿದೆ. ಪ್ರತಿ ರನ್‌ನಲ್ಲೂ ಪೋರ್ಟ್ ಮತ್ತು ಲಿಂಕ್ ID ಬದಲಾಗುತ್ತವೆ:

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
ಯಶಸ್ವಿಯಾಗದ ಫಲಿತಾಂಶವನ್ನು ನೋಡಲು:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Python ಕ್ಲೈಂಟ್‌ನೊಂದಿಗೆ ಸಮಾನತೆಯನ್ನು ಪರಿಶೀಲಿಸಿ

Python ಪರಿಸರ ಸಕ್ರಿಯವಾಗಿರುವಾಗ, `solution/java`ನಲ್ಲಿ, ಬಿಲ್ಡ್ ಆದ ನಂತರ:

```powershell
python -W error parity_check.py
```

ನಿರೀಕ್ಷಿಸಬೇಕಾದದ್ದು `Ran 6 tests` ಮತ್ತು `OK`. ಪ್ರತಿಯೊಂದು ಸನ್ನಿವೇಶವೂ ಹೊಸ `url_server.py`,
ಅನ್ನು ಪ್ರಾರಂಭಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಸರ್ವರ್ ಸಂಪರ್ಕಿತ ಕೀಲಿಯನ್ನು ನೆನಪಿಟ್ಟುಕೊಳ್ಳುತ್ತದೆ. ಸ್ಕ್ರಿಪ್ಟ್ ವ್ಯಕ್ತಿಯ
ಉತ್ತರಗಳನ್ನು ಟೈಪ್ ಮಾಡಿ, ಬ್ರೌಸರ್‌ನಂತೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ: ಅದು ಪುಟವನ್ನು ಲೋಡ್ ಮಾಡಿ, ನಂತರ ಫಾರ್ಮ್ ಅನ್ನು ಅದರ
ಸ್ವಂತ `Origin`ನೊಂದಿಗೆ ಪೋಸ್ಟ್ ಮಾಡುತ್ತದೆ. ನಿಜವಾದ ಬ್ರೌಸರ್ ತೆರೆಯುವುದಿಲ್ಲ. ಪರೀಕ್ಷೆಗಳು ಇವುಗಳನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ:

- `test_http_open_connect_and_retry`: ಪೋರ್ಟ್‌ಗಳು ಮತ್ತು ಲಿಂಕ್ IDಗಳನ್ನು ಮರೆಮಾಡಿದಾಗ,
  Java ಮತ್ತು Python ಪ್ರತಿಲಿಪಿಗಳು ಒಂದೇ ಆಗಿರುತ್ತವೆ. ಎರಡೂ ಸಮ್ಮತಿ, ಆರಂಭಿಕ
  ಮರುಪ್ರಯತ್ನ, ಬ್ರೌಸರ್ ಹಂತ ಮತ್ತು ನಂತರ `complete:`.
- `test_http_decline`: ಕೊನೆಯಲ್ಲಿ `error: decline:`.
- `test_http_unrecognized_answer_cancels`ಇರುವ ಒಂದೇ ರೀತಿಯ ಪ್ರತಿಲಿಪಿಗಳು: ಒಂದೇ ರೀತಿಯ ಪ್ರತಿಲಿಪಿಗಳು;
  ಗುರುತಿಸಲಾಗದ ಉತ್ತರವು ರದ್ದುಗೊಳಿಸುತ್ತದೆ ಮತ್ತು ಬ್ರೌಸರ್ ಅನ್ನು ಎಂದಿಗೂ ತೆರೆಯುವುದಿಲ್ಲ.
- `test_stdio_open_connect_and_retry`: STDIO ಮೂಲಕದ ಒಂದೇ ರೀತಿಯ ಪ್ರತಿಲಿಪಿಗಳು,
  ಜೊತೆಗೆ `local-process` ಸೈನ್-ಇನ್.
- `test_unknown_result_type_is_invalid_not_complete`: ಪ್ರಾಕ್ಸಿ
  ಅಂತಿಮ `resultType` ಅನ್ನು `mystery`ಗೆ ಬದಲಾಯಿಸುತ್ತದೆ, ಮತ್ತು Java ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶವನ್ನು
  ಮುದ್ರಿಸುವ ಬದಲು ವಿಫಲವಾಗುತ್ತದೆ.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: ಪ್ರಾಕ್ಸಿ
  ಅಂತಿಮ `resultType`ಅನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ, ಮತ್ತು Java ಕ್ಲೈಂಟ್ ಫಲಿತಾಂಶವನ್ನು ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಸ್ವೀಕರಿಸುತ್ತದೆ.
  ನೋಡಿ [ಇಲ್ಲಿ Java SDK ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ](#what-the-java-sdk-does-and-doesnt-do-here).

ನಲ್ಲಿರುವ JUnit ಪರೀಕ್ಷೆಗಳು `UrlClientTest` ನಿಯಂತ್ರಣ
ಮತ್ತು ಹೋಲುವ ಅಕ್ಷರಗಳನ್ನು ಎಸ್ಕೇಪ್ ಮಾಡುವುದು, ಸಮ್ಮತಿ ಮತ್ತು ಲಿಂಕ್ ಅನ್ನು ಎರಡು ಬಾರಿ ತೆರೆಯದಿರುವುದನ್ನು ಪರಿಶೀಲಿಸುತ್ತವೆ.

## ಅಭ್ಯಾಸದ ಹಂತಗಳು ಮತ್ತು ಸಾಕ್ಷ್ಯ

ಇವು ಪಾಠದ Java parity ಅಭ್ಯಾಸದ ಆರು ಹಂತಗಳು.

1. **ಪ್ರಚಾರ ಮಾಡಿ `elicitation.url` ಪ್ರತಿ ವಿನಂತಿಯಲ್ಲೂ.** ಕ್ಲೈಂಟ್ ನೋಂದಾಯಿಸುವುದು
   ಒಂದು URL ಹ್ಯಾಂಡ್ಲರ್ ಅನ್ನು ಮಾತ್ರ `ToolSpec.urlElicitation`ಜೊತೆಗೆ, ಮತ್ತು SDK ನೋಂದಾಯಿತ ಹ್ಯಾಂಡ್ಲರ್‌ಗಳಿಂದ ಪ್ರತಿ
   ವಿನಂತಿಯ ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ನಿರ್ಮಿಸುತ್ತದೆ. `url_server.py`
   ಇಲ್ಲದ ವಿನಂತಿಯನ್ನು `elicitation.url` ಜೊತೆಗೆ `-32021` ರಚಿಸುವ ಮೊದಲು
   ಲಿಂಕ್ ಅನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ; ಆದ್ದರಿಂದ ಮೊದಲ ಕರೆ ಮತ್ತು ಆರಂಭಿಕ ಮರುಪ್ರಯತ್ನ ಎರಡೂ ಇದನ್ನು ಸಾಬೀತುಪಡಿಸುತ್ತವೆ.
2. **ಸರ್ವರ್, ಪೂರ್ಣ URL ಮತ್ತು ಹೋಸ್ಟ್ ಅನ್ನು ತೋರಿಸಿ, ನಂತರ ಕೇಳಿ.** ನೋಡಿ
   `UrlModeUser.consent`; ಪ್ರತಿಲಿಪಿಗಳು Python ಕ್ಲೈಂಟ್‌ನವುಗಳೊಂದಿಗೆ ಹೊಂದಿಕೆಯಾಗುತ್ತವೆ.
3. **ಇದರ ನಂತರ ಮಾತ್ರ ತೆರೆಯಿರಿ `open`.** ಮಾತ್ರ `open` ಕರೆ ಮಾಡುತ್ತದೆ `java.awt.Desktop.browse` (ಅಥವಾ
   URL ಅನ್ನು ಮುದ್ರಿಸುತ್ತದೆ `--no-browser`). URL‌ಗೆ
   ವಿನಂತಿ ಕಳುಹಿಸುವ ಕೋಡ್ ಕ್ಲೈಂಟ್‌ನಲ್ಲಿ ಇಲ್ಲ. `onlyOpenStartsTheBrowser` ಸಮ್ಮತಿಯ ನಿಯಮವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.
4. **ಮೂಲ ಕರೆಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸಿ.** ಪ್ರತಿ `callOnce()` ಹೊಸ IDಯೊಂದಿಗೆ ಹೊಸ JSON-RPC ವಿನಂತಿಯನ್ನು ಕಳುಹಿಸುತ್ತದೆ
   ಹೊಸ IDಯೊಂದಿಗೆ. ಮರುಪ್ರಯತ್ನದಲ್ಲಿ ಅದೇ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು, ನಿಖರವಾದ `requestState`,
   ಮತ್ತು `inputResponses.connect`ಇರುತ್ತವೆ. ಸರ್ವರ್ ಸೀಲ್ ಮಾಡಲಾದ ಸ್ಥಿತಿಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ, ಅದನ್ನು ಅದು
   ಕರೆಮಾಡುವವರಿಗೂ ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳಿಗೂ ಜೋಡಿಸಿ, ಪೂರ್ಣಗೊಳಿಸುತ್ತದೆ.
5. **ಅಜ್ಞಾತವಾದುದನ್ನು ತಿರಸ್ಕರಿಸಿ `resultType`.** ಇದನ್ನು SDK ಮಾಡುತ್ತದೆ, ಎಂದು
   `test_unknown_result_type_is_invalid_not_complete` ತೋರಿಸುತ್ತದೆ. ಇಲ್ಲದ
   `resultType` ಒಂದು ತಿಳಿದಿರುವ ಕೊರತೆಯಾಗಿದ್ದು, ಮುಂದಿನ ಭಾಗದಲ್ಲಿ ವಿವರಿಸಲಾಗಿದೆ.
6. **Python ಕ್ಲೈಂಟ್‌ನಂತೆಯೇ ಅದೇ ಸಾಲುಗಳನ್ನು ಮುದ್ರಿಸಿ.** ನಾಲ್ಕು ಪ್ರತಿಲಿಪಿ ಪರೀಕ್ಷೆಗಳು
   ಪೂರ್ಣ ಔಟ್‌ಪುಟ್ ಅನ್ನು ಹೋಲಿಸುತ್ತವೆ, ಇದರಲ್ಲಿ `complete:` ಮತ್ತು `error: decline:` ಸಾಲುಗಳೂ ಸೇರಿವೆ.

## ಇಲ್ಲಿ Java SDK ಏನು ಮಾಡುತ್ತದೆ ಮತ್ತು ಏನು ಮಾಡುವುದಿಲ್ಲ

- **ಮಾಡುತ್ತದೆ:** `ToolSpec.callOnce()` ಒಂದನ್ನು ಹಿಂದಿರುಗಿಸುತ್ತದೆ: `CallToolResult` ಅಥವಾ
  `InputRequiredResult`, ಆದ್ದರಿಂದ ಕ್ಲೈಂಟ್ ಸುತ್ತುಗಳನ್ನು ತಾನೇ ನಡೆಸಿ ಪ್ರತಿ
  `input_required` ಸಾಲನ್ನು Python ಕ್ಲೈಂಟ್‌ನಂತೆ ಮುದ್ರಿಸುತ್ತದೆ. `call()` ಸುತ್ತುಗಳನ್ನು ನಡೆಸುತ್ತದೆ
  ನೋಂದಾಯಿತ ಹ್ಯಾಂಡ್ಲರ್ ಮೂಲಕ ನಿಮಗಾಗಿ; ನೋಡಿ
  [ಸುತ್ತುಗಳನ್ನು ನೀವೇ ನಡೆಸುವುದು](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ಮಾಡುತ್ತದೆ:** ಪ್ರತಿ ವಿನಂತಿಯೂ ಹ್ಯಾಂಡ್ಲರ್ ಹೊಂದಿರುವ elicitation mode‌ಗಳನ್ನು ಮಾತ್ರ ಘೋಷಿಸುತ್ತದೆ. ಈ ಕ್ಲೈಂಟ್ URL mode ಅನ್ನು ಮಾತ್ರ ಘೋಷಿಸುತ್ತದೆ. Python ಕ್ಲೈಂಟ್ form
  ಮತ್ತು URL ಎರಡನ್ನೂ ಘೋಷಿಸುತ್ತದೆ, ಏಕೆಂದರೆ ಅದರ SDK ಒಂದೇ callback‌ಗಾಗಿ ಎರಡನ್ನೂ ಪ್ರಚಾರ ಮಾಡುತ್ತದೆ.
  ಎರಡನ್ನೂ ಘೋಷಿಸುತ್ತದೆ.
- **ಮಾಡುವುದಿಲ್ಲ:** ಇಲ್ಲದಿರುವುದನ್ನು ತಿರಸ್ಕರಿಸುವುದಿಲ್ಲ `resultType`. 2026-07-28ರಿಂದ, ಫಲಿತಾಂಶವೊಂದು
  ಅನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ `resultType`, ಮತ್ತು ಕ್ಲೈಂಟ್ ಇಲ್ಲದ ಮೌಲ್ಯವನ್ನು `complete` ಎಂದು ಪರಿಗಣಿಸುವುದು
  ಹಿಂದಿನ ಪರಿಷ್ಕರಣೆಗಳ ಸರ್ವರ್‌ಗಳಿಗಷ್ಟೇ. Java SDK 2.2.0, ಇಲ್ಲದ ಮೌಲ್ಯವನ್ನು ಪ್ರತಿಯೊಂದು ಸರ್ವರ್‌ಗೂ
  `complete` ಎಂದು ಡಿಕೋಡ್ ಮಾಡುತ್ತದೆ, ಮತ್ತು ಡಿಕೋಡ್ ಮಾಡಿದ ದಾಖಲೆಗಳು ಅದು
  ಇಲ್ಲದಿತ್ತೇ ಎಂದು ತಿಳಿಸುವುದಿಲ್ಲ; ಆದ್ದರಿಂದ ಈ ಕ್ಲೈಂಟ್ ಆ ಪರಿಶೀಲನೆಯನ್ನು ಸೇರಿಸಲಾರದು. `url_client.py` ಅದನ್ನು ತಿರಸ್ಕರಿಸುತ್ತದೆ.
- **ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ವಿಭಿನ್ನವಾಗಿದೆ:** ಟರ್ಮಿನಲ್‌ನಲ್ಲಿನ ಇನ್‌ಪುಟ್ ಅಂತ್ಯವನ್ನು `cancel`.
  Python ಕ್ಲೈಂಟ್ ನಿಲ್ಲಿಸುವಾಗ `EOFError`.
- **ವಿನ್ಯಾಸದ ಪ್ರಕಾರ ವಿಭಿನ್ನವಾಗಿದೆ:** ಕ್ಲೈಂಟ್ URL‌ಗಳನ್ನು ಇದರಿಂದ ಪಾರ್ಸ್ ಮಾಡುತ್ತದೆ `java.net.URI`, ಇದು
  Python‌ನ `urlsplit`ಗಿಂತ ಹೆಚ್ಚು ಕಟ್ಟುನಿಟ್ಟಾಗಿದೆ. ಪಾರ್ಸ್ `URI` ಮಾಡಲಾಗದ URL ಅನ್ನು ಅದು ರದ್ದುಗೊಳಿಸುತ್ತದೆ.
  ಇದು raw authority ನಿಂದ ಹೋಸ್ಟ್ ಅನ್ನು ಓದುತ್ತದೆ; ಆದ್ದರಿಂದ ASCII ಅಲ್ಲದ ಹೋಸ್ಟ್‌ಗಳಿಗೂ
  Punycode ಎಚ್ಚರಿಕೆ ಸಿಗುತ್ತದೆ.
- **ಪರಿಶೀಲಿಸದ:** ನೈಜ ಬ್ರೌಸರ್ ತೆರೆಯುವುದು `Desktop.browse`. ಸ್ವಯಂಚಾಲಿತ
  ಪರೀಕ್ಷೆಗಳು ಬಳಸುವುದು `--no-browser`, ಆದ್ದರಿಂದ ಬ್ರೌಸರ್ ಪ್ರಾರಂಭವಾಗುವುದಿಲ್ಲ.
- **ಇದರಲ್ಲಿ ಒಳಗೊಂಡಿಲ್ಲ:** Java URL-mode ಸರ್ವರ್, form mode, Tasks ಮತ್ತು ಇತರ
  ವಿಸ್ತರಣೆಗಳು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Python ನಲ್ಲಿ ಬಹು-ಸುತ್ತಿನ ವಿನಂತಿ-ಪ್ರತಿಕ್ರಿಯೆ

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಹಿಂತಿರುಗಿಸುವುದನ್ನು ಕಲಿಯಿರಿ `input_required`, ಸ್ಥಿತಿಯನ್ನು ಸುರಕ್ಷಿತವಾಗಿಡಿ, ಬಳಕೆದಾರರ ನಿರ್ಧಾರವನ್ನು ಪಡೆಯಿರಿ ಮತ್ತು
ನಿಖರವಾದ ಸ್ಥಿತಿ ಪ್ರತಿಧ್ವನಿಯೊಂದಿಗೆ ಮರುಪ್ರಯತ್ನಿಸಿ. ಪಾಠದ ಗುರುತು ಮತ್ತು ಮರುಚಲಾವಣೆಯ ಮಿತಿಗಳನ್ನು
[ಓದಿ](../../README.md#protect-continuation-state).

## ಪೂರ್ವಾಪೇಕ್ಷೆಗಳು ಮತ್ತು ಸೆಟಪ್

Python 3.13.17 ಬಳಸಿ. ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ನಲ್ಲಿ/Linux ನಲ್ಲಿ `source .venv/bin/activate` ಬದಲಿಗೆ ಬಳಸಿ.
ಆವೃತ್ತಿಗಳನ್ನು MCP SDK 2.3.0, Uvicorn 0.54.0 ಮತ್ತು httpx2 2.17.0 ಎಂದು ನಿಗದಿಪಡಿಸಲಾಗಿದೆ.
SDK ಬೆಂಬಲದ ಕನಿಷ್ಠ ಆವೃತ್ತಿ 2.0.0; ಈ ಮಾದರಿಯು ರೆಪೊಸಿಟರಿಯ ಹೊಸ ಗುರಿ ಆವೃತ್ತಿಯನ್ನು ಬಳಸುತ್ತದೆ.

## ಚಲಾಯಿಸಿ

```powershell
python -W error client.py
```

ಇದನ್ನು ನಿರೀಕ್ಷಿಸಿ `input_required: original request has ended`. ಎಂದು ಟೈಪ್ ಮಾಡಿ `brief` ಆಗ
ಪ್ರಾಂಪ್ಟ್ ಬಂದಾಗ, ನಂತರ ಇದನ್ನು ನಿರೀಕ್ಷಿಸಿ `complete: brief note about MCP`ಇದರೊಂದಿಗೆ ಪುನರಾವರ್ತಿಸಿ `decline`
ಅಥವಾ `cancel`; ಯಾವುದೇ ಟಿಪ್ಪಣಿ ಬರುವುದಿಲ್ಲ ಎಂದು ನಿರೀಕ್ಷಿಸಿ. ಕ್ಲೈಂಟ್ ಎಂದಿಗೂ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಸಮ್ಮತಿಯನ್ನು ಒದಗಿಸುವುದಿಲ್ಲ.

HTTP ಗಾಗಿ, ಈ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲೇ ಇರಿಸಿ:

```powershell
python -W error server.py --http
```

ಅದೇ ಪರಿಸರವನ್ನು ಬಳಸುವ ಮತ್ತೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

ಸಂವಹನ ಇದೇ ರೀತಿಯದ್ದಾಗಿದೆ. Ctrl+C ಬಳಸಿ ಸರ್ವರ್ ನಿಲ್ಲಿಸಿ.

## URL-ಮೋಡ್ ಪ್ರಯೋಗಾಲಯವನ್ನು ಚಲಾಯಿಸಿ

`url_server.py` ಇದು ಬಹಿರಂಗಪಡಿಸುವುದು `demo_forecast`, ಇದು ಕಲ್ಪಿತ API ಕೀಯನ್ನು ಸಂಗ್ರಹಿಸುವುದು
ಅದರದೇ ಲೂಪ್‌ಬ್ಯಾಕ್ ಪುಟದಲ್ಲಿ. `url_client.py` ನಿಖರವಾದ URL ಅನ್ನು ತೋರಿಸುತ್ತದೆ ಮತ್ತು ಅದನ್ನು ತೆರೆಯುವ ಮೊದಲು ಕೇಳುತ್ತದೆ
ಬ್ರೌಸರ್ ಅನ್ನು ತೆರೆಯುತ್ತದೆ, URL ಅನ್ನು ತಾನೇ ಎಂದಿಗೂ ಪಡೆಯುವುದಿಲ್ಲ, ಮತ್ತು ಫಲಿತಾಂಶಕ್ಕಾಗಿ ಮೂಲ ಕರೆಯನ್ನು ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ. ಮೊದಲು
ಓದಿ
[ಪಾಠದ ವಿವರಣೆ](../../README.md#ask-in-the-browser-without-exposing-credentials)
.

```powershell
python -W error url_client.py
```

ಟೈಪ್ ಮಾಡಿ `open`, ಪುಟದಲ್ಲಿ ಹೀಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-process`, ಮತ್ತು ಈ ರೀತಿಯ ಕೀಲಿಯನ್ನು ನಮೂದಿಸಿ
`demo-key-12345`, ನಂತರ ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ Enter ಒತ್ತಿ. ಇದನ್ನು ನಿರೀಕ್ಷಿಸಿ
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
ಟೈಪ್ ಮಾಡಿ `decline` ಬದಲಿಗೆ, ಇದನ್ನು ನೋಡಲು
`error: decline: the demo service isn't connected, so no forecast was fetched`.
ಸೇರಿಸಿ `--no-browser` ಬ್ರೌಸರ್ ತೆರೆಯುವ ಬದಲು URL ಅನ್ನು ಮುದ್ರಿಸಲು.

HTTP ಗಾಗಿ, `python -W error url_server.py --http` ಚಾಲನೆಯಲ್ಲಿರಲಿ, ನಂತರ ಚಲಾಯಿಸಿ:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ಪುಟದಲ್ಲಿ ಹೀಗೆ ಸೈನ್ ಇನ್ ಮಾಡಿ `local-alice`, ಈ ಕ್ಲೈಂಟ್ ಕಳುಹಿಸುವ ಗುರುತು.

ಎರಡೂ ಕ್ಲೈಂಟ್‌ಗಳು ಗುರುತಿಸಲಾಗದ `resultType` ಅದನ್ನು ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಪರಿಗಣಿಸುವ ಬದಲು ತಿರಸ್ಕರಿಸುತ್ತವೆ; ಇದನ್ನು
ಪೂರ್ಣಗೊಂಡಿದೆ ಎಂದು ಪರಿಗಣಿಸುವ ಬದಲು; ನೋಡಿ
[ಕಾರ್ಯನಿರ್ವಹಿಸುವ ಮೊದಲು resultType ಪರಿಶೀಲಿಸಿ](../../README.md#check-resulttype-before-you-act).

## ಪರಿಶೀಲಿಸಿ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

ಐದು ಪ್ರೋಟೋಕಾಲ್ ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗಿರುವುದನ್ನು ನಿರೀಕ್ಷಿಸಿ, `Ran 27 tests` ಇದರೊಂದಿಗೆ `OK` URL-ಮೋಡ್‌ಗಾಗಿ
ಮತ್ತು `resultType` ಪರೀಕ್ಷೆಗಳು, ಹಾಗೆಯೇ `preview_note` ಟೂಲ್. ಪರೀಕ್ಷೆಗಳು ತಮ್ಮದೇ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ ನಿಲ್ಲಿಸುತ್ತವೆ ಮತ್ತು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು HTTP ಸರ್ವರ್ ಪ್ರತಿಕ್ರಿಯಿಸುವವರೆಗೆ ಕಾಯುತ್ತವೆ.
ತಮ್ಮದೇ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ ನಿಲ್ಲಿಸುತ್ತವೆ ಮತ್ತು ಪ್ರಾರಂಭಿಸುವ ಮೊದಲು ಪ್ರತಿಯೊಂದು HTTP ಸರ್ವರ್ ಪ್ರತಿಕ್ರಿಯಿಸುವವರೆಗೆ ಕಾಯುತ್ತವೆ.
Inspector ಅನ್ವೇಷಣೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; SDK ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಗಳು ಸಂಪೂರ್ಣ ವಿನಂತಿ-ಪ್ರತಿಕ್ರಿಯೆ ಸುತ್ತನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ.
ನೋಡಿ [API ಮೂಲಗಳು ಮತ್ತು ಸಾಕ್ಷ್ಯ](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
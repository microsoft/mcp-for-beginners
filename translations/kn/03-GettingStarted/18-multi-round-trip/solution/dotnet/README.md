# .NET ಜೊತೆಯ ಬಹು-ಸುತ್ತಿನ ಇನ್‌ಪುಟ್

ಈ ಪಾಠವು [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ಕಲಿಯಿರಿ `InputRequiredException`, ಸಮಯ-ಮಿತಿಯ ರಕ್ಷಿತ ಸ್ಥಿತಿ ಮತ್ತು SDK
ನೈಜ ಬಳಕೆದಾರರ ನಿರ್ಧಾರವನ್ನು ಕೇಳುವ elicitation ಹ್ಯಾಂಡ್ಲರ್. ಓದಿ
[ಗುರುತು ಮತ್ತು ಮರುಚಲಾವಣೆಯ ಗಡಿಗಳು](../../README.md#protect-continuation-state).

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

ಪ್ರಮಾಣಿತ ಲೈಬ್ರರಿ ಪರೀಕ್ಷಾ ರನ್ನರ್‌ಗಾಗಿ .NET SDK 10.0.404 ಮತ್ತು Python 3.13.17 ಬಳಸಿ.
ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ಮತ್ತು `ModelContextProtocol.AspNetCore` ಇವುಗಳನ್ನು ಈ ಆವೃತ್ತಿಗೆ ಸ್ಥಿರಗೊಳಿಸಲಾಗಿದೆ
2.4.1 ಅನ್ನು ಗುರಿಯಾಗಿಸಿಕೊಂಡು `net10.0`. SDK ಬೆಂಬಲದ ಕನಿಷ್ಠ ಆವೃತ್ತಿ 2.0.0; ಈ ಮಾದರಿಯು ಬಳಸುವುದು
ರೆಪೊಸಿಟರಿಯ ಇನ್ನಷ್ಟು ಹೊಸ ಗುರಿ ಆವೃತ್ತಿ. ಸಂಗ್ರಹಣೆಯ ವೇಳೆ ಎಚ್ಚರಿಕೆಗಳನ್ನು ದೋಷಗಳೆಂದು ಪರಿಗಣಿಸಲಾಗುತ್ತದೆ.

## ಚಲಾಯಿಸಿ

```powershell
dotnet run --no-build -- --client
```

ನಿರೀಕ್ಷಿಸಿ `input_required: original request has ended`. ನಮೂದಿಸಿ `brief` ಎಂದು
ಪ್ರಾಂಪ್ಟ್ ಬಂದಾಗ, ನಂತರ ನಿರೀಕ್ಷಿಸಿ `complete: brief note about MCP`. ಇದನ್ನು ಬಳಸಿ ಮತ್ತೆ ಪ್ರಯತ್ನಿಸಿ `decline`
ಅಥವಾ `cancel`; ಯಾವುದೇ ಟಿಪ್ಪಣಿ ಕಾಣಿಸಬಾರದು. SDK ಸ್ಥಿತಿಯನ್ನು ಪ್ರತಿಧ್ವನಿಸುತ್ತದೆ ಮತ್ತು
ಹ್ಯಾಂಡ್ಲರ್ ಬಳಕೆದಾರರ ನಿರ್ಧಾರವನ್ನು ಹಿಂತಿರುಗಿಸಿದ ನಂತರವೇ ಮರುಪ್ರಯತ್ನಿಸುತ್ತದೆ.

HTTP ಗಾಗಿ, ಈ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲೇ ಇರಿಸಿ:

```powershell
dotnet run --no-build -- --http
```

ಮತ್ತೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

ಸಂವಹನ ಒಂದೇ ಆಗಿರುತ್ತದೆ. Ctrl+C ಬಳಸಿ ಸರ್ವರ್ ನಿಲ್ಲಿಸಿ.

## ಪರಿಶೀಲಿಸಿ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

ಐದು ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗಿವೆ ಮತ್ತು `preview_note` ಟೂಲ್. ಪರೀಕ್ಷೆಗಳು ತಮ್ಮದೇ ಆದ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ ನಿಲ್ಲಿಸುತ್ತವೆ.
Inspector ಅನ್ವೇಷಣೆಯನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; SDK ಕ್ಲೈಂಟ್ ಪರೀಕ್ಷೆಗಳು ಪೂರ್ಣ ಸುತ್ತಿನ ಸಂವಹನವನ್ನು ಪರೀಕ್ಷಿಸುತ್ತವೆ. ನೋಡಿ
ಪೂರ್ಣ ಸುತ್ತಿನ ಸಂವಹನ. ನೋಡಿ [API ಮೂಲಗಳು ಮತ್ತು ಪುರಾವೆಗಳು](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
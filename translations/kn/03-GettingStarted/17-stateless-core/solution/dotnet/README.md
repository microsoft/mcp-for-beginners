# .NET ಹೊಂದಿರುವ ಸ್ಥಿತಿರಹಿತ ಕೋರ್

ಈ ಪಾಠವು ಗುರಿಯಾಗಿಸುವುದು [MCP ನಿರ್ದಿಷ್ಟೀಕರಣ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ನೈಜ ಅನ್ವೇಷಣೆ, ಪ್ರತಿ-ವಿನಂತಿಯ ಮೆಟಾಡೇಟಾ, ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು ಮತ್ತು ಪ್ರತಿಕೃತಿಗಳಾದ್ಯಂತದ
ಅಧಿಕಾರೀಕರಣವನ್ನು ಕಲಿಯಿರಿ. ಓಡುವ ಮೊದಲು [ಪಾಠ ಮತ್ತು ಸ್ಥಳೀಯ-ಮಾತ್ರ ಗುರುತಿನ ಎಚ್ಚರಿಕೆಯನ್ನು](../../README.md)
HTTP ಮೋಡ್.

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು ಮತ್ತು ಸೆಟಪ್

ಸ್ಟ್ಯಾಂಡರ್ಡ್-ಲೈಬ್ರರಿ ಪರೀಕ್ಷಾ ರನ್ನರ್‌ಗಾಗಿ .NET SDK 10.0.404 ಮತ್ತು Python 3.13.17 ಬಳಸಿ.
ಈ ಡೈರೆಕ್ಟರಿಯಲ್ಲಿ:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ಮತ್ತು `ModelContextProtocol.AspNetCore` ಗೆ ನಿಗದಿಪಡಿಸಲಾಗಿದೆ
2.4.1, ಗುರಿಯಾಗಿಸಿಕೊಂಡು `net10.0`. SDK ಬೆಂಬಲದ ಕನಿಷ್ಠ ಆವೃತ್ತಿ 2.0.0; ಈ ಮಾದರಿ ಬಳಸುವುದು
ರೆಪೊಸಿಟರಿಯ ಇನ್ನಷ್ಟು ಹೊಸ ಗುರಿಯನ್ನು. ಸಂಕಲನವು ಎಚ್ಚರಿಕೆಗಳನ್ನು ದೋಷಗಳೆಂದು ಪರಿಗಣಿಸುತ್ತದೆ.

## ಚಲಾಯಿಸಿ

```powershell
dotnet run --no-build -- --client
```

ನಿರೀಕ್ಷಿಸಿ `Discovered 2026-07-28`, ಎರಡೂ ಉಪಕರಣಗಳ ಹೆಸರುಗಳು ಮತ್ತು ಇದನ್ನು ಒಳಗೊಂಡ ಫಲಿತಾಂಶ `guide`.
ಕ್ಲೈಂಟ್ ಆವೃತ್ತಿಯನ್ನು ನಿಗದಿಪಡಿಸಿ, ಹಳೆಯ ಪರ್ಯಾಯಕ್ಕೆ ಮರಳದೆ ನೈಜ ಅನ್ವೇಷಣೆ ನಡೆಸುತ್ತದೆ.

HTTP ಗಾಗಿ, ಈ ಸರ್ವರ್ ಅನ್ನು ಚಾಲನೆಯಲ್ಲೇ ಇರಿಸಿ:

```powershell
dotnet run --no-build -- --http
```

ಮತ್ತೊಂದು ಟರ್ಮಿನಲ್‌ನಲ್ಲಿ:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

ಇದನ್ನು ಒಳಗೊಂಡ JSON ಫಲಿತಾಂಶವನ್ನು ನಿರೀಕ್ಷಿಸಿ `guide`. ರಚನೆ ಮತ್ತು
ಮುಂದುವರಿಕೆ ವಿಭಿನ್ನ ಪ್ರತಿಕೃತಿಗಳನ್ನು ಬಳಸುತ್ತವೆ ಎಂಬುದನ್ನು ಪರೀಕ್ಷೆಗಳು ಪರಿಶೀಲಿಸುತ್ತವೆ. Ctrl+C ಒತ್ತಿ ಸರ್ವರ್ ನಿಲ್ಲಿಸಿ.

## ಪರಿಶೀಲಿಸಿ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

ಐದು ಪರೀಕ್ಷೆಗಳು ಯಶಸ್ವಿಯಾಗಿವೆ ಮತ್ತು ಎರಡು ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಲಾಗಿದೆ ಎಂದು ನಿರೀಕ್ಷಿಸಿ. ಪರೀಕ್ಷೆಗಳು ಅವುಗಳ
ಸ್ವಂತ ಸರ್ವರ್‌ಗಳನ್ನು ಪ್ರಾರಂಭಿಸಿ ನಿಲ್ಲಿಸುತ್ತವೆ. API ಮೂಲಸಂಬಂಧ ಮತ್ತು ಸಾಕ್ಷ್ಯದ ಮಿತಿಗಳ ಕುರಿತು [ಪಾಠದಲ್ಲಿದೆ](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
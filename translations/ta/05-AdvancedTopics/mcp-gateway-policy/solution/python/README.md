# Python-இல் Gateway கொள்கை

> இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

loopback-இல் ஒரு கொள்கை gateway, MCP சேவையகம், provider stub ஆகியவற்றை இயக்கி, பின்னர்
ஒரு host client தலைப்புகளை எவ்வாறு பிரதிபலிக்கிறது, scope-களை எவ்வாறு உயர்த்துகிறது, trace-ஐ எவ்வாறு எடுத்துச் செல்கிறது, இழந்த write-ஐ எவ்வாறு பாதுகாப்பாக மீண்டும் முயற்சிக்கிறது என்பதைப்
பாருங்கள். முதலில் [பாடத்தின் மேலோட்டத்தைப்](../../README.md) படியுங்கள்.

## முன்நிபந்தனைகளும் அமைப்பும்

Python 3.13.17-ஐப் பயன்படுத்துங்கள். இந்தக் கோப்பகத்தில்:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS-இல்/Linux-இல், செயல்படுத்த `source .venv/bin/activate` அதற்குப் பதிலாக.
MCP SDK 2.3.0 மட்டுமே pin செய்யப்பட்டுள்ளது. இந்த ஆய்வகம் மேலும் `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`மற்றும் `opentelemetry-api`ஆகியவற்றையும் இறக்குமதி செய்கிறது; அவற்றை
அந்த SDK பதிப்பு நிறுவுகிறது.

## இயக்குதல்

```powershell
python -W error client.py
```

client, provider, MCP சேவையகம், gateway ஆகியவற்றை இலவச
loopback port-களில் தொடங்கி, ஒரு வழிகாட்டிச் செயல்முறையை இயக்கி, ஐந்து JSON வரிகளை அச்சிடுகிறது. அவற்றை
இதனுடன் ஒப்பிடுங்கள்: [எதிர்பார்க்கப்படும் வெளியீடு](../../README.md#run-the-lab).

உங்கள் சொந்தக் கோரிக்கைகளை அனுப்பும் வகையில் stack-ஐ தொடர்ந்து இயக்க, இதை இயக்குங்கள்:
`python gateway.py --port 8765`. இது gateway URL மற்றும் ஆய்வக issuer-ஐ அச்சிட்டு,
Ctrl+C அழுத்தும் வரை இயங்கும். இந்தக் கோப்பகத்தில் மற்றொரு முனையத்தைத் திறந்து, அந்த gateway-க்கான ஆய்வக token-ஐ உருவாக்குங்கள்:
அதை அனுப்புங்கள்:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

என அனுப்புங்கள்; பாடத்தில் விவரிக்கப்பட்ட routing தலைப்புகளையும் சேர்த்துக்கொள்ளுங்கள். `Authorization: Bearer <token>` உடன்
பாடத்தில் விவரிக்கப்பட்டுள்ளது. gateway, `Origin` தலைப்பு உள்ள எந்தக் கோரிக்கையையும் நிராகரிக்கும்;
எனவே `curl`.

## கோப்புகள்

| கோப்பு | அதில் உள்ளவை |
| --- | --- |
| `gateway.py` | கொள்கை gateway, `running_stack()` உதவிக் கருவி, கைவிடப்பட்ட பதிலுக்கான fault ஆகியவை. |
| `server.py` | `MCPServer` உடன் `get_forecast` மற்றும் `book_slot`உடன், idempotent `BookingStore`உடன், மேலும் `ProviderStub`. |
| `client.py` | `HostClient`: தலைப்புப் பிரதிபலிப்பு, வரம்புடைய step-up, trace context, பாதுகாப்பான மீண்டும் முயற்சிகள். |
| `tokens.py` | ஆய்வக issuer: HS256 token-கள், scope வரிசைமுறை, ஒப்புதல், மேலும் இதனுடன் code பரிமாற்றம் `iss`. |
| `tracing.py` | W3C `traceparent` பகுப்பாய்வு, baggage வடிகட்டல், நினைவகத்தில் span பதிவு. |
| `test_gateway.py` | அளவுகோலின்படி தொகுக்கப்பட்ட 44 சோதனைகள். |

## சரிபார்த்தல்

```powershell
python -W error -m unittest -v test_gateway
```

44 சோதனைகளும் வெற்றிபெறும் என எதிர்பார்க்கவும். அவை offline-இல் இயங்கி, `127.0.0.1` இல் மட்டுமே bind ஆகும்
தற்காலிக port-களில். `python -m pytest -q` அதே சோதனைகளை இயக்குகிறது.

| சோதனை வகுப்பு | அளவுகோல் |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, மேலும் protocol பதிப்பும் body-யுடன் பொருந்துகின்றன; `tools/list` இல்லாமல் `Mcp-Name` வெற்றிபெறுகிறது. |
| `McpParamTests` | செல்லுபடியாகும் `Region` annotation, செல்லாத annotation-கள், மற்றும் தலைப்பு/body பொருந்தாமைகள். |
| `AuthorizationTests` | Issuer, audience, காலாவதி, கையொப்பத் தோல்விகள் (401) scope தோல்விகளிலிருந்து தனித்தனியாக (403)இருக்கும்; தலைப்புகள் ஒருபோதும் அங்கீகாரம் வழங்காது. |
| `StepUpTests` | Challenge, ஒப்புதல், scope-களின் ஒன்றிணைவு, ஒரு மீள் முயற்சி, மறுப்பு, வரம்புள்ள மீள் முயற்சிகள், மற்றும் RFC 9207 `iss`. |
| `TraceTests` | provider வழியாக ஒரே trace ID மற்றும் parent இணைப்புகள்; `tracestate`உணர்திறன் கொண்ட baggage நீக்கப்படும். |
| `DroppedResponseTests` | அதே operation key-ஐக் கொண்ட புதிய request ID ஒரு booking-ஐ மட்டுமே உருவாக்கும். |
| `DemoTests` | `client.py` பாடத்தில் ஆவணப்படுத்தப்பட்ட வெளியீட்டை அச்சிடுகிறது. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
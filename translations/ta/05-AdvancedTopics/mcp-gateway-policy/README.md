# கேட்வே கொள்கை: கேட்வே உண்மையில் அனுப்பும் கோரிக்கையை அங்கீகரித்தல்

> இந்தப் பாடம் பின்வருவதை இலக்காகக் கொண்டது: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

பல MCP செயலாக்கங்களில், சேவையகத்துக்கு முன்னால் ஒரு கேட்வே இருக்கும். கேட்வே போக்குவரத்தை வழிநடத்தி,
விகித வரம்புகளை விதித்து, அங்கீகரிக்கிறது; பெரும்பாலும் JSON-ஐ அலசாமலேயே. 2026-07-28 முதல்,
HTTP கிளையண்டுகள் JSON-RPC முறை, கருவி அல்லது வளத்தின் பெயர்,
மற்றும் தேர்ந்தெடுக்கப்பட்ட கருவி வாதங்கள் ஆகியவற்றை HTTP தலைப்புகளில் நகலெடுக்கின்றன; இதனால் கேட்வேகள் இதை
குறைந்த செலவில் செய்யலாம். அந்தத் தலைப்புகள் கிளையண்ட் முன்வைக்கும் கூற்றுகள்; உண்மைகள் அல்ல. இந்த ஆய்வகத்தில்,
தலைப்புகள் உடலுடன் பொருந்துகின்றன என்பதை நிரூபித்து, டோக்கனை அங்கீகரித்து, பின்னர்
அனுப்பப்படும் டோக்கன் மற்றும் உடலை அடிப்படையாகக் கொண்டு அங்கீகரிக்கும் கேட்வே ஒன்றை உருவாக்குகிறீர்கள்;
தலைப்பை மட்டும் ஒருபோதும் அடிப்படையாகக் கொள்ளாது.

அலுவலகக் கட்டிடத்தின் முன்வரவேற்பை நினைத்துப் பாருங்கள். உங்கள் வருகையாளர் அடையாள அட்டையில் “3வது தளம்,
சாமுடன் சந்திப்பு” என்று உள்ளது. அந்த அட்டை, வருகையாளர் பதிவேட்டிலுள்ள முன்பதிவுடன் பொருந்துகிறதா என்று காவலர் சரிபார்த்து,
உங்கள் அடையாள அட்டையைச் சரிபார்த்து, முன்பதிவையும் அடையாள அட்டையையும் அடிப்படையாகக் கொண்டு முடிவெடுக்கிறார்.
முன்பதிவுடன் முரண்படும் அட்டை இருந்தால், நீங்கள் மீண்டும் வரவேற்புக்குச் செல்ல வேண்டும்;
அட்டை மட்டும் இருந்தால் எந்தக் கதவும் திறக்காது.

## கற்றல் நோக்கங்கள்

- JSON-RPC உடலுடன் சரிபார்த்து, பொருந்தாமையை HTTP 400 மூலம் நிராகரிக்கவும் `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`மற்றும் `Mcp-Param-*`
  JSON-RPC உடலுடன் சரிபார்த்து, பொருந்தாமையை HTTP 400 மூலம் நிராகரிக்கவும் `-32020`.
- ரகசியமற்ற கருவி வாதத்தை `x-mcp-header`குறிப்பிட்டு, விவரக்குறிப்பு தடைசெய்யும்
  குறிப்புகளை அறிந்துகொள்ளவும்.
- அங்கீகாரத்தை (கையொப்பம், வழங்குநர், பார்வையாளர், காலாவதி) ஆகியவற்றிலிருந்து தனியாக
  அங்கீகரிப்பை (வரம்புகள்)ஆகியவற்றிலிருந்து பிரித்து, பிரதிபலிக்கப்பட்ட தலைப்புகள் ஒருபோதும் அணுகலை வழங்காது என்பதை நிரூபிக்கவும்.
- சவாலைத் திருப்பி அளித்து, பின்னர் வரம்புக்குட்பட்ட படிநிலை உயர்வைச் செயல்படுத்தி `403 insufficient_scope` சவாலைத் திருப்பி அளித்து, பின்னர் வரம்புக்குட்பட்ட படிநிலை உயர்வைச் செயல்படுத்தி
  தேவையான வரம்புகளின் ஒன்றியத்தைக் கோரவும்; பயனர் மறுத்தால் அதைக் கையாளவும்.
- W3C-ஐ எடுத்துச் செல்லவும் `traceparent`, `tracestate`மற்றும் `baggage` MCP இடைநிலையைக் கடந்து
  கீழ்நிலை வழங்குநருக்குக் கொண்டு சென்று, வழியில் உணர்வுப்பூர்வமான கூடுதல் தகவல்களை நீக்கவும்.
- பதில் தொலைந்துபோன எழுத்துச் செயல்பாட்டை, புதிய கோரிக்கை ID மற்றும் அதே
  செயல்பாட்டு விசையுடன் மீண்டும் முயற்சி செய்யவும்; இதனால் எழுத்துச் செயல்பாடு ஒருமுறை மட்டுமே நடைபெறும்.

## முன்நிபந்தனைகள்

நிறைவு செய்யவும் [OAuth-ஆல் பாதுகாக்கப்பட்ட MCP வாழ்த்துச் செய்தி](../mcp-oauth2-demo/README.md),
[MCP கருவிக் கோரிக்கைகளை வழிநடத்துதல்](../mcp-routing/README.md)மற்றும்
[நிலையற்ற கோரிக்கைகளும் வெளிப்படையான கைப்பிடிகளும்](../../03-GettingStarted/17-stateless-core/README.md).
இந்த [CIMD அங்கீகார மாதிரி](../../02-Security/samples/cimd-dcr-auth/README.md)
இந்த ஆய்வகம் உருவாக்கும் தலைப்பு மற்றும் RFC 9207 சரிபார்ப்புகளை அறிமுகப்படுத்துகிறது.

| மொழி | இயக்கநேரம் | பின் செய்யப்பட்ட SDK | வழிமுறைகள் |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python தீர்வு](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` மற்றும் `@modelcontextprotocol/client` 2.4.0 | [TypeScript தீர்வு](solution/typescript/README.md) |

உங்களுக்கு மேகச் சந்தாவோ, உண்மையான அடையாள வழங்குநரோ, உற்பத்திச் சூழல் சான்றுகளோ தேவையில்லை.
எல்லாமும் இதில் இயங்கும் `127.0.0.1` கையொப்பமிடும் விசை வேண்டுமென்றே பொதுவாக்கப்பட்ட உள்ளூர் வழங்குநருடன்; எனவே அதை ஒருபோதும் மீண்டும் பயன்படுத்தாதீர்கள். இந்தப் பாடத்தின் இறுதியில் உள்ள Azure API Management கொள்கை
கையொப்பமிடும் விசை வேண்டுமென்றே பொதுவாக்கப்பட்ட உள்ளூர் வழங்குநருடன்; எனவே அதை ஒருபோதும் மீண்டும் பயன்படுத்தாதீர்கள். இந்தப் பாடத்தின் இறுதியில் உள்ள Azure API Management கொள்கை
விருப்பத் தேர்வாகும்; சோதிக்கப்படாதது.

## கோரிக்கை எவ்வாறு பாய்கிறது

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

ஒவ்வொரு தீர்விலும் ஒரே நான்கு பகுதிகள் உள்ளன:

| பகுதி | Python | TypeScript | அது என்ன செய்கிறது |
| --- | --- | --- | --- |
| கேட்வே | `gateway.py` | `src/gateway.ts` | சரிபார்க்கிறது, அங்கீகரிக்கிறது, அனுமதி வழங்குகிறது, ஒரு span-ஐப் பதிவு செய்கிறது, மேலும் சரிபார்த்த அதே பைட்டுகளை அனுப்புகிறது. |
| MCP சேவையகம் | `server.py` | `src/server.ts` | வெளிப்படுத்துகிறது `get_forecast(region)` மற்றும் `book_slot(operation_key, region, slot)`ஆகியவற்றை; வரம்புகளை மீண்டும் சரிபார்த்து, வழங்குநரை அழைக்கிறது. |
| ஹோஸ்ட் கிளையண்ட் | `client.py` | `src/client.ts` | தலைப்புகளைப் பிரதிபலிக்கிறது, வரம்புகளைப் படிநிலையாக உயர்த்துகிறது, trace context-ஐப் பரப்புகிறது, தொலைந்த பதில்களைப் பாதுகாப்பாக மீண்டும் முயற்சிக்கிறது. |
| ஆய்வக வழங்குநர் | `tokens.py` | `src/tokens.ts` | HS256 டோக்கன்களை உருவாக்கி சரிபார்க்கிறது; போலியான ஒப்புதல் மற்றும் குறியீட்டுப் பரிமாற்றத்தையும் செய்கிறது. |

## ஆய்வகத்தை இயக்கவும்

இதிலிருந்து [`solution/python`](solution/python/README.md)பின் செய்யப்பட்ட SDK-ஐ நிறுவி
ஹோஸ்ட் கிளையண்டை இயக்கவும். இது வழங்குநர், MCP சேவையகம், கேட்வே ஆகியவற்றைத் தொடங்கும்
இலவச loopback போர்ட்களில்.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

எதிர்பார்க்கப்படும் வெளியீடு:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| வெளியீடு | அது காட்டுவது |
| --- | --- |
| `tools/list` | எந்தக் கருவியும் விலக்கப்படவில்லை; எனவே இரு `x-mcp-header` குறிப்புகளும் செல்லுபடியாகும். |
| `same_trace` | சேவையகத்தின் span, ஹோஸ்டின் trace ID-ஐப் பகிர்கிறது. |
| `provider hop` | ஹோஸ்ட் அனுப்பியது `tenant=contoso,user.email=alice@example.com`. அனுமதிப்பட்டியலில் உள்ள `tenant` உறுப்பினர் மட்டுமே வழங்குநரை அடைந்தார். |
| `step-up consent` | டோக்கனில் இருந்தது `forecast:read`. `book_slot` சவால் கேட்டது `slots:book`, மேலும் கிளையண்ட் இரண்டின் வரம்புகளின் ஒன்றியத்தையும் கோரியது. |
| `book_slot` | முன்பதிவு உறுதிசெய்யப்பட்ட பிறகு, கேட்வே முதல் பதிலை நீக்கியது. மீண்டும் முயற்சித்தபோது புதிய கோரிக்கை ID-யும் அதே செயல்பாட்டு விசையும் பயன்படுத்தப்பட்டதால், இரண்டாவது முன்பதிவை உருவாக்காமல் சேமிப்பகம் முன்பதிவை மீண்டும் வழங்கியது. |

TypeScript தீர்வில் சோதனைகள் மட்டுமே உள்ளன. இதிலிருந்து
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## வழிநடத்தல் தலைப்புகளை உடலுடன் சரிபார்க்கவும்

Streamable HTTP கிளையண்ட் ஒவ்வொரு POST கோரிக்கையிலும் இந்தத் தலைப்புகளை அனுப்புகிறது. கேட்வே ஒன்று
JSON-ஐ அலசாமலேயே அவற்றைப் படிக்க முடியும்; எனவே அவை உண்மையா என்பதை முதலில் நிரூபிக்க வேண்டும்.

| தலைப்பு | உடல் மூலம் | தேவைப்படும் இடம் |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ஒவ்வொரு கோரிக்கையிலும் |
| `Mcp-Method` | `method` | ஒவ்வொரு கோரிக்கையிலும் |
| `Mcp-Name` | `params.name` | `tools/call` மற்றும் `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

எதையும் குறிப்பிடாத முறை, எடுத்துக்காட்டாக `tools/list` அல்லது `server/discover`, அதற்கு
`Mcp-Name`இல்லை; கேட்வே அதை ஏற்றுக்கொள்கிறது:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

செல்லுபடியாகும் கோரிக்கையிலிருந்து தொடங்கி ஒரு விஷயத்தை மாற்றுங்கள்; கேட்வே அதை நிராகரிக்கும்
எதையும் அனுப்புவதற்கு முன். இவையே
[2.x பாதுகாப்பு மாதிரி](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
தன் சேவையகத்துக்கு அனுப்பும் அதே எதிர்மறைச் சோதனைகள்:

| செல்லுபடியாகும் கோரிக்கையில் செய்யும் மாற்றம் | முடிவு | Python சோதனை |
| --- | --- | --- |
| நீக்கவும் `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| அனுப்பவும் `Mcp-Method: tools/list` இதனுடன் `tools/call` உடல் | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| அனுப்பவும் `tools/call` இல்லாமல் `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| அனுப்பவும் `resources/read` இதனுடன் `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| நீக்கவும் `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| அனுப்பவும் `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` இதனுடன் `data.supported` | `test_older_protocol_version_rejected_400_32022` |

மேலுள்ள செல்லுபடியாகும் `tools/list` கோரிக்கை, இதில் `Mcp-Name`இல்லை; அது
`test_tools_list_without_mcp_name_passes`.

இதற்கு `resources/read`, `Mcp-Name` URI-ஐக் கொண்டுள்ளது; எடுத்துக்காட்டாக
`Mcp-Name: forecast://regions`. எளிய ASCII ஆக அனுப்ப முடியாத மதிப்பு
என்ற `=?base64?...?=` குறியீட்டு மதிப்பைப் பயன்படுத்தும்; ஒப்பிடுவதற்கு முன் கேட்வே அதை மறைகுறியாக்கும்.

கேட்வே தனது சரிபார்ப்புகளை ஒரு நிலையான வரிசையில் செய்கிறது; ஒவ்வொரு தோல்வியும்
எதுவும் அனுப்பப்படுவதற்கு முன்பே கோரிக்கையை நிறுத்தும்:

1. உலாவி கோரிக்கையை நிராகரிக்கவும் `Origin` (403), JSON அல்லாத உடலை நிராகரிக்கவும் (415), அல்லது அளவை மீறும் உடலை நிராகரிக்கவும்
   64 KB (413).
2. Bearer டோக்கனை அங்கீகரிக்கவும் (401).
3. ஒரு JSON-RPC கோரிக்கையைப் பாகுபடுத்தவும் (`-32700` அல்லது `-32600`).
4. மீண்டும் வரும் வழிநடத்தல் தலைப்பை, விடுபட்ட `MCP-Protocol-Version`
   (`-32020`)ஐ, அல்லது கேட்வே ஆதரிக்காத பதிப்பை நிராகரிக்கவும் (`-32022`).
5. உடலுடன் `Mcp-Method` மற்றும் `Mcp-Name` ஆகியவற்றைச் சரிபார்க்கவும் (`-32020`).
6. கேட்வே கொள்கையில் கருவி அல்லது முறையைத் தேடவும். பட்டியலிடப்படாதவை அனைத்தும் நிராகரிக்கப்படும்
   403 `access_denied`.
7. ஒவ்வொரு `Mcp-Param-*` தலைப்பையும் கருவி வாதங்களுடன் ஒப்பிட்டுச் சரிபார்க்கவும் (`-32020`).
8. வரம்புகளைச் சரிபார்க்கவும் (403 `insufficient_scope`).
9. கேட்வே span-ஐப் பதிவு செய்து, சரிபார்க்கப்பட்ட பைட்டுகளை அனுப்பவும்.

உடலுடன் முரண்படும் தலைப்பு HTTP 400 மற்றும் JSON-RPC பிழையைத் தரும்;
எடுத்துக்காட்டாக:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## ரகசியமற்ற வாதத்தை இதனுடன் பிரதிபலிக்கவும் `Mcp-Param-Region`

ஒரு சேவையகம், கருவி வாதத்தை `Mcp-Param-{Name}`
தலைப்பில் நகலெடுக்குமாறு கிளையண்டுகளைக் கேட்கலாம். வானிலை முன்னறிவிப்புக்கான பகுதி ரகசியமானதல்ல; எனவே Python சேவையகம் அதைக் குறிப்பதாகச் சொல்கிறது:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` பின்னர் இந்தப் பண்பு ஸ்கீமாவைத் திருப்பி அளிக்கிறது; கிளையண்ட் ஒவ்வொரு அழைப்பிலும்
`Mcp-Param-Region: north` என்பதை அனுப்புகிறது:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

மதிப்பு காலியாக இருந்தாலோ, RFC 9110 டோக்கனாக இல்லாவிட்டாலோ, அல்லது எழுத்து வடிவ வேறுபாட்டைப் பொருட்படுத்தாமல் மற்றொரு குறிப்பை மீண்டும் கொண்டிருந்தாலோ, விவரக்குறிப்பின்படி அந்தக் குறிப்பு செல்லாது.
மதிப்பு காலியாக இருந்தாலோ, RFC 9110 டோக்கனாக இல்லாவிட்டாலோ, அல்லது எழுத்து வடிவ வேறுபாட்டைப் பொருட்படுத்தாமல் மற்றொரு குறிப்பை மீண்டும் கொண்டிருந்தாலோ, விவரக்குறிப்பின்படி அந்தக் குறிப்பு செல்லாது.
மேலும் இது செல்லாது `number`, `object`அல்லது `array` அளவுருவில், அல்லது பண்பின் வழியாக அடையும்
அணுகப்படும் `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
அல்லது `$ref`வழியாகவும் செல்லாது. தவறான குறிப்பு கொண்ட கருவியை கிளையண்டுகள் தங்கள்
கருவிப் பட்டியலிலிருந்து நீக்க வேண்டும். Python SDK இதைவிடக் கடுமையாகச் செயல்பட்டு, அந்தக் கருவியைப் பதிவு செய்ய மறுக்கிறது.

> [!IMPORTANT]
> ப்ராக்ஸிகள், சுமைச் சமநிலைப்படுத்திகள், பதிவுகள் ஆகியவை தலைப்பு மதிப்புகளைக் காண முடியும். ஒருபோதும்
> கடவுச்சொல், API விசை, டோக்கன் அல்லது தனிப்பட்ட தரவைக் குறிப்பாகச் சேர்க்காதீர்கள். விவரக்குறிப்பு
> **செய்யக்கூடாது** என்று கூறுகிறது.

கேட்வே, தனக்குத் தெரியாத `Mcp-Param-*` தலைப்பையும் அனுப்புகிறது; இதை
விவரக்குறிப்பு கோருகிறது. ஆனால் அந்தத் தலைப்பு கொள்கை முடிவை ஒருபோதும் மாற்றாது.

## முதலில் அங்கீகரித்து, பின்னர் உடலின் அடிப்படையில் அனுமதி வழங்கவும்

கேட்வே இரண்டு தனித்த சோதனைகளைச் செய்கிறது; ஒவ்வொரு தோல்வியையும் தனித்தனியாகச் சோதிக்கும் சோதனை உள்ளது.
கேட்வே இரண்டு தனித்த சோதனைகளைச் செய்கிறது; ஒவ்வொரு தோல்வியையும் தனித்தனியாகச் சோதிக்கும் சோதனை உள்ளது.

**அங்கீகாரம்** “யார் அழைக்கிறார்கள்?” என்ற கேள்விக்குப் பதிலளிக்கிறது. கேட்வே சரிபார்ப்பது
கையொப்பம், `iss`, `aud`மற்றும் `exp`ஆகியவற்றை. வேறு வழங்குநரிடமிருந்து வந்த டோக்கன், எல்லா வரம்புகளையும் கொண்டிருந்தாலும் தோல்வியடையும்;
மேலும் வேறு வளத்துக்காக உருவாக்கப்பட்ட டோக்கனும் தோல்வியடையும்; ஏனெனில் பார்வையாளர் இந்தக் கேட்வேயின் URL ஆக இருக்க வேண்டும்.
இரண்டுக்கும் பிழைக் குறியீடு இல்லாத 401 பதில் கிடைக்கும் `invalid_token`.
டோக்கன் இல்லாத கோரிக்கைக்கு, பிழைக் குறியீடு இல்லாத 401 பதிலும், இதனுடன் `scope` மற்றும்
`resource_metadata` கிடைக்கும்; எனவே தொடங்க வேண்டிய இடம் கிளையண்டுக்குத் தெரியும்:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**அங்கீகரிப்பு** “இந்த அழைப்பாளர், உடல் கோருவதைக் செய்யலாமா?” என்ற கேள்விக்குப் பதிலளிக்கிறது. கேட்வே
உடலிலிருந்து கருவியின் பெயரைப் படிக்கிறது (தலைப்புகள் அதனுடன் பொருந்துகின்றன என்பதை உறுதிப்படுத்திய பிறகு) மற்றும்
தேவையான வரம்பைத் தேடுகிறது. `slots:admin` என்பது குறிக்கிறது `slots:book`, ஏனெனில்
வரம்புகளின் படிநிலைகளையும் சேவையகங்கள் கணக்கில் கொள்ள வேண்டும். வரம்பு இல்லாவிட்டால், செயல்பாட்டுக்குத் தேவையான எல்லா வரம்புகளையும் பட்டியலிடும் ஒற்றைச் சவால் வழங்கப்படும்:
வரம்பு இல்லாவிட்டால், செயல்பாட்டுக்குத் தேவையான எல்லா வரம்புகளையும் பட்டியலிடும் ஒற்றைச் சவால் வழங்கப்படும்:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

பிரதிபலிக்கப்பட்ட தலைப்புகள் ஒருபோதும் அனுமதி வழங்காது. தலைப்புகளில்
`get_forecast` என்று இருந்தும், உடல் அழைப்பது `book_slot` என்றால், வரம்பு தொடர்பான எந்தத் தர்க்கமும் இயங்குவதற்கு முன்பே
தலைப்பு சரிபார்ப்பு தோல்வியடையும். அழைப்பாளரின் அடையாளம் டோக்கனின் `sub`
கூற்றிலிருந்து மட்டுமே பெறப்படுகிறது. கேட்வே இதைப் புறக்கணித்து, அனுமதிப்பட்டியலில் உள்ள `clientInfo` தலைப்புகளை மட்டுமே அனுப்புகிறது; எனவே
போன்ற தலைப்பு `X-User: admin` சேவையகத்தை ஒருபோதும் அடையாது.

MCP சேவையகம் அதே டோக்கனை மீண்டும் சரிபார்த்து, வரம்புகளையும் மீண்டும் சரிபார்க்கிறது; எனவே கேட்வேயைத் தவிர்த்துச் செல்லும் கோரிக்கையாலும் டோக்கன் அனுமதிப்பதைவிட அதிகமாகச் செய்ய முடியாது.
சேவையகம் வழங்குநரை அழைக்கும்போது, பயனரின் டோக்கனை ஒருபோதும் பயன்படுத்தாமல், தனது சொந்தச் சான்றைப் பயன்படுத்துகிறது.
சேவையகம் வழங்குநரை அழைக்கும்போது, பயனரின் டோக்கனை ஒருபோதும் பயன்படுத்தாமல், தனது சொந்தச் சான்றைப் பயன்படுத்துகிறது.

## வரம்பு இல்லாதபோது படிநிலை உயர்த்தவும்

ஹோஸ்டுக்குக் கிடைக்கும்போது `403 insufficient_scope`, அது:

1. இதிலிருந்து படிக்கிறது `scope` சவாலிலிருந்து.
2. முன்னதாகக் கோரிய வரம்புகளையும் சவாலில் கேட்கப்பட்ட வரம்புகளையும் ஒன்றிணைத்துத்
   கோருகிறது. Python-இல், `union_scopes()` இலிருந்து `mcp.client.auth.utils` இதைச் செய்கிறது.
3. ஒப்புதல் செயல்முறையை இயக்குகிறது. ஆய்வக வழங்குநர், சோதனையால் ஒப்புதல் அளிக்க, மறுக்க, அல்லது சில வரம்புகளை மட்டும் வழங்க அமைக்கக்கூடிய ஒப்புதல் callback-ஐ அழைக்கிறது.
   ஒப்புதல் செயல்முறையை இயக்குகிறது. ஆய்வக வழங்குநர், சோதனையால் ஒப்புதல் அளிக்க, மறுக்க, அல்லது சில வரம்புகளை மட்டும் வழங்க அமைக்கக்கூடிய ஒப்புதல் callback-ஐ அழைக்கிறது.
4. சரிபார்க்கிறது `iss` அங்கீகாரப் பதிலில் பதிவு செய்யப்பட்ட issuer-உடன் ஒப்பிட்டு
   குறியீட்டை redeem செய்வதற்கு முன் (RFC 9207).
5. புதிய token மற்றும் புதிய request ID-ஐப் பயன்படுத்தி அசல் கோரிக்கையை ஒருமுறை மீண்டும் முயற்சிக்கிறது.

client ஒவ்வொரு server மற்றும் operation-க்கும் ஒரு step-up-ஐ மட்டுமே அனுமதிக்கிறது. பயனர்
மறுத்தால், client எழுப்புகிறது `StepUpDeclined`, தனது தற்போதைய token-ஐ வைத்துக்கொண்டு,
அந்த operation-க்காக மீண்டும் கேட்காது. பழைய token ஏற்கனவே அனுமதித்த அழைப்புகள்
தொடர்ந்து செயல்படும். issuer சில scopes-ஐ மட்டுமே வழங்கினால், மீண்டும் முயற்சிப்பது
மீண்டும் தோல்வியடையும்; சுழற்சியில் தொடராமல் client நிறுத்திக்கொள்கிறது.

> [!NOTE]
> lab issuer-இல் browser redirect, PKCE, discovery அல்லது client
> பதிவு இல்லை. இது consent, union, `iss`மற்றும் retry தர்க்கத்தை மட்டுமே காட்டுகிறது. முழுமையான
> authorization code flow-க்கு [CIMD authorization sample-ஐ](../../02-Security/samples/cimd-dcr-auth/README.md)
> அல்லது உண்மையான identity provider-ஐப் பயன்படுத்தவும்.

## MCP hop முழுவதும் trace-ஐத் தொடரவும்

host, request-இன் `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ஒவ்வொரு hop-உம் அதே trace ID மற்றும் புதிய span ID-யுடன் child span-ஐத் தொடங்குகிறது:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway body-ஐ மாற்றமின்றி அனுப்புவதால், gateway மற்றும் server spans ஆகியவை sibling-களாக இருக்கின்றன; எனவே
மாறாமல் இருப்பதால், `_meta.traceparent` இன்னும் host span-ஐக் குறிக்கிறது. gateway-ஐ
server-இன் parent ஆக்க, அது தான் சரிபார்த்த body-ஐ மாற்றியமைக்க வேண்டியிருக்கும்.
சரிபார்த்தது.

provider hop-இல், server trace-ஐ நிலையான HTTP headers-இல் அனுப்புகிறது. அது
அனுப்புவது `tracestate` பாகுபடுத்தப்பட்டிருக்கும்போது மட்டுமே `traceparent` ; மேலும் அனுமதிப்பட்டியலில் உள்ள baggage keys-ஐ மட்டுமே வைத்துக்கொள்கிறது. அது semicolon-ஆல் பிரிக்கப்பட்ட member properties-ஐ நீக்குகிறது
ஏனெனில் key அனுமதிப்பட்டியல் அந்த properties-ஐ அனுமதிப்பதில்லை. இதனால்
இரண்டும் தனி member-ஆகவும்,
`user.email` இல் உள்ள property-ஆகவும் விடுபடுகின்றன. தவறான வடிவிலுள்ள `tenant`அழைப்பைத் தோல்வியடையச் செய்யாது. server புதிய trace-ஐத் தொடங்கி,
`traceparent` ஐ நீக்குகிறது; W3C Trace Context இதையே கோருகிறது.
`tracestate`இழந்த பதிலை, இரண்டாவது பக்கவிளைவு இல்லாமல் மீண்டும் முயற்சிக்கவும்

## 2026-07-28 அன்று, உடைந்த response stream நடுவில் உள்ள request-ஐ இழக்கிறது. தானியங்கிய

மீள
இயக்கம் இல்லை. client புதிய `Last-Event-ID` request ID-யுடன் கோரிக்கையை மீண்டும் அனுப்ப வேண்டும்; ஆகவே உங்கள் application அந்த retry-ஐப் பாதுகாப்பானதாக்க வேண்டும்.
சோதனை gateway ஒரு

அழைப்பை அனுப்பி, booking-ஐ commit செய்ய அனுமதித்து, `book_slot` பிறகு வெற்று event stream-ஐத் திருப்பியனுப்புகிறது. client பதிலைப் பெறாமல்,
எழுப்புகிறது. பின்னர் அதே arguments-ஐ, அதே
`ResponseLost`உட்பட, புதிய JSON-RPC ID-யின் கீழ் அனுப்புகிறது. booking store, அழைப்பாளர்
`operation_key`மற்றும் operation key ஆகியவற்றின் அடிப்படையில் பதிவுசெய்யப்படுவதால், மீண்டும் booking செய்யாமல் முதல் booking-ஐ
உடன் திருப்பியளிக்கிறது. புதிய key பயன்படுத்தினால் இரண்டு முறை booking செய்யப்படும் என்பதைப் பொருந்தும் சோதனை காட்டுகிறது; வேறுபட்ட arguments-உடன் key-ஐ மீண்டும் பயன்படுத்தினால் தோல்வியடையும் என்பதையும் மற்றொரு சோதனை காட்டுகிறது. `replayed: true`
ஒவ்வொரு பயனர் நோக்கத்திற்கும், முதல்
முயற்சிக்கு முன்பே operation key-ஐ ஒருமுறை உருவாக்கி, அந்த நோக்கத்திற்கான ஒவ்வொரு retry-யிலும் அதையே மீண்டும் பயன்படுத்தவும்.

> [!TIP]
> நெறிமுறைத் தேவைகளும் ஆய்வக நடைமுறையும்
> விதி

## நிலை

| மூலம் | ஆய்வகச் சான்று | ஒவ்வொரு கோரிக்கையிலும் | அனுப்பவும்; மேலும் |
| --- | --- | --- | --- |
| ஒவ்வொன்றிலும் `Mcp-Method` ; மேலும் `Mcp-Name` REQUIRED `tools/call`, `resources/read`நிலையான request headers `prompts/get` | SEP-2243 | [Routing சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (விடுபட்ட அல்லது பொருந்தாத routing header-ஐ 400 மற்றும்) | உடன் நிராகரிக்கவும் |
| MUST `-32020` | Server சரிபார்ப்பு | [Routing சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | பிரதிபலிக்கப்பட்ட headers-ஐ நம்பியிருக்கும் இடைநிலை அமைப்பு, header இல்லாதபோது அல்லது பழைய version இருக்கும்போது நிராகரிக்கிறது |
| SHOULD | Server சரிபார்ப்பு | [Version சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Servers parameters-ஐக் குறிக்கலாம்; clients அவற்றைப் பிரதிபலித்து, தவறான annotations உள்ள tools-ஐ நீக்குகின்றன |
| MAY | MUST / Tool parameters-இலிருந்து வரும் தனிப்பயன் headers | [SEP-2243](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (சோதனைகள்) | `Mcp-Param` முக்கியமான parameters-ஐக் குறிக்க வேண்டாம் |
| SHOULD NOT | Tools: | [குறிக்கப்பட்ட ஒரே மதிப்பு `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` header மதிப்புகளை body-உடன் சரிபார்த்து, அடையாளம் காணப்படாத |
| headers-ஐ அனுப்பவும் `Mcp-Param-*` MUST | தனிப்பயன் headers-க்கான server நடத்தை | [சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` header-ஐச் சரிபார்த்து, தவறானதாக இருந்தால் 403-உடன் நிராகரிக்கவும் |
| MUST `Origin` பாதுகாப்பும் endpoint-உம் | Origin சோதனை | [token audience-ஐச் சரிபார்த்து, தவறான அல்லது காலாவதியான token-க்கு 401 திருப்பியளிக்கவும்](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | MUST |
| Token கையாளுதல் | அங்கீகாரச் சோதனைகள் | [client-இன் token-ஐ upstream API-க்கு அனுப்ப வேண்டாம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | MUST NOT |
| பாதுகாப்புக் கருத்துகள் | Provider credential சோதனை | [403-ஐத் திருப்பியளித்து,](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | மேலும் |
| ஒரே challenge-இல் தேவையான அனைத்து scopes-ஐயும் பட்டியலிடவும் `insufficient_scope`, `scope`SHOULD `resource_metadata`இயக்கநேரத்தில் போதிய scope இல்லாத பிழைகள் | Scope சோதனைகள் | [scope படிநிலைகளைக் கணக்கில் கொள்ளவும்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | MUST |
| Step-up authorization flow | சோதனை | [scopes-இன் ஒன்றியத்தைக் கோரி, அதிகபட்சம் சில முறை மீண்டும் முயற்சித்து, முயற்சிகளைக் கண்காணிக்கவும்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` SHOULD |
| Step-up authorization flow | Step-up சோதனைகள் | [இருந்தால், code-ஐ redeem செய்வதற்கு முன்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ஐச் சரிபார்க்கவும் |
| MUST `iss` Authorization response சரிபார்ப்பு | SEP-2468 | [RFC 9207 சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (இருந்தால்,) | மற்றும் |
| W3C வடிவங்களைப் பின்பற்ற வேண்டும் `traceparent`, `tracestate`MUST `baggage` SEP-414 | Trace சோதனைகள் | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (உடைந்த stream-இலிருந்து புதிய request ID-யுடன் கோரிக்கையை மீண்டும் அனுப்பவும்) | MUST |
| Changelog உருப்படி 9 | SEP-2575 | [கைவிடப்பட்ட response சோதனைகள்](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (அறியப்படாத tools-ஐ மறுக்கவும், அனுப்பப்படும் headers-ஐ அனுமதிப்பட்டியலிடவும், baggage-ஐ வடிகட்டவும், operation key-ஐப் பயன்படுத்தவும்) | நடைமுறை |
| இந்த ஆய்வகம் | அனைத்து சோதனைக் குழுக்களும் | சோதனைகளை Azure API Management-உடன் தொடர்புபடுத்தவும் | விருப்பத்தேர்வு |

## விருப்பத்தேர்வு (விருப்பத்தேர்வு)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Azure API-யின் அதே சரிபார்ப்புகளைச் சித்தரிக்கிறது
Management கொள்கையைப் பின்பற்றி
[APIM எல்லையை உள்ளமைக்கவும்](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
இது பயன்படுத்துகிறது `validate-jwt` அங்கீகாரத்திற்காக, உள்ளடக்கத்தை இதன் மூலம் பாகுபடுத்துகிறது
`preserveContent: true`ஒப்பிடுகிறது `Mcp-Method`, `Mcp-Name`மேலும்
`Mcp-Param-Region` உள்ளடக்கத்துடன், சரிபார்க்கப்பட்ட டோக்கனிலிருந்து scope-களைச் சரிபார்த்து
கோரிக்கையை இதன் மூலம் அனுப்புகிறது `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` சோதிக்கப்படாத விருப்பத் தேர்வாகும். இது deploy செய்யப்படவோ இயக்கப்படவோ இல்லை. இதைச் சோதிக்கவும்
> இதை நம்புவதற்கு முன், உற்பத்தி அல்லாத API Management instance-இல். இங்குள்ள
> Python மற்றும் TypeScript சோதனைகளே குறிப்புக்கான நடத்தையாகும்.

## நீங்கள் கவனிக்கும் SDK வேறுபாடுகள்

- **தவறான annotations:** Python பிழையை எழுப்புகிறது `InvalidSignature` நீங்கள் பதிவு செய்யும்போது
  கருவி. TypeScript 2.4.0 எச்சரிக்கையைப் பதிவு செய்துவிட்டு, அதை எப்படியும் பதிவு செய்கிறது; எனவே
  TypeScript சோதனை, gateway-இன் சொந்த annotation scanner-ஐச் சரிபார்க்கிறது.
- **வழிப்படுத்தல் சரிபார்ப்புகள்:** Python-இன் `classify_inbound_request()` சரிபார்ப்புகள் `Mcp-Name`.
  TypeScript SDK, அதன் இருப்பு மற்றும் பெயர் சரிபார்ப்புகளை உள்முறையாக வைத்திருப்பதால்,
  `src/gateway.ts` அவற்றைத் தானே செய்கிறது.
- **டோக்கன் இல்லாதபோது சவால்:** RFC 6750 பிரிவு 3.1 பரிந்துரைப்பது போல, டோக்கன் இல்லாதபோது இரு ஆய்வக gateway-களும் பிழைக் குறியீட்டை அனுப்புவதில்லை.
  TypeScript SDK-இன்
  சொந்த `requireBearerAuth` சேர்க்கிறது `invalid_token`.
- **இடவமைப்பு:** Python, gateway, server, provider ஆகியவற்றை மூன்று loopback listener-களாக இயக்குகிறது. TypeScript
  loopback-இல் gateway-ஐ மட்டும் இயக்கி,
  server மற்றும் provider-ஐ ஒரே செயல்முறைக்குள் அழைக்கிறது.

## நடத்தையைச் சரிபார்க்கவும்

Python-இல் 44 சோதனைகள் உள்ளன `test_gateway.py`மற்றும் TypeScript-இல் 27 சோதனைகள் உள்ளன
`test/gateway.test.ts`அவை offline-இல் இயங்குவதுடன், தற்காலிக loopback port-களைப் பயன்படுத்துகின்றன.

| அளவுகோல் | Python சோதனை | TypeScript சோதனை |
| --- | --- | --- |
| சரியான கோரிக்கையில் `Mcp-Name` தேர்ச்சி பெறுகிறது | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name இல்லாத list தேர்ச்சி பெறுகிறது" |
| `Mcp-Name` இதில் URI ஆகும் `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | கொண்டு வரப்படவில்லை |
| இல்லாத அல்லது பொருந்தாத `Mcp-Method` 400 பிழையைத் தருகிறது; மேலும் `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method இல்லாதது 400 மற்றும் -32020 உடன் நிராகரிக்கப்படுகிறது", "உள்ளடக்கத்துடன் ஒத்துப்போகாத Mcp-Method நிராகரிக்கப்படுகிறது" |
| இல்லாத அல்லது பொருந்தாத `Mcp-Name` நிராகரிக்கப்பட்டு, முன்னனுப்பப்படுவதில்லை | `test_missing_mcp_name_on_tools_call_rejected` | "ஒரு tools/கோரிக்கையில் Mcp-Name இல்லாதது நிராகரிக்கப்பட்டு, முன்னனுப்பப்படுவதில்லை" |
| நெறிமுறைப் பதிப்பு சரிபார்க்கப்படுகிறது | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "நெறிமுறைப் பதிப்பு இல்லாதபோது -32020 கிடைக்கிறது; பழைய பதிப்புக்கு -32022 கிடைக்கிறது" |
| மீண்டும் வரும் தலைப்புகள், `Origin`மற்றும் GET நிராகரிக்கப்படுகின்றன | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "மீண்டும் வரும் வழிப்படுத்தல் தலைப்பு நிராகரிக்கப்படுகிறது" |
| சரியான `Mcp-Param-Region` annotation பிரதிபலிக்கப்பட்டு சரிபார்க்கப்படுகிறது | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "பட்டியலிடப்பட்ட schema-வில் x-mcp-header உள்ளது; SDK client அதைப் பிரதிபலிக்கிறது" |
| தவறான annotation நிராகரிக்கப்படுகிறது | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "சரியான மற்றும் தவறான x-mcp-header annotation-கள்" |
| ஒரு தலைப்பு/உள்ளடக்கத்துடன் பொருந்தாமை அல்லது இல்லாமை `Mcp-Param` தலைப்பு நிராகரிக்கப்படுகிறது | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "உள்ளடக்கத்துடன் பொருந்தாத Region தலைப்பு நிராகரிக்கப்பட்டு, முன்னனுப்பப்படுவதில்லை", "Region தலைப்பு இல்லாதது நிராகரிக்கப்படுகிறது" |
| அடையாளம் காணப்படாத `Mcp-Param` தலைப்பு முன்னனுப்பப்படுகிறது; ஆனால் எதற்கும் அனுமதி அளிப்பதில்லை | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | கொண்டு வரப்படவில்லை |
| அங்கீகாரம்: டோக்கன், வழங்குநர், இலக்கு, காலாவதி அல்லது கையொப்பம் இல்லாமை | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "டோக்கன் இல்லாதபோது, resource metadata உடன் 401 கிடைக்கிறது; பிழைக் குறியீடு இல்லை", "எல்லா scope-களும் இருந்தாலும், தவறான வழங்குநரிடமிருந்து வந்த டோக்கனுக்கு 401 கிடைக்கிறது", "வேறொரு resource-க்கான டோக்கனுக்கு 401 கிடைக்கிறது", "காலாவதியான டோக்கனுக்கு 401 கிடைக்கிறது" |
| அங்கீகாரம்: வழங்குநரிலிருந்து தனியாக வைக்கப்பட்டுள்ள scope-கள் | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope இல்லாதபோது 403 கிடைக்கிறது insufficient_scope கோரிக்கைக்குத் தேவையான scope உடன் |
| திட்டமிடப்பட்ட தலைப்புகளும் `clientInfo` அங்கீகாரம் அளிப்பதில்லை | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "திட்டமிடப்பட்ட தலைப்புகள் அங்கீகாரம் அளிப்பதில்லை: தலைப்புகள் அனுமதிக்கப்பட்ட கருவியைக் குறிப்பிடுகின்றன, ஆனால் உள்ளடக்கம் வேறொன்றைக் குறிப்பிடுகிறது", "அடையாளம் clientInfo அல்லது தலைப்பிலிருந்து அல்ல, டோக்கனிலிருந்தே பெறப்படுகிறது" |
| server மீண்டும் scope-களைச் சரிபார்க்கிறது | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway-ஐத் தவிர்த்தாலும் server scope-களை மீண்டும் சரிபார்க்கிறது" |
| கூடுதல் அனுமதி: சவால், ஒப்புதல், ஒன்றிணைப்பு, ஒரு மறுமுயற்சி | `test_step_up_challenge_consent_union_and_single_retry` | "சவால், ஒப்புதல், scope-களை ஒன்றிணைத்தல் மற்றும் ஒரு மறுமுயற்சி" |
| கூடுதல் அனுமதி மறுப்பு, ஏற்கெனவே உள்ள அணுகலைத் தக்கவைத்து, சுழற்சியை ஏற்படுத்தாது | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "மறுப்பு ஏற்கெனவே உள்ள அணுகலைத் தக்கவைத்து, சுழற்சியை ஏற்படுத்தாது" |
| கூடுதல் அனுமதிக்கான மறுமுயற்சிகளுக்கு வரம்பு உண்டு | `test_step_up_bounded_when_issuer_grants_subset` | "வழங்குநர் scope-களின் ஒரு பகுதியை மட்டுமே வழங்கும்போது மறுமுயற்சிகளுக்கு வரம்பு உண்டு" |
| RFC 9207 `iss` குறியீடு பரிமாற்றத்திற்கு முன் சரிபார்க்கப்படுகிறது | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: தவறான அல்லது இல்லாத iss, token பரிமாற்றத்திற்கு முன்பே செயல்முறையை நிறுத்துகிறது" |
| அதே trace ID மற்றும் provider-க்கான சரியான parent இணைப்புகள் | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "அதே trace ID, புதிய span ID-கள், tracestate தக்கவைக்கப்படுகிறது, முக்கியமான baggage நீக்கப்படுகிறது" |
| `tracestate` தக்கவைக்கப்படுகிறது; முக்கியமான baggage நீக்கப்படுகிறது; பயனர் டோக்கன் முன்னனுப்பப்படுவதில்லை | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "அதே trace ID, புதிய span ID-கள், tracestate தக்கவைக்கப்படுகிறது, முக்கியமான baggage நீக்கப்படுகிறது" |
| தவறான `traceparent` புதிய trace-ஐத் தொடங்குகிறது | `test_malformed_traceparent_starts_new_trace_not_rejected` | "தவறான traceparent, அழைப்பைத் தோல்வியடையச் செய்வதற்குப் பதிலாக புதிய trace-ஐத் தொடங்குகிறது" |
| கைவிடப்பட்ட பதில்: புதிய ID, அதே key, ஒரு பக்க விளைவு, இல்லை `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "புதிய கோரிக்கை ID, அதே செயல்பாட்டு key, ஒரு முன்பதிவு" |
| மீண்டும் முயற்சிக்க வாய்ப்பில்லாத நிலையில் பதில் தொலைந்தால் எழுப்புவது `ResponseLost` | `test_fresh_key_retry_would_double_book` | "முயற்சிகள் தீர்ந்தபின் தொலைந்த பதில் ResponseLost ஆக வெளிப்படும்" |
| புதிய விசையால் இருமுறை முன்பதிவு செய்யப்படுகிறது; மறுபயன்படுத்தப்பட்ட விசையுடன் புதிய வாதங்களைக் கொடுத்தால் தோல்வியடைகிறது | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | மாற்றப்படவில்லை |
| ஆவணப்படுத்தப்பட்ட டெமோ வெளியீடு பொருந்துகிறது | `test_documented_demo_output` | பொருந்தாது |

## இந்த ஆய்வகம் உள்ளடக்காதவை

- உண்மையான அடையாள வழங்குநர், உலாவி வழிமாற்றங்கள், PKCE, அங்கீகாரச் சேவையகம்
  கண்டறிதல், கிளையன்ட் பதிவு மற்றும் புதுப்பிப்பு டோக்கன்கள்.
- ஒரு OpenTelemetry SDK மற்றும் ஏற்றுமதியாளர். இந்த ஆய்வகம் சோதனைகள் அவற்றை
  சரிபார்க்கக்கூடிய வகையில் ஸ்பான்களை நினைவகத்தில் பதிவு செய்கிறது.
- கேட்வேயில் பதில் தேக்ககப்படுத்தல். ஒவ்வொரு முடிவின் `cacheScope` ஐ ஒரு
  பகிரப்பட்ட இடைநிலை அதைத் தேக்ககப்படுத்துவதற்கு முன் சரிபார்க்கவும்.
- Tasks நீட்டிப்பு, விகித வரம்பு மற்றும் தயாரிப்பு சூழலுக்கான விசை மேலாண்மை.

## மூல ஆதார விவரங்கள்

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, மேலும்
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (தவறான `x-mcp-header` பதிவின்போது) மேலும்
  `src/mcp/client/auth/utils.py` (`union_scopes` மற்றும்
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) மற்றும்
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- இந்த ஆய்வகத்தின் முறைகள் பின்வருவனவற்றைப் பின்பற்றுகின்றன `02-Security/samples/cimd-dcr-auth` இந்த
  களஞ்சியத்தில், அதை மாற்றாமல்.
- [Streamable HTTP போக்குவரத்து](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [அங்கீகாரம்](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  மற்றும் [2026-07-28 மாற்றப் பதிவேடு](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), மேலும்
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

திரும்பிச் செல்லவும் [மேம்பட்ட தலைப்புகள் பாடங்களுக்கு](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
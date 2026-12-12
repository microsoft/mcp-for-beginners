# గేట్‌వే విధానం: గేట్‌వే నిజంగా ఫార్వర్డ్ చేసే అభ్యర్థనకు అనుమతి ఇవ్వండి

> ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

చాలా MCP అమరికల్లో సర్వర్‌కు ముందు గేట్‌వే ఉంటుంది. గేట్‌వే ట్రాఫిక్‌ను రూట్ చేస్తుంది,
రేట్ పరిమితులు విధిస్తుంది, అనుమతిస్తుంది; తరచుగా JSONను పార్స్ చేయకుండానే. 2026-07-28 నుంచి, HTTP క్లయింట్లు
JSON-RPC పద్ధతి, టూల్ లేదా రిసోర్స్ పేరు, ఎంచుకున్న టూల్ ఆర్గ్యుమెంట్లను HTTP హెడర్లలోకి కాపీ చేస్తాయి,
దీంతో గేట్‌వేలు ఈ పనులను తక్కువ ఖర్చుతో చేయగలవు. ఆ హెడర్లు క్లయింట్ చేసిన వాదనలు, వాస్తవాలు కావు. ఈ ల్యాబ్‌లో,
హెడర్లు బాడీతో సరిపోతాయని నిరూపించే, టోకెన్‌ను ధృవీకరించే, ఆపై టోకెన్ మరియు అది ఫార్వర్డ్ చేసే బాడీ ఆధారంగా మాత్రమే అనుమతి ఇచ్చే గేట్‌వేను మీరు నిర్మిస్తారు;
హెడర్ ఒక్కదాని ఆధారంగా ఎప్పుడూ కాదు.
ఒక కార్యాలయ భవనం ముందు రిసెప్షన్ డెస్క్‌ను ఊహించుకోండి. మీ సందర్శకుడి స్టిక్కర్‌పై "3వ అంతస్తు,
సామ్‌తో సమావేశం" అని ఉంది. ఆ స్టిక్కర్ సందర్శకుల రిజిస్టర్‌లోని బుకింగ్‌తో సరిపోతుందో కాపలాదారు తనిఖీ చేస్తాడు,

మీ ID కార్డును తనిఖీ చేసి, బుకింగ్ మరియు ID కార్డు ఆధారంగా నిర్ణయం తీసుకుంటాడు. బుకింగ్‌తో సరిపోని
స్టిక్కర్ ఉంటే మిమ్మల్ని రిసెప్షన్‌కు తిరిగి పంపిస్తారు; స్టిక్కర్ ఒక్కటితో ఏ తలుపూ తెరుచుకోదు.
నేర్చుకునే లక్ష్యాలు
తనిఖీ చేయండి
, మరియు

## JSON-RPC బాడీతో సరిపోల్చి, తేడా ఉంటే HTTP 400తో తిరస్కరించండి

- రహస్యం కాని టూల్ ఆర్గ్యుమెంట్‌కు `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`ను జోడించి, `Mcp-Param-*`
  స్పెసిఫికేషన్ నిషేధించే అనోటేషన్లను గుర్తించండి. `-32020`.
- ప్రామాణీకరణను అలాగే ఉంచండి `x-mcp-header`సంతకం, జారీదారు, ఆడియన్స్, గడువు
  అనుమతి నిర్ణయం నుంచి వేరుగా
- స్కోప్‌లు (మరియు, ప్రొజెక్ట్ చేసిన హెడర్లు ఎప్పుడూ యాక్సెస్ ఇవ్వవని నిరూపించండి.) ఒక
  చాలెంజ్‌ను తిరిగి ఇవ్వండి; ఆపై స్కోప్‌ల సమ్మేళనాన్ని అభ్యర్థించే, తిరస్కరించే వినియోగదారుని నిర్వహించే పరిమిత స్టెప్-అప్‌ను అమలు చేయండి. (W3C)ను తీసుకెళ్లండి, అలాగే
- MCP హాప్ దాటి `403 insufficient_scope` డౌన్‌స్ట్రీమ్ ప్రొవైడర్‌కు తీసుకెళ్లి, మార్గమధ్యంలో సున్నితమైన అదనపు సమాచారాన్ని తొలగించండి.
  ప్రతిస్పందన పోయినప్పుడు, కొత్త అభ్యర్థన IDతో, అదే ఆపరేషన్ కీని ఉపయోగించి రైట్‌ను మళ్లీ ప్రయత్నించండి,
- దాంతో రైట్ ఒక్కసారే జరుగుతుంది. `traceparent`, `tracestate`అవసరమైన ముందస్తు పరిజ్ఞానం `baggage` పూర్తి చేయండి
  OAuth-రక్షిత MCP గ్రీటింగ్
- MCP టూల్ అభ్యర్థనలను రూట్ చేయండి
  , మరియు

## స్టేట్‌లెస్ అభ్యర్థనలు, స్పష్టమైన హ్యాండిల్స్

ఈ పాఠంపై ఆధారపడే [CIMD ఆథరైజేషన్ నమూనా](../mcp-oauth2-demo/README.md),
[ఈ ల్యాబ్ విస్తరించే హెడర్ మరియు RFC 9207 తనిఖీలను పరిచయం చేస్తుంది.](../mcp-routing/README.md)భాష
[రన్‌టైమ్](../../03-GettingStarted/17-stateless-core/README.md).
పిన్ చేసిన SDK [సూచనలు](../../02-Security/samples/cimd-dcr-auth/README.md)
పైథాన్

| Python 3.13.17 | పైథాన్ పరిష్కారం | టైప్‌స్క్రిప్ట్ | Node.js 26.14.0 |
| --- | --- | --- | --- |
| మరియు | టైప్‌స్క్రిప్ట్ పరిష్కారం | `mcp==2.3.0` | [మీకు క్లౌడ్ సబ్‌స్క్రిప్షన్, నిజమైన గుర్తింపు ప్రొవైడర్ లేదా ప్రొడక్షన్](solution/python/README.md) |
| క్రెడెన్షియల్స్ అవసరం లేదు. ప్రతిదీ | లోకల్ ఇష్యూయర్‌తో నడుస్తుంది; దాని సంతకం కీ ఉద్దేశపూర్వకంగా పబ్లిక్‌గా ఉంటుంది, కాబట్టి దాన్ని ఎప్పుడూ మళ్లీ ఉపయోగించవద్దు. ఈ పాఠం చివర ఉన్న Azure API Management విధానం | `@modelcontextprotocol/server` ఐచ్ఛికమైన, పరీక్షించని అదనపు అంశం. `@modelcontextprotocol/client` 2.4.0 | [అభ్యర్థన ఎలా ప్రవహిస్తుంది](solution/typescript/README.md) |

ప్రతి పరిష్కారంలో ఒకే నాలుగు భాగాలు ఉంటాయి:
భాగం `127.0.0.1` పైథాన్
టైప్‌స్క్రిప్ట్
దాని పని

## గేట్‌వే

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

తనిఖీ చేసి, ప్రామాణీకరించి, అనుమతి ఇచ్చి, ట్రేస్ స్పాన్‌ను నమోదు చేసి, తనిఖీ చేసిన ఖచ్చితమైన బైట్‌లను ఫార్వర్డ్ చేస్తుంది.

| MCP సర్వర్ | బహిర్గతం చేస్తుంది | మరియు | , స్కోప్‌లను మళ్లీ తనిఖీ చేసి, ప్రొవైడర్‌ను పిలుస్తుంది. |
| --- | --- | --- | --- |
| హోస్ట్ క్లయింట్ | `gateway.py` | `src/gateway.ts` | హెడర్లను ప్రతిబింబిస్తుంది, స్కోప్‌లను స్టెప్-అప్ చేస్తుంది, ట్రేస్ కాంటెక్స్ట్‌ను పంపిస్తుంది, పోయిన ప్రతిస్పందనలను సురక్షితంగా మళ్లీ ప్రయత్నిస్తుంది. |
| ల్యాబ్ ఇష్యూయర్ | `server.py` | `src/server.ts` | HS256 టోకెన్‌లను జారీ చేసి, ధృవీకరిస్తుంది; నకిలీ సమ్మతి మరియు కోడ్ మార్పిడిని నిర్వహిస్తుంది. `get_forecast(region)` ల్యాబ్‌ను నడపండి `book_slot(operation_key, region, slot)`నుండి |
| పిన్ చేసిన SDKను ఇన్‌స్టాల్ చేసి | `client.py` | `src/client.ts` | హోస్ట్ క్లయింట్‌ను నడపండి. ఇది ప్రొవైడర్, MCP సర్వర్, గేట్‌వేలను |
| ఉచిత లూప్‌బ్యాక్ పోర్ట్‌లలో ప్రారంభిస్తుంది. | `tokens.py` | `src/tokens.ts` | ఆశించాల్సిన అవుట్‌పుట్: |

## అవుట్‌పుట్

ఇది ఏమి చూపిస్తుంది [`solution/python`](solution/python/README.md)ఏ టూల్ కూడా మినహాయించబడలేదు, కాబట్టి రెండింటి
అనోటేషన్లూ చెల్లుబాటు అవుతాయి.
సర్వర్ స్పాన్, హోస్ట్ ట్రేస్ IDనే పంచుకుంటుంది.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

హోస్ట్ పంపింది

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| . అనుమతుల జాబితాలో ఉన్న | సభ్యుడే ప్రొవైడర్‌ను చేరుకున్నాడు. |
| --- | --- |
| `tools/list` | టోకెన్‌లో `x-mcp-header` ఉంది. చాలెంజ్ |
| `same_trace` | ను కోరింది; క్లయింట్ రెండింటి స్కోప్‌ల సమ్మేళనాన్ని అభ్యర్థించింది. |
| `provider hop` | బుకింగ్ కమిట్ అయిన తర్వాత గేట్‌వే మొదటి ప్రతిస్పందనను తొలగించింది. మళ్లీ ప్రయత్నంలో కొత్త అభ్యర్థన ID, అదే ఆపరేషన్ కీ ఉపయోగించబడ్డాయి; అందువల్ల మరో బుకింగ్ సృష్టించకుండా స్టోర్ ముందరి బుకింగ్‌ను మళ్లీ అందించింది. `tenant=contoso,user.email=alice@example.com`టైప్‌స్క్రిప్ట్ పరిష్కారంలో పరీక్షలు మాత్రమే ఉన్నాయి. దీని నుంచి `tenant` రూటింగ్ హెడర్లను బాడీతో సరిపోల్చండి |
| `step-up consent` | Streamable HTTP క్లయింట్ ప్రతి POSTలో ఈ హెడర్లను పంపుతుంది. గేట్‌వే `forecast:read`JSONను పార్స్ చేయకుండానే వాటిని చదవగలదు, కాబట్టి ముందుగా అవి నిజమని నిరూపించాలి. `book_slot` హెడర్ `slots:book`బాడీ మూలం |
| `book_slot` | దీనిపై తప్పనిసరి |

ప్రతి అభ్యర్థన
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ప్రతి అభ్యర్థన

మరియు
ఏదీ సూచించని పద్ధతి, ఉదాహరణకు

| లేదా | , దానికి | ఉండదు; గేట్‌వే దాన్ని అంగీకరిస్తుంది: |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | చెల్లుబాటయ్యే అభ్యర్థనతో ప్రారంభించి ఒక అంశాన్ని మార్చండి; గేట్‌వే దాన్ని ఫార్వర్డ్ చేయకముందే తిరస్కరిస్తుంది |
| `Mcp-Method` | `method` | ఏదీ. ఇవే ఈ |
| `Mcp-Name` | `params.name` | `tools/call` సెక్యూరిటీ నమూనా సర్వర్‌కు పంపే ప్రతికూల సందర్భాలు: `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

చెల్లుబాటయ్యే అభ్యర్థనలో మార్పు `tools/list` ఫలితం `server/discover`పైథాన్ పరీక్ష
`Mcp-Name`తొలగించండి

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

పంపండి
తో
[బాడీ](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
పంపండి

| లేకుండా | పంపండి | తో |
| --- | --- | --- |
| తొలగించండి `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| పంపండి `Mcp-Method: tools/list` తో `tools/call` చెల్లుబాటయ్యే | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| పైన ఉన్న అభ్యర్థనలో `tools/call` లేకుండా `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| , అంటే `resources/read` ఉంటుంది `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| ఉదాహరణకు URIని తీసుకెళ్తుంది `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| . సాధారణ ASCIIగా పంపలేని విలువ `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` ను ఉపయోగిస్తుంది; గేట్‌వే పోల్చే ముందు దాన్ని డీకోడ్ చేస్తుంది. `data.supported` | `test_older_protocol_version_rejected_400_32022` |

గేట్‌వే తన తనిఖీలను ఒక స్థిర క్రమంలో నిర్వహిస్తుంది; ప్రతి వైఫల్యం `tools/list` ఫార్వర్డ్ చేయడానికి ముందే అభ్యర్థనను ఆపుతుంది: `Mcp-Name`బ్రౌజర్
`test_tools_list_without_mcp_name_passes`.

ను, JSON కాని బాడీ `resources/read`, `Mcp-Name` ను లేదా
`Mcp-Name: forecast://regions`64 KB కంటే పెద్ద బాడీని తిరస్కరించండి
బేరర్ టోకెన్‌ను ప్రామాణీకరించండి `=?base64?...?=` ఒక JSON-RPC అభ్యర్థనను పార్స్ చేయండి

లేదా
పునరావృత రూటింగ్ హెడర్‌ను, లేని

1. ను, లేదా గేట్‌వే మద్దతు ఇవ్వని వెర్షన్‌ను తిరస్కరించండి `Origin` (403)బాడీతో సరిపోల్చి (415)మరియు
   తనిఖీ చేయండి (413).
2. గేట్‌వే విధానంలో టూల్ లేదా పద్ధతిని వెతకండి. జాబితాలో లేనిదేదైనా (401).
3. తిరస్కరించబడుతుంది (`-32700` ప్రతి `-32600`).
4. హెడర్‌ను టూల్ ఆర్గ్యుమెంట్‌లతో సరిపోల్చి తనిఖీ చేయండి `MCP-Protocol-Version`
   (`-32020`)స్కోప్‌లನ್ನು ಪರಿಶీలించండి (`-32022`).
5. ಗೇಟ್‌వೇ ಸ್ಪ್ಯಾನ್ ದಾಖಲಿಸಿ, ధృవీకరించిన బైట్‌లను ఫార్వర్డ్ చేయండి. `Mcp-Method` బాడీతో సరిపోని హెడర్‌కు HTTP 400, JSON-RPC ఎర్రర్ వస్తాయి, `Mcp-Name` ఉదాహరణకు: (`-32020`).
6. రహస్యం కాని ఆర్గ్యుమెంట్‌ను
   403 `access_denied`.
7. తో ప్రతిబింబించండి `Mcp-Param-*` సర్వర్, టూల్ ఆర్గ్యుమెంట్‌ను (`-32020`).
8. హెడర్‌లోకి కాపీ చేయమని క్లయింట్లను అడగవచ్చు. వాతావరణ సూచన ప్రాంతం రహస్యం కాదు, కాబట్టి పైథాన్ సర్వర్ దానికి ఈ అనోటేషన్‌ను జోడిస్తుంది: (403 `insufficient_scope`).
9. తర్వాత ఈ ప్రాపర్టీ స్కీమాను తిరిగి ఇస్తుంది; క్లయింట్ ప్రతి కాల్‌తో

ను పంపుతుంది:
దాని విలువ ఖాళీగా ఉన్నా, RFC 9110 టోకెన్ కాకపోయినా, లేదా కేసును పరిగణించకుండా మరో అనోటేషన్ కేసును పునరావృతం చేసినా స్పెసిఫికేషన్ ప్రకారం అనోటేషన్ చెల్లదు. ఇది

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## కూ చెల్లదు, లేదా `Mcp-Param-Region`

పారామీటర్‌పైనా, లేదా ప్రాపర్టీ `Mcp-Param-{Name}`
ద్వారా చేరుకున్న దానిపైనా

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` లేదా
`Mcp-Param-Region: north` పైనా చెల్లదు. చెల్లని అనోటేషన్ ఉన్న టూల్‌ను క్లయింట్లు తమ

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

టూల్ జాబితా నుంచి తొలగించాలి. పైథాన్ SDK ఇంకా ముందుకెళ్లి, ఆ టూల్‌ను నమోదు చేయడానికి నిరాకరిస్తుంది.
ప్రాక్సీలు, లోడ్ బ్యాలెన్సర్లు, లాగ్‌లు హెడర్ విలువలను చూడగలవు. పాస్‌వర్డ్, API కీ, టోకెన్ లేదా వ్యక్తిగత సమాచారానికి ఎప్పుడూ అనోటేషన్ జోడించవద్దు. సర్వర్లు ఇలా చేయకూడదని స్పెసిఫికేషన్ చెబుతుంది
సిఫార్సు చేస్తుంది `number`, `object`. `array` గుర్తించని
హెడర్‌నూ గేట్‌వే ఫార్వర్డ్ చేస్తుంది; `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
స్పెసిఫికేషన్ కోరినట్లుగా. అయితే ఆ హెడర్ విధాన నిర్ణయాన్ని ఎప్పుడూ మార్చదు. `$ref`ప్రామాణీకరించండి; ఆపై బాడీ ఆధారంగా అనుమతి నిర్ణయించండి
గేట్‌వే రెండు వేర్వేరు తనిఖీలు నిర్వహిస్తుంది; ప్రతి వైఫల్యాన్ని విడివిడిగా పరీక్షిస్తుంది.

> [!IMPORTANT]
> ప్రామాణీకరణ
> "ఎవరు కాల్ చేస్తున్నారు?" అనే ప్రశ్నకు సమాధానం ఇస్తుంది. గేట్‌వే ఈ
> **సంతకం,** మరియు

లను ధృవీకరిస్తుంది. ప్రతి స్కోప్ ఉన్నా, మరో ఇష్యూయర్ జారీ చేసిన టోకెన్ విఫలమవుతుంది; `Mcp-Param-*` అలాగే మరో రిసోర్స్ కోసం జారీ చేసిన టోకెన్ కూడా విఫలమవుతుంది
ఎందుకంటే ఆడియన్స్ ఈ గేట్‌వే URL అయి ఉండాలి. రెండింటికీ 401 వస్తుంది

## టోకెన్ లేని అభ్యర్థనకు ఎర్రర్ కోడ్ లేకుండా 401 వస్తుంది; దానితో పాటు

మరియు
కూడా వస్తాయి, తద్వారా ఎక్కడ ప్రారంభించాలో క్లయింట్‌కు తెలుస్తుంది:

**అనుమతి నిర్ణయం** "ఈ కాలర్, బాడీ కోరిన పని చేయవచ్చా?" అనే ప్రశ్నకు సమాధానం ఇస్తుంది. గేట్‌వే
హెడర్లు సరిపోతున్నాయని నిర్ధారించిన తర్వాత `iss`, `aud`బాడీ నుంచి టూల్ పేరును చదివి `exp`అవసరమైన స్కోప్‌ను వెతుకుతుంది.
అంటే
, ఎందుకంటే `invalid_token`.
సర్వర్లు స్కోప్ శ్రేణులను పరిగణనలోకి తీసుకోవాలి. అవసరమైన స్కోప్ లేకపోతే, ఆ ఆపరేషన్‌కు కావలసిన ప్రతి స్కోప్‌ను పేర్కొనే ఒకే చాలెంజ్ వస్తుంది: `scope` ప్రొజెక్ట్ చేసిన హెడర్లు ఎప్పుడూ అనుమతి ఇవ్వవు. హెడర్లలో
`resource_metadata` అని ఉండి, బాడీ

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**ను కాల్ చేసే అభ్యర్థన** ఏ స్కోప్ లాజిక్ అమలుకాకముందే హెడర్ తనిఖీలో విఫలమవుతుంది. కాలర్ గుర్తింపు టోకెన్‌లోని
క్లెయిమ్ నుంచే వస్తుంది. గేట్‌వే (ను పట్టించుకోదు) మరియు
అనుమతుల జాబితాలోని ഹెడర్లను మాత్రమే ఫార్వర్డ్ చేస్తుంది; అందువల్ల `slots:admin` లాంటి హెడర్ సర్వర్‌కు చేరదు. `slots:book`MCP సర్వర్ అదే టోకెన్‌ను మళ్లీ ధృవీకరించి, స్కోప్‌లను మళ్లీ తనిఖీ చేస్తుంది; కాబట్టి గేట్‌వేను దాటిన అభ్యర్థన కూడా టోకెన్ అనుమతించిన దానికంటే ఎక్కువ చేయలేదు. సర్వర్ ప్రొవైడర్‌ను పిలిచినప్పుడు, వినియోగదారుడి టోకెన్‌ను ఎప్పుడూ కాకుండా తన స్వంత క్రెడెన్షియల్‌ను ఉపయోగిస్తుంది.
స్కోప్ లేనప్పుడు స్టెప్-అప్ చేయండి
హోస్ట్‌కు

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

వచ్చినప్పుడు, అది:
`get_forecast` చాలెంజ్ నుంచి `book_slot` ను చదువుతుంది.
ఇంతకుముందు తాను అడిగిన స్కోప్‌లు, చాలెంజ్‌లో అడిగిన స్కోప్‌ల సమ్మేళనాన్ని అభ్యర్థిస్తుంది. పైథాన్‌లో, `sub`
నుండి `clientInfo` ఇలా చేస్తుంది.
సమ్మతి ప్రక్రియను నిర్వహిస్తుంది. ల్యాబ్ ఇష్యూయర్, పరీక్ష ద్వారా ఆమోదం, తిరస్కారం లేదా కొన్ని స్కోప్‌లకే అనుమతి ఇవ్వగల సమ్మతి కాల్‌బ్యాక్‌ను పిలుస్తుంది. `X-User: admin` ఇది

కు
చేర్చుతుంది
అని

## చేసి

అనుమతిస్తుంది `403 insufficient_scope`తర్వాత

1. వస్తుంది `scope` ఇంకా
2. తనిఖీ
   చేస్తుంది `union_scopes()` మరియు `mcp.client.auth.utils` ఫార్వర్డ్
3. చేస్తుంది
   .
4. ధృవీకరిస్తుంది `iss` రికార్డ్ చేసిన ఇష్యూయర్‌కు వ్యతిరేకంగా ఆథరైజేషన్ ప్రతిస్పందనలోని
   కోడ్‌ను రిడీమ్ చేయడానికి ముందు (RFC 9207).
5. కొత్త టోకెన్ మరియు కొత్త అభ్యర్థన IDతో అసలు అభ్యర్థనను ఒక్కసారి మళ్లీ ప్రయత్నిస్తుంది.

ప్రతి సర్వర్ మరియు ఆపరేషన్‌కు క్లయింట్ ఒక స్టెప్-అప్‌ను మాత్రమే అనుమతిస్తుంది. వినియోగదారు
నిరాకరిస్తే, క్లయింట్ `StepUpDeclined`ను చూపించి, ఇప్పటికే ఉన్న టోకెన్‌ను అలాగే ఉంచుతుంది;
ఆ ఆపరేషన్ కోసం మళ్లీ ప్రాంప్ట్ చేయదు. పాత టోకెన్ ఇప్పటికే అనుమతించిన కాల్స్
పనిచేస్తూనే ఉంటాయి. ఇష్యూయర్ కొన్ని స్కోప్‌లను మాత్రమే మంజూరు చేస్తే, మళ్లీ ప్రయత్నం
మళ్లీ విఫలమవుతుంది; లూప్‌లో పడకుండా క్లయింట్ ఆగిపోతుంది.

> [!NOTE]
> ల్యాబ్ ఇష్యూయర్‌లో బ్రౌజర్ రీడైరెక్ట్, PKCE, డిస్కవరీ లేదా క్లయింట్
> రిజిస్ట్రేషన్ లేవు. ఇది సమ్మతి, యూనియన్, `iss`మరియు మళ్లీ ప్రయత్నించే తర్కాన్ని మాత్రమే చూపిస్తుంది. పూర్తి ఆథరైజేషన్ కోడ్ ఫ్లో కోసం
> ను ఉపయోగించండి [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> లేదా నిజమైన ఐడెంటిటీ ప్రొవైడర్‌ను ఉపయోగించండి.

## MCP హాప్ అంతటా ట్రేస్‌ను కొనసాగించండి

హోస్ట్ అభ్యర్థనలో W3C ట్రేస్ కాంటెక్స్ట్‌ను ఉంచుతుంది; `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

ప్రతి హాప్ అదే ట్రేస్ IDతో, కొత్త స్పాన్ IDతో చైల్డ్ స్పాన్‌ను ప్రారంభిస్తుంది:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

గేట్‌వే మరియు సర్వర్ స్పాన్‌లు సిబ్లింగ్‌లు; ఎందుకంటే గేట్‌వే
బాడీని మార్చకుండా ఫార్వర్డ్ చేస్తుంది, కాబట్టి `_meta.traceparent` ఇప్పటికీ హోస్ట్ స్పాన్‌ను సూచిస్తుంది. గేట్‌వేను సర్వర్‌కు పేరెంట్‌గా చేయాలంటే, అది ఇప్పుడే
ధృవీకరించిన బాడీని తిరిగి రాయాల్సి ఉంటుంది.
తిరిగి రాయాల్సి ఉంటుంది.

ప్రొవైడర్ హాప్‌లో, సర్వర్ ట్రేస్‌ను ప్రామాణిక HTTP హెడర్‌లలో పంపుతుంది. అది
ఫార్వర్డ్ చేసేది `tracestate` పార్స్ చేసినప్పుడే `traceparent` మరియు అనుమతిపట్టికలో ఉన్న baggage కీలను మాత్రమే ఉంచుతుంది.
సెమికోలన్‌తో వేరు చేసిన మెంబర్ ప్రాపర్టీలను తీసివేస్తుంది;
ఎందుకంటే కీ అనుమతిపట్టిక ఆ ప్రాపర్టీలకు అనుమతి ఇవ్వదు. దీనివల్ల
`user.email` ప్రత్యేక మెంబర్‌గా, అలాగే `tenant`పై ప్రాపర్టీగా ఉన్న రెండూ తొలగుతాయి. తప్పుగా రూపొందిన
`traceparent` కాల్‌ను విఫలం చేయదు. సర్వర్ కొత్త ట్రేస్‌ను ప్రారంభించి,
`tracestate`ను W3C Trace Context కోరినట్లుగా తీసివేస్తుంది.

## ప్రతిస్పందన కోల్పోయినప్పుడు రెండో సైడ్ ఎఫెక్ట్ లేకుండా మళ్లీ ప్రయత్నించండి

2026-07-28న, లోపభూయిష్ట ప్రతిస్పందన స్ట్రీమ్‌లో ఇన్-ఫ్లైట్ అభ్యర్థన పోతుంది. అక్కడ
రీప్లే ఉండదు `Last-Event-ID` కాబట్టి క్లయింట్ కొత్త
అభ్యర్థన IDతో అభ్యర్థనను మళ్లీ పంపాలి; అందువల్ల మీ అప్లికేషన్ మళ్లీ ప్రయత్నించడాన్ని సురక్షితంగా చేయాలి.

పరీక్ష గేట్‌వే ఒక `book_slot` కాల్‌ను ఫార్వర్డ్ చేసి, బుకింగ్‌ను కమిట్ చేయనిచ్చి,
తర్వాత ఖాళీ ఈవెంట్ స్ట్రీమ్‌ను తిరిగి ఇస్తుంది. క్లయింట్‌కు ప్రతిస్పందన కనిపించదు; అది
`ResponseLost`ను చూపిస్తుంది. తర్వాత అదే ఆర్గ్యుమెంట్‌లతో, అదే
`operation_key`తో, కొత్త JSON-RPC ID కింద అభ్యర్థనను మళ్లీ పంపుతుంది. బుకింగ్ స్టోర్ కాలర్
మరియు ఆపరేషన్ కీ ఆధారంగా ఉంటుంది; అందువల్ల మళ్లీ బుక్ చేయకుండా, మొదటి బుకింగ్‌ను `replayed: true`
తో తిరిగి ఇస్తుంది. కొత్త కీతో రెండుసార్లు బుక్ అవుతుందని ఒక సరిపోలే పరీక్ష చూపిస్తుంది;
మరొక పరీక్షలో, వేర్వేరు ఆర్గ్యుమెంట్‌లతో కీని మళ్లీ ఉపయోగిస్తే విఫలమవుతుందని చూపిస్తుంది.

> [!TIP]
> ప్రతి వినియోగదారు ఉద్దేశం కోసం, మొదటి ప్రయత్నానికి ముందు ఆపరేషన్ కీని ఒక్కసారి రూపొందించి,
> ఆ ఉద్దేశానికి సంబంధించిన ప్రతి మళ్లీ ప్రయత్నంలో దాన్నే ఉపయోగించండి.

## నియమబద్ధ అవసరాలు మరియు ల్యాబ్ పద్ధతి

| నియమం | స్థాయి | మూలం | ల్యాబ్ ఆధారం |
| --- | --- | --- | --- |
| ప్రతి అభ్యర్థనలో `Mcp-Method` ను పంపండి; అలాగే `Mcp-Name` ను కూడా `tools/call`, `resources/read`పై పంపండి `prompts/get` | REQUIRED | [ప్రామాణిక అభ్యర్థన హెడర్‌లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | రూటింగ్ పరీక్షలు |
| రూటింగ్ హెడర్ లేకపోతే లేదా సరిపోలకపోతే 400తో తిరస్కరించి `-32020` | MUST | [సర్వర్ ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | రూటింగ్ పరీక్షలు |
| ప్రతిబింబించిన హెడర్‌లపై ఆధారపడే మధ్యవర్తి, లేని లేదా పాత వెర్షన్‌ను తిరస్కరిస్తుంది | SHOULD | [సర్వర్ ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | వెర్షన్ పరీక్షలు |
| సర్వర్‌లు పారామీటర్‌లకు అనోటేషన్‌లు జోడించవచ్చు; క్లయింట్‌లు వాటిని ప్రతిబింబించి, చెల్లని అనోటేషన్‌లున్న టూల్‌లను తొలగిస్తాయి | MAY / MUST | [టూల్ పారామీటర్‌ల నుంచి వచ్చిన కస్టమ్ హెడర్‌లు](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` పరీక్షలు |
| సున్నితమైన పారామీటర్‌లకు అనోటేషన్‌లు జోడించవద్దు | SHOULD NOT | [టూల్స్: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` మాత్రమే అనోటేషన్ చేసిన విలువ |
| హెడర్ విలువలను బాడీతో సరిపోల్చి ధృవీకరించండి; గుర్తించని `Mcp-Param-*` హెడర్‌లను ఫార్వర్డ్ చేయండి | MUST | [కస్టమ్ హెడర్‌లకు సంబంధించిన సర్వర్ ప్రవర్తన](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` పరీక్షలు |
| హెడర్‌ను ధృవీకరించి, చెల్లనిదాన్ని 403తో తిరస్కరించండి `Origin` హెడర్‌ను ధృవీకరించి, చెల్లనిదాన్ని 403తో తిరస్కరించండి | MUST | [భద్రత మరియు ఎండ్‌పాయింట్](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin పరీక్ష |
| టోకెన్ ఆడియన్స్‌ను ధృవీకరించండి; చెల్లని లేదా గడువు ముగిసిన టోకెన్‌కు 401 ఇవ్వండి | MUST | [టోకెన్ నిర్వహణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | ఆథెంటికేషన్ పరీక్షలు |
| క్లయింట్ టోకెన్‌ను అప్‌స్ట్రీమ్ APIకి పంపవద్దు | MUST NOT | [భద్రతా పరిగణనలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | ప్రొవైడర్ క్రెడెన్షియల్ పరీక్ష |
| 403ను తిరిగి ఇచ్చి `insufficient_scope`, `scope`ను, అలాగే `resource_metadata`అవసరమైన అన్ని స్కోప్‌లను ఒకే ఛాలెంజ్‌లో జాబితా చేయండి | SHOULD | [రన్‌టైమ్‌లో తగినంత స్కోప్ లేని లోపాలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | స్కోప్ పరీక్షలు |
| స్కోప్ హైరార్కీలను పరిగణనలోకి తీసుకోండి | MUST | [స్టెప్-అప్ ఆథరైజేషన్ ఫ్లో](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` పరీక్ష |
| స్కోప్‌ల యూనియన్‌ను అభ్యర్థించండి, కొన్ని సార్లకే మళ్లీ ప్రయత్నించండి, ప్రయత్నాలను ట్రాక్ చేయండి | SHOULD | [స్టెప్-అప్ ఆథరైజేషన్ ఫ్లో](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | స్టెప్-అప్ పరీక్షలు |
| ఉన్నట్లయితే దాన్ని ధృవీకరించి `iss` కోడ్‌ను రిడీమ్ చేయడానికి ముందు | MUST | [ఆథరైజేషన్ ప్రతిస్పందన ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 పరీక్షలు |
| ఉన్నప్పుడు, `traceparent`, `tracestate`మరియు `baggage` W3C ఫార్మాట్‌లను అనుసరించండి | MUST | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | ట్రేస్ పరీక్షలు |
| లోపభూయిష్ట స్ట్రీమ్ నుంచి కొత్త అభ్యర్థన IDతో అభ్యర్థనను మళ్లీ పంపండి | MUST | [చేంజ్‌లాగ్ అంశం 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | కోల్పోయిన ప్రతిస్పందన పరీక్షలు |
| తెలియని టూల్‌లను నిరాకరించండి, ఫార్వర్డ్ చేసే హెడర్‌లను అనుమతిపట్టికలో పరిమితం చేయండి, baggageను ఫిల్టర్ చేయండి, ఆపరేషన్ కీని ఉపయోగించండి | పద్ధతి | ఈ ల్యాబ్ | అన్ని పరీక్షా సమూహాలు |

## పరీక్షలను Azure API Managementతో అనుసంధానించండి (ఐచ్ఛికం)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) అదే పరీక్షలను Azure API Management పాలసీగా రూపురేఖలుగా చూపిస్తుంది; ఇది
అనుసరిస్తుంది
[APIM సరిహద్దును కాన్ఫిగర్ చేయండి](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
ఇది ఆథెంటికేషన్ కోసం `validate-jwt` ను ఉపయోగించి, బాడీని పార్స్ చేసి
`preserveContent: true`తో పోల్చి `Mcp-Method`, `Mcp-Name`మరియు
`Mcp-Param-Region` లను బాడీతో సరిపోల్చి, ధృవీకరించిన టోకెన్‌లోని స్కోప్‌లను తనిఖీ చేసి,
తో అభ్యర్థనను ఫార్వర్డ్ చేస్తుంది. `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` పరీక్షించని ఐచ్ఛిక పని. దీన్ని డిప్లాయ్ చేయలేదు లేదా రన్ చేయలేదు. ఆధారపడే ముందు
> దీన్ని ప్రొడక్షన్ కాని API Management ఇన్‌స్టాన్స్‌లో పరీక్షించండి. ఈ
> Python మరియు TypeScript పరీక్షలే సూచన ప్రవర్తన.

## మీకు కనిపించే SDK తేడాలు

- **చెల్లని అనోటేషన్‌లు:** Python, `InvalidSignature` తో టూల్‌ను రిజిస్టర్ చేసినప్పుడు
  లోపం ఇస్తుంది. TypeScript 2.4.0 హెచ్చరికను లాగ్ చేసి, అయినప్పటికీ రిజిస్టర్ చేస్తుంది; అందువల్ల
  TypeScript పరీక్ష గేట్‌వే స్వంత అనోటేషన్ స్కానర్‌ను తనిఖీ చేస్తుంది.
- **రూటింగ్ తనిఖీలు:** Python యొక్క `classify_inbound_request()` తనిఖీలు `Mcp-Name`.
  TypeScript SDK ఉనికి మరియు పేరు తనిఖీలను అంతర్గతంగా ఉంచుతుంది; అందువల్ల
  `src/gateway.ts` వాటిని స్వయంగా నిర్వహిస్తుంది.
- **టోకెన్ లేని ఛాలెంజ్:** RFC 6750 విభాగం 3.1 సిఫార్సు చేసినట్లుగా, టోకెన్
  లేనప్పుడు ల్యాబ్‌లోని రెండు గేట్‌వేలూ ఎర్రర్ కోడ్‌ను పంపవు. TypeScript SDKకి స్వంత
  తనిఖీ `requireBearerAuth` జోడిస్తుంది `invalid_token`.
- **టోపాలజీ:** Python గేట్‌వే, సర్వర్, ప్రొవైడర్‌లను మూడు
  లూప్‌బ్యాక్ లిసనర్‌లుగా నడుపుతుంది. TypeScript లూప్‌బ్యాక్‌లో గేట్‌వేను మాత్రమే నడిపి,
  సర్వర్ మరియు ప్రొవైడర్‌లను ప్రాసెస్‌లోనే కాల్ చేస్తుంది.

## ప్రవర్తనను ధృవీకరించండి

Pythonలో 44 పరీక్షలు ఉన్నాయి: `test_gateway.py`; TypeScriptలో 27 పరీక్షలు ఉన్నాయి:
`test/gateway.test.ts`. అవి ఆఫ్‌లైన్‌లో నడుస్తూ, తాత్కాలిక లూప్‌బ్యాక్ పోర్ట్‌లను ఉపయోగిస్తాయి.

| ప్రమాణం | Python పరీక్ష | TypeScript పరీక్ష |
| --- | --- | --- |
| చెల్లుబాటు అయ్యే అభ్యర్థనలో `Mcp-Name` లేకున్నా విజయవంతమవుతుంది | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name లేకుండా list విజయవంతమవుతుంది" |
| `Mcp-Name` దీని URI `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | పోర్ట్ చేయలేదు |
| లేకపోవడం లేదా సరిపోలకపోవడం `Mcp-Method` 400 వస్తుంది; `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method లేకపోతే 400 మరియు -32020తో తిరస్కరించబడుతుంది", "బాడీతో సరిపోని Mcp-Method తిరస్కరించబడుతుంది" |
| లేకపోవడం లేదా సరిపోలకపోవడం `Mcp-Name` తిరస్కరించబడుతుంది; ఫార్వర్డ్ చేయబడదు | `test_missing_mcp_name_on_tools_call_rejected` | "బాడీతో సరిపోని Mcp-Name తిరస్కరించబడుతుంది; ఫార్వర్డ్ చేయబడదు", "Mcp-Name లేకుండా tools/కాల్ చేస్తే తిరస్కరించబడుతుంది; ఫార్వర్డ్ చేయబడదు" |
| ప్రోటోకాల్ వెర్షన్ తనిఖీ చేయబడుతుంది | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "ప్రోటోకాల్ వెర్షన్ లేకపోతే -32020; పాత వెర్షన్ అయితే -32022" |
| పునరావృత హెడర్‌లు, `Origin`మరియు GET తిరస్కరించబడతాయి | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "పునరావృత రూటింగ్ హెడర్ తిరస్కరించబడుతుంది" |
| చెల్లుబాటు అయ్యే `Mcp-Param-Region` అనోటేషన్ ప్రతిబింబించబడి, ధృవీకరించబడుతుంది | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "జాబితా చేసిన స్కీమాలో x-mcp-header ఉంటుంది; SDK క్లయింట్ దాన్ని ప్రతిబింబిస్తుంది" |
| చెల్లని అనోటేషన్ తిరస్కరించబడుతుంది | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "చెల్లుబాటు అయ్యే మరియు చెల్లని x-mcp-header అనోటేషన్‌లు" |
| హెడర్/బాడీతో సరిపోలకపోతే లేదా హెడర్ లేకపోతే `Mcp-Param` తిరస్కరించబడుతుంది | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "బాడీతో సరిపోని Region హెడర్ తిరస్కరించబడుతుంది; ఫార్వర్డ్ చేయబడదు", "Region హెడర్ లేకపోతే తిరస్కరించబడుతుంది" |
| గుర్తించని `Mcp-Param` హెడర్ ఫార్వర్డ్ అవుతుంది; కానీ ఎలాంటి అనుమతినీ ఇవ్వదు | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | పోర్ట్ చేయలేదు |
| ఆథెంటికేషన్: టోకెన్, ఇష్యూయర్, ఆడియన్స్, గడువు, సంతకం లేవు | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "టోకెన్ లేకపోతే, ఎర్రర్ కోడ్ లేకుండా రిసోర్స్ మెటాడేటాతో 401 వస్తుంది", "అన్ని స్కోప్‌లు ఉన్నా తప్పు ఇష్యూయర్ నుంచి వచ్చిన టోకెన్‌కు 401 వస్తుంది", "మరొక రిసోర్స్ కోసం ఉన్న టోకెన్‌కు 401 వస్తుంది", "గడువు ముగిసిన టోకెన్‌కు 401 వస్తుంది" |
| ఆథరైజేషన్: స్కోప్‌లు; ఇష్యూయర్ నుంచి వేరుగా ఉంచబడతాయి | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "స్కోప్ లేకపోతే 403 వస్తుంది insufficient_scope అభ్యర్థించాల్సిన స్కోప్‌తో" |
| ప్రొజెక్ట్ చేసిన హెడర్‌లు మరియు `clientInfo` అనుమతి ఇవ్వవు | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ప్రొజెక్ట్ చేసిన హెడర్‌లు అనుమతి ఇవ్వవు: హెడర్‌లు ఒక అనుమతించిన టూల్‌ను సూచిస్తాయి; బాడీ మరొకదాన్ని సూచిస్తుంది", "ఐడెంటిటీ టోకెన్‌ నుంచే వస్తుంది; clientInfo లేదా హెడర్‌ నుంచి కాదు" |
| గేట్‌వేను దాటివెళ్లినప్పుడు సర్వర్ స్కోప్‌లను మళ్లీ తనిఖీ చేస్తుంది | `test_server_rechecks_scope_when_gateway_bypassed` | "గేట్‌వేను దాటివెళ్లినప్పుడు సర్వర్ స్కోప్‌లను మళ్లీ తనిఖీ చేస్తుంది" |
| స్టెప్-అప్: ఛాలెంజ్, సమ్మతి, యూనియన్, ఒక్కసారి మళ్లీ ప్రయత్నం | `test_step_up_challenge_consent_union_and_single_retry` | "ఛాలెంజ్, సమ్మతి, స్కోప్‌ల యూనియన్, ఒక్కసారి మళ్లీ ప్రయత్నం" |
| స్టెప్-అప్‌ను నిరాకరించినా ఇప్పటికే ఉన్న యాక్సెస్ అలాగే ఉంటుంది; లూప్ జరగదు | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "నిరాకరణ జరిగినా ఇప్పటికే ఉన్న యాక్సెస్ అలాగే ఉంటుంది; లూప్ జరగదు" |
| స్టెప్-అప్ మళ్లీ ప్రయత్నాలకు పరిమితి ఉంటుంది | `test_step_up_bounded_when_issuer_grants_subset` | "ఇష్యూయర్ కొంత భాగాన్నే మంజూరు చేసినప్పుడు మళ్లీ ప్రయత్నాలకు పరిమితి ఉంటుంది" |
| RFC 9207 `iss` కోడ్ మార్పిడికి ముందు తనిఖీ చేయబడుతుంది | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: తప్పు లేదా లేని iss ఉంటే, టోకెన్ మార్పిడికి ముందే ఆగిపోతుంది" |
| ప్రొవైడర్‌కు వెళ్లే లింక్‌లలో ఒకే ట్రేస్ ID, సరైన పేరెంట్‌లు | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "ఒకే ట్రేస్ ID, కొత్త స్పాన్ IDలు, tracestate అలాగే ఉంచబడుతుంది, సున్నితమైన baggage తొలగించబడుతుంది" |
| `tracestate` ఉంచబడుతుంది; సున్నితమైన baggage తొలగించబడుతుంది; వినియోగదారు టోకెన్ ఫార్వర్డ్ చేయబడదు | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "ఒకే ట్రేస్ ID, కొత్త స్పాన్ IDలు, tracestate అలాగే ఉంచబడుతుంది, సున్నితమైన baggage తొలగించబడుతుంది" |
| తప్పుగా రూపొందిన `traceparent` కొత్త ట్రేస్‌ను ప్రారంభిస్తుంది | `test_malformed_traceparent_starts_new_trace_not_rejected` | "తప్పుగా రూపొందిన traceparent కాల్‌ను విఫలం చేయకుండా కొత్త ట్రేస్‌ను ప్రారంభిస్తుంది" |
| కోల్పోయిన ప్రతిస్పందన: కొత్త ID, అదే కీ, ఒక్క సైడ్ ఎఫెక్ట్, `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "కొత్త అభ్యర్థన ID, అదే ఆపరేషన్ కీ, ఒక బుకింగ్" |
| మళ్లీ ప్రయత్నాలు మిగలకపోతే కోల్పోయిన ప్రతిస్పందన లోపాన్ని లేవనెత్తుతుంది `ResponseLost` | `test_fresh_key_retry_would_double_book` | "మళ్లీ ప్రయత్నాలు అయిపోయినప్పుడు కోల్పోయిన ప్రతిస్పందన ResponseLostగా కనిపిస్తుంది" |
| కొత్త కీతో రెండుసార్లు బుకింగ్ జరుగుతుంది; కొత్త ఆర్గ్యుమెంట్లతో పాత కీని మళ్లీ ఉపయోగిస్తే విఫలమవుతుంది | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | పోర్ట్ చేయలేదు |
| డాక్యుమెంటేషన్‌లోని డెమో అవుట్‌పుట్ సరిపోతుంది | `test_documented_demo_output` | వర్తించదు |

## ఈ ల్యాబ్‌లో లేనివి

- నిజమైన గుర్తింపు ప్రదాత, బ్రౌజర్ దారిమళ్లింపులు, PKCE, ఆథరైజేషన్ సర్వర్
  డిస్కవరీ, క్లయింట్ నమోదు, రిఫ్రెష్ టోకెన్‌లు.
- OpenTelemetry SDK మరియు ఎగుమతిదారు. పరీక్షలు స్పాన్‌లను పరిశీలించగలిగేలా ల్యాబ్ వాటిని మెమరీలో నమోదు చేస్తుంది
  వాటిపై అసెర్షన్‌లు చేయగలవు.
- గేట్‌వే వద్ద ప్రతిస్పందనల క్యాషింగ్. ప్రతి ఫలితానికి సంబంధించిన `cacheScope` హెడర్‌ను
  ఒక భాగస్వామ్య మధ్యవర్తి దాన్ని క్యాష్ చేయడానికి ముందు.
- Tasks ఎక్స్‌టెన్షన్, రేట్ లిమిటింగ్, ప్రొడక్షన్ కీ నిర్వహణ.

## మూలాల ఆధారాలు

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, మరియు
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (చెల్లని దాన్ని తిరస్కరిస్తుంది `x-mcp-header` నమోదు సమయంలో) మరియు
  `src/mcp/client/auth/utils.py` (`union_scopes` మరియు
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) మరియు
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ఈ ల్యాబ్‌లోని నమూనాలు అనుసరించేవి `02-Security/samples/cimd-dcr-auth` ఈ
  రిపోజిటరీలోని విధానాలను; వాటిలో ఎలాంటి మార్పు చేయకుండా.
- [Streamable HTTP రవాణా](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ఆథరైజేషన్](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  మరియు [2026-07-28 చేంజ్‌లాగ్](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), మరియు
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

తిరిగి వెళ్లండి: [అధునాతన అంశాల పాఠాలు](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
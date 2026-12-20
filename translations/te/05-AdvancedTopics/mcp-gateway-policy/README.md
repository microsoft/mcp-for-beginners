# గేట్‌వే విధానం: గేట్‌వే నిజంగా ఫార్వర్డ్ చేసే అభ్యర్థనకు అనుమతి ఇవ్వండి

> ఈ పాఠం లక్ష్యంగా చేసుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

చాలా MCP అమరికల్లో సర్వర్‌కు ముందు గేట్‌వే ఉంటుంది. గేట్‌వే ట్రాఫిక్‌ను రూట్ చేస్తుంది,
రేట్ పరిమితులు విధిస్తుంది, అనుమతిస్తుంది—తరచుగా JSONను పార్స్ చేయకుండానే. అప్పటి నుంచి
2026-07-28, HTTP క్లయింట్లు JSON-RPC మెథడ్, టూల్ లేదా రిసోర్స్ పేరు,
ఎంచుకున్న టూల్ ఆర్గ్యుమెంట్లను HTTP హెడర్‌లలో కాపీ చేస్తాయి, తద్వారా గేట్‌వేలు వీటిని
సులభంగా నిర్వహించగలవు. ఆ హెడర్‌లు క్లయింట్ చేసే వాదనలు, వాస్తవాలు కావు. ఈ ల్యాబ్‌లో,
హెడర్‌లు బాడీతో సరిపోతున్నాయని నిరూపించే, టోకెన్‌ను ధృవీకరించే, ఆపై
టోకెన్ మరియు ఫార్వర్డ్ చేసే బాడీ ఆధారంగా అనుమతించే గేట్‌వేను నిర్మిస్తారు;
కేవలం హెడర్‌ను ఎప్పుడూ ఆధారంగా తీసుకోదు.

కార్యాలయ భవనం ప్రవేశద్వారంలోని రిసెప్షన్‌ను ఊహించండి. మీ సందర్శకుడి స్టిక్కర్‌పై “3వ అంతస్తు,
సామ్‌తో సమావేశం” అని ఉంది. గార్డు ఆ స్టిక్కర్ సందర్శకుల రిజిస్టర్‌లోని బుకింగ్‌తో సరిపోతుందో చూస్తాడు,
మీ గుర్తింపు కార్డును తనిఖీ చేస్తాడు, ఆపై బుకింగ్ మరియు గుర్తింపు కార్డు ఆధారంగా నిర్ణయిస్తాడు.
బుకింగ్‌తో సరిపోని స్టిక్కర్ మిమ్మల్ని తిరిగి రిసెప్షన్‌కు పంపిస్తుంది;
స్టిక్కర్ ఒక్కటే ఎప్పుడూ తలుపు తెరవదు.

## అభ్యసన లక్ష్యాలు

- తనిఖీ చేయండి `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`మరియు `Mcp-Param-*`
  JSON-RPC బాడీతో; సరిపోకపోతే HTTP 400తో తిరస్కరించండి మరియు `-32020`.
- రహస్యం కాని టూల్ ఆర్గ్యుమెంట్‌కు `x-mcp-header`అనోటేషన్ జోడించండి, అలాగే స్పెసిఫికేషన్ నిషేధించే
  అనోటేషన్లను గుర్తించండి.
- ప్రామాణీకరణను ఉంచండి (సంతకం, జారీదారు, ఆడియన్స్, గడువు) వీటి నుంచి వేరుగా
  అనుమతీకరణను (స్కోప్‌లను)ప్రొజెక్ట్ చేసిన హెడర్‌లు ఎప్పుడూ యాక్సెస్ ఇవ్వవని నిరూపించండి.
- ఒక `403 insufficient_scope` ఛాలెంజ్‌ను తిరిగి ఇవ్వండి; ఆపై పరిమిత స్టెప్-అప్ నిర్వహించి
  స్కోప్‌ల యూనియన్‌ను అభ్యర్థించండి, వినియోగదారు నిరాకరించినప్పుడు దాన్ని నిర్వహించండి.
- W3Cను కొనసాగించండి `traceparent`, `tracestate`మరియు `baggage` MCP హాప్ మీదుగా
  డౌన్‌స్ట్రీమ్ ప్రొవైడర్‌కు; ప్రయాణంలో సున్నితమైన అదనపు సమాచారాన్ని తొలగించండి.
- ప్రతిస్పందన పోయిన రైట్‌ను కొత్త అభ్యర్థన IDతో, అదే
  ఆపరేషన్ కీతో మళ్లీ ప్రయత్నించండి; అప్పుడు రైట్ ఒక్కసారే జరుగుతుంది.

## ముందస్తు అవసరాలు

పూర్తి చేయండి [OAuth-రక్షిత MCP గ్రీటింగ్](../mcp-oauth2-demo/README.md),
[MCP టూల్ అభ్యర్థనలను రూట్ చేయండి](../mcp-routing/README.md)మరియు
[స్టేట్‌లెస్ అభ్యర్థనలు, స్పష్టమైన హ్యాండిల్స్](../../03-GettingStarted/17-stateless-core/README.md).
ఈ [CIMD ప్రామాణీకరణ నమూనా](../../02-Security/samples/cimd-dcr-auth/README.md)
ఈ ల్యాబ్ ఆధారంగా నిర్మించే హెడర్ మరియు RFC 9207 తనిఖీలను పరిచయం చేస్తుంది.

| భాష | రన్‌టైమ్ | పిన్ చేసిన SDK | సూచనలు |
| --- | --- | --- | --- |
| పైథాన్ | పైథాన్ 3.13.17 | `mcp==2.3.0` | [పైథాన్ పరిష్కారం](solution/python/README.md) |
| టైప్‌స్క్రిప్ట్ | Node.js 26.14.0 | `@modelcontextprotocol/server` మరియు `@modelcontextprotocol/client` 2.4.0 | [టైప్‌స్క్రిప్ట్ పరిష్కారం](solution/typescript/README.md) |

మీకు క్లౌడ్ సబ్‌స్క్రిప్షన్, నిజమైన ఐడెంటిటీ ప్రొవైడర్ లేదా ప్రొడక్షన్
క్రెడెన్షియల్స్ అవసరం లేదు. అన్నీ `127.0.0.1` లోకల్ ఇష్యూయర్‌తో నడుస్తాయి; దాని సైనింగ్
కీ ఉద్దేశపూర్వకంగా పబ్లిక్‌గా ఉంటుంది, కాబట్టి దాన్ని ఎప్పుడూ మళ్లీ ఉపయోగించవద్దు. ఈ పాఠం చివర ఉన్న Azure API Management పాలసీ
ఐచ్ఛికం, పరీక్షించని అదనపు అభ్యాసం.

## అభ్యర్థన ప్రవాహం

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

ప్రతి పరిష్కారంలో ఒకే నాలుగు భాగాలు ఉంటాయి:

| భాగం | పైథాన్ | టైప్‌స్క్రిప్ట్ | దాని పని |
| --- | --- | --- | --- |
| గేట్‌వే | `gateway.py` | `src/gateway.ts` | ధృవీకరిస్తుంది, ప్రామాణీకరిస్తుంది, అనుమతిస్తుంది, ఒక స్పాన్‌ను నమోదు చేస్తుంది, తనిఖీ చేసిన ఖచ్చితమైన బైట్‌లను ఫార్వర్డ్ చేస్తుంది. |
| MCP సర్వర్ | `server.py` | `src/server.ts` | అందిస్తుంది `get_forecast(region)` మరియు `book_slot(operation_key, region, slot)`, స్కోప్‌లను మళ్లీ తనిఖీ చేసి, ప్రొవైడర్‌ను పిలుస్తుంది. |
| హోస్ట్ క్లయింట్ | `client.py` | `src/client.ts` | హెడర్‌లను అనుకరిస్తుంది, స్కోప్‌లను స్టెప్-అప్ చేస్తుంది, ట్రేస్ సందర్భాన్ని పంపిస్తుంది, పోయిన ప్రతిస్పందనలను సురక్షితంగా మళ్లీ ప్రయత్నిస్తుంది. |
| ల్యాబ్ ఇష్యూయర్ | `tokens.py` | `src/tokens.ts` | HS256 టోకెన్‌లను జారీ చేసి ధృవీకరిస్తుంది, నకిలీ సమ్మతి మరియు కోడ్ మార్పిడిని నిర్వహిస్తుంది. |

## ల్యాబ్‌ను నడపండి

నుండి [`solution/python`](solution/python/README.md), పిన్ చేసిన SDKను ఇన్‌స్టాల్ చేసి
హోస్ట్ క్లయింట్‌ను నడపండి. అది ప్రొవైడర్, MCP సర్వర్, గేట్‌వేలను ప్రారంభిస్తుంది
ఉచిత లూప్‌బ్యాక్ పోర్ట్‌లలో.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

ఆశించిన అవుట్‌పుట్:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| అవుట్‌పుట్ | అది చూపించేది |
| --- | --- |
| `tools/list` | ఏ టూల్‌నూ మినహాయించలేదు, కాబట్టి రెండింటి `x-mcp-header` అనోటేషన్లు చెల్లుబాటవుతాయి. |
| `same_trace` | సర్వర్ స్పాన్, హోస్ట్ ట్రేస్ IDనే పంచుకుంటుంది. |
| `provider hop` | హోస్ట్ పంపింది `tenant=contoso,user.email=alice@example.com`. అనుమతించిన `tenant` సభ్యుడు మాత్రమే ప్రొవైడర్‌ను చేరుకున్నాడు. |
| `step-up consent` | టోకెన్‌లో `forecast:read`ఉంది. ఆ `book_slot` ఛాలెంజ్ అభ్యర్థించినది `slots:book`; క్లయింట్ రెండింటి యూనియన్‌ను అభ్యర్థించింది. |
| `book_slot` | బుకింగ్ కమిట్ అయిన తర్వాత గేట్‌వే మొదటి ప్రతిస్పందనను వదిలేసింది. మళ్లీ చేసిన అభ్యర్థనలో కొత్త అభ్యర్థన ID, అదే ఆపరేషన్ కీ ఉన్నాయి; అందువల్ల స్టోర్ రెండో బుకింగ్ చేయకుండా, ముందున్న బుకింగ్‌ను తిరిగి ఇచ్చింది. |

టైప్‌స్క్రిప్ట్ పరిష్కారంలో పరీక్షలు మాత్రమే ఉన్నాయి. దీన్ని
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## బాడీతో సరిపోల్చి రూటింగ్ హెడర్‌లను తనిఖీ చేయండి

స్ట్రీమబుల్ HTTP క్లయింట్ ప్రతి POSTలో ఈ హెడర్‌లను పంపుతుంది. గేట్‌వే వాటిని
JSONను పార్స్ చేయకుండానే చదవగలదు, కాబట్టి అవి నిజమని ముందుగా నిరూపించాలి.

| హెడర్ | బాడీ మూలం | ఎప్పుడు తప్పనిసరి |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ప్రతి అభ్యర్థన |
| `Mcp-Method` | `method` | ప్రతి అభ్యర్థన |
| `Mcp-Name` | `params.name` | `tools/call` మరియు `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ఏదీ పేర్కొనని మెథడ్, ఉదాహరణకు `tools/list` లేదా `server/discover`, లో
`Mcp-Name`ఉండదు; గేట్‌వే దాన్ని అంగీకరిస్తుంది:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

చెల్లుబాటయ్యే అభ్యర్థనతో ప్రారంభించి, ఒక్క అంశాన్ని మార్చండి; గేట్‌వే దాన్ని తిరస్కరిస్తుంది
ఏదీ ఫార్వర్డ్ చేయకముందే. ఇవే
[2.x భద్రతా నమూనా](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
తన సర్వర్‌కు పంపే ప్రతికూల పరీక్షా సందర్భాలు:

| చెల్లుబాటయ్యే అభ్యర్థనలో మార్పు | ఫలితం | పైథాన్ పరీక్ష |
| --- | --- | --- |
| తొలగించండి `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| పంపండి `Mcp-Method: tools/list` దీనితో `tools/call` బాడీ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| పంపండి `tools/call` లేకుండా `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| పంపండి `resources/read` దీనితో `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| తొలగించండి `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| పంపండి `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` దీనితో `data.supported` | `test_older_protocol_version_rejected_400_32022` |

పైనున్న చెల్లుబాటయ్యే `tools/list` అభ్యర్థనలో `Mcp-Name`లేకుంటే, అది
`test_tools_list_without_mcp_name_passes`.

కోసం `resources/read`, `Mcp-Name` URIని తీసుకెళ్తుంది, ఉదాహరణకు
`Mcp-Name: forecast://regions`. సాధారణ ASCIIగా పంపలేని విలువకు
ఈ `=?base64?...?=` సెంటినెల్ ఉపయోగిస్తారు; పోల్చే ముందు గేట్‌వే దాన్ని డీకోడ్ చేస్తుంది.

గేట్‌వే తనిఖీలను నిర్ణీత క్రమంలో నిర్వహిస్తుంది; ప్రతి వైఫల్యం
ఏదైనా ఫార్వర్డ్ చేయకముందే అభ్యర్థనను ఆపుతుంది:

1. బ్రౌజర్ అభ్యర్థనను తిరస్కరించండి `Origin` (403), JSON కాని బాడీని (415), లేదా పరిమితిని మించిన బాడీని
   64 KB (413).
2. బేరర్ టోకెన్‌ను ప్రామాణీకరించండి (401).
3. ఒక JSON-RPC అభ్యర్థనను పార్స్ చేయండి (`-32700` లేదా `-32600`).
4. పునరావృతమైన రూటింగ్ హెడర్‌ను, లేని `MCP-Protocol-Version`
   (`-32020`)ను, లేదా గేట్‌వే మద్దతివ్వని వెర్షన్‌ను తిరస్కరించండి (`-32022`).
5. తనిఖీ చేయండి `Mcp-Method` మరియు `Mcp-Name` బాడీతో సరిపోల్చండి (`-32020`).
6. గేట్‌వే పాలసీలో టూల్ లేదా మెథడ్‌ను వెతకండి. జాబితాలో లేనిదేదైనా తిరస్కరించబడుతుంది
   403 `access_denied`.
7. ప్రతి `Mcp-Param-*` హెడర్‌ను టూల్ ఆర్గ్యుమెంట్‌లతో సరిపోల్చి తనిఖీ చేయండి (`-32020`).
8. స్కోప్‌లను తనిఖీ చేయండి (403 `insufficient_scope`).
9. గేట్‌వే స్పాన్‌ను నమోదు చేసి, ధృవీకరించిన బైట్‌లను ఫార్వర్డ్ చేయండి.

బాడీతో సరిపోని హెడర్‌కు HTTP 400 మరియు JSON-RPC లోపం వస్తాయి,
ఉదాహరణకు:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## రహస్యం కాని ఆర్గ్యుమెంట్‌ను దీనితో ప్రతిబింబించండి `Mcp-Param-Region`

టూల్ ఆర్గ్యుమెంట్‌ను `Mcp-Param-{Name}`
హెడర్‌లోకి కాపీ చేయమని సర్వర్ క్లయింట్లను కోరవచ్చు. వాతావరణ సూచన ప్రాంతం రహస్యం కాదు, కాబట్టి పైథాన్ సర్వర్ దీనికి అనోటేషన్ ఇస్తుంది:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` తర్వాత ఈ ప్రాపర్టీ స్కీమాను తిరిగి ఇస్తుంది; క్లయింట్ ప్రతి కాల్‌తో
`Mcp-Param-Region: north` ను పంపుతుంది:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

విలువ ఖాళీగా ఉన్నప్పుడు, RFC 9110 టోకెన్ కానప్పుడు, లేదా పెద్దచిన్న అక్షరాలను పట్టించుకోకుండా మరో అనోటేషన్‌తో నకలైనప్పుడు స్పెసిఫికేషన్ ఆ అనోటేషన్‌ను చెల్లనిదిగా పరిగణిస్తుంది. ఇది
కూడా చెల్లదు
ఒక `number`, `object`లో, లేదా `array` పారామీటర్‌పై, లేదా ఒక ప్రాపర్టీపై
దీని ద్వారా చేరుకున్నప్పుడు `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
లేదా `$ref`. చెల్లని అనోటేషన్ ఉన్న టూల్‌ను క్లయింట్లు తమ
టూల్ జాబితా నుంచి తొలగించాలి. పైథాన్ SDK ఇంకా ముందుకెళ్లి, ఆ టూల్‌ను నమోదు చేయడానికి నిరాకరిస్తుంది.

> [!IMPORTANT]
> ప్రాక్సీలు, లోడ్ బ్యాలెన్సర్లు, లాగ్‌లు హెడర్ విలువలను చూడగలవు. ఎప్పుడూ పాస్‌వర్డ్,
> API కీ, టోకెన్ లేదా వ్యక్తిగత సమాచారానికి అనోటేషన్ ఇవ్వవద్దు. సర్వర్లు ఇలా
> **చేయకూడదని** స్పెసిఫికేషన్ చెబుతుంది.

గేట్‌వే గుర్తించని `Mcp-Param-*` హెడర్‌ను కూడా ఫార్వర్డ్ చేస్తుంది;
స్పెసిఫికేషన్ కోరేది ఇదే. అయితే ఆ హెడర్ పాలసీ నిర్ణయాన్ని ఎప్పుడూ మార్చదు.

## ముందుగా ప్రామాణీకరించి, ఆపై బాడీ ఆధారంగా అనుమతించండి

గేట్‌వే రెండు వేర్వేరు తనిఖీలు నిర్వహిస్తుంది; ప్రతి వైఫల్యాన్ని విడివిడిగా
పరీక్ష కవర్ చేస్తుంది.

**ప్రామాణీకరణ** “ఎవరు పిలుస్తున్నారు?” అనే ప్రశ్నకు సమాధానమిస్తుంది. గేట్‌వే వీటిని ధృవీకరిస్తుంది:
సంతకం, `iss`, `aud`, మరియు `exp`. అన్ని స్కోప్‌లు ఉన్నా, వేరే జారీదారు నుంచి వచ్చిన టోకెన్ విఫలమవుతుంది;
అలాగే వేరే రిసోర్స్ కోసం జారీ చేసిన టోకెన్ కూడా విఫలమవుతుంది
ఎందుకంటే ఆడియన్స్ ఈ గేట్‌వే URL అయి ఉండాలి. రెండింటికీ 401 వస్తుంది `invalid_token`.
టోకెన్ లేని అభ్యర్థనకు ఎరర్ కోడ్ లేకుండా 401 వస్తుంది; దానితో పాటు `scope` మరియు
`resource_metadata` కూడా వస్తాయి, తద్వారా ఎక్కడ ప్రారంభించాలో క్లయింట్‌కు తెలుస్తుంది:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**అనుమతీకరణ** “ఈ కాలర్ బాడీ కోరిన పని చేయవచ్చా?” అనే ప్రశ్నకు సమాధానమిస్తుంది. గేట్‌వే
బాడీ నుంచి టూల్ పేరును చదువుతుంది (హెడర్‌లు దానితో సరిపోతున్నాయని నిర్ధారించిన తర్వాత) మరియు
అవసరమైన స్కోప్‌ను వెతుకుతుంది. `slots:admin` అంటే `slots:book`, ఎందుకంటే
సర్వర్లు స్కోప్‌ల శ్రేణులను పరిగణనలోకి తీసుకోవాలి. స్కోప్ లేనప్పుడు, ఆ ఆపరేషన్‌కు అవసరమైన ప్రతి స్కోప్‌ను చూపించే ఒకే ఛాలెంజ్ వస్తుంది:
ఛాలెంజ్‌లో అవసరమైన ప్రతి స్కోప్‌ను జాబితా చేస్తుంది:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

ప్రొజెక్ట్ చేసిన హెడర్‌లు ఎప్పుడూ అనుమతి ఇవ్వవు. హెడర్‌లు
`get_forecast` ను పేర్కొంటూ, బాడీ మాత్రం `book_slot` ను పిలిచే అభ్యర్థన,
ఏ స్కోప్ లాజిక్ నడవకముందే హెడర్ తనిఖీలో విఫలమవుతుంది. కాలర్ గుర్తింపు టోకెన్‌లోని `sub`
క్లెయిమ్ నుంచే వస్తుంది. గేట్‌వే `clientInfo` ను పట్టించుకోదు; అనుమతించిన
హెడర్‌లను మాత్రమే ఫార్వర్డ్ చేస్తుంది. అందువల్ల `X-User: admin` వంటి హెడర్ సర్వర్‌ను ఎప్పుడూ చేరదు.

MCP సర్వర్ అదే టోకెన్‌ను మళ్లీ ధృవీకరించి స్కోప్‌లను తిరిగి తనిఖీ చేస్తుంది; అందువల్ల అభ్యర్థన
గేట్‌వేను దాటినా, టోకెన్ అనుమతించిన దానికంటే ఎక్కువ చేయలేరు. సర్వర్
ప్రొవైడర్‌ను పిలిచేటప్పుడు వినియోగదారుడి టోకెన్‌ను కాకుండా, తన స్వంత క్రెడెన్షియల్‌ను ఉపయోగిస్తుంది.

## స్కోప్ లేనప్పుడు స్టెప్-అప్ చేయండి

హోస్ట్‌కు `403 insufficient_scope`వచ్చినప్పుడు, అది:

1. చదువుతుంది `scope` ఛాలెంజ్ నుంచి.
2. ముందుగా అభ్యర్థించిన స్కోప్‌లు మరియు ఛాలెంజ్‌లోని స్కోప్‌ల యూనియన్‌ను అభ్యర్థిస్తుంది.
   పైథాన్‌లో, `union_scopes()` నుంచి `mcp.client.auth.utils` దీన్ని చేస్తుంది.
3. సమ్మతి ప్రక్రియను నడుపుతుంది. ల్యాబ్ ఇష్యూయర్ సమ్మతి కాల్‌బ్యాక్‌ను పిలుస్తుంది; పరీక్ష దాన్ని
   ఆమోదించడానికి, తిరస్కరించడానికి లేదా కొన్ని స్కోప్‌లకు మాత్రమే అనుమతి ఇవ్వడానికి సెట్ చేయవచ్చు.
4. ధృవీకరిస్తుంది `iss` రికార్డు చేసిన issuer‌కు వ్యతిరేకంగా authorization response‌లోని
   కోడ్‌ను రీడీమ్ చేయడానికి ముందు (RFC 9207).
5. కొత్త token మరియు కొత్త request IDతో అసలు అభ్యర్థనను ఒక్కసారి మళ్లీ పంపుతుంది.

క్లయింట్ ప్రతి server మరియు operation‌కు ఒకసారి మాత్రమే step-up‌ను అనుమతిస్తుంది. వినియోగదారు
నిరాకరిస్తే, క్లయింట్ `StepUpDeclined`ను లేవనెత్తుతుంది, ఉన్న token‌ను అలాగే ఉంచుతుంది, అలాగే
ఆ operation కోసం మళ్లీ prompt చేయదు. పాత token ఇప్పటికే అనుమతించిన కాల్స్
పనిచేస్తూనే ఉంటాయి. issuer కొన్ని scopes‌ను మాత్రమే మంజూరు చేస్తే, retry
మళ్లీ విఫలమవుతుంది; లూప్‌లోకి వెళ్లకుండా క్లయింట్ ఆగిపోతుంది.

> [!NOTE]
> ల్యాబ్ issuer‌లో browser redirect, PKCE, discovery లేదా client
> registration లేవు. ఇది consent, union, `iss`మరియు retry లాజిక్‌ను మాత్రమే చూపిస్తుంది. పూర్తి authorization code flow కోసం
> దీనిని [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> లేదా నిజమైన identity provider‌ను ఉపయోగించండి.

## MCP hop అంతటా trace‌ను కొనసాగించండి

host, request యొక్క `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

లో W3C trace context‌ను ఉంచుతుంది. ప్రతి hop ఒకే trace IDతో, కొత్త span IDతో child span‌ను ప్రారంభిస్తుంది:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway bodyని మార్చకుండా ముందుకు పంపుతుంది కాబట్టి gateway మరియు server spans ఒకే స్థాయిలో ఉంటాయి; అందువల్ల
ఇప్పటికీ host span‌నే సూచిస్తుంది. `_meta.traceparent` gateway‌ను server‌కు parent‌గా చేయాలంటే, అది ఇప్పుడే
ధృవీకరించిన bodyని తిరిగి రాయాల్సి ఉంటుంది.
దాన్ని ధృవీకరించింది.

provider hop‌లో, server trace‌ను ప్రామాణిక HTTP headers‌లో పంపుతుంది. ఇది
ముందుకు పంపేది `tracestate` పార్స్ చేసినప్పుడు మాత్రమే; అలాగే ఇది `traceparent` అనుమతించిన baggage keys‌ను మాత్రమే ఉంచుతుంది. సెమికోలన్‌తో వేరు చేసిన member properties‌ను ఇది తొలగిస్తుంది
ఎందుకంటే key allowlist ఆ properties‌ను అనుమతించదు. దీనివల్ల
ప్రత్యేక member‌గా, అలాగే
`user.email` పై property‌గా ఉన్న రెండూ తొలగిపోతాయి. తప్పుగా రూపొందిన `tenant`వల్ల call విఫలం కాదు. server కొత్త trace‌ను ప్రారంభించి,
`traceparent` ను తొలగిస్తుంది; W3C Trace Context కోరినట్లుగానే.
`tracestate`విసిరిన response‌ను రెండో side effect లేకుండా మళ్లీ ప్రయత్నించండి

## 2026-07-28న, విరిగిపోయిన response stream‌లో in-flight request పోతుంది. అక్కడ

తిరిగి పంపే సదుపాయం
లేదు. క్లయింట్ కొత్త `Last-Event-ID` request IDతో అభ్యర్థనను మళ్లీ పంపాలి; కాబట్టి మీ application retry‌ను సురక్షితంగా నిర్వహించాలి.
పరీక్ష gateway ఒక

call‌ను ముందుకు పంపి, booking‌ను commit చేయనిస్తుంది; `book_slot` ఆ తర్వాత ఖాళీ event stream‌ను తిరిగి ఇస్తుంది. క్లయింట్‌కు response కనిపించదు; అది
ను లేవనెత్తుతుంది. తర్వాత అదే arguments‌ను, అదే
`ResponseLost`తో సహా, కొత్త JSON-RPC ID కింద పంపుతుంది. booking store, caller
`operation_key`మరియు operation key ఆధారంగా ఉంటుంది; అందువల్ల మళ్లీ booking చేయకుండా, మొదటి booking‌ను
తో తిరిగి ఇస్తుంది. కొత్త keyతో రెండుసార్లు booking జరుగుతుందని ఒక సరిపోలే పరీక్ష చూపిస్తుంది; వేరే arguments‌తో అదే keyని మళ్లీ ఉపయోగిస్తే విఫలమవుతుందని మరో పరీక్ష చూపిస్తుంది. `replayed: true`
ప్రతి వినియోగదారు ఉద్దేశం కోసం, మొదటి
ప్రయత్నానికి ముందే operation keyని ఒక్కసారి రూపొందించి, ఆ ఉద్దేశానికి సంబంధించిన ప్రతి retryలో దాన్నే మళ్లీ ఉపయోగించండి.

> [!TIP]
> సాధారణంగా వర్తించే అవసరాలు మరియు ల్యాబ్ విధానం
> నియమం

## స్థాయి

| మూలం | ల్యాబ్ ఆధారం | ప్రతి అభ్యర్థనలో | ను పంపండి; అలాగే |
| --- | --- | --- | --- |
| పై `Mcp-Method` ను పంపండి; మరియు `Mcp-Name` పై `tools/call`, `resources/read`ను పంపండి; అలాగే `prompts/get` | తప్పనిసరి | [ప్రామాణిక request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing పరీక్షలు |
| routing header లేకపోయినా లేదా సరిపోలకపోయినా 400తో తిరస్కరించండి; అలాగే `-32020` | తప్పనిసరిగా చేయాలి | [Server ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing పరీక్షలు |
| ప్రతిబింబించిన headers‌పై ఆధారపడే మధ్యవర్తి, వెర్షన్ లేనప్పుడు లేదా పాతదైనప్పుడు తిరస్కరిస్తుంది | చేయాలి | [Server ధృవీకరణ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | వెర్షన్ పరీక్షలు |
| Servers parameters‌కు annotations జోడించవచ్చు; clients వాటిని ప్రతిబింబించి, చెల్లని annotations ఉన్న tools‌ను తొలగిస్తాయి | చేయవచ్చు / తప్పనిసరిగా చేయాలి | [Tool parameters నుంచి వచ్చే custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` పరీక్షలు |
| సున్నితమైన parameters‌కు annotation జోడించవద్దు | చేయకూడదు | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` మాత్రమే annotation జోడించిన విలువ |
| header విలువలను bodyతో ధృవీకరించండి; గుర్తించని `Mcp-Param-*` headers‌ను | తప్పనిసరిగా చేయాలి | [Custom headers‌కు సంబంధించిన server ప్రవర్తన](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` పరీక్షలు |
| ను ధృవీకరించి, చెల్లనిదైతే 403తో తిరస్కరించండి `Origin` తప్పనిసరిగా చేయాలి | భద్రత మరియు endpoint | [Origin పరీక్ష](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | token audience‌ను ధృవీకరించండి; token చెల్లనిది లేదా గడువు ముగిసినదైతే 401 ఇవ్వండి |
| తప్పనిసరిగా చేయాలి | Token నిర్వహణ | [Authentication పరీక్షలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | క్లయింట్ token‌ను upstream APIకి పంపవద్దు |
| చేయకూడదు | భద్రతా అంశాలు | [Provider credential పరీక్ష](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 403తో పాటు |
| ను తిరిగి ఇవ్వండి; అలాగే `insufficient_scope`, `scope`ను తిరిగి ఇవ్వండి; ఒకే challenge‌లో అవసరమైన అన్ని scopes‌ను జాబితా చేయండి `resource_metadata`చేయాలి | Runtime‌లో insufficient scope లోపాలు | [Scope పరీక్షలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope hierarchyలను పరిగణనలోకి తీసుకోండి |
| తప్పనిసరిగా చేయాలి | Step-up authorization flow | [పరీక్ష](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` scopes సముదాయాన్ని అభ్యర్థించి, కొద్ది సార్లకే retryలను పరిమితం చేసి, ప్రయత్నాలను ట్రాక్ చేయండి |
| చేయాలి | Step-up authorization flow | [Step-up పరీక్షలు](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | ఉన్నప్పుడు |
| ను కోడ్‌ను రీడీమ్ చేయడానికి ముందు ధృవీకరించండి `iss` తప్పనిసరిగా చేయాలి | Authorization response ధృవీకరణ | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (RFC 9207 పరీక్షలు) | ఉన్నప్పుడు, |
| ను ఉపయోగించండి; అలాగే `traceparent`, `tracestate`ను W3C ఫార్మాట్‌లను అనుసరించేలా చేయండి `baggage` తప్పనిసరిగా చేయాలి | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Trace పరీక్షలు) | విరిగిపోయిన stream నుంచి కొత్త request IDతో అభ్యర్థనను మళ్లీ పంపండి |
| తప్పనిసరిగా చేయాలి | Changelog అంశం 9 | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (response పోయిన పరీక్షలు) | తెలియని tools‌ను నిరాకరించండి, ముందుకు పంపే headers‌ను allowlist చేయండి, baggage‌ను వడపోసి, operation keyని ఉపయోగించండి |
| విధానం | ఈ ల్యాబ్ | అన్ని పరీక్షా సమూహాలు | Azure API Management‌కు తనిఖీలను సరిపోల్చండి |

## ఐచ్ఛికం (అదే తనిఖీలను Azure API Management policyగా ఇలా)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) వివరిస్తుంది; ఇది అనుసరించేది
APIM సరిహద్దును కాన్ఫిగర్ చేయండి
[ఇది authentication కోసం](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
ను ఉపయోగిస్తుంది; bodyని `validate-jwt` తో పార్స్ చేసి,
`preserveContent: true`ను పోల్చి, `Mcp-Method`, `Mcp-Name`ను bodyతో పోల్చి, ధృవీకరించిన token‌లోని scopes‌ను తనిఖీ చేసి,
`Mcp-Param-Region` తో అభ్యర్థనను ముందుకు పంపుతుంది.
ఇది పరీక్షించని ఐచ్ఛిక అంశం. దీన్ని అమలు చేయలేదు లేదా నడపలేదు. దీనిపై ఆధారపడే ముందు `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` దీన్ని production కాని API Management instance‌లో పరీక్షించండి. Python మరియు TypeScript పరీక్షలే సూచన ప్రవర్తన.
> మీరు గమనించే SDK తేడాలు
> చెల్లని annotations

## Python,

- **ను నమోదు చేసేటప్పుడు లోపాన్ని లేవనెత్తుతుంది:** ఆ tool‌ను. TypeScript 2.4.0 హెచ్చరికను నమోదు చేసి, అయినప్పటికీ దాన్ని నమోదు చేస్తుంది; అందువల్ల `InvalidSignature` TypeScript పరీక్ష gateway సొంత annotation scanner‌ను తనిఖీ చేస్తుంది.
  Routing తనిఖీలు
  Python యొక్క
- **తనిఖీలు:** ను నిర్వహిస్తుంది. TypeScript SDK తన ఉనికి మరియు పేరును తనిఖీ చేసే ప్రక్రియలను అంతర్గతంగా ఉంచుతుంది కాబట్టి, `classify_inbound_request()` వాటిని స్వయంగా నిర్వహిస్తుంది. `Mcp-Name`.
  Token లేని challenge
  `src/gateway.ts` రెండు ల్యాబ్ gateways కూడా
- **token లేనప్పుడు error code పంపవు; RFC 6750 విభాగం 3.1 సిఫారసు చేసేది ఇదే. TypeScript SDK యొక్క స్వంత:** లో
  ఉంటుంది
  Topology `requireBearerAuth` Python gateway, server, provider‌లను మూడు `invalid_token`.
- **loopback listeners‌గా నడుపుతుంది. TypeScript loopback‌పై gatewayని మాత్రమే నడిపి, server మరియు provider‌లను process‌లోనే పిలుస్తుంది.:** ప్రవర్తనను ధృవీకరించండి
  Python‌లో
  లో 44 పరీక్షలు ఉన్నాయి; TypeScript‌లో

## లో 27 పరీక్షలు ఉన్నాయి. ఇవి offline‌లో నడుస్తాయి; తాత్కాలిక loopback ports‌ను ఉపయోగిస్తాయి.

ప్రమాణం `test_gateway.py`Python పరీక్ష
`test/gateway.test.ts`TypeScript పరీక్ష

| చెల్లుబాటు అయ్యే అభ్యర్థనలో | లేనప్పుడు | ఆమోదించబడుతుంది |
| --- | --- | --- |
| "Mcp-Name లేకుండానే tools list ఆమోదించబడుతుంది" `Mcp-Name` లో URI ఉంటుంది | `test_tools_list_without_mcp_name_passes` | Not ported/లేని లేదా సరిపోలని |
| `Mcp-Name` కు 400 వస్తుంది; అలాగే `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | "Mcp-Method లేకపోతే 400 మరియు -32020తో తిరస్కరించబడుతుంది", "bodyతో సరిపోని Mcp-Method తిరస్కరించబడుతుంది" |
| లేని లేదా సరిపోలని `Mcp-Method` తిరస్కరించబడుతుంది; ముందుకు పంపబడదు `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "bodyతో సరిపోని Mcp-Name తిరస్కరించబడుతుంది; ముందుకు పంపబడదు", "Mcp-Name లేకుండా tools call చేస్తే తిరస్కరించబడుతుంది; ముందుకు పంపబడదు" |
| Protocol version తనిఖీ చేయబడుతుంది `Mcp-Name` "protocol version లేకపోతే -32020 వస్తుంది; పాత version అయితే -32022 వస్తుంది" | `test_missing_mcp_name_on_tools_call_rejected` | పునరావృత headers,/మరియు GET తిరస్కరించబడతాయి |
| "routing header పునరావృతమైతే తిరస్కరించబడుతుంది" | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | చెల్లుబాటు అయ్యే |
| annotation ప్రతిబింబించబడి ధృవీకరించబడుతుంది `Origin`"జాబితాలోని schemaలో x-mcp-header ఉంటుంది; SDK client దాన్ని ప్రతిబింబిస్తుంది" | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | చెల్లని annotation తిరస్కరించబడుతుంది |
| "చెల్లుబాటు అయ్యే మరియు చెల్లని x-mcp-header annotations" `Mcp-Param-Region` header | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | body సరిపోకపోయినా లేదా |
| header లేకపోయినా తిరస్కరించబడుతుంది | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "bodyతో సరిపోని Region header తిరస్కరించబడుతుంది; ముందుకు పంపబడదు", "Region header లేకపోతే తిరస్కరించబడుతుంది" |
| గుర్తించని/header ముందుకు పంపబడుతుంది; ఎలాంటి అనుమతులనూ ఇవ్వదు `Mcp-Param` Not ported | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | Authentication: token లేకపోవడం, issuer, audience, గడువు, signature |
| "token లేకపోతే resource metadataతో, error code లేకుండా 401 వస్తుంది", "అన్ని scopes ఉన్నప్పటికీ తప్పు issuer-இன் token‌కు 401 వస్తుంది", "మరో resource-க்கான token-க்கு 401 வருகிறது", "காலாவதியான token-க்கு 401 வருகிறது" `Mcp-Param` Authorization: scopes, issuer-இலிருந்து தனியாக வைக்கப்பட்டவை | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | "scope இல்லையெனில் 403 வரும் |
| கோர வேண்டிய scope உடன்" | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | திட்டமிடப்பட்ட headers மற்றும் |
| அனுமதி வழங்குவதில்லை | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "திட்டமிடப்பட்ட headers அனுமதி வழங்குவதில்லை: headers அனுமதிக்கப்பட்ட tool-ஐக் குறிக்கின்றன; body வேறொன்றைக் குறிக்கிறது", "அடையாளம் token-இலிருந்து வருகிறது; clientInfo அல்லது header-இலிருந்து அல்ல" insufficient_scope Server scopes-ஐ மீண்டும் சரிபார்க்கிறது |
| "gateway-ஐத் தவிர்த்து அனுகும்போது server scopes-ஐ மீண்டும் சரிபார்க்கிறது" `clientInfo` Step-up: challenge, consent, union, ஒரு retry | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "challenge, consent, scopes-இன் union மற்றும் ஒரு retry" |
| Step-up-ஐ நிராகரித்தாலும் இருக்கும் அணுகல் தொடரும்; மீண்டும் மீண்டும் முயற்சிக்காது | `test_server_rechecks_scope_when_gateway_bypassed` | "நிராகரித்தாலும் இருக்கும் அணுகல் தொடரும்; மீண்டும் மீண்டும் முயற்சிக்காது" |
| Step-up retryகளுக்கு வரம்பு உண்டு | `test_step_up_challenge_consent_union_and_single_retry` | "issuer ஒரு துணைக்குழுவை மட்டுமே வழங்கினாலும் retryகளுக்கு வரம்பு உண்டு" |
| RFC 9207 | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | code பரிமாற்றத்திற்கு முன் சரிபார்க்கப்படுகிறது |
| "RFC 9207: தவறான அல்லது இல்லாத iss, token பரிமாற்றத்திற்கு முன்பே செயல்முறையை நிறுத்துகிறது" | `test_step_up_bounded_when_issuer_grants_subset` | Provider-க்கு ஒரே trace ID, சரியான parent இணைப்புகள் |
| "அதே trace ID, புதிய span IDs, tracestate தக்கவைக்கப்படுகிறது, முக்கியமான baggage நீக்கப்படுகிறது" `iss` தக்கவைக்கப்படுகிறது; முக்கியமான baggage நீக்கப்படுகிறது; பயனர் token முன்னோக்கி அனுப்பப்படுவதில்லை | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "அதே trace ID, புதிய span IDs, tracestate தக்கவைக்கப்படுகிறது, முக்கியமான baggage நீக்கப்படுகிறது" |
| தவறாக அமைந்த | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | புதிய trace-ஐத் தொடங்குகிறது |
| `tracestate` "தவறாக அமைந்த traceparent, call-ஐத் தோல்வిపరచడానికి బదులుగా కొత్త trace‌ని ప్రారంభిస్తుంది" | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | Response పోయినప్పుడు: కొత్త ID, అదే key, ఒక side effect, |
| లేదు `traceparent` "కొత్త request ID, అదే operation key, ఒక booking" | `test_malformed_traceparent_starts_new_trace_not_rejected` | అదే operation keyతో కొత్త request ID, ఒక booking |
| "కొత్త request ID, అదే operation key, ఒక booking" `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | ఒక |
| మళ్లీ ప్రయత్నించే అవకాశం మిగలని కోల్పోయిన ప్రతిస్పందన `ResponseLost` | `test_fresh_key_retry_would_double_book` | మళ్లీ ప్రయత్నాలు ముగిసినప్పుడు, కోల్పోయిన ప్రతిస్పందన ResponseLostగా కనిపిస్తుంది |
| కొత్త కీతో రెండుసార్లు బుక్ అవుతుంది, పాత కీని కొత్త ఆర్గ్యుమెంట్‌లతో మళ్లీ ఉపయోగిస్తే విఫలమవుతుంది | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | పోర్ట్ చేయలేదు |
| డాక్యుమెంట్ చేసిన డెమో అవుట్‌పుట్ సరిపోతుంది | `test_documented_demo_output` | వర్తించదు |

## ఈ ల్యాబ్‌లో లేనివి

- నిజమైన గుర్తింపు ప్రదాత, బ్రౌజర్ దారిమళ్లింపులు, PKCE, ఆథరైజేషన్ సర్వర్
  డిస్కవరీ, క్లయింట్ నమోదు, రిఫ్రెష్ టోకెన్‌లు.
- OpenTelemetry SDK మరియు ఎక్స్‌పోర్టర్. ఈ ల్యాబ్ స్పాన్‌లను మెమరీలో నమోదు చేస్తుంది, తద్వారా పరీక్షలు
  వాటిని తనిఖీ చేయగలవు.
- గేట్‌వే వద్ద ప్రతిస్పందన క్యాషింగ్. ప్రతి ఫలితం యొక్క `cacheScope` ను తనిఖీ చేయండి, ఒక
  భాగస్వామ్య మధ్యవర్తి దాన్ని క్యాష్ చేయడానికి ముందు.
- Tasks ఎక్స్‌టెన్షన్, రేట్ లిమిటింగ్, ప్రొడక్షన్ కీ నిర్వహణ.

## మూలాల ఆధారం

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, మరియు
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (చెల్లని `x-mcp-header` ను నమోదు సమయంలో తిరస్కరిస్తుంది) మరియు
  `src/mcp/client/auth/utils.py` (`union_scopes` మరియు
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) మరియు
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- ఈ ల్యాబ్‌లోని నమూనాలు అనుసరిస్తాయి `02-Security/samples/cimd-dcr-auth` ఈ
  రిపాజిటరీలో, దానిని మార్చకుండా.
- [స్ట్రీమబుల్ HTTP ట్రాన్స్‌పోర్ట్](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [ఆథరైజేషన్](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  మరియు [2026-07-28 మార్పుల నమోదు](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C ట్రేస్ కాంటెక్స్ట్](https://www.w3.org/TR/trace-context/),
  [W3C బ్యాగేజ్](https://www.w3.org/TR/baggage/), మరియు
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

తిరిగి వెళ్లండి [అధునాతన అంశాల పాఠాలకు](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# गेटवे नीति: गेटवेले वास्तवमा फर्वार्ड गर्ने अनुरोधलाई अनुमति दिनुहोस्

> यो पाठ लक्षित छ [MCP विनिर्देशन 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

धेरै MCP डिप्लोयमेन्टमा सर्भरअगाडि गेटवे राखिएको हुन्छ। गेटवेले ट्राफिकलाई रुट गर्छ,
दर-सीमा तोक्छ र अनुमति दिन्छ, प्रायः JSON पार्स नगरी।
2026-07-28 देखि, HTTP क्लाइन्टहरूले JSON-RPC विधि, टुल वा रिसोर्सको नाम,
र चयन गरिएका टुल आर्गुमेन्टहरू HTTP हेडरमा प्रतिलिपि गर्छन्, ताकि गेटवेले यी काम
कम लागतमा गर्न सकोस्। ती हेडरहरू क्लाइन्टले गरेका दाबी हुन्, तथ्य होइनन्। यस प्रयोगशालामा,
तपाईं यस्तो गेटवे बनाउनुहुन्छ जसले हेडरहरू बडीसँग मेल खान्छन् भन्ने प्रमाणित गर्छ, टोकनलाई
प्रमाणित गर्छ, अनि टोकन र फर्वार्ड गरिने बडीका आधारमा अनुमति दिन्छ, हेडरका आधारमा
मात्र कहिल्यै होइन।

कार्यालय भवनको प्रवेशद्वारको स्वागत कक्ष सम्झनुहोस्। तपाईंको आगन्तुक स्टिकरमा "तेस्रो तला,
Sam सँग बैठक" लेखिएको छ। सुरक्षा गार्डले स्टिकर आगन्तुक दर्ता-पुस्तिकाको बुकिङसँग मेल खान्छ कि जाँच्छ,
तपाईंको परिचयपत्र जाँच्छ, अनि बुकिङ र परिचयपत्रका आधारमा निर्णय गर्छ।
बुकिङसँग नमिल्ने स्टिकर भए तपाईंलाई फेरि स्वागत कक्षमा पठाइन्छ,
र स्टिकर मात्रले कहिल्यै ढोका खुल्दैन।

## सिकाइका उद्देश्यहरू

- JSON-RPC बडीसँग `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`जाँच्नुहोस् `Mcp-Param-*`
  र नमिलेमा HTTP 400 सहित अस्वीकार गर्नुहोस्, र `-32020`.
- गोप्य नभएको टुल आर्गुमेन्टलाई `x-mcp-header`टिप्पणी दिनुहोस्, र विनिर्देशनले निषेध गरेका
  टिप्पणीहरू चिन्नुहोस्।
- प्रमाणीकरणलाई (हस्ताक्षर, जारीकर्ता, लक्षित पक्ष, म्याद) बाट अलग राख्नुहोस्
  प्राधिकरण (स्कोपहरू)र प्रक्षेपित हेडरहरूले कहिल्यै पहुँच प्रदान गर्दैनन् भनी प्रमाणित गर्नुहोस्।
- एउटा `403 insufficient_scope` चुनौती फर्काउनुहोस्, त्यसपछि सीमित चरण-अप चलाउनुहोस् जसले
  स्कोपहरूको संयुक्त सेट अनुरोध गर्छ र प्रयोगकर्ताले अस्वीकार गर्दा त्यसलाई सम्हाल्छ।
- W3C `traceparent`, `tracestate`कन्टेक्स्ट बोक्नुहोस्, र `baggage` MCP हप हुँदै
  डाउनस्ट्रिम प्रदायकसम्म पुर्‍याउनुहोस्, र बाटोमा संवेदनशील अतिरिक्त डेटा हटाउनुहोस्।
- प्रतिक्रिया हराएको अवस्थामा लेखन कार्यलाई नयाँ अनुरोध ID र उही
  अपरेसन कुञ्जी प्रयोग गरी पुनः प्रयास गर्नुहोस्, ताकि लेखन एकपटक मात्र होस्।

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [OAuth-सुरक्षित MCP अभिवादन](../mcp-oauth2-demo/README.md),
[MCP टुल अनुरोधहरू रुट गर्नुहोस्](../mcp-routing/README.md)र
[स्टेटलेस अनुरोधहरू र स्पष्ट ह्यान्डलहरू](../../03-GettingStarted/17-stateless-core/README.md).
यस [CIMD प्राधिकरण नमुनाले](../../02-Security/samples/cimd-dcr-auth/README.md)
यस प्रयोगशालामा विस्तार गरिएका हेडर र RFC 9207 जाँचहरू प्रस्तुत गर्छ।

| भाषा | रनटाइम | पिन गरिएको SDK | निर्देशनहरू |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` र `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |

तपाईंलाई क्लाउड सदस्यता, वास्तविक पहिचान प्रदायक वा उत्पादनका
प्रमाणपत्रहरू आवश्यक पर्दैन। सबै कुरा `127.0.0.1` मा चल्छ, जहाँ स्थानीय जारीकर्ताको हस्ताक्षर
कुञ्जी जानाजानी सार्वजनिक राखिएको छ, त्यसैले यसलाई कहिल्यै पुनः प्रयोग नगर्नुहोस्। यस पाठको अन्त्यमा रहेको Azure API Management नीति
वैकल्पिक, परीक्षण नगरिएको अतिरिक्त अभ्यास हो।

## अनुरोधको प्रवाह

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

प्रत्येक समाधानमा उही चार भाग हुन्छन्:

| भाग | Python | TypeScript | यसले के गर्छ |
| --- | --- | --- | --- |
| गेटवे | `gateway.py` | `src/gateway.ts` | ठ्याक्कै जाँचिएका बाइटहरू प्रमाणित, प्रमाणीकरण र प्राधिकरण गर्छ, एउटा स्प्यान रेकर्ड गर्छ र फर्वार्ड गर्छ। |
| MCP सर्भर | `server.py` | `src/server.ts` | प्रदान गर्छ `get_forecast(region)` र `book_slot(operation_key, region, slot)`स्कोपहरू पुनः जाँच्छ, र प्रदायकलाई कल गर्छ। |
| होस्ट क्लाइन्ट | `client.py` | `src/client.ts` | हेडरहरू मिलाउँछ, स्कोपको चरण-अप गर्छ, ट्रेस कन्टेक्स्ट फैलाउँछ र हराएका प्रतिक्रियाहरूलाई सुरक्षित रूपमा पुनः प्रयास गर्छ। |
| प्रयोगशाला जारीकर्ता | `tokens.py` | `src/tokens.ts` | HS256 टोकन जारी र प्रमाणित गर्छ, र नक्कली सहमति तथा कोड आदानप्रदान चलाउँछ। |

## प्रयोगशाला चलाउनुहोस्

बाट [`solution/python`](solution/python/README.md)पिन गरिएको SDK इन्स्टल गर्नुहोस् र
होस्ट क्लाइन्ट चलाउनुहोस्। यसले प्रदायक, MCP सर्भर र गेटवे
नि:शुल्क लुपब्याक पोर्टहरूमा सुरु गर्छ।

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

अपेक्षित आउटपुट:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| आउटपुट | यसले के देखाउँछ |
| --- | --- |
| `tools/list` | कुनै पनि टुल बहिष्कृत छैन, त्यसैले दुवैका `x-mcp-header` टिप्पणीहरू मान्य छन्। |
| `same_trace` | सर्भरको स्प्यानमा होस्टकै ट्रेस ID छ। |
| `provider hop` | होस्टले `tenant=contoso,user.email=alice@example.com`पठायो। अनुमति-सूचीमा रहेको `tenant` सदस्य मात्र प्रदायकसम्म पुग्यो। |
| `step-up consent` | टोकनमा `forecast:read`थियो। `book_slot` चुनौतीले `slots:book`माग्यो, र क्लाइन्टले दुवैको संयुक्त सेट अनुरोध गर्‍यो। |
| `book_slot` | बुकिङ कमिट भएपछि गेटवेले पहिलो प्रतिक्रिया हटायो। पुनः प्रयासमा नयाँ अनुरोध ID र उही अपरेसन कुञ्जी प्रयोग भयो, त्यसैले स्टोरले अर्को बुकिङ गर्नुको सट्टा पहिलेकै बुकिङ फेरि प्रस्तुत गर्‍यो। |

TypeScript समाधानमा परीक्षणहरू मात्र छन्।
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## रुटिङ हेडरहरू बडीसँग जाँच्नुहोस्

Streamable HTTP क्लाइन्टले हरेक POST मा यी हेडरहरू पठाउँछ। गेटवेले
JSON पार्स नगरी तिनलाई पढ्न सक्छ, त्यसैले पहिले ती सही छन् भनी प्रमाणित गर्नुपर्छ।

| हेडर | बडीको स्रोत | कुन अवस्थामा आवश्यक |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | हरेक अनुरोध |
| `Mcp-Method` | `method` | हरेक अनुरोध |
| `Mcp-Name` | `params.name` | `tools/call` र `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

जस्तै कुनै कुरा नबताउने विधि `tools/list` वा `server/discover`байन
`Mcp-Name`र गेटवेले यसलाई स्वीकार गर्छ:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

मान्य अनुरोधबाट सुरु गरेर एउटा कुरा बदल्नुहोस्, गेटवेले फर्वार्ड गर्नुअघि नै
त्यसलाई अस्वीकार गर्छ। यी उही नकारात्मक केसहरू हुन् जुन
[2.x सुरक्षा नमुनाले](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
आफ्नो सर्भरमा पठाउँछ:

| मान्य अनुरोधमा गरिएको परिवर्तन | नतिजा | Python परीक्षण |
| --- | --- | --- |
| हटाउनुहोस् `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| पठाउनुहोस् `Mcp-Method: tools/list` लाई `tools/call` बडीसहित | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| पठाउनुहोस् `tools/call` बिना `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| पठाउनुहोस् `resources/read` सहित `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| हटाउनुहोस् `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| पठाउनुहोस् `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` सहित `data.supported` | `test_older_protocol_version_rejected_400_32022` |

माथिको मान्य `tools/list` अनुरोध, कुनै `Mcp-Name`बिना
`test_tools_list_without_mcp_name_passes`.

का लागि `resources/read`, `Mcp-Name` ले URI बोक्छ, उदाहरणका लागि
`Mcp-Name: forecast://regions`। सादा ASCII का रूपमा पठाउन नसकिने मानले
यो `=?base64?...?=` संकेतक प्रयोग गर्छ, र गेटवेले तुलना गर्नुअघि यसलाई डिकोड गर्छ।

गेटवेले आफ्ना जाँचहरू निश्चित क्रममा चलाउँछ, र प्रत्येक असफलताले
केही पनि फर्वार्ड हुनुअघि अनुरोध रोक्छ:

1. ब्राउजर अनुरोध `Origin` (403)अस्वीकार गर्नुहोस्, JSON नभएको बडी (415)वा यसभन्दा ठूलो बडी
   64 KB (413).
2. वाहक टोकन प्रमाणीकरण गर्नुहोस् (401).
3. एउटा JSON-RPC अनुरोध पार्स गर्नुहोस् (`-32700` वा `-32600`).
4. दोहोरो रुटिङ हेडर, नभएको `MCP-Protocol-Version`
   (`-32020`)वा गेटवेले समर्थन नगर्ने संस्करण अस्वीकार गर्नुहोस् (`-32022`).
5. जाँच्नुहोस् `Mcp-Method` र `Mcp-Name` बडीसँग तुलना गर्नुहोस् (`-32020`).
6. गेटवे नीतिमा टुल वा विधि खोज्नुहोस्। सूचीमा नभएको कुनै पनि कुरा अस्वीकार हुन्छ
   403 `access_denied`.
7. प्रत्येक `Mcp-Param-*` हेडरलाई टुल आर्गुमेन्टसँग जाँच्नुहोस् (`-32020`).
8. स्कोपहरू जाँच्नुहोस् (403 `insufficient_scope`).
9. गेटवे स्प्यान रेकर्ड गर्नुहोस् र प्रमाणित बाइटहरू फर्वार्ड गर्नुहोस्।

बडीसँग नमिल्ने हेडरले HTTP 400 र JSON-RPC त्रुटि दिन्छ,
उदाहरणका लागि:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## गोप्य नभएको आर्गुमेन्टलाई `Mcp-Param-Region`

सर्भरले क्लाइन्टहरूलाई टुल आर्गुमेन्टलाई एउटा `Mcp-Param-{Name}`
हेडरमा प्रतिलिपि गर्न भन्न सक्छ। मौसम पूर्वानुमानको क्षेत्र गोप्य छैन, त्यसैले Python सर्भरले यसलाई टिप्पणी गर्छ:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` त्यसपछि यो प्रोपर्टी स्किमा फर्काउँछ, र क्लाइन्टले हरेक कलमा
`Mcp-Param-Region: north` पठाउँछ:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

मान खाली भएमा, RFC 9110 टोकन नभएमा, वा अर्को टिप्पणीसँग केस नहेरी तुलना गर्दा दोहोरिएमा
विनिर्देशनले टिप्पणीलाई अमान्य ठहर गर्छ। टिप्पणी
मा पनि `number`, `object`वा `array` प्यारामिटरमा, अथवा यस्तो प्रोपर्टीमा पनि अमान्य हुन्छ जुन
मार्फत पुगिन्छ `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
वा `$ref`। अमान्य टिप्पणी भएको टुललाई क्लाइन्टहरूले आफ्नो
टुल सूचीबाट हटाउनुपर्छ। Python SDK अझ अघि बढेर त्यस्तो टुल दर्ता गर्न अस्वीकार गर्छ।

> [!IMPORTANT]
> प्रोक्सी, लोड ब्यालेन्सर र लगहरूले हेडरका मानहरू देख्न सक्छन्। कहिल्यै पासवर्ड,
> API कुञ्जी, टोकन वा व्यक्तिगत डेटा टिप्पणीका रूपमा नराख्नुहोस्। विनिर्देशनले सर्भरहरूले
> **गर्नु हुँदैन** भन्छ।

गेटवेले नचिनेको `Mcp-Param-*` हेडर पनि फर्वार्ड गर्छ, जसरी
विनिर्देशनले माग गर्छ, तर त्यो हेडरले नीतिसम्बन्धी निर्णय कहिल्यै बदल्दैन।

## पहिले प्रमाणीकरण, त्यसपछि बडीका आधारमा प्राधिकरण

गेटवेले दुई छुट्टाछुट्टै जाँच चलाउँछ, र प्रत्येक जाँचको असफलता छुट्टै परीक्षणले
समेट्छ।

**प्रमाणीकरणले** "कसले कल गरिरहेको छ?" भन्ने प्रश्नको जवाफ दिन्छ। गेटवेले
हस्ताक्षर, `iss`, `aud`र `exp`प्रमाणित गर्छ। अर्को जारीकर्ताबाट आएको टोकन असफल हुन्छ,
त्यसमा सबै स्कोप भए पनि; र अर्को रिसोर्सका लागि जारी गरिएको टोकन पनि असफल हुन्छ,
किनकि लक्षित पक्ष यो गेटवेको URL हुनुपर्छ। दुवैमा 401 `invalid_token`.
कुनै टोकन नभएको अनुरोधमा त्रुटि कोडबिना 401 आउँछ, साथै `scope` र
`resource_metadata` पठाइन्छ, ताकि क्लाइन्टले कहाँबाट सुरु गर्ने थाहा पाओस्:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**प्राधिकरणले** "यो कलरले बडीले मागेको काम गर्न पाउँछ?" भन्ने प्रश्नको जवाफ दिन्छ। गेटवेले
बडीबाट टुलको नाम पढ्छ (हेडरहरू त्यससँग मेल खान्छन् भनी पुष्टि गरेपछि) र
आवश्यक स्कोप खोज्छ। `slots:admin` ले जनाउँछ `slots:book`, किनकि
सर्भरहरूले स्कोपको श्रेणीक्रमलाई ध्यानमा राख्नुपर्छ। स्कोप नभएमा आवश्यक प्रत्येक
स्कोप सूचीबद्ध गर्ने एउटै चुनौती आउँछ:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

प्रक्षेपित हेडरहरूले कहिल्यै प्राधिकरण दिँदैनन्। हेडरहरूले
`get_forecast` भन्ने जनाउने तर बडीले `book_slot` कल गर्ने अनुरोधमा, कुनै
स्कोपसम्बन्धी तर्क चल्नुअघि नै हेडर जाँच असफल हुन्छ। कलरको पहिचान केवल टोकनको `sub`
क्लेमबाट आउँछ। गेटवेले `clientInfo` लाई बेवास्ता गर्छ र केवल अनुमति-सूचीमा भएका
हेडरहरू मात्र फर्वार्ड गर्छ, त्यसैले `X-User: admin` जस्तो हेडर सर्भरसम्म कहिल्यै पुग्दैन।

MCP सर्भरले उही टोकन फेरि प्रमाणित गर्छ र स्कोपहरू पुनः जाँच्छ, त्यसैले गेटवे छल्ने अनुरोधले पनि
टोकनले अनुमति दिएभन्दा बढी गर्न सक्दैन। सर्भरले
प्रदायकलाई कल गर्दा प्रयोगकर्ताको टोकन कहिल्यै होइन, आफ्नै प्रमाणपत्र प्रयोग गर्छ।

## स्कोप नभएमा चरण-अप गर्नुहोस्

होस्टले `403 insufficient_scope`पाउँदा, यसले:

1. बाट `scope` पढ्छ।
2. यसअघि अनुरोध गरेका स्कोपहरू र चुनौतीमा दिइएका
   स्कोपहरूको संयुक्त सेट अनुरोध गर्छ। Python मा, `union_scopes()` बाटको `mcp.client.auth.utils` ले यो काम गर्छ।
3. सहमति प्रक्रिया चलाउँछ। प्रयोगशाला जारीकर्ताले परीक्षणले स्वीकृत गर्न, अस्वीकार गर्न वा केही स्कोप मात्र दिन मिल्ने
   सहमति कलब्याक चलाउँछ।
4. प्रमाणित गर्छ `iss` रेकर्ड गरिएको issuer सँग
   code redeem गर्नु अघि (RFC 9207).
5. मूल अनुरोधलाई नयाँ token र नयाँ request ID सहित एकपटक पुनः प्रयास गर्छ।

क्लाइन्टले प्रत्येक server र operation का लागि एकपटक मात्र step-up अनुमति दिन्छ। यदि प्रयोगकर्ता
अस्वीकार गर्छ भने, क्लाइन्टले `StepUpDeclined`उठाउँछ, आफ्नो विद्यमान token कायम राख्छ, र
त्यो operation का लागि फेरि prompt गर्दैन। पुरानो token ले पहिले नै
अनुमति दिएका कलहरू चलिरहन्छन्। Issuer ले केही scopes मात्र प्रदान गरेमा, पुनः प्रयास
फेरि असफल हुन्छ र क्लाइन्ट चक्रमा नफसी रोकिन्छ।

> [!NOTE]
> प्रयोगशालाको issuer मा browser redirect, PKCE, discovery वा client
> registration छैन। यसले consent, union, `iss`र retry logic मात्र देखाउँछ। प्रयोग गर्नुहोस्
> पूर्ण [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> वा पूर्ण authorization code flow का लागि वास्तविक identity provider।

## MCP hop पार गर्दै trace लैजानुहोस्

host ले अनुरोधको `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

प्रत्येक hop ले उही trace ID र नयाँ span ID सहित child span सुरु गर्छ:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway र server spans sibling हुन्, किनभने gateway ले
body जस्ताको तस्तै पठाउँछ, त्यसैले `_meta.traceparent` अझै पनि host span लाई जनाउँछ।
gateway लाई server को parent बनाउन, त्यसले भर्खरै
प्रमाणित गरेको body पुनर्लेखन गर्नुपर्ने हुन्थ्यो।

provider hop मा server ले standard HTTP headers मा trace पठाउँछ। यसले
फर्वार्ड गर्छ `tracestate` पार्स गरिएको अवस्थामा मात्र, र यसले `traceparent` allowlist मा रहेका baggage keys मात्र राख्छ। यसले semicolon-delimited member properties हटाउँछ,
किनभने key allowlist ले ती properties लाई अनुमति दिँदैन। यसले
लाई छुट्टै member का रूपमा र
`user.email` मा property का रूपमा पनि हटाउँछ। एउटा malformed `tenant`ले कल असफल गराउँदैन। Server ले नयाँ trace सुरु गर्छ र
`traceparent` लाई हटाउँछ, जुन W3C Trace Context को आवश्यकताअनुसार हो।
`tracestate`हराएको response लाई दोस्रो side effect बिना पुनः प्रयास गर्नुहोस्

## 2026-07-28 मा, बिग्रिएको response stream ले चलिरहेको अनुरोध हराउँछ। त्यहाँ

कुनै
replay हुँदैन। क्लाइन्टले अनुरोध नयाँ `Last-Event-ID` request ID सहित फेरि पठाउनुपर्छ, त्यसैले तपाईंको application ले retry सुरक्षित बनाउनुपर्छ।
परीक्षण gateway ले एउटा

call फर्वार्ड गर्छ, booking commit हुन दिन्छ, र `book_slot` त्यसपछि खाली event stream फर्काउँछ। क्लाइन्टले कुनै response नदेखी
उठाउँछ। त्यसपछि यसले उही arguments, उही
`ResponseLost`सहित, नयाँ JSON-RPC ID अन्तर्गत पठाउँछ। Booking store caller
`operation_key`र operation key का आधारमा व्यवस्थित हुन्छ, त्यसैले यसले फेरि booking गर्नुको सट्टा
पहिलो booking फर्काउँछ। मिल्दो परीक्षणले नयाँ key हुँदा दुईपटक booking हुने देखाउँछ, `replayed: true`
र अर्को परीक्षणले फरक arguments सहित key पुनः प्रयोग गर्दा असफल हुने देखाउँछ।
प्रत्येक user intent का लागि पहिलो

> [!TIP]
> प्रयासअघि नै operation key एकपटक सिर्जना गर्नुहोस्, र
> त्यस intent का सबै retry मा त्यसलाई पुनः प्रयोग गर्नुहोस्।

## मानकका आवश्यकताहरू र प्रयोगशालाको अभ्यास

| नियम | स्तर | स्रोत | प्रयोगशालाको प्रमाण |
| --- | --- | --- | --- |
| प्रत्येक अनुरोधमा `Mcp-Method` पठाउनुहोस् र `Mcp-Name` मा `tools/call`, `resources/read`र `prompts/get` | आवश्यक | [मानक अनुरोध headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing परीक्षणहरू |
| हराएको वा नमिल्ने routing header अस्वीकार गरी 400 फर्काउनुहोस् र `-32020` | गर्नैपर्छ | [Server प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing परीक्षणहरू |
| प्रतिबिम्बित headers मा निर्भर intermediary ले अनुपस्थित वा पुरानो version अस्वीकार गर्छ | गर्नुपर्छ | [Server प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version परीक्षणहरू |
| Servers ले parameters मा annotations थप्न सक्छन्; clients ले तिनलाई प्रतिबिम्बित गर्छन् र अमान्य annotations भएका tools हटाउँछन् | गर्न सक्छ / गर्नैपर्छ | [Tool parameters बाटका custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` परीक्षणहरू |
| संवेदनशील parameters मा annotation नदिनुहोस् | गर्नु हुँदैन | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` एकमात्र annotated मान हो |
| Header मानहरू body सँग तुलना गरी प्रमाणित गर्नुहोस्; नचिनिएका `Mcp-Param-*` headers | गर्नैपर्छ | [Custom headers का लागि server व्यवहार](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` परीक्षणहरू |
| प्रमाणित गर्नुहोस् `Origin` header र अमान्य भए 403 सहित अस्वीकार गर्नुहोस् | गर्नैपर्छ | [सुरक्षा र endpoint](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Origin परीक्षण |
| Token audience प्रमाणित गर्नुहोस्; अमान्य वा म्याद सकिएको token का लागि 401 फर्काउनुहोस् | गर्नैपर्छ | [Token व्यवस्थापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Authentication परीक्षणहरू |
| क्लाइन्टको token लाई upstream API मा नपठाउनुहोस् | गर्नु हुँदैन | [सुरक्षासम्बन्धी विचारहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Provider credential परीक्षण |
| 403 सहित फर्काउनुहोस् `insufficient_scope`, `scope`र `resource_metadata`एउटै challenge मा आवश्यक सबै scopes सूचीबद्ध गर्दै | गर्नुपर्छ | [Runtime मा insufficient scope त्रुटिहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope परीक्षणहरू |
| Scope hierarchy लाई ध्यानमा राख्नुहोस् | गर्नैपर्छ | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` परीक्षण |
| scopes को union अनुरोध गर्नुहोस्, बढीमा केहीपटक retry गर्नुहोस्, र प्रयासहरू ट्र्याक गर्नुहोस् | गर्नुपर्छ | [Step-up authorization flow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Step-up परीक्षणहरू |
| उपस्थित भएमा प्रमाणित गर्नुहोस् `iss` code redeem गर्नु अघि | गर्नैपर्छ | [Authorization response प्रमाणीकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | RFC 9207 परीक्षणहरू |
| उपस्थित भएमा, `traceparent`, `tracestate`र `baggage` W3C formats पालना गर्नुहोस् | गर्नैपर्छ | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Trace परीक्षणहरू |
| बिग्रिएको stream बाट नयाँ request ID सहित अनुरोध पुनः पठाउनुहोस् | गर्नैपर्छ | [परिवर्तन-सूचीको वस्तु 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | हराएको-response परीक्षणहरू |
| अज्ञात tools अस्वीकार गर्नुहोस्, फर्वार्ड गरिने headers को allowlist बनाउनुहोस्, baggage फिल्टर गर्नुहोस्, र operation key प्रयोग गर्नुहोस् | अभ्यास | यो प्रयोगशाला | सबै परीक्षण समूहहरू |

## जाँचहरूलाई Azure API Management सँग नक्साङ्कन गर्नुहोस् (वैकल्पिक)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) उही जाँचहरूलाई Azure API
Management policy का रूपमा खाका बनाउँछ, र यसले पालना गर्छ
[APIM boundary कन्फिगर गर्नुहोस्](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
यसले प्रयोग गर्छ `validate-jwt` authentication का लागि, body लाई पार्स गर्छ
`preserveContent: true`सँग तुलना गर्छ `Mcp-Method`, `Mcp-Name`र
`Mcp-Param-Region` लाई body सँग, प्रमाणित token का scopes जाँच्छ, र
अनुरोधलाई यससहित फर्वार्ड गर्छ `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` परीक्षण नगरिएको ऐच्छिक उदाहरण हो। यसलाई deploy वा run गरिएको छैन। भर पर्नुअघि
> यसलाई non-production API Management instance मा परीक्षण गर्नुहोस्।
> Python र TypeScript परीक्षणहरू नै सन्दर्भ व्यवहार हुन्।

## तपाईंले देख्नुहुने SDK भिन्नताहरू

- **अमान्य annotations:** Python ले `InvalidSignature` फर्काउँछ, जब तपाईं tool
  दर्ता गर्नुहुन्छ। TypeScript 2.4.0 ले चेतावनी लग गरेर पनि tool दर्ता गर्छ, त्यसैले
  TypeScript परीक्षणले gateway को आफ्नै annotation scanner जाँच्छ।
- **Routing जाँचहरू:** Python को `classify_inbound_request()` ले जाँच्छ `Mcp-Name`.
  TypeScript SDK ले आफ्ना उपस्थिति र नाम जाँचहरू आन्तरिक रूपमा राख्छ, त्यसैले
  `src/gateway.ts` ती आफैँ गर्छ।
- **हराएको token को challenge:** दुवै प्रयोगशाला gateway ले
  token हराएको अवस्थामा कुनै error code पठाउँदैनन्, जसरी RFC 6750 को खण्ड 3.1 ले सिफारिस गर्छ। TypeScript SDK को आफ्नै
  ले `requireBearerAuth` थप्छ `invalid_token`.
- **Topology:** Python ले gateway, server र provider लाई तीनवटा
  loopback listener का रूपमा चलाउँछ। TypeScript ले loopback मा gateway मात्र चलाउँछ र
  server तथा provider लाई process भित्रै कल गर्छ।

## व्यवहार प्रमाणित गर्नुहोस्

Python मा `test_gateway.py`मा 44 वटा परीक्षण छन्, र TypeScript मा 27 वटा परीक्षण
`test/gateway.test.ts`छन्। ती offline छन् र अस्थायी loopback ports प्रयोग गर्छन्।

| मापदण्ड | Python परीक्षण | TypeScript परीक्षण |
| --- | --- | --- |
| कुनै `Mcp-Name` नभएको मान्य अनुरोध सफल हुन्छ | `test_tools_list_without_mcp_name_passes` | "tools/Mcp-Name बिना सूची सफल हुन्छ" |
| `Mcp-Name` को URI हो `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | पोर्ट गरिएको छैन |
| हराएको वा नमिल्ने `Mcp-Method` ले 400 दिन्छ र `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method हराएको अवस्थामा 400 र -32020 सहित अस्वीकार हुन्छ", "body सँग नमिल्ने Mcp-Method अस्वीकार हुन्छ" |
| हराएको वा नमिल्ने `Mcp-Name` अस्वीकार हुन्छ र फर्वार्ड हुँदैन | `test_missing_mcp_name_on_tools_call_rejected` | "body सँग नमिल्ने Mcp-Name अस्वीकार हुन्छ र फर्वार्ड हुँदैन", "Mcp-Name बिना tools/call अस्वीकार हुन्छ र फर्वार्ड हुँदैन" |
| Protocol version जाँचिन्छ | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "protocol version हराएको अवस्थामा -32020 हुन्छ र पुरानो version मा -32022 हुन्छ" |
| दोहोरिएका headers, `Origin`र GET अस्वीकार हुन्छन् | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "दोहोरिएको routing header अस्वीकार हुन्छ" |
| मान्य `Mcp-Param-Region` annotation प्रतिबिम्बित र प्रमाणित हुन्छ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "सूचीबद्ध schema मा x-mcp-header हुन्छ र SDK client ले त्यसलाई प्रतिबिम्बित गर्छ" |
| अमान्य annotation अस्वीकार हुन्छ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "मान्य र अमान्य x-mcp-header annotations" |
| एउटा header/body सँग नमिल्ने वा हराएको `Mcp-Param` header अस्वीकार हुन्छ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body सँग नमिल्ने Region header अस्वीकार हुन्छ र फर्वार्ड हुँदैन", "हराएको Region header अस्वीकार हुन्छ" |
| नचिनिएको `Mcp-Param` header फर्वार्ड हुन्छ र कुनै अधिकार दिँदैन | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | पोर्ट गरिएको छैन |
| Authentication: token, issuer, audience, expiry वा signature हराएको | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token हराएको अवस्थामा resource metadata सहित र error code बिना 401 आउँछ", "सबै scopes भए पनि गलत issuer को token मा 401 आउँछ", "अर्को resource का लागि भएको token मा 401 आउँछ", "म्याद सकिएको token मा 401 आउँछ" |
| Authorization: scopes, issuer बाट अलग राखिएका | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope हराएको अवस्थामा 403 आउँछ insufficient_scope अनुरोध गर्नुपर्ने scope सहित" |
| प्रक्षेपित headers र `clientInfo` ले अधिकार दिँदैनन् | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "प्रक्षेपित headers ले अधिकार दिँदैनन्: headers ले एउटा अनुमति प्राप्त tool जनाउँछन्, body ले अर्को", "पहिचान token बाट लिइन्छ, clientInfo वा header बाट होइन" |
| Server ले scopes फेरि जाँच्छ | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway लाई छल्दा server ले scopes फेरि जाँच्छ" |
| Step-up: challenge, consent, union, एकपटक retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, scopes को union र एकपटक retry" |
| Step-up अस्वीकार गर्दा विद्यमान पहुँच कायम रहन्छ र चक्र चल्दैन | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "अस्वीकार गर्दा विद्यमान पहुँच कायम रहन्छ र चक्र चल्दैन" |
| Step-up retry को सीमा हुन्छ | `test_step_up_bounded_when_issuer_grants_subset` | "issuer ले केही scopes मात्र प्रदान गर्दा retry सीमित हुन्छ" |
| RFC 9207 `iss` code exchange अघि जाँचिन्छ | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: गलत वा हराएको iss ले token exchange अघि नै रोक्छ" |
| provider सम्म उही trace ID र सही parent links | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "उही trace ID, नयाँ span IDs, tracestate कायम, संवेदनशील baggage हटाइयो" |
| `tracestate` कायम, संवेदनशील baggage हटाइयो, user token फर्वार्ड गरिएन | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "उही trace ID, नयाँ span IDs, tracestate कायम, संवेदनशील baggage हटाइयो" |
| एउटा malformed `traceparent` ले नयाँ trace सुरु गर्छ | `test_malformed_traceparent_starts_new_trace_not_rejected` | "malformed traceparent ले कल असफल गराउनुको सट्टा नयाँ trace सुरु गर्छ" |
| हराएको response: नयाँ ID, उही key, एउटा side effect, कुनै `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "नयाँ request ID, उही operation key, एउटा booking" |
| पुनः प्रयास बाँकी नभएको हराएको प्रतिक्रियाले यो त्रुटि दिन्छ `ResponseLost` | `test_fresh_key_retry_would_double_book` | "पुनः प्रयास सकिएपछि हराएको प्रतिक्रिया ResponseLost का रूपमा देखिन्छ" |
| नयाँ कुञ्जीले दुई पटक बुक गर्छ, र नयाँ तर्कहरूसहित पुनः प्रयोग गरिएको कुञ्जी असफल हुन्छ | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | पोर्ट गरिएको छैन |
| दस्तावेजीकृत डेमोको आउटपुट मेल खान्छ | `test_documented_demo_output` | लागू हुँदैन |

## यस प्रयोगशालाले समेट्न नसकेका कुरा

- वास्तविक पहिचान प्रदायक, ब्राउजर रिडाइरेक्टहरू, PKCE, प्राधिकरण सर्भर
  डिस्कभरी, क्लाइन्ट दर्ता, र रिफ्रेस टोकनहरू।
- OpenTelemetry SDK र एक्सपोर्टर। प्रयोगशालाले स्प्यानहरू मेमोरीमा रेकर्ड गर्छ, ताकि परीक्षणहरूले
  तिनको जाँच गर्न सकून्।
- गेटवेमा प्रतिक्रियाको क्यासिङ। प्रत्येक नतिजाको `cacheScope` अघि
  साझा मध्यवर्ती प्रणालीले त्यसलाई क्यास गर्छ।
- Tasks एक्स्टेन्सन, अनुरोध-दर सीमा, र उत्पादन वातावरणका कुञ्जी व्यवस्थापन।

## स्रोतको उत्पत्ति

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, र
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (अवैध इनपुटलाई अस्वीकार गर्छ `x-mcp-header` दर्ता गर्दा) र
  `src/mcp/client/auth/utils.py` (`union_scopes` र
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) र
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- प्रयोगशालाका ढाँचाहरू यसको अनुसरण गर्छन् `02-Security/samples/cimd-dcr-auth` यस
  रिपोजिटरीमा, यसलाई परिवर्तन नगरी।
- [Streamable HTTP ट्रान्सपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  र [2026-07-28 को परिवर्तन अभिलेख](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), र
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

फर्कनुहोस् [उन्नत विषयका पाठहरूमा](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
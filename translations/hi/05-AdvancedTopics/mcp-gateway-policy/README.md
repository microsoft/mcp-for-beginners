# गेटवे नीति: उस अनुरोध को अधिकृत करें जिसे गेटवे वास्तव में आगे भेजता है

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

कई MCP परिनियोजनों में सर्वर के सामने एक गेटवे होता है। गेटवे ट्रैफ़िक को रूट करता है,
दर-सीमित करता है और अधिकृत करता है, अक्सर JSON को पार्स किए बिना। चूँकि
2026-07-28 से HTTP क्लाइंट JSON-RPC विधि, टूल या संसाधन का नाम,
और चुने हुए टूल तर्क HTTP हेडर में कॉपी करते हैं, ताकि गेटवे यह काम
कम लागत में कर सकें। ये हेडर क्लाइंट के दावे हैं, तथ्य नहीं। इस लैब में,
आप एक ऐसा गेटवे बनाएँगे जो साबित करता है कि हेडर बॉडी से मेल खाते हैं, टोकन
को प्रमाणित करता है, और फिर टोकन तथा आगे भेजी जाने वाली बॉडी के आधार पर अधिकृत करता है,
कभी भी केवल हेडर के आधार पर नहीं।

इसे किसी कार्यालय भवन के स्वागत-कक्ष की तरह समझें। आपके आगंतुक बैज पर लिखा है, “तीसरी मंज़िल,
सैम के साथ बैठक।” सुरक्षा-कर्मी जाँचता है कि बैज आगंतुक लॉग में दर्ज बुकिंग से मेल खाता है,
आपका पहचान-पत्र जाँचता है, और बुकिंग तथा पहचान-पत्र के आधार पर निर्णय लेता है।
बुकिंग से मेल न खाने वाला बैज आपको वापस स्वागत-कक्ष भेजता है,
और केवल बैज से कभी कोई दरवाज़ा नहीं खुलता।

## सीखने के उद्देश्य

- जाँचें `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, और `Mcp-Param-*`
  JSON-RPC बॉडी से मिलान करें, और मेल न होने पर HTTP 400 के साथ अस्वीकार करें `-32020`.
- किसी गैर-गोपनीय टूल तर्क को `x-mcp-header`से एनोटेट करें, और पहचानें कि
  विनिर्देश किन एनोटेशन को प्रतिबंधित करता है।
- प्रमाणीकरण को (हस्ताक्षर, जारीकर्ता, ऑडियंस, समाप्ति) से अलग रखें
  प्राधिकरण (स्कोप)और साबित करें कि प्रोजेक्ट किए गए हेडर कभी पहुँच प्रदान नहीं करते।
- एक `403 insufficient_scope` चैलेंज लौटाएँ, फिर सीमित स्टेप-अप चलाएँ जो
  स्कोप का संघ माँगे और उपयोगकर्ता के मना करने पर उसे संभाले।
- W3C `traceparent`, `tracestate`को आगे ले जाएँ, और `baggage` MCP हॉप के पार
  डाउनस्ट्रीम प्रदाता तक, और रास्ते में संवेदनशील अतिरिक्त डेटा हटा दें।
- जिस लेखन की प्रतिक्रिया खो गई हो, उसे नए अनुरोध ID और उसी
  ऑपरेशन कुंजी से पुनः प्रयास करें, ताकि लेखन एक ही बार हो।

## पूर्वापेक्षाएँ

पूरा करें [OAuth-सुरक्षित MCP अभिवादन](../mcp-oauth2-demo/README.md),
[MCP टूल अनुरोधों को रूट करें](../mcp-routing/README.md), और
[स्टेटलेस अनुरोध और स्पष्ट हैंडल](../../03-GettingStarted/17-stateless-core/README.md).
यह [CIMD प्राधिकरण नमूना](../../02-Security/samples/cimd-dcr-auth/README.md)
इस लैब में उपयोग किए गए हेडर और RFC 9207 जाँचों का परिचय देता है।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` और `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |

आपको क्लाउड सदस्यता, किसी वास्तविक पहचान प्रदाता या उत्पादन
क्रेडेंशियल की आवश्यकता नहीं है। सब कुछ `127.0.0.1` पर चलता है, जहाँ स्थानीय जारीकर्ता की हस्ताक्षर
कुंजी जानबूझकर सार्वजनिक है, इसलिए इसे कभी दोबारा उपयोग न करें। इस पाठ के अंत में दिया गया Azure API Management नीति
वैकल्पिक, अपरीक्षित ऐच्छिक अभ्यास है।

## अनुरोध का प्रवाह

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

हर समाधान के चार समान भाग हैं:

| भाग | Python | TypeScript | यह क्या करता है |
| --- | --- | --- | --- |
| गेटवे | `gateway.py` | `src/gateway.ts` | जाँचे गए सटीक बाइट्स को मान्य करता है, प्रमाणित करता है, अधिकृत करता है, स्पैन दर्ज करता है और आगे भेजता है। |
| MCP सर्वर | `server.py` | `src/server.ts` | उपलब्ध कराता है `get_forecast(region)` और `book_slot(operation_key, region, slot)`, स्कोप फिर से जाँचता है और प्रदाता को कॉल करता है। |
| होस्ट क्लाइंट | `client.py` | `src/client.ts` | हेडर का प्रतिबिंब बनाता है, स्कोप का स्टेप-अप करता है, ट्रेस संदर्भ आगे भेजता है और खोई प्रतिक्रियाओं पर सुरक्षित रूप से पुनः प्रयास करता है। |
| लैब जारीकर्ता | `tokens.py` | `src/tokens.ts` | HS256 टोकन जारी और सत्यापित करता है, और नकली सहमति तथा कोड विनिमय चलाता है। |

## लैब चलाएँ

यहाँ से [`solution/python`](solution/python/README.md)पिन किया गया SDK इंस्टॉल करें और
होस्ट क्लाइंट चलाएँ। यह प्रदाता, MCP सर्वर और गेटवे को
उपलब्ध खाली लूपबैक पोर्ट पर शुरू करता है।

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

| आउटपुट | यह क्या दिखाता है |
| --- | --- |
| `tools/list` | किसी भी टूल को बाहर नहीं रखा गया है, इसलिए दोनों `x-mcp-header` एनोटेशन मान्य हैं। |
| `same_trace` | सर्वर का स्पैन होस्ट की ट्रेस ID साझा करता है। |
| `provider hop` | होस्ट ने `tenant=contoso,user.email=alice@example.com`भेजा। केवल अनुमत-सूची वाला `tenant` सदस्य प्रदाता तक पहुँचा। |
| `step-up consent` | टोकन में `forecast:read`था। `book_slot` चैलेंज ने `slots:book`माँगा, और क्लाइंट ने दोनों का संघ माँगा। |
| `book_slot` | बुकिंग कमिट होने के बाद गेटवे ने पहली प्रतिक्रिया हटा दी। पुनः प्रयास में नया अनुरोध ID और वही ऑपरेशन कुंजी इस्तेमाल हुई, इसलिए स्टोर ने दूसरी बुकिंग बनाने के बजाय पहले वाली बुकिंग दोबारा लौटाई। |

TypeScript समाधान में केवल परीक्षण हैं। यहाँ से
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## रूटिंग हेडर का बॉडी से मिलान करें

Streamable HTTP क्लाइंट हर POST पर ये हेडर भेजता है। गेटवे इन्हें
JSON पार्स किए बिना पढ़ सकता है, इसलिए उसे पहले साबित करना होगा कि ये सही हैं।

| हेडर | बॉडी स्रोत | इस पर आवश्यक |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | हर अनुरोध |
| `Mcp-Method` | `method` | हर अनुरोध |
| `Mcp-Name` | `params.name` | `tools/call` और `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ऐसी विधि जो किसी चीज़ का नाम न बताए, जैसे `tools/list` या `server/discover`, उसमें कोई
`Mcp-Name`नहीं होता, और गेटवे उसे स्वीकार करता है:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

किसी मान्य अनुरोध से शुरू करें और एक चीज़ बदलें; गेटवे उसे अस्वीकार कर देता है
कुछ भी आगे भेजने से पहले। ये वही नकारात्मक मामले हैं जिन्हें
[2.x सुरक्षा नमूना](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
अपने सर्वर को भेजता है:

| मान्य अनुरोध में बदलाव | परिणाम | Python परीक्षण |
| --- | --- | --- |
| हटाएँ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| भेजें `Mcp-Method: tools/list` के साथ `tools/call` बॉडी | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| भेजें `tools/call` के बिना `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| भेजें `resources/read` के साथ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| हटाएँ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| भेजें `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` के साथ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

ऊपर दिया गया मान्य `tools/list` अनुरोध, जिसमें कोई `Mcp-Name`नहीं है,
`test_tools_list_without_mcp_name_passes`.

के लिए `resources/read`, `Mcp-Name` URI साथ ले जाता है, उदाहरण के लिए
`Mcp-Name: forecast://regions`। ऐसा मान जो सादे ASCII के रूप में नहीं जा सकता, उसमें
का `=?base64?...?=` सेंटिनल इस्तेमाल होता है, और तुलना करने से पहले गेटवे उसे डिकोड करता है।

गेटवे अपनी जाँचें एक निश्चित क्रम में चलाता है, और हर विफलता
अनुरोध को आगे भेजे जाने से पहले रोक देती है:

1. ब्राउज़र `Origin` (403)को, गैर-JSON बॉडी (415)को, या
   64 KB से बड़ी बॉडी (413).
2. बेयरर टोकन प्रमाणित करें (401).
3. एक JSON-RPC अनुरोध पार्स करें (`-32700` या `-32600`).
4. दोहराए गए रूटिंग हेडर, अनुपस्थित `MCP-Protocol-Version`
   (`-32020`)को, या ऐसे संस्करण को अस्वीकार करें जिसका गेटवे समर्थन नहीं करता (`-32022`).
5. जाँचें `Mcp-Method` और `Mcp-Name` का बॉडी से मिलान करें (`-32020`).
6. गेटवे नीति में टूल या विधि देखें। सूची में न होने वाली हर चीज़ को अस्वीकार किया जाता है
   403 `access_denied`.
7. हर `Mcp-Param-*` हेडर का टूल तर्कों से मिलान करें (`-32020`).
8. स्कोप जाँचें (403 `insufficient_scope`).
9. गेटवे स्पैन दर्ज करें और मान्य किए गए बाइट्स आगे भेजें।

बॉडी से मेल न खाने वाले हेडर पर HTTP 400 और JSON-RPC त्रुटि मिलती है,
उदाहरण के लिए:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## किसी गैर-गोपनीय तर्क का प्रतिबिंब बनाएँ `Mcp-Param-Region`

सर्वर क्लाइंट से टूल तर्क को किसी `Mcp-Param-{Name}`
हेडर में कॉपी करने के लिए कह सकता है। पूर्वानुमान का क्षेत्र गोपनीय नहीं है, इसलिए Python सर्वर इसे एनोटेट करता है:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` फिर यह प्रॉपर्टी स्कीमा लौटाता है, और क्लाइंट हर कॉल के साथ
`Mcp-Param-Region: north` भेजता है:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

विनिर्देश किसी एनोटेशन को अमान्य मानता है, यदि उसका मान खाली हो,
RFC 9110 टोकन न हो, या केस की परवाह किए बिना किसी दूसरे एनोटेशन को दोहराता हो। यह
इन पर भी `number`, `object`या `array` पैरामीटर, अथवा ऐसी प्रॉपर्टी पर अमान्य है
जिस तक `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
या `$ref`के ज़रिए पहुँचा जाता है। क्लाइंट को अमान्य एनोटेशन वाले टूल को अपनी
टूल सूची से हटाना होगा। Python SDK इससे भी आगे जाकर टूल पंजीकृत करने से मना करता है।

> [!IMPORTANT]
> प्रॉक्सी, लोड बैलेंसर और लॉग हेडर के मान देख सकते हैं। कभी भी किसी
> पासवर्ड, API कुंजी, टोकन या निजी डेटा को एनोटेट न करें। विनिर्देश कहता है कि सर्वर
> **को ऐसा** नहीं करना चाहिए।

गेटवे एक ऐसा `Mcp-Param-*` हेडर भी आगे भेजता है जिसे वह पहचानता नहीं है, जैसा कि
विनिर्देश के अनुसार आवश्यक है, लेकिन वह हेडर कभी भी नीति संबंधी निर्णय नहीं बदलता।

## पहले प्रमाणित करें, फिर बॉडी के आधार पर अधिकृत करें

गेटवे दो अलग-अलग जाँचें चलाता है, और हर एक की विफलता को अलग से
परीक्षण में शामिल किया गया है।

**प्रमाणीकरण** इस प्रश्न का उत्तर देता है, “कौन कॉल कर रहा है?” गेटवे इसकी
हस्ताक्षर, `iss`, `aud`और `exp`जाँचता है। किसी दूसरे जारीकर्ता का टोकन विफल हो जाता है, भले ही
उसमें सभी स्कोप हों, और किसी दूसरे संसाधन के लिए जारी किया गया टोकन भी विफल होता है
क्योंकि ऑडियंस इस गेटवे का URL होना चाहिए। दोनों पर 401 मिलता है `invalid_token`.
बिना टोकन वाले अनुरोध पर कोई त्रुटि कोड दिए बिना 401 मिलता है, साथ ही `scope` और
`resource_metadata` भी, ताकि क्लाइंट जान सके कि कहाँ से शुरू करना है:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**प्राधिकरण** इस प्रश्न का उत्तर देता है, “क्या यह कॉलर वह कर सकता है जो बॉडी कहती है?” गेटवे
बॉडी से टूल का नाम पढ़ता है (हेडर का उससे मेल होना सुनिश्चित करने के बाद) और
आवश्यक स्कोप देखता है। `slots:admin` का अर्थ है `slots:book`, क्योंकि
सर्वर को स्कोप पदानुक्रमों का ध्यान रखना होता है। अनुपस्थित स्कोप पर एक ही
चैलेंज मिलता है, जिसमें ऑपरेशन के लिए आवश्यक सभी स्कोप सूचीबद्ध होते हैं:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

प्रोजेक्ट किए गए हेडर कभी प्राधिकरण नहीं देते। ऐसा अनुरोध जिसके हेडर में
`get_forecast` का नाम हो, जबकि बॉडी में `book_slot` कॉल हो, वह हेडर जाँच में विफल हो जाता है, इससे पहले कि
कोई भी स्कोप लॉजिक चले। कॉलर की पहचान केवल टोकन के `sub`
क्लेम से आती है। गेटवे `clientInfo` को अनदेखा करता है और केवल अनुमत-सूची वाले
हेडर आगे भेजता है, इसलिए जैसे हेडर `X-User: admin` कभी सर्वर तक नहीं पहुँचता।

MCP सर्वर उसी टोकन को फिर से मान्य करता है और स्कोप दोबारा जाँचता है, इसलिए गेटवे को बायपास करने वाला अनुरोध
भी टोकन द्वारा अनुमत सीमा से अधिक कुछ नहीं कर सकता। जब
सर्वर प्रदाता को कॉल करता है, तो वह उपयोगकर्ता के टोकन की जगह अपने क्रेडेंशियल का उपयोग करता है।

## स्कोप अनुपस्थित हो तो स्टेप-अप करें

जब होस्ट को `403 insufficient_scope`मिलता है, तो वह:

1. चैलेंज से `scope` पढ़ता है।
2. पहले माँगे गए स्कोप और चैलेंज में दिए गए स्कोप का संघ माँगता है। Python में,
   यह काम `union_scopes()` से `mcp.client.auth.utils` होता है।
3. सहमति प्रक्रिया चलाता है। लैब जारीकर्ता एक सहमति कॉलबैक चलाता है, जिसे परीक्षण में
   स्वीकृति, अस्वीकृति, या केवल कुछ स्कोप देने के लिए सेट किया जा सकता है।
4. मान्य करता है `iss` प्राधिकरण प्रतिक्रिया में दर्ज issuer से
   कोड रिडीम करने से पहले (RFC 9207).
5. नए टोकन और नई अनुरोध ID के साथ मूल अनुरोध को एक बार फिर भेजता है।

क्लाइंट प्रत्येक सर्वर और ऑपरेशन के लिए केवल एक बार अतिरिक्त प्राधिकरण का प्रयास करता है। यदि उपयोगकर्ता
मना करता है, तो क्लाइंट `StepUpDeclined`उठाता है, अपना मौजूदा टोकन बनाए रखता है और
उस ऑपरेशन के लिए दोबारा संकेत नहीं देता। पुराने टोकन से पहले ही अनुमत कॉल
काम करते रहते हैं। यदि issuer केवल कुछ scopes देता है, तो पुनः प्रयास
फिर विफल हो जाता है और क्लाइंट लूप में जाने के बजाय रुक जाता है।

> [!NOTE]
> लैब issuer में ब्राउज़र रीडायरेक्ट, PKCE, discovery या क्लाइंट
> पंजीकरण नहीं है। यह केवल सहमति, union, `iss`और पुनः प्रयास का तर्क दिखाता है। इस्तेमाल करें
> पूरे authorization code flow के लिए [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> या किसी वास्तविक identity provider का।

## MCP hop के दौरान trace को बनाए रखें

होस्ट अनुरोध के `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

हर hop समान trace ID और नई span ID के साथ एक child span शुरू करता है:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

गेटवे और सर्वर spans sibling हैं, क्योंकि गेटवे अनुरोध का
body बिना बदलाव के आगे भेजता है, इसलिए `_meta.traceparent` अब भी host span को दर्शाता है। गेटवे को
सर्वर का parent बनाने के लिए, उसे उस body को फिर से लिखना होगा जिसे उसने अभी
मान्य किया है।

प्रदाता hop पर, सर्वर trace को मानक HTTP headers में भेजता है। यह
आगे भेजता है `tracestate` केवल तब, जब `traceparent` पार्स किया गया हो, और केवल
अनुमत baggage keys बनाए रखता है। यह semicolon से अलग किए गए member properties को हटा देता है
क्योंकि key allowlist उन properties को अधिकृत नहीं करती। इससे
`user.email` अलग member के रूप में और `tenant`पर property के रूप में—दोनों जगह से हट जाता है। अमान्य
`traceparent` कॉल को विफल नहीं करता। सर्वर एक नया trace शुरू करता है और
`tracestate`को हटा देता है, जैसा W3C Trace Context में आवश्यक है।

## खोई हुई प्रतिक्रिया को बिना दूसरा side effect किए फिर से पाने का प्रयास करें

2026-07-28 को, एक टूटी हुई response stream से चल रहा अनुरोध खो जाता है। वहाँ
कोई `Last-Event-ID` पुनः चलाना नहीं है। क्लाइंट को नए
अनुरोध ID के साथ अनुरोध फिर भेजना होगा, इसलिए आपके ऐप्लिकेशन को पुनः प्रयास सुरक्षित बनाना होगा।

परीक्षण गेटवे एक `book_slot` कॉल आगे भेजता है, बुकिंग को commit होने देता है और
फिर एक खाली event stream लौटाता है। क्लाइंट को कोई प्रतिक्रिया नहीं मिलती और वह
`ResponseLost`उठाता है। इसके बाद वह समान arguments, जिनमें समान
`operation_key`भी शामिल है, नई JSON-RPC ID के अंतर्गत भेजता है। बुकिंग स्टोर caller
और operation key के आधार पर रखी जाती है, इसलिए वह पहली बुकिंग लौटाता है और `replayed: true`
दोबारा बुकिंग नहीं करता। एक मेल खाता परीक्षण दिखाता है कि नई key से दो बार बुकिंग होगी
और दूसरा दिखाता है कि अलग arguments के साथ उसी key का फिर उपयोग विफल होता है।

> [!TIP]
> पहले प्रयास से पहले, हर उपयोगकर्ता इरादे के लिए operation key एक बार बनाएँ
> और उस इरादे के हर पुनः प्रयास में उसका फिर उपयोग करें।

## नियमात्मक आवश्यकताएँ और लैब में अभ्यास

| नियम | स्तर | स्रोत | लैब में प्रमाण |
| --- | --- | --- | --- |
| हर अनुरोध पर `Mcp-Method` भेजें और `Mcp-Name` पर `tools/call`, `resources/read`भेजें, और `prompts/get` | आवश्यक | [मानक अनुरोध headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | रूटिंग परीक्षण |
| अनुपस्थित या मेल न खाने वाले routing header को 400 के साथ अस्वीकार करें और `-32020` | अनिवार्य | [सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | रूटिंग परीक्षण |
| ऐसा intermediary जो mirror किए गए headers पर निर्भर करता है, अनुपस्थित या पुराने संस्करण को अस्वीकार करता है | अनुशंसित | [सर्वर सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | संस्करण परीक्षण |
| सर्वर parameters पर annotations जोड़ सकते हैं; क्लाइंट उन्हें mirror करते हैं और अमान्य annotations वाले tools को हटा देते हैं | वैकल्पिक / अनिवार्य | [tool parameters से कस्टम headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` परीक्षण |
| संवेदनशील parameters पर annotation न जोड़ें | अनुशंसित नहीं | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ही एकमात्र annotated value है |
| header values को body के विरुद्ध मान्य करें; अपरिचित `Mcp-Param-*` headers को आगे भेजें | अनिवार्य | [कस्टम headers के लिए सर्वर का व्यवहार](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` परीक्षण |
| header को मान्य करें और अमान्य होने पर उसे 403 के साथ अस्वीकार करें `Origin` अनिवार्य | सुरक्षा और endpoint | [Origin परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | टोकन का audience मान्य करें; अमान्य या समय-सीमा समाप्त टोकन के लिए 401 लौटाएँ |
| अनिवार्य | टोकन प्रबंधन | [प्रमाणीकरण परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | क्लाइंट का टोकन upstream API को आगे न भेजें |
| अनुमत नहीं | सुरक्षा संबंधी विचार | [प्रदाता credential परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 403 के साथ |
| और `insufficient_scope`, `scope`लौटाएँ; एक ही challenge में सभी आवश्यक scopes सूचीबद्ध करें `resource_metadata`अनुशंसित | रनटाइम insufficient scope त्रुटियाँ | [scope परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | scope पदानुक्रम का ध्यान रखें |
| अनिवार्य | अतिरिक्त प्राधिकरण प्रवाह | [परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` अधिकतम कुछ बार scopes का union माँगें, पुनः प्रयासों की संख्या सीमित रखें और प्रयासों का हिसाब रखें |
| अनुशंसित | अतिरिक्त प्राधिकरण प्रवाह | [अतिरिक्त प्राधिकरण परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | मौजूद |
| कोड रिडीम करने से पहले उसे मान्य करें `iss` अनिवार्य | प्राधिकरण प्रतिक्रिया सत्यापन | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (RFC 9207 परीक्षण) | मौजूद होने पर, |
| और `traceparent`, `tracestate`W3C प्रारूपों का पालन करें `baggage` अनिवार्य | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Trace परीक्षण) | टूटी हुई stream से नए अनुरोध ID के साथ अनुरोध फिर जारी करें |
| अनिवार्य | परिवर्तन-सूची मद 9 | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (खोई हुई प्रतिक्रिया के परीक्षण) | अज्ञात tools को अस्वीकार करें, आगे भेजे जाने वाले headers की allowlist रखें, baggage को फ़िल्टर करें और operation key का उपयोग करें |
| अभ्यास | यह लैब | सभी परीक्षण समूह | Azure API Management के साथ जाँचों का मिलान करें |

## वैकल्पिक (इसी जाँच का Azure API)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Management policy के रूप में खाका प्रस्तुत करता है, जिसका पालन करते हुए
APIM सीमा कॉन्फ़िगर करें
[यह प्रमाणीकरण के लिए](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
का उपयोग करता है, body को `validate-jwt` के साथ पार्स करता है,
`preserveContent: true`की तुलना करता है और `Mcp-Method`, `Mcp-Name`को body के साथ जाँचता है, मान्य टोकन से scopes की जाँच करता है और
`Mcp-Param-Region` अनुरोध को
के साथ आगे भेजता है। `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` यह ऐसा वैकल्पिक अभ्यास है जिसका परीक्षण नहीं हुआ है। इसे deploy या run नहीं किया गया। इस पर निर्भर होने से पहले
> इसे किसी गैर-उत्पादन API Management instance में जाँचें।
> Python और TypeScript परीक्षण ही संदर्भ व्यवहार हैं।

## SDK में दिखने वाले अंतर

- **अमान्य annotations:** Python `InvalidSignature` तब त्रुटि देता है जब आप
  tool को register करते हैं। TypeScript 2.4.0 चेतावनी लॉग करता है और फिर भी उसे register कर देता है, इसलिए
  TypeScript परीक्षण गेटवे के अपने annotation scanner की जाँच करता है।
- **रूटिंग जाँचें:** Python का `classify_inbound_request()` जाँचता है `Mcp-Name`.
  TypeScript SDK मौजूदगी और नाम की जाँचें अपने भीतर रखता है, इसलिए
  `src/gateway.ts` उन्हें स्वयं करता है।
- **गुम-टोकन challenge:** जब
  टोकन अनुपस्थित होता है, तो दोनों लैब गेटवे कोई error code नहीं भेजते, जैसा RFC 6750 के खंड 3.1 में सुझाया गया है। TypeScript SDK का अपना
  जोड़ता है `requireBearerAuth` टोपोलॉजी `invalid_token`.
- **Python गेटवे, सर्वर और प्रदाता को तीन:** loopback listeners के रूप में चलाता है। TypeScript केवल गेटवे को loopback पर चलाता है और
  सर्वर तथा प्रदाता को प्रक्रिया के भीतर कॉल करता है।
  व्यवहार की पुष्टि करें

## Python में 44 परीक्षण हैं

में, और TypeScript में 27 परीक्षण हैं `test_gateway.py`में। ये ऑफ़लाइन चलते हैं और अस्थायी loopback ports का उपयोग करते हैं।
`test/gateway.test.ts`मानदंड

| Python परीक्षण | TypeScript परीक्षण | बिना |
| --- | --- | --- |
| के मान्य अनुरोध `Mcp-Name` सफल होता है | `test_tools_list_without_mcp_name_passes` | "Mcp-Name के बिना tools/सूची सफल होती है" |
| `Mcp-Name` पर URI है `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | पोर्ट नहीं किया गया |
| अनुपस्थित या मेल न खाने वाला `Mcp-Method` 400 देता है और `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Mcp-Method अनुपस्थित होने पर 400 और -32020 के साथ अस्वीकार होता है", "body से असहमत Mcp-Method अस्वीकार होता है" |
| अनुपस्थित या मेल न खाने वाला `Mcp-Name` अस्वीकार किया जाता है और आगे नहीं भेजा जाता | `test_missing_mcp_name_on_tools_call_rejected` | "body से असहमत Mcp-Name अस्वीकार किया जाता है और आगे नहीं भेजा जाता", "Mcp-Name के बिना tools/कॉल अस्वीकार किया जाता है और आगे नहीं भेजा जाता" |
| प्रोटोकॉल संस्करण की जाँच होती है | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "अनुपस्थित protocol version पर -32020 और पुराने संस्करण पर -32022 मिलता है" |
| दोहराए गए headers, `Origin`और GET अस्वीकार किए जाते हैं | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "दोहराया गया routing header अस्वीकार किया जाता है" |
| मान्य `Mcp-Param-Region` annotation mirror किया जाता है और मान्य होता है | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "सूचीबद्ध schema में x-mcp-header होता है और SDK क्लाइंट उसे mirror करता है" |
| अमान्य annotation अस्वीकार किया जाता है | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "मान्य और अमान्य x-mcp-header annotations" |
| header और/body में अंतर या अनुपस्थित `Mcp-Param` header अस्वीकार किया जाता है | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body से असहमत Region header अस्वीकार किया जाता है और आगे नहीं भेजा जाता", "अनुपस्थित Region header अस्वीकार किया जाता है" |
| अपरिचित `Mcp-Param` header आगे भेजा जाता है और कोई अनुमति नहीं देता | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | पोर्ट नहीं किया गया |
| प्रमाणीकरण: अनुपस्थित token, issuer, audience, expiry, signature | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "अनुपस्थित token पर resource metadata के साथ 401 और कोई error code नहीं मिलता", "सभी scopes होने पर भी गलत issuer के token पर 401 मिलता है", "किसी अन्य resource के लिए बने token पर 401 मिलता है", "समय-सीमा समाप्त token पर 401 मिलता है" |
| प्राधिकरण: scopes, issuer से अलग रखे गए | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "अनुपस्थित scope पर 403 मिलता है insufficient_scope और माँगने के लिए scope दिया जाता है" |
| प्रोजेक्ट किए गए headers और `clientInfo` प्राधिकरण नहीं देते | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "प्रोजेक्ट किए गए headers प्राधिकरण नहीं देते: headers एक अनुमत tool का नाम बताते हैं, जबकि body दूसरे का", "पहचान token से मिलती है, clientInfo या header से नहीं" |
| सर्वर scopes की फिर से जाँच करता है | `test_server_rechecks_scope_when_gateway_bypassed` | "गेटवे को bypass करने पर सर्वर scopes की फिर से जाँच करता है" |
| अतिरिक्त प्राधिकरण: challenge, सहमति, union, एक पुनः प्रयास | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, सहमति, scopes का union और एक पुनः प्रयास" |
| अतिरिक्त प्राधिकरण से इनकार करने पर मौजूदा पहुँच बनी रहती है और लूप नहीं चलता | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "इनकार करने पर मौजूदा पहुँच बनी रहती है और लूप नहीं चलता" |
| अतिरिक्त प्राधिकरण के पुनः प्रयास सीमित हैं | `test_step_up_bounded_when_issuer_grants_subset` | "जब issuer केवल कुछ scopes देता है, तो पुनः प्रयास सीमित रहते हैं" |
| RFC 9207 `iss` कोड exchange से पहले जाँचा जाता है | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: गलत या अनुपस्थित iss होने पर token exchange से पहले प्रक्रिया रुक जाती है" |
| प्रदाता तक समान trace ID और सही parent links | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "समान trace ID, नई span IDs, tracestate बनाए रखा जाता है, संवेदनशील baggage हटा दिया जाता है" |
| `tracestate` बनाए रखा जाता है, संवेदनशील baggage हटाया जाता है, उपयोगकर्ता का token आगे नहीं भेजा जाता | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "समान trace ID, नई span IDs, tracestate बनाए रखा जाता है, संवेदनशील baggage हटा दिया जाता है" |
| अमान्य `traceparent` नया trace शुरू करता है | `test_malformed_traceparent_starts_new_trace_not_rejected` | "अमान्य traceparent कॉल विफल करने के बजाय नया trace शुरू करता है" |
| खोई हुई प्रतिक्रिया: नई ID, वही key, एक side effect, कोई `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "नई अनुरोध ID, वही operation key, एक बुकिंग" |
| खोई हुई प्रतिक्रिया, जब कोई पुनः प्रयास शेष न हो, तो यह त्रुटि उत्पन्न करती है `ResponseLost` | `test_fresh_key_retry_would_double_book` | "पुनः प्रयास समाप्त होने पर खोई हुई प्रतिक्रिया ResponseLost के रूप में सामने आती है" |
| नई कुंजी से दो बार बुकिंग होती है, और नए तर्कों के साथ दोबारा इस्तेमाल की गई कुंजी विफल हो जाती है | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | पोर्ट नहीं किया गया |
| दस्तावेज़ीकृत डेमो आउटपुट मेल खाता है | `test_documented_demo_output` | लागू नहीं |

## इस लैब में क्या शामिल नहीं है

- कोई वास्तविक पहचान प्रदाता, ब्राउज़र रीडायरेक्ट, PKCE, प्राधिकरण सर्वर
  डिस्कवरी, क्लाइंट पंजीकरण और रीफ़्रेश टोकन।
- OpenTelemetry SDK और एक्सपोर्टर। लैब स्पैन को मेमोरी में रिकॉर्ड करती है, ताकि परीक्षण
  उन पर दावे जाँच सकें।
- गेटवे पर प्रतिक्रिया कैशिंग। प्रत्येक परिणाम के `cacheScope` इससे पहले कि कोई
  साझा मध्यवर्ती उसे कैश करे।
- Tasks एक्सटेंशन, दर सीमित करना और प्रोडक्शन कुंजी प्रबंधन।

## स्रोत का उद्गम

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, और
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (पंजीकरण के समय अमान्य `x-mcp-header` पर अस्वीकार करता है) और
  `src/mcp/client/auth/utils.py` (`union_scopes` और
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) और
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- लैब के पैटर्न अनुसरण करते हैं `02-Security/samples/cimd-dcr-auth` इस
  रिपॉज़िटरी में, इसे बदले बिना।
- [स्ट्रीम करने योग्य HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  और [2026-07-28 का बदलाव-लेख](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), और
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

पर लौटें [उन्नत विषयों के पाठ](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
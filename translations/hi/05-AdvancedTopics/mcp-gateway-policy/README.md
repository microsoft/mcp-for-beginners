# गेटवे नीति: उस अनुरोध को अधिकृत करें जिसे गेटवे वास्तव में आगे भेजता है

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

कई MCP परिनियोजन सर्वर के सामने एक गेटवे रखते हैं। गेटवे ट्रैफ़िक को रूट करता है,
दर-सीमा लागू करता है और उसे अधिकृत करता है, अक्सर JSON को पार्स किए बिना। चूँकि
2026-07-28 से, HTTP क्लाइंट JSON-RPC विधि, टूल या संसाधन का नाम,
और चुने हुए टूल आर्ग्युमेंट को HTTP हेडर में कॉपी करते हैं, ताकि गेटवे यह काम
कम लागत में कर सकें। ये हेडर क्लाइंट के किए दावे हैं, तथ्य नहीं। इस लैब में,
आप एक ऐसा गेटवे बनाएँगे जो साबित करता है कि हेडर बॉडी से मेल खाते हैं,
टोकन को प्रमाणित करता है, और फिर टोकन तथा उस बॉडी के आधार पर अधिकृत करता है जिसे वह आगे भेजता है—कभी भी
केवल हेडर के आधार पर नहीं।

कार्यालय भवन के स्वागत-कक्ष की कल्पना करें। आपके आगंतुक स्टिकर पर लिखा है, "तीसरी मंज़िल,
सैम के साथ बैठक।" सुरक्षा गार्ड जाँचता है कि स्टिकर आगंतुक लॉग की बुकिंग से मेल खाता है या नहीं,
आपका पहचान-पत्र जाँचता है, और बुकिंग तथा पहचान-पत्र के आधार पर निर्णय लेता है।
बुकिंग से मेल न खाने वाला स्टिकर आपको वापस स्वागत-कक्ष भेज देता है,
और केवल स्टिकर से कभी कोई दरवाज़ा नहीं खुलता।

## सीखने के उद्देश्य

- जाँचें `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`और `Mcp-Param-*`
  JSON-RPC बॉडी के विरुद्ध, और मेल न खाने पर HTTP 400 के साथ अस्वीकार करें तथा `-32020`.
- किसी गैर-गोपनीय टूल आर्ग्युमेंट को एनोटेट करें `x-mcp-header`और पहचानें कि
  विनिर्देश किन एनोटेशन की अनुमति नहीं देता।
- प्रमाणीकरण को अलग रखें (हस्ताक्षर, जारीकर्ता, ऑडियंस, समाप्ति) से
  प्राधिकरण (स्कोप)और साबित करें कि प्रोजेक्ट किए गए हेडर कभी पहुँच प्रदान नहीं करते।
- एक `403 insufficient_scope` चैलेंज लौटाएँ, फिर सीमित स्टेप-अप चलाएँ जो
  स्कोप के समुच्चय का अनुरोध करे और उपयोगकर्ता के मना करने को संभाले।
- W3C `traceparent`, `tracestate`और `baggage` को MCP हॉप के पार
  डाउनस्ट्रीम प्रदाता तक पहुँचाएँ, और रास्ते में संवेदनशील अतिरिक्त डेटा हटाएँ।
- जिस लेखन की प्रतिक्रिया खो गई हो, उसे नए अनुरोध ID और उसी
  ऑपरेशन कुंजी के साथ फिर से आज़माएँ, ताकि लेखन केवल एक बार हो।

## पूर्वापेक्षाएँ

पूरा करें [OAuth-सुरक्षित MCP अभिवादन](../mcp-oauth2-demo/README.md),
[MCP टूल अनुरोधों को रूट करें](../mcp-routing/README.md)और
[स्टेटलेस अनुरोध और स्पष्ट हैंडल](../../03-GettingStarted/17-stateless-core/README.md).
यह [CIMD प्राधिकरण नमूना](../../02-Security/samples/cimd-dcr-auth/README.md)
इस पाठ में प्रयुक्त हेडर और RFC 9207 जाँचों का परिचय देता है।

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` और `@modelcontextprotocol/client` 2.4.0 | [TypeScript समाधान](solution/typescript/README.md) |

आपको क्लाउड सदस्यता, वास्तविक पहचान प्रदाता या प्रोडक्शन
क्रेडेंशियल की ज़रूरत नहीं है। सब कुछ `127.0.0.1` पर चलता है, जहाँ स्थानीय जारीकर्ता की हस्ताक्षर
कुंजी जानबूझकर सार्वजनिक है, इसलिए इसका पुनः उपयोग कभी न करें। इस पाठ के अंत में दिया Azure API Management नीति
एक वैकल्पिक, अपरीक्षित ऐच्छिक अभ्यास है।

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
| गेटवे | `gateway.py` | `src/gateway.ts` | सत्यापन, प्रमाणीकरण और प्राधिकरण करता है, एक स्पैन दर्ज करता है, और जाँचे गए सटीक बाइट आगे भेजता है। |
| MCP सर्वर | `server.py` | `src/server.ts` | उपलब्ध कराता है `get_forecast(region)` और `book_slot(operation_key, region, slot)`, स्कोप की फिर से जाँच करता है, और प्रदाता को कॉल करता है। |
| होस्ट क्लाइंट | `client.py` | `src/client.ts` | हेडर की प्रतिलिपि बनाता है, स्कोप का स्टेप-अप करता है, ट्रेस संदर्भ आगे भेजता है, और खोई प्रतिक्रियाओं को सुरक्षित ढंग से फिर से आज़माता है। |
| लैब जारीकर्ता | `tokens.py` | `src/tokens.ts` | HS256 टोकन बनाता और सत्यापित करता है, तथा नकली सहमति और कोड एक्सचेंज चलाता है। |

## लैब चलाएँ

से [`solution/python`](solution/python/README.md), पिन किया गया SDK इंस्टॉल करें और
होस्ट क्लाइंट चलाएँ। यह प्रदाता, MCP सर्वर और गेटवे को
मुफ़्त लूपबैक पोर्ट पर शुरू करता है।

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
| `tools/list` | दोनों में से किसी टूल को बाहर नहीं रखा गया है, इसलिए दोनों `x-mcp-header` एनोटेशन मान्य हैं। |
| `same_trace` | सर्वर का स्पैन होस्ट की ट्रेस ID साझा करता है। |
| `provider hop` | होस्ट ने भेजा `tenant=contoso,user.email=alice@example.com`. केवल अनुमति-सूची में शामिल `tenant` सदस्य ही प्रदाता तक पहुँचा। |
| `step-up consent` | टोकन में था `forecast:read`. `book_slot` चैलेंज ने माँगा `slots:book`, और क्लाइंट ने दोनों के समुच्चय का अनुरोध किया। |
| `book_slot` | बुकिंग कमिट होने के बाद गेटवे ने पहली प्रतिक्रिया गिरा दी। पुनः प्रयास में नया अनुरोध ID और वही ऑपरेशन कुंजी इस्तेमाल हुई, इसलिए स्टोर ने दूसरी बुकिंग करने के बजाय पहले वाली बुकिंग फिर से लौटा दी। |

TypeScript समाधान में केवल परीक्षण हैं। यहाँ से
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## रूटिंग हेडर की बॉडी से तुलना करके जाँचें

Streamable HTTP क्लाइंट हर POST पर ये हेडर भेजता है। गेटवे इन्हें
JSON पार्स किए बिना पढ़ सकता है, इसलिए उसे पहले साबित करना होगा कि वे सही हैं।

| हेडर | बॉडी स्रोत | किस पर आवश्यक |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | हर अनुरोध |
| `Mcp-Method` | `method` | हर अनुरोध |
| `Mcp-Name` | `params.name` | `tools/call` और `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

ऐसी विधि जो किसी चीज़ का नाम न बताए, जैसे `tools/list` या `server/discover`, उसका कोई
`Mcp-Name`नहीं होता, और गेटवे उसे स्वीकार करता है:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

किसी मान्य अनुरोध से शुरू करें और एक चीज़ बदलें; गेटवे उसे
आगे भेजने से पहले अस्वीकार कर देता है। ये वही नकारात्मक मामले हैं जिन्हें
[2.x सुरक्षा नमूना](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
अपने सर्वर को भेजता है:

| मान्य अनुरोध में यह बदलाव करें | परिणाम | Python परीक्षण |
| --- | --- | --- |
| हटाएँ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| भेजें `Mcp-Method: tools/list` एक `tools/call` बॉडी के साथ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| भेजें `tools/call` बिना `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| भेजें `resources/read` के साथ `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| हटाएँ `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| भेजें `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` के साथ `data.supported` | `test_older_protocol_version_rejected_400_32022` |

ऊपर दिया गया मान्य `tools/list` अनुरोध, जिसमें कोई `Mcp-Name`नहीं है,
`test_tools_list_without_mcp_name_passes`.

के लिए `resources/read`, `Mcp-Name` URI ले जाता है, उदाहरण के लिए
`Mcp-Name: forecast://regions`. ऐसा मान जिसे साधारण ASCII के रूप में नहीं भेजा जा सकता, वह
सेंटिनल का उपयोग करता है, और गेटवे तुलना करने से पहले उसे डिकोड करता है। `=?base64?...?=` गेटवे तुलना करने से पहले उसे डिकोड करता है।

गेटवे अपनी जाँचें एक निश्चित क्रम में चलाता है, और हर विफलता
कुछ भी आगे भेजे जाने से पहले अनुरोध को रोक देती है:

1. ब्राउज़र `Origin` (403)को, गैर-JSON बॉडी (415)को, या इससे बड़ी बॉडी
   64 KB (413).
2. बियरर टोकन प्रमाणित करें (401).
3. एक JSON-RPC अनुरोध पार्स करें (`-32700` या `-32600`).
4. दोहराए गए रूटिंग हेडर, अनुपस्थित `MCP-Protocol-Version`
   (`-32020`)को, या गेटवे द्वारा समर्थित न होने वाले संस्करण को अस्वीकार करें (`-32022`).
5. जाँचें `Mcp-Method` और `Mcp-Name` बॉडी के विरुद्ध (`-32020`).
6. गेटवे नीति में टूल या विधि खोजें। सूची में न होने वाली हर चीज़ को
   403 `access_denied`.
7. अस्वीकार किया जाएगा। प्रत्येक `Mcp-Param-*` हेडर की टूल आर्ग्युमेंट से तुलना करके जाँचें (`-32020`).
8. स्कोप जाँचें (403 `insufficient_scope`).
9. गेटवे स्पैन दर्ज करें और सत्यापित बाइट आगे भेजें।

बॉडी से असहमत हेडर पर HTTP 400 और JSON-RPC त्रुटि मिलती है,
उदाहरण के लिए:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## किसी गैर-गोपनीय आर्ग्युमेंट की प्रतिलिपि इसके साथ बनाएँ `Mcp-Param-Region`

सर्वर क्लाइंट से टूल आर्ग्युमेंट को एक `Mcp-Param-{Name}`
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

विनिर्देश के अनुसार एनोटेशन अमान्य है यदि उसका मान खाली हो, RFC 9110 टोकन न हो, या
केस की परवाह किए बिना कोई अन्य एनोटेशन दोहराता हो। यह
पर भी अमान्य है, `number`, `object`या `array` पैरामीटर पर, या किसी प्रॉपर्टी पर
जो यहाँ से पहुँची हो `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
या `$ref`. क्लाइंट को अमान्य एनोटेशन वाले टूल को अपनी टूल सूची से हटाना होगा।
Python SDK इससे भी आगे जाता है और टूल को पंजीकृत करने से मना कर देता है।

> [!IMPORTANT]
> प्रॉक्सी, लोड बैलेंसर और लॉग हेडर के मान देख सकते हैं। कभी भी
> पासवर्ड, API कुंजी, टोकन या व्यक्तिगत डेटा को एनोटेट न करें। विनिर्देश कहता है कि सर्वर
> **ऐसा करना चाहिए** नहीं।

गेटवे एक `Mcp-Param-*` हेडर भी आगे भेजता है जिसे वह पहचानता नहीं, जैसा
विनिर्देश अपेक्षा करता है, लेकिन वह हेडर नीति संबंधी निर्णय को कभी नहीं बदलता।

## पहले प्रमाणित करें, फिर बॉडी के आधार पर प्राधिकृत करें

गेटवे दो अलग-अलग जाँचें चलाता है, और हर विफलता के लिए
अलग से एक परीक्षण है।

**प्रमाणीकरण** इसका उत्तर देता है, "कौन कॉल कर रहा है?" गेटवे इन चीज़ों की पुष्टि करता है:
हस्ताक्षर, `iss`, `aud`, और `exp`. दूसरे जारीकर्ता का टोकन विफल हो जाता है, भले ही
उसमें हर स्कोप शामिल हो; और किसी अन्य संसाधन के लिए बनाया गया टोकन भी विफल होता है,
क्योंकि ऑडियंस इस गेटवे का URL होना चाहिए। दोनों पर 401 मिलता है। `invalid_token`.
बिना टोकन वाले अनुरोध पर बिना त्रुटि कोड के 401 मिलता है, साथ ही `scope` और
`resource_metadata` ताकि क्लाइंट को पता हो कि कहाँ से शुरू करना है:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**प्राधिकरण** इसका उत्तर देता है, "क्या यह कॉलर बॉडी में माँगा गया काम कर सकता है?" गेटवे
बॉडी से टूल का नाम पढ़ता है (हेडर के उससे मेल खाने की पुष्टि करने के बाद) और
आवश्यक स्कोप खोजता है। `slots:admin` का अर्थ है `slots:book`, क्योंकि
सर्वर को स्कोप पदानुक्रमों का ध्यान रखना होगा। अनुपस्थित स्कोप पर एक ही
चैलेंज मिलता है, जिसमें ऑपरेशन के लिए आवश्यक सभी स्कोप सूचीबद्ध होते हैं:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

प्रोजेक्ट किए गए हेडर कभी प्राधिकरण नहीं देते। ऐसा अनुरोध जिसके हेडर में
`get_forecast` का नाम हो, जबकि बॉडी कॉल करे `book_slot` हेडर जाँच में विफल हो जाता है, इससे पहले कि
कोई स्कोप तर्क चले। कॉलर की पहचान केवल टोकन के `sub`
क्लेम से आती है। गेटवे अनदेखा करता है `clientInfo` और केवल अनुमति-सूची वाले
हेडर आगे भेजता है, इसलिए ऐसा हेडर जैसे `X-User: admin` सर्वर तक कभी नहीं पहुँचता।

MCP सर्वर उसी टोकन को फिर से सत्यापित करता है और स्कोप की दोबारा जाँच करता है, इसलिए गेटवे को
बायपास करने वाला अनुरोध भी टोकन की अनुमति से अधिक नहीं कर सकता। जब
सर्वर प्रदाता को कॉल करता है, तो वह अपने क्रेडेंशियल का उपयोग करता है, उपयोगकर्ता के टोकन का नहीं।

## स्कोप अनुपस्थित होने पर स्टेप-अप करें

होस्ट को जब `403 insufficient_scope`मिलता है, तो वह:

1. पढ़ता है `scope` चैलेंज से।
2. उन स्कोप का समुच्चय माँगता है जिनका उसने पहले अनुरोध किया था और चैलेंज में दिए गए
   स्कोप का। Python में, `union_scopes()` से `mcp.client.auth.utils` यह काम होता है।
3. सहमति की प्रक्रिया चलाता है। लैब जारीकर्ता एक सहमति कॉलबैक चलाता है, जिसे परीक्षण
   स्वीकृति, अस्वीकृति या केवल कुछ स्कोप देने के लिए सेट कर सकता है।
4. प्रमाणित करता है `iss` प्राधिकरण प्रतिक्रिया में दर्ज issuer से
   कोड का उपयोग करने से पहले (RFC 9207).
5. नए token और नए request ID के साथ मूल अनुरोध को एक बार फिर भेजता है।

क्लाइंट प्रत्येक server और operation के लिए केवल एक step-up की अनुमति देता है। यदि उपयोगकर्ता
मना करता है, तो क्लाइंट `StepUpDeclined`त्रुटि देता है, अपना मौजूदा token बनाए रखता है, और
उस operation के लिए दोबारा prompt नहीं करता। पुराने token द्वारा पहले से अनुमत कॉल काम करते रहते हैं। यदि issuer केवल कुछ scopes देता है, तो retry
दोबारा विफल होता है और क्लाइंट चक्र में पड़ने के बजाय रुक जाता है।
तब

> [!NOTE]
> लैब issuer में browser redirect, PKCE, discovery या client
> registration नहीं है। यह केवल consent, union, `iss`और retry लॉजिक दिखाता है। पूर्ण authorization code flow के लिए
> का [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> या किसी वास्तविक identity provider का उपयोग करें।

## MCP hop के दौरान trace को आगे ले जाएँ

host अनुरोध के `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

में W3C trace context रखता है। हर hop उसी trace ID और नई span ID के साथ child span शुरू करता है:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway और server spans sibling हैं, क्योंकि gateway
body को बिना बदलाव आगे भेजता है, इसलिए `_meta.traceparent` अब भी host span को दर्शाता है।
gateway को server का parent बनाने के लिए उसे उस body को बदलना होगा जिसे उसने अभी
सत्यापित किया है।

provider hop पर, server मानक HTTP headers में trace भेजता है। यह
को आगे भेजता है `tracestate` केवल तब जब वह `traceparent` पार्स किया गया हो, और केवल
allowlist में शामिल baggage keys रखता है। यह semicolon से अलग की गई member properties हटा देता है
क्योंकि key allowlist उन properties की अनुमति नहीं देती। इससे
`user.email` अलग member के रूप में और `tenant`पर property के रूप में, दोनों जगह से हट जाता है। अमान्य
`traceparent` से कॉल विफल नहीं होता। server नया trace शुरू करता है और
`tracestate`को हटा देता है, जैसा W3C Trace Context में अपेक्षित है।

## दूसरे side effect के बिना खोई हुई response का retry करें

2026-07-28 को, response stream टूटने से जारी अनुरोध खो जाता है। कोई
पुनःप्रेषण नहीं होता। `Last-Event-ID` क्लाइंट को नए request ID के साथ अनुरोध फिर भेजना होगा,
इसलिए आपके application को retry सुरक्षित बनाना होगा।

परीक्षण gateway एक `book_slot` कॉल आगे भेजता है, booking को commit होने देता है, और
फिर खाली event stream लौटाता है। क्लाइंट को कोई response नहीं मिलता और वह
`ResponseLost`त्रुटि देता है। इसके बाद वह समान arguments, जिनमें वही
`operation_key`शामिल है, नए JSON-RPC ID के अंतर्गत भेजता है। booking store caller
और operation key के आधार पर कुंजीबद्ध है, इसलिए दोबारा booking करने के बजाय वह पहली booking `replayed: true`
के साथ लौटाता है। एक संबंधित परीक्षण दिखाता है कि नई key से दो बार booking होगी, और दूसरा दिखाता है कि अलग arguments के साथ key दोबारा इस्तेमाल करने पर विफलता होती है।
हर user intent के लिए पहली कोशिश से पहले operation key बनाएँ और उस intent के हर retry में उसी का पुनः उपयोग करें।

> [!TIP]
> हर user intent के लिए पहली कोशिश से पहले operation key बनाएँ
> और उस intent के हर retry में उसी का पुनः उपयोग करें।

## मानक आवश्यकताएँ और लैब अभ्यास

| नियम | स्तर | स्रोत | लैब में प्रमाण |
| --- | --- | --- | --- |
| हर अनुरोध पर `Mcp-Method` भेजें और `Mcp-Name` पर `tools/call`, `resources/read`भेजें, और `prompts/get` | REQUIRED | [मानक request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | रूटिंग परीक्षण |
| गुम या मेल न खाने वाला routing header मिलने पर 400 और `-32020` | MUST | [Server सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | रूटिंग परीक्षण |
| जो intermediary mirrored headers पर निर्भर करता है, उसे अनुपस्थित या पुराना version मिलने पर अनुरोध अस्वीकार करना चाहिए | SHOULD | [Server सत्यापन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Version परीक्षण |
| Servers parameters पर annotations जोड़ सकते हैं; clients उन्हें mirror करते हैं और अमान्य annotations वाले tools को हटा देते हैं | MAY / MUST | [tool parameters से आए custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` परीक्षण |
| संवेदनशील parameters पर annotation न जोड़ें | SHOULD NOT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` ही एकमात्र annotated मान है |
| header मानों को body के साथ सत्यापित करें; अज्ञात `Mcp-Param-*` headers को | MUST | [custom headers के लिए server का व्यवहार](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` परीक्षण |
| header को सत्यापित करें और अमान्य होने पर 403 के साथ अस्वीकार करें `Origin` MUST | सुरक्षा और endpoint | [Origin परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | token के audience को सत्यापित करें; अमान्य या समाप्त token पर 401 लौटाएँ |
| MUST | Token प्रबंधन | [प्रमाणीकरण परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | क्लाइंट का token upstream API को न दें |
| MUST NOT | सुरक्षा संबंधी विचार | [Provider credential परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 403 के साथ |
| लौटाएँ, और `insufficient_scope`, `scope`एक challenge में सभी आवश्यक scopes सूचीबद्ध करते हुए `resource_metadata`SHOULD | रनटाइम में अपर्याप्त scope त्रुटियाँ | [Scope परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope hierarchy का ध्यान रखें |
| MUST | Step-up authorization flow | [परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Scopes का union माँगें, अधिकतम कुछ ही बार retry करें, और प्रयासों का हिसाब रखें |
| SHOULD | Step-up authorization flow | [Step-up परीक्षण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | मौजूद |
| कोड का उपयोग करने से पहले सत्यापित करें `iss` MUST | Authorization response का सत्यापन | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (RFC 9207 परीक्षण) | मौजूद होने पर, |
| और `traceparent`, `tracestate`W3C प्रारूपों का पालन करें `baggage` MUST | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Trace परीक्षण) | टूटी हुई stream से अनुरोध को नए request ID के साथ फिर जारी करें |
| MUST | Changelog आइटम 9 | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (गुम हुई response के परीक्षण) | अज्ञात tools को अस्वीकार करें, आगे भेजे जाने वाले headers की allowlist बनाएँ, baggage को फ़िल्टर करें, operation key का उपयोग करें |
| अभ्यास | यह लैब | सभी परीक्षण समूह | Azure API Management से जाँचों का मिलान करें |

## वैकल्पिक (इन्हीं जाँचों को Azure API Management policy के रूप में रेखांकित करता है, और इसके लिए)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) का अनुसरण करता है
APIM सीमा कॉन्फ़िगर करें
[यह प्रमाणीकरण के लिए](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
का उपयोग करता है, body को `validate-jwt` से पार्स करता है,
`preserveContent: true`की तुलना करता है, और `Mcp-Method`, `Mcp-Name`को body के साथ मिलाता है, सत्यापित token से scopes जाँचता है, और
`Mcp-Param-Region` अनुरोध को
के साथ आगे भेजता है। `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` अपरिक्षित वैकल्पिक अभ्यास है। इसे deploy या run नहीं किया गया। इस पर निर्भर होने से पहले
> इसे किसी non-production API Management instance में जाँचें।
> Python और TypeScript परीक्षण संदर्भ व्यवहार हैं।

## SDK के वे अंतर जो आपको दिखेंगे

- **अमान्य annotations:** Python, `InvalidSignature` के साथ tool register करते समय त्रुटि देता है। TypeScript 2.4.0 चेतावनी log करता है और फिर भी उसे register कर देता है, इसलिए
  TypeScript परीक्षण gateway के अपने annotation scanner की जाँच करता है।
  रूटिंग जाँचें
- **Python का:** जाँचता है। `classify_inbound_request()` TypeScript SDK अपनी उपस्थिति और नाम की जाँचें आंतरिक रूप से करता है, इसलिए `Mcp-Name`.
  उन्हें स्वयं करता है।
  `src/gateway.ts` गुम token का challenge
- **जब:** token अनुपस्थित होता है, तब दोनों लैब gateways कोई error code नहीं भेजते, जैसा RFC 6750 के section 3.1 में सुझाया गया है। TypeScript SDK का अपना
  भी
  जोड़ता है `requireBearerAuth` Topology `invalid_token`.
- **Python gateway, server और provider को तीन:** loopback listeners के रूप में चलाता है। TypeScript loopback पर केवल gateway चलाता है और
  server तथा provider को process के भीतर call करता है।
  व्यवहार की पुष्टि करें

## Python में 44 परीक्षण हैं,

में, और TypeScript में 27 परीक्षण हैं `test_gateway.py`में। ये offline हैं और अस्थायी loopback ports का उपयोग करते हैं।
`test/gateway.test.ts`मानदंड

| Python परीक्षण | TypeScript परीक्षण | बिना |
| --- | --- | --- |
| के मान्य अनुरोध सफल होता है `Mcp-Name` "Mcp-Name के बिना tools सूची सफल होती है" | `test_tools_list_without_mcp_name_passes` | का URI/पर है |
| `Mcp-Name` पोर्ट नहीं किया गया `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | गुम या मेल न खाने वाला |
| 400 देता है और `Mcp-Method` "गुम Mcp-Method को 400 और -32020 के साथ अस्वीकार किया जाता है", "body से असहमत Mcp-Method को अस्वीकार किया जाता है" `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | गुम या मेल न खाने वाला |
| अस्वीकार किया जाता है और आगे नहीं भेजा जाता `Mcp-Name` "body से असहमत Mcp-Name को अस्वीकार किया जाता है और आगे नहीं भेजा जाता", "Mcp-Name के बिना tools call को अस्वीकार किया जाता है और आगे नहीं भेजा जाता" | `test_missing_mcp_name_on_tools_call_rejected` | Protocol version की जाँच की जाती है/"गुम protocol version पर -32020 मिलता है और पुराने version पर -32022" |
| बार-बार आए headers, | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | और GET अस्वीकार किए जाते हैं |
| "बार-बार आया routing header अस्वीकार किया जाता है" `Origin`मान्य | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | annotation को mirror करके सत्यापित किया जाता है |
| "सूचीबद्ध schema में x-mcp-header होता है और SDK client उसे mirror करता है" `Mcp-Param-Region` अमान्य annotation अस्वीकार किया जाता है | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "मान्य और अमान्य x-mcp-header annotations" |
| header | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | body से मेल न खाने या अनुपस्थित होने पर header अस्वीकार किया जाता है |
| "body से असहमत Region header अस्वीकार किया जाता है और आगे नहीं भेजा जाता", "गुम Region header अस्वीकार किया जाता है"/अज्ञात `Mcp-Param` header आगे भेजा जाता है और कोई अनुमति नहीं देता | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | पोर्ट नहीं किया गया |
| प्रमाणीकरण: गुम token, issuer, audience, expiry, signature `Mcp-Param` "गुम token पर resource metadata और बिना error code के 401 मिलता है", "हर scope होने पर भी गलत issuer के token पर 401 मिलता है", "किसी अन्य resource के token पर 401 मिलता है", "समाप्त token पर 401 मिलता है" | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | प्राधिकरण: scopes, issuer से अलग रखे गए |
| "गुम scope पर 403 मिलता है | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | अनुरोध करने के लिए scope के साथ" |
| प्रक्षेपित headers और | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | प्राधिकरण नहीं देते insufficient_scope "प्रक्षेपित headers से प्राधिकरण नहीं मिलता: headers एक अनुमत tool का नाम बताते हैं, जबकि body दूसरे का", "पहचान token से आती है, clientInfo या header से नहीं" |
| Server scopes की दोबारा जाँच करता है `clientInfo` "gateway को bypass करने पर server scopes की दोबारा जाँच करता है" | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | Step-up: challenge, consent, union, एक retry |
| "challenge, consent, scopes का union और एक retry" | `test_server_rechecks_scope_when_gateway_bypassed` | Step-up से इनकार करने पर मौजूदा पहुँच बनी रहती है और चक्र नहीं चलता |
| "इनकार करने पर मौजूदा पहुँच बनी रहती है और चक्र नहीं चलता" | `test_step_up_challenge_consent_union_and_single_retry` | Step-up retries की सीमा निर्धारित है |
| "issuer द्वारा केवल कुछ scopes देने पर retries की सीमा निर्धारित रहती है" | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | RFC 9207 |
| code exchange से पहले जाँचा जाता है | `test_step_up_bounded_when_issuer_grants_subset` | "RFC 9207: गलत या गुम iss के कारण token exchange से पहले प्रक्रिया रुक जाती है" |
| वही trace ID और provider तक सही parent links `iss` "वही trace ID, नई span IDs, tracestate बरकरार, संवेदनशील baggage हटा दिया गया" | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | बरकरार, संवेदनशील baggage हटा दिया गया, user token आगे नहीं भेजा गया |
| "वही trace ID, नई span IDs, tracestate बरकरार, संवेदनशील baggage हटा दिया गया" | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | अमान्य |
| `tracestate` नया trace शुरू करता है | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "अमान्य traceparent कॉल को विफल करने के बजाय नया trace शुरू करता है" |
| खोई हुई response: नई ID, वही key, एक side effect, कोई `traceparent` "नई request ID, वही operation key, एक booking" | `test_malformed_traceparent_starts_new_trace_not_rejected` | अपर्याप्त scope |
| के बिना `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "नया request ID, वही operation key, एक booking" |
| कोई रीट्राई शेष न होने पर खोई हुई प्रतिक्रिया उत्पन्न करती है `ResponseLost` | `test_fresh_key_retry_would_double_book` | "रीट्राई समाप्त होने पर खोई हुई प्रतिक्रिया ResponseLost के रूप में सामने आती है" |
| नई कुंजी से दो बार बुकिंग होती है, और दोबारा इस्तेमाल की गई कुंजी के साथ नए तर्क देने पर विफलता होती है | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | पोर्ट नहीं किया गया |
| दस्तावेज़ में दिखाया गया डेमो आउटपुट मेल खाता है | `test_documented_demo_output` | लागू नहीं |

## इस लैब में क्या शामिल नहीं है

- कोई वास्तविक पहचान प्रदाता, ब्राउज़र रीडायरेक्ट, PKCE, प्राधिकरण सर्वर
  डिस्कवरी, क्लाइंट पंजीकरण और रिफ़्रेश टोकन।
- OpenTelemetry SDK और एक्सपोर्टर। लैब स्पैन को मेमोरी में रिकॉर्ड करती है ताकि परीक्षण
  उनकी जाँच कर सकें।
- गेटवे पर प्रतिक्रिया कैशिंग। प्रत्येक परिणाम के `cacheScope` से पहले किसी
  साझा मध्यस्थ द्वारा उसे कैश किया जाए।
- Tasks एक्सटेंशन, दर सीमित करना और प्रोडक्शन में कुंजी प्रबंधन।

## स्रोत का उद्गम

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, और
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (अमान्य `x-mcp-header` पंजीकरण के समय) और
  `src/mcp/client/auth/utils.py` (`union_scopes` और
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) और
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- लैब के पैटर्न इसके अनुरूप हैं `02-Security/samples/cimd-dcr-auth` इस
  रिपॉज़िटरी में, इसे बदले बिना।
- [स्ट्रीम करने योग्य HTTP ट्रांसपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [प्राधिकरण](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  और [2026-07-28 का बदलाव लॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), और
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

पर लौटें [उन्नत विषयों के पाठ](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
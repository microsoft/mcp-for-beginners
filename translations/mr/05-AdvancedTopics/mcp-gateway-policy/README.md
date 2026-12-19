# गेटवे धोरण: गेटवे प्रत्यक्षात पुढे पाठवतो त्या विनंतीला अधिकृत करा

> हा धडा यासाठी आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

अनेक MCP उपयोजनांमध्ये सर्व्हरच्या समोर गेटवे असतो. गेटवे वाहतूक मार्गित करतो,
दरमर्यादा लागू करतो आणि अधिकृत करतो; अनेकदा JSON पार्स न करताच. पासून
2026-07-28 पासून, HTTP क्लायंट JSON-RPC पद्धत, टूल किंवा रिसोर्सचे नाव,
आणि निवडक टूल आर्ग्युमेंट्स HTTP हेडरमध्ये कॉपी करतात, जेणेकरून गेटवे हे
कमी खर्चात करू शकतील. हे हेडर क्लायंटने केलेले दावे आहेत, तथ्ये नाहीत. या प्रयोगात,
तुम्ही असा गेटवे तयार करता जो हेडरचा बॉडीशी मेळ असल्याचे सिद्ध करतो, टोकनचे
प्रमाणीकरण करतो आणि मग टोकन व तो पुढे पाठवत असलेल्या बॉडीच्या आधारे अधिकृत करतो—
कधीही केवळ हेडरच्या आधारे नाही.

कार्यालयीन इमारतीच्या स्वागतकक्षाची कल्पना करा. तुमच्या अभ्यागताच्या स्टिकरवर लिहिले आहे: "मजला 3,
सॅमसोबत बैठक." सुरक्षा रक्षक स्टिकरचा अभ्यागत नोंदवहीतील बुकिंगशी मेळ तपासतो,
तुमचे ओळखपत्र तपासतो आणि बुकिंग व ओळखपत्राच्या आधारे निर्णय घेतो.
बुकिंगशी न जुळणारा स्टिकर तुम्हाला पुन्हा स्वागतकक्षात पाठवतो,
आणि केवळ स्टिकरच्या आधारे कधीही दार उघडत नाही.

## अध्ययनाची उद्दिष्टे

- तपासा `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`आणि `Mcp-Param-*`
  JSON-RPC बॉडीशी पडताळा आणि विसंगती असल्यास HTTP 400 सह नकार द्या आणि `-32020`.
- गुपित नसलेल्या टूल आर्ग्युमेंटवर भाष्य जोडा `x-mcp-header`आणि याची जाणीव ठेवा की
  स्पेसिफिकेशन ज्या भाष्यांना मनाई करते.
- प्रमाणीकरण (स्वाक्षरी, जारीकर्ता, प्रेक्षक, कालबाह्यता) यापासून वेगळे ठेवा
  अधिकृतीकरण (स्कोप)आणि प्रक्षेपित हेडर कधीही प्रवेश देत नाहीत हे सिद्ध करा.
- परत करा `403 insufficient_scope` चॅलेंज, मग मर्यादित स्टेप-अप चालवा जे
  स्कोपचा एकत्रित संच मागते आणि नकार देणाऱ्या वापरकर्त्याला हाताळते.
- W3C `traceparent`, `tracestate`वाहून न्या आणि `baggage` MCP हॉपमधून
  डाउनस्ट्रीम प्रदात्याकडे, आणि जाताना संवेदनशील अतिरिक्त माहिती काढून टाका.
- ज्याचा प्रतिसाद हरवला अशा लेखनाची, नवीन विनंती ID आणि तीच
  ऑपरेशन की वापरून पुनर्प्रयत्न करा, जेणेकरून लेखन एकदाच होईल.

## पूर्वतयारी

पूर्ण करा [OAuth-संरक्षित MCP अभिवादन](../mcp-oauth2-demo/README.md),
[MCP टूल विनंत्या मार्गित करा](../mcp-routing/README.md)आणि
[स्टेटलेस विनंत्या आणि स्पष्ट हँडल्स](../../03-GettingStarted/17-stateless-core/README.md).
ही [CIMD अधिकृतीकरण नमुना](../../02-Security/samples/cimd-dcr-auth/README.md)
या प्रयोगात वापरल्या जाणाऱ्या हेडर आणि RFC 9207 तपासण्यांची ओळख करून देतो.

| भाषा | रनटाइम | निश्चित केलेले SDK | सूचना |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python उपाय](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` आणि `@modelcontextprotocol/client` 2.4.0 | [TypeScript उपाय](solution/typescript/README.md) |

तुम्हाला क्लाउड सबस्क्रिप्शन, खरा ओळख प्रदाता किंवा उत्पादनासाठीची
प्रमाणपत्रे आवश्यक नाहीत. सर्व काही `127.0.0.1` स्थानिक जारीकर्त्यासह चालते, ज्याची स्वाक्षरी
की हेतुपुरस्सर सार्वजनिक आहे, म्हणून ती कधीही पुन्हा वापरू नका. या धड्याच्या शेवटी दिलेले Azure API Management धोरण
ऐच्छिक, न तपासलेला पर्यायी भाग आहे.

## विनंतीचा प्रवाह कसा चालतो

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

प्रत्येक उपायाचे तेच चार भाग आहेत:

| भाग | Python | TypeScript | ते काय करते |
| --- | --- | --- | --- |
| गेटवे | `gateway.py` | `src/gateway.ts` | पडताळणी, प्रमाणीकरण व अधिकृतीकरण करतो, ट्रेस नोंदवतो आणि तपासलेले अचूक बाइट्स पुढे पाठवतो. |
| MCP सर्व्हर | `server.py` | `src/server.ts` | उपलब्ध करतो `get_forecast(region)` आणि `book_slot(operation_key, region, slot)`, स्कोप पुन्हा तपासतो आणि प्रदात्याला कॉल करतो. |
| होस्ट क्लायंट | `client.py` | `src/client.ts` | हेडरची प्रत तयार करतो, स्कोपसाठी स्टेप-अप करतो, ट्रेस संदर्भ पुढे पाठवतो आणि हरवलेल्या प्रतिसादांचा सुरक्षितपणे पुनर्प्रयत्न करतो. |
| प्रयोगातील जारीकर्ता | `tokens.py` | `src/tokens.ts` | HS256 टोकन जारी करतो आणि पडताळतो, तसेच बनावट संमती व कोडची देवाणघेवाण चालवतो. |

## प्रयोग चालवा

येथून [`solution/python`](solution/python/README.md), निश्चित केलेले SDK इन्स्टॉल करा आणि
होस्ट क्लायंट चालवा. तो प्रदाता, MCP सर्व्हर आणि गेटवे सुरू करतो
मोफत लूपबॅक पोर्टवर.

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

| आउटपुट | ते काय दाखवते |
| --- | --- |
| `tools/list` | दोन्हीपैकी कोणतेही टूल वगळलेले नाही, त्यामुळे दोन्ही `x-mcp-header` भाष्ये वैध आहेत. |
| `same_trace` | सर्व्हरचा स्पॅन होस्टचा ट्रेस ID सामायिक करतो. |
| `provider hop` | होस्टने पाठवले `tenant=contoso,user.email=alice@example.com`. केवळ अनुमत यादीतील `tenant` सदस्यच प्रदात्यापर्यंत पोहोचला. |
| `step-up consent` | टोकनमध्ये `forecast:read`होते. `book_slot` चॅलेंजने `slots:book`मागितले आणि क्लायंटने दोन्हींचा एकत्रित संच मागितला. |
| `book_slot` | बुकिंग निश्चित झाल्यानंतर गेटवेने पहिला प्रतिसाद टाकून दिला. पुनर्प्रयत्नात नवीन विनंती ID आणि तीच ऑपरेशन की वापरली, त्यामुळे स्टोअरने दुसरी बुकिंग न करता आधीचीच परत दिली. |

TypeScript उपायात फक्त चाचण्या आहेत. येथून
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## रूटिंग हेडरची बॉडीशी पडताळणी करा

Streamable HTTP क्लायंट प्रत्येक POST वर ही हेडर पाठवतो. गेटवे ती
JSON पार्स न करता वाचू शकतो, म्हणून आधी ती खरी असल्याचे सिद्ध करणे आवश्यक आहे.

| हेडर | बॉडीतील स्रोत | कशासाठी आवश्यक |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | प्रत्येक विनंती |
| `Mcp-Method` | `method` | प्रत्येक विनंती |
| `Mcp-Name` | `params.name` | `tools/call` आणि `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

काहीही न दर्शवणारी पद्धत, जसे `tools/list` किंवा `server/discover`, तिच्याकडे
`Mcp-Name`नसते आणि गेटवे ती स्वीकारतो:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

वैध विनंतीपासून सुरुवात करा आणि एक गोष्ट बदला; गेटवे ती
काहीही पुढे पाठवण्यापूर्वी नाकारतो. हीच नकारात्मक प्रकरणे
[2.x सुरक्षा नमुना](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
त्याच्या सर्व्हरकडे पाठवतो:

| वैध विनंतीत केलेला बदल | परिणाम | Python चाचणी |
| --- | --- | --- |
| काढून टाका `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| पाठवा `Mcp-Method: tools/list` सह `tools/call` बॉडी | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| पाठवा `tools/call` विना `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| पाठवा `resources/read` सह `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| काढून टाका `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| पाठवा `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` सह `data.supported` | `test_older_protocol_version_rejected_400_32022` |

वरील वैध `tools/list` विनंती, ज्यामध्ये `Mcp-Name`नाही, ती
`test_tools_list_without_mcp_name_passes`.

साठी `resources/read`, `Mcp-Name` URI वाहून नेतो, उदाहरणार्थ
`Mcp-Name: forecast://regions`. साध्या ASCII मजकूररूपात पाठवता न येणारे मूल्य वापरते
हे `=?base64?...?=` सेंटिनल, आणि तुलना करण्यापूर्वी गेटवे त्याचे डीकोडिंग करतो.

गेटवे आपल्या तपासण्या एका निश्चित क्रमाने करतो आणि प्रत्येक अपयशामुळे
काहीही पुढे पाठवण्यापूर्वी विनंती थांबते:

1. ब्राउझर `Origin` (403)नाकारतो, JSON नसलेली बॉडी (415)किंवा यापेक्षा मोठी बॉडी
   64 KB (413).
2. बेअरर टोकनचे प्रमाणीकरण करा (401).
3. एक JSON-RPC विनंती पार्स करा (`-32700` किंवा `-32600`).
4. पुनरावृत्त रूटिंग हेडर, नसलेले `MCP-Protocol-Version`
   (`-32020`)किंवा गेटवेला समर्थन नसलेली आवृत्ती नाकारा (`-32022`).
5. पडताळा `Mcp-Method` आणि `Mcp-Name` बॉडीशी (`-32020`).
6. गेटवे धोरणात टूल किंवा पद्धत शोधा. यादीत नसलेली कोणतीही गोष्ट नाकारली जाते
   403 `access_denied`.
7. प्रत्येक `Mcp-Param-*` हेडरची टूल आर्ग्युमेंटशी पडताळणी करा (`-32020`).
8. स्कोप तपासा (403 `insufficient_scope`).
9. गेटवे स्पॅन नोंदवा आणि पडताळलेले बाइट्स पुढे पाठवा.

बॉडीशी विसंगत असलेल्या हेडरमुळे HTTP 400 आणि JSON-RPC त्रुटी मिळते,
उदाहरणार्थ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## गुपित नसलेले आर्ग्युमेंट यासह प्रतिबिंबित करा `Mcp-Param-Region`

सर्व्हर क्लायंटना टूल आर्ग्युमेंटची प्रत एका `Mcp-Param-{Name}`
हेडरमध्ये ठेवण्यास सांगू शकतो. अंदाजातील प्रदेश गुपित नसल्यामुळे Python सर्व्हर त्यावर भाष्य जोडतो:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` आणि मग हा प्रॉपर्टी स्कीमा परत करतो; क्लायंट प्रत्येक कॉलसोबत
`Mcp-Param-Region: north` पाठवतो:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

जेव्हा भाष्याचे मूल्य रिकामे असते, RFC 9110 टोकन नसते किंवा केसचा विचार न करता दुसऱ्या भाष्याची पुनरावृत्ती करते, तेव्हा स्पेसिफिकेशननुसार भाष्य अवैध ठरते. ते
अशा बाबतीतही अवैध ठरते. हे
यावरही अवैध आहे `number`, `object`किंवा `array` पॅरामीटरवर, किंवा एखाद्या प्रॉपर्टीवर
जिच्यापर्यंत पोहोचले जाते `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
किंवा `$ref`मधून. अवैध भाष्य असलेले टूल क्लायंटनी त्यांच्या
टूल यादीतून काढून टाकले पाहिजे. Python SDK यापुढे जाऊन असे टूल नोंदवण्यास नकार देते.

> [!IMPORTANT]
> प्रॉक्सी, लोड बॅलन्सर आणि लॉग हेडरमधील मूल्ये पाहू शकतात. कधीही
> पासवर्ड, API की, टोकन किंवा वैयक्तिक माहितीवर भाष्य जोडू नका. स्पेसिफिकेशननुसार सर्व्हरनी
> **असे करू नये** ही शिफारस आहे.

गेटवे अपरिचित असलेले `Mcp-Param-*` हेडरही पुढे पाठवतो, जसे
स्पेसिफिकेशननुसार आवश्यक आहे; पण ते हेडर धोरणात्मक निर्णय कधीही बदलत नाही.

## प्रमाणीकरण करा, मग बॉडीच्या आधारे अधिकृत करा

गेटवे दोन स्वतंत्र तपासण्या करतो आणि प्रत्येक अपयशासाठी स्वतंत्र
चाचणी आहे.

**प्रमाणीकरण** "कोण कॉल करत आहे?" याचे उत्तर देते. गेटवे
स्वाक्षरी, `iss`, `aud`आणि `exp`यांची पडताळणी करतो. दुसऱ्या जारीकर्त्याकडून आलेले टोकन अपयशी ठरते, जरी
त्यात प्रत्येक स्कोप असला तरी; तसेच दुसऱ्या रिसोर्ससाठी जारी केलेले टोकन अपयशी ठरते,
कारण प्रेक्षक हा या गेटवेचा URL असला पाहिजे. दोन्ही प्रकरणांत 401 मिळते `invalid_token`.
टोकन नसलेल्या विनंतीला कोणताही त्रुटी कोड न देता 401 मिळते, तसेच `scope` आणि
`resource_metadata` मिळतात, जेणेकरून क्लायंटला सुरुवात कुठून करायची ते कळेल:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**अधिकृतीकरण** "हा कॉलर बॉडीने मागितलेली कृती करू शकतो का?" याचे उत्तर देते. गेटवे
बॉडीमधून टूलचे नाव वाचतो (हेडर त्याच्याशी जुळतात याची खात्री केल्यानंतर) आणि
आवश्यक स्कोप शोधतो. `slots:admin` याचा अर्थ `slots:book`, कारण
सर्व्हरनी स्कोपची उतरंड विचारात घेणे आवश्यक आहे. स्कोप नसल्यास एकच
चॅलेंज मिळते, ज्यात कृतीसाठी आवश्यक असलेले सर्व स्कोप दिलेले असतात:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

प्रक्षेपित हेडर कधीही अधिकृतीकरण करत नाहीत. ज्या विनंतीच्या हेडरमध्ये
`get_forecast` नाव दिलेले असते, पण बॉडीमध्ये कॉल केलेले असते `book_slot` ती हेडर तपासणीच्या टप्प्यावरच अपयशी ठरते,
स्कोपविषयक कोणतीही तर्कप्रक्रिया सुरू होण्यापूर्वी. कॉलरची ओळख केवळ टोकनमधील `sub`
क्लेमवरून ठरते. गेटवे `clientInfo` कडे दुर्लक्ष करतो आणि फक्त अनुमत यादीतील
हेडर पुढे पाठवतो; त्यामुळे `X-User: admin` यांसारखे हेडर सर्व्हरपर्यंत कधीच पोहोचत नाहीत.

MCP सर्व्हर त्याच टोकनचे पुन्हा प्रमाणीकरण करतो आणि स्कोप पुन्हा तपासतो, त्यामुळे गेटवेला वगळणारी विनंतीही
तिच्या टोकनने परवानगी दिलेल्यापेक्षा अधिक करू शकत नाही. सर्व्हर
प्रदात्याला कॉल करतो तेव्हा तो स्वतःचे क्रेडेन्शियल वापरतो, वापरकर्त्याचे टोकन कधीही नाही.

## स्कोप नसल्यास स्टेप-अप करा

होस्टला `403 insufficient_scope`मिळाल्यावर तो:

1. वाचतो `scope` चॅलेंजमधून.
2. याआधी मागितलेल्या स्कोप आणि चॅलेंजमधील स्कोप यांचा एकत्रित संच मागतो.
   Python मध्ये, `union_scopes()` यातून `mcp.client.auth.utils` हे होते.
3. संमती प्रक्रिया चालवतो. प्रयोगातील जारीकर्ता संमती कॉलबॅकला कॉल करतो; चाचणी त्याला
   मान्यता, नकार किंवा काही स्कोप देण्यासाठी सेट करू शकते.
4. प्रमाणित करते `iss` नोंदवलेल्या issuer च्या विरुद्ध authorization response मधील
   code redeem करण्यापूर्वी (RFC 9207).
5. नवीन token आणि नवीन request ID वापरून मूळ request एकदा पुन्हा पाठवते.

क्लायंट प्रत्येक server आणि operation साठी एकदा step-up करण्याची परवानगी देतो. वापरकर्ता
नकार देत असल्यास, क्लायंट `StepUpDeclined`देतो, विद्यमान token कायम ठेवतो आणि
त्या operation साठी पुन्हा prompt करत नाही. जुन्या token ने आधीच
परवानगी दिलेल्या calls कार्यरत राहतात. Issuer ने काही मोजकेच scopes दिल्यास, retry
पुन्हा अयशस्वी होते आणि क्लायंट चक्रात अडकण्याऐवजी थांबतो.

> [!NOTE]
> लॅब issuer मध्ये browser redirect, PKCE, discovery किंवा client
> registration नाही. तो फक्त consent, union, `iss`आणि retry logic दाखवतो. पूर्ण authorization code flow साठी
> पूर्ण [CIMD authorization sample](../../02-Security/samples/cimd-dcr-auth/README.md)
> किंवा प्रत्यक्ष identity provider वापरा.

## MCP hop मधून trace पुढे न्या

host request च्या `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

मध्ये W3C trace context ठेवतो. प्रत्येक hop समान trace ID आणि नवीन span ID सह child span सुरू करतो:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

gateway आणि server spans हे sibling आहेत, कारण gateway
body बदल न करता पुढे पाठवतो; त्यामुळे `_meta.traceparent` अजूनही host span दर्शवतो. server चा parent gateway व्हावा यासाठी, त्याला नुकताच
तपासलेला body पुन्हा लिहावा लागेल.
तपासलेला.

provider hop वर, server मानक HTTP headers मध्ये trace पाठवतो. तो
पुढे पाठवतो `tracestate` फक्त तेव्हाच जेव्हा `traceparent` parse केलेले असते आणि तो फक्त
अनुमतीसूचीत असलेल्या baggage keys ठेवतो. तो semicolon ने विभक्त केलेली member properties काढून टाकतो,
कारण key allowlist त्या properties ला अधिकृत करत नाही. यामुळे
`user.email` स्वतंत्र member म्हणून आणि `tenant`वरील property म्हणूनही काढले जाते. अवैध स्वरूपाचे
`traceparent` call अयशस्वी करत नाही. server नवीन trace सुरू करतो आणि
`tracestate`काढून टाकतो, जसे W3C Trace Context मध्ये आवश्यक आहे.

## हरवलेल्या response साठी दुसरा side effect न करता retry करा

2026-07-28 रोजी, बिघडलेल्या response stream मुळे चालू request हरवतो. तेथे
नाही `Last-Event-ID` पुन्हा पाठवणे. क्लायंटने नवीन
request ID वापरून request पुन्हा पाठवला पाहिजे; त्यामुळे तुमच्या application ने retry सुरक्षित ठेवला पाहिजे.

चाचणी gateway एक `book_slot` call पुढे पाठवतो, booking commit होऊ देतो आणि
त्यानंतर रिकामा event stream परत करतो. क्लायंटला response मिळत नाही आणि तो
`ResponseLost`देतो. मग तोच arguments, त्याच
`operation_key`सह, नवीन JSON-RPC ID अंतर्गत पुन्हा पाठवतो. Booking store caller
आणि operation key नुसार नोंद ठेवतो; त्यामुळे पुन्हा booking करण्याऐवजी तो पहिली booking `replayed: true`
सह परत करतो. जुळणारी चाचणी दाखवते की नवीन key वापरल्यास दोनदा booking होईल,
आणि दुसरी चाचणी दाखवते की वेगवेगळे arguments असताना तीच key पुन्हा वापरल्यास अपयश येते.

> [!TIP]
> प्रत्येक वापरकर्ता हेतूसाठी, पहिल्या
> प्रयत्नापूर्वी operation key एकदाच तयार करा आणि त्या हेतूच्या प्रत्येक retry मध्ये तोच वापरा.

## मानक आवश्यकतां आणि लॅबमधील पद्धती

| नियम | स्तर | स्रोत | लॅबमधील पुरावा |
| --- | --- | --- | --- |
| प्रत्येक request वर `Mcp-Method` पाठवा आणि `Mcp-Name` वर `tools/call`, `resources/read`पाठवा, तसेच `prompts/get` | REQUIRED | [मानक request headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Routing चाचण्या |
| गहाळ किंवा न जुळणारा routing header असल्यास 400 ने नकार द्या आणि `-32020` | MUST | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Routing चाचण्या |
| प्रतिबिंबित headers वर अवलंबून असलेल्या intermediary ने अनुपस्थित किंवा जुनी आवृत्ती नाकारावी | SHOULD | [Server validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | आवृत्ती चाचण्या |
| Servers parameters वर annotations देऊ शकतात; clients त्यांची प्रत ठेवतात आणि अवैध annotations असलेली tools वगळतात | MAY / MUST | [Tool parameters मधील custom headers](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` चाचण्या |
| संवेदनशील parameters वर annotation देऊ नका | SHOULD NOT | [Tools: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` हे एकमेव annotated मूल्य आहे |
| Header मूल्यांची body शी पडताळणी करा; अपरिचित `Mcp-Param-*` headers | MUST | [Custom headers साठी server चे वर्तन](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` चाचण्या |
| header ची पडताळणी करा आणि अवैध असल्यास 403 ने नकार द्या `Origin` MUST | सुरक्षा आणि endpoint | [Origin चाचणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Token audience ची पडताळणी करा; token अवैध किंवा कालबाह्य असल्यास 401 परत करा |
| MUST | Token हाताळणी | [Authentication चाचण्या](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | क्लायंटचा token upstream API कडे पाठवू नका |
| MUST NOT | सुरक्षाविषयक बाबी | [Provider credential चाचणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | 403 परत करा आणि |
| सह, तसेच `insufficient_scope`, `scope`सह, एका challenge मध्ये आवश्यक असलेले सर्व scopes सूचीबद्ध करा `resource_metadata`SHOULD | Runtime मधील अपुऱ्या scope च्या त्रुटी | [Scope चाचण्या](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Scope hierarchy विचारात घ्या |
| MUST | Step-up authorization flow | [चाचणी](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` Scopes ची union मागवा, जास्तीत जास्त काही वेळाच retry करा आणि प्रयत्नांचा मागोवा ठेवा |
| SHOULD | Step-up authorization flow | [Step-up चाचण्या](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | उपस्थित असल्यास |
| code redeem करण्यापूर्वी त्याची पडताळणी करा `iss` MUST | Authorization response validation | [SEP-2468](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (RFC 9207 चाचण्या) | उपस्थित असल्यास, |
| आणि `traceparent`, `tracestate`W3C formats चे पालन करा `baggage` MUST | SEP-414 | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (Trace चाचण्या) | बिघडलेल्या stream मधून नवीन request ID वापरून request पुन्हा पाठवा |
| MUST | Changelog नोंद 9 | [SEP-2575](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (हरवलेल्या response च्या चाचण्या) | अपरिचित tools नाकारा, पुढे पाठवायचे headers allowlist करा, baggage फिल्टर करा आणि operation key वापरा |
| पद्धत | ही लॅब | सर्व चाचणी गट | Azure API Management साठी तपासण्या नकाशित करा |

## पर्यायी (Azure API Management policy मध्ये त्याच तपासण्यांची रूपरेषा देते; यामध्ये)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) Management policy, यानुसार
APIM boundary कॉन्फिगर करा
[यात वापरले आहे](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
authentication साठी, body चे parsing `validate-jwt` ने करते, तुलना
`preserveContent: true`करते आणि `Mcp-Method`, `Mcp-Name`body शी करते; प्रमाणित token मधील scopes तपासते आणि
`Mcp-Param-Region` वापरून request पुढे पाठवते.
ही न तपासलेली ऐच्छिक बाब आहे. ती deploy किंवा चालवलेली नाही. त्यावर अवलंबून राहण्यापूर्वी `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` non-production API Management instance मध्ये तिची चाचणी करा. Python आणि TypeScript चाचण्या संदर्भ वर्तन दर्शवतात.
> तुम्ही त्यावर अवलंबून राहण्यापूर्वी तिची चाचणी करा. Python आणि TypeScript चाचण्या संदर्भ वर्तन दर्शवतात.
> तुम्हाला जाणवतील असे SDK मधील फरक

## अवैध annotations

- **नोंदणी करताना Python:** त्रुटी दाखवते `InvalidSignature` तुम्ही
  tool नोंदवता. TypeScript 2.4.0 चेतावणी नोंदवते आणि तरीही त्याची नोंदणी करते; म्हणून
  TypeScript चाचणी gateway च्या स्वतःच्या annotation scanner ची तपासणी करते.
- **Routing तपासण्या:** Python चे `classify_inbound_request()` तपासते `Mcp-Name`.
  TypeScript SDK त्याच्या presence आणि name तपासण्या अंतर्गत ठेवते; म्हणून
  `src/gateway.ts` त्या स्वतः करतो.
- **Token नसल्याचा challenge:** token नसताना दोन्ही लॅब gateways त्रुटी कोड पाठवत नाहीत, जशी RFC 6750 section 3.1 मध्ये शिफारस आहे. TypeScript SDK चे
  स्वतःचे
  जोडते `requireBearerAuth` Topology `invalid_token`.
- **Python gateway, server आणि provider हे तीन:** loopback listeners म्हणून चालवते. TypeScript फक्त gateway loopback वर चालवते आणि
  server व provider ला process मध्येच call करते.
  वर्तन पडताळा

## Python मध्ये

मध्ये 44 चाचण्या आहेत आणि TypeScript मध्ये `test_gateway.py`मध्ये 27 चाचण्या आहेत. त्या offline चालतात आणि तात्पुरते loopback ports वापरतात.
`test/gateway.test.ts`निकष

| Python चाचणी | TypeScript चाचणी | वैध request मध्ये |
| --- | --- | --- |
| नसतानाही `Mcp-Name` यशस्वी होते | `test_tools_list_without_mcp_name_passes` | "tools/यादी Mcp-Name शिवाय यशस्वी होते" |
| `Mcp-Name` हा URI आहे `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | पोर्ट केलेले नाही |
| गहाळ किंवा न जुळणारा `Mcp-Method` 400 मिळवतो आणि `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "गहाळ Mcp-Method असल्यास 400 आणि -32020 ने नकार दिला जातो", "body शी न जुळणारा Mcp-Method नाकारला जातो" |
| गहाळ किंवा न जुळणारा `Mcp-Name` नाकारला जातो आणि पुढे पाठवला जात नाही | `test_missing_mcp_name_on_tools_call_rejected` | "body शी न जुळणारा Mcp-Name नाकारला जातो आणि पुढे पाठवला जात नाही", "Mcp-Name शिवाय tools/call नाकारला जातो आणि पुढे पाठवला जात नाही" |
| Protocol version तपासली जाते | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "protocol version नसल्यास -32020 आणि जुनी आवृत्ती असल्यास -32022 मिळते" |
| पुनरावृत्त headers, `Origin`आणि GET नाकारले जातात | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "पुनरावृत्त routing header नाकारला जातो" |
| वैध `Mcp-Param-Region` annotation ची प्रत ठेवली जाते आणि पडताळणी होते | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "सूचीबद्ध schema मध्ये x-mcp-header असतो आणि SDK client त्याची प्रत ठेवतो" |
| अवैध annotation नाकारले जाते | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "वैध आणि अवैध x-mcp-header annotations" |
| Header/body मधील विसंगती किंवा गहाळ `Mcp-Param` header नाकारला जातो | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "body शी न जुळणारा Region header नाकारला जातो आणि पुढे पाठवला जात नाही", "गहाळ Region header नाकारला जातो" |
| अपरिचित `Mcp-Param` header पुढे पाठवला जातो आणि कोणतीही परवानगी देत नाही | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | पोर्ट केलेले नाही |
| Authentication: token, issuer, audience, expiry किंवा signature गहाळ | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "token नसल्यास resource metadata आणि error code शिवाय 401 मिळते", "सर्व scopes असतानाही चुकीच्या issuer कडील token असल्यास 401 मिळते", "दुसऱ्या resource साठीचा token असल्यास 401 मिळते", "कालबाह्य token असल्यास 401 मिळते" |
| Authorization: scopes, issuer पासून वेगळे ठेवलेले | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "scope नसल्यास 403 मिळते insufficient_scope आणि मागवण्यासाठीचा scope दिला जातो" |
| प्रक्षेपित headers आणि `clientInfo` अधिकृतता देत नाहीत | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "प्रक्षेपित headers अधिकृतता देत नाहीत: headers एका अनुमत tool चे नाव देतात, तर body दुसऱ्याचे", "ओळख token मधून मिळते, clientInfo किंवा header मधून नाही" |
| Server पुन्हा scopes तपासतो | `test_server_rechecks_scope_when_gateway_bypassed` | "gateway bypass केल्यावर server पुन्हा scopes तपासतो" |
| Step-up: challenge, consent, union, एक retry | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, consent, scopes ची union आणि एक retry" |
| Step-up नाकारल्यास विद्यमान प्रवेश कायम राहतो आणि चक्र होत नाही | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "नकार दिल्यास विद्यमान प्रवेश कायम राहतो आणि चक्र होत नाही" |
| Step-up retries मर्यादित असतात | `test_step_up_bounded_when_issuer_grants_subset` | "issuer ने काही मोजकेच scopes दिल्यास retries मर्यादित असतात" |
| RFC 9207 `iss` code exchange करण्यापूर्वी तपासले जाते | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: चुकीचा किंवा गहाळ iss असल्यास token exchange पूर्वीच प्रक्रिया थांबते" |
| Provider पर्यंत समान trace ID आणि योग्य parent links | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "समान trace ID, नवीन span IDs, tracestate कायम, संवेदनशील baggage काढले" |
| `tracestate` कायम, संवेदनशील baggage काढले, user token पुढे पाठवला नाही | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "समान trace ID, नवीन span IDs, tracestate कायम, संवेदनशील baggage काढले" |
| अवैध स्वरूपाचा `traceparent` नवीन trace सुरू करतो | `test_malformed_traceparent_starts_new_trace_not_rejected` | "अवैध स्वरूपाचा traceparent call अयशस्वी करण्याऐवजी नवीन trace सुरू करतो" |
| हरवलेला response: नवीन ID, तीच key, एक side effect, नाही `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "नवीन request ID, तीच operation key, एक booking" |
| पुन्हा प्रयत्न शिल्लक नसताना प्रतिसाद हरवल्यास निर्माण होते `ResponseLost` | `test_fresh_key_retry_would_double_book` | "पुन्हा प्रयत्न संपल्यावर प्रतिसाद हरवल्यास ResponseLost दिसते" |
| नवीन कीमुळे दोनदा बुकिंग होते, आणि पुन्हा वापरलेल्या कीसोबत नवीन आर्ग्युमेंट्स दिल्यास त्रुटी येते | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | अंमलात आणलेले नाही |
| दस्तऐवजीकरणातील डेमो आउटपुट जुळते | `test_documented_demo_output` | लागू नाही |

## या प्रयोगशाळेत काय समाविष्ट नाही

- प्रत्यक्ष ओळख प्रदाता, ब्राउझर रीडायरेक्ट्स, PKCE, अधिकृतता सर्व्हर
  डिस्कव्हरी, क्लायंट नोंदणी आणि रिफ्रेश टोकन्स.
- OpenTelemetry SDK आणि एक्सपोर्टर. प्रयोगशाळा स्पॅन्स मेमरीमध्ये नोंदवते, जेणेकरून चाचण्या
  त्यांची पडताळणी करू शकतील.
- गेटवेवरील प्रतिसाद कॅशिंग. प्रत्येक निकालाचा `cacheScope` ते
  सामायिक इंटरमीडियरीद्वारे कॅश होण्यापूर्वी तपास करा.
- Tasks एक्स्टेंशन, रेट लिमिटिंग आणि उत्पादनातील की व्यवस्थापन.

## स्रोताचे मूळ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, आणि
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (अवैध नाकारते `x-mcp-header` नोंदणीच्या वेळी) आणि
  `src/mcp/client/auth/utils.py` (`union_scopes` आणि
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) आणि
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- या प्रयोगशाळेतील पद्धती `02-Security/samples/cimd-dcr-auth` चे अनुसरण करतात
  या रिपॉझिटरीमध्ये, त्यात बदल न करता.
- [Streamable HTTP ट्रान्सपोर्ट](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [अधिकृतता](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  आणि [2026-07-28 चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), आणि
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

परत जा [प्रगत विषयांच्या धड्यांकडे](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
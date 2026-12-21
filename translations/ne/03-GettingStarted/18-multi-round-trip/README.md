# बहु-राउन्ड-ट्रिप प्रयोगकर्ता इनपुट

यो पाठको लक्ष्य [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

मूल उपकरण अनुरोध
खुला नराखी प्रयोगकर्तालाई नोटको शैली छान्न भन्नुहोस्। सर्भरले `input_required`फिर्ता गर्छ; क्लाइन्टले निर्णय प्राप्त गर्छ र
नयाँ अनुरोध ID सहित पुनः प्रयास गर्छ। उपकरणले पाठको पूर्वावलोकन मात्र देखाउँछ: यसले
मोडेल चलाउँदैन, फाइल बचत गर्दैन वा वास्तविक संसारमा कुनै कार्य गर्दैन।

## सिकाइका उद्देश्यहरू

- प्रत्येक अनुरोधको क्लाइन्ट क्षमतामा फारममार्फत जानकारी माग्ने सुविधा घोषणा गर्नुहोस्।
- पहिचान गर्नुहोस् `input_required`, `inputRequests`र सुरक्षित गरिएको `requestState`.
- स्थिति जस्ताको तस्तै फर्काउनुहोस् `inputResponses` र नयाँ JSON-RPC ID सहित।
- स्वीकार, अस्वीकार, रद्द, गलत ढाँचाका उत्तर र म्याद सकिएको अवस्था सम्हाल्नुहोस्।
- पुनःप्रयोग रोक्ने दाबी नगरी वा प्रयोगकर्ताको इनपुटलाई प्राधिकरण नठानी, जारी राख्ने प्रक्रियालाई त्यसको अनुरोधकर्ता र तर्कहरूसँग बाँध्नुहोस्
  ।
- तपाईंको क्लाइन्टले नचिन्ने `resultType` लाई पूर्ण भएको ठान्नुको सट्टा अस्वीकार गर्नुहोस्
  ।
- URL-मोडमा जानकारी मागेर गोप्य कुरा सङ्कलन गर्नुहोस्: ठ्याक्कै गन्तव्य देखाउनुहोस्, सहमति माग्नुहोस्, पहिले नै अनुरोध नपठाउनुहोस् र नतिजाका लागि मूल अनुरोध पुनः प्रयास गर्नुहोस्।
  ।

## पूर्वापेक्षाहरू

पूरा गर्नुहोस् [क्लाइन्टसम्बन्धी पाठ](../02-client/README.md) र
[स्टेटलेस अनुरोधहरू](../17-stateless-core/README.md)। कार्यान्वयन छान्नुहोस्:

| भाषा | रनटाइम | पिन गरिएको SDK | निर्देशनहरू |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript समाधान](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` र ASP.NET Core एकीकरण 2.4.1 | [C# समाधान](solution/dotnet/README.md) |

क्लाउड स्रोत वा मोडेलका प्रमाणपत्रहरू आवश्यक पर्दैन। यी भण्डारका
लक्षित संस्करणहरू हुन्, समर्थन गर्ने सबैभन्दा पुराना संस्करण होइनन्; हेर्नुहोस्
[समर्थन-न्यूनतम तालिका](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java मा URL-मोड क्लाइन्ट मात्र छ; हेर्नुहोस्
[समतुल्यता अभ्यास (Java)](#parity-exercise-java)। Rust यहाँ कार्यान्वयन गरिएको छैन;
यसको अनुपस्थितिले SDK सुविधाको सीमितता प्रमाणित गर्दैन।

## आदानप्रदान चलाउनुहोस् र अवलोकन गर्नुहोस्

आफ्नो भाषाको README पछ्याउनुहोस्। पूर्वनिर्धारित रूपमा क्लाइन्टले वास्तविक STDIO सर्भर सुरु गर्छ।
HTTP का लागि, सर्भर यसरी सुरु गर्नुहोस् `--http`, त्यसपछि क्लाइन्टलाई पास गर्नुहोस्
`--url http://127.0.0.1:8018/mcp` ।

| चरण | वास्तविक व्यवहार |
| --- | --- |
| इनपुटअघि | क्लाइन्टले कल गर्छ `preview_note` सहित `topic: "MCP"` र फारममार्फत जानकारी माग्ने क्षमताको मेटाडेटा। |
| इनपुट आवश्यक | सर्भरले त्यो अनुरोध पूरा गर्छ `resultType: "input_required"`, एउटा `style` इनपुट अनुरोध जसको विधि `elicitation/create`हो, र सुरक्षित गरिएको निरन्तरता अवस्था। |
| प्रयोगकर्ताको निर्णय | क्लाइन्टले सोध्छ `brief`, `detailed`, `decline`, वा `cancel`। नचिनिएको इनपुट स्वीकृति होइन। सर्भरतर्फबाट क्लाइन्टलाई कुनै अनुरोध पठाइँदैन। |
| पुनःप्रयास | क्लाइन्टले उही तर्कहरू र नयाँ JSON-RPC ID प्रयोग गरी उही उपकरण कल गर्छ, ठ्याक्कै `requestState`र `inputResponses.style`सहित। सबै आवश्यक मेटाडेटा फेरि पठाइन्छ। |
| पूरा | सर्भरले अवस्था र उत्तर जाँच्छ, त्यसपछि फर्काउँछ `resultType: "complete"`। स्वीकार गर्दा `brief` उत्पन्न हुन्छ `brief note about MCP`; अस्वीकार/रद्द गर्दा नोटबिनाको त्रुटि नतिजा आउँछ। |

Python र TypeScript मा दुईवटा कल स्पष्ट रूपमा देखाइएका छन्। C# ले आफ्नो SDK को
जानकारी माग्ने ह्यान्डलर र स्वचालित पुनःप्रयास प्रयोग गर्छ; वायर परीक्षणहरूले नयाँ ID,
अपरिवर्तित अवस्था, तर्कहरू र इनपुटको उत्तर जाँच्छन्, तिनलाई अनुमान मात्र गर्दैनन्।

त्यो क्षमता नभई फारमको इनपुट अनुरोध गर्दा `-32021`फिर्ता हुन्छ। Python र C#
प्रत्येक उपकरण कलमा यसलाई स्पष्ट रूपमा जाँच्छन्। TypeScript को जानकारी माग्ने सहायकले
इनपुट अनुरोध फर्काउँदा, हराएको उत्तरपछि फेरि सोध्दासमेत, जाँच्छ।
पहिल्यै पूरा भएको पूर्वावलोकन फर्काउन यसले जानकारी माग्नैपर्ने बनाउँदैन। तीनैवटा
SDK क्लाइन्टले पुनःप्रयासमा पनि फारम क्षमता घोषणा गरिरहन्छन्।

### जाँच्नुहोस् `resultType` कार्य गर्नुअघि

यो [आधारभूत प्रोटोकल](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
ले नतिजाका लागि तीनवटा नियम तोकेको छ:

- नतिजामा **अनिवार्य रूपमा** समावेश हुनुपर्छ `resultType`। संशोधन 2026-07-28 मा चल्ने सर्भरले
  यो नसमेटेमा अमान्य नतिजा पठाएको हुन्छ।
- क्लाइन्टले नचिनेको `resultType` मान **अनिवार्य रूपमा** अमान्य मानिनुपर्छ
  । समर्थित मानहरूको समूहमा मूल मानहरू, `complete` र
  `input_required`क्षमतामार्फत घोषणा गरिएका विस्तारका मानहरू पर्छन्। यो क्लाइन्टले कुनै पनि घोषणा गर्दैन।
  ।
- क्लाइन्टहरूले **अनिवार्य रूपमा** अनुपस्थित `resultType` लाई `complete` का लागि मात्र
  अघिल्ला प्रोटोकल संशोधनमा चल्ने सर्भरसँगको पछिल्लो अनुकूलताका खातिर मान्नुपर्छ, जसले
  यो फिल्ड पठाउँदैनन्।

Python SDK ले 2026-07-28 `resultType` जडानमा उपकरण नतिजामा यो नभए अस्वीकार गर्छ, तर
जस्तो अज्ञात स्ट्रिङ स्वीकार गर्छ। Python `"mystery"`क्लाइन्टहरूले सानो
जाँच थपेर यो कमी पूरा गर्छन् `known()` जसले नतिजा छाप्नुको सट्टा त्रुटि उठाउँछ। यसले
दुवै अवस्थाहरू `test_result_type.py` वास्तविक सर्भरमा जाँच्छ।
।

## निरन्तरता अवस्थाको सुरक्षा गर्नुहोस्

> [!WARNING]
> HTTP मोडले सिकाइका लागि सार्वजनिक पहिचानहरू प्रयोग गर्छ `Bearer local-alice` र
> `Bearer local-bob`। ती उत्पादन-स्तरको प्रमाणीकरण होइनन्: अर्को स्थानीय
> प्रयोगकर्ताले यीमध्ये जसको पनि नक्कल गर्न सक्छ। लिसनरहरू लुपब्याकमा बाँधिएका छन्, Host सीमित गर्छन्
> र ब्राउजर Origin हेडरहरू अस्वीकार गर्छन्। तिनलाई बाहिर नदेखाउनुहोस् वा टनेल नगर्नुहोस्।

सर्भरले यस स्थानीय सीमामा पहिचान निकाल्छ, कहिल्यै `clientInfo`
वा उपकरणको तर्कबाट होइन। STDIO ले प्रक्रिया-सीमा प्रयोग गर्छ र `local-process`.
उत्पादन परिनियोजनमा स्वतन्त्र रूपमा प्रमाणित गरिएका प्रमाणपत्रहरू र प्रति-कल
प्राधिकरण आवश्यक हुन्छ।

| कार्यान्वयन | अवस्था सुरक्षा |
| --- | --- |
| Python | `RequestStateSecurity` अनियमित, प्रक्रियाभरि मात्र रहने कुञ्जी, म्याद समाप्ति, SDK अनुरोध-बन्धन र अनुरोधकर्ता-बन्धन कलब्याकसहित। |
| TypeScript | `createRequestStateCodec` अनियमित कुञ्जी र म्याद समाप्तिसहित; हस्ताक्षरित विधि/अनुरोधकर्ता-बन्धन र सुरक्षित गरिएको उपकरण/विषय मानहरू पुनःप्रयासमा जाँचिन्छन्। टोकनमा हस्ताक्षर गरिएको छ, **गुप्तिकरण गरिएको होइन**. |
| C# | ASP.NET Core को क्षणिक, समय-सीमित डेटा सुरक्षा; सुरक्षित गरिएको अनुरोधकर्ता, विधि, उपकरण र विषय पुनःप्रयासमा जाँचिन्छ। प्रयोगकर्ताको प्रोफाइलमा कुनै कुञ्जी लेखिँदैन। |

अवस्था दस मिनेटपछि म्याद सकिन्छ। परीक्षणहरूले सेट गर्छन् `SAMPLE_STATE_TTL_SECONDS=1` मा
लामो समय पर्खनु नपरी म्याद समाप्ति जाँच्न। सबै कार्यान्वयनले पुनःसुरु हुँदा आफ्ना कुञ्जी गुमाउँछन्।
वास्तविक बहु-इन्स्ट्यान्स परिनियोजनमा सुरक्षित रूपमा साझा गरिएका कुञ्जी र
एकरूप पहिचान सीमा चाहिन्छ।

टोकन क्लाइन्टहरूबाट लुकाएर राख्नुहोस् र तिनमा गोप्य कुरा नराख्नुहोस्। अखण्डता र
म्याद समाप्तिले टोकनलाई एकपटक मात्र प्रयोग गर्न मिल्ने बनाउँदैन। परीक्षणले जानाजानी वैध
निरन्तरता पुनःप्रयोग गर्छ र उही हानिरहित पूर्वावलोकन पाउँछ। परिवर्तन गर्ने उपकरणलाई
स्थायी, अनुरोधकर्तासँग बाँधिएको इडेम्पोटेन्सी वा लेनदेनात्मक nonce उपभोग आवश्यक हुन्छ।
इनपुट प्रमाणीकरण र प्रयोगकर्ताको सहमतिले प्राधिकरणको ठाउँ लिँदैन।

## व्यवहार जाँच्नुहोस्

प्रत्येक भाषाले वास्तविक SDK सर्भरमा उही पाँचवटा परीक्षण चलाउँछ। तिनले जाँच्छन्
दुवै ट्रान्सपोर्ट, वास्तविक SDK क्लाइन्टहरू, घोषित क्षमताहरू, स्वीकार/अस्वीकार/
रद्द, अमान्य शैली, हराएका उत्तर, छेडछाड, अनुरोधकर्ता/वा विषय परिवर्तन,
म्याद समाप्ति र सुरक्षित पुनःप्रयोग। फर्वार्डिङ HTTP रेकर्डरले SDK क्लाइन्टको
नयाँ पुनःप्रयास ID र ठ्याक्कै अवस्थाको प्रतिलिपि जाँच्छ। परीक्षणहरूले नियतात्मक उत्तरहरू
परीक्षणले सुरु गरेको क्लाइन्टलाई मात्र दिन्छन्; सामान्य क्लाइन्टले प्रयोगकर्ताको छनोट पर्खन्छ।

हरेक सर्भर पत्ता लगाउन र सूचीबद्ध गर्न आधुनिक मोडमा Inspector 2.18.0 प्रयोग गर्नुहोस् `preview_note`.
। रेकर्ड गरिएको Inspector 2.17.0 जाँचले **उपकरण खोज**, मात्र समेटेको थियो, अन्तरक्रियात्मक MRTR पूरा गर्ने कार्य होइन
; पूरा इनपुट आदानप्रदानका लागि SDK क्लाइन्ट वा परीक्षण प्रयोग गर्नुहोस्।

HTTP परीक्षणहरू वास्तविक `server/discover`
अनुरोधको उत्तर आएपछि मात्र सुरु हुन्छन्। साझा `readiness.py` सहायकले 20
सेकेन्डसम्म पछाडि-पछाडि पर्खने प्रयास गर्छ र त्यसपछि पछिल्लो त्रुटिसहित असफल हुन्छ, त्यसैले सुस्त मेसिनले
गलत असफलता निम्त्याउँदैन। सर्भरहरूले URL छाप्नुअघि पनि लिसन गर्न थाल्छन्।

## प्रमाणपत्र नदेखाई ब्राउजरमा सोध्नुहोस्

फारम भनेको रिसेप्सनमा प्रश्नको उत्तर ठूलो स्वरले दिएजस्तै हो: रिसेप्सनिस्टले
तपाईंको उत्तर सुनेर अगाडि पुर्‍याउँछन्। URL मोड भनेको रिसेप्सनिस्टले तपाईंलाई
बैंकको निजी कक्ष देखाएजस्तै हो। तपाईं कक्षमा आफ्नो PIN टाइप गर्नुहुन्छ,
रिसेप्सनिस्टले त्यो कहिल्यै सुन्दैनन्। तपाईं फर्केपछि
रिसेप्सनिस्टले बैंकलाई फेरि सोध्छन् र तपाईंले काम पूरा गर्नुभयो कि भएन भनेर बैंकले बताउँछ।

यस प्रयोगशालामा रिसेप्सनिस्ट MCP क्लाइन्ट हो, कक्ष सर्भरले
होस्ट गर्ने सानो पृष्ठ हो `127.0.0.1`, र फेरि सोध्नु भनेको मूल उपकरण
कल पुनःप्रयास गर्नु हो। `demo_forecast` उपकरणले बनावटी पूर्वानुमान फर्काउनुअघि बनावटी API कुञ्जी
चाहिन्छ। कुञ्जी क्लाइन्ट, त्यसका लग वा मोडेलसम्म पुग्दैन।
यो भाग Python मा मात्र कार्यान्वयन गरिएको छ।

### फारम मोड वा URL मोड छान्नुहोस्

| | फारम मोड (`preview_note`) | URL मोड (`demo_forecast`) |
| --- | --- | --- |
| सर्भरले पठाउँछ | `mode: "form"`, `message`, र `requestedSchema` | `mode: "url"`, `message`, र `url`; कुनै फिल्ड हुँदैन |
| व्यक्तिले उत्तर दिन्छ | क्लाइन्टकै आफ्नै UI मा | सर्भरको पृष्ठमा, ब्राउजरमा |
| क्लाइन्टले फर्काउँछ | `accept` सहित `content`, `decline`, वा `cancel` | `accept` (सहमति मात्र), `decline`, वा `cancel`; कुनै सामग्री हुँदैन |
| उत्तर कसले देख्छ | पहिले क्लाइन्ट, त्यसपछि सर्भर | सर्भरले मात्र |
| प्रयोग गर्नुहोस् | नोटको शैलीजस्ता संवेदनशील नभएका छनोटहरूका लागि | पासवर्ड, API कुञ्जी, पहुँच टोकन, भुक्तानीका प्रमाणपत्रहरू |
| क्लाइन्टको सहमति | `elicitation.form` (खाली `elicitation` अव्जेक्टले पनि फारम मोड जनाउँछ) | `elicitation.url` |

> [!IMPORTANT]
> सर्भरहरूले **कदापि गर्नु हुँदैन** पासवर्ड, API कुञ्जी, पहुँच
> टोकन वा भुक्तानीका प्रमाणपत्र माग्न फारम मोड प्रयोग गर्न, र **अनिवार्य रूपमा** तिनका लागि URL मोड प्रयोग गर्नुपर्छ
> ([जानकारी माग्ने सुविधा: प्रयोगकर्ता अन्तरक्रिया मोडेल](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> डेमोका लागि समेत फारममा पासवर्ड फिल्ड कहिल्यै नराख्नुहोस्।

### आदानप्रदान पछ्याउनुहोस्

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **सहमति दिनुहोस्.** क्लाइन्टले घोषणा गर्छ
   `{"elicitation": {"form": {}, "url": {}}}` प्रत्येक अनुरोधको
   `_meta["io.modelcontextprotocol/clientCapabilities"]`मा। सर्भरहरूले **कदापि गर्नु हुँदैन**
   क्लाइन्टले समर्थन नगर्ने मोड पठाउन
   ([क्षमताहरू](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   नभएमा `url`सर्भरले त्रुटि फर्काउँछ `-32021` सहित
   `data.requiredCapabilities` र कुनै लिङ्क सिर्जना गर्दैन। फारममा फर्किने विकल्प हुँदैन,
   किनकि गोप्य कुरा फारम मोडमा प्रयोग गर्न सकिँदैन। Python SDK ले दुवै मोडको घोषणा गर्छ
   तपाईंले जुनसुकै `elicitation_callback`दिनुभए पनि, त्यसैले `url_client.py` रद्द गर्छ
   उसले नदेखाउने फारम अनुरोधहरू।
2. **पहिचान गोप्य रूपमा जोड्नुहोस्.** लिङ्कको अन्त्यमा अनियमित 32-अक्षरको ID हुन्छ। यसमा
   कुनै प्रयोगकर्ता नाम, सहर वा कुञ्जी हुँदैन। सर्भरले अनुरोधकर्ताको पहिचान र म्याद समाप्ति आफ्नै
   स्मृतिमा राख्छ र उही ID `requestState`मा राख्छ, जसले `MCPServer` त्यसलाई सिल गर्छ ताकि
   क्लाइन्टले पढ्न वा बदल्न नसकोस्।
3. **सहमति माग्नुहोस्.** क्लाइन्टले कुन सर्भरले सोधिरहेको छ, कारण,
   पूरा URL र हाइलाइट गरिएको होस्ट देखाउँछ; साथै Punycode, पाठ
   अघि `@`र HTTPS नभएका पृष्ठबारे चेतावनी दिन्छ। केवल `open` ले ब्राउजर खोल्छ; अन्य कुनै
   उत्तर रद्द गर्नु हो। क्लाइन्टले URL वा यसको मेटाडेटा कहिल्यै फेच गर्दैन।
4. **बाहिरी प्रक्रियामा पूरा गर्नुहोस्.** पृष्ठले कुञ्जी त्यही अनुरोध सुरु गर्ने व्यक्तिबाट मात्र स्वीकार गर्छ,
   आफ्नै मूलबाट मात्र र एकपटक मात्र।
5. **नतिजाका लागि पुनःप्रयास गर्नुहोस्.** `accept` को अर्थ "मैले सहमति दिएँ" हो, "मैले पूरा गरेँ" होइन।
   क्लाइन्टले मूल `tools/call` लाई नयाँ JSON-RPC ID,
   उही तर्कहरू, ठ्याक्कै उही `requestState`र `inputResponses.connect`.
   सहित पुनः प्रयास गर्छ। सर्भरले आफ्नै भण्डारण जाँच्छ। पृष्ठ पूरा नभएको भए सर्भरले
   अर्को `input_required` उही लिङ्कसहित फर्काउँछ र क्लाइन्टले
   फेरि सहमति माग्दैन
   ([URL-मोड अनुरोधहरू](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

संशोधन 2026-07-28 ले हटायो `notifications/elicitation/complete` र
`elicitationId` फिल्ड। क्लाइन्टले मूल अनुरोध पुनःप्रयास गरेर नतिजा थाहा पाउँछ
र पुनःप्रयासहरू जोड्नुपर्ने सर्भरहरूले आफ्नै पहिचानकर्ता राख्छन्
`requestState` ([परिवर्तन सूचीको वस्तु 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
पूरा भएको सूचना पर्खेर नबस्नुहोस्।

### URL-mode प्रयोगशाला चलाउनुहोस्

मा `solution/python`मा,
[Python समाधान](solution/python/README.md) सक्रिय भएको अवस्थामा:

```powershell
python -W error url_client.py
```

टाइप गर्नुहोस् `open`. तपाईंको पूर्वनिर्धारित ब्राउजरमा पृष्ठ खुल्छ। यस रूपमा साइन इन गर्नुहोस् `local-process`,
जस्तै बनावटी कुञ्जी प्रविष्ट गर्नुहोस् `demo-key-12345` (८–६४ अक्षर, अंक, हाइफन वा
अन्डरस्कोर)र **जडान गर्नुहोस्**. टर्मिनलमा फर्केर Enter थिच्नुहोस्।
हरेक पटक चलाउँदा पोर्ट र लिङ्क ID फरक हुन्छन्:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

यदि काम सकिनुअघि Enter थिच्नुभयो भने, तपाईंले दोस्रो
`input_required` लाइन देख्नुहुनेछ र `The server says the browser step isn't finished yet.`
फेरि चलाएर टाइप गर्नुहोस् `decline` स्पष्ट असफलता हेर्न:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

प्रयोग गर्नुहोस् `--no-browser` ब्राउजर खोल्नुको सट्टा URL छाप्न। HTTP का लागि,
चलाउनुहोस् `python -W error url_server.py --http` एउटा टर्मिनलमा र
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` अर्कोमा।
क्लाइन्टले पठाउँछ `Bearer local-alice`, त्यसैले पृष्ठमा यस रूपमा साइन इन गर्नुहोस् `local-alice`.
यी अभ्यासका साइन-इनहरू सार्वजनिक हुन्छन्; वास्तविक पृष्ठले आफ्नै साइन-इन प्रयोग गर्छ, जस्तै
OpenID Connect सत्र।

### प्रयोगशालाले सुरक्षा नियमहरू कसरी पूरा गर्छ

सबै नियमहरू
[मागसम्बन्धी पृष्ठ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
बाट आएका हुन्, अन्यथा उल्लेख गरिएको ठाउँबाहेक।

| नियम | बल | यो प्रयोगशालामा |
| --- | --- | --- |
| कुन सर्भरले जानकारी मागिरहेको छ भनेर देखाउनुहोस् | क्लाइन्ट **अनिवार्य** | प्रम्प्टमा सर्भर र यसको ट्रान्सपोर्टको नाम उल्लेख हुन्छ। |
| अस्वीकार र रद्द गर्ने स्पष्ट विकल्प दिनुहोस् | क्लाइन्ट **अनिवार्य** | `decline` र `cancel` प्रम्प्टमा; `cancel` पर्खँदै गर्दा। |
| URL वा यसको मेटाडेटा पहिले नै ल्याउने काम नगर्नुहोस् | क्लाइन्ट **गर्नु हुँदैन** | क्लाइन्टले पृष्ठसँग कहिल्यै जडान गर्दैन; परीक्षणहरूले पृष्ठका सबै अनुरोध गणना गर्छन्। |
| स्पष्ट सहमति नलिई URL नखोल्नुहोस् | क्लाइन्ट **गर्नु हुँदैन** | केवल `open` ले ब्राउजर खोल्छ। |
| सहमति लिनुअघि पूरा URL देखाउनुहोस् | क्लाइन्ट **अनिवार्य** | `Full URL:` लाइन, गैर-ASCII अक्षरहरू एस्केप गरिएको अवस्थामा। |
| डोमेन हाइलाइट गर्नुहोस्; Punycode बारे चेतावनी दिनुहोस् | क्लाइन्ट **गर्नु उचित हुन्छ** | `Destination: >>> host <<<` र चेतावनीहरू। |
| क्लाइन्ट र मोडेलले सामग्री वा इनपुट देख्न नसक्ने गरी URL खोल्नुहोस् | क्लाइन्ट **अनिवार्य** | प्रणालीको ब्राउजरले यसलाई खोल्छ; क्लाइन्टले पृष्ठ कहिल्यै पढ्दैन। |
| URL मा अन्तिम प्रयोगकर्ताको डेटा वा पहिले नै प्रमाणित पहुँच नराख्नुहोस् | सर्भर **राख्नु हुँदैन** | लिङ्कमा केवल अनियमित ID हुन्छ; पृष्ठमा अझै साइन इन गर्नुपर्छ। |
| यो चरण पूरा गर्ने प्रयोगकर्ता नै यसलाई सुरु गर्ने प्रयोगकर्ता हो | सर्भर **अनिवार्य** | पृष्ठको साइन-इन लिङ्क सिर्जना गर्ने कलरसँग मेल खानुपर्छ। |
| इलेसिटेसनलाई क्लाइन्ट र प्रयोगकर्ताको पहिचानसँग बाँध्नुहोस् | सर्भर **अनिवार्य** | लिङ्क र सिल गरिएको `requestState` कलरसँग बाँधिएका हुन्छन्। |
| प्रमाणपत्रहरू क्लाइन्टबाट आवतजावत गर्दैनन्; सर्भरले ती क्लाइन्टलाई पठाउँदैन | **अनिवार्य** ([OAuth प्रवाह खण्ड](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | टुलको नतिजाले कुञ्जी सर्भरमै रहेको कुरा मात्र बताउँछ। |
| अस्वीकार र रद्द अवस्थालाई सम्हाल्नुहोस् | सर्भर **अनिवार्य** | सर्भरले लिङ्क फालेर त्रुटि नतिजा फर्काउँछ। |
| विकासबाहेक HTTPS प्रयोग गर्नुहोस् | सर्भर **गर्नु उचित हुन्छ** | Loopback HTTP यस प्रयोगशालाका लागि मात्र हो। |

यी छनोटहरू अभ्यासका लागि हुन्, प्रोटोकलका नियम होइनन्: प्रत्येक लिङ्क एकपटक मात्र काम गर्छ र
दस मिनेटपछि अनुरोधको अवस्थासँगै म्याद सकिन्छ, र पृष्ठले जाँच गर्छ `Host`
र `Origin` र पठाउँछ `no-store` र प्रतिबन्धात्मक Content Security Policy।
URL mode ले तेस्रो-पक्ष सेवासँग जडान गर्छ; यो MCP सर्भरमा साइन-इन होइन।
सर्भरहरूले **गर्नु हुँदैन** प्रयोगकर्ताहरूलाई आफ्नै लागि अधिकृत गर्न URL mode मा निर्भर।

### URL mode प्रमाणित गर्नुहोस्

मा `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

अपेक्षा गर्नुहोस् `Ran 27 tests` र `OK`. परीक्षणहरूले इन्जेक्ट गरिएका
कलब्याकमार्फत व्यक्तिको तर्फबाट जवाफ दिन्छन् र स्थानीय HTTP क्लाइन्ट प्रयोग गरेर ब्राउजरको भूमिका खेल्छन्, त्यसैले कुनै वास्तविक ब्राउजर
खुल्दैन।

| के प्रमाणित हुन्छ | मा भएका परीक्षणहरू `test_url_mode.py` अन्यथा उल्लेख गरिएको ठाउँबाहेक |
| --- | --- |
| स्थानीय रूपमा सहमति | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| ठ्याक्कै गन्तव्य र सहमति | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| पहिले नै ल्याउने काम हुँदैन | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| अस्पष्ट सहसम्बन्ध | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| गोप्य कुरा क्लाइन्टबाहिरै रहन्छ | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| नतिजाका लागि पुनः प्रयास; `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| फाराम वा URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| अस्वीकार स्पष्ट असफलता हो | `test_decline_discards_the_link_and_a_replay_starts_over` |
| एउटै प्रयोगकर्ताले सुरु र पूरा गर्छ | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| अज्ञात `resultType` अवैध हुन्छ | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### समानता अभ्यास (Java)

URL-mode क्लाइन्टलाई Java SDK को आधुनिक API मा रूपान्तरण गर्नुहोस्
(`io.modelcontextprotocol.modern`). उदाहरणसहितको उत्तर
[Java URL-mode क्लाइन्ट](solution/java/README.md)मा छ। यो क्लाइन्ट मात्र हो; यसले कुरा गर्छ
Python सँग `url_server.py`.

1. घोषणा गर्नुहोस् `elicitation.url` प्रत्येक अनुरोधको क्लाइन्ट क्षमतामा।
2. जब कुनै टुलले `input_required` URL-mode अनुरोधसहित फर्काउँछ, छाप्नुहोस्
   सर्भरको नाम, पूरा URL र होस्ट, अनि पढ्नुहोस् `open`, `decline`, वा
   `cancel`.
3. पछि मात्र URL खोल्नुहोस् `open`, यसरी `java.awt.Desktop.browse` वा
   छापेर। क्लाइन्टबाट यसमा कुनै HTTP अनुरोध नपठाउनुहोस्।
4. मूललाई पुनः प्रयास गर्नुहोस् `tools/call` नयाँ अनुरोध ID, उही
   आर्गुमेन्टहरू र ठ्याक्कै उही `requestState`, र `inputResponses.connect`.
5. कुनै पनि `resultType` भन्दा फरक मान अस्वीकार गर्नुहोस् `complete` वा `input_required`.
6. यसलाई लक्षित गर्नुहोस् `url_server.py --http` र यसले उही
   `complete:` र `error: decline:` लाइनहरू Python क्लाइन्टले जस्तै छाप्छ कि जाँच्नुहोस्।

उदाहरणसहितको उत्तरमा ४ वटा JUnit परीक्षण छन्, र `parity_check.py` ६ वटा परिदृश्य चलाउँछ
जसले Java र Python ट्रान्सक्रिप्टहरूलाई लाइनअनुसार तुलना गर्छन्। एउटा कमी अझै छ:
Java SDK 2.2.0 ले `resultType` नभएको नतिजालाई `complete`का रूपमा स्वीकार गर्छ,
2026-07-28 को सर्भरबाट आएको भए पनि, र समानता परीक्षणले यो कुरा अभिलेख गर्छ। वास्तविक ब्राउजर खोल्ने कार्य
**प्रमाणित गरिएको छैन**; स्वचालित जाँचहरूले प्रयोग गर्छन् `--no-browser`.

## यसले केलाई प्रतिस्थापन गर्छ

Elicitation ले हालको
[MRTR ढाँचा प्रयोग गर्छ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
यसले हटाइएका Sampling वा Roots पेलोडहरूलाई सिफारिस गरिएका API मा रूपान्तरण गर्दैन।
मोडेल उत्पादनका लागि, विद्यमान
[प्रत्यक्ष-प्रदायक क्लाइन्टहरू](../03-llm-client/README.md) वा
[मोडेललाई सिधै कल गर्नुहोस् (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
सन्दर्भका लागि, प्रयोग गर्नुहोस् [अनुमति-सूचीमा राखिएका कागजात आर्गुमेन्टहरू](../17-stateless-core/README.md).
हेर्नुहोस् [जहाँ पाठ 3.14 मा सारिएको छ](../14-sampling/README.md) र
[हटाइएको रजिस्ट्री](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## स्रोतको उत्पत्ति

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  र `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR मार्गदर्शिका](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  र `packages/server/src/server/requestStateCodec.ts`
  ([स्रोत](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  र `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([स्रोत](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL mode ले स्थापित `mcp==2.3.0` प्रकारहरू `ElicitRequestURLParams` प्रयोग गर्छ र
  `InputRequiredResult` (`mcp_types/_types.py`). क्लाइन्ट क्षमता आउँछ
  बाट `ClientSession` (`mcp/client/session.py`), जसले फाराम र URL
  मोडहरूलाई एउटैसाथ घोषणा गर्छ, जब कुनै `elicitation_callback` सेट गरिएको हुन्छ।
- विशिष्टता: [इलेसिटेसन](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [बहु राउन्ड-ट्रिप अनुरोधहरू (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` नियमहरू](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  र [परिवर्तन-सूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

अभिलेख गरिएका रन र सीमाहरू यहाँ छन्: [माइग्रेसन रिपोर्ट](../../working/mcp-2026-07-28-migration.md).
मा फर्कनुहोस् [मोड्युलको सिकाइ मार्ग](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
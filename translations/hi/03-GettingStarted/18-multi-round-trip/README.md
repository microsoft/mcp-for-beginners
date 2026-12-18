# कई चरणों वाला उपयोगकर्ता इनपुट

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

मूल टूल अनुरोध को खुला रखे बिना उपयोगकर्ता से नोट शैली चुनने को कहें
खुला। सर्वर लौटाता है `input_required`; क्लाइंट निर्णय प्राप्त करता है और
नई अनुरोध ID के साथ फिर प्रयास करता है। टूल केवल पाठ का पूर्वावलोकन दिखाता है: यह कोई
मॉडल नहीं बुलाता, फ़ाइल सहेजता या वास्तविक दुनिया में कोई कार्रवाई करता है।

## सीखने के उद्देश्य

- हर अनुरोध की क्लाइंट क्षमताओं में फ़ॉर्म एलिसिटेशन की घोषणा करें।
- पहचानें `input_required`, `inputRequests`, और संरक्षित `requestState`.
- स्थिति को अपरिवर्तित लौटाएँ, साथ में `inputResponses` और एक नई JSON-RPC ID।
- स्वीकार, अस्वीकार, रद्दीकरण, अमान्य उत्तरों और समाप्त हो चुकी स्थिति को संभालें।
- कॉलर और तर्कों के साथ जारी रखने की प्रक्रिया को बाँधें, लेकिन रीप्ले
  रोकने का दावा न करें या उपयोगकर्ता इनपुट को प्राधिकरण न मानें।
- अस्वीकार करें `resultType` जिसे आपका क्लाइंट नहीं पहचानता, उसे पूर्ण मानने के बजाय
  ।
- URL-मोड एलिसिटेशन से कोई गोपनीय जानकारी लें: सटीक गंतव्य दिखाएँ, सहमति
  माँगें, पहले से कभी न लाएँ, और परिणाम के लिए मूल अनुरोध पर फिर प्रयास करें।

## पूर्वापेक्षाएँ

पूरा करें [क्लाइंट पाठ](../02-client/README.md) और
[स्टेटलेस अनुरोध](../17-stateless-core/README.md)। कोई कार्यान्वयन चुनें:

| भाषा | रनटाइम | पिन किया गया SDK | निर्देश |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python समाधान](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | मॉड्यूलर पैकेज 2.4.0; Node अडैप्टर 2.1.2 | [TypeScript समाधान](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` और ASP.NET Core एकीकरण 2.4.1 | [C# समाधान](solution/dotnet/README.md) |

क्लाउड संसाधनों या मॉडल क्रेडेंशियल की आवश्यकता नहीं है। ये रिपॉज़िटरी के
लक्षित संस्करण हैं, समर्थन देने वाले सबसे पुराने रिलीज़ नहीं; देखें
[समर्थन-न्यूनतम तालिका](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java में केवल URL-मोड क्लाइंट है; देखें
[समतुल्यता अभ्यास (Java)](#parity-exercise-java)। यहाँ Rust लागू नहीं है;
इसका न होना SDK सुविधा की सीमा का प्रमाण नहीं है।

## एक्सचेंज चलाएँ और देखें

अपनी भाषा की README का पालन करें। क्लाइंट डिफ़ॉल्ट रूप से एक वास्तविक STDIO सर्वर शुरू करता है।
HTTP के लिए, सर्वर को इस तरह शुरू करें `--http`, फिर इसे क्लाइंट को दें
`--url http://127.0.0.1:8018/mcp` ।

| चरण | वास्तविक व्यवहार |
| --- | --- |
| इनपुट से पहले | क्लाइंट कॉल करता है `preview_note` इसके साथ `topic: "MCP"` और फ़ॉर्म-एलिसिटेशन क्षमता मेटाडेटा। |
| इनपुट आवश्यक | सर्वर उस अनुरोध को पूरा करता है `resultType: "input_required"`, एक `style` इनपुट अनुरोध, जिसका मेथड है `elicitation/create`, और संरक्षित जारीकरण स्थिति। |
| उपयोगकर्ता का निर्णय | क्लाइंट पूछता है `brief`, `detailed`, `decline`, या `cancel`. अपरिचित इनपुट को स्वीकृति नहीं माना जाता। सर्वर से क्लाइंट तक कोई अनुरोध पुश नहीं किया जाता। |
| पुनः प्रयास | क्लाइंट उसी टूल को समान तर्कों, नई JSON-RPC ID, सटीक `requestState`और `inputResponses.style`के साथ कॉल करता है। सभी आवश्यक मेटाडेटा फिर से भेजे जाते हैं। |
| पूर्णता | सर्वर स्थिति और उत्तर की पुष्टि करता है, फिर लौटाता है `resultType: "complete"`। स्वीकार करने पर `brief` मिलता है `brief note about MCP`; अस्वीकार करने पर/रद्द करने से बिना नोट वाला त्रुटि परिणाम मिलता है। |

Python और TypeScript दोनों कॉल स्पष्ट रूप से दिखाते हैं। C# अपने SDK के
एलिसिटेशन हैंडलर और स्वचालित पुनः प्रयास का उपयोग करता है; वायर परीक्षण उसकी नई ID,
अपरिवर्तित स्थिति, तर्कों और इनपुट उत्तर की पुष्टि करते हैं, उन्हें मानकर नहीं चलते।

उस क्षमता के बिना फ़ॉर्म इनपुट का अनुरोध करने पर यह मिलता है `-32021`। Python और C#
हर टूल कॉल पर इसे स्पष्ट रूप से जाँचते हैं। TypeScript का एलिसिटेशन हेल्पर
इनपुट अनुरोध लौटाते समय इसकी जाँच करता है, जिसमें गुम उत्तर के बाद दोबारा पूछना भी शामिल है।
पहले से पूर्ण पूर्वावलोकन लौटाने के लिए एलिसिटेशन आवश्यक नहीं है। तीनों
SDK क्लाइंट अपने पुनः प्रयासों पर फ़ॉर्म क्षमता की घोषणा जारी रखते हैं।

### जाँचें `resultType` कार्रवाई करने से पहले

यह [बुनियादी प्रोटोकॉल](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
परिणामों के लिए तीन नियम तय करता है:

- परिणाम में **अनिवार्य रूप से** शामिल होना चाहिए `resultType`। संशोधन 2026-07-28 पर चलने वाला सर्वर
  जिसमें यह न हो, उसने अमान्य परिणाम भेजा है।
- एक `resultType` मान, जिसे क्लाइंट नहीं पहचानता, **को अनिवार्य रूप से** अमान्य माना जाना चाहिए। समर्थित सेट में मूल मान,
  और `complete` शामिल हैं
  `input_required`, साथ ही उन एक्सटेंशन के मान भी, जिनकी घोषणा
  क्षमताओं के माध्यम से की गई हो। यह क्लाइंट कोई घोषणा नहीं करता।
- क्लाइंटों को **अनिवार्य रूप से** अनुपस्थित `resultType` को `complete` केवल
  पिछले प्रोटोकॉल संशोधनों वाले सर्वरों के साथ पिछली संगतता के लिए
  मानना चाहिए, क्योंकि वे यह फ़ील्ड नहीं भेजते।

Python SDK ऐसे टूल परिणाम को अस्वीकार करता है जिसमें `resultType` 2026-07-28 कनेक्शन पर
न हो, लेकिन यह अज्ञात स्ट्रिंग, जैसे `"mystery"`को स्वीकार कर लेता है। Python
क्लाइंट इस कमी को एक छोटे से `known()` जाँच से दूर करते हैं, जो परिणाम प्रिंट करने के बजाय
त्रुटि उठाती है। `test_result_type.py` वास्तविक सर्वर के विरुद्ध दोनों स्थितियों को सिद्ध करता है।
।

## जारीकरण स्थिति की रक्षा करें

> [!WARNING]
> HTTP मोड में शिक्षण के लिए सार्वजनिक पहचानें इस्तेमाल होती हैं `Bearer local-alice` और
> `Bearer local-bob`। ये उत्पादन-स्तर का प्रमाणीकरण नहीं हैं: कोई अन्य स्थानीय
> उपयोगकर्ता इनमें से किसी की भी नकल कर सकता है। लिसनर लूपबैक पर बाइंड होते हैं, Host को सीमित करते हैं,
> और ब्राउज़र Origin हेडर अस्वीकार करते हैं। इन्हें सार्वजनिक न करें या टनल न करें।

सर्वर इस स्थानीय सीमा पर पहचान प्राप्त करता है, कभी भी `clientInfo`
या किसी टूल तर्क से नहीं। STDIO प्रक्रिया सीमा का उपयोग करता है और `local-process`.
उत्पादन परिनियोजनों के लिए स्वतंत्र रूप से सत्यापित क्रेडेंशियल और प्रति-कॉल
प्राधिकरण आवश्यक हैं।

| कार्यान्वयन | स्थिति सुरक्षा |
| --- | --- |
| Python | `RequestStateSecurity` यादृच्छिक प्रक्रिया-स्थानीय कुंजी, समाप्ति समय, SDK अनुरोध बाइंडिंग और कॉलर-बाइंडिंग कॉलबैक के साथ। |
| TypeScript | `createRequestStateCodec` यादृच्छिक कुंजी और समाप्ति समय के साथ; हस्ताक्षरित मेथड/कॉलर बाइंडिंग, साथ ही संरक्षित टूल/विषय मानों की पुनः प्रयास पर जाँच। टोकन हस्ताक्षरित है, **एन्क्रिप्टेड नहीं**. |
| C# | ASP.NET Core की अस्थायी, समय-सीमित डेटा सुरक्षा; पुनः प्रयास पर संरक्षित कॉलर, मेथड, टूल और विषय की जाँच। उपयोगकर्ता की प्रोफ़ाइल में कोई कुंजी नहीं लिखी जाती। |

स्थिति दस मिनट बाद समाप्त हो जाती है। परीक्षण `SAMPLE_STATE_TTL_SECONDS=1` को
पर सेट करते हैं, ताकि लंबे इंतज़ार के बिना समाप्ति की जाँच हो सके। सभी कार्यान्वयनों की कुंजियाँ
रीस्टार्ट पर खो जाती हैं। वास्तविक मल्टी-इंस्टेंस परिनियोजन के लिए सुरक्षित रूप से साझा की गई कुंजियाँ और
एक सुसंगत पहचान सीमा आवश्यक है।

टोकन को क्लाइंटों के लिए अपारदर्शी रखें और उनमें गोपनीय जानकारी न रखें। अखंडता और
समाप्ति समय टोकन को एकबारगी उपयोग वाला नहीं बनाते। परीक्षण जानबूझकर एक मान्य
जारीकरण को दोबारा चलाता है और वही अहानिकर पूर्वावलोकन पाता है। किसी परिवर्तनकारी टूल को
स्थायी, कॉलर-बद्ध इडेम्पोटेंसी या लेन-देन संबंधी नॉन्स उपभोग की आवश्यकता होगी।
इनपुट सत्यापन और उपयोगकर्ता की सहमति, प्राधिकरण का विकल्प नहीं हैं।

## व्यवहार की पुष्टि करें

हर भाषा अपने वास्तविक SDK सर्वर के विरुद्ध वही पाँच परीक्षण चलाती है। वे
दोनों ट्रांसपोर्ट, वास्तविक SDK क्लाइंट, घोषित क्षमताएँ, स्वीकृति/अस्वीकृति/
रद्दीकरण, अमान्य शैलियाँ, गुम उत्तर, छेड़छाड़, कॉलर/विषय में बदलाव,
समाप्ति और सुरक्षित रीप्ले को कवर करते हैं। एक फ़ॉरवर्डिंग HTTP रिकॉर्डर SDK क्लाइंट की
नई पुनः प्रयास ID और सटीक स्थिति इको की जाँच करता है। परीक्षण केवल
परीक्षण द्वारा शुरू किए गए क्लाइंट को नियत उत्तर देते हैं; सामान्य क्लाइंट उपयोगकर्ता के चयन की प्रतीक्षा करता है।

हर सर्वर को खोजने और सूचीबद्ध करने के लिए आधुनिक मोड में Inspector 2.18.0 का उपयोग करें `preview_note`.
रिकॉर्ड की गई Inspector 2.17.0 जाँच में **टूल खोज**, शामिल थी, इंटरैक्टिव MRTR
पूर्णता नहीं; पूरे इनपुट एक्सचेंज के लिए SDK क्लाइंट या परीक्षणों का उपयोग करें।

HTTP परीक्षण केवल तभी शुरू होते हैं जब सर्वर किसी वास्तविक `server/discover`
अनुरोध का उत्तर देता है। साझा `readiness.py` हेल्पर 20
सेकंड तक बैकऑफ़ के साथ पुनः प्रयास करता है और फिर अंतिम त्रुटि के साथ विफल होता है, इसलिए धीमी मशीन
के कारण गलत विफलता नहीं होती। सर्वर URL प्रिंट करने से पहले सुनना भी शुरू कर देते हैं।

## क्रेडेंशियल उजागर किए बिना ब्राउज़र में पूछें

फ़ॉर्म कुछ-कुछ रिसेप्शनिस्ट के सवाल का ज़ोर से जवाब देने जैसा है: रिसेप्शनिस्ट
आपका जवाब सुनता है और उसे आगे पहुँचा देता है। URL मोड ऐसा है जैसे रिसेप्शनिस्ट आपको
बैंक के एक निजी बूथ की ओर इशारा करे। आप बूथ में अपना PIN टाइप करते हैं,
और रिसेप्शनिस्ट उसे कभी नहीं सुनता। लौटने पर
रिसेप्शनिस्ट फिर बैंक से पूछता है, और बैंक बताता है कि आपने काम पूरा किया या नहीं।

इस प्रयोगशाला में, रिसेप्शनिस्ट MCP क्लाइंट है, बूथ एक छोटा पेज है जिसे
सर्वर होस्ट करता है `127.0.0.1`पर, और दोबारा पूछना मूल टूल
कॉल का पुनः प्रयास है। `demo_forecast` टूल को एक गढ़ी हुई API कुंजी चाहिए, तभी वह
गढ़ा हुआ पूर्वानुमान लौटाता है। कुंजी क्लाइंट, उसके लॉग या किसी मॉडल तक नहीं पहुँचती।
यह भाग केवल Python में लागू किया गया है।

### फ़ॉर्म मोड या URL मोड चुनें

| | फ़ॉर्म मोड (`preview_note`) | URL मोड (`demo_forecast`) |
| --- | --- | --- |
| सर्वर भेजता है | `mode: "form"`, `message`, और `requestedSchema` | `mode: "url"`, `message`, और `url`; कोई फ़ील्ड नहीं |
| व्यक्ति जवाब देता है | क्लाइंट के अपने UI में | ब्राउज़र में सर्वर के पेज पर |
| क्लाइंट लौटाता है | `accept` इसके साथ `content`, `decline`, या `cancel` | `accept` (केवल सहमति), `decline`, या `cancel`; कोई सामग्री नहीं |
| उत्तर कौन देखता है | पहले क्लाइंट, फिर सर्वर | केवल सर्वर |
| इस्तेमाल करें | गैर-संवेदनशील विकल्पों के लिए, जैसे नोट शैली | पासवर्ड, API कुंजियाँ, एक्सेस टोकन, भुगतान क्रेडेंशियल |
| क्लाइंट की सहमति | `elicitation.form` (एक खाली `elicitation` ऑब्जेक्ट का अर्थ भी फ़ॉर्म ही है) | `elicitation.url` |

> [!IMPORTANT]
> सर्वरों को **कदापि नहीं** पासवर्ड, API कुंजियाँ, एक्सेस
> टोकन या भुगतान क्रेडेंशियल माँगने के लिए फ़ॉर्म मोड का उपयोग करना चाहिए, और उन्हें **अनिवार्य रूप से** इनके लिए URL मोड का उपयोग करना चाहिए
> ([एलिसिटेशन: उपयोगकर्ता इंटरैक्शन मॉडल](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> किसी फ़ॉर्म में पासवर्ड फ़ील्ड कभी न जोड़ें, डेमो के लिए भी नहीं।

### एक्सचेंज का अनुसरण करें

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

1. **सहमति दें.** क्लाइंट घोषणा करता है
   `{"elicitation": {"form": {}, "url": {}}}` हर अनुरोध की
   `_meta["io.modelcontextprotocol/clientCapabilities"]`में। सर्वरों को **कदापि नहीं**
   ऐसा मोड भेजना चाहिए जिसका क्लाइंट समर्थन नहीं करता
   ([क्षमताएँ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   के बिना `url`सर्वर त्रुटि लौटाता है `-32021` इसके साथ
   `data.requiredCapabilities` और कोई लिंक नहीं बनाता। फ़ॉर्म का विकल्प उपलब्ध नहीं है,
   क्योंकि गोपनीय जानकारी के लिए फ़ॉर्म मोड का उपयोग नहीं किया जा सकता। Python SDK दोनों मोड की घोषणा करता है
   जब भी आप कोई `elicitation_callback`पास करते हैं, इसलिए `url_client.py` उन फ़ॉर्म अनुरोधों को रद्द कर देता है
   जिन्हें वह प्रदर्शित नहीं करता।
2. **अपारदर्शी रूप से संबद्ध करें.** लिंक के अंत में एक यादृच्छिक 32-वर्ण की ID होती है। इसमें
   कोई उपयोगकर्ता नाम, शहर या कुंजी नहीं होती। सर्वर मालिक और समाप्ति समय को अपनी
   मेमोरी में रखता है और वही ID इसमें डालता है `requestState`, जिसे `MCPServer` सील करता है ताकि
   क्लाइंट उसे पढ़ या बदल न सके।
3. **सहमति माँगें.** क्लाइंट दिखाता है कि कौन-सा सर्वर अनुरोध कर रहा है, कारण,
   पूरा URL और हाइलाइट किया गया होस्ट, साथ ही Punycode, टेक्स्ट
   से पहले, `@`और गैर-HTTPS पेजों के लिए चेतावनियाँ। केवल `open` ब्राउज़र खोलता है; कोई भी अन्य
   उत्तर रद्दीकरण है। क्लाइंट URL या उसका मेटाडेटा कभी प्राप्त नहीं करता।
4. **बाहरी माध्यम से पूरा करें.** पेज कुंजी केवल उसी व्यक्ति से स्वीकार करता है
   जिसने अनुरोध शुरू किया हो, केवल अपने ही origin से, और केवल एक बार।
5. **परिणाम के लिए पुनः प्रयास करें.** `accept` का अर्थ है “मैंने सहमति दी,” न कि “मैंने पूरा कर लिया।”
   क्लाइंट मूल `tools/call` को नई JSON-RPC ID,
   समान तर्कों, सटीक `requestState`और `inputResponses.connect`.
   के साथ फिर से आज़माता है। सर्वर अपने स्टोर की जाँच करता है। यदि पेज पूरा नहीं हुआ है, तो सर्वर
   एक और `input_required` उसी लिंक के साथ लौटाता है, और क्लाइंट
   दोबारा सहमति नहीं माँगता
   ([URL-मोड अनुरोध](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

संशोधन 2026-07-28 ने हटा दिया `notifications/elicitation/complete` और
`elicitationId` फ़ील्ड। क्लाइंट मूल
अनुरोध को फिर से आज़माकर परिणाम जानता है, और जिन सर्वरों को पुनः प्रयासों का मिलान करना हो, वे अपनी पहचान इसमें रखते हैं
`requestState` ([चेंजलॉग प्रविष्टि 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
पूर्णता सूचना की प्रतीक्षा न करें।

### URL-मोड लैब चलाएँ

में `solution/python`, और Python समाधान से परिवेश सक्रिय होने पर
[Python समाधान](solution/python/README.md) सक्रिय:

```powershell
python -W error url_client.py
```

टाइप करें `open`. आपका डिफ़ॉल्ट ब्राउज़र पेज खोलता है। इस रूप में साइन इन करें `local-process`,
जैसी कोई मनगढ़ंत कुंजी दर्ज करें `demo-key-12345` (8–64 अक्षर, अंक, हाइफ़न या
अंडरस्कोर), और चुनें **कनेक्ट करें**. टर्मिनल पर लौटें और Enter दबाएँ।
हर बार चलाने पर पोर्ट और लिंक ID अलग-अलग होते हैं:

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

अगर आप काम पूरा करने से पहले Enter दबाते हैं, तो आपको दूसरी
`input_required` पंक्ति और `The server says the browser step isn't finished yet.`
फिर से चलाएँ और टाइप करें `decline` ताकि स्पष्ट रूप से असफल परिणाम दिखे:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

इस्तेमाल करें `--no-browser` ब्राउज़र खोलने के बजाय URL प्रिंट करने के लिए। HTTP के लिए,
चलाएँ `python -W error url_server.py --http` एक टर्मिनल में और
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` दूसरे में।
क्लाइंट भेजता है `Bearer local-alice`, इसलिए पेज पर इस रूप में साइन इन करें `local-alice`.
ये शिक्षण हेतु साइन-इन सार्वजनिक हैं; असली पेज अपना साइन-इन इस्तेमाल करता है, जैसे
OpenID Connect सत्र।

### लैब सुरक्षा नियमों का पालन कैसे करती है

सभी नियम यहाँ से लिए गए हैं
[elicitation पेज](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
जब तक अलग से न बताया गया हो।

| नियम | अनिवार्यता | इस लैब में |
| --- | --- | --- |
| बताएँ कि जानकारी कौन-सा सर्वर माँग रहा है | क्लाइंट **MUST** | प्रॉम्प्ट में सर्वर और उसका ट्रांसपोर्ट बताया जाता है। |
| मना करने और रद्द करने के स्पष्ट विकल्प दें | क्लाइंट **MUST** | `decline` और `cancel` प्रॉम्प्ट पर; `cancel` प्रतीक्षा के दौरान। |
| URL या उसका मेटाडेटा पहले से प्राप्त न करें | क्लाइंट **MUST NOT** | क्लाइंट कभी पेज से कनेक्ट नहीं करता; परीक्षण पेज के हर अनुरोध की गणना करते हैं। |
| स्पष्ट सहमति के बिना URL न खोलें | क्लाइंट **MUST NOT** | केवल `open` ब्राउज़र खोलता है। |
| सहमति से पहले पूरा URL दिखाएँ | क्लाइंट **MUST** | `Full URL:` पंक्ति, जिसमें गैर-ASCII अक्षर एस्केप किए गए हों। |
| डोमेन को हाइलाइट करें; Punycode के बारे में चेतावनी दें | क्लाइंट **SHOULD** | `Destination: >>> host <<<` और चेतावनियाँ। |
| URL इस तरह खोलें कि क्लाइंट और मॉडल उसकी सामग्री या इनपुट न देख सकें | क्लाइंट **MUST** | सिस्टम ब्राउज़र इसे खोलता है; क्लाइंट पेज को कभी नहीं पढ़ता। |
| URL में अंतिम-उपयोगकर्ता का डेटा या पहले से प्रमाणित पहुँच न रखें | सर्वर **MUST NOT** | लिंक में केवल एक यादृच्छिक ID होती है; पेज पर फिर भी साइन इन करना पड़ता है। |
| चरण पूरा करने वाला उपयोगकर्ता वही हो जिसने इसे शुरू किया था | सर्वर **MUST** | पेज का साइन-इन उस कॉलर से मेल खाना चाहिए जिसने लिंक बनाया था। |
| elicitation को क्लाइंट और उपयोगकर्ता की पहचान से बाँधें | सर्वर **MUST** | लिंक और सीलबंद `requestState` कॉलर से बँधे होते हैं। |
| क्रेडेंशियल क्लाइंट से होकर नहीं गुजरते; सर्वर उन्हें क्लाइंट को नहीं भेजता | **MUST** ([OAuth flows अनुभाग](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | टूल का परिणाम केवल यह बताता है कि कुंजी सर्वर पर ही रही। |
| मना करने और रद्द करने को संभालें | सर्वर **MUST** | सर्वर लिंक को त्याग देता है और त्रुटि परिणाम लौटाता है। |
| डेवलपमेंट के बाहर HTTPS इस्तेमाल करें | सर्वर **SHOULD** | लूपबैक HTTP केवल इस लैब के लिए है। |

ये विकल्प अभ्यास के लिए हैं, प्रोटोकॉल के नियम नहीं: हर लिंक एक बार काम करता है और
दस मिनट बाद अनुरोध की स्थिति के साथ समाप्त हो जाता है; पेज जाँचता है `Host`
और `Origin` और भेजता है `no-store` तथा एक प्रतिबंधात्मक Content Security Policy।
URL मोड किसी तृतीय-पक्ष सेवा से कनेक्ट करता है; यह MCP सर्वर में साइन-इन नहीं है।
सर्वर **MUST NOT** उपयोगकर्ताओं को स्वयं के लिए अधिकृत करने हेतु URL मोड पर निर्भर हों।

### URL मोड की पुष्टि करें

में `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

अपेक्षा करें `Ran 27 tests` और `OK`. परीक्षण इंजेक्ट किए गए कॉलबैक के ज़रिए व्यक्ति की ओर से जवाब देते हैं
और स्थानीय HTTP क्लाइंट का इस्तेमाल ब्राउज़र की तरह करते हैं, इसलिए कोई असली ब्राउज़र
नहीं खुलता।

| क्या साबित हुआ | इसमें परीक्षण `test_url_mode.py` जब तक अलग से न बताया गया हो |
| --- | --- |
| स्थानीय ऑप्ट-इन | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| सटीक गंतव्य और सहमति | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| पहले से कोई अनुरोध नहीं | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| अपारदर्शी सहसंबंध | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| गुप्त जानकारी क्लाइंट से बाहर रहती है | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| परिणाम के लिए फिर से प्रयास; कोई `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| फ़ॉर्म बनाम URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| मना करना स्पष्ट असफल परिणाम है | `test_decline_discards_the_link_and_a_replay_starts_over` |
| एक ही उपयोगकर्ता शुरू करता और पूरा करता है | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| अज्ञात `resultType` अमान्य है | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### समानता अभ्यास (Java)

URL-मोड क्लाइंट को Java SDK के आधुनिक API में पोर्ट करें
(`io.modelcontextprotocol.modern`). इसका हल यहाँ दिया गया है
[Java URL-मोड क्लाइंट](solution/java/README.md). यह केवल क्लाइंट है; यह बात करता है
Python से `url_server.py`.

1. विज्ञापित करें `elicitation.url` हर अनुरोध की क्लाइंट क्षमताओं में।
2. जब कोई टूल लौटाता है `input_required` URL-मोड अनुरोध के साथ, प्रिंट करें
   सर्वर का नाम, पूरा URL और होस्ट; फिर पढ़ें `open`, `decline`, या
   `cancel`.
3. URL तभी खोलें जब `open`, इसके साथ `java.awt.Desktop.browse` या इसे
   प्रिंट करके। क्लाइंट से उस पर कोई HTTP अनुरोध न भेजें।
4. मूल अनुरोध फिर से करें `tools/call` नई अनुरोध ID, वही
   आर्ग्युमेंट, सटीक `requestState`, और `inputResponses.connect`.
5. किसी भी `resultType` को अस्वीकार करें, सिवाय `complete` या `input_required`.
6. इसे इस पर इंगित करें `url_server.py --http` और जाँचें कि यह वही
   `complete:` और `error: decline:` पंक्तियाँ प्रिंट करता है जो Python क्लाइंट करता है।

इस हल में 4 JUnit परीक्षण हैं, और `parity_check.py` 6 परिदृश्य चलाता है
जो Java और Python के ट्रांसक्रिप्ट की पंक्ति-दर-पंक्ति तुलना करते हैं। एक कमी बाकी है:
Java SDK 2.2.0 ऐसा परिणाम स्वीकार करता है जिसमें `resultType` नहीं है, उसे `complete`मानकर, यहाँ तक कि
2026-07-28 सर्वर से भी, और समानता परीक्षण इसे दर्ज करता है। असली ब्राउज़र खोलना
**असत्यापित**; स्वचालित जाँचों में `--no-browser`.

## यह किसका स्थान लेता है

Elicitation मौजूदा
[MRTR पैटर्न](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
का उपयोग करता है। यह पुराने Sampling या Roots पेलोड को अनुशंसित API में नहीं बदलता।
मॉडल जनरेशन के लिए, मौजूदा का उपयोग करें
[डायरेक्ट-प्रोवाइडर क्लाइंट](../03-llm-client/README.md) या
[किसी मॉडल को सीधे कॉल करें (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
संदर्भ के लिए, उपयोग करें [अनुमत-सूची वाले दस्तावेज़ आर्ग्युमेंट](../17-stateless-core/README.md).
देखें [जहाँ पाठ 3.14 में स्थानांतरित हुआ](../14-sampling/README.md) और
[पुराना रजिस्ट्री](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## स्रोत की उत्पत्ति

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  और `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR गाइड](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  और `packages/server/src/server/requestStateCodec.ts`
  ([स्रोत](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  और `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([स्रोत](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL मोड इंस्टॉल किए गए `mcp==2.3.0` प्रकारों `ElicitRequestURLParams` और
  `InputRequiredResult` (`mcp_types/_types.py`)का उपयोग करता है। क्लाइंट क्षमता आती है
  से `ClientSession` (`mcp/client/session.py`), जो फ़ॉर्म और URL मोड को एक साथ घोषित करता है, जब भी कोई
  सेट हो। `elicitation_callback` सेट
- विशिष्टता: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [मल्टी राउंड-ट्रिप अनुरोध (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  और [चेंजलॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

दर्ज किए गए रन और सीमाएँ यहाँ हैं [माइग्रेशन रिपोर्ट](../../working/mcp-2026-07-28-migration.md).
लौटें [मॉड्यूल की सीखने की राह](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
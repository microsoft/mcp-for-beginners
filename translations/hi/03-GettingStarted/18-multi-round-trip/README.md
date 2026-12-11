# बहु-चक्र उपयोगकर्ता इनपुट

यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

मूल टूल अनुरोध को खुला रखे बिना उपयोगकर्ता से नोट शैली चुनने के लिए कहें
खुला। सर्वर लौटाता है `input_required`; क्लाइंट निर्णय प्राप्त करता है और
नई अनुरोध ID के साथ पुनः प्रयास करता है। टूल केवल पाठ का पूर्वावलोकन दिखाता है: यह
मॉडल को कॉल नहीं करता, फ़ाइल सहेजता नहीं, और वास्तविक दुनिया में कोई कार्रवाई नहीं करता।

## अधिगम उद्देश्य

- हर अनुरोध की क्लाइंट क्षमताओं में फ़ॉर्म एलिसिटेशन की घोषणा करें।
- पहचानें `input_required`, `inputRequests`, और सुरक्षित `requestState`.
- स्थिति को अपरिवर्तित रखते हुए प्रतिध्वनित करें `inputResponses` और नई JSON-RPC ID के साथ।
- स्वीकार, अस्वीकार, रद्द, अमान्य उत्तर और समाप्त हो चुकी स्थिति संभालें।
- पुनःप्रवर्तन को कॉल करने वाले और तर्कों से जोड़ें, बिना यह दावा किए कि इससे पुनः चलाने की
  रोकथाम होती है या उपयोगकर्ता इनपुट को प्राधिकरण माना जाता है।
- अस्वीकार करें `resultType` जिसे आपका क्लाइंट नहीं पहचानता, उसे पूर्ण मानने के बजाय
  पूर्ण।
- URL-mode एलिसिटेशन से गोपनीय जानकारी प्राप्त करें: सटीक गंतव्य दिखाएँ, सहमति
  माँगें, कभी पहले से प्राप्त न करें, और परिणाम के लिए मूल अनुरोध का पुनः प्रयास करें।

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
Java में केवल URL-mode क्लाइंट है; देखें
[समानता अभ्यास (Java)](#parity-exercise-java)। Rust यहाँ लागू नहीं किया गया है;
इसकी अनुपस्थिति SDK की सुविधा-सीमा का प्रमाण नहीं है।

## विनिमय चलाएँ और देखें

अपनी भाषा की README का पालन करें। डिफ़ॉल्ट रूप से क्लाइंट एक वास्तविक STDIO सर्वर शुरू करता है।
HTTP के लिए, सर्वर को इसके साथ शुरू करें `--http`, फिर क्लाइंट को दें
`--url http://127.0.0.1:8018/mcp` ।

| चरण | वास्तविक व्यवहार |
| --- | --- |
| इनपुट से पहले | क्लाइंट कॉल करता है `preview_note` इसके साथ `topic: "MCP"` और फ़ॉर्म-एलिसिटेशन क्षमता मेटाडेटा। |
| इनपुट आवश्यक | सर्वर उस अनुरोध को पूरा करता है, जिसमें `resultType: "input_required"`, एक `style` इनपुट अनुरोध जिसका method है `elicitation/create`, और सुरक्षित पुनःप्रवर्तन स्थिति शामिल है। |
| उपयोगकर्ता का निर्णय | क्लाइंट पूछता है कि `brief`, `detailed`, `decline`, या `cancel`। अपरिचित इनपुट स्वीकृति नहीं है। सर्वर से क्लाइंट को कोई अनुरोध नहीं भेजा जाता। |
| पुनः प्रयास | क्लाइंट उसी टूल को समान तर्कों, नई JSON-RPC ID, सटीक `requestState`, और `inputResponses.style`के साथ कॉल करता है। सभी आवश्यक मेटाडेटा फिर से भेजे जाते हैं। |
| समापन | सर्वर स्थिति और उत्तर को सत्यापित करता है, फिर लौटाता है `resultType: "complete"`। स्वीकार करने पर `brief` प्राप्त होता है `brief note about MCP`; अस्वीकार/या रद्द करने पर बिना नोट वाला त्रुटि परिणाम मिलता है। |

Python और TypeScript दोनों कॉल स्पष्ट रूप से दिखाते हैं। C# अपने SDK के
एलिसिटेशन हैंडलर और स्वचालित पुनः प्रयास का उपयोग करता है; वायर परीक्षण इसकी नई ID,
अपरिवर्तित स्थिति, तर्क और इनपुट उत्तर की पुष्टि करते हैं, उन्हें मानकर नहीं चलते।

उस क्षमता के बिना फ़ॉर्म इनपुट माँगने पर यह लौटता है `-32021`। Python और C#
हर टूल कॉल पर इसकी स्पष्ट जाँच करते हैं। TypeScript का एलिसिटेशन हेल्पर
इनपुट अनुरोध लौटाते समय इसकी जाँच करता है, जिसमें अनुपलब्ध उत्तर के बाद फिर से पूछना भी शामिल है।
पहले से पूर्ण पूर्वावलोकन लौटाने के लिए एलिसिटेशन आवश्यक नहीं है। तीनों
SDK क्लाइंट अपने पुनः प्रयासों में भी फ़ॉर्म क्षमता की घोषणा करते रहते हैं।

### जाँचें `resultType` कार्रवाई करने से पहले

यह [मूल प्रोटोकॉल](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
परिणामों के लिए तीन नियम तय करता है:

- किसी परिणाम में **अनिवार्य रूप से** शामिल होना चाहिए `resultType`। 2026-07-28 संशोधन वाला कोई सर्वर
  इसे छोड़े तो उसने अमान्य परिणाम भेजा है।
- ऐसा `resultType` मान जिसे क्लाइंट पहचानता नहीं है **अनिवार्य रूप से** अमान्य माना जाना चाहिए। समर्थित समुच्चय में मूल मान,
  और `complete` शामिल हैं
  `input_required`, साथ ही
  क्षमताओं के माध्यम से घोषित एक्सटेंशन के मान। यह क्लाइंट कोई क्षमता घोषित नहीं करता।
- क्लाइंटों को **अनिवार्य रूप से** अनुपस्थित `resultType` को `complete` केवल
  पहले के प्रोटोकॉल संशोधनों वाले सर्वरों के साथ पिछली संगतता के लिए मानना चाहिए, जो
  यह फ़ील्ड नहीं भेजते।

Python SDK, 2026-07-28 `resultType` कनेक्शन पर बिना
टूल परिणाम को अस्वीकार करता है, लेकिन `"mystery"`जैसी अज्ञात स्ट्रिंग स्वीकार कर लेता है। Python
क्लाइंट इस कमी को एक छोटे `known()` जाँच से दूर करते हैं, जो परिणाम छापने के बजाय
त्रुटि उठाती है। `test_result_type.py` यह दोनों मामलों की पुष्टि
वास्तविक सर्वर के विरुद्ध करता है।

## पुनःप्रवर्तन स्थिति सुरक्षित रखें

> [!WARNING]
> HTTP मोड में सार्वजनिक शिक्षण पहचानें `Bearer local-alice` और
> `Bearer local-bob`का उपयोग किया जाता है। ये उत्पादन प्रमाणीकरण नहीं हैं: कोई अन्य स्थानीय
> उपयोगकर्ता इनमें से किसी की भी नकल कर सकता है। लिसनर loopback से बाइंड होते हैं, Host को सीमित करते हैं,
> और ब्राउज़र Origin हेडर अस्वीकार करते हैं। इन्हें सार्वजनिक न करें या टनल न करें।

सर्वर इस स्थानीय सीमा पर पहचान निर्धारित करता है, कभी भी `clientInfo`
या टूल तर्क से नहीं। STDIO में प्रक्रिया सीमा का उपयोग होता है और `local-process`.
उत्पादन डिप्लॉयमेंट के लिए स्वतंत्र रूप से सत्यापित क्रेडेंशियल और प्रति-कॉल
प्राधिकरण आवश्यक हैं।

| कार्यान्वयन | स्थिति सुरक्षा |
| --- | --- |
| Python | `RequestStateSecurity` यादृच्छिक प्रक्रिया-स्थानीय कुंजी, समय-सीमा, SDK अनुरोध बाइंडिंग और कॉलकर्ता-बाइंडिंग कॉलबैक के साथ। |
| TypeScript | `createRequestStateCodec` यादृच्छिक कुंजी और समय-सीमा के साथ; हस्ताक्षरित method/कॉलकर्ता बाइंडिंग और सुरक्षित टूल/topic मान, जिनकी पुनः प्रयास पर जाँच होती है। टोकन पर हस्ताक्षर किए जाते हैं, **एन्क्रिप्ट नहीं किया जाता**. |
| C# | ASP.NET Core की अल्पकालिक, समय-सीमित डेटा सुरक्षा; सुरक्षित कॉलकर्ता, method, tool और topic की पुनः प्रयास पर जाँच। उपयोगकर्ता की प्रोफ़ाइल में कोई कुंजी नहीं लिखी जाती। |

स्थिति दस मिनट बाद समाप्त हो जाती है। परीक्षण `SAMPLE_STATE_TTL_SECONDS=1` को
पर सेट करते हैं, ताकि लंबा इंतज़ार किए बिना समय-सीमा समाप्त होने की जाँच हो सके। सभी कार्यान्वयन अपनी कुंजियाँ
पुनःआरंभ पर खो देते हैं। वास्तविक बहु-इंस्टेंस डिप्लॉयमेंट के लिए सुरक्षित रूप से साझा की गई कुंजियाँ और
एक सुसंगत पहचान सीमा आवश्यक है।

टोकन को क्लाइंटों के लिए अपारदर्शी रखें और उनमें गोपनीय जानकारी न रखें। अखंडता और
समय-सीमा से टोकन एक-बार-उपयोग वाला नहीं बनता। परीक्षण जानबूझकर एक वैध
पुनःप्रवर्तन को दोहराता है और वही हानिरहित पूर्वावलोकन प्राप्त करता है। कोई परिवर्तनीय टूल
टिकाऊ कॉलकर्ता-बद्ध idempotency या लेनदेनात्मक nonce उपभोग माँगेगा।
इनपुट सत्यापन और उपयोगकर्ता की सहमति, प्राधिकरण का विकल्प नहीं हैं।

## व्यवहार की पुष्टि करें

हर भाषा अपने वास्तविक SDK सर्वर के विरुद्ध वही पाँच परीक्षण चलाती है। इनमें
दोनों ट्रांसपोर्ट, वास्तविक SDK क्लाइंट, घोषित क्षमताएँ, स्वीकार/अस्वीकार/
रद्द, अमान्य शैलियाँ, अनुपलब्ध उत्तर, छेड़छाड़, कॉलकर्ता/topic में बदलाव,
समय-सीमा और सुरक्षित पुनःचालन शामिल हैं। फ़ॉरवर्डिंग HTTP रिकॉर्डर, SDK क्लाइंट की
नई पुनः प्रयास ID और सटीक स्थिति प्रतिध्वनि की जाँच करता है। परीक्षण नियत उत्तर केवल
परीक्षण द्वारा शुरू किए गए क्लाइंट को देते हैं; सामान्य क्लाइंट उपयोगकर्ता के चयन की प्रतीक्षा करता है।

हर सर्वर खोजने और सूचीबद्ध करने के लिए आधुनिक मोड में Inspector 2.18.0 का उपयोग करें `preview_note`.
दर्ज Inspector 2.17.0 जाँच में **टूल खोज**, शामिल थी, इंटरैक्टिव MRTR
समापन नहीं; संपूर्ण इनपुट विनिमय के लिए SDK क्लाइंट या परीक्षणों का उपयोग करें।

HTTP परीक्षण तभी शुरू होते हैं जब सर्वर किसी वास्तविक `server/discover`
अनुरोध का उत्तर दे देता है। साझा `readiness.py` हेल्पर 20
सेकंड तक बैकऑफ़ के साथ पुनः प्रयास करता है, फिर अंतिम त्रुटि के साथ विफल हो जाता है, ताकि धीमी मशीन से
गलत विफलता न हो। सर्वर URL छापने से पहले सुनना भी शुरू कर देते हैं।

## क्रेडेंशियल उजागर किए बिना ब्राउज़र में पूछें

फ़ॉर्म ऐसा है जैसे रिसेप्शनिस्ट के सवाल का ज़ोर से जवाब देना: रिसेप्शनिस्ट
आपका जवाब सुनता है और आगे पहुँचा देता है। URL मोड ऐसा है जैसे रिसेप्शनिस्ट आपको
बैंक के एक निजी बूथ की ओर इशारा करे। आप बूथ में अपना PIN टाइप करते हैं,
और रिसेप्शनिस्ट उसे कभी नहीं सुनता। लौटने पर
रिसेप्शनिस्ट बैंक से फिर पूछता है, और बैंक बताता है कि आपने काम पूरा किया या नहीं।

इस लैब में रिसेप्शनिस्ट MCP क्लाइंट है, बूथ वह छोटा पेज है जिसे
सर्वर होस्ट करता है `127.0.0.1`पर, और फिर से पूछना मूल टूल कॉल का पुनः प्रयास है।
यह `demo_forecast` टूल को मनगढ़ंत पूर्वानुमान लौटाने से पहले एक मनगढ़ंत API key
चाहिए। यह key क्लाइंट, उसके लॉग या किसी मॉडल तक नहीं पहुँचती।
यह भाग केवल Python में लागू किया गया है।

### फ़ॉर्म मोड या URL मोड चुनें

| | फ़ॉर्म मोड (`preview_note`) | URL मोड (`demo_forecast`) |
| --- | --- | --- |
| सर्वर भेजता है | `mode: "form"`, `message`, और `requestedSchema` | `mode: "url"`, `message`, और `url`; कोई फ़ील्ड नहीं |
| व्यक्ति उत्तर देता है | क्लाइंट के अपने UI में | सर्वर के पेज पर, ब्राउज़र में |
| क्लाइंट लौटाता है | `accept` इसके साथ `content`, `decline`, या `cancel` | `accept` (केवल सहमति), `decline`, या `cancel`; कोई सामग्री नहीं |
| उत्तर कौन देखता है | क्लाइंट, फिर सर्वर | केवल सर्वर |
| इसका उपयोग करें | गैर-संवेदनशील विकल्पों के लिए, जैसे नोट की शैली | पासवर्ड, API key, access token, भुगतान क्रेडेंशियल |
| क्लाइंट की सहमति | `elicitation.form` (एक खाली `elicitation` ऑब्जेक्ट का अर्थ भी फ़ॉर्म ही है) | `elicitation.url` |

> [!IMPORTANT]
> सर्वरों को **कदापि नहीं** पासवर्ड, API key, access
> token या भुगतान क्रेडेंशियल माँगने के लिए फ़ॉर्म मोड का उपयोग करना चाहिए, और उन्हें **अनिवार्य रूप से** इनके लिए URL मोड का उपयोग करना चाहिए
> ([एलिसिटेशन: उपयोगकर्ता इंटरैक्शन मॉडल](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> डेमो के लिए भी फ़ॉर्म में पासवर्ड फ़ील्ड कभी न जोड़ें।

### विनिमय का क्रम देखें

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
   इसके बिना `url`, सर्वर त्रुटि लौटाता है `-32021` के साथ
   `data.requiredCapabilities` और कोई लिंक नहीं बनाता। फ़ॉर्म का विकल्प नहीं है,
   क्योंकि गोपनीय जानकारी के लिए फ़ॉर्म मोड का उपयोग नहीं किया जा सकता। Python SDK दोनों मोड की घोषणा करता है
   जब भी आप कोई भी `elicitation_callback`देते हैं, इसलिए `url_client.py` उन फ़ॉर्म अनुरोधों को रद्द करता है
   जिन्हें वह दिखा नहीं सकता।
2. **गोपनीय रूप से संबद्ध करें.** लिंक के अंत में 32-अक्षरों वाली यादृच्छिक ID होती है। इसमें
   कोई उपयोगकर्ता नाम, शहर या key नहीं होती। सर्वर स्वामी और समाप्ति-समय को अपनी
   मेमोरी में रखता है और वही ID `requestState`में रखता है, जिसे `MCPServer` सील करता है, ताकि
   क्लाइंट उसे पढ़ या बदल न सके।
3. **सहमति माँगें.** क्लाइंट दिखाता है कि कौन-सा सर्वर पूछ रहा है, कारण,
   पूरा URL और हाइलाइट किया हुआ होस्ट, साथ ही Punycode, पाठ
   से पहले, `@`और HTTPS-रहित पेजों के लिए चेतावनियाँ। केवल `open` ब्राउज़र खोलता है; कोई अन्य
   उत्तर रद्द करना है। क्लाइंट URL या उसका मेटाडेटा कभी प्राप्त नहीं करता।
4. **अलग माध्यम से पूरा करें.** पेज key केवल उसी व्यक्ति से स्वीकार करता है
   जिसने अनुरोध शुरू किया था, केवल अपने origin से, और केवल एक बार।
5. **नतीजे के लिए पुनः प्रयास करें.** `accept` का अर्थ है “मैंने सहमति दी,” न कि “मैंने पूरा कर लिया।”
   क्लाइंट मूल `tools/call` को नई JSON-RPC ID,
   समान तर्क, सटीक `requestState`और `inputResponses.connect`.
   के साथ फिर से कॉल करता है। सर्वर अपने स्टोर की जाँच करता है। यदि पेज पूरा नहीं हुआ है, तो सर्वर
   एक और `input_required` उसी लिंक के साथ लौटाता है, और क्लाइंट
   दोबारा सहमति नहीं माँगता
   ([URL-mode अनुरोध](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

संशोधन 2026-07-28 में हटाया गया `notifications/elicitation/complete` और
`elicitationId` फ़ील्ड। क्लाइंट मूल अनुरोध का पुनः प्रयास करके परिणाम जानता है, और जिन सर्वरों को पुनः प्रयासों को संबद्ध करना होता है वे अपनी पहचान
अपने अनुरोध में रखते हैं
`requestState` ([चेंजलॉग आइटम 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
समापन सूचना की प्रतीक्षा न करें।

### URL-मोड लैब चलाएँ

में `solution/python`, Python समाधान से
[Python समाधान](solution/python/README.md) सक्रिय होने पर:

```powershell
python -W error url_client.py
```

टाइप करें `open`. आपका डिफ़ॉल्ट ब्राउज़र पेज खोलता है। इस रूप में साइन इन करें `local-process`,
कोई मनगढ़ंत कुंजी दर्ज करें, जैसे `demo-key-12345` (8-64 अक्षर, अंक, हाइफ़न या
अंडरस्कोर), और चुनें **कनेक्ट**. टर्मिनल पर लौटें और Enter दबाएँ।
हर रन में पोर्ट और लिंक ID अलग होते हैं:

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

यदि आप पूरा होने से पहले Enter दबाते हैं, तो आपको दूसरी
`input_required` पंक्ति और `The server says the browser step isn't finished yet.`
दोबारा चलाएँ और टाइप करें `decline` स्पष्ट गैर-सफलता देखने के लिए:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

उपयोग करें `--no-browser` ब्राउज़र खोलने के बजाय URL प्रिंट करने के लिए। HTTP के लिए,
चलाएँ `python -W error url_server.py --http` एक टर्मिनल में और
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` दूसरे में।
क्लाइंट भेजता है `Bearer local-alice`, इसलिए पेज पर इस रूप में साइन इन करें `local-alice`.
ये प्रशिक्षण साइन-इन सार्वजनिक हैं; वास्तविक पेज अपना साइन-इन उपयोग करता है, जैसे
OpenID Connect सत्र।

### लैब सुरक्षा नियमों को कैसे पूरा करती है

सभी नियम
[elicitation पेज से आते हैं](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
जब तक अन्यथा उल्लेख न हो।

| नियम | अनिवार्यता | इस लैब में |
| --- | --- | --- |
| दिखाएँ कि जानकारी का अनुरोध कौन-सा सर्वर कर रहा है | क्लाइंट **अनिवार्य** | प्रॉम्प्ट में सर्वर और उसका ट्रांसपोर्ट बताया जाता है। |
| अस्वीकार और रद्द करने के स्पष्ट विकल्प दें | क्लाइंट **अनिवार्य** | `decline` और `cancel` प्रॉम्प्ट पर; `cancel` प्रतीक्षा करते समय। |
| URL या उसके मेटाडेटा को पहले से फ़ेच न करें | क्लाइंट **निषिद्ध** | क्लाइंट कभी पेज से कनेक्ट नहीं करता; परीक्षण हर पेज अनुरोध गिनते हैं। |
| स्पष्ट सहमति के बिना URL न खोलें | क्लाइंट **निषिद्ध** | केवल `open` ब्राउज़र शुरू करता है। |
| सहमति से पहले पूरा URL दिखाएँ | क्लाइंट **अनिवार्य** | `Full URL:` पंक्ति, गैर-ASCII वर्ण एस्केप किए हुए। |
| डोमेन हाइलाइट करें; Punycode के बारे में चेतावनी दें | क्लाइंट **चाहिए** | `Destination: >>> host <<<` और चेतावनियाँ। |
| URL ऐसे खोलें कि क्लाइंट और मॉडल सामग्री या इनपुट न देख सकें | क्लाइंट **अनिवार्य** | सिस्टम ब्राउज़र इसे खोलता है; क्लाइंट पेज कभी नहीं पढ़ता। |
| URL में कोई अंतिम-उपयोगकर्ता डेटा या पूर्व-प्रमाणित पहुँच नहीं | सर्वर **निषिद्ध** | लिंक में केवल यादृच्छिक ID होती है; पेज को फिर भी साइन-इन चाहिए। |
| जो उपयोगकर्ता चरण पूरा करता है, वही इसे शुरू करता है | सर्वर **अनिवार्य** | पेज का साइन-इन लिंक बनाने वाले कॉलर से मेल खाना चाहिए। |
| एलिसिटेशन को क्लाइंट और उपयोगकर्ता की पहचान से बाँधें | सर्वर **अनिवार्य** | लिंक और सीलबंद `requestState` कॉलर से बँधे हैं। |
| क्रेडेंशियल क्लाइंट से होकर नहीं जाते; सर्वर उन्हें क्लाइंट को नहीं भेजता | **अनिवार्य** ([OAuth फ़्लो अनुभाग](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | टूल परिणाम केवल यह कहता है कि कुंजी सर्वर पर ही रही। |
| अस्वीकार और रद्द करना संभालें | सर्वर **अनिवार्य** | सर्वर लिंक को हटाता है और त्रुटि परिणाम लौटाता है। |
| विकास के बाहर HTTPS उपयोग करें | सर्वर **चाहिए** | Loopback HTTP केवल इस लैब के लिए है। |

ये विकल्प अभ्यास हैं, प्रोटोकॉल नियम नहीं: हर लिंक एक बार काम करता है और
दस मिनट बाद अनुरोध की स्थिति के साथ समाप्त हो जाता है, और पेज जाँचता है `Host`
और `Origin` और भेजता है `no-store` और एक प्रतिबंधात्मक Content Security Policy।
URL मोड तृतीय-पक्ष सेवा से जुड़ता है; यह MCP सर्वर में साइन-इन नहीं है।
सर्वर **निषिद्ध** उपयोगकर्ताओं को स्वयं अधिकृत करने के लिए URL मोड पर निर्भर न हों।

### URL मोड सत्यापित करें

में `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

अपेक्षा करें `Ran 27 tests` और `OK`. परीक्षण, इंजेक्ट किए गए कॉलबैक के माध्यम से व्यक्ति की ओर से उत्तर देते हैं
और स्थानीय HTTP क्लाइंट से ब्राउज़र की भूमिका निभाते हैं, इसलिए कोई वास्तविक ब्राउज़र
नहीं खुलता।

| क्या प्रमाणित हुआ | में परीक्षण `test_url_mode.py` जब तक अन्यथा उल्लेख न हो |
| --- | --- |
| स्थानीय सहमति | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| सटीक गंतव्य और सहमति | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| कोई प्रीफ़ेच नहीं | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| अपारदर्शी सहसंबंध | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| गोपनीय जानकारी क्लाइंट से दूर रहती है | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| परिणाम के लिए पुनः प्रयास; कोई `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| फ़ॉर्म बनाम URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| अस्वीकार स्पष्ट गैर-सफलता है | `test_decline_discards_the_link_and_a_replay_starts_over` |
| वही उपयोगकर्ता शुरू और पूरा करता है | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| अज्ञात `resultType` अमान्य है | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### समतुल्यता अभ्यास (Java)

URL-मोड क्लाइंट को Java SDK के आधुनिक API पर पोर्ट करें
(`io.modelcontextprotocol.modern`). पूरा किया हुआ उत्तर यहाँ है
[Java URL-मोड क्लाइंट](solution/java/README.md). यह केवल क्लाइंट है; यह बात करता है
Python से `url_server.py`.

1. विज्ञापित करें `elicitation.url` प्रत्येक अनुरोध की क्लाइंट क्षमताओं में।
2. जब कोई टूल लौटाता है `input_required` URL-मोड अनुरोध के साथ, प्रिंट करें
   सर्वर का नाम, पूरा URL और होस्ट, फिर पढ़ें `open`, `decline`, या
   `cancel`.
3. URL तभी खोलें जब `open`, के साथ `java.awt.Desktop.browse` या इसे
   प्रिंट करें। क्लाइंट से इसे कोई HTTP अनुरोध न भेजें।
4. मूल को पुनः प्रयास करें `tools/call` नई अनुरोध ID, समान
   तर्कों, सटीक `requestState`और `inputResponses.connect`.
5. किसी भी `resultType` के अलावा `complete` या `input_required`.
6. इसे इंगित करें `url_server.py --http` और जाँचें कि यह वही
   `complete:` और `error: decline:` पंक्तियाँ प्रिंट करता है जो Python क्लाइंट करता है।

पूरे किए हुए उत्तर में 4 JUnit परीक्षण हैं, और `parity_check.py` 6 परिदृश्य चलाता है
जो Java और Python ट्रांसक्रिप्ट की पंक्ति-दर-पंक्ति तुलना करते हैं। एक कमी बाकी है:
Java SDK 2.2.0 ऐसा परिणाम स्वीकार करता है जिसमें `resultType` नहीं है `complete`, यहाँ तक कि
2026-07-28 सर्वर से भी, और एक समतुल्यता परीक्षण इसे दर्ज करता है। वास्तविक ब्राउज़र खोलना
**अप्रमाणित है**; स्वचालित जाँचें उपयोग करती हैं `--no-browser`.

## यह किसका स्थान लेता है

Elicitation वर्तमान
[MRTR पैटर्न का उपयोग करता है](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
यह deprecated Sampling या Roots payloads को अनुशंसित API में नहीं बदलता।
मॉडल जनरेशन के लिए मौजूदा
[प्रत्यक्ष-प्रदाता क्लाइंट](../03-llm-client/README.md) या
[सीधे मॉडल कॉल करें (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
संदर्भ के लिए, उपयोग करें [अनुमोदित दस्तावेज़ तर्क](../17-stateless-core/README.md).
देखें [जहाँ पाठ 3.14 में स्थानांतरित हुआ](../14-sampling/README.md) और
[deprecated registry](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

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
- URL मोड इंस्टॉल किए गए `mcp==2.3.0` टाइप `ElicitRequestURLParams` और
  `InputRequiredResult` (`mcp_types/_types.py`). क्लाइंट क्षमता आती है
  से `ClientSession` (`mcp/client/session.py`), जो फ़ॉर्म और URL
  मोड को साथ घोषित करता है, जब भी कोई `elicitation_callback` सेट हो।
- विनिर्देश: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [बहु-राउंड-ट्रिप अनुरोध (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  और [परिवर्तन-लॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

दर्ज किए गए रन और सीमाएँ यहाँ हैं [माइग्रेशन रिपोर्ट](../../working/mcp-2026-07-28-migration.md).
पर लौटें [मॉड्यूल सीखने का पथ](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
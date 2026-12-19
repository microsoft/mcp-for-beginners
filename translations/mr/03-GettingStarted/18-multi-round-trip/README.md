# अनेक फेऱ्यांतील वापरकर्ता इनपुट

या धड्याचे लक्ष्य आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

मूळ टूल विनंती
उघडी न ठेवता वापरकर्त्याला टिपेची शैली निवडण्यास सांगा. सर्व्हर परत करतो `input_required`; क्लायंट निर्णय घेतो आणि
नवीन विनंती ID सह पुन्हा प्रयत्न करतो. हे टूल केवळ मजकूराचे पूर्वावलोकन दाखवते: ते
मॉडेलला कॉल करत नाही, फाइल सेव्ह करत नाही किंवा वास्तविक जगात कोणतीही कृती करत नाही.

## अध्ययनाची उद्दिष्टे

- प्रत्येक विनंतीच्या क्लायंट क्षमतांमध्ये फॉर्म एलिसिटेशनची जाहिरात करा.
- ओळखा `input_required`, `inputRequests`, आणि संरक्षित `requestState`.
- स्थिती अपरिवर्तित ठेवून परत पाठवा `inputResponses` आणि नवीन JSON-RPC ID सह.
- स्वीकार, नकार, रद्द करणे, चुकीची उत्तरे आणि कालबाह्य स्थिती हाताळा.
- पुन्हा प्ले होण्यापासून प्रतिबंध करण्याचा दावा न करता किंवा वापरकर्त्याच्या इनपुटला अधिकृतता
  समजण्याऐवजी, पुढील कृतीला कॉल करणारा आणि युक्तिवाद यांच्याशी बांधा.
- असा `resultType` तुमच्या क्लायंटला ओळखता येत नाही तो
  पूर्ण झाला आहे असे समजण्याऐवजी नाकारा.
- URL-मोड एलिसिटेशन वापरून गुपित मिळवा: अचूक गंतव्य दाखवा, संमती
  विचारा, कधीही आधीच फेच करू नका आणि परिणामासाठी मूळ विनंतीचा पुन्हा प्रयत्न करा.

## पूर्वतयारी

पूर्ण करा [क्लायंटचा धडा](../02-client/README.md) आणि
[स्टेटलेस विनंत्या](../17-stateless-core/README.md). अंमलबजावणी निवडा:

| भाषा | रनटाइम | पिन केलेला SDK | सूचना |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python उपाय](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0; Node adapter 2.1.2 | [TypeScript उपाय](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` आणि ASP.NET Core integration 2.4.1 | [C# उपाय](solution/dotnet/README.md) |

क्लाउड संसाधने किंवा मॉडेलची प्रमाणपत्रे आवश्यक नाहीत. या रेपॉझिटरीची
लक्ष्यित आवृत्ती-पिन आहेत, समर्थन देणाऱ्या सर्वात जुन्या आवृत्त्या नव्हेत; पहा
[समर्थन-किमान आवृत्त्यांचा तक्ता](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java मध्ये केवळ URL-मोड क्लायंट आहे; पहा
[समतुल्यता सराव (Java)](#parity-exercise-java). Rust येथे अंमलात आणलेले नाही;
त्याची अनुपस्थिती SDK वैशिष्ट्याच्या मर्यादेचा पुरावा नाही.

## विनिमय चालवा आणि निरीक्षण करा

तुमच्या भाषेची README अनुसरा. डीफॉल्टनुसार क्लायंट प्रत्यक्ष STDIO सर्व्हर सुरू करतो.
HTTP साठी, सर्व्हर यासह सुरू करा `--http`, नंतर क्लायंटला पास करा.
`--url http://127.0.0.1:8018/mcp` क्लायंटला.

| टप्पा | प्रत्यक्ष वर्तन |
| --- | --- |
| इनपुटपूर्वी | क्लायंट कॉल करतो `preview_note` यासह `topic: "MCP"` आणि फॉर्म-एलिसिटेशन क्षमता मेटाडेटा. |
| इनपुट आवश्यक | सर्व्हर ती विनंती पूर्ण करतो `resultType: "input_required"`, एक `style` इनपुट विनंती, ज्याची पद्धत आहे `elicitation/create`, आणि संरक्षित पुढील-चरण स्थिती. |
| वापरकर्त्याचा निर्णय | क्लायंट विचारतो `brief`, `detailed`, `decline`, किंवा `cancel`. न ओळखलेले इनपुट म्हणजे मंजुरी नव्हे. सर्व्हरकडून क्लायंटला कोणतीही विनंती पुश केली जात नाही. |
| पुन्हा प्रयत्न | क्लायंट त्याच युक्तिवादांसह त्याच टूलला कॉल करतो, नवीन JSON-RPC ID, अचूक `requestState`आणि `inputResponses.style`सह. सर्व आवश्यक मेटाडेटा पुन्हा पाठवला जातो. |
| पूर्णता | सर्व्हर स्थिती आणि उत्तराची पडताळणी करून परत करतो `resultType: "complete"`. स्वीकारल्यास `brief` परिणाम मिळतो `brief note about MCP`; नकार/रद्द केल्यास टिपेशिवाय त्रुटी परिणाम मिळतो. |

Python आणि TypeScript दोन कॉल स्पष्टपणे दाखवतात. C# त्याच्या SDK चा
एलिसिटेशन हँडलर आणि स्वयंचलित पुनःप्रयत्न वापरतो; वायर चाचण्या नवीन ID,
अपरिवर्तित स्थिती, युक्तिवाद आणि इनपुट प्रतिसादाची पडताळणी करतात; ते गृहीत धरत नाहीत.

त्या क्षमतेशिवाय फॉर्म इनपुटची विनंती केल्यास परत येते `-32021`. Python आणि C#
प्रत्येक टूल कॉलवर स्पष्टपणे त्याची तपासणी करतात. TypeScript चा एलिसिटेशन सहाय्यक
इनपुट विनंती परत करताना, उत्तर न मिळाल्यानंतर पुन्हा विचारतानाही, तपासतो.
आधीच पूर्ण झालेल्या पूर्वावलोकनासाठी एलिसिटेशन आवश्यक नाही. तिन्ही
SDK क्लायंट पुन्हा प्रयत्न करतानाही फॉर्म क्षमतेची जाहिरात सुरू ठेवतात.

### तपासा `resultType` कृती करण्यापूर्वी

मूलभूत [प्रोटोकॉल](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
परिणामांसाठी तीन नियम ठरवतो:

- परिणामात **अवश्य** समाविष्ट असले पाहिजे `resultType`. 2026-07-28 पुनरावृत्तीवरील असा सर्व्हर
  जो हे वगळतो, त्याने अवैध परिणाम पाठवला आहे.
- असे `resultType` मूल्य जे क्लायंटला ओळखता येत नाही **अवश्य** अवैध मानले पाहिजे. समर्थित संचात मुख्य मूल्ये,
  आणि `complete` यांचा समावेश आहे
  `input_required`, तसेच
  क्षमतांद्वारे जाहीर केलेल्या विस्तारांतील मूल्ये. हा क्लायंट काहीही जाहीर करत नाही.
- क्लायंटनी **अवश्य** अनुपस्थित `resultType` याला `complete` फक्त
  आधीच्या प्रोटोकॉल पुनरावृत्त्यांवरील सर्व्हरशी मागील आवृत्त्यांशी सुसंगतता राखण्यासाठी मानले पाहिजे; असे सर्व्हर
  हे फील्ड पाठवत नाहीत.

Python SDK शिवाय टूल परिणाम नाकारतो `resultType` 2026-07-28 कनेक्शनवर
. पण तो अज्ञात स्ट्रिंग स्वीकारतो, उदाहरणार्थ `"mystery"`. Python
क्लायंट ही उणीव एका छोट्या `known()` तपासणीने भरून काढतात, जी परिणाम छापण्याऐवजी
त्रुटी निर्माण करते. `test_result_type.py` प्रत्यक्ष सर्व्हरविरुद्ध दोन्ही प्रकरणे सिद्ध करते.
प्रत्यक्ष सर्व्हरविरुद्ध दोन्ही प्रकरणे सिद्ध करते.

## पुढील-चरण स्थिती सुरक्षित ठेवा

> [!WARNING]
> HTTP मोडमध्ये सार्वजनिक प्रात्यक्षिक ओळखी वापरल्या जातात `Bearer local-alice` आणि
> `Bearer local-bob`. त्या उत्पादनासाठीची प्रमाणीकरण पद्धत नाहीत: दुसरा स्थानिक
> वापरकर्ता दोघांपैकी कोणाचीही नक्कल करू शकतो. लिसनर loopback ला बांधलेले असतात, Host मर्यादित करतात,
> आणि ब्राउझर Origin हेडर नाकारतात. त्यांना उघडे करू नका किंवा टनेल करू नका.

सर्व्हर या स्थानिक सीमेवर ओळख निश्चित करतो; कधीही `clientInfo`
किंवा टूल युक्तिवादातून नाही. STDIO प्रक्रियेची सीमा वापरतो आणि `local-process`.
उत्पादनात वापरण्यासाठी स्वतंत्रपणे पडताळलेली प्रमाणपत्रे आणि प्रत्येक कॉलसाठी
अधिकृतता आवश्यक आहे.

| अंमलबजावणी | स्थितीचे संरक्षण |
| --- | --- |
| Python | `RequestStateSecurity` यादृच्छिक, प्रक्रियेसाठी स्थानिक की, कालमर्यादा, SDK विनंती-बाइंडिंग आणि कॉलर-बाइंडिंग कॉलबॅकसह. |
| TypeScript | `createRequestStateCodec` यादृच्छिक की आणि कालमर्यादेसह; स्वाक्षरी केलेली पद्धत/कॉलर बाइंडिंग आणि संरक्षित टूल/विषय मूल्ये, ज्यांची पुन्हा प्रयत्न करताना पडताळणी केली जाते. टोकनवर स्वाक्षरी केलेली आहे, **कूटबद्ध केलेली नाही**. |
| C# | ASP.NET Core चे तात्पुरते, कालमर्यादित डेटा संरक्षण; संरक्षित कॉलर, पद्धत, टूल आणि विषयाची पुन्हा प्रयत्न करताना पडताळणी. वापरकर्त्याच्या प्रोफाइलमध्ये कोणत्याही की लिहिल्या जात नाहीत. |

स्थिती दहा मिनिटांनी कालबाह्य होते. चाचण्या `SAMPLE_STATE_TTL_SECONDS=1` यास
सेट करतात, जेणेकरून जास्त वेळ न थांबता कालबाह्यता तपासता येते. सर्व अंमलबजावण्यांमध्ये रीस्टार्टनंतर त्यांच्या की नष्ट होतात. प्रत्यक्ष बहु-इन्स्टन्स तैनातीसाठी सुरक्षितपणे सामायिक केलेल्या की आणि
सुसंगत ओळख-सीमा आवश्यक आहे.
सुसंगत ओळख-सीमा आवश्यक आहे.

टोकन क्लायंटसाठी अपारदर्शक ठेवा आणि त्यात गुपिते ठेवू नका. अखंडता आणि
कालबाह्यता टोकनला एकदाच वापरता येण्याजोगे बनवत नाहीत. चाचणीत मुद्दाम वैध
पुढील-चरणाची पुनरावृत्ती केली जाते आणि तेच निरुपद्रवी पूर्वावलोकन मिळते. बदल करणाऱ्या टूलसाठी
टिकाऊ, कॉलरशी बांधलेली idempotency किंवा व्यवहाराधारित nonce वापर आवश्यक असेल.
इनपुटची पडताळणी आणि वापरकर्त्याची संमती ही अधिकृततेची जागा घेत नाहीत.

## वर्तनाची पडताळणी करा

प्रत्येक भाषा तिच्या प्रत्यक्ष SDK सर्व्हरविरुद्ध त्याच पाच चाचण्या चालवते. त्या
दोन्ही ट्रान्सपोर्ट, प्रत्यक्ष SDK क्लायंट, घोषित क्षमता, स्वीकार/नकार/
रद्द करणे, अवैध शैली, गहाळ उत्तरे, छेडछाड, कॉलर/विषयातील बदल,
कालबाह्यता आणि सुरक्षित पुनर्वापर तपासतात. फॉरवर्ड करणारा HTTP रेकॉर्डर SDK क्लायंटची
नवीन पुनःप्रयत्न ID आणि स्थितीचा अचूक प्रतिध्वनी तपासतो. चाचण्या केवळ
चाचणीने सुरू केलेल्या क्लायंटला निर्धारक उत्तरे देतात; सामान्य क्लायंट वापरकर्त्याच्या निवडीची वाट पाहतो.

प्रत्येक सर्व्हर शोधण्यासाठी आणि यादी दाखवण्यासाठी आधुनिक मोडमध्ये Inspector 2.18.0 वापरा `preview_note`.
नोंदवलेल्या Inspector 2.17.0 तपासणीत **टूल शोध**, झाला होता, परस्परसंवादी MRTR
पूर्णता नव्हे; संपूर्ण इनपुट विनिमयासाठी SDK क्लायंट किंवा चाचण्या वापरा.

HTTP चाचण्या सर्व्हरने प्रत्यक्ष `server/discover`
विनंतीला उत्तर दिल्यावरच सुरू होतात. सामायिक `readiness.py` सहाय्यक 20
सेकंदांपर्यंत विलंबासह पुन्हा प्रयत्न करतो आणि नंतर शेवटच्या त्रुटीसह अयशस्वी होतो, त्यामुळे मंद यंत्रामुळे
चुकीचे अपयश येत नाही. URL छापण्यापूर्वी सर्व्हर ऐकण्यासही सुरुवात करतात.

## प्रमाणपत्रे उघड न करता ब्राउझरमध्ये विचारा

फॉर्म म्हणजे रिसेप्शनिस्टच्या प्रश्नाचे तोंडी उत्तर देण्यासारखे आहे: रिसेप्शनिस्ट
तुमचे उत्तर ऐकतो आणि पुढे पाठवतो. URL मोड म्हणजे रिसेप्शनिस्टने तुम्हाला
बँकेच्या खाजगी कक्षाकडे निर्देश करण्यासारखे आहे. तुम्ही त्या
कक्षात तुमचा PIN टाइप करता आणि रिसेप्शनिस्टला तो कधीच कळत नाही. परतल्यावर,
रिसेप्शनिस्ट पुन्हा बँकेला विचारतो आणि बँक सांगते की तुम्ही पूर्ण केले का.

या प्रयोगशाळेत रिसेप्शनिस्ट म्हणजे MCP क्लायंट, कक्ष म्हणजे सर्व्हरने
होस्ट केलेले छोटे पृष्ठ `127.0.0.1`आणि पुन्हा विचारणे म्हणजे मूळ टूल
कॉलचा पुन्हा प्रयत्न. या `demo_forecast` टूलला बनावट अंदाज परत करण्यापूर्वी बनावट API की
आवश्यक असते. ही की क्लायंट, त्याच्या लॉग किंवा मॉडेलपर्यंत कधीच पोहोचत नाही.
हा भाग केवळ Python मध्ये अंमलात आणला आहे.

### फॉर्म मोड किंवा URL मोड निवडा

| | फॉर्म मोड (`preview_note`) | URL मोड (`demo_forecast`) |
| --- | --- | --- |
| सर्व्हर पाठवतो | `mode: "form"`, `message`, आणि `requestedSchema` | `mode: "url"`, `message`, आणि `url`; कोणतीही फील्ड नाहीत |
| व्यक्ती उत्तर देते | क्लायंटच्या स्वतःच्या UI मध्ये | ब्राउझरमधील सर्व्हरच्या पृष्ठावर |
| क्लायंट परत पाठवतो | `accept` सह `content`, `decline`, किंवा `cancel` | `accept` (फक्त संमती), `decline`, किंवा `cancel`; कोणताही मजकूर नाही |
| उत्तर कोण पाहतो | क्लायंट, नंतर सर्व्हर | फक्त सर्व्हर |
| यासाठी वापरा | गुपित नसलेले पर्याय, उदाहरणार्थ टिपेची शैली | पासवर्ड, API की, प्रवेश टोकन, पेमेंटची प्रमाणपत्रे |
| क्लायंटची संमती | `elicitation.form` (रिकामा `elicitation` ऑब्जेक्ट म्हणजे फॉर्म मोडही) | `elicitation.url` |

> [!IMPORTANT]
> सर्व्हरनी **करू नये** पासवर्ड, API की, प्रवेश
> टोकन किंवा पेमेंटची प्रमाणपत्रे मागण्यासाठी फॉर्म मोड वापरू नये; आणि त्यांनी **अवश्य** त्यांसाठी URL मोड वापरला पाहिजे
> ([एलिसिटेशन: वापरकर्ता संवादाचे मॉडेल](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> प्रात्यक्षिकासाठीसुद्धा फॉर्ममध्ये पासवर्ड फील्ड कधीही जोडू नका.

### विनिमयाच्या टप्प्यांचे अनुसरण करा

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

1. **संमती द्या.** क्लायंट घोषित करतो
   `{"elicitation": {"form": {}, "url": {}}}` प्रत्येक विनंतीच्या
   `_meta["io.modelcontextprotocol/clientCapabilities"]`मध्ये. सर्व्हरनी **करू नये**
   क्लायंट समर्थित करत नाही असा मोड पाठवू नये
   ([क्षमता](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   शिवाय `url`, सर्व्हर त्रुटी परत करतो `-32021` आणि
   `data.requiredCapabilities` कोणतीही लिंक तयार करत नाही. फॉर्मचा पर्याय वापरला जात नाही,
   कारण गुपितासाठी फॉर्म मोड वापरता येत नाही. Python SDK तुम्ही कोणतेही
   पास करता तेव्हा दोन्ही मोडची जाहिरात करतो `elicitation_callback`, त्यामुळे `url_client.py` रद्द करतो
   तो रेंडर करत नसलेल्या फॉर्म विनंत्या.
2. **अपारदर्शक पद्धतीने परस्परसंबंध जोडा.** लिंकचा शेवट यादृच्छिक 32-अक्षरी ID ने होतो. त्यात
   वापरकर्त्याचे नाव, शहर किंवा की नसते. सर्व्हर मालक आणि कालबाह्यता स्वतःच्या
   मेमरीत ठेवतो आणि तेच ID `requestState`मध्ये ठेवतो, जे `MCPServer` असे सील करते की
   क्लायंट ते वाचू किंवा बदलू शकत नाही.
3. **संमती विचारा.** क्लायंट कोणता सर्व्हर विचारत आहे, कारण काय आहे,
   संपूर्ण URL आणि ठळक केलेला होस्ट दाखवतो; तसेच Punycode, मजकूर
   आधी `@`आणि HTTPS नसलेल्या पृष्ठांसाठी इशारे दाखवतो. फक्त `open` ब्राउझर उघडते; इतर कोणतेही
   उत्तर म्हणजे रद्द करणे. क्लायंट कधीही URL किंवा त्याचा मेटाडेटा फेच करत नाही.
4. **विनिमयाबाहेर प्रक्रिया पूर्ण करा.** पृष्ठ की स्वीकारते, पण फक्त ती विनंती सुरू करणाऱ्या त्याच व्यक्तीकडून,
   त्याच पृष्ठाच्या origin वरून आणि फक्त एकदाच.
5. **निकालासाठी पुन्हा प्रयत्न करा.** `accept` याचा अर्थ “मी संमती दिली,” असा आहे; “मी पूर्ण केले,” असा नाही.
   क्लायंट मूळ `tools/call` चा नवीन JSON-RPC ID सह पुन्हा प्रयत्न करतो;
   तेच युक्तिवाद, अचूक `requestState`आणि `inputResponses.connect`.
   सर्व्हर स्वतःच्या संग्रहाची तपासणी करतो. पृष्ठावर प्रक्रिया पूर्ण झाली नसेल, तर सर्व्हर
   दुसरे `input_required` त्याच लिंकसह परत करतो आणि क्लायंट
   पुन्हा संमती विचारत नाही
   ([URL मोडच्या विनंत्या](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

2026-07-28 पुनरावृत्तीतून काढले `notifications/elicitation/complete` आणि
`elicitationId` फील्ड. मूळ
विनंतीचा पुन्हा प्रयत्न करून क्लायंट निकाल जाणून घेतो; आणि पुन्हा प्रयत्नांचा परस्परसंबंध जोडण्याची गरज असलेले सर्व्हर स्वतःचा ओळखकर्ता
`requestState` ([बदलनोंद आयटम 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
पूर्णतेच्या सूचनेची वाट पाहू नका.

### URL-मोड प्रयोगशाळा चालवा

मध्ये `solution/python`, Python solution मधील वातावरण सक्रिय असताना
[Python solution](solution/python/README.md) सक्रिय:

```powershell
python -W error url_client.py
```

टाइप करा `open`. तुमचा डीफॉल्ट ब्राउझर पृष्ठ उघडतो. याप्रमाणे साइन इन करा `local-process`,
यांसारखी बनावट की द्या `demo-key-12345` (8-64 अक्षरे, अंक, हायफन किंवा
अंडरस्कोअर), आणि निवडा **कनेक्ट करा**. टर्मिनलवर परत जा आणि Enter दाबा.
प्रत्येक रनमध्ये पोर्ट आणि लिंक ID वेगवेगळे असतात:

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

पूर्ण करण्यापूर्वी Enter दाबल्यास, तुम्हाला दुसरी
`input_required` ओळ आणि `The server says the browser step isn't finished yet.`
पुन्हा चालवा आणि टाइप करा `decline` यशस्वी न झाल्याचे स्पष्टपणे पाहण्यासाठी:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

वापरा `--no-browser` ब्राउझर उघडण्याऐवजी URL छापण्यासाठी. HTTP साठी,
चालवा `python -W error url_server.py --http` एका टर्मिनलमध्ये आणि
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` दुसऱ्या टर्मिनलमध्ये.
क्लायंट पाठवतो `Bearer local-alice`, त्यामुळे पृष्ठावर याप्रमाणे साइन इन करा `local-alice`.
हे शिकवणीसाठीचे साइन-इन सार्वजनिक आहेत; प्रत्यक्ष पृष्ठावर स्वतःची साइन-इन पद्धत असते, जसे की
OpenID Connect सत्र.

### प्रयोगशाळा सुरक्षा नियमांचे पालन कशी करते

सर्व नियम यावरून घेतले आहेत
[elicitation पृष्ठावरून](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
अन्यथा नमूद केले नसल्यास.

| नियम | बंधनकारकता | या प्रयोगशाळेत |
| --- | --- | --- |
| माहितीची विनंती कोणता सर्व्हर करत आहे ते दाखवा | क्लायंट **MUST** | सूचनेत सर्व्हरचे नाव आणि त्याचा ट्रान्सपोर्ट नमूद आहे. |
| नकार देण्याचे आणि रद्द करण्याचे स्पष्ट पर्याय द्या | क्लायंट **MUST** | `decline` आणि `cancel` सूचनेत; `cancel` प्रतीक्षा करताना. |
| URL किंवा त्याचा मेटाडेटा आधीच मिळवू नका | क्लायंट **MUST NOT** | क्लायंट कधीही पृष्ठाशी कनेक्ट होत नाही; चाचण्या प्रत्येक पृष्ठ-विनंती मोजतात. |
| स्पष्ट संमतीशिवाय URL उघडू नका | क्लायंट **MUST NOT** | फक्त `open` ब्राउझर सुरू करते. |
| संमतीपूर्वी संपूर्ण URL दाखवा | क्लायंट **MUST** | `Full URL:` ओळ, ज्यात ASCII-बाहेरील अक्षरे एस्केप केलेली असतात. |
| डोमेन ठळकपणे दाखवा; Punycode बद्दल सावध करा | क्लायंट **SHOULD** | `Destination: >>> host <<<` आणि इशारे. |
| क्लायंट आणि मॉडेलला मजकूर किंवा इनपुट दिसू नये अशा प्रकारे URL उघडा | क्लायंट **MUST** | सिस्टम ब्राउझर ते उघडतो; क्लायंट कधीही पृष्ठ वाचत नाही. |
| URL मध्ये अंतिम-वापरकर्त्याचा डेटा किंवा पूर्व-प्रमाणीकृत प्रवेश नसावा | सर्व्हर **MUST NOT** | लिंकमध्ये फक्त यादृच्छिक ID असतो; पृष्ठासाठी तरीही साइन इन आवश्यक असते. |
| ही पायरी पूर्ण करणारा वापरकर्ता तोच असतो ज्याने ती सुरू केली | सर्व्हर **MUST** | पृष्ठावरील साइन-इन लिंक तयार करणाऱ्या कॉलरशी जुळले पाहिजे. |
| elicitation ला क्लायंट आणि वापरकर्त्याच्या ओळखीशी बांधा | सर्व्हर **MUST** | लिंक आणि सीलबंद `requestState` कॉलरशी बांधलेले असतात. |
| क्रेडेन्शियल्स क्लायंटमधून जात नाहीत; सर्व्हर ती क्लायंटला पाठवत नाही | **MUST** ([OAuth प्रवाह विभाग](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | टूलच्या निकालात फक्त की सर्व्हरवरच राहिल्याचे सांगितले जाते. |
| नकार आणि रद्द करण्याची स्थिती हाताळा | सर्व्हर **MUST** | सर्व्हर लिंक टाकून देतो आणि त्रुटीचा निकाल परत करतो. |
| डेव्हलपमेंटच्या बाहेर HTTPS वापरा | सर्व्हर **SHOULD** | या प्रयोगशाळेसाठीच लूपबॅक HTTP वापरले आहे. |

हे पर्याय सरावासाठी आहेत, प्रोटोकॉलचे नियम नाहीत: प्रत्येक लिंक एकदाच वापरता येते आणि
दहा मिनिटांनंतर विनंतीच्या स्थितीसह कालबाह्य होते; तसेच पृष्ठ तपासते `Host`
आणि `Origin` आणि पाठवते `no-store` आणि प्रतिबंधक Content Security Policy.
URL मोड तृतीय-पक्ष सेवेशी कनेक्ट होतो; तो MCP सर्व्हरवरील साइन-इन नाही.
सर्व्हरनी **MUST NOT** वापरकर्त्यांना स्वतःसाठी अधिकृत ठरवण्यासाठी URL मोडवर अवलंबून राहू नये.

### URL मोडची पडताळणी करा

मध्ये `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

अपेक्षा करा `Ran 27 tests` आणि `OK`. इंजेक्ट केलेल्या कॉलबॅकद्वारे चाचण्या व्यक्तीच्या वतीने उत्तर देतात
आणि स्थानिक HTTP क्लायंटद्वारे ब्राउझरची भूमिका बजावतात, त्यामुळे कोणताही खरा ब्राउझर
उघडत नाही.

| काय सिद्ध झाले | मधील चाचण्या `test_url_mode.py` अन्यथा नमूद केले नसल्यास |
| --- | --- |
| स्थानिक संमती | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| अचूक गंतव्य आणि संमती | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| आधीपासून मिळवणे नाही | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| अपारदर्शक परस्परसंबंध | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| गुपित क्लायंटपासून दूर राहते | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| निकालासाठी पुन्हा प्रयत्न; नाही `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| फॉर्म विरुद्ध URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| नकार म्हणजे स्पष्ट अपयश | `test_decline_discards_the_link_and_a_replay_starts_over` |
| तोच वापरकर्ता सुरू करतो आणि पूर्ण करतो | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| अज्ञात `resultType` अवैध आहे | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### समतुल्यता सराव (Java)

URL-मोड क्लायंट Java SDK च्या आधुनिक API मध्ये रूपांतरित करा
(`io.modelcontextprotocol.modern`). पूर्ण केलेले उत्तर येथे आहे
[Java URL-मोड क्लायंट](solution/java/README.md). हे फक्त क्लायंट आहे; ते संवाद साधते
Python शी `url_server.py`.

1. जाहीर करा `elicitation.url` प्रत्येक विनंतीच्या क्लायंट क्षमतांमध्ये.
2. जेव्हा एखादे टूल परत करते `input_required` URL-मोड विनंतीसह, छापा
   सर्व्हरचे नाव, संपूर्ण URL आणि होस्ट; नंतर वाचा `open`, `decline`, किंवा
   `cancel`.
3. URL फक्त यानंतर उघडा `open`, द्वारे `java.awt.Desktop.browse` किंवा
   ते छापून. क्लायंटकडून त्यावर कोणतीही HTTP विनंती पाठवू नका.
4. मूळ पुन्हा प्रयत्न करा `tools/call` नवीन विनंती ID, तेच
   आर्ग्युमेंट्स, अचूक `requestState`, आणि `inputResponses.connect`.
5. नकार द्या `resultType` याव्यतिरिक्त इतर कोणतेही `complete` किंवा `input_required`.
6. त्याकडे निर्देशित करा `url_server.py --http` आणि तेच छापते का ते तपासा
   `complete:` आणि `error: decline:` Python क्लायंटप्रमाणेच ओळी.

पूर्ण केलेल्या उत्तरात 4 JUnit चाचण्या आहेत, आणि `parity_check.py` 6 प्रसंग चालवते
जे Java आणि Python ट्रान्सक्रिप्टची ओळीनुसार तुलना करतात. एक उणीव अद्याप आहे:
Java SDK 2.2.0 असा निकाल स्वीकारते ज्यात `resultType` नसते `complete`, अगदी
2026-07-28 सर्व्हरकडून आलेला असतानाही, आणि समतुल्यता चाचणी हे नोंदवते. प्रत्यक्ष ब्राउझर उघडण्याची बाब
**अप्रमाणित**; स्वयंचलित तपासण्यांमध्ये वापरतात `--no-browser`.

## याच्या जागी काय वापरले आहे

Elicitation मध्ये सध्याचा वापर होतो
[MRTR पॅटर्न](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
यामुळे कालबाह्य Sampling किंवा Roots पेलोड्स शिफारस केलेल्या API मध्ये रूपांतरित होत नाहीत.
मॉडेल जनरेशनसाठी, विद्यमान वापरा
[थेट-प्रदाता क्लायंट](../03-llm-client/README.md) किंवा
[मॉडेलला थेट कॉल करा (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
संदर्भासाठी, वापरा [अनुमत दस्तऐवज आर्ग्युमेंट्स](../17-stateless-core/README.md).
पहा [जिथे धडा 3.14 हलवला](../14-sampling/README.md) आणि
[कालबाह्य रजिस्ट्री](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## स्रोताचा उगम

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  आणि `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR मार्गदर्शक](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  आणि `packages/server/src/server/requestStateCodec.ts`
  ([स्रोत](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  आणि `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([स्रोत](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL मोड इंस्टॉल केलेले वापरतो `mcp==2.3.0` प्रकार `ElicitRequestURLParams` आणि
  `InputRequiredResult` (`mcp_types/_types.py`). क्लायंटची क्षमता येते
  यावरून `ClientSession` (`mcp/client/session.py`), जे फॉर्म आणि URL मोड एकत्र घोषित करते, जेव्हा जेव्हा
  सेट केलेले असते. `elicitation_callback` असते.
- तपशील: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [बहु-राउंड-ट्रिप विनंत्या (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` नियम](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  आणि [बदलनोंद](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

नोंदवलेले रन आणि मर्यादा येथे आहेत [मायग्रेशन अहवालात](../../working/mcp-2026-07-28-migration.md).
परत जा [मॉड्यूलच्या शिक्षण मार्गावर](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
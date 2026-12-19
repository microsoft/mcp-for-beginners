# Java सह स्टेटलेस कोर

> हा धडा लक्ष्यित करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

शोध, प्रत्येक-विनंती मेटाडेटा, स्पष्ट हँडल्स आणि प्रतिकृतींमधील
अधिकृत MCP Java SDK वापरून प्राधिकरण शिकून घ्या. वाचा
[धडा आणि केवळ स्थानिक ओळखीबद्दलची सूचना](../../README.md) HTTP
मोड चालवण्यापूर्वी.

या पोर्टमध्ये SDK चा फक्त आधुनिक API वापरला आहे, `io.modelcontextprotocol.modern`. तो
जुनी `io.modelcontextprotocol.server` आणि
`io.modelcontextprotocol.client` पॅकेजेस किंवा Spring वापरत नाही. तो Python,
TypeScript आणि C# सोल्यूशन्ससारखाच वागतो आणि त्याच भाषा-निरपेक्ष चाचण्या उत्तीर्ण करतो.

## पूर्वतयारी आणि सेटअप

Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x आणि Python 3.13.17 वापरा
मानक-लायब्ररी चाचणी रनर्ससाठी. या डिरेक्टरीमध्ये:

```powershell
mvn -B -ntp clean verify
```

हे कंपाइल होते `--release 25`, तीन JUnit चाचण्या चालवते आणि दोन
चालवता येणाऱ्या JAR फाइल्स तयार करते: `target\server.jar` आणि `target\client.jar`. कंपाइलेशनमध्ये
चेतावण्यांना त्रुटी मानले जाते.

आवृत्त्या अशा आहेत:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` तसेच Jackson 3 JSON
  मॅपर).
- `tomcat-embed-core` 11.0.29, SDK चालवणारा सर्व्हलेट कंटेनर
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, जो stderr वर लॉग करतो, त्यामुळे STDIO स्वच्छ राहतो.
- JUnit 6.1.3.

SDK स्वतः समाविष्ट करतो `reactor-core` 3.9.0-RC1, ही ती आवृत्ती आहे
`mcp-core` जी 2.2.0 घोषित करते. हा नमुना ती बदलत नाही.

सोर्स फाइल्स येथे आहेत `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` यात दोन टूल्स आणि सामायिक बास्केट स्टोअर आहे:
  कॉलरशी जोडलेली सर्व्हरने दिलेली हँडल्स, 300 सेकंदांची मुदत आणि
  100 बास्केटची मर्यादा.
- `StatelessServer.java` STDIO वर एक SDK `McpServer` चालवतो, किंवा `--http`
  गेटवेच्या मागे दोन Tomcat प्रतिकृती चालवतो.
- `LocalBoundary.java` हा Origin, Host आणि
  शिकवणी-टोकन तपासण्या करणारा सर्व्हलेट फिल्टर आहे. तो ट्रान्सपोर्ट
  कॉन्टेक्स्टद्वारे कॉलर SDK कडे पाठवतो.
- `Gateway.java` हा राउंड-रॉबिन HTTP गेटवे आहे, जो प्रत्येक प्रतिसादात `X-Replica` हेडर
  जोडतो.
- `StatelessClient.java` हा SDK क्लायंट आहे: शोध, असमर्थित-आवृत्तीची
  तपासणी, कॅशे सूचना आणि दुसऱ्या प्रतिकृतीवरही चालू राहणारे हँडल.

## चालवा

```powershell
java -jar target\client.jar
```

क्लायंट सुरू करतो `target\server.jar` STDIO वर आणि हे प्रिंट करतो:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

क्लायंट revision निश्चित करतो आणि प्रत्यक्ष शोध करतो; कोणताही जुना
पर्यायी मार्ग नाही.

HTTP साठी, हा सर्व्हर चालू ठेवा:

```powershell
java -jar target\server.jar --http
```

तो प्रिंट करतो `{"url":"http://127.0.0.1:8017/mcp"}`. वापरा `--port 0` निवडण्यासाठी
मोकळा पोर्ट. दुसऱ्या टर्मिनलमध्ये:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

अपेक्षित आउटपुट `Created on A; continued on B` (किंवा `B` त्यानंतर `A`) आणि
`Documents: guide`. Ctrl+C दाबून सर्व्हर थांबवा.

## पडताळणी

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

अपेक्षित:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **प्रोटोकॉल चाचणी:** पाच चाचण्या उत्तीर्ण.
- **ट्रान्स्क्रिप्ट चाचणी:** सामायिक वायर ट्रान्स्क्रिप्टमधील
  सर्व नऊ पायऱ्या पुन्हा चालवणारी एक चाचणी उत्तीर्ण.
- **इन्स्पेक्टर:** क्रमाने दोन सूचीबद्ध टूल्स: `create_basket` त्यानंतर
  `add_document`.

चाचण्या स्वतःचे सर्व्हर सुरू करून थांबवतात. API चा उगम आणि पुराव्याच्या
मर्यादा [धड्यात](../../README.md#inspector-and-source-provenance).

## Java SDK येथे काय करतो आणि काय करत नाही

प्रोटोकॉलचा गाभा SDK हाताळतो. हा नमुना त्यावर पुढील बाबींसाठी अवलंबून आहे:

- `server/discover` आणि प्रत्येक-विनंती `_meta` आवरण. विनंतीमध्ये
  `_meta` नसल्यास Invalid Params मिळते (`-32602`). असमर्थित आवृत्तीवर
  `-32022`मिळते; समर्थित आवृत्त्या त्यात सूचीबद्ध असतात `data.supported`.
- कॅशे सूचना. `ToolsFeature.ofSync` डीफॉल्टने `tools/list` यावर `ttlMs=0` आणि
  `cacheScope=private`. रिपॉझिटरी टूल्स ठरावीक क्रमाने परत करते.
- तपासणे की `Mcp-Method` आणि `Mcp-Name` हेडर्स बॉडीशी जुळतात, आणि
  `-32020` जुळत नसल्यास त्रुटी दिली जाते.
- प्रत्येक टूलच्या इनपुट
  आणि आउटपुट स्कीमांनुसार टूलचे आर्ग्युमेंट्स आणि संरचित परिणाम तपासणे.
- द्वारे Host-हेडर तपासण्या `DefaultServerTransportSecurityValidator`.
- HTTP वर सेशन हेडर नसतो. प्रत्येक विनंती स्वतंत्रपणे हाताळली जाते, त्यामुळे
  गेटवे ती कोणत्याही प्रतिकृतीकडे पाठवू शकतो.

नमुना काही गोष्टी स्वतः जोडतो; आणि काही भाग अंमलात आणलेले नाहीत:

- **Origin चे प्रमाणीकरण.** धडा फक्त `http` Origins स्वीकारतो
  `localhost` किंवा `127.0.0.1`; रिकाम्या आणि लूपबॅक नसलेल्या Origins ला 403 मिळतो.
- **कॉलरची ओळख.** Bearer token ते caller मॅपिंग हा नमुना कोड आहे आणि तो
  फक्त दस्तऐवजीकरण केलेले दोन स्थानिक शिकवणी टोकन्स स्वीकारतो. कॉलर टूल्सकडे
  `contextExtractor` पाठवणारा हुक SDK पुरवतो. STDIO वर
  हेडर्स नसतात, त्यामुळे कॉलर `local-process`.
- **असमर्थित-आवृत्तीची तपासणी.** SDK क्लायंट नेहमी स्वतःची प्रोटोकॉल
  आवृत्ती पाठवतो. क्लायंट `1900-01-01` विनंतीचे आवरण हाताने तयार करतो आणि
  ते SDK ट्रान्सपोर्टच्या `exchange` पद्धतीद्वारे पाठवतो.
- **प्रतिकृती आणि गेटवे.** दोन्ही प्रतिकृती एकाच JVM मध्ये चालतात आणि बास्केट
  स्टोअर तसेच अनेक फेऱ्यांच्या विनंतीची स्थिती सुरक्षित करणारी कळ सामायिक करतात. स्वतंत्र
  प्रक्रियांच्या समूहासाठी डेटाबेस आणि कॉन्फिगर केलेली सामायिक कळ आवश्यक असेल. हा
  गेटवे नमुना कोड आहे; तो SDK चा भाग नाही.
- **चाचणी न केलेले.** अनेक फेऱ्यांच्या विनंत्या (`input_required`),
  `subscriptions/listen`, तसेच संसाधने SDK द्वारे समर्थित आहेत, पण वापरलेली नाहीत
  या धड्यात; त्यामुळे चाचण्या त्यांची तपासणी करत नाहीत.
- **समर्थित नाही.** Java SDK 2.2.0 मध्ये Tasks extension समर्थित नाही
  ([सर्व्हर](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [क्लायंट](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  हा नमुना extension समर्थनाचा कोणताही दावा करत नाही.
- **API ची स्थिरता.** 3.0 पर्यंत किरकोळ आवृत्त्यांमध्ये आधुनिक API बदलू शकतो.
- **तात्पुरत्या डिरेक्टरीज.** Tomcat खाली रिकाम्या तात्पुरत्या डिरेक्टरीज तयार करतो
  `%TEMP%\mcp-for-beginners-17-java`. रन झाल्यानंतर त्या हटवू शकता.

## मायग्रेशनमधील बदल

2025-11-25 revision साठी लिहिलेल्या Java सर्व्हरच्या तुलनेत हे बदल आहेत.
स्रोत:
[Java SDK 2.2.0 च्या प्रकाशन नोंदी](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
आणि [specification changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
2.x मालिकेतील API बदलांसाठी, पहा
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API निवडणे.** 2025-11-25 च्या काळातील सर्व्हरमध्ये जुना
  `io.modelcontextprotocol.server.McpServer`वापरला जातो. हा सर्व्हर
  `io.modelcontextprotocol.modern.server.McpServer`वापरतो. तुम्ही प्रोटोकॉल निवडता
  पॅकेज निवडून; काहीही आपोआप बदलत नाही.
- **हँडशेक.** आणि `initialize` यांची `notifications/initialized` देवाणघेवाण
  नाहीशी झाली आहे. आधुनिक सर्व्हर `initialize` असमर्थित-आवृत्तीची त्रुटी देऊन नाकारतो. क्लायंट कॉल करतात
  , किंवा थेट विनंती पाठवतात. `server/discover`आवृत्ती
- **आणि.** हे प्रत्येक कनेक्शनवर एकदाच ठरवले जात होते. आता
  प्रत्येक विनंतीत ते `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`आणि
  `clientInfo`).
- **सेशन्स.** नाही `Mcp-Session-Id` हेडर आणि प्रति-सेशन स्थितीही नाही.
  सर्व्हर सेशन हेडर पाठवत नाही. स्थिती सर्व्हरने दिलेल्या हँडल्समध्ये असते
  आणि ती कॉलरशी जोडलेली असतात.
- **HTTP हेडर्स.** क्लायंट पाठवतात `Mcp-Method` आणि `Mcp-Name`, आणि सर्व्हर
  त्यांची बॉडीशी पडताळणी करतो.
- **कॅटलॉग्ज.** सर्व्हरवर नोंदवलेल्या स्पेसिफिकेशन्सच्या जागी
  तुम्ही अंमलात आणलेली रिपॉझिटरीज येतात, जसे की `McpSyncToolRepository`, कॅशे
  सूचनांसह.
- **सर्व्हरकडून क्लायंटकडे पाठवल्या जाणाऱ्या विनंत्या.** सॅम्पलिंग, एलिसिटेशन, रूट्स आणि पिंग यांच्या जागी
  परिणाम आले आहेत. रूट्स, सॅम्पलिंग आणि लॉगिंग `input_required` अप्रचलित घोषित केले आहेत.
  आहेत.

जुना स्टेटलेस पर्याय (`McpStatelessSyncServer` सह
`HttpServletStatelessServerTransport`) हा 2026-07-28 चा प्रोटोकॉल नाही. तो अजूनही
2025-11-25 आणि त्याआधीच्या revisions शी संवाद साधतो. 2.2.0 च्या प्रकाशन नोंदींनुसार, आधुनिक
पॅकेज अस्तित्वात आहे "हा 'आधुनिक, स्टेटलेस' प्रोटोकॉल
'जुन्या, स्टेटलेस' अंमलबजावणीपासून वेगळा ओळखण्यासाठी". Spring AI 2.1.0 वापरत असल्यास,
`MODERN` मोड स्पष्टपणे निवडा; जुना डीफॉल्ट सर्व्हरला अनुरूप बनवत नाही
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
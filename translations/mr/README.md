# मॉडेल कॉन्टेक्स्ट प्रोटोकॉल (MCP) नवशिक्यांसाठी

![MCP नवशिक्यांसाठी](../../translated_images/mr/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub योगदानकर्ते](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub समस्या](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub पुल रिक्वेस्ट](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![पुल रिक्वेस्टचे स्वागत आहे](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP टॉपलिस्ट](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub वॉचर्स](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub फोर्क्स](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub स्टार्स](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

हा मुक्त-स्रोत अभ्यासक्रम मॉडेल कॉन्टेक्स्ट प्रोटोकॉलच्या मूलभूत गोष्टींची ओळख करून देतो (MCP) .NET मधील प्रत्यक्ष जगातील, विविध भाषांतील उदाहरणांद्वारे (C#), Java, TypeScript, JavaScript, Rust आणि Python. हा विकासकांसाठी तयार केला असून, पहिल्या विनंती-आधारित सर्व्हरपासून डिस्कव्हरी, अधिकृतता, चाचणी, तैनाती, रूटिंग आणि स्केलिंगपर्यंत मॉड्युलर, विस्तारक्षम आणि सुरक्षित AI वर्कफ्लो तयार करण्याच्या व्यावहारिक तंत्रांवर लक्ष केंद्रित करतो.

## तुम्ही काय शिकाल

- MCP होस्ट, क्लायंट, सर्व्हर आणि त्यांच्या क्षमता समजावून सांगा.
- MCP चे स्टेटलेस, विनंती-आधारित मॉडेल कसे कार्य करते ते समजावून सांगा: सेट अप करण्यासाठी कोणतेही सत्र नसते; सर्व्हर स्वतःचे वर्णन `server/discover`च्या साहाय्याने करतात आणि प्रत्येक विनंतीसोबत तिचा स्वतःचा मेटाडेटा असतो.
- MCP सर्व्हर तयार करा आणि त्याची चाचणी करा; तसेच क्लायंटशी जोडा.
- MCP अनुप्रयोगांसाठी सुरक्षा पद्धती लागू करा.
- व्यावहारिक प्रकल्पांमध्ये MCP वापरा आणि प्रगत पद्धतींचा शोध घ्या.

## त्वरित सुरुवात

तुम्हाला प्रोग्रामिंगचे मूलभूत ज्ञान, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)आणि [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)आवश्यक आहे; यामध्ये npm समाविष्ट आहे.

1. रिपॉझिटरी क्लोन करा आणि ती VS Code मध्ये उघडा:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   भाषांतरांशिवाय डाउनलोड करण्यासाठी, यामधील sparse-checkout सूचनांचा वापर करा: [बहुभाषिक समर्थन](#multi-language-support).
2. इंस्टॉल करा आणि तयार करा [TypeScript first-server नमुना](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. नमुना दिल्याप्रमाणे `npm run inspector` चालवा. पॅच केलेली Inspector 2.18.0 आवृत्ती वापरा, आधुनिक प्रोटोकॉल निवडा, कनेक्ट करा आणि हे चालवा `add` यासह `1` आणि `2`; परिणाम असा असावा `3`. [Inspector मार्गदर्शक](./03-GettingStarted/13-mcp-inspector/README.md) या साधनाचे आणि 2.17.0 सुरक्षा सूचनेचे स्पष्टीकरण देतो.

   तुमच्या रजिस्ट्रीमधून Inspector पॅकेज उपलब्ध नसल्यास, [सोर्स-बिल्ड सूचनांचे](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)अनुसरण करा; त्यानंतर नमुना डिरेक्टरीमधून ही कमांड चालवा आणि `<inspector-cli-path>` च्या जागी तयार केलेल्या CLI चा पथ द्या:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. पुढे सुरू ठेवा: [पहिला-सर्व्हर धडा](./03-GettingStarted/01-first-server/README.md) आणि [शिकण्याचा प्रवास](#your-learning-journey)यासह. दुसरी भाषा वापरण्यासाठी, एखादा [कॅल्क्युलेटर नमुना](#basic-mcp-calculator-samples)निवडा; उदाहरणार्थ, [Python कॅल्क्युलेटर](./03-GettingStarted/samples/python/README.md).

## MCP आवृत्ती

हा अभ्यासक्रम पुढील आवृत्तीला लक्ष्य करतो: [MCP तपशील 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP मध्ये प्रोटोकॉलच्या आवृत्त्या तारखांवर आधारित असतात; अधिक माहितीसाठी पहा [तपशील आवृत्तीकरण](https://modelcontextprotocol.io/specification/versioning) आणि [MCP मध्ये झालेले बदल](./01-CoreConcepts/mcp-2026-07-28.md) .

आवृत्ती `2026-07-28` काढून टाकते `initialize` हँडशेक आणि `Mcp-Session-Id` प्रोटोकॉल सत्र. एखादे साधन वापरण्यापूर्वी तुम्ही सत्र सुरू करत नाही: प्रत्येक विनंतीमध्ये प्रोटोकॉल आवृत्ती आणि क्लायंटच्या क्षमता समाविष्ट असतात; तसेच सर्व्हर कोणत्या गोष्टी समर्थित करतो हे जाणून घेण्यासाठी क्लायंट आधी `server/discover` कॉल करू शकतो. अनुप्रयोगांची स्वतःची स्थिती अद्याप जतन करता येते; फक्त प्रोटोकॉलमध्ये ती वाहून नेणे MCP साठी आवश्यक नाही. ज्या धड्यांमध्ये जुने वर्तन मुद्दाम कायम ठेवले आहे, त्यांना लेगसी म्हणून चिन्हांकित केले आहे.

## सध्याची स्थिती

4 डिसेंबर 2026 पर्यंत, मॉड्यूल 00-12 मधील धडे आणि प्रथम-पक्ष नमुने MCP ला लक्ष्य करतात `2026-07-28`. धड्यांमध्ये उल्लेखलेले बाह्य सर्व्हर, होस्ट आणि प्रदाते इतर आवृत्त्यांना समर्थन देत असू शकतात.

- **स्वयंचलित तपासण्या:** ही [नमुना प्रमाणीकरण कार्यपद्धती](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([व्याख्या](../../.github/workflows/samples-ci.yml)) यशस्वीपणे 60 जॉब्स पूर्ण केले `main` या कमिटवर `7977ad14`; एक सशर्त जॉब वगळण्यात आला. यात Rust, Java, JavaScript आणि TypeScript, .NET आणि Python यांचा समावेश आहे. काही जॉब्स ही सामायिक चाचणी संच आहेत, जे अनेक नमुन्यांची तपासणी करतात. नंतरचे बदल त्यांच्या स्वतःच्या पुल रिक्वेस्टमध्ये प्रमाणित केले जातात.
- **या तपासण्या काय सिद्ध करत नाहीत:** त्या ऑफलाइन बिल्ड आणि चाचण्या चालवतात. धड्यांमधील प्रत्येक कोड स्निपेट चालवून पाहत नाहीत; तसेच प्रत्यक्ष मॉडेल किंवा क्लाउड प्रदाते, साइन-इन प्रक्रिया किंवा ग्राफिकल साधनांची चाचणी घेत नाहीत. तुमच्या स्वतःच्या खात्यांची किंवा संसाधनांची गरज असलेल्या पायऱ्यांसाठी प्रत्येक धड्याच्या पूर्वतयारी तपासा.
- **तपशील आणि इतिहास:** हा [बदलांचा इतिहास](./changelog.md) अभ्यासक्रमातील बदल तारखेनुसार नोंदवतो. हा [दुरुस्ती अहवाल](./REMEDIATION_REPORT.md) पडताळणीची व्याप्ती आणि उर्वरित त्रुटी नोंदवतो; आणि हा [ऑडिट अहवाल](./AUDIT_REPORT.md) 2 डिसेंबरच्या ऐतिहासिक आधाररेषेची नोंद आहे.
- **भाषांतरे:** फक्त इंग्रजी फाइल्स हाताने अद्ययावत केल्या जातात. भाषांतरित प्रती आपोआप तयार होतात आणि अलीकडील इंग्रजी बदलांपेक्षा मागे असू शकतात.

## तुमचा शिकण्याचा प्रवास

या टप्प्यांचा क्रमाने अभ्यास करा किंवा विषय निवडण्यासाठी अभ्यासक्रमाचा तक्ता वापरा.

1. **समजून घ्या:** सुरुवात करा [प्रस्तावनेपासून](./00-Introduction/README.md) आणि [मूलभूत संकल्पनांपासून](./01-CoreConcepts/README.md).
2. **तयार करा:** तयार करा [पहिला सर्व्हर](./03-GettingStarted/01-first-server/README.md), [क्लायंट](./03-GettingStarted/02-client/README.md)आणि [LLM क्लायंट](./03-GettingStarted/03-llm-client/README.md). त्यानंतर पुढील गोष्टींचा अभ्यास करा: [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)आणि [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). ऐच्छिकरीत्या, वापरून पहा [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) आणि इतर [MCP होस्ट](./03-GettingStarted/12-mcp-hosts/README.md).
3. **सुरक्षित करा:** अभ्यास करा [सुरक्षा](./02-Security/README.md), [साधे प्रमाणीकरण](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)आणि [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **अमलात आणा:** अभ्यास करा [चाचणी](./03-GettingStarted/08-testing/README.md), [तैनाती](./03-GettingStarted/09-deployment/README.md), [व्यावहारिक अंमलबजावणी](./04-PracticalImplementation/README.md), [उत्तम पद्धती](./08-BestPractices/README.md)आणि [केस स्टडी](./09-CaseStudy/README.md).
5. **पुढे जा:** उर्वरित गोष्टींपैकी निवडा: [प्रगत विषय](./05-AdvancedTopics/README.md), [समुदायाचे योगदान](./06-CommunityContributions/README.md), [लवकर स्वीकारण्याचे धडे](./07-LessonsfromEarlyAdoption/README.md), [कार्यशाळा](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [डेटाबेस प्रयोगशाळा](./11-MCPServerHandsOnLabs/README.md)आणि [साधने](./12-tooling/README.md). ऐच्छिकरीत्या, अभ्यास करा [प्रगत सर्व्हर वापर](./03-GettingStarted/10-advanced/README.md), [MRTR इलेसिटेशन](./05-AdvancedTopics/mcp-protocol-features/README.md)आणि [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## संपूर्ण अभ्यासक्रम

वेळा या नियोजनासाठीचे अंदाज आहेत; मोजलेला कालावधी नाहीत. यात सेटअप, डाउनलोड आणि क्लाउडची तरतूद यांचा समावेश नाही. अनुक्रमांक नेव्हिगेशनसाठी आहेत; ते अतिरिक्त वेळबद्ध धडे नाहीत. **नवशिक्यांसाठीचा स्तर** MCP चा अनुभव नसल्याचे गृहीत धरतो; **मध्यम स्तर** तुम्ही स्थानिक साधन तयार करू शकता असे गृहीत धरतो; **प्रगत स्तर** तुम्ही ते सुरक्षित आणि चाचणीयोग्य करू शकता असे गृहीत धरतो. प्रत्येक जोडलेल्या धड्यात त्याची स्वतःची पूर्वतयारी दिलेली आहे.

| मॉड्यूल | विषय | वर्णन | दुवा | स्तर | अंदाजे वेळ |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP ची ओळख | मॉडेल कॉन्टेक्स्ट प्रोटोकॉलचा आढावा आणि AI पाइपलाइनमधील त्याचे महत्त्व | [अधिक वाचा](./00-Introduction/README.md) | नवशिक्यांसाठी | 20–40 मिनिटे |
| 0.1 | MCP शब्दावली | होस्ट, क्लायंट, सर्व्हर, डिस्कव्हरी, अधिकृतता आणि इतर मूलभूत संज्ञांच्या सोप्या भाषेतील व्याख्या | [शब्दकोश](./00-Introduction/glossary.md) | नवशिक्यांसाठी | संदर्भ |
| 01 | मूलभूत संकल्पनांचे स्पष्टीकरण | MCP च्या मूलभूत संकल्पनांचा सखोल अभ्यास | [अधिक वाचा](./01-CoreConcepts/README.md) | नवशिक्यांसाठी | 20–40 मिनिटे |
| 1.1 | MCP मध्ये झालेले बदल (2026-07-28) | स्टेटलेस प्रोटोकॉल, Extensions फ्रेमवर्क आणि सध्याच्या तपशीलातील वैशिष्ट्यांची अवनती | [मार्गदर्शक](./01-CoreConcepts/mcp-2026-07-28.md) | नवशिक्यांसाठी | 20–40 मिनिटे |
| 02 | MCP मधील सुरक्षा | सुरक्षा धोके आणि उत्तम पद्धती; एंटरप्राइझ तपासणीसूची ऐच्छिक आहेत | [अधिक वाचा](./02-Security/README.md) | नवशिक्यांसाठी | 20–40 मिनिटे |
| 2.1 | CIMD आणि DCR अधिकृतता | संरक्षित MCP सर्व्हर वापरून प्राधान्याच्या CIMD नोंदणीची अवनत DCR पर्यायी पद्धतीशी तुलना करा | [नमुना](./02-Security/samples/cimd-dcr-auth/README.md) | प्रगत | 60–120 मिनिटे |
| 03 | MCP सह सुरुवात | पर्यावरण सेटअप, मूलभूत सर्व्हर/क्लायंट, एकत्रीकरण | [अधिक वाचा](./03-GettingStarted/README.md) | नवशिक्यांसाठी | नेव्हिगेशन |
| 3.1 | पहिला सर्व्हर | तुमचा पहिला MCP सर्व्हर तयार करा | [मार्गदर्शक](./03-GettingStarted/01-first-server/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.2 | पहिला क्लायंट | मूलभूत MCP क्लायंट विकसित करा | [मार्गदर्शक](./03-GettingStarted/02-client/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.3 | LLM सह क्लायंट | मोठ्या भाषा मॉडेल्सचे एकत्रीकरण करा | [मार्गदर्शक](./03-GettingStarted/03-llm-client/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.4 | VS Code एकत्रीकरण | VS Code मध्ये MCP सर्व्हर वापरा | [मार्गदर्शक](./03-GettingStarted/04-vscode/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.5 | stdio सर्व्हर | stdio ट्रान्सपोर्ट वापरून सर्व्हर तयार करा | [मार्गदर्शक](./03-GettingStarted/05-stdio-server/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.6 | HTTP स्ट्रीमिंग | MCP मध्ये HTTP स्ट्रीमिंगची अंमलबजावणी करा | [मार्गदर्शक](./03-GettingStarted/06-http-streaming/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.7 | Microsoft Foundry Toolkit | MCP सोबत Microsoft Foundry Toolkit वापरा | [मार्गदर्शक](./03-GettingStarted/07-aitk/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.8 | चाचणी | तुमच्या MCP सर्व्हरच्या अंमलबजावणीची चाचणी करा | [मार्गदर्शक](./03-GettingStarted/08-testing/README.md) | मध्यम स्तर | 45–90 मिनिटे |
| 3.9 | तैनाती | MCP सर्व्हर उत्पादन वातावरणात तैनात करा | [मार्गदर्शक](./03-GettingStarted/09-deployment/README.md) | मध्यम स्तर | 60–120 मिनिटे |
| 3.10 | प्रगत सर्व्हर वापर | प्रगत वैशिष्ट्ये वापरण्यासाठी आणि अधिक चांगली रचना मिळवण्यासाठी प्रगत सर्व्हर वापरा | [मार्गदर्शक](./03-GettingStarted/10-advanced/README.md) | प्रगत | 60–120 मिनिटे |
| 3.11 | साधे प्रमाणीकरण | सुरुवातीपासून प्रमाणीकरण आणि RBAC समजावणारा अध्याय | [मार्गदर्शक](./03-GettingStarted/11-simple-auth/README.md) | मध्यम स्तर | 60–120 मिनिटे |
| 3.12 | MCP होस्ट | Claude Desktop, Cursor, Cline आणि इतर MCP होस्ट कॉन्फिगर करा | [मार्गदर्शक](./03-GettingStarted/12-mcp-hosts/README.md) | नवशिक्यांसाठी | 45–90 मिनिटे |
| 3.13 | MCP Inspector | Inspector साधनाने MCP सर्व्हर डीबग करा आणि त्यांची चाचणी करा | [मार्गदर्शक](./03-GettingStarted/13-mcp-inspector/README.md) | नवशिक्यांसाठी | 30–45 मिनिटे |
| 3.14 | वापरकर्त्याला किंवा मॉडेलला विचारा (हलवले) | जुन्या बुकमार्कसाठी ठेवलेले: 3.18 मध्ये वापरकर्त्याला विचारा; 5.6 किंवा 3.3 मध्ये मॉडेलला विचारा | [आता पुढे कुठे जायचे](./03-GettingStarted/14-sampling/README.md) | संदर्भ | 5 मिनिटे |
| 3.15 | MCP Apps | MCP Apps तयार करा | [मार्गदर्शक](./03-GettingStarted/15-mcp-apps/README.md) | प्रगत | 60–120 मिनिटे |
| 3.16 | Foundry Toolbox म्हणजे काय? | **ऐच्छिक – क्लाउड आवश्यक.** MCP Inspector आणि Python वापरून Microsoft Foundry toolbox मधील साधनांची यादी मिळवा; Azure आवश्यक (सशुल्क संसाधने) | [मार्गदर्शक](./03-GettingStarted/16-foundry-toolbox/README.md) | मध्यम स्तर | 30–45 मिनिटे |
| 3.17 | स्टेटलेस विनंत्या आणि स्पष्ट हँडल्स | शोध, मेटाडेटा, कॉलरशी जोडलेल्या बास्केट्स आणि राउंड-रॉबिन रूटिंगमागील दोन प्रतिकृती; Python, TypeScript, C#, तसेच मुख्य एक्सचेंजची Java आणि Rust पोर्ट्स | [मार्गदर्शक](./03-GettingStarted/17-stateless-core/README.md) | मध्यम | ४५–६० मिनिटे |
| 3.18 | अनेक फेऱ्यांमधील वापरकर्ता इनपुट | स्पष्टीकरण मागणे, स्पष्ट संमती, संरक्षित पुढे चालू ठेवण्याची स्थिती आणि सुरक्षित पुनःप्रयत्न; URL मोडमध्ये क्रेडेन्शियल्स उघड न करता ब्राउझरमध्ये विचारले जाते; Python, TypeScript, C#, तसेच Java URL-मोड समतुल्य क्लायंट | [मार्गदर्शक](./03-GettingStarted/18-multi-round-trip/README.md) | मध्यम | ४५–६० मिनिटे |
| 3.19 | सदस्यत्वे आणि बदल इव्हेंट्स | बदल ऐका, त्याची पोच द्या, फिल्टर करा, स्ट्रीम खंडित झाल्यावर पुन्हा ऐका आणि ऑपरेशन की वापरून पुनःप्रयत्नांचे डुप्लिकेट टाळा; Python | [मार्गदर्शक](./03-GettingStarted/19-subscriptions/README.md) | मध्यम | ३०–४५ मिनिटे |
| 3.20 | नोव्हेंबरमधील पीअरचे स्थलांतर करा | जुन्या आणि नवीन पीअर्सची तपासणी करा, परवानगी असेल तेव्हाच पर्यायी मार्ग वापरा आणि प्राधिकरण त्रुटीवर कधीही तसे करू नका; वायर ट्रेसद्वारे कोणती आवृत्ती चालली हे सिद्ध करा; Python प्रयोगशाळा, तसेच Python, TypeScript, C#, Java आणि Rust साठी स्थलांतर कार्ड्स | [मार्गदर्शक](./03-GettingStarted/20-migrate-legacy-peer/README.md) | प्रगत | ६०–७५ मिनिटे |
| 04 | व्यावहारिक अंमलबजावणी | SDKs, डीबगिंग, चाचणी, पुन्हा वापरता येणारे प्रॉम्प्ट टेम्पलेट्स | [अधिक वाचा](./04-PracticalImplementation/README.md) | मध्यम | ६०–१२० मिनिटे |
| 4.1 | पृष्ठांकन | कर्सर-आधारित पृष्ठांकनाने मोठे परिणाम संच हाताळा | [मार्गदर्शक](./04-PracticalImplementation/pagination/README.md) | मध्यम | ४५–९० मिनिटे |
| 4.2 | कॅशिंग | भाडेकरूंचा डेटा परस्परांमध्ये सामायिक न करता कॅटलॉग कॅश करा: `ttlMs`, `cacheScope`, प्रत्येक प्राधिकरण संदर्भासाठी खाजगी कॅशे आणि बदल झाल्यावर अमान्यीकरण | [मार्गदर्शक](./04-PracticalImplementation/caching/README.md) | मध्यम | ३०–४५ मिनिटे |
| 05 | MCP मधील प्रगत विषय | मल्टी-मोडल AI, स्केलिंग, एंटरप्राइझ वापर | [अधिक वाचा](./05-AdvancedTopics/README.md) | प्रगत | नेव्हिगेशन |
| 5.1 | Azure एकत्रीकरण | Azure सह MCP एकत्रीकरण | [मार्गदर्शक](./05-AdvancedTopics/mcp-integration/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.2 | मल्टी-मोडॅलिटी | अनेक मोडॅलिटीजसह कार्य करणे | [मार्गदर्शक](./05-AdvancedTopics/mcp-multi-modality/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.3 | OAuth2 डेमो | OAuth2 प्रमाणीकरणाची अंमलबजावणी करा | [मार्गदर्शक](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | मध्यम | ६०–१२० मिनिटे |
| 5.4 | स्पष्ट संदर्भ | आर्ग्युमेंट्स, रिसोर्स URI आणि सर्व्हरने तयार केलेली हँडल्स वापरा; MCP मध्ये लेगसी Roots नापसंत केले आहेत `2026-07-28` | [मार्गदर्शक](./05-AdvancedTopics/mcp-root-contexts/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.5 | रूटिंग | MCP रूटिंग धोरणे | [मार्गदर्शक](./05-AdvancedTopics/mcp-routing/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.6 | मॉडेलला थेट कॉल करा | खर्च मर्यादा आणि स्वतंत्र संमतीसह, मॉडेल प्रदात्याकडून थेट निर्मिती करा; MCP मध्ये लेगसी Sampling नापसंत केले आहे `2026-07-28` | [मार्गदर्शक](./05-AdvancedTopics/mcp-sampling/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.7 | स्केलिंग | MCP अंमलबजावणी स्केल करा | [मार्गदर्शक](./05-AdvancedTopics/mcp-scaling/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.8 | सुरक्षा | प्रगत सुरक्षा विचार | [मार्गदर्शक](./05-AdvancedTopics/mcp-security/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.9 | वेब शोध | वेब शोध क्षमता अंमलात आणा | [मार्गदर्शक](./05-AdvancedTopics/web-search-mcp/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.10 | रिअलटाइम स्ट्रीमिंग | रिअलटाइम स्ट्रीमिंग कार्यक्षमता तयार करा | [मार्गदर्शक](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.11 | रिअलटाइम शोध | रिअलटाइम शोध अंमलात आणा | [मार्गदर्शक](./05-AdvancedTopics/mcp-realtimesearch/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.12 | Entra ID प्रमाणीकरण | Microsoft Entra ID सह प्रमाणीकरण | [मार्गदर्शक](./05-AdvancedTopics/mcp-security-entra/README.md) | मध्यम | ६०–१२० मिनिटे |
| 5.13 | Foundry एकत्रीकरण | Microsoft Foundry सह एकत्रीकरण करा | [मार्गदर्शक](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.14 | संदर्भ अभियांत्रिकी | प्रभावी संदर्भ अभियांत्रिकीसाठी तंत्रे | [मार्गदर्शक](./05-AdvancedTopics/mcp-contextengineering/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.15 | MCP कस्टम ट्रान्सपोर्ट | कस्टम ट्रान्सपोर्ट अंमलबजावण्या | [मार्गदर्शक](./05-AdvancedTopics/mcp-transport/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.16 | प्रोटोकॉल वैशिष्ट्ये | प्रगती सूचना, रद्द करणे, रिसोर्स टेम्पलेट्स | [मार्गदर्शक](./05-AdvancedTopics/mcp-protocol-features/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.17 | विरोधी मल्टी-एजंट तर्कविचार | दोन एजंट सामायिक MCP टूल्स वापरून परस्परविरोधी बाजू मांडतात; त्यांचे मूल्यमापन परीक्षक एजंट करतो | [मार्गदर्शक](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | प्रगत | ६०–१२० मिनिटे |
| 5.18 | Foundry Toolbox सह होस्ट केलेला एजंट | **पर्यायी – क्लाउड आवश्यक.** Foundry toolbox वापरणारा Python किंवा .NET होस्टेड एजंट, कॉलर-साइड मंजुरी तपासणी, आवृत्ती पिनिंग आणि टूल शोधासह; Azure आवश्यक (सशुल्क संसाधने) | [मार्गदर्शक](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | प्रगत | ६०–९० मिनिटे |
| 5.19 | बीटा विस्तार | **ऐच्छिक.** जीवनचक्राच्या टप्प्यानुसार Skills, Server Cards आणि Events यांची तुलना करा; स्थानिक poll-mode Events फिक्स्चर चालवा | [मार्गदर्शक](./05-AdvancedTopics/mcp-beta-extensions/README.md) | प्रगत | ४५–६० मिनिटे |
| 5.20 | Tasks विस्तार | आश्वासन नव्हे, तर टास्क परत द्या: सहभागी व्हा, पोल करा, इनपुट द्या, रद्द करा आणि रीस्टार्टनंतर पुन्हा सुरू करा (बीटा विस्तार); Python, C# | [मार्गदर्शक](./05-AdvancedTopics/mcp-tasks/README.md) | प्रगत | ६०–७५ मिनिटे |
| 5.21 | गेटवे धोरण | गेटवे प्रत्यक्षात पुढे पाठवत असलेल्या विनंतीला अधिकृत ठरवा: रूटिंग तपासा आणि `Mcp-Param-*` हेडर्सची बॉडीशी पडताळणी करा, टोकनवरून अधिकृतता द्या, स्कोपची पातळी वाढवा, W3C ट्रेस संदर्भ पुढे पाठवा आणि हरवलेल्या लेखन विनंत्यांचा सुरक्षितपणे पुनःप्रयत्न करा; Python, TypeScript; पर्यायी APIM धोरण | [मार्गदर्शक](./05-AdvancedTopics/mcp-gateway-policy/README.md) | प्रगत | ७५–९० मिनिटे |
| 5.22 | एंटरप्राइझ प्रमाणीकरण (ऐच्छिक) | हे टोकन कोणी जारी केले आणि कोणासाठी? वापरकर्ता प्रतिनिधीकरण, क्लायंट क्रेडेन्शियल्स (M2M) आणि Enterprise-Managed Authorization ID-JAG एक्सचेंज यांची जारीकर्ता व ऑडियन्सनुसार तुलना करा; फक्त स्थानिक जारीकर्ते वापरा; Python, TypeScript | [मार्गदर्शक](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | प्रगत | ६०–९० मिनिटे |
| 06 | समुदायाचे योगदान | MCP परिसंस्थेत योगदान कसे द्यावे | [मार्गदर्शक](./06-CommunityContributions/README.md) | मध्यम | २०–४० मिनिटे |
| 6.1 | शोध म्हणजे विश्वास नव्हे | रजिस्ट्री लिस्टिंगची पडताळणी करा, टूल व्याख्या पिन करा आणि शोधाला परवानगीपासून वेगळे ठेवा | [मार्गदर्शक](./06-CommunityContributions/discover-vs-trust/README.md) | मध्यम | ४५–६० मिनिटे |
| 07 | सुरुवातीच्या स्वीकारातून मिळालेले अनुभव | वास्तविक अंमलबजावणीच्या कहाण्या | [मार्गदर्शक](./07-LessonsfromEarlyAdoption/README.md) | मध्यम | २०–४० मिनिटे |
| 7.1 | Microsoft MCP सर्व्हर्स | Microsoft MCP सर्व्हरची उदाहरणे पाहा | [मार्गदर्शक](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | मध्यम | २०–४० मिनिटे |
| 08 | MCP साठी सर्वोत्तम पद्धती | कार्यक्षमता, दोष-सहनशीलता, लवचिकता | [मार्गदर्शक](./08-BestPractices/README.md) | मध्यम | २०–४० मिनिटे |
| 8.1 | विश्वसनीयता साइडकार्स | विश्वसनीयतेचे नमुने पाहा | [मार्गदर्शक](./08-BestPractices/reliability-sidecars/README.md) | मध्यम | ६०–१२० मिनिटे |
| 8.2 | टूल डिझाइन | मॉडेल निवडू शकेल आणि क्लायंट विश्वास ठेवू शकेल अशी टूल्स डिझाइन करा: संरचित परिणाम, स्कीमा मर्यादा, पिन केलेल्या व्याख्या | [मार्गदर्शक](./08-BestPractices/tool-design/README.md) | मध्यम | ६०–९० मिनिटे |
| 09 | MCP केस स्टडीज | व्यावहारिक अंमलबजावणीची उदाहरणे | [मार्गदर्शक](./09-CaseStudy/README.md) | मध्यम | २०–४० मिनिटे |
| 9.1 | दस्तऐवजीकरण MCP केस स्टडी | दस्तऐवजीकरण सर्व्हरची परिस्थिती पाहा | [मार्गदर्शक](./09-CaseStudy/docs-mcp/README.md) | मध्यम | ४५–९० मिनिटे |
| 10 | प्रत्यक्ष कार्यशाळा | Microsoft Foundry Toolkit वापरून MCP सर्व्हर तयार करणे | [कार्यशाळा](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | मध्यम | नेव्हिगेशन |
| 10.1 | मॉडेल्स आणि एजंट्स | मॉडेल्स आणि एजंट्स पाहा | [प्रयोगशाळा १](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | मध्यम | ४५–९० मिनिटे |
| 10.2 | ब्राउझर एजंट | ब्राउझर एजंट कनेक्ट करा | [प्रयोगशाळा २](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | मध्यम | ४५–९० मिनिटे |
| 10.3 | हवामान सर्व्हर | हवामान सर्व्हर तयार करा | [प्रयोगशाळा ३](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | मध्यम | ४५–९० मिनिटे |
| 10.4 | विकास कार्यप्रवाह | Git आणि एडिटर कार्यप्रवाह स्वयंचलित करा | [प्रयोगशाळा ४](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | मध्यम | ४५–९० मिनिटे |
| 11 | MCP सर्व्हर डेटाबेस एकत्रीकरण | PostgreSQL एकत्रीकरणासाठी सर्वसमावेशक, १३ प्रयोगशाळांचा प्रत्यक्ष शिक्षण मार्ग | [प्रयोगशाळा](./11-MCPServerHandsOnLabs/README.md) | प्रगत | नेव्हिगेशन |
| 11.1 | परिचय | डेटाबेस एकत्रीकरणासह MCP आणि रिटेल विश्लेषण वापर प्रकरणाचा आढावा | [प्रयोगशाळा ००](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.2 | मुख्य आर्किटेक्चर | MCP सर्व्हर आर्किटेक्चर, डेटाबेस स्तर आणि सुरक्षा नमुने समजून घेणे | [प्रयोगशाळा ०१](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.3 | सुरक्षा आणि मल्टी-टेनन्सी | Row Level Security, प्रमाणीकरण आणि मल्टी-टेनंट डेटा प्रवेश | [प्रयोगशाळा ०२](./11-MCPServerHandsOnLabs/02-Security/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.4 | पर्यावरण सेटअप | विकास पर्यावरण, Docker आणि Azure संसाधने सेट अप करणे | [प्रयोगशाळा ०३](./11-MCPServerHandsOnLabs/03-Setup/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.5 | डेटाबेस डिझाइन | PostgreSQL सेटअप, रिटेल स्कीमा डिझाइन आणि नमुना डेटा | [प्रयोगशाळा ०४](./11-MCPServerHandsOnLabs/04-Database/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.6 | MCP सर्व्हर अंमलबजावणी | डेटाबेस एकत्रीकरणासह सर्व्हर तयार करणे | [प्रयोगशाळा ०५](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.7 | टूल विकास | डेटाबेस क्वेरी टूल्स आणि स्कीमा इंट्रॉस्पेक्शन तयार करणे | [प्रयोगशाळा ०६](./11-MCPServerHandsOnLabs/06-Tools/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.8 | सिमॅंटिक शोध | Azure OpenAI आणि pgvector वापरून व्हेक्टर एम्बेडिंग्ज अंमलात आणणे | [प्रयोगशाळा ०७](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.9 | चाचणी आणि डीबगिंग | चाचणी धोरणे, डीबगिंग टूल्स आणि प्रमाणीकरण पद्धती | [प्रयोगशाळा ०८](./11-MCPServerHandsOnLabs/08-Testing/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.10 | VS Code एकत्रीकरण | VS Code MCP एकत्रीकरण आणि AI Chat वापर कॉन्फिगर करणे | [प्रयोगशाळा ०९](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.11 | डिप्लॉयमेंट धोरणे | Docker डिप्लॉयमेंट, Azure Container Apps आणि स्केलिंगविषयक बाबी | [प्रयोगशाळा १०](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.11a | दोन वास्तविक प्रतिकृती | **ऐच्छिक.** सामायिक स्टोअरसह दोन प्रतिकृती प्रक्रियांवर समान कॉल चालवा, त्यांपैकी एक पुन्हा सुरू करा, सुरक्षितपणे पुनःप्रयत्न करा आणि ट्रेसेसचा परस्परसंबंध जोडा; खर्च मर्यादित केलेले Azure टेम्पलेट पर्यायी | [मार्गदर्शक](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | प्रगत | ४५–६० मिनिटे |
| 11.12 | मॉनिटरिंग | Application Insights, लॉगिंग, कार्यक्षमता मॉनिटरिंग | [प्रयोगशाळा ११](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 11.13 | सर्वोत्तम पद्धती | कार्यक्षमता ऑप्टिमायझेशन, सुरक्षा बळकटीकरण आणि उत्पादनासाठीच्या टिप्स | [प्रयोगशाळा १२](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | प्रगत | प्रत्येकी ४५–९० मिनिटे |
| 12 | टूलिंग | MCP सर्व्हर्सना होस्ट अॅप्लिकेशन्सशी कनेक्ट करा | [मार्गदर्शक](./12-tooling/README.md) | मध्यम | २०–४० मिनिटे |
| 12.1 | Copilot अॅप | Copilot अॅपमध्ये MCP सर्व्हर्स वापरा | [मार्गदर्शक](./12-tooling/01-copilot-app/README.md) | मध्यम | ४५–९० मिनिटे |

## नमुना कोड प्रकल्प

सुरुवात करण्यासाठी कॅल्क्युलेटरचा नमुना निवडा, मग व्यावहारिक अंमलबजावण्या पाहा.

### मूलभूत MCP कॅल्क्युलेटर नमुने

| भाषा | वर्णन | दुवा |
|----------|-------------|------|
| C# | MCP सर्व्हरचे उदाहरण | [कोड पहा](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP कॅल्क्युलेटर | [कोड पहा](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP डेमो | [कोड पहा](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP सर्व्हर | [कोड पहा](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP उदाहरण | [कोड पहा](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP उदाहरण | [कोड पहा](./03-GettingStarted/samples/rust/README.md) |

### प्रगत MCP अंमलबजावण्या

| भाषा | वर्णन | दुवा |
|----------|-------------|------|
| C# | प्रगत नमुना | [कोड पहा](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring सह Java | कंटेनर अॅपचे उदाहरण | [कोड पहा](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | प्रगत नमुना | [कोड पहा](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | गुंतागुंतीची अंमलबजावणी | [कोड पहा](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | कंटेनर नमुना | [कोड पहा](./04-PracticalImplementation/samples/typescript/README.md) |

## आवश्यक पार्श्वभूमी

MCP हा एक प्रोटोकॉल आहे: माहितीची देवाणघेवाण करण्यासाठी नियमांचा एक सामायिक संच. MCP **होस्ट** हे असे अॅप्लिकेशन आहे जे मॉडेलशी होणारे संवाद व्यवस्थापित करते आणि प्रत्येक MCP साठी एक MCP **क्लायंट** तयार करते. प्रत्येक MCP **सर्व्हर** शी ते जोडले जाते. प्रत्येक क्लायंट नेमक्या एका सर्व्हरशी संवाद साधतो. सर्व्हर साधने, संसाधने आणि प्रॉम्प्ट यांसारख्या क्षमता उपलब्ध करून देतात. मॉडेल स्वतः MCP क्लायंट नसते.

## मदत आणि संसाधने

- वापरा [अभ्यास मार्गदर्शिका](./study_guide.md) दृश्य स्वरूपातील नकाशा आणि सुचवलेले शिकण्याचे मार्ग पाहण्यासाठी, [शब्दकोश](./00-Introduction/glossary.md) अपरिचित संज्ञांसाठी आणि [बदलनोंद](./changelog.md) अभ्यासक्रमातील अद्यतनांसाठी.
- सामील व्हा [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) MCP वर चर्चा करण्यासाठी किंवा भेट द्या [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) उत्पादनाबद्दल अभिप्राय आणि त्रुटी नोंदवण्यासाठी.
- पाहा [MCP दस्तऐवजीकरण](https://modelcontextprotocol.io/) आणि [MCP समुदाय](https://modelcontextprotocol.io/community/communication).

### बहुभाषिक समर्थन

#### यांच्यासह देखरेख केलेली भाषांतरे [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियन](../bg/README.md) | [बर्मी (म्यानमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हाँगकाँग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, तैवान)](../zh-TW/README.md) | [क्रोएशियन](../hr/README.md) | [झेक](../cs/README.md) | [डॅनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियन](../et/README.md) | [फिनिश](../fi/README.md) | [फ्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](../hi/README.md) | [हंगेरियन](../hu/README.md) | [इंडोनेशियन](../id/README.md) | [इटालियन](../it/README.md) | [जपानी](../ja/README.md) | [कन्नड](../kn/README.md) | [ख्मेर](../km/README.md) | [कोरियन](../ko/README.md) | [लिथुआनियन](../lt/README.md) | [मलय](../ms/README.md) | [मल्याळम](../ml/README.md) | [मराठी](./README.md) | [नेपाळी](../ne/README.md) | [नायजेरियन पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फारसी (फारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पोर्तुगीज (ब्राझील)](../pt-BR/README.md) | [पोर्तुगीज (पोर्तुगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियन](../ro/README.md) | [रशियन](../ru/README.md) | [सर्बियन (सिरिलिक)](../sr/README.md) | [स्लोव्हाक](../sk/README.md) | [स्लोव्हेनियन](../sl/README.md) | [स्पॅनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टागालॉग (फिलिपिनो)](../tl/README.md) | [तामिळ](../ta/README.md) | [तेलुगू](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [युक्रेनियन](../uk/README.md) | [उर्दू](../ur/README.md) | [व्हिएतनामी](../vi/README.md)

> **स्थानिक पातळीवर क्लोन करणे पसंत आहे?**
>
> या रेपॉझिटरीमध्ये ५० हून अधिक भाषांतील भाषांतरे आहेत, ज्यामुळे डाउनलोडचा आकार लक्षणीयरीत्या वाढतो. भाषांतरांशिवाय क्लोन करण्यासाठी sparse checkout वापरा:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> यामुळे अभ्यासक्रम पूर्ण करण्यासाठी आवश्यक असलेले सर्व काही खूप जलद डाउनलोडसह मिळते.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 शिकणाऱ्या समुदायासाठी योगदान

तुमच्यासारख्या शिकणाऱ्यांच्या योगदानामुळे हा अभ्यासक्रम अधिक सक्षम होतो! तुम्ही टंकलेखनातील चूक दुरुस्त करत असाल, अधिक स्पष्ट स्पष्टीकरण सुचवत असाल किंवा नवीन उदाहरण जोडत असाल, तुमचे योगदान इतर नवशिक्यांना यशस्वी होण्यास मदत करते.

Microsoft Valued Professional यांचे आभार [शिवम गोयल](https://www.linkedin.com/in/shivam2003/) कोड नमुने दिल्याबद्दल.

योगदान देण्याची प्रक्रिया स्वागतशील आणि सहकार्यपूर्ण असावी, यासाठी तिची रचना केली आहे. बहुतांश योगदानांसाठी Contributor License Agreement (CLA)आवश्यक असतो; परंतु स्वयंचलित साधने तुम्हाला ही प्रक्रिया सहजपणे पूर्ण करण्यासाठी मार्गदर्शन करतील.

## 📜 मुक्त स्रोत शिक्षण

हा संपूर्ण अभ्यासक्रम MIT [परवान्याअंतर्गत](../../LICENSE)उपलब्ध आहे; म्हणजे तुम्ही तो मुक्तपणे वापरू, बदलू आणि सामायिक करू शकता. यामुळे जगभरातील विकासकांना MCP ज्ञान सहज उपलब्ध करून देण्याच्या आमच्या ध्येयाला पाठबळ मिळते.
## 🤝 योगदान मार्गदर्शक तत्त्वे

या प्रकल्पात योगदान आणि सूचना स्वागतार्ह आहेत. बहुतांश योगदानांसाठी तुम्हाला खालील बाबींशी सहमत व्हावे लागते:
Contributor License Agreement (CLA) ज्यात तुम्ही तुमच्या योगदानाचे अधिकार आम्हाला देण्याचा हक्क असल्याचे आणि ते अधिकार प्रत्यक्षात आम्हाला देत असल्याचे घोषित करता.
तुमचे योगदान वापरण्याचे अधिकार. तपशीलांसाठी येथे भेट द्या <https://cla.opensource.microsoft.com>.

तुम्ही पुल रिक्वेस्ट सबमिट केल्यावर, तुम्हाला पुढील गोष्टी द्याव्या लागतील का हे CLA बॉट आपोआप ठरवेल:
CLA आणि PR ला योग्य स्वरूप देईल (उदा., स्थिती तपासणी, टिप्पणी). फक्त दिलेल्या सूचनांचे पालन करा
बॉटकडून. आमचा CLA वापरणाऱ्या सर्व रेपॉझिटरींमध्ये तुम्हाला हे फक्त एकदाच करावे लागेल.

या प्रकल्पाने स्वीकारले आहे [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
अधिक माहितीसाठी पाहा [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) किंवा
संपर्क साधा [opencode@microsoft.com](mailto:opencode@microsoft.com) अधिक प्रश्न किंवा टिप्पण्यांसाठी.

---

*तुमचा MCP प्रवास सुरू करण्यास तयार आहात? सुरुवात करा [मॉड्यूल 00 - MCP ची ओळख](./00-Introduction/README.md) आणि Model Context Protocol विकासाच्या जगात पहिले पाऊल टाका!*



## 🎒 इतर अभ्यासक्रम
आमचा संघ इतर अभ्यासक्रम तयार करतो! हे पाहा:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![नवशिक्यांसाठी LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![नवशिक्यांसाठी LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![नवशिक्यांसाठी LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![नवशिक्यांसाठी AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI एजंट्स](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव्ह AI मालिका
[![नवशिक्यांसाठी जनरेटिव्ह AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव्ह AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य शिक्षण
[![नवशिक्यांसाठी ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी डेटा सायन्स](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी सायबरसुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![नवशिक्यांसाठी वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![नवशिक्यांसाठी XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot मालिका
[![AI-सहाय्यित प्रोग्रामिंगसाठी Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C साठी Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot साहस](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
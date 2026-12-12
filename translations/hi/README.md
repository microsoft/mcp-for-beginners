# मॉडल कॉन्टेक्स्ट प्रोटोकॉल (MCP) शुरुआती लोगों के लिए

![MCP-for-beginners](../../translated_images/hi/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub योगदानकर्ता](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub समस्याएँ](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub पुल अनुरोध](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PR का स्वागत है](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP टॉपलिस्ट](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub वॉचर](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub फ़ोर्क](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub स्टार](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

यह ओपन-सोर्स पाठ्यक्रम मॉडल कॉन्टेक्स्ट प्रोटोकॉल की बुनियादी बातें सिखाता है (MCP) .NET में वास्तविक दुनिया के, अनेक भाषाओं वाले उदाहरणों के माध्यम से (C#), Java, TypeScript, JavaScript, Rust और Python। इसे डेवलपरों के लिए बनाया गया है और इसमें मॉड्यूलर, स्केलेबल तथा सुरक्षित AI वर्कफ़्लो बनाने की व्यावहारिक तकनीकों पर ध्यान दिया गया है—आपके पहले अनुरोध-आधारित सर्वर से लेकर खोज, प्राधिकरण, परीक्षण, परिनियोजन, रूटिंग और स्केलिंग तक।

## आप क्या सीखेंगे

- MCP होस्ट, क्लाइंट, सर्वर और उनकी क्षमताओं के बारे में समझाएँ।
- समझें कि MCP का स्टेटलेस, अनुरोध-आधारित मॉडल कैसे काम करता है: सेटअप करने के लिए कोई सत्र नहीं होता, सर्वर अपना परिचय `server/discover`के साथ देते हैं, और प्रत्येक अनुरोध अपना मेटाडेटा साथ लेकर आता है।
- MCP सर्वर बनाएँ और उसका परीक्षण करें, फिर क्लाइंट से कनेक्ट करें।
- MCP अनुप्रयोगों में सुरक्षा के तरीके अपनाएँ।
- व्यावहारिक परियोजनाओं में MCP का उपयोग करें और उन्नत पैटर्न जानें।

## त्वरित शुरुआत

आपको प्रोग्रामिंग का बुनियादी ज्ञान, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)और [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)चाहिए, जिसमें npm शामिल है।

1. रिपॉज़िटरी क्लोन करें और VS Code में खोलें:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   अनुवादों के बिना डाउनलोड करने के लिए, यहाँ दिए गए sparse-checkout निर्देशों का उपयोग करें: [बहुभाषी सहायता](#multi-language-support).
2. इंस्टॉल करें और बनाएँ [TypeScript का पहला-सर्वर नमूना](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. चलाएँ `npm run inspector` जैसा कि नमूने में बताया गया है। पैच किया हुआ Inspector 2.18.0 रिलीज़ उपयोग करें, आधुनिक प्रोटोकॉल चुनें, कनेक्ट करें और चलाएँ `add` के साथ `1` और `2`; परिणाम यह होना चाहिए `3`। [Inspector मार्गदर्शिका](./03-GettingStarted/13-mcp-inspector/README.md) टूल और 2.17.0 के सुरक्षा परामर्श के बारे में बताती है।

   अगर Inspector पैकेज आपकी रजिस्ट्री में उपलब्ध नहीं है, तो इनका पालन करें [सोर्स-बिल्ड निर्देश](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), फिर नमूना डायरेक्टरी से यह कमांड चलाएँ और `<inspector-cli-path>` की जगह बनाए गए CLI का पथ डालें:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. आगे बढ़ें [पहले-सर्वर पाठ](./03-GettingStarted/01-first-server/README.md) और [सीखने की यात्रा](#your-learning-journey)पर। दूसरी भाषा उपयोग करने के लिए चुनें [कैलकुलेटर नमूना](#basic-mcp-calculator-samples), जैसे [Python कैलकुलेटर](./03-GettingStarted/samples/python/README.md).

## MCP संस्करण

यह पाठ्यक्रम लक्षित है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)के लिए। MCP में प्रोटोकॉल संस्करणों के लिए तारीखों का उपयोग होता है; देखें [विनिर्देश संस्करण निर्धारण](https://modelcontextprotocol.io/specification/versioning) और [MCP में क्या बदला है](./01-CoreConcepts/mcp-2026-07-28.md) अधिक जानकारी के लिए।

संस्करण `2026-07-28` को हटा देता है `initialize` हैंडशेक और `Mcp-Session-Id` प्रोटोकॉल सत्र। किसी टूल को कॉल करने से पहले सत्र खोलने की ज़रूरत नहीं होती: हर अनुरोध में प्रोटोकॉल संस्करण और क्लाइंट की क्षमताएँ शामिल होती हैं, और क्लाइंट यह जानने के लिए पहले `server/discover` कॉल कर सकता है कि सर्वर किन चीज़ों का समर्थन करता है। अनुप्रयोग अपनी स्थिति फिर भी बनाए रख सकते हैं; MCP को बस यह जानकारी प्रोटोकॉल के माध्यम से भेजने की आवश्यकता नहीं होती। जिन पाठों में जानबूझकर पुराना व्यवहार रखा गया है, उन्हें लेगेसी के रूप में चिह्नित किया गया है।

## वर्तमान स्थिति

4 दिसंबर, 2026 तक, मॉड्यूल 00-12 के पाठ और प्रथम-पक्ष नमूने MCP को लक्षित करते हैं `2026-07-28`। पाठों में उल्लिखित बाहरी सर्वर, होस्ट और प्रदाता अन्य संशोधनों का समर्थन कर सकते हैं।

- **स्वचालित जाँच:** यह [नमूना सत्यापन वर्कफ़्लो](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([परिभाषा](../../.github/workflows/samples-ci.yml)) ने `main` कमिट पर 60 जॉब सफलतापूर्वक पूरे किए `7977ad14`; एक सशर्त जॉब छोड़ दिया गया। इसमें Rust, Java, JavaScript और TypeScript, .NET तथा Python शामिल हैं। कुछ जॉब साझा परीक्षण-सूट हैं, जो कई नमूनों को कवर करते हैं। बाद के बदलावों को उनके अपने पुल अनुरोधों में सत्यापित किया जाता है।
- **जाँचें क्या साबित नहीं करतीं:** ये ऑफ़लाइन बिल्ड और परीक्षण चलाती हैं। ये पाठों के हर कोड स्निपेट को नहीं चलातीं और लाइव मॉडल या क्लाउड प्रदाताओं, साइन-इन प्रवाहों या ग्राफ़िकल टूल का परीक्षण नहीं करतीं। अपने खातों या संसाधनों की आवश्यकता वाले चरणों के लिए हर पाठ की पूर्वापेक्षाएँ देखें।
- **विवरण और इतिहास:** यह [परिवर्तन-सूची](./changelog.md) पाठ्यक्रम में हुए बदलावों को तारीख के अनुसार दिखाती है। [उपचार रिपोर्ट](./REMEDIATION_REPORT.md) सत्यापन का दायरा और बाकी कमियों का रिकॉर्ड रखती है, जबकि [ऑडिट रिपोर्ट](./AUDIT_REPORT.md) 2 दिसंबर की ऐतिहासिक आधार-रेखा है।
- **अनुवाद:** केवल अंग्रेज़ी फ़ाइलें हाथ से अपडेट की जाती हैं। अनुवादित प्रतियाँ अपने-आप बनाई जाती हैं और हाल के अंग्रेज़ी बदलावों से पीछे हो सकती हैं।

## आपकी सीखने की यात्रा

इन चरणों को क्रम से पूरा करें, या कोई विषय चुनने के लिए पाठ्यक्रम तालिका का उपयोग करें।

1. **समझें:** शुरुआत करें [परिचय](./00-Introduction/README.md) और [मूल अवधारणाएँ](./01-CoreConcepts/README.md).
2. **बनाएँ:** बनाएँ [पहला सर्वर](./03-GettingStarted/01-first-server/README.md), [क्लाइंट](./03-GettingStarted/02-client/README.md)और [LLM क्लाइंट](./03-GettingStarted/03-llm-client/README.md)। इसके बाद जानें [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [स्ट्रीम करने योग्य HTTP](./03-GettingStarted/06-http-streaming/README.md)और [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)। चाहें तो आज़माएँ [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) और अन्य [MCP होस्ट](./03-GettingStarted/12-mcp-hosts/README.md).
3. **सुरक्षित करें:** अध्ययन करें [सुरक्षा](./02-Security/README.md), [सरल प्रमाणीकरण](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)और [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **लागू करें:** जानें [परीक्षण](./03-GettingStarted/08-testing/README.md), [परिनियोजन](./03-GettingStarted/09-deployment/README.md), [व्यावहारिक कार्यान्वयन](./04-PracticalImplementation/README.md), [सर्वोत्तम अभ्यास](./08-BestPractices/README.md)और [केस स्टडी](./09-CaseStudy/README.md).
5. **आगे बढ़ें:** बाकी में से चुनें [उन्नत विषय](./05-AdvancedTopics/README.md), [समुदाय के योगदान](./06-CommunityContributions/README.md), [प्रारंभिक अपनाने के पाठ](./07-LessonsfromEarlyAdoption/README.md), [कार्यशाला](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [डेटाबेस लैब](./11-MCPServerHandsOnLabs/README.md)और [टूलिंग](./12-tooling/README.md)। चाहें तो जानें [उन्नत सर्वर उपयोग](./03-GettingStarted/10-advanced/README.md), [MRTR एलिसिटेशन](./05-AdvancedTopics/mcp-protocol-features/README.md)और [MCP ऐप्स](./03-GettingStarted/15-mcp-apps/README.md).

## पूरा पाठ्यक्रम

समय के आँकड़े योजना बनाने के अनुमान हैं, मापी गई अवधि नहीं, और इनमें सेटअप, डाउनलोड तथा क्लाउड संसाधनों की व्यवस्था शामिल नहीं है। इंडेक्स केवल नेविगेशन के लिए हैं, अतिरिक्त समयबद्ध पाठ नहीं। **शुरुआती स्तर** यह मानता है कि आपको MCP का कोई अनुभव नहीं है; **मध्यवर्ती स्तर** यह मानता है कि आप कोई स्थानीय टूल बना सकते हैं; **उन्नत स्तर** यह मानता है कि आप उसे सुरक्षित और परीक्षित कर सकते हैं। हर लिंक किए गए पाठ में उसकी अपनी पूर्वापेक्षाएँ दी गई हैं।

| मॉड्यूल | विषय | विवरण | लिंक | स्तर | अनुमानित समय |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP का परिचय | मॉडल कॉन्टेक्स्ट प्रोटोकॉल का अवलोकन और AI पाइपलाइनों में इसका महत्व | [और पढ़ें](./00-Introduction/README.md) | शुरुआती स्तर | 20–40 मिनट |
| 0.1 | MCP शब्दावली | होस्ट, क्लाइंट, सर्वर, खोज, प्राधिकरण और अन्य मुख्य शब्दों की सरल भाषा में परिभाषाएँ | [शब्दावली](./00-Introduction/glossary.md) | शुरुआती स्तर | संदर्भ |
| 01 | मुख्य अवधारणाओं की व्याख्या | MCP की मुख्य अवधारणाओं का गहन परिचय | [और पढ़ें](./01-CoreConcepts/README.md) | शुरुआती स्तर | 20–40 मिनट |
| 1.1 | MCP में क्या बदला है (2026-07-28) | वर्तमान विनिर्देश में स्टेटलेस प्रोटोकॉल, Extensions फ़्रेमवर्क और हटाई गई सुविधाएँ | [मार्गदर्शिका](./01-CoreConcepts/mcp-2026-07-28.md) | शुरुआती स्तर | 20–40 मिनट |
| 02 | MCP में सुरक्षा | सुरक्षा ख़तरे और सर्वोत्तम अभ्यास; एंटरप्राइज़ चेकलिस्ट वैकल्पिक हैं | [और पढ़ें](./02-Security/README.md) | शुरुआती स्तर | 20–40 मिनट |
| 2.1 | CIMD और DCR प्राधिकरण | सुरक्षित MCP सर्वर का उपयोग करके पसंदीदा CIMD पंजीकरण की तुलना हटाए गए DCR फ़ॉलबैक से करें | [नमूना](./02-Security/samples/cimd-dcr-auth/README.md) | उन्नत स्तर | 60–120 मिनट |
| 03 | MCP के साथ शुरुआत | पर्यावरण सेटअप, बुनियादी सर्वर/क्लाइंट, एकीकरण | [और पढ़ें](./03-GettingStarted/README.md) | शुरुआती स्तर | नेविगेशन |
| 3.1 | पहला सर्वर | अपना पहला MCP सर्वर बनाएँ | [मार्गदर्शिका](./03-GettingStarted/01-first-server/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.2 | पहला क्लाइंट | एक बुनियादी MCP क्लाइंट विकसित करें | [मार्गदर्शिका](./03-GettingStarted/02-client/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.3 | LLM वाला क्लाइंट | बड़े भाषा मॉडल एकीकृत करें | [मार्गदर्शिका](./03-GettingStarted/03-llm-client/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.4 | VS Code एकीकरण | VS Code में MCP सर्वर का उपयोग करें | [मार्गदर्शिका](./03-GettingStarted/04-vscode/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.5 | stdio सर्वर | stdio ट्रांसपोर्ट का उपयोग करके सर्वर बनाएँ | [मार्गदर्शिका](./03-GettingStarted/05-stdio-server/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.6 | HTTP स्ट्रीमिंग | MCP में HTTP स्ट्रीमिंग लागू करें | [मार्गदर्शिका](./03-GettingStarted/06-http-streaming/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.7 | Microsoft Foundry Toolkit | MCP के साथ Microsoft Foundry Toolkit का उपयोग करें | [मार्गदर्शिका](./03-GettingStarted/07-aitk/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.8 | परीक्षण | अपने MCP सर्वर कार्यान्वयन का परीक्षण करें | [मार्गदर्शिका](./03-GettingStarted/08-testing/README.md) | मध्यवर्ती स्तर | 45–90 मिनट |
| 3.9 | परिनियोजन | MCP सर्वर को प्रोडक्शन में परिनियोजित करें | [मार्गदर्शिका](./03-GettingStarted/09-deployment/README.md) | मध्यवर्ती स्तर | 60–120 मिनट |
| 3.10 | उन्नत सर्वर उपयोग | उन्नत सुविधाओं के उपयोग और बेहतर आर्किटेक्चर के लिए उन्नत सर्वर उपयोग करें | [मार्गदर्शिका](./03-GettingStarted/10-advanced/README.md) | उन्नत स्तर | 60–120 मिनट |
| 3.11 | सरल प्रमाणीकरण | शुरुआत से प्रमाणीकरण और RBAC सिखाने वाला अध्याय | [मार्गदर्शिका](./03-GettingStarted/11-simple-auth/README.md) | मध्यवर्ती स्तर | 60–120 मिनट |
| 3.12 | MCP होस्ट | Claude Desktop, Cursor, Cline और अन्य MCP होस्ट कॉन्फ़िगर करें | [मार्गदर्शिका](./03-GettingStarted/12-mcp-hosts/README.md) | शुरुआती स्तर | 45–90 मिनट |
| 3.13 | MCP Inspector | Inspector टूल से MCP सर्वर डीबग करें और उनका परीक्षण करें | [मार्गदर्शिका](./03-GettingStarted/13-mcp-inspector/README.md) | शुरुआती स्तर | 30–45 मिनट |
| 3.14 | किसी उपयोगकर्ता या मॉडल से पूछें (स्थानांतरित) | पुराने बुकमार्क के लिए रखा गया: 3.18 में उपयोगकर्ता से पूछें, 5.6 या 3.3 में मॉडल से पूछें | [अब आगे कहाँ जाएँ](./03-GettingStarted/14-sampling/README.md) | संदर्भ | 5 मिनट |
| 3.15 | MCP ऐप्स | MCP ऐप्स बनाएँ | [मार्गदर्शिका](./03-GettingStarted/15-mcp-apps/README.md) | उन्नत स्तर | 60–120 मिनट |
| 3.16 | Foundry Toolbox क्या है? | **वैकल्पिक – क्लाउड आवश्यक.** MCP Inspector और Python के साथ Microsoft Foundry टूलबॉक्स में टूल सूचीबद्ध करें; इसके लिए Azure की आवश्यकता है (सशुल्क संसाधन) | [मार्गदर्शिका](./03-GettingStarted/16-foundry-toolbox/README.md) | मध्यवर्ती स्तर | 30–45 मिनट |
| 3.17 | स्टेटलेस अनुरोध और स्पष्ट हैंडल | डिस्कवरी, मेटाडेटा, कॉलर-बाउंड बास्केट और राउंड-रॉबिन रूटिंग के पीछे दो प्रतिकृतियाँ; Python, TypeScript, C#साथ ही कोर एक्सचेंज के Java और Rust पोर्ट | [गाइड](./03-GettingStarted/17-stateless-core/README.md) | मध्यम | 45–60 मिनट |
| 3.18 | कई राउंड-ट्रिप वाला उपयोगकर्ता इनपुट | एलिसिटेशन, स्पष्ट सहमति, सुरक्षित निरंतरता स्थिति और सुरक्षित पुनःप्रयास; URL मोड ब्राउज़र में क्रेडेंशियल उजागर किए बिना पूछता है; Python, TypeScript, C#साथ ही Java URL-मोड समतुल्यता क्लाइंट | [गाइड](./03-GettingStarted/18-multi-round-trip/README.md) | मध्यम | 45–60 मिनट |
| 3.19 | सब्सक्रिप्शन और परिवर्तन इवेंट | परिवर्तनों पर नज़र रखें, पुष्टि करें, फ़िल्टर करें, स्ट्रीम टूटने के बाद फिर से सुनें और ऑपरेशन कुंजी से पुनःप्रयासों की डुप्लिकेट प्रविष्टियाँ हटाएँ; Python | [गाइड](./03-GettingStarted/19-subscriptions/README.md) | मध्यम | 30–45 मिनट |
| 3.20 | नवंबर के पीयर को माइग्रेट करें | पुराने और नए पीयर की जाँच करें, केवल अनुमति होने पर फ़ॉलबैक करें और प्राधिकरण त्रुटि पर कभी नहीं, तथा वायर ट्रेस से साबित करें कि कौन-सा संशोधन चला; Python लैब, Python, TypeScript, C के माइग्रेशन कार्ड सहित#Java और Rust | [गाइड](./03-GettingStarted/20-migrate-legacy-peer/README.md) | उन्नत | 60–75 मिनट |
| 04 | व्यावहारिक कार्यान्वयन | SDK, डीबगिंग, परीक्षण, पुनःप्रयोग योग्य प्रॉम्प्ट टेम्पलेट | [और पढ़ें](./04-PracticalImplementation/README.md) | मध्यम | 60–120 मिनट |
| 4.1 | पृष्ठांकन | कर्सर-आधारित पृष्ठांकन से बड़े परिणाम समूह सँभालें | [गाइड](./04-PracticalImplementation/pagination/README.md) | मध्यम | 45–90 मिनट |
| 4.2 | कैशिंग | किसी टेनेंट का डेटा साझा किए बिना कैटलॉग कैश करें: `ttlMs`, `cacheScope`प्राधिकरण संदर्भ के अनुसार निजी कैश और परिवर्तन होने पर अमान्यकरण | [गाइड](./04-PracticalImplementation/caching/README.md) | मध्यम | 30–45 मिनट |
| 05 | MCP के उन्नत विषय | मल्टी-मोडल AI, स्केलिंग, एंटरप्राइज़ उपयोग | [और पढ़ें](./05-AdvancedTopics/README.md) | उन्नत | नेविगेशन |
| 5.1 | Azure एकीकरण | Azure के साथ MCP एकीकरण | [गाइड](./05-AdvancedTopics/mcp-integration/README.md) | उन्नत | 60–120 मिनट |
| 5.2 | मल्टी-मोडैलिटी | कई मोडैलिटी के साथ काम करना | [गाइड](./05-AdvancedTopics/mcp-multi-modality/README.md) | उन्नत | 60–120 मिनट |
| 5.3 | OAuth2 डेमो | OAuth2 प्रमाणीकरण लागू करें | [गाइड](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | मध्यम | 60–120 मिनट |
| 5.4 | स्पष्ट संदर्भ | आर्ग्युमेंट, रिसोर्स URI और सर्वर द्वारा जारी हैंडल का उपयोग करें; MCP में पुराने Roots अब अप्रचलित हैं `2026-07-28` | [गाइड](./05-AdvancedTopics/mcp-root-contexts/README.md) | उन्नत | 60–120 मिनट |
| 5.5 | रूटिंग | MCP रूटिंग रणनीतियाँ | [गाइड](./05-AdvancedTopics/mcp-routing/README.md) | उन्नत | 60–120 मिनट |
| 5.6 | किसी मॉडल को सीधे कॉल करें | लागत सीमाओं और अलग सहमति के साथ सीधे मॉडल प्रदाता से जनरेट करें; MCP में पुराना Sampling अब अप्रचलित है `2026-07-28` | [गाइड](./05-AdvancedTopics/mcp-sampling/README.md) | उन्नत | 60–120 मिनट |
| 5.7 | स्केलिंग | MCP कार्यान्वयनों को स्केल करें | [गाइड](./05-AdvancedTopics/mcp-scaling/README.md) | उन्नत | 60–120 मिनट |
| 5.8 | सुरक्षा | सुरक्षा से जुड़े उन्नत विचार | [गाइड](./05-AdvancedTopics/mcp-security/README.md) | उन्नत | 60–120 मिनट |
| 5.9 | वेब खोज | वेब खोज क्षमताएँ लागू करें | [गाइड](./05-AdvancedTopics/web-search-mcp/README.md) | उन्नत | 60–120 मिनट |
| 5.10 | रीयल-टाइम स्ट्रीमिंग | रीयल-टाइम स्ट्रीमिंग कार्यक्षमता बनाएँ | [गाइड](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | उन्नत | 60–120 मिनट |
| 5.11 | रीयल-टाइम खोज | रीयल-टाइम खोज लागू करें | [गाइड](./05-AdvancedTopics/mcp-realtimesearch/README.md) | उन्नत | 60–120 मिनट |
| 5.12 | Entra ID प्रमाणीकरण | Microsoft Entra ID से प्रमाणीकरण | [गाइड](./05-AdvancedTopics/mcp-security-entra/README.md) | मध्यम | 60–120 मिनट |
| 5.13 | Foundry एकीकरण | Microsoft Foundry के साथ एकीकृत करें | [गाइड](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | उन्नत | 60–120 मिनट |
| 5.14 | संदर्भ अभियांत्रिकी | प्रभावी संदर्भ अभियांत्रिकी की तकनीकें | [गाइड](./05-AdvancedTopics/mcp-contextengineering/README.md) | उन्नत | 60–120 मिनट |
| 5.15 | MCP कस्टम ट्रांसपोर्ट | कस्टम ट्रांसपोर्ट कार्यान्वयन | [गाइड](./05-AdvancedTopics/mcp-transport/README.md) | उन्नत | 60–120 मिनट |
| 5.16 | प्रोटोकॉल सुविधाएँ | प्रगति सूचनाएँ, रद्दीकरण, रिसोर्स टेम्पलेट | [गाइड](./05-AdvancedTopics/mcp-protocol-features/README.md) | उन्नत | 60–120 मिनट |
| 5.17 | विरोधात्मक मल्टी-एजेंट तर्क-वितर्क | दो एजेंट साझा MCP टूल का उपयोग करके विपरीत पक्षों पर बहस करते हैं, जिसका मूल्यांकन एक निर्णायक एजेंट करता है | [गाइड](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | उन्नत | 60–120 मिनट |
| 5.18 | Foundry Toolbox के साथ होस्ट किया गया एजेंट | **वैकल्पिक – क्लाउड आवश्यक.** Foundry toolbox का उपयोग करने वाला Python या .NET होस्ट किया गया एजेंट, जिसमें कॉलर-साइड अनुमोदन जाँच, संस्करण पिनिंग और टूल खोज शामिल है; Azure आवश्यक (सशुल्क संसाधन) | [गाइड](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | उन्नत | 60–90 मिनट |
| 5.19 | बीटा एक्सटेंशन | **वैकल्पिक.** जीवनचक्र चरण के अनुसार Skills, Server Cards और Events की तुलना करें; स्थानीय poll-mode Events फ़िक्स्चर चलाएँ | [गाइड](./05-AdvancedTopics/mcp-beta-extensions/README.md) | उन्नत | 45–60 मिनट |
| 5.20 | Tasks एक्सटेंशन | वादा नहीं, बल्कि टास्क लौटाएँ: शामिल होने की सहमति दें, पोल करें, इनपुट दें, रद्द करें और रीस्टार्ट के बाद फिर से शुरू करें (बीटा एक्सटेंशन); Python, C# | [गाइड](./05-AdvancedTopics/mcp-tasks/README.md) | उन्नत | 60–75 मिनट |
| 5.21 | गेटवे नीति | उस अनुरोध को अधिकृत करें जिसे गेटवे वास्तव में आगे भेजता है: रूटिंग और `Mcp-Param-*` हेडर की बॉडी से तुलना करें, टोकन से प्राधिकरण करें, स्कोप का स्तर बढ़ाएँ, W3C ट्रेस संदर्भ आगे भेजें और खोए हुए लेखन का सुरक्षित रूप से पुनःप्रयास करें; Python, TypeScript; वैकल्पिक APIM नीति | [गाइड](./05-AdvancedTopics/mcp-gateway-policy/README.md) | उन्नत | 75–90 मिनट |
| 5.22 | एंटरप्राइज़ प्रमाणीकरण (वैकल्पिक) | यह टोकन किसने जारी किया, और किसके लिए? उपयोगकर्ता प्रतिनिधिमंडल, क्लाइंट क्रेडेंशियल (M2M) और Enterprise-Managed Authorization ID-JAG एक्सचेंज की तुलना जारीकर्ता और ऑडियंस के आधार पर करें; केवल स्थानीय जारीकर्ता; Python, TypeScript | [गाइड](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | उन्नत | 60–90 मिनट |
| 06 | समुदाय का योगदान | MCP इकोसिस्टम में योगदान कैसे दें | [गाइड](./06-CommunityContributions/README.md) | मध्यम | 20–40 मिनट |
| 6.1 | डिस्कवर का अर्थ भरोसा नहीं है | रजिस्ट्री सूची को मान्य करें, टूल परिभाषाएँ पिन करें और डिस्कवरी को अनुमतियों से अलग रखें | [गाइड](./06-CommunityContributions/discover-vs-trust/README.md) | मध्यम | 45–60 मिनट |
| 07 | शुरुआती अपनाने से मिली सीख | वास्तविक दुनिया के कार्यान्वयन की कहानियाँ | [गाइड](./07-LessonsfromEarlyAdoption/README.md) | मध्यम | 20–40 मिनट |
| 7.1 | Microsoft MCP सर्वर | Microsoft MCP सर्वर के उदाहरण देखें | [गाइड](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | मध्यम | 20–40 मिनट |
| 08 | MCP के सर्वोत्तम अभ्यास | प्रदर्शन, दोष-सहनशीलता, लचीलापन | [गाइड](./08-BestPractices/README.md) | मध्यम | 20–40 मिनट |
| 8.1 | विश्वसनीयता साइडकार | विश्वसनीयता पैटर्न देखें | [गाइड](./08-BestPractices/reliability-sidecars/README.md) | मध्यम | 60–120 मिनट |
| 8.2 | टूल डिज़ाइन | ऐसे टूल डिज़ाइन करें जिन्हें मॉडल चुन सके और क्लाइंट भरोसेमंद मान सके: संरचित परिणाम, स्कीमा सीमाएँ, पिन की गई परिभाषाएँ | [गाइड](./08-BestPractices/tool-design/README.md) | मध्यम | 60–90 मिनट |
| 09 | MCP केस स्टडी | व्यावहारिक कार्यान्वयन उदाहरण | [गाइड](./09-CaseStudy/README.md) | मध्यम | 20–40 मिनट |
| 9.1 | दस्तावेज़ीकरण MCP केस स्टडी | दस्तावेज़ीकरण सर्वर का परिदृश्य देखें | [गाइड](./09-CaseStudy/docs-mcp/README.md) | मध्यम | 45–90 मिनट |
| 10 | व्यावहारिक कार्यशाला | Microsoft Foundry Toolkit के साथ MCP सर्वर बनाना | [कार्यशाला](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | मध्यम | नेविगेशन |
| 10.1 | मॉडल और एजेंट | मॉडल और एजेंट देखें | [लैब 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | मध्यम | 45–90 मिनट |
| 10.2 | ब्राउज़र एजेंट | ब्राउज़र एजेंट कनेक्ट करें | [लैब 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | मध्यम | 45–90 मिनट |
| 10.3 | मौसम सर्वर | मौसम सर्वर बनाएँ | [लैब 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | मध्यम | 45–90 मिनट |
| 10.4 | विकास वर्कफ़्लो | Git और एडिटर वर्कफ़्लो स्वचालित करें | [लैब 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | मध्यम | 45–90 मिनट |
| 11 | MCP सर्वर डेटाबेस एकीकरण | PostgreSQL एकीकरण के लिए 13 लैब वाला व्यापक व्यावहारिक शिक्षण पथ | [लैब](./11-MCPServerHandsOnLabs/README.md) | उन्नत | नेविगेशन |
| 11.1 | परिचय | डेटाबेस एकीकरण और रिटेल एनालिटिक्स उपयोग-मामले के साथ MCP का अवलोकन | [लैब 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.2 | कोर आर्किटेक्चर | MCP सर्वर आर्किटेक्चर, डेटाबेस लेयर और सुरक्षा पैटर्न को समझना | [लैब 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.3 | सुरक्षा और मल्टी-टेनेंसी | रो लेवल सिक्योरिटी, प्रमाणीकरण और मल्टी-टेनेंट डेटा पहुँच | [लैब 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.4 | पर्यावरण सेटअप | विकास परिवेश, Docker और Azure संसाधन सेट अप करना | [लैब 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.5 | डेटाबेस डिज़ाइन | PostgreSQL सेटअप, रिटेल स्कीमा डिज़ाइन और नमूना डेटा | [लैब 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.6 | MCP सर्वर कार्यान्वयन | डेटाबेस एकीकरण वाला सर्वर बनाना | [लैब 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.7 | टूल विकास | डेटाबेस क्वेरी टूल और स्कीमा आत्मनिरीक्षण बनाना | [लैब 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.8 | सिमेंटिक खोज | Azure OpenAI और pgvector के साथ वेक्टर एम्बेडिंग लागू करना | [लैब 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.9 | परीक्षण और डीबगिंग | परीक्षण रणनीतियाँ, डीबगिंग टूल और सत्यापन के तरीके | [लैब 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.10 | VS Code एकीकरण | VS Code MCP एकीकरण और AI Chat उपयोग कॉन्फ़िगर करना | [लैब 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.11 | परिनियोजन रणनीतियाँ | Docker परिनियोजन, Azure Container Apps और स्केलिंग संबंधी विचार | [लैब 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.11a | दो वास्तविक प्रतिकृतियाँ | **वैकल्पिक.** साझा स्टोर के साथ दो प्रतिकृति प्रक्रियाओं पर एक ही कॉल चलाएँ, उनमें से एक को पुनर्चक्रित करें, सुरक्षित रूप से पुनःप्रयास करें और ट्रेस का सहसंबंध करें; वैकल्पिक बजट-सीमित Azure टेम्पलेट | [गाइड](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | उन्नत | 45–60 मिनट |
| 11.12 | निगरानी | Application Insights, लॉगिंग, प्रदर्शन निगरानी | [लैब 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 11.13 | सर्वोत्तम अभ्यास | प्रदर्शन अनुकूलन, सुरक्षा सुदृढ़ीकरण और प्रोडक्शन सुझाव | [लैब 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | उन्नत | प्रत्येक 45–90 मिनट |
| 12 | टूलिंग | MCP सर्वर को होस्ट एप्लिकेशन से कनेक्ट करें | [गाइड](./12-tooling/README.md) | मध्यम | 20–40 मिनट |
| 12.1 | Copilot ऐप | Copilot ऐप में MCP सर्वर का उपयोग करें | [गाइड](./12-tooling/01-copilot-app/README.md) | मध्यम | 45–90 मिनट |

## नमूना कोड प्रोजेक्ट

शुरुआत के लिए कैलकुलेटर का कोई नमूना चुनें, फिर व्यावहारिक कार्यान्वयनों को देखें।

### बुनियादी MCP कैलकुलेटर नमूने

| भाषा | विवरण | लिंक |
|----------|-------------|------|
| C# | MCP सर्वर का उदाहरण | [कोड देखें](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP कैलकुलेटर | [कोड देखें](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP डेमो | [कोड देखें](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP सर्वर | [कोड देखें](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP उदाहरण | [कोड देखें](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP उदाहरण | [कोड देखें](./03-GettingStarted/samples/rust/README.md) |

### उन्नत MCP कार्यान्वयन

| भाषा | विवरण | लिंक |
|----------|-------------|------|
| C# | उन्नत नमूना | [कोड देखें](./04-PracticalImplementation/samples/csharp/README.md) |
| Java with Spring | कंटेनर ऐप उदाहरण | [कोड देखें](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | उन्नत नमूना | [कोड देखें](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | जटिल कार्यान्वयन | [कोड देखें](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | कंटेनर नमूना | [कोड देखें](./04-PracticalImplementation/samples/typescript/README.md) |

## आवश्यक पृष्ठभूमि

MCP एक प्रोटोकॉल है: जानकारी के आदान-प्रदान के लिए नियमों का साझा समूह। एक MCP **होस्ट** ऐसा एप्लिकेशन है जो किसी मॉडल के साथ होने वाले संवाद को प्रबंधित करता है और प्रत्येक MCP **क्लाइंट** बनाता है, जिससे वह प्रत्येक MCP **सर्वर** से जुड़ता है। प्रत्येक क्लाइंट ठीक एक सर्वर से संवाद करता है। सर्वर टूल, संसाधन और प्रॉम्प्ट जैसी क्षमताएँ उपलब्ध कराते हैं। मॉडल स्वयं MCP क्लाइंट नहीं है।

## सहायता और संसाधन

- इसका उपयोग करें: [अध्ययन मार्गदर्शिका](./study_guide.md) दृश्य मानचित्र और सुझाए गए अध्ययन पथों के लिए, [शब्दावली](./00-Introduction/glossary.md) अपरिचित शब्दों के लिए, और [परिवर्तन-लॉग](./changelog.md) पाठ्यक्रम के अपडेट के लिए।
- शामिल हों [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) MCP पर चर्चा करने के लिए, या यहाँ जाएँ [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) उत्पाद संबंधी प्रतिक्रिया और समस्याओं के लिए।
- देखें [MCP दस्तावेज़](https://modelcontextprotocol.io/) और [MCP समुदाय](https://modelcontextprotocol.io/community/communication).

### बहुभाषी समर्थन

#### अनुवादों का रखरखाव किया जाता है [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बल्गेरियाई](../bg/README.md) | [बर्मी (म्यांमार)](../my/README.md) | [चीनी (सरलीकृत)](../zh-CN/README.md) | [चीनी (पारंपरिक, हांगकांग)](../zh-HK/README.md) | [चीनी (पारंपरिक, मकाऊ)](../zh-MO/README.md) | [चीनी (पारंपरिक, ताइवान)](../zh-TW/README.md) | [क्रोएशियाई](../hr/README.md) | [चेक](../cs/README.md) | [डेनिश](../da/README.md) | [डच](../nl/README.md) | [एस्टोनियाई](../et/README.md) | [फ़िनिश](../fi/README.md) | [फ़्रेंच](../fr/README.md) | [जर्मन](../de/README.md) | [यूनानी](../el/README.md) | [हिब्रू](../he/README.md) | [हिंदी](./README.md) | [हंगेरियाई](../hu/README.md) | [इंडोनेशियाई](../id/README.md) | [इतालवी](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड़](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाई](../ko/README.md) | [लिथुआनियाई](../lt/README.md) | [मलय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](../ne/README.md) | [नाइजीरियाई पिजिन](../pcm/README.md) | [नॉर्वेजियन](../no/README.md) | [फ़ारसी (फ़ारसी)](../fa/README.md) | [पोलिश](../pl/README.md) | [पुर्तगाली (ब्राज़ील)](../pt-BR/README.md) | [पुर्तगाली (पुर्तगाल)](../pt-PT/README.md) | [पंजाबी (गुरमुखी)](../pa/README.md) | [रोमानियाई](../ro/README.md) | [रूसी](../ru/README.md) | [सर्बियाई (सिरिलिक)](../sr/README.md) | [स्लोवाक](../sk/README.md) | [स्लोवेनियाई](../sl/README.md) | [स्पैनिश](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्वीडिश](../sv/README.md) | [टैगालोग (फ़िलिपीनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [तुर्की](../tr/README.md) | [यूक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [वियतनामी](../vi/README.md)

> **स्थानीय रूप से क्लोन करना पसंद है??**
>
> इस रिपॉज़िटरी में 50 से अधिक भाषाओं के अनुवाद शामिल हैं, जिससे डाउनलोड का आकार काफी बढ़ जाता है। अनुवादों के बिना क्लोन करने के लिए, sparse checkout का उपयोग करें:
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
> इससे आपको पाठ्यक्रम पूरा करने के लिए आवश्यक सभी चीज़ें मिल जाएँगी और डाउनलोड भी बहुत तेज़ होगा।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 शिक्षण समुदाय में योगदान

आप जैसे शिक्षार्थियों के योगदान से यह पाठ्यक्रम और बेहतर होता है! चाहे आप किसी टाइपो को ठीक कर रहे हों, किसी व्याख्या को अधिक स्पष्ट बनाने का सुझाव दे रहे हों या कोई नया उदाहरण जोड़ रहे हों, आपका योगदान अन्य शुरुआती लोगों को सफल होने में मदद करता है।

Microsoft Valued Professional को धन्यवाद [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) कोड नमूने देने के लिए।

योगदान की प्रक्रिया को स्वागतपूर्ण और सहयोगी बनाने के लिए डिज़ाइन किया गया है। अधिकांश योगदानों के लिए Contributor License Agreement (CLA)की आवश्यकता होती है, लेकिन स्वचालित टूल आपको आसानी से पूरी प्रक्रिया से गुज़ारेंगे।

## 📜 ओपन सोर्स शिक्षण

यह पूरा पाठ्यक्रम MIT [लाइसेंस](../../LICENSE)के अंतर्गत उपलब्ध है, यानी आप इसका स्वतंत्र रूप से उपयोग, संशोधन और साझा कर सकते हैं। इससे MCP के ज्ञान को हर जगह के डेवलपरों के लिए सुलभ बनाने के हमारे मिशन को समर्थन मिलता है।
## 🤝 योगदान के दिशानिर्देश

यह परियोजना योगदान और सुझावों का स्वागत करती है। अधिकांश योगदानों के लिए आपको एक
Contributor License Agreement (CLA) पर सहमत होना होगा, जिसमें आप घोषित करते हैं कि आपके पास हमें यह अधिकार देने का अधिकार है और आप वास्तव में हमें यह अधिकार देते हैं
आपके योगदान का उपयोग करने के। विवरण के लिए, यहाँ जाएँ <https://cla.opensource.microsoft.com>.

जब आप पुल अनुरोध सबमिट करते हैं, तो CLA बॉट स्वचालित रूप से यह निर्धारित करेगा कि आपको
CLA देना होगा या नहीं और PR को उचित रूप से अपडेट करेगा (जैसे, स्थिति जाँच, टिप्पणी)। बस इन निर्देशों का पालन करें
जो बॉट द्वारा दिए जाएँगे। हमारे CLA का उपयोग करने वाले सभी रिपॉज़िटरी में आपको यह केवल एक बार करना होगा।

इस परियोजना ने अपनाया है [Microsoft Open Source Code of Conduct](https://opensource.microsoft.com/codeofconduct/).
अधिक जानकारी के लिए देखें [Code of Conduct FAQ](https://opensource.microsoft.com/codeofconduct/faq/) या
संपर्क करें [opencode@microsoft.com](mailto:opencode@microsoft.com) किसी भी अतिरिक्त प्रश्न या टिप्पणी के लिए।

---

*क्या आप अपनी MCP यात्रा शुरू करने के लिए तैयार हैं? शुरुआत करें [मॉड्यूल 00 - MCP का परिचय](./00-Introduction/README.md) और Model Context Protocol विकास की दुनिया में अपना पहला कदम बढ़ाएँ!*



## 🎒 अन्य पाठ्यक्रम
हमारी टीम अन्य पाठ्यक्रम भी तैयार करती है! देखें:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![शुरुआती लोगों के लिए LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![शुरुआती लोगों के लिए LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![शुरुआती लोगों के लिए LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेंट
[![शुरुआती लोगों के लिए AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI एजेंट](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### जनरेटिव AI शृंखला
[![शुरुआती लोगों के लिए जनरेटिव AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![जनरेटिव AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### मुख्य शिक्षण
[![शुरुआती लोगों के लिए ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए डेटा साइंस](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![शुरुआती लोगों के लिए वेब डेवलपमेंट](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![शुरुआती लोगों के लिए XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृंखला
[![AI-सहायित प्रोग्रामिंग के लिए Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C के लिए Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot एडवेंचर](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
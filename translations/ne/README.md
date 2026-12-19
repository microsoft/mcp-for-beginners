# मोडेल कन्टेक्स्ट प्रोटोकल (MCP) शुरुआतीहरूका लागि

![MCP-for-beginners](../../translated_images/ne/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub योगदानकर्ताहरू](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub समस्याहरू](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub पुल अनुरोधहरू](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![PRs स्वागत छ](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP शीर्ष सूची](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub हेराइकर्ताहरू](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub फोर्कहरू](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub ताराहरू](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

यो खुला-स्रोत पाठ्यक्रमले मोडेल कन्टेक्स्ट प्रोटोकलका आधारभूत कुराहरू परिचय गराउँछ (MCP) .NET मा वास्तविक संसारका, बहुभाषिक उदाहरणहरूमार्फत (C#), Java, TypeScript, JavaScript, Rust र Python। यो विकासकर्ताहरूका लागि बनाइएको हो र पहिलो अनुरोधमा आधारित सर्भरदेखि खोज, प्राधिकरण, परीक्षण, डिप्लोयमेन्ट, राउटिङ र स्केलिङसम्म मोड्युलर, स्केलेबल र सुरक्षित AI कार्यप्रवाह निर्माण गर्ने व्यावहारिक प्रविधिमा केन्द्रित छ।

## तपाईंले के सिक्नुहुनेछ

- MCP होस्ट, क्लाइन्ट, सर्भर र तिनका क्षमताहरू व्याख्या गर्नुहोस्।
- MCP को स्टेटलेस, अनुरोधमा आधारित मोडेल कसरी काम गर्छ भनेर व्याख्या गर्नुहोस्: सेटअप गर्नुपर्ने कुनै सत्र हुँदैन, सर्भरहरूले आफूलाई `server/discover`प्रयोग गरेर वर्णन गर्छन्, र प्रत्येक अनुरोधमा आफ्नै मेटाडेटा हुन्छ।
- MCP सर्भर निर्माण र परीक्षण गर्नुहोस् अनि क्लाइन्ट जडान गर्नुहोस्।
- MCP अनुप्रयोगहरूमा सुरक्षा अभ्यासहरू लागू गर्नुहोस्।
- व्यावहारिक परियोजनाहरूमा MCP प्रयोग गर्नुहोस् र उन्नत ढाँचाहरू अन्वेषण गर्नुहोस्।

## छिटो सुरु गर्नुहोस्

तपाईंलाई प्रोग्रामिङको आधारभूत ज्ञान, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)र [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)चाहिन्छ, जसमा npm समावेश छ।

1. रिपोजिटरी क्लोन गर्नुहोस् र VS Code मा खोल्नुहोस्:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   अनुवादहरूबिनाको डाउनलोडका लागि [बहुभाषा समर्थन](#multi-language-support).
2. स्थापना र बिल्ड गर्नुहोस् [TypeScript first-server नमुना](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. नमुना अनुसार `npm run inspector` चलाउनुहोस्। प्याच गरिएको Inspector 2.18.0 संस्करण प्रयोग गर्नुहोस्, आधुनिक प्रोटोकल चयन गर्नुहोस्, जडान गर्नुहोस् र `add` आह्वान गर्नुहोस् `1` र `2`; नतिजा `3`हुनुपर्छ। [Inspector मार्गदर्शिका](./03-GettingStarted/13-mcp-inspector/README.md) ले उपकरण र 2.17.0 सुरक्षा सल्लाहबारे व्याख्या गर्छ।

   यदि तपाईंको रजिस्ट्रीबाट Inspector प्याकेज उपलब्ध छैन भने, [स्रोतबाट बिल्ड गर्ने निर्देशनहरू](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)पालना गर्नुहोस्, त्यसपछि नमुना डाइरेक्टरीबाट यो आदेश चलाउनुहोस् र `<inspector-cli-path>` को ठाउँमा बिल्ड गरिएको CLI मार्ग राख्नुहोस्:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
४. यसपछि [पहिलो सर्भरको पाठ](./03-GettingStarted/01-first-server/README.md) र [सिकाइ यात्र](#your-learning-journey)जारी राख्नुहोस्। अर्को भाषा प्रयोग गर्न [क्याल्कुलेटर नमुना](#basic-mcp-calculator-samples)छान्नुहोस्, जस्तै [Python क्याल्कुलेटर](./03-GettingStarted/samples/python/README.md).

## MCP संस्करण

यो पाठ्यक्रमले लक्षित गरेको संस्करण [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)हो। MCP ले मितिमा आधारित प्रोटोकल संस्करणहरू प्रयोग गर्छ; थप जानकारीका लागि [विशिष्टताको संस्करण निर्धारण](https://modelcontextprotocol.io/specification/versioning) र [MCP मा के परिवर्तन भएको छ](./01-CoreConcepts/mcp-2026-07-28.md) हेर्नुहोस्।

संस्करण `2026-07-28` हटाउँछ `initialize` ह्यान्डशेक र `Mcp-Session-Id` प्रोटोकल सत्र। उपकरण बोलाउनुअघि सत्र खोल्नु पर्दैन: प्रत्येक अनुरोधमा प्रोटोकल संस्करण र क्लाइन्टका क्षमताहरू समावेश हुन्छन्, र सर्भरले के समर्थन गर्छ भन्ने जान्न क्लाइन्टले पहिले `server/discover` चलाउन सक्छ। अनुप्रयोगहरूले अझै पनि आफ्नै अवस्था राख्न सक्छन्; MCP ले प्रोटोकलमार्फत त्यो बोक्नुपर्ने आवश्यकता मात्र राख्दैन। पुरानो व्यवहार जानाजानी कायम राख्ने पाठहरूलाई लेगेसी भनेर चिनाइएको छ।

## हालको अवस्था

डिसेम्बर ४, २०२६ सम्म, मोड्युल 00-12 का पाठहरू र पहिलो-पक्षका नमुनाहरूले MCP `2026-07-28`लाई लक्षित गर्छन्। पाठहरूमा उल्लेख गरिएका बाह्य सर्भर, होस्ट र प्रदायकहरूले अन्य संशोधनहरू समर्थन गर्न सक्छन्।

- **स्वचालित जाँचहरू:** द [नमुना प्रमाणीकरण कार्यप्रवाह](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([परिभाषा](../../.github/workflows/samples-ci.yml)) मा ६० वटा काम सफल भयो `main` कमिटमा `7977ad14`; एउटा सर्ताधीन काम छोडियो। यसमा Rust, Java, JavaScript र TypeScript, .NET तथा Python समावेश छन्। केही काम साझा परीक्षण समूह हुन् जसले धेरै नमुनाहरू समेट्छन्। पछिल्ला परिवर्तनहरू तिनका आफ्नै पुल अनुरोधहरूमा प्रमाणीकरण गरिन्छन्।
- **जाँचहरूले प्रमाणित नगर्ने कुरा:** तिनले अफलाइन बिल्ड र परीक्षण चलाउँछन्। पाठहरूका सबै कोड स्निपेट चलाउँदैनन्, र लाइभ मोडेल वा क्लाउड प्रदायक, साइन-इन प्रक्रिया वा ग्राफिकल उपकरणहरू परीक्षण गर्दैनन्। आफ्नै खाता वा स्रोत चाहिने चरणहरूका लागि प्रत्येक पाठका पूर्वापेक्षाहरू जाँच्नुहोस्।
- **विवरण र इतिहास:** द [परिवर्तन सूची](./changelog.md) ले पाठ्यक्रमका परिवर्तनहरू मितिअनुसार सूचीबद्ध गर्छ। [उपाय प्रतिवेदन](./REMEDIATION_REPORT.md) ले प्रमाणीकरणको दायरा र बाँकी रहेका कमीहरू अभिलेख गर्छ, र [लेखापरीक्षण प्रतिवेदन](./AUDIT_REPORT.md) डिसेम्बर २ को ऐतिहासिक आधाररेखा हो।
- **अनुवादहरू:** अङ्ग्रेजी फाइलहरू मात्र हातैले अद्यावधिक गरिन्छन्। अनुवादित प्रतिहरू स्वतः बनाइन्छन् र हालका अङ्ग्रेजी परिवर्तनभन्दा पछि हुन सक्छन्।

## तपाईंको सिकाइ यात्रा

यी चरणहरू क्रमैसँग पालना गर्नुहोस्, वा विषय छान्न पाठ्यक्रम तालिका प्रयोग गर्नुहोस्।

1. **बुझ्नुहोस्:** बाट सुरु गर्नुहोस् [परिचय](./00-Introduction/README.md) र [मुख्य अवधारणाहरू](./01-CoreConcepts/README.md).
2. **निर्माण गर्नुहोस्:** बनाउनुहोस् [पहिलो सर्भर](./03-GettingStarted/01-first-server/README.md), [क्लाइन्ट](./03-GettingStarted/02-client/README.md)र [LLM क्लाइन्ट](./03-GettingStarted/03-llm-client/README.md)। त्यसपछि अन्वेषण गर्नुहोस् [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)र [Inspector](./03-GettingStarted/13-mcp-inspector/README.md)। चाहेमा [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) र अन्य [MCP होस्टहरू](./03-GettingStarted/12-mcp-hosts/README.md).
3. **सुरक्षित गर्नुहोस्:** अध्ययन गर्नुहोस् [सुरक्षा](./02-Security/README.md), [सरल प्रमाणीकरण](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)र [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **लागू गर्नुहोस्:** अन्वेषण गर्नुहोस् [परीक्षण](./03-GettingStarted/08-testing/README.md), [डिप्लोयमेन्ट](./03-GettingStarted/09-deployment/README.md), [व्यावहारिक कार्यान्वयन](./04-PracticalImplementation/README.md), [उत्कृष्ट अभ्यासहरू](./08-BestPractices/README.md)र [केस अध्ययनहरू](./09-CaseStudy/README.md).
5. **अझ अगाडि बढ्नुहोस्:** बाँकीमध्ये छान्नुहोस् [उन्नत विषयहरू](./05-AdvancedTopics/README.md), [समुदायका योगदानहरू](./06-CommunityContributions/README.md), [प्रारम्भिक ग्रहणसम्बन्धी पाठहरू](./07-LessonsfromEarlyAdoption/README.md), [कार्यशाला](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [डाटाबेस प्रयोगशालाहरू](./11-MCPServerHandsOnLabs/README.md)र [उपकरणहरू](./12-tooling/README.md)। चाहेमा अन्वेषण गर्नुहोस् [उन्नत सर्भर प्रयोग](./03-GettingStarted/10-advanced/README.md), [MRTR अनुरोध](./05-AdvancedTopics/mcp-protocol-features/README.md)र [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## पूर्ण पाठ्यक्रम

समयहरू अनुमानित योजना समय हुन्, मापन गरिएका अवधि होइनन्; सेटअप, डाउनलोड र क्लाउड प्रावधान समय समावेश छैन। अनुक्रमणिका नेभिगेसनका लागि हुन्, अतिरिक्त समय लाग्ने पाठ होइनन्। **शुरुआती** ले MCP अनुभव नभएको मान्छ; **मध्यम** ले स्थानीय उपकरण बनाउन सक्ने मान्छ; **उन्नत** ले त्यसलाई सुरक्षित र परीक्षण गर्न सक्ने मान्छ। प्रत्येक लिङ्क गरिएको पाठका आफ्नै पूर्वापेक्षाहरू छन्।

| मोड्युल | विषय | विवरण | लिङ्क | स्तर | अनुमानित समय |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP को परिचय | मोडेल कन्टेक्स्ट प्रोटोकलको परिचय र AI पाइपलाइनहरूमा यसको महत्त्व | [थप पढ्नुहोस्](./00-Introduction/README.md) | शुरुआती | २०–४० मिनेट |
| 0.1 | MCP शब्दावली | होस्ट, क्लाइन्ट, सर्भर, खोज, प्राधिकरण र अन्य मुख्य शब्दहरूको सरल भाषाका परिभाषा | [शब्दावली](./00-Introduction/glossary.md) | शुरुआती | सन्दर्भ |
| 01 | मुख्य अवधारणाहरूको व्याख्या | MCP का मुख्य अवधारणाहरूको गहन अन्वेषण | [थप पढ्नुहोस्](./01-CoreConcepts/README.md) | शुरुआती | २०–४० मिनेट |
| 1.1 | MCP मा के परिवर्तन भएको छ (2026-07-28) | हालको विशिष्टतामा स्टेटलेस प्रोटोकल, Extensions फ्रेमवर्क र हटाइएका सुविधाहरू | [मार्गदर्शिका](./01-CoreConcepts/mcp-2026-07-28.md) | शुरुआती | २०–४० मिनेट |
| 02 | MCP मा सुरक्षा | सुरक्षा जोखिम र उत्कृष्ट अभ्यासहरू; उद्यम-स्तरका जाँचसूची वैकल्पिक छन् | [थप पढ्नुहोस्](./02-Security/README.md) | शुरुआती | २०–४० मिनेट |
| 2.1 | CIMD र DCR प्राधिकरण | सुरक्षित MCP सर्भर प्रयोग गरेर प्राथमिकता दिइएको CIMD दर्तालाई हटाइएको DCR वैकल्पिक उपायसँग तुलना गर्नुहोस् | [नमुना](./02-Security/samples/cimd-dcr-auth/README.md) | उन्नत | ६०–१२० मिनेट |
| 03 | MCP प्रयोग गर्न सुरु गर्नुहोस् | वातावरण सेटअप, आधारभूत सर्भर/क्लाइन्ट, एकीकरण | [थप पढ्नुहोस्](./03-GettingStarted/README.md) | शुरुआती | नेभिगेसन |
| 3.1 | पहिलो सर्भर | आफ्नो पहिलो MCP सर्भर बनाउनुहोस् | [मार्गदर्शिका](./03-GettingStarted/01-first-server/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.2 | पहिलो क्लाइन्ट | आधारभूत MCP क्लाइन्ट विकास गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/02-client/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.3 | LLM सहितको क्लाइन्ट | ठूला भाषा मोडेलहरू एकीकृत गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/03-llm-client/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.4 | VS Code एकीकरण | VS Code मा MCP सर्भरहरू प्रयोग गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/04-vscode/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.5 | stdio सर्भर | stdio ट्रान्सपोर्ट प्रयोग गरेर सर्भरहरू बनाउनुहोस् | [मार्गदर्शिका](./03-GettingStarted/05-stdio-server/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.6 | HTTP स्ट्रिमिङ | MCP मा HTTP स्ट्रिमिङ कार्यान्वयन गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/06-http-streaming/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.7 | Microsoft Foundry Toolkit | MCP सँग Microsoft Foundry Toolkit प्रयोग गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/07-aitk/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.8 | परीक्षण | आफ्नो MCP सर्भर कार्यान्वयन परीक्षण गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/08-testing/README.md) | मध्यम | ४५–९० मिनेट |
| 3.9 | डिप्लोयमेन्ट | MCP सर्भरहरू उत्पादन वातावरणमा डिप्लोय गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/09-deployment/README.md) | मध्यम | ६०–१२० मिनेट |
| 3.10 | उन्नत सर्भर प्रयोग | उन्नत सुविधा प्रयोग र सुधारिएको संरचनाका लागि उन्नत सर्भरहरू प्रयोग गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/10-advanced/README.md) | उन्नत | ६०–१२० मिनेट |
| 3.11 | सरल प्रमाणीकरण | सुरुदेखि प्रमाणीकरण र RBAC सिकाउने अध्याय | [मार्गदर्शिका](./03-GettingStarted/11-simple-auth/README.md) | मध्यम | ६०–१२० मिनेट |
| 3.12 | MCP होस्टहरू | Claude Desktop, Cursor, Cline र अन्य MCP होस्टहरू कन्फिगर गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/12-mcp-hosts/README.md) | शुरुआती | ४५–९० मिनेट |
| 3.13 | MCP Inspector | Inspector उपकरण प्रयोग गरेर MCP सर्भरहरू डिबग र परीक्षण गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/13-mcp-inspector/README.md) | शुरुआती | ३०–४५ मिनेट |
| 3.14 | प्रयोगकर्ता वा मोडेललाई सोध्नुहोस् (सारिएको) | पुराना बुकमार्कका लागि राखिएको: 3.18 मा प्रयोगकर्तालाई सोध्नुहोस्, 5.6 वा 3.3 मा मोडेललाई सोध्नुहोस् | [अब कहाँ जाने](./03-GettingStarted/14-sampling/README.md) | सन्दर्भ | ५ मिनेट |
| 3.15 | MCP Apps | MCP Apps निर्माण गर्नुहोस् | [मार्गदर्शिका](./03-GettingStarted/15-mcp-apps/README.md) | उन्नत | ६०–१२० मिनेट |
| 3.16 | Foundry Toolbox भनेको के हो? | **वैकल्पिक – क्लाउड आवश्यक.** MCP Inspector र Python प्रयोग गरेर Microsoft Foundry toolbox मा भएका उपकरणहरू सूचीबद्ध गर्नुहोस्; Azure चाहिन्छ (सशुल्क स्रोतहरू) | [मार्गदर्शिका](./03-GettingStarted/16-foundry-toolbox/README.md) | मध्यम | ३०–४५ मिनेट |
| 3.17 | स्टेटलेस अनुरोधहरू र स्पष्ट ह्यान्डलहरू | डिस्कभरी, मेटाडेटा, कलकर्तासँग बाँधिएका बास्केटहरू, र राउन्ड-रोबिन राउटिङ पछाडि रहेका दुई प्रतिकृतिहरू; Python, TypeScript, C#, साथै मुख्य एक्सचेन्जका Java र Rust पोर्टहरू | [मार्गदर्शिका](./03-GettingStarted/17-stateless-core/README.md) | मध्यम | ४५–६० मिनेट |
| 3.18 | धेरै राउन्ड-ट्रिप प्रयोगकर्ता इनपुट | इलेसिटेसन, स्पष्ट सहमति, सुरक्षित कन्टिन्युएसन अवस्था, र सुरक्षित पुनःप्रयासहरू; URL मोडले ब्राउजरमा प्रमाणपत्रहरू नदेखाई सोध्छ; Python, TypeScript, C#, साथै Java URL-मोड समानता क्लाइन्ट | [मार्गदर्शिका](./03-GettingStarted/18-multi-round-trip/README.md) | मध्यम | ४५–६० मिनेट |
| 3.19 | सब्स्क्रिप्सन र परिवर्तन घटनाहरू | परिवर्तनहरू सुन्नुहोस्, स्वीकार गर्नुहोस्, फिल्टर गर्नुहोस्, छुटेको स्ट्रिमपछि फेरि सुन्नुहोस्, र अपरेसन कुञ्जी प्रयोग गरेर पुनःप्रयासहरू दोहोरिन नदिनुहोस्; Python | [मार्गदर्शिका](./03-GettingStarted/19-subscriptions/README.md) | मध्यम | ३०–४५ मिनेट |
| 3.20 | नोभेम्बरको पियर माइग्रेट गर्नुहोस् | पुराना र नयाँ पियरहरू जाँच्नुहोस्, अनुमति हुँदा मात्र फलब्याक गर्नुहोस् र प्राधिकरण त्रुटिमा कहिल्यै नगर्नुहोस्, अनि वायर ट्रेसद्वारा कुन संशोधन चल्यो प्रमाणित गर्नुहोस्; Python ल्याब, Python, TypeScript, C का माइग्रेसन कार्डसहित#, Java र Rust | [मार्गदर्शिका](./03-GettingStarted/20-migrate-legacy-peer/README.md) | उन्नत | ६०–७५ मिनेट |
| 04 | व्यावहारिक कार्यान्वयन | SDK, डिबगिङ, परीक्षण, पुनःप्रयोगयोग्य प्रम्प्ट टेम्प्लेटहरू | [थप पढ्नुहोस्](./04-PracticalImplementation/README.md) | मध्यम | ६०–१२० मिनेट |
| 4.1 | पृष्ठाङ्कन | कर्सर-आधारित पृष्ठाङ्कनद्वारा ठूला नतिजा समूहहरू सम्हाल्नुहोस् | [मार्गदर्शिका](./04-PracticalImplementation/pagination/README.md) | मध्यम | ४५–९० मिनेट |
| 4.2 | क्यासिङ | भाडावालाहरूको डेटा साझा नगरी क्याटलग क्यास गर्नुहोस्: `ttlMs`, `cacheScope`प्रत्येक प्राधिकरण सन्दर्भका लागि निजी क्यासहरू, र परिवर्तन हुँदा अमान्यीकरण | [मार्गदर्शिका](./04-PracticalImplementation/caching/README.md) | मध्यम | ३०–४५ मिनेट |
| 05 | MCP का उन्नत विषयहरू | बहु-मोडल AI, स्केलिङ, उद्यम प्रयोग | [थप पढ्नुहोस्](./05-AdvancedTopics/README.md) | उन्नत | नेभिगेसन |
| 5.1 | Azure एकीकरण | Azure सँग MCP एकीकरण | [मार्गदर्शिका](./05-AdvancedTopics/mcp-integration/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.2 | बहु-मोडालिटी | बहुविध मोडालिटीसँग काम गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-multi-modality/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.3 | OAuth2 डेमो | OAuth2 प्रमाणीकरण कार्यान्वयन गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | मध्यम | ६०–१२० मिनेट |
| 5.4 | स्पष्ट सन्दर्भ | आर्गुमेन्ट, स्रोत URI, र सर्भरद्वारा जारी गरिएका ह्यान्डल प्रयोग गर्नुहोस्; MCP मा लेगेसी Roots बहिष्कृत गरिएको छ `2026-07-28` | [मार्गदर्शिका](./05-AdvancedTopics/mcp-root-contexts/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.5 | राउटिङ | MCP राउटिङ रणनीतिहरू | [मार्गदर्शिका](./05-AdvancedTopics/mcp-routing/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.6 | मोडेललाई सिधै कल गर्नुहोस् | लागत सीमा र छुट्टै सहमतिसहित, मोडेल प्रदायकमार्फत सिधै उत्पन्न गर्नुहोस्; MCP मा लेगेसी Sampling बहिष्कृत गरिएको छ `2026-07-28` | [मार्गदर्शिका](./05-AdvancedTopics/mcp-sampling/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.7 | स्केलिङ | MCP कार्यान्वयनहरू स्केल गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-scaling/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.8 | सुरक्षा | उन्नत सुरक्षा विचारहरू | [मार्गदर्शिका](./05-AdvancedTopics/mcp-security/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.9 | वेब खोज | वेब खोज क्षमताहरू कार्यान्वयन गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/web-search-mcp/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.10 | रियलटाइम स्ट्रिमिङ | रियलटाइम स्ट्रिमिङ कार्यक्षमता निर्माण गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.11 | रियलटाइम खोज | रियलटाइम खोज कार्यान्वयन गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-realtimesearch/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.12 | Entra ID प्रमाणीकरण | Microsoft Entra ID मार्फत प्रमाणीकरण | [मार्गदर्शिका](./05-AdvancedTopics/mcp-security-entra/README.md) | मध्यम | ६०–१२० मिनेट |
| 5.13 | Foundry एकीकरण | Microsoft Foundry सँग एकीकृत गर्नुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.14 | सन्दर्भ इन्जिनियरिङ | प्रभावकारी सन्दर्भ इन्जिनियरिङका प्रविधिहरू | [मार्गदर्शिका](./05-AdvancedTopics/mcp-contextengineering/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.15 | MCP कस्टम ट्रान्सपोर्ट | कस्टम ट्रान्सपोर्ट कार्यान्वयनहरू | [मार्गदर्शिका](./05-AdvancedTopics/mcp-transport/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.16 | प्रोटोकलका सुविधाहरू | प्रगति सूचनाहरू, रद्दीकरण, स्रोत टेम्प्लेटहरू | [मार्गदर्शिका](./05-AdvancedTopics/mcp-protocol-features/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.17 | प्रतिपक्षी बहु-एजेन्ट तर्क | दुई एजेन्टले साझा MCP उपकरणहरू प्रयोग गरेर विपरीत पक्षमा बहस गर्छन्, जसको मूल्याङ्कन निर्णायक एजेन्टले गर्छ | [मार्गदर्शिका](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | उन्नत | ६०–१२० मिनेट |
| 5.18 | Foundry Toolbox सहित होस्ट गरिएको एजेन्ट | **वैकल्पिक – क्लाउड आवश्यक.** कलकर्ता-पक्षीय स्वीकृति जाँच, संस्करण पिनिङ र उपकरण खोजीसहित Foundry toolbox प्रयोग गर्ने Python वा .NET होस्ट गरिएको एजेन्ट; Azure आवश्यक (सशुल्क स्रोतहरू) | [मार्गदर्शिका](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | उन्नत | ६०–९० मिनेट |
| 5.19 | बीटा एक्स्टेन्सनहरू | **ऐच्छिक.** जीवनचक्रको चरणअनुसार Skills, Server Cards र Events तुलना गर्नुहोस्; स्थानीय पोल-मोड Events फिक्स्चर चलाउनुहोस् | [मार्गदर्शिका](./05-AdvancedTopics/mcp-beta-extensions/README.md) | उन्नत | ४५–६० मिनेट |
| 5.20 | Tasks एक्स्टेन्सन | वाचा होइन, टास्क फर्काउनुहोस्: अप्ट-इन गर्नुहोस्, पोल गर्नुहोस्, इनपुट दिनुहोस्, रद्द गर्नुहोस्, र पुनःसुरु गरेपछि फेरि जारी राख्नुहोस् (बीटा एक्स्टेन्सन); Python, C# | [मार्गदर्शिका](./05-AdvancedTopics/mcp-tasks/README.md) | उन्नत | ६०–७५ मिनेट |
| 5.21 | गेटवे नीति | गेटवेले वास्तवमा अगाडि पठाउने अनुरोधलाई अधिकृत गर्नुहोस्: राउटिङ जाँच्नुहोस् र `Mcp-Param-*` हेडरहरूलाई बडीसँग तुलना गर्नुहोस्, टोकनबाट प्राधिकरण गर्नुहोस्, स्कोप बढाउनुहोस्, W3C ट्रेस सन्दर्भ अगाडि पठाउनुहोस्, र हराएका लेखनहरूलाई सुरक्षित रूपमा पुनःप्रयास गर्नुहोस्; Python, TypeScript; वैकल्पिक APIM नीति | [मार्गदर्शिका](./05-AdvancedTopics/mcp-gateway-policy/README.md) | उन्नत | ७५–९० मिनेट |
| 5.22 | उद्यम प्रमाणीकरण (ऐच्छिक) | यो टोकन कसले जारी गर्‍यो, र कसका लागि? प्रयोगकर्ता प्रत्यायोजन र क्लाइन्ट प्रमाणपत्रहरू तुलना गर्नुहोस् (M2M) र Enterprise-Managed Authorization ID-JAG एक्सचेन्जलाई जारीकर्ता र दर्शकअनुसार तुलना गर्नुहोस्; स्थानीय जारीकर्ता मात्र प्रयोग गर्नुहोस्; Python, TypeScript | [मार्गदर्शिका](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | उन्नत | ६०–९० मिनेट |
| 06 | समुदायका योगदानहरू | MCP इकोसिस्टममा कसरी योगदान गर्ने | [मार्गदर्शिका](./06-CommunityContributions/README.md) | मध्यम | २०–४० मिनेट |
| 6.1 | डिस्कभरी विश्वास होइन | रजिस्ट्री सूची प्रमाणीकरण गर्नुहोस्, उपकरण परिभाषाहरू पिन गर्नुहोस्, र डिस्कभरीलाई अनुमतिबाट अलग राख्नुहोस् | [मार्गदर्शिका](./06-CommunityContributions/discover-vs-trust/README.md) | मध्यम | ४५–६० मिनेट |
| 07 | प्रारम्भिक अपनाइबाट प्राप्त अन्तर्दृष्टिहरू | वास्तविक कार्यान्वयनका कथाहरू | [मार्गदर्शिका](./07-LessonsfromEarlyAdoption/README.md) | मध्यम | २०–४० मिनेट |
| 7.1 | Microsoft MCP सर्भरहरू | Microsoft MCP सर्भरका उदाहरणहरू हेर्नुहोस् | [मार्गदर्शिका](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | मध्यम | २०–४० मिनेट |
| 08 | MCP का उत्कृष्ट अभ्यासहरू | कार्यसम्पादन, त्रुटि-सहनशीलता, लचिलोपन | [मार्गदर्शिका](./08-BestPractices/README.md) | मध्यम | २०–४० मिनेट |
| 8.1 | विश्वसनीयता साइडकारहरू | विश्वसनीयताका ढाँचाहरू हेर्नुहोस् | [मार्गदर्शिका](./08-BestPractices/reliability-sidecars/README.md) | मध्यम | ६०–१२० मिनेट |
| 8.2 | उपकरण डिजाइन | मोडेलले छान्न र क्लाइन्टले विश्वास गर्न सक्ने उपकरणहरू डिजाइन गर्नुहोस्: संरचित नतिजा, स्किमा सीमा, पिन गरिएका परिभाषाहरू | [मार्गदर्शिका](./08-BestPractices/tool-design/README.md) | मध्यम | ६०–९० मिनेट |
| 09 | MCP केस अध्ययनहरू | व्यावहारिक कार्यान्वयनका उदाहरणहरू | [मार्गदर्शिका](./09-CaseStudy/README.md) | मध्यम | २०–४० मिनेट |
| 9.1 | दस्तावेजीकरण MCP केस अध्ययन | दस्तावेजीकरण सर्भरको परिदृश्य हेर्नुहोस् | [मार्गदर्शिका](./09-CaseStudy/docs-mcp/README.md) | मध्यम | ४५–९० मिनेट |
| 10 | व्यावहारिक कार्यशाला | Microsoft Foundry Toolkit प्रयोग गरेर MCP सर्भर निर्माण | [कार्यशाला](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | मध्यम | नेभिगेसन |
| 10.1 | मोडेल र एजेन्टहरू | मोडेल र एजेन्टहरू अन्वेषण गर्नुहोस् | [ल्याब १](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | मध्यम | ४५–९० मिनेट |
| 10.2 | ब्राउजर एजेन्ट | ब्राउजर एजेन्ट जडान गर्नुहोस् | [ल्याब २](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | मध्यम | ४५–९० मिनेट |
| 10.3 | मौसम सर्भर | मौसम सर्भर बनाउनुहोस् | [ल्याब ३](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | मध्यम | ४५–९० मिनेट |
| 10.4 | विकास कार्यप्रवाह | Git र सम्पादकको कार्यप्रवाह स्वचालित गर्नुहोस् | [ल्याब ४](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | मध्यम | ४५–९० मिनेट |
| 11 | MCP सर्भर डेटाबेस एकीकरण | PostgreSQL एकीकरणका लागि १३ ल्याबको व्यापक व्यावहारिक सिकाइ मार्ग | [ल्याबहरू](./11-MCPServerHandsOnLabs/README.md) | उन्नत | नेभिगेसन |
| 11.1 | परिचय | डेटाबेस एकीकरण र खुद्रा विश्लेषण प्रयोग परिदृश्यसहित MCP को अवलोकन | [ल्याब ००](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.2 | मुख्य संरचना | MCP सर्भर संरचना, डेटाबेस तहहरू र सुरक्षा ढाँचाहरू बुझ्नुहोस् | [ल्याब ०१](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.3 | सुरक्षा र बहु-भाडावाला समर्थन | Row Level Security, प्रमाणीकरण र बहु-भाडावाला डेटा पहुँच | [ल्याब ०२](./11-MCPServerHandsOnLabs/02-Security/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.4 | वातावरण सेटअप | विकास वातावरण, Docker र Azure स्रोतहरू सेटअप गर्नुहोस् | [ल्याब ०३](./11-MCPServerHandsOnLabs/03-Setup/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.5 | डेटाबेस डिजाइन | PostgreSQL सेटअप, खुद्रा स्किमा डिजाइन र नमुना डेटा | [ल्याब ०४](./11-MCPServerHandsOnLabs/04-Database/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.6 | MCP सर्भर कार्यान्वयन | डेटाबेस एकीकरणसहित सर्भर निर्माण | [ल्याब ०५](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.7 | उपकरण विकास | डेटाबेस क्वेरी उपकरण र स्किमा आत्मपरीक्षण सिर्जना गर्नुहोस् | [ल्याब ०६](./11-MCPServerHandsOnLabs/06-Tools/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.8 | सिमान्टिक खोज | Azure OpenAI र pgvector प्रयोग गरेर भेक्टर एम्बेडिङ कार्यान्वयन गर्नुहोस् | [ल्याब ०७](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.9 | परीक्षण र डिबगिङ | परीक्षण रणनीतिहरू, डिबगिङ उपकरणहरू र प्रमाणीकरणका तरिकाहरू | [ल्याब ०८](./11-MCPServerHandsOnLabs/08-Testing/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.10 | VS Code एकीकरण | VS Code MCP एकीकरण र AI Chat प्रयोग कन्फिगर गर्नुहोस् | [ल्याब ०९](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.11 | डिप्लोयमेन्ट रणनीतिहरू | Docker डिप्लोयमेन्ट, Azure Container Apps र स्केलिङसम्बन्धी विचारहरू | [ल्याब १०](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| ११.११a | दुई वास्तविक प्रतिकृतिहरू | **ऐच्छिक.** साझा स्टोरसहितका दुई प्रतिकृति प्रक्रियामा एउटै कल चलाउनुहोस्, एउटालाई पुनःसञ्चालन गर्नुहोस्, सुरक्षित रूपमा पुनःप्रयास गर्नुहोस्, र ट्रेसहरू सहसम्बन्धित गर्नुहोस्; वैकल्पिक बजेट-सीमित Azure टेम्प्लेट | [मार्गदर्शिका](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | उन्नत | ४५–६० मिनेट |
| 11.12 | अनुगमन | Application Insights, लगिङ, कार्यसम्पादन अनुगमन | [ल्याब ११](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 11.13 | उत्कृष्ट अभ्यासहरू | कार्यसम्पादन अनुकूलन, सुरक्षा सुदृढीकरण र उत्पादनसम्बन्धी सुझावहरू | [ल्याब १२](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | उन्नत | प्रत्येक ४५–९० मिनेट |
| 12 | उपकरणहरू | MCP सर्भरहरूलाई होस्ट एप्लिकेसनसँग जडान गर्नुहोस् | [मार्गदर्शिका](./12-tooling/README.md) | मध्यम | २०–४० मिनेट |
| 12.1 | Copilot एप | Copilot एपमा MCP सर्भरहरू प्रयोग गर्नुहोस् | [मार्गदर्शिका](./12-tooling/01-copilot-app/README.md) | मध्यम | ४५–९० मिनेट |

## नमुना कोड परियोजनाहरू

सुरु गर्न क्याल्कुलेटरको नमुना छान्नुहोस्, त्यसपछि व्यावहारिक कार्यान्वयनहरू हेर्नुहोस्।

### आधारभूत MCP क्याल्कुलेटर नमुनाहरू

| भाषा | विवरण | लिङ्क |
|----------|-------------|------|
| C# | MCP सर्भर उदाहरण | [कोड हेर्नुहोस्](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP क्याल्कुलेटर | [कोड हेर्नुहोस्](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP डेमो | [कोड हेर्नुहोस्](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP सर्भर | [कोड हेर्नुहोस्](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP उदाहरण | [कोड हेर्नुहोस्](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP उदाहरण | [कोड हेर्नुहोस्](./03-GettingStarted/samples/rust/README.md) |

### उन्नत MCP कार्यान्वयनहरू

| भाषा | विवरण | लिङ्क |
|----------|-------------|------|
| C# | उन्नत नमुना | [कोड हेर्नुहोस्](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring सहित Java | कन्टेनर एप उदाहरण | [कोड हेर्नुहोस्](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | उन्नत नमुना | [कोड हेर्नुहोस्](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | जटिल कार्यान्वयन | [कोड हेर्नुहोस्](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | कन्टेनर नमुना | [कोड हेर्नुहोस्](./04-PracticalImplementation/samples/typescript/README.md) |

## आवश्यक पृष्ठभूमि

MCP एउटा प्रोटोकल हो: जानकारी आदानप्रदान गर्नका लागि साझा नियमहरूको सेट। MCP **होस्ट** एउटा अनुप्रयोग हो जसले मोडेलसँगको अन्तरक्रिया व्यवस्थापन गर्छ र प्रत्येक MCP का लागि एउटा MCP **क्लाइन्ट** बनाउँछ, जुन MCP **सर्भर** सँग जोडिन्छ। प्रत्येक क्लाइन्टले ठीक एउटा सर्भरसँग सञ्चार गर्छ। सर्भरहरूले उपकरण, स्रोत र प्रम्प्टजस्ता क्षमताहरू उपलब्ध गराउँछन्। मोडेल आफैँ MCP क्लाइन्ट होइन।

## सहायता र स्रोतहरू

- दृश्य नक्सा र सुझाइएका सिकाइ मार्गहरूका लागि [अध्ययन निर्देशिका](./study_guide.md) प्रयोग गर्नुहोस्, अपरिचित शब्दहरूका लागि [शब्दावली](./00-Introduction/glossary.md) र पाठ्यक्रमका अद्यावधिकहरूका लागि [परिवर्तन विवरण](./changelog.md) हेर्नुहोस्।
- MCP का बारेमा छलफल गर्न [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) मा सहभागी हुनुहोस्, वा उत्पादनसम्बन्धी प्रतिक्रिया र त्रुटिहरूका लागि [Microsoft Foundry विकासकर्ता फोरम](https://aka.ms/foundry/forum) मा जानुहोस्।
- अन्वेषण गर्नुहोस् [MCP दस्तावेज](https://modelcontextprotocol.io/) र [MCP समुदाय](https://modelcontextprotocol.io/community/communication).

### बहुभाषिक समर्थन

#### अनुवादहरू यस माध्यमबाट व्यवस्थापन गरिएका छन् [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[अरबी](../ar/README.md) | [बंगाली](../bn/README.md) | [बुल्गेरियाली](../bg/README.md) | [बर्मेली (म्यानमार)](../my/README.md) | [चिनियाँ (सरलीकृत)](../zh-CN/README.md) | [चिनियाँ (परम्परागत, हङकङ)](../zh-HK/README.md) | [चिनियाँ (परम्परागत, मकाउ)](../zh-MO/README.md) | [चिनियाँ (परम्परागत, ताइवान)](../zh-TW/README.md) | [क्रोएसियाली](../hr/README.md) | [चेक](../cs/README.md) | [डेनिस](../da/README.md) | [डच](../nl/README.md) | [इस्टोनियाली](../et/README.md) | [फिनिस](../fi/README.md) | [फ्रान्सेली](../fr/README.md) | [जर्मन](../de/README.md) | [ग्रीक](../el/README.md) | [हिब्रू](../he/README.md) | [हिन्दी](../hi/README.md) | [हङ्गेरियन](../hu/README.md) | [इन्डोनेसियाली](../id/README.md) | [इटालियन](../it/README.md) | [जापानी](../ja/README.md) | [कन्नड](../kn/README.md) | [खमेर](../km/README.md) | [कोरियाली](../ko/README.md) | [लिथुआनियाली](../lt/README.md) | [मलाय](../ms/README.md) | [मलयालम](../ml/README.md) | [मराठी](../mr/README.md) | [नेपाली](./README.md) | [नाइजेरियन पिजिन](../pcm/README.md) | [नर्वेजियन](../no/README.md) | [फारसी (फार्सी)](../fa/README.md) | [पोलिस](../pl/README.md) | [पोर्चुगिज (ब्राजिल)](../pt-BR/README.md) | [पोर्चुगिज (पोर्चुगल)](../pt-PT/README.md) | [पञ्जाबी (गुरमुखी)](../pa/README.md) | [रोमानियाली](../ro/README.md) | [रुसी](../ru/README.md) | [सर्बियाली (सिरिलिक)](../sr/README.md) | [स्लोभाक](../sk/README.md) | [स्लोभेनियाली](../sl/README.md) | [स्पेनी](../es/README.md) | [स्वाहिली](../sw/README.md) | [स्विडिस](../sv/README.md) | [टागालोग (फिलिपिनो)](../tl/README.md) | [तमिल](../ta/README.md) | [तेलुगु](../te/README.md) | [थाई](../th/README.md) | [टर्की](../tr/README.md) | [युक्रेनी](../uk/README.md) | [उर्दू](../ur/README.md) | [भियतनामी](../vi/README.md)

> **स्थानीय रूपमा क्लोन गर्न रुचाउनुहुन्छ??**
>
> यो रिपोजिटरीमा ५० भन्दा बढी भाषाका अनुवादहरू छन्, जसले डाउनलोडको आकार उल्लेख्य रूपमा बढाउँछ। अनुवादबिना क्लोन गर्न sparse checkout प्रयोग गर्नुहोस्:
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
> यसले धेरै छिटो डाउनलोड गरेर पाठ्यक्रम पूरा गर्न आवश्यक सबै सामग्री उपलब्ध गराउँछ।
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 सिकाइ समुदायमा योगदान

तपाईंजस्ता शिक्षार्थीहरूको योगदानले यो पाठ्यक्रमलाई अझ सबल बनाउँछ! चाहे तपाईं टाइपो सच्याउँदै हुनुहुन्छ, अझ स्पष्ट व्याख्या सुझाउँदै हुनुहुन्छ वा नयाँ उदाहरण थप्दै हुनुहुन्छ, तपाईंको योगदानले अन्य नयाँ शिक्षार्थीहरूलाई सफल हुन मद्दत गर्छ।

Microsoft Valued Professional लाई धन्यवाद [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) कोड नमुनाहरूमा योगदान गर्नुभएकोमा।

योगदान प्रक्रियालाई स्वागतयोग्य र सहयोगी बनाउने गरी तयार गरिएको छ। धेरैजसो योगदानका लागि Contributor License Agreement (CLA)आवश्यक पर्छ, तर स्वचालित उपकरणहरूले तपाईंलाई सहज रूपमा प्रक्रिया पूरा गर्न मार्गदर्शन गर्नेछन्।

## 📜 खुला स्रोतमा आधारित सिकाइ

यो सम्पूर्ण पाठ्यक्रम MIT [लाइसेन्स](../../LICENSE)अन्तर्गत उपलब्ध छ, जसको अर्थ तपाईं यसलाई स्वतन्त्र रूपमा प्रयोग, परिमार्जन र साझा गर्न सक्नुहुन्छ। यसले MCP ज्ञानलाई सबै ठाउँका विकासकर्ताहरूका लागि पहुँचयोग्य बनाउने हाम्रो लक्ष्यलाई समर्थन गर्छ।
## 🤝 योगदानसम्बन्धी दिशानिर्देशहरू

यस परियोजनाले योगदान र सुझावहरूलाई स्वागत गर्छ। धेरैजसो योगदानका लागि तपाईंले एउटा
Contributor License Agreement (CLA) मा सहमत हुनुपर्छ, जसमा तपाईंलाई हामीलाई अधिकार दिन पाउने हक छ र तपाईंले वास्तवमै ती अधिकारहरू प्रदान गर्नुहुन्छ भन्ने घोषणा हुन्छ
तपाईंको योगदान प्रयोग गर्ने अधिकार। विवरणका लागि यहाँ जानुहोस् <https://cla.opensource.microsoft.com>.

तपाईंले पुल अनुरोध पठाउँदा, CLA बोटले तपाईंले
CLA उपलब्ध गराउनुपर्ने हो कि होइन भन्ने स्वतः निर्धारण गरी PR लाई उपयुक्त रूपमा चिन्हित गर्नेछ (उदाहरणका लागि, स्थिति जाँच वा टिप्पणी)। केवल निर्देशनहरू
बोटले दिएको पालना गर्नुहोस्। हाम्रो CLA प्रयोग गर्ने सबै रिपोजिटरीहरूमा तपाईंले यो काम एकपटक मात्र गर्नुपर्नेछ।

यस परियोजनाले [Microsoft खुला स्रोत आचारसंहिता](https://opensource.microsoft.com/codeofconduct/).
अपनाएको छ। थप जानकारीका लागि [आचारसंहितासम्बन्धी प्रायः सोधिने प्रश्नहरू](https://opensource.microsoft.com/codeofconduct/faq/) हेर्नुहोस् वा
सम्पर्क गर्नुहोस् [opencode@microsoft.com](mailto:opencode@microsoft.com) कुनै थप प्रश्न वा टिप्पणी भएमा।

---

*आफ्नो MCP यात्रा सुरु गर्न तयार हुनुहुन्छ? यहाँबाट सुरु गर्नुहोस् [मोड्युल 00 - MCP को परिचय](./00-Introduction/README.md) र Model Context Protocol विकासको संसारमा आफ्नो पहिलो कदम चाल्नुहोस्!*



## 🎒 अन्य पाठ्यक्रमहरू
हाम्रो टोलीले अन्य पाठ्यक्रमहरू पनि तयार गर्छ! हेर्नुहोस्:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![सुरुआतीहरूका लागि LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![सुरुआतीहरूका लागि LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![सुरुआतीहरूका लागि LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / एजेन्टहरू
[![सुरुआतीहरूका लागि AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI एजेन्टहरू](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generative AI शृङ्खला
[![सुरुआतीहरूका लागि Generative AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### आधारभूत सिकाइ
[![सुरुआतीहरूका लागि ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि डेटा साइन्स](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि साइबर सुरक्षा](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![सुरुआतीहरूका लागि वेब विकास](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![सुरुआतीहरूका लागि XR विकास](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot शृङ्खला
[![AI-सहयोगी प्रोग्रामिङका लागि Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C का लागि Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot Adventure](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
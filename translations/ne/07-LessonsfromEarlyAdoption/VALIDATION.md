# मोड्युल ०७ प्रमाणीकरण प्रमाण

**जाँच गरिएको:** 2026-12-03. **दायरा:** अङ्ग्रेजी स्रोत र नयाँ स्थानीय Python
नमुना केवल `07-LessonsfromEarlyAdoption` अन्तर्गत। यो अभिलेखले प्रमाणित गर्दैन
अन्य मोड्युलहरू, अनुवादित प्रतिलिपिहरू, बाह्य सर्भरहरू वा उत्पादन परिनियोजनहरू।

## नतिजा

प्रतिस्थापित Python सर्भर र क्लाइन्ट आधिकारिक
`mcp==2.3.0` प्याकेजविरुद्ध चल्छन्। **नौवटा एकीकरण परीक्षण सफल भए** पुनःस्थापना गरेपछि
ताजा वातावरणमा पिन गरिएका प्रत्यक्ष निर्भरताहरू। तिनले वास्तविक
stdio उपप्रक्रिया र कच्चा आधुनिक अनुरोधहरू जाँच्छन्, नक्कली SDK होइन।

तीनवटा व्यावसायिक परिदृश्य उदाहरणका लागि मात्र हुन्। पहिले दाबी गरिएका ग्राहकका
नतिजा र अनुपालनसम्बन्धी आश्वासनहरूलाई लेखहरूमा प्रमाणले समर्थन नगरेकाले
हटाइएका छन्। वास्तविक ग्राहकका नतिजाहरू अझै **अपुष्ट**.

## निष्कर्ष र प्रतिस्थापनका प्रमाण

तलका मूल स्रोतका लिङ्कहरू समीक्षित आधारभूत संस्करणमा पिन गरिएका छन्,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`चलायमान शाखामा होइन।

| निष्कर्ष | मूल प्रमाण | समाधान र प्रमाण |
| --- | --- | --- |
| ०७-०१: स्रोतविहीन अपनाउनेहरू र संख्यात्मक नतिजाहरू | [समर्थन नतिजा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) दाबीमा ३०% लागत कटौती र ४५% एकरूपता सुधार भनिएको छ; [वित्तीय नतिजा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) दाबीमा परिनियोजन ४०% छिटो भएको भनिएको छ। यी आँकडासँग कुनै अध्ययन, ग्राहकको उल्लेख, डेटासेट वा मापन विधि दिइएको छैन। | **अपुष्ट**, मापन गरिएका नतिजा होइनन्। [README.md](README.md) अब काल्पनिक परिदृश्यहरू पहिचान गर्छ, तिनका क्षेत्रगत पाठहरू जोगाउँछ, र नतिजा कसरी मापन गर्न सकिन्छ भनेर बताउँछ। कुनै वैकल्पिक कार्यसम्पादन आँकडा दाबी गरिएको छैन। |
| ०७-०२: Python अंश आधिकारिक SDK को चलाउन मिल्ने उदाहरण होइन | [मूल आयात र ह्यान्डलरहरूले](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) प्रयोग गर्छन् `modelcontextprotocol.create_server`, `ServerConfig`र परिभाषित नगरिएका अनुप्रयोग ह्यान्डलरहरू। सफा आधिकारिक-SDK वातावरणमा, `find_spec("modelcontextprotocol")` फिर्ता गरियो `None`; `mcp.server.mcpserver.MCPServer` सफलतापूर्वक आयात गरियो। | यसले प्रतिस्थापन गरेको छ [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) र [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)आधारका रूपमा लिँदै [आधिकारिक दर्ता उदाहरण](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)र वास्तविक stdio परीक्षणहरू। |
| ०७-०३: स्वास्थ्यसेवा अंश र अनुपालन आश्वासन चलाउन मिल्ने आधारविहीन छन् | [मूल C# अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) प्रयोग गर्छ `MCPHostClient`, `EncryptionLevel.Medical`र `HIPAACompliantAuthProvider` प्याकेजबिनाको/परियोजना कार्यान्वयन, त्यसपछि पूर्ण HIPAA अनुपालनको दाबी गर्छ। | यसलाई चलाएर परीक्षण गरिएको कृत्रिम स्वास्थ्यसेवा-सन्दर्भ उपकरणले प्रतिस्थापन गरेको छ। चिकित्सकीय उपयोगिता र अनुपालन अझै **अपुष्ट**; कुनै चिकित्सकीय वा कानुनी मूल्याङ्कन गरिएको थिएन। हटाइएको अंश कम्पाइल गरिएको थियो भन्ने दाबी छैन। |
| ०७-०४: वित्तीय अंशमा चलाउन मिल्ने कार्यान्वयन छैन | [मूल Java अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) सन्दर्भ गर्छ `org.mcp`, `SOCCompliantAccessControl`र स्रोत वा बिल्ड म्यानिफेस्टबिनाका अनुप्रयोग-विशिष्ट प्रदायकहरू। | यसलाई MCP मार्फत सीमाबद्ध दशमलव अंकगणितले प्रतिस्थापन गरेको छ। परीक्षणहरूले ज्ञात नतिजा, शून्य/पूर्ण सम्भाव्यता र पुनःप्राप्ति, अधिकतम जोखिम, आधा सेन्टमा राउन्डिङ, र अमान्य इनपुट जाँच्छन्। पुरानो अंशको Java कम्पाइलेसन **अपुष्ट**; यस मोड्युलमा पूर्ण Java परियोजना थिएन। |
| ०७-०५: पुनर्निर्मित Playwright र Azure उदाहरणहरू प्रकाशकका कार्यान्वयनयोग्य कार्यान्वयन होइनन् | [मूल ब्राउजर कोड](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) प्रयोग गर्छ `createServer` बाट `modelcontextprotocol`; [Azure खण्ड](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) व्यवस्थित होस्टिङ र एउटा `mcp.microsoft.com/v1` अनुकूल स्रोत कार्यान्वयनबिना प्रस्तुत गर्छ। | यसलाई प्रकाशक-स्रोत लिङ्क र ठोस प्रयोग-सीमाहरूले प्रतिस्थापन गरेको छ। [Playwright स्रोतले](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) यसको वास्तविक प्याकेज पहिचान गर्छ। [Azure स्रोतले](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) सेवा उपकरणहरूलाई टाढाको होस्टिङबाट फरक छुट्याउँछ। कुनै पनि बाह्य कार्यान्वयन चलाएर परीक्षण गरिएको थिएन। |
| ०७-०६: सेटअप निर्देशनमा नमिल्ने प्याकेज र पुरानो होस्ट मार्गदर्शन छन् | [मूल विक्रेता मार्गदर्शिकाले](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code कन्फिगरेसनलाई `settings.json`तर्फ पठाउँछ; पङ्क्ति २७८, ३१९ र ३३८ मा पुराना MarkItDown, Playwright र Dev Box प्याकेज नामहरू समावेश छन्। | [संशोधित मार्गदर्शिकाले](microsoft-mcp-servers.md) हालको होस्ट मार्गदर्शन र पिन गरिएका प्रकाशक प्रमाणहरूमा लिङ्क गर्छ। कागजातमा सही पहिचान गरिएका प्याकेजहरू Python `markitdown-mcp`, npm `@playwright/mcp`र डाइरेक्टरीमा सूचीबद्ध `@microsoft/devbox-mcp`हुन्। स्थापना अझै **अपुष्ट**; पिन नगरिएका एक-क्लिक आदेशहरू चुपचाप विकल्पले प्रतिस्थापन गर्नुको सट्टा हटाइए। |
| ०७-०७: पुरानो Foundry आदेश हालको सेवा मार्गदर्शन होइन | [मूल Foundry सेटअपले](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) प्रयोगात्मक Git-आधारित कार्यान्वयन स्थापना गर्छ। | त्यो [प्रकाशकको सूचनाले](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) स्पष्ट रूपमा त्यस जानकारीलाई पुरानो भनी चिनाउँछ र टाढाको पूर्वावलोकनतर्फ निर्देशित गर्छ। मार्गदर्शिकाले अब यो भिन्नता जोगाउँछ। पूर्वावलोकन उपलब्धता र प्रोटोकल समर्थन अझै **अपुष्ट**. |
| ०७-०८: बाह्य सर्भरका विवरणले अनुकूलता र नतिजाहरू बढाइचढाइ गर्छन् | [मूल अवलोकनले](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) मापनबिना वास्तविक-विश्व प्रभाव दाबी गर्छ; [ब्राउजरको किस्साले](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) कार्यान्वयनयोग्य सामग्रीबिना उत्पन्न गरिएको परीक्षण पहिलो प्रयासमै सफल भएको दाबी गर्छ। | अब प्रत्येक बाह्य एकीकरणमा स्पष्ट **अपुष्ट** प्रोटोकल/कार्यान्वयन सीमा छ। स्रोतका विवरणहरू खोजीका नतिजा, सुरक्षा प्रमाणपत्र वा मापन गरिएका उत्पादकत्व प्रमाण होइनन्। उपलब्ध नभएको SQL ब्लगको श्रेय र आधारहीन किस्साहरू हटाइए। |

यी दस्तावेजीकरण र नमुना पुनरुत्पादनसम्बन्धी निष्कर्ष हुन्। यो अभिलेखले
निजी जोखिमसम्बन्धी जानकारी प्रकाशित गर्दैन वा व्यापक
सुरक्षा मूल्याङ्कन गरेको दाबी गर्दैन।

## स्रोत र संस्करण जाँच

यो [नवीनतम विनिर्देश URL](https://modelcontextprotocol.io/specification/latest)
यस समीक्षाका क्रममा पुनःनिर्देशित भयो `2026-07-28.md` तर्फ।
[संस्करणयुक्त परिवर्तन-सूचीले](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
परीक्षणहरूले प्रयोग गरेका स्टेटलेस अनुरोध, खोज, नतिजा मेटाडेटा, क्यास क्षेत्र र
त्रुटि-कोड परिवर्तनहरू परिभाषित गर्छ।

आधिकारिक Python SDK ट्याग `v2.3.0` GitHub को Git सन्दर्भ API मार्फत समाधान भई
कमिटमा `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
स्थापित प्याकेजले संस्करण `2.3.0`रिपोर्ट गर्‍यो। दर्ता, प्रम्प्ट,
खोज र ग्रहणसम्बन्धी स्रोत लिङ्कहरू [नमुना README मा छन्](samples/python/README.md).
क्षेत्रगत फिक्स्चर र सूत्र मौलिक शिक्षण कोड हुन्।

बाह्य क्षमता विवरणहरू यी प्रकाशक स्रोतहरूसँग जाँच गरिए:

| प्रकाशकको रिपोजिटरी | समीक्षित संशोधन | स्रोत |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [डाइरेक्टरी](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) र [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [बहिष्करण सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL र Microsoft 365 Agents Toolkit का विवरणहरू
Microsoft डाइरेक्टरीलाई श्रेय दिइएका छन्, तिनका कार्यान्वयनको परीक्षणलाई होइन।
दशवटा बाह्य एकीकरणमध्ये कुनै पनि चलाएको दाबी गरिएको छैन।

## स्थानीय जाँचहरू पुनःउत्पादन गर्नुहोस्

रिपोजिटरीको मूल फोल्डरबाट PowerShell मा:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

अभिलेखित चलाइमा, भर्चुअल वातावरण रिपोजिटरीमा कमिट गर्नुको सट्टा
सत्रको आर्टिफ्याक्ट भण्डारणमा राखिएको थियो। आदेशहरूले त्यस
वातावरणको पूर्ण Python कार्यान्वयनयोग्य फाइल प्रयोग गरे; माथिको सापेक्ष-पथ संस्करण
योगदानकर्ताका लागि त्यसै बराबरको कार्यप्रवाह हो।

| जाँच | अवलोकित नतिजा |
| --- | --- |
| रनटाइम | Windows x64, CPython `3.13.17` |
| नयाँ निर्भरता पुनःस्थापना | एक्जिट ०; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | एक्जिट ०; `No broken requirements found.` |
| Python कम्पाइलेसन | एक्जिट ० |
| Pytest | एक्जिट ०; `9 passed` |
| दस्तावेजीकृत क्लाइन्ट | एक्जिट ०; तलका क्षेत्रहरू अवलोकित |
| Markdown लिन्ट | एक्जिट ०; CLI `0.24.2`, इन्जिन `0.42.2` |

अवलोकित क्लाइन्ट क्षेत्रहरू (अंश, पूर्ण आउटपुट होइन):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

यी [एकीकरण परीक्षणहरूले](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) स्थापित गर्छन्:

- क्यासिङ बन्द गरेर सर्भरबाट वास्तविक खोज, त्यसपछि टाइपयुक्त
  क्षमता जाँच, उपकरण, स्रोत र प्रम्प्टहरू।
- दुवै समर्थन विषय र मानव-समीक्षा सूचकहरू, स्थिर स्वास्थ्यसेवा फिक्स्चर,
  र `"12.00"` अपेक्षित-हानि नतिजा।
- शून्यसहितका पाँचवटा वित्तीय सीमा-प्रकरण/पूर्ण हानि सीमा, अधिकतम
  जोखिम र आधा सेन्टमा आधामाथि राउन्डिङ व्यवहार।
- अज्ञातका लागि स्पष्ट त्रुटिहरू/हराइरहेका फिक्स्चर तर्कहरू र चौधवटा अमान्य
  वित्तीय मानहरू; जसमा गैर-परिमित, ऋणात्मक, सीमाबाहिरका,
  अत्यधिक परिशुद्धता भएका, गलत प्रकारका, वैज्ञानिक सङ्केतन भएका र अन्त्यमा नयाँ-पङ्क्ति भएका इनपुट समावेश छन्।
- स्रोत नभएको रिसोर्सका JSON-RPC `-32602`.
- छुट्टै प्रक्रियाका रूपमा पूर्ण दस्तावेजीकृत क्लाइन्ट।
- प्रारम्भ नगरी कच्चा stdio खोज र सूचीकरण **बिना**, आवश्यक नतिजा
  र क्यास क्षेत्रहरू, सर्भर पहिचान मेटाडेटा र असमर्थित-संस्करण `-32022`.

कच्चा अनुरोधहरू उच्च-स्तरीय क्लाइन्टको सिरियलाइजेसनबाट स्वतन्त्र छन्।
यो पूर्ण प्रोटोकल अनुरूपता परीक्षण होइन।

## स्वतन्त्र Inspector CLI जाँच

२०२६-१२-०३ मा आधिकारिक Inspector CLI ले संस्करण `2.17.0` रिपोर्ट गर्‍यो र
नयाँ सर्भरका उपकरणहरू सफलतापूर्वक सूचीबद्ध र कल गर्‍यो **आधुनिक** मोडमा।
पढ्न-मात्र स्रोत चेकआउट प्रमाणित गरिएको थियो
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ले `v26.14.0`रिपोर्ट गर्‍यो। यो त्यस **स्रोतबाट बनाइएको CLI को प्रमाण हो,**,
प्रकाशित npm प्याकेज, ब्राउजर UI वा Inspector ट्रीको अडिटको होइन।

दुवै आह्वान शून्यसहित बाहिरिए। `tools/list` ले तीनवटा उपकरण फर्कायो:
`lookup_support_article`, `get_training_case`र `estimate_demo_expected_loss`.
कल गर्दा `estimate_demo_expected_loss` फर्कायो `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`र `formula_version="demo-el-v1"`.

तलका आदेशहरूले माथिकै Python वातावरण प्रयोग गर्छन्। सेट गर्नुहोस् `$node` लाई
Node कार्यान्वयनयोग्य फाइलमा, `$inspector` लाई स्रोत बिल्डको
`clients\cli\build\index.js`मा, र `$artifacts` लाई पहिलेबाट रहेको निजी अस्थायी
फोल्डरमा, जसमा `inspector-client.json` सहित छ `{}`। कन्फिग र अवस्था
त्यही अस्थायी फोल्डरमा रहन्छन्, अर्को प्रयोगकर्ताको Inspector कन्फिगरेसनमा होइन।

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ले दशमलव इनपुटलाई स्ट्रिङका रूपमा जोगाउँछ,
कुञ्जी/मान रूपान्तरणमा निर्भर रहनुको सट्टा। प्रत्येक आदेशले आफ्नै stdio सर्भर प्रक्रिया सुरु गर्छ।
अभिलेखित चलाइले पूरा नतिजाका JSON फाइलहरू र तिनका सम्बन्धित
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`सहित
`module07-inspector-loss.stderr.log` सत्रको आर्टिफ्याक्ट भण्डारणमा सुरक्षित गर्‍यो। विश्लेषित
नतिजाहरूमा ठीक तीनवटा उपकरण र सफल कृत्रिम
अपेक्षित-हानि नतिजा `"12.00"`.

यसले स्थानीय सर्भरका लागि मात्र अर्को क्लाइन्टबाट प्रमाण थप्छ। यसले
बाह्य एकीकरण, HTTP, UI कार्यप्रवाह वा पूर्ण प्रोटोकल अनुरूपता प्रमाणित गर्दैन।

## सीमाहरू र निरन्तर प्रमाणीकरण

**अपुष्ट:** HTTP यातायात र हेडरहरू, टाढाको OAuth/प्राधिकरण, क्लाउड
परिनियोजन, ब्राउजर कार्यप्रवाह, EHR/डेटाबेस एकीकरण, प्रदायक कलहरू,
चिकित्सकीय प्रभावकारिता, जोखिम-मोडेल वैधता, अनुपालन, बाह्य-सर्भर
संशोधनहरू, गैर-Windows कार्यान्वयन र CPython बाहेकका रनटाइम
`3.13.17`। स्थानीय फिक्स्चर परीक्षणहरूका लागि यीमध्ये कुनै आवश्यक थिएन वा परीक्षण गरिएको थिएन।

निर्भरताहरू प्रत्यक्ष संस्करणमा पिन गरिएका हुन्, पूर्ण ट्रान्जिटिभ लकफाइल होइनन्।
भविष्यमा प्याकेज उपलब्धता र सफा पुनःस्थापनाका लागि नयाँ प्रमाण चाहिन्छ।
यी जाँचहरू सफल हुनुबाट भविष्यमा अद्यावधिक रहिरहने वा सुरक्षित हुने प्रमाणित हुँदैन।

प्रमाणीकरण सम्झौतामा समावेश छन् `requirements-test.txt`, माथिको pytest
आदेश र दस्तावेजीकृत क्लाइन्ट आदेश। यो समन्वय गर्ने
मूल-CI मालिकलाई उपलब्ध गराइएको थियो; यो मोड्युल-मात्र परिवर्तनले मूल कार्यप्रवाहहरू सम्पादन गर्दैन
वा ती कार्यप्रवाह चलेको दाबी गर्छ।

सामान्य स्वचालित पुनःअनुवाद आवश्यक पर्ने अङ्ग्रेजी परिवर्तनहरू:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`र
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
अन्तर्गतका कुनै फाइलहरू `translations/` वा `translated_images/` परिवर्तन गरिएका छैनन्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
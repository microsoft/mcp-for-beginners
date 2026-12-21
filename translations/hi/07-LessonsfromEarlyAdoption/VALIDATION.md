# मॉड्यूल 07 सत्यापन साक्ष्य

**जाँचा गया:** 2026-12-03. **दायरा:** अंग्रेज़ी स्रोत और नया स्थानीय Python
नमूना इसके अंतर्गत `07-LessonsfromEarlyAdoption` केवल। यह रिकॉर्ड प्रमाणित नहीं करता
अन्य मॉड्यूल, अनूदित प्रतियों, बाहरी सर्वरों या प्रोडक्शन परिनियोजनों को।

## परिणाम

बदला हुआ Python सर्वर और क्लाइंट आधिकारिक
`mcp==2.3.0` पैकेज के विरुद्ध चलते हैं। **एकीकरण के सभी नौ परीक्षण सफल हुए** को पुनर्स्थापित करने के बाद
पिन की गई प्रत्यक्ष निर्भरताओं को नए परिवेश में। ये वास्तविक
stdio उपप्रक्रियाओं और आधुनिक रॉ अनुरोधों की जाँच करते हैं, न कि नकली SDK की।

तीन व्यावसायिक परिदृश्य उदाहरणात्मक हैं। पहले बताए गए ग्राहक
परिणामों और अनुपालन आश्वासनों को
लेखों में साक्ष्य का समर्थन नहीं था, इसलिए हटा दिया गया है। वास्तविक ग्राहक परिणाम अब भी **असत्यापित**.

## निष्कर्षों और प्रतिस्थापनों के साक्ष्य

नीचे दिए गए मूल स्रोतों के लिंक, समीक्षा किए गए आधार संस्करण पर पिन किए गए हैं,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`किसी बदलती शाखा पर नहीं।

| निष्कर्ष | मूल साक्ष्य | समाधान और साक्ष्य |
| --- | --- | --- |
| 07-01: बिना स्रोत वाले अपनाने वाले और संख्यात्मक परिणाम | [समर्थन परिणाम](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) लागत में 30% कमी और निरंतरता में 45% सुधार का दावा करता है; [वित्तीय परिणाम](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) तैनाती 40% तेज़ होने का दावा करता है। इन आँकड़ों के साथ कोई अध्ययन, ग्राहक-संबंधी जानकारी, डेटासेट या मापन विधि नहीं दी गई है। | **असत्यापित**, मापे गए परिणाम नहीं। [README.md](README.md) अब मनगढ़ंत परिदृश्यों की पहचान करता है, उनके क्षेत्र-विशिष्ट सबक बनाए रखता है और बताता है कि परिणामों को कैसे मापा जा सकता है। प्रदर्शन के कोई वैकल्पिक आँकड़े प्रस्तुत नहीं किए गए हैं। |
| 07-02: Python अंश आधिकारिक SDK का चलने योग्य उदाहरण नहीं है | [मूल इंपोर्ट और हैंडलर](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) का उपयोग करते हैं `modelcontextprotocol.create_server`, `ServerConfig`और ऐसे एप्लिकेशन हैंडलर जो परिभाषित नहीं हैं। साफ़ आधिकारिक-SDK परिवेश में, `find_spec("modelcontextprotocol")` को `None`; `mcp.server.mcpserver.MCPServer` सफलतापूर्वक इंपोर्ट किया गया। | इसे इनके साथ बदला गया [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) और [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)जो आधारित हैं [आधिकारिक पंजीकरण उदाहरण पर](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)और वास्तविक stdio परीक्षणों पर। |
| 07-03: स्वास्थ्य सेवा अंश और अनुपालन आश्वासन के पास चलने योग्य आधार नहीं है | [मूल C# अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) का उपयोग करता है `MCPHostClient`, `EncryptionLevel.Medical`और `HIPAACompliantAuthProvider` बिना किसी पैकेज/प्रोजेक्ट कार्यान्वयन के, फिर पूर्ण HIPAA अनुपालन का दावा करता है। | इसे निष्पादित सिंथेटिक स्वास्थ्य-संदर्भ टूल से बदला गया। नैदानिक उपयोगिता और अनुपालन अब भी **असत्यापित**; कोई नैदानिक या कानूनी आकलन नहीं किया गया। यह दावा नहीं किया जाता कि हटाए गए अंश को कंपाइल किया गया था। |
| 07-04: वित्तीय अंश में चलने योग्य कार्यान्वयन नहीं है | [मूल Java अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) का संदर्भ देता है `org.mcp`, `SOCCompliantAccessControl`और ऐसे एप्लिकेशन-विशिष्ट प्रदाताओं का, जिनका स्रोत या बिल्ड मेनिफ़ेस्ट उपलब्ध नहीं है। | इसे MCP पर सीमित दशमलव अंकगणित से बदला गया। परीक्षण एक ज्ञात परिणाम, शून्य/और पूर्ण संभाव्यता तथा रिकवरी, अधिकतम जोखिम, आधे सेंट की राउंडिंग और अमान्य इनपुट को कवर करते हैं। पुराने अंश का Java कंपाइलेशन **असत्यापित**; इस मॉड्यूल में कोई पूर्ण Java प्रोजेक्ट मौजूद नहीं था। |
| 07-05: पुनर्निर्मित Playwright और Azure उदाहरण प्रकाशक के निष्पादन योग्य कार्यान्वयन नहीं हैं | [मूल ब्राउज़र कोड](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) का उपयोग करता है `createServer` से `modelcontextprotocol`; [Azure अनुभाग](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) प्रबंधित होस्टिंग और एक `mcp.microsoft.com/v1` कस्टम संसाधन प्रस्तुत करता है, जिसका कोई कार्यान्वयन नहीं है। | इसे प्रकाशक-स्रोत लिंक और ठोस प्रयोग-सीमाओं से बदला गया। [Playwright स्रोत](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) उसके वास्तविक पैकेज की पहचान करता है। [Azure स्रोत](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) सेवा टूल और रिमोट होस्टिंग में अंतर स्पष्ट करता है। किसी भी बाहरी कार्यान्वयन को निष्पादित नहीं किया गया। |
| 07-06: सेटअप निर्देशों में बेमेल पैकेज और पुराने होस्ट संबंधी मार्गदर्शन शामिल हैं | [मूल विक्रेता मार्गदर्शिका](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code कॉन्फ़िगरेशन को `settings.json`पर भेजती है; पंक्तियाँ 278, 319 और 338 पुराने MarkItDown, Playwright और Dev Box पैकेज नाम शामिल करती हैं। | [संशोधित मार्गदर्शिका](microsoft-mcp-servers.md) मौजूदा होस्ट मार्गदर्शन और पिन किए गए प्रकाशक साक्ष्य से लिंक करती है। सही दस्तावेज़ीकृत पहचानें हैं: Python `markitdown-mcp`, npm `@playwright/mcp`और डायरेक्टरी में सूचीबद्ध `@microsoft/devbox-mcp`। इंस्टॉलेशन अब भी **असत्यापित**; बिना पिन किए गए एक-क्लिक कमांडों को चुपचाप बदलने के बजाय हटा दिया गया। |
| 07-07: पुराना Foundry कमांड मौजूदा सेवा का मार्गदर्शन नहीं है | [मूल Foundry सेटअप](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) प्रयोगात्मक Git-आधारित कार्यान्वयन इंस्टॉल करता है। | यह [प्रकाशक सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) स्पष्ट रूप से उस जानकारी को पुराना बताती है और पाठकों को रिमोट प्रीव्यू की ओर निर्देशित करती है। मार्गदर्शिका अब यह अंतर बनाए रखती है। प्रीव्यू की उपलब्धता और प्रोटोकॉल समर्थन अब भी **असत्यापित**. |
| 07-08: बाहरी सर्वर के विवरण संगतता और परिणामों को बढ़ा-चढ़ाकर बताते हैं | [मूल अवलोकन](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) मापन के बिना वास्तविक दुनिया के प्रभाव का दावा करता है; [ब्राउज़र का किस्सा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) दावा करता है कि जनरेट किया गया परीक्षण पहली बार चलाने पर पास हुआ, लेकिन कोई निष्पादन योग्य आर्टिफ़ैक्ट उपलब्ध नहीं है। | हर बाहरी एकीकरण के लिए अब स्पष्ट **असत्यापित** प्रोटोकॉल/निष्पादन सीमा दी गई है। स्रोत विवरण खोज परिणाम, सुरक्षा प्रमाणन या मापे गए उत्पादकता साक्ष्य नहीं हैं। अनुपलब्ध SQL ब्लॉग का श्रेय और असमर्थित किस्से हटा दिए गए। |

ये दस्तावेज़ीकरण और नमूना-पुनरुत्पादकता संबंधी निष्कर्ष हैं। यह रिकॉर्ड
निजी भेद्यता संबंधी जानकारी प्रकाशित नहीं करता और न ही संपूर्ण
सुरक्षा आकलन का दावा करता है।

## स्रोत और संस्करण जाँच

यह [नवीनतम विनिर्देश URL](https://modelcontextprotocol.io/specification/latest)
इस समीक्षा के दौरान रीडायरेक्ट होकर `2026-07-28.md` पर गया।
[संस्करणित बदलाव-सूची](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
स्टेटलेस अनुरोध, खोज, परिणाम मेटाडेटा, कैश फ़ील्ड और परीक्षणों में उपयोग किए गए
त्रुटि-कोड बदलावों को परिभाषित करती है।

आधिकारिक Python SDK टैग `v2.3.0` GitHub के Git reference API से होकर
कमिट पर पहुँचा `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
इंस्टॉल किए गए पैकेज ने संस्करण `2.3.0`रिपोर्ट किया। पंजीकरण, प्रॉम्प्ट,
खोज और अपनाने से संबंधित स्रोत लिंक [नमूना README](samples/python/README.md).
में हैं। डोमेन फ़िक्स्चर और सूत्र मौलिक शिक्षण कोड हैं।

बाहरी क्षमताओं के विवरणों की जाँच इन प्रकाशक स्रोतों के आधार पर की गई:

| प्रकाशक रिपॉज़िटरी | समीक्षित संशोधन | स्रोत |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [डायरेक्टरी](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) और [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [बहिष्करण सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL और Microsoft 365 Agents Toolkit के विवरणों का श्रेय
Microsoft डायरेक्टरी को दिया गया है, न कि उनके कार्यान्वयनों की जाँच को।
दस बाहरी एकीकरणों में से किसी को चलाने का दावा नहीं किया जाता।

## स्थानीय जाँचों को दोहराएँ

PowerShell में रिपॉज़िटरी के मूल फ़ोल्डर से:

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

दर्ज किए गए रन में, वर्चुअल परिवेश को रिपॉज़िटरी में कमिट करने के बजाय
सेशन आर्टिफ़ैक्ट स्टोरेज में रखा गया था। कमांड में उस परिवेश के
पूर्ण Python निष्पादन योग्य का उपयोग किया गया; ऊपर दिया गया सापेक्ष-पथ संस्करण
योगदानकर्ताओं के समकक्ष वर्कफ़्लो को दर्शाता है।

| जाँच | देखा गया परिणाम |
| --- | --- |
| रनटाइम | Windows x64, CPython `3.13.17` |
| नई निर्भरता पुनर्स्थापना | निकास 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | निकास 0; `No broken requirements found.` |
| Python कंपाइलेशन | निकास 0 |
| Pytest | निकास 0; `9 passed` |
| दस्तावेज़ीकृत क्लाइंट | निकास 0; नीचे देखे गए फ़ील्ड |
| Markdown लिंट | निकास 0; CLI `0.24.2`, इंजन `0.42.2` |

देखे गए क्लाइंट फ़ील्ड (अंश, पूरा आउटपुट नहीं):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

ये [एकीकरण परीक्षण](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) स्थापित करते हैं:

- कैशिंग अक्षम करके सर्वर से वास्तविक खोज, जिसके बाद टाइप की गई
  क्षमता जाँचें, टूल, संसाधन और प्रॉम्प्ट।
- दोनों सहायता विषय और मानव-समीक्षा संकेतक, निश्चित स्वास्थ्य सेवा फ़िक्स्चर,
  और `"12.00"` अपेक्षित-हानि परिणाम।
- पाँच वित्तीय सीमा मामले, जिनमें शून्य/और पूर्ण हानि सीमाएँ, अधिकतम
  जोखिम और आधे सेंट पर हाफ-अप राउंडिंग व्यवहार शामिल हैं।
- अज्ञात के लिए स्पष्ट त्रुटियाँ/अनुपस्थित फ़िक्स्चर तर्क और चौदह अमान्य
  वित्तीय मानों के लिए, जिनमें गैर-परिमित, ऋणात्मक, सीमा से बाहर,
  अधिक सटीकता वाले, गलत प्रकार के, वैज्ञानिक संकेतन वाले और अंतिम न्यूलाइन वाले इनपुट शामिल हैं।
- अनुपलब्ध संसाधन JSON-RPC `-32602`.
- अलग प्रक्रिया के रूप में पूरा दस्तावेज़ीकृत क्लाइंट।
- आरंभीकरण के बिना रॉ stdio खोज और सूचियाँ **अनिवार्य**, आवश्यक परिणाम
  और कैश फ़ील्ड, सर्वर पहचान मेटाडेटा तथा असमर्थित संस्करण `-32022`.

रॉ अनुरोध उच्च-स्तरीय क्लाइंट के सीरियलाइज़ेशन से स्वतंत्र हैं।
यह संपूर्ण प्रोटोकॉल अनुरूपता परीक्षण नहीं है।

## स्वतंत्र Inspector CLI जाँच

2026-12-03 को आधिकारिक Inspector CLI ने संस्करण `2.17.0` की रिपोर्ट की और
नए सर्वर के टूल सफलतापूर्वक सूचीबद्ध किए और कॉल किए **आधुनिक** मोड में।
केवल-पठन स्रोत चेकआउट का सत्यापन यहाँ किया गया
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ने रिपोर्ट किया `v26.14.0`। यह उसी के लिए साक्ष्य है **स्रोत से बनाए गए CLI का,**,
प्रकाशित npm पैकेज, ब्राउज़र UI या Inspector ट्री के ऑडिट का नहीं।

दोनों आह्वान शून्य के साथ समाप्त हुए। `tools/list` ने तीन टूल लौटाए:
`lookup_support_article`, `get_training_case`, और `estimate_demo_expected_loss`.
कॉल करने पर `estimate_demo_expected_loss` ने लौटाया `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, और `formula_version="demo-el-v1"`.

नीचे दिए गए कमांड ऊपर वाले ही Python परिवेश का उपयोग करते हैं। सेट करें `$node` को
Node निष्पादन योग्य, `$inspector` को स्रोत बिल्ड के
`clients\cli\build\index.js`पर, और `$artifacts` को किसी मौजूदा निजी अस्थायी
डायरेक्टरी पर, जिसमें `inspector-client.json` हो `{}`। कॉन्फ़िगरेशन और स्थिति उसी अस्थायी डायरेक्टरी में रहती है, किसी अन्य उपयोगकर्ता के Inspector कॉन्फ़िगरेशन में नहीं।
इस बात की पुष्टि करता है कि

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

`--tool-args-json` दशमलव इनपुट को स्ट्रिंग के रूप में सुरक्षित रखता है, न कि
कुंजी/मान के रूपांतरण पर निर्भर करता है। हर कमांड अपना stdio सर्वर प्रोसेस लॉन्च करता है।
दर्ज किए गए रन में संपूर्ण परिणाम JSON फ़ाइलें और उनके संबंधित
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, और
`module07-inspector-loss.stderr.log` सेशन आर्टिफ़ैक्ट स्टोरेज में सुरक्षित रखे गए। पार्स किए गए
परिणामों की जाँच की गई कि उनमें ठीक तीन टूल हों और सिंथेटिक
अपेक्षित-हानि परिणाम सफल हो `"12.00"`.

इससे केवल स्थानीय सर्वर के लिए क्रॉस-क्लाइंट साक्ष्य जुड़ता है। यह सत्यापित नहीं करता
बाहरी एकीकरण, HTTP, UI वर्कफ़्लो या पूर्ण प्रोटोकॉल अनुरूपता।

## सीमाएँ और जारी सत्यापन

**असत्यापित:** HTTP ट्रांसपोर्ट और हेडर, रिमोट OAuth/प्राधिकरण, क्लाउड
परिनियोजन, ब्राउज़र वर्कफ़्लो, EHR/डेटाबेस एकीकरण, प्रदाता कॉल,
नैदानिक प्रभावशीलता, जोखिम-मॉडल की वैधता, अनुपालन, बाहरी-सर्वर
संशोधन, गैर-Windows निष्पादन और CPython के अलावा अन्य रनटाइम
`3.13.17`। स्थानीय फ़िक्स्चर परीक्षणों में इनमें से किसी की आवश्यकता नहीं थी और न ही इनका परीक्षण किया गया।

निर्भरताएँ प्रत्यक्ष संस्करणों पर पिन हैं, पूरी ट्रांज़िटिव लॉकफ़ाइल नहीं।
भविष्य में पैकेज की उपलब्धता और भविष्य में नए परिवेशों में पुनर्स्थापना के लिए नए साक्ष्य चाहिए।
इन जाँचों में सफल होने से भविष्य की नवीनता या सुरक्षा स्थापित नहीं होती।

सत्यापन अनुबंध में शामिल हैं `requirements-test.txt`, ऊपर दिया गया pytest
कमांड और दस्तावेज़ीकृत क्लाइंट कमांड। इसे
समन्वय करने वाले मूल-CI स्वामी को दिया गया; केवल इस मॉड्यूल का यह बदलाव मूल वर्कफ़्लो में संशोधन नहीं करता
और न ही उनके चलाए जाने का दावा करता है।

अंग्रेज़ी में किए गए ऐसे बदलाव जिन्हें सामान्य स्वचालित पुनःअनुवाद की आवश्यकता है:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, और
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
के अंतर्गत कोई फ़ाइल `translations/` या `translated_images/` में बदली नहीं गई।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
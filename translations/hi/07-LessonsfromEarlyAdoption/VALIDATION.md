# मॉड्यूल 07 सत्यापन साक्ष्य

**जाँचा गया:** 2026-12-03. **दायरा:** अंग्रेज़ी स्रोत और नया स्थानीय Python
के अंतर्गत `07-LessonsfromEarlyAdoption` केवल। यह रिकॉर्ड प्रमाणित नहीं करता
कि अन्य मॉड्यूल, अनुवादित प्रतियाँ, बाहरी सर्वर या प्रोडक्शन परिनियोजन सत्यापित हैं।

## परिणाम

बदला हुआ Python सर्वर और क्लाइंट आधिकारिक
`mcp==2.3.0` पैकेज के विरुद्ध चलते हैं। **नौ एकीकरण परीक्षण सफल हुए** बहाल करने के बाद
एक नए परिवेश में पिन की गई प्रत्यक्ष निर्भरताएँ। ये वास्तविक
stdio उपप्रक्रियाओं और कच्चे आधुनिक अनुरोधों को जाँचते हैं, न कि नकली SDK को।

तीन व्यावसायिक परिदृश्य उदाहरण मात्र हैं। पहले बताए गए ग्राहक
परिणामों और अनुपालन आश्वासनों के समर्थन में
लेखों में कोई साक्ष्य नहीं था और उन्हें हटा दिया गया है। वास्तविक ग्राहक परिणाम अब भी **असत्यापित**.

## निष्कर्षों और प्रतिस्थापनों के साक्ष्य

नीचे दिए गए मूल-स्रोत लिंक समीक्षित आधार संस्करण पर पिन किए गए हैं,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`किसी बदलती शाखा पर नहीं।

| निष्कर्ष | मूल साक्ष्य | समाधान और साक्ष्य |
| --- | --- | --- |
| 07-01: बिना स्रोत वाले अपनाने के दावे और संख्यात्मक परिणाम | [समर्थन परिणाम](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) में लागत में 30% कमी और निरंतरता में 45% सुधार का दावा है; [वित्तीय परिणाम](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) में परिनियोजन 40% तेज़ होने का दावा है। इन आँकड़ों के साथ कोई अध्ययन, ग्राहक-आरोपण, डेटासेट या मापन विधि नहीं दी गई है। | **असत्यापित**, इन्हें मापा हुआ परिणाम नहीं माना गया है। [README.md](README.md) अब काल्पनिक परिदृश्यों की पहचान करता है, उनसे जुड़े क्षेत्रीय सबक सुरक्षित रखता है और बताता है कि परिणाम कैसे मापे जा सकते हैं। प्रदर्शन के कोई वैकल्पिक आँकड़े नहीं दिए गए हैं। |
| 07-02: Python अंश आधिकारिक SDK का चलने योग्य उदाहरण नहीं है | [मूल आयात और हैंडलर](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) का उपयोग करते हैं `modelcontextprotocol.create_server`, `ServerConfig`और अपरिभाषित अनुप्रयोग हैंडलर। स्वच्छ आधिकारिक-SDK परिवेश में, `find_spec("modelcontextprotocol")` ने `None`; `mcp.server.mcpserver.MCPServer` सफलतापूर्वक आयात किया। | इससे बदला गया [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) और [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)जो इस पर आधारित हैं [आधिकारिक पंजीकरण उदाहरण](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)और वास्तविक stdio परीक्षणों पर। |
| 07-03: स्वास्थ्य-सेवा अंश और अनुपालन आश्वासन के पास चलने योग्य आधार नहीं है | [मूल C# अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) का उपयोग करता है `MCPHostClient`, `EncryptionLevel.Medical`और `HIPAACompliantAuthProvider` बिना किसी पैकेज/परियोजना कार्यान्वयन के; फिर पूर्ण HIPAA अनुपालन का दावा करता है। | इसे चलाए गए सिंथेटिक स्वास्थ्य-सेवा संदर्भ टूल से बदला गया। नैदानिक उपयोगिता और अनुपालन अब भी **असत्यापित**; कोई नैदानिक या कानूनी आकलन नहीं किया गया। यह दावा नहीं किया जाता कि हटाए गए अंश को संकलित किया गया था। |
| 07-04: वित्तीय अंश में चलने योग्य कार्यान्वयन नहीं है | [मूल Java अंश](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) का संदर्भ देता है `org.mcp`, `SOCCompliantAccessControl`और स्रोत या बिल्ड मैनिफ़ेस्ट के बिना अनुप्रयोग-विशिष्ट प्रदाताओं का उपयोग करता है। | इसे MCP पर सीमित दशमलव अंकगणित से बदला गया। परीक्षण एक ज्ञात परिणाम, शून्य/पूर्ण संभावनाओं और वसूली, अधिकतम जोखिम, आधे-सेंट राउंडिंग और अमान्य इनपुट को जाँचते हैं। पुराने अंश का Java संकलन **असत्यापित**; इस मॉड्यूल में कोई पूर्ण Java परियोजना मौजूद नहीं थी। |
| 07-05: पुनर्निर्मित Playwright और Azure उदाहरण प्रकाशक के चलने योग्य कार्यान्वयन नहीं हैं | [मूल ब्राउज़र कोड](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) का उपयोग करता है `createServer` से `modelcontextprotocol`; [Azure अनुभाग](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) प्रबंधित होस्टिंग और एक `mcp.microsoft.com/v1` कस्टम संसाधन प्रस्तुत करता है, लेकिन उसका कोई कार्यान्वयन नहीं है। | इसे प्रकाशक-स्रोत लिंक और ठोस प्रयोग-सीमाओं से बदला गया। [Playwright स्रोत](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) उसके वास्तविक पैकेज की पहचान करता है। [Azure स्रोत](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) सेवा टूल को दूरस्थ होस्टिंग से अलग बताता है। दोनों में से किसी बाहरी कार्यान्वयन को चलाया नहीं गया। |
| 07-06: सेटअप निर्देशों में बेमेल पैकेज और पुरानी होस्ट जानकारी शामिल है | [मूल विक्रेता मार्गदर्शिका](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code कॉन्फ़िगरेशन को भेजती है `settings.json`; पंक्ति 278, 319 और 338 में पुराने MarkItDown, Playwright और Dev Box पैकेज नाम शामिल हैं। | [संशोधित मार्गदर्शिका](microsoft-mcp-servers.md) मौजूदा होस्ट निर्देशों और पिन किए गए प्रकाशक साक्ष्य से लिंक करती है। दस्तावेज़ में दिए गए सही पहचान-नाम Python `markitdown-mcp`, npm `@playwright/mcp`और डायरेक्टरी में सूचीबद्ध `@microsoft/devbox-mcp`हैं। इंस्टॉलेशन अब भी **असत्यापित**; अपिन किए गए एक-क्लिक आदेशों को चुपचाप बदलने के बजाय हटा दिया गया। |
| 07-07: पुराना Foundry आदेश मौजूदा सेवा के निर्देश नहीं देता | [मूल Foundry सेटअप](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) प्रायोगिक Git-आधारित कार्यान्वयन इंस्टॉल करता है। | यह [प्रकाशक सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) स्पष्ट रूप से उस जानकारी को पुराना बताती है और पाठकों को दूरस्थ पूर्वावलोकन की ओर निर्देशित करती है। मार्गदर्शिका अब यह अंतर बनाए रखती है। पूर्वावलोकन की उपलब्धता और प्रोटोकॉल समर्थन अब भी **असत्यापित**. |
| 07-08: बाहरी सर्वरों के विवरण अनुकूलता और परिणामों को बढ़ा-चढ़ाकर बताते हैं | [मूल अवलोकन](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) मापन के बिना वास्तविक दुनिया के प्रभाव का दावा करता है; [ब्राउज़र संबंधी किस्सा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) दावा करता है कि बनाया गया परीक्षण पहली बार में ही सफल हुआ, लेकिन कोई चलाने योग्य आर्टिफ़ैक्ट नहीं देता। | अब हर बाहरी एकीकरण के लिए स्पष्ट **असत्यापित** प्रोटोकॉल/निष्पादन सीमा दी गई है। स्रोत-विवरण, खोज के परिणाम, सुरक्षा प्रमाणन या उत्पादकता के मापे हुए साक्ष्य नहीं हैं। अनुपलब्ध SQL ब्लॉग का श्रेय और असमर्थित किस्से हटा दिए गए। |

ये दस्तावेज़ीकरण और नमूना-पुनरुत्पादकता से जुड़े निष्कर्ष हैं। यह रिकॉर्ड
निजी भेद्यता-संबंधी जानकारी प्रकाशित नहीं करता और न ही संपूर्ण
सुरक्षा आकलन का दावा करता है।

## स्रोत और संस्करण जाँच

समीक्षा के दौरान [नवीनतम विनिर्देश URL](https://modelcontextprotocol.io/specification/latest)
ने पुनर्निर्देशित किया `2026-07-28.md` पर।
[संस्करणित बदलाव-लॉग](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
स्टेटलेस अनुरोध, खोज, परिणाम मेटाडेटा, कैश फ़ील्ड और
परीक्षणों में इस्तेमाल किए गए त्रुटि-कोड बदलावों को परिभाषित करता है।

आधिकारिक Python SDK टैग `v2.3.0` GitHub के Git संदर्भ API के ज़रिए
इस कमिट पर पहुँचा `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
इंस्टॉल किए गए पैकेज ने संस्करण `2.3.0`बताया। पंजीकरण, प्रॉम्प्ट,
खोज और अपनाने के स्रोत लिंक यहाँ हैं [नमूना README में](samples/python/README.md).
क्षेत्र-विशिष्ट फ़िक्स्चर और सूत्र मौलिक शिक्षण कोड हैं।

बाहरी क्षमताओं के विवरण इन प्रकाशक स्रोतों से जाँचे गए:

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
यह दावा नहीं किया जाता कि दस बाहरी एकीकरणों में से किसी को चलाया गया।

## स्थानीय जाँचें पुनः चलाएँ

PowerShell में रिपॉज़िटरी रूट से:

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

दर्ज रन में वर्चुअल परिवेश को रिपॉज़िटरी में कमिट करने के बजाय
सेशन आर्टिफ़ैक्ट स्टोरेज में रखा गया था। आदेशों में उस
परिवेश के Python निष्पादन योग्य का पूर्ण पथ इस्तेमाल हुआ; ऊपर दिया गया सापेक्ष-पथ वाला संस्करण
योगदानकर्ता के लिए समकक्ष कार्यप्रवाह है।

| जाँच | देखा गया परिणाम |
| --- | --- |
| रनटाइम | Windows x64, CPython `3.13.17` |
| नई निर्भरताएँ बहाल करना | निकास 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | निकास 0; `No broken requirements found.` |
| Python संकलन | निकास 0 |
| Pytest | निकास 0; `9 passed` |
| दस्तावेज़ित क्लाइंट | निकास 0; नीचे दिए गए फ़ील्ड देखे गए |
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

ये [एकीकरण परीक्षण](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) साबित करते हैं:

- कैशिंग अक्षम करके सर्वर से वास्तविक खोज, फिर प्रकार-जाँची
  क्षमताओं की जाँच, टूल, संसाधन और प्रॉम्प्ट।
- दोनों समर्थन विषय और मानव-समीक्षा चिह्न, निश्चित स्वास्थ्य-सेवा फ़िक्स्चर,
  और `"12.00"` अपेक्षित-हानि परिणाम।
- पाँच वित्तीय सीमांत मामले, जिनमें शून्य/पूर्ण हानि सीमाएँ, अधिकतम
  जोखिम और आधे सेंट पर हाफ-अप राउंडिंग व्यवहार शामिल हैं।
- अज्ञात के लिए स्पष्ट त्रुटियाँ/लापता फ़िक्स्चर तर्क और चौदह अमान्य
  वित्तीय मानों के लिए, जिनमें गैर-सीमित, ऋणात्मक, सीमा से बाहर,
  अत्यधिक परिशुद्धता, गलत प्रकार, वैज्ञानिक संकेतन और अंत में न्यूलाइन वाले इनपुट शामिल हैं।
- गुम संसाधन के लिए JSON-RPC `-32602`.
- एक अलग प्रक्रिया के रूप में पूरा दस्तावेज़ित क्लाइंट।
- आरंभीकरण **के बिना कच्ची stdio खोज और सूचियाँ**, आवश्यक परिणाम
  और कैश फ़ील्ड, सर्वर पहचान मेटाडेटा तथा असमर्थित संस्करण `-32022`.

कच्चे अनुरोध उच्च-स्तरीय क्लाइंट के क्रमांकन से स्वतंत्र हैं।
यह प्रोटोकॉल-अनुरूपता का संपूर्ण परीक्षण नहीं है।

## स्वतंत्र Inspector CLI जाँच

2026-12-03 को आधिकारिक Inspector CLI ने संस्करण `2.17.0` बताया और
नए सर्वर के टूल को सफलतापूर्वक सूचीबद्ध करके कॉल किया **आधुनिक** मोड में।
केवल-पठन स्रोत चेकआउट को सत्यापित किया गया
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ने `v26.14.0`बताया। यह उस **स्रोत से बनाए गए CLI**,
का साक्ष्य है, प्रकाशित npm पैकेज, ब्राउज़र UI या Inspector ट्री के ऑडिट का नहीं।

दोनों आह्वान शून्य निकास कोड के साथ पूरे हुए। `tools/list` ने तीन टूल लौटाए:
`lookup_support_article`, `get_training_case`, और `estimate_demo_expected_loss`.
कॉल करने पर `estimate_demo_expected_loss` ने लौटाया `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, और `formula_version="demo-el-v1"`.

नीचे दिए गए आदेश ऊपर वाले Python परिवेश का ही उपयोग करते हैं। सेट करें `$node` को
Node निष्पादन योग्य पर, `$inspector` को स्रोत बिल्ड के
`clients\cli\build\index.js`पर, और `$artifacts` को किसी मौजूदा निजी अस्थायी
डायरेक्टरी पर, जिसमें `inspector-client.json` हो `{}`। कॉन्फ़िगरेशन और स्थिति
उसी अस्थायी डायरेक्टरी में रहती है, किसी अन्य उपयोगकर्ता के Inspector कॉन्फ़िगरेशन में नहीं।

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

`--tool-args-json` दशमलव इनपुट को स्ट्रिंग के रूप में रखता है, बजाय इस पर निर्भर रहने के कि
कुंजी/मान का रूपांतरण हो। हर आदेश अपनी stdio सर्वर प्रक्रिया शुरू करता है।
दर्ज रन में पूरे परिणाम वाली JSON फ़ाइलें और उनसे संबंधित
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, और
`module07-inspector-loss.stderr.log` सेशन आर्टिफ़ैक्ट स्टोरेज में सहेजे गए। पार्स किए गए
परिणामों की जाँच करके पुष्टि की गई कि ठीक तीन टूल थे और एक सफल, सिंथेटिक
अपेक्षित-हानि परिणाम `"12.00"`.

इससे केवल स्थानीय सर्वर के लिए अलग क्लाइंट का साक्ष्य जुड़ता है। यह सत्यापित नहीं करता
कि बाहरी एकीकरण, HTTP, UI कार्यप्रवाह या पूर्ण प्रोटोकॉल-अनुरूपता सही हैं।

## सीमाएँ और जारी सत्यापन

**असत्यापित:** HTTP ट्रांसपोर्ट और हेडर, दूरस्थ OAuth/प्राधिकरण, क्लाउड
परिनियोजन, ब्राउज़र कार्यप्रवाह, EHR/डेटाबेस एकीकरण, प्रदाता कॉल,
नैदानिक प्रभावशीलता, जोखिम-मॉडल की वैधता, अनुपालन, बाहरी-सर्वर
संशोधन, गैर-Windows निष्पादन और CPython के अलावा अन्य
`3.13.17`रनटाइम संस्करण। इनमें से किसी की स्थानीय फ़िक्स्चर परीक्षणों में आवश्यकता नहीं थी और न ही इनका परीक्षण हुआ।

निर्भरताएँ प्रत्यक्ष संस्करण-पिन हैं, पूर्ण ट्रांज़िटिव लॉकफ़ाइल नहीं।
भविष्य में पैकेज उपलब्ध होने और नए स्वच्छ इंस्टॉलेशन के लिए नए साक्ष्य चाहिए।
इन जाँचों में सफल होना भविष्य में नवीनता या सुरक्षा स्थापित नहीं करता।

सत्यापन अनुबंध में शामिल हैं `requirements-test.txt`, ऊपर दिया गया pytest
आदेश और दस्तावेज़ित क्लाइंट आदेश। इसे
समन्वयकारी रूट-CI स्वामी को दिया गया; केवल इस मॉड्यूल का बदलाव रूट वर्कफ़्लो को संपादित नहीं करता
और न ही यह दावा करता है कि वे वर्कफ़्लो चलाए गए हैं।

अंग्रेज़ी में ऐसे बदलाव जिनका सामान्य स्वचालित पुनःअनुवाद आवश्यक है:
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
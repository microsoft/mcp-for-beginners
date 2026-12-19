# मॉड्यूल 07 पडताळणीचे पुरावे

**तपासले:** 2026-12-03. **व्याप्ती:** इंग्रजी मूळ आणि नवीन स्थानिक Python
खालील नमुना `07-LessonsfromEarlyAdoption` पुरतेच. या नोंदीद्वारे प्रमाणित होत नाहीत
इतर मॉड्यूल, अनुवादित प्रती, बाह्य सर्व्हर किंवा उत्पादनातील तैनाती.

## निकाल

बदललेला Python सर्व्हर आणि क्लायंट अधिकृत
`mcp==2.3.0` पॅकेजच्या आधारे चालतात. **एकत्रीकरणाच्या नऊ चाचण्या उत्तीर्ण झाल्या** पिन केलेल्या थेट अवलंबित्वांची
स्वच्छ वातावरणात पुनर्स्थापना केल्यानंतर. त्या प्रत्यक्ष
stdio उपप्रक्रिया आणि कच्च्या आधुनिक विनंत्यांची चाचणी घेतात; मॉक केलेल्या SDK ची नाही.

तीन व्यावसायिक परिस्थिती केवळ उदाहरणादाखल आहेत. यापूर्वी सांगितलेले ग्राहकांचे
निकाल आणि अनुपालनाची आश्वासने लेखांमधील पुराव्याने समर्थित नव्हती
आणि ती काढून टाकली आहेत. वास्तविक ग्राहकांचे परिणाम अजूनही **असत्यापित**.

## निष्कर्ष आणि बदलांसाठीचे पुरावे

खालील मूळ स्रोतांच्या दुव्यांना तपासलेल्या आधारभूत आवृत्तीशी जोडले आहे,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`बदलत राहणाऱ्या शाखेशी नाही.

| निष्कर्ष | मूळ पुरावा | निराकरण आणि पुरावा |
| --- | --- | --- |
| 07-01: स्रोत नसलेले स्वीकारकर्ते आणि संख्यात्मक परिणाम | [समर्थनाचा निकाल](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) खर्चात 30% घट आणि सुसंगततेत 45% सुधारणा झाल्याचे दावे; [वित्तीय निकाल](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) तैनाती 40% जलद झाल्याचा दावा. या आकड्यांसोबत कोणताही अभ्यास, ग्राहकाचा संदर्भ, डेटासेट किंवा मापनपद्धत दिलेली नाही. | **असत्यापित**, मोजलेले परिणाम नाहीत. [README.md](README.md) आता काल्पनिक परिस्थिती असल्याचे स्पष्ट करते, त्यातील क्षेत्रविशिष्ट शिकवण कायम ठेवते आणि परिणाम कसे मोजता येतील हे सांगते. पर्यायी कामगिरीचे आकडे दिलेले नाहीत. |
| 07-02: Python कोडचा तुकडा चालवता येणारे अधिकृत-SDK उदाहरण नाही | [मूळ imports आणि handlers](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) वापरतात `modelcontextprotocol.create_server`, `ServerConfig`आणि अपरिभाषित अनुप्रयोग handlers. अधिकृत SDK च्या स्वच्छ वातावरणात, `find_spec("modelcontextprotocol")` आयात झाले `None`; `mcp.server.mcpserver.MCPServer` यशस्वीरित्या. | यांच्या जागी [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) आणि [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)वापरले आहेत; ते [अधिकृत नोंदणीच्या उदाहरणावर](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)आधारित असून त्यांच्यासोबत प्रत्यक्ष stdio चाचण्या आहेत. |
| 07-03: आरोग्यसेवेचा कोडचा तुकडा आणि अनुपालनाचे आश्वासन यांना चालवता येण्याजोगा आधार नाही | [मूळ C# कोडचा तुकडा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) वापरतो `MCPHostClient`, `EncryptionLevel.Medical`आणि `HIPAACompliantAuthProvider` पॅकेजशिवाय/प्रकल्पाची अंमलबजावणी करतो, आणि नंतर पूर्ण HIPAA अनुपालनाचा दावा करतो. | त्याऐवजी कृत्रिम आरोग्यसेवा-संदर्भ साधन तयार करून चालवले आहे. वैद्यकीय उपयुक्तता आणि अनुपालन अजूनही **असत्यापित**; कोणतेही वैद्यकीय किंवा कायदेशीर मूल्यमापन झालेले नाही. काढून टाकलेला कोडचा तुकडा संकलित केला होता असा दावा नाही. |
| 07-04: वित्तीय कोडच्या तुकड्यात चालवता येण्याजोगी अंमलबजावणी नाही | [मूळ Java कोडचा तुकडा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) संदर्भ देतो `org.mcp`, `SOCCompliantAccessControl`आणि स्रोत किंवा बिल्ड मॅनिफेस्ट नसलेल्या अनुप्रयोग-विशिष्ट providers चा. | त्याऐवजी MCP वर मर्यादित दशांश अंकगणित वापरले आहे. चाचण्यांमध्ये ज्ञात निकाल, शून्य/पूर्ण संभाव्यता आणि पुनर्प्राप्ती, कमाल एक्स्पोजर, अर्ध्या-सेंटचे राउंडिंग आणि अवैध इनपुट समाविष्ट आहेत. जुन्या कोडच्या Java संकलनाची स्थिती **असत्यापित**; या मॉड्यूलमध्ये पूर्ण Java प्रकल्प नव्हता. |
| 07-05: पुन्हा तयार केलेली Playwright आणि Azure उदाहरणे चालवता येण्याजोगी प्रकाशक-अंमलबजावणी नाहीत | [मूळ ब्राउझर कोड](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) वापरतो `createServer` यामधून `modelcontextprotocol`; [Azure विभाग](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) व्यवस्थापित होस्टिंग आणि एक `mcp.microsoft.com/v1` सानुकूल resource अंमलबजावणीविना सादर करतो. | त्याऐवजी प्रकाशक-स्रोतांचे दुवे आणि प्रयोगांच्या ठोस मर्यादा दिल्या आहेत. [Playwright स्रोत](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) त्याचे प्रत्यक्ष पॅकेज नमूद करतो. [Azure स्रोत](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) सेवा साधने आणि दूरस्थ होस्टिंग यांतील फरक स्पष्ट करतो. बाह्य अंमलबजावणींपैकी कोणतीही चालवली नाही. |
| 07-06: सेटअप सूचनांमध्ये विसंगत पॅकेज आणि कालबाह्य होस्ट मार्गदर्शन आहे | [मूळ विक्रेता मार्गदर्शक](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) VS Code कॉन्फिगरेशन येथे पाठवतो `settings.json`; ओळी 278, 319 आणि 338 मध्ये जुनी MarkItDown, Playwright आणि Dev Box पॅकेज नावे आहेत. | [सुधारित मार्गदर्शक](microsoft-mcp-servers.md) सध्याच्या होस्ट मार्गदर्शनाचे आणि पिन केलेल्या प्रकाशक-पुराव्याचे दुवे देतो. दस्तऐवजीकरणातील योग्य ओळखी Python `markitdown-mcp`, npm `@playwright/mcp`आणि निर्देशिकेत सूचीबद्ध `@microsoft/devbox-mcp`अशी आहेत. स्थापना अजूनही **असत्यापित**; पिन न केलेल्या एका-क्लिक आदेशांच्या जागी दुसरे आदेश गुपचूप वापरण्याऐवजी ते काढून टाकले. |
| 07-07: जुना Foundry आदेश सध्याच्या सेवेचे मार्गदर्शन नाही | [मूळ Foundry सेटअप](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) प्रायोगिक Git-आधारित अंमलबजावणी स्थापित करतो. | ही [प्रकाशकाची सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ती माहिती कालबाह्य असल्याचे स्पष्टपणे नमूद करते आणि दूरस्थ preview कडे निर्देशित करते. मार्गदर्शकात आता हा फरक कायम ठेवला आहे. Preview उपलब्धता आणि प्रोटोकॉल समर्थन अजूनही **असत्यापित**. |
| 07-08: बाह्य सर्व्हरचे वर्णन सुसंगतता आणि परिणामांबद्दल अतिशयोक्ती करते | [मूळ आढावा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) मोजमापांशिवाय वास्तविक-जगातील परिणामांचा दावा करतो; [ब्राउझरमधील किस्सा](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) चालवता येण्याजोगी कृतीसंचिका नसताना तयार केलेली चाचणी पहिल्याच प्रयत्नात उत्तीर्ण झाल्याचा दावा करतो. | आता प्रत्येक बाह्य एकत्रीकरणासाठी स्पष्ट **असत्यापित** प्रोटोकॉल/अंमलबजावणीची मर्यादा दिली आहे. स्रोतांचे वर्णन म्हणजे शोधाचे निकाल, सुरक्षा प्रमाणपत्रे किंवा उत्पादकतेचे मोजलेले पुरावे नव्हेत. उपलब्ध नसलेला SQL ब्लॉगचा संदर्भ आणि आधार नसलेले किस्से काढून टाकले. |

हे दस्तऐवजीकरण आणि नमुन्याच्या पुनरुत्पादनक्षमतेविषयीचे निष्कर्ष आहेत. या नोंदीत
खाजगी असुरक्षा-माहिती उघड केलेली नाही किंवा संपूर्ण
सुरक्षा-मूल्यमापन केल्याचा दावा नाही.

## स्रोत आणि आवृत्ती तपासण्या

ही [नवीनतम specification URL](https://modelcontextprotocol.io/specification/latest)
या तपासणीदरम्यान पुनर्निर्देशित झाली `2026-07-28.md` येथे. आवृत्ती-निहाय
[बदल नोंद](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
चाचण्यांमध्ये वापरलेल्या stateless विनंत्या, शोध, निकाल मेटाडेटा, cache फील्ड आणि
त्रुटी-कोडमधील बदल निश्चित करते.

अधिकृत Python SDK tag `v2.3.0` GitHub च्या Git reference API द्वारे
या commit वर निराकरण झाले `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
स्थापित पॅकेजने आवृत्ती नोंदवली `2.3.0`. नोंदणी, prompt,
शोध आणि स्वीकार यांसाठीच्या स्रोत-दुव्यांचा समावेश [नमुना README मध्ये आहे](samples/python/README.md).
क्षेत्रीय fixtures आणि सूत्र हे मूळ शिकवणीसाठीचे कोड आहेत.

बाह्य क्षमता-वर्णनांची या प्रकाशक-स्रोतांशी पडताळणी केली:

| प्रकाशकाचे repository | तपासलेली revision | स्रोत |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Directory](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) आणि [Azure README](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [MCP README](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [नापसंतीची सूचना](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Dev Box, SQL आणि Microsoft 365 Agents Toolkit यांची वर्णने
Microsoft directory ला श्रेयित आहेत; त्यांच्या अंमलबजावणींच्या परीक्षणाला नाही.
दहा बाह्य एकत्रीकरणांपैकी कोणतेही चालवले असल्याचा दावा नाही.

## स्थानिक तपासण्या पुन्हा चालवा

PowerShell मध्ये repository च्या मूळ निर्देशिकेतून:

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

नोंदवलेल्या रनमध्ये आभासी वातावरण repository मध्ये commit करण्याऐवजी
session artifact storage मध्ये ठेवले होते. आदेशांमध्ये त्या
वातावरणातील Python executable चा पूर्ण path वापरला; वरील सापेक्ष-path आवृत्ती ही
योगदानकर्त्यांसाठीची समतुल्य कार्यपद्धती आहे.

| तपासणी | निरीक्षित निकाल |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| अवलंबित्वांची नव्याने पुनर्स्थापना | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Python संकलन | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| दस्तऐवजीकृत क्लायंट | Exit 0; खालील फील्ड निरीक्षित |
| Markdown lint | Exit 0; CLI `0.24.2`, इंजिन `0.42.2` |

निरीक्षित क्लायंट फील्ड (उताऱ्यातील; संपूर्ण आउटपुट नाही):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

या [एकत्रीकरण चाचण्या](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) हे सिद्ध करतात:

- कॅशिंग बंद असताना सर्व्हरकडून प्रत्यक्ष शोध, त्यानंतर प्रकार-आधारित
  क्षमता तपासण्या, tools, resources आणि prompts.
- दोन्ही समर्थन-विषय आणि मानवी-पुनरावलोकन चिन्हे, निश्चित आरोग्यसेवा fixture,
  आणि `"12.00"` अपेक्षित-तोट्याचा निकाल.
- शून्य/पूर्ण तोटा मर्यादा आणि कमाल
  एक्स्पोजर तसेच अर्ध्या सेंटवर half-round-up वर्तन यांसह पाच वित्तीय सीमावर्ती प्रकरणे.
- अज्ञात/गहाळ fixture युक्तिवाद आणि चौदा अवैध
  वित्तीय मूल्यांसाठी स्पष्ट त्रुटी; यात non-finite, ऋण, मर्यादेबाहेरील,
  अतिरिक्त दशांश अचूकता, चुकीचा प्रकार, scientific notation आणि शेवटी newline असलेली इनपुट्स समाविष्ट आहेत.
- गहाळ resource साठी JSON-RPC `-32602`.
- दस्तऐवजीकृत संपूर्ण क्लायंट स्वतंत्र प्रक्रिया म्हणून.
- आरंभीकरणाशिवाय कच्चे stdio शोध आणि सूची **करणे आवश्यक नव्हते**, आवश्यक निकाल
  आणि cache फील्ड, सर्व्हर-ओळख मेटाडेटा आणि असमर्थित आवृत्तीबाबतचे `-32022`.

कच्च्या विनंत्या उच्च-स्तरीय क्लायंटच्या serialization पासून स्वतंत्र आहेत.
ही संपूर्ण प्रोटोकॉल अनुरूपता चाचणी नाही.

## स्वतंत्र Inspector CLI तपासणी

2026-12-03 रोजी अधिकृत Inspector CLI ने आवृत्ती नोंदवली `2.17.0` आणि
नवीन सर्व्हरची साधने यशस्वीरीत्या सूचीबद्ध करून त्यांना कॉल केले **आधुनिक** मोडमध्ये.
केवळ-वाचनासाठीचा source checkout पडताळला होता
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js ने नोंदवले `v26.14.0`. हा **स्रोतापासून तयार केलेल्या CLI चा पुरावा आहे**,
प्रकाशित npm पॅकेज, browser UI किंवा Inspector tree च्या लेखापरीक्षणाचा नाही.

दोन्ही invocation शून्य exit code सह पूर्ण झाले. `tools/list` तीन tools परत केली:
`lookup_support_article`, `get_training_case`, आणि `estimate_demo_expected_loss`.
कॉल केल्यावर `estimate_demo_expected_loss` परत केले `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, आणि `formula_version="demo-el-v1"`.

खालील आदेश वरच्याच Python वातावरणाचा वापर करतात. सेट करा `$node` यावर
Node executable, `$inspector` source build च्या
`clients\cli\build\index.js`यावर, आणि `$artifacts` अस्तित्वात असलेल्या खाजगी scratch
निर्देशिकेवर; त्यात `inspector-client.json` असले पाहिजे `{}`. कॉन्फिगरेशन आणि स्थिती
त्या scratch निर्देशिकेतच राहतात; अन्य वापरकर्त्याच्या Inspector कॉन्फिगरेशनमध्ये नाहीत.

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

`--tool-args-json` दशांश इनपुट्सना strings म्हणून जतन करते;
key/value रूपांतरणावर अवलंबून राहत नाही. प्रत्येक आदेश स्वतःची stdio सर्व्हर प्रक्रिया सुरू करतो.
नोंदवलेल्या रनमध्ये पूर्ण निकालांच्या JSON फाइल्स आणि त्यांच्याशी संबंधित
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, आणि
`module07-inspector-loss.stderr.log` session artifact storage मध्ये जतन केले. विश्लेषित केलेल्या
निकालांमध्ये नेमकी तीन tools आणि यशस्वी, कृत्रिम
अपेक्षित-तोट्याचा निकाल तपासला, तो `"12.00"`.

यामुळे केवळ स्थानिक सर्व्हरसाठी वेगवेगळ्या क्लायंटचे अतिरिक्त पुरावे मिळतात. यामुळे
बाह्य एकत्रीकरणे, HTTP, UI कार्यप्रवाह किंवा संपूर्ण प्रोटोकॉल अनुरूपता पडताळली जात नाही.

## मर्यादा आणि सुरू असलेले प्रमाणीकरण

**असत्यापित:** HTTP वाहतूक आणि headers, दूरस्थ OAuth/अधिकृतीकरण, cloud
तैनाती, ब्राउझर कार्यप्रवाह, EHR/डेटाबेस एकत्रीकरणे, provider कॉल्स,
वैद्यकीय परिणामकारकता, जोखीम-मॉडेलची वैधता, अनुपालन, बाह्य-सर्व्हरच्या
revisions, Windows-बाहेरील अंमलबजावणी आणि CPython व्यतिरिक्तचे runtime
`3.13.17`. यांपैकी कशाचीही स्थानिक fixture चाचण्यांना आवश्यकता नव्हती किंवा त्यांची चाचणी झाली नाही.

अवलंबित्वे ही थेट आवृत्ती-पिन आहेत; संपूर्ण transitive lockfile नाहीत.
भविष्यातील पॅकेज उपलब्धता आणि भविष्यातील स्वच्छ पुनर्स्थापनेसाठी नव्या पुराव्याची गरज आहे.
या तपासण्या उत्तीर्ण झाल्याने भविष्यातील अद्ययावतपणा किंवा सुरक्षितता सिद्ध होत नाही.

प्रमाणीकरण करारामध्ये `requirements-test.txt`, वरील pytest
आदेश आणि दस्तऐवजीकृत क्लायंट आदेश यांचा समावेश आहे. तो
समन्वय करणाऱ्या root-CI मालकाला देण्यात आला; या मॉड्यूलपुरत्या बदलामुळे root workflows संपादित होत नाहीत
किंवा ते workflows चालवले असल्याचा दावा केला जात नाही.

सामान्य स्वयंचलित पुनःअनुवादासाठी आवश्यक असलेले इंग्रजी बदल:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, आणि
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
खालील कोणत्याही फाइलमध्ये `translations/` किंवा `translated_images/` बदल केलेले नाहीत.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
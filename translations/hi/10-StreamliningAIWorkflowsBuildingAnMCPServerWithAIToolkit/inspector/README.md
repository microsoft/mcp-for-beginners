# वर्कशॉप सर्वरों का निरीक्षण करें

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector एक वैकल्पिक क्लाइंट है, जिसका उपयोग सर्वर की
क्षमताओं की सूची बनाने और उन्हें कॉल करने के लिए किया जाता है। इसका उपयोग [लैब 2–4](../README.md#learning-path) के बाद करें
मॉड्यूल का Python परिवेश इंस्टॉल करने के बाद। आपको Inspector के लिए **2.18.0**,
Node.js **26.14.0 LTS**, Git, और सोर्स रिपॉज़िटरी तथा npm तक पहुँच की आवश्यकता है।
Inspector को Python सर्वरों की रनटाइम निर्भरताओं से अलग रखें।
इस प्रक्रिया में आधिकारिक सोर्स के अपरिवर्तनीय संशोधन का उपयोग किया जाता है
`20660ba5501e9a2637f46301782fdb4c595cad7e`, जिसे टैग किया गया है `2.18.0`.

यह सोर्स बिल्ड, मेल खाते
Inspector पैकेज की रजिस्ट्री में उपलब्धता पर निर्भरता से बचता है। यदि किसी निर्भरता की समीक्षा या इंस्टॉलेशन विफल हो जाए, तो
पुराने Inspector का विकल्प अपनाने के बजाय आगे बढ़ने से पहले उस समस्या का समाधान करें।

## आधिकारिक CLI बनाएँ

PowerShell में Module 10 निर्देशिका से चलाएँ। यदि आपका Windows चेकआउट
अधिकतम पथ-सीमा के करीब पहुँचता है, तो इसके बजाय छोटा चेकआउट पथ इस्तेमाल करें:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

अपेक्षित आउटपुट `2.18.0`है। सोर्स संशोधन स्थिर रहता है। स्पष्ट स्थानीय
निर्भरता ओवरराइड, वर्कशॉप के अपरिवर्तनीय आधिकारिक cross-spawn
7.1.1 सोर्स पिन और shell-quote पिन को बनाए रखते हैं तथा minimatch को अपडेट करते हैं। सीमित दायरे वाला
लॉक अपडेट, उनके आर्टिफ़ैक्ट की अखंडता दर्ज करता है, इससे पहले कि `npm ci`; बनी हुई
स्थानीय लॉकफ़ाइल को बनाए रखें। इंस्टॉल में लाइफ़साइकल स्क्रिप्ट निष्क्रिय रहती हैं; बिल्ड
की स्पष्ट रूप से समीक्षा की गई प्रक्रिया है। इसे चलाकर `npm audit fix` या सेटअप सफल कराने के लिए अखंडता जाँच में ढील न दें
। विफल या अनुपलब्ध ऑडिट के लिए समीक्षा आवश्यक है, न कि स्वच्छ ऑडिट का दावा।
यदि आधिकारिक रजिस्ट्री तक पहुँच न हो, तो स्वीकृत npm रजिस्ट्री का
उपयोग करें।

## stdio के माध्यम से तीनों लैब चलाकर जाँचें

सेट करें `$python` को [मॉड्यूल के सत्यापन परिवेश](../README.md#install-and-test-the-complete-module).
Module 10 से चलाएँ, इस `inspector` दस्तावेज़ निर्देशिका से नहीं:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

आधुनिक युग में `server/discover`का उपयोग होता है, `initialize`का नहीं। ब्राउज़र
परिणाम में शामिल होने की अपेक्षा करें, और मौसम परिणाम में `MCP browser lesson`होने की अपेक्षा करें, जो पहचानता है
कि सिएटल के लिए मौसम सिंथेटिक है। Inspector CLI परिणामों को सामान्यीकृत करता है और वायर एनवेलप के
`resultType: "complete"`को छोड़ सकता है; वास्तविक-SDK परीक्षण उस रॉ फ़ील्ड की पुष्टि करते हैं।
Git/एडिटर उदाहरण
जानबूझकर साइड इफ़ेक्ट की अनुमति दिए बिना टूल सूचीबद्ध करता है। इसके
[पृथक परीक्षण](../lab4/code/github_mcp_server/README.md#debug-and-test)
अस्थायी फ़िक्स्चर की वास्तविक क्लोनिंग करते हैं और एडिटर लॉन्च को कैप्चर करते हैं।

## Streamable HTTP चलाकर जाँचें

एक बार में एक सर्वर शुरू करें, उसके दस्तावेज़ित `http` कमांड का उपयोग करके। किसी दूसरे
टर्मिनल में, Module 10 पर लौटें और सेट करें `$inspector` और `$modern` फिर से, उसके बाद
चलाएँ:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ब्राउज़र, मौसम और Git एडिटर सर्वरों के लिए भी/इसे दोहराएँ। पोर्ट को दोबारा इस्तेमाल करने से पहले प्रत्येक लिस्नर को
रोकें।
[वास्तविक-SDK HTTP परीक्षणों में](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)रूटिंग हेडर और मेटाडेटा की जाँच करें; केवल HTTP 200 प्रतिक्रिया
प्रोटोकॉल अनुरूपता सिद्ध नहीं करती।

## वैकल्पिक वेब UI और विज़ुअल डीबगिंग

ऊपर दिया गया केवल-CLI बिल्ड, वेब UI या लॉन्चर शामिल नहीं करता। इन्हें
उसी सत्यापित सोर्स से बनाने के लिए, इनके सबप्रोजेक्ट इंस्टॉल करें और अपस्ट्रीम
बिल्ड स्क्रिप्ट चलाएँ:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspector द्वारा प्रिंट किया गया पूरा स्थानीय URL खोलें, जिसमें कोई भी टोकन शामिल हो।
टोकन और प्रॉक्सी को निजी रखें, लूपबैक
एंडपॉइंट से कनेक्ट करें, क्षमताओं की सूची बनाएँ और फ़िक्स्चर टूल चलाएँ।
Inspector प्रमाणीकरण निष्क्रिय न करें और प्रॉक्सी को सार्वजनिक रूप से उपलब्ध न कराएँ।

वेब ओवरराइड, रूट ओवरराइड से स्वतंत्र हैं, क्योंकि npm उस
डायरेक्टरी को एक अलग प्रोजेक्ट मानता है। यदि वैकल्पिक UI उपलब्ध न हो, तो
ऊपर दिए गए CLI कमांड का उपयोग करें। काम पूरा होने पर लॉन्चर और सर्वर रोक दें।

## समस्या निवारण

- यदि सोर्स संशोधन अलग हो, तो रुकें और टैग तथा नेटवर्क सोर्स की जाँच करें।
- यदि इंस्टॉल या ऑडिट विफल हो जाए, तो रिपोर्ट की गई निर्भरता या रजिस्ट्री
  त्रुटि की समीक्षा करें; जाँचों को दरकिनार न करें।
- यदि क्लाइंट HTTP के माध्यम से कनेक्ट न कर पाए, तो जाँचें कि सर्वर दिखाए गए
  URL पर चल रहा है और कोई अन्य प्रक्रिया उस पोर्ट का उपयोग नहीं कर रही है।

वापस जाएँ [लैब 2](../lab2/README.md), [लैब 3](../lab3/README.md)या
[लैब 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
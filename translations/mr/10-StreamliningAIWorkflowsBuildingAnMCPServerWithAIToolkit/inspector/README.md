# वर्कशॉप सर्व्हरची तपासणी करा

हा धडा यासाठी आहे [MCP तपशील 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector हा सर्व्हरच्या
क्षमता सूचीबद्ध करण्यासाठी आणि वापरण्यासाठीचा पर्यायी क्लायंट आहे. तो [प्रयोगशाळा 2–4](../README.md#learning-path) नंतर वापरा
मॉड्यूलचे Python वातावरण स्थापित केल्यानंतर. तुम्हाला Inspector, **2.18.0**,
Node.js **26.14.0 LTS**, Git, आणि स्रोत रिपॉझिटरी तसेच npm पर्यंत प्रवेश आवश्यक आहे.
Inspector ला Python सर्व्हरच्या रनटाइम अवलंबित्वांपासून वेगळे ठेवा.
ही प्रक्रिया अपरिवर्तनीय आवृत्तीवरील अधिकृत स्रोत वापरते
`20660ba5501e9a2637f46301782fdb4c595cad7e`या टॅगसह `2.18.0`.

ही स्रोत-बिल्ड जुळणारे Inspector पॅकेज रजिस्ट्रीमध्ये उपलब्ध असेल यावर अवलंबून राहत नाही. अवलंबित्व पुनरावलोकन किंवा स्थापना अयशस्वी झाल्यास, जुना Inspector वापरण्याऐवजी पुढे जाण्यापूर्वी ती समस्या सोडवा.
त्या समस्येचे निराकरण करा
पुढे जाण्यापूर्वी, जुन्या Inspector ची जागा वापरण्याऐवजी.

## अधिकृत CLI बिल्ड करा

PowerShell मध्ये Module 10 निर्देशिकेतून चालवा. तुमची Windows चेकआउट प्रत
कमाल पथ-लांबीच्या मर्यादेजवळ जात असल्यास, त्याऐवजी लहान चेकआउट पथ वापरा:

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

अपेक्षित आहे `2.18.0`ही स्रोत आवृत्ती निश्चित राहते. स्पष्ट स्थानिक
अवलंबित्व ओव्हरराइड्स वर्कशॉपचा अपरिवर्तनीय अधिकृत cross-spawn
7.1.1 स्रोत पिन आणि shell-quote पिन कायम ठेवतात आणि minimatch अद्ययावत करतात. मर्यादित व्याप्तीचे
लॉक अद्ययावत त्यांच्या आर्टिफॅक्टची अखंडता नोंदवते `npm ci`;
तयार झालेली स्थानिक लॉकफाइल जतन करा. इंस्टॉल करताना lifecycle scripts दडपल्या जातात; बिल्ड ही
स्पष्टपणे पुनरावलोकन केलेली पायरी आहे. सेटअप यशस्वी करण्यासाठी `npm audit fix` किंवा अखंडता तपासण्या शिथिल करू नका
अयशस्वी किंवा अनुपलब्ध ऑडिटसाठी पुनरावलोकन आवश्यक आहे; यशस्वी निकालाचा दावा करू नका.
अधिकृत रजिस्ट्रीपर्यंत पोहोचता येत नसल्यास मंजूर npm रजिस्ट्री वापरा
आणि पुढे जा.

## stdio वर तिन्ही प्रयोगशाळा तपासा

याचे मूल्य सेट करा `$python` पर्यंत [मॉड्यूलचे प्रमाणीकरण वातावरण](../README.md#install-and-test-the-complete-module).
Module 10 मधून चालवा, या `inspector` दस्तऐवजीकरणाच्या निर्देशिकेतून नव्हे:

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

आधुनिक आवृत्तीमध्ये `server/discover`वापरले जाते, `initialize`नाही. ब्राउझरच्या
निकालात `MCP browser lesson`असणे अपेक्षित आहे, आणि हवामानाच्या निकालात
सिएटलसाठी कृत्रिम हवामान असल्याचे दिसेल. Inspector CLI निकालांचे सामान्यीकरण करतो आणि वायर एन्व्हलपमधील
`resultType: "complete"`हे क्षेत्र वगळू शकतो; वास्तविक-SDK चाचण्या त्या कच्च्या क्षेत्राची पडताळणी करतात. हे
Git/एडिटर उदाहरण
दुष्परिणामांना परवानगी न देता साधनांची यादी जाणूनबुजून दाखवते. त्याच्या
[विलग चाचण्या](../lab4/code/github_mcp_server/README.md#debug-and-test)
तात्पुरत्या फिक्स्चरचे प्रत्यक्ष क्लोनिंग करून एडिटर सुरू होण्याची नोंद घेतात.

## Streamable HTTP तपासा

दस्तऐवजीकरणातील `http` आदेश वापरून एका वेळी एक सर्व्हर सुरू करा. दुसऱ्या
टर्मिनलमध्ये, Module 10 मध्ये परत जा आणि सेट करा `$inspector` आणि `$modern` पुन्हा, मग
चालवा:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ब्राउझर, हवामान आणि Git/एडिटर सर्व्हरसाठी हीच प्रक्रिया पुन्हा करा. प्रत्येक लिसनर थांबवा
त्याच पोर्टचा पुन्हा वापर करण्यापूर्वी. मधील रूटिंग हेडर आणि मेटाडेटा तपासा
[वास्तविक-SDK HTTP चाचण्यांमध्ये](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); केवळ HTTP 200 प्रतिसाद मिळाल्याने
प्रोटोकॉल अनुरूपता सिद्ध होत नाही.

## पर्यायी वेब UI आणि दृश्य डीबगिंग

वरील CLI-मात्र बिल्डमध्ये वेब UI किंवा लाँचर समाविष्ट नाही. ते
त्याच पडताळलेल्या स्रोतापासून बिल्ड करण्यासाठी, त्यांचे उपप्रकल्प स्थापित करा आणि अपस्ट्रीम
बिल्ड स्क्रिप्ट चालवा:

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

Inspector ने छापलेली संपूर्ण स्थानिक URL उघडा; त्यात कोणतेही टोकन असल्यास तेही समाविष्ट करा. ते
टोकन आणि प्रॉक्सी खाजगी ठेवा, लूपबॅक
एंडपॉइंटशी कनेक्ट करा, क्षमता सूचीबद्ध करा आणि फिक्स्चर साधन चालवा. Inspector चे प्रमाणीकरण बंद करू नका
किंवा प्रॉक्सी सार्वजनिकरीत्या उघडी करू नका.

वेब ओव्हरराइड्स रूट ओव्हरराइड्सपासून स्वतंत्र आहेत, कारण npm त्या
निर्देशिकेला वेगळा प्रकल्प मानतो. पर्यायी UI उपलब्ध नसल्यास,
वरील CLI आदेश वापरा. काम झाल्यावर लाँचर आणि सर्व्हर थांबवा.

## समस्यानिवारण

- स्रोत आवृत्ती वेगळी असल्यास, थांबा आणि टॅग तसेच नेटवर्क स्रोत तपासा.
- स्थापना किंवा ऑडिट अयशस्वी झाल्यास, नोंदवलेल्या अवलंबित्वाचे किंवा रजिस्ट्रीतील
  त्रुटीचे पुनरावलोकन करा; तपासण्या टाळू नका.
- क्लायंट HTTP द्वारे कनेक्ट होऊ शकत नसल्यास, सर्व्हर दर्शवलेल्या
  URL वर सुरू आहे आणि पोर्टवर दुसरी प्रक्रिया चालू नाही याची खात्री करा.

परत जा [प्रयोगशाळा 2](../lab2/README.md), [प्रयोगशाळा 3](../lab3/README.md)किंवा
[प्रयोगशाळा 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
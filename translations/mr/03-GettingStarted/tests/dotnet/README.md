# .NET नमुने स्थानिक पातळीवर तपासा

या धड्याचा संदर्भ आहे [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
यात अधिकृत C# SDK 2.4.1 वापरले आहे.

## तुम्ही काय शिकाल

हा ऐच्छिक, मध्यम-स्तराचा संदर्भ वापरा
[चाचणी आणि डीबगिंग](../../08-testing/README.md).
सेटअपचा वेळ वगळता, हा त्या धड्याच्या ४५–९० मिनिटांच्या अंदाजाचा भाग आहे.
तुम्ही नमुने तयार कराल, पाच सर्व्हरवर एक स्थानिक तपासणी चालवाल आणि
लाइव्ह मॉडेलच्या चाचणीतील निकालापासून टूलचा निकाल वेगळा ओळखाल.

## पूर्वतयारी

पूर्ण करा [.NET मधील पहिला सर्व्हर](../../01-first-server/solution/dotnet/README.md).
क्लायंट, टूल्स आणि ट्रान्सपोर्ट्सची उजळणी करण्यासाठी, पहा
[मूलभूत संकल्पना](../../../01-CoreConcepts/README.md).
रिपॉझिटरीची संपूर्ण क्लोन प्रत, PowerShell 7 आणि
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). केवळ runtime वापरून नमुने तयार करता येत नाहीत.

जर SDK `PATH`वर उपलब्ध नसेल, तर `DOTNET_HOST_PATH` याला त्याच्या `dotnet`
एक्झिक्युटेबलकडे आणि `DOTNET_ROOT` त्याच्या इंस्टॉलेशन निर्देशिकेकडे निर्देशित करा.

## तपासणी कशी कार्य करते

एक *प्राथमिक चाचणी* काही आवश्यक क्रिया सुरुवातीपासून शेवटपर्यंत तपासते. ही चाचणी सुरू करते
तयार केलेल्या Debug assemblies (DLL फाइल्स)प्रत्येक सर्व्हरची वैशिष्ट्ये शोधते आणि
त्याच्या टूल्सना कॉल करते. एक स्थानिक पर्यायी घटक मॉडेलच्या विनंतीला उत्तर देतो; क्लाउडची
प्रमाणपत्रे आवश्यक नाहीत.

## तयार करा आणि चालवा

### पायरी १: नमुने तयार करा

रिपॉझिटरीच्या मूळ निर्देशिकेतून, हा PowerShell ब्लॉक चालवा:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### पायरी २: प्राथमिक चाचणी चालवा

त्याच टर्मिनलमध्ये, चालवा:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

यशस्वी रनच्या शेवटच्या दोन ओळी अशा असतात:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell ला SDK सापडत नसेल, तर चालवा `& $dotnet --list-sdks` आणि शोधा
`10.0.404`. DLL फाइल नसल्यास, रिपॉझिटरीच्या मूळ निर्देशिकेतून पायरी १ पुन्हा चालवा:
रनर शोधतो `bin/Debug/net10.0`हे, Release बिल्ड नाही.

## चाचण्यांमध्ये काय तपासले जाते

क्लायंट विनंती करतो `2026-07-28` जुन्या आवृत्तीकडे वळल्याशिवाय.
तो वापरतो `server/discover` प्रत्येक सर्व्हर कशाला समर्थन देतो हे जाणून घेण्यासाठी, `tools/list`
त्याची टूल्स सूचीबद्ध करण्यासाठी आणि `tools/call` प्रत्येक टूल चालवण्यासाठी. चाचण्यांमध्ये हेही तपासले जाते:
निकालांचे प्रकार, कॅशेची माहिती, पुनरावृत्तीक्षम क्रम आणि असमर्थित
आवृत्तीची त्रुटी (`-32022`). HTTP विनंत्यांमध्ये त्यांची स्वतःची रूटिंग माहिती असते;
त्यांना जुन्या इनिशियलायझेशन हँडशेकची किंवा सेशन हेडरची गरज नसते.

अंकगणिताच्या युनिट चाचण्या कॅल्क्युलेटरची थेट तपासणी करतात; यात मूळ संख्या
आणि शून्याने भागाकार यांचाही समावेश आहे. मूलभूत क्लायंटने हे छापले पाहिजे `Result: Sum 4`.
मॉडेल क्लायंटसाठी, पर्यायी घटक कॉल करण्याची विनंती करतो `add`; परस्परसंवादी मंजुरी नसल्यास
MCP सर्व्हरकडे पाठवण्यापूर्वी क्लायंट तो कॉल नाकारतो.

रनर प्रत्यक्ष `02-client/client_example_csharp.cs`
तात्पुरत्या प्रकल्पातही तयार करतो आणि तो खऱ्या stdio सर्व्हरवर चालवतो.

आवृत्ती बदलल्यामुळे बदलू शकणाऱ्या SDK वर्तनाची तीन करार-तपासण्या निश्चिती करतात.
प्रत्येक तपासणी इन-प्रोसेस सर्व्हर आणि क्लायंट चालवते आणि वायरवरील JSON वाचते:

- **प्रोटोकॉल निश्चिती.** असा क्लायंट `McpClientOptions.ProtocolVersion` यावर सेट केलेला
  `2026-07-28` प्रत्येक विनंतीत ती आवृत्ती पाठवतो `_meta`. अशा सर्व्हरशी संपर्क साधल्यावर
  केवळ यालाच समर्थन देतो `2025-11-25`, तो
  `initialize`.
- **ऐच्छिक संरचित आउटपुट.** एखादा `null` टूलच्या आउटपुट
  स्कीमाला आवश्यक असलेला सदस्य असा लिहिला जातो `null`, आणि स्केलर `null` निकाल
  स्वीकारला जातो. परवानगी न देणारी स्कीमा `null` तो नाकारते.
- **अॅनोटेटेड मजकूर.** मजकूरातील `annotations` (audience आणि priority) तसेच
  resource-link `icons` यांची राउंड-ट्रिप होते. अज्ञात audience भूमिका नाकारली जाते.

ऐच्छिक आणि अॅनोटेटेड तपासण्या C# SDK 2.4.0 मध्ये अयशस्वी होतात; त्या आवृत्तीत
आवश्यक `null` सदस्य गाळले जातात आणि अॅनोटेटेड मजकुरासाठी `-32603` परत केले जाते. आवृत्ती
2.4.1 मध्ये दोन्ही समस्या दुरुस्त केल्या.

हे सर्व्हर टूल्सची जाहिरात करतात, resources किंवा prompts ची नाही. चाचणी संच
लाइव्ह क्लाउड कॉल्स, Docker, डिप्लॉयमेंट, परस्परसंवादी एडिटर्स किंवा native
आहे-त्याच-वेळी प्रकाशन (स्वतंत्र एक्झिक्युटेबल तयार करणे).
यांची तपासणी करत नाही. कोणतीही प्रमाणपत्रे किंवा शुल्क आकारणाऱ्या सेवा आवश्यक नाहीत.

## Inspector CLI तपासण्या

स्वतः एखादा विशिष्ट निकाल तपासण्यासाठी, Node.js 26.14.0 LTS आणि
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
वापरा. ही ऐच्छिक पायरी SDK चाचण्यांपासून वेगळी आहे.

प्रोटोकॉल तपासण्यासाठी पास करा `--protocol-era modern` या धड्याचा. एक
तयार केलेली DLL चालवा, `dotnet run` ऐवजी; त्यामुळे बिल्डचा आउटपुट
कनेक्शनवर दिसणार नाही. तुमच्या रजिस्ट्रीमध्ये Inspector ची निश्चित आवृत्ती
उपलब्ध नसल्यास, जुन्या आवृत्तीऐवजी त्याच्याशी जुळणारी source release वापरा.

अनुसरण करा [Inspector चे source-build मार्गदर्शक](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
आवृत्ती तपासणीपर्यंत. त्या PowerShell सत्रात, `$inspector` यात
तयार केलेल्या CLI फाइलचा निरपेक्ष मार्ग असतो. या रिपॉझिटरीच्या मूळ निर्देशिकेत परत जा,
आणि पहिल्या सर्व्हरची टूल्स सूचीबद्ध करून कॉल करा `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

सूचीत हे असते `add`; कॉल मजकूर `Sum 6`परत करतो. HTTP साठी, आधी
HTTP नमुना सुरू करा आणि एक्झिक्युटेबल व DLL युक्तिवादांच्या जागी
`http://127.0.0.1:3001/mcp --transport http`वापरा. टूलचे नाव `add_numbers`;
त्याचा निकाल मजकूर आहे `6`. CLI च्या JSON आउटपुटमध्ये टूलचा डेटा यामध्ये गुंडाळलेला असतो `result`.
या कमांड्स परस्परसंवादी Inspector UI तपासत नाहीत.

## नेटिव्ह अवलंबित्वांचे स्कॅन

प्रकल्प आणि त्यांच्यावर अवलंबून असलेली पॅकेजेस तपासण्यासाठी,
पायरी १ मधील तेच PowerShell सत्र वापरा:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

स्कॅनरचा आउटपुट आणि त्याचा एक्झिट कोड, दोन्ही वाचा. यशस्वी कमांडमधूनही
असुरक्षित पॅकेजेस आढळल्याचा अहवाल येऊ शकतो; सल्ला-स्रोत उपलब्ध नसणे म्हणजे
स्कॅनमध्ये काहीही आढळले नाही, असे नाही.

## तुमची समज तपासा

नक्कल केलेला मॉडेल कॉल टूल का चालवत नाही? ही चाचणी
परस्परसंवादी मंजुरीशिवाय चालते, म्हणून क्लायंट प्रस्तावित कॉल नाकारतो.

## सारांश आणि पुढील पायरी

स्थानिक तपासण्यांमध्ये लाइव्ह मॉडेलला कॉल न करता खरा क्लायंट नमुन्यांशी जोडला जातो.
परत जा [चाचणी आणि डीबगिंग](../../08-testing/README.md) आणि
तुमच्या स्वतःच्या सर्व्हरसाठी योग्य तपासणी निवडा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
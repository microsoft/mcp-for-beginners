# C# स्थलांतर कार्ड

> हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

C ला हलवण्यासाठी हे कार्ड वापरा# MCP पीअरला 2025-11-25 आवृत्तीवरून
अधिकृत C सह 2026-07-28 वर# SDK 2.4.1. यात 2.4.0 ते 2.4.1 मधील
पॅच, स्टेटलेस HTTP, डिस्कव्हरी-फर्स्ट क्लायंट, अवनत केलेले API आणि
Tasks एक्स्टेंशन कुठे आहे हे समाविष्ट आहे.

## लायब्ररी निवडा

- **अधिकृत SDK.** C वापरा# SDK 2.4.1 आणि .NET SDK 10.0.404 वर (रनटाइम 10.0.15),
  लक्ष्य ठेवून `net10.0`. C# हे
  [SDK सूचीमध्ये](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: होस्टिंग, डिपेन्डन्सी इंजेक्शन आणि stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP सर्व्हर
    (`WithHttpTransport` आणि `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 हे दोन्ही पॅकेजमधून मिळते.
- **एक पॅकेज, दोन्ही आवृत्त्या.** Java प्रमाणे, वेगळे "आधुनिक"
  पॅकेज नाही. तुम्ही आवृत्ती निवडता `ProtocolVersion` सर्व्हरवर आणि
  क्लायंट पर्यायांमध्ये.

## 2.4.0 ते 2.4.1

[आवृत्ती 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 रोजी प्रसिद्ध झाली. हा सिरियलायझेशन पॅच आहे, प्रोटोकॉलमधील बदल नाही.
[तुलना दृश्य](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
क्लायंटचा डिस्कव्हरी किंवा नेगोशिएशन कोड बदलत नाही. तीन बदल असे:

- **अॅनोटेट केलेली सामग्री
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 मध्ये, `annotations` आणि संसाधन लिंक्स असलेली सामग्री `icons`
  सिरियलाइझ करण्यात अयशस्वी होत असे. क्लायंटला मिळत असे `-32603` "एक त्रुटी आली." 2.4.1
  ही समस्या दुरुस्त करते.
- **नल प्रॉपर्टीज
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  डीफॉल्ट सिरियलायझर पर्याय आता लिहितात `null` वापरकर्त्याने परिभाषित केलेल्या प्रॉपर्टीज,
  मध्ये `structuredContent` आणि क्लायंट पाठवतात त्या टूल आर्ग्युमेंट्समध्ये. प्रोटोकॉल
  प्रकारांमध्ये नल सदस्य वगळले जातात. Tasks सर्व्हर आता नेहमी लिहितो `ttlMs`
  (`null` म्हणजे अमर्यादित), आणि 2.4.0 Tasks क्लायंट वाचू शकत नाही
  `"ttlMs": null`. आधी Tasks क्लायंट अपग्रेड करा किंवा स्टोअरला मर्यादित मूल्य द्या
  `DefaultTimeToLive`.
- **सॅम्पलिंग मीडिया
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  सॅम्पलिंगमधील इमेज आणि ऑडिओ डेटा आता दोनदा base64-एन्कोड होत नाही.

यापैकी कोणत्याही बदलाचा धड्यातील कॉल्सवर परिणाम होत नाही. प्रत्येक C# सॅम्पल
यासह तयार केला `0 Warning(s)` आणि `0 Error(s)` आणि दोन्ही
आवृत्त्यांवर त्याचा टेस्ट सूट पास झाला. मधील कॉन्ट्रॅक्ट तपासण्या
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) हे सिद्ध करतात की हे दोन
दुरुस्त्या योग्य आहेत. 2.4.0 वर त्या अपेक्षित कारणाने अयशस्वी होतात:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## सर्व्हर: स्टेटलेस HTTP हे डीफॉल्ट आहे

`HttpServerTransportOptions.SessionMode` डीफॉल्टने
`HttpServerSessionMode.Stateless` 2026-07-28 पासून (SEP-2567). `Stateless` हे आहे
यावरील सोयीची प्रॉपर्टी `SessionMode`: `Stateless = true` निवडते
`HttpServerSessionMode.Stateless`. हेतू स्पष्ट दिसावा म्हणून धड्यातील सॅम्पल ते स्पष्टपणे सेट करतात:
हेतू स्पष्ट आहे:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 च्या विनंत्या | `initialize` क्लायंट |
| --- | --- | --- |
| `Stateless` (डीफॉल्ट) | प्रत्येक विनंतीनुसार सर्व्ह केले जाते. नाही `Mcp-Session-Id`; GET, DELETE आणि `/sse` बंद आहेत. | सेशन नाही; प्रत्येक विनंती स्वतंत्रपणे हाताळली जाते. |
| `Stateful` | नाकारले जाते `-32022`, त्यामुळे दुहेरी-पथाचा क्लायंट डाउनग्रेड करतो. | सेशन मिळवा. |
| `StatefulForInitializeClients` | त्याच एंडपॉइंटवर प्रत्येक विनंतीनुसार सर्व्ह केले जाते. | सेशन मिळवा. क्लायंटचे टप्प्याटप्प्याने स्थलांतर करण्यासाठी याचा वापर करा. |

स्टेटलेस मोड सर्व्हरकडून क्लायंटकडे विनंत्या पाठवू शकत नाही. त्याऐवजी बहु-राउंड-ट्रिप
विनंत्या (`input_required`) वापरा; पहा
[धडा 18](../../18-multi-round-trip/README.md). फक्त सेशनमध्येच
अर्थपूर्ण असलेले पर्याय, जसे `IdleTimeout`, `MaxIdleSessionCount`आणि
`EventStreamStore`, हे `MCP9006`.

`McpServerOptions.ProtocolVersion` अंतर्गत कालबाह्य झाले आहेत. सर्व्हर काय स्वीकारतो ते ठरवते:

- `null`: सर्व पाच आवृत्त्या. `initialize` क्लायंटना त्यांनी मागितलेली आवृत्ती मिळते
  , किंवा `2025-11-25`. डिस्कव्हरी क्लायंटना मिळते `2026-07-28`.
- `"2026-07-28"`: सर्व्हर नाकारतो `initialize`.
- याआधीची आवृत्ती: सर्व्हर प्रति-विनंती मेटाडेटासाठी 2026-07-28 नाकारतो.

## क्लायंट: आधी डिस्कव्हरी, मग फॉलबॅक

`McpClientOptions.ProtocolVersion` नेगोशिएशन नियंत्रित करते:

- **`null` (डीफॉल्ट).** क्लायंट 2026-07-28 ला प्राधान्य देतो आणि यासह प्रोब करतो
  `server/discover`. प्रोबमध्ये त्रुटी आल्यास किंवा टाइमआउट झाल्यास, तो
  `initialize` हँडशेक करतो आणि सर्व्हरने देऊ केलेल्या आवृत्तीवर डाउनग्रेड करतो.
- **`"2026-07-28"`.** ही मागितलेली आणि किमान आवृत्ती दोन्ही आहे.
  क्लायंट कधीही फॉलबॅक करत नाही; तो त्याऐवजी `McpException` त्रुटी देतो. प्रत्येक
  विनंतीमध्ये असते `io.modelcontextprotocol/protocolVersion` मध्ये `_meta`.
- **यासारखी आधीची आवृत्ती `"2025-11-25"`.** क्लायंट प्रोब वगळतो
  आणि वापरतो `initialize`.

प्रोबची प्रतीक्षा `DiscoverProbeTimeout`करतो; डीफॉल्ट 5 सेकंद. थंड सुरुवात होणारे
stdio चाइल्ड, उदाहरणार्थ `dotnet` व्यस्त बिल्ड एजंटवर DLL लोड होताना, कदाचित वेळेत प्रतिसाद देऊ शकत नाही.
ते. पिन केलेला क्लायंट मग "The server does not support the requested
protocol version '2026-07-28'" अशी त्रुटी देतो, तर पिन न केलेला क्लायंट शांतपणे
`initialize`वर फॉलबॅक करतो. थंड सुरुवात होणाऱ्या पीअरसाठी टाइमआउट वाढवा:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 ची पडताळणी करताना हे घडले. अनेक टेस्ट सूट एकाच वेळी चालू असताना,
धडे 17 आणि 18 मधील stdio SDK क्लायंट टेस्टमध्ये ही त्रुटी आली. स्वतंत्रपणे चालवल्यावर,
दोन्ही सूट दोनदा पास झाले.

## अवनत केलेल्या API बद्दल कंपाइलच्या वेळी सूचना मिळतात

Roots, sampling आणि logging हे समान निदान `MCP9005`वापरतात. प्रत्येक संदेश असा असतो
"द *फीचर* फीचर specification आवृत्ती 2026-07-28 पासून अवनत केले आहे
आणि भविष्यातील आवृत्तीत काढून टाकले जाऊ शकते. अधिक माहितीसाठी SEP-2577 पहा."
प्रभावित सदस्य:

- Roots: `McpClientHandlers.RootsHandler` आणि `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, दोन्ही `McpServer.SampleAsync`
  ओव्हरलोड्स, `McpServer.AsSamplingChatClient`आणि
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

प्रत्येक चेतावणीला स्थलांतराचे काम समजा. चेतावणी दडपण्याऐवजी
सर्व्हरकडून क्लायंटकडे जाणाऱ्या विनंत्या बहु-राउंड-ट्रिप विनंत्यांकडे वळवा. तुम्हाला
जुन्या पीअरसाठी कॉल ठेवणे आवश्यक असल्यास, त्या कॉलपुरतेच `MCP9005` दडपा. इतर
कालबाह्य API शोधा: `MCP9004` (लेगसी SSE), `MCP9006` (फक्त-सेशनसाठीचे
HTTP पर्याय), आणि `MCP9007` (`AuthorizationRedirectDelegate`; वापरा
`AuthorizationCallbackHandler`). पहा
[निदानांची यादी](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
या रिपॉझिटरीतील C# सॅम्पल कोणत्याही चेतावणीशिवाय बिल्ड होतात, त्यामुळे त्यांपैकी एकही
ही API वापरत नाही.

## Tasks हे स्वतंत्र पॅकेज आहे

Tasks एक्स्टेंशन याप्रमाणे उपलब्ध आहे
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
त्याचे पॅकेज नेमके यावर अवलंबून आहे `ModelContextProtocol [2.4.1]`, त्यामुळे दोन्ही
एकत्र अपग्रेड करा. त्याला प्रायोगिक म्हणून चिन्हांकित केलेले नाही.

- सर्व्हर: `WithTasks(store)` जाहीर करतो `io.modelcontextprotocol/tasks` आणि
  सर्व्ह करतो `tasks/get`, `tasks/update`, आणि `tasks/cancel`.
- क्लायंट: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, आणि
  `CallToolWithPollingAsync`.

स्वतः भरून काढायच्या दोन उणिवा:

- `InMemoryMcpTaskStore` टास्कला त्याच्या कॉलरशी जोडत नाही.
- द `tasks/cancel` हँडलर स्टोअर
  विनंती नाकारत असतानाही विनंती मान्य करतो. रद्द करण्यास नकार देण्यासाठी स्टोअरने त्रुटी टाकली पाहिजे.

द [C# Tasks सॅम्पल](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ऑप्ट-इन, पोलिंग, रद्द करणे आणि प्रत्येक टास्क त्याच्या कॉलरशी जोडणारे स्टोअर दाखवते.

## ते चालवा

.NET SDK 10.0.404 आणि Python 3.13.17 वापरा. Python टेस्टमध्ये फक्त
स्टँडर्ड लायब्ररी वापरली आहे. प्रत्येक कोड ब्लॉक रिपॉझिटरीच्या रूटपासून सुरू होतो.

स्टेटलेस कोअर
([धडा 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

बहु-राउंड-ट्रिप
([धडा 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 स्मोक टेस्ट आणि SDK कॉन्ट्रॅक्ट तपासण्या: सूचीबद्ध सात प्रोजेक्ट बिल्ड करा
मध्ये [.NET टेस्ट मार्गदर्शक](../../tests/dotnet/README.md), मग चालवा:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 वर हे परिणाम अपेक्षित आहेत:

- **बिल्ड:** `0 Warning(s)` आणि `0 Error(s)` प्रत्येक प्रोजेक्टसाठी.
- **धडा 17 प्रोटोकॉल टेस्ट:** `Ran 5 tests` आणि `OK`.
- **धडा 17 ट्रान्स्क्रिप्ट टेस्ट:** `Ran 1 test` आणि `OK`. ही टेस्ट शेअर केलेल्या वायर ट्रान्स्क्रिप्टमधील सर्व
  नऊ पायऱ्या पुन्हा चालवते, सुरुवातीपासून
  `first-request-without-discovery` पर्यंत `missing-envelope`.
- **धडा 18 प्रोटोकॉल टेस्ट:** `Ran 5 tests` आणि `OK`.
- **स्मोक टेस्टमध्ये:** तीन `PASS contract` ओळी (प्रोटोकॉल पिन, नल करता येण्याजोगे
  स्ट्रक्चर्ड आउटपुट आणि अॅनोटेट केलेली सामग्री), मग
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** पाच `PASS` तपासण्या, मग
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

या तपासण्यांमध्ये डिस्कव्हरी, प्रति-विनंती एन्व्हलप आणि आवृत्तीच्या त्रुटी,
कॅशे सूचना, कॉलरशी जोडलेले हँडल्स, बहु-राउंड-ट्रिप विनंत्या आणि Tasks
एक्स्टेंशन समाविष्ट आहे. त्यात `subscriptions/listen` किंवा अधिकृततेची तपासणी नाही.

## जुन्या पीअरची चाचणी चालवा

द [C# स्थलांतर स्व-चाचणी](../solution/csharp/README.md) फ्रीझ केलेल्या
Python पीअर्सना [`solution/python`](../solution/python/README.md) SDK सह
चालवते आणि SDK 2.4.1 वापरते. ती वायरवरील संवाद नोंदवते आणि कोणती आवृत्ती चालली हे सिद्ध करते. तुमच्या
वर Python 3.10 किंवा त्यानंतरची आवृत्ती आवश्यक आहे `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

सात `PASS` तपासण्या अपेक्षित आहेत, मग
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

या रनमधून वर वर्णन केलेले क्लायंटचे वर्तन निश्चित होते आणि या
कार्डमध्ये अन्यथा न आलेले तपशील दिसतात:

- **प्रोबमधील प्रत्येक JSON-RPC त्रुटीवर फॉलबॅक होतो,** यासह `-32601`,
  `-32602`, `-32000`, आणि परवानगीची त्रुटी `-32010`. stdio वर,
  पिन न केलेला क्लायंट पाठवतो `initialize` यानंतर `-32010`. लॅबचा
  `ConnectAsync` रॅपर ते थांबवतो `initialize` वायरपर्यंत पोहोचण्यापूर्वी.
- **HTTP 401 आणि 403 वर फॉलबॅक होत नाही.** त्या त्रुटी म्हणून दिसतात
  `HttpRequestException`, आणि फक्त `server/discover` पाठवले जाते. रिकामा
  HTTP 400 फॉलबॅक करतो.
- **प्रोब टाइमआउट झाल्यास पाठवतो `notifications/cancelled`,** मग `initialize`.
- **पिन केलेला क्लायंट तरीही प्रोब करतो,** मग त्रुटी देतो `McpException` आधी
  `initialize`. यानंतर `-32010`, संदेशात अजूनही सर्व्हरला "असे दिसते की
  initialize हँडशेक आवश्यक आहे", म्हणून खरे कारण समजण्यासाठी ट्रेस वाचा.
- **रिकामा `{}` डिस्कव्हर निकालामुळे त्रुटी येते `JsonException`** फॉलबॅक होण्याऐवजी
  .
- **क्लायंट पडताळणी करत नाही `structuredContent` याच्या विरुद्ध `outputSchema`.**
  स्वतः पडताळणी करा.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
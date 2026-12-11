# C# माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

इस कार्ड का उपयोग C# MCP पीयर को 2025-11-25 संशोधन से आगे ले जाकर
2026-07-28 तक, आधिकारिक C# SDK 2.4.1 के साथ करें। इसमें 2.4.0 से 2.4.1 तक का
पैच, स्टेटलेस HTTP, डिस्कवरी-प्रथम क्लाइंट, अप्रचलित API और यह शामिल है कि
Tasks एक्सटेंशन कहाँ मौजूद है।

## लाइब्रेरी चुनें

- **आधिकारिक SDK.** C का उपयोग करें# SDK 2.4.1, .NET SDK 10.0.404 पर (रनटाइम 10.0.15),
  लक्षित करते हुए `net10.0`. C# Tier 1 है
  [SDK सूची में](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: होस्टिंग, डिपेंडेंसी इंजेक्शन और stdio।
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP सर्वर
    (`WithHttpTransport` और `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 दोनों पैकेजों के ज़रिए आता है।
- **एक पैकेज, दोनों संशोधन.** Java के विपरीत, अलग "modern"
  पैकेज नहीं है। आप सर्वर पर `ProtocolVersion` का उपयोग करके संशोधन चुनते हैं और
  क्लाइंट विकल्पों के साथ।

## 2.4.0 से 2.4.1 तक

[संस्करण 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 को जारी हुआ। यह सीरियलाइज़ेशन पैच है, प्रोटोकॉल में बदलाव नहीं।
[तुलना दृश्य](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
क्लाइंट के डिस्कवरी या नेगोशिएशन कोड को नहीं छूता। तीन बदलाव हैं:

- **एनोटेट की गई सामग्री
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 में, ऐसी सामग्री जिसमें `annotations` और ऐसे संसाधन लिंक जिनमें `icons`
  सीरियलाइज़ नहीं हो पाए। क्लाइंट को यह मिला `-32603` "An error occurred." 2.4.1
  इसे ठीक करता है।
- **नल गुण
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  डिफ़ॉल्ट सीरियलाइज़र विकल्प अब लिखते हैं `null` उपयोगकर्ता-निर्धारित गुणों को,
  में `structuredContent` और क्लाइंट द्वारा भेजे जाने वाले टूल तर्कों में भी। प्रोटोकॉल
  प्रकार अब भी null सदस्यों को छोड़ देते हैं। Tasks सर्वर अब हमेशा लिखता है `ttlMs`
  (`null` का अर्थ असीमित है), और 2.4.0 का Tasks क्लाइंट इसे पढ़ नहीं सकता
  `"ttlMs": null`। Tasks क्लाइंट पहले अपग्रेड करें, या स्टोर को सीमित
  `DefaultTimeToLive`.
- **Sampling मीडिया
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Sampling की इमेज और ऑडियो डेटा अब दो बार base64-एन्कोड नहीं होती।

इनमें से कोई भी बदलाव उन कॉल को प्रभावित नहीं करता जिन्हें पाठ के उदाहरण चलाते हैं। हर C# उदाहरण
को इससे बनाया गया `0 Warning(s)` और `0 Error(s)` और दोनों
संस्करणों पर इसकी टेस्ट-सूट पास हुई।
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) में मौजूद कॉन्ट्रैक्ट जाँचें इन दोनों
सुधारों को प्रमाणित करती हैं। 2.4.0 पर वे सही कारण से विफल होती हैं:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## सर्वर: स्टेटलेस HTTP डिफ़ॉल्ट है

`HttpServerTransportOptions.SessionMode` डिफ़ॉल्ट रूप से है
`HttpServerSessionMode.Stateless` 2026-07-28 से (SEP-2567). `Stateless` है
के ऊपर एक सुविधाजनक प्रॉपर्टी `SessionMode`: `Stateless = true` चुनता है
`HttpServerSessionMode.Stateless`। पाठ के उदाहरण इसे स्पष्ट रूप से सेट करते हैं, ताकि
इरादा साफ़ दिखाई दे:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 अनुरोध | `initialize` क्लाइंट |
| --- | --- | --- |
| `Stateless` (डिफ़ॉल्ट) | हर अनुरोध पर परोसा जाता है। कोई `Mcp-Session-Id`नहीं; GET, DELETE और `/sse` बंद हैं। | कोई सत्र नहीं; हर अनुरोध अपने आप में पूर्ण है। |
| `Stateful` | इसके साथ अस्वीकार किया जाता है `-32022`, इसलिए दोहरे-पथ वाला क्लाइंट डाउनग्रेड कर देता है। | एक सत्र प्राप्त करें। |
| `StatefulForInitializeClients` | उसी एंडपॉइंट पर हर अनुरोध के लिए परोसा जाता है। | एक सत्र प्राप्त करें। क्लाइंट को धीरे-धीरे माइग्रेट करने के लिए इसका उपयोग करें। |

स्टेटलेस मोड सर्वर-से-क्लाइंट अनुरोध नहीं भेज सकता। इसके बजाय बहु-राउंड-ट्रिप
अनुरोधों (`input_required`) का उपयोग करें; देखें
[पाठ 18](../../18-multi-round-trip/README.md)। सत्रों के साथ ही उपयोगी होने वाले विकल्प, जैसे
सत्रों के साथ उपयोगी, जैसे `IdleTimeout`, `MaxIdleSessionCount`और
`EventStreamStore`के तहत अप्रचलित हैं `MCP9006`.

`McpServerOptions.ProtocolVersion` यह तय करता है कि सर्वर क्या स्वीकार करता है:

- `null`: सभी पाँच संशोधन। `initialize` क्लाइंट को वही संस्करण मिलता है जिसकी वे माँग करते
  हैं, या `2025-11-25`। डिस्कवरी क्लाइंट को मिलता है `2026-07-28`.
- `"2026-07-28"`: सर्वर अस्वीकार करता है `initialize`.
- पहले का मान: सर्वर प्रति-अनुरोध मेटाडेटा 2026-07-28 को अस्वीकार करता है।

## क्लाइंट: पहले डिस्कवरी, फिर फ़ॉलबैक

`McpClientOptions.ProtocolVersion` नेगोशिएशन नियंत्रित करता है:

- **`null` (डिफ़ॉल्ट).** क्लाइंट 2026-07-28 को प्राथमिकता देता है और इससे जाँच करता है
  `server/discover`। यदि जाँच में त्रुटि आए या समय समाप्त हो जाए, तो यह
  `initialize` हैंडशेक पर वापस जाता है और सर्वर द्वारा दिए गए संस्करण पर डाउनग्रेड करता है।
- **`"2026-07-28"`.** यह अनुरोधित और न्यूनतम, दोनों संस्करण है।
  क्लाइंट कभी फ़ॉलबैक नहीं करता; इसके बजाय यह त्रुटि देता है `McpException` । हर
  अनुरोध में होता है `io.modelcontextprotocol/protocolVersion` में `_meta`.
- **पहले का कोई संस्करण, जैसे `"2025-11-25"`.** क्लाइंट जाँच छोड़ देता है
  और उपयोग करता है `initialize`.

जाँच के लिए प्रतीक्षा अवधि `DiscoverProbeTimeout`है, डिफ़ॉल्ट रूप से 5 सेकंड। शुरू होते समय धीमा
stdio चाइल्ड, जैसे `dotnet` व्यस्त बिल्ड एजेंट पर DLL लोड होना, इस समय-सीमा से चूक सकता है
। फिर पिन किया हुआ क्लाइंट यह त्रुटि देता है: "The server does not support the requested
protocol version '2026-07-28'", जबकि बिना पिन किया क्लाइंट चुपचाप इस पर वापस चला जाता है
`initialize`। शुरू होते समय धीमे पीयर के लिए समय-सीमा बढ़ाएँ:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 को वैलिडेट करते समय ऐसा हुआ। एक साथ कई सूट चलने पर,
पाठ 17 और 18 के stdio SDK क्लाइंट टेस्ट उसी त्रुटि के साथ विफल हुए। इन्हें
अकेले चलाने पर, दोनों सूट दो बार पास हुए।

## अप्रचलित API संकलन के समय चेतावनी देते हैं

Roots, sampling और logging एक निदान `MCP9005`साझा करते हैं। हर संदेश में लिखा होता है
" *सुविधा* सुविधा specification संस्करण 2026-07-28 से अप्रचलित है
और भविष्य के संस्करण में हटाई जा सकती है। अधिक जानकारी के लिए SEP-2577 देखें।"
प्रभावित सदस्य:

- Roots: `McpClientHandlers.RootsHandler` और `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, दोनों `McpServer.SampleAsync`
  ओवरलोड, `McpServer.AsSamplingChatClient`और
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

हर चेतावनी को माइग्रेशन का काम समझें। चेतावनी को दबाने के बजाय सर्वर-से-क्लाइंट अनुरोधों को
बहु-राउंड-ट्रिप अनुरोधों में बदलें। यदि आपको पुराने पीयर के लिए कॉल
रखनी ही हो, तो `MCP9005` को केवल उसी कॉल के आसपास दबाएँ। देखने योग्य अन्य
अप्रचलित API: `MCP9004` (legacy SSE), `MCP9006` (केवल-सत्र वाले
HTTP विकल्प)और `MCP9007` (`AuthorizationRedirectDelegate`; उपयोग करें
`AuthorizationCallbackHandler`)। देखें
[निदानों की सूची](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
इस रिपॉज़िटरी के C# उदाहरण बिना किसी चेतावनी के बिल्ड होते हैं, इसलिए इनमें से कोई भी
इन API को कॉल नहीं करता।

## Tasks एक अलग पैकेज है

Tasks एक्सटेंशन इसके रूप में उपलब्ध है
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
इसका पैकेज ठीक `ModelContextProtocol [2.4.1]`पर निर्भर करता है, इसलिए दोनों को
एक साथ अपग्रेड करें। इसे प्रायोगिक के रूप में चिह्नित नहीं किया गया है।

- सर्वर: `WithTasks(store)` विज्ञापित करता है `io.modelcontextprotocol/tasks` और
  परोसता है `tasks/get`, `tasks/update`, और `tasks/cancel`.
- क्लाइंट: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, और
  `CallToolWithPollingAsync`.

दो कमियाँ आपको स्वयं दूर करनी होंगी:

- `InMemoryMcpTaskStore` किसी टास्क को उसके कॉलर से नहीं बाँधता।
- यह `tasks/cancel` हैंडलर अनुरोध को स्वीकार कर लेता है, भले ही स्टोर
  उसे अस्वीकार कर दे। कैंसल से इनकार करने के लिए स्टोर को त्रुटि देनी होगी।

यह [C# Tasks उदाहरण](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ऑप्ट-इन, पोलिंग, कैंसल और ऐसा स्टोर दिखाता है जो हर टास्क को उसके कॉलर से बाँधता है।

## इसे चलाएँ

.NET SDK 10.0.404 और Python 3.13.17 का उपयोग करें। Python टेस्ट केवल
मानक लाइब्रेरी का उपयोग करते हैं। हर ब्लॉक रिपॉज़िटरी की रूट से शुरू होता है।

स्टेटलेस कोर
([पाठ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

बहु-राउंड-ट्रिप
([पाठ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

मॉड्यूल 03 स्मोक टेस्ट और SDK कॉन्ट्रैक्ट जाँचें: सूचीबद्ध सात प्रोजेक्ट बिल्ड करें
में [.NET टेस्ट गाइड](../../tests/dotnet/README.md), फिर चलाएँ:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 पर ये नतीजे अपेक्षित हैं:

- **बिल्ड:** `0 Warning(s)` और `0 Error(s)` हर प्रोजेक्ट के लिए।
- **पाठ 17 प्रोटोकॉल टेस्ट:** `Ran 5 tests` और `OK`.
- **पाठ 17 ट्रांसक्रिप्ट टेस्ट:** `Ran 1 test` और `OK`। टेस्ट साझा वायर ट्रांसक्रिप्ट के सभी
  नौ चरणों को दोहराता है,
  `first-request-without-discovery` से `missing-envelope`.
- **पाठ 18 प्रोटोकॉल टेस्ट:** `Ran 5 tests` और `OK`.
- **स्मोक टेस्ट:** तीन `PASS contract` पंक्तियाँ (प्रोटोकॉल पिन, nullable
  संरचित आउटपुट और एनोटेट की गई सामग्री), फिर
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** पाँच `PASS` जाँचें, फिर
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ये जाँचें डिस्कवरी, प्रति-अनुरोध एनवेलप और संस्करण त्रुटियों,
कैश संकेतों, कॉलर-बद्ध हैंडल, बहु-राउंड-ट्रिप अनुरोधों और Tasks
एक्सटेंशन को कवर करती हैं। ये `subscriptions/listen` या प्राधिकरण को कवर नहीं करतीं।

## पुराने पीयर वाला अभ्यास चलाएँ

यह [C# माइग्रेशन सेल्फ़-टेस्ट](../solution/csharp/README.md) फ़्रीज़ किए गए
Python पीयर को चलाता है [`solution/python`](../solution/python/README.md) SDK
2.4.1 के साथ। यह वायर गतिविधि रिकॉर्ड करता है और साबित करता है कि कौन-सा संशोधन चला। आपको अपने
पर Python 3.10 या उससे बाद का संस्करण चाहिए `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

सात `PASS` जाँचें अपेक्षित हैं, फिर
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

यह रन ऊपर बताए गए क्लाइंट व्यवहार की पुष्टि करता है और उन विवरणों को दिखाता है जिन्हें यह
कार्ड अन्यथा कवर नहीं करता:

- **जाँच के दौरान हर JSON-RPC त्रुटि फ़ॉलबैक करती है,** जिसमें शामिल हैं `-32601`,
  `-32602`, `-32000`, और अनुमति त्रुटि `-32010`। stdio पर, बिना पिन किया क्लाइंट
  भेजता है `initialize` के बाद `-32010`लैब का
  `ConnectAsync` रैपर उसे रोक देता है `initialize` वायर तक पहुँचने से पहले।
- **HTTP 401 और 403 फ़ॉलबैक नहीं करते.** वे इन रूप में सामने आते हैं
  `HttpRequestException`, और केवल `server/discover` बाहर जाता है। खाली
  HTTP 400 फ़ॉलबैक करता है।
- **जाँच का समय समाप्त होने पर यह भेजता है `notifications/cancelled`,** फिर `initialize`.
- **पिन किया हुआ क्लाइंट फिर भी जाँच करता है,** फिर त्रुटि देता है `McpException` पहले
  `initialize`। एक `-32010`के बाद, संदेश अब भी कहता है कि सर्वर "शायद
  initialize हैंडशेक की माँग करता है", इसलिए असली कारण जानने के लिए ट्रेस देखें।
- **खाली `{}` discover नतीजा त्रुटि देता है `JsonException`** इसके बजाय कि फ़ॉलबैक
  करे।
- **क्लाइंट इसकी वैधता नहीं जाँचता `structuredContent` के विरुद्ध `outputSchema`.**
  इसे स्वयं वैलिडेट करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
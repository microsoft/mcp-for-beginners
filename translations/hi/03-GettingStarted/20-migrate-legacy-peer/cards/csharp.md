# C# माइग्रेशन कार्ड

> यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

C# MCP पीयर को 2025-11-25 संशोधन से
आधिकारिक C# SDK 2.4.1 के साथ 2026-07-28 पर ले जाने के लिए इस कार्ड का उपयोग करें। इसमें 2.4.0 से 2.4.1 तक का
पैच, स्टेटलेस HTTP, डिस्कवरी-प्रथम क्लाइंट, अप्रचलित API और यह शामिल है कि
Tasks एक्सटेंशन कहाँ मौजूद है।

## लाइब्रेरी चुनें

- **आधिकारिक SDK.** C# SDK 2.4.1 को .NET SDK 10.0.404 पर (रनटाइम 10.0.15),
  को लक्षित करते हुए `net10.0`। C# इस पर Tier 1 है
  [SDK सूची](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: होस्टिंग, डिपेंडेंसी इंजेक्शन और stdio।
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP सर्वर
    (`WithHttpTransport` और `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 दोनों पैकेजों के माध्यम से उपलब्ध है।
- **एक पैकेज, दोनों संशोधन.** Java के विपरीत, कोई अलग "आधुनिक"
  पैकेज नहीं है। आप संशोधन चुनते हैं `ProtocolVersion` सर्वर पर और
  क्लाइंट विकल्पों में।

## 2.4.0 से 2.4.1 तक

[संस्करण 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 को जारी हुआ। यह सीरियलाइज़ेशन पैच है, प्रोटोकॉल में बदलाव नहीं।
[तुलना दृश्य](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
क्लाइंट के डिस्कवरी या नेगोशिएशन कोड को नहीं छूता। ये तीन बदलाव हैं:

- **एनोटेटेड सामग्री
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 में, ऐसी सामग्री जिसमें `annotations` और ऐसे संसाधन लिंक जिनमें `icons`
  सीरियलाइज़ नहीं हो पाए। क्लाइंट को मिला `-32603` "एक त्रुटि हुई।" 2.4.1
  इसे ठीक करता है।
- **नल प्रॉपर्टी
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  डिफ़ॉल्ट सीरियलाइज़र विकल्प अब लिखते हैं `null` उपयोगकर्ता-परिभाषित प्रॉपर्टी को,
  में `structuredContent` और क्लाइंट द्वारा भेजे गए टूल आर्ग्युमेंट में। प्रोटोकॉल
  प्रकार अब भी नल सदस्यों को छोड़ देते हैं। Tasks सर्वर अब हमेशा लिखता है `ttlMs`
  (`null` का मतलब असीमित है)और 2.4.0 Tasks क्लाइंट इसे पढ़ नहीं सकता
  `"ttlMs": null`। पहले Tasks क्लाइंट को अपग्रेड करें, या स्टोर को एक सीमित मान दें
  `DefaultTimeToLive`.
- **सैंपलिंग मीडिया
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  सैंपलिंग इमेज और ऑडियो डेटा अब दो बार base64-एन्कोड नहीं होते।

इनमें से कोई भी बदलाव उन कॉल को प्रभावित नहीं करता जिनका उपयोग पाठ के नमूनों में है। हर C# नमूना
से बनाया गया `0 Warning(s)` और `0 Error(s)` ने दोनों पर अपना टेस्ट सूट पास किया
संस्करणों में। कॉन्ट्रैक्ट जाँचें
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) साबित करती हैं कि ये दो
सुधार सही हैं। 2.4.0 पर वे सही कारण से विफल होते हैं:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## सर्वर: स्टेटलेस HTTP डिफ़ॉल्ट है

`HttpServerTransportOptions.SessionMode` डिफ़ॉल्ट रूप से
`HttpServerSessionMode.Stateless` 2026-07-28 से (SEP-2567). `Stateless` है
का एक सुविधाजनक प्रॉपर्टी `SessionMode`: `Stateless = true` चुनता है
`HttpServerSessionMode.Stateless`। पाठ के नमूने इसे स्पष्ट रूप से सेट करते हैं, ताकि
इरादा साफ़ दिखे:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 अनुरोध | `initialize` क्लाइंट |
| --- | --- | --- |
| `Stateless` (डिफ़ॉल्ट) | हर अनुरोध पर सर्व किया जाता है। कोई `Mcp-Session-Id`नहीं; GET, DELETE और `/sse` बंद हैं। | कोई सेशन नहीं; हर अनुरोध अपने आप में पूर्ण है। |
| `Stateful` | को अस्वीकार किया जाता है `-32022`के साथ, इसलिए दोहरे-पथ वाला क्लाइंट डाउनग्रेड कर देता है। | एक सेशन मिलता है। |
| `StatefulForInitializeClients` | उसी एंडपॉइंट पर हर अनुरोध के लिए सर्व किया जाता है। | एक सेशन मिलता है। क्लाइंट को धीरे-धीरे माइग्रेट करने के लिए इसका उपयोग करें। |

स्टेटलेस मोड सर्वर-से-क्लाइंट अनुरोध नहीं भेज सकता। इसके बजाय मल्टी राउंड-ट्रिप
अनुरोधों (`input_required`) का उपयोग करें; देखें
[पाठ 18](../../18-multi-round-trip/README.md)। वे विकल्प जो केवल
सेशन के साथ मायने रखते हैं, जैसे `IdleTimeout`, `MaxIdleSessionCount`और
`EventStreamStore`अब इनके अंतर्गत अप्रचलित हैं `MCP9006`.

`McpServerOptions.ProtocolVersion` यह तय करता है कि सर्वर क्या स्वीकार करता है:

- `null`: सभी पाँच संशोधन। `initialize` क्लाइंट को वही संस्करण मिलता है जो वे माँगते
  हैं, या `2025-11-25`। डिस्कवरी क्लाइंट को मिलता है `2026-07-28`.
- `"2026-07-28"`: सर्वर अस्वीकार करता है `initialize`.
- पहले का मान: सर्वर प्रति-अनुरोध मेटाडेटा के लिए 2026-07-28 को अस्वीकार करता है।

## क्लाइंट: पहले डिस्कवरी, फिर फ़ॉलबैक

`McpClientOptions.ProtocolVersion` नेगोशिएशन नियंत्रित करता है:

- **`null` (डिफ़ॉल्ट).** क्लाइंट 2026-07-28 को प्राथमिकता देता है और इससे जाँच करता है
  `server/discover`। अगर जाँच में त्रुटि हो या समय-सीमा समाप्त हो जाए, तो यह
  `initialize` हैंडशेक पर वापस जाता है और सर्वर द्वारा समर्थित संस्करण पर डाउनग्रेड करता है।
- **`"2026-07-28"`.** यह माँगा गया और न्यूनतम, दोनों संस्करण हैं।
  क्लाइंट कभी फ़ॉलबैक नहीं करता; इसके बजाय यह `McpException` फेंकता है। हर
  अनुरोध में शामिल होता है `io.modelcontextprotocol/protocolVersion` में `_meta`.
- **पहला संस्करण, जैसे `"2025-11-25"`.** क्लाइंट जाँच छोड़ देता है
  और उपयोग करता है `initialize`.

जाँच प्रतीक्षा करती है `DiscoverProbeTimeout`; डिफ़ॉल्ट रूप से 5 सेकंड। ठंडे स्टार्ट वाला
stdio चाइल्ड, जैसे `dotnet` व्यस्त बिल्ड एजेंट पर DLL लोड करने में,
चूक सकता है। फिर पिन किया हुआ क्लाइंट "The server does not support the requested
protocol version '2026-07-28'" फेंकता है, और बिना पिन वाला क्लाइंट चुपचाप
`initialize`पर वापस चला जाता है। ठंडे स्टार्ट वाले पीयर के लिए टाइमआउट बढ़ाएँ:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 को मान्य करते समय ऐसा हुआ। एक साथ कई सूट चलने पर,
पाठ 17 और 18 के stdio SDK क्लाइंट टेस्ट इस त्रुटि के साथ विफल हुए। अकेले चलाने पर,
दोनों सूट दो बार पास हुए।

## अप्रचलित API संकलन के समय चेतावनी देते हैं

Roots, sampling और logging एक ही डायग्नोस्टिक `MCP9005`साझा करते हैं। हर संदेश कहता है
" *फ़ीचर* फ़ीचर विनिर्देश संस्करण 2026-07-28 से अप्रचलित है
और भविष्य के किसी संस्करण में हटाया जा सकता है। अधिक जानकारी के लिए SEP-2577 देखें।"
प्रभावित सदस्य:

- Roots: `McpClientHandlers.RootsHandler` और `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, दोनों `McpServer.SampleAsync`
  ओवरलोड, `McpServer.AsSamplingChatClient`और
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

हर चेतावनी को माइग्रेशन कार्य मानें। चेतावनी को दबाने के बजाय सर्वर-से-क्लाइंट अनुरोधों को
मल्टी राउंड-ट्रिप अनुरोधों में बदलें। यदि आपको
पुराने पीयर के लिए कोई कॉल बनाए रखनी हो, तो उस कॉल के आसपास ही `MCP9005` को दबाएँ। अन्य
अप्रचलित API जिन्हें ढूँढ़ना चाहिए: `MCP9004` (लीगेसी SSE), `MCP9006` (केवल-सेशन वाले
HTTP विकल्प), और `MCP9007` (`AuthorizationRedirectDelegate`; इसके बजाय उपयोग करें
`AuthorizationCallbackHandler`)। देखें
[डायग्नोस्टिक्स की सूची](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
इस रिपॉज़िटरी के C# नमूने बिना किसी चेतावनी के बिल्ड होते हैं, इसलिए उनमें से कोई भी
इन API को कॉल नहीं करता।

## Tasks एक अलग पैकेज है

Tasks एक्सटेंशन इस रूप में जारी होता है
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
इसका पैकेज ठीक इसी पर निर्भर करता है `ModelContextProtocol [2.4.1]`, इसलिए दोनों को
एक साथ अपग्रेड करें। इसे प्रायोगिक चिह्नित नहीं किया गया है।

- सर्वर: `WithTasks(store)` प्रचारित करता है `io.modelcontextprotocol/tasks` और
  सर्व करता है `tasks/get`, `tasks/update`, और `tasks/cancel`.
- क्लाइंट: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, और
  `CallToolWithPollingAsync`.

दो कमियाँ आपको स्वयं दूर करनी होंगी:

- `InMemoryMcpTaskStore` किसी टास्क को उसके कॉलर से नहीं जोड़ता।
- अनुरोध `tasks/cancel` हैंडलर अनुरोध को स्वीकार करता है, भले ही स्टोर
  उसे अस्वीकार कर दे। कैंसिल अनुरोध को अस्वीकार करने के लिए स्टोर को अपवाद फेंकना होगा।

C [का# Tasks नमूना](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ऑप्ट-इन, पोलिंग, कैंसल और ऐसा स्टोर दिखाता है जो हर टास्क को उसके कॉलर से जोड़ता है।

## इसे चलाएँ

.NET SDK 10.0.404 और Python 3.13.17 का उपयोग करें। Python टेस्ट केवल
स्टैंडर्ड लाइब्रेरी का उपयोग करते हैं। हर ब्लॉक रिपॉज़िटरी की रूट डायरेक्टरी से शुरू होता है।

स्टेटलेस कोर
([पाठ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

मल्टी राउंड-ट्रिप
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

2.4.1 पर इन परिणामों की अपेक्षा करें:

- **बिल्ड:** `0 Warning(s)` और `0 Error(s)` हर प्रोजेक्ट के लिए।
- **पाठ 17 प्रोटोकॉल टेस्ट:** `Ran 5 tests` और `OK`.
- **पाठ 17 ट्रांसक्रिप्ट टेस्ट:** `Ran 1 test` और `OK`। यह टेस्ट साझा वायर ट्रांसक्रिप्ट के सभी
  नौ चरणों को फिर से चलाता है,
  `first-request-without-discovery` से लेकर `missing-envelope`.
- **पाठ 18 प्रोटोकॉल टेस्ट:** `Ran 5 tests` और `OK`.
- **स्मोक टेस्ट:** तीन `PASS contract` पंक्तियाँ (प्रोटोकॉल पिन, nullable
  स्ट्रक्चर्ड आउटपुट और एनोटेटेड सामग्री)की, फिर
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** पाँच `PASS` जाँचें, फिर
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

ये जाँचें डिस्कवरी, प्रति-अनुरोध एनवेलप और संस्करण त्रुटियों,
कैश संकेतों, कॉलर-बाउंड हैंडल, मल्टी राउंड-ट्रिप अनुरोधों और Tasks
एक्सटेंशन को कवर करती हैं। ये कवर नहीं करतीं `subscriptions/listen` या ऑथराइज़ेशन को।

## पुराने-पीयर वाला अभ्यास चलाएँ

यह [C# माइग्रेशन सेल्फ़-टेस्ट](../solution/csharp/README.md) स्थिर किए गए
Python पीयर को चलाता है [`solution/python`](../solution/python/README.md) में, SDK
2.4.1 के साथ। यह वायर रिकॉर्ड करता है और साबित करता है कि कौन-सा संशोधन चला। आपको Python
3.10 या बाद का संस्करण चाहिए `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

सात `PASS` जाँचों की अपेक्षा करें, फिर
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

यह रन ऊपर बताए गए क्लाइंट व्यवहार की पुष्टि करता है और वे विवरण दिखाता है जिन्हें यह
कार्ड अन्यथा कवर नहीं करता:

- **जाँच पर हर JSON-RPC त्रुटि फ़ॉलबैक करती है,** इसमें शामिल हैं `-32601`,
  `-32602`, `-32000`, और अनुमति त्रुटि `-32010`। stdio पर,
  बिना पिन वाला क्लाइंट भेजता है `initialize` एक `-32010`के बाद। लैब का
  `ConnectAsync` रैपर उसे रोक देता है `initialize` वायर तक पहुँचने से पहले।
- **HTTP 401 और 403 फ़ॉलबैक नहीं करते.** वे सामने आते हैं
  `HttpRequestException`के रूप में, और केवल `server/discover` भेजा जाता है। खाली
  HTTP 400 फ़ॉलबैक करता है।
- **जाँच टाइमआउट होने पर भेजता है `notifications/cancelled`,** फिर `initialize`.
- **पिन किया हुआ क्लाइंट फिर भी जाँच करता है,** फिर फेंकता है `McpException` से पहले
  `initialize`। एक `-32010`के बाद, संदेश अब भी कहता है कि सर्वर "ऐसा लगता है
  कि उसे initialize हैंडशेक चाहिए", इसलिए असली कारण जानने के लिए ट्रेस पढ़ें।
- **एक खाली `{}` डिस्कवर परिणाम फेंकता है `JsonException`** फ़ॉलबैक करने के
  बजाय।
- **क्लाइंट सत्यापन नहीं करता `structuredContent` के विरुद्ध `outputSchema`.**
  खुद सत्यापन करें।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# C# माइग्रेसन कार्ड

> यो पाठले लक्षित गर्छ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

C# MCP पियरलाई 2025-11-25 संशोधनबाट
आधिकारिक C# SDK 2.4.1 प्रयोग गरी 2026-07-28 मा लैजान। यसमा 2.4.0 देखि 2.4.1 सम्मको
प्याच, स्टेटलेस HTTP, डिस्कभरी-प्रथम क्लाइन्टहरू, हटाइएका API हरू र
Tasks एक्सटेन्सन कहाँ पाइन्छ भन्ने कुरा समेटिएको छ।

## लाइब्रेरी छान्नुहोस्

- **आधिकारिक SDK.** C# .NET SDK 10.0.404 मा C SDK 2.4.1 प्रयोग गर्नुहोस् (रनटाइम 10.0.15),
  लक्षित गर्दै `net10.0`. C# मा Tier 1 हो
  [SDK सूचीमा](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: होस्टिङ, डिपेन्डेन्सी इन्जेक्सन र stdio।
  - `ModelContextProtocol.AspNetCore` 2.4.1: Streamable HTTP सर्भरहरू
    (`WithHttpTransport` र `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 दुवै प्याकेजमार्फत आउँछ।
- **एउटै प्याकेज, दुवै संशोधन.** Java मा जस्तो छुट्टै “आधुनिक”
  प्याकेज छैन। तपाईँले संशोधन यसमार्फत छान्नुहुन्छ `ProtocolVersion` सर्भरमा र
  क्लाइन्ट विकल्पहरूमा।

## 2.4.0 बाट 2.4.1 सम्म

[संस्करण 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
2026-12-04 मा जारी भयो। यो सिरियलाइजेसन प्याच हो, प्रोटोकल परिवर्तन होइन।
[तुलना दृश्य](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ले क्लाइन्टको डिस्कभरी वा नेगोसिएसन कोडलाई छुँदैन। तीनवटा परिवर्तनहरू:

- **एनोटेट गरिएको सामग्री
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  2.4.0 मा, `annotations` र स्रोत लिङ्कहरू भएको सामग्री `icons`
  सिरियलाइज गर्न असफल हुन्थ्यो। क्लाइन्टले पायो `-32603` “त्रुटि भयो।” 2.4.1 ले
  यसलाई ठीक गर्छ।
- **नल गुणहरू
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  पूर्वनिर्धारित सिरियलाइजर विकल्पहरूले अब लेख्छन् `null` प्रयोगकर्ताले परिभाषित गरेका गुणहरू,
  मा `structuredContent` र क्लाइन्टहरूले पठाउने टुल आर्गुमेन्टहरूमा पनि। प्रोटोकल
  प्रकारहरूले अझै नल सदस्यहरू हटाउँछन्। अब Tasks सर्भरले सधैँ लेख्छ `ttlMs`
  (`null` को अर्थ असीमित हो)र 2.4.0 को Tasks क्लाइन्टले पढ्न सक्दैन
  `"ttlMs": null`। पहिले Tasks क्लाइन्टहरू अपग्रेड गर्नुहोस्, वा स्टोरलाई सीमित मान दिनुहोस्
  `DefaultTimeToLive`.
- **साम्पलिङ मिडिया
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  साम्पलिङका छवि र अडियो डाटालाई अब दुई पटक base64 मा इन्कोड गरिँदैन।

यीमध्ये कुनै परिवर्तनले पनि यस पाठका नमुनाहरूले गर्ने कलहरूलाई असर गर्दैन। प्रत्येक C# नमूना
यससँग निर्माण गरिएको `0 Warning(s)` र `0 Error(s)` दुवै संस्करणमा परीक्षण-सङ्ग्रह सफलतापूर्वक पार गर्‍यो।
मा भएका कन्ट्र्याक्ट जाँचहरूले
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ती दुई
सुधारहरू प्रमाणित गर्छन्। 2.4.0 मा ती अपेक्षित कारणले असफल हुन्छन्:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## सर्भर: स्टेटलेस HTTP पूर्वनिर्धारित हुन्छ

`HttpServerTransportOptions.SessionMode` पूर्वनिर्धारित रूपमा हुन्छ
`HttpServerSessionMode.Stateless` 2026-07-28 देखि (SEP-2567). `Stateless` हो
माथि रहेको सुविधा-सुविधा गुण `SessionMode`: `Stateless = true` छान्छ
`HttpServerSessionMode.Stateless`। पाठका नमुनाहरूले यसलाई स्पष्ट रूपमा सेट गर्छन्, ताकि
अभिप्राय स्पष्ट देखियोस्:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | 2026-07-28 का अनुरोधहरू | `initialize` क्लाइन्टहरू |
| --- | --- | --- |
| `Stateless` (पूर्वनिर्धारित) | प्रति अनुरोध सेवा गरिन्छ। `Mcp-Session-Id`छैन; GET, DELETE र `/sse` बन्द छन्। | सत्र छैन; प्रत्येक अनुरोध स्वतन्त्र हुन्छ। |
| `Stateful` | अस्वीकार गरिन्छ `-32022`त्यसैले दुवै मार्ग भएका क्लाइन्टले कम अनुकूल विकल्पमा झर्छन्। | सत्र सुरु गर्नुहोस्। |
| `StatefulForInitializeClients` | उही एन्डपोइन्टमा प्रति अनुरोध सेवा गरिन्छ। | सत्र सुरु गर्नुहोस्। क्लाइन्टहरूलाई क्रमशः माइग्रेट गर्न यो प्रयोग गर्नुहोस्। |

स्टेटलेस मोडले सर्भरबाट क्लाइन्टतर्फ अनुरोध पठाउन सक्दैन। यसको सट्टा बहु-राउन्ड-ट्रिप
अनुरोधहरू (`input_required`) प्रयोग गर्नुहोस्; हेर्नुहोस्
[पाठ 18](../../18-multi-round-trip/README.md)। सत्र हुँदा मात्र अर्थपूर्ण हुने विकल्पहरू
जस्तै `IdleTimeout`, `MaxIdleSessionCount`र
`EventStreamStore`अन्तर्गत अप्रचलित छन्। `MCP9006`.

`McpServerOptions.ProtocolVersion` सर्भरले के स्वीकार्छ भन्ने कुरा निर्धारण गर्छ:

- `null`: सबै पाँच संशोधनहरू। `initialize` क्लाइन्टहरूले आफूले मागेको संस्करण पाउँछन्
  वा `2025-11-25`। डिस्कभरी क्लाइन्टहरूले पाउँछन् `2026-07-28`.
- `"2026-07-28"`: सर्भरले अस्वीकार गर्छ `initialize`.
- अघिल्लो मान: सर्भरले प्रति-अनुरोध मेटाडेटामा 2026-07-28 अस्वीकार गर्छ।

## क्लाइन्ट: पहिले डिस्कभरी, त्यसपछि वैकल्पिक उपाय

`McpClientOptions.ProtocolVersion` नेगोसिएसन नियन्त्रण गर्छ:

- **`null` (पूर्वनिर्धारित).** क्लाइन्टले 2026-07-28 लाई प्राथमिकता दिन्छ र यसमार्फत जाँच गर्छ
  `server/discover`। जाँचमा त्रुटि आए वा समयसीमा नाघेमा, यो
  `initialize` ह्यान्डसेकमा फर्कन्छ र सर्भरले दिने संस्करणमा झर्छ।
- **`"2026-07-28"`.** यो माग गरिएको र न्यूनतम दुवै संस्करण हो।
  क्लाइन्ट कहिल्यै वैकल्पिक संस्करणमा झर्दैन; बरु यसले त्रुटि फाल्छ `McpException` । प्रत्येक
  अनुरोधमा हुन्छ `io.modelcontextprotocol/protocolVersion` भित्र `_meta`.
- **अघिल्लो संस्करण, जस्तै `"2025-11-25"`.** क्लाइन्टले जाँच छोड्छ
  र प्रयोग गर्छ `initialize`.

जाँचले पर्खन्छ `DiscoverProbeTimeout`; पूर्वनिर्धारित रूपमा 5 सेकेन्ड। चिसो-सुरुवात भएको
stdio चाइल्ड, जस्तै `dotnet` व्यस्त बिल्ड एजेन्टमा DLL लोड गर्दा, समयसीमा चुक्न सक्छ
। त्यसपछि निश्चित संस्करणमा बाँधिएको क्लाइन्टले “सर्भरले अनुरोध गरिएको
प्रोटोकल संस्करण '2026-07-28' समर्थन गर्दैन” भनी त्रुटि फाल्छ, र निश्चित संस्करणमा नबाँधिएको क्लाइन्ट चुपचाप फर्कन्छ
`initialize`। चिसो-सुरुवात हुने पियरहरूका लागि समयसीमा बढाउनुहोस्:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

2.4.1 प्रमाणीकरण गर्दा यस्तो भएको थियो। धेरै परीक्षण-सङ्ग्रह एकैपटक चलाउँदा,
पाठ 17 र 18 का stdio SDK क्लाइन्ट परीक्षणहरू यही त्रुटिसहित असफल भए। एक्लै
चलाउँदा दुवै परीक्षण-सङ्ग्रह दुई पटक सफल भए।

## हटाइएका API हरूले कम्पाइल समयमा चेतावनी दिन्छन्

Roots, sampling र logging ले एउटै निदान `MCP9005`साझा गर्छन्। प्रत्येक सन्देश यस्तो हुन्छ
“ *सुविधा* सुविधा specification version 2026-07-28 देखि हटाइएको छ
र भविष्यको संस्करणमा हटाइन सक्छ। थप जानकारीका लागि SEP-2577 हेर्नुहोस्।”
प्रभावित सदस्यहरू:

- Roots: `McpClientHandlers.RootsHandler` र `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`; दुवै `McpServer.SampleAsync`
  ओभरलोडहरू, `McpServer.AsSamplingChatClient`र
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

प्रत्येक चेतावनीलाई माइग्रेसनको कामका रूपमा लिनुहोस्। चेतावनी लुकाउनुको सट्टा
सर्भरबाट क्लाइन्टतर्फका अनुरोधहरूलाई बहु-राउन्ड-ट्रिप अनुरोधहरूमा सार्नुहोस्। यदि
पुराना पियरहरूका लागि कल कायम राख्नैपर्छ भने, त्यस कलमा मात्र `MCP9005` लागू गर्नुहोस्। हेर्नुपर्ने अन्य
अप्रचलित API हरू: `MCP9004` (पुरानो SSE), `MCP9006` (सत्र-मात्रका
HTTP विकल्पहरू), र `MCP9007` (`AuthorizationRedirectDelegate`; यसको सट्टा प्रयोग गर्नुहोस्
`AuthorizationCallbackHandler`)। हेर्नुहोस्
[निदानहरूको सूची](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
C# यस रिपोजिटरीका नमुनाहरू कुनै चेतावनीबिना बिल्ड हुन्छन्, त्यसैले तिनले यी
API हरू कल गर्दैनन्।

## Tasks छुट्टै प्याकेज हो

Tasks एक्सटेन्सन यस रूपमा उपलब्ध छ
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
यसको प्याकेज ठ्याक्कै यसैमा निर्भर गर्छ `ModelContextProtocol [2.4.1]`, त्यसैले दुवैलाई
सँगै अपग्रेड गर्नुहोस्। यसलाई प्रयोगात्मक भनेर चिन्ह लगाइएको छैन।

- सर्भर: `WithTasks(store)` घोषणा गर्छ `io.modelcontextprotocol/tasks` र
  सेवा गर्छ `tasks/get`, `tasks/update`, र `tasks/cancel`.
- क्लाइन्ट: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, र
  `CallToolWithPollingAsync`.

तपाईँले आफैँ समाधान गर्नुपर्ने दुई कमीहरू:

- `InMemoryMcpTaskStore` ले कुनै टास्कलाई त्यसको अनुरोधकर्तासँग बाँध्दैन।
- अनुरोध `tasks/cancel` ह्यान्डलरले स्टोरले
  अस्वीकार गरे पनि अनुरोध स्वीकार गर्छ। रद्द गर्न अस्वीकार गर्न स्टोरले त्रुटि फाल्नुपर्छ।

C [को# Tasks नमूना](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
ले अप्ट-इन, पोलिङ, रद्द गर्ने प्रक्रिया र प्रत्येक टास्कलाई त्यसको अनुरोधकर्तासँग बाँध्ने स्टोर देखाउँछ।

## यसलाई चलाउनुहोस्

.NET SDK 10.0.404 र Python 3.13.17 प्रयोग गर्नुहोस्। Python परीक्षणहरूले केवल
मानक लाइब्रेरी प्रयोग गर्छन्। प्रत्येक ब्लक रिपोजिटरीको मूल डाइरेक्टरीबाट सुरु हुन्छ।

स्टेटलेस कोर
([पाठ 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

बहु-राउन्ड-ट्रिप
([पाठ 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Module 03 का स्मोक परीक्षणहरू र SDK कन्ट्र्याक्ट जाँचहरू: सूचीबद्ध सातवटा प्रोजेक्टहरू
मा [.NET परीक्षण मार्गदर्शिका](../../tests/dotnet/README.md)बनाउनुहोस्, त्यसपछि चलाउनुहोस्:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

2.4.1 मा यी नतिजाहरू अपेक्षा गर्नुहोस्:

- **प्रत्येक प्रोजेक्टका लागि:** `0 Warning(s)` र `0 Error(s)` बिल्ड हुन्छन्।
- **पाठ 17 को प्रोटोकल परीक्षण:** `Ran 5 tests` र `OK`.
- **पाठ 17 को ट्रान्सक्रिप्ट परीक्षण:** `Ran 1 test` र `OK`। परीक्षणले साझा वायर ट्रान्सक्रिप्टका सबै
  नौ चरणहरू पुनः चलाउँछ,
  `first-request-without-discovery` देखि `missing-envelope`.
- **पाठ 18 को प्रोटोकल परीक्षण:** `Ran 5 tests` र `OK`.
- **स्मोक परीक्षणहरू:** तीन `PASS contract` लाइनहरू (प्रोटोकल पिन, नल गर्न मिल्ने
  संरचित आउटपुट र एनोटेट गरिएको सामग्री)त्यसपछि
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** पाँच `PASS` जाँचहरू, त्यसपछि
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

यी जाँचहरूले डिस्कभरी, प्रति-अनुरोध खाम र संस्करणसम्बन्धी त्रुटिहरू,
क्यास सङ्केतहरू, अनुरोधकर्तासँग बाँधिएका ह्यान्डलहरू, बहु-राउन्ड-ट्रिप अनुरोधहरू र Tasks
एक्सटेन्सन समेट्छन्। तिनले `subscriptions/listen` वा प्राधिकरणलाई समेट्दैनन्।

## पुरानो पियरको अभ्यास चलाउनुहोस्

यो [C# माइग्रेसन स्व-परीक्षणले](../solution/csharp/README.md) स्थिर राखिएका
भित्रका Python पियरहरूलाई [`solution/python`](../solution/python/README.md) SDK
2.4.1 सहित चलाउँछ। यसले वायरमा गएको कुरा र कुन संशोधन चलेको थियो भन्ने प्रमाणित गर्छ। तपाईँको
मा Python 3.10 वा पछिल्लो संस्करण चाहिन्छ `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

सातवटा `PASS` जाँचहरू अपेक्षा गर्नुहोस्, त्यसपछि
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

यसले माथि वर्णन गरिएको क्लाइन्टको व्यवहार पुष्टि गर्छ र यो कार्डले अन्यत्र
नसमेटेका विवरणहरू देखाउँछ:

- **जाँचमा आउने प्रत्येक JSON-RPC त्रुटिपछि वैकल्पिक संस्करणमा फर्कन्छ,** यसमा `-32601`,
  `-32602`, `-32000`र अनुमति त्रुटि `-32010`समेत पर्छ। stdio मार्फत,
  निश्चित संस्करणमा नबाँधिएको क्लाइन्टले पठाउँछ `initialize` एउटा `-32010`पछि। ल्याबको
  `ConnectAsync` र्‍यापरले त्यसलाई रोक्छ `initialize` यो वायरमा पुग्नुअघि।
- **HTTP 401 र 403 आएमा वैकल्पिक संस्करणमा फर्कँदैन.** ती त्रुटिहरू देखिन्छन्
  `HttpRequestException`, र केवल `server/discover` बाहिर जान्छ। खाली
  HTTP 400 आएमा वैकल्पिक संस्करणमा फर्कन्छ।
- **जाँचको समयसीमा सकिएमा पठाउँछ `notifications/cancelled`,** त्यसपछि `initialize`.
- **निश्चित संस्करणमा बाँधिएको क्लाइन्टले अझै जाँच गर्छ,** त्यसपछि त्रुटि फाल्छ `McpException` भन्दा अघि
  `initialize`। `-32010`पछि
  सन्देशमा अझै सर्भरले “initialize ह्यान्डसेक आवश्यक पारेको देखिन्छ” भनिन्छ, त्यसैले वास्तविक कारणका लागि ट्रेस हेर्नुहोस्।
- **खाली `{}` डिस्कभरी नतिजा आएमा त्रुटि फाल्छ `JsonException`** फर्कनुको
  सट्टा।
- **क्लाइन्टले प्रमाणीकरण गर्दैन `structuredContent` विरुद्ध `outputSchema`.**
  यसलाई आफैँ प्रमाणीकरण गर्नुहोस्।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# C मा Tasks# (.NET)

यो पाठले लक्षित गर्छ [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यो संस्करणले आधिकारिक
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
प्याकेज प्रयोग गर्छ, extension आफैँ लेख्दैन। पहिले
[पाठको अवलोकन](../../README.md) पढ्नुहोस्। [Python समाधान](../python/README.md)
पूर्ण प्रयोगशाला हो। यो उदाहरण सानो छ। यसले opt-in, task
ह्यान्डल, polling, cancellation, र प्रत्येक task लाई सिर्जना गर्ने caller सँग कसरी बाँध्ने भन्ने
देखाउँछ।

## पूर्वापेक्षाहरू

| उपकरण वा प्याकेज | संस्करण |
| --- | --- |
| .NET SDK | 10.0.404 (लक्ष्य `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks एउटा extension हो, त्यसैले यो आफ्नै प्याकेजमा आउँछ। core
`ModelContextProtocol` प्याकेजमा यो समावेश छैन।

## फाइलहरू

| फाइल | यसले के गर्छ |
| --- | --- |
| `TasksReport.csproj` | परियोजना र यसका प्याकेज पिनहरू। |
| `ReportTools.cs` | ढिलो `generate_report` उपकरण। यसलाई tasks बारे थाहा छैन। |
| `OwnedTaskStore.cs` | एउटा `IMcpTaskStore` प्रत्येक task लाई सिर्जना गर्ने caller सँग बाँध्ने wrapper। |
| `Program.cs` | stdio सर्भर। `AddReportServer` उपकरण दर्ता गर्छ र चलाउँछ `WithTasks(store)`. |
| `SelfTest.cs` | वास्तविक SDK विरुद्धका पाँच स्वीकृति जाँचहरू, यी आदेशद्वारा चलाइन्छन् `--self-test`. |

## स्व-परीक्षण चलाउनुहोस्

यो डाइरेक्टरीमा:

```powershell
dotnet run -- --self-test
```

निकास कोड `0` सबै जाँचहरू सफल हुँदा मात्र हुन्छ। यो आउटपुट अपेक्षा गर्नुहोस्। Task ID हरू
हरेक पटक फरक हुन्छन्।

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

पहिला चार जाँचहरूले Alice र Bob नामका दुई caller लाई इन-मेमोरी
स्ट्रिमहरूमा जडान गर्छन्। प्रत्येक caller ले आफ्नै सर्भर instance पाउँछ, तर दुवैले एउटा task
स्टोर साझा गर्छन्, जस्तै एउटै deployment मा साइन इन गरेका दुई प्रयोगकर्ता। अन्तिम जाँचले यो
कार्यक्रमलाई child process मा stdio सर्भरका रूपमा चलाउँछ।

हरेक client ले pin गर्छ `McpClientOptions.ProtocolVersion` लाई `2026-07-28`, त्यसैले
पुरानो revision मात्र बोल्ने सर्भरले चलाउँदा असफल हुन्छ। यसले पुरानो संस्करणमा
फर्कँदैन।

## सर्भर चलाउनुहोस्

बिना `--self-test`, कार्यक्रम एउटा stdio MCP सर्भर हुन्छ। यसलाई MCP host
मा देखाउनुहोस्:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

लगहरू stderr मा जान्छन्, किनकि stdout ले JSON-RPC सन्देशहरू बोक्छ।

## यसले कसरी काम गर्छ

सर्भरले एकपटक opt-in गर्छ:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` extension को घोषणा गर्छ `io.modelcontextprotocol/tasks` extension र
उपलब्ध गराउँछ `tasks/get`, `tasks/update`र `tasks/cancel`। पूर्वनिर्धारित रूपमा हरेक उपकरण
task का रूपमा चल्न सक्छ। अनुरोधले opt-in गरेमा मात्र call task बन्छ:

- `CallToolAsync` opt-in गर्दैन, त्यसैले नतिजा inline रूपमा फर्कन्छ
  `resultType: "complete"`.
- `CallToolAsTaskAsync` अनुरोधमा extension थप्छ। सर्भरले फर्काउँछ
  एउटा `CreateTaskResult` सहित `resultType: "task"`, task ID र poll
  अन्तराल, त्यसपछि उपकरणलाई पृष्ठभूमिमा चलाउँछ।
- `GetTaskAsync(taskId)` फर्काउँछ `working` task यस अवस्थामा नपुगेसम्म
  `completed`, `failed`वा `cancelled`। Call हरूबीच `PollIntervalMs` पर्खनुहोस्।
- `CancelTaskAsync(taskId)` task रोक्न चाहनुहुन्छ भन्ने मात्र जनाउँछ। जारी राख्नुहोस्
  अन्तिम स्थिति हेर्न polling गर्न। पहिले नै सकिएको task ले आफ्नो
  स्थिति कायम राख्छ।

## Tasks लाई caller सँग बाँध्नुहोस्

`InMemoryMcpTaskStore` ले task कसले सिर्जना गर्‍यो भनेर ट्र्याक गर्दैन। आफैँमा, कुनै पनि
task ID थाहा पाउने client ले त्यो task पढ्न वा रद्द गर्न सक्छ। `OwnedTaskStore`
प्रत्येक caller का लागि साझा store लाई एकपटक wrapper मा बेर्छ:

- `CreateTaskAsync` caller लाई मालिकका रूपमा अभिलेख गर्छ।
- `GetTaskAsync` फर्काउँछ `null` अर्को caller को task का लागि। त्यसपछि SDK ले
  प्रतिक्रिया दिन्छ `-32602 Unknown task`, हराइरहेको ID का लागि आउने उही त्रुटि, त्यसैले
  अरू caller का task ID हरू पत्ता लगाउन कसैले खोजी गर्न सक्दैन।
- `SetCancelledAsync` र `ResolveInputRequestsAsync` त्यही त्रुटि फ्याँक्छन्
  अर्को caller को task का लागि।

रद्द गर्न अस्वीकार गर्दा **फ्याँक्नुपर्छ**. SDK 2.4.1 मा, `tasks/cancel` ह्यान्डलरले
लाई बेवास्ता गर्छ `bool` जुन `SetCancelledAsync` ले फर्काउँछ। त्यसपछि यसले रद्द गर्छ
यदि त्यो काम उही सर्भर instance मा चलिरहेको छ भने, र सधैँ
स्वीकार गर्छ। `different caller denied` यदि store ले
caller लाई बेवास्ता गर्छ वा फ्याँक्नुको सट्टा `false` फर्काउँछ भने जाँच असफल हुन्छ।

## सीमितताहरू

- **इन-मेमोरी store.** Tasks सर्भर पुनः सुरु भएपछि कायम रहँदैनन्।
  [Python समाधान](../python/README.md) ले टिकाउ SQLite store देखाउँछ, जसले
  नयाँ process बाट task पुनः सुरु गर्छ।
- **Caller को पहिचान एउटा स्थिर string हो.** stdio मा एउटै स्थानीय प्रयोगकर्ता हुन्छ, त्यसैले
  सर्भरले प्रयोग गर्छ `local:stdio`। HTTP मा caller लाई
  प्रमाणित principal बाट निकाल्नुहोस्। यो HTTP binding **अपुष्ट**: यो नमुनाले
  न त कार्यान्वयन गर्छ न परीक्षण।
- **दुवै प्याकेज एकैसाथ अपग्रेड गर्नुहोस्.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ठ्याक्कै यसमा निर्भर हुन्छ `ModelContextProtocol` 2.4.1 (`[2.4.1]`), त्यसैले पिन गर्नुहोस्
  दुवैलाई एउटै संस्करणमा। अपग्रेड गर्नुअघि
  [रिलिज नोटहरू](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  पढ्नुहोस्।
- **पहिले clients अपग्रेड गर्नुहोस्.** 2.4.1 देखि Tasks का नतिजामा सधैँ समावेश हुन्छ
  `ttlMs`, र असीमित अवधि यस रूपमा पठाइन्छ `"ttlMs": null`। Tasks client हरू
  2.4.0 मा चल्नेले त्यो पढ्न सक्दैनन् `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  यो सर्भरले सेट गर्छ `DefaultTimeToLive` लाई 15 मिनेटमा, त्यसैले यसले एउटा सङ्ख्या पठाउँछ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
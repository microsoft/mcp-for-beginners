# C मधील Tasks# (.NET)

हा धडा लक्ष्य करतो [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

या प्रकारात अधिकृत
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
पॅकेज वापरले आहे; extension स्वतः लिहिण्याऐवजी. आधी
[धड्याचा आढावा](../../README.md) वाचा. हा [Python उपाय](../python/README.md)
पूर्ण लॅब आहे. हे उदाहरण लहान आहे. यात opt-in, task
handle, polling, cancellation आणि प्रत्येक task त्याला तयार करणाऱ्या caller शी
कसा जोडायचा हे दाखवले आहे.

## पूर्वतयारी

| टूल किंवा पॅकेज | आवृत्ती |
| --- | --- |
| .NET SDK | 10.0.404 (लक्ष्य `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks हे extension असल्यामुळे, ते स्वतंत्र पॅकेजमध्ये दिले जाते. मुख्य
`ModelContextProtocol` पॅकेजमध्ये ते समाविष्ट नाही.

## फाइल्स

| फाइल | त्याचे कार्य |
| --- | --- |
| `TasksReport.csproj` | प्रोजेक्ट आणि त्याच्या पॅकेजच्या निश्चित आवृत्त्या. |
| `ReportTools.cs` | मंद `generate_report` टूल. त्याला Tasks बद्दल माहिती नाही. |
| `OwnedTaskStore.cs` | एक `IMcpTaskStore` प्रत्येक task तयार करणाऱ्या caller शी जोडणारा wrapper. |
| `Program.cs` | stdio सर्व्हर. `AddReportServer` टूलची नोंदणी करतो आणि त्याला कॉल करतो `WithTasks(store)`. |
| `SelfTest.cs` | खऱ्या SDK विरुद्धच्या पाच acceptance तपासण्या, यासह चालवल्या जातात `--self-test`. |

## स्व-चाचणी चालवा

या डिरेक्टरीमध्ये:

```powershell
dotnet run -- --self-test
```

एक्झिट कोड `0` प्रत्येक तपासणी उत्तीर्ण झाल्यावरच असतो. अपेक्षित आउटपुट असे आहे. Task IDs
प्रत्येक रनमध्ये वेगळे असतात.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

पहिल्या चार तपासण्या in-memory streams वर Alice आणि Bob या दोन callers ना
जोडतात. प्रत्येक caller ला स्वतःचा server instance मिळतो, पण दोघेही एकच task
store वापरतात—एका deployment मध्ये साइन इन केलेल्या दोन वापरकर्त्यांसारखे. शेवटची तपासणी हा
प्रोग्राम child process मध्ये stdio सर्व्हर म्हणून सुरू करते.

प्रत्येक client आवृत्ती निश्चित करतो `McpClientOptions.ProtocolVersion` ते `2026-07-28`साठी, त्यामुळे
फक्त जुनी revision बोलणारा सर्व्हर असेल, तर रन अयशस्वी होतो. तो जुन्या आवृत्तीकडे
परत जात नाही.

## सर्व्हर चालवा

याशिवाय `--self-test`हा प्रोग्राम stdio MCP सर्व्हर असतो. MCP host ला
याकडे निर्देशित करा:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

लॉग stderr कडे जातात, कारण stdout मध्ये JSON-RPC संदेश असतात.

## हे कसे कार्य करते

सर्व्हर एकदाच opt-in करतो:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ची घोषणा करतो `io.modelcontextprotocol/tasks` extension आणि
पुरवतो `tasks/get`, `tasks/update`, आणि `tasks/cancel`. डीफॉल्टनुसार प्रत्येक टूल
task म्हणून चालू शकते. विनंतीत opt-in केले असेल तेव्हाच कॉल task बनतो:

- `CallToolAsync` opt-in करत नाही, त्यामुळे निकाल
  `resultType: "complete"`.
- `CallToolAsTaskAsync` सह inline परत येतो. विनंतीत extension जोडल्यास सर्व्हर परत करतो
  एक `CreateTaskResult` सह `resultType: "task"`, task ID आणि poll
  interval, आणि मग टूल पार्श्वभूमीत चालवतो.
- `GetTaskAsync(taskId)` परत करतो `working` task पोहोचेपर्यंत
  `completed`, `failed`, किंवा `cancelled`. कॉल्सदरम्यान `PollIntervalMs` थांबा.
- `CancelTaskAsync(taskId)` फक्त task थांबवण्याची तुमची इच्छा दर्शवतो. अंतिम स्थिती पाहण्यासाठी
  polling सुरू ठेवा. आधीच पूर्ण झालेल्या task ची स्थिती कायम राहते.
  स्थिती.

## Tasks caller शी जोडा

`InMemoryMcpTaskStore` कोणत्या caller ने task तयार केले हे नोंदवत नाही. स्वतंत्रपणे, task ID माहीत असलेला कोणताही
client तो task वाचू किंवा रद्द करू शकतो. `OwnedTaskStore`
प्रत्येक caller साठी shared store एकदा wrap करतो:

- `CreateTaskAsync` caller ला मालक म्हणून नोंदवतो.
- `GetTaskAsync` परत करतो `null` दुसऱ्या caller च्या task साठी. त्यानंतर SDK
  उत्तर देतो `-32602 Unknown task`, हरवलेल्या ID साठी जशी त्रुटी येते तशीच, त्यामुळे
  इतर callers चे task IDs कोणीही शोधून काढू शकत नाही.
- `SetCancelledAsync` आणि `ResolveInputRequestsAsync` तीच त्रुटी फेकतात
  दुसऱ्या caller च्या task साठी.

रद्द करण्यास नकार देताना **त्रुटी फेकली पाहिजे**. SDK 2.4.1 मध्ये, `tasks/cancel` handler
दुर्लक्ष करतो `bool` जे `SetCancelledAsync` परत करतो. त्यानंतर तो
त्याच server instance वर सुरू असलेले काम रद्द करतो आणि नेहमी
स्वीकारल्याची नोंद करतो. जर store ने `different caller denied` caller कडे दुर्लक्ष केले किंवा
फेकण्याऐवजी परत केले, तर तपासणी अयशस्वी होते. `false` परत करण्याऐवजी त्रुटी फेकली पाहिजे.

## मर्यादा

- **In-memory store.** रीस्टार्टनंतर Tasks टिकून राहत नाहीत. हा
  [Python उपाय](../python/README.md) durable SQLite store दाखवतो, जो
  नवीन process मधून task पुन्हा सुरू करतो.
- **caller ची ओळख ही निश्चित string असते.** stdio मध्ये एकच स्थानिक वापरकर्ता असतो, म्हणून
  सर्व्हर वापरतो `local:stdio`. HTTP वर, caller ची ओळख
  प्रमाणित principal वरून मिळवा. हे HTTP binding **अप्रमाणित**: या नमुन्यात
  त्याची अंमलबजावणी किंवा चाचणी, दोन्ही केलेली नाही.
- **दोन्ही पॅकेजेस एकत्र upgrade करा.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ची नेमकी अवलंबिता आहे `ModelContextProtocol` 2.4.1 (`[2.4.1]`), म्हणून आवृत्ती निश्चित करा
  दोन्हींची एकच आवृत्ती. upgrade करण्यापूर्वी
  [रिलीज नोट्स](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  वाचा.
- **आधी clients upgrade करा.** 2.4.1 पासून, Tasks चे निकाल नेहमी समाविष्ट करतात
  `ttlMs`, आणि अमर्यादित lifetime याप्रमाणे पाठवले जाते `"ttlMs": null`. Tasks clients
  2.4.0 वरील ते वाचू शकत नाहीत `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  हा सर्व्हर सेट करतो `DefaultTimeToLive` 15 मिनिटांवर, म्हणून तो संख्या पाठवतो.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
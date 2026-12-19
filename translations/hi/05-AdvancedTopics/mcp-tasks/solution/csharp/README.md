# C में टास्क# (.NET)

यह पाठ लक्षित करता है [MCP विनिर्देश 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

यह रूप आधिकारिक
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
पैकेज का उपयोग करता है, एक्सटेंशन को हाथ से लिखने के बजाय। पहले पढ़ें
[पाठ का अवलोकन](../../README.md) पहले। [Python समाधान](../python/README.md)
पूरा लैब है। यह एक छोटा उदाहरण है। इसमें ऑप्ट-इन, टास्क
हैंडल, पोलिंग, रद्द करना, और हर टास्क को उसे बनाने वाले कॉलर से
बाँधने का तरीका दिखाया गया है।

## आवश्यकताएँ

| टूल या पैकेज | संस्करण |
| --- | --- |
| .NET SDK | 10.0.404 (लक्ष्य `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks एक एक्सटेंशन है, इसलिए इसे अपने अलग पैकेज में भेजा जाता है। मुख्य
`ModelContextProtocol` पैकेज में यह शामिल नहीं है।

## फ़ाइलें

| फ़ाइल | इसका काम |
| --- | --- |
| `TasksReport.csproj` | प्रोजेक्ट और इसके पैकेज के निश्चित संस्करण। |
| `ReportTools.cs` | धीमा `generate_report` टूल। इसे Tasks के बारे में जानकारी नहीं है। |
| `OwnedTaskStore.cs` | एक `IMcpTaskStore` रैपर, जो हर टास्क को उसे बनाने वाले कॉलर से बाँधता है। |
| `Program.cs` | stdio सर्वर। `AddReportServer` टूल को पंजीकृत करता है और उसे कॉल करता है `WithTasks(store)`. |
| `SelfTest.cs` | वास्तविक SDK के विरुद्ध पाँच स्वीकृति जाँचें, जिन्हें इसके साथ चलाया जाता है `--self-test`. |

## स्व-परीक्षण चलाएँ

इस डायरेक्टरी में:

```powershell
dotnet run -- --self-test
```

एक्ज़िट कोड `0` केवल तभी 0 होता है जब हर जाँच पास हो। अपेक्षित आउटपुट यह है। टास्क ID
हर रन में अलग-अलग होते हैं।

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

पहली चार जाँचें इन-मेमोरी
स्ट्रीम के ज़रिए दो कॉलर, Alice और Bob, को जोड़ती हैं। हर कॉलर को अपना सर्वर इंस्टेंस मिलता है, लेकिन दोनों एक ही टास्क
स्टोर साझा करते हैं—जैसे किसी एक डिप्लॉयमेंट के दो साइन-इन किए हुए उपयोगकर्ता। आखिरी जाँच इस
प्रोग्राम को चाइल्ड प्रोसेस में stdio सर्वर के रूप में शुरू करती है।

हर क्लाइंट `McpClientOptions.ProtocolVersion` को पिन करता है `2026-07-28`पर, इसलिए ऐसा
सर्वर जो केवल पुराने संशोधन पर काम करता है, रन में विफल हो जाता है। यह पुराने संस्करण पर
वापस नहीं जाता।

## सर्वर चलाएँ

के बिना `--self-test`, प्रोग्राम एक stdio MCP सर्वर होता है। किसी MCP होस्ट को
इस पर पॉइंट करें:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

लॉग stderr पर जाते हैं, क्योंकि stdout में JSON-RPC संदेश होते हैं।

## यह कैसे काम करता है

सर्वर एक बार ऑप्ट-इन करता है:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` एक्सटेंशन का विज्ञापन करता है और `io.modelcontextprotocol/tasks` एक्सटेंशन को
सर्व करता है `tasks/get`, `tasks/update`, और `tasks/cancel`। डिफ़ॉल्ट रूप से हर टूल
टास्क के रूप में चल सकता है। कॉल केवल तभी टास्क बनता है जब अनुरोध ऑप्ट-इन करे:

- `CallToolAsync` ऑप्ट-इन नहीं करता, इसलिए नतीजा
  `resultType: "complete"`.
- `CallToolAsTaskAsync` अनुरोध में एक्सटेंशन जोड़ता है। सर्वर लौटाता है
  एक `CreateTaskResult` के साथ `resultType: "task"`, एक टास्क ID और पोल
  अंतराल, फिर टूल को बैकग्राउंड में चलाता है।
- `GetTaskAsync(taskId)` लौटाता है `working` जब तक टास्क
  `completed`, `failed`तक न पहुँच जाए, या `cancelled`। कॉल के बीच `PollIntervalMs` इंतज़ार करें।
- `CancelTaskAsync(taskId)` केवल यह बताता है कि आप टास्क रोकना चाहते हैं। लगातार
  अंतिम स्थिति देखने के लिए पोल करते रहें। जो टास्क पहले ही पूरा हो चुका है, उसकी स्थिति बनी
  रहती है।

## टास्क को कॉलर से बाँधें

`InMemoryMcpTaskStore` यह ट्रैक नहीं करता कि टास्क किसने बनाया। अपने आप में, कोई भी
क्लाइंट जिसे टास्क ID पता चल जाए, उस टास्क को पढ़ या रद्द कर सकता है। `OwnedTaskStore`
हर कॉलर के लिए साझा स्टोर को एक बार रैप करता है:

- `CreateTaskAsync` कॉलर को स्वामी के रूप में दर्ज करता है।
- `GetTaskAsync` लौटाता है `null` किसी दूसरे कॉलर के टास्क के लिए। फिर SDK
  जवाब देता है `-32602 Unknown task`, वही त्रुटि जो ID मौजूद न होने पर मिलती है, इसलिए
  कोई भी दूसरे कॉलर की टास्क ID का पता लगाने की कोशिश नहीं कर सकता।
- `SetCancelledAsync` और `ResolveInputRequestsAsync` वही त्रुटि फेंकते हैं
  किसी दूसरे कॉलर के टास्क के लिए।

रद्द करने से इनकार करने पर **त्रुटि फेंकनी चाहिए**. SDK 2.4.1 में, `tasks/cancel` हैंडलर
को अनदेखा करता है `bool` जो `SetCancelledAsync` लौटाता है। फिर यह
चल रहे काम को रद्द कर देता है, यदि वह काम उसी सर्वर इंस्टेंस पर चल रहा हो, और हमेशा
स्वीकृति देता है। `different caller denied` जाँच विफल हो जाती है यदि स्टोर
कॉलर को अनदेखा करे या `false` फेंकने के बजाय लौटाए।

## सीमाएँ

- **इन-मेमोरी स्टोर.** टास्क रीस्टार्ट के बाद नहीं बचते।
  [Python समाधान](../python/README.md) एक टिकाऊ SQLite स्टोर दिखाता है, जो
  नए प्रोसेस से टास्क फिर शुरू करता है।
- **कॉलर की पहचान एक निश्चित स्ट्रिंग है.** stdio में एक स्थानीय उपयोगकर्ता होता है, इसलिए
  सर्वर उपयोग करता है `local:stdio`। HTTP पर, कॉलर की पहचान
  प्रमाणित प्रिंसिपल से निकालें। यह HTTP बाइंडिंग **असत्यापित**: इस नमूने में
  न तो लागू की गई है, न ही जाँची गई है।
- **दोनों पैकेज साथ अपग्रेड करें.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 की निर्भरता ठीक `ModelContextProtocol` 2.4.1 (`[2.4.1]`)पर है, इसलिए पिन करें
  दोनों को एक ही संस्करण पर। अपग्रेड करने से पहले पढ़ें
  [रिलीज़ नोट्स](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ।
- **पहले क्लाइंट अपग्रेड करें.** 2.4.1 से शुरू करके, Tasks के नतीजों में हमेशा
  `ttlMs`शामिल होता है, और असीमित अवधि को `"ttlMs": null`के रूप में भेजा जाता है। Tasks क्लाइंट
  जो 2.4.0 पर हैं, उसे पढ़ नहीं सकते। `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  यह सर्वर `DefaultTimeToLive` को 15 मिनट पर सेट करता है, इसलिए यह एक संख्या भेजता है।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# C میں ٹاسکس# (.NET)

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ قسم آفیشل
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
پیکیج استعمال کرتی ہے، بجائے اس کے کہ ایکسٹینشن خود لکھی جائے۔
[سبق کا جائزہ](../../README.md) پہلے دیکھیں۔ [Python solution](../python/README.md)
مکمل لیب ہے۔ یہ ایک مختصر مثال ہے۔ یہ دکھاتی ہے کہ opt-in، ٹاسک
ہینڈل، پولنگ، منسوخی، اور ہر ٹاسک کو اسے بنانے والے کالر کے ساتھ کیسے منسلک کیا جائے،
جس نے اسے بنایا۔

## ضروریات

| ٹول یا پیکیج | ورژن |
| --- | --- |
| .NET SDK | 10.0.404 (ہدف `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks ایک ایکسٹینشن ہے، اس لیے یہ اپنے الگ پیکیج میں آتی ہے۔ بنیادی
`ModelContextProtocol` پیکیج میں یہ شامل نہیں ہے۔

## فائلیں

| فائل | اس کا کام |
| --- | --- |
| `TasksReport.csproj` | پروجیکٹ اور اس کے پیکیج کے متعین ورژنز۔ |
| `ReportTools.cs` | سست `generate_report` ٹول۔ اسے Tasks کا علم نہیں۔ |
| `OwnedTaskStore.cs` | ایک `IMcpTaskStore` ریپر جو ہر ٹاسک کو اسے بنانے والے کالر کے ساتھ منسلک کرتا ہے۔ |
| `Program.cs` | stdio سرور۔ `AddReportServer` ٹول رجسٹر کرتا ہے اور چلاتا ہے `WithTasks(store)`. |
| `SelfTest.cs` | حقیقی SDK کے خلاف پانچ قبولیت جانچیں، جنہیں `--self-test`. |

## سیلف ٹیسٹ چلائیں

اس ڈائریکٹری میں:

```powershell
dotnet run -- --self-test
```

ایگزٹ کوڈ `0` صرف اسی وقت صفر ہوتا ہے جب ہر جانچ کامیاب ہو۔ یہ آؤٹ پٹ متوقع ہے۔ ٹاسک IDs
ہر رن میں مختلف ہوتے ہیں۔

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

پہلی چار جانچیں دو کالرز، Alice اور Bob، کو in-memory
اسٹریمز کے ذریعے جوڑتی ہیں۔ ہر کالر کو اپنا سرور instance ملتا ہے، لیکن دونوں ایک ہی ٹاسک
اسٹور استعمال کرتے ہیں، جیسے ایک deployment کے دو سائن اِن شدہ صارفین۔ آخری جانچ اس
پروگرام کو child process میں stdio سرور کے طور پر چلاتی ہے۔

ہر کلائنٹ `McpClientOptions.ProtocolVersion` کو pin کرتا ہے `2026-07-28`، لہٰذا ایسا
سرور جو صرف پرانی revision پر بات کرتا ہو، رن میں ناکام ہو جاتا ہے۔ یہ
پرانے ورژن پر واپس نہیں جاتا۔

## سرور چلائیں

کے بغیر `--self-test`یہ پروگرام stdio MCP سرور ہے۔ کسی MCP میزبان کو
اس کی طرف بھیجیں:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

لاگز stderr پر جاتے ہیں، کیونکہ stdout میں JSON-RPC پیغامات ہوتے ہیں۔

## یہ کیسے کام کرتا ہے

سرور ایک بار opt-in کرتا ہے:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ایکسٹینشن کا اعلان کرتا ہے `io.modelcontextprotocol/tasks` ایکسٹینشن اور
فراہم کرتا ہے `tasks/get`, `tasks/update`، اور `tasks/cancel`۔ طے شدہ طور پر ہر ٹول
ٹاسک کے طور پر چل سکتا ہے۔ کال صرف تب ٹاسک بنتی ہے جب درخواست اس کے لیے opt-in کرے:

- `CallToolAsync` opt-in نہیں کرتا، اس لیے نتیجہ inline واپس آتا ہے
  `resultType: "complete"`.
- `CallToolAsTaskAsync` درخواست میں ایکسٹینشن شامل کرتا ہے۔ سرور واپس کرتا ہے
  ایک `CreateTaskResult` کے ساتھ `resultType: "task"`، ٹاسک ID اور پولنگ کا
  وقفہ، پھر ٹول کو پس منظر میں چلاتا ہے۔
- `GetTaskAsync(taskId)` واپس کرتا ہے `working` جب تک ٹاسک
  `completed`, `failed`، یا `cancelled`تک نہ پہنچ جائے۔ کالوں کے `PollIntervalMs` درمیان انتظار کریں۔
- `CancelTaskAsync(taskId)` صرف یہ بتاتا ہے کہ آپ ٹاسک روکنا چاہتے ہیں۔ جاری رکھیں
  آخری حیثیت دیکھنے کے لیے پولنگ کرتے رہیں۔ جو ٹاسک پہلے ہی مکمل ہو چکا ہو، اس کی
  حیثیت برقرار رہتی ہے۔

## ٹاسکس کو کالر کے ساتھ منسلک کریں

`InMemoryMcpTaskStore` یہ ریکارڈ نہیں کرتا کہ ٹاسک کس نے بنایا۔ اپنے طور پر، کوئی بھی
کلائنٹ جسے ٹاسک ID معلوم ہو، وہ اس ٹاسک کو پڑھ یا منسوخ کر سکتا ہے۔ `OwnedTaskStore`
ہر کالر کے لیے مشترکہ اسٹور کو ایک بار ریپر میں لپیٹتا ہے:

- `CreateTaskAsync` کالر کو مالک کے طور پر ریکارڈ کرتا ہے۔
- `GetTaskAsync` واپس کرتا ہے `null` کسی دوسرے کالر کے ٹاسک کے لیے۔ پھر SDK
  جواب دیتا ہے `-32602 Unknown task`، جو غائب ID کے لیے آنے والی وہی خرابی ہے، تاکہ
  کوئی بھی دوسرے کالرز کی ٹاسک IDs کا سراغ نہ لگا سکے۔
- `SetCancelledAsync` اور `ResolveInputRequestsAsync` وہی خرابی پھینکتے ہیں
  کسی دوسرے کالر کے ٹاسک کے لیے۔

منسوخی سے انکار لازماً **خرابی پھینکے**. SDK 2.4.1 میں، `tasks/cancel` ہینڈلر
کو نظرانداز کرتا ہے `bool` جو `SetCancelledAsync` واپس کرتا ہے۔ پھر یہ
چلتے ہوئے کام کو منسوخ کرتا ہے اگر وہ کام اسی سرور instance پر ہو، اور ہمیشہ
تصدیق کرتا ہے۔ یہ `different caller denied` جانچ ناکام ہو جاتی ہے اگر اسٹور نظرانداز کرے
کالر کو، یا خرابی پھینکنے کے بجائے `false` واپس کرے۔

## حدود

- **In-memory اسٹور.** دوبارہ شروع کرنے کے بعد Tasks برقرار نہیں رہتے۔
  [Python solution](../python/README.md) ایک پائیدار SQLite اسٹور دکھاتا ہے جو
  نئے پروسیس سے ٹاسک دوبارہ شروع کرتا ہے۔
- **کالر کی شناخت ایک مقررہ سٹرنگ ہے.** stdio میں ایک مقامی صارف ہوتا ہے، اس لیے
  سرور استعمال کرتا ہے `local:stdio`۔ HTTP پر، کالر کی شناخت
  تصدیق شدہ principal سے اخذ کریں۔ یہ HTTP binding **غیر مصدقہ**: اس نمونے میں
  نہ نافذ کی گئی ہے، نہ اس کی جانچ کی گئی ہے۔
- **دونوں پیکیجز کو ایک ساتھ اپ گریڈ کریں.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 کا انحصار عین `ModelContextProtocol` 2.4.1 (`[2.4.1]`)پر ہے، اس لیے pin کریں
  دونوں کو ایک ہی ورژن پر۔
  [ریلیز نوٹس](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  اپ گریڈ کرنے سے پہلے پڑھیں۔
- **پہلے کلائنٹس اپ گریڈ کریں.** 2.4.1 سے شروع کرتے ہوئے، Tasks کے نتائج میں ہمیشہ شامل ہوتا ہے
  `ttlMs`، اور غیر محدود مدت کو بھیجا جاتا ہے بطور `"ttlMs": null`۔ Tasks کلائنٹس
  جو 2.4.0 پر ہیں، وہ اسے پڑھ نہیں سکتے `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  یہ سرور مقرر کرتا ہے `DefaultTimeToLive` کو 15 منٹ پر، اس لیے یہ ایک عدد بھیجتا ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
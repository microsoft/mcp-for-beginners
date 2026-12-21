# Tasks ایکسٹینشن: promise کے بجائے task واپس کریں

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

کچھ tool calls میں اتنا وقت لگتا ہے کہ client کو انتظار نہیں کرنا چاہیے۔ Tasks
ایکسٹینشن کے ذریعے، server `tools/call` کے بجائے task handle کے ساتھ جواب دے سکتا ہے
نتیجے کے۔ آپ کا client اس handle کو محفوظ کرتا ہے، منقطع ہو جاتا ہے، اور بعد میں دوبارہ پوچھتا ہے۔
یہ restart ہونے کے بعد بھی پوچھ سکتا ہے۔

Task کو کوٹ چیک کے ٹکٹ کی طرح سمجھیں۔ آپ اپنا کوٹ جمع کراتے ہیں اور
کاؤنٹر پر انتظار کرنے کے بجائے ٹکٹ لیتے ہیں۔ آپ جا سکتے ہیں، صرف
ٹکٹ لے کر واپس آ سکتے ہیں، اور پوچھ سکتے ہیں کہ آیا آپ کا کوٹ تیار ہے۔ تاہم ٹکٹ یہ ثابت نہیں کرتا کہ
کوٹ آپ ہی کا ہے، اس لیے attendant پھر بھی آپ کی شناخت کی تصدیق کرتا ہے۔

> [!IMPORTANT]
> Tasks ایک باضابطہ MCP **ایکسٹینشن**, ہے، جو بنیادی پروٹوکول کا حصہ نہیں۔
> [ایکسٹینشنز کا جائزہ](https://modelcontextprotocol.io/extensions/overview)
> اسے **Beta**, اور Core کی جانب گامزن (کے طور پر درج کرتا ہے؛ 2026-12-04 کو دیکھی گئی۔ صفحہ
> اس مرحلے کی کوئی تاریخ نہیں دیتا)۔ Clients اور servers اسے صرف
> اس پر گفت و شنید کے بعد استعمال کرتے ہیں۔ Python SDK 2.3.0 میں Tasks کا کوئی built-in نفاذ نہیں۔
> اس میں صرف 2025-11-25 کی پرانی تجرباتی task اقسام ہیں۔ یہ لیب
> SDK کے extension
> hooks استعمال کرتے ہوئے خود ایکسٹینشن کے wire contract کو نافذ کرتی ہے: `Extension` اور `MethodBinding` server پر، اور `ClientExtension`
> اور `ResultClaim` client پر۔

## سیکھنے کے مقاصد

- فی request `io.modelcontextprotocol/tasks` کو opt in کریں، اور دکھائیں کہ
  server کسی ایسے client کے لیے Tasks کبھی استعمال نہیں کرتا جس نے opt in نہ کیا ہو۔
- ایک ہی tool سے دونوں طرح کے نتائج سنبھالیں: فوری `CallToolResult` اور
  ایک `CreateTaskResult` کے ساتھ `resultType: "task"`.
- task handle محفوظ کریں، client اور server restart کریں، اور اسی
  handle کو `tasks/get`.
- سرور کی تجویز کردہ `pollIntervalMs`کا لحاظ رکھتے ہوئے مکمل ہونے تک poll کریں، اور
  جب server کوئی وقفہ تجویز نہ کرے تو jitter کے ساتھ backoff استعمال کریں۔
- task کی دورانِ عمل input request کا جواب `tasks/update`.
- terminal نتائج اور errors پڑھیں، اور `tasks/cancel` کو request
  سمجھیں، ضمانت نہیں۔
- کسی دوسرے caller کو task handle دینے سے انکار کریں۔
- SEP-2133 کے عمومی extension negotiation قواعد کسی بھی
  ایکسٹینشن پر لاگو کریں، صرف Tasks پر نہیں۔

## ضروری پیشگی معلومات

مکمل کریں [stateless requests](../../03-GettingStarted/17-stateless-core/README.md),
[multi round-trip requests](../../03-GettingStarted/18-multi-round-trip/README.md),
اور [advanced protocol features](../mcp-protocol-features/README.md)۔
multi round-trip والا سبق وضاحت کرتا ہے `inputRequests` اور `inputResponses`کا، جنہیں
Tasks دوبارہ استعمال کرتا ہے۔

| زبان | رن ٹائم | مقررہ SDK | ہدایات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python حل](solution/python/README.md) |

کسی cloud resource یا model credential کی ضرورت نہیں۔ ڈیمو
stdio transport استعمال کرتا ہے۔ ٹیسٹ بھی server کو Streamable HTTP پر،
میموری میں، ڈیمو کے دو callers کے ساتھ چلاتے ہیں۔ تقریباً 60 سے 75 منٹ رکھیں۔

## جانیں کہ task کب استعمال کرنا ہے

MCP کی کئی خصوصیات اس سوال سے متعلق ہیں کہ "اس میں کچھ وقت لگے گا۔" یہ مختلف
سوالوں کے جواب دیتی ہیں۔

| طریقۂ کار | یہ کس سوال کا جواب دیتا ہے | یہ کتنی دیر برقرار رہتا ہے |
| --- | --- | --- |
| Progress notifications | "یہ request کیسی جا رہی ہے؟" | صرف اس وقت تک جب request کا response stream کھلا ہو۔ دیکھیے [advanced protocol features](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Subscriptions | "مجھے بتائیں جب catalog تبدیل ہو۔" | صرف اس وقت تک جب کوئی `subscriptions/listen` stream کھلا ہو۔ دیکھیے [subscriptions](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "میں بعد میں دوبارہ پوچھوں گا۔" | سرور task کی حالت محفوظ رکھتا ہے، اس لیے یہ disconnect کے بعد بھی اس کے TTL ختم ہونے تک برقرار رہتی ہے۔ |
| Idempotency key یا operation key | "کیا آپ یہ پہلے ہی کر چکے ہیں؟" | جب تک آپ کی ایپلیکیشن اسے محفوظ رکھے۔ یہ ایپلیکیشن کے ڈیزائن کا انتخاب ہے، MCP کی خصوصیت نہیں۔ |

Idempotency key کسی دوبارہ بھیجی گئی call کو ضمنی اثر دوبارہ پیدا کرنے سے روکتی ہے۔ کسی tool کی طرف سے متن کے طور پر لوٹائی گئی
job ID عام نتیجے میں صرف مواد ہوتی ہے۔ دونوں
صورتوں میں، عمومی MCP client نتیجے کے لیے poll نہیں کر سکتا، اور server کبھی
واپس نہیں کرتا `resultType: "task"`۔ Tasks کے ساتھ، پروٹوکول خود
handle، polling کا طریقہ، input کا تبادلہ، اور terminal حالتیں متعین کرتا ہے، اس لیے
ایکسٹینشن کی حمایت کرنے والا کوئی بھی client task کو آگے چلا سکتا ہے۔

## ایکسٹینشن پر گفت و شنید کریں

آپ کوئی بھی ایکسٹینشن استعمال کریں، اس کے قواعد یکساں ہوتے ہیں۔
[versioning کا صفحہ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
کہتا ہے:

- ایکسٹینشن شناخت کنندگان **لازماً** ان کے مطابق ہوں `_meta` key کے نام رکھنے کے قواعد، جن میں ایک
  لازمی prefix بھی شامل ہے۔ مثلاً `tasks` جیسا شناخت کنندہ اکیلا درست نہیں۔
- اگر ایک فریق کسی ایکسٹینشن کی حمایت کرتا ہے اور دوسرا نہیں، تو حمایت کرنے والے
  فریق کو **لازماً** یا تو بنیادی پروٹوکول کے رویے پر واپس جانا ہوگا یا
  مناسب error کے ساتھ request مسترد کرنا ہوگی۔
- ایکسٹینشنز کو **چاہیے کہ وہ** اپنے متوقع متبادل رویے کی دستاویز کریں۔

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) مزید کہتا ہے کہ
vendor prefix **کو** الٹے domain name کی شکل میں ہونا چاہیے، مثلاً
`io.modelcontextprotocol` یا `com.example`۔ باضابطہ ایکسٹینشنز یہ
`io.modelcontextprotocol` prefix استعمال کرتی ہیں۔

2026-07-28 میں کوئی handshake نہیں، اس لیے ہر request پر negotiation ہوتی ہے۔
ایک client ایکسٹینشن کو request کے `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

میں ظاہر کرتا ہے۔ Server اسی شناخت کنندہ کا اعلان `capabilities.extensions` اپنے
result میں `server/discover` کے تحت کرتا ہے۔ اس کی قدر `{}` کا مطلب ہے "حمایت شدہ، کوئی settings نہیں۔"

یہ لیب اپنے متبادل رویے کو یوں بیان کرتی ہے:

| Client Tasks کا اعلان نہیں کرتا اور call کرتا ہے... | Server... | وجہ |
| --- | --- | --- |
| `generate_report` | رپورٹ کو ہم وقت طریقے سے چلاتا ہے اور عام مکمل نتیجہ واپس کرتا ہے۔ | بنیادی رویے پر واپس جانا ممکن ہے، اس لیے server خوش اسلوبی سے متبادل رویہ اختیار کرتا ہے۔ |
| `generate_report` کے ساتھ `require_approval: true` | error واپس کرتا ہے `-32021` کے ساتھ `data.requiredCapabilities.extensions`. | درمیانِ عمل منظوری کے لیے task ضروری ہے، اس لیے server کو request مسترد کرنا ہوگی۔ |
| `tasks/get`, `tasks/update`، یا `tasks/cancel` | error واپس کرتا ہے `-32021`. | Tasks specification غیر اعلانیہ ایکسٹینشن والے clients کے لیے یہی لازم قرار دیتی ہے۔ |

SDK prefix کے قاعدے کو بھی نافذ کرتا ہے۔ `Extension` کی ذیلی کلاس کی تعریف، جس میں
غیر prefixed شناخت کنندہ ہو، ایک `TypeError` جیسے ہی Python
کلاس پڑھتا ہے، پیدا کرتی ہے۔

## Task کیسے کام کرتا ہے

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Task ہمیشہ پانچ حالتوں میں سے ایک میں ہوتا ہے۔

| حیثیت | آخری حالت | اس میں کیا `tasks/get` شامل ہے |
| --- | --- | --- |
| `working` | نہیں | `pollIntervalMs` جب server کوئی تجویز کرے |
| `input_required` | نہیں | `inputRequests`، جو ہر زیرِ التوا request کو محفوظ رکھتا ہے |
| `completed` | ہاں | `result`، اصل request کا نتیجہ، چاہے اس میں `isError: true` |
| `failed` | ہاں | `error`، وہ JSON-RPC error جس نے task ختم کیا |
| `cancelled` | ہاں | کوئی اضافی چیز نہیں |

## لیب چلائیں

سیٹ اپ کریں [Python حل](solution/python/README.md)، پھر اسے
`solution/python`:

```powershell
python -W error client.py
```

سے چلائیں۔ Client تین الگ server processes کو stdio کے ذریعے شروع کرتا ہے۔ تینوں
ایک ہی SQLite فائل استعمال کرتے ہیں۔ آپ کو اس طرح کا نتیجہ نظر آئے گا:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| آؤٹ پٹ | یہ کیا دکھاتا ہے |
| --- | --- |
| `protocolVersion` | Client اور server نے 2026-07-28 استعمال کیا۔ |
| `withoutExtension` | Opt in کیے بغیر، اسی tool نے عام نتیجہ واپس کیا۔ کوئی task نہیں بنایا گیا۔ |
| `approvalWithoutExtension` | جو call task کے بغیر مکمل نہیں ہو سکتی، اسے `-32021`. |
| `handle` | Opt in کرنے کے بعد، server نے task handle واپس کیا۔ Client نے اسے محفوظ کیا اور منقطع ہو گیا۔ |
| `input requested` | نئے server process سے بات کرنے والے نئے client نے محفوظ شدہ handle کو poll کیا اور پایا کہ task کو منظوری درکار تھی۔ |
| `resumed` | منظوری کے بعد، task اسی رپورٹ کے متن کے ساتھ مکمل ہوا۔ |

### wire trace پڑھیں

Streamable HTTP پر چلنے کا ریکارڈ یہاں محفوظ ہے
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
اس میں آٹھ تبادلے دکھائے گئے ہیں: `server/discover`، وہ `tools/call` جو ایک
task واپس کرتا ہے، چار `tasks/get` polls، ایک `tasks/update`، اور آخری `tasks/get`.
ہر request میں `io.modelcontextprotocol/protocolVersion: 2026-07-28`
یہ شامل ہے `_meta`۔ Task IDs کی جگہ `<taskId>`استعمال کیا گیا ہے۔ یہ وہ poll ہے جس میں پتا چلتا ہے کہ
task input کا منتظر ہے:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

اس اقتباس میں چند fields شامل نہیں، مثلاً `createdAt`, `ttlMs`، elicitation کا
، اور server کا `requestedSchema`۔ غور کریں کہ `_meta`result
`tasks/get` استعمال کرتا ہے `resultType: "complete"`۔ صرف `CreateTaskResult`
از `tools/call` استعمال کرتا ہے `"task"`.

commit شدہ trace دیکھنے کے لیے چلائیں `python -W error wire_trace.py --check`
از `solution/python`.

## قواعد جانیں

یہ قواعد
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
سے آئے ہیں، سوائے اس کے کہ جدول کچھ اور کہے۔ کلیدی الفاظ specification سے بعینہٖ لیے گئے ہیں۔

| قاعدہ | کلیدی لفظ | لیب میں جہاں نظر آتا ہے | ماخذ |
| --- | --- | --- | --- |
| Server `CreateTaskResult` اس client کو واپس کرتا ہے جس نے اس request میں ایکسٹینشن شامل نہیں کی | **ہرگز نہیں کر سکتا** | `intercept_tool_call` پہلے request کی اعلان کردہ ایکسٹینشنز کی جانچ کرتا ہے۔ | [صلاحیتوں پر گفت و شنید][spec-negotiation] |
| Server `CreateTaskResult` اپنی صوابدید سے، ہر request کے لیے الگ، واپس کرتا ہے | **کر سکتا ہے** | `word_count` ہمیشہ فوری جواب دیتا ہے۔ `generate_report` ایک task واپس کرتا ہے۔ | [صلاحیتوں پر گفت و شنید][spec-negotiation] |
| اعلان کرنے والا client دونوں میں سے کوئی بھی سنبھالنے کے لیے تیار ہوتا ہے `CallToolResult` یا `CreateTaskResult` | **لازماً** | `TasksClientExtension` دعویٰ کرتا ہے `resultType: "task"`. | [صلاحیتوں پر گفت و شنید][spec-negotiation] |
| جو server کسی غیر اعلانیہ client کو task کے بغیر خدمت نہیں دے سکتا، وہ واپس کرتا ہے `-32021` اور ایکسٹینشن کا نام بتاتا ہے | **لازماً** | `require_approval` opt-in کے بغیر | [صلاحیتوں پر گفت و شنید][spec-negotiation] |
| `resultType` موجود ہوتا ہے `"task"` میں `CreateTaskResult` اور کسی دوسرے نتیجے میں نہیں | **لازماً**, **ہرگز نہیں کر سکتا** | Handles استعمال کرتے ہیں `"task"`. `tasks/*` results استعمال کرتے ہیں `"complete"`. | [Polymorphic نتائج][spec-polymorphic] |
| Server `CreateTaskResult` صرف task کو مستقل طور پر تخلیق کرنے کے بعد واپس کرتا ہے | **ہرگز نہیں کر سکتا** | handle واپس کرنے سے پہلے SQLite insert commit ہو جاتا ہے۔ | [Task کی تخلیق][spec-creation] |
| Clients اس کا لحاظ کرتے ہیں `pollIntervalMs`، جو task کے دوران تبدیل ہو سکتا ہے | **چاہیے**, **کر سکتا ہے** | `TaskClient.wait` تازہ ترین وقفہ استعمال کرتا ہے: کام کے دوران 250 ms، input کے انتظار میں 1000 ms۔ | [Task polling][spec-polling] |
| Clients task IDs محفوظ کرتے ہیں تاکہ restart کے بعد polling دوبارہ شروع ہو سکے | **چاہیے** | `save_handle` اور `load_handle` | [Task polling][spec-polling] |
| کے لیے `input_required`, `inputRequests` میں ہر زیرِ التوا request شامل ہوتی ہے | **لازماً** | `tasks/get` واپس کرتا ہے `approval-1` جب تک اس کا جواب نہ دیا جائے۔ | [Task polling][spec-polling] |
| Clients ہر `inputRequests` entry کو اس کے مساوی الگ request کی طرح سمجھتے ہیں | **لازماً** | جواب دینے کی طے شدہ پالیسی، `decline_all`، ہر اس چیز کو مسترد کرتی ہے جس کا کسی شخص نے جائزہ نہ لیا ہو۔ | [Task update requests][spec-update] |
| ہر `inputRequests` key، task کی پوری مدت میں منفرد ہوتی ہے | **لازماً** | `approval-1` ایک بار جاری کی جاتی ہے۔ Client ہر key کا جواب ایک بار دیتا ہے۔ | [Task update requests][spec-update] |
| سرور تصدیق کرتا ہے `tasks/update` خالی نتیجے کے ساتھ، اور ان کلیدوں کو نظرانداز کرتا ہے جو زیرِ التوا نہیں ہیں | **لازماً**, **چاہیے** | نامعلوم اور دہرائی گئی کلیدوں کی تصدیق کی جاتی ہے، مگر ان کا کوئی اثر نہیں ہوتا۔ | [ٹاسک اپ ڈیٹ کی درخواستیں][spec-update] |
| منسوخی کے لیے `tasks/cancel`استعمال ہوتا ہے، کبھی نہیں `notifications/cancelled` | **ہرگز نہیں ہونا چاہیے** | `TaskClient.cancel` | [ٹاسک کی منسوخی][spec-cancel] |
| منسوخی کی تصدیق کے بعد، اسٹیٹس `working` پر برقرار رہ سکتا ہے اور اس کے اختتام پر حالت اس سے مختلف ہو سکتی ہے `cancelled` | **ہو سکتا ہے** | چلتا ہوا ٹاسک اپنے اگلے مرحلے پر رک جاتا ہے۔ مکمل شدہ ٹاسک `completed`. | [ٹاسک کی منسوخی][spec-cancel] |
| `failed` ٹول کے نتیجے کے لیے کبھی استعمال نہیں ہوتا جس میں `isError: true`ہوتا ہے۔ ناکام ٹاسک میں `error`شامل ہوتا ہے، اور اس میں یہ بھی ہونا چاہیے `statusMessage` | **ہرگز نہیں ہونا چاہیے**, **لازماً**, **چاہیے** | مسترد شدہ منظوری `completed` کے ساتھ `isError`۔ رینڈرر کی خرابی `failed` کے ساتھ `-32603`. | [ٹاسک کے نفاذ کی خرابیاں][spec-exec-errors] |
| Streamable HTTP پر، کلائنٹ `Mcp-Name` کو `params.taskId` کے لیے `tasks/get`, `tasks/update`اور `tasks/cancel` | **لازماً** | درخواست کے ماڈلز `name_param = "taskId"`متعین کرتے ہیں، اس لیے SDK ہیڈر بھر دیتا ہے۔ | [روٹنگ ہیڈرز][spec-routing] |
| غلط یا نامعلوم `taskId` واپس کرتا ہے `-32602` | **لازماً** کے لیے `tasks/get`, **چاہیے** اپ ڈیٹ اور منسوخی کے لیے | تینوں طریقے واپس کرتے ہیں `-32602` "Failed to retrieve task: Task not found"۔ | [پروٹوکول کی خرابیاں][spec-protocol-errors] |
| ایسا کلائنٹ جو توسیع کا اعلان نہیں کرتا اور `tasks/get`, `tasks/update`یا `tasks/cancel` بھیجتا ہے، اسے `-32021` | **لازماً** | `_load` SDK کے `require_client_extension`. | [پروٹوکول کی خرابیاں][spec-protocol-errors] |
| ٹاسک آئی ڈیز میں اتنی اینٹروپی ہوتی ہے کہ کوئی تیسرا فریق ان کا اندازہ نہیں لگا سکتا | **لازماً** | `secrets.token_urlsafe(32)` | [سیکیورٹی کے پہلو][spec-security] |
| سرور ہر ٹاسک کی درخواست کی تصدیق اور اجازت کی جانچ کرتا ہے | **لازماً** | ہر ٹاسک کو اس کے مالک کے ساتھ محفوظ کیا جاتا ہے اور صرف اسی مالک کے لیے لوڈ کیا جاتا ہے۔ | [سیکیورٹی کے پہلو][spec-security] |
| TTL کے بعد، سرور کسی ٹاسک کو `failed` نشان زد کر کے حذف کر سکتا ہے | **ہو سکتا ہے** | لیب ایک میعاد ختم شدہ ٹاسک حذف کرتی ہے اور یہ واپس کرتی ہے `-32602` "Task has expired"۔ | [ٹاسک کی پولنگ][spec-polling] |
| HTTP پر، سرور ایسی `Mcp-Name` درخواست کو مسترد کرتا ہے جس کا ہیڈر باڈی سے مطابقت نہ رکھتا ہو، اور HTTP 400 کے ساتھ `-32020` | **لازماً** (بنیادی) | `check_routing_header` | [Streamable HTTP سرور کی توثیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### اس لیب میں عملی مشق

یہ انتخاب اسپیک کی لازمی شرائط نہیں ہیں۔ یہ انجینئرنگ کے ایسے طریقے ہیں جو
لیب کو زیادہ محفوظ بناتے یا اس پر عمل کرنا آسان کرتے ہیں۔

- **کسی دوسرے کالر کے ٹاسک کے لیے بھی وہی خرابی.** اسپیک ہر ٹاسک کی درخواست پر
  اجازت کی جانچ لازم قرار دیتا ہے، لیکن
  غلط کالر کے لیے خرابی متعین نہیں کرتا۔ لیب `-32602` گم شدہ ٹاسک والی وہی
  خرابی واپس کرتی ہے، تاکہ کالر یہ معلوم نہ کر سکے کہ کسی اور کا ٹاسک
  موجود ہے یا نہیں۔
- **اتار چڑھاؤ کے ساتھ بیک آف.** جب سرور وقفہ تجویز کرتا ہے تو کلائنٹ
  اتنا وقت انتظار کرتا ہے، اور اس میں 10% تک بے ترتیب اتار چڑھاؤ شامل ہوتا ہے، جس سے متعدد
  کلائنٹس کی درخواستیں پھیل جاتی ہیں۔ تجویز نہ ہو تو یہ 1 سیکنڈ سے بیک آف کرتے ہوئے زیادہ سے زیادہ 30
  سیکنڈ تک جاتا ہے۔
- **`Mcp-Name` کی توثیق `tasks/*`.** بنیادی ہیڈر کی جدول میں
  `Mcp-Name` صرف `tools/call`, `resources/read`اور `prompts/get`کے لیے درج ہیں،
  اور SDK صرف انہی طریقوں کی جانچ کرتا ہے۔ چونکہ Tasks اسپیک کلائنٹس کو
  بھیجنے کا تقاضا کرتا ہے `Mcp-Name` روٹنگ کے لیے، اس لیے لیب بنیادی Server Validation
  قاعدہ `tasks/*` پر بھی لاگو کرتی ہے، تاکہ روٹر اور سرور کے درمیان اس بارے میں کبھی اختلاف نہ ہو کہ
  درخواست کس ٹاسک کے لیے ہے۔
- **سست رفتار ورکر.** فرضی رپورٹ، گھڑی کی بنیاد پر، ہر بار
  ٹاسک لوڈ ہونے پر ایک مرحلہ آگے بڑھتی ہے۔ اس سے ٹیسٹوں کے نتائج یکساں رہتے ہیں۔
  حقیقی سرور کام کو پس منظر میں یا قطار میں چلاتا ہے۔
- **SQLite اسٹوریج.** یہ ثابت کرنے کے لیے SQLite کافی ہے کہ ٹاسک،
  دوبارہ شروع ہونے کے بعد بھی برقرار رہتا ہے۔ متعدد سرور انسٹینسز والی تعیناتی کو مشترکہ اسٹوریج،
  یا `Mcp-Name` کے ذریعے اس انسٹنس تک روٹنگ درکار ہے جس کے پاس ٹاسک موجود ہو۔
- **stdio پر مقامی پرنسپل.** stdio میں تصدیق نہیں ہوتی، اس لیے ہر
  stdio ٹاسک مقامی صارف کا ہوتا ہے۔ HTTP پر، ٹاسک
  مصدقہ کالر کے ہوتے ہیں۔
- **مقررہ ڈیمو ٹوکنز.** HTTP ٹیسٹ قبول کرتے ہیں `alice-token` اور
  `bob-token`۔ حقیقی سرور ایسے ٹوکنز کی توثیق کرتا ہے جو اجازت دینے والا سرور
  جاری کرتا ہے۔

> [!WARNING]
> ٹاسک آئی ڈی اس بات کا ثبوت نہیں کہ کالر کو ٹاسک دیکھنے کی اجازت ہے۔ اسپیک
> سرور کو اپنے محفوظ کردہ ڈیٹا تک رسائی کے لیے ٹاسک آئی ڈیز کو بیئرر ٹوکن سمجھنے دیتا ہے، لیکن
> اس کے باوجود ہر ٹاسک کی درخواست پر تصدیق اور اجازت کی جانچ لازم ہے۔ ہر ٹاسک کو
> اسے بنانے والے کالر کے ساتھ منسلک کریں۔

## سرور کو سمجھیں

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) ایک توسیعی کلاس متعین کرتا ہے۔
`intercept_tool_call` SDK کے معمول کے ٹول ہینڈلنگ سے پہلے چلتا ہے، اس لیے یہ
نتیجے کی شکل منتخب کر سکتا ہے:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` رجسٹر کرتا ہے `tasks/get`, `tasks/update`اور `tasks/cancel` بطور
`MethodBinding` آبجیکٹس، جنہیں SDK صرف پروٹوکول ورژن
2026-07-28 پر فراہم کرتا ہے۔ ہر ٹاسک طریقہ، اسی ترتیب سے، ٹاسک لوڈ کرتا ہے:

1. جانچیں کہ `Mcp-Name` مطابقت رکھتا ہے `params.taskId` HTTP پر۔
2. جانچیں کہ اس درخواست نے توسیع کا اعلان کیا ہے۔
3. ٹاسک صرف اس کے مالک کالر کے لیے لوڈ کریں۔
4. اگر ٹاسک کی TTL گزر چکی ہو تو اسے حذف کریں اور خرابی واپس کریں۔
5. فرضی کام کو موجودہ وقت تک آگے بڑھائیں۔

`tasks/cancel` صرف ارادے کا اندراج کرتا ہے۔ چلتا ہوا ٹاسک اپنے اگلے
مرحلے کی حد پر رک جاتا ہے۔ ان پٹ کا منتظر ٹاسک کوئی کام جاری نہیں رکھتا، اس لیے اسے
فوراً منسوخ کر دیا جاتا ہے۔ جو ٹاسک پہلے ہی ختم ہو چکا ہو، وہ اپنی آخری حالت میں رہتا ہے۔

لیب نافذ نہیں کرتی `tasks/result` یا `tasks/list`۔ یہ
پرانے تجرباتی Tasks API کا حصہ ہیں اور اس توسیع میں موجود نہیں۔

## کلائنٹ کو سمجھیں

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ٹاسک استعمال کرنے کے دو طریقے دیتا ہے۔

- **شفاف.** `TasksClientExtension` توسیع کا اعلان کرتا ہے اور
  نتائج کو `resultType: "task"`. `Client.call_tool` کے ذریعے حاصل کرنے کے بعد ٹاسک کی پولنگ کرتا ہے
  اور آخری `CallToolResult`نتیجہ واپس کرتا ہے، لہٰذا آپ کا کوڈ ویسا ہی دکھائی دیتا ہے
  جیسا کہ اس کال میں جو ٹاسک استعمال نہیں کرتی۔
- **واضح.** `session.call_tool(..., allow_claimed=True)` خام
  ہینڈل واپس کرتا ہے۔ اسے محفوظ کریں، اور بعد میں اسے `TaskClient.wait`کو دیں، جو پولنگ کرتا ہے،
  ہر ان پٹ درخواست کا ایک بار جواب دیتا ہے، اور آخری حالت واپس کرتا ہے۔

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` ایک آخری حالت والے ٹاسک کو اس چیز میں بدلتا ہے جو `tools/call` واپس
کرتا۔ یہ `MCPError` کے لیے `failed` اور `TaskCancelledError` کے لیے
`cancelled`.

> [!NOTE]
> ڈیمو ان پٹ کی درخواست خودکار طور پر منظور کرتا ہے تاکہ یہ آپ کے بغیر
> چل سکے۔ حقیقی ہوسٹ میں، ایلیکٹیشن کسی شخص کو دکھائیں، بالکل اسی طرح جیسے آپ
> براہِ راست `elicitation/create` درخواست دکھاتے۔ ٹاسک زیادہ اعتماد والا چینل نہیں ہے۔

## رویے کی تصدیق کریں

سے [`solution/python`](solution/python/README.md)چلائیں، جن میں 21 ٹیسٹ شامل ہیں
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

زیادہ تر ٹیسٹ منفی صورت بھی جانچتے ہیں، تاکہ رویہ خراب ہونے پر وہ درست وجہ سے ناکام ہوں۔
انہیں صحیح وجہ سے ناکام ہوتے ہیں۔

| ٹیسٹ | یہ کیا ثابت کرتا ہے |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | آپٹ اِن کے بغیر، کال مکمل نتیجہ واپس کرتی ہے اور ٹاسک اسٹور خالی رہتا ہے۔ اسی کال کو آپٹ اِن کے ساتھ کرنے سے ایک ٹاسک بنتا ہے۔ |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`اور `tasks/cancel` ایسے کلائنٹ سے `-32021` واپس کرتے ہیں اور توسیع کا نام بتاتے ہیں۔ مسترد شدہ منسوخی کا کوئی اثر نہیں ہوتا۔ |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | ایسی کال جو ٹاسک کے بغیر نہیں چل سکتی، مسترد کر دی جاتی ہے اور کوئی ٹاسک نہیں بنتا۔ |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` توسیع کو 2026-07-28 پر مشتہر کرتا ہے۔ بغیر پیشوند کے شناخت کنندہ کو مسترد کیا جاتا ہے۔ |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | آپٹ اِن کرنے والے کلائنٹ کو فوری نتیجہ ملتا ہے `word_count` اور ٹاسک ملتا ہے `generate_report`۔ غلط دلائل ٹول کی خرابی واپس کرتے ہیں، ٹاسک نہیں۔ |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ٹاسک کا آخری نتیجہ واپس کرتا ہے۔ |
| `test_task_survives_client_and_server_restart` | اسی SQLite فائل پر نیا سرور اور نیا کلائنٹ محفوظ کردہ ہینڈل کو دوبارہ شروع کر کے تکمیل تک پہنچاتے ہیں۔ محفوظ کردہ ہینڈل میں کوئی مالک درج نہیں ہوتا۔ خالی اسٹور "Task not found" واپس کرتا ہے۔ |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | اتار چڑھاؤ بند اور فرضی گھڑی کے ساتھ، کلائنٹ بالکل تجویز کردہ وقفوں تک انتظار کرتا ہے (ان پٹ کا انتظار کرتے ہوئے پہلے 250 ms، پھر 1000 ms)۔ ہر `tasks/*` درخواست میں اس کی ٹاسک آئی ڈی `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | موجود ہوتی ہے۔ عملی مشق: اتار چڑھاؤ صرف وقت بڑھاتا ہے اور 10% سے کم رہتا ہے۔ تجویز نہ ہو تو وقفہ بڑھ کر زیادہ سے زیادہ 30 سیکنڈ ہو جاتا ہے۔ |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | غلط یا غائب `Mcp-Name` HTTP 400 واپس کرتا ہے، اور `-32020`۔ درست ہیڈر ٹاسک واپس کرتا ہے۔ |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` جوابات `approval-1`دیتا ہے، اور ٹاسک دوبارہ شروع ہو کر مکمل ہو جاتا ہے۔ نامعلوم اور دہرائی گئی کلیدیں نظرانداز کی جاتی ہیں۔ |
| `test_declined_input_completes_with_tool_error_not_failed` | منظوری مسترد ہونے پر اختتام `completed` کے طور پر ہوتا ہے، ساتھ `isError: true`، نہ کہ `failed`. |
| `test_completed_task_carries_the_tool_result` | مکمل شدہ ٹاسک میں ٹول کا نتیجہ شامل ہوتا ہے۔ چلتے ہوئے ٹاسک کا نتیجہ ابھی موجود نہیں ہوتا۔ |
| `test_failed_task_carries_the_json_rpc_error` | ناکام ٹاسک میں `-32603` اور اسٹیٹس کا پیغام شامل ہوتا ہے۔ `final_result` اسے اٹھاتا ہے۔ |
| `test_cancel_is_intent_and_task_stops_at_next_step` | منسوخی کی تصدیق کے بعد بھی ٹاسک `working`ہی رہتا ہے۔ یہ `cancelled` صرف اپنے اگلے مرحلے کے بعد ختم ہوتا ہے۔ |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | مکمل شدہ ٹاسک کو منسوخ کرنے سے وہ `completed`ہی رہتا ہے۔ ان پٹ کا منتظر ٹاسک فوراً منسوخ ہو جاتا ہے۔ |
| `test_different_principal_is_denied_the_handle` | درست ٹاسک آئی ڈی رکھنے والا کوئی دوسرا کالر، ٹاسک کے تینوں طریقوں سے "Task not found" پاتا ہے۔ مالک کا ٹاسک پھر بھی مکمل ہوتا ہے۔ |
| `test_unknown_and_expired_task_ids_are_invalid_params` | نامعلوم اور میعاد ختم شدہ ٹاسک آئی ڈیز `-32602`واپس کرتے ہیں، اور میعاد ختم شدہ ٹاسک حذف کر دیا جاتا ہے۔ |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | محفوظ کردہ ٹریس میں ہر درخواست پر 2026-07-28 بھیجا گیا۔ کم تر ورژن یا غائب `Mcp-Name` کا پتا چل جاتا ہے۔ |
| `test_fresh_capture_matches_the_committed_trace` | نیا کیپچر محفوظ کردہ ٹریس سے مطابقت رکھتا ہے۔ |
| `test_documented_client_resumes_in_new_processes` | `client.py` حقیقی ذیلی عملوں میں چلتا ہے، پہلے دکھائی گئی رپورٹ چھاپتا ہے، اور اپنی اسٹیٹ ڈائریکٹری ہٹا دیتا ہے۔ |

## مسائل کا حل

| علامت | وجہ اور حل |
| --- | --- |
| `-32021` "Client did not declare required extension" | درخواست میں `io.modelcontextprotocol/tasks`کا اعلان نہیں تھا۔ `extensions=[TasksClientExtension()]` کو `Client`کو دیں۔ اعلان ہر درخواست کے لیے الگ ہے، اس لیے ہر ٹاسک درخواست میں اسے شامل کرنا لازم ہے۔ |
| `-32602` "Failed to retrieve task: Task not found" | آئی ڈی غلط ہے، ٹاسک کسی دوسرے کالر کا ہے، یا سرور کو کسی دوسری `--db` فائل کے ساتھ شروع کیا گیا تھا۔ |
| `-32602` "Failed to retrieve task: Task has expired" | ٹاسک کی 15 منٹ کی TTL گزر چکی ہے۔ نیا ٹاسک شروع کریں۔ |
| HTTP 400، جب `-32020` | `Mcp-Name` مطابقت نہ رکھتا ہو `params.taskId`۔ ٹاسک درخواست کے ماڈلز `client.py`سے بھیجیں، جو آپ کے لیے ہیڈر متعین کرتے ہیں۔ |
| `UnexpectedClaimedResult` | آپ نے `session.call_tool` کو ٹاسک کے نتیجے پر `allow_claimed=True`کے بغیر کال کیا۔ `Client.call_tool`استعمال کریں `allow_claimed=True` یا خود ہینڈل سنبھالنے کے لیے اسے پاس کریں۔ |
| `test_fresh_capture_matches_the_committed_trace` SDK اپ گریڈ کے بعد ناکام ہوتا ہے | ٹریس میں SDK کے کلائنٹ کا نام اور ورژن درج ہوتا ہے۔ اسے دوبارہ بنانے کے لیے استعمال کریں `python -W error wire_trace.py` اور تبدیلیوں کا جائزہ لیں۔ |

## یہ کس چیز کی جگہ لیتا ہے

2025-11-25 کی specification میں ایک تجرباتی
[tasks یوٹیلٹی](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
core protocol میں شامل تھی۔ اس میں ایک `task` request پر parameter، ایک blocking
`tasks/result` method، اور `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) منتقل کر گیا
tasks کو اس extension میں اور ڈیزائن بھی تبدیل کیا:

- سرور ہر request کے لیے فیصلہ کرتا ہے کہ task واپس کرنا ہے یا نہیں۔ کلائنٹ صرف
  یہ بتاتا ہے کہ وہ task سنبھال سکتا ہے۔
- `tasks/get` حتمی نتیجہ inline واپس کرتا ہے، اس لیے کوئی `tasks/result`.
- کوئی `tasks/list`نہیں ہے، اس لیے ایک caller دوسرے caller کے
  tasks دریافت نہیں کر سکتا۔
- دورانِ عمل input میں `inputRequests` اور `tasks/update`استعمال ہوتے ہیں، وہی شکلیں
  جو کئی round-trip والی requests میں ہوتی ہیں۔

یہ extension wire کے لحاظ سے تجرباتی ورژن کے ساتھ مطابقت نہیں رکھتی۔ پرانی
نقل نہ کریں `tasks/result` یا `tasks/list` موجودہ implementation میں مثالیں۔ اس lab کا سرور دونوں methods کا جواب
دیتا ہے `-32601` Method
not found کے ساتھ۔

یہ lab،
[advanced protocol features](../mcp-protocol-features/README.md#logging-and-extensions),
میں Tasks کے پیراگراف کی عملی پیروی ہے، جو جان بوجھ کر Tasks کی تشہیر نہیں کرتا۔ دیگر Beta extensions کے لیے دیکھیں
[Beta extensions](../mcp-beta-extensions/README.md).

## حدود

ان حصوں کی جانچ نہیں کی گئی۔ انہیں سمجھیں کہ یہ **غیر مصدقہ ہیں**.

- دیگر زبانیں۔ یہاں صرف Python کے حل کی دستاویز موجود ہے۔
- حقیقی OAuth، TLS، اور نیٹ ورک listeners۔ HTTP ٹیسٹ ایک in-memory
  ASGI transport اور مقررہ demo tokens استعمال کرتے ہیں۔
- `notifications/tasks` کے ذریعے `subscriptions/listen`۔ ایک سرور **کر سکتا ہے** بھیج
  task کی حیثیت اس طریقے سے، لیکن یہ lab صرف polling کرتا ہے۔
- ان کلائنٹس پر سرور کی جانب سے rate limiting جو اس سے زیادہ تیزی سے poll کرتے ہیں
  `pollIntervalMs`.
- کے ذریعے routing `Mcp-Name` متعدد سرور instances میں۔
- وہ `-32601` کے جوابات `tasks/result` اور `tasks/list` جانچے گئے
  ایک دستی request کے ذریعے، نہ کہ کسی test سے۔

## ماخذ کی provenance

- [Tasks extension کا جائزہ](https://modelcontextprotocol.io/extensions/tasks/overview)
  اور [extensions کا جائزہ](https://modelcontextprotocol.io/extensions/overview),
  جو Beta مرحلہ بتاتا ہے۔ مراحل کی تعریف
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- میں کی گئی ہے۔ Tasks specification اور schema کو اس `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  پر مقرر کیا گیا ہے، اور
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tasks extension](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  اور [SEP-2133: Extensions](https://modelcontextprotocol.io/seps/2133-extensions).
- Core کے 2026-07-28 کے صفحات:
  [extension negotiation](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [error codes](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  اور [Streamable HTTP server کی validation](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (انسٹال شدہ wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` کی handling),
  `mcp/server/request_state.py` (`authenticated_principal`)، اور
  `mcp_types/_types.py` (صرف 2025-11-25 والے task types).

واپس جائیں [ماڈیول کے learning path پر](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
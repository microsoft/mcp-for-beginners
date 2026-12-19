# Foundry Toolbox کے ساتھ ہوسٹڈ ایجنٹ بنائیں

**اختیاری — کلاؤڈ درکار ہے.** یہ سبق مفت ابتدائی ٹریک کا حصہ نہیں ہے۔

**مرحلہ 5 · اعلیٰ درجے کا · اختیاری.** **تخمینی وقت:** 60–90 منٹ،
کلاؤڈ فراہم کرنے کے وقت کے علاوہ۔ **پیشگی تقاضا:**
[Foundry Toolbox کیا ہے؟](../../03-GettingStarted/16-foundry-toolbox/README.md)
(سبق 3.16) اور
[MCP کو Foundry ایجنٹس کے ساتھ مربوط کریں](../mcp-foundry-agent-integration/README.md)
(سبق 5.13).

> [!WARNING]
> **Azure کے (بمعاوضہ وسائل درکار ہیں).** آپ کو Azure سبسکرپشن،
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> پروجیکٹ درکار ہے جس میں toolbox اور تعینات کردہ ماڈل ہو۔ یہ وسائل موجود رہنے تک پیسے خرچ کر سکتے ہیں
> اگر آپ مفت ابتدائی ٹریک پر عمل کر رہے ہیں تو یہ سبق چھوڑ دیں؛
> کورس کے بعد کے کسی حصے کے لیے اس کی ضرورت نہیں۔ مکمل کرنے کے بعد، ان ہدایات پر عمل کریں:
> [مکمل کرنے کے بعد وسائل صاف کریں](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> یہ سبق اس ہدف کو مدنظر رکھتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ہوسٹڈ اینڈپوائنٹ کے متعلق وضاحت:** یہ ہدف اس کورس کے مقامی کوڈ اور
ٹولنگ پر لاگو ہوتا ہے، Microsoft کی ہوسٹڈ سروس پر نہیں۔ یہ سبق اس بات کی تصدیق نہیں کرتا کہ ہوسٹڈ Foundry Toolbox اینڈپوائنٹ MCP کا کون سا
ورژن استعمال کرتا ہے، اور کورس نے اس اینڈپوائنٹ کو
کے مقابلے میں آزمایا بھی `2026-07-28`نہیں۔ یہاں موجود نمونے toolbox کو
Microsoft کی ایجنٹ لائبریریوں کے ذریعے استعمال کرتے ہیں، اس لیے وہ پروٹوکول ورژن پرنٹ نہیں کرتے۔
کسی بھی `2026-07-28` رویے پر انحصار کرنے سے پہلے،
[Foundry Toolbox کی دستاویزات](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
دیکھیں اور
[سبق 3.16 کی فہرست بنانے والی اسکرپٹ](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
چلائیں، جو آپ کے toolbox کے زیرِ مذاکرہ ورژن کو پرنٹ کرتی ہے۔ پیش رفت یہاں ٹریک کریں:
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## آپ کیا سیکھیں گے

اس سبق کے اختتام تک آپ یہ کر سکیں گے:

- Python یا .NET میں ہوسٹڈ ایجنٹ چلانا جو اپنے ٹولز Foundry
  toolbox سے حاصل کرتا ہے۔
- یہ دکھانا کہ `require_approval=always` خود سے کسی ٹول کال کو نہیں روکتا، اور
  کالر کی جانب سے منظوری کی جانچ شامل کرنا جو پہلے صارف سے پوچھتی ہے۔
- ایجنٹ کو toolbox کے ایک ورژن تک محدود رکھنا، اور یہ سمجھانا کہ اسے آگے کیسے بڑھایا جاتا ہے۔
- یہ سمجھانا کہ بڑے toolbox کے لیے ٹول سرچ کب فعال کرنی چاہیے۔
- بیان کرنا کہ toolbox صارف کی طرف سے ڈاؤن اسٹریم ٹول میں کیسے سائن ان کرتا ہے۔

## Toolkit، Toolbox اور bridge الگ چیزیں ہیں

**Foundry Toolkit** ایک VS Code ایکسٹینشن ہے جو
toolbox کے لیے ابتدائی کوڈ تیار کر سکتی ہے۔ **Foundry Toolbox** وہ منظم MCP اینڈپوائنٹ ہے جو یہ سبق استعمال کرتا ہے۔
**MCP bridge** جو [سبق 5.13](../mcp-foundry-agent-integration/README.md) میں ہے،
ایک کورس پیٹرن ہے جس میں آپ کا اپنا کوڈ MCP ٹولز ایجنٹ کو فراہم کرتا ہے۔
[موازنہ جدول](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
اور لغت میں درج
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) اور
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## نمونہ کیسے کام کرتا ہے

ہر نمونے میں دو پروگرام ہیں:

- ایک **ہوسٹڈ ایجنٹ** جو Responses پروٹوکول کو
  `http://localhost:8088`پر فراہم کرتا ہے۔ یہ MCP کے ذریعے آپ کے toolbox سے جڑتا ہے، اور
  Microsoft Entra ٹوکن استعمال کرتے ہوئے ماڈل کو ٹولز منتخب کرنے دیتا ہے۔
- ایک مختصر **کالر** جو ایجنٹ کو سوال بھیجتا ہے۔ جب ایجنٹ کوئی ایسا ٹول
  چلانا چاہتا ہے جس کے لیے منظوری درکار ہو، تو کالر ٹول کا نام اور
  آرگیومنٹس دکھا کر آپ سے `y/N` عمل درآمد سے پہلے پوچھتا ہے۔

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*متن کی وضاحت:* آپ کالر سے سوال کرتے ہیں، اور کالر اسے
ہوسٹڈ ایجنٹ کو بھیجتا ہے۔ ایجنٹ toolbox کے ٹولز کی فہرست حاصل کرتا ہے۔ جب ماڈل کوئی ایسا
ٹول منتخب کرتا ہے جس کے لیے منظوری درکار ہو، تو ایجنٹ اسے
چلانے کے بجائے منظوری کی درخواست واپس کرتا ہے۔ کالر آپ کو ٹول کا نام اور آرگیومنٹس دکھا کر `y`.
پوچھتا ہے۔ یہ اسی گفتگو میں آپ کا جواب واپس بھیجتا ہے۔ ایجنٹ ٹول صرف
آپ کی منظوری پر چلاتا ہے؛ ورنہ ٹول کے بغیر جواب دیتا ہے۔

| زبان | ہوسٹڈ ایجنٹ | کالر | منظوری کی جانچ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

سیٹ اپ اور چلانے کے مراحل یہاں موجود ہیں: [Python README](python/README.md) اور
[.NET README](dotnet/README.md).

## منظوری کی ذمہ داری آپ کے کوڈ کی ہے

toolbox میں، آپ کسی ٹول کو `require_approval=always`
([Configure require_approval کے طور پر نشان زد کر سکتے ہیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
یہ ترتیب **میٹاڈیٹا**. ہے۔ toolbox کا MCP اینڈپوائنٹ **اس ٹول کے لیے**
`tools/call` عمل درآمد نہیں روکتا، اس لیے ایجنٹ کسی سے پوچھے بغیر بھی اسے چلا سکتا ہے۔
سسٹم پرامپٹ میں "ہمیشہ پہلے پوچھیں" جیسا جملہ بھی
کسی چیز کو نافذ نہیں کرتا۔ ایجنٹ چلانے والے کوڈ کو رکنا، صارف سے پوچھنا، اور
صرف ہاں ملنے کے بعد دوبارہ آگے بڑھنا ہوتا ہے۔ دیکھیں:
[ٹول کی منظوری نافذ کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

ایجنٹ فریم ورک مددگار ہیں، لیکن وہ خود جانچ نہیں کرتے:

- Python میں، `FoundryToolbox` ٹول کا `require_approval` میٹاڈیٹا
  پڑھتا ہے، جب آپ `approval_mode`متعین نہیں کرتے، اور اس ٹول کی کال کو
  `mcp_approval_request`.
- میں، `AddFoundryToolboxes` ٹولز کو `always` لپیٹتا ہے تاکہ وہ
  عمل درآمد کے بجائے منظوری کی درخواست تیار کریں۔

دونوں صرف **درخواست** بناتے ہیں۔ پھر بھی کسی کو اسے کسی شخص کو دکھانا
اور جواب واپس بھیجنا ہوتا ہے۔ ان نمونوں میں یہ کام کالر کرتا ہے، اور فیصلہ
ایک چھوٹے سے فنکشن کے ذریعے ہوتا ہے جس کی آپ جانچ کر سکتے ہیں:

- یہ صرف اسی صورت منظوری دیتا ہے جب آپ `y` یا `yes`.
- لکھیں۔ یہ **مسترد** کر دیتا ہے، بشمول خالی سطر کے، باقی ہر چیز کو۔
- یہ **مسترد** کر دیتا ہے اگر پوچھنے کے لیے کوئی شخص موجود نہ ہو (مثلاً، ان پٹ پائپ کیا گیا ہو یا
  پروگرام CI میں چل رہا ہو).
- یہ **مسترد** کر دیتا ہے ایسی درخواست کو جو اسے موصول نہ ہوئی ہو، یا جس میں ٹول کا نام نہ ہو یا
  آرگیومنٹس JSON آبجیکٹ نہ ہوں۔
- یہ جواب کو ایک `mcp_approval_response` کے طور پر، مماثل
  `approval_request_id`کے ساتھ، اسی گفتگو میں بھیجتا ہے (`previous_response_id`).

Python (`approval.py`، مختصر شکل؛ مکمل ورژن یہ بھی دکھاتا ہے کہ اسے کیوں مسترد کیا گیا):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) میں انہی اصولوں کی پیروی کرتا ہے۔ `ApprovalGate.Decide`.

> [!IMPORTANT]
> **جواب محفوظ کرنا بند نہ کریں.** ہوسٹڈ ایجنٹ ہر زیرِ التوا منظوری
> کی درخواست محفوظ رکھتا ہے تاکہ وہ آپ کے جواب کو اس سے ملا سکے۔ اگر کالر
> `"store": false`بھیجتا ہے، تو Python ہوسٹ یہ حالت محفوظ نہیں کرتا، اور آپ کا
> `mcp_approval_response` اس سے مطابقت نہیں کر سکتا۔ نمونے کبھی بھی `store`.

Learn، استعمال کرنے کی سفارش کرتا ہے `require_approval: never` جب تک آپ کا رن ٹائم رکنے،
جواب جمع کرنے اور دوبارہ جاری رہنے کے قابل نہ ہو۔ یہ نمونے ایسا کر سکتے ہیں، اسی لیے وہ
`always`کو برقرار رکھتے ہیں۔ اس کا موازنہ کورس کے منظوری سے متعلق دوسرے مواد سے کریں:

- منظوری سے متعلق رہنمائی [اپنے کلائنٹ میں LLM شامل کریں](../../03-GettingStarted/03-llm-client/README.md).
- ٹائپ شدہ`yes` منظوری، [سبق 5.13](../mcp-foundry-agent-integration/README.md).
- [منظوری آپ کے ایجنٹ کی ذمہ داری ہے](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  سبق 3.16 میں۔
- اور [سیکیورٹی ماڈیول](../../02-Security/README.md).

## toolbox کا ورژن پن کریں

toolbox میں ہر تبدیلی ایک نیا، ناقابلِ تغیر **ورژن**
([toolbox کے ورژنز کا انتظام کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
پہلا ورژن toolbox کا `default_version`بن جاتا ہے۔ بعد کے ورژن
ایجنٹس تک نہیں پہنچتے، جب تک آپ کسی ایک کو
[بطور ڈیفالٹ ترقی نہ دیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox کے دو اینڈپوائنٹس ہوتے ہیں
([toolbox کا MCP اینڈپوائنٹ حاصل کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| کردار | اینڈپوائنٹ | رویّہ |
| --- | --- | --- |
| صارف | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ہمیشہ موجودہ `default_version` |
| ورژن فراہم کرتا ہے | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | عین وہی ورژن فراہم کرتا ہے |

اپنی ضرورت کے مطابق انتخاب کریں
([toolbox اینڈپوائنٹ منتخب کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ڈیفالٹ کی پیروی کریں** (صارف اینڈپوائنٹ)۔ نئے ورژن کو ترقی دینے سے
  آپ کے ایجنٹ کے ٹولز دوبارہ تعینات کیے بغیر بدل جاتے ہیں۔ دونوں نمونے بطور ڈیفالٹ یہی کرتے ہیں۔
- **کوئی ورژن پن کریں** (ڈیولپر اینڈپوائنٹ)۔ آپ کے ایجنٹ کے ٹولز وہی رہتے ہیں
  جب تک آپ اس کی ترتیب تبدیل نہ کریں۔ ورژن کو ترقی دینے سے پہلے آزمانے
  یا تبدیلیاں ایک وقت میں ایک ایجنٹ تک پہنچانے کے لیے اسے استعمال کریں۔

Python نمونے میں، `TOOLBOX_ENDPOINT` کو
ڈیولپر اینڈپوائنٹ پر سیٹ کر کے ورژن پن کریں؛ اسے `TOOLBOX_NAME`پر ترجیح حاصل ہے۔ .NET نمونہ
استعمال کرتا ہے `AddFoundryToolboxes` جسے toolbox کے نام کے ساتھ استعمال کیا جاتا ہے؛ یہ صارف
اینڈپوائنٹ سے جڑتا ہے اور ڈیفالٹ ورژن کی پیروی کرتا ہے۔

## بڑے toolbox میں ٹولز تلاش کریں

جب toolbox میں بہت سے ٹولز ہوں، تو ان کی تمام وضاحتیں ماڈل کو بھیجنے سے
سیاق و سباق ضائع ہوتا ہے اور غلط انتخاب کا امکان بڑھ جاتا ہے۔
[ٹول سرچ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
اس مسئلے کو حل کرتی ہے۔ `{"type": "toolbox_search"}` toolbox میں شامل کریں، یا **Tool
search** کو Foundry Toolkit میں منتخب کریں۔ پھر `tools/list` toolbox کے ٹولز چھپا کر
اس کے بجائے دو معاون ٹولز واپس کرتی ہے۔
([ٹول سرچ کیسے کام کرتی ہے](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` قدرتی زبان میں `query` اور اختیاری `limit`
  ((ڈیفالٹ 5، زیادہ سے زیادہ 10)) استعمال کرتی ہے، اور بہترین مطابقت رکھنے والی ٹول تعریفیں
  BM25 کے مطابق درجہ بند کر کے واپس کرتی ہے۔
- `call_tool` دریافت شدہ ٹول کو اس کے نام سے چلاتی ہے۔

Learn اس وقت ٹول سرچ کی تجویز دیتا ہے جب toolbox میں 10–15 سے زیادہ ٹولز ہوں۔ اہم
ٹولز کو آسانی سے تلاش کرنے کے لیے، `pin` یا `additional_search_text` کسی ٹول پر سیٹ کریں
([ٹول کی دریافت کو بہتر بنائیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

منظوری پھر بھی لاگو ہوتی ہے: کالر کی جانچ، درخواست میں موجود **اصل** ٹول کا نام اور
آرگیومنٹس دیکھتی ہے، اس لیے منظوری دینے سے پہلے انہیں احتیاط سے پڑھیں۔
`call_tool` ٹول سرچ استعمال کرنے کے لیے نمونوں کے کوڈ میں تبدیلی درکار نہیں۔

## صارف کی طرف سے سائن ان کریں

آپ کا ایجنٹ ہمیشہ اپنی Entra شناخت کے ساتھ toolbox میں سائن ان کرتا ہے (آپ کی
ڈیولپر کی اسناد استعمال کر کے، جب آپ مقامی طور پر چلاتے ہیں)۔ بعض ڈاؤن اسٹریم ٹولز کو یہ بھی
معلوم ہونا چاہیے کہ **کون سا صارف** درخواست کر رہا ہے، مثلاً صرف اسی صارف کی میل یا
فائلیں پڑھنے کے لیے۔ آپ اسے ٹول کے **پروجیکٹ کنکشن**, میں ترتیب دیتے ہیں، ایجنٹ کے
کوڈ ([Microsoft Entra صارف کی تفویض ترتیب دیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

کنکشن کے لیے توثیق کی قسم منتخب کریں
([توثیق کی قسم منتخب کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| توثیق کی قسم | کون عمل کرتا ہے | نوٹس |
| --- | --- | --- |
| `UserEntraToken` | صارف کی جانب سے Foundry یا ایجنٹ کی شناخت | آنے والی ایجنٹ درخواست سے صارف کا سیاق و سباق استعمال کرتا ہے |
| `AgentOnBehalfOfUser` (**پیش نظارہ**) | صارف کی جانب سے ایجنٹ کی شناخت | اس کے لیے `AgentBlueprint` اینڈپوائنٹ اسکیم درکار ہے |
| `OAuth2` | گفتگو کے دوران صارف ٹول میں سائن ان کرتا ہے | صارف علیحدہ OAuth رضامندی مکمل کرتا ہے |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*متن کی وضاحت:* صارف کلائنٹ ایپ میں سائن ان کرتا ہے، جو
درخواست ہوسٹڈ ایجنٹ کو بھیجتی ہے۔ ایجنٹ اپنے ٹوکن اور درخواست کی کال ID کے ساتھ
toolbox کو کال کرتا ہے۔ toolbox ٹول کا کنکشن تلاش کرتا ہے، اس صارف کے لیے
تفویض کردہ ٹوکن حاصل کرتا ہے، اور ڈاؤن اسٹریم ٹول کو کال کرتا ہے۔ ٹول صرف
وہ ڈیٹا واپس کرتا ہے جو اس صارف کو دیکھنے کی اجازت ہے۔

یہ اصول ذہن میں رکھیں:

- ہوسٹڈ ایجنٹ انضمام، درخواست کی کال ID آپ کی طرف سے
  toolbox کو (کے `x-agent-foundry-call-id` ہیڈر میں)بھیجتے ہیں۔ اسے کبھی ہارڈ کوڈ نہ کریں یا
  کسی دوسری درخواست سے دوبارہ استعمال نہ کریں۔
- [OpenAPI ٹولز OAuth شناخت کی منتقلی کی حمایت نہیں کرتے](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  toolbox میں بھی نہیں۔ ان کے لیے گمنام، کلید پر مبنی یا منظم شناخت
  کی توثیق استعمال کریں۔
- دو مختلف صارفین کے ساتھ جانچ کریں اور تصدیق کریں کہ ہر ایک کو صرف اپنا ڈیٹا نظر آتا ہے۔
  ٹوکنز یا رضامندی کے لنکس لاگ نہ کریں۔

ان تصورات کے لیے دیکھیں:
[صارف کی تفویض کے اختیارات](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
اور
[ایجنٹ کو toolbox سے مربوط کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## پیش نظارہ خصوصیات

toolbox کی یہ خصوصیات **پیش نظارہ**. میں ہیں۔ ان میں تبدیلی ہو سکتی ہے، اور ممکن ہے کہ یہ
ہر خطے میں دستیاب نہ ہوں:

- **مہارتیں** (**پیش نظارہ**):
  [مہارتیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **منظم کنیکٹرز** (**پیش نظارہ**): کنیکٹر نام‌اسپیسز کے ذریعے چلنے والے منظم MCP سرورز
  [کنیکٹر نام‌اسپیسز](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **طویل دورانیے کے کام** (**پیش نظارہ**):
  [طویل دورانیے کی کارروائیاں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn اس خصوصیت کو MCP specification سے جوڑتا ہے `2025-11-25`۔ اس کورس نے
  کے خلاف اس کی جانچ نہیں کی `2026-07-28`؛ ملاحظہ کریں
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** توثیق (**پیش نظارہ**): ملاحظہ کریں
  [صارف کی جانب سے سائن ان کریں](#sign-in-on-the-users-behalf).

نمونوں کا انحصار کسی بھی پیش نظارہ خصوصیت پر نہیں ہے۔

## نمونے چلائیں

1. کم از کم ایک ٹول کے ساتھ ٹول باکس بنائیں یا پہلے سے موجود ٹول باکس استعمال کریں۔ منظوری کی جانچ کو
   کام کرتے دیکھنے کے لیے، ایک ٹول کو `require_approval=always`۔ اس پر عمل کریں
   [ٹول باکس کا اینڈپوائنٹ حاصل کریں](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   سبق 3.16 میں۔
2. ترتیب دینے کے لیے [Python README](python/README.md) یا
   [.NET README](dotnet/README.md) کی پیروی کریں `.env`، ایجنٹ شروع کریں اور چلائیں
   کالر۔
3. ایسا سوال پوچھیں جس کے لیے منظوری والا ٹول درکار ہو۔ جواب دیں `n` پہلے، اور تصدیق کریں کہ
   ٹول نہیں چلتا۔ پھر دوبارہ پوچھیں اور جواب دیں `y`.
4. آف لائن ٹیسٹ چلائیں۔ یہ Azure کے بغیر منظوری کے قواعد کی جانچ کرتے ہیں۔

## دیگر زبانیں

Microsoft ٹول باکس انضمام صرف **Python اور .NET** کے لیے برقرار رکھتا ہے، اس لیے اس
سبق میں TypeScript، Java یا Rust کے نمونے شامل نہیں ہیں۔ کسی دوسری زبان
کو ایک سادہ MCP Streamable HTTP کلائنٹ، اپنی Entra سائن ان،
`https://ai.azure.com/.default`اور ہوسٹ کیے گئے ایجنٹ کے
رن ٹائم معاہدے کا اپنا نفاذ درکار ہوگا
([ہوسٹ کیے گئے ایجنٹ کے ساتھ ٹول باکس استعمال کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
دیگر زبانوں کے نمونوں کی منصوبہ بندی کی گئی ہے۔ یہ ان کی جانچ کے منتظر ہیں
MCP specification کے مطابق `2026-07-28`؛ پیش رفت یہاں دیکھیں
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## کام ختم ہونے پر صفائی کریں

اپنی بنائی ہوئی چیزیں حذف کریں تاکہ ان کے لیے ادائیگی نہ کرنی پڑے۔ استعمال کریں
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 یا اس کے بعد کا ورژن، اس `microsoft.foundry` ایکسٹینشن کے ساتھ):

1. مقامی ایجنٹ روکیں (Ctrl+C) اور اپنی فائل حذف کریں۔ `.env`
   اگر آپ نے Python ہوسٹ چلایا تھا تو اس کا مقامی اسٹیٹ فولڈر بھی حذف کر سکتے ہیں
   (`~/.agentserver/state_stores`، یا اس فولڈر کو جو `AGENTSERVER_STATE_ROOT`).
2. ٹول باکس حذف کریں۔ اس کے بعد اس کا اینڈپوائنٹ کام کرنا بند کر دے گا:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   اگر ٹول باکس آپ کے `azure.yaml`, `azd deploy --all`
   میں بیان کیا گیا ہے تو یہ اسے دوبارہ بناتا ہے؛ اسے وہاں سے ہٹا دیں `azure.yaml` بھی۔
3. صرف اس سبق کے لیے بنائے گئے کسی بھی کنکشن کو حذف کریں:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. اگر `azd` آپ نے اس سبق کے لیے Foundry پروجیکٹ بنایا تھا تو چلائیں `azd down` اس فولڈر سے
   ۔ یہ پروجیکٹ کے ریسورس گروپ اور اس میں موجود
   ہر چیز کو مستقل طور پر حذف کر دیتا ہے، اس لیے اسے مشترکہ پروجیکٹ پر نہ چلائیں۔ اگر آپ نے منتخب کیا تھا
   کوئی **موجودہ** پروجیکٹ، تو `azd down` پروجیکٹ اور اس کے ریسورس گروپ کو برقرار رکھتا ہے
   اور آپ کے تعینات کردہ کسی بھی ہوسٹ کیے گئے ایجنٹ کو بھی؛ جن کی مزید ضرورت نہ ہو انہیں
   الگ سے حذف کریں (مثلاً Foundry پورٹل میں).
5. اگر آپ نے صرف اس سبق کے لیے ریسورس گروپ بنایا تھا تو اسے حذف کرنے کے لیے
   اس کے بجائے Azure پورٹل استعمال کر سکتے ہیں۔

ملاحظہ کریں [وسائل صاف کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## مسائل کا ازالہ

| علامت | کیا جانچیں |
| --- | --- |
| ایجنٹ غائب سیٹنگ کی خرابی کے ساتھ بند ہو جاتا ہے | کاپی کریں `.env.example` میں `.env` اور ہر قدر پُر کریں۔ |
| ٹول باکس سے HTTP 401 یا 403 | دوبارہ سائن ان کریں `az login`، اور پروجیکٹ میں اپنا کردار جانچیں۔ ملاحظہ کریں [ایجنٹ کو ٹول باکس سے توثیق کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| ایجنٹ شروع ہوتا ہے لیکن اس کے پاس کوئی ٹول نہیں | جانچیں `TOOLBOX_NAME` اور یہ بھی کہ ڈیفالٹ ورژن میں ٹولز موجود ہیں۔ ملاحظہ کریں [کنکشن کے مسائل کا ازالہ کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| منظوری کا کوئی اشارہ ظاہر نہیں ہوتا | ٹول کو نشان زد نہیں کیا گیا `require_approval=always` اس ورژن میں جسے آپ کا ایجنٹ استعمال کرتا ہے۔ ورژن جانچیں یا اسے متعین کریں۔ |
| منظوری کا جواب مسترد ہو جاتا ہے | کالر نے جواب ایک نئی گفتگو میں بھیجا، یا اسٹوریج بند تھی۔ اسے اس کے ساتھ بھیجیں `previous_response_id` اور `store` کو سیٹ نہ کریں `false`. |
| کالر پوچھے بغیر انکار کرتا ہے | ان پٹ انٹرایکٹو نہیں ہے (پائپ کے ذریعے دیا گیا یا CI). کالر کو ٹرمینل میں چلائیں۔ |
| کوئی اور مسئلہ | ملاحظہ کریں [سبق 3.16 کے مسائل کا ازالہ](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) اور [مسائل کا ازالہ کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)۔ سپورٹ کی درخواستوں میں کبھی ٹوکن شامل نہ کریں۔ |

## اپنی سمجھ جانچیں

1. ایک ٹول پر نشان لگا ہے `require_approval=always`۔ غیر منظور شدہ کال کو کیا روکتا ہے؟
   *آپ کا کوڈ: کالر صارف سے پوچھتا ہے اور صرف واضح ہاں کی صورت میں منظوری دیتا ہے۔
   ٹول باکس کا اینڈپوائنٹ کال کو نہیں روکتا.*
2. آپ کا کالر CI میں بغیر ٹرمینل کے چلتا ہے۔ منظوری کی جانچ کو کیا کرنا چاہیے؟
   *کال مسترد کریں.*
3. آپ نے ٹول باکس کا ورژن 3 بنایا، لیکن ایجنٹ اب بھی ورژن 2 استعمال کرتے ہیں۔ کیوں؟
   *ورژن 3 کو ڈیفالٹ کے طور پر فروغ نہیں دیا گیا۔ اسے فروغ دیں، یا ایجنٹس کو اس پر متعین کریں
   ورژن 3 کا ڈویلپر اینڈپوائنٹ.*
4. آپ کو ٹول سرچ کب آن کرنی چاہیے؟ *جب ٹول باکس میں بہت سے ٹول ہوں (Learn
   10–15 سے زیادہ تجویز کرتا ہے).*

## خلاصہ اور اگلا مرحلہ

آپ نے ایک ہوسٹ کیا گیا ایجنٹ چلایا جو اپنے ٹولز Foundry ٹول باکس سے حاصل کرتا ہے، اور آپ نے
اپنے کوڈ میں منظوری کی جانچ شامل کی کیونکہ ٹول باکس اسے نافذ نہیں کرتا
`require_approval`۔ آپ نے یہ بھی دیکھا کہ ورژنز کو کیسے متعین کریں، بڑے ٹول باکسز میں کیسے تلاش کریں،
اور صارف کی جانب سے سائن ان کیسے کریں۔ یاد رکھیں کہ [صفائی کریں](#clean-up-when-you-finish),
پھر واپس جائیں [Advanced Topics کے جائزے پر](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
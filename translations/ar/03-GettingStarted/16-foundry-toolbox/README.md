# ما هو Foundry Toolbox؟

**اختياري – يتطلب السحابة.** هذا الدرس خارج المسار المجاني للمبتدئين.

**المستوى:** متوسط؛ اختياري. **الوقت التقديري:** 15 دقيقة للخطوات
العملية إذا كان لديك صندوق أدوات بالفعل، و30–45 دقيقة بما في ذلك
القراءة. **المتطلبات المسبقة:** [إنشاء عميل](../02-client/README.md),
[فحص خادم وتصحيح أخطائه](../13-mcp-inspector/README.md)، و
[Toolkit مقابل Toolbox مقابل الجسر](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**مسار اختياري:** بعد [فحص خادم وتصحيح أخطائه](../13-mcp-inspector/README.md);
عُد بعد ذلك إلى [مسار التعلّم](../README.md#your-learning-path).

> [!WARNING]
> **يتطلب Azure (موارد مدفوعة).** تحتاج إلى اشتراك Azure، و
> [مشروع Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> مع صندوق أدوات ونموذج منشور. قد تترتب تكاليف على هذه الموارد
> طوال فترة وجودها. تخطَّ هذا الدرس إذا كنت تتبع المسار المجاني للمبتدئين؛
> فلا يعتمد أي شيء لاحق في الدورة عليه.

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنبيه بشأن نقطة النهاية المستضافة:** ينطبق هذا الهدف على التعليمات البرمجية المحلية
والأدوات المساعدة في هذه الدورة، لا على الخدمة المستضافة من Microsoft. لا يؤكد هذا الدرس أي إصدار من MCP تستخدمه نقطة نهاية Foundry Toolbox المستضافة، كما أن الدورة لم
تختبر نقطة النهاية هذه مقابل
ذلك الإصدار. قبل الاعتماد على أي `2026-07-28`سلوك، تحقّق من `2026-07-28`
وثائق Foundry Toolbox
[وإصدار البروتوكول الذي يتفاوض عليه عميلك فعليًا؛ يُظهر](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
البرنامج النصي للخطوة 3
[الإصدار. سجّل تقدّمك في](#step-3-list-tools-with-python) التنظيف عند الانتهاء
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## هذا الدرس يقرأ من صندوق أدوات فقط، ولذلك لا ينشئ موارد. إذا

أنشأت صندوق أدوات أو مشروعًا لهذا الدرس فقط، فاحذفه بعد ذلك كي
تتوقف عن دفع تكاليفه:
امسح رمز الوصول من الصَدَفة

1. انظر (الخطوة 1 [في PowerShell، أو](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` في bash. `unset TOKEN` احذف صندوق الأدوات باستخدام
2. Azure Developer CLI
   [الإصدار 1.25 أو أحدث مع](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` الامتداد `microsoft.foundry` ، أو احذفه)من علامة التبويب Toolboxes في Foundry Toolkit:
   بعد حذف صندوق الأدوات، تتوقف نقطة نهايته عن العمل.

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   إذا أنشأت مجموعة موارد لهذا الدرس فقط، فاحذف مجموعة الموارد
3. في مدخل Azure، أو شغّل
   من مجلد المشروع الذي `azd down` أنشأها.
   يحذف ذلك كل شيء في مجموعة الموارد `azd down` نهائيًا، لذا لا تشغّله على مشروع مشترك أو موجود. راجع
   تنظيف الموارد
   [ما الذي ستتعلمه](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## بحلول نهاية هذا الدرس، ستكون قادرًا على:

شرح ماهية صندوق أدوات Foundry وأنواع الأدوات التي يمكنه جمعها.

- وصف كيفية اتصال الوكلاء بصندوق الأدوات.
- تسجيل الدخول باستخدام Microsoft Entra ID وسرد أدوات صندوق الأدوات باستخدام MCP Inspector
- وعميل MCP للغة Python.
  شرح سبب عدم كفاية
- لإيقاف استدعاء أداة بمفرده. `require_approval=always` Toolkit وToolbox والجسر أشياء مختلفة

## Foundry Toolkit

**هو امتداد لـ VS Code.** Foundry Toolbox **هو نقطة نهاية مُدارة لـ** MCP في مشروع Foundry؛ وهذا ما يتناوله هذا الدرس. أما
جسر MCP
**في** الدرس 5.13 [فهو نمط في الدورة تمرر فيه شيفرتك الخاصة أدوات MCP إلى وكيل. راجع](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
جدول
المقارنة [و](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) مسرد المصطلحات
ما هو صندوق الأدوات؟ [إن](../../00-Introduction/glossary.md#foundry-toolbox).

## صندوق الأدوات

هو مجموعة منتقاة من الأدوات التي يعرضها Foundry عبر [نقطة نهاية واحدة متوافقة مع MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
تنشئه مرة واحدة في مشروع Foundry، ويمكن لأي وكيل أو عميل MCP **لديه صلاحية الوصول اكتشاف أدواته واستخدامها. وتُحفظ بيانات اعتماد كل أداة
في اتصالات المشروع، لا في شيفرة وكيلك.**. ينشئ كل تغيير على صندوق الأدوات
إصدارًا غير قابل للتغيير
يصبح الإصدار الأول

هو الإصدار الافتراضي؛ ويجب ترقية الإصدارات اللاحقة قبل أن **تتمكن الوكلاء من رؤيتها.**. أنواع الأدوات التي يمكن لصندوق الأدوات جمعها
وفقًا إلى `default_version`قائمة الأدوات المدعومة
يمكن لصندوق أدوات واحد الجمع بين:

### خوادم MCP

بما فيها [خوادم MCP المُدارة والمدعومة بمساحات أسماء الموصلات](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
معاينة

- [أدوات OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  أدوات الوكلاء إلى الوكلاء [A2A](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**أدوات**)
- [بحث الويب](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Foundry IQ (Azure AI Search) ، ومفسّر التعليمات البرمجية، والبحث عن الملفات، والمتصفح](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [وأتمتة المتصفح وFabric IQ وWork IQ وأداة التذكير](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- البحث عن الأدوات (الذي يضيف)ومساعدات لصناديق الأدوات الكبيرة
  المهارات
- [معاينة](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  لا يمكن وضع بعض أدوات الوكلاء في صندوق أدوات، ومنها `tool_search` استدعاء الدوال `call_tool` ولا يتوفر كل نوع من الأدوات في كل منطقة أو مع كل نموذج.
- [كيفية اتصال صندوق الأدوات بالوكلاء](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**صندوق الأدوات خادم MCP يتم الوصول إليه عبر Streamable HTTP. يرسل المستدعون**)

رمز حامل Microsoft Entra للنطاق
[نص بديل](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
يرسل الوكيل أو عميل MCP طلبات MCP برمز Entra إلى نقطة نهاية واحدة لصندوق الأدوات. ويمرر صندوق الأدوات كل استدعاء إلى خادم MCP أو أداة OpenAPI أو وكيل A2A أو الأداة المضمنة المطابقة، باستخدام بيانات الاعتماد

## المخزنة في اتصالات المشروع.

طرق الاتصال الشائعة:
الوكلاء المستضافون `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*مع تكاملات Python و.NET التي تديرها Microsoft:* راجع
الوكلاء المستضافين
LangChain
باستخدام

استخدام Foundry Toolbox مع LangChain

- **أي عميل MCP** مثل MCP Inspector أو عميل Python في هذا
  [الدرس، للتحقق من الأدوات التي يعرضها صندوق الأدوات.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (لصندوق الأدوات نمطان لنقاط [النهاية](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **الدور** نقطة النهاية [استخدامها](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **المستهلك**, توصيل الوكلاء؛ وتعرض دائمًا
  المطوّر

اختبار إصدار محدد قبل ترقيته [تبدو على النحو التالي](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| مهمة وكيلك هي الموافقة | يمكن لصندوق الأدوات تحديد أداة على أنها | تتطلب الموافقة. لكن نقطة النهاية |
| --- | --- | --- |
| لا | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | تحظر الاستدعاء `default_version` |
| لتلك الأداة؛ فلا يزال بإمكان الوكيل استدعاؤها دون أن يُطلب الإذن من أي شخص. يجب أن تعرض شيفرة وكيلك اسم الأداة ووسائطها للمستخدم، وتنتظر موافقته، ثم تُجري الاستدعاء. ولا يفرض موجه النظام هذا الإجراء | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | بمفرده. راجع |

`{project_endpoint}` فرض الموافقة على الأدوات
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### إرشادات الموافقة في

إضافة نموذج لغوي كبير إلى عميلك `require_approval=always`والموافقة المُنمّطة في **الدرس 5.13
لا يؤدي سرد الأدوات إلى تشغيلها. لا تسرد الأمثلة في هذا الدرس سوى الأدوات.** `tools/call` قبل أن تبدأ
تحتاج إلى:
مشروع Foundry موجود يتضمن صندوق أدوات بالفعل. لإنشاء واحد، اتبع
إنشاء صندوق أدوات وإدارته
[أو](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
دليل البدء السريع لصندوق الأدوات [دور](../03-llm-client/README.md),
مستخدم Foundry`yes` في المشروع
[المتطلبات المسبقة](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

تسجيل الدخول باستخدام

## Azure CLI

إلى المستأجر الذي يملك المشروع.

- Node.js 26.14.0 LTS لاستخدام MCP Inspector، وPython 3.13 لعميل Python.
  [الحصول على نقطة نهاية صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  استخدم نقطة نهاية [المستهلك. اختر إحدى الطريقتين:](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- في VS Code، حدّد **Foundry Toolkit** في شريط النشاط. ضمن
  ([مواردي](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- وسّع مشروعك، ثم [الأدوات](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  في علامة التبويب `az login` Toolboxes، انسخ القيمة من عمود
- عنوان URL لنقطة النهاية

### أو شغّل

وابنِ عنوان URL وفق نمط المستهلك أعلاه. **خزّنه في متغير بيئة. في PowerShell:** في bash:

- الخطوة 1: سجّل الدخول واحصل على رمز **يحتاج Inspector إلى رمز حامل. احصل على رمز Entra قصير الأجل لـ Foundry،** واحتفظ به في متغير بيئة. لا تضع رمزًا مطلقًا في عنوان URL.
  **PowerShell:**, bash: **تعامل مع الرمز كما تتعامل مع كلمة مرور. لا تطبعه أو تشاركه أو تودعه في مستودع الشيفرة.**. قد تُحفظ الرموز التي تُكتب في سطر الأوامر في سجل الصَدَفة أو قوائم **العمليات، لذا امسح المتغير عند الانتهاء؛**
  راجع **التنظيف** الخطوة 2: سرد الأدوات باستخدام MCP Inspector
- شغّل واجهة سطر الأوامر المثبتة من Inspector على صندوق الأدوات. وهي ترسل `azd ai toolbox show <toolbox-name>` وتطبع النتيجة.
  PowerShell:

bash:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

لكل أداة في النتيجة

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## اسم

و
وصف

و،

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

بالنسبة إلى أدوات صندوق الأدوات، قيمة

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> الموافقة. يحجب Inspector الرؤوس الحساسة عند طباعتها. لمزيد من
> خيارات Inspector، راجع
> فحص خادم وتصحيح أخطائه (الخطوة 3: سرد الأدوات باستخدام Python
> [يسجّل البرنامج النصي](#clean-up-when-you-finish)).

## الدخول باستخدام

الذي يعيد استخدام `tools/list` جلستك. ويتصل بصندوق الأدوات، ويسرد كل
أداة، ويطبع اسم كل أداة وإعداد الموافقة عليها ووصفها. ولا

يستدعي أي أداة ولا يطبع الرمز.

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

من مجلد

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

شغّل: `name`يقرأ البرنامج النصي `description`من البيئة. ويمكنك بدلًا من ذلك نسخ `inputSchema`إلى
ولصق نقطة النهاية هناك؛ ويتجاهل Git `_meta.tool_configuration.require_approval` هذا الملف. إذا كان المتغير مفقودًا، يتوقف البرنامج النصي قبل تسجيل الدخول.
يرسل الجزء الأساسي من البرنامج النصي الرمز في ترويسة ويطلب الأدوات:
يتيح للعميل الرجوع إلى مصافحة الاتصال الأقدم عند [حاجة الخادم إليها. ويطبع البرنامج النصي إصدار البروتوكول الذي تفاوض عليه العميل فعليًا،](../13-mcp-inspector/README.md).

## حتى تتمكن من معرفة الإصدار الذي استخدمه صندوق الأدوات.

مثال على المخرجات [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) للتوضيح فقط؛ ستختلف أسماء أدواتك وإصدارها وأوصافها
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
إذا استُخدمت `az login` من قِبل وكيل، فستحتاج شيفرة الوكيل إلى طلب الإذن من
المستخدم قبل استدعائها.
لغات أخرى

لا توفر Microsoft إلا تكاملات صندوق الأدوات للغتين `16-foundry-toolbox/python` Python و.NET

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

فقط، لذا لا يتضمن هذا `TOOLBOX_ENDPOINT` الدرس أمثلة لـ TypeScript أو Java أو Rust. لاستدعاء صندوق أدوات من
`.env.example` لغة أخرى، ستستخدم عميل MCP Streamable HTTP عاديًا، وتحصل على رمز `.env` Entra خاص بك لـ `.env` وتنفذ عقد وقت تشغيل الوكيل المستضاف بنفسك
استخدام صندوق أدوات مع وكيل مستضاف

من المخطط إعداد عينات للغات أخرى عندما يصبح بالإمكان توضيح ذلك دون

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` شيفرة تسجيل دخول مخصصة.
استكشاف الأخطاء وإصلاحها
العَرَض

ما ينبغي التحقق منه (HTTP 401
انتهت صلاحية الرمز أو استُخدم نطاق غير صحيح. احصل على رمز جديد لـ):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

HTTP 403 `send_email` هناك عمليتا تحقق من الوصول: هويتك عند استدعاء صندوق الأدوات، وصندوق الأدوات عند استدعاء كل أداة لاحقة. تحقّق أولًا من المشروع والإصدار ودورك؛ وراجع
مصادقة صندوق الأدوات

## لا توجد أدوات، أو عددها أقل من المتوقع

تحقق من اسم صندوق الأدوات ومن أن الإصدار الافتراضي يتضمن الأدوات. بالنسبة إلى أدوات MCP أو A2A أو OpenAPI، تحقق من اتصالاتها وأذوناتها. قد تكون الأدوات المضمنة لا تزال قيد الإعداد؛ انتظر بضع ثوانٍ ثم أعد المحاولة. **.** .
.
.
. `https://ai.azure.com/.default`.
.
([.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
.
.

## .

| . | . |
| --- | --- |
| . | . `https://ai.azure.com/.default`. |
| . | . [.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| . | . |
| لا تظهر أدوات الإصدار الجديد | لا تخدم نقطة نهاية المستهلك إلا الإصدار الافتراضي. [رقِّ الإصدار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)، أو اختبره باستخدام نقطة نهاية المطوّر. |
| أي شيء آخر | اتبع [استكشاف الأخطاء وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) و [تشخيص إخفاقات الاكتشاف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). لا تُضمّن الرموز المميّزة في طلبات الدعم مطلقًا. |

## تحقّق من فهمك

1. أي نقطة نهاية MCP مُدارة: Foundry Toolkit أم Foundry Toolbox؟
   *Foundry Toolbox. Foundry Toolkit هو ملحق VS Code.*
2. تم تمييز أداة على أنها `require_approval=always`. هل سيرفض Foundry Toolbox
   `tools/call` طلبًا لم يوافق عليه أحد؟ *لا. يجب أن يطلب رمز الوكيل من المستخدم
   أولًا.*
3. لماذا تُستخدم نقطة نهاية المستهلك في الوكلاء؟ *تخدم دائمًا الإصدار الافتراضي
   ، لذا يمكنك ترقية إصدار جديد دون تغيير رمز الوكيل.*

## الملخص والخطوة التالية

يضع صندوق أدوات Foundry أنواعًا عديدة من الأدوات خلف نقطة نهاية MCP واحدة، بعد تسجيل الدخول
باستخدام Microsoft Entra ID. وقد أدرجت أدواته باستخدام Inspector وPython
من دون تشغيل أيٍّ منها. تذكّر أن [تنظّف الموارد](#clean-up-when-you-finish),
ثم عُد إلى [مسار التعلّم](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
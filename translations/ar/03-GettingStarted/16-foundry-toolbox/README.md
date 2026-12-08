# ما هي Foundry Toolbox؟

**اختياري — يتطلب اتصالًا سحابيًا.** هذا الدرس خارج المسار المجاني للمبتدئين.

**المستوى:** متوسط؛ اختياري. **التقدير الزمني:** 15 دقيقة للخطوات
العملية إذا كان لديك صندوق أدوات بالفعل، و30–45 دقيقة بما في ذلك
القراءة. **المتطلب السابق:** [إنشاء عميل](../02-client/README.md),
[فحص خادم وتصحيح أخطائه](../13-mcp-inspector/README.md)، و
[مجموعة الأدوات مقابل صندوق الأدوات مقابل الجسر](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**المسار الاختياري:** بعد [فحص خادم وتصحيح أخطائه](../13-mcp-inspector/README.md);
ثم عُد إلى [مسار التعلم](../README.md#your-learning-path).

> [!WARNING]
> **يتطلب موارد Azure (مدفوعة).** تحتاج إلى اشتراك Azure و
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> مشروع يحتوي على صندوق أدوات ونموذج منشور. قد تترتب تكاليف على هذه الموارد
> ما دامت موجودة. تخطَّ هذا الدرس إذا كنت تتبع مسار المبتدئين المجاني
> فلا يعتمد أي شيء لاحق في الدورة على هذا الدرس.

<!-- Separate callouts. -->

> يستهدف هذا الدرس [مواصفة MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**تنبيه بشأن نقطة النهاية المستضافة:** ينطبق هذا الهدف على التعليمات البرمجية المحلية لهذه الدورة و
أدواتها، لا على الخدمة المستضافة من Microsoft. لا يؤكد هذا الدرس أي مراجعة من MCP
تستخدمها نقطة نهاية Foundry Toolbox المستضافة، ولم
تختبر الدورة نقطة النهاية هذه مع `2026-07-28`. قبل أن تعتمد على أي `2026-07-28`
سلوك، تحقّق من
[وثائق Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
وإصدار البروتوكول الذي يتفاوض عليه عميلك فعليًا؛
[يطبع البرنامج النصي للخطوة 3](#step-3-list-tools-with-python) . تتبّع التقدم في
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## التنظيف عند الانتهاء

هذا الدرس يقرأ من صندوق أدوات فقط، لذا لا ينشئ موارد. إذا
أنشأت صندوق أدوات أو مشروعًا لهذا الدرس فقط، فاحذفه بعد ذلك كي
تتوقف عن دفع تكاليفه:

1. امسح رمز الوصول من shell الخاص بك (راجع [الخطوة 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` في PowerShell، أو `unset TOKEN` في bash.
2. احذف صندوق الأدوات باستخدام
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` الإصدار 1.25 أو أحدث مع `microsoft.foundry` الامتداد)، أو احذفه
   من علامة تبويب Toolboxes في Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   بعد حذف صندوق الأدوات، تتوقف نقطة نهايته عن العمل.
3. إذا أنشأت مجموعة موارد لهذا الدرس فقط، فاحذف مجموعة الموارد
   من مدخل Azure، أو شغّل `azd down` من مجلد المشروع الذي
   أنشأها. `azd down` يحذف نهائيًا كل شيء في مجموعة الموارد
   لذا لا تشغّله على مشروع مشترك أو موجود. راجع
   [تنظيف الموارد](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## ما ستتعلمه

بنهاية هذا الدرس، ستتمكن من:

- شرح ماهية صندوق أدوات Foundry وأنواع الأدوات التي يمكنه تجميعها.
- وصف كيفية اتصال الوكلاء بصندوق الأدوات.
- تسجيل الدخول باستخدام Microsoft Entra ID وسرد أدوات صندوق الأدوات باستخدام MCP Inspector
  وباستخدام عميل MCP بلغة Python.
- شرح لماذا `require_approval=always` لا يوقف استدعاء الأداة من تلقاء نفسه.

## Toolkit وToolbox والجسر أشياء مختلفة

**Foundry Toolkit** هو امتداد لـ VS Code. **Foundry Toolbox** هي نقطة نهاية مُدارة لـ
MCP في مشروع Foundry؛ وهي موضوع هذا الدرس. أما
**جسر MCP** في [الدرس 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
فهو نمط في الدورة تمرر فيه شيفرتك الخاصة أدوات MCP إلى وكيل. راجع
الـ [جدول المقارنة](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) و
الـ [مسرد المصطلحات](../../00-Introduction/glossary.md#foundry-toolbox).

## ما صندوق الأدوات؟

إن [صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
هو مجموعة منتقاة من الأدوات تعرضها Foundry عبر **نقطة نهاية واحدة متوافقة مع
MCP**. يمكنك إنشاؤه مرة واحدة في مشروع Foundry، ويمكن لأي وكيل أو عميل MCP
لديه حق الوصول اكتشاف أدواته واستخدامها. وتوجد بيانات اعتماد كل أداة
في اتصالات المشروع، لا في شيفرة وكيلك.

كل تغيير على صندوق أدوات ينشئ إصدارًا **غير قابل للتغيير**. يصبح الإصدار الأول
هو `default_version`؛ ويجب ترقية الإصدارات اللاحقة قبل أن تتمكن الوكلاء من
رؤيتها.

### أنواع الأدوات التي يمكن لصندوق الأدوات تجميعها

وفقًا لـ [قائمة الأدوات المدعومة](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
يمكن لصندوق أدوات واحد الجمع بين:

- [خوادم MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  بما فيها [خوادم MCP المُدارة والمدعومة بمساحات أسماء الموصلات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**معاينة**)
- [أدوات OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [أدوات الوكيل إلى الوكيل (A2A) أدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [البحث على الويب](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)، ومفسّر التعليمات البرمجية، والبحث في الملفات، والمتصفح
  وأتمتة المتصفح، وFabric IQ، وWork IQ، وأداة التذكير
- [البحث عن الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  الذي يضيف `tool_search` و `call_tool` أدوات مساعدة لصناديق الأدوات الكبيرة
- [المهارات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**معاينة**)

لا يمكن وضع بعض أدوات الوكلاء في صندوق أدوات، ومنها
[استدعاء الدوال](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
لا يتوفر كل نوع من الأدوات في كل منطقة أو مع كل نموذج.

## كيفية اتصال صندوق الأدوات بالوكلاء

صندوق الأدوات خادم MCP يتم الوصول إليه عبر Streamable HTTP. وترسل الجهات المستدعية
رمز حامل Microsoft Entra للنطاق `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*وصف نصي بديل:* يرسل وكيل أو عميل MCP طلبات MCP باستخدام رمز Entra
إلى نقطة نهاية واحدة لصندوق أدوات. ويمرر صندوق الأدوات كل استدعاء إلى خادم
MCP المطابق، أو أداة OpenAPI، أو وكيل A2A، أو أداة مضمنة، باستخدام بيانات الاعتماد
المخزنة في اتصالات المشروع.

طرق الاتصال الشائعة:

- **الوكلاء المستضافون** باستخدام عمليات التكامل التي تصونها Microsoft
  [لـ Python و.NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (راجع [الوكلاء المستضافين](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** باستخدام [استخدام Foundry Toolbox مع LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **أي عميل MCP**, مثل MCP Inspector أو عميل Python في هذا
  الدرس، للتحقق من الأدوات التي يعرضها صندوق الأدوات.

لصندوق الأدوات نمطان [لنقاط النهاية](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| الدور | نقطة النهاية | الاستخدام |
| --- | --- | --- |
| المستهلك | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | لتوصيل الوكلاء؛ ويقدّم دائمًا `default_version` |
| المطوّر | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | اختبر إصدارًا محددًا قبل ترقيته |

`{project_endpoint}` يبدو بالشكل
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### الموافقة مسؤولية وكيلك

يمكن لصندوق الأدوات تمييز أداة على أنها `require_approval=always`. نقطة النهاية **لا
تمنع** `tools/call` استدعاء تلك الأداة: لا يزال بإمكان الوكيل استدعاؤها دون أن يُطلب الإذن من أحد. يجب أن تعرض شيفرة وكيلك نفسها للمستخدم اسم الأداة و
وسائطها، وتنتظر موافقته، ثم تُجري الاستدعاء. ولا يكفي موجّه النظام وحده
لفرض ذلك. راجع
هذا لا يفرض ذلك. راجع
[فرض الموافقة على الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
إرشادات الموافقة في [إضافة نموذج لغوي كبير إلى عميلك](../03-llm-client/README.md),
والموافقة ذات الأنواع المحددة في`yes` الموافقة في
[الدرس 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

سرد الأدوات لا يشغّلها. الأمثلة في هذا الدرس تسرد الأدوات فقط.

## قبل البدء

تحتاج إلى:

- مشروع Foundry موجود يحتوي بالفعل على صندوق أدوات. لإنشاء واحد، اتبع
  [إنشاء صندوق أدوات وإدارته](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  أو [دليل البدء السريع لصندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- دور **Foundry User** في المشروع
  ([المتطلبات الأساسية](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- تسجيل الدخول إلى [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  باستخدام `az login` إلى المستأجر الذي يملك المشروع.
- الإصدار Node.js 26.14.0 LTS لأداة MCP Inspector، وPython 3.13 لعميل Python.

### الحصول على نقطة نهاية صندوق الأدوات

استخدم نقطة نهاية **المستهلك** . اختر إحدى الطريقتين:

- في VS Code، حدد **Foundry Toolkit** في شريط النشاط. ضمن
  **My Resources**, وسّع مشروعك، ثم **Tools**. في علامة التبويب **Toolboxes**
  انسخ القيمة من عمود **Endpoint URL** .
- أو شغّل `azd ai toolbox show <toolbox-name>` وأنشئ عنوان URL باستخدام
  نمط المستهلك أعلاه.

احفظه في متغير بيئة. في PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

في bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## الخطوة 1: تسجيل الدخول والحصول على رمز مميز

تحتاج Inspector إلى رمز حامل. احصل على رمز Entra قصير العمر لـ Foundry
واحتفظ به في متغير بيئة. لا تضع رمزًا مميزًا في عنوان URL مطلقًا.

في PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

في bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> تعامل مع الرمز المميز كما تتعامل مع كلمة المرور. لا تطبعه أو تشاركه أو تودعه في المستودع.
> قد تظهر الرموز المميزة المكتوبة في سطر الأوامر في سجل الصدفة أو قوائم
> العمليات، لذا امسح المتغير عند الانتهاء (راجع
> [التنظيف](#clean-up-when-you-finish)).

## الخطوة 2: إدراج الأدوات باستخدام MCP Inspector

شغّل واجهة سطر أوامر Inspector ذات الإصدار المثبّت على صندوق الأدوات. ترسل `tools/list` ثم
تطبع النتيجة.

في PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

في bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

لكل أداة في النتيجة الحقل `name`، والحقل `description`، والحقل `inputSchema`،
ولأدوات صندوق الأدوات قيمة `_meta.tool_configuration.require_approval` . تقوم
Inspector بحجب الترويسات الحساسة عند طباعتها. لمزيد من خيارات Inspector،
راجع [فحص خادم وتصحيح أخطائه](../13-mcp-inspector/README.md).

## الخطوة 3: إدراج الأدوات باستخدام Python

يسجّل البرنامج النصي [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) الدخول باستخدام
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
الذي يعيد استخدام جلسة `az login` الخاصة بك. ويتصل بصندوق الأدوات، ويسرد جميع
الأدوات، ويطبع اسم كل أداة وإعداد الموافقة عليها ووصفها. ولا يستدعي
أي أداة أو يطبع الرمز المميز مطلقًا.

من مجلد `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

يقرأ البرنامج النصي `TOOLBOX_ENDPOINT` من البيئة. ويمكنك بدلًا من ذلك نسخ
`.env.example` إلى `.env` ولصق نقطة النهاية هناك؛ يتجاهل `.env` الملف
Git. إذا كان المتغير مفقودًا، يتوقف البرنامج النصي قبل تسجيل الدخول.

يرسل الجزء الأساسي من البرنامج النصي الرمز المميز كترويسة ويطلب الأدوات:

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

`mode="auto"` يتيح للعميل الرجوع إلى مصافحة الاتصال الأقدم عندما
يحتاج إليها الخادم. ويطبع البرنامج النصي إصدار البروتوكول الذي تفاوض عليه
العميل فعليًا، حتى تتمكن من معرفة ما استخدمه صندوق الأدوات.

مثال على المخرجات (للتوضيح فقط؛ ستختلف أسماء الأدوات والإصدار والأوصاف
لديك):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

إذا استخدم وكيل `send_email` ، فسيحتاج رمز الوكيل إلى طلب موافقة
المستخدم قبل استدعائها.

## لغات أخرى

تدعم Microsoft عمليات تكامل صندوق الأدوات مع **Python و.NET** فقط، لذا
لا يتضمن هذا الدرس أمثلة لـ TypeScript أو Java أو Rust. لاستدعاء صندوق أدوات من
لغة أخرى، ستستخدم عميل MCP Streamable HTTP عاديًا، وتحصل على
رمز Entra الخاص بك لـ `https://ai.azure.com/.default`، وتنفذ عقد وقت تشغيل
الوكيل المستضاف بنفسك
([استخدام صندوق أدوات مع وكيل مستضاف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
من المخطط توفير أمثلة للغات أخرى عندما يمكن عرض ذلك دون
رمز مخصص لتسجيل الدخول.

## استكشاف الأخطاء وإصلاحها

| العَرَض | ما يجب التحقق منه |
| --- | --- |
| HTTP 401 | انتهت صلاحية الرمز المميز أو استُخدم نطاق خاطئ. احصل على رمز مميز جديد لـ `https://ai.azure.com/.default`. |
| HTTP 403 | هناك عمليتا تحقق من الوصول: استدعاء هويتك لصندوق الأدوات، واستدعاء صندوق الأدوات لكل أداة تابعة. تحقق أولًا من المشروع والإصدار ودورك؛ راجع [مصادقة صندوق الأدوات](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| لا توجد أدوات، أو عددها أقل من المتوقع | تحقق من اسم صندوق الأدوات ومن أن الإصدار الافتراضي يحتوي على الأدوات. بالنسبة إلى أدوات MCP أو A2A أو OpenAPI، تحقق من اتصالاتها وأذوناتها. قد تكون الأدوات المضمنة لا تزال قيد التجهيز؛ انتظر بضع ثوانٍ ثم أعد المحاولة. |
| لا تظهر أدوات إصدار جديد | تخدم نقطة نهاية المستهلك الإصدار الافتراضي فقط. [رقِّ الإصدار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)، أو اختبره باستخدام نقطة نهاية المطوّر. |
| أي مشكلة أخرى | اتبع [استكشاف الأخطاء وإصلاحها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) و [تشخيص حالات فشل الاكتشاف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). لا تُدرج الرموز المميزة في طلبات الدعم مطلقًا. |

## تحقق من فهمك

1. ما نقطة نهاية MCP المُدارة: Foundry Toolkit أم Foundry Toolbox؟
   *Foundry Toolbox. أما Foundry Toolkit فهو امتداد VS Code.*
2. أداة موسومة بالقيمة `require_approval=always`. هل سيرفض صندوق الأدوات
   `tools/call` الذي لم يوافق عليه أحد؟ *لا. يجب أن يطلب رمز الوكيل موافقة المستخدم
   أولًا.*
3. لماذا نستخدم نقطة نهاية المستهلك في الوكلاء؟ *لأنها تخدم دائمًا
   الإصدار الافتراضي، لذا يمكنك ترقية إصدار جديد دون تغيير رمز الوكيل.*

## الملخص والخطوة التالية

يجمع صندوق أدوات Foundry أنواعًا عديدة من الأدوات خلف نقطة نهاية MCP واحدة، مع تسجيل الدخول
باستخدام Microsoft Entra ID. لقد أدرجت أدواته باستخدام Inspector وPython
دون تشغيل أي منها. تذكر أن [تجري التنظيف](#clean-up-when-you-finish),
ثم عد إلى [مسار التعلم](../README.md#your-learning-path).


---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
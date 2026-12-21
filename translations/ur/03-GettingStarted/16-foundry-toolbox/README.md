# Foundry Toolbox کیا ہے؟

**اختیاری — کلاؤڈ درکار ہے.** یہ سبق مفت ابتدائی ٹریک کا حصہ نہیں ہے۔

**سطح:** درمیانی؛ اختیاری۔ **منصوبہ بندی کا تخمینہ:** کے لیے 15 منٹ
عملی مراحل، اگر آپ کے پاس پہلے سے toolbox موجود ہے؛ پڑھنے سمیت 30–45 منٹ۔
مطالعہ۔ **لازمی پیشگی سبق:** [کلائنٹ بنائیں](../02-client/README.md),
[سرور کا معائنہ اور ڈیبگ کریں](../13-mcp-inspector/README.md)اور
[Toolkit، Toolbox اور bridge میں فرق](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**اختیاری راستہ:** کے بعد [سرور کا معائنہ اور ڈیبگ کریں](../13-mcp-inspector/README.md);
پھر واپس جائیں [سیکھنے کے راستے پر](../README.md#your-learning-path).

> [!WARNING]
> **Azure درکار ہے (معاوضہ طلب وسائل).** آپ کو Azure سبسکرپشن، ایک
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> پروجیکٹ، جس میں toolbox ہو، اور تعینات کردہ ماڈل درکار ہیں۔ یہ وسائل موجود رہنے کے دوران خرچ کا باعث بن سکتے ہیں۔
> اگر آپ مفت ابتدائی ٹریک پر عمل کر رہے ہیں تو یہ سبق چھوڑ دیں؛ کورس میں اس کے بعد آنے والی کسی چیز کا انحصار اس پر نہیں ہے۔
> کورس کا کوئی بعد کا حصہ اس پر منحصر نہیں ہے۔

<!-- Separate callouts. -->

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**میزبانی شدہ endpoint سے متعلق وضاحت:** یہ ہدف اس کورس کے مقامی کوڈ اور
ٹولنگ پر لاگو ہوتا ہے، نہ کہ Microsoft کی میزبانی کردہ سروس پر۔ یہ سبق اس بات کی تصدیق نہیں کرتا کہ میزبانی کردہ Foundry Toolbox endpoint MCP کی کون سی
نظرِ ثانی استعمال کرتا ہے، اور کورس نے اس endpoint کو اس کے خلاف
آزمایا نہیں ہے `2026-07-28`۔ کسی بھی رویے پر `2026-07-28`
بھروسا کرنے سے پہلے،
[Foundry Toolbox کی دستاویزات](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
اور وہ پروٹوکول ورژن دیکھیں جس پر آپ کا کلائنٹ حقیقتاً اتفاق کرتا ہے؛
[Step 3 کا اسکرپٹ](#step-3-list-tools-with-python) اسے دکھاتا ہے۔ پیش رفت یہاں درج کریں
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## مکمل ہونے پر صفائی کریں

یہ سبق صرف toolbox سے ڈیٹا پڑھتا ہے، اس لیے یہ وسائل نہیں بناتا۔ اگر آپ نے اس سبق کے لیے toolbox یا پروجیکٹ بنایا تھا تو بعد میں اسے حذف کر دیں تاکہ
اس کے لیے ادائیگی بند ہو جائے:
رسائی کا ٹوکن اپنے shell سے صاف کریں

1. اپنے shell سے رسائی کا ٹوکن صاف کریں (دیکھیں [Step 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` PowerShell میں، یا `unset TOKEN` bash میں۔
2. toolbox کو حذف کرنے کے لیے
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 یا اس کے بعد کا ورژن، `microsoft.foundry` extension)کے ساتھ استعمال کریں، یا اسے
   Foundry Toolkit کے Toolboxes ٹیب سے حذف کریں:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   toolbox حذف کرنے کے بعد، اس کا endpoint کام کرنا بند کر دیتا ہے۔
3. اگر آپ نے صرف اس سبق کے لیے resource group بنایا تھا تو Azure portal میں اسے حذف کریں، یا
   پروجیکٹ کے فولڈر سے چلائیں `azd down` جس نے اسے
   بنایا تھا۔ `azd down` یہ اس resource group کی ہر چیز کو مستقل طور پر حذف کرتا ہے،
   اس لیے اسے کسی مشترکہ یا موجودہ پروجیکٹ پر نہ چلائیں۔ دیکھیں
   [وسائل صاف کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## آپ کیا سیکھیں گے

اس سبق کے اختتام تک، آپ یہ کر سکیں گے:

- وضاحت کرنا کہ Foundry toolbox کیا ہے اور یہ کن اقسام کے ٹولز کو یکجا کر سکتا ہے۔
- بیان کرنا کہ ایجنٹس toolbox سے کیسے منسلک ہوتے ہیں۔
- Microsoft Entra ID سے سائن ان کرنا اور MCP Inspector
  اور Python MCP کلائنٹ کے ذریعے toolbox کے ٹولز کی فہرست دیکھنا۔
- وضاحت کرنا کہ `require_approval=always` خودبخود کسی ٹول کی کال نہیں روکتا۔

## Toolkit، Toolbox اور bridge الگ الگ چیزیں ہیں

**Foundry Toolkit** VS Code کی ایک extension **Foundry Toolbox** ایک منظم
Foundry پروجیکٹ میں MCP endpoint ہے؛ اسی کا احاطہ یہ سبق کرتا ہے۔
**MCP bridge** میں [سبق 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
کورس کا ایک طریقۂ کار ہے جس میں آپ کا اپنا کوڈ MCP ٹولز کسی ایجنٹ کو فراہم کرتا ہے۔ دیکھیں
یہ [موازنہ جدول](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) اور
لغت [۔](../../00-Introduction/glossary.md#foundry-toolbox).

## toolbox کیا ہے؟

ایک [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ٹولز کا منتخب مجموعہ ہے جسے Foundry **ایک MCP سے مطابقت رکھنے والے
endpoint**. کے ذریعے فراہم کرتا ہے۔ آپ اسے ایک بار Foundry پروجیکٹ میں بناتے ہیں، اور رسائی رکھنے والا کوئی بھی ایجنٹ یا MCP کلائنٹ اس کے ٹولز دریافت کر کے استعمال کر سکتا ہے۔ ہر ٹول کی اسناد
پروجیکٹ کے connections میں محفوظ ہوتی ہیں، آپ کے ایجنٹ کے کوڈ میں نہیں۔
ہر تبدیلی سے toolbox کا ایک ناقابلِ تغیر

ورژن **بنتا ہے۔ پہلا ورژن**. بن جاتا ہے
؛ بعد کے ورژنز کو ایجنٹس کے دیکھنے سے پہلے `default_version`ترقی دے کر فعال
کرنا ضروری ہے۔

### toolbox میں یکجا کیے جا سکنے والے ٹولز کی اقسام

کے مطابق [معاونت یافتہ ٹولز کی فہرست](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
ایک toolbox میں یہ شامل ہو سکتے ہیں:

- [MCP سرورز](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  بشمول [connector namespaces سے چلنے والے منظم MCP سرورز](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**پیش نظارہ**)
- [OpenAPI ٹولز](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ایجنٹ سے ایجنٹ (A2A) ٹولز](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [ویب تلاش](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter، file search، browser
  automation، Fabric IQ، Work IQ اور reminder tool
- [ٹول تلاش](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  جو شامل کرتا ہے `tool_search` اور `call_tool` بڑے toolboxes کے لیے مددگار ٹولز
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**پیش نظارہ**)

ایجنٹ کے کچھ ٹولز toolbox میں شامل نہیں کیے جا سکتے، بشمول
[function calling](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
ہر ٹول کی قسم ہر خطے یا ہر ماڈل کے ساتھ دستیاب نہیں ہوتی۔

## toolbox ایجنٹس سے کیسے منسلک ہوتا ہے

toolbox ایک MCP سرور ہے جس تک Streamable HTTP کے ذریعے رسائی حاصل کی جاتی ہے۔ کال کرنے والے یہ بھیجتے ہیں
Microsoft Entra bearer token، اس scope کے لیے `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*متنی متبادل:* ایک ایجنٹ یا MCP کلائنٹ، Entra
ٹوکن کے ساتھ ایک toolbox endpoint کو MCP درخواستیں بھیجتا ہے۔ toolbox ہر کال کو متعلقہ MCP سرور، OpenAPI ٹول، A2A ایجنٹ یا بلٹ اِن ٹول تک پہنچاتا ہے، اور اس کے لیے
پروجیکٹ کے connections میں محفوظ اسناد استعمال کرتا ہے۔
عام طریقے برائے اتصال:

منسلک ہونے کے عام طریقے:

- **میزبانی شدہ ایجنٹس** Microsoft کی جانب سے برقرار رکھے گئے
  [Python اور .NET انضمام](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (دیکھیں [میزبانی شدہ ایجنٹس](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** کے ساتھ [Foundry Toolbox کو LangChain کے ساتھ استعمال کریں](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **کوئی بھی MCP کلائنٹ**, مثلاً MCP Inspector یا اس
  سبق میں موجود Python کلائنٹ، یہ جانچنے کے لیے کہ toolbox کون سے ٹولز فراہم کرتا ہے۔

toolbox کے دو [endpoint طریقے ہیں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| کردار | Endpoint | استعمال |
| --- | --- | --- |
| صارف | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | ایجنٹس کو منسلک کریں؛ ہمیشہ `default_version` |
| ڈویلپر | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | کسی مخصوص ورژن کو ترقی دے کر فعال کرنے سے پہلے آزمائیں |

`{project_endpoint}` کی صورت کچھ یوں ہوتی ہے
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### منظوری دینا آپ کے ایجنٹ کی ذمہ داری ہے

toolbox کسی ٹول کو `require_approval=always`کے طور پر نشان زد کر سکتا ہے۔ endpoint **اس ٹول کی کال کو
نہیں** `tools/call` روکتا؛ ایجنٹ پھر بھی کسی سے پوچھے بغیر اسے کال کر سکتا ہے۔ آپ کے ایجنٹ کے اپنے کوڈ کو صارف کو ٹول کا نام اور
دلائل دکھانے، ہاں کا انتظار کرنے، اور اس کے بعد ہی کال کرنے کی ضرورت ہے۔ صرف system prompt
اس عمل کو نافذ نہیں کرتا۔ دیکھیں
ٹول کی منظوری نافذ کریں
[میں منظوری سے متعلق رہنمائی](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
اور [اپنے کلائنٹ میں LLM شامل کریں](../03-llm-client/README.md),
اور ٹائپ شدہ`yes` منظوری،
[سبق 5.13 میں](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

ٹولز کی فہرست دیکھنے سے وہ چلتے نہیں۔ اس سبق کی مثالیں صرف ٹولز کی فہرست دکھاتی ہیں۔

## شروع کرنے سے پہلے

آپ کو درکار ہیں:

- ایک موجودہ Foundry پروجیکٹ جس میں پہلے سے toolbox موجود ہو۔ بنانے کے لیے یہ طریقہ اپنائیں
  [toolbox بنائیں اور اس کا انتظام کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  یا [toolbox کی فوری رہنمائی](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- پروجیکٹ پر **Foundry User** کردار
  ([شرائط](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- یہ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  میں سائن ان کردہ ہو `az login` اس tenant میں جس کا پروجیکٹ مالک ہے۔
- MCP Inspector کے لیے Node.js 26.14.0 LTS، اور Python کلائنٹ کے لیے Python 3.13۔

### toolbox کا endpoint حاصل کریں

استعمال کریں **صارف والا** endpoint۔ ان میں سے کوئی ایک طریقہ اپنائیں:

- VS Code میں، منتخب کریں **Foundry Toolkit** Activity Bar میں۔ My Resources کے تحت
  **اپنے پروجیکٹ کو پھیلائیں، پھر**, Tools **منتخب کریں**. Toolboxes **ٹیب پر**
  Endpoint URL **کالم میں موجود قدر نقل کریں۔** یا
- چلائیں `azd ai toolbox show <toolbox-name>` اور اوپر دیے گئے صارف والے طریقے سے URL بنائیں۔
  اسے ایک environment variable میں محفوظ کریں۔ PowerShell میں:

اسے ایک environment variable میں محفوظ کریں۔ PowerShell میں:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

bash میں:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## مرحلہ 1: سائن ان کریں اور ٹوکن حاصل کریں

Inspector کو bearer token درکار ہے۔ Foundry کے لیے مختصر مدت کا Entra ٹوکن حاصل کریں اور
اسے ایک environment variable میں رکھیں۔ ٹوکن کبھی بھی URL میں نہ رکھیں۔

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> ٹوکن کو پاس ورڈ کی طرح محفوظ رکھیں۔ اسے پرنٹ، شیئر یا commit نہ کریں۔
> کمانڈ لائن میں درج کیے گئے ٹوکن shell history یا process
> فہرستوں میں آ سکتے ہیں، اس لیے کام مکمل ہونے پر متغیر صاف کریں (دیکھیں
> [صفائی کریں](#clean-up-when-you-finish)).

## مرحلہ 2: MCP Inspector سے ٹولز کی فہرست دیکھیں

toolbox کے خلاف مقررہ Inspector CLI چلائیں۔ یہ بھیجتا ہے `tools/list` اور
نتیجہ دکھاتا ہے۔

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

نتیجے میں ہر ٹول کے ساتھ `name`، ایک `description`، ایک `inputSchema`اور
toolbox کے ٹولز کے لیے، ایک `_meta.tool_configuration.require_approval` قدر ہوتی ہے۔
Inspector پرنٹ کرتے وقت حساس headers کو چھپا دیتا ہے۔ Inspector کے مزید
اختیارات کے لیے دیکھیں [سرور کا معائنہ اور ڈیبگ کریں](../13-mcp-inspector/README.md).

## مرحلہ 3: Python سے ٹولز کی فہرست دیکھیں

یہ [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) اسکرپٹ سائن ان کرتا ہے
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
جو آپ کے موجودہ `az login` سیشن کو دوبارہ استعمال کرتا ہے۔ یہ toolbox سے منسلک ہوتا ہے، ہر
ٹول کی فہرست دکھاتا ہے، اور ہر ٹول کا نام، منظوری کی ترتیب اور تفصیل پرنٹ کرتا ہے۔ یہ کبھی
کسی ٹول کو کال نہیں کرتا اور نہ ہی ٹوکن پرنٹ کرتا ہے۔

اس `16-foundry-toolbox/python` فولڈر سے:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

اسکرپٹ پڑھتا ہے `TOOLBOX_ENDPOINT` ماحول سے۔ آپ اس کے بجائے نقل کر سکتے ہیں
`.env.example` میں `.env` اور endpoint وہاں چسپاں کر سکتے ہیں؛ `.env` کو نظرانداز کیا جاتا ہے
Git۔ اگر متغیر موجود نہ ہو تو اسکرپٹ سائن ان سے پہلے رک جاتا ہے۔

اسکرپٹ کا بنیادی حصہ ٹوکن کو header کے طور پر بھیجتا ہے اور ٹولز طلب کرتا ہے:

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

`mode="auto"` کلائنٹ کو ضرورت پڑنے پر سرور کے ساتھ پرانا connection handshake استعمال کرنے کا متبادل دیتا ہے۔
اسکرپٹ وہ پروٹوکول ورژن دکھاتا ہے جس پر کلائنٹ نے حقیقتاً اتفاق کیا، تاکہ آپ دیکھ سکیں کہ آپ کے toolbox نے کون سا ورژن استعمال کیا۔
toolbox نے کون سا ورژن استعمال کیا، یہ آپ دیکھ سکتے ہیں۔

مثالی آؤٹ پٹ (صرف وضاحت کے لیے؛ آپ کے ٹولز کے نام، ورژن اور تفصیلات
مختلف ہوں گی):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

اگر `send_email` کو کوئی ایجنٹ استعمال کرتا، تو ایجنٹ کے کوڈ کو
کال کرنے سے پہلے صارف سے پوچھنا پڑتا۔

## دیگر زبانیں

Microsoft toolbox کے انضمام صرف ان کے لیے برقرار رکھتا ہے **Python اور .NET** ، اس لیے اس
سبق میں TypeScript، Java یا Rust کی مثالیں شامل نہیں ہیں۔ کسی دوسری زبان سے toolbox کو کال کرنے کے لیے، آپ کو ایک عام MCP Streamable HTTP کلائنٹ استعمال کرنا ہوگا، اپنا
Entra ٹوکن حاصل کرنا ہوگا
کے لیے، اور میزبانی شدہ ایجنٹ کا `https://ai.azure.com/.default`runtime contract
خود نافذ کرنا ہوگا
([میزبانی شدہ ایجنٹ کے ساتھ toolbox استعمال کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
دوسری زبانوں کے نمونے تب تیار کیے جائیں گے جب انہیں
custom sign-in code کے بغیر دکھانا ممکن ہو۔

## مسائل کا حل

| علامت | کیا جانچیں |
| --- | --- |
| HTTP 401 | ٹوکن کی میعاد ختم ہو چکی ہے یا اس میں غلط scope استعمال ہوا ہے۔ اس کے لیے نیا ٹوکن حاصل کریں `https://ai.azure.com/.default`. |
| HTTP 403 | رسائی کی دو جانچیں ہوتی ہیں: آپ کی شناخت جو toolbox کو کال کرتی ہے، اور toolbox جو ہر downstream ٹول کو کال کرتا ہے۔ پہلے پروجیکٹ، ورژن اور اپنے کردار کی جانچ کریں؛ دیکھیں [Toolbox authentication](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| کوئی ٹول نہیں، یا توقع سے کم ٹولز | toolbox کا نام اور یہ جانچیں کہ default ورژن میں مطلوبہ ٹولز موجود ہیں۔ MCP، A2A یا OpenAPI ٹولز کے لیے ان کے connections اور اجازتوں کی جانچ کریں۔ بلٹ اِن ٹولز کی فراہمی کا عمل ابھی جاری ہو سکتا ہے؛ چند سیکنڈ انتظار کریں اور دوبارہ کوشش کریں۔ |
| نئے ورژن کے ٹولز ظاہر نہیں ہوتے | کنزیومر اینڈ پوائنٹ صرف ڈیفالٹ ورژن فراہم کرتا ہے۔ [ورژن کو پروموٹ کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)، یا ڈویلپر اینڈ پوائنٹ کے ذریعے اس کی جانچ کریں۔ |
| اور کچھ | مزید رہنمائی [مسائل حل کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) اور [دریافت کی ناکامیوں کی تشخیص کریں](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures)مدد کی درخواستوں میں کبھی بھی ٹوکنز شامل نہ کریں۔ |

## اپنی سمجھ بوجھ جانچیں

1. منظم MCP اینڈ پوائنٹ کون سا ہے: Foundry Toolkit یا Foundry Toolbox؟
   *Foundry Toolbox۔ Foundry Toolkit، VS Code ایکسٹینشن ہے.*
2. ایک ٹول کو `require_approval=always`۔ کیا ٹول باکس کسی ایسے
   `tools/call` جسے کسی نے منظور نہیں کیا؟ *نہیں۔ آپ کے ایجنٹ کے کوڈ کو صارف سے پوچھنا چاہیے
   پہلے.*
3. ایجنٹس میں کنزیومر اینڈ پوائنٹ کیوں استعمال کریں؟ *یہ ہمیشہ ڈیفالٹ
   ورژن فراہم کرتا ہے، اس لیے آپ ایجنٹ کے کوڈ میں تبدیلی کیے بغیر نیا ورژن پروموٹ کر سکتے ہیں.*

## خلاصہ اور اگلا قدم

Foundry toolbox کئی اقسام کے ٹولز کو ایک MCP اینڈ پوائنٹ کے پیچھے رکھتا ہے، جس میں سائن ان کیا جاتا ہے
Microsoft Entra ID کے ساتھ۔ آپ نے Inspector اور Python کے ذریعے اس کے ٹولز کی فہرست بنائی
ان میں سے کسی کو چلائے بغیر۔ یاد رکھیں کہ [صفائی کریں](#clean-up-when-you-finish),
پھر واپس جائیں [سیکھنے کے راستے پر](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Foundry Toolbox چیست؟

**اختیاری — نیازمند فضای ابری.** این درس خارج از مسیر رایگان مبتدیان است.

**سطح:** متوسط؛ اختیاری. **برآورد زمان:** ۱۵ دقیقه برای
مراحل عملی، اگر از قبل یک جعبه‌ابزار دارید؛ با احتساب
مطالعه، ۳۰ تا ۴۵ دقیقه. **پیش‌نیاز:** [ایجاد یک کلاینت](../02-client/README.md),
[بازرسی و اشکال‌زدایی یک سرور](../13-mcp-inspector/README.md)و
[Toolkit در برابر Toolbox در برابر bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**مسیر اختیاری:** پس از [بازرسی و اشکال‌زدایی یک سرور](../13-mcp-inspector/README.md);
سپس به [مسیر یادگیری](../README.md#your-learning-path).

> [!WARNING]
> **نیازمند Azure (منابع پولی).** به اشتراک Azure، یک پروژه
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> دارای جعبه‌ابزار و یک مدل مستقرشده نیاز دارید. این منابع تا زمانی که وجود داشته باشند ممکن است هزینه داشته باشند
> اگر مسیر رایگان مبتدیان را دنبال می‌کنید، از این درس بگذرید؛
> هیچ‌یک از درس‌های بعدی دوره به آن وابسته نیست.

<!-- Separate callouts. -->

> این درس بر اساس [مشخصات MCP نسخهٔ ۲۰۲۶-۰۷-۲۸](https://modelcontextprotocol.io/specification/2026-07-28).

**نکته دربارهٔ نقطهٔ پایانی میزبانی‌شده:** این هدف برای کد محلی و ابزارهای این دوره صدق می‌کند،
نه برای سرویس میزبانی‌شدهٔ Microsoft. این درس تأیید نمی‌کند که نقطهٔ پایانی Foundry Toolbox میزبانی‌شده از کدام نسخهٔ MCP
استفاده می‌کند و دوره نیز آن نقطهٔ پایانی را با
آزمایش نکرده است. پیش از اتکا به هرگونه `2026-07-28`، `2026-07-28`
رفتاری،
[مستندات Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
و نسخهٔ پروتکلی را که کلاینت شما واقعاً مذاکره می‌کند بررسی کنید؛ اسکریپت
[مرحلهٔ ۳](#step-3-list-tools-with-python) آن را چاپ می‌کند. پیشرفت را در
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## پس از پایان کار پاک‌سازی کنید

این درس فقط از یک جعبه‌ابزار می‌خواند، بنابراین منبعی ایجاد نمی‌کند. اگر
فقط برای این درس جعبه‌ابزار یا پروژه‌ای ایجاد کرده‌اید، پس از آن حذفش کنید تا
هزینهٔ آن متوقف شود:

1. توکن دسترسی را از پوستهٔ خود پاک کنید (ببینید [مرحلهٔ ۱](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` در PowerShell یا `unset TOKEN` در bash.
2. جعبه‌ابزار را با
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` نسخهٔ ۱٫۲۵ یا بالاتر به‌همراه `microsoft.foundry` افزونه)حذف کنید، یا آن را
   از زبانهٔ Toolboxes در Foundry Toolkit حذف کنید:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   پس از حذف جعبه‌ابزار، نقطهٔ پایانی آن از کار می‌افتد.
3. اگر گروه منابعی را فقط برای این درس ایجاد کرده‌اید، آن را در پورتال Azure حذف کنید، یا از پوشهٔ پروژه‌ای که
   آن را ایجاد کرده است، دستور `azd down` را اجرا کنید.
   این دستور همه‌چیز را در آن گروه منابع `azd down` برای همیشه حذف می‌کند، پس آن را روی پروژه‌ای مشترک یا موجود اجرا نکنید. ببینید
   منابع را پاک‌سازی کنید
   [منابع را پاک‌سازی کنید](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## آنچه یاد خواهید گرفت

در پایان این درس، می‌توانید:

- توضیح دهید Foundry toolbox چیست و چه نوع ابزارهایی را می‌تواند گروه‌بندی کند.
- شرح دهید عامل‌ها چگونه به یک جعبه‌ابزار متصل می‌شوند.
- با Microsoft Entra ID وارد شوید و ابزارهای یک جعبه‌ابزار را با MCP Inspector
  و یک کلاینت MCP پایتون فهرست کنید.
- توضیح دهید چرا `require_approval=always` به‌تنهایی فراخوانی ابزار را متوقف نمی‌کند.

## Toolkit، Toolbox و bridge چیزهای متفاوتی هستند

**Foundry Toolkit** یک افزونهٔ VS Code است. **Foundry Toolbox** یک نقطهٔ پایانی MCP مدیریت‌شده
در یک پروژهٔ Foundry است؛ این همان چیزی است که این درس پوشش می‌دهد. اما
**MCP bridge** در [درس ۵٫۱۳](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
یک الگوی دوره است که در آن کد خودتان ابزارهای MCP را به یک عامل می‌دهد. ببینید
جدول [مقایسه](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) و
واژه‌نامه [را](../../00-Introduction/glossary.md#foundry-toolbox).

## جعبه‌ابزار چیست؟

یک [جعبه‌ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
مجموعه‌ای گزینش‌شده از ابزارهاست که Foundry از طریق **یک نقطهٔ پایانی سازگار با
MCP**. ارائه می‌کند. آن را یک‌بار در پروژهٔ Foundry می‌سازید و هر عامل یا کلاینت MCP
دارای دسترسی می‌تواند ابزارهای آن را پیدا کند و به‌کار ببرد. اعتبارنامه‌های هر ابزار در
اتصال‌های پروژه نگهداری می‌شوند، نه در کد عامل شما.

هر تغییری در جعبه‌ابزار، یک **نسخهٔ تغییرناپذیر**. ایجاد می‌کند. نسخهٔ نخست
به نسخهٔ `default_version`تبدیل می‌شود؛ عامل‌ها نسخه‌های بعدی را فقط پس از ارتقا
می‌بینند.

### انواع ابزارهایی که یک جعبه‌ابزار می‌تواند گروه‌بندی کند

طبق فهرست [ابزارهای پشتیبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
یک جعبه‌ابزار می‌تواند این موارد را ترکیب کند:

- [سرورهای MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  از جمله [سرورهای MCP مدیریت‌شده که با فضاهای نام کانکتور پشتیبانی می‌شوند](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**پیش‌نمایش**)
- [ابزارهای OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [عامل‌به‌عامل (A2A) ابزارها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [جست‌وجوی وب](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search)، مفسر کد، جست‌وجوی فایل، مرورگر
  ، خودکارسازی، Fabric IQ، Work IQ و ابزار یادآوری
- [جست‌وجوی ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  که موارد `tool_search` و `call_tool` کمکی را برای جعبه‌ابزارهای بزرگ اضافه می‌کند
- [مهارت‌ها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**پیش‌نمایش**)

برخی ابزارهای عامل را نمی‌توان در جعبه‌ابزار قرار داد؛ از جمله
[فراخوانی تابع](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
همهٔ انواع ابزارها در همهٔ مناطق یا با همهٔ مدل‌ها در دسترس نیستند.

## نحوهٔ اتصال جعبه‌ابزار به عامل‌ها

جعبه‌ابزار یک سرور MCP است که از طریق Streamable HTTP در دسترس قرار می‌گیرد. فراخواننده‌ها یک
توکن حامل Microsoft Entra برای محدودهٔ دسترسی `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*توصیف متنی:* یک عامل یا کلاینت MCP درخواست‌های MCP را با یک توکن Entra به یک نقطهٔ پایانی جعبه‌ابزار می‌فرستد. جعبه‌ابزار هر فراخوانی را با استفاده از اعتبارنامه‌های
ذخیره‌شده در اتصال‌های پروژه، به سرور MCP، ابزار OpenAPI، عامل A2A یا ابزار داخلی متناظر
هدایت می‌کند.
ذخیره‌شده در اتصال‌های پروژه.

روش‌های رایج اتصال:

- **عامل‌های میزبانی‌شده** با نگه‌داری‌شده توسط Microsoft
  [یکپارچه‌سازی‌های Python و .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (را ببینید [عامل‌های میزبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** با [استفاده از Foundry Toolbox با LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **هر کلاینت MCP،**, مانند MCP Inspector یا کلاینت پایتون در این
  درس، برای بررسی ابزارهایی که جعبه‌ابزار ارائه می‌کند.

یک جعبه‌ابزار دو الگوی [نقطهٔ پایانی](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| نقش | نقطهٔ پایانی | کاربرد |
| --- | --- | --- |
| مصرف‌کننده | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | برای اتصال عامل‌ها؛ همیشه نسخهٔ `default_version` |
| توسعه‌دهنده | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | را برای آزمایش یک نسخهٔ مشخص پیش از ارتقا ارائه می‌کند |

`{project_endpoint}` به این شکل است
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### تأیید بر عهدهٔ عامل شماست

یک جعبه‌ابزار می‌تواند برای یک ابزار، `require_approval=always`را مشخص کند. نقطهٔ پایانی **این تأیید را
الزامی نمی‌کند** `tools/call` ؛ عامل همچنان می‌تواند ابزار را بدون درخواست از کسی فراخوانی کند. کد خود عامل شما باید نام ابزار و
آرگومان‌های آن را به کاربر نشان دهد، منتظر پاسخ مثبت بماند و فقط پس از آن فراخوانی را انجام دهد. تنها یک اعلان سیستمی
این کار را تضمین نمی‌کند. ببینید
راهنمای
[اجرای اجباری تأیید ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
راهنمای تأیید در [افزودن یک LLM به کلاینت](../03-llm-client/README.md),
و تأیید`yes` نوع‌دار در
[درس ۵٫۱۳](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

فهرست‌کردن ابزارها آن‌ها را اجرا نمی‌کند. مثال‌های این درس فقط ابزارها را فهرست می‌کنند.

## پیش از شروع

به این موارد نیاز دارید:

- یک پروژهٔ موجود Foundry که از قبل جعبه‌ابزاری دارد. برای ایجاد جعبه‌ابزار،
  [ایجاد و مدیریت یک جعبه‌ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  یا [راهنمای شروع سریع جعبه‌ابزار](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- را دنبال کنید. نقش **Foundry User** در پروژه
  ([پیش‌نیازها](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ابزار [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  که به `az login` مستأجری که مالک پروژه است وارد شده باشد.
- Node.js 26.14.0 LTS برای MCP Inspector و Python 3.13 برای کلاینت پایتون.

### دریافت نقطهٔ پایانی جعبه‌ابزار

از نقطهٔ پایانی **مصرف‌کننده** استفاده کنید. یکی از این روش‌ها را به‌کار ببرید:

- در VS Code، **Foundry Toolkit** را در نوار فعالیت انتخاب کنید. در بخش
  **My Resources**, پروژهٔ خود را باز کنید و سپس **Tools**. در زبانهٔ **Toolboxes**
  ، مقدار ستون **Endpoint URL** را کپی کنید.
- یا دستور `azd ai toolbox show <toolbox-name>` را اجرا کنید و نشانی اینترنتی را بر اساس الگوی
  مصرف‌کنندهٔ بالا بسازید.

آن را در یک متغیر محیطی ذخیره کنید. در PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

در bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## مرحلهٔ ۱: ورود به سیستم و دریافت توکن

Inspector به یک توکن حامل نیاز دارد. یک توکن کوتاه‌مدت Entra برای Foundry دریافت کنید و
آن را در متغیر محیطی نگه دارید. هرگز توکن را در نشانی اینترنتی قرار ندهید.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> با توکن مانند گذرواژه رفتار کنید. آن را چاپ، هم‌رسانی یا ثبت نکنید.
> توکن‌هایی که در خط فرمان تایپ می‌شوند ممکن است در تاریخچهٔ پوسته یا فهرست فرایندها
> ثبت شوند؛ بنابراین پس از پایان کار، متغیر را پاک کنید (ببینید
> [پاک‌سازی](#clean-up-when-you-finish)).

## مرحلهٔ ۲: فهرست‌کردن ابزارها با MCP Inspector

CLI نسخهٔ ثابت Inspector را روی جعبه‌ابزار اجرا کنید. این ابزار `tools/list` را می‌فرستد و
نتیجه را چاپ می‌کند.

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

هر ابزار در نتیجه دارای یک `name`، یک `description`، یک `inputSchema`و،
برای ابزارهای جعبه‌ابزار، یک مقدار `_meta.tool_configuration.require_approval` است. ابزار
Inspector هنگام چاپ، سرآیندهای حساس را پنهان می‌کند. برای گزینه‌های بیشتر Inspector،
ببینید [بازرسی و اشکال‌زدایی یک سرور](../13-mcp-inspector/README.md).

## مرحلهٔ ۳: فهرست‌کردن ابزارها با Python

اسکریپت [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) با استفاده از
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
وارد سیستم می‌شود که از جلسهٔ شما `az login` استفاده می‌کند. به جعبه‌ابزار متصل می‌شود، همهٔ ابزارها را فهرست می‌کند
و نام، تنظیم تأیید و توضیحات هر ابزار را چاپ می‌کند. هرگز
ابزاری را فراخوانی نمی‌کند و توکن را چاپ نمی‌کند.

از پوشهٔ `16-foundry-toolbox/python` اجرا کنید:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

اسکریپت مقدار `TOOLBOX_ENDPOINT` را از محیط می‌خواند. همچنین می‌توانید
`.env.example` را در `.env` کپی کنید و نقطهٔ پایانی را آنجا بچسبانید؛ `.env` توسط
Git نادیده گرفته می‌شود. اگر متغیر وجود نداشته باشد، اسکریپت پیش از ورود به سیستم متوقف می‌شود.

بخش اصلی اسکریپت، توکن را به‌صورت سرآیند می‌فرستد و ابزارها را درخواست می‌کند:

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

`mode="auto"` به کلاینت امکان می‌دهد هنگام نیاز سرور، به دست‌دهی اتصال قدیمی‌تر برگردد. اسکریپت
نسخهٔ پروتکلی را که کلاینت واقعاً با آن مذاکره کرده چاپ می‌کند؛ بنابراین می‌توانید ببینید جعبه‌ابزار شما از چه نسخه‌ای استفاده کرده است.
نسخهٔ پروتکلی را که کلاینت واقعاً با آن مذاکره کرده چاپ می‌کند؛ بنابراین می‌توانید ببینید جعبه‌ابزار شما از چه نسخه‌ای استفاده کرده است.

خروجی نمونه (صرفاً برای نمایش؛ نام ابزارها، نسخه و توضیحات شما
متفاوت خواهند بود):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

اگر از `send_email` توسط یک عامل استفاده می‌شد، کد عامل باید پیش از فراخوانی آن از
کاربر اجازه می‌گرفت.

## زبان‌های دیگر

Microsoft فقط یکپارچه‌سازی‌های جعبه‌ابزار برای **Python و .NET** را نگه‌داری می‌کند؛ بنابراین این
درس نمونه‌هایی برای TypeScript، Java یا Rust ندارد. برای فراخوانی جعبه‌ابزار از
زبان دیگری، باید از یک کلاینت سادهٔ MCP Streamable HTTP استفاده کنید، توکن
Entra خود را برای `https://ai.azure.com/.default`دریافت کنید و قرارداد زمان‌اجرای
عامل میزبانی‌شده را خودتان پیاده‌سازی کنید
([استفاده از جعبه‌ابزار با یک عامل میزبانی‌شده](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
نمونه‌هایی برای زبان‌های دیگر زمانی برنامه‌ریزی می‌شوند که بتوان این کار را بدون
کد ورود سفارشی نشان داد.

## عیب‌یابی

| نشانه | مواردی که باید بررسی شوند |
| --- | --- |
| HTTP 401 | توکن منقضی شده یا از محدودهٔ نادرستی استفاده کرده است. توکن جدیدی برای `https://ai.azure.com/.default`. |
| HTTP 403 | دو بررسی دسترسی وجود دارد: هویت شما هنگام فراخوانی جعبه‌ابزار و جعبه‌ابزار هنگام فراخوانی هر ابزار پایین‌دستی. ابتدا پروژه، نسخه و نقش خود را بررسی کنید؛ ببینید [احراز هویت Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| هیچ ابزاری نیست یا تعدادشان کمتر از انتظار است | نام جعبه‌ابزار و وجود ابزارها در نسخهٔ پیش‌فرض را بررسی کنید. برای ابزارهای MCP، A2A یا OpenAPI، اتصال‌ها و مجوزهای آن‌ها را بررسی کنید. ممکن است ابزارهای داخلی هنوز در حال آماده‌سازی باشند؛ چند ثانیه صبر کنید و دوباره تلاش کنید. |
| ابزارهای نسخهٔ جدید نمایش داده نمی‌شوند | endpoint مصرف‌کننده فقط نسخهٔ پیش‌فرض را ارائه می‌کند. [نسخه را ارتقا دهید](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default)، یا آن را با endpoint توسعه‌دهنده آزمایش کنید. |
| مورد دیگری | دنبال‌کردن [عیب‌یابی](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) و [تشخیص خطاهای کشف](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). هرگز توکن‌ها را در درخواست‌های پشتیبانی درج نکنید. |

## درک خود را بررسی کنید

1. کدام endpoint مدیریت‌شدهٔ MCP است: Foundry Toolkit یا Foundry Toolbox؟
   *Foundry Toolbox. Foundry Toolkit افزونهٔ VS Code است.*
2. ابزاری با برچسب `require_approval=always`. آیا toolbox از اجرای
   `tools/call` که هیچ‌کس تأیید نکرده است جلوگیری می‌کند؟ *خیر. کد عامل شما باید از کاربر بخواهد
   ابتدا.*
3. چرا در عامل‌ها از endpoint مصرف‌کننده استفاده می‌شود؟ *این endpoint همیشه نسخهٔ پیش‌فرض را ارائه می‌کند
   ، بنابراین می‌توانید نسخهٔ جدیدی را بدون تغییر کد عامل ارتقا دهید.*

## جمع‌بندی و گام بعدی

یک جعبه‌ابزار Foundry انواع مختلفی از ابزارها را پشت یک endpoint MCP قرار می‌دهد؛ پس از ورود به سیستم
با Microsoft Entra ID، ابزارهای آن را با Inspector و Python فهرست کردید
بدون اینکه هیچ‌کدام را اجرا کنید. یادتان باشد که [پاک‌سازی کنید](#clean-up-when-you-finish),
سپس به [مسیر یادگیری](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
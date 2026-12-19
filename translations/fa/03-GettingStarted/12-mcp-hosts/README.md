# راه‌اندازی کلاینت‌های محبوب میزبان MCP

این درس بر اساس [مشخصات MCP نسخهٔ ۲۰۲۶-۰۷-۲۸](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی؛ اختیاری. **زمان تقریبی:** ۴۵ تا ۹۰ دقیقه، بدون احتساب
راه‌اندازی. **پیش‌نیاز:** [اولین سرور شما](../01-first-server/README.md).

**مسیر اختیاری:** از [اولین سرور شما](../01-first-server/README.md);
سپس به [مسیر یادگیری](../README.md#your-learning-path).

> [!NOTE]
> نمونه‌های HTTP در این راهنما از انتقال **Streamable HTTP** استفاده می‌کنند که در نشانی
> سرور، یعنی `/mcp` نقطهٔ پایانی (برای مثال `http://localhost:8080/mcp`)ارائه می‌شود. انتقال
> قدیمی HTTP+SSE (`/sse` نقطهٔ پایانی) در مشخصات MCP منسوخ شد
> `2025-03-26`؛ فقط برای سرورهای قدیمی‌ای از آن استفاده کنید که هنوز مهاجرت نکرده‌اند.
> این `localhost` نمونه‌ها فقط محلی هستند. سرورهای راه‌دور به HTTPS و
> احراز هویت و مجوزدهی مناسب نیاز دارند.

این راهنما نحوهٔ پیکربندی و استفاده از سرورهای MCP را با برنامه‌های محبوب میزبان هوش مصنوعی پوشش می‌دهد
برنامه‌ها. هر میزبان روش پیکربندی مخصوص به خود را دارد. مستندات آن را برای پشتیبانی از
نسخهٔ پروتکل و قابلیت‌های سرور بررسی کنید.

## آنچه یاد خواهید گرفت

یک میزبان و کلاینت‌های MCP آن را شناسایی کنید، اتصال محلی یا HTTP را انتخاب کنید و
مجوزهای موردنیاز سرور را پیش از اتصال بررسی کنید.

## میزبان MCP چیست؟

یک **میزبان MCP** یک برنامهٔ هوش مصنوعی است که برای هر
سروری که به آن متصل می‌شود، یک کلاینت MCP ایجاد می‌کند. میزبان رابطی است که شما استفاده می‌کنید؛ کلاینت‌ها
با سرورها تبادل پیام می‌کنند و سرورها ابزارها و داده‌ها را فراهم می‌کنند.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## پیش‌نیازها

- یک سرور MCP برای اتصال (ببینید [ماژول ۳.۱ - اولین سرور](../01-first-server/README.md))
- برنامهٔ میزبان نصب‌شده روی سیستم شما
- آشنایی مقدماتی با فایل‌های پیکربندی JSON

---

## ۱. Claude Desktop

**Claude Desktop** برنامهٔ رسمی دسکتاپ Anthropic است که به‌صورت بومی از MCP پشتیبانی می‌کند.

### نصب Claude Desktop

1. Claude Desktop را از [claude.ai/download](https://claude.ai/download)
2. آن را نصب کنید و با حساب Anthropic خود وارد شوید

### پیکربندی Claude Desktop

Claude Desktop برای تعریف سرورهای MCP از یک فایل پیکربندی JSON استفاده می‌کند.
مسیرها و نام‌های نمونهٔ سرور در زیر صرفاً جای‌نگهدار هستند؛ آن‌ها را با
فرمان‌های سرورهایی که نصب کرده‌اید جایگزین کنید. هر فرمان را پیش از اجرا بررسی کنید.

**محل فایل پیکربندی:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**نمونهٔ پیکربندی:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### گزینه‌های پیکربندی

| فیلد | توضیحات | نمونه |
|-------|-------------|---------|
| `command` | فایل اجرایی که باید اجرا شود | `"python"`, `"node"`, `"npx"` |
| `args` | آرگومان‌های خط فرمان | `["-m", "my_server"]` |
| `env` | متغیرهای محیطی | `{"API_KEY": "xxx"}` |
| `cwd` | دایرکتوری کاری | `"/path/to/server"` |

> **سرورهای راه‌دور:** `claude_desktop_config.json` سرورهای محلی را با (stdio)
> راه‌اندازی می‌کند. برای اتصال Claude Desktop به یک سرور Streamable HTTP راه‌دور،
> **تنظیمات ← اتصال‌دهنده‌ها ← افزودن اتصال‌دهندهٔ سفارشی** را باز کنید و
> `https://.../mcp` نشانی اینترنتی سرور را وارد کنید. ببینید: [اتصال به سرورهای MCP راه‌دور](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### آزمایش راه‌اندازی

1. فایل پیکربندی را ذخیره کنید
2. Claude Desktop را کاملاً راه‌اندازی مجدد کنید (از برنامه خارج شوید و دوباره آن را باز کنید)
3. یک گفت‌وگوی جدید باز کنید
4. به‌دنبال نماد 🔌 بگردید که نشان‌دهندهٔ سرورهای متصل است
5. از Claude بخواهید از یکی از ابزارهایتان استفاده کند

### عیب‌یابی Claude Desktop

**سرور نمایش داده نمی‌شود:**
- نحو فایل پیکربندی را با یک اعتبارسنج JSON بررسی کنید
- مطمئن شوید مسیر فرمان درست است
- گزارش‌های Claude Desktop را بررسی کنید: راهنما ← نمایش گزارش‌ها

**سرور هنگام راه‌اندازی از کار می‌افتد:**
- ابتدا سرور را به‌صورت دستی در ترمینال آزمایش کنید
- بررسی کنید متغیرهای محیطی به‌درستی تنظیم شده باشند
- مطمئن شوید همهٔ وابستگی‌ها نصب شده‌اند

---

## ۲. VS Code با GitHub Copilot

VS Code از طریق افزونه‌های GitHub Copilot Chat از MCP پشتیبانی می‌کند.

### پیش‌نیازهای VS Code

1. VS Code نسخهٔ 1.99 یا بالاتر نصب شده باشد
2. افزونهٔ GitHub Copilot نصب شده باشد
3. افزونهٔ GitHub Copilot Chat نصب شده باشد

### پیکربندی VS Code

برای یک نشست جدید Copilot، [درس VS Code](../04-vscode/README.md)
را دنبال کنید و از پیکربندی بومی Copilot استفاده کنید. نمونه‌های زیر از قالب قدیمیِ
مدیریت‌شده توسط ویرایشگر برای Local harness منسوخ‌شده استفاده می‌کنند؛ ورودی‌های موجود و واجد شرایط
را می‌توان به Copilot منتقل کرد. برای قالب‌ها و محدودیت‌های متفاوت، [مرجع پیکربندی](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
را ببینید.

**پیکربندی قدیمی فضای کاری** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

از `"type": "http"` برای سرورهایی که از انتقال Streamable HTTP استفاده می‌کنند و `"type": "sse"` فقط برای سرورهایی استفاده کنید که هنوز از انتقال قدیمی HTTP+SSE استفاده می‌کنند.

**پیکربندی قدیمی کاربر:** ورودی‌های کاربرِ مدیریت‌شده توسط ویرایشگر از همان
`servers` قالب استفاده می‌کنند؛ برای مثال:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

ببینید: [استفاده از سرورهای MCP در VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) برای مشاهدهٔ همهٔ گزینه‌ها.

### استفاده از MCP در VS Code

1. یک نشست چت باز کنید و **Copilot** را به‌عنوان هدف نشست انتخاب کنید.
2. در ورودی چت، **پیکربندی ابزارها** را انتخاب کنید تا ابزارهای MCP را ببینید و آن‌ها را فعال یا غیرفعال کنید
3. برای فراخوانی ابزارها از زبان طبیعی استفاده کنید: «با ماشین‌حساب، ۲۵ * ۴۸ را محاسبه کن»

### عیب‌یابی VS Code

**سرورهای MCP بارگیری نمی‌شوند:**
- پنل خروجی ← «MCP» را برای گزارش‌های خطا بررسی کنید
- پنجره را بارگیری مجدد کنید: Ctrl+Shift+P ← «Developer: Reload Window»
- ابتدا مطمئن شوید سرور به‌تنهایی اجرا می‌شود

---

## ۳. Cursor

**Cursor** یک ویرایشگر کدِ متمرکز بر هوش مصنوعی با پشتیبانی داخلی از MCP است.

### نصب Cursor

1. Cursor را از [cursor.com](https://cursor.com)
2. نصب کنید و وارد شوید

### پیکربندی Cursor

Cursor از قالب پیکربندی مشابه Claude Desktop استفاده می‌کند.

**محل فایل پیکربندی:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**نمونهٔ پیکربندی:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

ورودی `github` از سرور رسمی MCP راه‌دور GitHub استفاده می‌کند ([github/github-mcp-server](https://github.com/github/github-mcp-server))؛ بستهٔ قدیمی‌تر `@modelcontextprotocol/server-github` npm بایگانی شده و دیگر نگهداری نمی‌شود. `${env:GITHUB_PAT}` یک توکن دسترسی شخصی GitHub را از محیط شما می‌خواند، بنابراین توکن در فایل ذخیره نمی‌شود.

### استفاده از MCP در Cursor

1. گفت‌وگوی هوش مصنوعی Cursor را باز کنید (Ctrl+L / Cmd+L)
2. ابزارهای MCP به‌طور خودکار در پیشنهادها ظاهر می‌شوند
3. از هوش مصنوعی بخواهید با استفاده از سرورهای متصل، کارهایی را انجام دهد

---

## ۴. Cline

**Cline** یک عامل کدنویسی متن‌باز است که به‌صورت افزونهٔ VS Code، افزونهٔ JetBrains و ابزار خط فرمان اجرا می‌شود. همهٔ آن‌ها از پشتیبانی یکسانی برای MCP برخوردارند. بخش‌های زیر از رابط خط فرمان استفاده می‌کنند.

### نصب Cline

```bash
npm install -g cline
```

### پیکربندی Cline

ابتدا وارد شوید یا یک ارائه‌دهندهٔ مدل پیکربندی کنید:

```bash
cline auth
```

سرورهای MCP را با جادوگر تعاملی اضافه کنید. برای سرور stdio، هر چیزی پس از `--` فرمان و آرگومان‌های آن است؛ سرورهای راه‌دور به یک نوع انتقال و نشانی اینترنتی نیاز دارند:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

برای استفاده از جادوگر، ترمینال تعاملی لازم است (TTY).

### استفاده از Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ببینید: `cline --help` و [cline.bot](https://cline.bot) برای مشاهدهٔ همهٔ گزینه‌ها.

---

## ۵. Windsurf

**Windsurf** یک ویرایشگر کد دیگر مبتنی بر هوش مصنوعی با پشتیبانی از MCP است.

### پیکربندی Windsurf

Windsurf اکنون بخشی از Devin Desktop است و راه‌اندازی MCP آن تغییر کرده است. سرورهای MCP در یک فایل `mcp_config.json` پیکربندی می‌شوند؛ برای یک پروژه، (که در مخزن ثبت شده باشد،) یا برای کاربر شما. محل فایل‌ها و قالب آن‌ها در [مستندات MCP](https://docs.windsurf.com/windsurf/cascade/mcp)شرح داده شده‌اند. این برنامه از انتقال‌های stdio، Streamable HTTP و SSE پشتیبانی می‌کند.

---

## مقایسهٔ انواع انتقال

مستندات فعلی میزبان را برای انتقال‌ها و نسخه‌های پروتکلِ پشتیبانی‌شده
بررسی کنید. MCP دو انتقال استاندارد تعریف می‌کند:

- **stdio** (ورودی استاندارد/و خروجی استاندارد) میزبان را به یک فرایند محلی که اجرا می‌کند متصل می‌کند.
- **Streamable HTTP** می‌تواند به یک سرور محلی یا راه‌دور متصل شود؛ (معمولاً نقطهٔ پایانی
  `/mcp`).

HTTP+SSE قدیمی (`/sse`) منسوخ شده است. بعضی میزبان‌ها هنوز برای سرورهای قدیمی‌تر از آن پشتیبانی می‌کنند،
اما سرورهای جدید باید از Streamable HTTP استفاده کنند.

---

## عیب‌یابی رایج

### سرور راه‌اندازی نمی‌شود

1. **ابتدا سرور را به‌صورت دستی آزمایش کنید:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **مسیر فرمان را بررسی کنید:**
   - در صورت امکان از مسیرهای مطلق استفاده کنید
   - مطمئن شوید فایل اجرایی در PATH قرار دارد

3. **وابستگی‌ها را بررسی کنید:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### سرور متصل می‌شود، اما ابزارها کار نمی‌کنند

1. **گزارش‌های سرور را بررسی کنید** - بیشتر میزبان‌ها گزینه‌های ثبت گزارش دارند
2. **ثبت ابزار را بررسی کنید** - برای آزمایش از MCP Inspector استفاده کنید
3. **مجوزها را بررسی کنید** - بعضی ابزارها به دسترسی به فایل/و شبکه نیاز دارند

### متغیرهای محیطی منتقل نمی‌شوند

- بعضی میزبان‌ها متغیرهای محیطی را پالایش می‌کنند
- از فیلد `env` پیکربندی به‌طور صریح استفاده کنید
- از قراردادن داده‌های حساس در فایل‌های پیکربندی خودداری کنید (از مدیریت اسرار استفاده کنید)

---

## بهترین شیوه‌های امنیتی

1. **هرگز کلیدهای API را** در فایل‌های پیکربندی ثبت نکنید
2. **برای داده‌های حساس از متغیرهای محیطی** استفاده کنید
3. **مجوزهای سرور را محدود کنید** به موارد ضروری
4. **کد سرور را پیش از اعطای دسترسی** به سیستم خود بررسی کنید
5. **از فهرست‌های مجاز** برای دسترسی به فایل‌سیستم و شبکه استفاده کنید

## درک خود را بیازمایید

چرا باید پیش از افزودن سرور به میزبان، آن را بررسی کرد؟ ابزارهای یک سرور ممکن است به
فایل‌ها یا شبکه‌ها با استفاده از مجوزهایی که روی دستگاه شما دارند دسترسی پیدا کنند.

## خلاصه

یک میزبان MCP از طریق یک کلاینت به هر سرور متصل می‌شود. انتقالی را انتخاب کنید که هر دو طرف از آن
پشتیبانی می‌کنند و پیش از اتصال، مجوزهای سرور را بررسی کنید.

---

## گام بعدی

به [مسیر یادگیری](../README.md#your-learning-path)بازگردید. برای مطالب مرتبط،
این موارد را ببینید: [MCP Inspector](../13-mcp-inspector/README.md),
[اولین سرور شما](../01-first-server/README.md)، یا
[موضوعات پیشرفته](../../05-AdvancedTopics/README.md).

---

## منابع بیشتر

- [مستندات MCP برای Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [استفاده از سرورهای MCP در VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [مشخصات MCP - انتقال‌ها](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [مستندات MCP در Cursor](https://cursor.com/docs/context/mcp)
- [فهرست رسمی سرورهای MCP](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
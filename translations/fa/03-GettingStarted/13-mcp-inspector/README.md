# اشکال‌زدایی با MCP Inspector

این درس بر اساس [مشخصات MCP نسخهٔ 2026-07-28 است](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** مبتدی. **زمان تقریبی:** ۳۰ تا ۴۵ دقیقه، بدون احتساب راه‌اندازی.
**پیش‌نیاز:** [اولین سرور شما](../01-first-server/README.md) و
[HTTP جریانی](../06-http-streaming/README.md).

**مسیر یادگیری:** [قبلی: HTTP جریانی](../06-http-streaming/README.md) |
[بعدی: امنیت MCP](../../02-Security/README.md).

> [!NOTE]
> نمونه‌های شبکه در این راهنما از انتقال **HTTP جریانی** استفاده می‌کنند
> (`--transport http`) و از نشانی پایانهٔ سرور `/mcp` استفاده می‌کند. انتقال قدیمی‌تر HTTP+SSE
> انتقال (`/sse` نشانی پایانه) در مشخصات MCP منسوخ شده است `2025-03-26`؛ از آن
> `--transport sse` فقط برای آزمایش سرورهای قدیمی‌ای استفاده کنید که هنوز مهاجرت نکرده‌اند.

ابزار **MCP Inspector** ابزاری ضروری برای اشکال‌زدایی است که به شما امکان می‌دهد بدون نیاز به یک برنامهٔ کامل میزبان هوش مصنوعی، سرورهای MCP خود را به‌صورت تعاملی آزمایش و عیب‌یابی کنید. آن را «Postman برای MCP» در نظر بگیرید؛ این ابزار رابطی بصری برای ارسال درخواست‌ها، مشاهدهٔ پاسخ‌ها و درک رفتار سرور فراهم می‌کند.

## آنچه یاد خواهید گرفت

به سرور با Inspector وصل شوید، ابزارها و پاسخ‌های آن را بررسی کنید و از جزئیات
خطا برای عیب‌یابی یک درخواست استفاده کنید.

## چرا از MCP Inspector استفاده کنیم؟

هنگام ساخت سرورهای MCP، اغلب با این چالش‌ها روبه‌رو می‌شوید:

- **"اصلاً سرور من در حال اجراست?"** - Inspector وضعیت اتصال را نشان می‌دهد
- **"ابزارهایم درست ثبت شده‌اند?"** - Inspector همهٔ ابزارهای در دسترس را فهرست می‌کند
- **"قالب پاسخ چیست?"** - Inspector پاسخ‌های کامل JSON را نمایش می‌دهد
- **"چرا این ابزار کار نمی‌کند?"** - Inspector پیام‌های خطای مفصل را نشان می‌دهد

## پیش‌نیازها

- Node.js 26.14.0 LTS (برای بررسی‌های خط فرمان استفاده می‌شود)
- npm (همراه Node.js ارائه می‌شود)
- یک سرور MCP برای آزمایش (ببینید [ماژول 3.1 - اولین سرور](../01-first-server/README.md))

## نصب

Inspector 2.17.0 تحت تأثیر یک [اطلاعیهٔ امنیتی بالادستی قرار دارد](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
به‌جای آن از نسخهٔ اصلاح‌شدهٔ 2.18.0 استفاده کنید.

برای اجرای این فرمان‌ها، نسخهٔ 2.18.0 باید از طریق رجیستری npm شما در دسترس باشد.
اگر رجیستری نتوانست آن نسخه را پیدا کند، از
[دستورالعمل‌های ساخت از مبدأ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
برای جایگزینی صرفاً خط فرمان استفاده کنید؛ نسخهٔ قدیمی‌تری را جایگزین نکنید.

### گزینهٔ ۱: اجرا با npx (پیشنهادی برای آزمایش سریع)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### گزینهٔ ۲: نصب سراسری

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### گزینهٔ ۳: افزودن به پروژه

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

افزودن به `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## اتصال به سرور

دورهٔ پروتکل را انتخاب کنید **مدرن** در رابط کاربری. فرمان‌های CLI باید شامل
`--protocol-era modern`باشند؛ پیش‌فرض برای یک هدف موقت می‌تواند قدیمی باشد.
جایگزین ساخت از مبدأ در بالا، CLI را پوشش می‌دهد نه رابط وب را.

برای یک نمونهٔ محلی کامل، راهنمای
[اولین سرور TypeScript](../01-first-server/solution/typescript/README.md):
را دنبال کنید؛ آن را نصب و بسازید، سپس از فرمان CLI مربوط به Inspector برای فهرست‌کردن `add`
ابزار استفاده کنید. فرمان‌های زیر از مسیرهای نمونهٔ سرور استفاده می‌کنند؛ آن‌ها را با مسیرهای
سرور خود جایگزین کنید.

### سرورهای stdio (فرایند محلی)

برای سرورهایی که از طریق ورودی استاندارد/و خروجی ارتباط برقرار می‌کنند:

Inspector سرور را با محیطی حداقلی راه‌اندازی می‌کند، بنابراین متغیرهای پوسته
به‌طور خودکار منتقل نمی‌شوند. از `-e` فقط برای مقادیر غیرحساس استفاده کنید.
برای سرورهایی که به اطلاعات ورود نیاز دارند، به‌جای قراردادن اسرار در آرگومان‌ها، از سازوکار امن اطلاعات ورود
متناسب با محیط خود استفاده کنید.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

آرگومان‌های فرمان ممکن است در فهرست فرایندها و تاریخچهٔ پوسته دیده شوند. اطلاعات ورود واقعی را
در خط فرمان قرار ندهید.

### سرورهای HTTP جریانی (شبکه)

برای سرورهایی که به‌صورت سرویس HTTP اجرا می‌شوند:

1. ابتدا سرور خود را راه‌اندازی کنید:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Inspector را اجرا و متصل کنید:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## مروری بر رابط Inspector

نمودار مفهومی زیر یک نشست Inspector را نشان می‌دهد؛ این تصویر
نمای دقیق رابط کاربری فعلی نیست:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## آزمایش ابزارها

### فهرست‌کردن ابزارهای موجود

طرحوارهٔ ورودی پارامترهایی را توصیف می‌کند که یک ابزار می‌پذیرد.

1. روی زبانهٔ **ابزارها** کلیک کنید
2. Inspector به‌طور خودکار فراخوانی می‌کند `tools/list`
3. همهٔ ابزارهای ثبت‌شده را همراه با این موارد خواهید دید:
   - نام ابزار
   - توضیحات
   - طرحوارهٔ ورودی (پارامترها)

### فراخوانی یک ابزار

1. ابزاری را از فهرست انتخاب کنید
2. پارامترهای لازم را در فرم وارد کنید
3. روی **اجرای ابزار**
4. کلیک کنید

**پاسخ را در پنل نتایج مشاهده کنید**

این نتیجه صرفاً نمونه‌ای است؛ متن دقیق به سرور بستگی دارد.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### اشکال‌زدایی خطاهای ابزار

وقتی ابزاری با شکست مواجه می‌شود، Inspector این موارد را نشان می‌دهد:

مورد زیر یک خطای پروتکل نمونه است. برخی خطاهای ابزار در عوض
نتیجهٔ ابزاری شامل `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

کدهای خطای رایج:
| کد | معنا |
|------|---------|
| -32700 | خطای تجزیه (JSON نامعتبر) |
| -32600 | درخواست نامعتبر |
| -32601 | روش پیدا نشد |
| -32602 | پارامترهای نامعتبر |
| -32603 | خطای داخلی |

---

## آزمایش منابع

### فهرست‌کردن منابع

URI یک منبع را مشخص می‌کند؛ نوع MIME آن نوع محتوایی را که
برمی‌گرداند توصیف می‌کند، مانند `application/json`.

1. روی زبانهٔ **منابع** کلیک کنید
2. Inspector فراخوانی می‌کند `resources/list`
3. موارد زیر را خواهید دید:
   - URIهای منابع
   - نام‌ها و توضیحات
   - نوع‌های MIME

### خواندن یک منبع

1. منبعی را انتخاب کنید
2. روی **خواندن منبع**
3. کلیک کنید

**محتوای بازگشتی را مشاهده کنید:** منبع و محتوای سرور شما متفاوت خواهد بود.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## آزمایش اعلان‌ها

### فهرست‌کردن اعلان‌ها

1. روی زبانهٔ **اعلان‌ها** کلیک کنید
2. Inspector فراخوانی می‌کند `prompts/list`
3. قالب‌های اعلان موجود را مشاهده کنید

### گرفتن یک اعلان

1. اعلانی را انتخاب کنید
2. هر آرگومان لازم را وارد کنید
3. روی **گرفتن اعلان**
4. کلیک کنید

---

## تحلیل گزارش پیام‌ها

گزارش پیام‌ها، پیام‌های پروتکل MCP را نشان می‌دهد. `2026-07-28` فاقد
`initialize` دست‌دهی است و لازم نیست در ابتدا درخواستی ارسال شود. هر سرور باید
پیاده‌سازی کند `server/discover`؛ یک کلاینت می‌تواند آن را فراخوانی کند یا می‌تواند ابتدا یک
درخواست معمولی بفرستد، زیرا هر درخواست نسخه و قابلیت‌های خودش را دارد
در `_meta`.

دو رونوشت زیر **نمونه‌هایی از دو ترتیب معتبر هستند**, و نه قاعده‌ای
که Inspector یا هر کلاینت دیگری از آن پیروی کند. آن‌ها خلاصه شده‌اند: برای خوانایی، فرادادهٔ اجباری درخواست و محتوا حذف شده‌اند. از
نمونهٔ کامل HTTP دستی
[برای درخواست‌های خام استفاده کنید](../08-testing/README.md#manual-testing) .

**نمونهٔ الف: این کلاینت ابتدا قابلیت‌ها را کشف می‌کند.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**نمونهٔ ب: این کلاینت از کشف قابلیت‌ها صرف‌نظر می‌کند.** `tools/list` اولین درخواست مدرن
است و با موفقیت انجام می‌شود:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

مرحلهٔ `first-request-without-discovery` در رونوشت مشترک
[سیمی 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) نمونهٔ ب را
با یک سرور واقعی بررسی می‌کند. آن را با
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### مواردی که باید بررسی کنید

- **درخواست/جفت‌های پاسخ**: هر `→` باید پاسخ متناظری داشته باشد `←`
- **پیام‌های خطا**: به‌دنبال `"error"` در پاسخ‌ها باشید
- **زمان‌بندی**: فاصله‌های زمانی زیاد ممکن است نشان‌دهندهٔ مشکلات کارایی باشند
- **نسخهٔ پروتکل**: فیلد `_meta` هر درخواست، نسخه‌ای از `supportedVersions`سرور را اعلام می‌کند؛ نسخهٔ پشتیبانی‌نشده خطا برمی‌گرداند `-32022`

---

## یکپارچه‌سازی با VS Code

می‌توانید Inspector را مستقیماً از VS Code اجرا کنید:

### استفاده از launch.json

نمونهٔ ساخته‌شدهٔ [اولین سرور TypeScript را](../01-first-server/solution/typescript/README.md)
به‌عنوان فضای کاری VS Code باز کنید. پیکربندی‌های زیر از
`build/index.js`آن استفاده می‌کنند؛ ابتدا نمونه را بسازید.

ابتدا یک `MCP_INSPECTOR_API_TOKEN` تصادفی تازه در محیط
مورد استفاده برای راه‌اندازی VS Code تولید کنید. برای نمونه، در پوسته‌ای که Node.js در دسترس است:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

VS Code را از همان محیط راه‌اندازی کنید تا وظایف و پیکربندی اجرا، همان مقدار را به ارث ببرند. این توکن را با دیگران به اشتراک نگذارید.
مقدار را به ارث ببرند. توکن را با دیگران به اشتراک نگذارید.

به `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### استفاده از وظایف

افزودن به `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

وظیفه و مرورگر از توکنی یکسان استفاده می‌کنند که از محیط گرفته شده است. وظیفه، پنجرهٔ مرورگر خود Inspector را غیرفعال می‌کند؛
این گزینه `endsPattern` منتظر پیام آماده‌بودن سرویس وب می‌ماند. توکن و نشانی اینترنتی محلی را خصوصی نگه دارید.
سرویس وب منتظر پیام آماده‌بودن می‌ماند. توکن و نشانی اینترنتی محلی را خصوصی نگه دارید.

---

## سناریوهای رایج اشکال‌زدایی

### سناریو ۱: سرور متصل نمی‌شود

**نشانه‌ها:** Inspector وضعیت «قطع‌شده» را نشان می‌دهد یا در حالت «در حال اتصال...» می‌ماند

**فهرست بررسی:**
1. ✅ آیا فرمان سرور درست است؟
2. ✅ آیا همهٔ وابستگی‌ها نصب شده‌اند؟
3. ✅ آیا مسیر سرور مطلق است یا نسبت به پوشهٔ جاری؟
4. ✅ آیا متغیرهای محیطی لازم تنظیم شده‌اند؟

**مراحل اشکال‌زدایی:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### سناریو ۲: ابزارها نمایش داده نمی‌شوند

**نشانه‌ها:** زبانهٔ ابزارها فهرستی خالی نشان می‌دهد

**علت‌های احتمالی:**
1. ابزارها هنگام راه‌اندازی سرور ثبت نشده‌اند
2. سرور پس از راه‌اندازی از کار افتاده است
3. `tools/list` گرداننده‌ای که آرایهٔ خالی برمی‌گرداند

**مراحل اشکال‌زدایی:**
1. گزارش پیام‌ها را برای پاسخ `tools/list` بررسی کنید
2. به کد ثبت ابزار خود گزارش‌گیری اضافه کنید
3. بررسی کنید که `@mcp.tool()` دکوریتورها وجود دارند (پایتون)

### سناریو ۳: ابزار خطا برمی‌گرداند

**نشانه‌ها:** فراخوانی ابزار پاسخ خطا برمی‌گرداند

**روش عیب‌یابی:**
1. پیام خطا را با دقت بخوانید
2. بررسی کنید که نوع پارامترها با طرحواره مطابقت داشته باشند
3. یک بلوک try/catch با پیام‌های خطای دقیق اضافه کنید
4. گزارش‌های سرور را برای ردپای پشته بررسی کنید

**نمونه‌ای از مدیریت خطای بهبودیافته:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### سناریو ۴: محتوای منبع خالی است

**نشانه‌ها:** منبع برگردانده می‌شود، اما محتوا خالی یا تهی است

**فهرست بررسی:**
1. ✅ مسیر فایل یا URI درست است
2. ✅ سرور اجازهٔ خواندن منبع را دارد
3. ✅ محتوای منبع به‌درستی برگردانده می‌شود

---

## قابلیت‌های پیشرفتهٔ Inspector

### سرآیندهای سفارشی (HTTP و SSE)

این فرمان‌ها از یک توکن نمونه استفاده می‌کنند. از قراردادن اطلاعات ورود واقعی در خط
فرمان خودداری کنید؛ فرایندهای دیگر یا تاریخچهٔ پوسته ممکن است آن‌ها را آشکار کنند.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### ردپای پشته برای خطاهای Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (یا `DEBUG`) باعث می‌شود Inspector هنگام بروز خطا، ردپای کامل پشته را چاپ کند. برای دیدن کاری که سرورتان انجام می‌دهد، خروجی stderr آن را بررسی کنید؛ Inspector این خروجی را در رابط وب و پیام‌ها را در پنل تاریخچه نشان می‌دهد.

### ضبط نشست‌ها

Inspector می‌تواند گزارش پیام‌ها را برای تحلیل بعدی صادر کند:
1. روی **صدور گزارش** در پنل پیام‌ها کلیک کنید
2. فایل JSON را ذخیره کنید
3. پیش از اشتراک‌گذاری، اطلاعات ورود، توکن‌ها، داده‌های شخصی و سایر
   اطلاعات حساس را از گزارش حذف کنید.

---

## بهترین شیوه‌ها

1. **آزمایش را زود و مکرر انجام دهید** - هنگام توسعه از Inspector استفاده کنید، نه فقط هنگام بروز مشکل
2. **ساده شروع کنید** - پیش از فراخوانی‌های پیچیدهٔ ابزار، اتصال پایه را آزمایش کنید
3. **طرحواره را بررسی کنید** - بسیاری از خطاها ناشی از ناهماهنگی نوع پارامترها هستند
4. **پیام‌های خطا را بخوانید** - خطاهای MCP معمولاً گویا هستند
5. **Inspector را باز نگه دارید** - این کار کمک می‌کند هنگام توسعه، مشکلات را زودتر شناسایی کنید

---

## خلاصه

Inspector به شما کمک می‌کند قابلیت‌های سرور را کشف و فراخوانی کنید و
پاسخ‌ها را بررسی کنید. برای نمونه‌های این درس از حالت پروتکل مدرن استفاده کنید.

## درک خود را بررسی کنید

1. Inspector هنگام فهرست‌کردن ابزارها چه چیزی نشان می‌دهد؟
2. آیا موفقیت یک فراخوانی ابزار محلی ثابت می‌کند که استقرار راه‌دور امن است؟

فهرست ابزارها، ابزارهای در دسترس سرور را توصیف می‌کند. فراخوانی موفق به بررسی رفتار
کمک می‌کند، اما امنیت استقرار راه‌دور را اثبات نمی‌کند.

## گام بعدی

به مبحث [امنیت MCP](../../02-Security/README.md)ادامه دهید. سپس مباحث
[احراز هویت ساده](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)و
[امنیت Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
را دنبال کنید. پس از آن، به [آزمایش](../08-testing/README.md) و
[استقرار](../09-deployment/README.md).

---

## بازگردید.

- [مخزن MCP Inspector در GitHub](https://github.com/modelcontextprotocol/inspector)
- [مشخصات MCP - پیام‌های پروتکل](https://modelcontextprotocol.io/specification/2026-07-28/)
- [مشخصات JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
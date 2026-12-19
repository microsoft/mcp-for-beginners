# آزمایش و اشکال‌زدایی

این درس با هدف [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**سطح:** متوسط. **برآورد زمان:** ۴۵ تا ۹۰ دقیقه، بدون احتساب زمان آماده‌سازی.
**پیش‌نیاز:** [Inspector](../13-mcp-inspector/README.md) و مرحلهٔ امنیتی
که در [مسیر یادگیری](../README.md#your-learning-path).

**مسیر یادگیری:**
[قبلی: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[بعدی: استقرار](../09-deployment/README.md).

پیش از شروع آزمایش سرور MCP، مهم است با ابزارهای موجود و بهترین روش‌های اشکال‌زدایی آشنا شوید. آزمایش مؤثر تضمین می‌کند که سرور شما مطابق انتظار عمل کند و کمک می‌کند مشکلات را به‌سرعت شناسایی و برطرف کنید. بخش زیر رویکردهای پیشنهادی برای اعتبارسنجی پیاده‌سازی MCP شما را شرح می‌دهد.

## مرور کلی

این درس توضیح می‌دهد چگونه رویکرد آزمایش مناسب و مؤثرترین ابزار آزمایش را انتخاب کنید.

دروازهٔ بالادستیِ [دروازهٔ بالادستیِ تثبیت‌شده](../../.github/conformance/README.md) اکنون هر دو نقش را آزمایش می‌کند:
اکنون هر دو نقش را آزمایش می‌کند: ۳۷ سناریوی الزامی سرور و ۳۲ سناریوی الزامی کلاینت Python SDK
با کنترل‌های منفی و شواهد ثبت‌شدهٔ سیم. یک
کار سرورِ مبنا‌آگاه که قبول می‌شود، همچنان خطاهای شناخته‌شده‌اش را گزارش می‌کند؛ این به‌معنای عبور پاک از آزمون
انطباق نیست. در دروازهٔ کلاینت خطای مبنا وجود ندارد و استثنای مستندشدهٔ آن برای شبیه‌ساز قدیمی،
شواهد سیمِ ماه ژوئیه نیست.

## اهداف یادگیری

در پایان این درس، قادر خواهید بود:

- رویکردهای گوناگون آزمایش را شرح دهید.
- از ابزارهای مختلف برای آزمایش مؤثر کد خود استفاده کنید.


## آزمایش سرورهای MCP

MCP ابزارهایی برای آزمایش و اشکال‌زدایی سرورهایتان فراهم می‌کند:

- **MCP Inspector**: ابزاری خط فرمان که هم به‌صورت ابزار CLI و هم به‌صورت ابزار بصری قابل اجراست.
- **آزمایش دستی**: می‌توانید از ابزاری مانند curl برای ارسال درخواست‌های وب استفاده کنید، اما هر ابزاری که بتواند HTTP اجرا کند مناسب است.
- **آزمایش واحد**: می‌توانید از چارچوب آزمایشی دلخواهتان برای آزمایش قابلیت‌های سرور و کلاینت استفاده کنید.

### استفاده از MCP Inspector

Inspector با Node.js ساخته شده است. دستور `npx` می‌تواند یک بسته را بارگیری کند
اگر بسته از قبل در دسترس محلی نباشد؛ npm ممکن است بستهٔ بارگیری‌شده را در حافظهٔ نهان نگه دارد.

ابزار [MCP Inspector](https://github.com/modelcontextprotocol/inspector) به شما کمک می‌کند تا:

- **کشف قابلیت‌های سرور**: منابع، ابزارها و اعلان‌های موجود را به‌طور خودکار شناسایی کنید
- **آزمایش اجرای ابزار**: پارامترهای مختلف را امتحان کنید و پاسخ‌ها را بی‌درنگ ببینید
- **مشاهدهٔ فرادادهٔ سرور**: اطلاعات سرور، طرح‌واره‌ها و پیکربندی‌ها را بررسی کنید

پروژهٔ [سرور TypeScript اولیه](../01-first-server/solution/typescript/README.md)
را بسازید و دستور زیر را از پوشهٔ آن اجرا کنید:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

این دستور Inspector و سرور محلی انتخاب‌شده را اجرا می‌کند. پیوند
نمایش‌داده‌شده به رابط وب را دنبال کنید، دورهٔ پروتکل جدید را انتخاب کنید و
برای بررسی ابزارها، منابع و اعلان‌های سرور متصل شوید.

تصویر زیر Inspector 0.10.2 را پیش از اتصال به یک سرور محلی نشان می‌دهد؛
رابط کنونی ممکن است متفاوت باشد.

![نمای قدیمی Inspector از سرور Node با stdio که اتصال ندارد.](../../../../translated_images/fa/connect.141db0b2bd05f096.webp)

همچنین می‌توانید این ابزار را در حالت CLI اجرا کنید؛ در این صورت باید ویژگیِ `--cli` را اضافه کنید. در اینجا نمونه‌ای از اجرای ابزار در حالت «CLI» آمده است که همهٔ ابزارهای سرور را فهرست می‌کند:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

اگر رجیستری npm شما نتوانست Inspector 2.18.0 را پیدا کند، از
[دستورالعمل‌های ساخت از مبدأ](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
به‌عنوان جایگزینِ صرفاً CLI استفاده کنید.

### آزمایش دستی

افزون بر اجرای ابزار Inspector برای آزمایش قابلیت‌های سرور، رویکرد مشابه دیگر اجرای کلاینتی است که بتواند از HTTP استفاده کند؛ برای نمونه، curl.

درخواست‌های HTTP مدرن مستقل از یکدیگرند. هیچ دست‌دهی اولیه یا
شناسهٔ نشست پروتکل وجود ندارد. سرور TypeScript [پایهٔ دارای احراز هویت](../11-simple-auth/code/basic/typescript/README.md)
را با `http://127.0.0.1:8000/mcp`تنظیمِ `MCP_TOKEN` مقداری محرمانه که به‌صورت محلی تولید شده است
در هر دو شِل اجرا کنید. نمونهٔ Bash زیر از curl استفاده می‌کند؛ در PowerShell،
از `curl.exe` و نحو متناظر متغیرهای محیطی استفاده کنید.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

نتایج موفق روی سیم حاوی `resultType: "complete"`هستند. کشف و فهرست‌ها
همچنین فرادادهٔ حافظهٔ نهان مانند `ttlMs` و `cacheScope`را دارند. روش‌های کمکی Inspector و SDK
ممکن است این فیلدها را نرمال‌سازی و حذف کنند: هنگام اعتبارسنجی قرارداد سیم، پاسخ‌های خام را
بررسی کنید. ویرایش‌های پشتیبانی‌نشده خطای
`-32022`برمی‌گردانند. اعتبارنامه‌های ناموجود پاسخ HTTP 401 می‌دهند؛ میزبان‌ها و مبدأهای ردشده
پاسخ 403 می‌دهند. این نمونه یک جریان مستقل GET ارائه نمی‌کند.

از مجموعهٔ پروتکل [خودکار JS/و TS](../tests/javascript/README.md) استفاده کنید تا
این قراردادها را بدون اعتبارنامه‌های ابری، به‌شکلی تکرارپذیر بررسی کنید.

### آزمایش واحد

برای ابزارها و منابع خود آزمون واحد بنویسید تا مطمئن شوید مطابق انتظار کار می‌کنند. در ادامه نمونه‌ای از کد آزمایش آمده است.
پیش‌نیازهای آزمایشی مشترک [را نصب کنید،](../tests/python/README.md),
این نمونه را با نام `test_example.py`ذخیره کنید و آن را در همان محیط اجرا کنید:

```sh
python -m pytest -q test_example.py
```

اجرای موفق، یک آزمون را گزارش می‌کند.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

کد بالا کارهای زیر را انجام می‌دهد:

- از چارچوب pytest استفاده می‌کند که به شما امکان می‌دهد آزمون‌ها را به‌صورت تابع ایجاد کنید و از دستورهای assert استفاده کنید.
- یک سرور MCP با یک ابزارِ `add` ایجاد می‌کند.
- از دستور `assert` برای بررسی برآورده‌شدن شرایطی مشخص استفاده می‌کند.

برای نمونه‌های بیشتر، به [آزمون‌های متدهای فهرست‌سازی Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

مراجعه کنید. با داشتن فایل بالا، می‌توانید سرور خود را آزمایش کنید تا از ایجاد درست قابلیت‌ها مطمئن شوید.

همهٔ SDKهای اصلی بخش‌های آزمایشی مشابهی دارند؛ بنابراین می‌توانید آن‌ها را با محیط زمان اجرای انتخابی خود سازگار کنید.

### سه ابزار، سه پرسش

نتیجهٔ موفق با یک ابزار، به پرسش ابزار دیگری پاسخ نمی‌دهد:

| شواهد | به چه پرسشی پاسخ می‌دهد | چه چیزی را ثابت نمی‌کند |
| --- | --- | --- |
| یک فراخوانی موفق در Inspector 2.18.0 | آیا این کلاینت می‌تواند به این سرور وصل شود و یک‌بار نتیجه بگیرد؟ | کدام بازبینی پروتکل اجرا شده یا سرور با ورودی نامعتبر چگونه رفتار می‌کند |
| بازیابی یک بسته | آیا نسخهٔ تثبیت‌شدهٔ SDK نصب شد؟ | اینکه کد از API مدرن استفاده می‌کند یا مذاکره انجام می‌دهد `2026-07-28` |
| عبور از یک سناریوی انطباق بالادستی | آیا سرور یکی از الزامات مشخصات را برآورده می‌کند؟ | درستی ابزارهای شما یا موفقیت سناریوهایی را که اجرا نکرده‌اید |

این مخزن در CI یک دروازهٔ انطباق بالادستیِ تثبیت‌شده اجرا می‌کند. راهنمای
[دروازهٔ انطباق](../../.github/conformance/README.md) نسخهٔ دقیق
بسته، شناسهٔ ثبت و سناریوها را مشخص می‌کند و سروری عمداً خراب را نیز در بر دارد
که باید باعث شکست کار شود. از آن به‌عنوان الگویی برای CI خود استفاده کنید: مجموعهٔ آزمون را تثبیت کنید، سناریوهای اجراشده را ثبت کنید و یک نمونهٔ آزمایشی منفی نگه دارید.
و یک نمونهٔ آزمایشی منفی نگه دارید.

## درک خود را بررسی کنید

چرا باید آرگومان نامعتبر یک ابزار را آزمایش کرد؟ این کار بررسی می‌کند که ورودی نامعتبر خطا ایجاد می‌کند،
نه اینکه به‌اشتباه نتیجه‌ای موفق تلقی شود.

## خلاصه

برای بررسی تعاملی از Inspector، برای جزئیات سیم از HTTP خام و
برای بررسی‌های تکرارپذیر از آزمون‌های خودکار استفاده کنید.

## نمونه‌ها 

- [ماشین‌حساب Java](../samples/java/calculator/README.md)
- [ماشین‌حساب .NET](../samples/csharp/README.md)
- [ماشین‌حساب JavaScript](../samples/javascript/README.md)
- [ماشین‌حساب TypeScript](../samples/typescript/README.md)
- [ماشین‌حساب Python](../samples/python/README.md)

## منابع تکمیلی

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## گام بعدی

- بعدی: [استقرار](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
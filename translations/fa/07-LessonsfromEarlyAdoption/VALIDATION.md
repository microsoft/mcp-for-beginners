# شواهد اعتبارسنجی ماژول 07

**بررسی‌شده:** 2026-12-03. **دامنه:** منبع انگلیسی و Python محلی جدید
نمونه در `07-LessonsfromEarlyAdoption` فقط. این گزارش
ماژول‌های دیگر، نسخه‌های ترجمه‌شده، سرورهای خارجی یا استقرارهای عملیاتی را تأیید نمی‌کند.

## نتیجه

سرور و کلاینت جایگزین Python با بسته رسمی
`mcp==2.3.0` اجرا می‌شوند. **هر ۹ آزمون یکپارچه‌سازی با موفقیت گذشتند** پس از بازیابی
وابستگی‌های مستقیم تثبیت‌شده در محیطی تازه. این آزمون‌ها فرایندهای واقعی زیر
stdio و درخواست‌های خام جدید را آزمایش می‌کنند، نه یک SDK شبیه‌سازی‌شده را.

سه سناریوی کسب‌وکار صرفاً برای نمونه هستند. نتایج مشتریان و اطمینان‌بخشی‌های انطباق که پیش‌تر ادعا شده بودند،
با شواهد موجود در مقاله‌ها پشتیبانی نمی‌شدند و حذف شده‌اند. پیامدهای واقعی مشتریان
همچنان **تأییدنشده‌اند**.

## شواهد مربوط به یافته‌ها و جایگزین‌ها

پیوندهای منبع اصلی در زیر به نسخه مبنای بررسی‌شده
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ثابت شده‌اند، نه به شاخه‌ای که دائماً تغییر می‌کند.

| یافته | شواهد اصلی | راهکار و شواهد |
| --- | --- | --- |
| 07-01: پذیرندگان و پیامدهای عددیِ بدون منبع | [ادعای نتیجه](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) کاهش ۳۰٪ هزینه و بهبود ۴۵٪ سازگاری را مطرح می‌کند؛ [ادعای نتیجه مالی](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) استقرار ۴۰٪ سریع‌تر را مطرح می‌کند. هیچ پژوهش، انتساب به مشتری، مجموعه‌داده یا روش اندازه‌گیری همراه این ارقام نیست. | **تأییدنشده**, این‌ها نتایج اندازه‌گیری‌شده نیستند. [README.md](README.md) اکنون سناریوهای ساختگی را مشخص می‌کند، درس‌های حوزه‌ای آن‌ها را حفظ می‌کند و توضیح می‌دهد که چگونه می‌توان پیامدها را اندازه‌گیری کرد. هیچ رقم جایگزینی برای عملکرد ادعا نمی‌شود. |
| 07-02: قطعه کد Python نمونه‌ای اجرایی با SDK رسمی نیست | [درون‌ریزی‌ها و گرداننده‌های اصلی](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) از `modelcontextprotocol.create_server`, `ServerConfig`استفاده می‌کنند و گرداننده‌های برنامه در آن‌ها تعریف نشده‌اند. در محیط پاک SDK رسمی، `find_spec("modelcontextprotocol")` با موفقیت `None`; `mcp.server.mcpserver.MCPServer` درون‌ریزی شد. | با این موارد جایگزین شد: [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) و [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)که بر پایه [نمونه ثبت رسمی](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)و آزمون‌های واقعی stdio هستند. |
| 07-03: قطعه مربوط به سلامت و ادعای انطباق، مبنای اجرایی ندارند | [قطعه اصلی C# کد](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) از `MCPHostClient`, `EncryptionLevel.Medical`و `HIPAACompliantAuthProvider` بدون پیاده‌سازی پروژه یا بسته/استفاده می‌کند، و سپس ادعای انطباق کامل با HIPAA را مطرح می‌کند. | با یک ابزار اجراشده برای ارجاع سلامتِ مصنوعی جایگزین شد. سودمندی بالینی و انطباق همچنان **تأییدنشده‌اند**; هیچ ارزیابی بالینی یا حقوقی انجام نشد. ادعا نمی‌شود که قطعه حذف‌شده کامپایل شده بود. |
| 07-04: قطعه مالی فاقد پیاده‌سازی اجرایی است | [قطعه اصلی Java](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) به `org.mcp`, `SOCCompliantAccessControl`و فراهم‌کننده‌های مختص برنامه ارجاع می‌دهد، بدون آنکه منبع یا فهرست ساخت ارائه کند. | با محاسبات اعشاری محدودشده روی MCP جایگزین شد. آزمون‌ها نتیجه‌ای معلوم، احتمال صفر/و یک، بازیابی، حداکثر میزان در معرض ریسک، گردکردن نیم‌سنت و ورودی نامعتبر را پوشش می‌دهند. کامپایل Java قطعه قدیمی **تأییدنشده است**; زیرا پروژه کامل Java در این ماژول وجود نداشت. |
| 07-05: نمونه‌های بازسازی‌شده Playwright و Azure، پیاده‌سازی‌های اجراییِ منتشرکنندگان نیستند | [کد اصلی مرورگر](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) از `createServer` استفاده می‌کند `modelcontextprotocol`; [بخش Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) میزبانی مدیریت‌شده و یک منبع سفارشی را `mcp.microsoft.com/v1` بدون پیاده‌سازی ارائه می‌کند. | با پیوند به منابع منتشرکنندگان و تعیین مرزهای مشخص آزمایش جایگزین شد. منبع [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) بسته واقعی آن را مشخص می‌کند. منبع [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) ابزارهای سرویس را از میزبانی راه‌دور متمایز می‌کند. هیچ‌یک از پیاده‌سازی‌های خارجی اجرا نشدند. |
| 07-06: دستورالعمل‌های راه‌اندازی شامل بسته‌های ناسازگار و راهنمای قدیمی میزبان هستند | [راهنمای اصلی فروشنده](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) پیکربندی VS Code را به `settings.json`هدایت می‌کند؛ خط‌های 278، 319 و 338 نیز نام بسته‌های قدیمی MarkItDown، Playwright و Dev Box را در خود دارند. | [راهنمای بازبینی‌شده](microsoft-mcp-servers.md) به راهنمای فعلی میزبان و شواهد ثابت‌شده از منتشرکنندگان پیوند می‌دهد. شناسه‌های صحیحِ مستندشده عبارت‌اند از Python `markitdown-mcp`، npm `@playwright/mcp`و مورد فهرست‌شده در دایرکتوری `@microsoft/devbox-mcp`. نصب همچنان **تأییدنشده است**; دستورهای یک‌کلیکیِ بدون نسخه ثابت حذف شدند، نه اینکه بی‌سروصدا جایگزین شوند. |
| 07-07: دستور قدیمی Foundry راهنمای سرویس فعلی نیست | [راه‌اندازی اصلی Foundry](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) پیاده‌سازی آزمایشی مبتنی بر Git را نصب می‌کند. | اطلاعیه [منتشرکننده](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) صریحاً این اطلاعات را قدیمی می‌داند و خوانندگان را به پیش‌نمایش راه‌دور هدایت می‌کند. راهنما اکنون این تمایز را حفظ می‌کند. در دسترس بودن پیش‌نمایش و پشتیبانی پروتکل همچنان **تأییدنشده‌اند**. |
| 07-08: شرح سرورهای خارجی درباره سازگاری و پیامدها اغراق می‌کند | [نمای کلی اصلی](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) بدون اندازه‌گیری، از تأثیر در دنیای واقعی سخن می‌گوید؛ [روایت موردی مرورگر](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) ادعا می‌کند آزمون تولیدشده در نخستین اجرا با موفقیت گذشت، بی‌آنکه مصنوعی اجرایی ارائه شود. | اکنون برای هر یکپارچه‌سازی خارجی، مرز مشخصی برای **تأییدنشده** بودن پروتکل/و اجرا تعیین شده است. شرح منابع، نتیجه‌های کشف، گواهی‌های امنیتی یا شواهد بهره‌وریِ اندازه‌گیری‌شده نیستند. انتسابِ دسترس‌ناپذیر به وبلاگ SQL و روایت‌های پشتیبانی‌نشده حذف شدند. |

این یافته‌ها مربوط به مستندات و بازتولیدپذیری نمونه‌ها هستند. این گزارش
اطلاعات خصوصی آسیب‌پذیری را منتشر نمی‌کند و مدعی انجام ارزیابی جامع
امنیتی نیست.

## منابع و بررسی نسخه‌ها

نشانی [آخرین مشخصات](https://modelcontextprotocol.io/specification/latest)
در این بررسی به `2026-07-28.md` هدایت شد. گزارش تغییرات نسخه‌دار
[نسخه‌دار](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
درخواست‌های بدون حالت، کشف، فراداده نتایج، فیلدهای کش و تغییرات کد خطا را تعریف می‌کند که در آزمون‌ها به کار رفته‌اند.
کد خطا را تعریف می‌کند که در آزمون‌ها به کار رفته‌اند.

برچسب رسمی SDK پایتون `v2.3.0` از طریق API مرجع Git در GitHub
به کامیت `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
بسته نصب‌شده نسخه `2.3.0`را گزارش کرد. پیوندهای منابع ثبت، اعلان،
کشف و پذیرش در [README نمونه](samples/python/README.md).
داده‌های ثابت حوزه‌ای و فرمول، کد آموزشیِ اصلی هستند.

شرح قابلیت‌های خارجی با این منابع منتشرکنندگان بررسی شد:

| مخزن منتشرکننده | بازبینی‌شده در نسخه | منبع |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [دایرکتوری](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) و [README مربوط به Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README مربوط به MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [اطلاعیه منسوخ‌شدن](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

شرح‌های Dev Box، SQL و Microsoft 365 Agents Toolkit به
دایرکتوری Microsoft نسبت داده شده‌اند، نه به بررسی پیاده‌سازی‌هایشان.
ادعا نمی‌شود که هیچ‌یک از ده یکپارچه‌سازی خارجی اجرا شده باشد.

## بازاجرای بررسی‌های محلی

از ریشه مخزن در PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

در اجرای ثبت‌شده، محیط مجازی به فضای
ذخیره‌سازیِ آرتیفکت نشست منتقل شد، نه اینکه در مخزن ثبت شود. دستورها از
مسیر مطلق Python در آن محیط استفاده کردند؛ نسخه دارای مسیر نسبی در بالا
معادل گردش‌کار مشارکت‌کننده است.

| بررسی | نتیجه مشاهده‌شده |
| --- | --- |
| زمان‌اجرای | Windows x64، CPython `3.13.17` |
| بازیابی وابستگی‌ها در محیط تازه | کد خروج 0؛ `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | کد خروج 0؛ `No broken requirements found.` |
| کامپایل Python | کد خروج 0 |
| Pytest | کد خروج 0؛ `9 passed` |
| کلاینت مستندشده | کد خروج 0؛ فیلدهای مشاهده‌شده در زیر |
| بررسی سبک Markdown | کد خروج 0؛ رابط خط فرمان `0.24.2`، موتور `0.42.2` |

فیلدهای مشاهده‌شده کلاینت (گزیده، نه خروجی کامل):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

آزمون‌های [یکپارچه‌سازی](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) موارد زیر را اثبات می‌کنند:

- کشف واقعی از سرور با غیرفعال بودن کش، و سپس بررسی‌های نوع‌دارِ
  قابلیت‌ها، ابزارها، منابع و اعلان‌ها.
- هر دو موضوع پشتیبانی و نشانگرهای بازبینی انسانی، داده ثابت سلامت،
  و `"12.00"` نتیجه زیان مورد انتظار.
- پنج مورد مرزی مالی، از جمله کران‌های زیان صفر/و کامل، حداکثر
  میزان در معرض ریسک و رفتار گردکردن به نیم‌بالا در نیم‌سنت.
- خطاهای صریح برای/آرگومان‌های ناموجودِ داده ثابت و چهارده ورودی مالی نامعتبر،
  از جمله مقادیر غیرمتناهی، منفی، خارج از محدوده،
  با دقت بیش‌ازحد، نوع نادرست، نمادگذاری علمی و نویسه خط جدید پایانی.
- پاسخ JSON-RPC برای منبع ناموجود `-32602`.
- کلاینت مستندشده به‌طور کامل، در فرایندی جداگانه.
- کشف و فهرست‌گیری خام stdio **بدون مقداردهی اولیه**, فیلدهای الزامی نتیجه
  و کش، فراداده هویت سرور و نسخه پشتیبانی‌نشده `-32022`.

درخواست‌های خام مستقل از سریال‌سازی کلاینت سطح‌بالا هستند.
این آزمون جامع انطباق با پروتکل نیست.

## بررسی مستقل با رابط خط فرمان Inspector

در 2026-12-03، رابط خط فرمان رسمی Inspector نسخه `2.17.0` را گزارش کرد و
با موفقیت ابزارهای سرور جدید را در حالت **مدرن** فهرست کرد و فراخواند.
تأیید شد که نسخه فقط‌خواندنیِ منبع در
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js نسخه `v26.14.0`را گزارش کرد. این شاهدی برای همان **رابط خط فرمانِ ساخته‌شده از منبع است،**,
نه بسته npm منتشرشده، رابط کاربری مرورگر یا ممیزی درخت Inspector.

هر دو فراخوانی با کد خروج صفر پایان یافتند. `tools/list` سه ابزار برگرداند:
`lookup_support_article`, `get_training_case`و `estimate_demo_expected_loss`.
فراخوانی `estimate_demo_expected_loss` برگرداند `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`و `formula_version="demo-el-v1"`.

دستورهای زیر از همان محیط Python بالا استفاده می‌کنند. مقدار `$node` را برابر با
فایل اجرایی Node، `$inspector` برابر با
`clients\cli\build\index.js`ساخت منبع، و `$artifacts` برابر با یک
دایرکتوری موقت خصوصیِ موجود که شامل `inspector-client.json` است، تنظیم کنید `{}`پیکربندی و وضعیت در
همان دایرکتوری موقت باقی می‌مانند، نه در پیکربندی Inspector کاربر دیگری.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` ورودی‌های اعشاری را به‌شکل رشته حفظ می‌کند، به‌جای آنکه به
تبدیل کلید/به مقدار تکیه کند. هر دستور فرایند سرور stdio مخصوص به خود را اجرا می‌کند.
اجرای ثبت‌شده، فایل‌های کامل JSON نتایج و فایل‌های متناظر
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`و
`module07-inspector-loss.stderr.log` را در فضای ذخیره‌سازی آرتیفکت نشست نگه داشت. نتایج تجزیه‌شده برای وجود دقیقاً سه ابزار و یک
نتیجه مصنوعیِ موفق و
زیان مورد انتظار برابر با `"12.00"`.

این مورد برای سرور محلی فقط شواهدی از کارکرد میان‌کلاینتی اضافه می‌کند. این کار
یکپارچه‌سازی‌های خارجی، HTTP، گردش‌کارهای رابط کاربری یا انطباق کامل با پروتکل را تأیید نمی‌کند.

## محدودیت‌ها و اعتبارسنجی مستمر

**تأییدنشده:** انتقال HTTP و سرآیندها، احراز هویت OAuth راه‌دور/و استقرار ابری
، گردش‌کارهای مرورگر، یکپارچه‌سازی‌های EHR/و پایگاه داده، فراخوانی‌های فراهم‌کننده،
اثربخشی بالینی، اعتبار مدل ریسک، انطباق، نسخه‌های سرورهای خارجی،
اجرا روی سیستم‌عامل‌های غیر ویندوزی و نسخه‌های زمان‌اجرا به‌جز CPython
`3.13.17`. هیچ‌یک در آزمون‌های محلی داده ثابت لازم نبود یا آزمایش نشد.

وابستگی‌ها نسخه‌های مستقیمِ ثابت‌شده‌اند، نه یک فایل قفل کاملِ گذرا.
در دسترس بودن آتی بسته‌ها و بازیابی‌های پاکِ آینده به شواهد تازه نیاز دارند.
موفقیت این بررسی‌ها، تازگی یا ایمنی در آینده را اثبات نمی‌کند.

قرارداد اعتبارسنجی شامل `requirements-test.txt`، دستور pytest
بالا و دستور کلاینت مستندشده است. این قرارداد به
مسئول هماهنگ‌کننده CI ریشه ارائه شد؛ این تغییرِ صرفاً مربوط به ماژول، گردش‌کارهای ریشه را ویرایش نمی‌کند
و ادعا نمی‌کند که آن گردش‌کارها اجرا شده‌اند.

تغییرات انگلیسی که به ترجمه مجدد خودکارِ معمول نیاز دارند:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`و
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
هیچ فایلی در مسیر `translations/` یا `translated_images/` تغییر نکرد.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
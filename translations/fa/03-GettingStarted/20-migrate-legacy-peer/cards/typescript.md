# راهنمای مهاجرت TypeScript

> این درس برای [مشخصات MCP در 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

از این راهنما برای انتقال سرور و کلاینت MCP مبتنی بر TypeScript از
`@modelcontextprotocol/sdk` بسته (2025-11-25 و نسخه‌های پیش از آن) به
بسته‌های ماژولار (2026-07-28)استفاده کنید. نام هر API در اینجا با
[برچسب v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
از کد منبع SDK بررسی شده است.

> [!IMPORTANT]
> مرحلهٔ ۵ با Node.js 26.14.0 و Python 3.13.14 اجرا شد (2026-12-04).
> قطعه‌کدهای دیگر جداگانه اجرا نشدند. نام‌های API و رفتار نقل‌شدهٔ آن‌ها
> از کد منبع برچسب‌خورده و مستندات پیوندشده در هر بخش گرفته شده‌اند.

دو راهنمای رسمی عبارت‌اند از:

- [ارتقا از v1.x به v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  تغییر بسته‌ها.
- [پشتیبانی از بازنگری 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  تغییر پروتکل. شماره‌خط‌های زیر، مگر آنکه خلافش ذکر شود، به همین فایل اشاره دارند.

## مرحلهٔ ۱: از یکپارچهٔ v1 خارج شوید

در v1 همه‌چیز در `@modelcontextprotocol/sdk`ارائه می‌شد. در v2 تفکیک شده است:

| بسته | نسخه | آنچه از آن وارد می‌کنید |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio در زیرمسیر `./stdio` قرار دارد: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio در زیرمسیر `./stdio` قرار دارد: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ثابت‌ها. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. نسخه‌بندی آداپتور Node توالی جداگانه‌ای دارد. |

codemod را در ریشهٔ بسته اجرا کنید، نه در `./src`، چون بازنویسی‌های دیگری هم انجام می‌دهد:
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod بیشتر تغییرنام‌ها را انجام می‌دهد. مواردی که متوجهشان می‌شوید:

- **واردکردن‌های Stdio به یک زیرمسیر منتقل می‌شوند**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` تبدیل می‌شود به
  `@modelcontextprotocol/client/stdio`.
- **تابع چندآرگومانی `server.tool()` حذف شده است**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). از `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` اکنون `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9، L33-35)استفاده کنید. خطاهای محلی `SdkError`هستند و خطاهای HTTP
  `SdkHttpError` با یک نوع مشخص `.status`.

## مرحلهٔ ۲: ارتقا به‌تنهایی همچنان از 2025-11-25 استفاده می‌کند

تغییر بسته‌ها سیم ارتباطی را عوض نمی‌کند. راهنمای ارتقا در گام ۷ این را می‌گوید
(`SKILL.md` L38-44): سروری که همچنان فراخوانی می‌کند
`server.connect(new StdioServerTransport())` فقط به کلاینت‌های مربوط به دورهٔ 2025 سرویس می‌دهد و
«کلاینتی که روی 2026-07-28 ثابت شده باشد نمی‌تواند به آن وصل شود». در سمت کلاینت،
«به‌طور پیش‌فرض `Client.connect()` همان `initialize` دست‌دهی
v1.x را، بایت‌به‌بایت، انجام می‌دهد» (L43-44).

پس کلاینت پیش‌فرضی که دستی ساخته شده باشد همچنان یک کلاینت قدیمی است:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## مرحلهٔ ۳: در کلاینت فعالش کنید

اضافه کنید `versionNegotiation` به گزینه‌های کلاینت (L47-58؛
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` در `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
و `getNegotiatedProtocolVersion()` در `client.ts` L1397 و L1386 قرار دارند.

| `mode` | رفتار در برابر همتای صرفاً 2025 |
| --- | --- |
| نبودن یا `'legacy'` (پیش‌فرض) | بدون کاوش. `initialize`، مانند v1. |
| `'auto'` | کاوش می‌کند `server/discover`، سپس به `initialize`. `getProtocolEra()` برمی‌گردد `'legacy'`. |
| `{ pin: '2026-07-28' }` | بدون بازگشت. `connect()` با `SdkError(EraNegotiationFailed)` (رد می‌کند؛ «در حالت تثبیت‌شده بازگشتی وجود ندارد» در `versionNegotiation.ts` L528-530). |

ردیف تثبیت‌شده، قانون «تنزل خاموش باعث شکست می‌شود» در این آزمایش است که در SDK تعبیه شده.

### چه چیزی را `'auto'` به‌عنوان نشانهٔ دوره در نظر می‌گیرد

سیاست کاوش راهنما (L68-89) با قواعد مشخصات برای
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
و
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
سازگار است و در زمینهٔ احراز هویت از Python SDK 2.3.0 سخت‌گیرانه‌تر عمل می‌کند:

- **احراز هویت هرگز دوره را تعیین نمی‌کند.** «یک HTTP `401` یا `403` رد کاوش
  هرگز نشانهٔ دوره نیست». `connect()` با یک `SdkHttpError` رد می‌کند که کد آن
  `ClientHttpAuthentication` یا `ClientHttpForbidden`است و به حالت جایگزین برنمی‌گردد
  (L75-82). در کد منبع، کاوش آن را به‌عنوان `'auth-required'`
  (`versionNegotiation.ts` L410).
- **خطای 5xx هم نشانهٔ دوره نیست.** با
  `SdkHttpError(EraNegotiationFailed)` (رد می‌کند).
- **L82-83.** مهلت‌های زمانی به انتقال‌دهنده بستگی دارند `timeoutMs`
  در stdio، نرسیدن پاسخی در مدت
  `SdkError(RequestTimeout)` (به‌معنای قدیمی بودن است، بنابراین کلاینت به حالت جایگزین برمی‌گردد. در HTTP، با). `timeoutMs` رد می‌کند
  `versionNegotiation.ts` L83-87
- **در.** L53 آمده است. `StdioClientTransport`کاوش stdio در یک فرایند همزاد اجرا می‌شود
  در
  ، `server/discover` (SDK از یک فرایند دومِ کوتاه‌عمر کاوش می‌کند. فرایند خود نشست شما)هرگز
  را نمی‌بیند `initialize`L91-98
  . دلیل ذکرشده در راهنما این است: سرورهای rmcp با هر درخواستی که پیش از
  برسد خارج می‌شوند. بنابراین یک `getProtocolEra()`.

ضبط سیمی TypeScript از بازگشت به حالت جایگزین، کاوش را مثل ردگیری Python این آزمایش نشان نمی‌دهد. فرایند همزاد را ضبط کنید یا بررسی کنید `'auto'`راهنما همچنین می‌گوید چه کسانی نباید به‌طور پیش‌فرض از
استفاده کنند: CLIهایی که برای هر فراخوانی فرایند جدید می‌سازند (و ابزارهای اشکال‌زدایی، چون کاوش رونوشت‌های ضبط‌شده را تغییر می‌دهد).

## L118-123

مرحلهٔ ۴: در سرور از هر دو دوره پشتیبانی کنید `McpServer` سروری که بر پایهٔ

**ساخته شده باشد تغییر نمی‌کند؛ نقطهٔ ورود آن تغییر می‌کند..** Stdio `await server.connect(new StdioServerTransport())` جایگزین کنید
`serveStdio(() => buildServer())` با `@modelcontextprotocol/server/stdio`
(از)L197-213 `{ legacy: 'reject' }` . برای ردکردن اتصال‌هایی که از دورهٔ 2025 هستند،
را ارسال کنید. گزینهٔ `legacy?: 'serve' | 'reject'` به‌صورت
`packages/server/src/server/serveStdio.ts` تعریف شده است `serveStdio` در L98، و

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**در L375 قرار دارد..** HTTP `createMcpHandler(factory)` از `@modelcontextprotocol/server`
(استفاده کنید `createMcpHandler.ts` از L138-155؛)L682 `legacy: 'stateless'`
. پیش‌فرض آن `'reject'` به درخواست‌های دورهٔ 2025 بدون نشست سرویس می‌دهد و
(`createMcpHandler.ts` آن‌ها را رد می‌کند)L168 `toNodeHandler(handler)`
. در Node، آن را یک‌بار با `@modelcontextprotocol/node` (بپیچید `packages/middleware/node/src/toNodeHandler.ts`
از)L176؛
`isLegacyRequest(request)` L129 `{ legacy: 'reject' }` . اگر سرور HTTP نسخهٔ v1 شما نشست‌دار است، ترافیک 2025 را با
(در جلوی یک).

مدیریت‌گر
[L157-174](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
به آن هدایت کنید `serveStdio(buildServer)` (`server.ts` نمونهٔ رسمی دو‌دوره‌ای خود SDK) هر دو را نشان می‌دهد:
`createMcpHandler(buildServer)` (`server.ts` L47)و
L50 `mode: 'legacy'` ، با کلاینتی که `mode: 'auto'` (`client.ts` یک‌بار با).

## و یک‌بار با

L24-43 [وصل می‌شود](../../17-stateless-core/solution/typescript/README.md)
مرحلهٔ ۵: رونوشت مشترک را اجرا کنید `serveStdio(..., { legacy: 'reject' })` راهکار TypeScript برای درس هستهٔ بدون حالت
`createMcpHandler(..., { legacy: 'reject' })` از قبل از
و
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

با بسته‌های تثبیت‌شده روی 2.4.0 استفاده می‌کند `Ran 1 test` و آداپتور Node روی 2.1.2 است. از Node.js 26.14.0 و Python 3.13.17 استفاده کنید. از `OK`. `npm test` انتظار داشته باشید
و `test_protocol.py`این رونوشت را پس از `npm test`خود درس اجرا کند
، و نمونه‌های CI اجرا شوند
[. آزمون](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)رونوشت مشترک
سیمی را دوباره اجرا می‌کند

### همان رونوشت که

همهٔ زبان‌های دیگر هم دوباره اجرا می‌کنند.
**مشکل شناخته‌شده: بررسی‌های stdio در SDK 2.4.0 نسخه را فقط هنگام بازکردن بررسی می‌کنند** مشخصات می‌گوید اگر سرور نسخهٔ درخواستی را پیاده‌سازی نکند، `UnsupportedProtocolVersionError`باید
با
([پاسخ دهد و اینکه «سرور](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

هر درخواست را مستقل از درخواست‌های دیگر می‌پذیرد یا رد می‌کند» `serveStdio` مذاکرهٔ نسخهٔ پروتکل
در SDK 2.4.0، `server/discover`فقط پیام‌های آغازین را طبقه‌بندی می‌کند. پس از
نخستین درخواست مدرن که
نیست، اتصال تثبیت می‌شود `unsupported-version` و درخواست‌های بعدی بدون بررسی نسخه مستقیماً به سرور می‌رسند. گام `tools/list` رونوشت
`2026-07-28`این را آشکار کرد: پس از `tools/list` در `1900-01-01` ، یک
که ادعا می‌کرد `-32022`به‌جای

نتیجه‌ای برگرداند `VersionCheckedStdio`
. مدیریت‌گر HTTP تحت‌تأثیر قرار نمی‌گیرد، چون هر درخواست را بررسی می‌کند. `serveStdio`درس با یک `transport` انتقال‌دهندهٔ کوچک این مشکل را دور می‌زند
که از طریق گزینهٔ `-32022` ارسال می‌شود
`supported` در `requested` . این انتقال‌دهنده
به هر درخواستی که نسخه‌ای پشتیبانی‌نشده را ادعا کند با **پاسخ می‌دهد و مقادیر:** و
را عبور می‌دهد؛ هر چیز دیگری را نیز عبور می‌دهد. وقتی نسخه‌ای از SDK منتشر شد که همهٔ درخواست‌های stdio را بررسی می‌کند،
آن را حذف کنید.

## تأییدنشده است

که آیا نسخهٔ بعدی SDK این مشکل را برطرف می‌کند. از طرف این [دوره](../solution/typescript/README.md) هیچ مشکلی در بالادست ثبت نشده است.
`@modelcontextprotocol/client` مرحلهٔ ۶: تمرین همتای قدیمی را اجرا کنید
راهکار
TypeScript برای همتای قدیمی
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

، 2.4.0 را در برابر همان همتاهای Python ثابت‌شده‌ای اجرا می‌کند که راهکار Python استفاده می‌کند و همهٔ پیام‌های روی سیم را ضبط می‌کند. از Node.js `tests 30` 26.14.0 و Python 3.10 یا بالاتر استفاده کنید. از `pass 30`انتظار داشته باشید
`'auto'` و `initialize`
. آزمون‌ها جدول حالت در مرحلهٔ ۳ را تأیید می‌کنند: `{ pin: '2026-07-28' }` در برابر یک همتای 2026-07-28 مدرن می‌ماند، برای هر پاسخ کاوش قدیمی به
`EraNegotiationFailed` برمی‌گردد و `initialize`با
رد می‌کند

- **پیش از.** . آن‌ها این جزئیات را هم مشاهده کردند که در نکته‌های مرحلهٔ ۳ توضیح داده نشده‌اند:
  `StdioClientTransport`کاوش همزاد، دوره را از ردگیری خودتان پنهان می‌کند `server/discover`با
  ، ردگیری نشست هیچ `2026-07-28` ندارد، بنابراین
  `StdioClientTransport` نمی‌تواند وجود آن را ثابت کند. زیرکلاسی خالی از
  در فرایند خود نشست کاوش می‌کند و می‌توانید آن را ضبط کنید.
- **403 ممکن است به‌شکل `InsufficientScopeError`.** بروز کند
  `SdkHttpError(ClientHttpForbidden)`یک 403 ساده،
  `error="insufficient_scope"` می‌دهد؛ اما یک 403 همراه با
  `InsufficientScopeError`و بدون فراهم‌کنندهٔ OAuth، `SdkError`می‌دهد که یک خطای «غیرقابل‌پشتیبانی» نیست. هیچ‌کدام چیزی ارسال نمی‌کنند.
  `initialize`.
- **در stdio، خطای مجوز هنگام probe واقعاً یک دوره را انتخاب می‌کند.** اگر
  probe با `-32010`, `'auto'` آن را قدیمی تلقی می‌کند و می‌فرستد `initialize`.
  از حالت pin استفاده کنید، یا خودتان از fallback صرف‌نظر کنید؛ همان‌طور که راه‌حلِ
  `refusePermissionFallback()` همین کار را می‌کند. این محافظت رویهٔ این آزمایشگاه است، نه
  قاعده‌ای در مشخصات.
- **اعتبارسنجی خروجی به `listTools()` ابتدا.** `callTool()` رد می‌کند
  محتوای ساختاریافته‌ای که طرح‌وارهٔ ابزارِ `outputSchema`را نقض می‌کند، در هر دو دوره، اما
  فقط وقتی که مورد قبلی `listTools()` طرحواره را ذخیره کرده باشد.

بازگشت به [نمای کلی درس](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
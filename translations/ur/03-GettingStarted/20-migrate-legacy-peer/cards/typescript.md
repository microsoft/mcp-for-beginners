# TypeScript منتقلی کارڈ

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

اس کارڈ کی مدد سے TypeScript MCP سرور اور کلائنٹ کو v1
`@modelcontextprotocol/sdk` پیکیج (2025-11-25 اور اس سے پہلے کے ورژنز) سے v2.4.0 کے
ماڈیولر پیکیجز (2026-07-28)میں منتقل کریں۔ یہاں ہر API نام کی جانچ SDK سورس کے
[v2.4.0 ٹیگ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
کے مطابق کی گئی ہے۔

> [!IMPORTANT]
> مرحلہ 5 کو Node.js 26.14.0 اور Python 3.13.14 کے ساتھ چلایا گیا (2026-12-04)۔
> دیگر ٹکڑوں کو الگ سے نہیں چلایا گیا۔ ان کے API نام اور نقل کردہ رویے
> ہر حصے میں منسلک ٹیگ شدہ سورس اور دستاویزات سے لیے گئے ہیں۔

دو سرکاری رہنما یہ ہیں:

- [v1.x سے v2 میں اپ گریڈ](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  پیکیج کی منتقلی۔
- [2026-07-28 کی نظرثانی کو سپورٹ کرنا](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  پروٹوکول کی منتقلی۔ ذیل میں لائن نمبرز اسی فائل کے ہیں، جب تک کہ کچھ اور نہ بتایا گیا ہو۔

## مرحلہ 1: v1 کے یک سنگی پیکیج سے نکلیں

v1 میں سب کچھ شامل تھا `@modelcontextprotocol/sdk`۔ v2 اسے تقسیم کرتا ہے:

| پیکیج | ورژن | اس سے کیا امپورٹ کرتے ہیں |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`۔ Stdio اس `./stdio` سب پاتھ پر ہے: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`۔ Stdio اس `./stdio` سب پاتھ پر ہے: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` کانسٹنٹس۔ |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`۔ Node اڈاپٹر کا اپنا ورژن سلسلہ ہے۔ |

کوڈ موڈ کو پیکیج کی جڑ میں چلائیں، `./src`میں نہیں، کیونکہ یہ
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

کوڈ موڈ زیادہ تر ناموں کی تبدیلی سنبھال لیتا ہے۔ جن تبدیلیوں پر آپ کی نظر پڑے گی:

- **Stdio امپورٹس سب پاتھ پر منتقل ہو جاتی ہیں**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` بن جاتا ہے
  `@modelcontextprotocol/client/stdio`.
- **متغیر تعدادِ آرگیومنٹس والا `server.tool()` ہٹا دیا گیا ہے**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)۔ استعمال کریں `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` اب ہے `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35)۔ مقامی ناکامیاں `SdkError`ہیں، اور HTTP ناکامیاں
  `SdkHttpError` ایک متعین نوع کے ساتھ `.status`.

## مرحلہ 2: صرف اپ گریڈ سے اب بھی 2025-11-25 ہی بولتا ہے

پیکیجز منتقل کرنے سے وائر پروٹوکول نہیں بدلتا۔ اپ گریڈ رہنما کے مرحلہ 7 میں یہی کہا گیا ہے
(`SKILL.md` L38-44): ایسا سرور جو اب بھی کال کرتا ہے
`server.connect(new StdioServerTransport())` صرف 2025 کے کلائنٹس کو سروس دیتا ہے، اور
”2026-07-28 پر مقید کلائنٹ اس سے منسلک نہیں ہو سکتا“۔ کلائنٹ کی طرف،
”بطورِ طے شدہ `Client.connect()` وہی 2025 والا `initialize` ہینڈشیک انجام دیتا ہے
جو v1.x کرتا ہے، بائٹ بہ بائٹ“ (L43-44).

لہٰذا ہاتھ سے بنایا گیا طے شدہ کلائنٹ اب بھی پرانا کلائنٹ ہے:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## مرحلہ 3: کلائنٹ پر آپٹ اِن کریں

شامل کریں `versionNegotiation` کلائنٹ کے اختیارات میں (L47-58؛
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

`VersionNegotiationMode` ہے `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
اور `getNegotiatedProtocolVersion()` یہاں ہیں `client.ts` L1397 اور L1386۔

| `mode` | 2025 تک محدود دوسرے فریق کے ساتھ کیا ہوتا ہے |
| --- | --- |
| غائب یا `'legacy'` (طے شدہ) | کوئی پروب نہیں۔ `initialize`، جیسا کہ v1 میں۔ |
| `'auto'` | پروب کرتا ہے `server/discover`، پھر اس پر واپس جاتا ہے `initialize`. `getProtocolEra()` واپس کرتا ہے `'legacy'`. |
| `{ pin: '2026-07-28' }` | کوئی متبادل راستہ نہیں۔ `connect()` اس کے ساتھ مسترد کرتا ہے `SdkError(EraNegotiationFailed)` (L57-58؛ ”پن موڈ میں کوئی متبادل راستہ نہیں“ یہاں `versionNegotiation.ts` L528-530). |

پن والی قطار اس لیب کا ”خاموشی سے پرانے ورژن پر تنزلی ناکام ہوتی ہے“ کا اصول ہے، جو SDK میں شامل ہے۔

### کس چیز `'auto'` کو عہد کا ثبوت سمجھتا ہے

رہنما کی پروب پالیسی (L68-89) spec کے
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
اور
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
کے پسماندہ مطابقت کے اصولوں سے مطابقت رکھتی ہے، اور تصدیق کے معاملے میں Python SDK 2.3.0 سے زیادہ سخت ہے:

- **تصدیق کبھی عہد منتخب نہیں کرتی.** ”ایک HTTP `401` یا `403` پروب کو مسترد کرنا
  کبھی عہد کا ثبوت نہیں ہوتا“۔ `connect()` اس کے ساتھ مسترد کرتا ہے `SdkHttpError` جس کا کوڈ ہے
  `ClientHttpAuthentication` یا `ClientHttpForbidden`، اور متبادل راستہ اختیار نہیں کرتا
  (L75-82)۔ سورس میں پروب اسے اس زمرے میں رکھتا ہے `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx بھی عہد کا ثبوت نہیں ہے.** اس کے ساتھ مسترد کرتا ہے
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **ٹائم آؤٹس ٹرانسپورٹ پر منحصر ہیں.** stdio پر، اگر `timeoutMs`
  تک کوئی جواب نہ آئے تو اسے پرانا ورژن سمجھا جاتا ہے، اس لیے کلائنٹ متبادل راستہ اختیار کرتا ہے۔ HTTP پر، یہ اس کے ساتھ مسترد کرتا ہے
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` یہاں ہے
  `versionNegotiation.ts` L53۔
- **stdio پروب ایک ہم مرتبہ عمل میں چلتا ہے.** پر `StdioClientTransport`،
  SDK ایک مختصر مدت کے لیے چلنے والے دوسرے عمل سے پروب کرتا ہے۔ آپ کے سیشن کا اپنا عمل
  کبھی نہیں دیکھتا `server/discover` (L91-98)۔ رہنما کی وجہ یہ ہے: rmcp سرور باہر نکل جاتے ہیں
  کسی بھی ایسی درخواست پر جو اس سے پہلے موصول ہو کہ `initialize`۔ لہٰذا TypeScript کی وائر
  ریکارڈنگ میں متبادل راستے کا استعمال اس پروب کو اس طرح نہیں دکھائے گا جیسے اس لیب کا Python ٹریس
  دکھاتا ہے۔ ہم مرتبہ عمل ریکارڈ کریں، یا دیکھیں `getProtocolEra()`.

رہنما یہ بھی بتاتا ہے کہ کن لوگوں کو بطورِ طے شدہ یہ اختیار نہیں اپنانا چاہیے `'auto'`: ہر بار نیا عمل چلانے والے CLI
اور ڈیبگنگ ٹولز، کیونکہ پروب ریکارڈ شدہ ٹرانسکرپٹس تبدیل کر دیتا ہے (L118-123).

## مرحلہ 4: سرور پر دونوں عہد فراہم کریں

پر بنایا گیا سرور `McpServer` نہیں بدلتا۔ اس کا انٹری پوائنٹ بدلتا ہے۔

**Stdio.** بدلیں `await server.connect(new StdioServerTransport())` سے
`serveStdio(() => buildServer())` سے `@modelcontextprotocol/server/stdio`
(L197-213)پاس کریں `{ legacy: 'reject' }` تاکہ 2025 والے کنکشن مسترد کیے جا سکیں۔
اختیار کی تعریف `legacy?: 'serve' | 'reject'` بطورِ
`packages/server/src/server/serveStdio.ts` L98 پر کی گئی ہے، اور `serveStdio` L375 پر ہے۔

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

**HTTP.** استعمال کریں `createMcpHandler(factory)` سے `@modelcontextprotocol/server`
(L138-155؛ `createMcpHandler.ts` L682)اس کا طے شدہ رویہ `legacy: 'stateless'`
بغیر سیشن کے 2025 والی درخواستوں کو سروس دیتا ہے، اور `'reject'` انہیں مسترد کرتا ہے
(`createMcpHandler.ts` L168)۔ Node پر اسے ایک بار اس کے ساتھ لپیٹیں `toNodeHandler(handler)`
سے `@modelcontextprotocol/node` (L176؛ `packages/middleware/node/src/toNodeHandler.ts`
L129)۔ اگر آپ کے پاس سیشن والا v1 HTTP سرور ہے، تو 2025 ٹریفک کو اس کی طرف بھیجیں، اس کے آگے
`isLegacyRequest(request)` ایک `{ legacy: 'reject' }` ہینڈلر
(L157-174).

SDK کی اپنی
[دوہرے عہد کی مثال](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
دونوں دکھاتی ہے: `serveStdio(buildServer)` (`server.ts` L47) اور
`createMcpHandler(buildServer)` (`server.ts` L50)، ایسے کلائنٹ کے ساتھ جو منسلک ہوتا ہے
ایک بار `mode: 'legacy'` اور ایک بار `mode: 'auto'` (`client.ts` L24-43).

## مرحلہ 5: مشترکہ ٹرانسکرپٹ چلائیں

یہ [بنیادی سبق کا TypeScript حل](../../17-stateless-core/solution/typescript/README.md)
پہلے ہی استعمال کرتا ہے `serveStdio(..., { legacy: 'reject' })` اور
`createMcpHandler(..., { legacy: 'reject' })` پیکیجز کو 2.4.0 پر مقید رکھتا ہے
اور Node اڈاپٹر کو 2.1.2 پر۔ Node.js 26.14.0 اور Python 3.13.17 استعمال کریں۔ یہاں سے
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

توقع کریں `Ran 1 test` اور `OK`. `npm test` یہ ٹرانسکرپٹ چلاتا ہے، اس کے بعد
سبق کا اپنا `test_protocol.py`، اور نمونہ CI چلاتا ہے `npm test`۔ یہ ٹیسٹ
مشترکہ
[وائر ٹرانسکرپٹ](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)کو دوبارہ چلاتا ہے،
جسے ہر دوسری زبان بھی دوبارہ چلاتی ہے۔

### معلوم مسئلہ: SDK 2.4.0 کا stdio ورژن کی جانچ صرف کھولتے وقت کرتا ہے

spec کہتا ہے کہ اگر سرور مطلوبہ ورژن نافذ نہ کرتا ہو تو اسے
**لازماً** کے ساتھ جواب دینا چاہیے `UnsupportedProtocolVersionError`، اور یہ کہ ”سرور
ہر درخواست کو الگ سے قبول یا مسترد کرتا ہے“
([پروٹوکول ورژن کی گفت و شنید](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0 میں، `serveStdio` صرف ابتدائی پیغامات کی درجہ بندی کرتا ہے۔ پہلی جدید درخواست کے بعد جو
نہ ہو `server/discover`، کنکشن مقید ہو جاتا ہے
اور بعد کی درخواستیں ورژن کی جانچ کے بغیر سیدھی سرور تک پہنچ جاتی ہیں۔
ٹرانسکرپٹ کے `unsupported-version` مرحلے نے یہ مسئلہ پکڑا: بعد ازاں `tools/list` پر
`2026-07-28`ایک `tools/list` کا دعویٰ کرنے والے `1900-01-01` نے نتیجے کے بجائے
واپس کیا `-32022`۔ HTTP ہینڈلر متاثر نہیں ہوتا، کیونکہ یہ ہر درخواست کی جانچ کرتا ہے۔

سبق کا سرور ایک چھوٹے `VersionCheckedStdio`
ٹرانسپورٹ کے ذریعے اس مسئلے سے بچتا ہے، جسے `serveStdio`کے `transport` اختیار کے ذریعے پاس کیا جاتا ہے۔ یہ ٹرانسپورٹ
غیر معاون ورژن کا دعویٰ کرنے والی ہر درخواست کا جواب اس کے ساتھ دیتا ہے `-32022` اور
`supported` اور `requested` کی قدروں کے ساتھ، اور باقی سب کچھ آگے بھیج دیتا ہے۔
جب SDK کی کوئی ریلیز ہر stdio درخواست کی جانچ کرنے لگے تو اسے ہٹا دیں۔ **غیر مصدقہ:** آیا
بعد کی SDK ریلیز اس مسئلے کو ٹھیک کرتی ہے۔ اس
کورس کی جانب سے upstream پر کوئی مسئلہ درج نہیں کیا گیا۔

## مرحلہ 6: پرانے فریق والی مشق چلائیں

یہ [TypeScript کا پرانے فریق والا حل](../solution/typescript/README.md) چلاتا ہے
`@modelcontextprotocol/client` 2.4.0 کو انہی منجمد Python فریقوں کے خلاف جو
Python حل استعمال کرتا ہے، اور وائر پر آنے والے ہر پیغام کو ریکارڈ کرتا ہے۔ Node.js
26.14.0 اور Python 3.10 یا اس کے بعد کا ورژن استعمال کریں۔ یہاں سے
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

توقع کریں `tests 30` اور `pass 30`۔ ٹیسٹ مرحلہ 3 کی موڈ ٹیبل کی تصدیق کرتے ہیں:
`'auto'` 2026-07-28 والے فریق کے ساتھ جدید رہتا ہے، ہر پرانے پروب جواب پر `initialize`
پر واپس جاتا ہے، اور `{ pin: '2026-07-28' }` کے ساتھ مسترد کرتا ہے
`EraNegotiationFailed` اس سے پہلے کہ `initialize`۔ انہوں نے یہ تفصیلات بھی نوٹ کیں،
جن کی وضاحت مرحلہ 3 کے نکات میں نہیں ہے:

- **ہم مرتبہ پروب آپ کے اپنے ٹریس سے عہد چھپا دیتا ہے.** کے ساتھ
  `StdioClientTransport`، سیشن کے ٹریس میں `server/discover`نہیں ہوتا، اس لیے یہ
  ثابت نہیں کر سکتا `2026-07-28` کوئی بھی۔
  `StdioClientTransport` کی ایک خالی ذیلی کلاس سیشن کے اپنے عمل میں پروب کرتی ہے، جہاں آپ اسے
  ریکارڈ کر سکتے ہیں۔
- **403 بطورِ `InsufficientScopeError`.** سامنے آ سکتا ہے
  `SdkHttpError(ClientHttpForbidden)`سادہ 403 سے
  `error="insufficient_scope"` ملتا ہے، لیکن
  `InsufficientScopeError`اور کوئی OAuth فراہم کنندہ نہ ہونے پر 403 سے `SdkError`ملتا ہے، جو کہ کوئی نہیں ہے۔ دونوں میں سے کوئی بھی نہیں بھیجتا
  `initialize`.
- **stdio پر probe میں اجازت کی خرابی واقعی ایک دور منتخب کرتی ہے.** اگر
  probe کو ملتی ہے `-32010`, `'auto'` تو اسے legacy سمجھتا ہے اور بھیجتا ہے `initialize`.
  pin mode استعمال کریں، یا fallback کو خود مسترد کریں، جیسا کہ حل کا
  `refusePermissionFallback()` بھی کرتا ہے۔ یہ guard اس lab کی مشق ہے، نہ کہ
  spec کا اصول۔
- **آؤٹ پٹ کی توثیق کو `listTools()` پہلے.** `callTool()` مسترد کرتا ہے
  ایسا structured content جو tool کے `outputSchema`، دونوں ادوار میں، لیکن
  صرف اسی وقت جب پہلے کسی `listTools()` نے schema کو cache کیا ہو۔

واپس جائیں [سبق کے جائزے پر](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# ماڈیول 02 کی منتقلی کے شواہد

مشاہدے کی تاریخ **3 دسمبر 2026 (UTC)**. یہ رپورٹ انگریزی
ماڈیول 02 کے اسباق اور `samples/cimd-dcr-auth`، پورے نصاب کا نہیں۔
یہ منتقلی الگ dependency update پر مبنی ہے، جو
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
یہ اس pull request کو ضم، ترمیم یا تبدیل نہیں کرتی۔

## ہدف اور ماخذ

- پروٹوکول: [MCP `2026-07-28`][spec]، توثیق کی تاریخ پر دیکھی گئی تازہ ترین سرکاری مستحکم نظرثانی
  توثیق کی تاریخ پر مشاہدہ کیا گیا۔
- رن ٹائم: Node.js **26.14.0**, npm **11.21.3**.
- سرکاری TypeScript SDK: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, سرکاری ریلیز کے ماخذ سے اس commit پر بنایا گیا
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  بنایا گیا CLI `--version` لوٹاتا ہے `2.17.0`.

نمونہ، تصدیق شدہ SDK اعلانات اور ان upstream ماخذوں کی پیروی کرتا ہے:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([جدید serving factory][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([primitive کی رجسٹریشن اور scope challenges][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([OAuth orchestration اور issuer binding][oauth]).

یہ ماخذ کے حوالے ہیں، یہ دعویٰ نہیں کہ کورس کا نمونہ نقل کیا گیا ہے
کسی upstream نمونے سے۔ کورس کے ٹیسٹ اصل integration code ہیں۔

## مقامی کمانڈ کے نتائج

یہاں سے چلائیں `02-Security/samples/cimd-dcr-auth` مندرجہ بالا رن ٹائم کے ساتھ:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| جانچ | مشاہدہ شدہ نتیجہ |
| --- | --- |
| صاف lockfile کی تنصیب | کامیاب |
| TypeScript strict build | کامیاب |
| مقامی ٹیسٹ | 21 کامیاب، جن میں اصل 12 ٹیسٹ شامل ہیں |
| حقیقی Inspector CLI integration | 1 کامیاب: tools کی فہرست، دونوں tools چلائیں |
| پہلے کا مقامی npm audit | Exit 0؛ کوئی نتیجہ نہیں ملا |
| حتمی audit کی تازہ کاری | غیر تصدیق شدہ: HTTP 429؛ registry سے براہِ راست TLS ناکام |

`test:inspector` درکار ہے `INSPECTOR_CLI` انسٹال شدہ یا
ماخذ سے بنائے گئے 2.17.0 CLI entry point کا نام بتانے کے لیے۔ یہ فائل ٹیسٹ رنر والے ہی Node
executable کے ساتھ چلاتا ہے۔ یہ Inspector کو عالمی سطح پر انسٹال نہیں کرتا اور نہ ہی
کسی شخص کے محفوظ کردہ OAuth اسناد استعمال کرتا ہے۔

Inspector کا npm artifact توثیق شدہ نہیں تھا: ترتیب شدہ registry نے
audit کی تیاری کے دوران 2.17.0 artifact فراہم نہیں کیا۔ یہاں کامیاب
عمل درآمد، سرکاری **ماخذ سے بنائی گئی build**, کا ثبوت ہے،
اس بات کا نہیں `npx` کہ ہر registry میں اس ریلیز کو حل کرتا ہے۔

ترتیب شدہ registry کے خلاف آخری advisory refresh میں HTTP
`429 Too Many Requests`واپس آیا۔ ایک علیحدہ درخواست `registry.npmjs.org` ناکام ہوئی
اس کے TLS handshake میں؛ TLS کی توثیق بند نہیں کی گئی تھی۔ پہلے کامیاب
audit میں کوئی نتیجہ نہیں ملا، لیکن دونوں ناکام refresh صاف audit نہیں ہیں۔

## ٹیسٹ کن چیزوں کو آزماتے ہیں

resource server ٹیسٹوں اور معمول کے آغاز، دونوں میں ایک ہی application factory اور JWT verifier استعمال کرتا ہے۔
پروڈکشن میں authentication کو بائی پاس کرنے کا کوئی طریقہ نہیں ہے۔
الگ تھلگ issuer صرف `test/` کے تحت موجود ہے اور ہر fixture کے لیے نئے signing
keys بناتا ہے۔

- حقیقی HTTP `server/discover`, `tools/list`، اور دونوں `tools/call`
  operations؛ جدید request metadata اور mirrored headers۔
- `resultType: "complete"`، نجی discovery/فہرست کے cache hints، غیر معاون
  version `-32022`، legacy initialization کو مسترد کرنا، اور `405` برائے
  session طرز کے GET/DELETE operations۔
- JWT کی توثیق، authorization کی عدم موجودگی اور غلط بناوٹ، میعاد ختم ہونا، issuer،
  audience، client کی شناخت، scopes، Host اور Origin کا رویہ۔
- `403 insufficient_scope` جس میں قابلِ دریافت scope challenge شامل ہے، اس سے پہلے کہ
  `greet` چلے؛ `registration-info` تصدیق شدہ callers کے لیے دستیاب رہتا ہے۔
- سرکاری SDK کے ذریعے S256 authorization-code کا resource indicators کے ساتھ تبادلہ۔
  ٹیسٹ issuer، code کو اس کے challenge، client، redirect URI،
  اور resource سے منسلک کرتا ہے، پھر ایک حقیقی JWT جاری کرتا ہے جسے resource server قبول کرتا ہے۔
- تبادلے سے پہلے RFC 9207 issuer کی جانچ، عین issuer کا موازنہ، اور
  دوسرا authorization server منتخب کرتے وقت issuer-keyed رجسٹریشن۔
- DCR درخواست/جواب کی مطابقت، CIMD identifier/دستاویز کی ساخت، اور
  سروس کی ناکامیوں کو authentication کی کامیابی کے بجائے غلطیوں کے طور پر
  برقرار رکھنا، نہ کہ invalid-user-token متبادل کے طور پر۔

اس نمونے میں resources، prompts، subscriptions، application state handles یا MRTR
تعاملات کی تشہیر نہیں کی گئی۔ ان کے سکیورٹی تقاضے
اسباق میں بیان کیے گئے ہیں، انہیں نافذ شدہ ٹیسٹ کوریج کے طور پر پیش نہیں کیا گیا۔

## دستاویزات اور کوریج کی حدود

تمام چھ انگریزی سکیورٹی اسباق اور نمونے کا README ہدف
نظرثانی اور موجودہ authorization/سکیورٹی کے ماخذوں کی نشان دہی کرتے ہیں۔ فراہم کردہ حوالہ جاتی
لنکس کی مرمت شامل ہے۔ تراجم اور ترجمہ شدہ تصاویر میں کوئی تبدیلی نہیں؛
ترجمے کے workflow کو انہیں ان انگریزی ماخذوں سے دوبارہ تیار کرنا ہوگا۔

ترجمے کے ماخذ، اس مقام کے لحاظ سے `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

معیاری محدود دائرے والے Markdown lint کے نتائج اب بھی **ناکام ہیں** موجودہ فارمیٹنگ کے باعث:
اصل سات دستاویزات میں 666 کے مقابلے میں 659 نتائج۔
لائن کی لمبائی کو خارج کرتے ہوئے الگ موازنہ
272 کے مقابلے میں 278 نتائج دکھاتا ہے۔ منتقلی صاف lint
نتیجے کا دعویٰ نہیں کرتی اور نہ ہی repository بھر کے lint قواعد دباتی ہے۔

محدود دائرے والے Markdown link audit نے تمام 37 مقامی فائل لنکس کو حل کیا اور
درخواست کے نئے ماڈل کے anchors کی جانچ کی۔ 77 منفرد بیرونی URLs میں سے 75 نے
کامیابی سے جواب دیا۔ ISO 27001 صفحے نے HTTP 403 واپس کیا، اور منسلک Microsoft
Tech Community API Management مضمون نے HTTP 400 واپس کیا؛ دونوں
**غیر تصدیق شدہ ہیں،**, انہیں نہ ٹوٹا ہوا ثابت کیا گیا ہے اور نہ ہی خاموشی سے کامیاب شمار کیا گیا ہے۔
خام HTML لنکس، code blocks کے اندر URLs اور غیر متعلقہ anchors
اس جانچ میں شامل نہیں تھے۔

OAuth ٹیسٹ loopback issuer کے ذریعے رضامندی اور redirects کی نقل کرتے ہیں۔
یہ حقیقی identity-provider/browser test نہیں ہے۔ عوامی HTTPS پر CIMD کی
میزبانی اور fetch کرنا، حقیقی صارف کی رضامندی، provider dashboard کی ترتیبات،
refresh-token پالیسی، cloud deployment اور پروڈکشن میں SSRF کی/بیرونی ٹریفک
پر پابندی کا نفاذ بدستور **غیر تصدیق شدہ ہے۔**. برقرار رکھا جانے والا authorization provider استعمال کریں
اور تعیناتی سے پہلے [موجودہ authorization][auth] اور [سکیورٹی رہنمائی][security]
پر عمل کریں۔

dependency audit ایک مخصوص وقت پر package manager کا نتیجہ ہے، نہ کہ
سکیورٹی کی منظوری، GitHub alerts کا حل، یا ہر
tool کے رویے کا audit۔ خام alert records اور نجی audit کا ڈیٹا
اس عوامی رپورٹ میں شامل نہیں ہے۔

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
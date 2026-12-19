# AGENTS.md

## منصوبے کا جائزہ

**ابتدائی افراد کے لیے MCP** ماڈل کانٹیکسٹ پروٹوکول سیکھنے کا ایک اوپن سورس تعلیمی نصاب ہے (MCP) - جو AI ماڈلز اور کلائنٹ ایپلیکیشنز کے درمیان تعامل کے لیے ایک معیاری فریم ورک ہے۔ اس ذخیرے میں متعدد پروگرامنگ زبانوں کے عملی کوڈ نمونوں سمیت جامع تعلیمی مواد فراہم کیا گیا ہے۔

### اہم ٹیکنالوجیز

- **پروگرامنگ زبانیں**: C#, Java، JavaScript، TypeScript، Python، Rust
- **فریم ورک اور SDKs**: 
  - Modular MCP SDK (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - MCP Python SDK 2.x (`MCPServer`، جسے پہلے FastMCP کہا جاتا تھا) Python کے لیے
  - LangChain4j (Java)
- **ڈیٹابیس**: pgvector ایکسٹینشن کے ساتھ PostgreSQL
- **کلاؤڈ پلیٹ فارمز**: Azure (Container Apps، OpenAI، Content Safety، Application Insights)
- **بلڈ ٹولز**: npm، Maven، pip، Cargo
- **دستاویزات**: خودکار کثیر لسانی ترجمے کے ساتھ Markdown (48 سے زائد زبانیں)

### آرکیٹیکچر

- **نصاب کے 13 ماڈیول (00-12)**: بنیادی تصورات سے جدید موضوعات تک مرحلہ وار تعلیمی راستہ
- **عملی مشقیں**: متعدد زبانوں میں مکمل حل کے کوڈ کے ساتھ عملی مشقیں
- **نمونہ منصوبے**: کام کرنے والے MCP سرور اور کلائنٹ کی تنصیبات
- **ترجمے کا نظام**: کثیر لسانی معاونت کے لیے خودکار GitHub Actions ورک فلو
- **تصویری اثاثے**: ترجمہ شدہ نسخوں سمیت تصاویر کی مرکزی ڈائریکٹری

## MCP کے موجودہ ورژن

جانچ کی تاریخ **2026-12-04 (UTC)** ذیل کے سرکاری ذرائع سے مطابقت کے لیے۔ یہ
منتقلی کے اہداف ہیں، اس بات کا دعویٰ نہیں کہ ہر نمونہ پہلے ہی منتقل کیا جا چکا ہے۔
تفصیلات کا لینڈنگ صفحہ اور شائع شدہ ریلیز کی مکمل تاریخ
دونوں میں **2026-07-28** کو تازہ ترین مستحکم نظرثانی بتایا گیا ہے۔ کسی
مسودے یا ریلیز امیدوار کو ہدف نہ بنائیں۔

| جزو | ہدفی ورژن | پروٹوکول کی معاونت یا رن ٹائم پالیسی | سرکاری ماخذ |
|---|---|---|---|
| MCP تفصیلات | `2026-07-28` | موجودہ مستحکم نظرثانی | [تفصیلات](https://modelcontextprotocol.io/specification/2026-07-28), [ریلیزز](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| Python SDK (`mcp`) | `2.3.0` | موجودہ `MCPServer` API استعمال کریں اور ہدفی پروٹوکول کی تصدیق کریں | [ریلیز](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/JavaScript SDK | `2.4.0` | ماڈیولر کلائنٹ، سرور اور بنیادی پیکیجز استعمال کریں؛ نئے نمونوں کے لیے پرانا اڈاپٹر استعمال نہ کریں | [ریلیز](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/JavaScript Node اڈاپٹر | `2.1.2` | اڈاپٹر کی ریلیزز کا اپنا الگ ورژن سلسلہ ہے | [SDK پیکیج ورژنز](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | صرف پیکیج ورژن نہیں، جدید دریافت اور فی درخواست گفت و شنید کی تصدیق کریں؛ 2.4.1 (2026-12-04) تشریح شدہ مواد کی سیریلائزیشن درست کرتا ہے، صارف کی متعین کردہ خصوصیات کو null لکھتا ہے، اور سیمپلنگ میں دوہری base64 انکوڈنگ درست کرتا ہے؛ Tasks ایک علیحدہ `ModelContextProtocol.Extensions.Tasks` 2.4.1 پیکیج (عین ورژن کی ڈیپینڈنسی) | [ریلیز](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| Java SDK | `2.2.0` | استعمال کریں `io.modelcontextprotocol.modern`؛ پرانا API ہدف نہیں ہے | [ریلیز](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | واضح طور پر `MODERN` منتخب کریں؛ پرانا ڈیفالٹ مطابقت ثابت نہیں کرتا | [ریلیز](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| Rust SDK (`rmcp`) | `3.12.1` | API منتقل کرنے کے بعد ہدفی پروٹوکول کے رویے کی تصدیق کریں | [ریلیز](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| Go SDK، اگر متبادل کے لیے Go درکار ہو | `1.9.0` | ہدفی نظرثانی کی معاونت کرتا ہے؛ سبق سے متعلق مخصوص وجہ کے بغیر کوئی اور زبان شامل نہ کریں | [ریلیز](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | یہ مستحکم ریلیز استعمال کریں، پرانی پیکیج مرر کی ڈیفالٹ ریلیز نہیں | [ریلیز](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| اپ اسٹریم مطابقتی سوٹ | `0.2.0-alpha.12` (کمیٹ `c37eec888e1c6ff140af79987a40008548b7cc5f`) | میں مقفل ہے [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml)؛ متوقع ناکامیوں کو بنیادی حالت میں شامل کیا گیا ہے۔ پری ریلیز پن: npm [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml)ٹیگ `latest` سے پہلے کا ہے (`0.1.16`) اور اس کے لیے کوئی تقاضوں کا مجموعہ موجود نہیں۔ جب کوئی مستحکم ریلیز `2026-07-28` اس کی معاونت کرے تو دوبارہ پن کریں `2026-07-28` | [مطابقتی ذخیرہ](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | تازہ ترین LTS ریلیز کی جانچ کی گئی؛ نمونوں کی ہدایات اور CI میں یہی ہدف استعمال کریں | [ریلیز انڈیکس](https://nodejs.org/dist/index.json) |
| .NET SDK / رن ٹائم | `10.0.404` / `10.0.15` | موجودہ فعال LTS چینل؛ ہدف بنائیں `net10.0` | [ریلیز کا میٹاڈیٹا](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | تازہ ترین LTS Java خاندان 25 ہے | [LTS خاندان](https://api.adoptium.net/v3/info/available_releases), [ریلیز](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | قابلِ تکرار نمونہ جاتی توثیق کے لیے منتخب کردہ معاونت یافتہ CPython ریلیز؛ یہ دعویٰ نہیں کہ 3.13 تازہ ترین مائنر ریلیز ہے | [Windows ریلیزز](https://www.python.org/downloads/windows/), [ریلیز](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | موجودہ مستحکم کمپائلر کی جانچ کی گئی | [مستحکم چینل کا مینی فیسٹ](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

ہر موجودہ سبق اور نمونہ README میں یہ درج ہونا چاہیے:

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

استعمال کریں [نظرثانی کی تبدیلیوں کی فہرست](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
کو منتقلی کی فہرستِ جانچ کے طور پر۔ صرف SDK اپ گریڈ کرنا کافی نہیں: ان چیزوں کی آزمائش کریں
`server/discover`، درخواست کا میٹاڈیٹا، `resultType`، ورژن کی غلطیاں، اور ہر اس
خصوصیت کو جسے نمونہ فراہم کرتا ہے۔ نمونوں کو اپ گریڈ یا تبدیل کریں، بجائے اس کے کہ
پرانے پروٹوکول کے رویے کو موجودہ ظاہر کیا جائے۔ ناگزیر رکاوٹوں کو نمایاں رکھیں اور
غیر چلائی گئی جانچوں کو **غیر مصدقہ** کی وجہ سمیت نشان زد کریں۔

MCP Inspector میں کامیاب کال، پیکیج کی کامیاب بحالی، اور اپ اسٹریم
مطابقتی منظرنامے میں کامیابی، تین مختلف سوالوں کے جواب ہیں: ”کیا یہ
دوسرا فریق اس کال کا جواب دیتا ہے؟“، ”کیا یہ پیکیجز حل ہو جاتے ہیں؟“، اور ”کیا یہ
عمل درآمد اس منظرنامے کی جانچوں پر پورا اترتا ہے؟“۔ ایک کو دوسرے کا ثبوت
قرار نہ دیں۔

**آڈٹ کی تاریخ:** سراغ رسانی کے لیے پہلے کے تاریخ وار آڈٹس اور خلا کے تجزیے
تاریخ میں برقرار ہیں۔ اگر نیا آڈٹ یا یہ جدول کسی پرانے آڈٹ سے مختلف ہو، تو نیا
تاریخ وار ماخذ اس کی جگہ لے گا۔ پرانے آڈٹ کا حوالہ دینے والا صفحہ اپ ڈیٹ کرتے وقت یہ بات
واضح طور پر بتائیں، نہ کہ پہلے کا ریکارڈ حذف کر دیں۔

## سیٹ اپ کے کمانڈز

یہ دستاویزات پر مرکوز ذخیرہ ہے۔ زیادہ تر سیٹ اپ انفرادی نمونہ منصوبوں اور عملی مشقوں کے اندر ہوتا ہے۔

### ذخیرے کا سیٹ اپ

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### نمونہ منصوبوں کے ساتھ کام کرنا

نمونہ منصوبے یہاں موجود ہیں:
- `03-GettingStarted/samples/` - زبان کے لحاظ سے مخصوص مثالیں
- `03-GettingStarted/01-first-server/solution/` - سرور کے ابتدائی نفاذ
- `03-GettingStarted/02-client/solution/` - کلائنٹ کے نفاذ
- `11-MCPServerHandsOnLabs/` - جامع ڈیٹابیس انضمام کی عملی مشقیں

ہر نمونہ منصوبے میں سیٹ اپ کی اپنی ہدایات شامل ہیں:

#### TypeScript/JavaScript منصوبے
```bash
cd <project-directory>
npm install
npm start
```

#### Python منصوبے
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Java منصوبے
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## ترقیاتی ورک فلو

### MCP 7-28 کے لیے تیاری

#### ذخیرے کی تیاری کی فہرست

- [x] **نئے معاونین کے لیے وضاحت**: یہ فائل ذخیرے کا مقصد،
  ساخت، تعاون کے قواعد، اور نمونوں کے سیٹ اپ کے راستے بیان کرتی ہے۔
- [x] **بلڈ/ٹیسٹ/عین فلیگز کے ساتھ lint کمانڈز**:
  - ذخیرے کی دستاویزات کا lint:
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - ذخیرے کی دستاویزات کے لنک پیٹرن کا آڈٹ:
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - TypeScript نمونوں کی توثیق:
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Python نمونوں کی توثیق:
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Java نمونوں کی توثیق:
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **ایک حقیقت پسندانہ ورک فلو جسے MCP ٹول بنایا جا سکے**:
  `validate_curriculum_change`
- [x] **ان پٹس/آؤٹ پٹس واضح ہوں** (نیچے دی گئی تفصیلات دیکھیں).
- [x] **اجازتیں اور ناکامی کی صورتیں دستاویزی شکل میں ہوں** (نیچے دی گئی تفصیلات دیکھیں).
- [x] **CI میں جانچ پذیری واضح ہو** (متعین کمانڈز، واضح
  ایگزٹ کوڈز، اور مشین کے ذریعے پڑھے جا سکنے والے آؤٹ پٹس).

#### MCP ٹول کے لیے مجوزہ ورک فلو: `validate_curriculum_change`

##### مقصد

مرج سے پہلے نصاب کی دستاویزات میں تبدیلیوں اور نمائندہ نمونہ کوڈ کی صحت کی توثیق
کریں۔

##### ان پٹس

- `changed_paths: string[]` (درکار) - PR میں تبدیل کیے گئے نسبتی راستے۔
- `run_docs_lint: boolean` (ڈیفالٹ `true`)
- `run_links_audit: boolean` (ڈیفالٹ `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (تمام کا ڈیفالٹ `false`)

##### آؤٹ پٹس

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### اجازتیں

- ورک اسپیس فائلیں پڑھیں اور ٹول کے تیار کردہ اثاثے لکھیں (مثلاً lint
  رپورٹس، ٹیسٹ لاگز) صرف؛ ان پر کوئی تحریر نہیں `translations/` یا
  `translated_images/`.
- مقامی شیل کمانڈز چلائیں۔
- اختیاری نیٹ ورک رسائی صرف پیکیج بحالی کے لیے (`npm ci`,
  `python -m pip install`, `mvn` ڈیپینڈنسی حل کرنا).
- اسے پش کرنے، مرج کرنے، یا تبدیل کرنے کی اجازت نہیں `translations/` یا
  `translated_images/`.

##### ناکامی کی صورتیں

- `E_NO_INPUT_PATHS`: `changed_paths` خالی۔
- `E_INVALID_PATH`: اِن پٹ کا راستہ ذخیرے کی جڑ سے باہر نکلتا ہے۔
- `E_LINT_FAILED`: markdown lint ناکامی کے کوڈ کے ساتھ ختم ہوتا ہے۔
- `E_LINK_AUDIT_FAILED`: لنک آڈٹ کمانڈ ناکامی کے کوڈ کے ساتھ ختم ہوتی ہے۔
- `E_SAMPLE_TEST_FAILED`: نمونہ ٹیسٹ/بلڈ ناکامی کے کوڈ کے ساتھ ختم ہوتا ہے۔
- `E_TIMEOUT`: کمانڈ مقررہ ٹائم آؤٹ سے زیادہ وقت لے گئی۔

##### تجویز کردہ CI معاہدہ

توثیق خودکار بنانے کے لیے، ایسا CI جاب ترتیب دیں جو:

- ایسی پل ریکویسٹس پر شروع ہو جو `*.md`، نمونہ کوڈ، یا اس فائل میں تبدیلیاں کرتی ہوں۔
- اوپر درج عین کمانڈز چلائے۔
- لاگز کو آرٹیفیکٹس کے طور پر محفوظ رکھے۔
- کسی بھی غیر صفر ایگزٹ کوڈ پر جاب ناکام قرار دے۔

#### اگر آپ اس ذخیرے سے MCP سرور جاری کرتے ہیں

- [ ] حتمی MCP پڑھیں `2026-07-28` تبدیلیوں کی فہرست:
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] تصدیق کریں کہ منتخب SDK ریلیز MCP کی معاونت کرتی ہے `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] سیشن اور ہینڈشیک سے متعلق مفروضے ہٹائیں؛ ہر درخواست کو
  خود کفیل سمجھیں:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] بھیجیں `Mcp-Method` اور `Mcp-Name` خام HTTP درخواستوں کے لیے ہیڈرز:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] گم شدہ وسیلے کے لیے Invalid Params (`-32602`) واپس کریں۔
- [ ] فرسودہ Roots، Sampling، Logging، اور Dynamic Client Registration کو
  منتقل کریں:
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] پرانے تجرباتی کور API کے بجائے Tasks ایکسٹینشن استعمال کریں:
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] OAuth اور OpenID Connect کو مضبوط بنانے کے لیے اجازتوں کا جائزہ لیں:
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### دستاویزات کی ساخت

- **ماڈیول 00-12**: ترتیب وار بنیادی نصابی مواد (ماڈیول 12 ہے `12-tooling`)
- **ترجمے/**: زبان کے لحاظ سے مخصوص نسخے (خودکار طور پر تیار ہوتے ہیں، براہِ راست ترمیم نہ کریں)
- **translated_images/**: مقامی زبان میں تصاویر کے نسخے (خودکار طور پر تیار ہوتے ہیں)
- **تصاویر/**: ماخذ تصاویر اور خاکے

### دستاویزات میں تبدیلیاں کرنا

1. صرف روٹ ماڈیول ڈائریکٹریز میں موجود انگریزی Markdown فائلوں میں ترمیم کریں (00-12)
2. ضرورت پڑنے پر تصاویر اپ ڈیٹ کریں `images/` ڈائریکٹری
3. co-op-translator GitHub Action خودکار طور پر ترجمے تیار کرے گا
4. مرکزی برانچ پر پش کرنے کے بعد ترجمے دوبارہ تیار کیے جاتے ہیں

### ترجموں کے ساتھ کام کرنا

- **خودکار ترجمہ**: GitHub Actions ورک فلو تمام ترجموں کو سنبھالتا ہے
- **ہرگز دستی ترمیم نہ کریں** فائلوں میں `translations/` ڈائریکٹری
- ترجمے کا میٹاڈیٹا ہر ترجمہ شدہ فائل میں شامل ہوتا ہے
- معاون زبانیں: 48 سے زائد زبانیں، جن میں عربی، چینی، فرانسیسی، جرمن، ہندی، جاپانی، کوریائی، پرتگالی، روسی، ہسپانوی اور بہت سی دیگر زبانیں شامل ہیں

## جانچ کی ہدایات

### دستاویزات کی توثیق

چونکہ یہ بنیادی طور پر دستاویزات کا ذخیرہ ہے، اس لیے جانچ کی توجہ ان امور پر ہے:

1. **لنک پیٹرن کا آڈٹ**: جائزے کے لیے Markdown لنکس کی فہرست بنائیں

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **کوڈ کے نمونوں کی توثیق**: جانچیں کہ کوڈ کی مثالیں کمپائل ہوتی ہیں/چلائیں

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Markdown Linting**: فارمیٹنگ میں یکسانیت کی جانچ کریں

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### نمونہ منصوبوں کی جانچ

ہر زبان کے مخصوص نمونے میں جانچ کا اپنا طریقہ شامل ہے:

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## کوڈ کے انداز سے متعلق رہنما اصول

### دستاویز نویسی کا انداز

- واضح اور نوآموز افراد کے لیے آسان زبان استعمال کریں
- جہاں مناسب ہو، متعدد زبانوں میں کوڈ کی مثالیں شامل کریں
- مارک ڈاؤن کے بہترین طریقوں پر عمل کریں:
  - ATX طرز کے ہیڈرز استعمال کریں (`#` نحو)
  - زبان کے شناخت کنندگان کے ساتھ fenced code blocks استعمال کریں
  - تصاویر کے لیے وضاحتی متبادل متن شامل کریں
  - لائنوں کی لمبائی مناسب رکھیں (کوئی سخت حد نہیں، مگر معقول اندازہ رکھیں)

### کوڈ کے نمونوں کا انداز

#### TypeScript/JavaScript
- ES modules استعمال کریں (`import`/`export`)
- TypeScript کے strict mode کے اصولوں پر عمل کریں
- اقسام کی وضاحتیں شامل کریں
- ES2022 کو ہدف بنائیں

#### Python
- PEP 8 کے طرز کے رہنما اصولوں پر عمل کریں
- جہاں مناسب ہو، type hints استعمال کریں
- فنکشنز اور کلاسز کے لیے docstrings شامل کریں
- Python کی جدید خصوصیات استعمال کریں (3.10 یا اس کے بعد کے ورژن، جو کم از کم معاون ورژن ہے `mcp` SDK)

#### Java
- Spring Boot کے اصولوں پر عمل کریں
- Java 21 کی خصوصیات استعمال کریں
- معیاری Maven پروجیکٹ ڈھانچے پر عمل کریں
- Javadoc تبصرے شامل کریں

### فائلوں کی تنظیم

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## تعمیر اور تعیناتی

### دستاویزات کی تعیناتی

دستاویزات کی میزبانی کے لیے یہ repository GitHub Pages یا اس جیسی سروس استعمال کرتی ہے (اگر قابلِ اطلاق ہو). مرکزی برانچ میں تبدیلیوں سے یہ کارروائیاں شروع ہوتی ہیں:

1. ترجمے کا ورک فلو (`.github/workflows/co-op-translator.yml`)
2. تمام انگریزی مارک ڈاؤن فائلوں کا خودکار ترجمہ
3. ضرورت کے مطابق تصاویر کی مقامی زبان میں تبدیلی

### تعمیر کا عمل درکار نہیں

اس repository میں بنیادی طور پر مارک ڈاؤن دستاویزات شامل ہیں۔ بنیادی نصاب کے مواد کے لیے compilation یا تعمیر کا کوئی مرحلہ درکار نہیں۔

### نمونہ پروجیکٹ کی تعیناتی

انفرادی نمونہ پروجیکٹس میں تعیناتی کی ہدایات ہو سکتی ہیں:
- دیکھیں `03-GettingStarted/09-deployment/` MCP server کی تعیناتی سے متعلق رہنمائی کے لیے
- Azure Container Apps کی تعیناتی کی مثالیں یہاں موجود ہیں `11-MCPServerHandsOnLabs/`

## تعاون کے رہنما اصول

### Pull Request کا طریقۂ کار

1. **Fork کریں اور clone کریں**: repository کو fork کریں اور اپنے fork کو مقامی طور پر clone کریں
2. **برانچ بنائیں**: وضاحتی برانچ نام استعمال کریں (مثلاً، `fix/typo-module-3`, `add/python-example`)
3. **تبدیلیاں کریں**: صرف انگریزی مارک ڈاؤن فائلوں میں ترمیم کریں (ترجموں میں نہیں)
4. **مقامی طور پر جانچیں**: تصدیق کریں کہ مارک ڈاؤن درست طور پر دکھائی دے رہا ہے
5. **PR جمع کریں**: واضح PR عنوانات اور وضاحتیں استعمال کریں
6. **CLA**: جب کہا جائے تو Microsoft Contributor License Agreement پر دستخط کریں

### PR کے عنوان کا فارمیٹ

واضح اور وضاحتی عنوانات استعمال کریں:
- `[Module XX] Brief description` ماڈیول سے متعلق تبدیلیوں کے لیے
- `[Samples] Description` نمونہ کوڈ میں تبدیلیوں کے لیے
- `[Docs] Description` عمومی دستاویزات کی تازہ کاریوں کے لیے

### کن چیزوں میں تعاون کریں

- دستاویزات یا کوڈ کے نمونوں میں بگ درست کرنا
- اضافی زبانوں میں کوڈ کی نئی مثالیں
- موجودہ مواد کی وضاحت اور بہتری
- نئے کیس اسٹڈیز یا عملی مثالیں
- غیر واضح یا غلط مواد سے متعلق ایشو رپورٹس

### کیا نہیں کرنا چاہیے

- اس میں موجود فائلوں میں براہِ راست ترمیم نہ کریں `translations/` ڈائریکٹری
- ترمیم نہ کریں `translated_images/` ڈائریکٹری
- بغیر مشاورت کے بڑی بائنری فائلیں شامل نہ کریں
- ہم آہنگی کے بغیر ترجمے کے ورک فلو کی فائلوں میں تبدیلی نہ کریں

## اضافی نوٹس

### repository کی دیکھ بھال

- **تبدیلیوں کا لاگ**: تمام اہم تبدیلیاں اس میں درج ہیں `changelog.md`
- **مطالعے کی گائیڈ**: استعمال کریں `study_guide.md` نصاب میں رہنمائی کے جائزے کے لیے
- **ایشو ٹیمپلیٹس**: بگ رپورٹس اور فیچر کی درخواستوں کے لیے GitHub کے ایشو ٹیمپلیٹس استعمال کریں
- **ضابطۂ اخلاق**: تمام معاونین کے لیے Microsoft Open Source Code of Conduct پر عمل کرنا لازم ہے

### تعلیمی راستہ

ماڈیولز کو بالترتیب مکمل کریں (00-12) بہترین سیکھنے کے لیے:
1. **00-02**: بنیادی تصورات (تعارف، بنیادی تصورات، سکیورٹی)
2. **03**: عملی نفاذ کے ساتھ آغاز
3. **04-05**: عملی نفاذ اور جدید موضوعات
4. **06-10**: کمیونٹی، بہترین طریقے، اور حقیقی دنیا میں اطلاق
5. **11**: ڈیٹا بیس انضمام کی جامع لیبز (ترتیب وار 13 لیبز)
6. **12**: MCP ڈیولپمنٹ کے ٹولز

### معاونت کے وسائل

- **دستاویزات**: https://modelcontextprotocol.io/
- **تفصیلات**: https://modelcontextprotocol.io/specification/2026-07-28/
- **کمیونٹی اور تبادلۂ خیال**: [Microsoft Foundry Discord](https://aka.ms/foundry/discord)
- **متعلقہ کورسز**: Microsoft کے دیگر تعلیمی راستوں کے لیے README.md دیکھیں

### عام مسائل کا ازالہ

**س: میرا PR ترجمے کی جانچ میں ناکام ہو رہا ہے**
ج: یقینی بنائیں کہ آپ نے صرف جڑ کے ماڈیول ڈائریکٹریز میں موجود انگریزی مارک ڈاؤن فائلوں میں ترمیم کی ہے، ترجمہ شدہ فائلوں میں نہیں۔

**س: نئی زبان کیسے شامل کروں؟?**
ج: زبانوں کی معاونت co-op-translator ورک فلو کے ذریعے منظم کی جاتی ہے۔ نئی زبانیں شامل کرنے پر گفتگو کے لیے ایک ایشو کھولیں۔

**س: کوڈ کے نمونے کام نہیں کر رہے**
ج: یقینی بنائیں کہ آپ نے مخصوص نمونے کی README میں دی گئی سیٹ اپ ہدایات پر عمل کیا ہے۔ تصدیق کریں کہ انحصارات کے درست ورژن نصب ہیں۔

**س: تصاویر دکھائی نہیں دے رہیں**
ج: تصدیق کریں کہ تصویر کے راستے نسبتی ہیں اور ان میں فارورڈ سلیش استعمال کیے گئے ہیں۔ تصاویر اس ڈائریکٹری میں ہونی چاہییں `images/` ڈائریکٹری میں یا `translated_images/` مقامی زبان والے ورژنز کے لیے۔

### کارکردگی سے متعلق نکات

- ترجمے کا ورک فلو مکمل ہونے میں کئی منٹ لگ سکتے ہیں
- بڑی تصاویر کو commit کرنے سے پہلے بہتر بنائیں
- انفرادی مارک ڈاؤن فائلوں کو محدود موضوع اور مناسب حجم تک رکھیں
- بہتر پورٹیبلٹی کے لیے نسبتی لنکس استعمال کریں

### پروجیکٹ کی حکمرانی

یہ پروجیکٹ Microsoft کے اوپن سورس طریقوں پر عمل کرتا ہے:
- کوڈ اور دستاویزات کے لیے MIT License
- Microsoft Open Source Code of Conduct
- تعاون کے لیے CLA درکار ہے
- سکیورٹی کے مسائل: SECURITY.md کے رہنما اصولوں پر عمل کریں
- معاونت: مدد کے وسائل کے لیے SUPPORT.md دیکھیں

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
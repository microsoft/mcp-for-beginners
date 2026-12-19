# MCP 2026-07-28 کی منتقلی کی فہرست

اس سبق کا ہدف ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**فہرست کی تاریخ:** 2026-12-04.
**بنیادی معیار:** `752147d06c4577ba597d187625e29159ffa7b783`.
**حالت:** فہرست میں پرت 1 کی منتقلی، پرت 2 میں ہٹانا، اور پرت 3 کے نمونوں کے نتائج شامل ہیں؛
یہ پوری ریپوزٹری کی تکمیل کا سرٹیفکیٹ نہیں ہے۔
پرت 1 (منتقلی) کے نتائج درج ہیں
[پرت 1 کے نتائج](#layer-1-outcomes-migration-pr)۔ اصل حذفیاں درج ہیں
میں [حذف کرنے کا رجسٹر](#removal-ledger) اور
[پرت 2 کے نتائج](#layer-2-outcomes-removal-pr)۔ نئے قابلِ اجرا نمونے اور
باقی خلا درج ہیں [پرت 3 کے نتائج](#layer-3-outcomes-feature-pr).

## دائرۂ کار اور طریقۂ کار

ریپوزٹری کی کسی فائل میں ترمیم سے پہلے، تمام 13,887 زیرِ نگرانی راستوں کی فہرست بنائی گئی۔
تمام متنی فائلوں، بشمول ہر زیرِ نگرانی ترجمے، میں مطلوبہ پیٹرنز تلاش کیے گئے:
ورژن، لائف سائیکل، Roots، Sampling، Logging، ٹرانسپورٹ، Tasks، اور پیش رفت
کے پیٹرنز۔ انحصار کے مینی فیسٹس کی فہرست کلیدی الفاظ کے نتائج سے الگ بنائی گئی۔
فہرست میں 77 مینی فیسٹس، انگریزی سبق کے 160/نمونہ README یا ماڈیول
Markdown اندراجات، پرانی یا نئی پروٹوکول اصطلاحات سے میل کھاتی 156 انگریزی فائلیں، اور
55 زبانوں کی ڈائریکٹریز میں 2,896 ملتی جلتی ترجمہ شدہ فائلیں ملیں۔
یہ فائلوں کی گنتیاں ہیں، خراب نمونوں کی گنتیاں نہیں۔

تلاش میں یہ بھی شامل تھے `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`، سیشن اسٹورز،
چپچپا روٹنگ، `roots/list`, `list_roots`, `listRoots`، roots کال بیکس/کی تبدیلی
کی اطلاعات، `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`، وسائل کی سبسکرپشنز، `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`، اور کلائنٹ سے سرور کی طرف پیش رفت۔
ایکسٹینشن سیٹ میں نوٹ بکس، اسکرپٹس، مینی فیسٹس اور لاک فائلیں بھی شامل تھیں۔

زیادہ تر نمونے پہلے کی تبدیلیوں میں پہلے ہی پورٹ کیے جا چکے ہیں۔ کسی لفظ کا ملنا
پرانے وائر رویے کا ثبوت نہیں۔ مثال کے طور پر، منفی ٹیسٹ تصدیق کرتے ہیں کہ ہٹایا گیا
ہیڈر موجود نہیں؛ Apps سبق میں ایک عام ٹول ہے جس کا نام `ping`ہے؛ اور Java
استعمال کرتا ہے `initialize` ایک کلید جنریٹر کے لیے۔ ان میں سے کوئی بھی پروٹوکول کیپ الائیو نہیں ہے۔

## مستند ماخذ اور درخواست سے اختلافات

نمونوں کی درجہ بندی سے پہلے پڑھیں:

- [حتمی تبدیلیوں کا ریکارڈ](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [فرسودہ خصوصیات کی رجسٹری](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [ریلیز امیدوار کا بلاگ](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Python SDK کی فرسودگیاں](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [موجودہ منتقلی کا سبق](../01-CoreConcepts/mcp-2026-07-28.md)
- [حتمی ورژننگ قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [حتمی MRTR قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Tasks ایکسٹینشن](https://modelcontextprotocol.io/extensions/tasks)

| درخواست کردہ فیچر گروپ | تصدیق شدہ حالت اور نفاذی نتیجہ |
| --- | --- |
| ہینڈشیک، پروٹوکول سیشن ہیڈر، پروٹوکول کیپ الائیو | جدید کور سے ہٹا دیے گئے؛ منفی ٹیسٹ اور دانستہ مطابقتی دستاویزات برقرار رکھیں، نہ کہ فعال تجویز کردہ استعمال۔ |
| Roots، Sampling، Logging کی صلاحیتیں | فرسودہ، ہٹائی نہیں گئیں؛ ہٹانے کا سب سے ابتدائی اہل وقت 2027-07-28 یا اس کے بعد کا ریویژن ہے۔ نئی مثالوں میں انہیں متعارف نہ کریں۔ |
| Sampling کا متبادل | معیاری رجسٹری براہِ راست provider APIs تجویز کرتی ہے۔ MRTR اب بھی فرسودہ Sampling payload کی ترسیل بدلتا ہے؛ یہ Sampling کو فعال، غیر فرسودہ فیچر نہیں بناتا۔ موجودہ براہِ راست provider مثالوں کو ترجیح دیں۔ |
| Elicitation | MRTR استعمال کریں۔ حتمی `inputRequests` قدروں میں شامل ہیں `method` اور `params`؛ RC بلاگ کی فرسودہ `type`/`schema` ساخت نقل نہ کریں۔ |
| Roots کا متبادل | واضح tool arguments، resource URIs، یا server configuration استعمال کریں۔ سرایت شدہ Roots درخواست مطابقتی معاونت ہے، ترجیحی نیا ڈیزائن نہیں۔ |
| درخواست کا میٹاڈیٹا | پروٹوکول ورژن اور کلائنٹ کی صلاحیتیں لازمی ہیں؛ کلائنٹ کی شناخت SHOULD ہے، MUST نہیں۔ ان مثالوں میں شناخت بھیجیں۔ یہ توثیق نہیں ہے۔ |
| دریافت اور HTTP روٹنگ | دریافت نافذ کریں؛ HTTP ہیڈرز میں میتھڈ اور پروٹوکول ورژن کی عکاسی کریں۔ `Mcp-Name` نامزد آپریشنز پر لاگو ہوتا ہے، ہر RPC پر بلا امتیاز نہیں۔ |
| نتائج اور کیش اشارے | عام بنیادی نتائج استعمال کرتے ہیں `complete`؛ MRTR استعمال کرتا ہے `input_required`کیش کیے جا سکنے والے مکمل شدہ دریافت/فہرست/کے نتائج کے لیے لازم ہے `ttlMs` اور `cacheScope`؛ ہر نتیجہ کیش نہیں کیا جا سکتا۔ |
| Tasks | ایکسٹینشن متعارف کراتا ہے `resultType: "task"`۔ اسے برقرار رکھیں، ہر جواب کو `complete`میں تبدیل نہ کریں۔ get/update/cancel؛ ہٹائے گئے list/نتیجہ آپریشنز متبادل نہیں ہیں۔ |
| اطلاعات اور اسٹریمنگ | تبدیلیوں کے لیے رضامندی سے فعال کردہ POST-جواب سبسکرپشنز استعمال کریں۔ پیش رفت سرور سے کلائنٹ کی طرف اور درخواست کے دائرے تک محدود ہے۔ کوئی الگ GET یا ایونٹ دوبارہ چلانے کی/بحالی نہیں۔ |
| لاگز | stderr پر زبان کی لاگنگ اور OpenTelemetry کو ترجیح دیں۔ فی درخواست پروٹوکول لاگنگ اب بھی فرسودہ مطابقتی رویہ ہے، مشاہدہ پذیری کی نئی مثال نہیں۔ |
| اختیار دینا اور اسکیما | کوڈ کی واپسی سے پہلے موجود issuer کی توثیق کریں؛ اسناد کو issuer سے منسلک کریں؛ DCR پر/پیشگی رجسٹریشن کے بجائے CIMD کو ترجیح دیں۔ مقامی حوالوں اور محدود توثیق سمیت، حقیقی JSON Schema 2020-12 معاونت استعمال کریں۔ |
| لفظی صفر-میچ آڈٹ | برقرار ترجموں، مطلوبہ تاریخی منتقلی رپورٹ/کے وضاحتی نوٹس، منفی ٹیسٹ، اور درست سرایت شدہ مطابقتی payloads سے مطابقت نہیں رکھتا۔ خام نتائج رپورٹ کریں اور ہر استثنا کی درجہ بندی کریں؛ مفید ٹیسٹ حذف نہ کریں اور صفر بنانے کے لیے تاریخ کو ازسرِنو نہ لکھیں۔ |

فرسودہ خصوصیات کی رجسٹری کا یہ بیان کہ کوئی فیچر ہٹایا نہیں گیا *کے تحت
لائف سائیکل پالیسی* تبدیلیوں کے ریکارڈ میں درج توڑنے والی حذفیاں منسوخ نہیں کرتا۔
تاریخی ریلیز امیدوار بلاگ نہیں، حتمی specification ہی حاکم ہے۔

## SDK معاونت

پروٹوکول معاونت کا اندازہ بڑے
ورژن سے لگانے کے بجائے ریلیز نوٹس دیکھے گئے۔ معاونت کی کم از کم حد اور ریپوزٹری کا آزمودہ/مقررہ ہدف الگ الگ ہیں۔
موجودہ اہداف برقرار رکھیں، جن کا تقاضا [AGENTS.md](../AGENTS.md)کرتا ہے، بجائے اس کے کہ
پہلے سے منتقل شدہ نمونوں کو پہلی معاون ریلیز پر واپس لے جائیں۔
صرف اس وجہ سے کوئی نمونہ LEGACY نہیں کہ مقامی کمپائلر یا پیکیج مرر دستیاب نہیں۔

| SDK | ریلیز کے شواہد سے ثابت شدہ پہلی مستحکم معاونت | ریپوزٹری کا موجودہ ہدف | احتیاطی نکات |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | استعمال کریں `MCPServer` اور جدید `Client`؛ اصل دریافت ٹریفک کا معائنہ کریں۔ |
| TypeScript/JavaScript ماڈیولر SDK | [2.0.0 کور](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) اور اس سے مطابقت رکھنے والے ماڈیولر پیکیجز | 2.4.0؛ Node اڈاپٹر 2.1.2 | پرانا یک سنگی/لیگیسی اڈاپٹر ہدف نہیں ہے۔ پیکیجز کے اڈاپٹر ورژن الگ الگ ہوتے ہیں۔ |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0، net10.0 | تصدیق کریں کہ دریافت/فی درخواست مذاکرات کے ذریعے ہوتی ہے، صرف پیکیج حوالوں سے نہیں۔ |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | استعمال کریں `io.modelcontextprotocol.modern`۔ ریلیز نوٹس واضح طور پر کہتے ہیں کہ جدید کلائنٹ ایکسٹینشنز کی ابھی معاونت نہیں ہے۔ |
| Spring AI | [2.1.0؛ معاون ریلیز کی تصدیق ہو چکی ہے](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | واضح `MODERN` سرور کنفیگریشنز میں موجود ہے۔ معاونت کرنے والی ابتدائی ریلیز کی آزادانہ طور پر تصدیق نہیں ہوئی۔ |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` اکیلا اب بھی لیگیسی لائف سائیکل منتخب کرتا ہے؛ واضح دریافت لائف سائیکل استعمال کریں۔ |
| Inspector | [2.17.0 موجودہ مستحکم ریلیز](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | اس ریلیز میں سکیورٹی اصلاحات شامل ہیں۔ مرر کے پرانے ڈیفالٹ کو متبادل کے طور پر استعمال نہ کریں۔ |

## نمونوں کی فہرست اور فیصلے

آکلیوں والے راستوں میں ہمسایہ فولڈرز کی فہرست دی گئی ہے، اضافی غیر جانچے ہوئے پروجیکٹس کی نہیں۔
`ok` کا مطلب ہے کہ جامد فہرست میں کوئی فعال ممنوعہ استعمال نہیں ملا؛ عمل درآمد
اب بھی **UNVERIFIED** ہے، جب تک نیچے درج نہ ہو۔ معاونت یافتہ SDK ورژن یہ
دعویٰ نہیں کہ ہر اختیاری ایکسٹینشن نافذ ہے۔ مشترکہ ٹیسٹ مینی فیسٹس اپنے مالک نمونے کے SDK کو وراثت میں لیتے ہیں؛ صرف کلاؤڈ SDK والی مثالیں MCP سرور SDK نہیں ہیں۔
فائل

| فولڈر/سبق | زبان | SDK/استعمال شدہ خصوصیات | حالت | ہٹائی گئی (فرسودہ/ٹھیک/کیا SDK 2026-07-28 کو سپورٹ کرتا ہے؟) | Y (N + ورژن/فیصلہ) | MIGRATE (REMOVE / LEGACY / KEEP / سکیورٹی) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | TypeScript ماڈیولر SDK | جدید HTTP، CIMD، issuer کی جانچ، واضح DCR مطابقت | ٹھیک | Y، 2.4.0 | KEEP | پہلا سرور |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | C | , Spring AI، Python، Rust، TypeScript#دریافت، tools، stdio | HTTP، میٹاڈیٹا/ٹھیک | Y، 2.4.0 | Java 2.2.0 کے ساتھ 2.1.0 / KEEP / 2.3.0 / 3.12.1 / 2.4.0 | کلائنٹ |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | C | , Java، Python، Rust، TypeScript#جدید دریافت اور کیلکولیٹر کالز | ٹھیک | Y، 2.4.0 | KEEP / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | کلائنٹ فہرستیں |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | C | , Java، Python، TypeScript#جدید کلائنٹ مثالیں سوئٹس میں شامل ہیں | ٹھیک | Y، مالک سوئٹ کے مقرر کردہ ورژن | KEEP | یتیم کلائنٹ فہرست |
| `03-GettingStarted/02-client/client_example_rust.rs` | Rust | لیگیسی | اور غیر موجود ہمسایہ کیلکولیٹر راستہ `serve()` ہٹا دیا گیا | Y، rmcp 3.12.1 متبادل کو سپورٹ کرتا ہے | REMOVE: پرت 2 میں مکمل؛ قابلِ اجرا Rust حل کی نقل | ماڈل کلائنٹ |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | C | , Java، Python، Rust، TypeScript#براہِ راست provider انٹیگریشن اور tool dispatch | ٹھیک | Y، مالک مینی فیسٹس موجودہ اہداف استعمال کرتے ہیں | KEEP | VS Code |
| `03-GettingStarted/04-vscode/solution` | میزبان کنفیگریشن | مقامی کیلکولیٹر چلائیں | ٹھیک | Y، جدید سرورز کا حوالہ؛ میزبان کی معاونت الگ ہے | KEEP | Stdio |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | C | ، Python#جدید مقامی ٹرانسپورٹ | ٹھیک | Y، 2.4.0 | KEEP / 2.3.0 | Stdio |
| `03-GettingStarted/05-stdio-server/solution/typescript` | TypeScript | موجودہ ماڈیولر سرور مگر پیکیج کی فرسودہ وضاحت | ٹھیک | Y، 2.4.0 | MIGRATE: specification کا لیبل درست کریں اور قابلِ اجرا ہونے کی تصدیق کریں۔ | پرت 1 میں مکمل **وضاحت اب 2026-07-28 کہتی ہے؛ build، خام stdio وائر اور Inspector 2.17.0 کی تصدیق ہو گئی:** `package.json` نتائج دیکھیں (Streamable HTTP) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | C | ، Python#درخواست کے دائرے میں پیش رفت اور بے حالت کالز | ٹھیک | Y، 2.4.0 | KEEP / 2.3.0 | Streamable HTTP |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Java | Spring AI/جدید کلائنٹ، MODERN سرور، پیش رفت | ٹھیک | Y، 2.2.0 | Spring AI 2.1.0 / KEEP | Streamable HTTP |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Rust | واضح دریافت، بے حالت HTTP | ٹھیک | Y، 3.12.1 | KEEP | ٹول کٹ اسائنمنٹ |
| `03-GettingStarted/07-aitk/solution` | Python فہرست | کیلکولیٹر کا مربع جذر ٹول | ٹھیک | Y، حوالہ شدہ Python 2.3.0 حل | KEEP | جدید سرور |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Python | TypeScript/اسکیما اور نچلی سطح کے tool handlers | ٹھیک | Y، 2.3.0 | KEEP / 2.4.0 | مقامی bearer توثیق |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Python | TypeScript/محفوظ جدید اینڈپوائنٹ | ٹھیک | Y، 2.3.0 | KEEP / 2.4.0 | JWT لیب |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT لائبریریاں، MCP SDK نہیں | ٹوکن کی توثیق کی مشقیں | ٹھیک | ساتھ موجود جدید توثیقی نمونوں کے ذریعے Y؛ کوئی الگ MCP انحصار نہیں | KEEP | محدود دائرے کی توثیق |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Python | TypeScript/JWT ایکسیس ٹوکنز اور جدید tools | ٹھیک | Y، 2.3.0 | KEEP / 2.4.0 | کلائنٹ کے زیرِ ملکیت ماڈل درخواستیں |
| `03-GettingStarted/14-sampling/code/python` | Python | MRTR میں فرسودہ Sampling کی شمولیت، provider کال بیک، براہِ راست LLM موازنہ | فرسودہ | Y، 2.3.0؛ غیر معاون SDK کا استثنا نہیں | REMOVE: پرت 2 میں مکمل؛ براہِ راست provider اور elicitation متبادل منسلک ہیں۔ | REMOVE: پرت 2 میں مکمل؛ براہِ راست provider اور elicitation متبادل منسلک ہیں۔ |
| `03-GettingStarted/14-sampling/solution/python` | مصنوعات کی تفصیل کی اسائنمنٹ | Python | MRTR کے ذریعے وہی فرسودہ Sampling پے لوڈ | فرسودہ | Y، 2.3.0 | ہٹائیں: پرت 2 میں مکمل؛ مفید تعلیمی نکات متبادل نوٹ میں محفوظ ہیں |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript؛ ext-apps | UI وسائل، sandboxed میزبان، ایپ ٹول کالز | درست | Y، core 2.4.0؛ ext-apps 2.0.4 | رکھیں؛ ایپلیکیشن ٹول کے نام اور ہٹائے گئے core RPC میں فرق واضح کریں |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Apps لانچر | npm wrapper | چائلڈ پروجیکٹ لانچ کریں | درست | چائلڈ manifest کے ذریعے Y | رکھیں |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/provider SDK | بیرونی سروس کے ساتھ Toolbox کی دریافت | درست | Y، MCP 2.3.0؛ لائیو سروس کی تصدیق نہیں ہوئی | رکھیں |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | کیلکولیٹرز | تمام چھ اہم زبانیں | ٹولز، دریافت، جدید transports | درست | Y، موجودہ ہدف کے pins | رکھیں |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | مشترکہ جانچیں | C#، Node، Python | جدید رویے کے مثبت اور ہٹائے گئے طریقوں کے منفی دعوے | درست | نمونے کے اپنے pins کے مطابق Y | صرف ان جانچوں کو منتقل کریں جو/ہٹائے گئے نمونوں سے منسلک ہیں؛ منفی دعوے برقرار رکھیں |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | عملی تعیناتی | C#/Aspire | جدید HTTP اور سروس کے طے شدہ اصول | درست | Y، MCP 2.4.0؛ انفراسٹرکچر پروجیکٹس کا MCP پر انحصار نہیں | رکھیں |
| `04-PracticalImplementation/samples/java/containerapp` | مواد کی حفاظت | Java/LangChain4j | جدید ٹول کالز اور بیرونی حفاظتی provider | درست | Y، جدید client ترتیب دیا گیا؛ provider کے لیے اسناد درکار ہیں | رکھیں |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | عملی سرورز | JavaScript، TypeScript، Python | جدید ٹولز/وسائل/پرومپٹس | درست | Y، 2.4.0 / 2.3.0 | رکھیں |
| `04-PracticalImplementation/pagination` | صفحات بندی | Python | محدود فہرست سازی اور کرسرز | درست | مشترکہ Python 2.3.0 سوئٹ میں Y | رکھیں |
| `05-AdvancedTopics/samples` اور بنیادی requirements | مشترکہ جدید سوئٹ | Python | واضح handles، MRTR elicitation، پیش رفت، براہِ راست provider، queue transport | درست | Y، 2.3.0 | رکھیں؛ زبانوں کی کوریج الگ سے بڑھائیں |
| `05-AdvancedTopics/mcp-root-contexts` | واضح سیاق | مشترکہ Python سوئٹ | واضح دلائل/وسائل اور مجاز handles، Roots صلاحیت نہیں | درست | Y، 2.3.0 | رکھیں: پہلے ہی ایک مفید متبادل ہے |
| `05-AdvancedTopics/mcp-sampling` | براہِ راست provider کے ذریعے تخلیق | مشترکہ Python سوئٹ | Provider Responses API، protocol Sampling نہیں | درست | Y، 2.3.0 | رکھیں: registry کی تجویز کردہ متبادل صورت |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | جدید محفوظ سرور | درست | Y، 2.2.0 / 2.1.0 | رکھیں |
| `05-AdvancedTopics/web-search-mcp` | ویب تلاش | مشترکہ Python سوئٹ | تلاش کے ٹولز اور براہِ راست provider کالز | درست | Y، 2.3.0 | رکھیں |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | ایجنٹ انضمام | Python/نوٹ بک | مقامی MCP پل اور کلاؤڈ کی حد | درست | مشترکہ 2.3.0 pin کے مطابق Y؛ لائیو سروس کی تصدیق نہیں ہوئی | رکھیں |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | میزبان ایجنٹ | Provider/ایجنٹ SDKs | بیرونی toolbox کی منظوری اور ٹول کی تلاش | درست | براہِ راست MCP سرور SDK نہیں؛ بیرونی پروٹوکول کی تصدیق نہیں ہوئی | رکھیں، اور سروس کے ورژن سے متعلق احتیاطی نوٹس واضح طور پر برقرار رکھیں |
| `06-CommunityContributions/samples/python` | CSV میں تعاون | Python | جدید ٹولز اور محدود CSV اِن پٹ | درست | Y، 2.3.0 | رکھیں |
| `07-LessonsfromEarlyAdoption/samples/python` | ابتدائی اختیار کے منظرنامے | Python | جدید ٹولز اور provider سے الگ تھلگ جانچیں | درست | Y، 2.3.0 | رکھیں |
| `08-BestPractices/samples/python` | بہترین طریقۂ کار | Python | ٹول کی توثیق، محدود رویہ، جدید metadata | درست | Y، 2.3.0 | رکھیں |
| `08-BestPractices/reliability-sidecars/python` | قابلِ اعتماد ضمنی نظام | Python، MCP پر انحصار نہیں | ایپلیکیشن کی سطح پر دوبارہ کوششیں اور idempotency | درست | وائر SDK نہیں؛ جدید سرورز کے ساتھ قابلِ استعمال | رکھیں |
| `09-CaseStudy/docs-mcp/solution/python` | دستاویزات کی بازیافت | Python | جدید دستاویزی ٹولز اور مطالعاتی منصوبے | درست | Y، 2.3.0 | رکھیں |
| `09-CaseStudy/docs-mcp/solution/scenario3` | ایڈیٹر کی دستاویزات | میزبان کی ترتیب | VS Code میں بیرونی سرور | درست | بیرونی میزبان/سرور کے رویے کی تصدیق نہیں ہوئی | رکھیں |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` اور بنیادی pyproject | ورک فلو لیبز | Python | Browser/weather/GitHub ٹولز، دریافت، واضح منظوری | درست | Y، 2.3.0 | رکھیں |
| `11-MCPServerHandsOnLabs/solution` اور requirements-test | Database/RAG لیبز | Python | جدید ٹولز، MRTR، پروٹوکول لاگنگ کی فرسودہ کال | فرسودہ | Y، 2.3.0 | لاگ کا اخراج stderr میں منتقل کریں اور اس پر منحصر جانچیں اپ ڈیٹ کریں/دستاویزات۔ **پرت 1 میں مکمل:** `sales_summary` stderr میں لاگز، بذریعہ `logging`؛ وائر ٹیسٹ، پانچ لیب README فائلیں اور `VALIDATION.md` اپ ڈیٹ شدہ (نتائج دیکھیں) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` انگریزی سبق کا متن | نصاب | دستاویزات اور متن کے اندر موجود snippets | موجودہ وضاحتیں اور تاریخی/فرسودگی کے حوالے | درست | snippets پر متعلقہ SDK کی جدول لاگو کریں | باقی ماندہ تجاویز منتقل کریں/صرف نیویگیشن؛ درست انتباہات برقرار رکھیں |
| `01-CoreConcepts/mcp-2026-07-28.md` | کیا بدلا ہے | تاریخی موازنہ | جان بوجھ کر پہلے کے/بعد کے وائر نمونے | درست | قابلِ اجرا پرانا نمونہ نہیں | رکھیں؛ کبھی حذف نہ کریں |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | تاریخی شواہد | دستاویزات | پہلی ترمیمات اور درج شدہ حدود | درست | قابلِ اجرا نمونے نہیں | تاریخ محفوظ رکھیں؛ موجودہ نتائج شامل کریں |
| `translations/**`, `translated_images/**` | تیار کردہ نصاب | تیار کردہ نقول | پروٹوکول کے پرانے حوالے، جن میں پہلے ہی ہٹائے گئے انگریزی اسباق بھی شامل ہیں | فرسودہ/ہٹائے گئے حوالے | ترجمہ شدہ نثر سے SDK کی معاونت کا اندازہ نہ لگائیں | بغیر تبدیلی کے رکھیں؛ متاثرہ انگریزی ماخذ سے دوبارہ تیار کریں |

اس ابتدائی فہرست میں غیر معاون SDK کے کوئی تصدیق شدہ LEGACY نمونے نہیں ہیں۔
صرف اس لیے جدید صلاحیت رکھنے والے SDK پر غلط legacy بینر نہ لگائیں کہ عمل درآمد
اس مشین پر ناکام ہوتا ہے۔ فیچر کی معاونت نہ ہونا خلا کی جدول میں درج ہونا چاہیے۔

## حذف کا ریکارڈ

پرت 2، پرت 1 کی بنیاد سے درج ذیل فائلیں حذف کرتی ہے۔ نیچے دیے گئے راستے
تاریخی ریکارڈ ہیں، ان فائلوں کے روابط نہیں جو اب موجود نہیں۔ محفوظ شدہ
کیا بدلا ہے والا سبق اور تیار کردہ تراجم میں کوئی تبدیلی نہیں۔

| حقیقی حذف یا برقرار رکھا گیا حصہ | وجہ | اس کی جگہ کیا ہے |
| --- | --- | --- |
| حذف کریں `03-GettingStarted/02-client/client_example_rust.rs` | پرانا lifecycle؛ قابلِ اجرا جدید Rust client کی نقل ہے اور اس کا الگ manifest نہیں/ٹیسٹ اندراج؛ ایک غیر موجود ہمسایہ سرور کا حوالہ دیتا ہے | [جدید Rust حل](../03-GettingStarted/02-client/solution/rust/README.md)؛ client سبق یہ ربط برقرار رکھتا ہے اور متبادل نوٹ شامل کرتا ہے |
| حذف کریں `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | MRTR transport جدید ہے، مگر Sampling اب بھی فرسودہ ہے؛ براہِ راست provider کا موازنہ تخلیق سے متعلق موجودہ تعلیم کی نقل ہے | [براہِ راست provider کے ماڈل clients](../03-GettingStarted/03-llm-client/README.md), [براہِ راست تخلیق](../05-AdvancedTopics/mcp-sampling/README.md)، اور [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| حذف کریں `03-GettingStarted/14-sampling/solution/README.md` اور `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | مصنوعات کی اسائنمنٹ اسی فرسودہ صلاحیت کو دہراتی ہے اور حذف کردہ provider helper پر منحصر ہے | [سبق کا متبادل نوٹ](../03-GettingStarted/14-sampling/README.md)؛ نہ نقل شدہ اسائنمنٹ، نہ مستقبل میں ٹوٹا ہوا نمونہ ربط |
| سے سبق کے حصے اور snippets ہٹائیں `03-GettingStarted/14-sampling/README.md` | پرانے متن میں غلط طور پر بتایا گیا تھا کہ MRTR سے Sampling موجودہ ہو جاتا ہے | موجودہ راستے پر مختصر متبادل نوٹ، براہِ راست provider کے ذریعے/موجودہ elicitation اور ضابطہ جاتی فرسودگی کے/تبدیلیوں کے لاگ کے روابط |
| حذف کریں `03-GettingStarted/tests/python/test_sampling.py`؛ صرف صلاحیت سے آزاد حفاظتی جانچیں متبادل کے طور پر رکھیں | نمونے سے مخصوص فہرست/provider کی جانچوں کا اب کوئی متعلقہ نمونہ نہیں؛ غیر متعلقہ تسلسل کے تحفظ کو حذف کرنے سے کوریج کم ہو جائے گی | [صرف ٹیسٹ کے لیے elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR کی regression جانچیں](../../../03-GettingStarted/tests/python/test_mrtr.py)، اور پہلے سے موجود [براہِ راست provider کی جانچیں](../../../03-GettingStarted/tests/python/test_llm.py); `test_auth.py` مصدقہ subject کی پابندی برقرار رکھتی ہیں |
| علیحدہ Roots/Module 05 میں Sampling سبق کے فولڈر کے نام | حذف کے امیدوار نہیں: مواد پہلے ہی واضح سیاق سکھاتا ہے/براہِ راست APIs | موجودہ متبادل برقرار رکھیں اور فرسودگی کے نوٹس واضح کریں |
| نام کا Apps application tool `ping` | حذف کردہ core RPC نہیں؛ عام `tools/call` نام ایپلیکیشن کی طرف سے متعین ہوتے ہیں | Apps کی فعالیت برقرار رکھیں؛ الجھن سے بچنے کے لیے صرف ضرورت پڑنے پر وضاحت کریں یا نام بدلیں |

کل 15 فائلیں حذف کی گئیں: Rust کی فہرست، سبق 14 کی 13 کوڈ/دستاویزات کی فائلیں
اور Sampling ٹیسٹ فائل۔ سبق کا راستہ مختصر نوٹ کی صورت میں برقرار ہے۔
SDK کے ورژنز تبدیل نہیں ہوئے؛ دو متروک manifests ہٹانا ورژن کی تبدیلی نہیں۔

آنے والی نیویگیشن کے لیے اصلاحات: بنیادی `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`، client اور جدید سرور کے اسباق، Apps
نیویگیشن، مشترکہ Python ٹیسٹ دستاویزات، اور موجودہ `changelog.md`
اندراج۔ تاریخی تبدیلیوں کے لاگ میں/آڈٹ کے راستے کے حوالے تاریخ کے طور پر ہیں، فعال
روابط یا ہدایات نہیں۔ `.github/samples.json` اب ان میں سے کسی کو بھی رجسٹر نہیں کرتا
حذف کردہ نمونہ؛ دستاویزی snippets کی جانچ اب متبادل نوٹ میں Python fences کی توقع نہیں کرتی
اور CI کے انتخاب کی regression جانچیں متروک roots کو مسترد کرتی ہیں۔

تسلسل کی سالمیت، میعاد ختم ہونا، درخواست/caller کی پابندی، اور یکساں replay
حقیقی SDK elicitation کے ذریعے بدستور جانچے جاتے ہیں۔ صرف ٹیسٹ کا fixture کوئی
نیا خلا والا نمونہ، production منظوری کا نظام، یا پرت 3 کا متبادل نہیں۔

## نصاب کا نقشہ

زبانوں سے مراد قابلِ اجرا ماخذ یا دکھائے گئے snippets ہیں، تراجم نہیں۔
Module 03 عام طور پر Python، TypeScript، C#، Java اور Rust کی معاونت کرتا ہے؛ اس کا JavaScript
کیلکولیٹر بھی ایک بنیادی مثال ہے۔ Module 05 زیادہ تر Python کے علاوہ Java
OAuth اور Python/C# میزبان ایجنٹس پر مشتمل ہے۔ ذیل میں زبانوں کی عدم موجودگی SDK کی ناکامی نہیں۔

| ماڈیول/سبق | تصورات | زبانیں یا شکل |
| --- | --- | --- |
| 00 تعارف؛ اصطلاحات کی فہرست | میزبان، clients، سرورز، اصطلاحات | تصوری |
| 01 بنیادی تصورات؛ کیا بدلا ہے | ٹولز/وسائل/پرومپٹس، metadata، دریافت، تاریخی فرق | Python، JavaScript، C#، Java کے snippets؛ منتقلی کے خاکے |
| 02 سیکیورٹی؛ سیکیورٹی کنٹرولز؛ بہترین طریقۂ کار اور فوری حوالہ صفحات | اجازت کی حدود، prompt injection، اعتماد، scopes | تصورات، TypeScript CIMD نمونہ |
| 02 Azure Content Safety اور نفاذ کی رہنمائی | Provider کی حفاظتی حد | عملی نمونوں سے منسلک تصورات |
| 03.01 پہلا سرور | ٹولز اور transports | Python، TypeScript، C#، Java، Rust |
| 03.02 Client | دریافت، ٹولز کی فہرست/کال کرنا | Python، TypeScript، C#، Java، Rust |
| 03.03 LLM client | Client کے زیرِ انتظام براہِ راست provider انضمام | Python، TypeScript، C#، Java، Rust |
| 03.04 VS Code | میزبان کی ترتیب | JSON اور قابلِ اجرا سرور کے روابط |
| 03.05 Stdio | مقامی عمل کا transport، stderr کا نظم | Python، TypeScript، C# |
| 03.06 HTTP streaming | بے حالت HTTP، درخواست کے دائرے میں پیش رفت | Python، C#، Java، Rust |
| 03.07 Toolkit | میزبان/ماڈل کے تجربات | Python اسائنمنٹ اور میزبان سے متعلق رہنمائی |
| 03.08 جانچ | وائر دعوے اور provider mocks | مشترکہ Python، Node، C#، Java، Rust سوئٹس |
| 03.09 تعیناتی | بے حالت تعیناتی اور اجازت | تصوری |
| 03.10 جدید | نچلی سطح کے ٹولز اور توثیق | Python، TypeScript |
| 03.11 سادہ توثیق | Bearer/JWT رسائی ٹوکنز، scopes | Python، TypeScript |
| 03.12 میزبان | میزبان کے لیے مخصوص ترتیب | JSON اور رہنمائی |
| 03.13 Inspector | ٹول کی دریافت، اجرا، ڈیبگنگ | Inspector کے کمانڈز |
| 03.14 Sampling کا متبادل نوٹ | براہِ راست provider اور elicitation کے حوالے؛ پرت 2 میں فرسودہ سبق ہٹا دیا گیا | صرف حوالہ؛ قابلِ اجرا Sampling ڈیمو نہیں |
| 03.15 Apps | UI resource، ٹولز، sandboxed میزبان | صرف TypeScript |
| 03.16 Foundry Toolbox | بیرونی toolbox ٹولز | Python؛ کلاؤڈ درکار ہے |
| 03.17 بے حالت core | دریافت، metadata، واضح handles، باری باری سننے والے، نجی cache اشارے | Python، TypeScript، C# |
| 03.18 متعدد round-trip اِن پٹ | Elicitation، صارف کے فیصلے، محفوظ حالت، دوبارہ کوشش کے IDs، replay کی حدود | Python، TypeScript، C# |
| 03 کیلکولیٹرز | ٹول کے نفاذ، خامیاں، جدید وائر جانچیں | Python، TypeScript، JavaScript، C#، Java، Rust |
| 04 عملی نفاذ؛ صفحات بندی | ٹولز/وسائل/پرومپٹس، مواد کی حفاظت، تعیناتی، صفحات بندی | Python، TypeScript، JavaScript، C#، Java؛ Python میں صفحات بندی |
| 05.01 انضمام | Provider کی حدود | مشترکہ Python |
| 05.02 ملٹی موڈل | مقررہ نوعیت کی تصویر/آڈیو/متن کا مواد | مشترکہ Python |
| 05.03 OAuth | OAuth سے محفوظ جدید MCP | Java/Spring AI |
| 05.04 واضح سیاق | اجازت یافتہ دلائل، resource URIs، میعاد ختم ہونے والے handles | مشترکہ Python |
| 05.05 روٹنگ | ایپلیکیشن روٹنگ؛ header سے متعلق رہنمائی | مشترکہ Python؛ قابلِ اجرا header gateway نہیں |
| 05.06 براہِ راست تخلیق | براہِ راست provider API، بجٹس، ناکامی کا نظم | مشترکہ Python |
| 05.07 اسکیلنگ | ریپلیکس اور ایپلیکیشن کی حالت | تصوری؛ چلانے کے قابل راؤنڈ رابن مثال نہیں |
| 05.08 سیکیورٹی | ہر آپریشن کی اجازت | Python لنکس اور رہنمائی |
| 05.09 ویب تلاش | فراہم کنندہ پر مبنی ٹولز | Python |
| 05.10 حقیقی وقت کی اسٹریمنگ | محدود پیش رفت/منسوخی | مشترکہ Python؛ چلانے کے قابل سبسکرپشن مثال نہیں |
| 05.11 حقیقی وقت کی تلاش | سیاق و سباق سے آگاہ سوالات | مشترکہ Python |
| 05.12 Entra | شناخت اور اجازت | رہنمائی؛ کلاؤڈ کی حدود |
| 05.13 Foundry ایجنٹ انضمام | MCP برج اور فراہم کنندہ کی علیحدگی | Python/نوٹ بک |
| 05.14 سیاق و سباق کی انجینئرنگ | سیاق و سباق کے بجٹ اور بازیافت | مشترکہ Python |
| 05.15 حسب ضرورت ٹرانسپورٹ | عمل کے اندر قطار، جس میں حقیقی MCP پیغامات منتقل ہوتے ہیں | Python |
| 05.16 پروٹوکول کی خصوصیات | دریافت، MRTR کی درخواست، پیش رفت، کیش اشارے | مشترکہ Python |
| 05.17 مخالف ایجنٹس | مشترکہ ٹولز، استدلال کے متضاد کردار | مشترکہ Python |
| 05.18 ہوسٹڈ ایجنٹ | ٹول باکس کی دریافت، منظوری، ٹول کی تلاش | Python، C#؛ کلاؤڈ درکار ہے |
| 06 کمیونٹی | شراکت کا ڈیزائن اور محدود CSV ٹولز | Python |
| 07 ابتدائی اختیار؛ Microsoft سرورز | منظرناموں کے سمجھوتے اور ہوسٹ/سروس کی حدود | Python منظرنامے اور تصوری رہنمائی |
| 08 بہترین طریقے؛ اعتبار کے ضمنی اجزا | توثیق، دوبارہ کوششیں، idempotency، منسوخی | Python |
| 09 کیس اسٹڈی اشاریہ | پروڈکشن کے نمونے اور احتیاطی نکات | تصوری |
| 09 Azure DevOps/YouTube | بیرونی خودکاری اور تحریر کی منظوری | تصوری/بیرونی |
| 09 API Management | API سے ٹول تک گیٹ وے | بیرونی/کلاؤڈ سے متعلق رہنمائی |
| 09 Docs MCP، منظرنامے 1-3 | بازیافت، مطالعاتی منصوبے، ایڈیٹر انضمام | Python اور ہوسٹ کی ترتیب |
| 09 Publora | دور سے اشاعت اور اجازت | بیرونی سروس سے متعلق رہنمائی |
| 09 سفری ایجنٹس | ایجنٹ آرکیسٹریشن | بیرونی نمونے سے متعلق رہنمائی |
| 10 لیب 1 | ماڈلز اور ہوسٹس | ٹول کٹ کی ترتیب |
| 10 لیب 2 | براؤزر ٹولز اور ماڈل کلائنٹ | Python |
| 10 لیب 3 | موسم کا سرور اور Inspector | Python |
| 10 لیب 4 | مجاز GitHub/VS Code خودکاری | Python |
| 11.00 تعارف | ڈیٹابیس انضمام | مشترکہ Python ریٹیل حل |
| 11.01 آرکیٹیکچر | ریپوزٹری/فراہم کنندگان کی حدود | مشترکہ Python ریٹیل حل |
| 11.02 سیکیورٹی | اسٹور کی اجازت اور ملٹی ٹیننسی | مشترکہ Python ریٹیل حل |
| 11.03 سیٹ اپ | انحصار اور مقامی سروسز | Python، SQL، کنٹینرز |
| 11.04 ڈیٹابیس | اسکیما، قطار کی سیکیورٹی، ویکٹرز | SQL |
| 11.05 MCP سرور | جدید لائف سائیکل اور MRTR | Python |
| 11.06 ٹولز | محدود ریٹیل سوالات | Python |
| 11.07 معنوی تلاش | ایمبیڈنگ کی حد اور بازیافت | Python، PostgreSQL/pgvector |
| 11.08 جانچ | پروٹوکول اور ڈیٹابیس انضمام | Python |
| 11.09 VS Code | مقامی ہوسٹ کی ترتیب | JSON |
| 11.10 تعیناتی | محفوظ ریموٹ حد | رہنمائی؛ مقامی نمونہ stdio ہے |
| 11.11 نگرانی | ایپلیکیشن لاگز اور میٹرکس | Python؛ پروٹوکول لاگنگ کو منتقل کرنا ضروری ہے |
| 11.12 بہترین طریقے | اجازت، ناکامی سے نمٹنا، آپریشنز | مشترکہ Python حل |
| 12 ٹولنگ؛ 12.01 Copilot ایپ | ہوسٹ سیٹ اپ اور ٹول کی منظوری | ترتیب اور رہنمائی |

## کمیوں کا تجزیہ

P1 بنیادی سرور ہے/کلائنٹ کی درستی اور ہٹائے گئے تدریسی مواد کی جگہ نئے مواد کا اضافہ۔
P2 اختیاری توسیعات، عملی گہرائی، اور اضافی زبانوں میں برابری ہے۔
P3 اضافی تدریسی مواد ہے۔ مجوزہ راستے تب تک لنکس نہیں جب تک وہ موجود نہ ہوں۔
پورے ریپوزٹری میں ماخذ کی تلاش سے کوئی واضح طور پر چلانے کے قابل `subscriptions/listen`,
`tasks/get`, `tasks/update`, `traceparent`، یا JSON Schema `2020-12` مشق نہیں ملی۔
SDK کی ضمنی معاونت، اس خصوصیت پر مشتمل سبق کے برابر نہیں۔

| تصور | کیا فی الحال شامل ہے؟ (کہاں) | کمی | مجوزہ نمونہ | ہدف ماڈیول | زبانیں | ترجیح (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| بغیر حالت کی درخواستیں اور واضح ہینڈلز | [03.17](../03-GettingStarted/17-stateless-core/README.md)، پرت 3 میں شامل | تین زبانوں کے لیے مکمل؛ تقسیم شدہ پائیدار ذخیرہ دائرۂ کار سے باہر ہے | مشترکہ ایپلیکیشن اسٹور، واضح باسکٹ ہینڈل، دو لسنرز، افینیٹی نہیں | 03 | Python، TypeScript، C# | P1 |
| دریافت اور ورژن کا انتخاب | [03.17](../03-GettingStarted/17-stateless-core/README.md)، پرت 3 میں شامل | تین زبانوں کے لیے مکمل؛ Python کے عین پن CI میں تصدیق شدہ | حقیقی STDIO دریافت، غیر معاون ابتدائی ورژن کی غلطیاں، HTTP بحالی، صرف جدید SDK کلائنٹس | 03 | Python، TypeScript، C# | P1 |
| MRTR درخواست | [03.18](../03-GettingStarted/18-multi-round-trip/README.md)، پرت 3 میں شامل | تین زبانوں کے لیے مکمل؛ Python کے عین پن CI میں تصدیق شدہ | غیر حساس صارف کی معلومات، قبول/انکار/منسوخی، محفوظ حالت، عین بازگشت اور نئی IDs | 03 | Python، TypeScript، C# | P1 |
| Roots کا متبادل | [03.17](../03-GettingStarted/17-stateless-core/README.md)، پرت 3 میں شامل | تین زبانوں کے لیے مکمل | عام آرگیومنٹس کے طور پر اجازت شدہ دستاویز کیز؛ من مانے راستے یا Roots صلاحیت نہیں | 03 | Python، TypeScript، C# | P1 |
| Sampling کا متبادل | 03.03 میں براہ راست فراہم کنندہ کلائنٹس؛ 05.06 میں جنریشن؛ [متبادل کا نوٹ](../03-GettingStarted/14-sampling/README.md) | دوبارہ استعمال اور نئے، تمام زبانوں میں مشترکہ صارف ان پٹ سے مکمل/سیاق و سباق کے لنکس | Sampling پے لوڈ کا کوئی نقل شدہ نمونہ نہیں؛ MRTR، Sampling کو دوبارہ غیر متروک نہیں کرتا | 03 اور 05 | موجودہ Python، TypeScript، C#، Java، Rust کلائنٹس | P1 |
| تبدیلی کی سبسکرپشنز | پروٹوکول اور/اسٹریمنگ اسباق میں نثری وضاحت | چلانے کے قابل آپٹ اِن اسٹریم، توثیق، نوٹیفکیشن ٹیگنگ، منقطع ہونے پر صفائی موجود نہیں | `mcp-subscriptions` | 05 | Python، TypeScript، C# ماخذ کی تصدیق کے بعد | P2 |
| Tasks توسیع | بنیادی تصورات اور منتقلی کے سبق کی نثری وضاحت | چلانے کے قابل پائیدار ٹاسک/حاصل کریں/اپ ڈیٹ کریں/منسوخی کا لائف سائیکل موجود نہیں | `mcp-tasks` واضح توسیعی گفت و شنید اور اختتامی غلطیوں کے ساتھ | 05 | Python، TypeScript، C# ماخذ کی تصدیق کے بعد؛ Java 2.2 میں جدید کلائنٹ توسیع کی کمی کی تصدیق ہوئی | P2 |
| MCP ایپس | چلانے کے قابل TypeScript سرور/03.15 میں ہوسٹ | Python/C# برابری اور ہوسٹ میٹرکس | موجودہ سبق کو بڑھائیں، ایک اور TypeScript نقل نہ بنائیں | 03.15 | Python، C# صرف اس صورت میں جب توسیعی SDK APIs کی تصدیق ہو | P2 |
| کیش کا دائرہ اور روٹنگ ہیڈرز | [03.17](../03-GettingStarted/17-stateless-core/README.md) گیٹ وے اور وائر چیکس | ہیڈر کی یکسانیت/نجی صفر TTL اشارے شامل ہیں؛ کیش ہٹ کی علیحدگی ابھی مؤخر ہے | کیش کے نفاذ یا آزمودہ کیش کے دوبارہ استعمال کا کوئی دعویٰ نہیں | 03/05 | Python، TypeScript، C# | ماخذ کی تصدیق کے بعد |
| OpenTelemetry اور stderr | stderr لاگرز اور نگرانی کی نثری وضاحت | ٹریس سیاق و سباق کی ترسیل کی مشق موجود نہیں؛ ریٹیل اب بھی متروک پروٹوکول لاگز خارج کرتا ہے | `mcp-observability`، واضح `_meta` سیاق و سباق اور stderr کی گرفت | 05 | Python، TypeScript، C# ماخذ کی تصدیق کے بعد | P2 |
| اجازت کو مضبوط بنانا | TypeScript CIMD نمونہ اور issuer ٹیسٹس | اضافی زبانوں میں برابری؛ بیرونی تصدیقی سروس کی آزمائش فرض نہیں کی جا سکتی | موجودہ تصدیقی سبق بڑھائیں، اس کی نقل نہ بنائیں | 02 | Python، C# تصدیق شدہ auth SDK معاونت کے بعد | P2 |
| مکمل JSON Schema 2020-12 | عام طور پر تخلیق کردہ اسکیما | مرتکز `$defs`/`$ref`/ترکیب اور غیر آبجیکٹ آؤٹ پٹ کا مظاہرہ موجود نہیں | `mcp-json-schema` صرف مقامی حوالہ حل کاری اور توثیق کی حدود کے ساتھ | 05 | Python، TypeScript، C# ماخذ کی تصدیق کے بعد | P2 |
| منتقلی سے پہلے/منتقلی کے بعد | محفوظ 01 میں تبدیلیوں کا سبق | ساتھ ساتھ منتقلی کا چلانے کے قابل تقابلی فرق موجود نہیں | متبادل مثالوں کی توثیق کے بعد موجودہ سبق میں وضاحتی فرق شامل کریں | 01 | پہلے Python؛ پرانی سفارشات دوبارہ نہ لائیں | P3 |

## تصدیق کا منصوبہ اور شواہد

**فہرست سازی مکمل:** تمام ٹریک شدہ فائلوں کا اسکین، SDK مینی فیسٹس، انگریزی موضوعاتی نقشہ،
سرکاری وضاحت سے موازنہ، اور ریلیز نوٹس میں معاونت کی جانچ۔
**پرت 1 کے نفاذ کے شواہد:** درج ہیں
[پرت 1 کے نتائج](#layer-1-outcomes-migration-pr)۔ پرت 1 میں جن نمونوں کو
تبدیل نہیں کیا گیا، انہیں دوبارہ نہیں چلایا گیا، اور ریپوزٹری میں ٹیسٹ کے سابقہ دعوے نئے
شواہد نہیں ہیں۔

ابتدائی ماحول کی جانچ میں صرف Windows Store کا Python لانچر ملا، PATH میں
Node/npm/Java/Maven/یا Rust کمانڈز نہیں ملیں، اور .NET لانچر نے کسی نصب شدہ
SDK کی اطلاع نہیں دی۔ Python کی فہرست بنانے کی کوشش شروع نہ ہو سکی، کیونکہ Python عمل شروع ہی نہیں ہوا،
اسے روک دیا گیا؛ مکمل فہرست PowerShell/کے ذریعے بنائی گئی۔
ٹھوس ٹول کی کمی سامنے آنے کے بعد الگ تھلگ ٹول فراہم کرنے کی کوشش کریں، مشترکہ مشین کی ترتیبات
بدلے بغیر۔ غیر دستیاب رن ٹائم کا الزام
sandbox پر نہ لگائیں اور نمونے کو غلط طور پر LEGACY کا لیبل نہ دیں۔

ہر تبدیل شدہ/یا نئے نمونے کے لیے درج کریں: عین SDK/رن ٹائم، بلڈ/ٹیسٹ کمانڈ،
ایگزٹ کوڈ، پروٹوکول/ورژن کی غلطیاں، درخواست کا میٹاڈیٹا، `resultType`, کیش اشارے،
اس کی نمایاں کردہ خصوصیات، اور Inspector 2.17.0 کا نتیجہ۔ فرسودگی کی تنبیہات پر ناکام قرار دیں۔
خام HTTP کے لیے مطلوبہ ہیڈرز کی توثیق کریں اور یقینی بنائیں کہ پروٹوکول سیشن کی کوئی حالت موجود نہ ہو۔
صرف ٹیسٹس میں فراہم کنندہ کی حدود کی نقل کریں؛ فعال فراہم کنندہ کی جانچ الگ رپورٹ کریں۔
تصدیق کے لیے شروع کیے گئے ہر عمل کو صاف طور پر بند کریں۔

انگریزی اور ترجموں میں مقامی لنک ہدف اور فریگمنٹ کی توثیق کریں،
اور پہلے سے موجود ترجمہ شدہ ناکامیوں کو نئی خرابیوں سے الگ رکھیں۔ ترجمہ فائلوں
کی دستی مرمت نہیں کی جا سکتی۔ بیرونی لنکس کی دستیابی نیٹ ورک کی الگ
جانچ ہے؛ صرف نحو کے لیے Markdown grep، لنک چیکر نہیں ہے۔
جب تک کوئی زمرہ جانچ سے محروم یا ناکام ہو، ٹوٹے ہوئے لنکس کی تعداد صفر ہونے کا دعویٰ نہ کریں۔

## پرت 1 کے نتائج (منتقلی PR)

تاریخ: 2026-12-04۔ برانچ `leestott-migrate-samples-mcp-2026-07-28`.

### کی گئی تبدیلیاں

| راستہ | تبدیلی | وجہ |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` لاگز `sales_summary row_count=<n>` Python کے ذریعے `logging` (stderr) کے بجائے `ctx.session.send_log_message` | پروٹوکول Logging صلاحیت 2026-07-28 کو متروک قرار دی گئی؛ SDK ہیلپر نے بنیادی رن میں `MCPDeprecationWarning` (4 تنبیہات دیں) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | کالز `logging.basicConfig(level=logging.INFO)` ٹیسٹ سرور کے انٹری پوائنٹ میں | stderr لائن کو وائر ٹیسٹ میں قابلِ مشاہدہ بنائیں |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | `wire` فکسچر stderr پکڑتا ہے؛ `test_wire_mrtr_and_stderr_logging` نہ ہونے کی تصدیق کرتا ہے `notifications/message` یہاں تک کہ `io.modelcontextprotocol/logLevel: info`، stderr لائن کی تصدیق کرتا ہے، اور تصدیق کرتا ہے کہ دوبارہ کوشش پر کوئی لاگ نوٹیفکیشن نہیں بھیجا جاتا | اس دعوے کی جگہ لیتا ہے کہ پروٹوکول لاگ نوٹیفکیشن موصول ہوتی ہے |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | سبق کا متن اب کہتا ہے کہ آپریٹر لاگز stderr پر جاتے ہیں اور پروٹوکول لاگ نوٹیفکیشنز خارج نہیں کی جاتیں؛ `08-Testing` ایک `-W error` pytest کمانڈ | انگریزی اسباق کو کوڈ کے مطابق رکھیں |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | اپ ڈیٹ شدہ قطاریں اور ایک ذیلی حصہ، "2026-12-04 کی دوبارہ توثیق" | انحراف اور شواہد درج کریں |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` بتاتا ہے کہ تاریخ 2026-07-28 ہے (تاریخ 2025-11-25 تھی) | پرانا لیبل؛ کوڈ پہلے ہی استعمال کر رہا تھا `serveStdio` کے ساتھ `legacy: "reject"` |
| `changelog.md` | نئی "4 دسمبر 2026" کی اندراج | اہم تبدیلیوں کے لیے ریپوزٹری کا رواج |

### SDK ورژن اپ گریڈ

کوئی نہیں۔ ہر مینی فیسٹ پہلے ہی AGENTS.md کے ہدفی پنز سے مطابقت رکھتا ہے (Python `mcp`
2.3.0، Node adapter 2.1.2 کے ساتھ TypeScript 2.4.0، C# net10.0 پر 2.4.0، Java SDK
Spring AI 2.1.0 کے ساتھ 2.2.0، `rmcp` 3.12.1، Inspector 2.17.0). معاونت کی کم از کم حدود
اوپر SDK جدول میں الگ سے دی گئی ہیں، اور کسی چیز کو پرانے ورژن پر نہیں لایا گیا۔

### تصدیق شدہ انٹری پوائنٹس (جامد جائزہ، تبدیلی درکار نہیں)

| حصہ | شواہد | نتیجہ |
| --- | --- | --- |
| TypeScript/JavaScript کلائنٹس | `versionNegotiation` 2026-07-28 پر پن کیے گئے | جدید؛ کوئی تبدیلی نہیں |
| TypeScript/JavaScript کے stdio سرورز | `serveStdio(..., { legacy: "reject" })` | جدید؛ کوئی تبدیلی نہیں |
| TypeScript/JavaScript کے HTTP سرورز | `createMcpHandler` ہر درخواست کے لیے ٹرانسپورٹ | جدید؛ کوئی تبدیلی نہیں |
| C# | ہر کلائنٹ سیٹ کرتا ہے `McpClientOptions { ProtocolVersion = "2026-07-28" }`؛ HTTP سرورز استعمال کرتے ہیں `WithHttpTransport(o => o.Stateless = true)` | جدید؛ کوئی تبدیلی نہیں |
| Java | ہر import یہ ہے `io.modelcontextprotocol.modern.*`؛ Spring AI سرور منتخب کرتے ہیں `MODERN` | جدید؛ کوئی تبدیلی نہیں |
| Rust کے stdio سرورز (`01-first-server/solution/rust`, `samples/rust`) | وہ کال کرتے ہیں `.serve(stdio())` لیکن override کرتے ہیں `supported_protocol_versions()` کو `[V_2026_07_28]` صرف۔ rmcp 3.12.1 میں `serve_server_with_ct_inner` جوابات `server/discover`، مکمل inline کے ساتھ پہلی درخواست قبول کرتا ہے `_meta`، اور رد کرتا ہے `initialize` کیونکہ `negotiate_protocol_version` کوئی ایسا ورژن نہیں ملتا جس میں handshake ہو۔ فہرست میں دی گئی احتیاط `serve()` کلائنٹ کی طرف لاگو ہوتی ہے۔ | ماخذ کے مطالعے کے مطابق جدید؛ **عملی طور پر غیر تصدیق شدہ** (Rust ٹول چین فراہم نہیں کیا گیا؛ Rust کی کوئی فائل تبدیل نہیں کی گئی) |
| Python `docs_client.py` | ڈیفالٹ `PROTOCOL_VERSION` حقیقی `send_discover`; `--legacy-server` واضح بیرونی endpoint کے لیے اختیاری ہے، stderr پر اطلاع دیتا ہے اور bundled demo کے لیے مسترد کیا جاتا ہے | جان بوجھ کر رکھا گیا مطابقتی اختیار؛ کوئی تبدیلی نہیں |
| Python `ClientSession(*streams)` میں `05-AdvancedTopics/samples/queue_transport.py` | چلایا گیا `python -W error`: دریافت میں 2026-07-28، `tools/list` اور `tools/call` کامیاب ہوتے ہیں، exit 0 | جدید؛ کوئی تبدیلی نہیں |
| یتیم `client_example_rust.rs`، lesson-14 کے نمونہ لینے والے فولڈرز | نہیں چھیڑا گیا | حذف کرنے والی تہہ سے تعلق رکھتے ہیں |

### توثیق کے شواہد

میزبان کے رن ٹائمز ایک الگ تھلگ سیشن فولڈر میں فراہم کیے گئے؛ کوئی مشترکہ
ماحول تبدیل نہیں کیا گیا۔ Python 3.13.17 (سرکاری NuGet پیکیج)، Node 26.14.0
(سرکاری `SHASUMS256.txt`) کے مقابل SHA-256 کی تصدیق کی گئی، اور npm 11.21.3۔

| جانچ | کمانڈ (بتائی گئی ڈائریکٹری سے) | نتیجہ |
| --- | --- | --- |
| درستی سے پہلے Labs کی بنیادی حالت | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` میں `11-MCPServerHandsOnLabs/solution` | 39 کامیاب، 1 چھوڑا گیا، 4 `MCPDeprecationWarning` میں سے `server.py:99` |
| فلٹر پرانا کوڈ پکڑتا ہے | پرانے `server.py` کو بحال کرکے وہی کمانڈ | 4 ناکام |
| درستی کے بعد Labs | وہی کمانڈ | 39 کامیاب، 1 چھوڑا گیا، کوئی تنبیہ نہیں (آخری اجرا 2026-12-04 16:42 UTC) |
| Labs کی تنصیب اور تالیف (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | کوئی ٹوٹی ہوئی requirements نہیں؛ exit 0 |
| TypeScript stdio کی تعمیر | `npm ci` پھر `npm run build` میں `03-GettingStarted/05-stdio-server/solution/typescript` | Exit 0 |
| TypeScript stdio کا رابطہ | stdio پر خام JSON-RPC | `server/discover` واپس کرتا ہے `resultType: "complete"` کے ساتھ `supportedVersions: ["2026-07-28"]`; `tools/list` اور `tools/call` کامیاب ہوتے ہیں؛ `ping` اور `initialize` -32601 واپس کرتے ہیں؛ stdout خالص JSON-RPC ہے |
| TypeScript stdio Inspector | Inspector 2.17.0 CLI، `--protocol-era modern`, `tools/list` اور `tools/call` | کامیاب ہوتا ہے |
| قطار کی ترسیل کا نمونہ | `python -W error queue_transport.py` میں `05-AdvancedTopics/samples` | Exit 0 |
| Markdown کی جانچ | `markdownlint-cli2` بیس کے مقابلے میں تبدیل شدہ 7 Markdown فائلوں پر | پہلے اور بعد میں 351 نتائج؛ کوئی نیا نتیجہ نہیں (سب پہلے سے موجود، زیادہ تر MD013/MD022/پرانے `changelog.md` اندراجات میں MD032) |
| مقامی روابط اور حصے | تبدیل شدہ 7 Markdown فائلوں پر اسکرپٹ | 80 مقامی روابط کی جانچ، 0 غائب، 0 خراب حصے |

### غیر توثیق شدہ آئٹمز اور رکاوٹیں

- **Labs کے ڈیٹابیس ٹیسٹ.** ایک ٹیسٹ چھوڑا جاتا ہے کیونکہ `TEST_DATABASE_URL` غیر مقرر ہے۔ کوئی فعال PostgreSQL/pgvector دستیاب نہیں تھا۔
- **مقامی `httpx2` پن.** `requirements-test.txt` 2.17.0 پن کرتا ہے؛ واحد قابل رسائی انڈیکس (Microsoft کا پرانا پیکیج پراکسی ہے) زیادہ سے زیادہ 2.16.2 تک دستیاب ہے اور `files.pythonhosted.org` اس میزبان سے TLS ہینڈشیک میں ناکام ہوتا ہے۔ مقامی Labs سوٹ 2.16.2 کے ساتھ چلا۔ TLS کو نظرانداز کرنے والے کوئی جھنڈے یا عالمی تنصیبات استعمال نہیں کی گئیں۔ **کوآرڈینیٹر کی اطلاع کے مطابق اپ اسٹریم CI کی تازہ کاری:** [تہہ 1 کا Linux Labs کام](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) عین `mcp==2.3.0` اور `httpx2==2.17.0`; `python -m pytest -q` واپس کیا `39 passed, 1 skipped in 3.00s` پر `2026-12-04T16:51:34.6614726Z`۔ اس سے CI میں عین پن کے ساتھ آف لائن Labs اجرا کا مسئلہ حل ہوتا ہے، مقامی مرر کی حد نہیں۔
- **Labs سرور کے لیے Inspector.** اس تبدیلی کے لیے دوبارہ نہیں چلایا گیا؛ پہلے درج شدہ اجرا `VALIDATION.md`میں ہے۔ stdio رابطے کا ٹیسٹ اسی رویے کو جانچتا ہے۔
- **Inspector کا ویب موڈ.** Inspector 2.17.0 کا ڈیفالٹ پرانے پروٹوکول دور کے لیے ہے، اس لیے جدید پروٹوکول والے سرورز کے خلاف عارضی CLI اجرا مسترد ہوتے ہیں، الا یہ کہ `--protocol-era modern` دیا جائے۔ موجودہ `npm run inspector` اسکرپٹس اور READMEs تبدیل نہیں کیے گئے؛ صارفین UI میں جدید دور منتخب کرتے ہیں۔ صرف مشاہدے کے طور پر درج کیا گیا۔
- **TypeScript stdio ورژن کی پن بندی.** `serveStdio` کنکشن کو پہلی درخواست کے ورژن سے باندھتا ہے۔ اگر پہلی درخواست میں `protocolVersion` ہو تو -32022 واپس آتا ہے، لیکن پہلی درست درخواست کے بعد مختلف ورژن مسترد نہیں ہوتا۔ یہ TypeScript SDK 2.4.0 کے منتقلی نوٹ سے مطابقت رکھتا ہے اور نمونے میں نقص نہیں ہے۔
- **تہہ 1 میں نہیں چلایا گیا:** Java، C# اور Rust کے نمونے (کوئی JDK نہیں/Maven، .NET SDK یا Rust toolchain فراہم نہیں کیے گئے، اور اس کوڈ میں کوئی تبدیلی نہیں ہوئی)، نیز وہ نمونہ سوٹس جنہیں تہہ 1 نے نہیں چھیڑا۔ انہیں معاونت کی کمی یا LEGACY حیثیت نہ سمجھیں۔
- **ریپوزٹری کے روابط کی بنیادی جانچ (کوآرڈینیٹر کی اطلاع کے مطابق).** 8,375 زیرِ نگرانی Markdown فائلوں اور 36,470 مقامی ہدف کے ممکنہ مقامات کا معائنہ کیا گیا، اور inline-code کے 56 غلط مثبت نتائج خارج کیے گئے۔ غائب مقامی اہداف: انگریزی 0، تیار کردہ تراجم 2,413 (مثلاً `translations/ar/01-CoreConcepts/README.md:71` سے `./mcp-2026-07-28-release-candidate.md`، اور `translations/ar/02-Security/README.md:492` سے `./mcp-security-best-practices-2025.md`)۔ یہ اس کام سے پہلے کے ہیں اور انہیں دستی طور پر نہیں بدلا جا سکتا۔ بیرونی HTTP روابط (54,630 مقامات) اور حصے والے 973 روابط کی جانچ نہیں ہوئی، اس لیے پوری ریپوزٹری کے لیے "کوئی ٹوٹا ہوا ربط نہیں" کا دعویٰ نہیں کیا جاتا۔

### درجہ بند grep استثنا

لفظی طور پر صفر نتائج والا grep دانستہ طور پر نہیں بنایا گیا۔ محفوظ شدہ منتقلی کے سبق سے باہر باقی نتائج یہ ہیں:
یہ ہیں:

- منفی assertions کہ `Mcp-Session-Id` موجود نہیں: `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`، اور Java اور Rust کے ٹیسٹ۔
- `05-AdvancedTopics/tests/test_advanced.py:195`، جو یہ assert کرتا ہے کہ `ping` اور `logging/setLevel` مسترد ہوتے ہیں۔
- تاریخی یا وضاحتی `2025-11-25` میں متن `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` اور `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Lesson-14 `sampling_callback` اور `03-GettingStarted/tests/python/test_sampling.py` تہہ 1 میں موجود تھے؛ دونوں کو تہہ 2 میں ہٹا دیا گیا ہے۔
- تمام `translations/` مواد، جسے ترمیم کرنے کے بجائے دوبارہ تیار کیا جاتا ہے۔

### انگریزی فائلیں جن کے تراجم دوبارہ تیار کرنے ہیں

صرف Markdown کا ترجمہ کیا جاتا ہے۔ `translations/` میں ترمیم نہیں کی گئی۔

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

غیر Markdown تبدیلیاں (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) اور اس کام کی رپورٹ کو دوبارہ تیار کرنے کی ضرورت نہیں۔

## تہہ 2 کے نتائج (حذف کرنے والی PR)

تاریخ: 2026-12-04۔ برانچ `leestott-mcp-invalid-sample-removals`.
بنیاد: `leestott-migrate-samples-mcp-2026-07-28` پر
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

یہ [حذف کا ریکارڈ](#removal-ledger) ہر حقیقی حذف اور اس کے
متبادل کو درج کرتا ہے۔ SDK کا کوئی اپ گریڈ، نیا نصابی نمونہ یا دستی ترجمہ ترمیم نہیں۔

### حذف کی توثیق کے شواہد

مقامی رن ٹائم: الگ تھلگ CPython 3.13.17؛ MCP 2.3.0، pytest 9.2.0،
PyJWT 2.15.1، python-dotenv 1.2.2، OpenAI **3.60.0**, اور httpx2 **2.16.2**.
فراہم کنندہ کا ورژن تشخیصی متبادل ہے، ریپوزٹری کا
OpenAI 3.61.0 پن نہیں؛ ذیل میں حد دیکھیں۔ کسی manifest کا ورژن کم نہیں کیا گیا۔
Node 26.14.0 محفوظ شدہ Inspector 2.17.0 لانچر کو براہِ راست چلاتا ہے، اور
`MCP_CATALOG_PATH` صارف کے home کے بجائے سیشن کی مخصوص فائلوں تک محدود ہے۔
ذیل کی تمام کمانڈز ریپوزٹری کی جڑ سے چلتی ہیں، الا یہ کہ دوسری جگہ بتائی گئی ہو۔

| جانچ | کمانڈ یا ثبوت | نتیجہ |
| --- | --- | --- |
| مخصوص تسلسل/auth کے رجعتی ٹیسٹ | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 4.20s میں 11 کامیاب؛ کوئی تنبیہ نہیں |
| باقی Module 03 Python سوٹ | وہی تنبیہی جھنڈے، `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 39.72s میں 47 کامیاب؛ حقیقی SDK stdio/HTTP، براہِ راست فراہم کنندہ کی حد فرضی، کوئی تنبیہ نہیں |
| مجموعہ، انحصار، نحو | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 جمع کیے گئے؛ کوئی ٹوٹی ہوئی requirements نہیں؛ exit 0 |
| سوٹ کا انتخاب اور رجسٹری | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 کامیاب؛ 30 قابلِ اجرا سوٹ جڑیں منتخب؛ کوئی ریٹائرڈ نمونہ جڑ نہیں |
| موجودہ MRTR کا متبادل | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Exit 0؛ `Protocol: 2026-07-28 complete`، سات tools، resource/prompt کے نتائج، `beginner brief about weather`، تین مشاہدات |
| Inspector، صرف ٹیسٹ کے لیے fixture | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`؛ دوبارہ چلائیں `--method tools/call --tool-name list_records` | فہرست دیتا ہے `record` اور `list_records`؛ خالی فہرست واپس کرتا ہے، `isError: false`؛ exit 0 |
| Inspector، باقی MRTR سرور | وہی `tools/list` کمانڈ، `05-AdvancedTopics/samples/advanced_server.py` | سات موجودہ tools؛ exit 0۔ SDK کلائنٹ ٹیسٹوں نے interactive elicitation کی جانچ کی،/اس CLI کال نے نہیں |
| انگریزی کے تمام مقامی روابط اور anchors | صرف پڑھنے کے لیے `md_link_audit.py --english` تہہ 1 کے سیشن سے، JSON رپورٹ اس سیشن میں | 177 انگریزی Markdown فائلیں، 1,696 مقامی روابط، 0 غائب اہداف، 0 خراب حصے؛ 1,061 بیرونی روابط حاصل نہیں کیے گئے |
| پوری ریپوزٹری کے مقامی اہداف | کوآرڈینیٹر کا inline/حذفات کو staging کرنے کے بعد، حوالہ جاتی PowerShell آڈٹ | 8,372 Markdown فائلیں، 36,370 مقامی منزل کے ممکنہ مقامات، انگریزی میں 0 غائب؛ تیار کردہ تراجم میں 2,468 غائب |
| محفوظ فائلیں اور حذف | `git diff --cached --exit-code` تراجم، ترجمہ شدہ تصاویر، تبدیلیوں کے سبق، اور دونوں Module 05 متبادل اسباق کے لیے؛ حذف کیے گئے تمام راستوں کی فائل سسٹم پر موجودگی کی جانچ | محفوظ مواد میں تبدیلی نہیں؛ حذف شدہ اہداف غیر موجود |

برقرار کوریج: عبوری `input_required` اور مکمل نتائج، دریافت،
کیش اشارے، غیر معاون ورژن کی خرابیاں، elicitation صلاحیت کی عدم موجودگی،
تبدیل شدہ/میعاد ختم حالت، بدلے ہوئے دلائل، غلط tool کا دوبارہ استعمال، تصدیق شدہ
subject کی پابندی، قبول شدہ/مسترد شدہ/منسوخ شدہ اِن پٹ، اور یکساں replay۔
خام authorization کی دوبارہ کوششیں اب نئے JSON-RPC IDs استعمال کرتی ہیں۔ ہٹائے گئے headers کے موجودہ منفی
رابطہ جاتی assertions/methods برقرار ہیں۔

### حذف کے لیے باقی حدود

- **Markdown lint صاف نہیں.** ڈیفالٹ `markdownlint-cli2` دس
  تبدیل شدہ Markdown فائلوں پر 757 نتائج دیتا ہے، جبکہ تہہ 1 کی
  بنیادی حالت میں 747 تھے۔ صرف MD013 (80 کالم کی سطر کی لمبائی) اضافی سطروں پر آتا ہے، خاص طور پر
  درکار فہرستِ مواد/کے ثبوتی جدولوں میں؛ لمبائی کے اصول کے علاوہ کوئی نیا اصول ناکام نہیں۔
  ریپوزٹری مناسب لمبائی کی سفارش کرتی ہے، سخت حد نہیں۔ موجودہ
  فارمیٹنگ کو حذف کی اس تہہ میں دوبارہ نہیں لکھا گیا۔
- **مقامی انحصارات کا عین مجموعہ: غیر توثیق شدہ.** ترتیب دیا گیا پیکیج پراکسی
  میں OpenAI صرف 3.60.0 تک دستیاب ہے، اس لیے غیر تبدیل شدہ
  `openai==3.61.0` ضرورت کی تنصیب ناکام ہوتی ہے۔ براہِ راست PyPI،
  `files.pythonhosted.org`کو TLS ہینڈشیک میں ناکام ہوتا ہے۔ 47 ٹیسٹوں کا اجرا تشخیصی OpenAI 3.60.0 استعمال کرتا ہے؛
  اس سے فراہم کنندہ کا عین پن ثابت نہیں ہوتا۔ کوئی غیر محفوظ TLS override،
  مشترکہ مشین کی ترتیب میں تبدیلی، یا ریپوزٹری پن میں تبدیلی استعمال نہیں کی گئی۔
- **تیار کردہ تراجم کو دوبارہ تیار کرنے کی ضرورت ہے.** 2,468 غائب مقامی
  اہداف میں بنیادی حالت کے 2,413 اہداف کے علاوہ **55 نئے پرانے روابط**:
  `translations/<language>/03-GettingStarted/02-client/README.md` اب بھی ربط دیتا ہے
  کو `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  انگریزی کلائنٹ کا ماخذ اب قابلِ اجرا حل کی طرف اشارہ کرتا ہے۔ دوبارہ تیار کریں
  تمام 55 متعلقہ تراجم، بجائے اس کے کہ دستی ترمیم کریں یا جعلی code shim برقرار رکھیں۔
- **روابط کا دائرۂ کار.** پوری ریپوزٹری کا regex آڈٹ اپنے 54,491
  بیرونی روابط کے ممکنہ مقامات حاصل نہیں کرتا، نہ ہی حصے والے 981 ممکنہ مقامات کی توثیق کرتا ہے۔
  الگ انگریزی آڈٹ مقامی Markdown حصوں کی توثیق کرتا ہے، تمام
  ترجمہ شدہ anchors یا مکمل rendered سائٹ کی نہیں۔ ممکنہ مقامات کی تعداد
  ابتدائی آڈٹ سے مختلف ہے کیونکہ inline-code کے غلط مثبت نتائج پہلے ہی خارج کیے جاتے ہیں۔
  یہ انگریزی کے مقامی حوالوں میں صفر خرابی ہے، پوری ریپوزٹری میں صفر نہیں۔
- **غیر تبدیل شدہ نمونوں کے رن ٹائمز.** Rust، Java، اور C# مقامی طور پر نہیں چلائے گئے؛
  متعلقہ SDK نصب نہیں ہے اور ان کے ماخذ میں تبدیلی نہیں ہوئی۔
  فعال فراہم کنندہ کالز اور کلاؤڈ authorization بدستور **غیر توثیق شدہ ہیں** کے بغیر
  اسناد۔ نیا fixture صرف ٹیسٹ کے لیے ہے، قابلِ تعیناتی نیا سبق نہیں۔
- **لفظی صفر-grep کا دعویٰ دانستہ طور پر نہیں کیا گیا.** ہٹائے گئے فیچر کے الفاظ
  منفی ٹیسٹوں، تاریخی ریکارڈز، فرسودگی کی وضاحتوں،
  محفوظ شدہ what's-changed سبق، ناقابلِ ترمیم تراجم، اور Apps
  کے ٹول کے نام میں موجود ہیں۔ فعال lesson-14 Sampling کی مثالیں حذف کر دی گئی ہیں؛ نام
  صفر شمار حاصل کرنے کے لیے چھپائے نہیں گئے۔

### لیئر 2 کی دوبارہ تخلیق کے لیے انگریزی ماخذ

ذیل میں درج تخلیق شدہ زبانوں میں ان تبدیل شدہ انگریزی ماخذ کو دوبارہ تخلیق کریں؛
ترجمہ شدہ فائلوں میں ہاتھ سے ترمیم نہ کریں:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

ان حذف شدہ ماخذ کے پرانے تخلیق شدہ متبادل کا ترجمہ کاری ورک فلو کے ذریعے ازسرِنو جائزہ لیں یا انہیں ہٹائیں:
ترجمہ کاری ورک فلو کے ذریعے:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

اس ورکنگ رپورٹ اور نان-Markdown فکسچر/کنفیگریشن/ٹیسٹ فائلوں کو
ترجمہ کاری کی دوبارہ تخلیق کی ضرورت نہیں۔ موجودہ تخلیق شدہ لنکس اس
ورک فلو کے چلنے تک پرانے رہ سکتے ہیں؛ اس PR میں انہیں درست ظاہر نہیں کیا گیا۔

### ترجمے کی صفائی کی درخواست: مسدود

بعد کی ایک درخواست میں پرانے تراجم حذف کرنے کو کہا گیا۔ ٹریک شدہ راستوں کی جانچ میں
معلوم ہوا کہ **واقعی یتیم 165 ترجمہ شدہ فائلیں ہیں**: حذف کیے گئے انگریزی کے تین
اوپر دیے گئے README راستوں کے متبادل تمام 55 تخلیق شدہ زبانوں میں موجود ہیں۔
lesson-14 کے جڑ والے README کے 55 ترجمہ شدہ نسخوں کا انگریزی ماخذ (اب
متبادل نوٹ)ہے، اور کلائنٹ کے 55 اسباق میں بھی فرسودہ Rust
لنکس موجود ہیں۔ ان 110 فائلوں کو دوبارہ تخلیق کرنا ضروری ہے، مکمل فائلیں حذف کرنا نہیں۔

دستاویزی Co-op Translator ورک فلو اس برانچ میں موجود نہیں ہے:
`.github/workflows/` اس میں صرف `samples-ci.yml`موجود ہے۔ ریپوزٹری کی فعال
ورک فلو فہرست میں بھی ترجمہ/صفائی کا کوئی ورک فلو نہیں۔ نتیجتاً،
خودکار صفائی نہیں چلائی جا سکی۔ تخلیق شدہ فائلوں میں دستی ترمیم یا
حذف کرنے کے اسکرپٹ کا متبادل طریقہ استعمال نہیں کیا گیا۔ ریپوزٹری کے منتظمین کو چاہیے کہ منظور شدہ ترجمہ کاری کا عمل بحال کریں تاکہ
165 یتیم فائلوں کا ازسرِنو جائزہ لیا جا سکے اور متاثرہ ماخذ دوبارہ تخلیق ہوں؛
یہ PR یہ دعویٰ نہیں کرتا کہ ایسا ہو چکا ہے۔

## لیئر 3 کے نتائج (فیچر PR)

تاریخ: 2026-12-04۔ نئی مثالوں میں پہلے سپورٹ کی کم از کم حدود پر آنے کے بجائے، ریپوزٹری کے موجودہ ہدفی ورژنز استعمال کیے گئے ہیں۔
تخلیق شدہ تراجم میں کوئی ترمیم نہیں کی گئی۔

### اسٹیٹ لیس کور کی مثال

شامل کی گئی [03.17](../03-GettingStarted/17-stateless-core/README.md) Python،
TypeScript، اور C# سرورز اور SDK کلائنٹس کے ساتھ۔ دو خودمختار HTTP لسنرز
ایک محدود in-process اسٹور استعمال کرتے ہیں؛ تیسرا لسنر باری باری درخواستیں آگے بھیجتا ہے۔
یہ مختلف لسنرز کے درمیان ہینڈلز کی توثیق کرتا ہے، الگ پراسیس میں پائیدار اسٹوریج کی نہیں۔
تمام لسنرز صرف loopback پر دستیاب ہیں۔ تدریسی مقاصد کے عوامی credentials حقیقی
تصدیق نہیں ہیں، اور `clientInfo` owner کبھی فراہم نہیں کرتا۔

| عمل درآمد | نئے ورژنز | بلڈ/چلانے کے شواہد | Inspector 2.17.0، جدید STDIO |
| --- | --- | --- | --- |
| Python | mcp 2.3.0؛ uvicorn 0.54.0؛ httpx2 2.17.0 | Python 3.13.17 پر پانچ ٹیسٹ کامیاب ہوئے، `-W error`؛ مقامی httpx2 ورژن 2.16.2 تھا، لہٰذا عین ورژن کے مطابق HTTP توثیق **غیر مصدقہ** | `tools/list` اور `tools/call create_basket` اسی تشخیصی ماحول میں کامیاب ہوا |
| TypeScript | ماڈیولر کلائنٹ/سرور/core 2.4.0؛ node adapter 2.1.2؛ zod 4.6.7؛ TypeScript 6.0.3 | `npm run build`Node 26.14.0 پر پانچ ٹیسٹ کامیاب ہوئے | `tools/list` اور `tools/call create_basket` کامیاب ہوا |
| C# | ModelContextProtocol / AspNetCore 2.4.0؛ net10.0 | SDK 10.0.404 کی بلڈ: صفر انتباہات/غلطیاں؛ پانچ ٹیسٹ کامیاب ہوئے | `tools/list` اور `tools/call create_basket` کامیاب ہوا |

کمانڈز ہر زبان کے README میں موجود ہیں۔ مشترک معیاری لائبریری ٹیسٹ ڈرائیور
SDK کے حقیقی نفاذ چلاتا ہے اور SDK کلائنٹ کا حقیقی HTTP
ٹریفک ریکارڈ کرتا ہے۔ یہ دریافت، ہر درخواست پر میٹاڈیٹا، یکساں روٹنگ
ہیڈرز، `complete`، نجی/صفر-TTL والے ٹول لسٹ اشارے، ٹولز کی مستحکم ترتیب،
غیر معاون ورژن (`-32022`)، غائب میٹاڈیٹا (`-32602`)، نامزد ہیڈر
کی عدم مطابقت (`-32020`)، ریپلیکا کے درمیان تسلسل، غلط مالک کی ممانعت، غیر مجاز
دستاویزاتی کلیدیں، یکساں اضافے، اور مقامی HTTP حدود کی پابندی کی جانچ کرتا ہے۔
تازہ STDIO پراسیسز میں ابتدائی ورژن مسترد ہونے کی الگ سے جانچ ہوتی ہے۔

جائزے میں TypeScript گیٹ وے کا ایک بگ سامنے آیا، جسے ٹیسٹ ریکارڈر کی
ہیڈر نارملائزیشن نے چھپا دیا تھا۔ براہِ راست chunked درخواستوں سے درستگی سے پہلے HTTP 500 دوبارہ ظاہر ہوا۔
اب گیٹ وے آنے والے `Transfer-Encoding` ہیڈر کو
کے ساتھ ہٹا دیتا ہے، `Content-Length` اور پھر اس کی buffered body کو آگے بھیجتا ہے۔ `fetch`.
مشترک cross-replica ٹیسٹ حقیقی chunked تخلیق اور تسلسل کی
درخواستیں براہِ راست تینوں گیٹ ویز سے بھیجتا ہے، ریکارڈر کے بغیر۔

Python کے عین ورژن کی بحالی، ترتیب دیے گئے پراکسی پر ناکام ہوئی کیونکہ وہ
httpx2 2.16.2 پر رک جاتا ہے۔ PyPI پر محفوظ طریقے سے دوبارہ کوشش کرنے پر ورژن 2.17.0 ملا، مگر files.pythonhosted.org سے TLS
ہینڈشیک ناکام ہو گیا۔ ورژنز کم نہیں کیے گئے اور TLS توثیق غیر فعال نہیں کی گئی۔ عین ورژن کے مطابق CI بعد میں کامیاب ہوا، جیسا کہ ذیل میں درج ہے۔ Inspector کے C
شٹ ڈاؤن لاگز# میں اس کی خودکار سبسکرپشن کی منسوخی شامل ہے؛ کمانڈز صفر کے ساتھ مکمل ہوتی ہیں۔
یہ فرسودگی کا انتباہ یا آزمودہ سبسکرپشنز کا سبق نہیں ہے۔
کئی راؤنڈ ٹرپ والی مثال

### شامل کی گئی

انہی تین [03.18](../03-GettingStarted/18-multi-round-trip/README.md) زبانوں میں، انہی SDK
اور رن ٹائم ورژنز کے ساتھ۔ صرف پڑھنے والا/ٹول `preview_note` غیر حساس طرز کے انتخاب کی درخواست کرتا ہے۔ Python
اور TypeScript واضح طور پر دوبارہ کوشش کرتے ہیں؛/C
SDK کا input handler استعمال کرتا ہے۔ تمام کلائنٹس فیصلے کا انتظار کرتے ہیں۔# عمل درآمد

| حالت کا تحفظ اور صلاحیتوں کا انتظام | بلڈ | چلانے کے شواہد/Inspector 2.17.0 | Python |
| --- | --- | --- | --- |
| SDK | , بے ترتیب کلید، درخواست گزار `RequestStateSecurity`کی درخواست سے منسلک، دس منٹ کی TTL؛ form capability کا واضح گیٹ/httpx2 کے ساتھ پانچ ٹیسٹ کامیاب ہوئے | ؛ مقامی httpx2 2.16.2 کے باعث عین 2.17.0 کی توثیق `-W error`غیر مصدقہ **جدید STDIO دریافت اور** | کامیاب ہوا `tools/list` TypeScript |
| SDK کے دستخط شدہ codec، بے ترتیب کلید، درخواست گزار | کے طریقے سے منسلک، tool/موضوع کی جانچ، TTL؛ SDK ہر نئے input کی درخواست کو گیٹ کرتا ہے/بلڈ کامیاب؛ پانچ ٹیسٹ کامیاب | جدید STDIO دریافت اور | کامیاب ہوا `tools/list` C |
| عارضی، وقت کی حد والے ڈیٹا کا تحفظ؛ درخواست گزار# | کے طریقے،/ٹول/موضوع سے منسلک؛ صلاحیت کی واضح استثنا/بلڈ: صفر انتباہات | غلطیاں؛ پانچ ٹیسٹ کامیاب ہوئے/جدید STDIO دریافت اور | کامیاب ہوا `tools/list` کوریج میں خام |

اور `input_required` نتائج، غائب `complete` صرف URL والی/form capability، دوبارہ پرامپٹ پر صلاحیت کی جانچ، قبول
انکار/منسوخی، غلط/طرز، غائب جواب، تبدیل شدہ حالت، میعاد ختم ہونا، مختلف درخواست گزار
موضوع، اور/صرف پڑھنے والے پیش منظر کو محفوظ طریقے سے دوبارہ چلانا شامل ہے۔ حقیقی SDK کلائنٹس کی جانچ
STDIO اور HTTP پر کی گئی، جس میں انکار
منسوخی/اور غیر شناخت شدہ input شامل ہیں۔ ریکارڈ شدہ HTTP/ٹریفک تازہ retry IDs، عین حالت کی واپسی، غیر تبدیل شدہ دلائل،
, form capabilities، میٹاڈیٹا، اور روٹنگ ہیڈرز ثابت کرتا ہے۔
`inputResponses`Inspector کے چلانے سے صرف دریافت ثابت ہوتی ہے،
نہ کہ **انٹرایکٹو تکمیل۔** Python اور C

ہر tool call پر form capability کی عدم موجودگی مسترد کرتے ہیں۔ TypeScript# نئی input درخواست کو گیٹ کرتا ہے؛ موجودہ جواب کے بعد مکمل نتیجے کو
ایک اور input capability کی جانچ درکار نہیں۔ کوئی زبان حالت کی سالمیت کو
صرف ایک بار استعمال کی پابندی نہیں سمجھتی۔ TypeScript ٹوکن دستخط شدہ ہیں، encrypted نہیں۔ تمام کلیدیں
پراسیس تک محدود ہیں؛ پروڈکشن شناخت، پائیدار nonce اسٹور، تقسیم شدہ
کلیدی سروس، یا بیرونی فراہم کنندہ کی آزمائش کا دعویٰ نہیں کیا گیا۔
باقی خلا اور توثیق کی حدود

### P1 کا نفاذ اور بنیادی زبانوں میں یکسانیت موجود ہے۔ Python کی عین

- dependency کے ساتھ عمل درآمد مقامی ماحول کی رکاوٹ ہے، SDK کا خلا نہیں؛
  دونوں نئی Python مثالوں کے لیے عین ورژن پر Linux CI بعد میں کامیاب ہوا۔
  لیئر 2 کی Linux CI نے الگ سے mcp 2.3.0 انسٹال کیا اور 47 مشترک ٹیسٹ کامیابی سے چلائے
  رن 47383895934
  ([جو نئی مثالوں یا httpx2 2.17.0 کے شواہد نہیں ہیں۔](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  P2 subscriptions، Tasks، OpenTelemetry propagation، جدید JSON Schema
- کی مشقیں، cache-hit isolation، اور مزید Apps
  میں auth زبانوں کی یکسانیت/مؤخر ہیں۔ موجودہ TypeScript Apps
  اور CIMD مثالوں کو دہرایا نہیں گیا۔/Java 2.2 کی جدید کلائنٹ توسیع کی حد الگ سے
  ثابت شدہ release-note خلا ہے؛ غیر معاون SDK کے بارے میں کوئی نیا دعویٰ اخذ نہیں کیا گیا۔
  دونوں خاندان موجودہ نمونہ CI طریقۂ کار میں رجسٹرڈ ہیں۔ مشترک
- ڈرائیور کی تبدیلیاں تمام چھ مثالیں منتخب کرتی ہیں؛ سبق کے مخصوص ٹیسٹ
  متعلقہ تین زبانوں کی شکلیں منتخب کرتے ہیں۔ سلیکٹر سوٹ کے 53 ٹیسٹ کامیاب ہیں۔
  تمام آٹھ نئے README، MD013 کو غیر فعال رکھنے کے ساتھ markdownlint-cli2 0.24.2 پر کامیاب ہوتے ہیں
- کیونکہ یہ ریپوزٹری سطروں کی سخت حد مقرر نہیں کرتی۔ Dependencies کی
  دستاویزات شامل نہیں ہیں۔
  `node_modules` انگریزی کے مقامی اہداف اور heading fragments کی جانچ بیرونی URLs اور تخلیق شدہ تراجم سے الگ کی گئی۔ مرحلہ وار ماخذ کے آڈٹ نے
- 185 انگریزی فائلوں اور 1,748 مقامی لنکس کی جانچ کی: کوئی ہدف غائب نہیں اور کوئی fragment غلط نہیں؛
  1,087 بیرونی لنکس نہیں کھولے گئے۔ بیرونی HTTP دستیابی اور
  تخلیق شدہ ترجموں کی مرمت یہاں
  غیر مصدقہ
  ہے؛ لیئر 2 کی صفائی کی رکاوٹ اب بھی لاگو ہے۔ پورے ریپوزٹری کے لیے ٹوٹے لنکس سے پاک ہونے کا کوئی دعویٰ نہیں کیا گیا۔ **بار بار ہونے والے ٹریک شدہ فائل پیٹرن کے آڈٹ میں اب بھی تاریخی وضاحتیں،** منفی ٹیسٹ، موجودہ مطابقتی مواد، اور تخلیق شدہ تراجم ملتے ہیں۔
  نئے سرور ہٹائے گئے آپریشنز نافذ نہیں کرتے؛ مشترک ڈرائیور میں عدم موجودگی کے assertions دانستہ ہیں۔ تاریخی فہرست کو
- لفظی صفر نتائج دکھانے کے لیے مٹایا نہیں گیا۔
  سیکیورٹی سے متعلق فالو اپ
  زیرِ غور مسائل کی جانچ میں کوئی عام کھلا مسئلہ نہیں ملا جس میں سیکیورٹی کی خامی رپورٹ کی گئی ہو۔
  Dependabot alerts 1599
  اور 1601 میں Python

### کے model-client اور scoped-auth حل کی نشاندہی کی گئی ہے۔ ایک الگ commit دونوں کو 1.2.2 پر مقفل کرتا ہے،

جو
GHSA-mf9w-mj56-hr94/CVE-2026-28684 `python-dotenv==1.2.1` کے لیے پہلی پیچ شدہ ریلیز ہے۔
ماڈل کلائنٹ کے چھ مخصوص
auth ٹیسٹ انتباہات کو errors سمجھ کر کامیاب ہوئے۔
[یہ مثالیں dotenv فائلیں لوڈ کرتی ہیں؛ advisory میں متاثرہ rewrite APIs کے استعمال کا / پتہ نہیں چلا، اس لیے مثال کے قابلِ استحصال ہونے کا دعویٰ نہیں کیا گیا۔](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
GitHub کی براہِ راست جانچ میں 1599/اور 1601 اب بھی کھلے دکھائی دیتے ہیں، جب تک یہ اصلاح default
برانچ تک نہ پہنچے اور دوبارہ اسکین نہ ہو۔ Alerts 1602
اور 1603 اب درست ہو چکے ہیں، کیونکہ lesson-14

کو ہٹانے والی تبدیلی main تک پہنچ گئی؛ 1310 پہلے ہی درست ہے۔ کوئی alert دستی طور پر خارج نہیں کیا گیا۔/آخری npm restore میں دو بالواسطہ
advisories بھی سامنے آئیں/جو دونوں نئے TypeScript lockfiles میں تھیں: critical
GHSA-ghv9-86vm-4v8m

اور high `cross-spawn` GHSA-m6qr-m48x-3xhh
دونوں کا تعلق حل شدہ ورژن 7.0.6 سے ہے اور ان کی اصلاح 7.1.0 میں موجود ہے۔ نمونہ کلائنٹس
[من مانے کمانڈز قبول کرنے کے بجائے مخصوص executable فائلیں چلاتے ہیں؛](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
dependency کی دریافت کسی ثابت شدہ مثال کے exploit کا دعویٰ نہیں۔ [ترتیب دیا گیا npm mirror ورژن 7.1.0 فراہم نہیں کرتا اور npm registry سے براہِ راست TLS ناکام ہوا۔](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
موجودہ lesson-3.05 روایت کے مطابق، دونوں نئے manifests اب
upstream 7.1.0 ریلیز آرکائیو کو ناقابلِ تغیر commit
کے ذریعے override کرتے ہیں۔ GitHub پر تشریح شدہ release tag کی جانچ کی گئی؛

اس tag کی GPG توثیق نہیں کی گئی۔ npm نے lock entries اور
SHA-512 integrity values بنائیں، اور
`cross-spawn` آرکائیو کی توثیق کی۔
`515dc55a97592a3d96745b8ed47d084baff00f1f`ہر مثال میں صرف 7.1.0 دکھاتا ہے۔ دونوں بلڈز اور TypeScript کے تمام دس ٹیسٹ
دوبارہ کامیاب ہوئے۔ MCP SDK کے ورژنز میں تبدیلی نہیں کی گئی۔
بعد کی ایک `npm ci` ترتیب دیے گئے audit پراکسی پر HTTP 429 کے ساتھ ناکام ہوئی۔ شرح کی `npm ls cross-spawn`
حد لگنے کے بعد دوسری مثال کا duplicate audit نہیں چلایا گیا۔ لہٰذا تازہ مکمل npm audit
غیر مصدقہ

ہے؛ صفر vulnerabilities کا `npm audit --json` دعویٰ نہیں کیا گیا۔ مخصوص دو advisory ranges اور upstream کے پیچ شدہ ورژن کی
GitHub کے ذریعے الگ سے توثیق کی گئی۔
فیچر PR کھولنے کے بعد CI کے شواہد **رن 47389520063**, الگ cross-spawn فالو اپ سے پہلے کے revision پر کامیابی سے مکمل ہوا۔ تمام چھ نئی مثالوں کے jobs کامیاب ہوئے۔
Python کے stateless job نے
انسٹال کیا

### اور کامیابی سے

[5.978s میں پانچ ٹیسٹ چلائے؛ MRTR job نے](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
وہی عین ورژن انسٹال کیا اور `271314b463f09e460101b68ab10130c1373491f5`,
9.536s میں پانچ ٹیسٹ کامیابی سے چلائے۔ یہ غیر تبدیل شدہ Python ماخذ کے لیے عین ورژن پر عمل درآمد کی توثیق کرتا ہے،
مقامی mirror کی حد کو چھپائے بغیر۔ `145239511138` مشترک Python job نے `httpx2==2.17.0` dotenv 1.2.2 انسٹال کیا اور 47 ٹیسٹ کامیابی سے چلائے۔
بعد میں ہونے والی صرف dependency والی TypeScript تبدیلیاں مقامی طور پر دوبارہ بنائی اور ٹیسٹ کی گئیں؛ `145239511018` یہ پہلے کا CI run ان کے آخری lockfiles کا ثبوت نہیں ہے۔
لیئر 3 کی دوبارہ تخلیق کے لیے انگریزی ماخذ
English sources for layer 3 regeneration
انگریزی ماخذ کی دوبارہ تخلیق `145239515462` لیئر 3 کے لیے ماخذ
انگریزی ماخذ دوبارہ تخلیق کریں
لیئر 3 کی دوبارہ تخلیق کے انگریزی ماخذ

### لیئر 3 کی دوبارہ تخلیق کے لیے انگریزی ماخذ

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

کام کرنے والی رپورٹ اور کوڈ/کنفیگریشن/ٹیسٹ فائلوں کے ترجمے کی ضرورت نہیں ہے۔
ہٹانے والی تہہ PR 1353 کے ذریعے پہلے ہی ضم ہو چکی ہے؛ فیچر PR کا ہدف main ہے
ری بیس کیے یا ان حذف شدہ حصوں کو دوبارہ شامل کیے بغیر۔

## PR کی علیحدگی اور ترجمے کی دوبارہ تیاری

1. `chore(samples): migrate to MCP spec 2026-07-28`: یہ فہرست، باقی ماندہ
   مائیگریشنز، انحصار کرنے والے ٹیسٹ/دستاویزات، اور توثیق کے حقیقی شواہد۔
2. `chore(content): remove samples invalid under MCP 2026-07-28`: منظور شدہ دائرۂ کار کے
   حذفیات، متبادل کے نوٹس، روابط اور سوئٹ رجسٹریشنز؛ وجوہات درج کریں۔
3. `feat(samples): add MCP 2026-07-28 samples`: پہلے P1 نمونے، ہر
   نئے نمونے کے لیے ایک کمٹ، قابلِ اجرا زبان کی یکسانیت، پھر صرف وہاں P2 جہاں معاونت اور توثیق موجود ہو۔

ہر PR میں اس سے متعلقہ جدولیں، ورژن کی حقیقی تبدیلیاں شامل ہونی چاہییں (بشمول
اگر پنز پہلے ہی مطابقت رکھتے ہوں تو "کوئی نہیں")، اجرا کے شواہد، حل طلب خلا، اور
وہ عین انگریزی فائلیں جن کے ترجمے دوبارہ تیار کرنے کی ضرورت ہے۔
بعد کے PRs پچھلی تہہ پر منحصر ہیں؛ اس سے پہلے نیا مواد ضم نہ کریں کہ
ہٹانے والی تہہ کا جائزہ لیا جائے۔ کسی بھی PR کو خودکار طور پر ضم نہ کریں۔

تہہ 1 کی انگریزی ماخذ فائلوں کی اصل فہرست یہاں ہے
[تہہ 1 کے نتائج](#english-files-needing-translation-regeneration)؛ تہہ 2 کی
فہرست یہاں ہے [تہہ 2 کے نتائج](#english-sources-for-layer-2-regeneration).
تہہ 3 کو اپنی فہرست `git diff --name-only` شامل کرنی ہوگی۔ مطابقت رکھنے والی تیار کردہ
زبانیں یہ ہیں: ar، bg، bn، cs، da، de، el، en، es، et، fa، fi، fr، he، hi، hr،
hu، id، it، ja، km، kn، ko، lt، ml، mr، ms، my، ne، nl، no، pa، pcm، pl، pt-BR،
pt-PT، ro، ru، sk، sl، sr، sv، sw، ta، te، th، tl، tr، uk، ur، vi، zh-CN،
zh-HK، zh-MO، zh-TW۔

اس اسنیپ شاٹ سے پہلے کی انگریزی مائیگریشنز کے لیے بھی دوبارہ تیاری درکار ہو سکتی ہے:
2,896 مطابقت رکھنے والے تراجم میں اب بھی پروٹوکول کی اصطلاحات موجود ہیں۔ یہ تعداد
فہرست میں نشان دہی ہے، اس بات کا ثبوت نہیں کہ وہ تمام تراجم غلط ہیں۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
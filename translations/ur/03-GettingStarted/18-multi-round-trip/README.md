# کثیر مرحلہ صارف ان پٹ

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

صارف سے نوٹ کا انداز منتخب کرنے کو کہیں، اور اصل ٹول درخواست کو کھلا رکھے بغیر
کھلا۔ سرور واپس کرتا ہے `input_required`؛ کلائنٹ فیصلہ حاصل کرتا ہے اور
نئی درخواست ID کے ساتھ دوبارہ کوشش کرتا ہے۔ ٹول صرف متن کا پیش منظر دکھاتا ہے: یہ
ماڈل نہیں چلاتا، فائل محفوظ نہیں کرتا، اور نہ ہی حقیقی دنیا میں کوئی عمل انجام دیتا ہے۔

## سیکھنے کے مقاصد

- ہر درخواست کی کلائنٹ صلاحیتوں میں فارم ایلیسیٹیشن کی تشہیر کریں۔
- پہچانیں `input_required`, `inputRequests`، اور محفوظ شدہ `requestState`.
- حالت کو بغیر تبدیلی کے واپس بھیجیں، ساتھ میں `inputResponses` اور نئی JSON-RPC ID۔
- قبول، انکار، منسوخی، غلط جوابات، اور میعاد ختم شدہ حالت سے نمٹیں۔
- تسلسل کو اپنے کال کرنے والے اور دلائل سے وابستہ کریں، لیکن یہ دعویٰ کیے بغیر کہ دوبارہ چلانے کی
  روک تھام کی گئی ہے، یا صارف کے ان پٹ کو اجازت سمجھتے ہوئے۔
- اسے مسترد کریں جسے `resultType` آپ کا کلائنٹ نہیں پہچانتا، بجائے اس کے کہ اسے
  مکمل سمجھا جائے۔
- URL-mode ایلیسیٹیشن کے ذریعے خفیہ معلومات حاصل کریں: عین منزل دکھائیں، رضامندی
  طلب کریں، پہلے سے کبھی حاصل نہ کریں، اور نتیجے کے لیے اصل درخواست دوبارہ بھیجیں۔

## ضروری معلومات

مکمل کریں [کلائنٹ کا سبق](../02-client/README.md) اور
[بے حالت درخواستیں](../17-stateless-core/README.md)۔ نفاذ منتخب کریں:

| زبان | رن ٹائم | متعین SDK | ہدایات |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python حل](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modular packages 2.4.0؛ Node adapter 2.1.2 | [TypeScript حل](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404، `net10.0` | `ModelContextProtocol` اور ASP.NET Core integration 2.4.1 | [C# حل](solution/dotnet/README.md) |

کلاؤڈ وسائل یا ماڈل کی اسناد درکار نہیں۔ یہ ریپوزٹری کے
متعین ورژن ہیں، معاونت فراہم کرنے والی ابتدائی ترین ریلیز نہیں؛ دیکھیے
[معاونت کی کم از کم حد کی جدول](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java میں صرف URL-mode کلائنٹ ہے؛ دیکھیے
[مساوات کی مشق (Java)](#parity-exercise-java)۔ یہاں Rust نافذ نہیں کیا گیا؛
اس کی عدم موجودگی SDK کی خصوصیت کی حد کا ثبوت نہیں۔

## تبادلے کو چلائیں اور مشاہدہ کریں

اپنی زبان کی README پر عمل کریں۔ ڈیفالٹ طور پر کلائنٹ ایک حقیقی STDIO سرور شروع کرتا ہے۔
HTTP کے لیے، سرور کو اس کے ساتھ شروع کریں `--http`، پھر کلائنٹ کو دیں
`--url http://127.0.0.1:8018/mcp` ۔

| مرحلہ | حقیقی رویہ |
| --- | --- |
| ان پٹ سے پہلے | کلائنٹ کال کرتا ہے `preview_note` کے ساتھ `topic: "MCP"` اور فارم ایلیسیٹیشن کی صلاحیت کا میٹا ڈیٹا۔ |
| ان پٹ درکار ہے | سرور اس درخواست کو مکمل کرتا ہے، جس میں `resultType: "input_required"`، ایک `style` ان پٹ درخواست شامل ہے جس کا طریقہ `elicitation/create`ہے، اور تسلسل کی محفوظ حالت۔ |
| صارف کا فیصلہ | کلائنٹ پوچھتا ہے `brief`, `detailed`, `decline`، یا `cancel`۔ نامعلوم ان پٹ منظوری نہیں ہے۔ سرور کی طرف سے کلائنٹ کو کوئی درخواست نہیں بھیجی جاتی۔ |
| دوبارہ کوشش | کلائنٹ اسی ٹول کو انہی دلائل کے ساتھ، نئی JSON-RPC ID، عین `requestState`، اور `inputResponses.style`کے ساتھ کال کرتا ہے۔ تمام مطلوبہ میٹا ڈیٹا دوبارہ بھیجا جاتا ہے۔ |
| تکمیل | سرور حالت اور جواب کی توثیق کرتا ہے، پھر واپس کرتا ہے `resultType: "complete"`۔ قبول کرنے سے `brief` حاصل ہوتا ہے `brief note about MCP`؛ انکار/اور منسوخی سے نوٹ کے بغیر ایک خرابی کا نتیجہ ملتا ہے۔ |

Python اور TypeScript دونوں کالز واضح طور پر دکھاتے ہیں۔ C# اپنے SDK کا
ایلیسیٹیشن ہینڈلر اور خودکار دوبارہ کوشش استعمال کرتا ہے؛ وائر ٹیسٹ نئی ID،
بغیر تبدیلی حالت، دلائل، اور ان پٹ جواب کی تصدیق کرتے ہیں، محض فرض نہیں کرتے۔

اس صلاحیت کے بغیر فارم ان پٹ کی درخواست کرنے پر یہ واپس آتا ہے `-32021`۔ Python اور C#
ہر ٹول کال پر اسے واضح طور پر جانچتے ہیں۔ TypeScript کا ایلیسیٹیشن مددگار
ان پٹ درخواست واپس کرتے وقت اسے جانچتا ہے، جس میں جواب نہ ملنے پر دوبارہ پوچھنا بھی شامل ہے۔
پہلے سے مکمل پیش منظر واپس کرنے کے لیے ایلیسیٹیشن درکار نہیں۔ تینوں
SDK کلائنٹس اپنی دوبارہ کوششوں پر بھی فارم کی صلاحیت ظاہر کرتے رہتے ہیں۔

### جانچیں `resultType` عمل کرنے سے پہلے

یہ [بنیادی پروٹوکول](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
نتائج کے لیے تین اصول مقرر کرتا ہے:

- نتیجے میں **لازماً** شامل ہونا چاہیے `resultType`۔ 2026-07-28 ورژن پر چلنے والا سرور
  اگر اسے شامل نہ کرے تو اس نے ایک نامعتبر نتیجہ بھیجا ہے۔
- ایک `resultType` ایسی قدر جسے کلائنٹ نہیں پہچانتا **لازماً** نامعتبر سمجھی جانی چاہیے۔ معاونت یافتہ سیٹ میں بنیادی اقدار،
  اور `complete` شامل ہیں
  `input_required`، نیز ان ایکسٹینشنز کی قدریں جن کی تشہیر
  صلاحیتوں کے ذریعے کی گئی ہو۔ یہ کلائنٹ کوئی ایکسٹینشن ظاہر نہیں کرتا۔
- کلائنٹس **لازماً** غیر موجود `resultType` کو `complete` صرف
  پرانے پروٹوکول ورژن والے سرورز کے ساتھ پسماندہ مطابقت کی خاطر سمجھیں، جو
  یہ فیلڈ نہیں بھیجتے۔

Python SDK کسی ٹول کے ایسے نتیجے کو مسترد کرتا ہے جس میں `resultType` شامل نہ ہو، جب کنکشن 2026-07-28 پر ہو
، لیکن یہ نامعلوم سٹرنگ مثلاً `"mystery"`کو قبول کرتا ہے۔ Python
کلائنٹس اس خلا کو ایک چھوٹی سی `known()` جانچ کے ذریعے پُر کرتے ہیں، جو نتیجہ دکھانے کے بجائے
خرابی اٹھاتی ہے۔ `test_result_type.py` حقیقی سرور کے خلاف دونوں صورتوں کو ثابت کرتا ہے۔
۔

## تسلسل کی حالت محفوظ کریں

> [!WARNING]
> HTTP موڈ میں تدریسی مقصد کے عوامی شناختی نام استعمال ہوتے ہیں `Bearer local-alice` اور
> `Bearer local-bob`۔ یہ پروڈکشن کی توثیق نہیں ہیں: کوئی دوسرا مقامی
> صارف کسی بھی شناخت کی نقالی کر سکتا ہے۔ لسنرز صرف loopback پر بندھے ہیں، Host کو محدود کرتے ہیں،
> اور براؤزر کے Origin ہیڈرز مسترد کرتے ہیں۔ انہیں عوامی طور پر ظاہر یا ٹنل نہ کریں۔

سرور اس مقامی حد پر شناخت اخذ کرتا ہے، کبھی بھی `clientInfo`
یا ٹول کے کسی دلیل سے نہیں۔ STDIO عمل کی حد استعمال کرتا ہے، اور `local-process`.
پروڈکشن تعیناتیوں کے لیے آزادانہ طور پر توثیق شدہ اسناد اور ہر کال کی
اجازت درکار ہے۔

| نفاذ | حالت کا تحفظ |
| --- | --- |
| Python | `RequestStateSecurity` ایک بے ترتیب، صرف عمل کے اندر دستیاب کلید، میعاد، SDK درخواست کی پابندی، اور کال کرنے والے کی پابندی کے کال بیک کے ساتھ۔ |
| TypeScript | `createRequestStateCodec` بے ترتیب کلید اور میعاد کے ساتھ؛ دستخط شدہ طریقہ/کال کرنے والے کی پابندی، نیز محفوظ شدہ ٹول/موضوع کی قدریں جنہیں دوبارہ کوشش پر جانچا جاتا ہے۔ ٹوکن پر دستخط کیے گئے ہیں، **خفیہ کاری نہیں**. |
| C# | ASP.NET Core کی عارضی، محدود میعاد والی ڈیٹا پروٹیکشن؛ محفوظ شدہ کال کرنے والے، طریقے، ٹول، اور موضوع کو دوبارہ کوشش پر جانچا جاتا ہے۔ صارف کے پروفائل میں کوئی کلید نہیں لکھی جاتی۔ |

حالت دس منٹ بعد ختم ہو جاتی ہے۔ ٹیسٹ `SAMPLE_STATE_TTL_SECONDS=1` کو
پر سیٹ کرتے ہیں تاکہ طویل انتظار کے بغیر میعاد ختم ہونے کی جانچ ہو سکے۔ تمام نفاذ اپنی کلیدیں
دوبارہ شروع ہونے پر کھو دیتے ہیں۔ حقیقی ملٹی انسٹینس تعیناتی کے لیے محفوظ طور پر مشترک کلیدیں اور
مستقل شناختی حد درکار ہے۔

ٹوکن کلائنٹس کے لیے مبہم رکھیں اور ان میں راز شامل نہ کریں۔ سالمیت اور
میعاد کسی ٹوکن کو یک بار استعمال ہونے والا نہیں بناتے۔ ٹیسٹ جان بوجھ کر ایک درست
تسلسل کو دوبارہ چلاتا ہے اور وہی بے ضرر پیش منظر حاصل کرتا ہے۔ کسی تغیر کرنے والے ٹول کو
پائیدار، کال کرنے والے سے وابستہ idempotency یا لین دین کے تحت nonce استعمال کرنے کی ضرورت ہوگی۔
ان پٹ کی توثیق اور صارف کی رضامندی، اجازت کا متبادل نہیں ہیں۔

## رویے کی تصدیق کریں

ہر زبان اپنے حقیقی SDK سرور کے خلاف وہی پانچ ٹیسٹ چلاتی ہے۔ ان میں
دونوں ٹرانسپورٹس، حقیقی SDK کلائنٹس، اعلان کردہ صلاحیتیں، قبول کرنا/انکار/
منسوخی، غلط انداز، غیر موجود جوابات، چھیڑ چھاڑ، کال کرنے والے کی/موضوع میں تبدیلی،
میعاد ختم ہونا، اور محفوظ دوبارہ چلانا شامل ہیں۔ فارورڈنگ HTTP ریکارڈر SDK کلائنٹ کی
نئی retry ID اور حالت کے عین واپس بھیجے جانے کو جانچتا ہے۔ ٹیسٹ صرف
ٹیسٹ کے لیے شروع کیے گئے کلائنٹ کو متعین جوابات دیتے ہیں؛ عام کلائنٹ صارف کے انتخاب کا انتظار کرتا ہے۔

ہر سرور دریافت کرنے اور اس کی فہرست بنانے کے لیے Inspector 2.18.0 کو جدید موڈ میں استعمال کریں `preview_note`.
ریکارڈ شدہ Inspector 2.17.0 جانچ میں **ٹول کی دریافت**, شامل تھی، نہ کہ باہمی MRTR
تکمیل؛ مکمل ان پٹ تبادلے کے لیے SDK کلائنٹ یا ٹیسٹ استعمال کریں۔

HTTP ٹیسٹ صرف اس وقت شروع ہوتے ہیں جب سرور حقیقی `server/discover`
درخواست کا جواب دے۔ مشترک `readiness.py` مددگار 20
سیکنڈ تک وقفوں کے ساتھ دوبارہ کوشش کرتا ہے، پھر آخری خرابی کے ساتھ ناکام ہو جاتا ہے، لہٰذا سست مشین
غلط ناکامی کا سبب نہیں بنتی۔ سرور URL چھاپنے سے پہلے سننا بھی شروع کر دیتے ہیں۔

## اسناد ظاہر کیے بغیر براؤزر میں پوچھیں

فارم ایسا ہے جیسے استقبالیہ پر موجود شخص سے اونچی آواز میں سوال کا جواب دینا: وہ
آپ کا جواب سنتا اور آگے پہنچاتا ہے۔ URL موڈ ایسا ہے جیسے وہ آپ کو بینک کے ایک نجی بوتھ
کی طرف بھیجے۔ آپ بوتھ میں اپنا PIN درج کرتے ہیں، اور استقبالیہ پر موجود شخص اسے کبھی نہیں سنتا۔ جب آپ واپس آتے ہیں تو وہ
بینک سے دوبارہ پوچھتا ہے، اور بینک بتاتا ہے کہ آپ نے عمل مکمل کیا یا نہیں۔
۔

اس لیب میں، استقبالیہ پر موجود شخص MCP کلائنٹ ہے، بوتھ ایک چھوٹا صفحہ ہے جسے سرور
پر میزبانی کرتا ہے `127.0.0.1`، اور دوبارہ پوچھنا اصل ٹول کال کی
دوبارہ کوشش ہے۔ `demo_forecast` ٹول کو فرضی پیش گوئی واپس کرنے سے پہلے ایک فرضی API key درکار ہوتی ہے
۔ کلید کلائنٹ، اس کے لاگز، یا کسی ماڈل تک نہیں پہنچتی۔
یہ حصہ صرف Python میں نافذ کیا گیا ہے۔

### فارم موڈ یا URL موڈ منتخب کریں

| | فارم موڈ (`preview_note`) | URL موڈ (`demo_forecast`) |
| --- | --- | --- |
| سرور بھیجتا ہے | `mode: "form"`, `message`، اور `requestedSchema` | `mode: "url"`, `message`، اور `url`؛ کوئی فیلڈ نہیں |
| شخص جواب دیتا ہے | کلائنٹ کے اپنے UI میں | سرور کے صفحے پر، براؤزر میں |
| کلائنٹ واپس کرتا ہے | `accept` کے ساتھ `content`, `decline`، یا `cancel` | `accept` (صرف رضامندی), `decline`، یا `cancel`؛ کوئی مواد نہیں |
| جواب کون دیکھتا ہے | کلائنٹ، پھر سرور | صرف سرور |
| اسے استعمال کریں | غیر حساس انتخابوں کے لیے، مثلاً نوٹ کا انداز | پاس ورڈز، API keys، رسائی ٹوکنز، ادائیگی کی اسناد |
| کلائنٹ کی رضامندی | `elicitation.form` (ایک خالی `elicitation` آبجیکٹ بھی فارم ہی کا مطلب ہوتا ہے) | `elicitation.url` |

> [!IMPORTANT]
> سرورز **ہرگز نہیں** پاس ورڈز، API keys، رسائی
> ٹوکنز یا ادائیگی کی اسناد مانگنے کے لیے فارم موڈ استعمال کریں، اور انہیں **لازماً** URL موڈ استعمال کرنا چاہیے
> ([Elicitation: صارف کے تعامل کا ماڈل](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> کسی فارم میں پاس ورڈ فیلڈ کبھی شامل نہ کریں، حتیٰ کہ ڈیمو کے لیے بھی نہیں۔

### تبادلے کے مراحل پر عمل کریں

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **رضامندی دیں.** کلائنٹ اعلان کرتا ہے
   `{"elicitation": {"form": {}, "url": {}}}` ہر درخواست کی
   `_meta["io.modelcontextprotocol/clientCapabilities"]`میں۔ سرورز **ہرگز نہیں**
   ایسا موڈ بھیج سکتے جس کی کلائنٹ معاونت نہ کرتا ہو
   ([صلاحیتیں](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   کے بغیر `url`، سرور خرابی واپس کرتا ہے `-32021` کے ساتھ
   `data.requiredCapabilities` اور کوئی لنک نہیں بناتا۔ فارم کا متبادل موڈ نہیں ہے،
   کیونکہ خفیہ معلومات کے لیے فارم موڈ استعمال نہیں ہو سکتا۔ جب بھی آپ کوئی
   دیتے ہیں تو Python SDK دونوں موڈز کی تشہیر کرتا ہے، اس لیے `elicitation_callback`، لہٰذا `url_client.py` ایسی فارم درخواستیں منسوخ کرتا ہے جنہیں وہ دکھا نہیں سکتا۔
   ۔
2. **غیر مبہم طور پر ربط قائم کریں.** لنک کے آخر میں 32 حروف کی بے ترتیب ID ہوتی ہے۔ اس میں
   صارف کا نام، شہر، یا کلید نہیں ہوتی۔ سرور مالک اور میعاد کو اپنی
   میموری میں رکھتا ہے اور یہی ID `requestState`میں شامل کرتا ہے، جو `MCPServer` اس طرح محفوظ کرتا ہے کہ
   کلائنٹ اسے پڑھ یا تبدیل نہ کر سکے۔
3. **رضامندی طلب کریں.** کلائنٹ دکھاتا ہے کہ کون سا سرور پوچھ رہا ہے، وجہ،
   مکمل URL، اور نمایاں میزبان، نیز Punycode، متن
   سے پہلے `@`اور غیر HTTPS صفحات کے بارے میں تنبیہات۔ صرف `open` ہی براؤزر کھولتا ہے؛ کوئی اور
   جواب منسوخی ہے۔ کلائنٹ کبھی URL یا اس کا میٹا ڈیٹا حاصل نہیں کرتا۔
4. **متبادل ذریعے سے مکمل کریں.** صفحہ کلید صرف اسی شخص سے قبول کرتا ہے
   جس نے درخواست شروع کی، صرف اپنے ہی origin سے، اور صرف ایک بار۔
5. **نتیجہ معلوم کرنے کے لیے دوبارہ کوشش کریں.** `accept` کا مطلب ہے «میں نے رضامندی دی»، نہ کہ «میں نے مکمل کر لیا»۔
   کلائنٹ اصل `tools/call` کو نئی JSON-RPC ID،
   وہی دلائل، عین `requestState`، اور `inputResponses.connect`.
   کے ساتھ دوبارہ بھیجتا ہے۔ سرور اپنا ذخیرہ جانچتا ہے۔ اگر صفحہ مکمل نہ ہوا ہو تو سرور
   ایک اور `input_required` اسی لنک کے ساتھ واپس کرتا ہے، اور کلائنٹ
   دوبارہ رضامندی نہیں مانگتا
   ([URL موڈ کی درخواستیں](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

ورژن 2026-07-28 نے `notifications/elicitation/complete` اور
`elicitationId` فیلڈ کو ہٹا دیا۔ کلائنٹ اصل
درخواست دوبارہ بھیج کر نتیجہ معلوم کرتا ہے، اور سرورز جو دوبارہ کوششوں کو مربوط کرنا چاہتے ہیں، اپنا شناخت کنندہ اس میں رکھتے ہیں
`requestState` ([تبدیلیوں کے نوشتہ کی شے 11](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
تکمیل کی اطلاع کا انتظار نہ کریں۔

### URL موڈ کی لیب چلائیں

میں `solution/python`، جس میں
[Python حل](solution/python/README.md) کا ماحول فعال ہو:

```powershell
python -W error url_client.py
```

ٹائپ کریں `open`۔ آپ کا طے شدہ براؤزر صفحہ کھول دے گا۔ بطور `local-process`,
کوئی فرضی کلید درج کریں، مثلاً `demo-key-12345` (8 سے 64 حروف، ہندسے، ہائفن یا
انڈر اسکور)اور منتخب کریں **Connect**. ٹرمینل پر واپس جائیں اور Enter دبائیں۔
ہر بار چلانے پر پورٹ اور لنک ID مختلف ہوں گے:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

اگر آپ مکمل کرنے سے پہلے Enter دبائیں، تو آپ کو دوسری
`input_required` لائن نظر آئے گی اور `The server says the browser step isn't finished yet.`
دوبارہ چلائیں اور ٹائپ کریں `decline` تاکہ واضح طور پر ناکامی کا نتیجہ نظر آئے:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

استعمال کریں `--no-browser` براؤزر کھولنے کے بجائے URL دکھانے کے لیے۔ HTTP کے لیے،
چلائیں `python -W error url_server.py --http` ایک ٹرمینل میں اور
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` دوسرے میں۔
کلائنٹ بھیجتا ہے `Bearer local-alice`، اس لیے صفحے میں بطور `local-alice`.
لاگ ان کریں۔ یہ تربیتی لاگ اِن عوامی ہیں؛ حقیقی صفحہ اپنا لاگ اِن استعمال کرتا ہے، مثلاً
OpenID Connect سیشن۔

### لیب سکیورٹی قواعد پر کیسے پوری اترتی ہے

تمام قواعد
[elicitation صفحے](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
سے لیے گئے ہیں، سوائے جہاں دوسری بات درج ہو۔

| قاعدہ | درجہ | اس لیب میں |
| --- | --- | --- |
| بتائیں کہ معلومات کی درخواست کون سا سرور کر رہا ہے | کلائنٹ **لازماً** | پرومپٹ میں سرور اور اس کا ٹرانسپورٹ بتایا جاتا ہے۔ |
| انکار اور منسوخی کے واضح اختیارات دیں | کلائنٹ **لازماً** | `decline` اور `cancel` پرومپٹ میں؛ `cancel` انتظار کے دوران۔ |
| URL یا اس کے میٹا ڈیٹا کو پہلے سے نہ لائیں | کلائنٹ **ہرگز نہیں** | کلائنٹ کبھی صفحے سے رابطہ نہیں کرتا؛ ٹیسٹ ہر صفحہ درخواست کو شمار کرتے ہیں۔ |
| واضح رضامندی کے بغیر URL نہ کھولیں | کلائنٹ **ہرگز نہیں** | صرف `open` براؤزر شروع کرتا ہے۔ |
| رضامندی سے پہلے مکمل URL دکھائیں | کلائنٹ **لازماً** | `Full URL:` لائن، جس میں غیر ASCII حروف کو ایسکیپ کیا گیا ہو۔ |
| ڈومین نمایاں کریں؛ Punycode کے بارے میں انتباہ دیں | کلائنٹ **چاہیے** | `Destination: >>> host <<<` اور انتباہات۔ |
| URL اس طرح کھولیں کہ کلائنٹ اور ماڈل اس کا مواد یا ان پٹ نہ دیکھ سکیں | کلائنٹ **لازماً** | سسٹم براؤزر اسے کھولتا ہے؛ کلائنٹ صفحہ کبھی نہیں پڑھتا۔ |
| URL میں صارف کا ڈیٹا یا پہلے سے تصدیق شدہ رسائی نہ ہو | سرور **ہرگز نہیں** | لنک میں صرف بے ترتیب ID ہوتی ہے؛ صفحے پر پھر بھی لاگ اِن درکار ہوتا ہے۔ |
| جو صارف یہ مرحلہ مکمل کرے، وہی اسے شروع کرنے والا صارف ہو | سرور **لازماً** | صفحے کا لاگ اِن لنک بنانے والے کالر سے مطابقت رکھنا چاہیے۔ |
| elicitation کو کلائنٹ اور صارف کی شناخت سے منسلک کریں | سرور **لازماً** | لنک اور مہر بند `requestState` کالر سے منسلک ہوتے ہیں۔ |
| اسناد کلائنٹ سے گزر کر نہیں جاتیں؛ سرور انہیں کلائنٹ کو نہیں بھیجتا | **لازماً** ([OAuth فلو کا حصہ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ٹول کا نتیجہ صرف یہ بتاتا ہے کہ کلید سرور پر ہی رہی۔ |
| انکار اور منسوخی کو سنبھالیں | سرور **لازماً** | سرور لنک ضائع کر دیتا ہے اور خرابی کا نتیجہ واپس کرتا ہے۔ |
| ترقیاتی ماحول سے باہر HTTPS استعمال کریں | سرور **چاہیے** | لوپ بیک HTTP صرف اس لیب کے لیے ہے۔ |

یہ طریقے مشق کے لیے ہیں، پروٹوکول کے قواعد نہیں: ہر لنک صرف ایک بار کام کرتا ہے اور
درخواست کی حالت کے ساتھ دس منٹ بعد ختم ہو جاتا ہے، اور صفحہ جانچتا ہے `Host`
اور `Origin` اور بھیجتا ہے `no-store` اور ایک محدود Content Security Policy۔
URL موڈ کسی تیسرے فریق کی سروس سے رابطہ کرتا ہے؛ یہ MCP سرور میں لاگ اِن نہیں ہے۔
سرورز **ہرگز نہیں** صارفین کی اجازت دینے کے لیے URL موڈ پر انحصار کریں۔

### URL موڈ کی توثیق کریں

میں `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

توقع کریں `Ran 27 tests` اور `OK`۔ ٹیسٹ داخل کردہ
کال بیکس کے ذریعے صارف کی طرف سے جواب دیتے ہیں اور مقامی HTTP کلائنٹ کے ساتھ براؤزر کا کردار ادا کرتے ہیں، اس لیے کوئی حقیقی براؤزر
نہیں کھلتا۔

| کیا ثابت ہوتا ہے | میں ٹیسٹ `test_url_mode.py` جب تک دوسری بات درج نہ ہو |
| --- | --- |
| مقامی رضامندی | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| عین منزل اور رضامندی | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| پہلے سے کچھ نہیں لایا جاتا | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| مبہم ارتباط | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| راز کلائنٹ سے باہر رہتا ہے | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| نتیجے کے لیے دوبارہ کوشش؛ کوئی `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| فارم یا URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| انکار کا نتیجہ واضح طور پر ناکامی ہوتا ہے | `test_decline_discards_the_link_and_a_replay_starts_over` |
| وہی صارف شروع اور مکمل کرتا ہے | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| نامعلوم `resultType` غلط ہے | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### مطابقت کی مشق (Java)

URL موڈ کلائنٹ کو Java SDK کے جدید API پر منتقل کریں
(`io.modelcontextprotocol.modern`)۔ ایک مکمل حل
[Java URL موڈ کلائنٹ](solution/java/README.md)میں ہے۔ یہ صرف کلائنٹ ہے؛ یہ رابطہ کرتا ہے
Python سے `url_server.py`.

1. اعلان کریں `elicitation.url` ہر درخواست کی کلائنٹ صلاحیتوں میں۔
2. جب کوئی ٹول واپس کرے `input_required` URL موڈ کی درخواست کے ساتھ، دکھائیں
   سرور کا نام، مکمل URL اور میزبان، پھر پڑھیں `open`, `decline`، یا
   `cancel`.
3. URL صرف اس کے بعد کھولیں کہ `open`، `java.awt.Desktop.browse` یا اسے
   دکھا کر۔ کلائنٹ سے اس پر کوئی HTTP درخواست نہ بھیجیں۔
4. اصل کو دوبارہ آزمائیں `tools/call` نئی درخواست ID، وہی
   آرگیومنٹس، عین `requestState`اور `inputResponses.connect`.
5. کسی بھی `resultType` کے علاوہ رد کریں `complete` یا `input_required`.
6. اسے ہدف بنائیں `url_server.py --http` اور تصدیق کریں کہ یہ وہی
   `complete:` اور `error: decline:` لائنیں دکھاتا ہے جو Python کلائنٹ دکھاتا ہے۔

مکمل حل میں JUnit کے 4 ٹیسٹ ہیں، اور `parity_check.py` 6 منظرنامے چلاتا ہے
جو Java اور Python کے ٹرانسکرپٹس کا سطر بہ سطر موازنہ کرتے ہیں۔ ایک کمی باقی ہے:
Java SDK 2.2.0 ایسا نتیجہ قبول کرتا ہے جس میں `resultType` نہ ہو `complete`کے طور پر، حتیٰ کہ
2026-07-28 سرور سے بھی، اور مطابقت کا ایک ٹیسٹ اس بات کو ریکارڈ کرتا ہے۔ حقیقی براؤزر کھولنا
**غیر مصدقہ ہے**; خودکار جانچ میں `--no-browser`.

## یہ کس چیز کی جگہ لیتا ہے

Elicitation میں موجودہ
[MRTR پیٹرن استعمال ہوتا ہے](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
یہ متروک Sampling یا Roots پے لوڈز کو تجویز کردہ API میں تبدیل نہیں کرتا۔
ماڈل جنریشن کے لیے موجودہ
[براہِ راست فراہم کنندہ کے کلائنٹس](../03-llm-client/README.md) یا
[براہِ راست ماڈل کال کریں (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
سیاق و سباق کے لیے استعمال کریں [اجازت یافتہ دستاویز کے آرگیومنٹس](../17-stateless-core/README.md).
دیکھیں [جہاں سبق 3.14 نے منتقل کیا](../14-sampling/README.md) اور
[متروک رجسٹری](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## ماخذ کا ماخذ

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  اور `src/mcp/server/mcpserver/tools/base.py`;
  [MRTR رہنما](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  اور `packages/server/src/server/requestStateCodec.ts`
  ([ماخذ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  اور `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([ماخذ](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- URL موڈ میں نصب شدہ `mcp==2.3.0` اقسام `ElicitRequestURLParams` استعمال ہوتی ہیں اور
  `InputRequiredResult` (`mcp_types/_types.py`)۔ کلائنٹ کی صلاحیت آتی ہے
  سے `ClientSession` (`mcp/client/session.py`)، جو فارم اور URL موڈز کو ایک ساتھ ظاہر کرتا ہے، جب بھی کوئی
  متعین ہو۔ `elicitation_callback` متعین ہو۔
- تفصیلات: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [کثیر مرحلہ راؤنڈ ٹرپ درخواستیں (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` قواعد](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  اور [تبدیلیوں کا ریکارڈ](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

درج شدہ رنز اور حدود یہاں موجود ہیں: [منتقلی کی رپورٹ](../../working/mcp-2026-07-28-migration.md).
واپس جائیں [ماڈیول کے سیکھنے کے راستے پر](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
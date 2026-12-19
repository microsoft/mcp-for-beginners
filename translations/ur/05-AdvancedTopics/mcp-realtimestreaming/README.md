# MCP کے ذریعے ریئل ٹائم ڈیٹا پراسیس کریں

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

قابلِ عمل مثالیں Python استعمال کرتی ہیں **3.13.17** اور `mcp` **2.3.0** سے
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**مرحلہ 5 · اعلیٰ درجے کا · متوقع وقت 60–120 منٹ**, سیٹ اپ، ڈاؤن لوڈز،
اور کلاؤڈ کی فراہمی کے علاوہ۔ مکمل کریں [ماڈیول 09](../../09-CaseStudy/README.md)
اور تیار کریں [مقامی ٹیسٹ ماحول](../README.md#run-and-validate).
بروکر ایک ایسی سروس ہے جو ایپلیکیشنز کے درمیان ایونٹس وصول اور تقسیم کرتی ہے۔
Pulsar سبسکرپشن یہ طے کرتی ہے کہ کنزیومرز پیغامات کو کیسے بانٹتے اور ان کی وصولی کی تصدیق کرتے ہیں۔
سرور کی جانب سے بھیجے گئے ایونٹس (SSE) سرور کے لیے HTTP پر ایونٹس بھیجنے کا ایک طریقہ ہیں۔

## سیکھنے کے مقاصد

- بروکر کے ذریعے ڈیٹا کی اسٹریمنگ اور MCP کے جوابی ڈیٹا کی اسٹریمنگ میں فرق کریں۔
- درخواست کے دائرہ کار میں پیش رفت کے ساتھ محدود ایونٹس کے بیچ کو پراسیس کریں۔
- بیک پریشر، منسوخی، ترتیب، اور دوبارہ چلانے کی پالیسیاں لاگو کریں۔
- ٹاسک ہینڈل، سبسکرپشن، اور درخواست کی پیش رفت میں سے انتخاب کریں، اور
  ہر ایک کی ناکامی سے بحال ہوں۔
- Kafka/انٹیگریشن کو باہمی طور پر قابلِ عمل MCP اینڈپوائنٹ کے پیچھے ڈیزائن کریں۔

## مثال چلائیں

شروع کریں `stream_observations` میں
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). یہ 1-10
مصنوعی مشاہدات پراسیس کرتا ہے، ہر مشاہدے کے بعد پیش رفت کی اطلاع دیتا ہے، اور ایک حتمی
ساختہ نتیجہ واپس کرتا ہے۔ مصنوعی اقدار واضح ٹیسٹ فکسچرز ہیں،
بروکر کی ناکامی پر پروڈکشن کے متبادل طریقے نہیں۔

سے `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

ٹیسٹ سرکاری SDK کے ذریعے کال کرتا ہے، مشاہدات کی ترتیب اور
پیش رفت کی تین اپ ڈیٹس کی تصدیق کرتا ہے، اور حتمی `resultType: "complete"`.
کلائنٹ کے آؤٹ پٹ میں ایسا نتیجہ تلاش کریں جس میں تین مشاہدات ہوں اور
سلسلے کی اقدار `0`, `1`، اور `2`ہوں۔ اگر Python امپورٹ ناکام ہو تو فعال کریں
ماحول کو [ماڈیول کے سیٹ اپ](../README.md#run-and-validate).
کا [قطار اڈاپٹر](../../../../05-AdvancedTopics/samples/queue_transport.py) محدود
ایک پیغام والی قطاروں اور متعین نقل و حمل کی صفائی کا مظاہرہ کرتا ہے۔

## تین مختلف اسٹریمز

| اسٹریم | مقصد | دورانیہ |
| --- | --- | --- |
| بروکر ٹاپک | پائیدار ایونٹس اور چیک پوائنٹس | MCP سے آزاد |
| ٹول کا جواب/پیش رفت | ایک عمل کا کام رپورٹ کریں | وہ درخواست |
| `subscriptions/listen` | شمولیت اختیار کی گئی تبدیلی کی اطلاعات | ایک POST اسٹریم |

من مانے ٹیلی میٹری ڈیٹا کو MCP کے ریسورس میں تبدیلی کی اطلاعات کے طور پر نہ بھیجیں، اور نہ ہی
کسی عمومی بروکر سبسکرپشن کے طور پر ٹول کی درخواست کو ہمیشہ کے لیے کھلا رکھیں۔ محدود
سوالات، اسنیپ شاٹس، یا ایپلیکیشن کے لیے موزوں سرور کے جاری کردہ کرسر ہینڈلز ظاہر کریں۔
ہینڈلز کی میعاد ختم ہونی چاہیے، انہیں منسوخ کیا جا سکے، اور ہر استعمال پر اجازت کی جانچ ہونی چاہیے۔

MCP میں کنکشن کی سطح پر کوئی ابتدائی مرحلہ یا پروٹوکول سیشن نہیں ہوتا۔ ٹوٹا ہوا
جوابی اسٹریم اپنی زیرِ عمل درخواست کھو دیتا ہے؛ موجودہ Streamable HTTP
SSE ایونٹ IDs یا `Last-Event-ID`کے ذریعے دوبارہ شروع نہیں ہوتا۔ ایپلیکیشن کرسر
ارادی طور پر دوبارہ چلانے میں مدد دے سکتا ہے، لیکن یہ نقل و حمل کو دوبارہ شروع کرنے کی صلاحیت نہیں ہے۔

## بعد میں دوبارہ پوچھیں، تبدیلی پر مجھے بتائیں، یا بتائیں کہ کام کیسا چل رہا ہے

جب کلائنٹ محض جواب کا انتظار نہ کر سکے، تو وہ تین میں سے ایک
سوال پوچھ رہا ہوتا ہے۔ MCP 2026-07-28 ہر سوال کا جواب ایک مختلف طریقۂ کار سے دیتا ہے، اور ہر
طریقۂ کار الگ انداز میں ناکام ہوتا ہے۔ انتخاب اپنے سوال کی بنیاد پر کریں، نہ کہ لفظ
"اسٹریمنگ":

| طریقۂ کار | MCP کا طریقۂ کار | استعمال ہونے والا اسٹریم | اسے کون شروع کرتا ہے | ناکامی پر کیا ہوتا ہے | کلائنٹ آگے کیا کرتا ہے | لیب |
| --- | --- | --- | --- | --- | --- | --- |
| **بعد میں دوبارہ پوچھیں** | Tasks ایکسٹینشن، `io.modelcontextprotocol/tasks`. یہ ایک Beta ایکسٹینشن ہے جسے آپ خود فعال کرتے ہیں؛ یہ بنیادی پروٹوکول کا حصہ نہیں۔ ایک کال ٹاسک ہینڈل واپس کرتی ہے؛ پھر آپ استعمال کرتے ہیں `tasks/get`, `tasks/update`، اور `tasks/cancel`. | کوئی اسٹریم کھلا نہیں رکھا جاتا۔ ہر پول ایک مختصر درخواست ہے، جس کا اپنا جوابی پیغام ہوتا ہے۔ | کلائنٹ ایکسٹینشن کا اعلان کرتا ہے۔ سرور ہر درخواست کے لیے فیصلہ کرتا ہے کہ ہینڈل واپس کرنا ہے یا نہیں۔ | کسی دوسرے کالر کا `tasks/get` حاصل کرتا ہے `-32602`. ایک `tasks/cancel` کی تصدیق اس وقت ہوتی ہے جب ٹاسک ابھی `working`. | ٹاسک ID کو پائیدار اسٹوریج میں رکھیں، اور پول کریں `pollIntervalMs` یہاں تک کہ ٹاسک کسی اختتامی حالت تک پہنچ جائے۔ | [Tasks کی لیب](../mcp-tasks/README.md#run-the-lab) |
| **کیٹلاگ میں تبدیلی پر مجھے بتائیں** | بنیادی `subscriptions/listen`, جیسے فلٹرز کے ساتھ `toolsListChanged` یا `resourceSubscriptions`, ایک تصدیق، اور سبسکرپشن ID کے ساتھ ٹیگ کردہ اطلاعات۔ | سننے کی درخواست کا اپنا طویل مدتی جوابی اسٹریم۔ | کلائنٹ، ان اطلاعات کی اقسام کے نام دے کر جو وہ چاہتا ہے۔ | اسٹریم بغیر کسی `subscriptions/listen` نتیجے کے ختم ہو جاتا ہے۔ اس کے بند ہونے کے دوران ہونے والی تبدیلی دوبارہ نہیں بھیجی جاتی۔ | نئی درخواست ID کے ساتھ دوبارہ سنیں، نئی تصدیق کا انتظار کریں، پھر اپنی مطلوبہ چیز دوبارہ پڑھیں۔ | [سبسکرپشنز کی لیب](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **بتائیں کہ یہ درخواست کیسی چل رہی ہے** | بنیادی `notifications/progress`, جس کا میل اس `progressToken` سے ہوتا ہے جو درخواست نے `_meta`. | اسی ایک درخواست کا جوابی اسٹریم۔ | کلائنٹ، ایک `progressToken`بھیج کر۔ سرور طے کرتا ہے کہ اطلاع دینی ہے یا نہیں۔ | 2 میں سے 2 کی پیش رفت پہنچنے کے بعد جواب گم ہو جاتا ہے۔ کوئی چیز اسٹریم دوبارہ شروع نہیں کرتی یا جواب پھر سے نہیں بھیجتی۔ | نتیجہ جاننے کے لیے دوبارہ پڑھیں، یا نئی درخواست ID کے ساتھ نئی درخواست بھیجیں۔ تحریری عمل کے ساتھ ایک آپریشن کلید بھیجیں۔ | [سبسکرپشنز کی لیب، کال اسٹریم](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

آپ انہیں اکٹھا استعمال کر سکتے ہیں۔ سبسکرپشنز کی لیب ایک سننے والا اسٹریم کھلا رکھتی ہے
جب کہ وہ پیش رفت رپورٹ کرنے والے ٹول کو کال کرتی ہے، اور کلائنٹ ان دونوں میں فرق
ان کے ذریعے کرتا ہے `subscriptionId` اور `progressToken`.

### ٹریسز ریکارڈ اور جانچیں

نیچے دی گئی ہر ناکامی کی ٹریس لیبز کے اپنے سرور کوڈ کے حقیقی رَن سے آتی ہے،
نہ کہ ہاتھ سے لکھی گئی مثال سے۔ [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) چلاتا ہے
ہر منظرنامے کو علیحدہ Python عمل میں، ہر پیغام ریکارڈ کرتا ہے، اور
ایک ناکامی شامل کرتا ہے۔ `05-AdvancedTopics/mcp-realtimestreaming/traces`سے چلائیں:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` دونوں لیبز دوبارہ چلاتا ہے اور نئی ریکارڈنگ کا محفوظ شدہ
فکسچرز سے موازنہ کرتا ہے۔ یہ دکھاتا ہے `Checked 3 fixtures: a fresh capture of each lab matches.`
اسکرپٹ کو `--check` کے بغیر چلائیں تاکہ لیب میں تبدیلی کے بعد فکسچرز دوبارہ لکھے جائیں۔
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) صرف محفوظ شدہ فکسچرز پڑھتا ہے، اس لیے اسے
نیٹ ورک کی ضرورت نہیں۔ یہ اختتام پر دکھاتا ہے `Ran 19 tests` اور `OK`، اور ہر ٹیسٹ کا نام
اس دعوے کے مطابق ہے جسے وہ جانچتا ہے، مثلاً
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ہر اقتباس کو سمیٹ کر ہر پیغام کے لیے ایک سطر میں دکھایا گیا ہے:

- `->` کلائنٹ سے سرور کی جانب ہے، `<-` سرور سے کلائنٹ کی جانب ہے، اور `XX` وہ سرور کا
  پیغام ہے جسے ٹیسٹ ریلے نے گرا دیا۔
- `#` لائنیں دکھاتی ہیں کہ کلائنٹ ایپ نے کیا دیکھا، یا لیب نے کون سا قدم اٹھایا۔
- اقتباسات میں شامل نہیں `jsonrpc`، ہر درخواست کا `_meta` (پروٹوکول ورژن،
  کلائنٹ کی معلومات، اور صلاحیتیں)، کیش اشارے، TTLs، ٹاسک کے ٹائم اسٹیمپس،
  `isError: false`، مواد `type`، اور ریسورس کا `uri` اور `mimeType` پڑھنے کے نتائج میں۔ ان میں
  اور `server/discover` کے تبادلے بھی شامل نہیں۔ ان میں `tools/list`
  اور سبسکرپشن ID شامل ہیں۔ فکسچرز میں `progressToken` ہر پیغام موجود ہے، اور
  ہر اقتباس کی سطر ان کے مقابل جانچتا ہے۔ `test_readme_excerpts_come_from_the_fixtures`
  ہر اقتباس کی سطر ان کے مقابل جانچتا ہے۔

### ناکامی کی ٹریس: بعد میں دوبارہ پوچھیں

ماخذ: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ریکارڈ کی گئی [Python Tasks لیب](../mcp-tasks/solution/python/README.md)
کے ذریعے میموری میں موجود Streamable HTTP پر۔ ہر `->` اور `<-` جوڑا ایک POST اور اس کے
HTTP جواب پر مشتمل ہے۔ Alice اور Bob الگ کلائنٹس ہیں، جن کے اپنے bearer
ٹوکن ہیں، اس لیے ہر ایک درخواست ID 1 سے شروع ہوتا ہے اور `server/discover`. `<taskId>`
بے ترتیب ٹاسک ID کی جگہ لیتا ہے، اور فکسچر کبھی بھی `Authorization`
ہیڈر ریکارڈ نہیں کرتا۔

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**یہ کیا دکھاتا ہے:** ٹاسک ہینڈل اسناد نہیں ہے، اور منسوخی کی
تصدیق کا مطلب کام کا اختتام نہیں۔ Bob کو انکار کر دیا جاتا ہے، اور Alice کا ٹاسک
رہتا ہے `working` جب تک بعد کا پول یہ نہ دکھا دے کہ `cancelled`.

میں `tasks/get` جواب، `resultType: "complete"` جواب کی وضاحت کرتا ہے،
اور `status` ٹاسک کی وضاحت کرتا ہے۔ یہ اصول
[Tasks specification](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [ٹاسک کی منسوخی](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  "کامیابی پر، سرور **MUST** درخواست کی تصدیق خالی
  نتیجے کے ساتھ کرے۔" ٹاسک کی قابلِ مشاہدہ حالت "**MAY** برقرار رہ سکتی ہے `working` (یا کوئی
  دوسری غیر اختتامی حالت) تصدیق کے بعد بھی۔" "منسوخی
  **تعاون پر مبنی ہے**: درخواست ارادہ ظاہر کرتی ہے، اور سرور فیصلہ کرتا ہے کہ آیا
  اور اسے کب پورا کرنا ہے۔"
- [سیکیورٹی کے پہلو](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  "سرورز **MUST** ہر ٹاسک سے متعلق درخواست پر تصدیق اور اجازت کی جانچ
  کریں تاکہ یقینی ہو کہ کلائنٹ کو کسی
  ٹاسک تک رسائی کی اجازت ہے۔"
- [ٹاسک پولنگ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  "کلائنٹس **SHOULD** ٹاسک IDs کو پائیدار اسٹوریج میں محفوظ رکھیں تاکہ پولنگ
  کریش یا دوبارہ آغاز کے بعد جاری رہ سکے۔"

"Invalid یا غیر موجود `taskId`" کے لیے، specification کے
[پروٹوکول کی خرابیوں میں](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
کہا گیا ہے کہ "سرورز **MUST** یہ خرابی واپس کریں `tasks/get`"، یعنی `-32602`.
spec کسی دوسرے کالر کے ٹاسک کے لیے خرابی متعین نہیں کرتی۔ یہی
`-32602` واپس کرنا لیب کا
[طریقہ ہے](../mcp-tasks/README.md#practice-in-this-lab)، تاکہ کالر یہ
معلوم نہ کر سکے کہ کسی اور کا ٹاسک موجود ہے یا نہیں۔ specification کلائنٹ کو یہ بھی اجازت دیتی ہے کہ وہ
کال کرنے کے بعد پولنگ روک دے۔ `tasks/cancel`اگر نتیجہ آپ کے لیے اہم ہے تو
پولنگ جاری رکھیں: کام پھر بھی مکمل ہو سکتا ہے بطور `completed`.

### ناکامی کی ٹریس: کیٹلاگ میں تبدیلی پر مجھے بتائیں

ماخذ:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ریکارڈ کی گئی [سبسکرپشنز کی لیب](../../03-GettingStarted/19-subscriptions/README.md)
سرکاری SDK کے میموری میں موجود اسٹریمز پر، جو وہی پیغامات لے جاتے ہیں جو
stdio۔ `A`, `writer`، اور `B` ایک سرور سے جڑے تین کلائنٹ کنکشن ہیں اور
ایک بورڈ۔ درخواست IDs خود SDK کے ہیں، اور کوئی چیز چھپائی نہیں گئی۔

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**یہ کیا دکھاتا ہے:** نئے سننے والے اسٹریم کو نئی ID اور نئی
تصدیق ملتی ہے، مگر وہ تبدیلی نہیں ملتی جو اس سے چھوٹ گئی تھی۔ کلائنٹ اس تبدیلی کے بارے میں صرف
`Missed during disconnect` بورڈ دوبارہ پڑھ کر جانتا ہے، جو
نظرثانی 0 سے نظرثانی 1 پر چلا گیا۔

یہ اصول
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
صفحے سے ہیں:

- [تصدیق](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  "سرور **MUST** بھیجے `notifications/subscriptions/acknowledged` سبسکرپشن کی ID رکھنے والا پہلا پیغام
  کے طور پر `_meta` کے تحت
  `io.modelcontextprotocol/subscriptionId`".
- [مہذب طریقے سے بند ہونا](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  ایسا ٹرانسپورٹ جو تکمیل کا نتیجہ دیے بغیر بند ہو جائے، اس بات کی "نشاندہی کرتا ہے کہ ایک
  غیر متوقع منقطع ہونا پیش آیا ہے، جسے کلائنٹ **MAY** دوبارہ
  کنکشن قائم کرنے کا محرک سمجھے۔" stdio پر، "کلائنٹ **MUST** دوبارہ بھیجے `subscriptions/listen` تاکہ
  اپنی سبسکرپشنز دوبارہ قائم کر سکے — سرور دوبارہ کنکشن کے بعد سبسکرپشن کی کوئی حالت
  برقرار نہیں رکھتا۔"

نیا اسٹریم چھوٹی ہوئی تبدیلی دوبارہ نہیں بھیجتا، اس لیے
نئی تصدیق کے بعد دوبارہ پڑھنا کلائنٹ کے لیے تازہ ترین حالت تک پہنچنے کا طریقہ ہے۔ لیب ایک
ریسورس کی اپ ڈیٹس کو سبسکرائب کرتی ہے۔ `toolsListChanged`, `promptsListChanged`، اور
`resourcesListChanged` فلٹرز اسی سننے والے اسٹریم، تصدیق، اور
بحالی کا طریقہ استعمال کرتے ہیں، لیکن اس ٹریس میں ان کی جانچ نہیں ہوتی۔

### ناکامی کی ٹریس: بتائیں کہ یہ درخواست کیسی چل رہی ہے

ماخذ: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
سبسکرپشنز کی لیب کے `import_tasks` اور `add_task` ٹولز سے ریکارڈ کی گئی
اسی میموری میں موجود اسٹریمز پر۔ کنکشن `C` میں پہلے سے سننے والا اسٹریم
`listen-1` کھلا ہے۔ ریلے دو جوابات گرا دیتا ہے: `import_tasks` کے بعد نتیجہ
دونوں پیش رفت کی اطلاعات، اور ایک کلیدی `add_task`کا جواب۔ SDK کا
ایک سیکنڈ کا ٹائم آؤٹ پھر اطلاع دیتا ہے `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**یہ کیا دکھاتا ہے:** پیش رفت 2 میں سے 2 تک پہنچی، لیکن جواب کبھی نہیں آیا، اس لیے
پیش رفت نے کلائنٹ کو بتایا کہ کام جاری ہے، نہ کہ اس کا انجام کیا ہوا۔ کلائنٹ
درآمد کا نتیجہ پڑھ کر جانتا ہے، اور تحریر کو ایک نئی درخواست کے طور پر دوبارہ بھیجتا ہے
(درخواست ID 4، نہ کہ 3) اسی آپریشن کلید کے ساتھ، جسے سرور لاگو نہیں کرتا
دو بار۔

یہ اصول تصریح سے اخذ کیے گئے ہیں:

- [تبدیلیوں کا ریکارڈ، بڑی تبدیلی 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "درخواست کے دائرہ کار میں آنے والی اطلاعات، مثلاً `notifications/progress` اور
  `notifications/message` درخواست کے جوابی سلسلے پر ہی بھیجی جاتی رہتی ہیں،
  جس سے ان کا تعلق ہوتا ہے، نہ کہ اس `subscriptions/listen` سلسلے پر۔"
- [تبدیلیوں کا ریکارڈ، بڑی تبدیلی 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "جوابی سلسلہ ٹوٹنے سے زیرِ عمل درخواست ضائع ہو جاتی ہے؛ کلائنٹس کو **MUST**
  اسے نئی درخواست ID کے ساتھ ایک نئی درخواست کے طور پر دوبارہ بھیجنا چاہیے۔"
- [پیش رفت](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "پیش رفت کی اطلاعات **MUST** تکمیل کے بعد بند ہو جانی چاہییں۔"
- [منسوخی](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio پر، "کلائنٹ کو **MUST** ایک اطلاع بھیجنی چاہیے `notifications/cancelled`
  جو درخواست ID کا حوالہ دے۔" Streamable HTTP پر، "
  SSE جوابی سلسلہ بند کرنا منسوخی کا اشارہ ہے۔"

ان درونِ حافظہ سلسلوں میں، stdio کی طرح، سننے کی تازہ کاری اور پیش رفت
ایک ہی چینل کا اشتراک کرتے ہیں؛ `subscriptionId` اور `progressToken` انہیں الگ رکھتے ہیں۔ Streamable HTTP پر، پیش رفت
اپنے POST کے `tools/call` SSE جوابی سلسلے پر بھیجی جاتی۔
جوابی سلسلہ۔ `-32001` Python SDK کا ٹائم آؤٹ کوڈ ہے، تصریح کی غلطی نہیں:
تبدیلیوں کا ریکارڈ `-32000` کو `-32019` عمل درآمد پر منحصر چھوڑتا ہے۔
`operation_key` آرگیومنٹ لیب کا انجینئرنگ طریقۂ کار ہے، پروٹوکول کی خصوصیت نہیں؛ دیکھیے
، [قابلِ اعتماد معاون سروسز](../../08-BestPractices/reliability-sidecars/README.md).

## کسی ٹول کے پیچھے Kafka یا Pulsar جوڑیں

معیاری MCP سرور کو عوامی انٹرفیس کے طور پر برقرار رکھیں اور اندرونی طور پر بروکر
کنزیومر استعمال کریں۔ Kafka کے لیے، ٹاپک/پارٹیشن کی اجازت،
کنزیومر گروپ کی ملکیت، آف سیٹ کی کمٹمنٹ اور ڈپلیکیٹس کا انتظام متعین کریں۔ Pulsar کے لیے،
سبسکرپشن کی قسم، اقرارِ وصولی، منفی اقرارِ وصولی اور
دوبارہ ترسیل کی پالیسی متعین کریں۔ ماڈل کی فراہم کردہ ٹاپک یا سبسکرپشن کو اجازت یافتہ فہرست سے باہر نکلنے کے لیے استعمال نہ ہونے دیں۔
۔

اندرونی قطاروں کی حد مقرر کریں اور لامحدود میموری کے بجائے بیک پریشر استعمال کریں۔
ڈیڈ لائنز اور منسوخی آگے منتقل کریں، اور لائف سائیکل
کی صفائی کے دوران کنزیومرز بند کریں۔ وصولی کے اقرار کو کامیاب پراسیسنگ سے الگ رکھیں۔
محفوظ چیک پوائنٹ صرف اس وقت ریکارڈ کریں جب آپ کے ایپلیکیشن کے اصول کی شرط پوری ہو جائے۔
نہ MCP اور نہ ہی کوئی بروکر کسی ضمنی اثر کو خودکار طور پر عین ایک بار انجام پذیر بناتا ہے۔

IoT کے لیے، ایونٹ کا وقت استعمال کریں اور تاخیر سے آنے والی ریڈنگز کو برداشت کریں۔ مالی یا عملی
فیصلوں کے لیے، کم تاخیر کو درستگی کے برابر نہ سمجھیں؛ پرانے ڈیٹا اور
بے ترتیب ترتیب کی پالیسیاں متعین کریں۔ تجزیات کے لیے، دوبارہ چلانے/اور بیک فل کے کاموں کو
تعاملاتی درخواستوں سے الگ رکھیں اور مشترکہ کوٹے کی حفاظت کریں۔

## حدود کی مشق اور ثبوت

مصنوعی مشاہداتی پروڈیوسر کی جگہ اپنے زیرِ کنٹرول بروکر استعمال کریں، جبکہ
ٹول کا محدود انٹرفیس برقرار رکھیں۔ ڈپلیکیٹ اور بے ترتیب ترتیب والے ایونٹس، کنزیومر کی
ناکامی، میعاد ختم ہونے والا کرسر، منسوخی اور بھری ہوئی اندرونی قطار آزمائیں۔ ناپیں
درخواست کی تاخیر کے ساتھ ساتھ ایونٹ کی ابتدا سے اختتام تک کی عمر بھی۔

مقامی مثال MCP کی حد کو آزماتی ہے؛ یہ فعال
Kafka/یا Pulsar کنکٹیویٹی، پائیدار ری پلے، کلاؤڈ تعیناتی، تھروپٹ یا ایک
مکمل ایونٹ پراسیسنگ پلیٹ فارم قائم نہیں کرتی۔ ان چیزوں کو فراہم کردہ بروکرز کے ساتھ آزمائیں۔

ناکامی کے ٹریسز درونِ حافظہ ٹرانسپورٹس اور جعلی گھڑی استعمال کرتے ہیں۔ یہ حقیقی نیٹ ورک منقطع ہونے،
Streamable HTTP کے جوابی سلسلے میں پیش رفت کے دوران جزوی طور پر ٹوٹنے، یا C
کے دوران ٹوٹنے، یا C# Tasks لیب کو نہیں دکھاتے۔

## جانچ اور خلاصہ

کیا ایک ٹول کال کی پیش رفت کا سلسلہ پائیدار بروکر سبسکرپشن ہوتا ہے؟
نہیں۔ یہ اسی درخواست سے تعلق رکھتا ہے؛ پائیدار ری پلے اور چیک پوائنٹس الگ
ایپلیکیشن اور بروکر سے متعلق امور ہیں۔ مقامی مثال محدود
مصنوعی بیچ پراسیس کرتی ہے، براہِ راست ایونٹس نہیں۔

سرور نے آپ کی `tasks/cancel`کو تسلیم کر لیا۔ کیا کام رک گیا ہے؟ ضروری نہیں۔
منسوخی باہمی تعاون سے ہوتی ہے، اس لیے اگر نتیجہ اہم ہو تو پولنگ جاری رکھیں۔ اور اگر آپ کا سننے کا سلسلہ منقطع ہو جائے تو دوبارہ سننا شروع کریں اور دوبارہ پڑھیں: نیا
سلسلہ اس چیز کو دوبارہ نہیں چلائے گا جو آپ سے چھوٹ گئی۔
۔

## اگلا کیا ہے

**پچھلا:** [ویب تلاش](../web-search-mcp/README.md) ·
**اگلا:** [حقیقی وقت میں ویب تلاش](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
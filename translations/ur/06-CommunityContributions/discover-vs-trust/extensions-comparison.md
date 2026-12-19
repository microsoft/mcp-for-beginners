# Skills، Server Cards اور Events کا موازنہ

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills، Server Cards اور Events سرکاری MCP ایکسٹینشنز ہیں۔ یہ تینوں
میں **بیٹا**: "حقیقی استعمال خوش آئند ہے۔ غیر موافق تبدیلیوں کی دستاویز بنائی جاتی ہے۔" ان میں سے ہر ایک
کو کسی ایسی چیز سمجھنا آسان ہے جو وہ نہیں ہے، اور ان میں سے کوئی بھی
کچھ کرنے کی اجازت نہیں دیتا۔ یہ صفحہ بتاتا ہے کہ ہر ایک کس چیز کو معیاری بناتا ہے، اس کا طریقۂ کار
کیسے کام کرتا ہے، اور اس سے کیا ثابت نہیں ہوتا۔

ایک ہوٹل کا تصور کریں۔ Skill ایک چھپا ہوا طریقۂ کار ہے جو استقبالیہ آپ کو
دیتا ہے اور اس پر اس ڈیسک کی مہر لگی ہوتی ہے جہاں سے آپ کو دیا گیا تھا۔ Server Card سامنے
لگا ہوا سائن بورڈ ہے۔ Event وہ فون کال ہے جو پارسل پہنچنے پر ڈیسک آپ کے کمرے میں کرتا ہے۔ آپ
طریقۂ کار پر عمل کرنے سے پہلے اسے پڑھیں گے، ڈیسک پر موجود شخص سے سائن بورڈ کی تصدیق کریں گے، اور پھر بھی خود فیصلہ کریں گے کہ
پارسل لینے کے لیے نیچے جانا ہے یا نہیں۔

ایکسٹینشنز بطورِ طے شدہ غیر فعال ہوتی ہیں۔ سرور کسی ایکسٹینشن کا اعلان
`server/discover`میں کرتا ہے، اور کلائنٹ اسے صرف اسی وقت استعمال کرتا ہے جب وہ اسے فعال کرنے کا انتخاب کرے اور اسے یہ
Python SDK جسے یہ لیب مقرر کرتی ہے، `mcp==2.3.0`میں ان میں سے کسی کے لیے بھی بلٹ اِن
سپورٹ موجود نہیں: اس کے سورس میں تلاش کرنے سے کوئی `skills/list`,
`skills/get`, `events/list`, `events/poll`یا `server-card`نہیں ملتا۔ اسی لیے اس
صفحے کا واحد قابلِ اجرا حصہ Server Card کا اختیاری جزو ہے، جسے یہ لیب
خود نافذ کرتی ہے۔

## ایک نظر میں

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **ایکسٹینشن** | `io.modelcontextprotocol/skills` | MCP Server Card، میڈیا ٹائپ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **مرحلہ** | بیٹا، ہدف ابھی بیان نہیں کیا گیا | بیٹا، ہدف ابھی بیان نہیں کیا گیا | بیٹا، ہدف ابھی بیان نہیں کیا گیا |
| **ایکسٹینشنز کے جائزے میں بیٹا کا لیبل، از** | 2026-10-29 (جب specification بھی منتقل ہو گئی `specification/beta/` اسی دن) | 2026-10-29 | 2026-11-20 (specification کو 2026-11-19 کو بیٹا مرحلے میں شامل کیا گیا) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640)، حتمی۔ 2026-04-23 کو کھولا گیا، 2026-09-13 کو ضم کیا گیا۔ | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127)، حتمی۔ 2026-01-21 کو کھولا گیا، 2026-10-06 کو ضم کیا گیا۔ | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415)، حتمی۔ 2026-10-05 کو کھولا گیا، 2026-11-19 کو ضم کیا گیا۔ |
| **یہ کس چیز کو معیاری بناتا ہے** | MCP کے ذریعے Agent Skills فراہم کرنا: `skills/list`, `skills/get`، اختیاری `resources/directory/read`، اور ایک skill entry جس میں frontmatter اور فائلوں کے digests کا manifest شامل ہو۔ فائلیں اس طریقے سے پڑھی جاتی ہیں `resources/read`. | ایک JSON دستاویز جو کسی ایک سرور کی شناخت اور کنکشن کی تفصیلات بیان کرتی ہے، کنکشن قائم کرنے سے پہلے، جسے یہاں موجود AI Catalog کے ذریعے تلاش کیا جاتا ہے `/.well-known/ai-catalog.json` | دلائل کے ساتھ upstream واقعات کو سبسکرائب کرنا: `events/list`، پھر poll (`events/poll`)، push (`events/stream`)، یا webhook (`events/subscribe`) قابلِ تسلسل cursor کے ساتھ ترسیل |
| **اسے کون فراہم کرتا ہے** | ایک منسلک MCP سرور، آپ کے MCP کنکشن کے ذریعے | سرور آپریٹر، HTTP origin پر۔ ایک catalog دوسرے domains پر موجود cards کی طرف بھی اشارہ کر سکتا ہے۔ | ایک منسلک MCP سرور جو کسی upstream نظام، مثلاً میل یا واقعات، کے ساتھ رابطہ قائم کرتا ہے |
| **آپ اسے کب پڑھتے ہیں** | اس کے بعد `server/discover` ایکسٹینشن کا اعلان کرتا ہے، جب host اپنی skills کی فہرست بناتا ہے یا ماڈل یا صارف کوئی skill منتخب کرتا ہے | کسی دور دراز HTTP سرور سے کنکشن قائم کرنے سے پہلے، مثلاً کنکشن ترتیب دینے کے لیے | اس کے بعد `server/discover` ایکسٹینشن کا اعلان کرتا ہے، جب آپ سبسکرائب کرتے ہیں اور ہر بار جب کوئی event آتا ہے |
| **اس سے کیا ثابت نہیں ہوتا** | یہ کہ skill محفوظ ہے یا اسی شخص نے لکھی ہے جس کا آپ گمان کرتے ہیں۔ Digests ثابت کرتے ہیں کہ فائل entry سے مطابقت رکھتی ہے، یہ نہیں کہ ان میں سے کوئی قابلِ اعتماد ہے۔ skill کا نام مصنفیت یا توثیق ظاہر نہیں کرتا۔ | کوئی مستند چیز۔ کلائنٹس کو کارڈ کے مواد کو سیکیورٹی یا رسائی کنٹرول کے فیصلوں کے لیے مستند نہیں سمجھنا چاہیے۔ ہر صارف کے لیے ایکسٹینشن کی معاونت مختلف ہو سکتی ہے۔ کارڈ میں کوئی tools درج نہیں ہوتے۔ | یہ کہ payload درست یا محفوظ ہے۔ payloads غیر معتبر ہوتے ہیں، بالکل tool نتائج کی طرح۔ کسی event کی وصولی کبھی بھی ایجنٹ کو کارروائی کی اجازت نہیں دیتی۔ |
| **اس جیسا نہیں** | وینڈر کی skills، مثلاً [Microsoft Foundry agents میں skills (پیش نظارہ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills)، جنہیں آپ اسی پروڈکٹ میں خود لکھتے اور ان کے ورژنز سنبھالتے ہیں۔ مقامی فائل سسٹم کی skills، جن کی نقل MCP-served skill کو کرنے کی اجازت hosts کو نہیں دینی چاہیے۔ ایک tool، جو ماڈل کو ہدایت دینے کے بجائے سرور پر چلتا ہے۔ | ایک registry `server.json`، جس میں ناشر تصدیق شدہ namespace کے تحت MCP Registry میں جمع کراتا ہے۔ `server/discover`، جو براہِ راست اور ہر کنکشن کے لیے مخصوص ہوتا ہے۔ ان tools کا فی صارف catalog جنہیں آپ کو چلانے کی اجازت ہے۔ | `notifications/tools/list_changed` اور باقی `list_changed` خاندان، جو صرف یہ بتاتے ہیں کہ فہرست تبدیل ہوئی ہے اور ان میں کوئی دلائل، payload یا cursor نہیں ہوتا۔ `notifications/resources/updated`. Tasks، جو کلائنٹ کے خود شروع کیے گئے عمل کو ٹریک کرتے ہیں۔ |
| **اس لیب میں معاونت `mcp==2.3.0`** | کوئی نہیں | کوئی نہیں۔ یہ لیب اپنے کوڈ سے cards حاصل کرتی اور ان کی توثیق کرتی ہے۔ | کوئی نہیں |
| **اس لیب میں** | یہاں موازنہ کیا گیا ہے، چلایا نہیں گیا | یہ [بیٹا اختیاری جزو](README.md#elective-check-a-server-card-against-serverdiscover) | یہاں موازنہ کیا گیا ہے، چلایا نہیں گیا |

registry کی فہرست، Server Card، `server/discover`، اور `tools/list`
کا ایک ساتھ موازنہ دیکھنے کے لیے ملاحظہ کریں
[سرور کے بارے میں جاننے کے چار طریقے](README.md#four-ways-to-learn-about-a-server).

## Origin سے منسلک Skills کی دریافت

کسی skill کی شناخت، اسے فراہم کرنے والے سرور کے لیے host کے مقرر کردہ نام اور اس کے URI
کا جوڑا ہے۔ دو سرور دونوں فراہم کر سکتے ہیں
`skill://refunds/SKILL.md`، اور وہ دو غیر متعلقہ skills ہوں گی۔

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. سرور اعلان کرتا ہے `resources` اور `io.modelcontextprotocol/skills` میں
   `server/discover`کلائنٹس صرف اس کے بعد `skills/list` اور `skills/get` استعمال کرتے ہیں
   کہ انہیں یہ اعلان نظر آ جائے۔
2. `skills/list` ہر skill کا frontmatter اور اس کی فائلوں کا مکمل manifest، جس میں SHA-256 digests اور سائز شامل ہیں، واپس کرتا ہے۔ جب host کے پاس صرف URI ہو،
   تو
   `skills/get` صرف اسی entry کو واپس کرتا ہے۔ نامعلوم URI پر `-32602`.
3. واپس کرتا ہے۔ جب host فہرست میں موجود فائل پڑھتا ہے، تو اسے لازماً سائز اور digest کی تصدیق کرنی چاہیے، اور
   ایسا مواد استعمال نہیں کرنا چاہیے جو مطابقت نہ رکھتا ہو۔ اسے
   `SKILL.md` frontmatter کا entry سے موازنہ بھی لازماً کرنا چاہیے۔
4. Hosts کو لازماً skill کے مواد کو اس کے اصل سرور کے نام سے نشان زد کرنا چاہیے، عین اس مقام پر جہاں وہ
   ماڈل کے سیاق و سباق میں شامل ہو، اور سرورز کی شناخت کے لیے host کی مقرر کردہ شناخت استعمال کرنی چاہیے،
   نہ کہ `serverInfo.name`.
5. اگر host کسی منظوری کو محفوظ رکھتا ہے، تو اسے لازماً ہر `uri` اور
   `digest` entry میں موجود چیز کے ساتھ منسلک کرنا چاہیے۔ مختلف مجموعے کا مطلب ہے کہ منظوری منسوخ ہو گئی، اور
   لوڈ یا اجرا سے پہلے host کو لازماً دوبارہ پوچھنا چاہیے۔

دریافت کا مطلب اجازت نہیں ہے۔ Hosts کو skill کے مواد کو غیر معتبر input سمجھنا چاہیے
اور اسے دوسرے سیاق و سباق سے زیادہ اختیار والا نہیں سمجھنا چاہیے۔ Host کی جانب سے کوڈ
چلانے اور `allowed-tools` فیلڈ کے لیے ہر skill کی واضح منظوری درکار ہے۔
specification hosts کو اجازت دیتی ہے کہ وہ منظوری ملنے تک لوڈنگ روکیں؛ اس لیب کا طریقۂ کار یہ ہے کہ
ایسا کیا جائے، اور جب بھی manifest تبدیل ہو تو دوبارہ پوچھا جائے۔

یہ [Skills کا اختیاری جزو](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
ہر نمبر والے مرحلے کو ریکارڈ شدہ snapshots کے مقابلے میں جانچتا ہے
`SkillsElectiveTests` میں
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
اس لیب میں کوئی براہِ راست `skills/list` سرور موجود نہیں۔

## عوامی Server Card کا حصول

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. domain کی سطح پر دریافت کرنے والے کلائنٹس کو کوشش کرنی چاہیے
   `/.well-known/ai-catalog.json`.
2. Server Card entry میں ایک `identifier`، ایک `type` کا
   `application/mcp-server-card+json`، اور ان میں سے بالکل ایک شامل ہوتا ہے `url` یا `data`.
3. کلائنٹ کو لازماً بھیجنا چاہیے `Accept: application/mcp-server-card+json` جب وہ
   کارڈ حاصل کرے۔ سرور اپنا کارڈ یہاں میزبانی کر سکتا ہے
   `<streamable-http-url>/server-card`.
4. میزبانی شدہ cards کو production میں لازماً HTTPS استعمال کرنا چاہیے۔ HTTP صرف مقامی ڈویلپمنٹ کے لیے ہے،
   اسی لیے اختیاری جزو اسی پر رہتا ہے `127.0.0.1`.
5. کلائنٹس کو چاہیے کہ وہ کارڈ کے دعوؤں کی براہِ راست کنکشن کے مقابلے میں تصدیق کریں اور
   اختلاف کی صورت میں رن ٹائم کی اقدار کو ترجیح دیں۔ کلائنٹس کو کارڈ کے
   مواد کو سیکیورٹی یا رسائی کنٹرول کے فیصلوں کے لیے مستند نہیں سمجھنا چاہیے۔

دریافت کا مطلب اجازت نہیں ہے۔ کارڈ ایک عوامی، پیشگی تفصیل ہے۔ اس میں
tools کی فہرست نہیں ہوتی، یہ فی صارف نہیں ہوتا، اور ایکسٹینشن کی معاونت
میں طے کی جاتی ہے `server/discover`.

## Upstream Events کی ترسیل

یہ سلسلہ poll کے ذریعے ترسیل دکھاتا ہے۔ Push اور webhook بھی اسی
واقعے کی ساخت فراہم کرتے ہیں۔

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. کلائنٹ کو لازماً `events/*` درخواستیں ایسے سرور کو نہیں بھیجنی چاہییں جس نے
   ایکسٹینشن کا اعلان نہ کیا ہو۔
2. `events/list` ہر event کی قسم بیان کرتا ہے۔ کلائنٹ ایک نام اور
   دلائل کے ساتھ سبسکرائب کرتا ہے، جبکہ ایک `null` cursor کا مطلب ہے "اب سے شروع کریں"۔
3. ہر واقعہ `{eventId, name, timestamp, data, cursor}`ہے۔ کلائنٹ
   cursor محفوظ کرتا اور اسی مقام سے دوبارہ شروع کرتا ہے۔
4. `truncated: true` کا مطلب ہے کہ ممکن ہے کچھ واقعات چھوٹ گئے ہوں۔ کلائنٹس کو چاہیے کہ
   اسے ایک خلا سمجھیں اور تازہ cursor محفوظ کریں۔
5. payloads کو بھی tool نتائج جیسی احتیاط کے ساتھ برتنا لازم ہے، اور
   کلائنٹس کو ماڈل تک پہنچنے سے پہلے انہیں صاف یا sandbox میں چلانا چاہیے۔

دریافت کا مطلب اجازت نہیں ہے۔ کسی event کی وصولی ایجنٹ کو کارروائی کرنے
کی اجازت نہیں دیتی۔ اس کے بعد کی tool کالز معمول کی MCP اجازت کے عمل سے گزرتی ہیں، اور
اس لیب جیسے host میں، اسی tool منظوری کے مرحلے سے بھی گزرتی ہیں۔

> [!NOTE]
> یہ تینوں طریقۂ کار بیٹا اور اختیاری ہیں۔ لیب مکمل کرنے کے لیے ان کی
> ضرورت نہیں۔ ان میں سے کسی پر کام شروع کرنے سے پہلے موجودہ مرحلے کے لیے [ایکسٹینشنز کا جائزہ](https://modelcontextprotocol.io/extensions/overview)
> دیکھیں۔

## ماخذ کی نسبت

مراحل اور ان کی تاریخیں:

- [ایکسٹینشنز کا جائزہ](https://modelcontextprotocol.io/extensions/overview),
  ہر مرحلے کے لیبل اور بیٹا کی وضاحت کا ماخذ ہے۔ اس کی تاریخ میں
  `modelcontextprotocol/modelcontextprotocol` لیبلوں کی تاریخیں درج ہیں:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29، Skills اور Server
  Cards) اور `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20، Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Skills specification کو specification/بیٹا/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Events extension specification کو بیٹا مرحلے میں شامل کریں"، 2026-11-19۔
- SEP pull request کی تاریخیں GitHub سے لی گئی ہیں:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  اور [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

طریقۂ کار اور قواعد:

- Skills:
  [جائزہ](https://modelcontextprotocol.io/extensions/skills/overview) اور
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (صلاحیتوں کا تبادلہ L35-67، skill URIs L196-205، سالمیت L476-512،
  سیکیورٹی کے پہلو L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) اور
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (well-known URI L20-31، catalog entries L33-43، کلائنٹ کا طریقۂ کار L102-126،
  مطابقت L146-179، میزبانی کی جگہ L181-200، ٹرانسپورٹ سیکیورٹی
  L287-290).
- Events:
  [جائزہ](https://modelcontextprotocol.io/extensions/events/overview) اور
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (تعارف L11-17، متبادل طریقہ L78، poll cursor L281، خلا L689،
  غیر معتبر payloads L823-831، اجازت L837-843).
- وینڈر کی skills:
  [Microsoft Foundry agents کے ساتھ skills استعمال کریں (پیش نظارہ)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  آیا یہ فیچر MCP-served skills استعمال کر سکتا ہے یا نہیں، اس کی تصدیق نہیں ہوئی۔
- SDK کی معاونت: نصب شدہ `mcp==2.3.0` پیکیج میں طریقۂ کار کے
  ناموں اور اوپر دیے گئے ایکسٹینشن شناختی ناموں کی تلاش سے کوئی نتیجہ نہیں ملا۔

واپس جائیں [لیب](README.md) یا [کمیونٹی کی شراکت](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
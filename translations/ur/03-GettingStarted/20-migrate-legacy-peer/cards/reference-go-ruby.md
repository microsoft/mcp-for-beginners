# گو اور روبی کے حوالے کے نوٹس

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ حوالے کے نوٹس ہیں، کوئی ٹریک نہیں۔ کورس میں گو یا روبی کا
حل نہیں، اس لیے مشترکہ ٹرانسکرپٹ کے خلاف چلانے کے لیے یہاں کچھ نہیں۔ ہر
نوٹ ایک ایسے سوال کا جواب دیتا ہے جو مائیگریشن ٹیم عموماً پوچھتی ہے، ساتھ ہی
اس ریلیز کا لنک بھی دیتا ہے جو اس کا جواب دیتی ہے۔

> [!NOTE]
> **غیر مصدقہ:** اس لیب کے لیے نہ گو اور نہ ہی روبی انسٹال کیا گیا یا چلایا گیا۔ ذیل میں ہر
> بیان منسلک کردہ ٹیگ شدہ سورس اور ریلیز نوٹس سے نقل یا ماخوذ کیا گیا ہے
> جن کے لنکس یہاں دیے گئے ہیں۔

## Go 1.9.0: حالت رکھنے والا HTTP خاموشی سے کم ورژن پر چلا جاتا ہے

Go SDK 1.9.0 اصلاحات اور مضبوطی پر مبنی ریلیز ہے۔ اس کے
[ریلیز نوٹس](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
کہتے ہیں کہ یہ ”کوئی نیا پروٹوکول ورژن شامل نہیں کرتا: `2026-07-28` تازہ ترین ورژن ہے
جس پر SDK مذاکرات کرتا ہے“۔ 2026-07-28 کے لیے معاونت
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
میں شامل کی گئی، اور اس ریلیز میں جانچنے کی ترتیب کا نام دیا گیا ہے:

> اسٹریمیبل HTTP ٹرانسپورٹ پروٹوکول ورژن پر درخواستیں قبول کرتی ہے
> `2026-07-28` صرف اسی وقت جب `StreamableHTTPOptions.Stateless = true`۔ اگر آپ چاہتے ہیں
> کہ HTTP پر نیا پروٹوکول دستیاب ہو، تو سیٹ کریں `Stateless = true`؛ اگر آپ چاہتے ہیں
> کہ حالت رکھنے والے سیشن برقرار رہیں، تو آپ کے کلائنٹس کم ورژن پر آ کر یہ مذاکرات کریں گے: `2025-11-25`.

فیلڈ `Stateless bool` پر ہے `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0 میں L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
اس کا تبصرہ اسے سیشن سے مبرا MCP سے جوڑتا ہے
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp))۔ میں
بے حالت موڈ میں ہینڈلر صرف `POST`قبول کرتا ہے، اور `GET` اور `DELETE` حاصل کرتے ہیں
`405 Method Not Allowed` (L157، L414-423).

**اس لیب کے لیے اس کی اہمیت.** حالت رکھنے والا Go سرور کسی جدید
کلائنٹ کو ناکام نہیں کرتا۔ یہ جواب دیتا ہے، اور کلائنٹ 2025-11-25 پر آ جاتا ہے۔ Python SDK 2.3.0 میں تو
اس صورت کے لیے ایک تبصرہ بھی ہے: ایسا سرور جو جواب دیتا ہے `server/discover` لیکن
کسی جدید ورژن کی تشہیر نہیں کرتا (”go-sdk کا حالت رکھنے والا اسٹریمیبل ڈیفالٹ یہی
کرتا ہے“) کو حاصل کرتا ہے `initialize` فال بیک (`mcp/client/_probe.py` L104-111)۔ یہی
وہ خاموش تنزلی ہے جسے اس لیب کا `require_modern()` گارڈ پکڑتا ہے۔ اگر آپ
Go HTTP سرور کو منتقل کر رہے ہیں، تو سیٹ کریں `Stateless = true` اور صرف بلڈ نہیں، ٹریس بھی چیک کریں۔
۔

## Ruby 1.13.0: ایک سے زیادہ پراسیسز کے لیے سبسکرپشن بس

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
قابلِ توسیع سبسکرپشن بس شامل کرتا ہے
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744))۔ یہ
جس مسئلے کو حل کرتی ہے وہ اسکیلنگ سے متعلق ہے: ایک `subscriptions/listen` اسٹریم اسی
پراسیس میں رہتا ہے جس نے اسے قبول کیا، اس لیے کسی دوسرے ورکر یا
ریپلیکا کی جانب سے شائع کی گئی تبدیلی اس تک نہیں پہنچتی۔ PR اسے ”جدید لائف سائیکل میں باقی رہ جانے والی بین الپراسیس حالت کی
واحد چیز“ قرار دیتی ہے۔

- Streamable HTTP ٹرانسپورٹ کو ایک بس دیں، ساتھ میں `subscription_bus:`
  کی ورڈ
  ([`streamable_http_transport.rb` v1.13.0 میں L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  اسے جواب دینا چاہیے `publish` اور `subscribe`ورنہ ٹرانسپورٹ یہ خرابی اٹھاتی ہے
  `ArgumentError` (L380-382).
- ڈیفالٹ `MCP::Server::SubscriptionBus` پراسیس کے اندر ہوتا ہے
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- یہ [سبسکرپشنز کی گائیڈ](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  Redis پر مبنی بس کی مثال دیتی ہے۔ SDK کے ساتھ کوئی بروکر اڈاپٹر فراہم نہیں ہوتا۔

**اس کا Python سے موازنہ کریں.** یہ
[سبسکرپشنز کا سبق](../../19-subscriptions/README.md) Python کا
`InMemorySubscriptionBus` استعمال کرتا ہے اور نوٹ کرتا ہے کہ لوڈ بیلنسر کے پیچھے موجود ریپلیکس کو
ایک `SubscriptionBus` کی ضرورت ہے جو مشترکہ پبلش-سبسکرائب سروس سے منسلک ہو۔ Ruby PR
کہتی ہے کہ یہ اسی کنکشن پوائنٹ کو Python کے `SubscriptionBus` اور TypeScript کے
`ServerEventBus`طور پر منتقل کرتی ہے۔ تینوں میں ڈیزائن کا سوال ایک ہی ہے: کون سا
پراسیس اسٹریم کو اپنے پاس رکھتا ہے، اور کہیں اور کی گئی تبدیلی اس تک کیسے پہنچتی ہے؟

## ٹائرز فیچرز کے وعدے نہیں ہوتے

پر [SDK کی فہرست](https://modelcontextprotocol.io/docs/sdk)میں، Go اور Ruby
دونوں Tier 1 ہیں۔ [SDK ٹائرز کا صفحہ](https://modelcontextprotocol.io/community/sdk-tiers)
کہتا ہے کہ Tasks جیسی پروٹوکول ایکسٹینشنز ”کسی بھی ٹائر کے لیے لازمی نہیں ہیں“۔ چیک کریں
کہ آپ کو درکار فیچر ہر ریلیز کے نوٹس میں موجود ہے۔

واپس جائیں [سبق کے جائزے پر](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
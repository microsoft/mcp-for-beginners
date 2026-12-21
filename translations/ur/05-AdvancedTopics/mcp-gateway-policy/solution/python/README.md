# Python میں گیٹ وے پالیسی

> اس سبق کا ہدف ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ایک پالیسی گیٹ وے، MCP سرور، اور فراہم کنندہ کا اسٹب لوپ بیک پر چلائیں، پھر
دیکھیں کہ ہوسٹ کلائنٹ ہیڈرز کی عکاسی کیسے کرتا ہے، اسکوپس کو مرحلہ وار بڑھاتا ہے، ٹریس آگے لے جاتا ہے، اور
ناکام تحریر کو محفوظ طریقے سے دوبارہ کوشش کرتا ہے۔ پہلے [سبق کا جائزہ](../../README.md) پڑھیں۔

## ضروریات اور سیٹ اپ

Python 3.13.17 استعمال کریں۔ اس ڈائریکٹری میں:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS پر/Linux پر، فعال کرنے کے لیے `source .venv/bin/activate` اس کے بجائے استعمال کریں۔
واحد پن MCP SDK 2.3.0 کا ہے۔ لیب یہ بھی امپورٹ کرتی ہے `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`، اور `opentelemetry-api`، جنہیں
اس SDK ریلیز کے ساتھ انسٹال کیا جاتا ہے۔

## چلائیں

```powershell
python -W error client.py
```

کلائنٹ فراہم کنندہ، MCP سرور، اور گیٹ وے کو دستیاب لوپ بیک پورٹس پر شروع کرتا ہے،
ایک مرحلہ وار walkthrough چلاتا ہے، اور JSON کی پانچ سطریں پرنٹ کرتا ہے۔ ان کا موازنہ کریں
اس کے ساتھ [متوقع آؤٹ پٹ](../../README.md#run-the-lab).

اگر آپ اپنا stack چلاتے رہنا چاہتے ہیں تاکہ اپنی درخواستیں بھیج سکیں، تو چلائیں
`python gateway.py --port 8765`۔ یہ گیٹ وے کا URL اور لیب کا issuer پرنٹ کرتا ہے،
اور Ctrl+C دبانے تک چلتا رہتا ہے۔ اس ڈائریکٹری میں ایک اور ٹرمینل میں،
اس گیٹ وے کے لیے لیب ٹوکن بنائیں:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

اسے اس طرح بھیجیں `Authorization: Bearer <token>` ان روٹنگ ہیڈرز کے ساتھ جن کی
سبق میں وضاحت کی گئی ہے۔ گیٹ وے ایسی ہر درخواست مسترد کرتا ہے جس میں `Origin` ہیڈر ہو،
لہٰذا ایسا کلائنٹ استعمال کریں جو براؤزر نہ ہو، مثلاً `curl`.

## فائلیں

| فائل | اس میں کیا ہے |
| --- | --- |
| `gateway.py` | پالیسی گیٹ وے، `running_stack()` مددگار، اور گرا دیے گئے رسپانس کا فالٹ۔ |
| `server.py` | `MCPServer` کے ساتھ `get_forecast` اور `book_slot`، idempotent `BookingStore`، اور `ProviderStub`. |
| `client.py` | `HostClient`: ہیڈر کی عکاسی، محدود مرحلہ وار اضافہ، ٹریس سیاق، اور محفوظ دوبارہ کوششیں۔ |
| `tokens.py` | لیب کا issuer: HS256 ٹوکن، اسکوپ کی درجہ بندی، رضامندی، اور اس کے ساتھ کوڈ کا تبادلہ `iss`. |
| `tracing.py` | W3C `traceparent` پارسنگ، baggage کی چھانٹی، اور میموری میں span لاگ۔ |
| `test_gateway.py` | معیار کے لحاظ سے گروپ کیے گئے 44 ٹیسٹ۔ |

## تصدیق کریں

```powershell
python -W error -m unittest -v test_gateway
```

توقع ہے کہ 44 ٹیسٹ کامیاب ہوں گے۔ یہ آف لائن ہیں اور صرف `127.0.0.1` پر
عارضی پورٹس باندھتے ہیں۔ `python -m pytest -q` وہی ٹیسٹ چلاتا ہے۔

| ٹیسٹ کلاس | معیار |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`، اور پروٹوکول ورژن، باڈی سے مطابقت رکھتے ہیں؛ `tools/list` کے بغیر `Mcp-Name` کامیاب ہوتا ہے۔ |
| `McpParamTests` | درست `Region` تشریح، غلط تشریحات، اور ہیڈر/باڈی میں عدم مطابقت۔ |
| `AuthorizationTests` | Issuer، audience، میعاد ختم ہونے، اور دستخط کی ناکامیاں (401) اسکوپ کی ناکامیوں سے الگ ہیں (403)؛ ہیڈرز کبھی اجازت نہیں دیتے۔ |
| `StepUpTests` | چیلنج، رضامندی، اسکوپس کا مجموعہ، ایک دوبارہ کوشش، انکار، محدود دوبارہ کوششیں، اور RFC 9207 `iss`. |
| `TraceTests` | فراہم کنندہ کے راستے میں ایک ہی trace ID اور parent links، برقرار رکھے گئے `tracestate`، حساس baggage کو گرا دیا گیا۔ |
| `DroppedResponseTests` | اسی آپریشن کلید کے ساتھ نئی درخواست سے صرف ایک بکنگ بنتی ہے۔ |
| `DemoTests` | `client.py` سبق میں دستاویزی آؤٹ پٹ پرنٹ کرتا ہے۔ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
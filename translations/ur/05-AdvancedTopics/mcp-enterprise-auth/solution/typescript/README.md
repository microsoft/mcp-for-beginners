# انٹرپرائز توثیق کی لیب: TypeScript حل

> یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

یہ پورٹ لیب کے بنیادی معاہدے کو اسی عمل میں چلاتا ہے، انہی مقامی جاری کنندگان،
audiences، اور client IDs کے ساتھ جو [Python حل](../python/README.md)۔ اسے
MCP SDK کی ضرورت نہیں، کیونکہ یہ ٹوکن جاری کرنے اور جانچنے کا احاطہ کرتا ہے، نہ کہ کسی
MCP ٹرانسپورٹ کا۔ ہر بار چلانے پر دستخطی کلیدیں بنتی ہیں، اس لیے ریپوزٹری میں کوئی
کلیدیں نہیں ہوتیں۔

## پیشگی ضروریات

- Node.js 26.14.0
- کوئی کلاؤڈ وسائل، اکاؤنٹس، یا نیٹ ورک تک رسائی درکار نہیں

## چلائیں

اس فولڈر سے چلائیں:

```powershell
npm ci
npm run build
npm test
```

توقع کریں `tests 13`, `pass 13`، اور `fail 0`۔ ہر منظرنامے کا
ٹوکن سے پاک خلاصہ دکھانے کے لیے، چلائیں `npm start`.

## ٹیسٹ کیا ثابت کرتے ہیں

ہر ٹیسٹ کا اختتام ایک آڈٹ پر ہوتا ہے، جو `src/audit.ts`میں اس بات کی تصدیق کرتا ہے کہ ہر ٹوکن
جاری یا قبول کیا گیا ہے اور اگر کسی بھی بہاؤ نے رسائی بڑھائی ہو تو خرابی دیتا ہے۔ جس بہاؤ کو
رکنا چاہیے، اس میں بھی ٹوکن کا جواب یا ٹول کا نتیجہ نہیں ہوتا۔

| معیار | ٹیسٹ |
| --- | --- |
| ID-JAG تبادلے میں تین الگ audiences، اور MCP سرور ایک ID-JAG کو مسترد کرتا ہے | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| client credentials ٹوکن میں صارف کا subject نہیں ہوتا اور وہ صارف کے تفویض کردہ ٹول کو کال نہیں کر سکتا | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| غلط audience والا ٹوکن مسترد کر دیا جاتا ہے، جبکہ درست audience والا کنٹرول کامیاب ہوتا ہے | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| EMA کی تشہیر نہ ہونے پر صارف کی تفویض پر واپس جانا | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| جب EMA لازمی ہو یا متبادل موجود نہ ہو تو صاف طور پر ناکام ہونا | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ایک RFC 9207 `iss` تضاد، ٹوکن کی کسی بھی درخواست سے پہلے کلائنٹ کو روک دیتا ہے | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| مسترد کردہ refresh token کے نتیجے میں انہی scopes کے ساتھ دوبارہ اجازت حاصل کی جاتی ہے | `handles a declined refresh token by re-authorizing with the same scopes` |
| کوئی `offline_access` درخواست نہیں کی جاتی جب AS اسے فہرست میں شامل نہ کرے | `doesn't ask for offline_access when the AS doesn't list it` |
| refresh کبھی scopes میں اضافہ نہیں کرتا | `never lets a refresh add scopes` |
| SEP-2351 کی ترتیب میں راستے والے metadata URLs | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| اسناد کو issuer کے لحاظ سے ترتیب دیا جاتا ہے | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| PKCE کے ساتھ صارف کی تفویض، `resource`، اور اضافی توثیق | `user delegation steps up to notes:write and acts for Alice` |

اگر آپ `iss` موازنہ `checkAuthorizationResponse` سے
`src/client.ts`ہٹا دیں، تو RFC 9207 کے دونوں ٹیسٹ ناکام ہو جاتے ہیں۔

## یہ پورٹ کن چیزوں کو دہراتا نہیں

Python لیب ان چیزوں کا بھی احاطہ کرتی ہے، مگر یہ پورٹ نہیں کرتا:

- فکسچرز کے مقابل MCP Python SDK کے توثیقی فراہم کنندگان
- سرور کی منتقلی کے بعد CIMD اور DCR کی رجسٹریشن، اور DCR `application_type`
- ID-JAG کے دعووں کی خلاف ورزیوں اور IdP گروپ پالیسی کی جدولیں
- ایک ٹیسٹ جو غیر مماثل `Mcp-Method` یا `Mcp-Name` ہیڈرز بھیجتا ہے۔
  وسائل کا سرور ان کی جانچ کرتا ہے، لیکن اس پورٹ میں کوئی ٹیسٹ غیر مماثلت نہیں بھیجتا۔
- ٹرانسکرپٹ اور README کے باہمی مطابقت کے ٹیسٹ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
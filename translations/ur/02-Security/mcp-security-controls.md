# MCP کے حفاظتی کنٹرولز

یہ سبق ہدف بناتا ہے [MCP specification 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**سطح:** اعلیٰ درجے کا حوالہ۔ **تخمینی وقت:** تیاری کے وقت کے علاوہ 40 منٹ۔

**پیشگی تقاضے:** مکمل کریں [سیکیورٹی کا سبق](./README.md) اور
[سیکیورٹی کے بہترین طریقوں کا حوالہ](./mcp-security-best-practices.md) پہلے۔
ٹوکن کی **audience** اس مطلوبہ سروس کی نشاندہی کرتی ہے جس کے لیے وہ جاری کیا گیا؛ جبکہ **scope** اس
مجاز عمل کا نام بتاتا ہے۔ ذیل میں استعمال ہونے والی OAuth اور درخواست ماڈل کی اصطلاحات کی وضاحت [اعلیٰ درجے کی اصطلاحات](./README.md#terms-for-the-advanced-references)
کرتی ہیں۔ YAML بلاکس
مثالی پالیسیاں ہیں، قابلِ اجرا کنفیگریشن نہیں۔

## سیکھنے کے مقاصد

اس حوالے کو پڑھنے کے بعد، آپ یہ کر سکیں گے:

- درخواست کردہ عمل کو اجازت، حالت اور مواد کے ہینڈلنگ کنٹرولز سے مربوط کرنا۔
- شناخت کرنا کہ کوئی کنٹرول کیا کرتا ہے اور کس چیز کی آزادانہ تصدیق پھر بھی ضروری ہے۔

## کنٹرولز استعمال کریں

ابتدائی جائزے کے لیے، حصے 1–4 پڑھیں: درخواست کی اجازت، ٹوکن، حالت،
اور ناقابلِ بھروسا مواد۔ کوئی حقیقی عمل منتخب کریں اور درج کریں کہ درخواست کرنے والا کون ہے،
وسیلہ کیا ہے، کون سی اجازت درکار ہے، اور تصدیق ناکام ہونے پر کیا ہوتا ہے۔
حصے 5–9 میں زیادہ پیچیدہ نظاموں کے لیے اضافی پراکسی، تنہائی، سپلائی چین اور آپریشنز کے
کنٹرولز شامل ہیں۔

**جانچ:** ایک درخواست کرنے والے کے پاس درست ٹوکن اور کسی دوسرے صارف سے وابستہ ہینڈل ہے۔
کیا سرور اس صارف کا ڈیٹا واپس کر سکتا ہے؟ نہیں۔ اسے تصدیق شدہ
درخواست کرنے والے کی اس ہینڈل کو استعمال کرنے کی اجازت جانچنی ہوگی؛ ہینڈل کا ناقابلِ اندازہ ہونا
ملکیت کا ثبوت نہیں۔ مثالی YAML کو پروڈکشن کنفیگریشن میں نقل نہ کریں۔

> **موجودہ معیار:** یہ دستاویز عکاسی کرتی ہے
> [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> اور سرکاری
> [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

استعمال کریں [موجودہ اجازت کے تقاضے](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
اور ماڈیول کی [درخواست ماڈل اور OAuth چیک لسٹ](./README.md#secure-the-current-request-model)
ان کنٹرولز کے ساتھ۔ قابلِ اجرا [اجازت کی مثال](./samples/cimd-dcr-auth/README.md)
جدید صرف HTTP سروسنگ کے ساتھ SDK 2.4.0 استعمال کرتی ہے۔

## درخواست کی حدود

ہر POST کی الگ اجازت دیں۔ فی درخواست مخصوص `_meta`
فیلڈز اور ان سے مطابقت رکھنے والے `MCP-Protocol-Version`, `Mcp-Method`کو لازمی قرار دیں، نیز قابلِ اطلاق
`Mcp-Name` ہیڈرز کی توثیق کریں۔ `Host` اور موجود `Origin`کی تصدیق کریں، بشمول
پراکسی کے پیچھے؛ فارورڈ کیے گئے ہیڈرز پر صرف واضح طور پر قابلِ بھروسا پراکسی سے آنے پر اعتماد کریں۔
MCP میں ابتدا کا کوئی ہینڈشیک، سیشن ID، GET ایونٹ اینڈپوائنٹ، یا
پورے سیشن کے لیے اجازت کی منظوری نہیں ہے `2026-07-28`.

استعمال کریں `server/discover` قابلیتوں کے لیے۔ درخواست کرنے والے پر منحصر کیش شدہ نتائج کو
نجی رکھیں (`cacheScope: "private"`); `ttlMs` تازگی کا اشارہ ہے، اجازت
کو نظرانداز کرنے کا جواز نہیں۔ نتائج `resultType`استعمال کرتے ہیں؛ MRTR کی دوبارہ کوششوں میں
`inputResponses` اور مبہم `requestState` شامل ہوتے ہیں، اس لیے ان پر بھی اصل کال جیسے اجازت کے
چیک لاگو ہوں۔ حساس حالت کو چھیڑ چھاڑ،
مختلف صارفین کے درمیان دوبارہ استعمال، میعاد ختم ہونے اور ری پلے سے محفوظ رکھیں۔

ماڈل کانٹیکسٹ پروٹوکول (MCP) روایتی سافٹ ویئر سیکیورٹی اور AI سے مخصوص خطرات دونوں سے نمٹنے والے بہتر حفاظتی کنٹرولز کے ساتھ نمایاں طور پر پختہ ہو چکا ہے۔ یہ دستاویز OWASP MCP Top 10 فریم ورک کے مطابق محفوظ MCP نفاذ کے لیے جامع حفاظتی کنٹرولز فراہم کرتی ہے۔

## 🏔️ عملی سیکیورٹی تربیت

عملی طور پر سیکیورٹی نافذ کرنے کا تجربہ حاصل کرنے کے لیے، ہم تجویز کرتے ہیں **[MCP Security Summit Workshop (شیرپا)](https://azure-samples.github.io/sherpa/)** — Azure میں MCP سرورز کو محفوظ بنانے کی ایک جامع، رہنمائی پر مبنی مہم، جس میں "کمزور → استحصال → اصلاح → توثیق" طریقۂ کار استعمال ہوتا ہے۔

اس دستاویز کے تمام حفاظتی کنٹرولز مطابقت رکھتے ہیں **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, سے، جو OWASP MCP Top 10 خطرات کے لیے حوالہ جاتی آرکیٹیکچرز اور Azure سے متعلق نفاذ کی رہنمائی فراہم کرتی ہے۔

## **لازمی سیکیورٹی تقاضے**

### **MCP Specification کی اہم ممانعتیں:**

> **ممنوع**: MCP سرورز **ہرگز نہیں** ایسے ٹوکن قبول کریں جو واضح طور پر MCP سرور کے لیے جاری نہ کیے گئے ہوں
>
> **ممنوع**: MCP سرورز **ہرگز نہیں** اسٹیٹ ہینڈل کے قبضے کو توثیق سمجھیں
>
> **لازمی**: اجازت نافذ کرنے والے MCP سرورز **لازماً** تمام آنے والی درخواستوں کی توثیق کریں
>
> **لازمی**: جامد تیسرے فریق کی کلائنٹ ID استعمال کرنے والے MCP پراکسی سرورز
> **لازماً** اجازت آگے بھیجنے سے پہلے ہر MCP کلائنٹ سے رضامندی حاصل کریں

---

## 1. **توثیق اور اجازت کے کنٹرولز**

### **بیرونی شناخت فراہم کنندہ کا انضمام**

**MCP Specification `2026-07-28`** MCP سرورز کو اجازت دیتا ہے کہ وہ
توثیق بیرونی شناخت فراہم کنندگان کے سپرد کریں۔ HTTP
ٹرانسپورٹس کے لیے اجازت کا جائزہ ہر درخواست پر لیا جاتا ہے؛ مقامی stdio سرورز اسناد
اپنے ماحول سے حاصل کرتے ہیں۔

**متعلقہ OWASP MCP خطرہ**: [MCP07 - ناکافی توثیق اور اجازت](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**سیکیورٹی کے فوائد:**
1. **حسبِ ضرورت توثیق کے خطرات کم کرتا ہے**: خود شناخت فراہم کنندہ نافذ کرنے کی ضرورت ختم کرتا ہے؛ تاہم آپ کے سرور کو ٹوکن کی توثیق اور اجازتوں کا نفاذ پھر بھی کرنا ہوگا
2. **انٹرپرائز درجے کی سیکیورٹی**: Microsoft Entra ID جیسے مستند شناخت فراہم کنندگان کی جدید حفاظتی خصوصیات سے فائدہ اٹھاتا ہے
3. **مرکزی شناخت کا انتظام**: صارف کی زندگی کے دورانیے کا انتظام، رسائی کنٹرول اور تعمیل آڈٹ آسان بناتا ہے
4. **کثیر مرحلہ جاتی توثیق**: انٹرپرائز شناخت فراہم کنندگان کی MFA صلاحیتیں حاصل کرتا ہے
5. **مشروط رسائی کی پالیسیاں**: خطرے پر مبنی رسائی کنٹرولز اور موافق توثیق سے فائدہ اٹھاتا ہے

**نفاذ کے تقاضے:**
- **کلائنٹ کا اندراج**: Client ID Metadata Documents یا
  پیشگی اندراج کو ترجیح دیں؛ فرسودہ Dynamic Client Registration صرف
  مطابقت کے لیے استعمال کریں
- **ٹوکن کے Audience کی توثیق**: تصدیق کریں کہ تمام ٹوکن واضح طور پر MCP سرور کے لیے جاری کیے گئے ہیں
- **جاری کنندہ کی توثیق**: توثیق کریں کہ ٹوکن کا جاری کنندہ متوقع شناخت فراہم کنندہ سے مطابقت رکھتا ہے
- **دستخط کی توثیق**: ٹوکن کی سالمیت کی رمزنگاری پر مبنی توثیق
- **میعاد ختم ہونے کا نفاذ**: ٹوکن کی مدتِ حیات کی حدود کا سختی سے نفاذ
- **Scope کی توثیق**: یقینی بنائیں کہ ٹوکن میں درخواست کردہ کارروائیوں کے لیے مناسب اجازتیں موجود ہیں
- **دریافت**: RFC 9728 Protected Resource Metadata شائع کریں اور اس کا
  URL `WWW-Authenticate`پر مشتہر کریں؛ اجازت سرور کا میٹاڈیٹا
  غیر مصدقہ ٹوکن کے بجائے وسیلے سے دریافت کریں
- **اجازت کوڈ کا بہاؤ**: PKCE لازم کریں **S256**, قطعی redirect URIs، اور
  RFC 8707 `resource` اجازت اور ٹوکن، دونوں درخواستوں میں
- **جواب میں جاری کنندہ**: موجود RFC 9207 کا `iss` جاری کنندہ سے بعینہٖ موازنہ کریں
  ری ڈائریکٹ سے پہلے درج کیا گیا ہو، چاہے اس کی تشہیر نہ کی گئی ہو؛ اور اگر سرور نے اس کی معاونت مشتہر کی ہو تو کوڈ تبدیل کرنے سے پہلے اس کی عدم موجودگی مسترد کریں
  کوڈ تبدیل کرنے سے پہلے
- **اسناد کی پابندی**: اندراجات اور ٹوکن جاری کنندہ کے لحاظ سے محفوظ کریں؛
  اجازت سرور تبدیل ہونے پر نیا اندراج حاصل کریں
- **میٹاڈیٹا کی درخواستیں**: CIMD نافذ کریں/OAuth کی بیرونی رابطہ فہرستیں، حل شدہ پتے کی
  توثیق، ری ڈائریکٹس کی دوبارہ توثیق اور سائز/اور وقت کی حدود نافذ کریں تاکہ SSRF سے بچا جا سکے

### **اجازت کی منطق کی سیکیورٹی**

**اہم کنٹرولز:**
- **اجازت کا جامع آڈٹ**: اجازت سے متعلق فیصلہ سازی کے تمام مقامات کا باقاعدہ سیکیورٹی جائزہ
- **محفوظ ناکامی کے طے شدہ اصول**: جب اجازت کی منطق قطعی فیصلہ نہ کر سکے تو رسائی مسترد کریں
- **اجازت کی حدود**: مختلف مراعاتی سطحوں اور وسائل تک رسائی کے درمیان واضح علیحدگی
- **آڈٹ لاگنگ**: سیکیورٹی نگرانی کے لیے تمام اجازت کے فیصلوں کی مکمل لاگنگ
- **رسائی کا باقاعدہ جائزہ**: صارف کی اجازتوں اور مراعات کی تفویض کی وقتاً فوقتاً توثیق

## 2. **ٹوکن کی سیکیورٹی اور آگے منتقل کرنے کی روک تھام**

**متعلقہ OWASP MCP خطرہ**: [MCP01 - ٹوکن کا ناقص انتظام اور راز کا افشا](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **ٹوکن کو آگے منتقل کرنے کی روک تھام**

**MCP Authorization Specification میں ٹوکن کو آگے منتقل کرنے کی** سنگین سیکیورٹی خطرات کے باعث واضح ممانعت ہے:

**جن سیکیورٹی خطرات سے نمٹا جاتا ہے:**
- **کنٹرولز سے بچ نکلنا**: شرح کی حد بندی، درخواست کی توثیق اور ٹریفک کی نگرانی جیسے ضروری حفاظتی کنٹرولز کو نظرانداز کرتا ہے
- **جوابدہی کا خطرہ**: یہ بات مبہم کر سکتا ہے کہ کارروائی کس کلائنٹ اور درمیانی فریق نے انجام دی، جس سے آڈٹ اور واقعے کی تفتیش مشکل ہو جاتی ہے
- **پراکسی کے ذریعے اخراج**: بدنیت عناصر کو غیر مجاز ڈیٹا تک رسائی کے لیے سرورز کو پراکسی کے طور پر استعمال کرنے کے قابل بناتا ہے
- **اعتماد کی حدود کی خلاف ورزیاں**: ٹوکن کے ماخذ سے متعلق زیریں خدمات کے اعتماد کے مفروضوں کو توڑتا ہے
- **اطرافی نقل و حرکت**: متعدد خدمات میں متاثرہ ٹوکن حملے کو وسیع کرنے کے قابل بناتے ہیں

**نفاذ کے کنٹرولز:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **ٹوکن کے محفوظ انتظام کے طریقے**

**بہترین طریقے:**
- **مختصر مدت کے ٹوکن**: ٹوکن بار بار تبدیل کر کے افشا ہونے کا دورانیہ کم کریں
- **ضرورت کے وقت اجرا**: ٹوکن صرف مخصوص کارروائیوں کے لیے ضرورت پڑنے پر جاری کریں
- **محفوظ ذخیرہ**: ہارڈویئر سیکیورٹی ماڈیولز (HSMs) یا محفوظ کی والٹس استعمال کریں
- **ٹوکن کی پابندی**: مطلوبہ MCP کے لیے ٹوکن کے audience اور جاری کنندہ کی توثیق کریں
  وسیلہ، کلائنٹ اور عمل
- **نگرانی اور انتباہ**: ٹوکن کے غلط استعمال یا غیر مجاز رسائی کے انداز کا حقیقی وقت میں پتا لگانا

## 3. **ایپلیکیشن کی حالت کے حفاظتی کنٹرولز**

### **اسٹیٹ ہینڈل کے ہائی جیک ہونے کی روک تھام**

**جن حملہ آور طریقوں سے نمٹا جاتا ہے:**
- **ہینڈل کا اندازہ لگانا**: قابلِ پیش گوئی شناخت کنندگان کسی دوسرے درخواست کنندہ کی حالت ظاہر کر دیتے ہیں
- **مختلف صارفین کے درمیان دوبارہ استعمال**: چوری شدہ ہینڈل کسی دوسری شناخت کے ساتھ استعمال کیا جاتا ہے
- **ضمنی اجازت**: ہینڈل کے قبضے کو غلطی سے
  رسائی کا ثبوت سمجھ لیا جاتا ہے

**اسٹیٹ ہینڈل کے کنٹرولز:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ٹرانسپورٹ سیکیورٹی:**
- **HTTPS کا نفاذ**: دور دراز HTTP ٹرانسپورٹس کے لیے HTTPS لازم کریں
- **اسناد کا ہینڈلنگ**: ہر HTTP درخواست پر اجازت بھیجیں اور اس کی توثیق کریں
- **stdio کی تنہائی**: مقامی stdio سرورز کو پروسیس آئسولیشن اور
  ماحولیاتی اسناد کے کنٹرولز کے ذریعے محفوظ کریں

### **حالت رکھنے والے اور بے حالت طریقوں کے تقاضے**

MCP `2026-07-28` پروٹوکول کی سطح پر بے حالت ہے۔ تاہم ایپلیکیشنز پھر بھی
ایک ٹول کال سے واضح ہینڈل واپس کر کے اور بعد کی کالز پر اسے عام دلیل کے طور پر قبول کر کے
حالت برقرار رکھ سکتی ہیں۔

- حالت کو کسی ایک ٹرانسپورٹ کنکشن سے الگ محفوظ کریں۔
- سرور کی جانب سے اسٹیٹ ہینڈلز کو تصدیق شدہ اصل صارف سے منسلک کریں۔
- ہینڈل کو نام سمجھیں، حامل کی سند نہیں۔
- غیر مؤثر ہینڈلز کے لیے میعاد ختم ہونے اور بحالی کا طریقۂ کار متعین کریں۔

## 4. **AI سے متعلق مخصوص حفاظتی کنٹرولز**

**متعلقہ OWASP MCP خطرات**:
- [MCP06 - ارادے کے بہاؤ کو منحرف کرنا](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - ٹول کو زہریلا بنانا](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - کمانڈ انجیکشن اور اجرا](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Prompt Injection سے دفاع**

**Microsoft Prompt Shields کا انضمام:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**نفاذ کے کنٹرولز:**

- **ان پٹ کی توثیق**: دلائل پر اسکیما اور کاروباری پابندیاں نافذ کریں؛
  ٹول کے نتائج، حاصل کردہ مواد اور میٹاڈیٹا کو ناقابلِ بھروسا ڈیٹا سمجھیں، کبھی بھی
  ہدایات یا اختیار نہیں
- **مواد کی حدود کا تعین**: سسٹم کی ہدایات اور صارف کے مواد کے درمیان واضح علیحدگی
- **ہدایات کی درجہ بندی**: متضاد ہدایات کے لیے ترجیح کے مناسب اصول
- **آؤٹ پٹ کی نگرانی**: ممکنہ طور پر نقصان دہ یا تبدیل شدہ آؤٹ پٹ کی شناخت

### **ٹول کو زہریلا بنانے کی روک تھام**

**ٹول سیکیورٹی فریم ورک:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**ٹولز کا متحرک انتظام:**
- **منظوری کے ورک فلو**: ٹولز میں ترمیم کے لیے صارف کی واضح رضامندی
- **واپسی کی صلاحیت**: ٹول کے سابقہ ورژنز پر واپس جانے کی صلاحیت
- **تبدیلیوں کا آڈٹ**: ٹول کی تعریف میں ہونے والی تبدیلیوں کی مکمل تاریخ
- **خطرے کا جائزہ**: ٹول کی سیکیورٹی کی حالت کا خودکار جائزہ

## 5. **مبہم نمائندے کے حملے کی روک تھام**

### **OAuth پراکسی سیکیورٹی**

**حملے کی روک تھام کے کنٹرولز:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**نفاذ کے تقاضے:**
- **کلائنٹ کا اندراج**: پیشگی اندراج یا Client ID Metadata
  Documents کو ترجیح دیں؛ Dynamic Client Registration کو مطابقت کے متبادل کے طور پر استعمال کریں
- **صارف کی رضامندی کی توثیق**: جامد تیسرے فریق کی کلائنٹ
  ID استعمال کرنے والی MCP پراکسیز کو اجازت آگے بھیجنے سے پہلے ہر کلائنٹ کی رضامندی حاصل کرنا ہوگی
- **ری ڈائریکٹ URI کی توثیق**: ری ڈائریکٹ مقامات کی سخت، اجازت یافتہ فہرست پر مبنی توثیق
- **اجازت کوڈ کا تحفظ**: ایک بار استعمال کی پابندی کے ساتھ مختصر مدت کے کوڈ
- **کلائنٹ کی شناخت کی توثیق**: کلائنٹ کی اسناد اور میٹاڈیٹا کی مضبوط توثیق

## 6. **ٹول کے اجرا کی سیکیورٹی**

### **سینڈ باکسنگ اور تنہائی**

**کنٹینر پر مبنی تنہائی:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**پروسیس کی تنہائی:**
- **الگ پروسیس سیاق و سباق**: ہر ٹول کا اجرا الگ تھلگ پروسیس ماحول میں
- **پروسیسوں کے درمیان رابطہ**: توثیق کے ساتھ محفوظ IPC طریقۂ کار
- **پروسیس کی نگرانی**: رن ٹائم رویے کا تجزیہ اور بے قاعدگیوں کی شناخت
- **وسائل پر پابندیاں**: CPU، میموری اور I/O آپریشنز پر سخت حدود

### **کم سے کم مراعات کا نفاذ**

**اجازتوں کا انتظام:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **سپلائی چین کے حفاظتی کنٹرولز**

**متعلقہ OWASP MCP خطرہ**: [MCP04 - سافٹ ویئر سپلائی چین کے حملے اور انحصارات میں چھیڑ چھاڑ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **انحصارات کی توثیق**

**اجزا کی جامع سیکیورٹی:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **مسلسل نگرانی**

**سپلائی چین کے خطرات کی شناخت:**
- **انحصارات کی صحت کی نگرانی**: سیکیورٹی مسائل کے لیے تمام انحصارات کا مسلسل جائزہ
- **خطرات سے متعلق معلومات کا انضمام**: ابھرتے ہوئے سپلائی چین خطرات کے بارے میں حقیقی وقت میں تازہ کاری
- **رویے کا تجزیہ**: بیرونی اجزا کے غیر معمولی رویے کی شناخت
- **خودکار ردعمل**: متاثرہ اجزا کو فوری طور پر محدود کرنا

## 8. **نگرانی اور شناخت کے کنٹرولز**

**متعلقہ OWASP MCP خطرہ**: [MCP08 - آڈٹ اور ٹیلی میٹری کی کمی](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **سیکیورٹی معلومات اور واقعات کا انتظام (SIEM)**

**جامع لاگنگ حکمتِ عملی:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **حقیقی وقت میں خطرے کی نشاندہی**

**رویّاتی تجزیات:**
- **صارف کے رویّے کا تجزیہ (UBA)**: صارف کی رسائی کے غیر معمولی نمونوں کی نشاندہی
- **ہستی کے رویّے کا تجزیہ (EBA)**: MCP سرور اور ٹول کے رویّے کی نگرانی
- **مشین لرننگ کے ذریعے بے قاعدگیوں کی نشاندہی**: AI سے تقویت یافتہ حفاظتی خطرات کی شناخت
- **خطرے کی انٹیلیجنس کا باہمی تعلق**: دیکھی گئی سرگرمیوں کا معلوم حملوں کے نمونوں سے موازنہ

## 9. **واقعے کا ردِعمل اور بحالی**

### **خودکار ردِعمل کی صلاحیتیں**

**فوری ردِعمل کی کارروائیاں:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **فارنزک صلاحیتیں**

**تحقیقات میں معاونت:**
- **آڈٹ ٹریل کا تحفظ**: رمزیاتی سالمیت کے ساتھ ناقابلِ ترمیم لاگنگ
- **شواہد جمع کرنا**: متعلقہ سیکیورٹی نمونوں کو خودکار طور پر جمع کرنا
- **واقعات کی زمانی ترتیب کی تشکیلِ نو**: سیکیورٹی واقعات تک پہنچانے والے واقعات کی تفصیلی ترتیب
- **اثرات کا جائزہ**: نقصان کے دائرۂ کار اور ڈیٹا کے افشا ہونے کا جائزہ

## **سیکیورٹی کے بنیادی فنِ تعمیر کے اصول**

### **دفاع کی متعدد تہیں**
- **سیکیورٹی کی متعدد تہیں**: سیکیورٹی کے فنِ تعمیر میں ناکامی کا کوئی ایک نقطہ نہیں
- **متبادل کنٹرولز**: اہم افعال کے لیے ایک دوسرے کی تکمیل کرنے والے حفاظتی اقدامات
- **محفوظ ناکامی کے طریقۂ کار**: نظام میں خرابی یا حملے کی صورت میں محفوظ ڈیفالٹ ترتیبات

### **زیرو ٹرسٹ کا نفاذ**
- **کبھی بھروسا نہ کریں، ہمیشہ تصدیق کریں**: تمام ہستیوں اور درخواستوں کی مسلسل توثیق
- **کم سے کم مراعات کا اصول**: تمام اجزا کے لیے کم سے کم رسائی کے حقوق
- **مائیکرو سیگمنٹیشن**: باریک بینی سے متعین نیٹ ورک اور رسائی کے کنٹرولز

### **مسلسل سیکیورٹی ارتقا**
- **خطرات کے بدلتے منظرنامے کے مطابق ڈھلنا**: ابھرتے ہوئے خطرات سے نمٹنے کے لیے باقاعدہ اپ ڈیٹس
- **سیکیورٹی کنٹرولز کی افادیت**: کنٹرولز کا مسلسل جائزہ اور بہتری
- **تفصیلات کے مطابق ہونا**: بدلتے ہوئے MCP سیکیورٹی معیارات سے ہم آہنگی

---

## **نفاذ کے وسائل**

### **MCP کی سرکاری دستاویزات**
- [MCP Specification (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP سیکیورٹی کے بہترین طریقے](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP کے MCP سیکیورٹی وسائل**
- [OWASP MCP Azure سیکیورٹی گائیڈ](https://microsoft.github.io/mcp-azure-security-guide/) - Azure میں نفاذ کے ساتھ OWASP MCP Top 10 کی جامع رہنمائی
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP کے سرکاری MCP سیکیورٹی خطرات
- [MCP سیکیورٹی سمٹ ورکشاپ (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure پر MCP کے لیے عملی سیکیورٹی تربیت

### **Microsoft کے سیکیورٹی حل**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **سیکیورٹی معیارات**
- [OAuth 2.0 کے سیکیورٹی کے بہترین طریقے (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [بڑے زبان کے ماڈلز کے لیے OWASP Top 10](https://genai.owasp.org/)
- [NIST سائبر سیکیورٹی فریم ورک](https://www.nist.gov/cyberframework)

---

> **اہم:** یہ سیکیورٹی کنٹرولز MCP Specification کی عکاسی کرتے ہیں
> `2026-07-28`. ہمیشہ اس سے تصدیق کریں کہ
> [موجودہ سرکاری دستاویزات میں کیا درج ہے](https://modelcontextprotocol.io/specification/2026-07-28/)
> کیونکہ معیارات مسلسل ارتقا پذیر ہیں۔

## خلاصۂ کلام

ہر اعتماد کی حد کے لیے کنٹرولز منتخب کریں، پھر نفاذ کی تصدیق کریں؛
مثالی پالیسیوں کی فہرستیں نفاذ کا متبادل نہیں ہیں۔

## آگے کیا ہے

- پچھلا: [MCP سیکیورٹی کے بہترین طریقے](./mcp-security-best-practices.md)
- واپس جائیں: [سیکیورٹی کا سبق](./README.md)
- بنیادی سفر جاری رکھیں: [سادہ توثیق](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# کنترل‌های امنیتی MCP

این درس با هدف [مشخصات MCP نسخهٔ 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**سطح:** مرجع پیشرفته. **زمان تخمینی:** ۴۰ دقیقه، بدون احتساب زمان راه‌اندازی.

**پیش‌نیازها:** ابتدا درس [امنیت](./README.md) و مرجع
[بهترین رویه‌های امنیتی](./mcp-security-best-practices.md) را کامل کنید.
مخاطبِ **یک توکن** سرویس موردنظر آن را مشخص می‌کند؛ **دامنهٔ دسترسیِ** عملیات مجاز را
نام می‌برد. اصطلاحات [پیشرفته](./README.md#terms-for-the-advanced-references)
اصطلاحات OAuth و مدل درخواستِ به‌کاررفته در ادامه را تعریف می‌کنند. بلوک‌های YAML
خط‌مشی‌های نمونه‌اند، نه پیکربندی‌های قابل اجرا.

## اهداف یادگیری

پس از خواندن این مرجع، می‌توانید:

- یک عملیات درخواستی را با کنترل‌های مجوزدهی، وضعیت و مدیریت محتوا مرتبط کنید.
- تشخیص دهید هر کنترل چه کاری انجام می‌دهد و چه مواردی هنوز به راستی‌آزمایی مستقل نیاز دارند.

## به‌کارگیری کنترل‌ها

برای نخستین بازبینی، بخش‌های ۱ تا ۴ را بخوانید: مجوزدهی درخواست، توکن‌ها، وضعیت،
و محتوای غیرقابل‌اعتماد. یک عملیات واقعی انتخاب کنید و فراخواننده،
منبع، مجوز لازم و پیامد شکست راستی‌آزمایی را ثبت کنید.
بخش‌های ۵ تا ۹ کنترل‌های تکمیلی پراکسی، جداسازی، زنجیرهٔ تأمین و عملیات را
برای سامانه‌های پیچیده‌تر پوشش می‌دهند.

**بررسی:** یک فراخواننده توکنی معتبر دارد و شناسه‌ای که متعلق به کاربر دیگری است.
آیا سرور می‌تواند داده‌های آن کاربر را برگرداند؟ خیر. باید بررسی کند که آیا
فراخوانندهٔ احراز هویت‌شده مجاز به استفاده از آن شناسه است؛ غیرقابل‌حدس بودن شناسه، مدرک
مالکیت نیست. YAML نمونه را در پیکربندی عملیاتی کپی نکنید.

> **استاندارد جاری:** این سند بر اساس
> [مشخصات MCP نسخهٔ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> و مرجع رسمی
> [بهترین رویه‌های امنیتی MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

از [الزامات جاری مجوزدهی](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
و چک‌لیست [مدل درخواست و OAuth این ماژول](./README.md#secure-the-current-request-model)
در کنار این کنترل‌ها استفاده کنید. نمونهٔ قابل اجرای [مجوزدهی](./samples/cimd-dcr-auth/README.md)
از SDK 2.4.0 با ارائهٔ HTTP صرفاً مدرن استفاده می‌کند.

## مرزهای درخواست

هر درخواست POST را جداگانه مجوزدهی کنید. فیلدهای رزروشدهٔ هر درخواست را `_meta`
و تطابق `MCP-Protocol-Version`, `Mcp-Method`آن‌ها، و سرآیندهای قابل‌اعمال را الزامی کنید. اعتبارسنجیِ
`Mcp-Name` و وجودِ `Host` را، از جمله در پشت یک `Origin`، انجام دهید.
سرآیندهای ارسالی فقط از یک پراکسیِ صریحاً مورداعتماد پذیرفته شوند.
در MCP هیچ دست‌دهیِ راه‌اندازی، شناسهٔ نشست، نقطهٔ پایانی رویداد GET یا
اعطای مجوز در سطح نشست وجود ندارد. `2026-07-28`.

از `server/discover` برای قابلیت‌ها استفاده کنید. نتایج کش‌شدهٔ وابسته به فراخواننده را
خصوصی نگه دارید؛ (`cacheScope: "private"`); `ttlMs` نشانه‌ای از تازگی است، نه مجوزی برای دور زدن
مجوزدهی. نتایج از `resultType`استفاده می‌کنند؛ تلاش‌های مجدد MRTR حاملِ
`inputResponses` و مقادیر مبهم `requestState` هستند و به همان بررسی‌های مجوزدهیِ
فراخوان اصلی نیاز دارند. از وضعیت حساس در برابر دست‌کاری،
استفادهٔ مجدد بین کاربران، انقضا و بازپخش محافظت کنید.

پروتکل زمینهٔ مدل ((MCP)) با کنترل‌های امنیتی بهبودیافته که هم تهدیدهای متداول امنیت نرم‌افزار و هم تهدیدهای ویژهٔ هوش مصنوعی را پوشش می‌دهند، به‌طور چشمگیری تکامل یافته است. این سند کنترل‌های امنیتی جامعی برای پیاده‌سازی امن MCP، همسو با چارچوب OWASP MCP Top 10، ارائه می‌کند.

## 🏔️ آموزش عملی امنیت

برای تجربهٔ عملی پیاده‌سازی امنیت، کارگاه **[MCP Security Summit (شرپا)](https://azure-samples.github.io/sherpa/)** را پیشنهاد می‌کنیم؛ سفری آموزشی و جامع برای ایمن‌سازی سرورهای MCP در Azure با روش‌شناسی «آسیب‌پذیر ← بهره‌برداری ← اصلاح ← اعتبارسنجی».

همهٔ کنترل‌های امنیتی این سند با **[راهنمای امنیتی OWASP MCP برای Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, همسو هستند؛ این راهنما معماری‌های مرجع و راهنمای پیاده‌سازی ویژهٔ Azure را برای ریسک‌های OWASP MCP Top 10 ارائه می‌دهد.

## **الزامات امنیتی الزامی**

### **ممنوعیت‌های حیاتی در مشخصات MCP:**

> **ممنوع**: سرورهای MCP **نباید** هیچ توکنی را بپذیرند که صراحتاً برای سرور MCP صادر نشده باشد
>
> **ممنوع**: سرورهای MCP **نباید** در اختیار داشتن شناسهٔ وضعیت را احراز هویت تلقی کنند
>
> **الزامی**: سرورهای MCP که مجوزدهی را پیاده‌سازی می‌کنند **باید** همهٔ درخواست‌های ورودی را راستی‌آزمایی کنند
>
> **الزامی**: سرورهای پراکسی MCP که از شناسهٔ کارخواه ثابتِ شخص ثالث استفاده می‌کنند
> **باید** پیش از ارسال مجوز، برای هر کارخواه MCP رضایت بگیرند

---

## 1. **کنترل‌های احراز هویت و مجوزدهی**

### **یکپارچه‌سازی با ارائه‌دهندهٔ هویت خارجی**

**مشخصات MCP `2026-07-28`** به سرورهای MCP اجازه می‌دهد
احراز هویت را به ارائه‌دهندگان هویت خارجی واگذار کنند. مجوزدهی برای انتقال‌های
HTTP به‌ازای هر درخواست ارزیابی می‌شود؛ سرورهای محلیِ stdio اعتبارنامه‌ها را
از محیط خود دریافت می‌کنند.

**ریسک OWASP MCP مورد رسیدگی**: [MCP07 - احراز هویت و مجوزدهی ناکافی](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**مزایای امنیتی:**
1. **کاهش ریسک‌های احراز هویت سفارشی**: از پیاده‌سازی ارائه‌دهندهٔ هویت توسط خودتان جلوگیری می‌کند؛ بااین‌حال سرور شما همچنان باید توکن‌ها را اعتبارسنجی و مجوزها را اعمال کند
2. **امنیت در سطح سازمانی**: از ارائه‌دهندگان هویت تثبیت‌شده‌ای مانند Microsoft Entra ID و قابلیت‌های امنیتی پیشرفتهٔ آن بهره می‌گیرد
3. **مدیریت متمرکز هویت**: مدیریت چرخهٔ عمر کاربران، کنترل دسترسی و ممیزی انطباق را ساده می‌کند
4. **احراز هویت چندعاملی**: از قابلیت‌های MFA ارائه‌دهندگان هویت سازمانی بهره می‌برد
5. **خط‌مشی‌های دسترسی مشروط**: از کنترل‌های دسترسی مبتنی بر ریسک و احراز هویت تطبیقی بهره‌مند می‌شود

**الزامات پیاده‌سازی:**
- **ثبت کارخواه**: اسناد فرادادهٔ شناسهٔ کارخواه یا
  ثبت قبلی را ترجیح دهید؛ ثبت پویای منسوخ‌شدهٔ کارخواه را فقط برای
  سازگاری به‌کار ببرید
- **اعتبارسنجی مخاطب توکن**: بررسی کنید که همهٔ توکن‌ها صراحتاً برای سرور MCP صادر شده باشند
- **راستی‌آزمایی صادرکننده**: اعتبارسنجی کنید که صادرکنندهٔ توکن با ارائه‌دهندهٔ هویت موردانتظار مطابقت دارد
- **راستی‌آزمایی امضا**: اعتبارسنجی رمزنگاری‌شدهٔ یکپارچگی توکن
- **اعمال انقضا**: اعمال سخت‌گیرانهٔ محدودیت‌های طول عمر توکن
- **اعتبارسنجی دامنهٔ دسترسی**: مطمئن شوید توکن‌ها مجوزهای مناسب برای عملیات درخواستی را دارند
- **کشف**: فرادادهٔ منبع محافظت‌شدهٔ RFC 9728 را منتشر کنید و نشانی آن را اعلام کنید
  در `WWW-Authenticate`؛ فرادادهٔ سرور مجوزدهی را از
  منبع کشف کنید، نه از توکن راستی‌آزمایی‌نشده
- **جریان کد مجوزدهی**: PKCE را الزامی کنید **S256**, نشانی‌های URI تغییرمسیر دقیق، و
  RFC 8707 `resource` را در هر دو درخواست مجوزدهی و توکن به‌کار ببرید
- **صادرکنندهٔ پاسخ**: مقدار موجود RFC 9207 را `iss` دقیقاً با صادرکننده
  ثبت‌شده پیش از تغییرمسیر مقایسه کنید، حتی اگر اعلام نشده باشد؛ نبود آن را
  در صورت اعلام پشتیبانی سرور، پیش از مبادلهٔ کد رد کنید
- **اتصال اعتبارنامه**: ثبت‌ها و توکن‌ها را بر اساس صادرکننده ذخیره کنید؛
  هنگام تغییر سرورهای مجوزدهی، ثبت جدیدی دریافت کنید
- **دریافت فراداده**: CIMD،/فهرست‌های مجاز خروجی OAuth، اعتبارسنجی نشانی‌های حل‌شده،
  اعتبارسنجی مجدد تغییرمسیرها و محدودیت‌های اندازه و/زمان را برای جلوگیری از SSRF اعمال کنید

### **امنیت منطق مجوزدهی**

**کنترل‌های حیاتی:**
- **ممیزی جامع مجوزدهی**: بازبینی‌های امنیتی منظمِ همهٔ نقاط تصمیم‌گیری مجوزدهی
- **پیش‌فرض‌های ایمن در صورت شکست**: وقتی منطق مجوزدهی نمی‌تواند تصمیم قطعی بگیرد، دسترسی را رد کنید
- **مرزهای مجوز**: جداسازی روشن میان سطوح مختلف امتیاز و دسترسی به منابع
- **ثبت گزارش ممیزی**: ثبت کامل همهٔ تصمیم‌های مجوزدهی برای پایش امنیتی
- **بازبینی‌های منظم دسترسی**: اعتبارسنجی دوره‌ای مجوزهای کاربر و تخصیص امتیازها

## 2. **امنیت توکن و کنترل‌های جلوگیری از عبور توکن**

**ریسک OWASP MCP مورد رسیدگی**: [MCP01 - سوءمدیریت توکن و افشای اسرار](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **جلوگیری از عبور توکن**

**عبور توکن صراحتاً ممنوع است** در مشخصات مجوزدهی MCP، به‌دلیل ریسک‌های امنیتی حیاتی:

**ریسک‌های مورد رسیدگی:**
- **دور زدن کنترل‌ها**: کنترل‌های امنیتی ضروری مانند محدودسازی نرخ، اعتبارسنجی درخواست و پایش ترافیک را دور می‌زند
- **ریسک پاسخ‌گویی**: ممکن است مشخص نکند کدام کارخواه و واسطه عملیاتی را انجام داده‌اند و در نتیجه ممیزی و بررسی رخداد دشوارتر شود
- **استخراج داده از طریق پراکسی**: به عاملان مخرب امکان می‌دهد از سرورها به‌عنوان پراکسی برای دسترسی غیرمجاز به داده‌ها استفاده کنند
- **نقض مرزهای اعتماد**: فرض‌های سرویس‌های پایین‌دستی دربارهٔ منشأ توکن را نقض می‌کند
- **حرکت جانبی**: توکن‌های به‌خطر‌افتاده در چندین سرویس امکان گسترش بیشتر حمله را فراهم می‌کنند

**کنترل‌های پیاده‌سازی:**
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

### **الگوهای مدیریت امن توکن**

**بهترین رویه‌ها:**
- **توکن‌های کوتاه‌عمر**: با چرخش مکرر توکن، بازهٔ افشا را به حداقل برسانید
- **صدور به‌موقع**: توکن‌ها را فقط هنگام نیاز برای عملیات مشخص صادر کنید
- **ذخیره‌سازی امن**: از ماژول‌های امنیتی سخت‌افزاری ((HSM)) یا خزانه‌های امن کلید استفاده کنید
- **اتصال توکن**: مخاطب و صادرکنندهٔ توکن را برای MCP موردنظر اعتبارسنجی کنید
  منبع، کارخواه و عملیات
- **پایش و هشداردهی**: تشخیص بلادرنگ سوءاستفاده از توکن یا الگوهای دسترسی غیرمجاز

## 3. **کنترل‌های امنیتی وضعیت برنامه**

### **جلوگیری از ربایش شناسهٔ وضعیت**

**بردارهای حملهٔ مورد رسیدگی:**
- **حدس‌زدن شناسه**: شناسه‌های قابل‌پیش‌بینی، وضعیت فراخواننده‌ای دیگر را افشا می‌کنند
- **استفادهٔ مجدد بین کاربران**: از شناسهٔ دزدیده‌شده با هویتی دیگر استفاده می‌شود
- **مجوزدهی ضمنی**: در اختیار داشتن شناسه به‌اشتباه به‌عنوان
  مدرک دسترسی تلقی می‌شود

**کنترل‌های شناسهٔ وضعیت:**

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

**امنیت انتقال:**
- **الزام HTTPS**: برای انتقال‌های HTTP راه‌دور، HTTPS را الزامی کنید
- **مدیریت اعتبارنامه**: مجوزدهی را در هر درخواست HTTP ارسال و اعتبارسنجی کنید
- **جداسازی stdio**: از سرورهای محلی stdio با جداسازی فرایند و
  کنترل اعتبارنامه‌های محیطی محافظت کنید

### **ملاحظات حالت‌مند در برابر بدون‌حالت**

MCP `2026-07-28` در لایهٔ پروتکل بدون‌حالت است. بااین‌حال برنامه‌ها می‌توانند
با برگرداندن یک شناسهٔ صریح از یک فراخوانی ابزار و پذیرفتن آن
به‌عنوان آرگومانی معمولی در فراخوانی‌های بعدی، همچنان وضعیت را حفظ کنند.

- وضعیت را مستقل از هر اتصال انتقالی ذخیره کنید.
- شناسه‌های وضعیت را در سمت سرور به اصلِ احراز هویت‌شده پیوند دهید.
- با شناسه مانند یک نام رفتار کنید، نه مانند اعتبارنامهٔ حامل.
- رفتار مربوط به انقضا و بازیابی شناسه‌های منقضی‌شده را تعریف کنید.

## 4. **کنترل‌های امنیتی ویژهٔ هوش مصنوعی**

**ریسک‌های OWASP MCP مورد رسیدگی**:
- [MCP06 - منحرف‌سازی جریان قصد](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - مسموم‌سازی ابزار](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - تزریق و اجرای فرمان](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **دفاع در برابر تزریق پرامپت**

**یکپارچه‌سازی Microsoft Prompt Shields:**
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

**کنترل‌های پیاده‌سازی:**

- **اعتبارسنجی ورودی**: طرح‌واره‌ها و محدودیت‌های کسب‌وکار را برای آرگومان‌ها اعمال کنید؛
  خروجی ابزار، محتوای بازیابی‌شده و فراداده را داده‌های غیرقابل‌اعتماد بدانید و هرگز
  آن‌ها را دستور یا مرجع اختیار تلقی نکنید
- **تعریف مرز محتوا**: جداسازی روشن دستورهای سامانه از محتوای کاربر
- **سلسله‌مراتب دستورها**: قواعد تقدم مناسب برای دستورهای متعارض
- **پایش خروجی**: تشخیص خروجی‌های بالقوه زیان‌بار یا دست‌کاری‌شده

### **جلوگیری از مسموم‌سازی ابزار**

**چارچوب امنیت ابزار:**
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

**مدیریت پویای ابزار:**
- **گردش‌های کاری تأیید**: رضایت صریح کاربر برای تغییرات ابزار
- **قابلیت بازگردانی**: امکان بازگشت به نسخه‌های پیشین ابزار
- **ممیزی تغییرات**: تاریخچهٔ کامل تغییرات تعریف ابزار
- **ارزیابی ریسک**: ارزیابی خودکار وضعیت امنیتی ابزار

## 5. **جلوگیری از حملهٔ قائم‌مقام سردرگم**

### **امنیت پراکسی OAuth**

**کنترل‌های پیشگیری از حمله:**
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

**الزامات پیاده‌سازی:**
- **ثبت کارخواه**: ثبت قبلی یا اسناد فرادادهٔ شناسهٔ کارخواه را ترجیح دهید
  ؛ ثبت پویای کارخواه را به‌عنوان راهکار جایگزین برای سازگاری در نظر بگیرید
- **راستی‌آزمایی رضایت کاربر**: پراکسی‌های MCP که از کارخواه شخص ثالثِ دارای شناسهٔ
  ثابت استفاده می‌کنند، باید پیش از ارسال مجوز، برای هر کارخواه رضایت بگیرند
- **اعتبارسنجی URI تغییرمسیر**: اعتبارسنجی سخت‌گیرانهٔ مقصدهای تغییرمسیر بر پایهٔ فهرست مجاز
- **محافظت از کد مجوزدهی**: کدهای کوتاه‌عمر با الزام استفادهٔ یک‌باره
- **راستی‌آزمایی هویت کارخواه**: اعتبارسنجی مستحکم اعتبارنامه‌ها و فرادادهٔ کارخواه

## 6. **امنیت اجرای ابزار**

### **محصورسازی و جداسازی**

**جداسازی مبتنی بر کانتینر:**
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

**جداسازی فرایند:**
- **زمینه‌های فرایندی جداگانه**: اجرای هر ابزار در فضای فرایندیِ جداشده
- **ارتباط بین‌فرایندی**: سازوکارهای امن IPC همراه با اعتبارسنجی
- **پایش فرایند**: تحلیل رفتار زمان اجرا و تشخیص ناهنجاری
- **اعمال محدودیت منابع**: محدودیت‌های سخت‌گیرانه برای CPU، حافظه و عملیات/ورودی/خروجی

### **پیاده‌سازی حداقل سطح دسترسی**

**مدیریت مجوزها:**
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

## 7. **کنترل‌های امنیت زنجیرهٔ تأمین**

**ریسک OWASP MCP مورد رسیدگی**: [MCP04 - حملات زنجیرهٔ تأمین نرم‌افزار و دست‌کاری وابستگی‌ها](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **راستی‌آزمایی وابستگی‌ها**

**امنیت جامع مؤلفه‌ها:**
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

### **پایش پیوسته**

**تشخیص تهدیدهای زنجیرهٔ تأمین:**
- **پایش سلامت وابستگی‌ها**: ارزیابی پیوستهٔ همهٔ وابستگی‌ها از نظر مسائل امنیتی
- **یکپارچه‌سازی اطلاعات تهدید**: به‌روزرسانی‌های بلادرنگ دربارهٔ تهدیدهای نوظهور زنجیرهٔ تأمین
- **تحلیل رفتاری**: تشخیص رفتار غیرمعمول در مؤلفه‌های خارجی
- **پاسخ خودکار**: مهار فوری مؤلفه‌های به‌خطر‌افتاده

## 8. **کنترل‌های پایش و تشخیص**

**ریسک OWASP MCP مورد رسیدگی**: [MCP08 - فقدان ممیزی و تله‌متری](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **مدیریت اطلاعات و رویدادهای امنیتی (SIEM)**

**راهبرد جامع ثبت گزارش‌ها:**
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

### **شناسایی تهدیدها در زمان واقعی**

**تحلیل رفتاری:**
- **تحلیل رفتار کاربران (UBA)**: شناسایی الگوهای غیرمعمول دسترسی کاربران
- **تحلیل رفتار موجودیت‌ها (EBA)**: پایش رفتار سرور و ابزار MCP
- **شناسایی ناهنجاری با یادگیری ماشین**: شناسایی تهدیدهای امنیتی با هوش مصنوعی
- **همبستگی با اطلاعات تهدید**: تطبیق فعالیت‌های مشاهده‌شده با الگوهای حمله شناخته‌شده

## 9. **پاسخ به رخداد و بازیابی**

### **قابلیت‌های پاسخ خودکار**

**اقدامات فوری پاسخ:**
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

### **قابلیت‌های جرم‌یابی دیجیتال**

**پشتیبانی از بررسی:**
- **حفظ ردپای حسابرسی**: ثبت گزارش تغییرناپذیر با یکپارچگی رمزنگاری‌شده
- **گردآوری شواهد**: گردآوری خودکار آثار مرتبط با امنیت
- **بازسازی خط زمانی**: توالی دقیق رویدادهایی که به رخدادهای امنیتی منجر شده‌اند
- **ارزیابی تأثیر**: ارزیابی دامنه نفوذ و افشای داده‌ها

## **اصول کلیدی معماری امنیتی**

### **دفاع در عمق**
- **چندین لایه امنیتی**: نبود نقطه شکست واحد در معماری امنیتی
- **کنترل‌های افزونه**: اقدامات امنیتی هم‌پوشان برای کارکردهای حیاتی
- **سازوکارهای ایمن در زمان خرابی**: تنظیمات پیش‌فرض امن هنگام مواجهه سیستم‌ها با خطا یا حمله

### **پیاده‌سازی اعتماد صفر**
- **هرگز اعتماد نکنید، همیشه راستی‌آزمایی کنید**: اعتبارسنجی پیوسته همه موجودیت‌ها و درخواست‌ها
- **اصل حداقل دسترسی**: حداقل حقوق دسترسی برای همه مؤلفه‌ها
- **ریز‌بخش‌بندی**: کنترل‌های دقیق شبکه و دسترسی

### **تکامل پیوسته امنیت**
- **سازگاری با چشم‌انداز تهدیدها**: به‌روزرسانی‌های منظم برای مقابله با تهدیدهای نوظهور
- **اثربخشی کنترل‌های امنیتی**: ارزیابی و بهبود مستمر کنترل‌ها
- **انطباق با مشخصات**: همسویی با استانداردهای امنیتی MCP در حال تحول

---

## **منابع پیاده‌سازی**

### **مستندات رسمی MCP**
- [مشخصات MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [بهترین روش‌های امنیتی MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [مشخصات مجوزدهی MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **منابع امنیتی MCP از OWASP**
- [راهنمای امنیت MCP در Azure از OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - فهرست جامع ۱۰ تهدید برتر MCP از OWASP همراه با پیاده‌سازی در Azure
- [۱۰ تهدید برتر MCP از OWASP](https://owasp.org/www-project-mcp-top-10/) - خطرهای امنیتی رسمی MCP از OWASP
- [کارگاه اجلاس امنیتی MCP (شرپا)](https://azure-samples.github.io/sherpa/) - آموزش عملی امنیت MCP در Azure

### **راهکارهای امنیتی Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **استانداردهای امنیتی**
- [بهترین روش‌های امنیتی OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [۱۰ تهدید برتر OWASP برای مدل‌های زبانی بزرگ](https://genai.owasp.org/)
- [چارچوب امنیت سایبری NIST](https://www.nist.gov/cyberframework)

---

> **مهم:** این کنترل‌های امنیتی بازتاب‌دهنده مشخصات MCP هستند
> `2026-07-28`. همیشه آن‌ها را با
> [مستندات رسمی و به‌روز](https://modelcontextprotocol.io/specification/2026-07-28/)
> تطبیق دهید، زیرا استانداردها پیوسته در حال تحول‌اند.

## نکته کلیدی

برای هر مرز اعتماد، کنترل‌هایی انتخاب کنید و سپس پیاده‌سازی را راستی‌آزمایی کنید؛
فهرست‌های نمونه سیاست‌ها جایگزین اعمال کنترل‌ها نیستند.

## گام بعدی

- قبلی: [بهترین روش‌های امنیتی MCP](./mcp-security-best-practices.md)
- بازگشت به: [درس امنیتی](./README.md)
- ادامه مسیر اصلی: [احراز هویت ساده](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# ضوابط أمان MCP

يستهدف هذا الدرس [مواصفات MCP ‏2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**المستوى:** مرجع متقدم. **الوقت المقدّر:** 40 دقيقة، دون احتساب الإعداد.

**المتطلبات الأساسية:** أكمل [درس الأمان](./README.md) و
[مرجع أفضل ممارسات الأمان](./mcp-security-best-practices.md) أولًا.
إن **الجمهور المستهدف** يحدد الخدمة المقصودة؛ أما **النطاق** فيسمّي
العملية المسموح بها. وتعرّف [المصطلحات المتقدمة](./README.md#terms-for-the-advanced-references)
مصطلحات OAuth ونموذج الطلبات المستخدمة أدناه. وكتل YAML هي
سياسات توضيحية وليست إعدادات قابلة للتنفيذ.

## أهداف التعلّم

بعد قراءة هذا المرجع، ستتمكن من:

- ربط العملية المطلوبة بضوابط التفويض والحالة والتعامل مع المحتوى.
- تحديد ما يفعله الضابط وما لا يزال بحاجة إلى تحقق مستقل.

## استخدام الضوابط

للمراجعة الأولية، اقرأ الأقسام 1–4: تفويض الطلبات، والرموز، والحالة،
والمحتوى غير الموثوق. اختر عملية حقيقية وسجّل هوية المستدعي، و
المورد، والإذن المطلوب، وما يحدث عند فشل التحقق.
وتغطي الأقسام 5–9 ضوابط إضافية للوكيل والعزل وسلسلة التوريد والعمليات
للأنظمة الأكثر تعقيدًا.

**تحقّق:** لدى أحد المستدعين رمز صالح ومعرّف يخص مستخدمًا آخر.
هل يمكن للخادم إرجاع بيانات ذلك المستخدم؟ لا. يجب عليه التحقق من أن
المستدعي المصادق عليه مخوّل باستخدام ذلك المعرّف؛ فصعوبة تخمين المعرّف لا تثبت
ملكيته. لا تنسخ YAML التوضيحي إلى إعداد إنتاجي.

> **المعيار الحالي:** تعكس هذه الوثيقة
> [مواصفات MCP ‏2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> و
> [أفضل ممارسات أمان MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

استخدم [متطلبات التفويض الحالية](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
و [قائمة التحقق الخاصة بنموذج الطلبات وOAuth في الوحدة](./README.md#secure-the-current-request-model)
إلى جانب هذه الضوابط. أما [نموذج التفويض القابل للتنفيذ](./samples/cimd-dcr-auth/README.md)
فيستخدم SDK 2.4.0 مع خدمة HTTP حديثة فقط.

## حدود الطلبات

فوّض كل طلب POST على حدة. اشترط الحقول المحجوزة لكل طلب `_meta`
المتوافقة `MCP-Protocol-Version`, `Mcp-Method`والترويسات المنطبقة.
`Mcp-Name` تحقق من `Host` وجود `Origin`أيضًا، بما في ذلك عند العمل خلف
وكيل؛ ولا تثق بترويسات إعادة التوجيه إلا إذا كانت واردة من وكيل موثوق صراحةً.
لا توجد مصافحة تهيئة، أو معرّف جلسة، أو نقطة نهاية أحداث GET، أو
منحة إذن على مستوى الجلسة في MCP. `2026-07-28`.

استخدم `server/discover` للإمكانات. وأبقِ النتائج المخزنة مؤقتًا والمعتمدة على المستدعي
خاصة (`cacheScope: "private"`); `ttlMs` إشارة إلى حداثة البيانات، وليست إذنًا
لتجاوز التفويض. وتستخدم النتائج `resultType`؛ أما إعادات المحاولة وفق MRTR فتحمل
`inputResponses` ومعرّفات مبهمة `requestState` وتحتاج إلى فحوص التفويض نفسها
التي أُجريت على الاستدعاء الأصلي. واحمِ الحالة الحساسة من العبث،
وإعادة الاستخدام بين المستخدمين، وانتهاء الصلاحية، وإعادة التشغيل.

بروتوكول سياق النموذج (MCP) شهد نضجًا ملحوظًا، مع ضوابط أمان معززة تعالج تهديدات أمن البرامج التقليدية والتهديدات الخاصة بالذكاء الاصطناعي. وتقدم هذه الوثيقة ضوابط أمان شاملة لتطبيقات MCP الآمنة المتوافقة مع إطار OWASP MCP Top 10.

## 🏔️ تدريب عملي على الأمان

لاكتساب خبرة عملية في تطبيق الأمان، نوصي بورشة العمل **[قمة أمان MCP (شيربا)](https://azure-samples.github.io/sherpa/)** — وهي رحلة إرشادية شاملة لتأمين خوادم MCP في Azure باستخدام منهجية «ضعيف → استغلال → إصلاح → تحقق».

تتوافق جميع ضوابط الأمان الواردة في هذه الوثيقة مع **[دليل أمان OWASP MCP على Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, الذي يقدم معماريات مرجعية وإرشادات تطبيق خاصة بـ Azure لمخاطر OWASP MCP Top 10.

## **متطلبات أمان إلزامية**

### **محظورات جوهرية في مواصفات MCP:**

> **ممنوع**: على خوادم MCP **ألا** تقبل أي رموز لم تُصدر صراحةً لخادم MCP
>
> **محظور**: على خوادم MCP **ألا** تتعامل مع امتلاك معرّف الحالة بوصفه إثباتًا للهوية
>
> **مطلوب**: من خوادم MCP التي تطبق التفويض أن **تتحقق** من جميع الطلبات الواردة
>
> **إلزامي**: على خوادم وكيل MCP التي تستخدم معرّف عميل ثابتًا تابعًا لطرف ثالث أن
> **تحصل** على موافقة كل عميل MCP قبل تمرير التفويض

---

## 1. **ضوابط المصادقة والتفويض**

### **التكامل مع موفّر هوية خارجي**

**تسمح مواصفات MCP `2026-07-28`** لخوادم MCP بتفويض
المصادقة إلى موفّري هوية خارجيين. ويُقيَّم التفويض لوسائل نقل HTTP
لكل طلب؛ أما خوادم stdio المحلية فتحصل على بيانات الاعتماد
من بيئتها.

**مخاطر OWASP MCP التي يعالجها**: [MCP07 - قصور المصادقة والتفويض](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**فوائد الأمان:**
1. **تقليل مخاطر المصادقة المخصصة**: تجنّب تنفيذ موفّر هوية بنفسك؛ ومع ذلك، يجب على خادمك التحقق من الرموز وإنفاذ الأذونات
2. **أمان بمستوى المؤسسات**: الاستفادة من موفّري هوية راسخين مثل Microsoft Entra ID بميزات أمان متقدمة
3. **إدارة مركزية للهويات**: تبسيط إدارة دورة حياة المستخدمين والتحكم في الوصول والتدقيق في الامتثال
4. **المصادقة متعددة العوامل**: الاستفادة من إمكانات MFA التي يوفرها موفّرو الهوية للمؤسسات
5. **سياسات الوصول المشروط**: الاستفادة من ضوابط الوصول القائمة على المخاطر والمصادقة التكيفية

**متطلبات التنفيذ:**
- **تسجيل العملاء**: تفضيل مستندات بيانات تعريف معرّف العميل أو
  التسجيل المسبق؛ ولا تستخدم التسجيل الديناميكي للعملاء المهمل إلا لأغراض
  التوافق
- **التحقق من جمهور الرمز**: تحقّق من أن جميع الرموز صادرة صراحةً لخادم MCP
- **التحقق من المُصدِر**: تحقّق من تطابق مُصدِر الرمز مع موفّر الهوية المتوقع
- **التحقق من التوقيع**: التحقق التشفيري من سلامة الرمز
- **إنفاذ انتهاء الصلاحية**: الإنفاذ الصارم لحدود مدة صلاحية الرمز
- **التحقق من النطاق**: تأكد من أن الرموز تتضمن الأذونات المناسبة للعمليات المطلوبة
- **الاكتشاف**: انشر بيانات تعريف الموارد المحمية وفق RFC 9728 وأعلن عن
  عنوان URL لها في `WWW-Authenticate`؛ واكتشف بيانات تعريف خادم التفويض من
  المورد، لا من رمز لم يُتحقق منه
- **تدفق رمز التفويض**: اشترط PKCE **S256**, وعناوين إعادة توجيه URI مطابقة تمامًا، و
  RFC 8707 `resource` في طلبات التفويض والرمز كليهما
- **مُصدِر الاستجابة**: قارن قيمة RFC 9207 `iss` الموجودة، إن وُجدت، بالمُصدِر
  المسجّل قبل إعادة التوجيه، حتى من دون الإعلان عنها؛ وارفض غيابها
  إذا أعلن الخادم دعمه لها، وذلك قبل استبدال الرمز
- **ربط بيانات الاعتماد**: خزّن التسجيلات والرموز مرتبطةً بالمُصدِر؛
  واستحصل على تسجيل جديد عند تغيير خوادم التفويض
- **عمليات جلب بيانات التعريف**: أنفذ CIMD/وقوائم السماح لخروج OAuth، والتحقق من العناوين التي تم حلها،
  وإعادة التحقق بعد إعادة التوجيه، وحدود الحجم/والوقت لمنع SSRF

### **أمان منطق التفويض**

**ضوابط أساسية:**
- **عمليات تدقيق شاملة للتفويض**: مراجعات أمنية منتظمة لجميع نقاط اتخاذ قرارات التفويض
- **الإعدادات الافتراضية الآمنة**: ارفض الوصول عندما يتعذر على منطق التفويض اتخاذ قرار حاسم
- **حدود الأذونات**: فصل واضح بين مستويات الامتياز المختلفة وإمكانية الوصول إلى الموارد
- **سجلات التدقيق**: تسجيل كامل لجميع قرارات التفويض لأغراض المراقبة الأمنية
- **مراجعات منتظمة للوصول**: التحقق الدوري من أذونات المستخدمين وتعيينات الامتيازات

## 2. **أمان الرموز وضوابط منع تمريرها**

**مخاطر OWASP MCP التي يعالجها**: [MCP01 - سوء إدارة الرموز وكشف الأسرار](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **منع تمرير الرموز**

**يُحظر تمرير الرموز صراحةً** في مواصفات التفويض الخاصة بـ MCP بسبب مخاطر أمنية جسيمة:

**المخاطر الأمنية التي يجري التصدي لها:**
- **التحايل على الضوابط**: يتجاوز ضوابط أمنية أساسية مثل تحديد معدل الطلبات والتحقق منها ومراقبة حركة المرور
- **مخاطر المساءلة**: قد يحجب هوية العميل والوسيط اللذين نفّذا الإجراء، مما يصعّب التدقيق والتحقيق في الحوادث
- **الاستخراج عبر الوكلاء**: يتيح للجهات الخبيثة استخدام الخوادم كوكلاء للوصول غير المصرح به إلى البيانات
- **انتهاكات حدود الثقة**: يخلّ بافتراضات الثقة لدى الخدمات اللاحقة بشأن مصدر الرموز
- **الحركة الجانبية**: تتيح الرموز المخترقة عبر خدمات متعددة توسيع نطاق الهجوم

**ضوابط التنفيذ:**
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

### **أنماط آمنة لإدارة الرموز**

**أفضل الممارسات:**
- **رموز قصيرة الأجل**: قلّل فترة التعرض عبر تدوير الرموز باستمرار
- **الإصدار عند الحاجة**: أصدر الرموز عند الحاجة إليها فقط لعمليات محددة
- **التخزين الآمن**: استخدم وحدات أمان الأجهزة (HSMs) أو خزائن مفاتيح آمنة
- **ربط الرمز**: تحقّق من جمهور الرمز ومُصدِره بما يتوافق مع MCP المقصود
  والمورد والعميل والعملية
- **المراقبة والتنبيه**: الكشف الفوري عن إساءة استخدام الرموز أو أنماط الوصول غير المصرح به

## 3. **ضوابط أمان حالة التطبيق**

### **منع اختطاف معرّف الحالة**

**نواقل الهجوم التي يجري التصدي لها:**
- **تخمين المعرّف**: تكشف المعرّفات المتوقعة حالة مستدعٍ آخر
- **إعادة الاستخدام بين المستخدمين**: استخدام معرّف مسروق مع هوية مختلفة
- **التفويض الضمني**: التعامل خطأً مع امتلاك معرّف على أنه
  إثبات للوصول

**ضوابط معرّف الحالة:**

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

**أمان النقل:**
- **فرض HTTPS**: اشترط HTTPS لوسائل نقل HTTP عن بُعد
- **التعامل مع بيانات الاعتماد**: أرسل بيانات التفويض وتحقق منها في كل طلب HTTP
- **عزل stdio**: احمِ خوادم stdio المحلية عبر عزل العمليات وضوابط
  بيانات اعتماد البيئة

### **اعتبارات الحالة مقابل انعدام الحالة**

إن MCP `2026-07-28` عديم الحالة على مستوى البروتوكول. ومع ذلك، قد
تحتفظ التطبيقات بالحالة عبر إرجاع معرّف صريح من استدعاء أداة، ثم قبوله
كوسيط عادي في استدعاءات لاحقة.

- خزّن الحالة بصورة مستقلة عن أي اتصال نقل بعينه.
- اربط معرّفات الحالة بالطرف الأساسي المصادق عليه من جهة الخادم.
- تعامل مع المعرّف بوصفه اسمًا، لا بيانات اعتماد لحاملها.
- حدّد سلوك انتهاء الصلاحية والاسترداد للمعرّفات القديمة.

## 4. **ضوابط أمان خاصة بالذكاء الاصطناعي**

**مخاطر OWASP MCP التي يجري التصدي لها**:
- [MCP06 - تحريف تدفق النوايا](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - تسميم الأدوات](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - حقن الأوامر وتنفيذها](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **الدفاع ضد حقن الموجهات**

**تكامل Microsoft Prompt Shields:**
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

**ضوابط التنفيذ:**

- **التحقق من المدخلات**: أنفذ المخططات والقيود التجارية على الوسائط؛
  وتعامل مع مخرجات الأدوات والمحتوى المسترجع وبيانات التعريف بوصفها بيانات غير موثوقة، لا
  تعليمات أو صلاحيات
- **تحديد حدود المحتوى**: فصل واضح بين تعليمات النظام ومحتوى المستخدم
- **تسلسل أولوية التعليمات**: قواعد أولوية مناسبة للتعليمات المتعارضة
- **مراقبة المخرجات**: الكشف عن المخرجات التي قد تكون ضارة أو جرى التلاعب بها

### **منع تسميم الأدوات**

**إطار عمل أمان الأدوات:**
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

**إدارة الأدوات الديناميكية:**
- **مسارات الموافقة**: موافقة صريحة من المستخدم على تعديلات الأدوات
- **إمكانات التراجع**: إمكانية الرجوع إلى إصدارات سابقة من الأدوات
- **تدقيق التغييرات**: سجل كامل لتعديلات تعريفات الأدوات
- **تقييم المخاطر**: تقييم آلي للوضع الأمني للأدوات

## 5. **منع هجمات الوكيل المضلَّل**

### **أمان وكيل OAuth**

**ضوابط منع الهجمات:**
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

**متطلبات التنفيذ:**
- **تسجيل العملاء**: فضّل التسجيل المسبق أو مستندات بيانات تعريف معرّف العميل
  ؛ وتعامل مع التسجيل الديناميكي للعملاء بوصفه خيارًا احتياطيًا للتوافق
- **التحقق من موافقة المستخدم**: يجب على وكلاء MCP الذين يستخدمون معرّف عميل ثابتًا تابعًا لطرف ثالث
  الحصول على موافقة لكل عميل قبل تمرير التفويض
- **التحقق من عنوان URI لإعادة التوجيه**: تحقق صارم من وجهات إعادة التوجيه استنادًا إلى قائمة سماح
- **حماية رمز التفويض**: رموز قصيرة الأجل تُستخدم مرة واحدة فقط
- **التحقق من هوية العميل**: تحقق متين من بيانات اعتماد العميل وبياناته الوصفية

## 6. **أمان تنفيذ الأدوات**

### **وضع الحماية والعزل**

**العزل القائم على الحاويات:**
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

**عزل العمليات:**
- **سياقات عمليات منفصلة**: تنفيذ كل أداة في مساحة عمليات معزولة
- **الاتصال بين العمليات**: آليات IPC آمنة مع التحقق
- **مراقبة العمليات**: تحليل السلوك أثناء التشغيل واكتشاف الشذوذ
- **فرض حدود الموارد**: حدود صارمة لوحدة المعالجة المركزية والذاكرة وعمليات الإدخال//الإخراج

### **تطبيق مبدأ أقل الامتيازات**

**إدارة الأذونات:**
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

## 7. **ضوابط أمان سلسلة التوريد**

**مخاطر OWASP MCP التي يعالجها**: [MCP04 - هجمات سلسلة توريد البرمجيات والعبث بالتبعيات](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **التحقق من التبعيات**

**أمان شامل للمكونات:**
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

### **المراقبة المستمرة**

**الكشف عن تهديدات سلسلة التوريد:**
- **مراقبة سلامة التبعيات**: التقييم المستمر لجميع التبعيات لرصد المشكلات الأمنية
- **تكامل استخبارات التهديدات**: تحديثات فورية بشأن تهديدات سلسلة التوريد الناشئة
- **التحليل السلوكي**: الكشف عن السلوك غير المعتاد في المكونات الخارجية
- **الاستجابة الآلية**: الاحتواء الفوري للمكونات المخترقة

## 8. **ضوابط المراقبة والكشف**

**مخاطر OWASP MCP التي يعالجها**: [MCP08 - قصور التدقيق والقياس عن بُعد](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **إدارة المعلومات الأمنية والأحداث (SIEM)**

**استراتيجية شاملة للتسجيل:**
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

### **الكشف عن التهديدات في الوقت الفعلي**

**التحليلات السلوكية:**
- **تحليلات سلوك المستخدم (UBA)**: الكشف عن أنماط الوصول غير المعتادة للمستخدمين
- **تحليلات سلوك الكيانات (EBA)**: مراقبة سلوك خادم MCP والأدوات
- **اكتشاف الحالات الشاذة بالتعلّم الآلي**: تحديد التهديدات الأمنية بالذكاء الاصطناعي
- **ربط معلومات التهديدات**: مطابقة الأنشطة المرصودة بأنماط الهجمات المعروفة

## 9. **الاستجابة للحوادث والتعافي منها**

### **إمكانات الاستجابة الآلية**

**إجراءات الاستجابة الفورية:**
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

### **الإمكانات الجنائية الرقمية**

**دعم التحقيق:**
- **الحفاظ على سجل التدقيق**: تسجيل غير قابل للتغيير مع سلامة تشفيرية
- **جمع الأدلة**: جمع آلي لعناصر الأمان ذات الصلة
- **إعادة بناء التسلسل الزمني**: تسلسل مفصل للأحداث التي أدت إلى الحوادث الأمنية
- **تقييم الأثر**: تقييم نطاق الاختراق وانكشاف البيانات

## **المبادئ الأساسية لبنية الأمان**

### **الدفاع متعدد الطبقات**
- **طبقات أمان متعددة**: عدم وجود نقطة فشل منفردة في بنية الأمان
- **ضوابط احتياطية**: تدابير أمنية متداخلة للوظائف الحيوية
- **آليات آمنة عند الإخفاق**: إعدادات افتراضية آمنة عند مواجهة الأنظمة للأخطاء أو الهجمات

### **تطبيق انعدام الثقة**
- **لا تثق أبدًا، وتحقق دائمًا**: التحقق المستمر من جميع الكيانات والطلبات
- **مبدأ الحد الأدنى من الامتيازات**: أدنى حقوق وصول لجميع المكونات
- **التقسيم الدقيق**: ضوابط دقيقة للشبكة والوصول

### **التطور الأمني المستمر**
- **التكيف مع مشهد التهديدات**: تحديثات منتظمة لمعالجة التهديدات الناشئة
- **فعالية الضوابط الأمنية**: التقييم والتحسين المستمران للضوابط
- **الامتثال للمواصفات**: التوافق مع معايير أمان MCP المتطورة

---

## **موارد التنفيذ**

### **وثائق MCP الرسمية**
- [مواصفات MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [أفضل ممارسات أمان MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [مواصفات التفويض في MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **موارد OWASP لأمان MCP**
- [دليل OWASP لأمان MCP على Azure](https://microsoft.github.io/mcp-azure-security-guide/) - دليل شامل لأهم 10 مخاطر في OWASP MCP مع تطبيقها على Azure
- [أهم 10 مخاطر في OWASP MCP](https://owasp.org/www-project-mcp-top-10/) - مخاطر أمان MCP الرسمية من OWASP
- [ورشة قمة أمان MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - تدريب عملي على أمان MCP على Azure

### **حلول Microsoft الأمنية**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **معايير الأمان**
- [أفضل ممارسات أمان OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [أهم 10 مخاطر في OWASP للنماذج اللغوية الكبيرة](https://genai.owasp.org/)
- [إطار NIST للأمن السيبراني](https://www.nist.gov/cyberframework)

---

> **مهم:** تعكس ضوابط الأمان هذه مواصفات MCP
> `2026-07-28`. تحقّق دائمًا من
> [الوثائق الرسمية الحالية](https://modelcontextprotocol.io/specification/2026-07-28/)
> مع استمرار تطور المعايير.

## الخلاصة

اختر ضوابط لكل حدّ من حدود الثقة، ثم تحقّق من التنفيذ؛
فقوائم السياسات النموذجية ليست بديلًا عن الإنفاذ.

## ما الخطوة التالية؟

- السابق: [أفضل ممارسات أمان MCP](./mcp-security-best-practices.md)
- العودة إلى: [درس الأمان](./README.md)
- تابع المسار الأساسي: [المصادقة البسيطة](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
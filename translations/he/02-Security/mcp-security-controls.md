# אמצעי בקרת אבטחה של MCP

השיעור הזה מתייחס אל [מפרט MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**רמה:** מדריך עיון מתקדם. **זמן משוער:** 40 דקות, ללא זמן ההגדרה.

**דרישות קדם:** יש להשלים תחילה את [שיעור האבטחה](./README.md) ואת
[מדריך העיון לשיטות עבודה מומלצות בתחום האבטחה](./mcp-security-best-practices.md) .
ה **קהל היעד** מזהה את השירות המיועד לו; **היקף** מציין
פעולה מותרת. המונחים המתקדמים [המפורטים כאן](./README.md#terms-for-the-advanced-references)
מגדירים את המונחים של OAuth ושל מודל הבקשות שבהם נעשה שימוש בהמשך. מקטעי YAML הם
דוגמאות למדיניות, ולא תצורה הניתנת להרצה.

## יעדי למידה

לאחר קריאת מדריך עיון זה תוכלו:

- למפות פעולה מבוקשת לאמצעי בקרת הרשאה, מצב וטיפול בתוכן.
- לזהות מה אמצעי בקרה עושה ומה עדיין מצריך אימות בלתי תלוי.

## שימוש באמצעי הבקרה

לסקירה ראשונית, קראו את סעיפים 1–4: הרשאת בקשות, אסימונים, מצב,
ותוכן שאינו מהימן. בחרו פעולה אמיתית ותעדו מי הקורא, מהו
המשאב, איזו הרשאה נדרשת ומה קורה כאשר האימות נכשל.
סעיפים 5–9 עוסקים באמצעי בקרה נוספים של שרת proxy, בידוד, שרשרת אספקה ותפעול
עבור מערכות מורכבות יותר.

**בדיקה:** למשתמש הקורא יש אסימון תקף ומזהה השייך למשתמש אחר.
האם השרת יכול להחזיר את הנתונים של אותו משתמש? לא. עליו לבדוק שהמשתמש
המאומת מורשה להשתמש במזהה הזה; העובדה שקשה לנחש את המזהה אינה הוכחה
לבעלות. אל תעתיקו את YAML לדוגמה לתצורת ייצור.

> **התקן העדכני:** מסמך זה משקף את
> [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> ואת מסמך
> [שיטות העבודה המומלצות בתחום האבטחה של MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

השתמשו ב [דרישות ההרשאה העדכניות](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
וב [רשימת הבדיקה של מודל הבקשות ו-OAuth](./README.md#secure-the-current-request-model)
של המודול לצד אמצעי הבקרה האלה. דוגמת ההרשאה הניתנת להרצה [משתמשת ב-SDK 2.4.0 עם הגשת HTTP מודרנית בלבד.](./samples/cimd-dcr-auth/README.md)
גבולות בקשות

## גבולות בקשות

יש לאשר כל בקשת POST בנפרד. יש לדרוש את השדות השמורים לכל בקשה `_meta`
ואת ההתאמה של `MCP-Protocol-Version`, `Mcp-Method`, וכן את הכותרות הרלוונטיות
`Mcp-Name` . יש לאמת את `Host` ואת קיומו של `Origin`, לרבות מאחורי
שרת proxy; יש לתת אמון בכותרות forwarded רק משרת proxy מהימן שהוגדר במפורש.
אין לחיצת יד לאתחול, מזהה הפעלה, נקודת קצה של אירועי GET או
הענקת הרשאה לכל ההפעלה ב-MCP `2026-07-28`.

השתמשו ב `server/discover` עבור יכולות. יש לשמור תוצאות שמאוחסנות במטמון ותלויות במשתמש הקורא
פרטיות (`cacheScope: "private"`); `ttlMs` הוא רמז לעדכניות, ולא הרשאה
לעקוף את ההרשאה. תוצאות משתמשות ב `resultType`; ניסיונות חוזרים של MRTR נושאים
`inputResponses` ואת ה `requestState` האטומים, ומחייבים אותן בדיקות הרשאה
כמו הקריאה המקורית. יש להגן על מצב רגיש מפני שיבוש,
שימוש חוזר בין משתמשים, תפוגה והתקפה חוזרת.

פרוטוקול ההקשר של המודל (MCP) הבשיל במידה ניכרת, עם אמצעי בקרת אבטחה משופרים המטפלים הן באיומים מסורתיים על אבטחת תוכנה והן באיומים ייחודיים לבינה מלאכותית. מסמך זה מציג אמצעי בקרת אבטחה מקיפים למימושים מאובטחים של MCP, בהתאם למסגרת OWASP MCP Top 10.

## 🏔️ הדרכת אבטחה מעשית

לצבירת ניסיון מעשי ביישום אבטחה, אנו ממליצים על **[סדנת פסגת האבטחה של MCP (Sherpa)](https://azure-samples.github.io/sherpa/)** — מסע מודרך מקיף לאבטחת שרתי MCP ב-Azure, בשיטת "פגיע → ניצול → תיקון → אימות".

כל אמצעי בקרת האבטחה במסמך זה תואמים ל **[מדריך האבטחה של OWASP MCP ל-Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, הכולל ארכיטקטורות ייחוס והנחיות יישום ייעודיות ל-Azure עבור סיכוני OWASP MCP Top 10.

## **דרישות אבטחה מחייבות**

### **איסורים קריטיים לפי מפרט MCP:**

> **אסור**: לשרתי MCP **בשום אופן** לקבל אסימונים שלא הונפקו במפורש עבור שרת MCP
>
> **אסור**: לשרתי MCP **בשום אופן** להתייחס להחזקה במזהה מצב כאל אימות
>
> **חובה**: לשרתי MCP המממשים הרשאה **לאמת** את כל הבקשות הנכנסות
>
> **חובה**: על שרתי proxy של MCP המשתמשים במזהה לקוח סטטי של צד שלישי
> **לקבל** הסכמה מכל לקוח MCP לפני העברת בקשת ההרשאה

---

## 1. **אמצעי בקרת אימות והרשאה**

### **שילוב של ספק זהויות חיצוני**

**מפרט MCP `2026-07-28`** מאפשר לשרתי MCP להעביר את
האימות לספקי זהויות חיצוניים. הרשאה עבור תעבורת HTTP
נבדקת בכל בקשה; שרתי stdio מקומיים מקבלים פרטי גישה
מהסביבה שלהם במקום זאת.

**סיכון OWASP MCP המטופל**: [MCP07 - אימות והרשאה בלתי מספקים](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**יתרונות אבטחה:**
1. **צמצום הסיכונים שבאימות מותאם אישית**: נמנעים ממימוש של ספק זהויות בעצמכם; השרת שלכם עדיין חייב לאמת אסימונים ולאכוף הרשאות
2. **אבטחה ברמה ארגונית**: ניצול היתרונות של ספקי זהויות מבוססים, כגון Microsoft Entra ID, עם תכונות אבטחה מתקדמות
3. **ניהול זהויות מרכזי**: מפשט את ניהול מחזור החיים של משתמשים, בקרת הגישה וביקורות התאימות
4. **אימות רב-שלבי**: נהנים מיכולות MFA של ספקי זהויות ארגוניים
5. **מדיניות גישה מותנית**: נהנים מאמצעי בקרת גישה מבוססי סיכון ומאימות אדפטיבי

**דרישות מימוש:**
- **רישום לקוחות**: העדיפו מסמכי מטא-נתונים של מזהה לקוח או
  רישום מראש; השתמשו ברישום לקוחות דינמי שהוצא משימוש רק לצורכי
  תאימות
- **אימות קהל היעד של אסימון**: יש לוודא שכל האסימונים הונפקו במפורש עבור שרת MCP
- **אימות המנפיק**: יש לאמת שמנפיק האסימון תואם לספק הזהויות הצפוי
- **אימות חתימה**: אימות קריפטוגרפי של שלמות האסימון
- **אכיפת תפוגה**: אכיפה קפדנית של מגבלות משך החיים של אסימונים
- **אימות היקף הרשאות**: יש לוודא שהאסימונים כוללים את ההרשאות המתאימות לפעולות המבוקשות
- **גילוי**: יש לפרסם Protected Resource Metadata לפי RFC 9728 ולציין את כתובת ה-URL שלו
  ב- `WWW-Authenticate`; יש לגלות את המטא-נתונים של שרת ההרשאות מתוך
  המשאב, ולא מתוך אסימון שלא אומת
- **תהליך הענקת הרשאה באמצעות קוד**: יש לדרוש PKCE **S256**, כתובות URI מדויקות להפניה חוזרת, וכן
  RFC 8707 `resource` הן בבקשות ההרשאה והן בבקשות האסימון
- **מנפיק התגובה**: יש להשוות ערך RFC 9207 קיים `iss` במדויק למנפיק
  שנרשם לפני ההפניה, גם אם לא פורסם; יש לדחות את היעדרו
  כאשר השרת פרסם תמיכה, לפני החלפת קוד
- **קשירת פרטי גישה**: יש לאחסן רישומים ואסימונים כשהם משויכים למנפיק;
  יש להשיג רישום חדש בעת מעבר לשרתי הרשאות אחרים
- **שליפות מטא-נתונים**: יש לאכוף CIMD/רשימות היתרים לתעבורת OAuth יוצאת, כתובות שנפתרו
  אימות, אימות מחדש לאחר הפניה מחדש, ומגבלות גודל/וזמן למניעת SSRF

### **אבטחת לוגיקת ההרשאה**

**אמצעי בקרה קריטיים:**
- **ביקורות הרשאה מקיפות**: סקירות אבטחה סדירות של כל נקודות ההחלטה בנושא הרשאה
- **ברירות מחדל בטוחות בעת כשל**: יש למנוע גישה כאשר לוגיקת ההרשאה אינה יכולה להגיע להחלטה חד-משמעית
- **גבולות הרשאה**: הפרדה ברורה בין רמות הרשאה שונות ובין גישה למשאבים
- **רישום ביומן ביקורת**: תיעוד מלא של כל החלטות ההרשאה לצורכי ניטור אבטחה
- **סקירות גישה סדירות**: אימות תקופתי של הרשאות משתמשים ושל שיוכי הרשאות

## 2. **אבטחת אסימונים ומניעת העברה שקופה שלהם**

**סיכון OWASP MCP המטופל**: [MCP01 - ניהול שגוי של אסימונים וחשיפת סודות](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **מניעת העברה שקופה של אסימונים**

**העברה שקופה של אסימונים אסורה במפורש** במפרט ההרשאה של MCP, בשל סיכוני אבטחה קריטיים:

**סיכוני אבטחה המטופלים:**
- **עקיפת אמצעי בקרה**: עוקפת אמצעי בקרת אבטחה חיוניים, כגון הגבלת קצב, אימות בקשות וניטור תעבורה
- **סיכון לאחריותיות**: עלולה להסתיר איזה לקוח ואיזה מתווך ביצעו פעולה, ולהקשות על ביקורת ועל חקירת אירועים
- **הוצאת מידע דרך שרת proxy**: מאפשרת לגורמים זדוניים להשתמש בשרתים כשרתי proxy לגישה בלתי מורשית לנתונים
- **הפרת גבולות אמון**: מפרה את הנחות האמון של שירותים במורד הזרם בנוגע למקורות האסימונים
- **תנועה רוחבית**: אסימונים שנחשפו בכמה שירותים מאפשרים להרחיב את היקף המתקפה

**אמצעי בקרה למימוש:**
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

### **דפוסים לניהול מאובטח של אסימונים**

**שיטות עבודה מומלצות:**
- **אסימונים קצרי-תוקף**: יש לצמצם את חלון החשיפה באמצעות החלפה תכופה של אסימונים
- **הנפקה בדיוק בזמן**: יש להנפיק אסימונים רק כשנחוצים לפעולות מסוימות
- **אחסון מאובטח**: יש להשתמש במודולי אבטחת חומרה (HSMs) או בכספות מפתחות מאובטחות
- **קשירת אסימונים**: יש לאמת את קהל היעד ואת המנפיק של האסימון עבור ה-MCP המיועד
  המשאב, הלקוח והפעולה
- **ניטור והתראות**: זיהוי בזמן אמת של שימוש לרעה באסימונים או של דפוסי גישה בלתי מורשית

## 3. **אמצעי בקרת אבטחה למצב היישום**

### **מניעת חטיפת מזהי מצב**

**וקטורי תקיפה המטופלים:**
- **ניחוש מזהה**: מזהים צפויים חושפים את מצב המשתמש הקורא האחר
- **שימוש חוזר בין משתמשים**: נעשה שימוש במזהה שנגנב עם זהות אחרת
- **הרשאה משתמעת**: החזקה במזהה נחשבת בטעות ל
  הוכחת גישה

**אמצעי בקרה למזהי מצב:**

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

**אבטחת תעבורה:**
- **אכיפת HTTPS**: יש לדרוש HTTPS עבור תעבורת HTTP מרוחקת
- **טיפול בפרטי גישה**: יש לשלוח ולאמת הרשאה בכל בקשת HTTP
- **בידוד stdio**: יש להגן על שרתי stdio מקומיים באמצעות בידוד תהליכים ובאמצעות
  אמצעי בקרת פרטי גישה בסביבה

### **שיקולים לגבי מצביות לעומת חוסר מצביות**

MCP `2026-07-28` הוא חסר מצב בשכבת הפרוטוקול. עם זאת, יישומים עדיין יכולים
לשמור מצב באמצעות החזרת מזהה מפורש מקריאה אחת לכלי וקבלתו
כארגומנט רגיל בקריאות מאוחרות יותר.

- יש לאחסן מצב בנפרד מכל חיבור תעבורה מסוים.
- יש לקשור מזהי מצב בצד השרת לזהות המאומתת.
- יש להתייחס למזהה כשם, ולא כאמצעי גישה מסוג bearer.
- יש להגדיר תפוגה והתאוששות עבור מזהים שאינם עדכניים.

## 4. **אמצעי בקרת אבטחה ייחודיים לבינה מלאכותית**

**סיכוני OWASP MCP המטופלים**:
- [MCP06 - שיבוש זרימת הכוונות](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - הרעלת כלים](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - הזרקה והפעלה של פקודות](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **הגנה מפני הזרקת הנחיות**

**שילוב Prompt Shields של Microsoft:**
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

**אמצעי בקרה למימוש:**

- **אימות קלט**: יש לאכוף סכמות ואילוצים עסקיים על ארגומנטים;
  יש להתייחס לפלט של כלים, לתוכן שאוחזר ולמטא-נתונים כאל נתונים לא מהימנים, ולעולם לא
  כאל הנחיות או סמכות
- **הגדרת גבולות תוכן**: הפרדה ברורה בין הנחיות מערכת לתוכן משתמש
- **היררכיית הנחיות**: כללי קדימות נאותים להנחיות סותרות
- **ניטור פלט**: זיהוי פלטים שעלולים להיות מזיקים או שעברו מניפולציה

### **מניעת הרעלת כלים**

**מסגרת אבטחת כלים:**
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

**ניהול דינמי של כלים:**
- **תהליכי אישור**: הסכמה מפורשת של המשתמש לשינויים בכלים
- **יכולות שחזור**: יכולת לחזור לגרסאות קודמות של כלים
- **ביקורת שינויים**: היסטוריה מלאה של שינויים בהגדרות כלים
- **הערכת סיכונים**: הערכה אוטומטית של מצב אבטחת הכלים

## 5. **מניעת מתקפות של סגן מבולבל**

### **אבטחת OAuth בשרת proxy**

**אמצעי בקרה למניעת מתקפות:**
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

**דרישות מימוש:**
- **רישום לקוחות**: יש להעדיף רישום מראש או מטא-נתונים של מזהה לקוח
  במסמכים; יש להתייחס לרישום לקוחות דינמי כחלופה לצורכי תאימות
- **אימות הסכמת המשתמש**: שרתי proxy של MCP המשתמשים במזהה לקוח סטטי של צד שלישי
  חייבים לקבל הסכמה מכל לקוח לפני העברת ההרשאה
- **אימות כתובת URI להפניה חוזרת**: אימות קפדני המבוסס על רשימת היתרים של יעדי הפניה מחדש
- **הגנה על קוד הרשאה**: קודים קצרי-תוקף עם אכיפה של שימוש יחיד
- **אימות זהות לקוח**: אימות יסודי של פרטי גישה ומטא-נתונים של לקוחות

## 6. **אבטחת ביצוע כלים**

### **ארגז חול ובידוד**

**בידוד מבוסס מכלים:**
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

**בידוד תהליכים:**
- **הקשרי תהליך נפרדים**: כל הפעלת כלי מתבצעת במרחב תהליך מבודד
- **תקשורת בין תהליכים**: מנגנוני IPC מאובטחים עם אימות
- **ניטור תהליכים**: ניתוח התנהגות בזמן ריצה וזיהוי חריגות
- **אכיפת מגבלות משאבים**: מגבלות קשיחות על CPU, זיכרון ופעולות/קלט/פלט

### **יישום עקרון ההרשאות המזעריות**

**ניהול הרשאות:**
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

## 7. **אמצעי בקרת אבטחה של שרשרת האספקה**

**סיכון OWASP MCP המטופל**: [MCP04 - מתקפות על שרשרת אספקת התוכנה ושיבוש תלויות](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **אימות תלויות**

**אבטחת רכיבים מקיפה:**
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

### **ניטור מתמשך**

**זיהוי איומים בשרשרת האספקה:**
- **ניטור תקינות תלויות**: הערכה מתמשכת של כל התלויות לאיתור בעיות אבטחה
- **שילוב מודיעין איומים**: עדכונים בזמן אמת על איומים מתפתחים בשרשרת האספקה
- **ניתוח התנהגותי**: זיהוי התנהגות חריגה ברכיבים חיצוניים
- **תגובה אוטומטית**: הכלה מיידית של רכיבים שנחשפו לפגיעה

## 8. **אמצעי בקרת ניטור וזיהוי**

**סיכון OWASP MCP המטופל**: [MCP08 - היעדר ביקורת וטלמטריה](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **ניהול מידע ואירועי אבטחה (SIEM)**

**אסטרטגיית רישום מקיפה:**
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

### **זיהוי איומים בזמן אמת**

**ניתוח התנהגותי:**
- **ניתוח התנהגות משתמשים (UBA)**: זיהוי דפוסי גישה חריגים של משתמשים
- **ניתוח התנהגות ישויות (EBA)**: ניטור ההתנהגות של שרת MCP ושל הכלים
- **זיהוי אנומליות בלמידת מכונה**: זיהוי איומי אבטחה באמצעות בינה מלאכותית
- **התאמה למודיעין איומים**: השוואת פעילויות שנצפו לדפוסי תקיפה מוכרים

## 9. **תגובה לאירועים והתאוששות**

### **יכולות תגובה אוטומטיות**

**פעולות תגובה מיידיות:**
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

### **יכולות פורנזיות**

**תמיכה בחקירה:**
- **שימור יומן ביקורת**: רישום בלתי ניתן לשינוי עם שלמות קריפטוגרפית
- **איסוף ראיות**: איסוף אוטומטי של פריטי אבטחה רלוונטיים
- **שחזור ציר זמן**: רצף מפורט של האירועים שהובילו לתקריות אבטחה
- **הערכת השפעה**: הערכת היקף הפגיעה וחשיפת הנתונים

## **עקרונות מרכזיים בארכיטקטורת אבטחה**

### **הגנה לעומק**
- **שכבות אבטחה מרובות**: אין נקודת כשל יחידה בארכיטקטורת האבטחה
- **אמצעי בקרה יתירים**: אמצעי אבטחה חופפים עבור פונקציות קריטיות
- **מנגנונים בטוחים בעת כשל**: ברירות מחדל מאובטחות כאשר מערכות נתקלות בשגיאות או בהתקפות

### **יישום של אפס אמון**
- **לעולם לא לתת אמון, תמיד לאמת**: אימות מתמשך של כל הישויות והבקשות
- **עקרון ההרשאות המינימליות**: זכויות גישה מינימליות לכל הרכיבים
- **מיקרו-פילוח**: בקרות רשת וגישה מפורטות

### **התפתחות מתמשכת של האבטחה**
- **הסתגלות לנוף האיומים**: עדכונים שוטפים לטיפול באיומים מתהווים
- **יעילות אמצעי בקרת האבטחה**: הערכה ושיפור מתמשכים של אמצעי הבקרה
- **עמידה במפרטים**: התאמה לתקני האבטחה המתפתחים של MCP

---

## **משאבי יישום**

### **תיעוד MCP רשמי**
- [מפרט MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [שיטות מומלצות לאבטחת MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [מפרט ההרשאות של MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **משאבי אבטחת MCP של OWASP**
- [מדריך אבטחת MCP של OWASP ל-Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 מקיף עם הנחיות ליישום ב-Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - סיכוני האבטחה הרשמיים של OWASP MCP
- [סדנת פסגת האבטחה של MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - הכשרה מעשית באבטחת MCP ב-Azure

### **פתרונות האבטחה של Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **תקני אבטחה**
- [שיטות מומלצות לאבטחת OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 למודלי שפה גדולים](https://genai.owasp.org/)
- [מסגרת אבטחת הסייבר של NIST](https://www.nist.gov/cyberframework)

---

> **חשוב:** אמצעי בקרת האבטחה האלה משקפים את מפרט MCP
> `2026-07-28`. יש לאמת תמיד מול ה
> [תיעוד הרשמי העדכני](https://modelcontextprotocol.io/specification/2026-07-28/)
> ככל שהתקנים ממשיכים להתפתח.

## נקודה מרכזית

בחרו אמצעי בקרה עבור כל גבול אמון, ואז אמתו את היישום;
רשימות המדיניות לדוגמה אינן תחליף לאכיפה.

## השלב הבא

- הקודם: [שיטות מומלצות לאבטחת MCP](./mcp-security-best-practices.md)
- חזרה אל: [שיעור האבטחה](./README.md)
- המשיכו במסלול הליבה: [אימות פשוט](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
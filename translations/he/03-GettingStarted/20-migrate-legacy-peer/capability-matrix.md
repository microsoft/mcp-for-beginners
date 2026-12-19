# מטריצת יכולות: מה מוכיחה כל שפה

השיעור הזה מתמקד ב- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

בדף הזה מוצג אילו `2026-07-28` התנהגויות של MCP הקורס הזה מוכיח בכל
שפה, וכיצד. כל תא הוא אחד מאלה:

- **נבדק**: בדיקה ב-CI לדוגמה מפעילה את ההתנהגות ונכשלת מהסיבה
  הנכונה. התא מציין את הבדיקה.
- **לא נתמך כצפוי**: ה-SDK המקובע אינו מציע את התכונה. זוהי
  מגבלה ידועה, לא כישלון.
- **לא נבנה**: בקורס אין דוגמה לצמד הזה. התא מציין את
  הסיבה.
- **לא מאומת**: יש דוגמה או קטע קוד, אך אין בדיקה במאגר הזה
  שמפעילה את ההתנהגות. התא מציין את הסיבה.

Go היא עמודת ייחוס בלבד. אין בקורס מסלול Go, לכן אף תא של Go אינו
מוערך. ראו את [הערות הייחוס ל-Go ול-Ruby](cards/reference-go-ruby.md).

נבדק לאחרונה ב-2026-12-05 מול הגרסאות המקובעות ב- [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 עם מתאם Node 2.1.2, C# 2.4.1, Java
2.2.0, ו-Rust `rmcp` 3.12.1. כל התאים המסומנים "נבדק" עברו בהרצת CI מקומית לדוגמה
ב-2026-12-04 וב-2026-12-05.

> [!IMPORTANT]
> המטריצה הזו אינה מבטיחה שכל תא יכוסה. ל-API המודרני של Java 2.2.0 אין תמיכה ב-Tasks
> לשתי נקודות קצה מתארחות של Foundry אין אישור לגרסת פרוטוקול, ול-
> קורס אין מודול Go. יש לקבוע מחדש את קו הבסיס של הדף הזה רק מול גרסת MCP יציבה ומתויגת
> .

## פרוטוקול ליבה

| התנהגות | Python | TypeScript | C# | Java | Rust | Go (ייחוס) |
| --- | --- | --- | --- | --- | --- | --- |
| תמליל משותף של תשעה שלבים בפרוטוקול: גילוי, `_meta`, `-32022`, `tools/list` כשהבקשה המודרנית הראשונה, זהות אופציונלית | נבדק: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) מול `solution/python` | נבדק: `npm test` מריץ `test_transcript.py` מול `solution/typescript` | נבדק: `test_transcript.py` מול `solution/dotnet` | נבדק: `test_transcript.py` מול `solution/java` | נבדק: `test_transcript.py` מול `solution/rust` | ייחוס בלבד |
| כינויים חסרי מצב הקשורים למבצע הקריאה בין העתקים (M1) | נבדק: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | נבדק: אותו סקריפט דרך `npm test` | נבדק: אותו סקריפט מול `solution/dotnet` | נבדק: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | נבדק: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | ייחוס בלבד |
| בדיקת גרסה לכל בקשה ב-stdio (M2) | נבדק: `17 test_protocol.py` | נבדק, עם פתרון עוקף המסומן בתווית: SDK 2.4.0 `serveStdio` בודק רק את הבקשה הראשונה. ראו את [כרטיס TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | נבדק: `17 test_protocol.py` | נבדק: `17 test_protocol.py` | נבדק: `17 test_protocol.py` | ייחוס בלבד |
| לקוח ה-SDK מקבע את הגרסה (`ProtocolVersion`, פלט מובנה שניתן להגדיר בו null ותוכן עם הערות) | נבדק: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | נבדק: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | נבדק: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | לא מאומת: כרטיס Java מציג את הלקוח המודרני, אך יש בדיקות רק לשרת וללקוח ה-URL | נבדק: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | ייחוס בלבד |
| חזרה למצב תאימות מול עמית ישן, הגנה מפני הורדת גרסה שקטה, הבחנה בין לא נתמך לבין נכשל (שיעור 3.20) | נבדק: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py), 25 בדיקות, כולל בדיקות ראיות מרוחקות מתוארכות | נבדק: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` מקרים, כולל שגיאת הרשאה שאינה גורמת לעולם להורדת גרסה וקלט שגוי `structuredContent` | נבדק: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`, 7 בדיקות; ה-SDK חוזר למצב חלופי במקרה של שגיאת בדיקת `-32010` stdio, ולכן מעטפת המעבדה דוחה אותו | נבדק: [`solution/java`](solution/java/README.md), 19 בדיקות JUnit ל-API המודרני של SDK 2.2.0; אין חזרה אוטומטית למצב חלופי, לכן הורדת הגרסה היא בחירה מפורשת ולקוח מחמיר נכשל באופן גלוי | נבדק: [`solution/rust`](solution/rust/README.md), 13 `cargo test` מקרים; `Discover` דוחה `-32010`, `Auto` חוזר למצב חלופי | ייחוס בלבד |
| התאמה לתקן של Upstream, `0.2.0-alpha.12` ב- `c37eec8` | נבדקו 32 תרחישי לקוח נדרשים של ה-SDK ובקרות שליליות לשני התפקידים ב- [`conformance.yml`](../../../../.github/workflows/conformance.yml). מערך הבדיקות לייחוס עובר 37/תרחישי שרת נדרשים ללא קו בסיס; הדבר אינו מאשר את שרת הסל המוסמך, שבו עדיין יש 29 בדיקות המסומנות `not implemented in lesson scope`. [תשתית בדיקה מדומה אחת של לקוח היא במפורש מדור קודם](../../.github/conformance/README.md#sdk-client-and-negative-client) | לא נבנה: שפה מוסמכת אחת בלבד, לפי התכנון | לא נבנה: שפה מוסמכת אחת בלבד, לפי התכנון | לא נבנה: שפה מוסמכת אחת בלבד, לפי התכנון | לא נבנה: שפה מוסמכת אחת בלבד, לפי התכנון | ייחוס בלבד |

## דפוסי אינטראקציה

| התנהגות | Python | TypeScript | C# | Java | Rust | Go (ייחוס) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`, מזהה בקשה חדש, מצב אטום ומקושר (M7) | נבדק: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | נבדק: `npm test` מריץ `18 test_protocol.py` | נבדק: `18 test_protocol.py` מול `solution/dotnet` | לא נבנה: דוגמת Java 3.18 היא לקוח במצב URL בלבד | לא נבנה: אין דוגמת Rust 3.18; [כרטיס Rust](cards/rust.md) מציין את סוגי התגובה שמודעים ל-MRTR | ייחוס בלבד |
| לא ידוע `resultType` נדחה; היעדרו מציין השלמה רק עבור עמיתים מוקדמים יותר (M8) | נבדק: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | לא נבנה | לא נבנה | נבדק: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) משכתב אחד `resultType` | לא נבנה | ייחוס בלבד |
| בקשת מידע במצב URL: יעד מדויק, הסכמה, ללא שליפה מראש, ניסיון חוזר לקבלת התוצאה (m11) | נבדק: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | לא נבנה | לא נבנה | נבדק (תאימות לקוח): `UrlClientTest` ו- `parity_check.py` | לא נבנה | ייחוס בלבד |
| `subscriptions/listen`: אישור, סינון, הרשמה מחדש, ללא הפעלה חוזרת; התקדמות בזרם הקריאה (M4, M9) | נבדק: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | לא נבנה: ההנחיה מבקשת TS או Python | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| מטמון פרטי בין הקשרי הרשאה; `listChanged` מתבטל פעם אחת (m5) | נבדק: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | נבדק: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |

## הרחבות

| התנהגות | Python | TypeScript | C# | Java | Rust | Go (ייחוס) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (יציב) עם חלופת טקסט | לא נבנה | נבדק: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| Tasks (בטא): הצטרפות מרצון, תשאול, `tasks/update`, ביטול, קישור למבצע הקריאה, הפעלה מחדש (M6) | נבדק: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | לא נבנה | נבדק: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) עם `ModelContextProtocol.Extensions.Tasks` | לא נתמך כצפוי: ל-API המודרני של Java SDK 2.2.0 אין Tasks | לא נבנה | ייחוס בלבד |
| ניהול משא ומתן על הרחבה, עם ההרחבה ובלעדיה (m1) | נבדק: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | לא נבנה | נבדק: `SelfTest.cs` | לא נתמך כצפוי: אין בדיקה של הרחבה ב-Java | לא נבנה | ייחוס בלבד |
| אירועים (בטא) אופציונלי | נבדק: `test_events.py` | לא נבנה | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| הרשאה בניהול ארגוני ואישורי לקוח (יציב) | נבדק: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | נבדק: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), חוזה הליבה בלבד | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |

## תעבורה, שער והרשאה

| התנהגות | Python | TypeScript | C# | Java | Rust | Go (ייחוס) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` יתאימו לגוף; `400` עם `-32020` (m4) | נבדק: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | נבדק: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| כותרות מוקרנות אינן מעניקות הרשאה; שלילת היקף והרשאת שלב נוסף | נבדק: `test_gateway.py` | נבדק: `gateway.test.ts` | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| הקשר עקיבה של W3C לאורך המעבר (m2) | נבדק: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | נבדק: `gateway.test.ts` | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| RFC 9207 `iss` בדיקה לפני בקשת האסימון (m7) | נבדק: `test_gateway.py` בדיקות הרשאת שלב נוסף; `test_enterprise_auth.py` | נבדק: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |
| CIMD תחילה, DCR כחלופה לצורכי תאימות (D4, m8) | נבדק: `test_enterprise_auth.py` בדיקות רישום | נבדק: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | לא נבנה | לא נבנה | לא נבנה | ייחוס בלבד |

## תצפיות מרוחקות

ב- **2026-12-05 בשעה 01:47 UTC**, Python `mcp==2.3.0` צפה בנקודת הקצה הציבורית של Microsoft
Learn. ה- [לכידות מתוארכות ושחזור](remote-observations/README.md)
מבחינים בין בדיקה מודרנית שנכשלה לבין חיבור מדור קודם שנבחר במפורש.

| התנהגות מרוחקת | ראיות וסטטוס |
| --- | --- |
| יולי `server/discover` | נצפה כלא נתמך: HTTP 200 הכיל `-32601`. הלקוח המחמיר סירב להורדת גרסה; תמיכה ביולי לא הוכחה. |
| אתחול מדור קודם והצגת קטלוג | נצפה: חיבור נפרד ניהל משא ומתן על **2025-06-18** והציג שלושה כלים ציבוריים. לא הופעל שום כלי. |
| הרשאה, מינויים, הרחבות והפעלת כלים | לא מאומת: מטא-נתונים בלבד; היכולות שהוכרזו לא הופעלו. |
| נקודות קצה מתארחות של Foundry Toolbox | לא מאומת: לא נעשה שימוש בנקודת קצה של פרויקט או בפרטי גישה. [3.16](../16-foundry-toolbox/README.md) ו- [ארגז הכלים Foundry 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) שומרים על ההסתייגויות שלהם; הלקוחות שלהם משתמשים בנתונים מקומיים ב-CI. |
| Inspector, ‏VS Code וסביבות מארחות אינטראקטיביות אחרות | לא אומת בתצפית הזו: היא משתמשת בלקוח ה-SDK של Python, ולא בסביבות המארחות האלה. |

הבדיקות המקומיות `RemoteObservationTests` בודקות את הלכידות האלה בלי להתחבר אל
Microsoft Learn, לרבות טענה שלילית שאינה מוכיחה את חודש יולי
תמיכה. נקודת קצה מתארחת יכולה להשתנות ללא תלות ב-SDK שלה או בתצלומי
מצב אלה; אל תהפוך תצפית לערובה של הפרוטוקול.

## כיצד לעדכן את הדף הזה

1. הוסף תא או שנה אותו רק אם יש בדיקה ש-CI של הדוגמה מריץ, או אם צוינה
   סיבה לכך שלא אומתה.
2. תעד את התאריך ואת גרסאות ה-SDK שקיבעת ובדקת.
3. אם SDK מוסיף תכונה ש **צפוי שלא תהיה נתמכת**, שנה את התא
   רק לאחר שבדיקה מצליחה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
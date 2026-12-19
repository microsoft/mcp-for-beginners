# תדריך על פערי ייצור: דוח יישום

השיעור הזה מכוון אל [מפרט MCP מ־2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**תאריך הדוח:** 2026-12-05.
**תדריך:** „MCP למתחילים: היכן הקורס הנוכחי אינו מגיע לייצור”,
נבדק `063e064` מול הגרסה היציבה 2026-07-28.
**בסיס הענף:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**היקף:** מקורות באנגלית במודולים 00–12, מסמכי הבסיס ו־CI. שום קובץ תחת
`translations/` או `translated_images/` לא נערך.

> [!NOTE]
> דוח זה מחליף את הצהרות הפערים הפתוחים ב־
> [מלאי ההגירה מ־2026-07-28](mcp-2026-07-28-migration.md) במקומות שבהם השניים
> אינם מסכימים. המלאי נשמר ללא שינוי כהיסטוריית ביקורת מתוארכת.

## כיצד לקרוא את התוצאות

**שער הלקוח/והשרת החסר מומש כעת.** התאמת התוכנית
ב־5 בדצמבר גילתה שהשער המקורי בדק שרתים בלבד. המעקב
מוסיף את כל 32 התרחישים הנדרשים של לקוח במעלה הזרם, וכן לקוח שלילי, עם
ראיות שנשמרו. כל 36 שורות המטריצה תקינות לפי קריטריוני/המתקן
המפורטים להלן, אך אין בכך אישור למוכנות לייצור. חמש תקלות קנוניות
בשרת תוקנו; **29 עדיין מסומנות במפורש כלא
ממומשות במסגרת השיעור**.

- **נבדק** פירושו שבדיקה שמורה במאגר בוחנת את ההתנהגות ועברה ב־
  סביבה המפורטת להלן.
- **נלמד** פירושו ששיעור מסביר את הכלל, אך לדוגמה בקורס אין ממשק
  בר־הרצה עבורו. הסיבה מצוינת.
- **לא מאומת** פירושו בדיקה שלא הורצה, יחד עם הסיבה לכך.
- סטטוס תקין במטריצת הפערים פירושו שהפעולה המומלצת בתדריך
  בוצעה, והמתקן או הבדיקה שלו עברו. אין בכך אישור לכל
  מימוש בקורס.

## סביבה

| כלי | גרסה בשימוש | יעד המאגר |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (לא זמין במכונת הבנייה; לא אומת מול התיקון המדויק) |
| `mcp` (ערכת הפיתוח של Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| תאימות במעלה הזרם | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ב־ `c37eec8` | ראו [נעילת התאימות](#open-decisions-and-defaults) |

כל ההרצות המקומיות בוצעו ב־Windows 11. שחזורי החבילות השתמשו במראה פנימית, ולכן
שחזור ציבורי מ־npm או מ־PyPI לא אומת.

הסביבה המקומית שלעיל נפרדת מ־
[הרצות GitHub Actions שנצפו](#observed-github-actions). ה־
[תצפיות מרוחקות מתוארכות](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
השתמשו באותו לקוח Python, ללא פרטי גישה וללא קריאות לכלים.

## שחזור סעיף 10

| פקודה | תוצאה |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 בדיקות תקינות, כולל קבלה של Origin מקומי/127.0.0.1 ודחיית Origin חיצוני |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 בדיקות תקינות |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 עברו |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 עברו |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 עברו |

כל חמש הפקודות הורצו מחדש ב־5 בדצמבר לאחר השינויים בתצפיות המרוחקות.
לאחר השינוי של Origin בלולאה המקומית, בדיקות הפרוטוקול 3.17 ושתי הרצות
השרת במעלה הזרם הורצו מחדש: לשרת השיעור 29 בדיקות בסיס ידועות שנכשלות, 0 בלתי צפויות ו־0 מיושנות,
ומתקן הייחוס עובר את כל 37 התרחישים הנדרשים ללא בדיקות בסיס. חבילת ההגירה המורחבת
עברה בנפרד **25 בדיקות,
21 תתי־בדיקות**; וחמש בדיקות התצפית שלה משתמשות בלולאה המקומית בלבד או במסגרות נתונים קפואות.

בדיקת המוכנות של HTTP ב־3.18 כבר אינה מסתיימת בפסק זמן בהרצה ראשונה קרה. התיקון
נמצא ב־ [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ולא הוחלש שום תנאי בדיקה.

### CI לדוגמה וחבילות בדיקה לפי שפה

מריץ הדוגמאות הוא [`samples_ci.py`](../../../.github/scripts/samples_ci.py), ומופעל
באמצעות [`samples.json`](../../../.github/samples.json). בדיקות היחידה שלו עוברות (55 תקינות,
כולל בחירה בחבילת בדיקות ההגירה הלא־מקוונת כאשר תיעוד מרוחק משתנה).
אלה תוצאות לפי חבילת בדיקות, לא שיעור הצלחה של הקורס כולו.

| מערכת אקולוגית | תוצאה | לא הורץ, ומדוע |
| --- | --- | --- |
| npm (TypeScript) | עבר | אין |
| pip (Python) | עבר | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` לא אומת (נדרש מארח AI Toolkit). פקודת חבילת הבדיקות של מודול 05 עוברת (33 עברו), אבל התקנת CI לא אומתה משום שהמראה מפגרת `openai==3.61.0`, אחרי נעילת Dependabot במעלה הזרם |
| NuGet (.NET) | עבר | אין |
| Maven (Java) | עבר | אין |
| Cargo (Rust) | עבר | `03-llm-client` וגם `06-http-streaming` שרת HTTP דורש מהדר C עבור `ring`/`aws-lc-sys`; לא אומת במכונה זו |
| תאימות במעלה הזרם | הרצות מקומיות בהמשך: 32 התרחישים הנדרשים של לקוח עוברים (402 בדיקות); 37 התרחישים הנדרשים של שרת המתקן עוברים; שני אמצעי הבקרה השליליים נכשלים בדיוק כמצופה; לשרת הקנוני 29 כשלים ידועים, 0 בלתי צפויים ו־0 מיושנים | הרצות GitHub Actions קודמות ב־ `def2bac38` כיסו שרתים בלבד ו־34 כשלים קנוניים; הן אינן מעידות על המעקב |

פקודת `pytest` חשופה בתוך `05-AdvancedTopics` שימשה בעבר לאיסוף תיקיות המעבדה
באופן רקורסיבי, כאשר `client.py` ו־ `server.py` שמות מתנגשים.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) מגבילה זאת כעת
לחבילת הבדיקות של המודול, בהתאם לפקודת CI. למעבדות יש
`unittest` פקודות משלהן.

### GitHub Actions שנצפו

הרצת [התאימות](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
הסתיימה בהצלחה ב־ **2026-12-05 בשעה 01:58:02 UTC** עבור
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. ביומנים מופיעים:

- שרת קנוני: 34 כשלים ידועים שנקבעו כבסיס, 0 בלתי צפויים, 0 מיושנים.
- שרת מתקן: לא נכשלו בדיקות נדרשות.
- מתקן שלילי: יציאה 1 בדיוק בשלוש בדיקות הגרסה הצפויות.

הרצת [CI לדוגמה](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
לאותה גרסה הסתיימה בהצלחה ב־ **2026-12-05 בשעה 02:08:12 UTC**:
כל **58 המשימות** הצליחו (בחירה ועוד 57 משימות לדוגמה). זה כולל את
בדיקות האימות של TypeScript, מנהלי ההתקנים של התקשורת, Python/חוזי .NET ו־/חבילות הבדיקות של Rust.
תהליך העבודה רץ על `ubuntu-24.04`; חמש משימות השפה של שיעור 3.20, לרבות
בדיקות התצפית המרוחקות החדשות הלא־מקוונות, עברו. אלה תוצאות של משימות בתהליך העבודה,
ולא שיעור המעבר של מקרי הבדיקה בקורס כולו.

הרצות אלה מחליפות את הראיות הקודמות ב־ `da9ffd081`, לרבות ההסתייגות הקודמת של הדוח בדבר
אימות Linux שטרם בוצע. הן מעידות רק על הגרסה שצוינה;
לא משימה שממתינה בתור ולא הצלחה של גרסה קודמת מאשרות ביצוע של commit חדש יותר.

### מעקב תאימות, 5 בדצמבר

שער [הלקוח החדש](../.github/conformance/README.md#sdk-client-and-negative-client)
אינו כולל בדיקות בסיס לכשלים. כל 32 התרחישים הנדרשים עוברים, לרבות מקרי
שלילה של מנפיק, העלאת היקף הרשאות, מטא־נתונים, שיקוף כותרות ו־MRTR.
שבעה תרחישים אינפורמטיביים נוספים אינם נתמכים במפורש על ידי מנהל ההתקן הזה,
וכשליהם במעלה הזרם נשמרים בנפרד.

לקוח המטא־נתונים החסרים נכשל רק ב־
`request-metadata:sep-2575-client-populates-meta`. שבע בדיקות של המריץ מכסות
תוצאות חסרות, הצלחות בלתי צפויות וכשלים שגויים. שתי בדיקות מול שער אמיתי
מכסות את זרם המנויים שתוקן ואת מטא־נתוני הזהות. כל חמש
הפקודות של §10 שומרות על מספרי המעבר המתועדים שלהן לאחר השינויים.

מספר הכשלים בבסיס הקנוני ירד מ־34 ל־29 לאחר תיקון תגובות listen שנאגרו
במאגר, הוספת מטא־נתוני גרסה של replica, ואישור Origins בלולאה המקומית בלבד
במימושי HTTP של השפות ב־3.17.
כל רשומה שנותרה מסומנת כ־ `not implemented in lesson scope`;
דוגמת הסל עם שני הכלים אינה חושפת את יכולות מתקן הבדיקות במעלה הזרם האלה.
בנפרד, מתקן הייחוס המלא עובר את כל 37 תרחישי השרת הנדרשים
ללא בדיקות בסיס. תוצאת המתקן אינה מאשרת את דוגמת השיעור.

ה־ `json-schema-ref-no-deref` המדומה של הלקוח הנעול דורש מחזור חיים ישן יותר שנבחר במפורש.
המעבר שלו מוכיח טיפול בטוח `$ref` ולא תמיכה בתעבורת הרשת של יולי
. מנהל ההתקן מתעד את החריגה לצד ראיות התעבורה האחרות שלו.

## מטריצת פערים מעודכנת

בכל שורה נשמר הניסוח של התדריך עבור התחום. מספרי השורות בתדריך מתייחסים
ל־commit שנבדק.

| תחום במפרט | קודם | כעת | ראיות | יתרה או חסם |
| --- | --- | --- | --- | --- |
| מעטפת בקשה מודרנית ושגיאות גרסה | תקין | תקין | מעטפה עם הערות ב־ [שרת ראשון](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) בדיקות `-32022` עם `supported`/`requested` | אין |
| האם הלקוח חייב לגלות קודם? | שגוי | תקין | [המפקח](../03-GettingStarted/13-mcp-inspector/README.md) כעת אומר „הלקוח הזה מבצע גילוי תחילה” ומציג שתי בקשות ראשונות תקינות; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) שולח `tools/list` כבקשה המודרנית הראשונה בחמש שפות | אין |
| שדות זהות לעומת אימות | לא עקבי | תקין | [אבטחה](../02-Security/README.md) ו־ [מושגי יסוד](../01-CoreConcepts/README.md) מסכימים: זהות היא המלצת SHOULD ונוהג מקובל בדוגמאות. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | אין |
| תאימות stdio וחלופה | שטחי | תקין | עמיתים קפואים ב־ [שיעור 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 בדיקות, כולל אמצעי הגנה לתצפיות מרוחקות) וכן מימושים ב־TypeScript וב־C#, ב־Rust וב־Java. שגיאות הרשאה נשמרות בנפרד מחלופה | תצפיות מרוחקות אינן מאשרות תמיכה מתארחת בגרסת יולי |
| ללא הפעלות; מזהים שמונפקים על ידי השרת | תקין | תקין | הניסוח „כרטיס תביעה” ב־ [3.17](../03-GettingStarted/17-stateless-core/README.md); המזהה של משתמש A נדחה אצל משתמש B ב־ [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | אין |
| כותרות HTTP נדרשות ובקשת GET מיושנת | תקין | תקין | מקרי כותרות שליליים נעשה בהם שימוש חוזר ב־ [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), לרבות `test_tools_list_without_mcp_name_passes` | אין |
| שיקוף פרמטרים מותאמים אישית ומדיניות שער | שטחי | תקין | [מעבדת השער](../05-AdvancedTopics/mcp-gateway-policy/README.md): הערות לא סודיות `region`, תקינות/והערות לא תקינות, אי־התאמה בגוף; Python (44 בדיקות) ו־ [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | מדיניות APIM האופציונלית אינה מיושמת בשער פעיל (לא אומת; אין משאבים בתשלום) |
| תגובת SSE שנשמטה, ניסיונות חוזרים | שטחי | תקין | בדיקות תגובה שנשמטה בשער (מזהה בקשה חדש אינו חוזר על הכתיבה); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [עקבות בזמן אמת](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | עקבות בזמן אמת משתמשים בתעבורות בזיכרון |
| מנויים לעומת התראות על בקשות | שטחי | תקין | [שיעור 3.19](../03-GettingStarted/19-subscriptions/README.md): אישור, מסנן, מזהה מנוי, ניתוק והתחברות מחדש, `test_graceful_close_then_relisten_and_refetch`; [מקליט תעבורה](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python בלבד |
| שדות מטמון וסדר כלים יציב | תקין | תקין | בדיקות 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | אין |
| מטמון פרטי, עימוד, כלכלת מטמון של הנחיות | שטחי | תקין | [מעבדת המטמון](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: קר,/חם,/ספירות פקיעה, סמנים נפרדים, החלפת משתמש, אחת `listChanged` ביטול תוקף, MRTR לעולם אינו נשמר במטמון, יציבות הקידומת של ההנחיה נמדדת בנפרד); [מימוש ב־TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | יציבות הקידומת של ההנחיה נמדדת בבתים, לא בפגיעות במטמון של הספק |
| שגיאות משאבים ושגיאות שמורות | תקין | תקין | מדריך עזר מהיר לשגיאות ב- [מדריך 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) מכסה את `-32021`, שרתים ישנים `-32002` ואת הטווח השמור | ללא |
| שיטות שהוסרו ו-Logging שהוצא משימוש | תקין | תקין | הערה על רמות היומן בכרטיס העזר; `ping` ו- `logging/setLevel` החזרה `404` עם `-32601` ב- [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ללא |
| העברת עקבות דרך קפיצת MCP | חלקי | תקין | W3C `traceparent`/`tracestate`/`baggage` בדיקות אימות בשער; עקבות מתואמות בין שני תהליכים ב- [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | לא מופעל עורף לייצוא |
| MRTR ו- `resultType` | תקין | תקין | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) דוחה ערך לא מוכר ומגביל את המשמעות של "היעדר פירושו שלם" לעמיתים ישנים יותר | ללא |
| הפעלת בירור במצב URL | חלקי | תקין | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): יעד מדויק, הסכמה, ללא אחזור מראש, ללא סוד במסגרות, ניסיון חוזר לקבלת התוצאה, ללא `elicitation/complete`; שקילות ב-Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | לא מופעל דפדפן; היעד הוא סביבת בדיקה מקומית |
| Roots/דגימה כמושגי תאימות | תקין | תקין | [3.14](../03-GettingStarted/14-sampling/README.md) שומר על כתובת ה-URL וההפניה שלו; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) מציג תחילה ארגומנטים מפורשים; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) הוא "קריאה ישירה למודל" | ללא |
| משא ומתן כללי על הרחבות | חלקי | תקין | אותה בקשה עם ההרחבה ובלעדיה ב- [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) וב- [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); חלופת אי-התמיכה של EMA | ללא |
| מדיניות הפצת הרחבות | מיושן | תקין | ניסיוני, בטא ויציב, ותמיכת חבילה לעומת תמיכת פרוטוקול לעומת תמיכת מארח, ב- [מדריך 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ללא |
| משימות אסינכרוניות | חלקי | תקין | [מעבדת Tasks](../05-AdvancedTopics/mcp-tasks/README.md): הצטרפות מרצון, משימה מיידית לעומת משימה, הפעלה מחדש, תשאול במרווחי זמן אקראיים, `tasks/update`, תוצאה סופית, כוונת ביטול, מתקשר שגוי; Python (21 בדיקות) ו-C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | מפרט Tasks מוצמד לגרסה `ext-tasks@cc9aaac`; אין מעבדת Tasks ב-TypeScript או ב-Rust |
| אפליקציות MCP | תקין | תקין | השוואה למארח ללא ממשק משתמש ב- [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ללא |
| אימות ארגוני מנוהל והרחבת M2M | חסר | תקין | [בחירה ארגונית](../05-AdvancedTopics/mcp-enterprise-auth/README.md): שבעה תמלילי HTTP, Python (33 בדיקות) ו-TypeScript (13); שלושה קהלים נפרדים, דחיית קהל יעד שגוי וחלופת אי-תמיכה | מנפיקים מקומיים בלבד: Entra ו-Okta אמיתיים, הצהרות SAML ו- `server/discover` של סביבת הבדיקה אינם מאומתים |
| Skills, Server Cards, Events | חסר | תקין | [דף השוואה](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) עם שלב ותאריך; בחירה מוגבלת אחת ב- [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 בדיקות); בדיקות כרטיסים ומיומנויות ב- [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | הבדיקות של Skills מתבצעות בצד המארח בלבד |
| OAuth, מטא-נתונים של משאבים, CIMD/DCR | תקין | תקין | סדר הרישום מצוין ב- [אבטחה](../02-Security/README.md); בדיקת החלופה של DCR נשמרת | ללא |
| בדיקות ערבוב של RFC 9207 | תקין | תקין | השיעור מקשר למקרה של `flow.test.ts` ומציין את שלושת המנפיקים | ללא |
| היקפים והעלאת רמת האימות | חלקי | תקין | איחוד היקפים, ניסיונות חוזרים מוגבלים, סירוב משאיר את הגישה הקיימת: בדיקות העלאת רמת האימות בשער | אין תהליך דפדפן של PKCE (לא מאומת) |
| אסימוני רענון וגילוי מנפיק מבוסס נתיב | חלקי | תקין | סדר גילוי מנפיק מבוסס נתיב ואסימון רענון שנדחה בבדיקות הארגוניות; אף אחד מהם אינו מרחיב את הגישה | ללא |
| העברת אסימונים, נציג-משנה, SSRF, גניבת handle | תקין | תקין | "חטיפת handle של מצב" עבור נקודות קצה מודרניות ב- [אבטחה](../02-Security/README.md) | ללא |
| הרעלת כלים, פלט כלים מוזרק, שרשרת אספקה | חלקי | תקין | שער לא מקוון ב- [discover-vs-trust](../06-CommunityContributions/discover-vs-trust/README.md): תיאור ששונה מחייב אישור מחדש, הפלט נשאר נתונים; בדיקות תכנון כלים | ללא |
| רישום/גילוי/פרסום | חלקי | תקין | מקומי `server.json` מאומת מול סכימה מוצמדת לגרסה; זהות החבילה ומרחב השמות הותאמו; אין הגשה ציבורית | ללא |
| Inspector, חוזים ורגרסיה | חלקי | תקין | [`conformance.yml`](../../../.github/workflows/conformance.yml) כולל כעת 32 תרחישי לקוח SDK נדרשים ו-37 תרחישי שרת סביבת בדיקה נדרשים, רשומות פרוטוקול שנשמרו ובקרות שליליות עם כשלים מדויקים לשני התפקידים; [תוצאות מעקב](#conformance-follow-up-december-5) | שרת קנוני שומר על 29 בדיקות המסומנות `not implemented in lesson scope`; תוצאה תקינה של סביבת הבדיקה אינה מאשרת אותו. דמה אחת של לקוח upstream מוגדרת במפורש כמדור קודם; שבעה תרחישים אינפורמטיביים אינם נתמכים על ידי מנהל ההתקן הזה. Inspector 2.17.0 נותר לא מאומת |
| התרחבות, serverless ועלות/השהיה | חלקי | תקין | [מעבדה עם שני העתקים](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): תהליכים נפרדים, מאגר משותף, העתק שהופעל מחדש, השהיה ועקבות מתואמות (7 בדיקות) | פריסת ACA היא בחירה אופציונלית, ולא הופעלה (לא מאומת; בתשלום) |
| תכנון כלים ותוצאות מובְנות | חלקי | תקין | [תכנון כלים](../08-BestPractices/tool-design/README.md) (37 בדיקות): פלטים של מערך וערך יחיד, כשל סכימה, הרכבה מוגבלת, מקומי בלבד `$ref` | בחירת כלי המודל משתמשת בתחליף דטרמיניסטי, לא במודל חי |
| סמן עימוד ריק | תקין | תקין | סמנים ריקים וסמנים שהושמטו נבדקו בנפרד ב- [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ללא |
| העברה בין שפות | לא עקבי | תקין | אחד [תמליל פרוטוקול משותף](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [כרטיסים](../../../03-GettingStarted/20-migrate-legacy-peer/cards) לכל שפה; [מטריצת יכולות](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) עם [תיעודי Learn מתוארכים](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) ובדיקת מודרניות צפויה שאינה נתמכת | Go ו-Ruby הן הערות עזר בלבד; גרסאות Foundry המתארחות נותרות לא מאומתות |
| הנחיות לתורמים ועדכניות ראיות | מיושן | תקין | [AGENTS.md](../AGENTS.md) משתמש בטווח 00–12, בשורת C# 2.4.1 ובכלל מפורש להחלפה | ללא |

## כיסוי רשימת הבדיקה הנורמטיבית

| פריט ברשימת הבדיקה | שיעור | בדיקה | תוצאה |
| --- | --- | --- | --- |
| M1 אין הפעלות; handles אינם אמצעי הרשאה | [3.17](../03-GettingStarted/17-stateless-core/README.md), [אבטחה](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (מתקשר B נדחה כשניסה להשתמש ב-handle של מתקשר A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | נבדק |
| M2 אין initialize; לכל בקשה `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [שרת ראשון](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | נבדק |
| M3 `server/discover`; כללי בדיקת stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ויציאות | נבדק |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | נבדק (Python) |
| M5 אין `ping`/`logging/setLevel`; לכל בקשה `logLevel` | [מדריך 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | נבדק |
| M6 הצטרפות מרצון ל-Tasks; קבלת/עדכון/ביטול | [מעבדת Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | נבדק |
| M7 MRTR `input_required`, מזהה חדש, מצב אטום ומוגבל | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | נבדק |
| M8 `resultType`; ערך לא מוכר נדחה; היעדר חל רק לעמיתים ישנים יותר | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | נבדק |
| M9 אין חידוש SSE; מזהה חדש; בטיחות שידור חוזר ברמת היישום | [מעבדת השער](../05-AdvancedTopics/mcp-gateway-policy/README.md), [תהליכי צד](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | נבדק |
| m1 משא ומתן על הרחבות | [מעבדת Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [בחירת בטא](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | נבדק |
| m2 מפתחות עקבות W3C ב- `_meta` | [מעבדת השער](../05-AdvancedTopics/mcp-gateway-policy/README.md), [שני העתקים](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | נבדק |
| m3 דטרמיניסטי `tools/list` סדר | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | נבדק |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; לא פרטי התחברות | [מעבדת השער](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | נבדק |
| m5 `ttlMs`/`cacheScope`; מטמונים פרטיים; TTL אינו תשאול | [מעבדת מטמון](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | נבדק |
| m6 משאב חסר `-32602`; קבלת ישן `-32002` | [מדריך 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` נבדק; קבלה של `-32002` נלמדת (אין סביבת בדיקה של שרת משאבים ישן) |
| m7 RFC 9207 `iss` | [אבטחה](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; בדיקות ארגוניות | נבדק |
| m8 DCR `application_type` | [אבטחה](../02-Security/README.md), [תמליל ארגוני 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` בדיקת DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | נבדק |
| m9 פרטי התחברות משויכים למפתח לפי מנפיק | [אבטחה](../02-Security/README.md) | `flow.test.ts`; בדיקות Python ו-TypeScript הארגוניות | נבדק |
| m10 JSON Schema 2020-12; כל ערך JSON; ללא רשת `$ref`; הרכבה מוגבלת | [עיצוב כלים](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); בדיקות סכמת פלט 3.20 | נבדק |
| m11 לא `elicitation/complete`; מצב URL לקלט רגיש | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | נבדק |
| m12 הקצאת שגיאות | [המדריך מ-2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` שער, `-32021` משימות, `-32022` 3.17 | נבדק; נלמד ״לעולם אין להפיק `-32002` או `-32042`״ |
| D1 שורשים, דגימה, יומן פרוטוקול | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | החלופות נבדקו: דחייה מפורשת של handle ב- `test_advanced.py`; לכל בקשה `logLevel` ב- [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | החלופות נבדקו; תאריך הזכאות 2027-07-28 נלמד, אך אינו הבטחה להסרה |
| D2 HTTP+SSE הישן | [המדריך מ-2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ללא מעטפת מדור קודם `404` ב- `05-AdvancedTopics/tests/conftest.py` | נבדק |
| D3 דגימה `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ללא | נלמד: אין כרגע דגימה ששולחת Sampling |
| D4 תאימות בלבד ל-DCR | [אבטחה](../02-Security/README.md) | בדיקת חלופת DCR נשמרה | נבדק |
| גבולות מספריים של PR 2710 | [המדריך מ-2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ללא | נלמד: תיקון למחולל סכמות ללא השפעה בזמן ריצה |
| מחזור חיים של SEP-2596, תהליך SEP-1850 | [המדריך מ-2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ללא | נלמד כתהליך, לא כ-RPCs |
| אסימוני רענון של SEP-2207 | [בחירה אופציונלית לארגונים](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | בדיקת אסימון הרענון נדחתה | נבדק |
| צבירת היקפים של SEP-2350 | [מעבדת שער](../05-AdvancedTopics/mcp-gateway-policy/README.md) | בדיקות העלאת רמת אימות | נבדק |
| סדר המטא-נתונים של AS ב-SEP-2351 | [בחירה אופציונלית לארגונים](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | בדיקת מנפיק הכוללת נתיב | נבדק |
| PR 2463: רשימה = קבוצה מורשית, שעשויה להיות ריקה | [המדריך מ-2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [מעבדת שמירה במטמון](../04-PracticalImplementation/caching/README.md) | החלפת מתקשר ב- `test_caching.py` | נלמד; נבדקות רשימות לכל מתקשר, אך לא רשימה מורשית ריקה |
| עימוד: סמן ריק, היקף אחד, השהיית ג׳יטר/השהיה חוזרת | [עימוד](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | נבדק |
| ביטול ומסגור HTTP | [תכונות פרוטוקול](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ריק) | נבדק |
| חיוּת של SSE, `X-Accel-Buffering: no` | [תכונות פרוטוקול](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | נבדק |
| משך חיי stdio, כיבוי, ייחודיות מזהי בקשות | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [בזמן אמת](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | בדיקות סגירת stdin; בדיקת מזהה הבקשה ב- [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | נבדק |
| אין סודות בטפסים; Roots אינם אוכפים; השלמות מוגבלות ל-100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | בדיקות סוד בתוך מסגרת ב- `test_url_mode.py` | הטפסים נבדקו; מגבלת 100 נלמדת (אף דוגמת קורס אינה מממשת השלמה) |
| SEP-2484 הוא שער SEP | [README תאימות](../.github/conformance/README.md) | ללא | נלמד |
| הרחבה: Apps (יציב) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | פרויקט מארח Apps קיים | נלמד בהשוואה למארח ללא ממשק משתמש |
| הרחבה: EMA, פרטי כניסה של לקוח (יציב) | [בחירה אופציונלית לארגונים](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | נבדק (מנפיקים מקומיים) |
| הרחבה: Tasks (בטא) | [מעבדת Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` הוא מזהה המשימה; ביטול אינו השלמה | נבדק |
| הרחבה: Skills, כרטיסי שרת, אירועים (בטא) | [דף השוואה](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | נבדק (בחירה אופציונלית) |
| הרחבה: Experimental | [דף השוואה](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ללא | נלמד: לקבע גרסאות, בחירות אופציונליות בלבד |

## סיכום השינויים

| סעיף קצר | פריט | מה השתנה | קבצים | בדיקות | תוצאה |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | פער 1: שמירה פרטית במטמון | לקוח מטמון עם שני בעלי זהות; ביטול `listChanged` מטמון; MRTR לעולם אינו נשמר במטמון | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | עבר |
| §1, §6.2 | פער 2: האזנה והתאוששות | שיעור 3.19 עם שני זרמים שנלכדו, האזנה מחדש ומפתח פעולה | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | עבר |
| §1, §6.3 | פער 3: Tasks עמידים | מעבדת Tasks ב-Python וב-C# (חבילת Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | עבר |
| §1, §6.5 | פער 4: שער | `x-mcp-header` שיקוף, מדיניות מאומתת, העלאת רמת אימות ועקבות W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | עבר |
| §1, §6.7 | פער 5: שער הגירה | שיעור 3.20 עם עמיתים מקובעים בחמש שפות | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | עבר |
| §2 | כרטיסי הגירה של SDK | כרטיסים של TypeScript, Python, C#, Rust ו-Java; Go/הערת ייחוס ל-Ruby; הערות על רמות וכלים | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | חבילות הבדיקות של שיעור 3.20 | עבר |
| §2, §4 | C# 2.4.1 | הגרסאות המקובעות הועברו מ-2.4.0 לאחר הרצות רגרסיה; נוספה חבילת Tasks | `.csproj` קבצים במודולים 03–05 | חבילות בדיקה של NuGet | עבר |
| §3 | שורות מטריצת הפערים | כל 36 השורות מסומנות כעת OK, עם הערות שנותרו | ראו [מטריצת הפערים](#updated-gap-matrix) | כמפורט | עבר |
| §4 | בדיקת מוכנות 3.18 | הבדיקה ממתינה לתגובה אמיתית; שום קביעה לא הוחלשה | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | הרצת §10 | עבר |
| §4 | התאמה בין Java ל-Rust | Java 3.17 בלבד עם Core/נתוני בדיקה של 3.18 והעברת עמית ישן ל-Java 3.20; Rust 3.17 עם בחירת Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | חבילות בדיקה של Maven ו-Cargo | עבר |
| §4 | הסתייגויות לגבי שירותים מתארחים | בדפי Foundry מצוין שגרסת נקודת הקצה המתארחת אינה מאומתת | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ללא (טקסט) | הושלם |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | תוויות הניווט הישנות הוסרו, כתובות ה-URL נשמרו; משפטי מחזור החיים נוסחו מחדש | קובצי README של השיעורים | ללא (טקסט) | הושלם |
| §5 | זמן אמת ותהליכי צד | ״שאל שוב מאוחר יותר״, ״ספר לי כשהדבר משתנה״, ״ספר לי מה מצבו״ — זה לצד זה, עקבת כשל אחת לכל אחד | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | עבר |
| §6.4 | הסכמה למצב URL | מצב טופס לעומת מצב URL, יעד מדויק, הסכמה, ללא אחזור מראש, ניסיון חוזר לקבלת תוצאה | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | עבר |
| §6.6 | Discover אינו אמון | Registry, כרטיסי שרת, `server/discover` ו- `tools/list` הושוו; מקומי `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | עבר |
| §6.8 | בחירה אופציונלית לארגונים | האצלת משתמש, M2M, EMA ID-JAG, שלושה קהלי יעד, חלופה | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | עבר |
| §6.9 | שני העתקים | תהליכים נפרדים, מאגר משותף, העתק ממוחזר, השהיה ועקבות | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | עבר; ACA לא מאומת |
| §3 | עיצוב כלים | תוצאות מובְנות ובטיחות סכמות | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | עבר |
| §3 | הרחבות בטא | השוואה המסומנת לפי שלבים ובחירה אופציונלית אחת של Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | עבר |
| §3, §7 | שער תאימות | חבילות בדיקה מקובעות של לקוח ושל שרת; בקרות שליליות; הזרמה/זהות/תיקון מקור בשרת הקנוני | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [שער](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 תרחישי לקוח, 37 תרחישי שרת נתוני בדיקה, שתי הבקרות השליליות ובדיקות רגרסיה של השער | בדיקות נתוני הבדיקה עוברות ללא בעיות; דוגמת השיעור שומרת על 29 בדיקות בסיס שהוגדרו במפורש |
| §7 מאוחר יותר | תצפיות מרוחקות מתוארכות | נלכדו בדיקת גילוי מיולי שסורבה וחיבור מדור קודם שנבחר באופן בלתי תלוי, אשר ניהל משא ומתן על 2025-06-18; ללא פרטי אימות או קריאות לכלים | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | חמש `RemoteObservationTests` בין 25 הבדיקות של חבילת ההגירה; עמיתים מקומיים ומסגרות שנשמרו בלבד | עבר; אין טענה לתמיכה מרוחקת ביולי |
| §8 | כיסוי | כל פריט ברשימת הבדיקה מופה | ראו [כיסוי](#coverage-of-the-normative-checklist) | כמפורט | הושלם |
| §0.7 | הנחיות לתורמים | היקף 00–12, טבלת SDK מתוארכת, כלל קדימות | [AGENTS.md](../AGENTS.md), [יומן שינויים](../changelog.md) | ללא (טקסט) | הושלם |
| §10 | תיקון אוסף | ללא מעטפת `pytest` במודול 05 מריץ רק את חבילת הבדיקות של המודול | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 עברו | עבר |

## הגדרות השלמה של מפת הדרכים

| שלב | הגדרה של השלמה | סטטוס |
| --- | --- | --- |
| כעת | אין במסלול הלומד טענה ללחיצת יד אוניברסלית או לקריאה ראשונה | הושלם: שיעורי Inspector והלקוח נוסחו מחדש; תמליל משותף שולח `tools/list` ראשון |
| כעת | בדיקת המטמון נכשלת אם מפתחות משותפים בין בעלי זהות | הושלם: `test_caching.py` בדיקות חלוקה למחיצות והחלפת מתקשר |
| כעת | CI מציין את הגרסה, הגרסה המתוקנת והתרחיש המדויקים במקור; נתון בדיקה שלילי גורם לכשל של המשימה | הושלם: `conformance.yml` מקבע גרסה, גרסה מתוקנת וקבוצת דרישות; `broken_server.py` נכשל `sep-2575`. [ראיות מ-GitHub Actions](#observed-github-actions) בגרסה המצוינת |
| כעת | הערכת תיקון ‎.NET | הושלם: נבדקה גרסה 2.4.1 וההצמדות עודכנו |
| הבא | נלכדו שני זרמים נפרדים | הושלם: מקליט תעבורה בגרסה 3.19 |
| הבא | משימה שורדת הפעלה מחדש של לקוח; Tasks אינם בשימוש ללא הסכמה מפורשת | הושלם: `test_tasks.py` |
| הבא | כותרת/עקביות גוף ההודעה ואימות הזהות | הושלם: בדיקות Gateway |
| הבא | אין בדיקה שזקוקה לפרטי גישה של סביבת הייצור | רק מנפיקים מקומיים, עמיתי loopback ונתונים קפואים |
| מאוחר יותר | מטריצת יכולות עם ראיות או סיבה לסטטוס UNVERIFIED עבור כל תא | הושלם: [מטריצת יכולות](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| מאוחר יותר | תצפיות מרוחקות מתוארכות | הושלם עבור נקודת הקצה הציבורית של Learn: [מסגרות המתוארכות ב-UTC ושחזור](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) מפרידים בין בדיקת יולי הצפויה שאינה נתמכת לבין קטלוג מ-2025-06-18. Foundry ומארחים אינטראקטיביים נותרו UNVERIFIED |
| מאוחר יותר | בדיקה מחדש של הרחבות Beta ושל יעד מרץ 2027 לאחר הפרסום | נדחה עד שתהיה גרסה יציבה מתויגת, כנדרש בתדריך |

### אימות מחדש של קבלת המימוש

שער בדיקת העשן של השרת בשלב Now לא כלל את כל ההמלצה שבסעיף 3. ההמשך
מספק לקוח SDK מודע לתרחישים, את כל 32 תרחישי הלקוח הנדרשים,
משימת CI נפרדת ללקוח ותוצאות שנשמרות. מגבלות התאימות
[מגבלות התאימות](../.github/conformance/README.md#read-the-results-with-care)
עדיין מפרידות בין כיסוי מלא של מערך הבדיקות לבין שרת סל הבדיקות הקנוני, וכן בין
תרחישים אינפורמטיביים שאינם נתמכים לבין כשלים נדרשים.

רשומות מימוש שהיו פתוחות קודם לכן הותאמו ל-commits שלהן
ולראיות הביצוע. מעקב התרגום אינו נכלל לבקשת המשתמש
משום שתרגומים נוצרים באופן אוטומטי.

## החלטות פתוחות וברירות מחדל

על המתחזקים לאשר את ברירות המחדל האלה.

1. **שער התאימות ההדדית הנדרש:** Python ו-TypeScript. יעד התאימות הקנוני
   הוא שרת Python של שיעור 3.17.
2. **הרחבות מובטחות:** Apps (יציבה) ו-Tasks (Beta). כל השאר הם
   בחירה רשות.
3. **פריסה בתשלום בענן:** בחירה רשות, לא תוצאה הנכללת בהערכה.
4. **אין התחייבות לכל תא:** מגבלות ההרחבות של Java, שתי ההסתייגויות לגבי שירותים מתארחים
   והיעדר מודול Go מצוינים במטריצת היכולות.
5. **הצמדת גרסת התאימות:** בתדריך צוינה v0.1.16, שקדמה לדרישות יולי
   הדרישות. השער מצמיד לגרסה `0.2.0-alpha.12` ב־ `c37eec8` הכוללת את
   `--requirements 2026-07-28`. יש להחליף אותה במהדורה היציבה הראשונה ש
   כוללת את דרישות יולי.

### הערות למתחזקים

- TypeScript, C# ו-Rust `Auto` חוזרים ל- `initialize` לאחר
  `-32010`של stdio. המעבדות מגינות מפני הנסיגה הזאת; ההגנה הזו היא תרגול, לא כלל ב
  מפרט. עדיין לא נפתח דיווח על בעיה במעלה הזרם.
- שרתי npm proxy פנימיים מופיעים בכתובות ה-URL של חלק מקובצי `resolved` הנעילה.
- דוגמאות Aspire ו-Foundry עדיין מושכות באופן טרנזיטיבי חבילות MCP ישנות יותר.
- `openai==3.61.0` (הצמדת Dependabot במעלה הזרם) לא הייתה ב-
  מראה של מכונת הבנייה; לא ניתן היה לשחזר מקומית את התקנת ה-CI של מודול 05.
- כללי ברירת המחדל של (‏markdownlint) אינם מציגים התאמות חדשות לכללים לעומת ה-
  commit, למעט אורך השורה (‏MD013, שנכלל כבר בקו הבסיס, ו-) ‏MD034 אחד בקובץ
  `08-BestPractices/tool-design/README.md`. כתובת הדוא״ל הגלויה הזאת נשארה בכוונה:
  `test_lesson_readme_lists_every_fixture_request` בודק שה-README
  מכיל כל בקשת fixture כלשונה.

## פריטים בסטטוס UNVERIFIED

| פריט | סיבה |
| --- | --- |
| הרצות מקומיות של Windows עם Python 3.13.17 | רק 3.13.14 הייתה זמינה מקומית; תהליך העבודה שנצפה ב-Linux מוגדר עבור 3.13.17 |
| שחזור מחבילות npm ו-PyPI ציבוריות | השחזור נעשה דרך מראה פנימית |
| תרחישים אינפורמטיביים בשער הלקוח | שבעה מקרי הרחבה שלא מומשו/לאחר ההשקה נשמרים כלא נתמכים ואינם מקבלים ציון עבור יולי. התרחישים הנדרשים נבדקים |
| ‏Inspector 2.17.0 | נדרשת הפעלת דפדפן אינטראקטיבית |
| מדיניות APIM | לא הוחלה; תצריך שער בתשלום |
| פריסה של שני העתקים ב-ACA | בחירה רשות בתשלום |
| Entra או Okta אמיתיים, ‏SAML, זרימת דפדפן PKCE | רק מנפיקים מקומיים, בהתאם לתכנון |
| דוגמאות Rust מקומיות ב-Windows שזקוקות למהדר C | אין מהדר במחשב המקומי; משימות ה-CI של הדוגמאות שלהן עברו ב-Linux במהדורה שצוינה |
| שילוב מארח AI Toolkit במודול 10 | משימת ה-CI הלא מקוונת של הדוגמה עברה; היא אינה בודקת את מארח AI Toolkit האמיתי |
| גרסאות מתארחות של Foundry ותאימות הדדית עם מארחים אינטראקטיביים | התצפית המרוחקת המתוארכת מכסה רק את נקודת הקצה הציבורית של Learn ואת לקוח ה-SDK של Python; לא נעשה שימוש בנקודת קצה של דייר, בפרטי גישה אמיתיים, ב-Inspector או ב-VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` מעמית אמיתי | החבילה משתמשת ישירות ב-SDK; אין עמית קפוא ששולח את השגיאות האלה, ולכן תעבורת stub מכסה אותן |
| מפרט Tasks מעבר ל- `ext-tasks@cc9aaac` | הרחבת Beta עשויה להשתנות |
| Tasks של TypeScript או Rust; ‏Rust 3.18; מינויים שאינם של Python | מחוץ לשפות הנדרשות בתדריך |

## המשך טיפול בתרגום

לא נכלל לבקשת המשתמש: תרגומים נוצרים באופן אוטומטי.
לא שונו קבצים מתורגמים או הגדרות תרגום.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
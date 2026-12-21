# שמירת קטלוג במטמון ב-TypeScript

> השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הגרסה הזו של [שיעור המטמון](../README.md) מגישה את אותו קטלוג באמצעות
ה-SDK של TypeScript. הבדיקות סופרות את הבקשות שמגיעות לשרת בכל
תרחיש מטבלת
[ספירת הבקשות](../README.md#count-the-requests-that-reach-the-server),
לכן השלימו תחילה את שיעור Python.

## דרישות מקדימות והגדרה

השתמשו ב-Node.js 26.14.0. בתיקייה הזו:

```powershell
npm ci
npm run build
```

החבילות המודולריות client, server ו-core נעולות לגרסה 2.4.0, ו-Zod לגרסה
4.6.7, `@types/node` לגרסה 26.0.0 ו-TypeScript לגרסה 6.0.3.

ה- `cross-spawn` override מצמיד את גרסת הקומיט של המהדורה upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, בהתאם למוסכמת המאגר
עבור התלות המתוקנת להפעלת תהליכים ב-Windows. npm מאמת את תקינות הארכיון שבקובץ הנעילה; אין צורך לעקוף את TLS.
של קובץ הנעילה; אין צורך לעקוף את TLS.

## הפעילו את

```powershell
npm run client
```

הלקוח מפעיל את השרת באמצעות stdio ומציג מה החזירה כל קריאה.
כמו בשיעור Python, מספר תגובה שחוזר מציין שהלקוח סיפק את הקריאה
מהמטמון שלו:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

הפלט בפועל מתפרש על פני שורות נוספות. כל קריאה של דוח דורשת שתי
בקשות: `input_required` סבב, ואז ניסיון חוזר שנושא את התשובה.
אף אחת מהן אינה נשמרת במטמון, ולכן המספרים מדלגים.

`npm start` מגישה את אותו קטלוג באמצעות stdio לכל לקוח MCP.

## הכרת הקבצים

| קובץ | מה הוא עושה |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | שרת הקטלוג, עם מונה `RequestLog` של כל בקשה שמגיעה אליו, ונקודת קצה בתהליך עצמו של Streamable HTTP מאחורי אסימוני bearer של fixtures. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` עבור הקשר הרשאה, `createCatalogClient()`, ו- `readWithInput()` עבור סבבי MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) ו- [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | הדגמת stdio שלמעלה. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | בדיקה אחת לכל תרחיש של ספירת בקשות. |

השרת משתמש ב- `Server` ברמה נמוכה, משום שהקטלוג שולט בעצמו ב-
העמודים. הוא מגדיר את רמז הרשימה עבור השרת כולו באמצעות `cacheHints` ומחזיר
`ttlMs` ו- `cacheScope` בכל קריאה, כמו שרת Python.

`createCatalogClient()` נועל לגרסה `2026-07-28`, מעביר `cachePartition` וגם
אופציונלי משותף `responseCacheStore`, ומכבה מילוי אוטומטי של MRTR.
החלק הבא מסביר מדוע.

## איך לקוח TypeScript שומר במטמון

לקוח TypeScript שומר במטמון כברירת מחדל, עם מאגר פנימי פרטי לכל
לקוח. הוא שונה מלקוח Python בדרכים שהבדיקות ממחישות:

| התנהגות | Python `mcp` 2.3.0 | לקוח TypeScript 2.4.0 |
| --- | --- | --- |
| רשימה ללא סמן | שומר במטמון רק את העמוד הראשון. | עובר על כל העמודים ושומר צבירה אחת במטמון תחת הרמזים של העמוד הראשון. רשימה קרה שולחת כאן שתי בקשות. |
| רשימה עם סמן, כולל `""` | תמיד מגיעה לשרת. שגיאת `-32602` גורמת לפינוי העמוד הראשון מהמטמון. | תמיד מגיעה לשרת. שגיאת `-32602` אינה מפנה דבר מהמטמון, ולכן המעבדה מעבירה את `cacheMode: 'refresh'` כדי להתחיל מחדש. |
| חלוקה פרטית למחיצות | `CacheConfig(partition=...)` | האפשרות `cachePartition` של |
| שעון | `CacheConfig(clock=...)` | `Date.now`, שנקרא בעת יצירת הלקוח. הבדיקות מדמות את `Date` הראשון. |
| שינוי ברשימה או עדכון משאב ב- `subscriptions/listen` זרם | ה-SDK מפנה את הרשומה אוטומטית. | ה-SDK מפנה את הרשומה אוטומטית. |
| תוצאה שהתקבלה באמצעות `input_required`, או ניסיון חוזר עם ערך התחלתי | לעולם אינה נשמרת במטמון. | `readResource()` שומר במטמון את התוצאה הסופית של החלפה שמולאה אוטומטית, כשהמפתח הוא ה-URI בלבד, ומגיש את הרשומה הזו לניסיון חוזר מאוחר יותר עם ערך התחלתי. |

המפרט קובע שתוצאות מניסיון חוזר שנושא `inputResponses` או
`requestState` **אסור** להישמר במטמון. הוא גם קובע שלקוחות **אסור** להגיש
תגובה שמורה במטמון לבקשה שהשיטה או הפרמטרים שלה שונים מאלה של
הבקשה שהפיקה אותה. השורה האחרונה מפרה את שני הכללים. בדיקת הקנרית
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` מוכיחה זאת: ניסיון חוזר עם ערך התחלתי `json` מקבל את הדוח השמור במטמון `csv` .

לכן לקוח המעבדה מגדיר את `inputRequired: { autoFulfill: false }`. לאחר מכן
`readResource()` דוחה תוצאה מסוג `input_required` עם
`UNSUPPORTED_RESULT_TYPE`, ומעביר כל סבב דרך `readWithInput()` , שאינו קורא את מטמון התגובות ואינו כותב אליו. אם בדיקת
`client.request()`הקנרית מתחילה להיכשל לאחר שדרוג SDK, בדקו את הערות המהדורה לפני
שתסירו את אמצעי ההגנה הזה.
שתסירו את אמצעי ההגנה הזה.

המפרט מתאר כל עמוד כתגובה שאפשר לשמור במטמון בנפרד.
הצבירה היא בחירת העיצוב של ה-SDK; היא נשארת בטוחה כאן משום שה-
שרת מחיל `cacheScope` אחד על כל עמוד, כפי שהמפרט
דורש.

## אימות

```powershell
npm test
```

צפו ל- `pass 8` ול- `fail 0`. הבדיקות מריצות את השרת בתוך התהליך באמצעות
Streamable HTTP עם `fetch`מותאם אישית, כך ששום דבר אינו מאזין ביציאה. ה-
אסימוני fixture `Bearer local-alice` ו- `Bearer local-bob` משמשים תחליף ל-
פרטי זיהוי מאומתים; הם אינם אימות אמיתי.

כבדיקת תרגול, שנו את `cachePartition()` כך שיחזיר ערך קבוע והפעילו שוב את
הבדיקות. בדיקת החלפת המתקשר נכשלת, משום שבוב מקבל את הפרופיל של אליס מהמטמון:
מהמטמון:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

שחזרו את ה-hash לפני שתמשיכו.

## מקור המידע

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` ו-
  `ClientResponseCache` בחבילה שפורסמה `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` ו- `acceptedContent()`.
- [מפרט המטמון](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  ו- [מפרט העימוד](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
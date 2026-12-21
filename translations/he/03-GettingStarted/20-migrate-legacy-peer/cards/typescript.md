# כרטיס מעבר ל-TypeScript

> השיעור הזה מכוון אל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

השתמשו בכרטיס הזה כדי להעביר שרת ולקוח MCP ב-TypeScript מגרסה v1
`@modelcontextprotocol/sdk` חבילה (2025-11-25 ומעלה) לגרסה v2.4.0
חבילות מודולריות (2026-07-28). כל שם API כאן נבדק מול
[תג v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
של קוד המקור של ה-SDK.

> [!IMPORTANT]
> שלב 5 הורץ עם Node.js 26.14.0 ו-Python 3.13.14 (2026-12-04). ה
> קטעי הקוד האחרים לא הורצו בנפרד. שמות ה-API וההתנהגות המצוטטת בהם
> מבוססים על קוד המקור המתויג ועל התיעוד המקושר בכל סעיף.

שני המדריכים הרשמיים הם:

- [שדרוג מ-v1.x ל-v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  המעבר בין החבילות.
- [תמיכה במהדורת 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  המעבר בפרוטוקול. מספרי השורות שלהלן מתייחסים לקובץ הזה, אלא אם צוין אחרת.

## שלב 1: עוזבים את המונולית של v1

ב-v1 הכול נשלח בתוך `@modelcontextprotocol/sdk`. ב-v2 הדברים מפוצלים:

| חבילה | גרסה | מה מייבאים ממנה |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio נמצא בתת-הנתיב `./stdio` : `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio נמצא בתת-הנתיב `./stdio` : `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` קבועים. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. למתאם Node יש רצף גרסאות משלו. |

הריצו את codemod בשורש החבילה, ולא ב `./src`, משום שהוא גם משכתב את
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

ה-codemod מטפל ברוב שינויי השמות. אלה שתבחינו בהם:

- **ייבואי Stdio עוברים לתת-נתיב**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` הופך ל-
  `@modelcontextprotocol/client/stdio`.
- **הווריאדי `server.tool()` הוסר**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). השתמשו ב- `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` הוא עכשיו `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). כשלים מקומיים הם `SdkError`, וכשלים ב-HTTP הם
  `SdkHttpError` עם טיפוס `.status`.

## שלב 2: השדרוג לבדו עדיין משתמש בפרוטוקול 2025-11-25

העברת החבילות לא משנה את התעבורה. מדריך השדרוג אומר זאת בשלב 7
(`SKILL.md` L38-44): שרת שעדיין קורא ל-
`server.connect(new StdioServerTransport())` משרת רק לקוחות מהתקופה של 2025, ו-
"לקוח שמוגדר להשתמש ב-2026-07-28 לא יכול להתחבר אליו". בצד הלקוח,
"כברירת מחדל `Client.connect()` מבצע את אותה `initialize` לחיצת יד
של v1.x, עד לרמת הבתים" (L43-44).

לכן, לקוח ברירת מחדל שנבנה ידנית הוא עדיין לקוח מדור קודם:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## שלב 3: מפעילים את התמיכה בלקוח

הוסיפו `versionNegotiation` לאפשרויות הלקוח (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` נמצא ב- `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
ו- `getNegotiatedProtocolVersion()` נמצאים ב- `client.ts` L1397 ו-L1386.

| `mode` | מה קורה מול עמית שתומך רק ב-2025 |
| --- | --- |
| חסר או `'legacy'` (ברירת מחדל) | אין בדיקה. `initialize`, כמו ב-v1. |
| `'auto'` | בודק `server/discover`, ואז חוזר ל- `initialize`. `getProtocolEra()` מחזיר `'legacy'`. |
| `{ pin: '2026-07-28' }` | אין חזרה למצב קודם. `connect()` דוחה עם `SdkError(EraNegotiationFailed)` (L57-58; "אין חזרה למצב קודם במצב נעוץ" ב- `versionNegotiation.ts` L528-530). |

השורה של המצב הנעוץ היא כלל ה"כשל בשדרוג לאחור שקט" של המעבדה, המובנה ב-SDK.

### מה `'auto'` מחשיב כראיה לתקופה

מדיניות הבדיקה של המדריך (L68-89) תואמת לכללי התאימות לאחור של המפרט עבור
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ו-
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, והיא מחמירה יותר מ-SDK 2.3.0 של Python בנוגע לאימות:

- **האימות לעולם לא קובע את התקופה.** "HTTP `401` או `403` שדוחה את הבדיקה אינו
  ראיה לתקופה". `connect()` דוחה עם `SdkHttpError` שהקוד שלו הוא
  `ClientHttpAuthentication` או `ClientHttpForbidden`, ואינו חוזר למצב הקודם
  (L75-82). בקוד המקור, הבדיקה מסווגת אותו כ- `'auth-required'`
  (`versionNegotiation.ts` L410).
- **גם שגיאת 5xx אינה ראיה לתקופה.** היא דוחה עם
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **פסקי זמן תלויים בתעבורה.** ב-stdio, היעדר תשובה בתוך `timeoutMs`
  משמעותו שהחיבור מדור קודם, ולכן הלקוח חוזר למצב הקודם. ב-HTTP, הוא דוחה עם
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` נמצא ב-
  `versionNegotiation.ts` L53.
- **בדיקת stdio מתבצעת בתהליך אח.** ב- `StdioClientTransport`, ה-
  SDK מבצע את הבדיקה מתהליך שני קצר-חיים. התהליך של ההפעלה שלך
  לעולם אינו רואה את `server/discover` (L91-98). הסיבה שמציין המדריך: שרתי rmcp יוצאים
  בכל בקשה שמגיעה לפני `initialize`. לכן, תיעוד תעבורת TypeScript
  של חזרה למצב קודם לא יציג את הבדיקה כפי שמציג אותה עקבות ה-Python של המעבדה
  שלנו. תעדו את התהליך האח, או בדקו את `getProtocolEra()`.

המדריך גם מציין מי לא אמור להשתמש כברירת מחדל ב- `'auto'`: ממשקי CLI שיוצרים תהליך חדש בכל הפעלה
וכלי ניפוי באגים, משום שהבדיקה משנה את התמלילים המתועדים (L118-123).

## שלב 4: מגישים את שתי התקופות בשרת

שרת שנבנה על גבי `McpServer` אינו משתנה. נקודת הכניסה שלו כן משתנה.

**Stdio.** החליפו את `await server.connect(new StdioServerTransport())` ב-
`serveStdio(() => buildServer())` מתוך `@modelcontextprotocol/server/stdio`
(L197-213). העבירו את `{ legacy: 'reject' }` כדי לסרב לפתיחות מתקופת 2025. האפשרות
מוגדרת כ- `legacy?: 'serve' | 'reject'` ב-
`packages/server/src/server/serveStdio.ts` L98, ו- `serveStdio` נמצא ב-L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** השתמשו ב- `createMcpHandler(factory)` מתוך `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). ברירת המחדל שלו `legacy: 'stateless'`
משרתת בקשות מתקופת 2025 ללא הפעלות, ו- `'reject'` מסרבת להן
(`createMcpHandler.ts` L168). ב-Node, עטפו אותו פעם אחת באמצעות `toNodeHandler(handler)`
מתוך `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). אם יש לכם שרת HTTP עם הפעלות מ-v1, נַתבו אליו את תעבורת 2025 באמצעות
`isLegacyRequest(request)` לפני מטפל `{ legacy: 'reject' }` בקשות
(L157-174).

הדוגמה של ה-SDK עצמו ל-
[שתי תקופות](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
מציגה את שתיהן: `serveStdio(buildServer)` (`server.ts` L47) ו-
`createMcpHandler(buildServer)` (`server.ts` L50), עם לקוח שמתחבר
פעם אחת עם `mode: 'legacy'` ופעם אחת עם `mode: 'auto'` (`client.ts` L24-43).

## שלב 5: מריצים את התמליל המשותף

ה [פתרון ה-TypeScript של השיעור על ליבה חסרת מצב](../../17-stateless-core/solution/typescript/README.md)
כבר משתמש ב- `serveStdio(..., { legacy: 'reject' })` וב-
`createMcpHandler(..., { legacy: 'reject' })` כשהחבילות מוצמדות לגרסה 2.4.0
ומתאם Node לגרסה 2.1.2. השתמשו ב-Node.js 26.14.0 וב-Python 3.13.17. מתוך
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

צפו ל- `Ran 1 test` ול- `OK`. `npm test` מריצים את התמליל הזה אחרי
ה- `test_protocol.py`של השיעור עצמו, והרצות CI לדוגמה מריצות `npm test`את הבדיקה
משחזרת את תמליל התעבורה המשותף
[תעבורה](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), אותו תמליל
שכל שאר השפות משחזרות.

### בעיה ידועה: ב-SDK 2.4.0, בדיקות stdio בודקות את הגרסה רק בזמן הפתיחה

המפרט קובע שאם שרת אינו מממש את הגרסה המבוקשת, עליו
**בהחלט** להגיב עם `UnsupportedProtocolVersionError`, ושהשרת
מקבל או דוחה כל בקשה באופן עצמאי"
([משא ומתן על גרסת הפרוטוקול](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

ב-SDK 2.4.0, `serveStdio` מסווג רק את הודעות הפתיחה. אחרי
הבקשה המודרנית הראשונה שאינה `server/discover`, החיבור ננעל על הגרסה
ובקשות מאוחרות יותר מועברות ישירות לשרת ללא בדיקת גרסה. שלב
בתמליל `unsupported-version` חשף זאת: אחרי `tools/list` ב-
`2026-07-28`, שרת `tools/list` שטען ל- `1900-01-01` החזיר תוצאה במקום
ל- `-32022`. מטפל ה-HTTP אינו מושפע, כי הוא בודק כל בקשה.

השרת של השיעור עוקף זאת באמצעות `VersionCheckedStdio`
תעבורה קטנה, שמועברת דרך `serveStdio`האפשרות של `transport` . התעבורה
משיבה לכל בקשה שטוענת לגרסה שאינה נתמכת באמצעות `-32022` וערכי
`supported` ו- `requested` , ומעבירה הלאה את כל השאר. הסירו
אותה ברגע שגרסת SDK תבדוק כל בקשת stdio. **לא מאומת:** אם
גרסת SDK מאוחרת יותר מתקנת זאת. לא נפתח דיווח על בעיה במעלה הזרם במסגרת
הקורס הזה.

## שלב 6: מריצים את התרגיל מול עמית ישן

ה [פתרון TypeScript לעמית הישן](../solution/typescript/README.md) מריץ את
`@modelcontextprotocol/client` גרסה 2.4.0 מול עמיתי Python הקפואים, כמו
פתרון Python, ומתעד כל הודעה בתעבורה. השתמשו ב-Node.js
26.14.0 וב-Python 3.10 ואילך. מתוך
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

צפו ל- `tests 30` ול- `pass 30`. הבדיקות מאשרות את טבלת המצבים בשלב 3:
`'auto'` נשאר במצב מודרני מול עמית מ-2026-07-28, חוזר למצב `initialize`
עבור כל תשובת בדיקה מדור קודם, ו- `{ pin: '2026-07-28' }` דוחה עם
`EraNegotiationFailed` לפני `initialize`. כמו כן, הן הבחינו בפרטים הבאים,
שלא מפורטים בתבליטים של שלב 3:

- **בדיקת התהליך האח מסתירה את התקופה מהעקבה שלכם.** עם
  `StdioClientTransport`, לעקבת ההפעלה אין `server/discover`, ולכן היא
  אינה יכולה להוכיח `2026-07-28` גם. תת-מחלקה ריקה של
  `StdioClientTransport` מבצעת בדיקה בתהליך ההפעלה עצמו, שבו אפשר
  לתעד אותה.
- **שגיאת 403 יכולה להופיע בתור `InsufficientScopeError`.** 403 פשוטה מחזירה
  `SdkHttpError(ClientHttpForbidden)`, אבל 403 עם
  `error="insufficient_scope"` וללא ספק OAuth מחזירה
  `InsufficientScopeError`, שאינו `SdkError`אחת מהן לא שולחת
  `initialize`.
- **ב־stdio, שגיאת הרשאה בבדיקת הגישוש אכן קובעת את העידן.** אם בדיקת
  הגישוש מקבלת `-32010`, `'auto'` מתייחסת אליה כאל מצב מדור קודם ושולחת `initialize`.
  השתמשו במצב קיבוע, או דחו בעצמכם את החלופה, כפי שמימוש הפתרון
  `refusePermissionFallback()` עושה זאת. ההגנה הזאת היא הנוהג במעבדה הזאת, לא
  כלל במפרט.
- **אימות הפלט דורש `listTools()` תחילה.** `callTool()` דוחה
  תוכן מובנה שמפר את `outputSchema`של הכלי, בשתי התקופות, אבל
  רק כאשר קודם לכן `listTools()` שמר את הסכימה במטמון.

חזרו אל [סקירת השיעור](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
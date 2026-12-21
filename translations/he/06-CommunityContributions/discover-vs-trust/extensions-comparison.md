# השוואה בין מיומנויות, כרטיסי שרת ואירועים

> השיעור הזה מכוון ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

מיומנויות, כרטיסי שרת ואירועים הם הרחבות רשמיות של MCP. שלושתן נמצאות
בשלב **בטא**: "השימוש בפועל מבורך. שינויים שעלולים לשבור תאימות מתועדים." כל אחת
מהן עלולה להיתפס בטעות כדבר שאינה, ואף אחת מהן אינה הרשאה
לעשות דבר כלשהו. בעמוד הזה מוסבר מה כל אחת מתקננת, כיצד פועל התהליך שלה
ומה אין להסיק ממנה.

דמיינו מלון. מיומנות היא נוהל מודפס שהפקיד בדלפק הקבלה מוסר
לכם, וחותמת עליו את שם הדלפק שממנו קיבלתם אותו. כרטיס שרת הוא השלט שבחוץ.
אירוע הוא שיחת טלפון מהדלפק לחדרכם כשמגיעה חבילה. כדאי
לקרוא את הנוהל לפני שפועלים לפיו, לבדוק שהשלט תואם לאדם שבדלפק,
ועדיין להחליט בעצמכם אם לרדת לקחת את החבילה.

הרחבות מושבתות כברירת מחדל. שרת מצהיר על הרחבה באמצעות
`server/discover`, ולקוח משתמש בה רק לאחר שהוא מצטרף ורואה את
ה-SDK של Python שהמעבדה הזאת מקבעת, `mcp==2.3.0`, אינו כולל תמיכה מובנית
באף אחת משלוש ההרחבות: חיפוש בקוד המקור שלו לא מוצא `skills/list`,
`skills/get`, `events/list`, `events/poll`, או `server-card`. לכן
החלק היחיד בעמוד הזה שאפשר להריץ הוא התרגיל האופציונלי של כרטיס שרת, שהמעבדה
מממשת ידנית.

## במבט חטוף

| | מיומנויות | כרטיסי שרת | אירועים |
| --- | --- | --- | --- |
| **הרחבה** | `io.modelcontextprotocol/skills` | כרטיס שרת MCP, סוג מדיה `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **שלב** | בטא, טרם צוין שלב היעד | בטא, טרם צוין שלב היעד | בטא, טרם צוין שלב היעד |
| **תווית בטא בסקירת ההרחבות מאז** | 2026-10-29 (המפרט עבר גם הוא ל- `specification/beta/` באותו יום) | 2026-10-29 | 2026-11-20 (המפרט נוסף בשלב בטא ב-2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), סופי. נפתח ב-2026-04-23, מוזג ב-2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), סופי. נפתח ב-2026-01-21, מוזג ב-2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), סופי. נפתח ב-2026-10-05, מוזג ב-2026-11-19. |
| **מה היא מתקננת** | הגשת מיומנויות Agent באמצעות MCP: `skills/list`, `skills/get`, אופציונלי `resources/directory/read`, ורשומת מיומנות הכוללת frontmatter ומניפסט של גיבובי קבצים. קוראים קבצים באמצעות `resources/read`. | מסמך JSON שמתאר את הזהות ופרטי החיבור של שרת אחד לפני שמתחברים אליו, וניתן למצוא אותו דרך קטלוג AI בכתובת `/.well-known/ai-catalog.json` | הרשמה לאירועים ממערכת המקור באמצעות ארגומנטים: `events/list`, ולאחר מכן משיכה באמצעות (`events/poll`), דחיפה באמצעות (`events/stream`), או מסירה באמצעות webhook (`events/subscribe`) עם סמן שניתן לחדש ממנו |
| **מי מגיש אותה** | שרת MCP מחובר, דרך חיבור ה-MCP שלכם | מפעיל השרת, במקור HTTP. קטלוג יכול להפנות לכרטיסים בדומיינים אחרים. | שרת MCP מחובר שמתווך מול מערכת מקור, כגון דואר או תקריות |
| **מתי קוראים אותה** | לאחר ש- `server/discover` מצהיר על ההרחבה, כשהמארח בונה את רשימת המיומנויות שלו או כשהמודל או המשתמש בוחרים מיומנות | לפני שמתחברים לשרת HTTP מרוחק, למשל כדי להגדיר את החיבור | לאחר ש- `server/discover` מצהיר על ההרחבה, בעת ההרשמה ובכל פעם שמגיע אירוע |
| **מה היא אינה מוכיחה** | שהמיומנות בטוחה או נכתבה בידי מי שאתם חושבים. גיבובים מוכיחים שהקובץ תואם לרשומה, אך לא שאחד מהם מהימן. שם של מיומנות אינו מעיד על מחבר או על המלצה. | דבר בעל סמכות. אסור ללקוחות להתייחס לתוכן הכרטיס כאל מקור סמכות להחלטות אבטחה או בקרת גישה. התמיכה בהרחבה עשויה להשתנות בין משתמשים. כרטיס אינו מציג כלים. | שהמטען אמיתי או בטוח. מטענים אינם מהימנים, כמו תוצאות של כלים. קבלת אירוע לעולם אינה מתירה לסוכן לפעול. |
| **אינה זהה ל-** | מיומנויות של ספק, כגון [מיומנויות בסוכני Microsoft Foundry (בתצוגה מקדימה)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), שאותן אתם יוצרים ומנהלים להן גרסאות בתוך המוצר הזה. מיומנויות במערכת הקבצים המקומית, שמארחים אסור להם לאפשר למיומנות שמוגשת דרך MCP להתחזות להן. כלי, שפועל בשרת במקום להנחות את המודל. | רישום `server.json`, שאליו מפרסם מגיש פריט ב-MCP Registry תחת מרחב שמות מאומת. `server/discover`, שהוא בזמן אמת וייחודי לכל חיבור. קטלוג כלים לפי משתמש, המפרט אילו כלים מותר לכם להפעיל. | `notifications/tools/list_changed` ושאר משפחת `list_changed` , שרק מציינים שרשימה השתנתה, ואינם נושאים ארגומנטים, מטען או סמן. `notifications/resources/updated`. משימות, שעוקבות אחר פעולה שהלקוח התחיל בעצמו. |
| **תמיכה ב- `mcp==2.3.0`** | אין | אין. המעבדה הזאת מביאה כרטיסים ומאמתת אותם באמצעות קוד משלה. | אין |
| **במעבדה הזאת** | מושווה כאן, לא מורץ | התרגיל [האופציונלי של בטא](README.md#elective-check-a-server-card-against-serverdiscover) | מושווה כאן, לא מורץ |

להשוואה זה לצד זה של הרישום, כרטיס השרת, `server/discover`, ו- `tools/list`
ראו
[ארבע דרכים ללמוד על שרת](README.md#four-ways-to-learn-about-a-server).

## גילוי מיומנויות הקשור למקור

זהותה של מיומנות היא הצירוף של התווית שהמארח נתן לשרת שממנו היא התקבלה
ושל ה-URI של המיומנות. שני שרתים יכולים להגיש את
`skill://refunds/SKILL.md`, ואלה שתי מיומנויות שאין ביניהן קשר.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. השרת מצהיר על `resources` ועל `io.modelcontextprotocol/skills` ב-
   `server/discover`לקוחות קוראים ל- `skills/list` ול- `skills/get` רק לאחר שהם
   רואים את ההצהרה הזאת.
2. `skills/list` מחזירה frontmatter לכל מיומנות ומניפסט מלא של
   הקבצים שלה, עם גיבובי SHA-256 וגדלים. כאשר יש למארח רק URI,
   `skills/get` מחזירה את הרשומה הזאת בלבד. URI לא מוכר מחזיר `-32602`.
3. כאשר המארח קורא קובץ שמופיע ברשימה, עליו לאמת את הגודל ואת הגיבוב, ואסור לו
   להשתמש בתוכן שאינו תואם. עליו גם להשוות את
   `SKILL.md` ה-frontmatter לרשומה.
4. על מארחים לתייג תוכן של מיומנויות בשרת המקור שלו בנקודה שבה הוא
   נכנס להקשר של המודל, ולזהות שרתים באמצעות תווית שהמארח הקצה,
   ולא באמצעות `serverInfo.name`.
5. אם המארח שומר אישור, עליו לקשור אותו לכל `uri` ולכל
   `digest` שברשומה. אם הם שונים, האישור מתבטל, ועל
   המארח לבקש אישור מחדש לפני טעינה או ביצוע.

גילוי אינו הרשאה. על מארחים להתייחס לתוכן של מיומנויות כאל קלט שאינו מהימן
ואסור להם להתייחס אליו כבעל סמכות גבוהה יותר מהקשר אחר. ביצוע קוד
בצד המארח והשדה `allowed-tools` מחייבים אישור מפורש לכל מיומנות. המפרט
מאפשר למארחים לחסום את עצם הטעינה עד לקבלת אישור; הנוהג במעבדה הזאת הוא
לעשות זאת, ולבקש אישור שוב בכל פעם שהמניפסט משתנה.

התרגיל [האופציונלי של מיומנויות](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
בודק כל שלב ממוספר מול תמונות מצב מוקלטות ב-
`SkillsElectiveTests` ב-
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
אין במעבדה הזאת שרת `skills/list` פעיל.

## אחזור כרטיס שרת ציבורי

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. לקוחות שמבצעים גילוי ברמת הדומיין אמורים לנסות את
   `/.well-known/ai-catalog.json`.
2. לרשומה בכרטיס שרת יש `identifier`, `type` של
   `application/mcp-server-card+json`, ובדיוק אחד מאלה: `url` או `data`.
3. לקוח אמור לשלוח `Accept: application/mcp-server-card+json` כאשר הוא
   מקבל את הכרטיס. שרת רשאי לארח את הכרטיס שלו ב-
   `<streamable-http-url>/server-card`.
4. כרטיסים מתארחים חייבים להשתמש ב-HTTPS בסביבת ייצור. HTTP מיועד לפיתוח מקומי
   בלבד, ולכן התרגיל נשאר ב- `127.0.0.1`.
5. לקוחות אמורים לאמת את הטענות שבכרטיס מול החיבור הפעיל ו-
   להעדיף את ערכי זמן הריצה כשהם שונים. אסור ללקוחות להתייחס לתוכן הכרטיס
   כבעל סמכות להחלטות אבטחה או בקרת גישה.

גילוי אינו הרשאה. כרטיס הוא תיאור ציבורי מקדים. הוא
אינו מפרט כלים, אינו מותאם למשתמש מסוים, והתמיכה בהרחבה
מתקבלת במשא ומתן באמצעות `server/discover`.

## מסירת אירועים ממערכת המקור

הרצף הזה מציג מסירה באמצעות משיכה. דחיפה ו-webhook מעבירים את אותה
צורת התרחשות.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. אסור ללקוח לשלוח בקשות `events/*` לשרת שלא
   הצהיר על ההרחבה.
2. `events/list` מתארת כל סוג אירוע. הלקוח נרשם באמצעות שם
   וארגומנטים, וסמן `null` משמעותו "להתחיל מעכשיו".
3. כל התרחשות היא `{eventId, name, timestamp, data, cursor}`. הלקוח
   שומר את הסמן וממשיך ממנו.
4. `truncated: true` משמעותו שייתכן שאירועים דולגו. לקוחות אמורים להתייחס לכך
   כאל פער ולשמור את הסמן החדש.
5. יש להתייחס למטענים באותה זהירות שבה מתייחסים לתוצאות של כלים, ועל
   לקוחות לטהר אותם או לבודד אותם בסביבה מוגנת לפני שהם מגיעים למודל.

גילוי אינו הרשאה. קבלת אירוע אינה מתירה לסוכן
לפעול. קריאות הכלים שיבואו בעקבותיו עוברות דרך מנגנון הרשאות MCP הרגיל, ובמארח
כמו זה של המעבדה הזאת, גם דרך אותו שער אישור לכלים.

> [!NOTE]
> שלושת התהליכים האלה נמצאים בשלב בטא ואינם חובה. אין צורך בהם כדי להשלים את
> המעבדה. בדקו את [סקירת ההרחבות](https://modelcontextprotocol.io/extensions/overview)
> כדי לראות מהו השלב הנוכחי לפני שתסתמכו על אחת מהן.

## מקורות המידע

שלבים ותאריכי שלבים:

- [סקירת ההרחבות](https://modelcontextprotocol.io/extensions/overview),
  היא מקור כל תוויות השלבים ותיאור שלב הבטא. בהיסטוריה שלה מתועדים התוויות:
  `modelcontextprotocol/modelcontextprotocol` התוויות מתוארכות כך:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, מיומנויות וכרטיסי
  שרת) ו- `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, אירועים).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "העברת מפרט המיומנויות למפרט/בטא/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "הוספת מפרט הרחבת האירועים בשלב בטא", 2026-11-19.
- תאריכי בקשות המשיכה של SEP נלקחו מ-GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  ו- [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

תהליכים וכללים:

- מיומנויות:
  [סקירה](https://modelcontextprotocol.io/extensions/skills/overview) ו-
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (משא ומתן על יכולות L35-67, כתובות URI של מיומנויות L196-205, שלמות L476-512,
  שיקולי אבטחה L921-958).
- כרטיסי שרת:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) ו-
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI מוכר L20-31, רשומות קטלוג L33-43, תהליך לקוח L102-126,
  עקביות L146-179, מיקום אירוח L181-200, אבטחת תעבורה
  L287-290).
- אירועים:
  [סקירה](https://modelcontextprotocol.io/extensions/events/overview) ו-
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (מבוא L11-17, חלופה L78, סמן משיכה L281, פערים L689,
  מטענים שאינם מהימנים L823-831, הרשאות L837-843).
- מיומנויות של ספק:
  [שימוש במיומנויות עם סוכני Microsoft Foundry (בתצוגה מקדימה)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  האם התכונה הזאת יכולה לצרוך מיומנויות שמוגשות דרך MCP — לא אומת.
- תמיכת SDK: חיפוש בחבילה המותקנת `mcp==2.3.0` אחר שמות המתודות
  ומזהי ההרחבות שלעיל לא החזיר תוצאות.

חזרה אל [המעבדה](README.md) או אל [תרומות הקהילה](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
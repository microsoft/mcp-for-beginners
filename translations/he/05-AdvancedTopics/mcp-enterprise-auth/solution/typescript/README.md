# מעבדת אימות ארגוני: פתרון TypeScript

> השיעור הזה תואם ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

המימוש הזה מריץ את החוזה המרכזי של המעבדה בתוך התהליך, עם אותם מנפיקים מקומיים,
קהלי יעד ומזהי לקוח כמו ב- [פתרון Python](../python/README.md). הוא
אינו זקוק ל-SDK של MCP, כי הוא עוסק בהנפקת אסימונים ובבדיקתם ולא בתעבורת
MCP. בכל הרצה נוצרים מפתחות החתימה שלו, ולכן המאגר אינו מכיל
מפתחות.

## דרישות קדם

- Node.js 26.14.0
- אין צורך במשאבי ענן, בחשבונות או בגישה לרשת

## הפעלה

מתוך התיקייה הזו, הריצו:

```powershell
npm ci
npm run build
npm test
```

צפוי שיופיעו `tests 13`, `pass 13`וגם `fail 0`. כדי להדפיס סיכום ללא אסימונים של כל תרחיש, הריצו
תקציר ללא אסימונים, הריצו `npm start`.

## מה הבדיקות מוכיחות

כל בדיקה מסתיימת בביקורת, ב- `src/audit.ts`, שמוודאת כל אסימון
שהונפק או התקבל, ונכשלת אם זרימת עבודה כלשהי הרחיבה את הגישה. לזרימת עבודה שחייבת
לעצור גם אין תגובת אסימון ואין תוצאת כלי.

| קריטריון | בדיקה |
| --- | --- |
| שלושה קהלי יעד נפרדים בהחלפת ID-JAG, ושרת MCP דוחה אסימון ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| לאסימון credentials של לקוח אין נושא משתמש, והוא אינו יכול להפעיל כלי שהגישה אליו מואצלת למשתמש | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| אסימון עם קהל יעד שגוי נדחה, לצד בדיקת בקרה עם קהל יעד נכון | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| מעבר להאצלת משתמש כאשר EMA אינו מפורסם | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| כשל נקי כאשר EMA נדרש או כשאין חלופה | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| אי-התאמה של RFC 9207 בפרמטר `iss` עוצרת את הלקוח לפני כל בקשת אסימון | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| אסימון רענון שנדחה מוביל לאימות מחדש עם אותם היקפי הרשאות | `handles a declined refresh token by re-authorizing with the same scopes` |
| אין `offline_access` בקשה כאשר שרת ההרשאה אינו מציין אותו | `doesn't ask for offline_access when the AS doesn't list it` |
| רענון לעולם אינו מוסיף היקפי הרשאות | `never lets a refresh add scopes` |
| כתובות URL של מטא-נתונים עם נתיב, בסדר SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| פרטי הזדהות משויכים למנפיק | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| האצלת משתמש עם PKCE, `resource`והעלאת רמת אימות | `user delegation steps up to notes:write and acts for Alice` |

אם מסירים את `iss` ההשוואה מ- `checkAuthorizationResponse` ב-
`src/client.ts`, שתי בדיקות RFC 9207 נכשלות.

## מה המימוש הזה אינו משכפל

מעבדת Python מכסה גם את אלה, והמימוש הזה לא:

- ספקי האימות של MCP Python SDK מול נתוני הבדיקה
- רישום CIMD ו-DCR לאחר שהשרת עובר, וכן DCR `application_type`
- טבלאות של הפרות הטענות של ID-JAG ושל מדיניות קבוצות IdP
- בדיקה ששולחת כותרות לא `Mcp-Method` או `Mcp-Name` תואמות. שרת
  המשאבים בודק אותן, אך אף בדיקה במימוש הזה אינה שולחת אי-התאמה.
- בדיקות העקביות של התמליל ושל README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
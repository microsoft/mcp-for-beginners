# הערות עזר ל-Go ול-Ruby

> השיעור הזה מכוון אל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

אלה הערות עזר, לא מסלול לימוד. בקורס אין פתרון ב-Go או ב-Ruby
ולכן אין כאן שום דבר שאפשר להריץ מול התמליל המשותף. כל
הערה עונה על שאלה אחת שצוות הגירה נוטה לשאול, עם קישור לגרסה
שעונה עליה.

> [!NOTE]
> **לא מאומת:** לא הותקן ולא הורץ Go או Ruby במסגרת המעבדה הזו. כל
> האמירות שלהלן מצוטטות או מנוסחות מחדש מתוך קוד המקור המתויג והערות
> הגרסה שאליהן הן מקשרות.

## Go 1.9.0: משא ומתן HTTP עם מצב שומר מצב יורד בשקט לגרסה קודמת

Go SDK 1.9.0 היא גרסת תיקונים והקשחה. הערות
[הגרסה](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
אומרות שהיא "אינה מוסיפה גרסת פרוטוקול חדשה: `2026-07-28` נשארת הגרסה העדכנית ביותר
שה-SDK מנהל עליה משא ומתן". התמיכה ב-2026-07-28 נוספה בגרסה
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
והגרסה הזו מציינת איזו הגדרה צריך לבדוק:

> תעבורת HTTP הזרימה מקבלת בקשות בגרסת הפרוטוקול
> `2026-07-28` רק כאשר `StreamableHTTPOptions.Stateless = true`. אם רוצים
> לחשוף את הפרוטוקול החדש דרך HTTP, יש להגדיר `Stateless = true`; אם רוצים
> להשאיר הפעלות עם מצב, הלקוחות ינהלו משא ומתן וירדו לגרסה `2025-11-25`.

השדה הוא `Stateless bool` ב- `StreamableHTTPOptions`
([`mcp/streamable.go` שורות 146–163 ב-v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
ההערה שלו קושרת אותו ל-MCP ללא מצב
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). במצב
חסר מצב, המטפל מקבל רק `POST`, ו- `GET` ו- `DELETE` מקבלים את
`405 Method Not Allowed` (שורות 157, 414–423).

**למה זה חשוב למעבדה הזו.** שרת Go עם מצב לא נכשל מול לקוח
מודרני. הוא משיב, והלקוח עובר לגרסה 2025-11-25. אפילו ב-Python SDK 2.3.0
יש הערה למקרה הזה: שרת שמשיב `server/discover` אבל
אינו מצהיר על גרסה מודרנית ("ברירת המחדל של go-sdk לזרימה עם מצב עושה
זאת") מקבל את גרסת `initialize` הנסיגה (`mcp/client/_probe.py` שורות 104–111). זהו
המעבר השקט לאחור שהבדיקה במעבדה הזו `require_modern()` תופסת. אם
מעבירים שרת HTTP של Go, יש להגדיר `Stateless = true` ולבדוק עקבת ביצוע, ולא רק
את תהליך הבנייה.

## Ruby 1.13.0: אפיק מינויים ליותר מתהליך אחד

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
מוסיף אפיק מינויים שניתן לחבר
([בקשת משיכה #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). הבעיה
שהוא פותר קשורה להתרחבות: זרם `subscriptions/listen` מתקיים בתוך
התהליך שקיבל אותו, ולכן שינוי שפורסם על ידי עובד אחר או
עותק אחר מעולם לא הגיע אליו. בקשת המשיכה מכנה זאת "החלק האחרון שנותר של
מצב בין-תהליכי במחזור החיים המודרני".

- מעבירים אפיק לתעבורת HTTP הזרימה באמצעות מילת המפתח `subscription_bus:`
  הארגומנט
  ([`streamable_http_transport.rb` שורה 262 ב-v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  עליו לממש את `publish` ואת `subscribe`, אחרת התעבורה תעלה את השגיאה
  `ArgumentError` (שורות 380–382).
- מימוש ברירת המחדל `MCP::Server::SubscriptionBus` פועל בתוך התהליך
  ([`subscription_bus.rb` שורות 30–50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- מדריך [המינויים](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  מציג דוגמה לאפיק שמבוסס על Redis. ה-SDK אינו כולל מתאם למתווך הודעות.

**השוואה ל-Python.** שיעור
[המינויים](../../19-subscriptions/README.md) משתמש ב-
`InMemorySubscriptionBus` ומציין שעבור עותקים מאחורי מאזן עומסים דרוש
אפיק `SubscriptionBus` שמגובה בשירות פרסום-מינוי משותף. בקשת המשיכה של Ruby
אומרת שהיא מעבירה את אותה נקודת חיבור כמו זו של Python, `SubscriptionBus` וגם זו של TypeScript
`ServerEventBus`. שאלת התכנון זהה בשלושתם: איזה
תהליך מחזיק את הזרם, ואיך שינוי שבוצע במקום אחר מגיע אליו?

## רמות אינן הבטחה לתכונות

ברשימת [ה-SDK-ים](https://modelcontextprotocol.io/docs/sdk), Go ו-Ruby נמצאים
שניהם ברמה 1. בדף [רמות ה-SDK](https://modelcontextprotocol.io/community/sdk-tiers)
נאמר שהרחבות פרוטוקול כגון Tasks "אינן נדרשות לאף רמה". יש לבדוק
בהערות של כל גרסה אם היא כוללת את התכונה הדרושה.

חזרה אל [סקירת השיעור](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
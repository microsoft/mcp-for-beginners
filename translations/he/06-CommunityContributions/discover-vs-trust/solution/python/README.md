# גילוי אינו זהה לאמון ב-Python

> השיעור הזה מבוסס על [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

אמתו רישום מקומי, נעלו את הגדרות הכלים שאדם אישר,
ושמרו את פלט הכלי כנתונים מצוטטים. קראו תחילה את [סקירת המעבדה](../../README.md)
.

## דרישות מוקדמות והגדרה

השתמשו ב-Python 3.13.17. בספרייה זו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/וב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת. הנעיצה היחידה היא
נעיצת ה-SDK של MCP לגרסה 2.3.0. בדיקת הסכימה משתמשת ב- `jsonschema`, שה-SDK
כבר מתקין.

## הרצה

```powershell
python -W error client.py
```

הלקוח מאמת את שלושת הרישומים שב- `fixtures`, מפעיל `server.py` דרך
stdio שלוש פעמים, ומדפיס דוח JSON. השוו אותו ל-
[פלט הצפוי](../../README.md#run-the-lab).

הבחירה ב-Beta היא אופציונלית. כל הרצה מפעילה את ה-fixture על יציאה פנויה,
`127.0.0.1` ואז עוצרת אותו:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## קבצים

| קובץ | מטרה |
| --- | --- |
| `trust_gate.py` | אימות הרישום, התאמת חבילות, רשימת ההיתרים המקושרת למקור, גיבוב הגדרות, שער הכלים ופלט מצוטט |
| `server.py` | ה- `MCPServer` fixture. הפעילו אותו באמצעות `--variant trusted` או `--variant changed` דרך stdio. עבור הבחירה האופציונלית, `loopback_http` מגיש אותו ב- `127.0.0.1` עם AI Catalog ו-Server Card. |
| `client.py` | הדרכה בשלוש הרצות |
| `server_card.py` | אחזור הכרטיס של הבחירה האופציונלית ב-Beta, אימות והשוואה מול `server/discover` |
| `server_card_elective.py` | מריץ את הבחירה האופציונלית עבור גרסת כרטיס אחת |
| `skill_gate.py` | שער בצד המארח של הבחירה האופציונלית ב-Skills: בדיקות מניפסט, אישורים הקשורים למקור, קריאות מאומתות לפי דרישה ו- `allowed-tools` הענקות |
| `fixtures/skills.json` | שלוש תמונות מצב מתועדות: מהימנה, קובץ שנוסף ותיאור שהשתנה `skills/list` שלוש תמונות מצב: מהימנה, קובץ שנוסף ותיאור שהשתנה |
| `test_discover_vs_trust.py` | 37 הבדיקות הלא מקוונות |
| `fixtures/` | רישום תקין, רישום לא תקין, רישום עם מרחב שמות שגוי ומטא-נתוני חבילה מקומיים עם הסמן שלהם `mcp-name` סמן |
| `schema/` | סכימות הרישום וה-Server Card שננעלו, הרישיונות שלהן ו- [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) עם כתובות URL, מזהי commit וגיבובי SHA-256 |

## אימות

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

צפו ל-37 בדיקות שעוברות. אפשר גם להריץ אותן באמצעות
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

הבדיקות אינן משתמשות ברשת, מלבד `127.0.0.1` וללא פרטי גישה, וה-fixture
לעולם אינו כותב לשום מקום. רובן מתחברות לשרת שפועל בתוך התהליך. בדיקות הבחירה האופציונלית
מפעילות את ה-fixture של HTTP על יציאת loopback פנויה, ובדיקות הסקריפטים המתועדים מריצות את
ואת `client.py` כ- `server_card_elective.py` תהליכי משנה, כאשר
אזהרות נחשבות לשגיאות.

| מחלקת בדיקות | מה היא מוכיחה |
| --- | --- |
| `ListingTests` | הרישום התקין עובר. הרישום הלא תקין נכשל באימות מול הסכימה הנעוצה, והרישום עם מרחב השמות השגוי נכשל בבדיקות מרחב השמות והבעלות. מרחבי שמות דומים, אי-התאמות בחבילות, סמני npm או OCI שגויים, טווחי גרסאות ובתים שהשתנו בסכימה נדחים. |
| `DiscoveryIsNotPermissionTests` | לא ניתן להפעיל כלי שהתגלה עד שהוא מופיע ברשימת ההיתרים. `readOnlyHint` אינו מעניק אישור. האישור נקבע לפי המקור שהוגדר, ולא לפי `serverInfo`. |
| `ToolPoisoningTests` | הגדרה שלא השתנתה עוברת. תיאור שהשתנה, כלי חדש או שינוי בהערה בלבד נחסמים עד שאדם מאשר אותם. פלט שהשתנה וטקסט שהוזרק נשארים נתונים מצוטטים עם המקור שלהם. |
| `ServerCardElectiveTests` | בחירת Beta אופציונלית: כרטיס מדויק תואם ל- `server/discover` ואינו מעניק דבר; כרטיס שסטה מהמקור מפסיד ל- `server/discover`, כרטיס לא תקין נכשל באימות הסכימה, HTTP רגיל מחוץ ל-loopback נדחה, וערך בקטלוג חייב לכלול בדיוק אחד מבין `url` או `data`. |
| `DocumentedScriptsTests` | שני הסקריפטים רצים באמצעות `-W error`, אינם כותבים דבר ל-stderr ומדפיסים את התוצאות העיקריות. |

חזרה אל [סקירת המעבדה](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
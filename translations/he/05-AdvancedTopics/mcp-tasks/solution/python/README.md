# משימות ב-Python

שיעור זה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הצטרפו להרחבת `io.modelcontextprotocol/tasks` , שמרו מזהה משימה,
הפעילו מחדש ובדקו את אותו מזהה עד לקבלת התוצאה. קראו תחילה את
[סקירת השיעור](../../README.md) תחילה.

## דרישות מוקדמות והגדרה

השתמשו ב-Python 3.13.17. בספרייה זו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/ב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
הגרסה היחידה המקובעת היא MCP SDK 2.3.0. SQLite מגיע עם Python.

## קבצים

| קובץ | תפקידו |
| --- | --- |
| `server.py` | שרת הדוחות. `TasksExtension` מממש את חוזה התקשורת של Tasks ושומר משימות ב-SQLite. |
| `client.py` | מודלי Tasks, `TaskClient`, `TasksClientExtension`, והדגמת stdio שמפעילה מחדש באמצע משימה. |
| `wire_trace.py` | מריץ את השרת באמצעות Streamable HTTP בזיכרון, עם שני לקוחות הדגמה, ומתעד את התקשורת. |
| `fixtures/wire-trace-2026-07-28.json` | תיעוד התקשורת שנשמר במאגר. |
| `test_tasks.py` | 21 בדיקות, אחת לכל התנהגות ב [שיעור](../../README.md#verify-the-behavior). |

## הפעלה

```powershell
python -W error client.py
```

הלקוח מפעיל `server.py` שלוש פעמים באמצעות stdio. כל תהליך שרת
משתף קובץ SQLite אחד, כך שהתהליך השלישי יכול להמשיך משימה שהתהליך השני
יצר. הלקוח מדפיס דוח JSON. השוו אותו ל
[פלט הצפוי](../../README.md#run-the-lab).

הלקוח מוחק את ספריית המצב שלו (`.task-state`) עם יציאתו. כדי לשמור את
`tasks.db` ואת `handle.json` כדי שתוכלו לבדוק אותם, הריצו
`python -W error client.py --keep-state`.

## בדיקת תיעוד התקשורת

```powershell
python -W error wire_trace.py --check
```

צפו לשורה שמתחילה ב `Checked 8 exchanges` ומסתיימת ב
`every request sent 2026-07-28.` הבדיקה גם מאשרת שכל
`tasks/*` בקשה כללה את מזהה המשימה שלה בכותרת `Mcp-Name` .

הנתון לדוגמה מתעד את שם הלקוח והגרסה של ה-SDK עצמו. לאחר שתשדרגו את
ה-SDK, צרו אותו מחדש באמצעות `python -W error wire_trace.py` ועיינו ב
הבדלי הקובץ לפני שתבצעו commit.

## אימות

```powershell
python -W error -m unittest -v test_tasks
```

צפו ל-21 בדיקות שעוברות בהצלחה. רובן רצות מול שרת Streamable HTTP בזיכרון
עם שעון מדומה, כך שאין המתנות ואין האזנה בפורט. בדיקת
ההפעלה מחדש סוגרת שרת ולקוח אחד, ואז פותחת שרת ולקוח חדשים
באותו קובץ SQLite. בדיקת הלקוח המתועד מריצה `client.py` כתהליך
משנה.

אפשר גם להריץ את אותן בדיקות באמצעות pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

צפו `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
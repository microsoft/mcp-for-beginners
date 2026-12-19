# תכנון כלים ב-Python

> השיעור הזה תואם ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

בנו שולחן הזמנות שהמודל יכול לבחור בין הכלים שלו, ולקוח יכול
לבדוק לפני שהוא נותן בהם אמון. קראו תחילה את [סקירת השיעור](../../README.md) תחילה.

## דרישות מוקדמות והגדרה

השתמשו ב-Python 3.13.17. בספרייה הזו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/ב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
`requirements.txt` נועל את MCP SDK 2.3.0, וכן את Pydantic ואת גרסאות ה- `jsonschema`
שהוא פותר אליהן, כך שהסכמות שנוצרות וה-hashes שב-
`tool_pins.json` יישארו יציבים.

## הריצו

```powershell
python -W error demo.py
python pin_tools.py --check
```

ההדגמה מתחברת אל `server.py` ואל `untrusted_server.py` בתוך אותו התהליך ומדפיסה
דוח JSON. השוו אותו ל- [פלט הצפוי](../../README.md#run-the-lab).
בדיקת הנעילה מדפיסה `All 4 tool definitions match their pins.` ויוצאת עם קוד
0. היא יוצאת עם קוד 1 אם הגדרת כלי כלשהו או סדר הכלים השתנו.

כדי להפעיל את שולחן ההזמנות באמצעות stdio, למשל עם MCP Inspector, השתמשו בפקודה:

```powershell
python server.py
```

אם תשנו בכוונה את שם הכלי, הכותרת, התיאור, הסכמות או ההערות שלו ב-
מכוון, בדקו את ההגדרה החדשה, ואז הריצו `python pin_tools.py` כדי לכתוב מחדש את
`tool_pins.json`.

## אימות

```powershell
python -W error -m unittest -v test_tool_design
```

צפו ל-37 בדיקות שיעברו. רובן מתחברות ישירות לשרת בתוך התהליך. אחת
מפעילה `server.py` פעמיים כתת-תהליך של stdio כדי לבדוק שרשימת הכלים
נשארת זהה לאחר הפעלה מחדש. בדיקת הרשת חוסמת חיפושי DNS, חיבורי socket שאינם לכתובת loopback
ואחזור כתובות URL, בזמן שהיא בודקת ערכים מרוחקים של `$ref` ערכים.

אם מותקן אצלכם `pytest` הוא מריץ את אותה חבילת בדיקות:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
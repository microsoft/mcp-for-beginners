# מינויים ב-Python

השיעור הזה מיועד ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

האזינו לשינויים בלוח, אחזרו מחדש בכל אירוע והתאוששו לאחר שהשרת
סוגר את הזרם. קראו את [סקירת השיעור](../../README.md) תחילה.

## דרישות קדם והגדרה

השתמשו ב-Python 3.13.17. בתיקייה הזו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS//Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
הנעיצה היחידה היא MCP SDK 2.3.0.

## הפעילו

```powershell
python -W error client.py
```

הלקוח מתחיל `server.py` באמצעות stdio, עובר על מחזור חיים אחד של מינוי
ומדפיס דוח JSON. השוו אותו ל-
[הפלט הצפוי](../../README.md#run-the-lab).

## אימות

```powershell
python -W error -m unittest -v test_subscriptions
```

צפו ל-14 בדיקות שעוברות. רובן מתחברות ישירות לשרת שפועל בתוך התהליך.
בדיקת אובדן התעבורה מפעילה במקום זאת את מפענח JSON-RPC של ה-SDK מעל זרמי זיכרון
סוגרת את הפלט של השרת ללא תוצאת השלמה ופותחת
חיבור חדש. היא בודקת `SubscriptionLost`, האזנה מחדש, תמונת מצב עדכנית
לאחר שינוי שהוחמץ, ללא הפעלה חוזרת של אירועים ומסירה של אירועים חדשים.
בדיקות הניסיון החוזר מנתבות את השרת דרך `recording_relay` מ-
`wire_recorder.py`, משמיטות את ה- `add_task` תגובה, ומנסות שוב עם או בלי
ערך `operation_key`כתהליך
משנה עם `--record`, ואז בודקת את המעקב המתועד.

## תעדו מעקב תעבורה

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

כדי לתעד כל שרת stdio, בכל שפה, הציבו את המקליט לפני ה-
פקודה: `python wire_recorder.py --out trace.jsonl -- <server command>`.
ראו [הבחינו בין זרם ההאזנה לזרם הקריאה](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# קלט מרובה הלוך־ושוב ב-Python

השיעור הזה מיועד ל־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו להחזיר `input_required`, להגן על המצב, לקבל החלטה מהמשתמש, ול
נסות שוב עם הד מדויק של המצב. קראו את
[גבולות הזהות והשחזור של השיעור](../../README.md#protect-continuation-state).

## דרישות קדם והגדרה

השתמשו ב-Python 3.13.17. בספרייה זו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/ב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
הגרסאות המקובעות הן MCP SDK 2.3.0, Uvicorn 0.54.0 ו-httpx2 2.17.0.
גרסת ה-SDK המינימלית הנתמכת היא 2.0.0; הדוגמה הזאת משתמשת ביעד החדש יותר של המאגר.

## הריצו

```powershell
python -W error client.py
```

צפו ל־ `input_required: original request has ended`. הקלידו `brief` כאשר
תתבקשו, ואז צפו ל־ `complete: brief note about MCP`. חזרו על הפעולה עם `decline`
או `cancel`; צפו שלא תופיע הערה. הלקוח לעולם אינו מספק הסכמה באופן אוטומטי.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
python -W error server.py --http
```

במסוף אחר, באותה סביבה:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

האינטראקציה זהה. עצרו את השרת באמצעות Ctrl+C.

## הריצו את המעבדה במצב URL

`url_server.py` חושפת את `demo_forecast`, שאוספת מפתח API מומצא ב
דף loopback משלה. `url_client.py` מציג את כתובת ה-URL המדויקת ושואל לפני שהוא
פותח דפדפן, לעולם אינו שולף את כתובת ה-URL בעצמו, ומנסה שוב את הקריאה המקורית
כדי לקבל את התוצאה. קראו תחילה את
[מדריך השיעור](../../README.md#ask-in-the-browser-without-exposing-credentials)
תחילה.

```powershell
python -W error url_client.py
```

הקלידו `open`, התחברו לדף בתור `local-process`, הזינו מפתח כגון
`demo-key-12345`, ואז הקישו Enter במסוף. צפו ל־
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
הקלידו `decline` במקום זאת כדי לראות
`error: decline: the demo service isn't connected, so no forecast was fetched`.
הוסיפו `--no-browser` כדי להדפיס את כתובת ה-URL במקום לפתוח דפדפן.

עבור HTTP, השאירו את `python -W error url_server.py --http` פועל, ואז הריצו:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

התחברו לדף בתור `local-alice`, הזהות שהלקוח הזה שולח.

שני הלקוחות דוחים ערך `resultType` שהם אינם מזהים, במקום להתייחס אליו
כאל תוצאה מלאה; ראו את
[בדקו את resultType לפני שתפעלו](../../README.md#check-resulttype-before-you-act).

## אמתו

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

צפו לחמש בדיקות פרוטוקול שעוברות בהצלחה, `Ran 27 tests` כאשר `OK` עבור מצב URL
ו `resultType` בדיקות, וכן `preview_note` שהוא כלי.
השרתים שלהם וממתינים לתשובה מכל שרת HTTP לפני שהם מתחילים.
Inspector בודק גילוי; בדיקות לקוח ה-SDK בוחנות את כל סבב התקשורת.
ראו את [מקורות ה-API והראיות](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
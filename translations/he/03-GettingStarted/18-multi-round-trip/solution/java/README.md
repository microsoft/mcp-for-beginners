# לקוח Java לאיסוף באמצעות מצב URL

> השיעור הזה מתמקד ב- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

זהו מימוש Java של `url_client.py`, הלקוח מהשיעור על
[מעבדת מצב URL](../../README.md#run-the-url-mode-lab). הוא משתמש רק ב-
API (`io.modelcontextprotocol.modern`) של ה-
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
ומתקשר עם ה- `url_server.py`. אין שרת Java למעבדה הזו.

הלקוח מציג את שם השרת, את כתובת ה-URL המלאה ואת מארח היעד, ואז
מבקש רשות לפני שהוא פותח משהו. הוא אף פעם לא שולח בקשה לכתובת ה-URL עצמה, והוא
לומד מה קרה רק באמצעות ניסיון חוזר של הקריאה המקורית `tools/call`.

## דרישות מוקדמות

- Temurin JDK 25 (נבדק עם 25.0.5.1+2) ו-Maven 3.9.x.
- סביבת [פתרון Python](../python/README.md) שמריצה את
  `url_server.py` ואת בדיקת ההתאמה.

## בנייה ובדיקה

ב- `solution/java`:

```powershell
mvn -B -ntp verify
```

יש לצפות ל- `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` ול-
`BUILD SUCCESS`. תהליך הבנייה יוצר את `target/url-client.jar`.

## הפעלה

באמצעות STDIO, הלקוח מפעיל את `../python/url_server.py` עם `python` מתוך
ה- `PATH`. הפעילו את סביבת Python, ואז ב- `solution/java`:

```powershell
java -jar target/url-client.jar
```

הוסיפו את `--python <path>` כדי להשתמש במפרש אחר, `--no-browser` כדי להדפיס את ה-
URL במקום לפתוח דפדפן, או `--city` כדי לשנות את העיר.

הקלידו `open`. דפדפן ברירת המחדל שלכם יפתח את הדף. התחברו בתור `local-process`,
הזינו מפתח מומצא, למשל `demo-key-12345`, ובחרו באפשרות **התחברות**. חזרו אל
המסוף והקישו Enter.

עבור HTTP, הפעילו את השרת ב- `solution/python` כאשר הסביבה שלו פעילה:

```powershell
python -W error url_server.py --http
```

לאחר מכן, במסוף אחר ב- `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

הלקוח שולח `Bearer local-alice`, אז התחברו לדף בתור `local-alice`.
בהרצה הזו נעשה שימוש ב- `--no-browser`, והקשת Enter אחת בוצעה לפני שהדפדפן
סיים את השלב. הפורט ומזהה הקישור שונים בכל הרצה:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

הפעילו מחדש את השרת, הריצו שוב את הלקוח והקלידו `decline` כדי לראות בבירור תוצאה
שאינה הצלחה:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## אימות התאימות מול לקוח Python

כאשר סביבת Python פעילה, ב- `solution/java`, לאחר הבנייה:

```powershell
python -W error parity_check.py
```

יש לצפות ל- `Ran 6 tests` ול- `OK`. בכל תרחיש מופעל תהליך חדש של `url_server.py`,
מכיוון שהשרת זוכר מפתח שהתחבר. הסקריפט מקליד את התשובות של האדם ומתנהג כמו הדפדפן: הוא טוען את הדף ואז שולח את הטופס עם
התשובות
של הדף עצמו `Origin`. לא נפתח דפדפן אמיתי. הבדיקות מוכיחות:

- `test_http_open_connect_and_retry`: לאחר הסתרת הפורטים ומזהי הקישור, התמלילים של Java ו-Python זהים. שניהם מציגים הסכמה, ניסיון חוזר מוקדם, את שלב הדפדפן, ואז
  את
  הניסיון החוזר. `complete:`.
- `test_http_decline`: תמלילים זהים שמסתיימים ב- `error: decline:`.
- `test_http_unrecognized_answer_cancels`: תמלילים זהים; תשובה
  לא מוכרת מבטלת את הפעולה ולעולם לא פותחת את הדפדפן.
- `test_stdio_open_connect_and_retry`: תמלילים זהים באמצעות STDIO, עם
  ה- `local-process` התחברות.
- `test_unknown_result_type_is_invalid_not_complete`: פרוקסי משנה את ה-
  הסופי מ- `resultType` ל- `mystery`, ולקוח Java נכשל במקום
  להדפיס תוצאה.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: פרוקסי מסיר את ה-
  הסופי `resultType`, ולקוח Java מקבל את התוצאה כהשלמה.
  ראו [מה Java SDK עושה ומה אינו עושה כאן](#what-the-java-sdk-does-and-doesnt-do-here).

בדיקות JUnit שב- `UrlClientTest` מכסות בדיקת כתובות URL, המרה למילוט של תווי בקרה
ותווים דומים, הסכמה ומניעת פתיחה כפולה של קישור.

## שלבי התרגיל והראיות

אלה ששת השלבים בתרגיל התאימות של Java שבשיעור.

1. **פרסום `elicitation.url` בכל בקשה.** הלקוח רושם רק
   מטפל URL באמצעות `ToolSpec.urlElicitation`, וה-SDK יוצר את יכולות הלקוח של כל בקשה מתוך המטפלים הרשומים.
   מסרב לבקשה ללא `url_server.py`
   עם `elicitation.url` לפני שהוא יוצר `-32021` קישור, כך שגם הקריאה הראשונה וגם הניסיון החוזר המוקדם מוכיחים זאת.
   הצגת השרת, כתובת ה-URL המלאה והמארח, ולאחר מכן בקשת רשות
2. **ראו את.** ; התמלילים תואמים לאלה של לקוח Python.
   `UrlModeUser.consent`; התמלילים תואמים לאלה של לקוח Python.
3. **פתיחה רק לאחר `open`.** רק `open` קורא ל- `java.awt.Desktop.browse` (או
   מדפיס את כתובת ה-URL עם `--no-browser`). אין בלקוח נתיב קוד ששולח
   בקשה לכתובת ה-URL. `onlyOpenStartsTheBrowser` בודק את כלל ההסכמה.
4. **ניסיון חוזר של הקריאה המקורית.** כל `callOnce()` שולח בקשת JSON-RPC חדשה
   עם מזהה חדש. הניסיון החוזר משאיר את אותם ארגומנטים, את ה- `requestState`,
   המדויק ואת ה- `inputResponses.connect`. השרת מקבל את המצב החתום, שאותו הוא
   קושר למבצע הקריאה ולארגומנטים, ומשלים את הפעולה.
5. **דחיית `resultType`.** לא מוכר
   `test_unknown_result_type_is_invalid_not_complete` ה-SDK עושה זאת, כפי ש-
   `resultType` מראה. היעדר
6. **הוא פער ידוע, שמתואר בהמשך..** הדפסת אותן שורות כמו לקוח Python
   ארבע בדיקות התמליל `complete:` משוות את הפלט המלא, כולל שורות ה- `error: decline:` וה-

## .

- **מה Java SDK עושה ומה אינו עושה כאן:** `ToolSpec.callOnce()` האם עושה `CallToolResult` מחזיר או
  `InputRequiredResult`או
  `input_required` , ולכן הלקוח מבצע בעצמו את הסבבים ומדפיס כל שורת `call()` תוצאה, כמו לקוח Python.
  היה מבצע את הסבבים
  [עבורך באמצעות המטפל הרשום; ראו](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ביצוע הסבבים בעצמכם:** האם עושה
  כל בקשה מצהירה רק על מצבי האיסוף שיש להם מטפל. הלקוח הזה מצהיר על מצב URL בלבד. לקוח Python מצהיר על מצב טופס ועל מצב URL יחד, מכיוון שה-SDK שלו מפרסם את שניהם עבור קריאה חוזרת אחת.
  האם לא עושה
- **דחיית ערך:** חסר `resultType`. החל מ-2026-07-28, תוצאה
  כוללת `resultType`, ולקוח מתייחס לערך חסר כאל `complete` רק
  עבור שרתים מגרסאות קודמות. Java SDK 2.2.0 מפענח ערך חסר כ-
  `complete` עבור כל שרת, והרשומות המפוענחות אינן מציינות אם הערך
  היה חסר, ולכן הלקוח הזה אינו יכול להוסיף את הבדיקה. `url_client.py` דוחה אותו.
- **שונה במכוון:** סוף הקלט במסוף נחשב ל- `cancel`.
  לקוח Python נעצר עם `EOFError`.
- **שונה במכוון:** הלקוח מנתח כתובות URL באמצעות `java.net.URI`, שהוא
  מחמיר יותר מה- `urlsplit`של Python. הוא מבטל כתובת URL שאי אפשר `URI` לנתח.
  הוא קורא את המארח מתוך הסמכות הגולמית, ולכן גם מארחים שאינם ASCII מקבלים את אזהרת ה-
  Punycode.
- **לא מאומת:** פתיחת דפדפן אמיתי באמצעות `Desktop.browse`. הבדיקות האוטומטיות
  משתמשות ב- `--no-browser`, ולכן לא מופעל דפדפן.
- **לא מכוסה:** שרת Java במצב URL, מצב טופס, Tasks ותוספים אחרים
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
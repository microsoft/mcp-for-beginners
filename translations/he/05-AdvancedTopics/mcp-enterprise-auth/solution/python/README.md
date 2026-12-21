# אימות ארגוני ב-Python

> השיעור הזה מיועד ל [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הפעלת האצלת משתמש, הרחבת פרטי הכניסה של הלקוח ואת
ההרשאה בניהול ארגוני מול ספק זהויות מקומי, שרת הרשאות MCP מקומי ושני
שרתי MCP מקומיים. קראו את [סקירת השיעור](../../README.md) תחילה.

> [!CAUTION]
> אלה תשתיות הדגמה להוראה, לא קוד לייצור. הן חותמות על אסימונים באמצעות
> מפתחות ES256 זמניים שנוצרים בזיכרון, משתמשות בשעון קבוע ומנתבות בקשות
> "HTTP" באמצעות קריאות לפונקציות. הן לא מפרסמות JWKS, לא מחליפות
> מפתחות, לא מאחסנות סודות באופן מאובטח ולא פותחות שקע. בפריסות אמיתיות השתמשו בספק הזהויות שלכם ובתמיכת ה-OAuth של
> ערכת הפיתוח של MCP.

## דרישות קדם והגדרה

השתמשו ב-Python 3.13.17. בתיקייה הזו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS//Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
הגרסה הנעולה היחידה היא MCP SDK 2.3.0. היא מתקינה גם את PyJWT ואת `cryptography`, שבהם
משתמשות תשתיות ההדגמה כדי לחתום על אסימונים. כדי להריץ את הבדיקות באמצעות pytest, התקינו גם את
`"pytest>=9.2.0,<10"`. ספריית התקן של `unittest` פועלת גם היא ככלי להרצה.

## הרצה

```powershell
python -W error demo.py
```

ההדגמה מריצה שמונה תרחישים ומדפיסה דוח JSON אחד. הדוח לעולם אינו
מכיל אסימון. השוו אותו ל
[פלט הצפוי](../../README.md#expected-output).

כדי ליצור מחדש את תמלילי ה-HTTP שבתיקייה `../../transcripts`, הריצו:

```powershell
python -W error demo.py --write-transcripts
```

בדיקה משווה בין התמלילים שנשמרו לבין פלט חדש, לכן צרו אותם מחדש
בכל פעם שאתם משנים תשתית הדגמה.

## אימות

```powershell
python -W error -m pytest -q
```

או, בלי pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

צפו ל-33 בדיקות שעוברות. הן אינן זקוקות לרשת: בדיקה אחת משביתה שקעים
ומריצה כל תרחיש. כל בדיקה מסתיימת בביקורת שבודקת כל אסימון שהונפק או
התקבל מול מגבלות שנלקחו מהתצורה, כך שזרימה שמרחיבה את
הגישה תכשיל את הבדיקה שהריצה אותה. ראו
[אימות ההתנהגות](../../README.md#verify-the-behavior) כדי לראות אילו בדיקות ממופות
לכל קריטריון.

## מה יש בתיקייה הזו

| קובץ | מה הוא עושה |
| --- | --- |
| `idp.py` | ספק זהויות ארגוני. מאמת משתמשים, ואז מחליף אסימון מזהה באסימון ID-JAG (RFC 8693) במסגרת מדיניות קבוצות. |
| `authorization_server.py` | שרת הרשאות MCP עם מנפיק הכולל נתיב. תומך ב `authorization_code` עם PKCE, `refresh_token`, `client_credentials`ובהענקת אסימון JWT bearer עבור ID-JAG. דוחה אסימוני רענון אלא אם הוגדר אחרת. |
| `resource_server.py` | שכבת HTTP של שרת MCP. בודקת `typ`, `iss`, `aud`, היקף ואת `Mcp-Method` ואת `Mcp-Name` הכותרות, ומספקת מטא-נתונים של משאב מוגן. |
| `discovery.py` | בונה כתובות URL של מטא-נתונים לפי הסדר של SEP-2351 ובודקת את המטא-נתונים `issuer`. |
| `client.py` | שלושת הלקוחות: האצלת משתמש, שירות וסוכן EMA. בנוסף, בדיקת RFC 9207, משא ומתן על הרחבות, חלופה ופרטי כניסה המשויכים למנפיק. |
| `world.py` | מחברת את הגורמים לעולם אחד בזיכרון, מנתבת בקשות לפי מארח ונתיב ומסרבת לכל מארח שאינו בבעלותה. |
| `tokens.py` | פונקציות עזר לחתימה ולאימות של JWT, לשימוש בהוראה בלבד. |
| `wire.py` | טיפוסי בקשות ותגובות פשוטים דמויי HTTP. |
| `asgi.py` | מתאם ASGI שמאפשר לספקי ה-OAuth של ערכת הפיתוח של MCP לקרוא לתשתיות ההדגמה בתוך אותו תהליך. |
| `demo.py` | מריץ את התרחישים, מדפיס את הדוח ומציג את התמלילים. |
| `test_enterprise_auth.py` | הבדיקות. |

## נסו הגדרה אחרת של תשתית ההדגמה

`world.build_world()` מקבלת ארגומנטים עם שמות שמשנים דבר אחד בכל פעם.
לדוגמה, השביתו את פרופיל ID-JAG במטא-נתונים של שרת ההרשאות
והגדירו לסוכן EMA לקוח חלופי. מתוך התיקייה הזו:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

פלט צפוי:

```text
200 ['fallback:authorization_code']
```

ללא `fallback=`, הסוכן מעלה חריגה `ExtensionUnavailable` לפני שהוא שולח
בקשת אסימון כלשהי. קראו את `build_world` ב- `world.py` להגדרות האחרות, כגון
כמו `metadata_location`, `issue_refresh_tokens`, `include_iss`, וכן
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
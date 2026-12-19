# מדיניות שער ב-Python

> השיעור הזה מכוון אל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הפעילו שער מדיניות, שרת MCP וספק דמה בממשק loopback, ואז
צפו בלקוח מארח משקף כותרות, מעלה רמות היקף, מעביר trace ומנסה שוב כתיבה
שאיבדה את תגובתה בבטחה. קראו את [סקירת השיעור](../../README.md) תחילה.

## דרישות קדם והגדרה

השתמשו ב-Python 3.13.17. בתיקייה זו:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS/Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
ההצמדה היחידה היא MCP SDK 2.3.0. המעבדה מייבאת גם את `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, וגם את `opentelemetry-api`, אשר
מותקנים על ידי גרסת SDK זו.

## הפעלה

```powershell
python -W error client.py
```

הלקוח מפעיל את הספק, את שרת MCP ואת השער ביציאות loopback פנויות,
מריץ תהליך הדרכה אחד ומדפיס חמש שורות JSON. השוו אותן
אל ה [פלט הצפוי](../../README.md#run-the-lab).

כדי להשאיר את המחסנית פועלת ולשלוח בקשות משלכם, הריצו
`python gateway.py --port 8765`. הוא מדפיס את כתובת ה-URL של השער ואת מנפיק המעבדה,
ופועל עד שתלחצו Ctrl+C. בטרמינל אחר בתיקייה זו, הנפיקו
אסימון מעבדה עבור השער:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

שלחו אותו בתור `Authorization: Bearer <token>` עם כותרות הניתוב שה
שיעור מתאר. השער דוחה כל בקשה שיש בה `Origin` כותרת,
לכן השתמשו בלקוח שאינו דפדפן, כגון `curl`.

## קבצים

| קובץ | מה הוא מכיל |
| --- | --- |
| `gateway.py` | שער המדיניות, ה `running_stack()` מסייע, ותקלת התגובה שנשמטה. |
| `server.py` | `MCPServer` עם `get_forecast` ו `book_slot`, ה `BookingStore`, וכן ה `ProviderStub`. |
| `client.py` | `HostClient`: שיקוף כותרות, העלאת רמה מוגבלת, הקשר trace וניסיונות חוזרים בטוחים. |
| `tokens.py` | מנפיק המעבדה: אסימוני HS256, היררכיית היקפים, הסכמה והחלפת קוד באמצעות `iss`. |
| `tracing.py` | W3C `traceparent` ניתוח, סינון baggage ויומן span בזיכרון. |
| `test_gateway.py` | 44 בדיקות המקובצות לפי קריטריון. |

## אימות

```powershell
python -W error -m unittest -v test_gateway
```

צפו ל-44 בדיקות שעוברות. הן לא מקוונות ומאזינות רק ב- `127.0.0.1` ב-
יציאות זמניות. `python -m pytest -q` מריץ את אותן בדיקות.

| מחלקת בדיקה | קריטריון |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, וגרסת הפרוטוקול תואמות לגוף; `tools/list` ללא `Mcp-Name` עובר. |
| `McpParamTests` | תקפה `Region` הערה, הערות לא תקפות ואי-התאמה בין הכותרת ל/גוף. |
| `AuthorizationTests` | כשלים במנפיק, בקהל היעד, בתפוגה ובחתימה (401) נפרדים מכשלים בהיקף (403); כותרות לעולם אינן מעניקות הרשאה. |
| `StepUpTests` | אתגר, הסכמה, איחוד היקפים, ניסיון חוזר אחד, סירוב, ניסיונות חוזרים מוגבלים ו-RFC 9207 `iss`. |
| `TraceTests` | אותו מזהה trace וקישורי parent דרך הספק, תוך שמירה על `tracestate`, והשמטת baggage רגיש. |
| `DroppedResponseTests` | מזהה בקשה חדש עם אותו מפתח פעולה יוצר הזמנה אחת. |
| `DemoTests` | `client.py` מדפיס את הפלט המתועד בשיעור. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
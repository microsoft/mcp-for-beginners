# ליבה חסרת מצב ב-Python

השיעור הזה תואם ל- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על גילוי, מטא-נתונים לכל קריאה, מזהים מפורשים והרשאה בין העתקים
. קראו את [השיעור ואת האזהרה לגבי זהות לשימוש מקומי בלבד](../../README.md)
לפני הפעלת מצב HTTP.

## דרישות מקדימות והתקנה

השתמשו ב-Python 3.13.17. צרו והפעילו בספרייה זו סביבה וירטואלית,
ואז התקינו את הגרסאות המדויקות:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS,/ב-Linux, הפעילו באמצעות `source .venv/bin/activate` במקום זאת.
הגרסאות המקובעות הן MCP SDK 2.3.0, Uvicorn 0.54.0 ו-httpx2 2.17.0.
גרסת הבסיס הנתמכת של ה-SDK היא 2.0.0; גרסה 2.3.0 היא יעד המאגר.

## הריצו

```powershell
python -W error client.py
```

צפו לגילוי של `2026-07-28`, לדחיית ה
גרסה הלא נתמכת במכוון (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, וכן
`Documents: guide`. שתי קריאות STDIO מדווחות על העתק `stdio`.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
python -W error server.py --http
```

במסוף אחר, באותה סביבה:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

צפו להעתקים שונים בעת יצירה והמשך, וכן ל- `Documents: guide`.
עצרו את השרת באמצעות Ctrl+C.

השער מעביר מקטעי תגובה מיד, כולל אישורי
מנוי. רק ל- `subscriptions/listen` אין פסק זמן לקריאה; קריאות רגילות
שומרות על פסק זמן של חמש שניות מול השרת במעלה הזרם. הוא סוגר את תגובת השרת במעלה הזרם
כאשר הזרם במורד הזרם מסתיים. ראו את [שיעור 3.19](../../../19-subscriptions/README.md)
לאירועי שינוי ולהאזנה מחדש; הקטלוג של הסל הזה אינו משתנה.
גרסת השרת המפורשת מספקת את מטא-נתוני הזהות המומלצים של התגובה
. זהות זו לעולם אינה מחליפה את פרטי הגישה המשמשים להוראה.

## אמתו

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

צפו לחמישה מבחנים שעוברים ולשני כלים שמוצגים ברשימה. המבחנים מפעילים ועוצרים את השרתים שלהם
עצמם. מקור ה-API ומגבלות הראיות מופיעים ב- [שיעור](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
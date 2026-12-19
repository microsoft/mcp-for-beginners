# ליבה חסרת מצב עם .NET

השיעור הזה מתמקד ב־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על גילוי אמיתי, מטא־נתונים לכל בקשה, ידיות מפורשות ועל היבטים חוצי־עותקים של
הרשאה. קראו את [השיעור ואת האזהרה לגבי זהות מקומית בלבד](../../README.md)
לפני הפעלת מצב HTTP.

## דרישות מקדימות והגדרה

השתמשו ב־.NET SDK 10.0.404 וב־Python 3.13.17 עבור מריץ הבדיקות של הספרייה הסטנדרטית.
בתיקייה הזו:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ו־ `ModelContextProtocol.AspNetCore` מקובעים לגרסה
2.4.1, המכוון ל־ `net10.0`. רף התמיכה המינימלי של ה־SDK הוא 2.0.0; הדוגמה הזו משתמשת ב־
ביעד החדש יותר של המאגר. הקומפילציה מתייחסת לאזהרות כשגיאות.

## הריצו

```powershell
dotnet run --no-build -- --client
```

צפו ל־ `Discovered 2026-07-28`, לשמות של שני הכלים ולתוצאה הכוללת `guide`.
הלקוח מקבע את גרסת המפרט ומבצע גילוי אמיתי ללא חזרה לתאימות לאחור.

למצב HTTP, השאירו את השרת הזה פועל:

```powershell
dotnet run --no-build -- --http
```

במסוף אחר:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

צפו לתוצאת JSON הכוללת `guide`. הבדיקות מוודאות שהיצירה וה
ההמשך משתמשים בהעתקים שונים. עצרו את השרת באמצעות Ctrl+C.

## ודאו

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

שחמש בדיקות עברו וששני כלים מופיעים ברשימה. הבדיקות מפעילות ומפסיקות את
השרתים שלהן. מקור המידע של ה־API ומגבלות הראיות מפורטים ב [שיעור](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
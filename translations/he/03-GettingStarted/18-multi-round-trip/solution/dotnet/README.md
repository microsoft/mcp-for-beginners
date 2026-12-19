# קלט עם כמה סבבי הלוך ושוב ב־.NET

השיעור הזה מתמקד ב־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על `InputRequiredException`, מצב מוגן מוגבל בזמן ו־SDK
מטפל בהנחיית משתמש שמבקש החלטה אמיתית מהמשתמש. קראו את
[גבולות הזהות וההפעלה החוזרת](../../README.md#protect-continuation-state).

## דרישות מוקדמות והגדרה

השתמשו ב־.NET SDK 10.0.404 וב־Python 3.13.17 עבור מריץ הבדיקות של הספרייה הסטנדרטית.
בספרייה הזו:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` ו־ `ModelContextProtocol.AspNetCore` מקובעים לגרסה
2.4.1, המיועד ל־ `net10.0`. רף התמיכה של ה־SDK הוא 2.0.0; בדוגמה הזו נעשה שימוש ב־
יעד המאגר החדש יותר. הקומפילציה מתייחסת לאזהרות כשגיאות.

## הפעילו

```powershell
dotnet run --no-build -- --client
```

צפו ל־ `input_required: original request has ended`. הקלידו `brief` כאשר
תתבקשו, ואז צפו ל־ `complete: brief note about MCP`. חזרו על הפעולה עם `decline`
או `cancel`; צפו שלא תופיע הודעה. ה־SDK מחזיר את המצב ומנסה שוב רק לאחר שה־
מטפל ההנחיה מחזיר את החלטת המשתמש.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
dotnet run --no-build -- --http
```

במסוף אחר:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

האינטראקציה זהה. עצרו את השרת באמצעות Ctrl+C.

## אמתו

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

צפו לחמש בדיקות שעוברות ולכלי ה־ `preview_note` כלי. הבדיקות מפעילות ועוצרות
את השרתים שלהן. Inspector בודק גילוי; בדיקות לקוח ה־SDK בוחנות
את התהליך המלא הלוך ושוב. ראו את [מקורות ה־API והראיות](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
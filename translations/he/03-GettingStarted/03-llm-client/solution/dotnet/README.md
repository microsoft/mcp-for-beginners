# הרץ את הדוגמה הזו

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) עם ה־C הרשמי# SDK 2.4.1.

הריצו לקוח .NET שמחבר מודל לשרת מחשבון מקומי.

## מה תלמדו

המירו כלי MCP להגדרות כלים של מודל והפעילו כלי שנבחר.

## דרישות מוקדמות

> [!NOTE]
> פרסו מודל פעיל כגון `gpt-5.1` ב-Microsoft Foundry והגדירו את
> נקודת הקצה שלו, מפתח ה-API ושם הפריסה.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

השתמשו ב- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (סביבת זמן ריצה 10.0.15).
השתמשו בשכפול מלא של המאגר והפעילו פקודות מתוך הספרייה הזו. בקשות לספק
עשויות להיות כרוכות בחיובים. ההנחיה הקבועה לתרגיל החשבון והגדרות הכלים
נשלחות לספק המודל; אם תשנו אותן, השתמשו בדוגמאות שאינן רגישות.
ארגומנטים של קריאות לכלים מודפסים, לכן בדקו את הפלט לפני שתשתפו אותו.

לקוח MCP מקבע את גרסת הפרוטוקול `2026-07-28` כדי שגילוי ומטא-נתונים לכל בקשה לא יחזרו בשקט ללחיצת יד מדור קודם. לקוח OpenAI קורא למודל ישירות; הדוגמה הזו אינה משתמשת בדגימה של MCP ביוזמת השרת.

## בניית השרת

הלקוח מפעיל את שרת .NET המהודר מתוך `02-client/solution/server`לכן יש לבנות אותו תחילה:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## התקנת ספריות

```sh
dotnet restore
```

פעולה זו מתקינה את לקוח OpenAI .NET ואת SDK של Model Context Protocol.

## הפעלה

```sh
dotnet run
```

עם מודל שבוחר בכלי `add` בדקו את שמו ואת הארגומנטים שלו ואז
הזינו `y` כדי לאשר. סירוב או קלט לא אינטראקטיבי גורמים לכישלון בטוח. הפלט
עשוי להיראות כך; הבחירה והתגובה של המודל עשויות להשתנות.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

הלקוח מציג את כלי השרת, מספק למודל את ההגדרות שלהם,
ומדפיס את התוצאה כשהמודל בוחר בכלי. הדוגמה הזו אינה שולחת
את תוצאת הכלי חזרה למודל לקבלת תגובה נוספת.

## בדיקה ללא פרטי גישה לענן

משכפול מלא של המאגר, פעלו לפי [הוראות הבדיקה של .NET](../../../tests/dotnet/README.md). חבילת הבדיקות מפעילה נקודת קצה מקומית מדומה של מודל, בודקת את הגדרת הכלי שנוצרה ומוודאת שקריאה לכלי נדחית בקלט לא אינטראקטיבי. היא אינה מבצעת קריאות לענן ואינה זקוקה לפרטי גישה.

הפעלה חיה של Microsoft Foundry דורשת פרטי גישה ופריסה פעילה.
המודל המדומה אינו מאמת הרשאה לענן או זמינות של מודל.

## פתרון בעיות

אם הלקוח אינו מצליח להפעיל את השרת שלו, בדקו ש- `dotnet build` הסתיים ב-
תיקיית השרת. במקרה של שגיאות ספק, בדקו את נקודת הקצה ואת שם הפריסה,
ואת מפתח ה-API באותו מסוף; אל תשתפו את המפתח.

## בדקו את הבנתכם

האם המודל המדומה הלא מקוון מאמת גישה לפריסת הענן שלכם? לא. הוא בודק את
הלקוח ואת שרת MCP בלי לבצע בקשת ענן.

## סיכום

הלקוח מספק למודל הגדרות של כלי MCP וקורא לשרת.

## מה הלאה

המשיכו עם [באמצעות שרת ב-VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
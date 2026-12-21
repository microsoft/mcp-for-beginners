# שימוש בשרת מתוך מצב Agent של GitHub Copilot

השיעור הזה מתבסס על [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל זמן ההתקנה.
**דרישות קדם:** [יצירת לקוח](../02-client/README.md), שרת MCP מקומי
, Visual Studio Code וההרחבה GitHub Copilot.
התרגיל משתמש ב-Node.js 26.14.0 LTS ובשכפול מלא של המאגר.

**מסלול הלמידה:** [הקודם: לקוח עם LLM](../03-llm-client/README.md) |
[הבא: תעבורת stdio](../05-stdio-server/README.md).

Visual Studio Code עם GitHub Copilot הוא מארח MCP. המארח יוצר
לקוח MCP לכל שרת, וכך הכלים של אותו שרת זמינים בעורך
שלכם. לדוגמה, שרת GitHub MCP יכול לאפשר לכם לעבוד עם GitHub באמצעות
הנחיות, במקום להקליד כל פקודה במסוף.

## סקירה כללית

בשיעור הזה נלמד כיצד לחבר שרת MCP למפגש Copilot ב-
Visual Studio Code.

## יעדי הלמידה

בסוף השיעור תוכלו:

- להשתמש בשרת MCP דרך Visual Studio Code.
- להפעיל יכולות כמו כלים באמצעות GitHub Copilot.
- להגדיר את Visual Studio Code כך שימצא וינהל את שרת ה-MCP שלכם.

## שימוש

השתמשו בממשק VS Code כדי להוסיף את השרת למפגש Copilot. בדקו את הפקודה
ואת ההרשאות של השרת לפני הפעלתו.

### דוגמאות מממשק קודם

צילומי המסך האלה מציגים ממשק קודם. פעלו לפי השלבים העדכניים
שלהלן עבור מפגשי Copilot.

![תפריט מצב הצ'אט הקודם, שבו Agent נבחר.](../../../../translated_images/he/chat-mode-agent.729a22473f822216.webp)
![בורר הכלים הקודם, שבו מוצגים הכלים של שרתי fetch ו-memory.](../../../../translated_images/he/agent-mode-select-tools.522c7ba5df0848f8.webp)
![רשימת השרתים הקודמת, שבה שרתי fetch ו-memory מוצגים כלא פועלים.](../../../../translated_images/he/mcp-list-servers.fce89eefe3f30032.webp)

בחלקים הבאים נדון עוד בשימוש בממשק החזותי.

## הגישה

כך עלינו לגשת לנושא, ברמה הכללית:

- להגדיר קובץ שיאתר את שרת ה-MCP שלנו.
- להפעיל/ולהתחבר לשרת כדי להציג את היכולות שלו.
- להשתמש ביכולות האלה דרך ממשק GitHub Copilot Chat.

מצוין, עכשיו כשאנחנו מבינים את התהליך, ננסה להשתמש בשרת MCP דרך Visual Studio Code בתרגיל.

## תרגיל: שימוש בשרת

בתרגיל הזה נגדיר את Visual Studio Code כך שימצא את שרת ה-MCP שלכם, כדי שיהיה אפשר להשתמש בו מממשק GitHub Copilot Chat.

### -1- בניית השרת

בדוגמה הזו מניחים שפתחתם את המאגר הזה ב-VS Code, והיא מתחילה ב-
[שרת TypeScript הראשון](../01-first-server/solution/typescript/README.md).
בנו את השרת קודם, בתיקיית הפרויקט שלו:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- הוספת השרת ל-Copilot

1. במפגש צ'אט של VS Code, בחרו ב- **Copilot** כיעד למפגש.
1. פתחו את לוח הפקודות, הפעילו את **MCP: Add Server**, ובחרו באפשרות **Command
   (stdio)**.
1. הזינו `node` ואחריו את הנתיב המוחלט אל קובץ
   `01-first-server/solution/typescript/build/index.js` שנבנה בעותק המאגר שלכם.
   אם הנתיב מכיל רווחים, הקיפו אותו במירכאות.
1. תנו לשרת שם `hello-mcp`, ובחרו באפשרות **Global** > **Copilot Global**.
   בדקו את בקשת האמון בשרת לפני שתאשרו אותה.

ההגדרה המודרכת משתמשת בתצורה המקורית של Copilot. הפורמט הישן של
`.vscode/mcp.json` `servers` מנוהל על ידי העורך ושייך ל-
Local harness שהוצא משימוש; אפשר להעביר ערכים קיימים שעומדים בתנאים, אך
לא מומלץ להשתמש בו כברירת מחדל בהגדרת Copilot חדשה. עיינו ב-
[מדריך התצורה](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
למידע על שיתוף בסביבת עבודה ועל תאימות.

### -3- הפעלת כלי

1. בקשו מ-Copilot להשתמש ב- `hello-mcp` כלי החיבור כדי לחבר 22 ו-1.
1. בדקו ואשרו את הקריאה לכלי, אם תתבקשו. עיינו בפרטי הקריאה לכלי
   כדי לוודא שנעשה שימוש בכלי `add` ושהוא החזיר 23.

אם השרת לא מופעל, בדקו את הנתיב המוחלט וודאו ש- `node` נמצא ב-
PATH שלכם, ובדקו את פלט השרת דרך **MCP: List Servers**. לקבלת
עזרה נוספת, עיינו ב- [פתרון בעיות ב-MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## משימה

הוסיפו את השרת ל-Copilot, קראו לכלי שלו `add` ובדקו את התוצאה.
לאחר מכן השביתו את השרת כשאין לכם עוד צורך בו.

## פתרון

[פתרון](./solution/README.md)

## נקודות עיקריות

אלה הנקודות העיקריות של הפרק:

- Visual Studio Code עם GitHub Copilot הוא מארח שיוצר לקוח עבור
  כל שרת MCP שאליו הוא מתחבר.
- ממשק GitHub Copilot Chat הוא הדרך שבה אתם מקיימים אינטראקציה עם השרתים.
- התצורה המקורית של Copilot שונה מהפורמט הישן, המנוהל על ידי העורך.
  אל תשימו מפתחות API בקובצי תצורה משותפים.

## בדקו את הבנתכם

למה חשוב לבדוק את הקריאה לכלי ולא רק את תגובת הצ'אט? פרטי הקריאה לכלי
מראים איזה כלי MCP הופעל ומה הוא החזיר.

## דוגמאות

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../samples/csharp/README.md)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../samples/python/README.md)

## משאבים נוספים

- [התיעוד של Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## מה הלאה

- הבא: [יצירת שרת stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
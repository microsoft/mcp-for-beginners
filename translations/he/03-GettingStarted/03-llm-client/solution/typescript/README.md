# הרצת הדוגמה

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הלקוח הזה משתמש במודל שפה גדול (LLM) מספק: הוא מציג את הכלים של
שרת ה-MCP, מעביר אותם למודל ומפעיל את הכלי שהמודל בוחר.

## מה תלמדו

להעביר הגדרות של כלי MCP למודל ולהפעיל את הכלי שבחר.

## דרישות קדם

נדרשים [Node.js](https://nodejs.org/) 26.14.0 LTS ופריסת מודל ב-
Microsoft Foundry (Azure OpenAI). השתמשו בגרסת LTS נתמכת של Node.js.
הריצו את הפקודות שלהלן מהספרייה הזו. בקשות לספק עשויות להיות כרוכות בחיובים.

## -1- התקנת התלויות

```bash
npm ci
```

## -2- הגדרת Microsoft Foundry

לבדיקה במצב לא מקוון, הריצו `npm test`. הפקודה בונה את הדוגמה ומדמה את נקודת הקצה של המודל
ב-localhost, ובודקת אישור ודחייה במצב לא אינטראקטיבי. הבדיקה הזו
אינה מאמתת פריסה פעילה של Microsoft Foundry.

פרסו מודל פעיל כגון `gpt-5.1` ב-Microsoft Foundry, ואז הגדירו:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

ב-PowerShell, הגדירו את אותם ערכים באמצעות:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

החליפו את מצייני המיקום בערכים משלכם. `AZURE_OPENAI_DEPLOYMENT` הוא
שם הפריסה, שעשוי להיות שונה משם המודל. אל תכניסו מפתחות למאגר הקוד.
ספק השירות מקבל את ההנחיה ואת תיאורי הכלים. השתמשו בדוגמאות שאינן רגישות
ובדקו את מדיניות הטיפול בנתונים של ספק השירות.

## -3- בניית הדוגמה

```bash
npm run build
```

## -4- הפעלת הלקוח

```sh
npm run client
```

הלקוח מפעיל את השרת (`build/index.js`) באמצעות הקלט הסטנדרטי ו
הפלט (stdio) ומסיים כשהוא מסיים. התוצאה אמורה להיות דומה לזו:
אם המודל בוחר כלי, בדקו את שמו ואת הארגומנטים שלו והקלידו `y` כדי
לאשר אותו. דחייה או קלט לא אינטראקטיבי גורמים לכישלון סגור. ייתכן שהמודל
ישיב בלי לבחור כלי.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

הדוגמה הזו מציגה את תוצאת הכלי; היא לא שולחת את התוצאה בחזרה אל
המודל לקבלת תשובה סופית. היומנים כוללים את הארגומנטים ואת התוצאות של הכלים, לכן השתמשו ב
קלטים שאינם רגישים ובדקו את היומנים לפני שתשתפו אותם.

## פתרון בעיות

אם הלקוח מדווח שנדרשים `AZURE_OPENAI_ENDPOINT` וגם
`AZURE_OPENAI_API_KEY` נדרשים, הגדירו את שניהם במסוף שבו אתם מריצים
את הלקוח. אם לא ניתן למצוא את הפריסה, בדקו את נקודת הקצה ואת
`AZURE_OPENAI_DEPLOYMENT` מול פריסת Foundry שלכם.

## בדקו את הבנתכם

האם הבדיקה הלא מקוונת מוכיחה שפריסת Foundry שלכם פועלת? לא. היא מדמה את
נקודת הקצה של המודל ואינה בודקת הרשאות בענן.

## סיכום

המודל בוחר כלי ולקוח MCP מפעיל אותו.

## השלב הבא

המשיכו אל [באמצעות שרת ב-VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
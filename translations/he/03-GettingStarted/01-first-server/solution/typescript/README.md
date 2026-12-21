# הרצת הדוגמה הזו

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## מה תלמדו

להפעיל שרת ולבדוק את הכלי, המשאב וההנחיה שלו.

## דרישות מוקדמות

נדרשת התקנת [Node.js](https://nodejs.org/) 26.14.0 LTS, שכוללת את `npm` ואת `npx`. השתמשו במהדורת LTS נתמכת.
הדוגמה הזו מלווה את [השרת הראשון שלכם](../../README.md). היא מספקת
כלי חיבור, משאב ברכה והנחיית סקירת קוד. הריצו את הפקודות
הבאות מתוך התיקייה הזו.

## מושגים

כלי מבצע פעולה, משאב מספק נתונים, והנחיה מספקת
הודעה לשימוש חוזר. Stdio מעביר הודעות MCP דרך זרמי הקלט והפלט הסטנדרטיים של
התהליך.

## 1. התקנת התלויות

```bash
npm ci
```

## 2. בניית הדוגמה

```bash
npm run build
```

הפקודה הזו מקמפלת את `src/index.ts` אל תוך `build/index.js`.

## 3. הפעלת הדוגמה

```bash
npm start
```

השרת משתמש בתעבורת stdio, ולכן הוא לא מדפיס דבר וממתין ללקוח בקלט הסטנדרטי. לחצו על `Ctrl+C` כדי לעצור אותו.

## 4. בדיקת הדוגמה

אין צורך להשאיר את השרת משלב 3 פועל: Inspector מפעיל עותק משלו של השרת. הריצו את הפקודה הבאה:

```bash
npm run inspector
```

הפעולה הזו אמורה להפעיל שרת אינטרנט עם ממשק חזותי שמאפשר לבדוק את הדוגמה.

לאחר שהשרת מתחבר:

- נסו להציג את רשימת הכלים ולהפעיל את `add`, עם הארגומנטים 2 ו־4, והתוצאה שתתקבל אמורה להיות 6.
- עברו אל המשאבים ותבניות המשאבים ובחרו ב `greeting`, הקלידו שם, ותוצג ברכה הכוללת את השם שסיפקתם.
- עברו אל ההנחיות ובחרו ב `review-code`, הקלידו קוד כלשהו, ותוצג הנחיה המבקשת לסקור אותו.

### בדיקה במצב CLI

Inspector שהפעלתם הוא יישום Node.js. אפשר להפעיל אותו גם במצב CLI באמצעות הפקודה הבאה:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

הפקודה הזו מציגה את כלי השרת. הפלט כולל `add` עם קלטים מספריים
`a` ו `b` כקלטים, בדומה לדוגמה הבאה; ייתכן שיופיעו מטא־נתונים נוספים:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

כדי להפעיל כלי, הקלידו:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

הטקסט המוחזר כולל `3`, בדומה לדוגמה הבאה; ייתכן שיופיעו מטא־נתונים
נוספים:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

כדי לקרוא את משאב הברכה, הקלידו:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

התוכן המוחזר כולל ברכה, בדומה לדוגמה הבאה; ייתכן שיופיעו מטא־נתונים
נוספים:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> קראו עוד על [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## פתרון בעיות

אם רישום npm שלכם לא מוצא את Inspector 2.18.0, השתמשו בהוראות
[לבנייה מקוד המקור](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
כדי לבנות במקום זאת את ממשק שורת הפקודה שלו. ממשק שורת הפקודה שנבנה מקוד המקור נפרד מממשק האינטרנט.

## בדקו את הבנתכם

האם Inspector זקוק לכך שהשרת משלב 3 ימשיך לפעול? לא. Inspector
מפעיל שרת משלו.

## סיכום

השרת חושף כלי, תבנית משאב והנחיה באמצעות stdio.

## מה הלאה

המשיכו עם [הלקוח הראשון שלכם](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# מטלת אפליקציית אבן-נייר-ומספריים

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

זהו שלד התחלתי ל-stdio, ולא אוסף קבצים להעתקה לפרויקט אחר.

## מה תלמדו

הרחב את אופן הצגת התוצאה של כלי באפליקציית MCP.

## דרישות מקדימות

עיינו ב [שיעור MCP Apps](../../README.md) והשתמשו ב-Node.js 26.14.0 LTS
עם שיבוט מלא של המאגר.

## בנייה והפעלה

מתיקייה זו:

```sh
cd my-app
npm ci
npm run build
```

מתוך `my-app`, הגדר מארח מודרני התומך ב-MCP Apps כדי להפעיל את השרת
עם `node --import tsx main.ts`, או השתמש ב-Inspector כדי להפעיל אותו ולבצע בו קריאות:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

התוצאה מציינת ניצחון, הפסד או תיקו; בחירת השרת אקראית.
המארח או Inspector מפעיל את השרת באמצעות קלט ופלט סטנדרטיים
(stdio), ולכן אין להריץ בנפרד `npm start` עבור החיבור הזה.

## הרחבת האפליקציה

ה- `play-rps` כלי המקשר אל המשאב המצורף `ui://get-time/mcp-app.html` משאב.
הרחב את הצגת התוצאות ב- `src/mcp-app.ts`, ואז בנה מחדש. השתמש ב-
[דוגמת HTTP מלאה](../../code/typescript/README.md) כדי להתחבר אל ה-
מארח הדפדפן הכלול במקום להגדיר מארח stdio למחשב שולחני.

## פתרון בעיות

אם משאב ממשק המשתמש לא נטען, בנו מחדש מתוך `my-app` כדי ליצור את ה-HTML שלו.
אם לא ניתן להתקין את Inspector מהמאגר שלכם, עיינו ב
[חלופת הבנייה מקוד המקור](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## בדקו את הבנתכם

האם ערכת ההתחלה של stdio כוללת את מארח הדפדפן? לא. השתמשו בדוגמת ה-HTTP המקושרת
ובמארח שלה לבדיקות בדפדפן.

## סיכום

המארח מציג משאב אפליקציה המקושר אל ה `play-rps` כלי.

## מה הלאה

השוו את השינויים שלכם עם ה [דוגמה מלאה של HTTP](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
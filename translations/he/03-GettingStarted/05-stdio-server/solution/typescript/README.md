# שרת stdio של TypeScript

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הפעילו שרת MCP מקומי שמתקשר באמצעות קלט ופלט סטנדרטיים.
המארח מפעיל את השרת כתהליך משנה ומחליף בקשות ותגובות מובנות של JSON-RPC
דרך הזרמים האלה.

## מה תלמדו

לגלות כלים ולהפעיל אותם באמצעות תעבורת stdio.

## דרישות קדם

השתמשו ב-Node.js 26.14.0 LTS וב-SDK המודולרי 2.4.0.
הדוגמה הזו מלווה את [שיעור stdio](../../README.md).

## הגדרה והרצה

מהספרייה הזו:

```sh
npm ci
npm run build
npm run inspector
```

בחרו ב-Inspector את עידן הפרוטוקול המודרני. לבדיקה באמצעות CLI בלבד:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

רשימת הכלים כוללת `add`, `multiply`, `get_greeting`, וכן `get_server_info`.
לדוגמה, `add` כאשר `a` מוגדר ל- `2` ו- `b` מוגדר ל- `3` מחזיר
`2 + 3 = 5`.

אם מאגר החבילות שלכם לא מצליח למצוא את Inspector 2.18.0, השתמשו ב-
[ההוראות לבנייה מקוד המקור](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
כחלופה לשימוש ב-CLI בלבד.

הפעילו `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, וכן `get_server_info()`.
`serveStdio(createServer)` מטפל בגילוי ובמעטפות בקשות מודרניות
(המידע הנלווה לכל בקשה). ה-SDK מוסיף שדות wire `resultType`
ושדות מטמון לתיאור שלמות התגובה והשימוש החוזר בה; המתקשרים אינם
מאתחלים הפעלת MCP. אבחון בעת ההפעלה נשלח אל stderr, לעולם לא אל stdout.

`npm start` ממתין לקלט JSON-RPC ואינו פותח יציאת HTTP. מארח
מפעיל בדרך כלל את התהליך הזה בעצמו. השתמשו במארח שתומך ב- `2026-07-28`
גילוי והצמידו לגרסה הזו במקום להניח שזו ברירת המחדל של ה-SDK.

## פתרון בעיות

אם Inspector לא מצליח להפעיל את השרת, ודאו ש- `npm ci` ו- `npm run build`
הושלמו בספרייה הזו לפני שתנסו שוב.

## בדקו את הבנתכם

האם `npm start` פותח יציאת HTTP? לא. השרת ממתין להודעות stdio.

## סיכום

מארח MCP מפעיל את השרת כתהליך משנה ומחליף הודעות באמצעות stdio.

## מה הלאה

המשיכו אל [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
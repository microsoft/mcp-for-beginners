# קלט מרובה סבבים ב-TypeScript

השיעור הזה מתמקד ב־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו להשתמש בעוזרי elicitation מטיפוס, במצב חתום, בקלט מפורש מהמשתמש ובניסיון חוזר
עם מזהה חדש. קראו את [גבולות הזהות וההפעלה החוזרת](../../README.md#protect-continuation-state).

## דרישות מוקדמות והגדרה

השתמשו ב-Node.js 26.14.0 וב-Python 3.13.17 עבור מריץ הבדיקות מהספרייה התקנית.
בספרייה הזו:

```powershell
npm ci
npm run build
```

חבילות הלקוח המודולרי/השרת/וחבילות הליבה מקובעות לגרסה 2.4.0, מתאם Node לגרסה
2.1.2,‏ Zod לגרסה 4.6.7 ו-TypeScript לגרסה 6.0.3. גרסת הבסיס הנתמכת של ה-SDK המודולרי
היא 2.0.0; הדוגמה הזו משתמשת ביעד החדש יותר של המאגר.

ה־ `cross-spawn` override מקבע את commit ההפצה של הגרסה upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, בהתאם למוסכמת המאגר
עבור התלות המתוקנת שיוצרת תהליכים ב-Windows. ‏npm מאמת את
שלמות הארכיון שב-lockfile; אין צורך לעקוף TLS.

## הפעילו

```powershell
npm run client
```

צפו ל־ `input_required: original request has ended`. הקלידו `brief` כאשר
תתבקשו. המערך `complete:` של content מכיל `brief note about MCP`.
חזרו על הפעולה עם `decline` או `cancel`; צפו לתוצאת שגיאה ללא הערה.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
npm start -- --http
```

בטרמינל אחר:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

האינטראקציה זהה. עצרו את השרת באמצעות Ctrl+C.

## ודאו

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

צפו לחמש בדיקות שעוברות ול־ `preview_note` כלי. הבדיקות מפעילות ועוצרות
שרתים משלהן. Inspector בודק גילוי; בדיקות לקוח ה-SDK בוחנות את
מחזור הלוך ושוב המלא. ראו את [מקורות API וראיות](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
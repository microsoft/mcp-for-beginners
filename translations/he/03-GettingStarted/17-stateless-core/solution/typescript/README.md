# ליבה חסרת מצב ב-TypeScript

השיעור הזה מכוון ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

למדו על משא ומתן מודרני, מטא-נתונים לכל קריאה, handles מפורשים ו-
ניתוב בסבב. קראו את [השיעור ואת האזהרה לגבי זהות מקומית בלבד](../../README.md)
לפני הפעלת מצב HTTP.

## דרישות מקדימות והגדרה

השתמשו ב-Node.js 26.14.0 וב-Python 3.13.17 עבור מריץ הבדיקות של הספרייה הסטנדרטית.
בספרייה הזו:

```powershell
npm ci
npm run build
```

לקוח מודולרי/שרת/חבילות הליבה מקובעות לגרסה 2.4.0, מתאם Node לגרסה
2.1.2, ‏Zod לגרסה 4.6.7 ו-TypeScript לגרסה 6.0.3. גרסת המינימום הנתמכת של ה-SDK המודולרי
היא 2.0.0; הדוגמה משתמשת ביעד החדש יותר של המאגר.

ה- `cross-spawn` override מקבע את מזהה ה-commit של הגרסה 7.1.1 במעלה הזרם
`f408280b07671b1c24d22c7282259016da80403a`, בהתאם למוסכמת המאגר
עבור התלות המתוקנת להפעלת תהליכים ב-Windows. ‏npm מאמת את תקינות הארכיון שב-
lockfile; אין צורך לעקוף את TLS.

## הרצה

```powershell
npm run client
```

הלקוח בודק שרת STDIO אמיתי באמצעות משא ומתן אוטומטי מודרני בלבד.
צפו לגילוי, לשני שמות הכלים ולתוצאה שמכילה `guide`.

עבור HTTP, השאירו את השרת הזה פועל:

```powershell
npm start -- --http
```

במסוף אחר:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

צפו ל- `guide` בתוצאה. הבדיקות מאמתות שה-replica שהוחזר שונה
מזה שנוצר. עצרו את השרת באמצעות Ctrl+C.

## אימות

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

צפו לחמש בדיקות שעוברות מתוך `test_protocol.py`, ולאחר מכן לבדיקה אחת שעוברת מתוך
ה- `test_transcript.py`, ולשני כלים שמופיעים ברשימה. הבדיקות מפעילות ועוצרות
את השרתים שלהן. מקור ה-API ומגבלות הראיות מפורטים ב- [שיעור](../../README.md#inspector-and-source-provenance).

## למה השרת עוטף את תעבורת STDIO

המפרט קובע ששרת **MUST** חייב להשיב לבקשה שגרסת הפרוטוקול שלה אינה נתמכת
באמצעות `UnsupportedProtocolVersionError` (`-32022`), וכן ש-
הוא מקבל או דוחה כל בקשה בנפרד
([משא ומתן על גרסת הפרוטוקול](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
ה- `serveStdio` של SDK 2.4.0 בודק את הגרסה רק בעת פתיחת החיבור.
לאחר הבקשה המודרנית הראשונה, הוא מעביר בקשות נוספות ללא בדיקה.

`server.ts` לכן הוא מעביר מעטפת קטנה של `VersionCheckedStdio` תעבורה אל
`serveStdio`הוא מחזיר `-32022` עבור כל בקשה שטוענת לגרסה לא נתמכת של
הגרסה, ומעביר הלאה את כל השאר. תמליל הבדיקות המשותף של ה-
`unsupported-version` שלב נכשל בלעדיו. מטפל ה-HTTP כבר בודק כל
בקשה, ולכן אינו זקוק לעטיפה. ב-
[כרטיס ההעברה ל-TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
מופיעים הפרטים.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
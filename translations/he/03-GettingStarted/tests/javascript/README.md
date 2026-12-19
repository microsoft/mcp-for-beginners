# בדיקות פרוטוקול ל-JavaScript ול-TypeScript

השיעור הזה מתמקד ב- [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## מה תלמדו

השתמשו במדריך העזר האופציונלי הזה, המיועד לרמת ביניים, לצד
[בדיקות וניפוי שגיאות](../../08-testing/README.md).
הוא כלול בהערכת הזמן של 45–90 דקות לשיעור, לא כולל ההתקנה.
תפעילו את בדיקות הדוגמה, ואז תבדקו אם השרתים מגיבים כראוי
ללקוח MCP אמיתי.

## דרישות קדם

השלימו את [שרת TypeScript הראשון](../../01-first-server/solution/typescript/README.md).
לרענון בנושאי כלים, משאבים והנחיות, ראו את
[מושגי יסוד](../../../01-CoreConcepts/README.md).
השתמשו ב-Node.js 26.14.0 LTS וב-npm. הפקודות שלהלן משתמשות ב-Bash (‏Git Bash ב-
Windows) מתיקיית השורש של המאגר. קראו את [Module 02](../../../02-Security/README.md)
לפני שתעבדו עם דוגמאות האימות. הבדיקות אינן זקוקות לפרטי גישה אמיתיים.

## איך הבדיקות פועלות

לכל דוגמה יש תלויות משלה. מפעיל הבדיקות המשותף מייבא את SDK 2.4.0
מדוגמת first-server במקום להתקין עותק נוסף. מתאם Node
הוא בגרסה 2.1.2; דוגמאות שמשתמשות בהרחבת MCP Apps נועלות את הגרסה על 2.0.4.

## שלב 1: התקנה ובנייה

התקינו את החבילות המדויקות שמופיעות בכל קובץ נעילה לפני הבנייה. תיקיית האב
[MCP Apps](../../15-mcp-apps/README.md) בונה גם את ה- `my-app` launcher, ולכן שתי התיקיות
זקוקות קודם לחבילות שלהן. הריצו את הבלוק הזה ב-Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## שלב 2: בדיקת הדוגמאות בנפרד

הריצו את הבדיקות של הדוגמאות מתוך תיקיית השורש של המאגר:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## שלב 3: בדיקת השרתים יחד

הריצו את חבילת בדיקות הפרוטוקול המשותפת פעם אחת, מתיקיית השורש של המאגר:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

חפשו אפס כשלים בסיכום הבדיקות הסופי של Node. אם מפעיל הבדיקות מדווח על
חבילת SDK חסרה או `build/index.js`, בדקו באיזו דוגמה מוזכר
השם. השלימו את שתי הלולאות בשלב 1 לפני שתריצו שוב את שלב 3.

מפעיל הבדיקות מפעיל תשעה שרתים שמשתמשים בקלט ובפלט סטנדרטיים ((stdio)),
שלושה יעדי HTTP ומארח בדיקות עבור MCP Apps. הלקוחות שלו משתמשים ב-
`2026-07-28` גרסה המבוקשת, בלי לחזור לגרסה ישנה יותר. הם מגלים
יכולות, מציגים וקוראים לכלים, וקוראים משאבים, תבניות והנחיות
כשהן זמינות. בדיקות אחרות בוחנות ישירות את ההודעות: לדוגמה,
גרסה שאינה נתמכת מחזירה `-32022` ומשאבים חסרים מחזירים `-32602`.

אותה חבילת בדיקות גם מתרגמת ומריצה את הקובץ העצמאי בפועל
`02-client/client_example_typescript.ts`, וכן מריצה את הלקוח הבסיסי
שנבנה.

בדיקות HTTP מכסות כותרות ניתוב, בדיקות Host ו-Origin מקומיות,
כשלים באימות ובדיקות האסימון מתוך
[אימות פשוט](../../11-simple-auth/README.md):
היקף, משתמש, מנפיק, קהל ותפוגה. הן גם בודקות שאין
כותרות של הפעלת פרוטוקול ומוודאות שאין זרם GET
עצמאי.
תרגיל JWT משתמש בשמות קבצים שסופקו במפורש, ולא במצב החיבור.
מעבדת JWT העצמאית היא תרגיל לחתימת אסימונים, ולא שרת MCP.

בדיקות לקוח המודל מדמות את ספק השירות בזמן שהן מריצות את שרת MCP
האמיתי. אין צורך בפרטי גישה לשירותי ענן, בפריסה או בשירותים בתשלום.
רינדור בדפדפן, קריאות פעילות לספק, שילובי עורכים חיצוניים ופריסה ב-
מכולה/ענן דורשים אימות נפרד.

## Inspector

השתמשו ב-Inspector 2.18.0 עם `--protocol-era modern`. אם רישום חבילות מחזיר 404
עבור גרסה זו, בנו את
[המהדורה הרשמית](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
במקום להחליף אותה בחבילה ישנה יותר. בדיקות SDK אינן הרצות של Inspector.

Inspector מפשט את הפלט שהוא מציג. הבדיקות המשותפות בודקות גם
שדות בהודעות הפרוטוקול המקוריות.

## בדיקת הבנתכם

האם בדיקת לקוח מודל שעברה בהצלחה פירושה שספק השירות הפעיל שלכם מוגדר?
לא. תגובת המודל מדומה; הלקוח עדיין קורא לשרת MCP מקומי
אמיתי.

## סיכום והשלב הבא

הבדיקות הממוקדות בודקות דוגמאות בנפרד. חבילת הבדיקות המשותפת בודקת את
ההודעות שלקוחות ושרתים מחליפים. חזרו אל
[בדיקות וניפוי שגיאות](../../08-testing/README.md) כדי לתכנן בדיקה משלכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
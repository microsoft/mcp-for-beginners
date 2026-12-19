# דוגמאות ללקוחות MCP עצמאיים

השיעור הזה מתמקד ב- [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

הדוגמאות העצמאיות האלה משלימות את [המדריך ללקוח](./README.md).
בחרו שפה אחת כדי לראות כיצד לקוח מגלה שרת וקורא לכלים שלו.
לא כל הדוגמאות מציעות את אותן פעולות.

## מה תלמדו

זהו את התעבורה, הפעילו לקוח ובדקו את תוצאות הכלים שלו.

## דרישות מוקדמות

השלימו את [השרת הראשון](../01-first-server/README.md) ואת
[הלקוח הראשון](./README.md) השיעורים. התקינו את סביבת הריצה של השפה ואת
יחסי התלות המפורטים עבור הדוגמה שתבחרו. Java מתחברת לשרת שכבר
פועל; הדוגמאות האחרות מפעילות את השרת שלהן באמצעות קלט תקני ו
פלט (stdio).

## לקוחות זמינים

### 1. לקוח Java (`client_example_java.java`)

- **תעבורה**: Streamable HTTP
- **שרת היעד**: `http://127.0.0.1:8080/mcp`
- **תכונות**:
  - גילוי מודרני ויכולות שרת
  - הצגת רשימת כלים
  - פעולות מחשבון (חיבור, חיסור, כפל, חילוק, עזרה)
  - מדפיס את תוצאות הכלים

**להפעלה::**

הקובץ מצהיר על `SDKClient` ומשתמש ב-SDK הרשמי והמודרני של Java בגרסה 2.2.0.
הפעילו את השרת הראשון של Java, ולאחר מכן הידרו את העותק העצמאי הזה באמצעות Java 25
ו-Maven 3.9.16 מתוך הספרייה הזו. בדוגמה זו של PowerShell נעשה שימוש בספריית
פלט זמנית, בלי להחליף את קובץ המקור של הפתרון:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

הסירו את הספרייה הזמנית הספציפית הזו כשתסיימו.
הפלט כולל את הכלים הזמינים ואת התוצאות של פעולות המחשבון
ושל כלי העזרה.

### 2. C# לקוח (`client_example_csharp.cs`)

- **תעבורה**: stdio (קלט תקני/פלט)
- **שרת היעד**: שרת ה-.NET הראשון לאחר הידור, המופעל באמצעות `dotnet`
- **תכונות**:
  - הפעלה אוטומטית של השרת באמצעות תעבורת stdio
  - הצגת רשימת כלים
  - ה- `add` כלי (ה- C# SDK מפרסם את המתודה `Add` בתור `add`)
  - חילוץ תוצאות טקסט מ- `CallToolResult`

**להפעלה::** השתמשו ב-.NET SDK 10.0.404. מתוך הספרייה הזו, בנו את השרת,
ואז צרו פרויקט מסוף לצד הדוגמה:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

רשימת הכלים וה- `Add 5 + 3 = Sum 8` מופיעים בפלט.
בחרו `csharp-example` ספרייה חדשה כדי לא לדרוס קבצים קיימים.

### 3. לקוח TypeScript (`client_example_typescript.ts`)

- **תעבורה**: stdio (קלט תקני/פלט)
- **שרת היעד**: שרת TypeScript מתוך `01-first-server/solution/typescript`
- **תכונות**:
  - הצגת רשימת הכלים וה- `add` כלי
  - הצגת רשימת תבניות משאבים וקריאתן `greeting://World`
  - הצגת רשימת ההנחיות וה- `review-code` הנחיה
  - סוגר את החיבור כדי שהתהליך יסתיים

**להפעלה::** עם Node.js 26.14.0, הלקוח מפעיל את השרת באמצעות
`node build/index.js`, לכן הפעילו אותו מתוך פרויקט TypeScript של first-server.
ודאו ש- `src/client_example_typescript.ts` לא קיים לפני ההעתקה:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

הפלט כולל `Add 5 + 3 = 8`, משאב ברכה והנחיית סקירה.
העותק נשאר בספריית הפרויקט של `src` first-server.

### 4. לקוח Python (`client_example_python.py`)

- **תעבורה**: stdio (קלט תקני/פלט)  
- **שרת היעד**: שרת Python מתוך `01-first-server/solution/python`
- **תכונות**:
  - תבנית אסינכרונית/await עבור פעולות
  - גילוי כלים והכלים `add` ו- `subtract` כלים
  - הצגת תבניות משאבים וקריאתן `greeting://World`

**להפעלה::** מתוך הספרייה הזו, השתמשו ב-CPython 3.13.17 ובסביבה וירטואלית
שבה מותקן MCP Python SDK. עיינו במדריך
[לשרת הראשון של Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

הפלט מציג כלים, תוצאות של חיבור וחיסור וברכה.
הייצוג המדויק של תוצאות מובנות תלוי ב-SDK.

## הבדלים מרכזיים בין המימושים

| שפה | תעבורה | הפעלת שרת | ביצוע | SDK |
| --- | --- | --- | --- | --- |
| Java | Streamable HTTP | חיצוני | סינכרוני | Java MCP SDK |
| C# | stdio | אוטומטית | אסינכרוני/await | .NET MCP SDK |
| TypeScript | stdio | אוטומטית | אסינכרוני/await | Node MCP SDK |
| Python | stdio | אוטומטית | AsyncIO | Python MCP SDK |

## בדיקת ההבנה

באיזו דוגמה צריך להפעיל שרת בנפרד? לקוח Java; לקוחות stdio
מפעילים את השרתים שלהם.

## סיכום

הלקוחות האלה מדגימים גילוי וקריאות לכלים באמצעות HTTP או stdio.

## מה הלאה

המשיכו אל [השיעור על לקוח LLM](../03-llm-client/README.md).

## פתרון בעיות

### בעיות נפוצות

1. **החיבור נדחה**: ב-Java, בדקו את השרת ואת נקודת הקצה.
2. **המודול לא נמצא**: התקינו את MCP SDK הנדרש עבור השפה שלכם
3. **הגישה נדחתה**: בדקו את הרשאות הקבצים עבור תעבורת stdio
4. **הכלי לא נמצא**: ודאו שהשרת מממש את הכלים הצפויים

### טיפים לניפוי שגיאות

1. **הפעילו רישום מפורט** ב-MCP SDK שלכם
2. **בדקו את יומני השרת** כדי למצוא הודעות שגיאה
3. **ודאו ששמות הכלים והחתימות שלהם** תואמים בין הלקוח לשרת
4. **בדקו תחילה באמצעות MCP Inspector** כדי לאמת את תפקוד השרת

## תיעוד קשור

- [מדריך הלקוח הראשי](./README.md)
- [דוגמאות לשרתי MCP](../01-first-server/README.md)
- [MCP עם שילוב LLM](../03-llm-client/README.md)
- [התיעוד הרשמי של MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
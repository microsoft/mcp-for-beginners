# לקוח LLM למחשבון

> [!NOTE]
> השיעור הזה מתמקד ב־ [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> הוא משתמש ב־LangChain4j 1.24.1 וב־Spring Boot 4.1.2. הלקוח בוחר במפורש ב־
> `2026-07-28`, ולכן הוא לעולם אינו חוזר בשקט ללחיצת יד מדור קודם.
> הפעילו את שרת פרק 1 עם Spring AI 2.1.0, והשתמשו ב־ `MODERN` כתעבורת תקשורת.

יישום Java המדגים כיצד להשתמש ב־LangChain4j כדי להתחבר ל־MCP (פרוטוקול הקשר המודל) שירות מחשבון באמצעות ה־API התואם ל־OpenAI של MiniMax.
LLM הוא מודל שפה גדול. הגדרת כלי אומרת למודל אילו
פעולות זמינות ואילו ארגומנטים הן מקבלות.

## מה תלמדו

חברו מודל לשרת מחשבון ובחנו את התגובות שלו.

## דרישות מקדימות  

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (או להשתמש במעטפת Maven הכלולה)
- מפתח API של MiniMax
- שרת [המחשבון](../../../01-first-server/solution/java/README.md)
  פועל בכתובת `http://127.0.0.1:8080/mcp`

הפעילו פקודות מתוך הספרייה הזו. בקשות לספק עשויות להיות כרוכות בתשלום.
ההנחיות לדוגמה והגדרות הכלים נשלחות אל MiniMax; השתמשו ב
דוגמאות שאינן רגישות אם תשנו אותן.

עבור כל קריאה לכלי שהמודל מציע, בדוק את השם ואת הארגומנטים המוצגים.
הזן `y` כדי לאשר אותה; כל תשובה אחרת, או הרצה ללא מסוף אינטראקטיבי
דוחה את הקריאה. אישור אינו מעיד שהכלי בטוח.

## קבל מפתח API

יישום זה משתמש בממשק ה-API התואם MiniMax OpenAI. עקוב אחר השלבים הבאים כדי לקבל את המפתח והנקודה הסופית:  

### 1. בחר נקודת קצה  
1. השתמש ב-`https://api.minimax.io/v1` לנקודת הקצה הגלובלית  
2. השתמש ב-`https://api.minimaxi.com/v1` לנקודת הקצה בסין  

### 2. צור מפתח API  
1. צור מפתח API של MiniMax מחשבון MiniMax שלך  
2. שמור את המפתח במקום מאובטח  

### 3. הגדר את משתני הסביבה

#### ב-Windows (Command Prompt):  
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### ב-Windows (PowerShell):  
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### ב-macOS/Linux:  
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## הגדרה והתקנה

1. **שכפלו את המאגר או עברו לספריית הפרויקט**

2. **התקינו את התלויות**:
   ```cmd
   mvnw clean install
   ```
   ב־macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   או אם Maven מותקן אצלכם באופן גלובלי:
   ```cmd
   mvn clean install
   ```

3. **הגדירו את משתני הסביבה** (ראו את הסעיף "קבלת מפתח ה־API" למעלה)

4. **הפעילו את שירות מחשבון ה־MCP**:
   הפעילו את שרת המחשבון המקושר לפני הלקוח. נקודת הקצה שלו מסוג Streamable HTTP
   היא `http://127.0.0.1:8080/mcp`.

## הפעל את היישום

ב-Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

ב-macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## מה היישום עושה

היישום מדגים שלוש אינטראקציות עיקריות עם שירות המחשבון:  

1. **חיבור**: מחשב את הסכום של 24.5 ו-17.3  
2. **שורש ריבועי**: מחשב את השורש הריבועי של 144  
3. **עזרה**: מציג פונקציות מחשבון זמינות  

## הפלט הצפוי

כאשר ההרצה מצליחה, אמור להופיע פלט דומה לזה:
הניסוח של המודל ובחירות הכלים עשויים להשתנות.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## פתרון תקלות  

### בעיות נפוצות

1. **"OPENAI_API_KEY משתנה הסביבה אינו מוגדר"**
   - הגדירו `OPENAI_API_KEY` באותו מסוף שבו אתם מריצים את היישום.
   - אם תפתחו מסוף חדש, הגדירו אותו שוב לפני הפעלת היישום.

2. **החיבור נדחה אל `127.0.0.1:8080`**
   - ודאו ששירות מחשבון MCP פועל ביציאה 8080
   - בדקו אם שירות אחר משתמש ביציאה 8080

3. **"האימות נכשל"**
   - ודאו שמפתח ה-API שלכם תקף
   - ודאו ש- `OPENAI_BASE_URL` תואם לנקודת הקצה שהתכוונתם להשתמש בה

4. **שגיאות בבניית Maven**
   - ודאו שאתם משתמשים ב-Java 25 LTS: `java -version`
   - נסו לנקות את הבנייה: `mvnw clean`

### איתור באגים  

להפעלת רישום debug, הוסף את הפרמטר הבא ל-JVM בעת ההפעלה:  
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

יומנים עשויים להכיל נתוני בקשות; השתמשו בדוגמאות שאינן רגישות ובדקו אותן
לפני שתשתפו אותן.

## תצורה  

היישום מוגדר כך:  

- השתמש ב־ `MiniMax-M3.1-Flash` כברירת מחדל; הגדר `MINIMAX_MODEL_ID=MiniMax-M3` עבור
  המודל הנוכחי האחר
- יש לשמר ערכים מדור קודם או מותאמים אישית שהוגדרו במפורש עבור `MINIMAX_MODEL_ID` ערכים;
  הזמינות תלויה בנקודת הקצה שלך
- התחבר אל `OPENAI_BASE_URL` כאשר הוא מוגדר; אחרת השתמש ב־ `https://api.minimaxi.com/v1` כאשר `MINIMAX_REGION=cn_zh`, או `https://api.minimax.io/v1` כברירת מחדל
- התחבר לשירות MCP בכתובת `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- השתמש בפסק זמן של 60 שניות לבקשות

## תלויות  

תלויות עיקריות בפרויקט זה:  
- **LangChain4j**: לשילוב AI וניהול כלים  
- **LangChain4j MCP**: לתמיכה בפרוטוקול הקשר למודל  
- **LangChain4j OpenAI רשמי**: לשילוב ממשק API תואם MiniMax OpenAI  
- **Spring Boot**: למסגרת יישום והזרקת תלויות  

## בדיקה ללא פרטי גישה לענן

הריצו `mvn clean verify` כדי להריץ את בדיקות בקשות המודל מול תחליפים מקומיים,
וכן בדיקת fixture של MCP בפרוטוקול עדכני, שבוחנת את לקוח הייצור
factory. לא נשלחות בקשות ל-MiniMax או ל-Azure. קריאות למודלים חיים דורשות את
פרטי הגישה שלכם, ואינן מוכחות בחבילת הבדיקות הלא־מקוונת.

## רישיון  

עיינו במאגר [הרישיון](../../../../../../LICENSE) לפרטים נוספים.

## בדקו את הבנתכם

האם הבדיקה הלא מקוונת מוכיחה שפרטי הגישה לספק שלך תקינים? לא. קריאות בזמן אמת
דורשות פרטי גישה משלך ופריסה זמינה.

## סיכום

הלקוח מחבר מודל לכלי מחשבון שנחשפים על ידי שרת MCP.

## מה הלאה?

המשך עם [שימוש בשרת ב־VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# שירות MCP של מחשבון בסיסי

> [!NOTE]
> השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> השתמשו ב-Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ו-LangChain4j 1.24.1.
> התעבורה `MODERN` משרתת בקשות POST עצמאיות ב `/mcp`.

השירות מספק פעולות מחשבון בסיסיות באמצעות Model Context Protocol (MCP) בעזרת Spring Boot ותעבורת Streamable HTTP של WebFlux. הוא נועד לשמש דוגמה פשוטה למתחילים הלומדים על מימושים של MCP.

למידע נוסף, עיינו בתיעוד העזר של [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## מה תלמדו

לבנות שרת מחשבון מקומי, לגלות את הכלים שלו ולהבחין בין
בדיקת פרוטוקול לא מקוונת לבין לקוח המבוסס על מודל.

## דרישות מוקדמות

עיינו ב [שיעור השרת הראשון](../../../01-first-server/README.md) וה
תקינו Java 25. מעטפת Maven המצורפת מורידה את Maven בעת הצורך.
Inspector דורש Node.js 26.14.0; לקוח המודל האופציונלי דורש גם פריסה ופרטי גישה של
Microsoft Foundry.

## סקירה כללית

השירות מדגים:
- תמיכה בתעבורת Streamable HTTP (`/mcp` נקודת קצה)
- רישום אוטומטי של כלים באמצעות `@Tool` ההערות של Spring AI
- פונקציות מחשבון בסיסיות:
  - חיבור, חיסור, כפל וחילוק
  - חישוב חזקה ושורש ריבועי
  - מודולו (שארית) וערך מוחלט
  - פונקציית עזרה לתיאור פעולות

## שימוש בשירות

השירות חושף את נקודות הקצה הבאות של API באמצעות פרוטוקול MCP:

- `add(a, b)`: חיבור שני מספרים
- `subtract(a, b)`: חיסור המספר השני מהראשון
- `multiply(a, b)`: הכפלת שני מספרים
- `divide(a, b)`: חלוקת המספר הראשון בשני (עם בדיקה למניעת חלוקה באפס)
- `power(base, exponent)`: חישוב חזקה של מספר
- `squareRoot(number)`: חישוב השורש הריבועי (עם בדיקה למספר שלילי)
- `modulus(a, b)`: חישוב השארית בחלוקה
- `absolute(number)`: חישוב הערך המוחלט
- `help()`: קבלת מידע על הפעולות הזמינות

## לקוח בדיקה

לקוח בדיקה פשוט כלול בחבילה `com.microsoft.mcp.sample.client` . המחלקה `SDKClient` מדגימה את הפעולות הזמינות של שירות המחשבון.

## שימוש בלקוח LangChain4j

הפרויקט כולל לקוח לדוגמה של LangChain4j בקובץ
`com.microsoft.mcp.sample.client.LangChain4jClient` שמדגים כיצד
לשלב את שירות המחשבון עם מודל של Microsoft Foundry.

### דרישות מוקדמות

1. צרו משאב Microsoft Foundry ופרסו מודל פעיל, כגון
   `gpt-5.1`.
2. הגדירו את נקודת הקצה של המודל, מפתח ה-API ושם הפריסה:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   ב-PowerShell, השתמשו ב:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. בדקו את
   [לוח הזמנים להוצאה משימוש של מודלים ב-Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   לפני בחירת פריסה.
4. ודאו ששרת המחשבון פועל ב `localhost:8080`.

### הרצת לקוח LangChain4j

דוגמה זו מדגימה:
- התחברות לשרת MCP של המחשבון באמצעות תעבורת Streamable HTTP (`http://localhost:8080/mcp`)
- שימוש ב-LangChain4j ליצירת צ'אטבוט המסתייע בפעולות המחשבון
- שילוב עם מודל שנפרס ב-Microsoft Foundry

הלקוח שולח את שאילתות הדוגמה הבאות כדי להדגים את הפונקציונליות:
1. חישוב סכום של שני מספרים
2. מציאת השורש הריבועי של מספר
3. קבלת מידע עזרה על פעולות המחשבון הזמינות

כשהשרת פועל, פתחו מסוף שני בתיקיית הפרויקט הזו ו
הריצו את הלקוח. הלקוח נמצא במקורות הבדיקה, לכן הוא זקוק לנתיב המחלקות של
הבדיקות:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

ב-PowerShell, השתמשו ב:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

בדקו את הפלט במסוף כדי לראות כיצד המודל משתמש בכלי המחשבון.
התגובות תלויות במודל שנפרס. הלקוח רושם בקשות ו
תגובות, לכן אל תשתפו יומנים המכילים מידע רגיש.

### הגדרת מודל Microsoft Foundry

לקוח LangChain4j משתמש בנקודת הקצה התואמת ל-Azure OpenAI v1, שנחשפת על ידי
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` חייב להתאים לשם שהוקצה בעת פריסת המודל
, שעשוי להיות שונה משם המודל הבסיסי.

## תלויות

הפרויקט דורש את התלויות המרכזיות הבאות:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

השרת עובר לתעבורת Streamable HTTP ב `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## בניית הפרויקט

בנו את הפרויקט באמצעות Maven:
```bash
./mvnw clean verify
```

ב-Windows, הריצו `.\mvnw.cmd clean verify`. הבדיקות מפעילות יציאת loopback אקראית
ומשתמשות ב-MCP Java SDK 2.2.0 וב-LangChain4j 1.24.1 כדי לגלות ולהפעיל
כל כלי מחשבון.
אין צורך בפרטי גישה לענן. קריאות פעילות אל Microsoft Foundry הן שלב נפרד
התלוי בפרטי גישה.

השרת מאזין ב `127.0.0.1` ומאמת את כותרות Host ו-Origin מול רשימות היתרים של loopback. כל בקשה נושאת גרסה ויכולות משלה.
כל בקשה נושאת גרסה ויכולות משלה.

## הפעלת השרת

### השתמשו ב-Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### השתמשו ב-MCP Inspector

MCP Inspector הוא כלי שימושי לאינטראקציה עם שירותי MCP. כדי להשתמש בו עם שירות המחשבון הזה:

1. **התקינו והפעילו את MCP Inspector** בחלון מסוף חדש:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **גשו לממשק המשתמש באינטרנט** על ידי לחיצה על כתובת ה-URL שמוצגת באפליקציה (בדרך כלל http://localhost:6274)

3. **הגדירו את החיבור**:
   - הגדירו את סוג התעבורה ל-"Streamable HTTP"
   - הגדירו את כתובת ה-URL לנקודת הקצה של MCP בשרת הפועל: `http://127.0.0.1:8080/mcp`
   - לחצו על "Connect"

4. **השתמשו בכלים**:
   - לחצו על "List Tools" כדי לראות את פעולות המחשבון הזמינות
   - בחרו כלי ולחצו על "Run Tool" כדי לבצע פעולה

צילום המסך ההיסטורי הבא של Inspector v0.10.2 מציג `divide`
תוצאה בלבד. תעבורת ה-SSE וכתובת ה `/sse` URL שבו אינן ההגדרות הנוכחיות שלמעלה.

![Inspector ישן המציג חילוק של 1 ב-2 עם תוצאה מוצלחת של 0.50.](../../../../../../translated_images/he/tool.c75a0b2380efcf1a.webp)

לבדיקת CLI דטרמיניסטית בפרוטוקול הנוכחי, ציינו במפורש את תקופת הפרוטוקול:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

הכלי מחזיר `5.00 + 3.00 = 8.00`. אחרת, יעדי Inspector שנוספו באופן ידני
משתמשים כברירת מחדל בתקופת הפרוטוקול הישנה יותר.

### שימוש ב-Docker

הפרויקט כולל Dockerfile לפריסה במכולה:

1. **בנו את תמונת Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **הפעילו את מכולת Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

פעולה זו תבצע את הפעולות הבאות:
- בניית תמונת Docker רב-שלבית עם Maven 3.9.16 ו-Eclipse Temurin 25
- יצירת תמונת מכולה ממוטבת
- חשיפת השירות ביציאה 8080
- הפעלת שירות מחשבון MCP בתוך המכולה

ניתן לגשת לשירות ב `http://localhost:8080` לאחר הפעלת המכולה.
`SERVER_ADDRESS` מאפשר העברת יציאות של המכולה; יציאת המארח שפורסמה
נותרת מוגבלת ל-loopback. בדקו את רשימות ההיתרים ואת ההרשאות לפני פריסה
שאינה מקומית. הפעלה במכולה נפרדת מבדיקות Maven.

## פתרון בעיות

### בעיות נפוצות בחיבור למודל

1. **שגיאות אימות**: ודאו ש `AZURE_OPENAI_API_KEY` שייך ל
   משאב המזוהה על ידי `AZURE_OPENAI_ENDPOINT`.
2. **הפריסה לא נמצאה**: ודאו ש `AZURE_OPENAI_DEPLOYMENT` תואם בדיוק ל
   שם הפריסה ב-Microsoft Foundry.
3. **הגבלת קצב**: בדקו את מכסת הפריסה ונסו שוב לאחר פרק הזמן
   שהשירות החזיר.
4. **החיבור למחשבון נדחה**: ודאו שהשרת פועל ביציאה
   8080. לקוח LangChain4j משתמש ב `localhost`, ואילו השרת מאזין ב
   כתובת loopback של IPv4 (`127.0.0.1`). אם `localhost` נפתרת לכתובת IPv6 במחשב שלכם, הגדירו את Java כך שיעדיף IPv4 לפני הפעלת לקוח Maven:
   במחשב שלכם, הגדירו את Java כך שיעדיף IPv4 לפני הפעלת לקוח Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   במעטפת POSIX, השתמשו ב
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` במקום זאת.

לעזרה נוספת, עיינו בתיעוד של
[LangChain4j](https://github.com/langchain4j/langchain4j) ושל
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## בדיקת הבנתכם

האם בדיקה מקומית שעוברת מחייבת פריסה פעילה של מודל? לא. בדיקות Maven
משתמשות בנתוני בדיקה מקומיים; קריאות פעילות למודל דורשות פרטי גישה ופריסה נפרדים.

## סיכום

המחשבון חושף כלי חשבון באמצעות Streamable HTTP מקומי. בדיקות לא מקוונות
בודקות את שירות MCP בנפרד מלקוח המודל האופציונלי.

## השלב הבא

המשיכו אל [הלקוח הראשון שלכם](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
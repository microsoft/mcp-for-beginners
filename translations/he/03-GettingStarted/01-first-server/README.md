# תחילת העבודה עם MCP

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל הגדרה.
**דרישות קדם:** [מושגי יסוד](../../01-CoreConcepts/README.md) ותכנות בסיסי
בשפה שתבחרו.

**מסלול:** [הקודם: מושגי יסוד](../../01-CoreConcepts/README.md) |
[הבא: יצירת לקוח](../02-client/README.md).

ברוכים הבאים לצעדיכם הראשונים בפרוטוקול Model Context (‏MCP)! בין אם אתם חדשים ב-MCP ובין אם אתם רוצים להעמיק את הבנתכם, מדריך זה יוביל אתכם בתהליך ההגדרה והפיתוח הבסיסי. תגלו כיצד MCP מאפשר שילוב חלק בין מודלי בינה מלאכותית ליישומים, ותלמדו להכין במהירות את הסביבה שלכם לבנייה ולבדיקה של פתרונות מבוססי MCP.

> בקיצור: אם אתם מפתחים יישומי בינה מלאכותית, אתם יודעים שאפשר להוסיף כלים ומשאבים אחרים ל-LLM שלכם (מודל שפה גדול), כדי להפוך את ה-LLM לבעל ידע רב יותר. עם זאת, אם תמקמו את הכלים והמשאבים האלה בשרת, כל לקוח יוכל להשתמש ביכולות של היישום והשרת/גם ללא LLM.

## סקירה כללית

השיעור הזה מדריך אתכם בבנייה ובבדיקה של שרת MCP בסיסי. ה
שיעור הבא מציג לקוח שמתחבר אליו.

פרוטוקול Model Context (‏MCP) הוא פרוטוקול פתוח שמתקנן את האופן שבו יישומים מספקים הקשר ל-LLM. אפשר לחשוב על MCP כשקע USB-C ליישומי בינה מלאכותית — הוא מספק דרך תקנית לחבר מודלי בינה מלאכותית למקורות נתונים ולכלים שונים.

## מטרות הלמידה

בסוף השיעור תוכלו:

- להגדיר סביבות פיתוח עבור MCP ב-C#, ב-Java, ב-Python, ב-TypeScript וב-Rust
- לבנות שרת MCP מקומי עם כלים ומשאבים ייעודיים לשפה
- לבדוק את השרת ולאבחן בעיות נפוצות בהגדרה

## הגדרת סביבת MCP

לפני שתתחילו לעבוד עם MCP, חשוב להכין את סביבת הפיתוח ולהבין את תהליך העבודה הבסיסי. סעיף זה ינחה אתכם בשלבי ההגדרה הראשוניים, כדי להבטיח התחלה חלקה עם MCP.

### דרישות קדם

לפני שתתחילו בפיתוח MCP, ודאו שיש לכם:

- **סביבת פיתוח**: עבור השפה שתבחרו (C#,‏ Java,‏ Python,‏ TypeScript או Rust)
- **סביבת פיתוח משולבת/עורך**: Visual Studio,‏ Visual Studio Code,‏ IntelliJ,‏ Eclipse,‏ PyCharm או כל עורך קוד מודרני
- **מנהלי חבילות**: NuGet,‏ Maven/Gradle,‏ pip,‏ npm/yarn או Cargo
- **מפתחות API**: אין צורך בשרת המקומי. דוגמאות שפונות אל שירות בינה מלאכותית
  עשויות לדרוש מפתח; לעולם אל תכללו אותו בבקרת המקור.

## מבנה בסיסי של שרת MCP

שרת MCP כולל בדרך כלל:

- **תצורת שרת**: הגדרת יציאה, אימות והגדרות אחרות
- **משאבים**: נתונים והקשר הזמינים ל-LLM
- **כלים**: פונקציונליות שמודלים יכולים להפעיל
- **הנחיות**: תבניות ליצירה או לארגון של טקסט

בתרגיל תיצרו שרת, תרשמו כלי ותפעילו אותו כדי
לטפל בבקשות. דוגמת TypeScript רושמת גם משאב ברכה
והנחיה לבדיקת קוד.

### איך נראות בקשה ותגובה

ה-SDK יוצר עבורכם את מעטפת JSON-RPC, אך כדאי לזהות אותה
בעת קריאת יומנים או מעקבי Inspector. הנה `tools/call` בקשה עבור
`add` הכלי שתבנו, ולאחריה התוצאה שלו. המבנה תואם ל
תמליל התעבורה המשותף של [הקורס](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| שדה | משמעות |
| --- | --- |
| `jsonrpc`, `id` | מסגור JSON-RPC 2.0. התגובה חוזרת על ה- `id` של הבקשה כדי שהלקוח יוכל להתאים ביניהם. ניסיון חוזר משתמש ב- `id`. |
| `method`, `params.name`, `params.arguments` | מה לעשות: לקרוא ל- `add` הכלי עם הארגומנטים האלה. |
| `_meta` › `protocolVersion` | חובה בכל בקשה. השרת משיב `-32022` אם הוא אינו תומך בגרסה. |
| `_meta` › `clientCapabilities` | חובה בכל בקשה, גם כשהוא ריק. אסור לשרתים להסיק יכולות מבקשות קודמות. |
| `_meta` › `clientInfo` | אופציונלי. מומלץ שלקוחות ישלחו אותו. זהו דיווח עצמי שאינו מאומת, ולכן מומלץ ששרתים לא ישתמשו בו לצורכי אבטחה. פרטי זיהוי מועברים בתעבורה, למשל בכותרת HTTP `Authorization` , ולא כאן. |
| `result.resultType` | חובה בתוצאות של 2026-07-28. `complete` פירושו שזו התשובה הסופית. |
| `result.content` | פלט הכלי. קריאה שנכשלה לכלי עדיין נחשבת לתוצאה, עם `isError: true`. |
| `result._meta` › `serverInfo` | אופציונלי. מומלץ ששרתים ישלחו אותו; הוא דיווח עצמי, כמו `clientInfo`. |

אין `initialize` לחיצת יד לפני הבקשה הזאת ואין מזהה הפעלה: כל
בקשה נושאת את הגרסה והיכולות שלה. ב-HTTP, אותם ערכים
משתקפים גם בכותרות `Mcp-Method`, `Mcp-Name`ובכותרות `MCP-Protocol-Version`
שתכירו ב- [HTTP streaming](../06-http-streaming/README.md).
לרשימה המלאה של שדות לכל בקשה, ראו
[שדות כלליים: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## בדיקה וניפוי שגיאות

לפני שתתחילו לבדוק את שרת MCP, חשוב להבין אילו כלים זמינים ומהן השיטות המומלצות לניפוי שגיאות. בדיקות יעילות מבטיחות שהשרת שלכם מתנהג כמצופה ועוזרות לזהות ולפתור בעיות במהירות. הסעיף הבא מפרט גישות מומלצות לאימות המימוש של MCP.

‏MCP מספק כלים שיעזרו לכם לבדוק ולנפות שגיאות בשרתים שלכם:

- **כלי Inspector**, הממשק הגרפי הזה מאפשר להתחבר לשרת ולבדוק את הכלים, ההנחיות והמשאבים שלו.
- **curl**, אפשר גם להתחבר לשרת באמצעות כלי שורת פקודה כמו curl, או באמצעות לקוחות אחרים שיכולים ליצור ולהפעיל פקודות HTTP.

### שימוש ב-MCP Inspector

ה [MCP Inspector](https://github.com/modelcontextprotocol/inspector) הוא כלי בדיקה חזותי שעוזר לכם:

1. **לגלות את יכולות השרת**: לזהות אוטומטית משאבים, כלים והנחיות זמינים
2. **לבדוק הפעלה של כלים**: לנסות פרמטרים שונים ולראות תגובות בזמן אמת
3. **להציג מטא-נתונים של השרת**: לבחון את פרטי השרת, הסכימות והתצורות

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

הריצו זאת מתוך פתרון ה- [TypeScript שנבנה](./solution/typescript/README.md).
בחרו ב-Inspector את עידן הפרוטוקול המודרני, ואז התחברו לשרת והציגו
את רשימת הכלים שלו. אם גרסה 2.18.0 אינה זמינה ברישום npm שלכם, עיינו ב
שיעור [Inspector](../13-mcp-inspector/README.md#installation) לחלופה של
ההפצה הרשמית.

צילום המסך הישן הזה של Inspector 0.8.0 מציג שרת stdio מחובר:
המחוון הירוק **מחובר** מופיע. הפריסה והכרטיסיות שלו אינן
אסמכתה ל-Inspector 2.18.0.

![Inspector 0.8.0 מציג שרת stdio מחובר ומחוון ירוק עם הכיתוב מחובר.](../../../../translated_images/he/connected.73d1e042c24075d3.webp)

## בעיות נפוצות בהגדרה ופתרונות

| בעיה | פתרון אפשרי |
|-------|-------------------|
| החיבור נדחה | בדקו שהשרת פועל ושהיציאה נכונה |
| שגיאות בהפעלת כלים | בדקו את אימות הפרמטרים ואת הטיפול בשגיאות |
| כשלים באימות | ודאו שמפתחות ה-API וההרשאות תקינים |
| שגיאות באימות סכימה | ודאו שהפרמטרים תואמים לסכימה שהוגדרה |
| השרת אינו מופעל | בדקו אם יש התנגשות יציאות או יחסי תלות חסרים |
| שגיאות CORS | הגדירו כותרות CORS מתאימות לבקשות ממקורות שונים |
| בעיות אימות | ודאו שתוקף האסימון וההרשאות תקינים |

## פיתוח מקומי

בפיתוח מקומי, לקוח יכול להפעיל שרת כתהליך משנה ול
להחליף הודעות באמצעות קלט ופלט סטנדרטיים (‏stdio). ה
[פתרון TypeScript](./solution/typescript/README.md) מסביר איך לבנות
ולהפעיל אותו. הוא ממתין להודעות MCP ב-stdin ואינו פותח יציאת HTTP;
אל תנסו להתחבר אליו באמצעות כתובת URL של דפדפן.

## בניית שרת MCP ראשון

סקרנו את [מושגי היסוד](../../01-CoreConcepts/README.md) בשיעור הקודם, וכעת הגיע הזמן ליישם את הידע הזה.

### מה שרת יכול לעשות

לפני שנתחיל לכתוב קוד, נזכיר לעצמנו מה שרת יכול לעשות:

לדוגמה, שרת MCP יכול:

- לגשת לקבצים ולמסדי נתונים מקומיים
- להתחבר לממשקי API מרוחקים
- לבצע חישובים
- להשתלב עם כלים ושירותים אחרים
- לספק ממשק משתמש לאינטראקציה

מצוין, עכשיו כשאנחנו יודעים מה אפשר לעשות איתו, נתחיל לכתוב קוד.

## תרגיל: יצירת שרת

בחרו שפה אחת ופעלו לפי הסעיף שלה בכל שלב. כדי ליצור שרת:

- התקינו את ה-SDK של MCP.
- צרו פרויקט והגדירו את מבנה הפרויקט.
- כתבו את קוד השרת.
- בדקו את השרת.

### -1- יצירת פרויקט

#### TypeScript

השתמשו בפתרון [TypeScript שכלול במאגר](solution/typescript/README.md), או צרו פרויקט ES module חדש:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

עבור Java, צרו פרויקט Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

חלצו את קובץ ה-zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

הוסיפו את התצורה המלאה הבאה לקובץ *pom.xml* :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

הדוגמה שכלולה במאגר משתמשת ב-Spring Boot 4.1.2, ב-Spring AI 2.1.0, ב-MCP Java SDK
2.2.0 וב-Java 25. אין צורך במאגרי snapshot או milestone.

בחרו בפרוטוקול המודרני העצמאי, המוגש ב- `/mcp`, בתוך
*src/main/resources/application.properties*. אל תסתמכו על ברירת מחדל של תעבורה
ואל תחליפו אותה במצב HTTP הישן של Streamable HTTP, המבוסס על הפעלה:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

עבור שרת HTTP מקומי, העתיקו את הקובץ שכלול במאגר
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
לאותו נתיב חבילה בפרויקט שלכם. הוא מאמת כותרות Host ו-Origin
לגישה מקומית. השרת הוא דוגמה מקומית ולא פריסה מרוחקת מאובטחת.
‏

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- הוספת יחסי תלות

עכשיו, לאחר שיצרתם את הפרויקט, נוסיף את יחסי התלות:

#### TypeScript

השתמשו ב-Node.js 26.14.0 LTS. התקינו את ה-SDK המפוצל, ולא את החבילה המונוליתית הישנה:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

ב-macOS או ב-Linux, הפעילו את הסביבה באמצעות `source venv/bin/activate`
במקום זאת.

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- יצירת קובצי הפרויקט

#### TypeScript

חבילת ה [פתרון](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) כוללת קובץ נעילה שניתן לשחזר וסקריפטים לבנייה. השתמשו ב- `tsconfig.json`, צרו את `src/index.ts`, ובנו באמצעות `npm run build`.

#### Python

צרו קובץ בשם *server.py* בעורך שלכם.

#### .NET

התקינו את חבילות NuGet הדרושות (בשיעור הזה נעשה שימוש ב-.NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

בפרויקטים של Java Spring Boot, מבנה הפרויקט נוצר אוטומטית.

#### Rust

ב-Rust, קובץ *src/main.rs* נוצר כברירת מחדל כאשר מריצים `cargo init`. פתחו את הקובץ ומחקו את קוד ברירת המחדל.

### -4- יצירת קוד השרת

#### TypeScript

ייבאו את נקודת הכניסה של השרת המודרני ושל ההגשה. מקמו את הרישומים בפונקציית factory; נקודת הכניסה לההגשה מוסיפה גילוי, מטא-נתונים לכל בקשה ושדות תוצאה בתעבורה.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

ב-Java, צרו את רכיבי הליבה של השרת. תחילה שנו את מחלקת היישום הראשית:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

צרו את שירות המחשבון *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>רכיבי אבחון אופציונליים ב-Java</summary>

התוספות האלה אינן מאבטחות את השרת
לשימוש בייצור; פריסה מרוחקת דורשת אמצעי בקרה נוספים.

צרו תצורת אתחול *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

צרו בקר תקינות *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

צרו מטפל חריגות *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

צרו באנר מותאם אישית *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

הוסף את הקוד הבא בראש הקובץ *src/main.rs* . קוד זה מייבא את הספריות והמודולים הנחוצים לשרת MCP שלך.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

שרת המחשבון יהיה פשוט ויוכל לחבר שני מספרים. ניצור מבנה שייצג את בקשת המחשבון.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

לאחר מכן, ניצור מבנה שייצג את שרת המחשבון. המבנה הזה יכיל את נתב הכלים, המשמש לרישום כלים.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

כעת נוכל לממש את ה־ `Calculator` מבנה כדי ליצור מופע חדש של השרת ולממש את מטפל השרת, שיספק מידע על השרת.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

לבסוף, עלינו לממש את הפונקציה הראשית כדי להפעיל את השרת. פונקציה זו תיצור מופע של ה־ `Calculator` מבנה ותגיש אותו דרך הקלט הסטנדרטי/והפלט.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

השרת מוגדר כעת לספק מידע בסיסי על עצמו. בשלב הבא נוסיף כלי לביצוע חיבור.

### -5- הוספת כלי ומשאב

הוסף כלי ומשאב באמצעות הוספת הקוד הבא:

#### TypeScript

בתוך המפעל, רשום כלי עם סכימה מלאה ותבנית משאב:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

תוצאות הכלי מכילות `content`; תוצאות המשאב מכילות `contents`. ה־SDK מוסיף `resultType: "complete"` בגבול התעבורה.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

בקוד הקודם:

- הגדרנו כלי `add` שמקבל פרמטרים `a` וגם `b`, שניהם מספרים שלמים.
- יצרנו משאב בשם `greeting` שמקבל פרמטר `name`.

#### .NET

הוסף זאת לקובץ Program.cs שלך:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

הכלים כבר נוצרו בשלב הקודם.

#### Rust

הוסף כלי חדש בתוך בלוק ה־ `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- הקוד הסופי

נוסיף את הקוד האחרון הדרוש להפעלת השרת:

#### TypeScript

הגש את המפעל במקום לחווט ידנית חיבור מדור קודם. השלם את `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

צור קובץ Program.cs עם התוכן הבא:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

מחלקת היישום המלאה שלך אמורה להיראות כך:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

הקוד הסופי של שרת Rust אמור להיראות כך:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- בדיקת השרת

הפעל את השרת באמצעות הפקודה הבאה:

#### TypeScript

בנה לפני חיבור לקוח:

```sh
npm run build
```

`npm start` ממתין ל־JSON-RPC בקלט הסטנדרטי. הלקוח או Inspector מפעיל בדרך כלל את התהליך הזה בעצמו.

#### Python

```sh
mcp run server.py
```

השרת ממתין ללקוח דרך stdio. עצור אותו באמצעות Ctrl+C לפני הפעלת
Inspector, שמפעיל תהליך שרת משלו.

#### .NET

מתוך תיקיית הפרויקט:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

הפעל את הפקודות הבאות כדי לעצב ולהפעיל את השרת:

```sh
cargo fmt
cargo run
```

### -8- הפעלה באמצעות Inspector

Inspector הוא כלי מצוין שיכול להפעיל את השרת ולאפשר לך לקיים איתו אינטראקציה, כדי לבדוק שהוא פועל. נפעיל אותו:

> [!NOTE]
> ייתכן שהשדה "command" ייראה אחרת, מכיוון שהוא מכיל את הפקודה להפעלת שרת בסביבת הריצה הספציפית שלך/

#### TypeScript

הפעל את Inspector 2.18.0 כאשר גילוי מודרני מופעל:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

בחר את עידן הפרוטוקול **המודרני** גם בממשק המשתמש של Inspector. לקוח חייב להצמיד `2026-07-28`; ברירת המחדל של לקוח ה־SDK היא מדור קודם.

#### Python

מתוך התיקייה שמכילה את `server.py`, הפעל את Inspector שהוצמד לגרסה מסוימת:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

אם אתה משתמש בכלי או בסביבת פיתוח משולבת שמאפשרים להגדיר פקודות וארגומנטים להפעלת סקריפטים, 
הקפד להגדיר את `python` בשדה `Command` ואת `server.py` בתור `Arguments`. כך מובטח שהסקריפט יפעל כראוי.

#### .NET

מתוך תיקיית הפרויקט:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

ודא ששרת המחשבון פועל, ולאחר מכן הפעל את Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

בממשק האינטרנט של Inspector:

1. בחר באפשרות "Streamable HTTP" כסוג התעבורה
2. הגדר את כתובת ה־URL כך: `http://127.0.0.1:8080/mcp`
3. לחץ על "Connect"

צילום המסך הבא, מגרסה ישנה יותר של Inspector 0.10.2, מציג תוצאת כלי. הוא
מציג את תעבורת HTTP+SSE שהוצאה משימוש, ולא את הגדרת Java הנוכחית שלמעלה.

![Inspector 0.10.2 מציג תוצאת חילוק דרך HTTP+SSE מדור קודם.](../../../../translated_images/he/tool.163d33e3ee307e20.webp)

כעת, ניצור אינטראקציה עם השרת.

שני צילומי המסך הבאים מציגים את Inspector 0.8.0 עם שרת stdio אחר.
הם מציגים את מצב החיבור בלבד, ולא את הגדרת Java או את
הפריסה הנוכחית של Inspector.

![Inspector 0.8.0 מציג שרת stdio מנותק ולחצן Connect.](../../../../translated_images/he/connect.141db0b2bd05f096.webp)

1. התחבר לשרת. צילום המסך הישן שלהלן מציג את מחוון
   **מחובר** .

   ![Inspector 0.8.0 מציג שרת stdio מחובר ואת מחוון Connected הירוק.](../../../../translated_images/he/connected.73d1e042c24075d3.webp)

1. בחר **כלים**, כדי להציג את רשימת הכלים, בחר `add`, ומלא את ערכי הפרמטרים.

   צילום המסך הישן של stdio שלהלן מציג תוצאה של `add` :

   ![Inspector 0.8.0 מציג את הקלטים 7 ו־9 עבור כלי החיבור ואת התוצאה 16.](../../../../translated_images/he/ran-tool.a5a6ee878c1369ec.webp)

כל הכבוד, הצלחת ליצור ולהפעיל את השרת הראשון שלך!

#### Rust

כדי להפעיל את שרת Rust באמצעות ממשק שורת הפקודה של MCP Inspector, השתמש בפקודה הבאה:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### ערכות SDK רשמיות

MCP מספק ערכות SDK רשמיות למספר שפות:

- [C# ערכת SDK](https://github.com/modelcontextprotocol/csharp-sdk) - מתוחזקת בשיתוף פעולה עם Microsoft
- [ערכת SDK ל־Java](https://github.com/modelcontextprotocol/java-sdk) - מתוחזקת בשיתוף פעולה עם Spring AI
- [ערכת SDK ל־TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - המימוש הרשמי של TypeScript
- [ערכת SDK ל־Python](https://github.com/modelcontextprotocol/python-sdk) - המימוש הרשמי של Python
- [ערכת SDK ל־Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - המימוש הרשמי של Kotlin
- [ערכת SDK ל־Swift](https://github.com/modelcontextprotocol/swift-sdk) - מתוחזקת בשיתוף פעולה עם Loopwork AI
- [ערכת SDK ל־Rust](https://github.com/modelcontextprotocol/rust-sdk) - המימוש הרשמי של Rust

## נקודות עיקריות

- הקמת סביבת פיתוח ל־MCP היא פשוטה באמצעות ערכות SDK ייעודיות לשפות
- בניית שרתי MCP כוללת יצירה ורישום של כלים בעלי סכימות ברורות
- בדיקה וניפוי שגיאות חיוניים למימושי MCP אמינים

## בדיקת הבנתך

מה קורה כאשר לקוח קורא לכלי בשרת? השרת מפעיל את מטפל
הכלי ומחזיר את התוצאה שלו ללקוח. מטפל בטוח חייב לאמת
את הקלטים שלו.

## דוגמאות

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../../../../03-GettingStarted/samples/csharp)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../../../../03-GettingStarted/samples/python)
- [מחשבון Rust](../../../../03-GettingStarted/samples/rust)

## משימה

צור שרת MCP פשוט עם כלי לבחירתך:

1. ממש את הכלי בשפה המועדפת עליך (.NET, Java, Python, TypeScript או Rust).
2. הגדר פרמטרים לקלט וערכי החזרה.
3. הפעל את כלי Inspector כדי לוודא שהשרת פועל כמצופה.
4. בדוק את המימוש באמצעות מגוון קלטים.

## פתרון

[פתרון](./solution/README.md)

## משאבים נוספים

- [בניית סוכנים באמצעות Model Context Protocol ב־Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## מה הלאה

הבא: [תחילת העבודה עם לקוחות MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
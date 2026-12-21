# יצירת לקוח

השיעור הזה מתייחס אל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל התקנה.
**דרישות קדם:** [השרת הראשון שלך](../01-first-server/README.md).

**המסלול:** [הקודם: השרת הראשון](../01-first-server/README.md) |
[הבא: לקוח עם LLM](../03-llm-client/README.md).

לקוחות הם יישומים או סקריפטים מותאמים אישית שמתקשרים ישירות עם שרת MCP כדי לבקש משאבים, כלים והנחיות. בניגוד לשימוש בכלי המפקח, שמספק ממשק גרפי לאינטראקציה עם השרת, כתיבת לקוח משלך מאפשרת אינטראקציות תכנותיות ואוטומטיות. כך מפתחים יכולים לשלב יכולות MCP בתהליכי העבודה שלהם, להפוך משימות לאוטומטיות ולבנות פתרונות מותאמים לצרכים מסוימים.

## סקירה כללית

בשיעור הזה נציג את מושג הלקוחות במסגרת פרוטוקול ההקשר של מודל (MCP) . תלמדו איך לכתוב לקוח משלכם ולחבר אותו לשרת MCP.

## מטרות הלמידה

בסוף השיעור תוכלו:

- להבין מה לקוח יכול לעשות.
- לכתוב לקוח משלכם.
- לחבר את הלקוח לשרת MCP ולבדוק אותו כדי לוודא שהשרת פועל כמצופה.

## מה נדרש כדי לכתוב לקוח?

כדי לכתוב לקוח, צריך לבצע את הפעולות הבאות:

- **לייבא את הספריות המתאימות**. תשתמשו באותה ספרייה כמו קודם, אך במבנים אחרים.
- **ליצור מופע של לקוח**. לשם כך תיצרו מופע של לקוח ותחברו אותו לשיטת התעבורה שנבחרה.
- **להחליט אילו משאבים להציג**. שרת ה-MCP שלכם כולל משאבים, כלים והנחיות; עליכם להחליט אילו מהם להציג.
- **לשלב את הלקוח ביישום מארח**. אחרי שתכירו את היכולות של השרת, עליכם לשלב אותו ביישום המארח, כך שכאשר משתמש מקליד הנחיה או פקודה אחרת, תופעל התכונה המתאימה בשרת.

עכשיו, לאחר שהבנו ברמה כללית מה עומדים לעשות, נעבור לדוגמה.

### איזו בקשה נשלחת ראשונה?

ב־ `2026-07-28` אין `initialize` לחיצת יד וגם אין קריאה ראשונה מחייבת.
כל בקשה נושאת את גרסת הפרוטוקול שלה ואת יכולות הלקוח שלה ב־ `_meta`,
ולכן שתי הבקשות הראשונות הבאות תקינות:

| הבקשה הראשונה | מתי לקוח בוחר בה | מה השרת מחזיר |
| --- | --- | --- |
| `server/discover` | הוא רוצה לקבל את הגרסאות הנתמכות ואת יכולות השרת לפני שיעשה דבר אחר. | `supportedVersions`, יכולות ופרטי שרת. |
| `tools/list` (או כל בקשה רגילה אחרת) | הוא כבר יודע איזו גרסה הוא רוצה. | התוצאה הרגילה, או `-32022` עם הגרסאות הנתמכות אם הגרסה שגויה. |

שרתים חייבים לממש את `server/discover`; לקוחות רשאים לקרוא לו. כמה מה
דוגמאות שלהלן מבצעות תחילה גילוי; זו בחירה של הלקוחות האלה, ולא כלל
בפרוטוקול. שלב ה־ `first-request-without-discovery` בתמליל התעבורה של
[3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) מוכיח שה
סדר האחר עובד מול שרת אמיתי.

לתרגול אופציונלי עם קוד מקומי והרשאות לתהליכים, נסו את
[תרגיל חיפוש הקוד ב־stdio של Python](./solution/python/code-lookup/README.md).
הוא משתמש במאגר זמני ואינו מצריך מודל או חשבון בענן.

### לקוח לדוגמה

בואו נבחן את לקוח הדוגמה הזה:

### TypeScript

הלקוח המלא הזה מופעל מתוך `solution/typescript` אחרי `npm ci` ו־ `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

הלקוח שכלול במאגר `for...in` הלולאה מדפיסה אינדקסים של משאבים, ולא את שמות המשאבים. היא לא מדפיסה אינדקסים של משאבים כשהשרת לא מציג משאבים
ממשיים; התבניות מוצגות בנפרד.
תבניות מוצגות בנפרד.

## תרגיל: כתיבת לקוח

כפי שאמרנו קודם, נסביר את הקוד בקצב נוח, ואתם מוזמנים בהחלט לכתוב אותו יחד איתנו אם תרצו.
בחרו שפה אחת. קטעי הקוד הבאים נבנים זה על גבי זה; ב-Python,
הכניסו את קטעי הצגת הרשימה וההפעלה בתוך בלוק ה־ `async with`
המחובר, לפני שהוא מסתיים. הפתרונות המקושרים כוללים קבצים מלאים.

### -1- ייבוא הספריות

ייבאו את ספריות הלקוח והתעבורה. עם **stdio**, לקוח מפעיל
שרת מקומי ומחליף איתו הודעות דרך הקלט והפלט הסטנדרטיים שלו.
למידע על שרת שמתארח בנפרד, ראו
[Streamable HTTP](../06-http-streaming/README.md). תעבורת HTTP+SSE הישנה יותר
הוצאה משימוש; אל תשתמשו בה במימושים חדשים.

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

ב-Java תיצרו לקוח שמתחבר לשרת MCP מהתרגיל הקודם. השתמשו באותו מבנה פרויקט של Java Spring Boot מתוך [תחילת העבודה עם שרת MCP](../../../../03-GettingStarted/01-first-server/solution/java), צרו מחלקת Java חדשה בשם `SDKClient` בתיקיית `src/main/java/com/microsoft/mcp/sample/client/` והוסיפו את הייבואים הבאים:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

עליכם להוסיף את התלויות הבאות לקובץ `Cargo.toml` שלכם.

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

מכאן תוכלו לייבא את הספריות הדרושות לקוד הלקוח שלכם.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

נעבור ליצירת המופעים.

### -2- יצירת מופעים של לקוח ותעבורה

עלינו ליצור מופע של התעבורה ומופע של הלקוח:

#### TypeScript

יש לקבע במפורש את הגרסה. `connect()` מבצע `server/discover`; שרת שאינו מציע את הגרסה הזאת ייכשל במקום לעבור לגרסה קודמת בשקט.

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

בדוגמה הזאת, `StdioServerParameters` מזהה את תהליך השרת.
`main` מחבר את הלקוח, שולח בקשת גילוי, מאמת את התגובה,
ומאמץ את היכולות שהשרת מפרסם. נקודת הכניסה מופעלת `main`
עם `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

בקוד שלפניכם ביצענו את הפעולות הבאות:

- ייבאנו את הספריות הנחוצות.
- יצרנו תעבורת stdio ויצרנו לקוח `mcpClient`. נשתמש באחרון כדי להציג תכונות של שרת MCP ולהפעיל אותן.

הארגומנט מצביע על קובץ DLL של שרת שעבר הידור. בנו את פרויקט
[השרת](./solution/server/README.md) האח הסמוך לפני הפעלת הלקוח הזה.

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

בקוד שלפניכם ביצענו את הפעולות הבאות:

- יצרנו מתודה ראשית שמגדירה תעבורת Streamable HTTP המצביעה אל `http://localhost:8080`; היא מתקשרת עם נקודת הקצה של MCP המוגדרת כברירת מחדל בשרת, `/mcp`.
- יצרנו מחלקת לקוח שמקבלת את התעבורה כפרמטר בבנאי.
- יצרנו לקוח סינכרוני מחבילת `io.modelcontextprotocol.modern` של ה-SDK הרשמי וביצענו גילוי באמצעות `2026-07-28`.
- השתמשו ב־ `HttpClientMcpTransport` עבור Streamable HTTP לכל בקשה, ללא אתחול מדור קודם או הפעלות פרוטוקול.

#### Rust

לקוח Rust שכלול במאגר מפעיל את השרת מתוך `03-GettingStarted/01-first-server/solution/rust`. הוא משתמש בגילוי עם `2026-07-28` כגרסה המועדפת היחידה שלו.

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- הצגת תכונות השרת

כעת יש לנו לקוח שיכול להתחבר כשהתוכנית מופעלת. עם זאת, הוא לא מציג בפועל את התכונות שלו, אז נעשה זאת עכשיו:

#### TypeScript

בדקו את התכונות שהשרת מפרסם:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

כאן אנחנו מציגים את המשאבים הזמינים, `list_resources()` ואת הכלים, `list_tools` ומדפיסים אותם.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

הדוגמה שלמעלה מראה איך אפשר להציג את הכלים בשרת. לאחר מכן מדפיסים את השם של כל כלי.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

בקוד שלפניכם ביצענו את הפעולות הבאות:

- קראנו ל־ `client.tools().list()` כדי לקבל את כלי השרת.
- קיבלנו אובייקט `ListToolsResult` שמכיל מידע על כל הכלים, כולל שמותיהם, תיאורים שלהם וסכמות הקלט שלהם.

הפרוטוקול כבר לא מגדיר את `ping`. כשצריך לבדוק תמיכה בגרסאות או יכולות, קראו ל־ `server/discover`.

נהדר, כעת אספנו את כל התכונות. השאלה היא מתי נשתמש בהן? ובכן, הלקוח הזה פשוט למדי; פשוט במובן זה שנצטרך לקרוא לתכונות במפורש כשנרצה להשתמש בהן. בפרק הבא ניצור לקוח מתקדם יותר, שיש לו גישה למודל שפה גדול משלו, LLM. אבל בינתיים, בואו נראה איך אפשר להפעיל את התכונות בשרת:

#### Rust

בפונקציה `main` אחרי שתתחברו ללקוח, קראו את פרטי השרת והציגו כמה מהתכונות שלו. אין `initialize` לחיצת יד; כל בקשה נושאת את המטא-נתונים של הפרוטוקול שלה.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- הפעלת תכונות

כדי להפעיל את התכונות, עלינו לוודא שציינו את הארגומנטים הנכונים, ובמקרים מסוימים גם את שם התכונה שאותה אנחנו רוצים להפעיל.

#### TypeScript

קראו את הברכה, קבלו את הנחיית הביקורת וקראו לפעולת החיבור:

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

בקוד שלפנינו ביצענו את הפעולות הבאות:

- קראנו למשאב בשם `greeting` באמצעות `read_resource`.
- הפעלנו כלי בשם `add` באמצעות `call_tool`.

#### .NET

1. נוסיף קוד שיקרא לכלי:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. כדי להדפיס את התוצאה, הנה קוד שמטפל בכך:

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

בקוד שלפנינו ביצענו את הפעולות הבאות:

- קראנו לכלי המחשבון באמצעות `client.tool(...).arguments(...).call()` הבנאי של ה-SDK המודרני.
- בכל קריאה לכלי מציינים את שם הכלי ו־ `Map` של הארגומנטים הנדרשים לכלי.
- כלי השרת מצפים לשמות פרמטרים מסוימים (כמו "a", "b" לפעולות מתמטיות).
- התוצאות מוחזרות כאובייקטי `CallToolResult` שמכילים את התגובה מהשרת.

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- הפעלת הלקוח

כדי להפעיל את הלקוח, הקלידו את הפקודה הבאה במסוף:

#### TypeScript

מתוך `solution/typescript`, הריצו:

```sh
npm ci
npm run build
npm run client
```

הלקוח מפעיל את שרת `build/index.js` האח שלו; אין צורך במסוף נפרד לשרת.

#### Python

מתוך `solution/python`, פעלו לפי הוראות
[ההתקנה](./solution/python/README.md)ואז הריצו:

```sh
python client.py
```

#### .NET

בנו את פרויקט [השרת](./solution/server/README.md), ואז הריצו את
הלקוח מתוך `solution/dotnet`:

```sh
dotnet run
```

#### Java

תחילה, ודאו ששרת ה-MCP פועל בכתובת `http://localhost:8080`. לאחר מכן הפעילו את הלקוח:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

לחלופין, תוכלו להפעיל את פרויקט הלקוח המלא שמופיע בתיקיית הפתרון `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

מתוך `solution/rust`, פעלו לפי
[מדריך ההתקנה של Rust](./solution/rust/README.md), ואז הריצו:

```bash
cargo fmt
cargo run
```

## מטלה

במטלה הזאת תשתמשו במה שלמדתם על יצירת לקוח, אך תיצרו לקוח משלכם.

הנה שרת שתוכלו להשתמש בו ולקרוא לו באמצעות קוד הלקוח שלכם. נסו להוסיף לשרת תכונות נוספות כדי להפוך אותו למעניין יותר.

### TypeScript

השתמשו בשרת הנוכחי הזה למטלה. הוסיפו כלי נוסף, ואז הרחיבו את הלקוח המקובע כדי לקרוא לו:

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

### Python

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


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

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

עיינו בדוגמאות הרשמיות להוספת [הנחיות](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ו־ [משאבים](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

בנוסף, היעזרו בקישור הזה כדי ללמוד איך להפעיל [הנחיות ומשאבים](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

ב־ [החלק הקודם](../../../../03-GettingStarted/01-first-server), למדתם איך ליצור שרת MCP פשוט ב-Rust. תוכלו להמשיך לבנות עליו או לעיין בקישור הזה כדי לראות דוגמאות נוספות לשרתי MCP המבוססים על Rust: [דוגמאות לשרתי MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## פתרון

תיקיית **הפתרון** מכילה לקוחות המותאמים לשפות השונות. חלקם מפעילים שרת
מקומי, ואילו לקוח Java מתחבר לשרת שפועל בנפרד.
היכולות ושלבי ההתקנה משתנים; פעלו לפי קובץ ה-README של השפה שלכם.

### 📁 מבנה הפתרון

בחרו שפה ב־ [אינדקס הפתרונות](./solution/README.md). לכל פתרון יש
קובצי פרויקט משלו ומדריך התקנה. ספריית `solution/server` כוללת
שרת .NET נוסף.

### 🚀 מה כל פתרון כולל

כל פתרון המותאם לשפה מסוימת כולל פרויקט או סקריפט וקובץ README
עם הוראות ההתקנה וההפעלה שלו.

### 📖 שימוש בפתרונות

פעלו לפי קובץ ה-README של השפה שבחרתם כדי להתקין תלויות, לבנות ולהפעיל
את הלקוח. **פלט לדוגמה של TypeScript** כולל אובייקט הנחיה וברכה
תבנית, טקסט המשאב ותוצאת כלי. לדוגמה:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

לתיעוד מלא ולהוראות מפורטות, ראו: **[📖 תיעוד הפתרון](./solution/README.md)**

## 🎯 דוגמאות מלאות

הדוגמאות העצמאיות האלה ממחישות פעולות שונות של לקוחות. הן לא
מממשות כולן את אותן התכונות או משתמשות באותו אמצעי תעבורה.

### דוגמאות מלאות זמינות

| שפה | קובץ | תיאור |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | לקוח Java המשתמש ב-Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | מלא# לקוח המשתמש באמצעי התעבורה stdio עם הפעלה אוטומטית של השרת |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | לקוח TypeScript המדגים כלים, משאב והנחיה |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | לקוח Python אסינכרוני העוקב אחר סמני עימוד כדי להציג את כל הכלים הזמינים |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | לקוח Rust עדכני המשתמש ב-Tokio לפעולות אסינכרוניות |

**מה החליף את זה:** הרישום הכפול של Rust הוסר כי הוא השתמש ב
מחזור החיים הישן ובנתיב לא קיים לשרת אח. השתמשו בפתרון Rust
[פתרון Rust](./solution/rust/README.md), שבוחר בגילוי מודרני.
ראו את [יומן השינויים מ-2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
למידע על לחיצת היד שהוסרה.

### תחילת העבודה עם דוגמאות מלאות

1. **בחרו את השפה המועדפת עליכם** מהטבלה שלמעלה
2. **עיינו בקובץ הדוגמה המלא** כדי להבין את המימוש כולו
3. **הריצו את הדוגמה** באמצעות [`complete_examples.md`](./complete_examples.md)
   או במדריך לפתרון Rust
4. **שנו והרחיבו** את הדוגמה בהתאם לצורך הספציפי שלכם

לתיעוד מפורט על הרצת הדוגמאות האלה והתאמתן, ראו: **[📖 תיעוד הדוגמאות המלאות](./complete_examples.md)**

### 💡 פתרון לעומת דוגמאות מלאות

| **תיקיית הפתרון** | **דוגמאות מלאות** |
|--------------------|--------------------- |
| מבנה פרויקט מלא עם קובצי בנייה | מימושים בקובץ יחיד |
| מוכנות להרצה עם תלויות | דוגמאות קוד ממוקדות |
| פרויקט ייחודי לשפה | חומר עזר לימודי |
| כלי פיתוח ייחודיים לשפה | השוואה בין שפות |

לשתי הגישות יש ערך — השתמשו ב **תיקיית הפתרון** עבור פרויקטים מלאים, וב **דוגמאות המלאות** ללמידה ולעיון.

## נקודות מרכזיות

אלה הנקודות המרכזיות בפרק זה בנוגע ללקוחות:

- אפשר להשתמש בהם גם כדי לגלות יכולות בשרת וגם כדי להפעיל אותן.
- יכולים להפעיל שרת במקביל להפעלה שלהם (כמו בפרק זה) אבל לקוחות יכולים גם להתחבר לשרתים שכבר פועלים.
- הם דרך מצוינת לבדוק את יכולות השרת לצד חלופות כמו Inspector, כפי שתואר בפרק הקודם.

## בדקו את הבנתכם

למה להציג את הכלים לפני שקוראים לאחד מהם? הרשימה מציינת ללקוח אילו כלים
זמינים ואיזה קלט מצפה כל כלי לקבל.

## משאבים נוספים

- [בניית לקוחות ב-MCP](https://modelcontextprotocol.io/quickstart/client)

## דוגמאות

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../../../../03-GettingStarted/samples/csharp)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../../../../03-GettingStarted/samples/python)
- [מחשבון Rust](../../../../03-GettingStarted/samples/rust)

## מה הלאה

- הבא: [יצירת לקוח עם LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
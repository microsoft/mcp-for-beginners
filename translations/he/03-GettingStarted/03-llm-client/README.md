# יצירת לקוח עם LLM

השיעור הזה מיועד ל [מפרט MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**רמה:** מתחילים. **הערכת זמן:** 45–90 דקות, לא כולל זמן ההגדרה
והקצאת השירות. **דרישות קדם:** [יצירת לקוח](../02-client/README.md).
חלק מהדוגמאות דורשות שירות מודל חיצוני ופרטי גישה.

**מסלול:** [הקודם: יצירת לקוח](../02-client/README.md) |
[הבא: VS Code](../04-vscode/README.md).

> [!NOTE]
> דוגמאות Java מתחברות באמצעות Streamable HTTP בכתובת
> `http://127.0.0.1:8080/mcp`. שרת המחשבון של Java מנהל משא ומתן על MCP
> `2026-07-28` באמצעות גילוי מודרני, ללא מנגנון נסיגה לתאימות לאחור.

עד כה יצרתם שרת ולקוח שקורא לו ישירות. בשיעור הזה אתם
מוסיפים מודל שפה גדול (LLM) ללקוח. המודל יכול
לפרש בקשה בשפה טבעית ולהציע כלי MCP; לאחר מכן הלקוח
שולח את הקריאה לכלי לשרת. בדקו קריאות לכלים לפני שתאפשרו
פעולות שיש להן תופעות לוואי. הפתרונות ל-Python, TypeScript, .NET, Java ו-Rust
מבקשים אישור. השתמשו בתרגיל רק בכלים מהימנים שאינם הרסניים.
קטעי ההדרכה שלהלן לא כוללים כולם את בדיקות האישור האלה; השתמשו בפתרונות המלאים המקושרים
במקום להעתיק קטע שאינו כולל הגנות.
הנחיות, הגדרות כלים ולעיתים גם תוצאות של כלים נשלחות לספק
המודל. אל תשתמשו בנתונים רגישים, ובדקו את התנאים והעלויות שלו.

## סקירה כללית

למדו כיצד לקוח מעמיד לרשות מודל את כלי השרת וכיצד הוא מטפל בקריאה
מוצעת לכלי.

## יעדי למידה

בסוף השיעור תוכלו:

- ליצור לקוח עם LLM.
- לקיים אינטראקציה חלקה עם שרת MCP באמצעות LLM.
- לספק חוויית משתמש קצה טובה יותר בצד הלקוח.

## גישה

כך הלקוח יקיים אינטראקציה עם השרת:

1. התחברו לשרת ורשמו את הכלים שלו ואת סכמות הקלט שלהם.
1. שלחו למודל בקשת משתמש ואת הגדרות הכלים.
1. אם המודל מציע קריאה לכלי, שלחו את הקריאה לשרת.
1. בדקו את התוצאה שהשרת מחזיר.

## תרגיל: יצירת לקוח עם LLM

בתרגיל הזה נלמד להוסיף LLM ללקוח שלנו.
בחרו שפה אחת ופעלו לפי מדריך הפתרון המקושר שלה לקבלת מידע על התלויות,
הפקודות, ההתנהגות הצפויה ופתרון בעיות. הקטעים מדגימים
כל שלב; הם לא כולם תוכניות עצמאיות.

### הגדרת ספק המודל

דוגמאות TypeScript, .NET ו-Rust משתמשות ב-Microsoft Foundry. דוגמת
[Python](./solution/python/README.md) משתמשת בספק תואם OpenAI,
ודוגמת Java שלהלן משתמשת ב-MiniMax. הגדירו רק את הספק הנדרש
לשפה שבחרתם.

עבור TypeScript, .NET או Rust, צרו משאב Microsoft Foundry,
פרסו מודל פעיל כגון `gpt-5.1`, והגדירו את משתני הסביבה הבאים:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

השתמשו בשם הפריסה בקריאות API. הוא עשוי להיות שונה משם המודל
הבסיסי. עיינו ב
[בלוח הזמנים להוצאה משימוש של מודלים ב-Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
לפני בחירת מודל.

GitHub Models הוצא משימוש ב-30 ביולי 2026.

### -1- התחברות לשרת

תחילה ניצור את הלקוח שלנו:

#### TypeScript

השתמשו בפתרון [TypeScript הניתן להרצה](solution/typescript/README.md) עם Node.js 26.14.0. הוא משתמש ב `@modelcontextprotocol/client@2.4.0` ומצמיד גילוי מודרני:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

השתמשו ב [מדריך הפתרון ל-Python](./solution/python/README.md) כדי להתקין את
התלויות, להגדיר את הספק ולהריץ את הלקוח המלא.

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

בקוד הקודם ביצענו את הפעולות הבאות:

- ייבאנו את הספריות הדרושות ל-MCP
- יצרנו לקוח

#### .NET

השתמשו ב [מדריך הפתרון ל-.NET](./solution/dotnet/README.md) כדי לבנות את
השרת והלקוח לפני הרצת הדוגמה.

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

הפעילו את שרת המחשבון כמתואר ב
[מדריך הפתרון ל-Java](./solution/java/README.md).

תחילה תצטרכו להוסיף את התלויות של LangChain4j לקובץ `pom.xml` . הוסיפו את התלויות האלה כדי לאפשר שילוב MCP ואת ממשק ה-API של MiniMax התואם ל-OpenAI:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

הגדירו את מפתח ה-API של MiniMax, ואם תרצו גם את נקודת הקצה והמודל.
מודל ברירת המחדל הוא `MiniMax-M3.1-Flash`; השתמשו ב `MiniMax-M3` עבור המודל האחר
הנוכחי. ערכי `MINIMAX_MODEL_ID` מדור קודם או מותאמים אישית מועברים
ללא שינוי; הזמינות תלויה בנקודת הקצה שלכם. אם `OPENAI_BASE_URL`
אינו מוגדר, `MINIMAX_REGION` תומך ב `global_en` וב `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

כדי לבחור את נקודת הקצה לפי אזור במקום זאת, השמיטו את `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

לאחר מכן צרו את מחלקת לקוח Java שלכם:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

בקוד הקודם ביצענו את הפעולות הבאות:

- **הוספנו תלויות של LangChain4j**: נדרשות לשילוב MCP ולממשק ה-API של MiniMax התואם ל-OpenAI
- **ייבאנו את ספריות LangChain4j**: לשילוב MCP ולפונקציונליות של מודל צ'אט OpenAI
- **יצרנו `ChatModel`**: שהוגדר לשימוש ב-MiniMax עם מפתח ה-API של MiniMax, נקודת הקצה ומזהה מודל נתמך
- **הגדרנו העברת HTTP**: התחברות לשרת MCP בכתובת `http://127.0.0.1:8080/mcp` באמצעות Streamable HTTP.
- **יצרנו לקוח MCP**: שיטפל בתקשורת עם השרת
- **השתמשנו בתמיכה המובנית של LangChain4j ב-MCP**: שמייעלת את השילוב בין LLMs לשרתי MCP

#### Rust

הפתרון שכלול במאגר [Rust](./solution/rust/README.md) מפעיל את
[דוגמת שרת Rust הראשון](../01-first-server/solution/rust/README.md) כתהליך
בן. הפרויקט שלו כבר כולל את התלויות הבאות:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> אין ספרייה רשמית של Rust עבור OpenAI, אולם ה `async-openai` crate [המתוחזקת בידי הקהילה](https://docs.rs/async-openai/latest/async_openai/) נמצאת בשימוש נפוץ.

פתחו את הקובץ `src/main.rs` והחליפו את התוכן שלו בקוד הבא:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

הקוד הזה מגדיר יישום Rust שמתחבר לשרת MCP ולפריסת מודל של
Microsoft Foundry לצורך אינטראקציות עם LLM.

> [!IMPORTANT]
> הגדירו את `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, ואת
> `AZURE_OPENAI_DEPLOYMENT` לפני הרצת היישום.

מצוין, בשלב הבא נרשום את היכולות של השרת.

### -2- הצגת יכולות השרת

כעת נתחבר לשרת ונבקש לקבל את היכולות שלו:

#### TypeScript

אחזרו את סכמות הכלים המלאות. אל תשלחו למודל רק את ה `properties` שלהם:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

הנה מה שהוספנו:

- הצגנו משאבים וכלים והדפסנו אותם. עבור כלים הצגנו גם את `input_schema` (ה `inputSchema` של הכלי בפרוטוקול MCP) שבה נשתמש בהמשך.

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

בקוד הקודם ביצענו את הפעולות הבאות:

- רשמנו את הכלים הזמינים בשרת MCP
- עבור כל כלי, רשמנו את השם, התיאור והסכמה שלו. נשתמש באחרונה כדי לקרוא לכלים בקרוב.

#### Java

קטע ההדרכה הזה אינו מבקש אישור. הפתרון ל
[Java](./solution/java/README.md) עוטף את הספק כך שיידרש
אישור לפני הפעלת כלי שהמודל הציע.

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

בקוד הקודם ביצענו את הפעולות הבאות:

- יצרנו ספק כלים `McpToolProvider` שמגלה אוטומטית את כל הכלים משרת MCP ורושם אותם
- ספק הכלים מטפל באופן פנימי בהמרה בין סכמות הכלים של MCP לפורמט הכלים של LangChain4j
- גישה זו מפשטת את תהליך הרישום וההמרה הידניים של הכלים

#### Rust

אחזור כלים משרת MCP מתבצע באמצעות המתודה `list_tools` . בפונקציה `main` שלכם, לאחר הגדרת לקוח MCP, הוסיפו את הקוד הבא:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- המרת יכולות השרת לכלי LLM

השלב הבא לאחר רישום יכולות השרת הוא להמיר אותן לפורמט שה-LLM מבין. לאחר שנעשה זאת, נוכל לספק את היכולות האלה ככלים ל-LLM שלנו.

#### TypeScript

העבירו את ה-MCP המלא `inputSchema` אל פונקציית המודל בתור ה `parameters`שלה. השאירו את `type`, `properties`, `required`, ואת כל האילוצים המקוננים ללא שינוי:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. תחילה ניצור את פונקציית ההמרה הבאה

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    בפונקציה שלמעלה `convert_to_llm_tools` אנחנו לוקחים תגובת כלי MCP וממירים אותה לפורמט שה-LLM יכול להבין.

2. כעת נעדכן את קוד הלקוח שלנו כך שישתמש בפונקציה הזאת, כך:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    כאן אנחנו מוסיפים קריאה ל `convert_to_llm_tool` כדי להמיר את תגובת כלי ה-MCP למשהו שנוכל להזין ל-LLM בהמשך.

#### .NET

1. נוסיף קוד להמרת תגובת כלי MCP למשהו שה-LLM יכול להבין

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

בקוד הקודם ביצענו את הפעולות הבאות:

- יצרנו פונקציה `ConvertFrom` שמקבלת שם, תיאור וסכמת קלט.
- יצרנו OpenAI `ChatTool` מתוך סכמת ה-JSON של כלי MCP.

2. נראה כיצד לעדכן קוד קיים כדי לנצל את הפונקציה הזאת:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

בקוד הקודם ביצענו את הפעולות הבאות:

- עדכנו את הפונקציה כך שתמיר את תגובת כלי MCP לכלי LLM. נדגיש את הקוד שהוספנו:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

העבירו את ה `Tool.JsonSchema` המלא אל `ConvertFrom`, כולל `type`, `properties`ו `required`. העברת `properties` בלבד מאבדת אילוצי אימות. מתקן המודל המקומי מוודא שהסכמה המלאה נשמרת.

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

בקוד הקודם ביצענו את הפעולות הבאות:

- הגדרנו ממשק `Bot` פשוט לאינטראקציות בשפה טבעית
- השתמשנו ב `AiServices` של LangChain4j כדי לקשור אוטומטית בין ה-LLM לספק כלי MCP
- המסגרת מטפלת אוטומטית בהמרת סכמת הכלים ובקריאות לפונקציות מאחורי הקלעים
- גישה זו מייתרת המרה ידנית של כלים — LangChain4j מטפל בכל המורכבות של המרת כלי MCP לפורמט התואם ל-LLM

#### Rust

כדי להמיר את תגובת כלי MCP לפורמט שה-LLM יכול להבין, נוסיף פונקציית עזר שמעצבת את רשימת הכלים. הוסיפו את הקוד הבא לקובץ `main.rs` שלכם, מתחת לפונקציה `main` . היא תיקרא בעת שליחת בקשות ל-LLM:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

מצוין, כעת אנחנו מוכנים לטפל בבקשות משתמש. נעבור לזה בשלב הבא.

### -4- טיפול בבקשת הנחיה מהמשתמש

בחלק הזה של הקוד נטפל בבקשות משתמש.

#### TypeScript

הפתרון ל [TypeScript](./solution/typescript/README.md) מאמת את הארגומנטים שסופקו על ידי המודל ומבקש
אישור. קטע ההדרכה הבא מפעיל כלים באופן אוטומטי; אל תשתמשו בו עם כלים שיש להם תופעות לוואי. הריצו את
עבור מתקן מודל מקומי; קריאות פעילות ל-Azure OpenAI דורשות
`npm test` פרטי גישה ואינן מכוסות בבדיקה הזאת.
Python

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### נוסיף ייבואים הדרושים לקריאה ל-LLM

1. כעת נוסיף את הפונקציה שתבצע את הקריאה ל-LLM. קטע ההדרכה הזה

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. מבצע קריאות אוטומטית; הפתרון ל
    Python
    [דורש אישור במקום זאת.](./solution/python/README.md) הדוגמה הזאת משתמשת במודל
    הפעיל
    . בדקו את `gpt-5.1` לוח הזמנים להוצאה משימוש של מודלים ב-Microsoft Foundry
    [בעת בחירת מודל ליישום שלכם.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    בקוד הקודם ביצענו את הפעולות הבאות:

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    בקוד הקודם ביצענו את הפעולות הבאות:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. השלב האחרון, נעדכן את הקוד הראשי שלנו:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    זהו, זה היה השלב האחרון. בקוד שלמעלה אנחנו:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

קטעי ההדרכה הבאים מפעילים כלים שהוצעו ללא אישור.
השתמשו ב [פתרון ה-.NET](./solution/dotnet/README.md) כדי לבדוק ולאשר
את שם הכלי ואת הארגומנטים לפני ההפעלה.

1. נראה קצת קוד לשליחת בקשת prompt ל-LLM:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    בקוד הקודם:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. שלב אחרון, בואו נראה אם ה-LLM חושב שעלינו להפעיל פונקציה:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    בקוד הקודם:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

הנה הקוד המלא:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

בקוד הקודם:

- השתמשנו בפקודות בשפה טבעית כדי פשוט לקיים אינטראקציה עם הכלים של שרת MCP
- המסגרת LangChain4j מטפלת באופן אוטומטי ב:
  - המרת פקודות המשתמש לקריאות לכלים כשצריך
  - קריאה לכלי MCP המתאימים על סמך החלטת ה-LLM
  - ניהול זרימת השיחה בין ה-LLM לשרת MCP
- המתודה `bot.chat()` מחזירה תשובות בשפה טבעית שעשויות לכלול תוצאות מהפעלת כלי MCP
- הגישה הזו מספקת חוויית משתמש חלקה, שבה המשתמשים אינם צריכים להכיר את המימוש הבסיסי של MCP

לקבלת הלקוח המלא, כולל הממשק `Bot` ראו את
[מדריך הפתרון ב-Java](./solution/java/README.md).

#### Rust

כאן מתבצע רוב העבודה. נקרא ל-LLM עם בקשת המשתמש הראשונית, ואז נעבד את התגובה כדי לבדוק אם יש צורך להפעיל כלים כלשהם. אם כן, נפעיל את הכלים ונמשיך את השיחה עם ה-LLM עד שלא יהיה צורך בקריאות נוספות לכלים ולקבלת תגובה סופית.

קטע ההדרכה הבא מפעיל כלים שהוצעו ללא אישור.
השתמשו ב [פתרון ה-Rust](./solution/rust/README.md) כדי לבדוק ולאשר
את שם הכלי ואת הארגומנטים לפני ההפעלה.

נבצע כמה קריאות ל-LLM, לכן נגדיר פונקציה שתטפל בקריאה ל-LLM. הוסיפו את הפונקציה הבאה לקובץ ה `main.rs` שלכם:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

הפונקציה הזו מקבלת את לקוח ה-LLM, רשימת הודעות (כולל בקשת המשתמש), כלים משרת MCP, ושולחת בקשה ל-LLM, תוך החזרת התגובה.

התגובה מה-LLM תכיל מערך של `choices`. נצטרך לעבד את התוצאה כדי לבדוק אם יש `tool_calls` כאלה. כך נדע שה-LLM מבקש להפעיל כלי מסוים עם ארגומנטים. הוסיפו את הקוד הבא לתחתית הקובץ שלכם כדי להגדיר פונקציה לטיפול בתגובת ה-LLM: `main.rs` בקובץ שלכם כדי להגדיר פונקציה לטיפול בתגובת ה-LLM:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

אם `tool_calls` נמצאים, הפונקציה מחלצת את פרטי הכלי, קוראת לשרת MCP עם בקשת הכלי ומוסיפה את התוצאות להודעות השיחה. לאחר מכן היא ממשיכה את השיחה עם ה-LLM, וההודעות מתעדכנות בתגובת העוזר ובתוצאות קריאת הכלי.

כדי לחלץ את פרטי קריאת הכלי שה-LLM מחזיר עבור קריאות MCP, נוסיף פונקציית עזר נוספת שתמצה את כל הדרוש לביצוע הקריאה. הוסיפו את הקוד הבא לתחתית הקובץ שלכם `main.rs` :

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

כעת, כשכל החלקים מוכנים, נוכל לטפל בבקשת המשתמש הראשונית ולקרוא ל-LLM. עדכנו את הפונקציה שלכם `main` כך שתכלול את הקוד הבא:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

הפעולה הזו תשלח ל-LLM בקשה ראשונית של המשתמש לחשב את הסכום של שני מספרים, ותעבד את התגובה כדי לטפל בקריאות לכלים באופן דינמי.

נהדר, הצלחתם!!

## תרגיל

קחו את הקוד מהתרגיל והרחיבו את השרת באמצעות כלים נוספים. לאחר מכן צרו לקוח עם LLM, כמו בתרגיל, ובדקו אותו באמצעות פקודות שונות כדי לוודא שכל הכלים בשרת מופעלים באופן דינמי. בניית לקוח בדרך הזו מספקת למשתמש הקצה חוויית משתמש מצוינת, משום שהוא יכול להשתמש בפקודות בשפה טבעית במקום בפקודות לקוח מדויקות, ואינו צריך לדעת כלל שקוראים לשרת MCP.

## פתרון

[פתרון](./solution/README.md)

## נקודות עיקריות

- הוספת LLM ללקוח מאפשרת למשתמשים דרך טובה יותר ליצור אינטראקציה עם שרתי MCP.
- צריך להמיר את התגובה של שרת MCP לפורמט שה-LLM יכול להבין.

## בדקו את הבנתכם

האם המודל מפעיל את כלי ה-MCP ישירות? לא. הלקוח מקבל את בחירת הכלי של
המודל וקורא לשרת. לקוחות מסוימים מחזירים את התוצאה למודל; בדוגמאות של TypeScript ושל .NET מדפיסים אותה במקום זאת.
למודל; בדוגמאות של TypeScript ושל .NET מדפיסים אותה במקום זאת.

## דוגמאות

- [מחשבון Java](../samples/java/calculator/README.md)
- [מחשבון .NET](../../../../03-GettingStarted/samples/csharp)
- [מחשבון JavaScript](../samples/javascript/README.md)
- [מחשבון TypeScript](../samples/typescript/README.md)
- [מחשבון Python](../../../../03-GettingStarted/samples/python)
- [מחשבון Rust](../../../../03-GettingStarted/samples/rust)

## משאבים נוספים

## מה הלאה

- הבא: [שימוש בשרת באמצעות Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
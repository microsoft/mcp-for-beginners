# Створення клієнта з LLM

Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Рівень:** Початковий. **Орієнтовна тривалість:** 45–90 хвилин, без урахування налаштування
та підготовки сервісу. **Необхідна умова:** [Створення клієнта](../02-client/README.md).
У деяких прикладах потрібні зовнішній сервіс моделі та облікові дані.

**Послідовність:** [Назад: Створення клієнта](../02-client/README.md) |
[Далі: VS Code](../04-vscode/README.md).

> [!NOTE]
> Приклади Java підключаються через Streamable HTTP на
> `http://127.0.0.1:8080/mcp`. Сервер калькулятора Java узгоджує MCP
> `2026-07-28` за допомогою сучасного виявлення без застарілого резервного варіанта.

Досі ви створили сервер і клієнт, який викликає його безпосередньо. У цьому
уроці ви додасте до клієнта велику мовну модель (LLM) . Модель може
інтерпретувати запит природною мовою та запропонувати інструмент MCP; клієнт
потім надсилає цей виклик інструмента серверу. Перевіряйте виклики інструментів, перш ніж дозволяти
операції з побічними ефектами. Рішення для Python, TypeScript, .NET, Java та Rust
запитують підтвердження. Для вправи використовуйте лише надійні інструменти без руйнівних дій.
У наведених нижче навчальних фрагментах ці перевірки підтвердження є не всюди; використовуйте
повні рішення за посиланнями, а не копіюйте фрагмент без захисту.
Запити, визначення інструментів і, у деяких прикладах, результати роботи інструментів надсилаються
постачальнику моделі. Не використовуйте конфіденційні дані та перевіряйте умови й вартість послуг.

## Огляд

Дізнайтеся, як клієнт надає моделі інструменти сервера та обробляє запропонований
виклик інструмента.

## Навчальні цілі

Після завершення цього уроку ви зможете:

- Створити клієнт із LLM.
- Безперешкодно взаємодіяти із сервером MCP за допомогою LLM.
- Забезпечити кращу взаємодію з користувачем на боці клієнта.

## Підхід

Ось як клієнт взаємодіятиме із сервером:

1. Підключитися до сервера та отримати список його інструментів і схем їхніх вхідних даних.
1. Надіслати запит користувача та визначення інструментів моделі.
1. Якщо модель запропонує виклик інструмента, надіслати цей виклик серверу.
1. Перевірити результат, повернутий сервером.

## Вправа: створення клієнта з LLM

У цій вправі ми навчимося додавати LLM до клієнта.
Виберіть одну мову та дотримуйтеся пов’язаного з нею посібника з рішенням, де наведено залежності,
команди, очікувану поведінку та способи усунення неполадок. Фрагменти демонструють
кожен крок; це не завжди самостійні програми.

### Налаштування постачальника моделі

У прикладах для TypeScript, .NET і Rust використовується Microsoft Foundry. У
[прикладі для Python](./solution/python/README.md) використовується сумісний з OpenAI
постачальник, а в наведеному нижче прикладі для Java — MiniMax. Налаштуйте лише
постачальника, потрібного для вибраної мови.

Для TypeScript, .NET або Rust створіть ресурс Microsoft Foundry,
розгорніть активну модель, наприклад `gpt-5.1`, і задайте такі змінні середовища:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

У викликах API використовуйте назву розгортання. Вона може відрізнятися від назви базової моделі.
Перш ніж вибирати модель, перегляньте
[графік припинення підтримки моделей Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

Підтримку GitHub Models припинено 30 липня 2026 року.

### -1- Підключення до сервера

Спершу створімо клієнт:

#### TypeScript

Скористайтеся [готовим до запуску рішенням для TypeScript](solution/typescript/README.md) на Node.js 26.14.0. У ньому використовується `@modelcontextprotocol/client@2.4.0` та закріплено сучасне виявлення:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Скористайтеся [посібником із рішення для Python](./solution/python/README.md) для встановлення
залежностей, налаштування постачальника та запуску повного клієнта.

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

У попередньому коді ми:

- Імпортували потрібні бібліотеки MCP
- Створили клієнт

#### .NET

Скористайтеся [посібником із рішення для .NET](./solution/dotnet/README.md) щоб зібрати
сервер і клієнт перед запуском прикладу.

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

Запустіть сервер калькулятора, як описано в
[посібнику з рішення для Java](./solution/java/README.md).

Спочатку потрібно додати залежності LangChain4j до `pom.xml` файлу. Додайте ці залежності, щоб увімкнути інтеграцію з MCP та API MiniMax, сумісний з OpenAI:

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

Задайте ключ API MiniMax і, за потреби, кінцеву точку та модель.
За замовчуванням використовується модель `MiniMax-M3.1-Flash`; для іншої `MiniMax-M3` поточної моделі скористайтеся
явними застарілими або користувацькими значеннями `MINIMAX_MODEL_ID` передаються
без змін; доступність залежить від вашої кінцевої точки. Якщо `OPENAI_BASE_URL`
не задано, `MINIMAX_REGION` підтримує `global_en` та `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Щоб вибрати кінцеву точку за регіоном, натомість не вказуйте `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Потім створіть клас клієнта Java:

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

У попередньому коді ми:

- **Додали залежності LangChain4j**: Вони потрібні для інтеграції з MCP та API MiniMax, сумісного з OpenAI
- **Імпортували бібліотеки LangChain4j**: Для інтеграції з MCP і функцій чат-моделі OpenAI
- **Створили `ChatModel`**: Налаштовано для роботи з MiniMax за допомогою вашого ключа API MiniMax, кінцевої точки та підтримуваного ідентифікатора моделі
- **Налаштували транспорт HTTP**: Підключення до сервера MCP за адресою `http://127.0.0.1:8080/mcp` через Streamable HTTP.
- **Створили клієнт MCP**: Він забезпечуватиме зв’язок із сервером
- **Використали вбудовану підтримку MCP у LangChain4j**: Вона спрощує інтеграцію між LLM і серверами MCP

#### Rust

Додане до репозиторію [рішення для Rust](./solution/rust/README.md) запускає
[приклад першого сервера на Rust](../01-first-server/solution/rust/README.md) як
дочірній процес. У проєкті вже є такі залежності:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Офіційної бібліотеки Rust для OpenAI немає, проте `async-openai` крейту [підтримує спільнота](https://docs.rs/async-openai/latest/async_openai/) і вона широко використовується.

Відкрийте `src/main.rs` файл і замініть його вміст наведеним нижче кодом:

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

Цей код налаштовує застосунок Rust, який підключається до сервера MCP і
розгортання моделі Microsoft Foundry для взаємодії з LLM.

> [!IMPORTANT]
> Задайте `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, а також
> `AZURE_OPENAI_DEPLOYMENT` перед запуском застосунку.

Чудово, тепер перелічімо можливості сервера.

### -2- Перелік можливостей сервера

Тепер підключимося до сервера й запитаємо його про доступні можливості:

#### TypeScript

Отримуйте повні схеми інструментів. Не надсилайте моделі лише їхні `properties` до моделі:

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

Ось що ми додали:

- Перелічили ресурси й інструменти та вивели їх. Для інструментів ми також перелічуємо `input_schema` (схему інструмента `inputSchema` у протоколі MCP) яку використаємо пізніше.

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

У попередньому коді ми:

- Перелічили інструменти, доступні на сервері MCP
- Для кожного інструмента перелічили назву, опис і схему. Останню ми невдовзі використаємо для виклику інструментів.

#### Java

У цьому навчальному фрагменті підтвердження не запитується. Рішення для
[Java](./solution/java/README.md) обгортає постачальника, щоб вимагати
підтвердження перед виконанням запропонованого моделлю інструмента.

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

У попередньому коді ми:

- Створили `McpToolProvider` який автоматично знаходить і реєструє всі інструменти сервера MCP
- Постачальник інструментів самостійно перетворює схеми інструментів MCP у формат інструментів LangChain4j
- Такий підхід усуває потребу вручну перелічувати й перетворювати інструменти

#### Rust

Отримання інструментів із сервера MCP виконується за допомогою методу `list_tools` . У вашій `main` функції після налаштування клієнта MCP додайте такий код:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Перетворення можливостей сервера на інструменти LLM

Після переліку можливостей сервера наступний крок — перетворити їх у формат, зрозумілий LLM. Після цього ми зможемо надати ці можливості нашій LLM як інструменти.

#### TypeScript

Передайте повний об’єкт MCP `inputSchema` як `parameters`моделі. Збережіть `type`, `properties`, `required`і всі вкладені обмеження без змін:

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

1. Спершу створімо таку функцію-перетворювач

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

    У наведеній вище функції `convert_to_llm_tools` ми перетворюємо відповідь з інструментом MCP у формат, зрозумілий LLM.

2. Тепер оновімо код клієнта, щоб він використовував цю функцію, ось так:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Тут ми додаємо виклик `convert_to_llm_tool` для перетворення відповіді з інструментом MCP на дані, які згодом можна передати LLM.

#### .NET

1. Додаймо код для перетворення відповіді з інструментом MCP на формат, зрозумілий LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

У попередньому коді ми:

- Створили функцію `ConvertFrom` яка приймає назву, опис і схему вхідних даних.
- Створили об’єкт OpenAI `ChatTool` на основі JSON-схеми інструмента MCP.

2. Погляньмо, як оновити наявний код, щоб скористатися наведеною вище функцією:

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

У попередньому коді ми:

- Оновили функцію для перетворення відповіді з інструментом MCP на інструмент LLM. Розгляньмо доданий код:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Передайте повний об’єкт `Tool.JsonSchema` до `ConvertFrom`, включно з `type`, `properties`і `required`. Передавання лише `properties` призводить до втрати обмежень перевірки. Локальний тестовий макет моделі перевіряє повну схему.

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

У попередньому коді ми:

- Визначили простий інтерфейс `Bot` для взаємодії природною мовою
- Використали `AiServices` LangChain4j для автоматичного зв’язування LLM із постачальником інструментів MCP
- Фреймворк автоматично обробляє перетворення схем інструментів і виклики функцій
- Такий підхід усуває потребу вручну перетворювати інструменти: LangChain4j бере на себе всю складність перетворення інструментів MCP у сумісний із LLM формат

#### Rust

Щоб перетворити відповідь з інструментом MCP на формат, зрозумілий LLM, додамо допоміжну функцію для форматування списку інструментів. Додайте наведений нижче код до `main.rs` файлу під `main` функцією. Вона викликатиметься під час надсилання запитів до LLM:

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

Чудово, тепер ми налаштували обробку запитів користувачів. Розгляньмо це далі.

### -4- Обробка запиту користувача

У цій частині коду ми оброблятимемо запити користувачів.

#### TypeScript

У [рішенні для TypeScript](./solution/typescript/README.md) перевіряються аргументи, надані моделлю, і запитується
підтвердження. Наведений нижче навчальний фрагмент
автоматично викликає інструменти; не використовуйте його з інструментами, що мають побічні ефекти. Запустіть
`npm test` для локального тестового макета моделі; для викликів Azure OpenAI потрібні
облікові дані, і цей тест їх не охоплює.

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

#### Python

1. Додаймо імпорти, потрібні для виклику LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Тепер додаймо функцію, яка викликатиме LLM. Цей навчальний фрагмент
    автоматично виконує виклики; натомість
    [рішення для Python](./solution/python/README.md) вимагає підтвердження.
    У цьому прикладі використовується
    активна `gpt-5.1` модель. Перевірте
    [графік припинення підтримки моделей Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    під час вибору моделі для застосунку.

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

    У попередньому коді ми:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Останній крок — оновімо основний код:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ось і все, останній крок. У наведеному вище коді ми:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

У наведених нижче навчальних фрагментах запропоновані інструменти виконуються без підтвердження.
Скористайтеся [рішенням для .NET](./solution/dotnet/README.md) щоб перевірити й підтвердити
назву інструмента та аргументи перед виконанням.

1. Погляньмо на код для надсилання запиту з промптом до LLM:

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

    У попередньому фрагменті коду ми:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Останній крок — подивімося, чи вважає LLM, що потрібно викликати функцію:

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

    У попередньому фрагменті коду ми:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Ось повний код:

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

У попередньому фрагменті коду ми:

- Використали прості промпти природною мовою для взаємодії з інструментами MCP-сервера
- Фреймворк LangChain4j автоматично обробляє:
  - перетворення промптів користувача на виклики інструментів, коли це потрібно
  - виклик відповідних інструментів MCP на основі рішення LLM
  - керування перебігом розмови між LLM і MCP-сервером
- Метод `bot.chat()` повертає відповіді природною мовою, які можуть містити результати виконання інструментів MCP
- Такий підхід забезпечує зручну взаємодію з користувачем: йому не потрібно знати про базову реалізацію MCP

Щоб переглянути повний клієнт, зокрема `Bot` інтерфейс, дивіться
[посібник із рішення для Java](./solution/java/README.md).

#### Rust

Саме тут відбувається основна частина роботи. Ми надішлемо LLM початковий промпт користувача, а потім обробимо відповідь, щоб з’ясувати, чи потрібно викликати якісь інструменти. Якщо так, викличемо ці інструменти й продовжимо розмову з LLM, доки більше не знадобляться виклики інструментів і ми не отримаємо остаточну відповідь.

У наведеному нижче навчальному фрагменті запропоновані інструменти виконуються без підтвердження.
Скористайтеся [рішенням для Rust](./solution/rust/README.md) щоб перевірити й підтвердити
назву інструмента та аргументи перед виконанням.

Ми кілька разів звертатимемося до LLM, тож визначмо функцію для обробки виклику LLM. Додайте наведену нижче функцію до свого `main.rs` файлу:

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

Ця функція отримує клієнт LLM, список повідомлень (разом із промптом користувача), інструменти з MCP-сервера та надсилає запит до LLM, повертаючи відповідь.

Відповідь від LLM міститиме масив `choices`. Потрібно обробити результат і з’ясувати, чи є там `tool_calls` . Це дасть змогу визначити, що LLM просить викликати певний інструмент із відповідними аргументами. Додайте наведений нижче код у кінець свого `main.rs` файлу, щоб визначити функцію для обробки відповіді LLM:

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

Якщо є `tool_calls` , функція витягує дані про інструмент, надсилає запит до MCP-сервера й додає результати до повідомлень розмови. Потім вона продовжує розмову з LLM, оновлюючи повідомлення відповіддю асистента та результатами виклику інструмента.

Щоб отримати дані про виклики інструментів MCP, які повертає LLM, додамо ще одну допоміжну функцію, яка витягуватиме все необхідне для виклику. Додайте наведений нижче код у кінець свого `main.rs` файлу:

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

Тепер, коли всі складові готові, можна обробити початковий промпт користувача й викликати LLM. Оновіть свою `main` функцію, додавши наведений нижче код:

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

Цей код надсилає LLM початковий промпт користувача із запитом на обчислення суми двох чисел і обробляє відповідь, динамічно виконуючи виклики інструментів.

Чудово, у вас усе вийшло!

## Завдання

Візьміть код із вправи й розширте сервер, додавши ще кілька інструментів. Потім створіть клієнт із LLM, як у вправі, і перевірте його за допомогою різних промптів, щоб переконатися, що всі інструменти сервера викликаються динамічно. Такий підхід до створення клієнта забезпечує чудову взаємодію з користувачем: замість точних команд клієнта можна використовувати промпти, не замислюючись про виклики MCP-сервера.

## Рішення

[Рішення](./solution/README.md)

## Основні висновки

- Додавання LLM до клієнта дає користувачам змогу зручніше взаємодіяти з MCP-серверами.
- Потрібно перетворити відповідь MCP-сервера на формат, зрозумілий LLM.

## Перевірте, що ви засвоїли

Чи виконує модель інструмент MCP безпосередньо? Ні. Клієнт отримує від моделі
вибір інструмента й викликає сервер. Деякі клієнти передають результат назад
моделі; приклади TypeScript і .NET натомість виводять його.

## Приклади

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор на Rust](../../../../03-GettingStarted/samples/rust)

## Додаткові ресурси

## Що далі

- Далі: [Використання сервера у Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Създаване на клиент с LLM

Този урок е насочен към [спецификацията MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Начинаещ. **Оценка за планиране:** 45–90 минути, без времето за настройка
и предоставяне на услуги. **Предварително условие:** [Създаване на клиент](../02-client/README.md).
Някои примери изискват външна услуга за модели и идентификационни данни.

**Поредица:** [Предишно: Създаване на клиент](../02-client/README.md) |
[Следващо: VS Code](../04-vscode/README.md).

> [!NOTE]
> Примерите на Java се свързват чрез Streamable HTTP на адрес
> `http://127.0.0.1:8080/mcp`. Java сървърът за калкулатор договаря MCP
> `2026-07-28` чрез съвременно откриване, без резервен вариант за стария механизъм.

Досега създадохте сървър и клиент, който го извиква директно. В този
урок добавяте голям езиков модел (LLM) към клиента. Моделът може да
разтълкува заявка на естествен език и да предложи инструмент на MCP; след това клиентът
изпраща извикването на инструмента към сървъра. Преглеждайте извикванията на инструменти, преди да разрешите
операции със странични ефекти. Решенията за Python, TypeScript, .NET, Java и Rust
изискват одобрение. За упражнението използвайте само надеждни инструменти, които не променят данни.
Показаните по-долу обучителни откъси не включват всички тези проверки за одобрение; използвайте
свързаните пълни решения, вместо да копирате откъс без предпазни мерки.
Подканите, дефинициите на инструменти и в някои примери резултатите от инструментите се изпращат до
доставчика на модела. Не използвайте чувствителни данни и проверете условията и разходите.

## Общ преглед

Научете как клиентът предоставя инструментите на сървъра на модел и обработва предложено
извикване на инструмент.

## Цели на обучението

В края на този урок ще можете да:

- Създадете клиент с LLM.
- Взаимодействате безпроблемно със сървър на MCP чрез LLM.
- Осигурите по-добро изживяване за крайния потребител от страна на клиента.

## Подход

Ето как клиентът ще взаимодейства със сървъра:

1. Свържете се със сървъра и изведете списъка с неговите инструменти и схемите им за вход.
1. Изпратете заявка на потребителя и дефинициите на инструментите към модела.
1. Ако моделът предложи извикване на инструмент, изпратете това извикване към сървъра.
1. Проверете резултата, върнат от сървъра.

## Упражнение: Създаване на клиент с LLM

В това упражнение ще научим как да добавим LLM към клиента си.
Изберете един език и следвайте свързаното ръководство за решение за зависимости,
команди, очаквано поведение и отстраняване на проблеми. Фрагментите илюстрират
всяка стъпка; не всички са самостоятелни програми.

### Конфигуриране на доставчика на модел

Примерите на TypeScript, .NET и Rust използват Microsoft Foundry. Примерът на
[Python](./solution/python/README.md) използва доставчик, съвместим с OpenAI,
а примерът на Java по-долу използва MiniMax. Конфигурирайте само
доставчика, необходим за избрания от вас език.

За TypeScript, .NET или Rust създайте ресурс в Microsoft Foundry,
разположете активен модел, например `gpt-5.1`, и задайте следните променливи на средата:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Използвайте името на разполагането в извикванията на API. То може да се различава от името на базовия модел.
Преди да изберете модел, прегледайте
[графика за прекратяване на поддръжката на модели в Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models беше спрян на 30 юли 2026 г.

### -1- Свързване със сървъра

Първо ще създадем клиента си:

#### TypeScript

Използвайте [работещото решение на TypeScript](solution/typescript/README.md) с Node.js 26.14.0. То използва `@modelcontextprotocol/client@2.4.0` и фиксира съвременното откриване:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Използвайте [ръководството за решение на Python](./solution/python/README.md) за да инсталирате
зависимостите, конфигурирате доставчика и стартирате целия клиент.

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

В предходния код сме:

- Импортирали необходимите библиотеки за MCP
- Създали клиент

#### .NET

Използвайте [ръководството за решение на .NET](./solution/dotnet/README.md) за да изградите
сървъра и клиента, преди да стартирате примера.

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

Стартирайте сървъра за калкулатор, както е описано в
[ръководството за решение на Java](./solution/java/README.md).

Първо трябва да добавите зависимостите на LangChain4j към вашия `pom.xml` файл. Добавете тези зависимости, за да активирате интеграцията с MCP и API на MiniMax, съвместим с OpenAI:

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

Задайте API ключа си за MiniMax и по желание крайната точка и модела.
Моделът по подразбиране е `MiniMax-M3.1-Flash`; използвайте `MiniMax-M3` за другия
актуален модел. Изрично зададените стари или персонализирани `MINIMAX_MODEL_ID` стойности се предават
без промяна; наличността зависи от крайната ви точка. Ако `OPENAI_BASE_URL`
не е зададено, `MINIMAX_REGION` поддържа `global_en` и `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

За да изберете крайна точка по регион, вместо това пропуснете `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

След това създайте класа на Java клиента:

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

В предходния код сме:

- **Добавили зависимостите на LangChain4j**: Необходими за интеграцията с MCP и API на MiniMax, съвместим с OpenAI
- **Импортирали библиотеките на LangChain4j**: За интеграция с MCP и функционалността на чат модела OpenAI
- **Създали `ChatModel`**: Конфигуриран за използване на MiniMax с вашия API ключ за MiniMax, крайна точка и поддържан идентификатор на модел
- **Настроили HTTP транспорт**: Свържете се със сървъра на MCP на адрес `http://127.0.0.1:8080/mcp` чрез Streamable HTTP.
- **Създали клиент на MCP**: Който ще обработва комуникацията със сървъра
- **Използвали вградената поддръжка на MCP в LangChain4j**: Което опростява интеграцията между LLM и сървъри на MCP

#### Rust

Включеното в хранилището [решение на Rust](./solution/rust/README.md) стартира
[примерния Rust проект first-server](../01-first-server/solution/rust/README.md) като
дъщерен процес. Проектът вече съдържа следните зависимости:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Няма официална библиотека на Rust за OpenAI, но `async-openai` crate [е библиотека, поддържана от общността,](https://docs.rs/async-openai/latest/async_openai/) която се използва често.

Отворете `src/main.rs` файла и заменете съдържанието му със следния код:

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

Този код настройва приложение на Rust, което се свързва със сървър на MCP и
разполагане на модел в Microsoft Foundry за взаимодействие с LLM.

> [!IMPORTANT]
> Задайте `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, както и
> `AZURE_OPENAI_DEPLOYMENT` преди да стартирате приложението.

Чудесно, в следващата стъпка ще изведем възможностите на сървъра.

### -2- Извеждане на възможностите на сървъра

Сега ще се свържем със сървъра и ще поискаме информация за възможностите му:

#### TypeScript

Извлечете пълните схеми на инструментите. Не изпращайте към модела само техните `properties` :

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

Ето какво добавихме:

- Изведохме списъците с ресурси и инструменти и ги отпечатахме. За инструментите извеждаме също `input_schema` (на инструмента `inputSchema` в протокола MCP,) което ще използваме по-късно.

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

В предходния код сме:

- Извели инструментите, налични на сървъра на MCP
- За всеки инструмент сме извели името, описанието и схемата му. Последната ще използваме скоро за извикване на инструментите.

#### Java

Този обучителен откъс не изисква одобрение. Решението на
[Java](./solution/java/README.md) обгръща доставчика, за да изисква
одобрение преди изпълнението на предложен от модела инструмент.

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

В предходния код сме:

- Създали `McpToolProvider` доставчик на инструменти, който автоматично открива и регистрира всички инструменти от сървъра на MCP
- Доставчикът на инструменти сам обработва преобразуването между схемите на инструментите на MCP и формата за инструменти на LangChain4j
- Този подход скрива от потребителя ръчния процес на изброяване и преобразуване на инструментите

#### Rust

Извличането на инструменти от сървъра на MCP се извършва с помощта на метода `list_tools` . Във вашата `main` функция добавете следния код след настройването на клиента на MCP:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Преобразуване на възможностите на сървъра в инструменти за LLM

След като изведем възможностите на сървъра, следва да ги преобразуваме във формат, разбираем за LLM. Така ще можем да предоставим тези възможности на LLM като инструменти.

#### TypeScript

Подайте пълната стойност на MCP `inputSchema` като `parameters`на функцията на модела. Запазете `type`, `properties`, `required`и всички вложени ограничения без промяна:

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

1. Първо нека създадем следната функция за преобразуване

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

    В горната функция `convert_to_llm_tools` вземаме отговор на инструмент на MCP и преобразуваме го във формат, който LLM може да разбере.

2. След това актуализираме кода на клиента, за да използваме тази функция, както следва:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Тук добавяме извикване на `convert_to_llm_tool` за да преобразуваме отговора на инструмента на MCP във формат, който по-късно можем да подадем на LLM.

#### .NET

1. Добавяме код за преобразуване на отговора на инструмента на MCP във формат, който LLM може да разбере

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

В предходния код сме:

- Създали функция `ConvertFrom` която приема име, описание и схема за вход.
- Създали OpenAI `ChatTool` от JSON схемата на инструмента на MCP.

2. Нека видим как можем да актуализираме съществуващ код, за да използваме тази функция:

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

В предходния код сме:

- Актуализирали функцията, за да преобразува отговора на инструмента на MCP в инструмент за LLM. Нека разгледаме добавения код:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Подайте пълната стойност на `Tool.JsonSchema` към `ConvertFrom`, включително `type`, `properties`и `required`. Подаването само на `properties` води до загуба на ограниченията за валидация. Локалният модел за тестване проверява пълната схема.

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

В предходния код сме:

- Дефинирали прост `Bot` интерфейс за взаимодействие на естествен език
- Използвали `AiServices` на LangChain4j за автоматично свързване на LLM с доставчика на инструменти на MCP
- Рамката автоматично обработва преобразуването на схемата на инструмента и извикването на функции
- Този подход премахва необходимостта от ръчно преобразуване на инструменти — LangChain4j обработва цялата сложност при преобразуването на инструментите на MCP във формат, съвместим с LLM

#### Rust

За да преобразуваме отговора на инструмента на MCP във формат, който LLM може да разбере, ще добавим помощна функция, която форматира списъка с инструменти. Добавете следния код към вашия `main.rs` файл, под `main` функцията. Тя ще се извиква при изпращане на заявки към LLM:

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

Чудесно, вече сме настроили обработката на потребителски заявки, така че нека преминем към следващата стъпка.

### -4- Обработка на заявка с подкана от потребителя

В тази част от кода ще обработваме потребителски заявки.

#### TypeScript

Решението на [TypeScript](./solution/typescript/README.md) валидира аргументите, предоставени от модела, и изисква
одобрение. Следващият обучителен откъс извиква инструментите автоматично; не го използвайте с инструменти със странични ефекти. Стартирайте
за локален модел за тестване; извикванията към Azure OpenAI на живо изискват
`npm test` идентификационни данни и не са обхванати от този тест.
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

#### Нека добавим няколко импорта, необходими за извикване на LLM

1. След това нека добавим функцията, която ще извиква LLM. Този обучителен откъс

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. изпълнява извикванията автоматично; решението на
    Python
    [вместо това изисква одобрение.](./solution/python/README.md) В този пример се използва активният
    модел. При избора на модел за приложението си проверете
    графика за прекратяване на поддръжката на модели в Microsoft Foundry `gpt-5.1` .
    [В предходния код сме:](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    Добавили необходимите импорти за извикване на LLM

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

    След това добавяме функцията, която ще извиква LLM. Този обучителен откъс изпълнява извикванията автоматично; решението на Python изисква одобрение вместо това.

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Последна стъпка — нека актуализираме основния си код:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ето, това беше последната стъпка. В кода по-горе:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Следните учебни фрагменти изпълняват предложените инструменти без одобрение.
Използвайте [решението за .NET](./solution/dotnet/README.md) за да прегледате и одобрите
името на инструмента и аргументите преди изпълнението.

1. Нека видим малко код за изпращане на заявка с подкана към LLM:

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

    В предходния код:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Още една последна стъпка — нека проверим дали LLM смята, че трябва да извикаме функция:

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

    В предходния код:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Ето целия код:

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

В предходния код:

- Използвахме обикновени подкани на естествен език, за да взаимодействаме с инструментите на MCP сървъра
- Рамката LangChain4j автоматично се грижи за:
  - Преобразуването на потребителските подкани в извиквания на инструменти, когато е необходимо
  - Извикването на подходящите MCP инструменти въз основа на решението на LLM
  - Управлението на потока на разговора между LLM и MCP сървъра
- Методът `bot.chat()` връща отговори на естествен език, които може да включват резултати от изпълнението на MCP инструменти
- Този подход осигурява безпроблемно потребителско изживяване, при което потребителите не е нужно да знаят за основната реализация на MCP

За пълния клиент, включително `Bot` интерфейса, вижте
[ръководството за решението на Java](./solution/java/README.md).

#### Rust

Тук се извършва по-голямата част от работата. Ще извикаме LLM с първоначалната потребителска подкана, след което ще обработим отговора, за да проверим дали трябва да бъдат извикани някакви инструменти. Ако е така, ще извикаме тези инструменти и ще продължим разговора с LLM, докато не останат повече инструменти за извикване и не получим окончателен отговор.

Следният учебен фрагмент изпълнява предложените инструменти без одобрение.
Използвайте [решението за Rust](./solution/rust/README.md) за да прегледате и одобрите
името на инструмента и аргументите преди изпълнението.

Ще извършим няколко извиквания към LLM, затова нека дефинираме функция, която ще обработва извикването към LLM. Добавете следната функция към своя `main.rs` файл:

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

Тази функция приема клиента на LLM, списък със съобщения (включително потребителската подкана), инструменти от MCP сървъра и изпраща заявка до LLM, като връща отговора.

Отговорът от LLM ще съдържа масив от `choices`. Трябва да обработим резултата, за да проверим дали има някакви `tool_calls` . Това ни показва, че LLM иска да бъде извикан конкретен инструмент с аргументи. Добавете следния код в края на своя `main.rs` файл, за да дефинирате функция за обработка на отговора от LLM:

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

Ако `tool_calls` са налице, тя извлича информацията за инструмента, изпраща заявка за инструмента към MCP сървъра и добавя резултатите към съобщенията в разговора. След това продължава разговора с LLM, а съобщенията се актуализират с отговора на асистента и резултатите от извикването на инструмента.

За да извлечем информацията за извикване на инструмент, която LLM връща за извикванията към MCP, ще добавим още една помощна функция, която извлича всичко необходимо за извършване на извикването. Добавете следния код в края на своя `main.rs` файл:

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

След като вече разполагаме с всички необходими части, можем да обработим първоначалната потребителска подкана и да извикаме LLM. Актуализирайте своята `main` функция, като добавите следния код:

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

Това ще изпрати към LLM първоначалната потребителска подкана да изчисли сбора на две числа и ще обработи отговора, за да обработва динамично извикванията на инструменти.

Чудесно, справихте се!

## Задание

Вземете кода от упражнението и разширете сървъра с още няколко инструмента. След това създайте клиент с LLM, както в упражнението, и го изпробвайте с различни подкани, за да се уверите, че всички инструменти на сървъра се извикват динамично. Така създаденият клиент осигурява отлично потребителско изживяване, тъй като крайните потребители могат да използват подкани вместо точни команди на клиента и няма да знаят, че се извиква MCP сървър.

## Решение

[Решение](./solution/README.md)

## Основни изводи

- Добавянето на LLM към клиента ви предоставя на потребителите по-добър начин за взаимодействие с MCP сървърите.
- Трябва да преобразувате отговора от MCP сървъра във формат, който LLM може да разбере.

## Проверете знанията си

Изпълнява ли моделът директно MCP инструмента? Не. Клиентът получава
избора на инструмент от модела и извиква сървъра. Някои клиенти връщат резултата на
модела, а примерите за TypeScript и .NET го отпечатват.

## Примери

- [Калкулатор на Java](../samples/java/calculator/README.md)
- [Калкулатор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор на JavaScript](../samples/javascript/README.md)
- [Калкулатор на TypeScript](../samples/typescript/README.md)
- [Калкулатор на Python](../../../../03-GettingStarted/samples/python)
- [Калкулатор на Rust](../../../../03-GettingStarted/samples/rust)

## Допълнителни ресурси

## Какво следва

- Следващо: [Използване на сървър с Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
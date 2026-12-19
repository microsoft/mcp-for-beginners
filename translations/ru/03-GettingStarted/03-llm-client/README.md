# Создание клиента с LLM

Этот урок рассчитан на [Спецификация MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Уровень:** Начальный. **Планируемое время:** 45–90 минут, без учёта настройки
и подготовки службы. **Предварительные требования:** [Создание клиента](../02-client/README.md).
Для некоторых примеров требуется внешняя служба моделей и учётные данные.

**Путь обучения:** [Назад: Создание клиента](../02-client/README.md) |
[Далее: VS Code](../04-vscode/README.md).

> [!NOTE]
> В примерах на Java для подключения используется Streamable HTTP по адресу
> `http://127.0.0.1:8080/mcp`. Сервер-калькулятор на Java согласовывает MCP
> `2026-07-28` с помощью современного обнаружения без резервного перехода на устаревший вариант.

До этого вы создали сервер и клиент, который вызывает его напрямую. В этом
уроке вы добавите в клиент большую языковую модель (LLM) . Модель сможет
интерпретировать запрос на естественном языке и предложить инструмент MCP; затем клиент
отправит вызов этого инструмента серверу. Проверяйте вызовы инструментов, прежде чем разрешать
операции с побочными эффектами. В решениях на Python, TypeScript, .NET, Java и Rust
запрашивается подтверждение. Для упражнения используйте только доверенные инструменты, не выполняющие разрушительных действий.
В приведённых ниже учебных фрагментах не везде предусмотрена проверка подтверждения; используйте
полные решения по ссылкам, а не копируйте фрагмент без проверки.
Промпты, определения инструментов и, в некоторых примерах, результаты работы инструментов передаются
поставщику модели. Не используйте конфиденциальные данные и ознакомьтесь с условиями и стоимостью его услуг.

## Обзор

Узнайте, как клиент предоставляет модели инструменты сервера и обрабатывает предложенный
вызов инструмента.

## Цели обучения

К концу этого урока вы сможете:

- Создавать клиент с LLM.
- Легко взаимодействовать с сервером MCP с помощью LLM.
- Обеспечивать более удобную работу пользователя на стороне клиента.

## Подход

Вот как клиент будет взаимодействовать с сервером:

1. Подключиться к серверу и получить список его инструментов и схем входных данных.
1. Отправить запрос пользователя и определения инструментов модели.
1. Если модель предложит вызов инструмента, отправить этот вызов серверу.
1. Проверить результат, возвращённый сервером.

## Упражнение: создание клиента с LLM

В этом упражнении мы научимся добавлять LLM в клиент.
Выберите один язык и следуйте руководству по связанному решению, чтобы узнать о зависимостях,
командах, ожидаемом поведении и устранении неполадок. Фрагменты иллюстрируют
каждый шаг, но не все они являются самостоятельными программами.

### Настройка поставщика модели

В примерах на TypeScript, .NET и Rust используется Microsoft Foundry. В примере на
[Python](./solution/python/README.md) используется совместимый с OpenAI
поставщик, а в примере на Java ниже — MiniMax. Настройте только поставщика, необходимого
для выбранного языка.

Для TypeScript, .NET или Rust создайте ресурс Microsoft Foundry,
разверните активную модель, например `gpt-5.1`, и задайте следующие переменные среды:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Вызовы API используют имя развёртывания. Оно может отличаться от имени базовой модели.
Перед выбором модели ознакомьтесь с
[графиком вывода моделей Microsoft Foundry из эксплуатации](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models был закрыт 30 июля 2026 года.

### -1- Подключение к серверу

Сначала создадим клиент:

#### TypeScript

Используйте [готовое к запуску решение на TypeScript](solution/typescript/README.md) с Node.js 26.14.0. Оно использует `@modelcontextprotocol/client@2.4.0` и фиксирует современный механизм обнаружения:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Используйте [руководство по решению на Python](./solution/python/README.md) для установки
зависимостей, настройки поставщика и запуска полноценного клиента.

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

В приведённом выше коде мы:

- Импортировали необходимые библиотеки для MCP
- Создали клиент

#### .NET

Используйте [руководство по решению для .NET](./solution/dotnet/README.md) для сборки
сервера и клиента перед запуском примера.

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

Запустите сервер-калькулятор, как описано в
[руководстве по решению на Java](./solution/java/README.md).

Сначала добавьте зависимости LangChain4j в файл `pom.xml` . Добавьте эти зависимости для интеграции с MCP и совместимым с OpenAI API MiniMax:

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

Задайте ключ API MiniMax и при необходимости конечную точку и модель.
Модель по умолчанию — `MiniMax-M3.1-Flash`; используйте `MiniMax-M3` для другой
актуальной модели. Явно заданные устаревшие или пользовательские `MINIMAX_MODEL_ID` значения передаются
без изменений; их доступность зависит от конечной точки. Если `OPENAI_BASE_URL`
не задано, `MINIMAX_REGION` поддерживает `global_en` и `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Чтобы выбрать конечную точку по региону, вместо этого не указывайте `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Затем создайте класс клиента Java:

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

В приведённом выше коде мы:

- **Добавили зависимости LangChain4j**: Они необходимы для интеграции с MCP и совместимым с OpenAI API MiniMax
- **Импортировали библиотеки LangChain4j**: Для интеграции с MCP и работы с чат-моделью OpenAI
- **Создали `ChatModel`**: Настроили для использования MiniMax с ключом API MiniMax, конечной точкой и поддерживаемым идентификатором модели
- **Настроили транспорт HTTP**: Подключаемся к серверу MCP по адресу `http://127.0.0.1:8080/mcp` с помощью Streamable HTTP.
- **Создали клиент MCP**: Он будет управлять обменом данными с сервером
- **Использовали встроенную поддержку MCP в LangChain4j**: Она упрощает интеграцию LLM с серверами MCP

#### Rust

Включённое в репозиторий [решение на Rust](./solution/rust/README.md) запускает
[пример первого сервера на Rust](../01-first-server/solution/rust/README.md) как
дочерний процесс. В проекте уже есть следующие зависимости:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Официальной библиотеки OpenAI для Rust нет, однако `async-openai` крейта [с открытым исходным кодом, поддерживаемого сообществом](https://docs.rs/async-openai/latest/async_openai/) широко используется.

Откройте файл `src/main.rs` и замените его содержимое следующим кодом:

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

Этот код настраивает приложение Rust, которое подключается к серверу MCP и
развёрнутой модели Microsoft Foundry для взаимодействия с LLM.

> [!IMPORTANT]
> Задайте `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, а также
> `AZURE_OPENAI_DEPLOYMENT` перед запуском приложения.

Отлично! Теперь перечислим возможности сервера.

### -2- Получение возможностей сервера

Теперь подключимся к серверу и запросим список его возможностей:

#### TypeScript

Получайте полные схемы инструментов. Не передавайте модели только их `properties` :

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

Вот что мы добавили:

- Перечислили ресурсы и инструменты и вывели их. Для инструментов мы также перечисляем `input_schema` (схему `inputSchema` инструмента в протоколе MCP,) которую используем позже.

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

В приведённом выше коде мы:

- Перечислили инструменты, доступные на сервере MCP
- Для каждого инструмента перечислили имя, описание и схему. Последнюю мы вскоре используем для вызова инструментов.

#### Java

В этом учебном фрагменте подтверждение не запрашивается. В
[решении на Java](./solution/java/README.md) поставщик обёрнут таким образом, чтобы требовать
подтверждение перед выполнением предложенного моделью инструмента.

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

В приведённом выше коде мы:

- Создали `McpToolProvider` , который автоматически обнаруживает и регистрирует все инструменты сервера MCP
- Поставщик инструментов самостоятельно преобразует схемы инструментов MCP в формат инструментов LangChain4j
- Такой подход избавляет от необходимости вручную перечислять и преобразовывать инструменты

#### Rust

Инструменты с сервера MCP извлекаются с помощью метода `list_tools` . В функции `main` после настройки клиента MCP добавьте следующий код:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Преобразование возможностей сервера в инструменты LLM

После получения списка возможностей сервера следующим шагом будет преобразование их в формат, понятный LLM. Затем мы сможем предоставить эти возможности LLM в качестве инструментов.

#### TypeScript

Передайте модели полную схему MCP `inputSchema` в качестве `parameters`функции модели. Не изменяйте `type`, `properties`, `required`и любые вложенные ограничения:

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

1. Сначала создадим следующую функцию преобразования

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

    В приведённой выше функции `convert_to_llm_tools` мы преобразуем ответ MCP с информацией об инструменте в формат, понятный LLM.

2. Теперь обновим код клиента, чтобы использовать эту функцию:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Здесь мы добавляем вызов `convert_to_llm_tool` для преобразования ответа MCP с информацией об инструменте в формат, который позже можно передать LLM.

#### .NET

1. Добавим код для преобразования ответа MCP с информацией об инструменте в формат, понятный LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

В приведённом выше коде мы:

- Создали функцию `ConvertFrom` , принимающую имя, описание и схему входных данных.
- Создали OpenAI `ChatTool` на основе JSON-схемы инструмента MCP.

2. Посмотрим, как обновить существующий код и использовать эту функцию:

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

В приведённом выше коде мы:

- Обновили функцию для преобразования ответа MCP с информацией об инструменте в инструмент LLM. Рассмотрим добавленный код:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Передали полную схему `Tool.JsonSchema` в `ConvertFrom`, включая `type`, `properties`и `required`. Передача только `properties` приводит к потере ограничений проверки. Локальный макет модели проверяет полноту схемы.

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

В приведённом выше коде мы:

- Определили простой `Bot` интерфейс для взаимодействия на естественном языке
- Использовали `AiServices` LangChain4j для автоматической привязки LLM к поставщику инструментов MCP
- Фреймворк автоматически выполняет преобразование схем инструментов и вызов функций
- Такой подход избавляет от ручного преобразования инструментов: LangChain4j берёт на себя всю сложную работу по преобразованию инструментов MCP в совместимый с LLM формат

#### Rust

Чтобы преобразовать ответ MCP с информацией об инструменте в формат, понятный LLM, добавим вспомогательную функцию для форматирования списка инструментов. Добавьте следующий код в файл `main.rs` ниже функции `main` . Эта функция будет вызываться при отправке запросов к LLM:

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

Отлично, теперь всё готово для обработки запросов пользователей. Перейдём к этому шагу.

### -4- Обработка запроса пользователя

В этой части кода мы обработаем запросы пользователей.

#### TypeScript

В [решении на TypeScript](./solution/typescript/README.md) проверяются аргументы, предоставленные моделью, и запрашивается
подтверждение. В следующем учебном фрагменте инструменты вызываются автоматически; не используйте его с инструментами, имеющими побочные эффекты. Запустите
для локального макета модели; для реальных вызовов Azure OpenAI нужны
`npm test` учётные данные, и этот тест их не охватывает.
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

#### Добавим импорты, необходимые для вызова LLM

1. Теперь добавим функцию для вызова LLM. В этом учебном фрагменте

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. вызовы выполняются автоматически; в
    решении на Python
    [вместо этого требуется подтверждение.](./solution/python/README.md) В этом примере используется
    активная
    модель. При выборе модели для приложения ознакомьтесь с `gpt-5.1` графиком вывода моделей Microsoft Foundry из эксплуатации
    [.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    В приведённом выше коде мы:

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

    -

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Последний шаг — обновим основной код:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Итак, это был последний шаг. В приведённом выше коде мы:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Следующие учебные фрагменты выполняют предложенные инструменты без подтверждения.
Используйте [решение для .NET](./solution/dotnet/README.md) чтобы проверить и подтвердить
имя инструмента и аргументы перед выполнением.

1. Покажем код для отправки запроса с подсказкой для LLM:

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

    В приведённом выше коде мы:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Последний шаг: посмотрим, считает ли LLM, что нам следует вызвать функцию:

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

    В приведённом выше коде мы:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Вот полный код:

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

В приведённом выше коде мы:

- Использовали простые подсказки на естественном языке для взаимодействия с инструментами MCP-сервера
- Фреймворк LangChain4j автоматически обрабатывает:
  - Преобразование пользовательских подсказок в вызовы инструментов при необходимости
  - Вызов соответствующих инструментов MCP на основе решения LLM
  - Управление ходом диалога между LLM и MCP-сервером
- Метод `bot.chat()` возвращает ответы на естественном языке, которые могут включать результаты выполнения инструментов MCP
- Такой подход обеспечивает удобство взаимодействия: пользователям не нужно знать о лежащей в основе реализации MCP

Полный клиент, включая интерфейс `Bot` , см.
[руководство по решению на Java](./solution/java/README.md).

#### Rust

Здесь происходит основная часть работы. Мы вызовем LLM с исходной пользовательской подсказкой, а затем обработаем ответ и проверим, нужно ли вызывать какие-либо инструменты. Если нужно, мы вызовем эти инструменты и продолжим диалог с LLM, пока больше не потребуется вызывать инструменты и не будет получен окончательный ответ.

Следующий учебный фрагмент выполняет предложенные инструменты без подтверждения.
Используйте [решение на Rust](./solution/rust/README.md) чтобы проверить и подтвердить
имя инструмента и аргументы перед выполнением.

Мы будем несколько раз обращаться к LLM, поэтому определим функцию для обработки вызова LLM. Добавьте следующую функцию в `main.rs` файл:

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

Эта функция принимает клиент LLM, список сообщений (включая пользовательскую подсказку), инструменты с MCP-сервера и отправляет запрос LLM, возвращая ответ.

Ответ от LLM будет содержать массив `choices`. Нам нужно обработать результат и проверить, имеются ли `tool_calls` они. Это позволит понять, запрашивает ли LLM вызов определённого инструмента с аргументами. Добавьте следующий код в конец файла `main.rs` файла, чтобы определить функцию для обработки ответа LLM:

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

Если `tool_calls` есть, из ответа извлекаются сведения об инструменте, MCP-серверу отправляется запрос на его вызов, а результаты добавляются в сообщения диалога. Затем диалог продолжается с LLM, а сообщения обновляются ответом ассистента и результатами вызова инструмента.

Чтобы извлечь информацию о вызовах инструментов MCP, возвращаемую LLM, добавим ещё одну вспомогательную функцию, которая извлекает всё необходимое для вызова. Добавьте следующий код в конец `main.rs` файла:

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

Теперь, когда всё готово, можно обработать исходную пользовательскую подсказку и вызвать LLM. Измените `main` функцию, добавив следующий код:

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

Этот код отправит LLM запрос с исходной пользовательской подсказкой, в которой запрашивается сумма двух чисел, и обработает ответ, чтобы динамически выполнять вызовы инструментов.

Отлично, у вас получилось!

## Задание

Возьмите код из упражнения и расширьте сервер, добавив несколько инструментов. Затем, как и в упражнении, создайте клиент с LLM и проверьте его с разными подсказками, чтобы убедиться, что все инструменты сервера вызываются динамически. Такой подход к созданию клиента обеспечивает удобство для конечного пользователя: он может использовать подсказки вместо точных команд клиента и даже не знать о вызовах MCP-сервера.

## Решение

[Решение](./solution/README.md)

## Ключевые выводы

- Добавление LLM в клиент предоставляет пользователям более удобный способ взаимодействия с MCP-серверами.
- Необходимо преобразовать ответ MCP-сервера в формат, понятный LLM.

## Проверьте свои знания

Выполняет ли модель инструмент MCP напрямую? Нет. Клиент получает
выбор инструмента моделью и вызывает сервер. Некоторые клиенты возвращают результат
модели; примеры на TypeScript и .NET вместо этого выводят его на экран.

## Примеры

- [Калькулятор на Java](../samples/java/calculator/README.md)
- [Калькулятор на .NET](../../../../03-GettingStarted/samples/csharp)
- [Калькулятор на JavaScript](../samples/javascript/README.md)
- [Калькулятор на TypeScript](../samples/typescript/README.md)
- [Калькулятор на Python](../../../../03-GettingStarted/samples/python)
- [Калькулятор на Rust](../../../../03-GettingStarted/samples/rust)

## Дополнительные ресурсы

## Что дальше

- Далее: [Использование сервера через Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
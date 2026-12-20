# Прављење клијента са LLM-ом

Ова лекција је намењена корисницима спецификације [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ниво:** Почетни. **Процењено време:** 45–90 минута, не рачунајући подешавање
и обезбеђивање услуге. **Предуслов:** [Направите клијента](../02-client/README.md).
Неки примери захтевају спољну услугу модела и акредитиве.

**Путовање:** [Претходно: Направите клијента](../02-client/README.md) |
[Следеће: VS Code](../04-vscode/README.md).

> [!NOTE]
> Примери за клијент у Java-и повезују се преко Streamable HTTP-а на
> `http://127.0.0.1:8080/mcp`. Java калкулаторски сервер договара MCP
> `2026-07-28` користећи модерно откривање без резервног застарелог начина.

До сада сте направили сервер и клијент који га позива директно. У овој
лекцији додајете велики језички модел (LLM) клијенту. Модел може да
протумачи захтев на природном језику и предложи MCP алат; клијент
затим шаље тај позив алата серверу. Прегледајте позиве алата пре него што дозволите
операције са споредним ефектима. Решења за Python, TypeScript, .NET, Java и Rust
траже одобрење. У вежби користите само поуздане алате који не врше измене.
Делови примера у наставку не садрже увек ове провере одобрења; користите
повезана комплетна решења уместо копирања незаштићеног дела кода.
Упити, дефиниције алата и, у неким примерима, резултати алата шаљу се
пружаоцу модела. Не користите осетљиве податке и проверите услове коришћења и трошкове.

## Преглед

Научите како клијент нуди алате сервера моделу и обрађује предложени
позив алата.

## Циљеви учења

До краја ове лекције моћи ћете да:

- Направите клијента са LLM-ом.
- Беспрекорно комуницирате са MCP сервером користећи LLM.
- Побољшате корисничко искуство на страни клијента.

## Приступ

Ево како ће клијент комуницирати са сервером:

1. Повежите се са сервером и наведите његове алате и њихове улазне шеме.
1. Пошаљите кориснички захтев и дефиниције алата моделу.
1. Ако модел предложи позив алата, пошаљите тај позив серверу.
1. Прегледајте резултат који сервер врати.

## Вежба: Прављење клијента са LLM-ом

У овој вежби научићемо како да додамо LLM нашем клијенту.
Изаберите један језик и пратите повезано упутство за решење да бисте сазнали зависности,
команде, очекивано понашање и поступке за решавање проблема. Исечци приказују
сваки корак; нису сви самостални програми.

### Подесите добављача модела

Примери за TypeScript, .NET и Rust користе Microsoft Foundry. Пример за
[Python](./solution/python/README.md) користи добављача компатибилног са OpenAI-јем, а пример за Java у наставку користи MiniMax. Подесите само
добављача који је потребан за језик који сте изабрали.
За TypeScript, .NET или Rust направите ресурс Microsoft Foundry,

поставите активан модел, као што је
, и подесите ове променљиве окружења: `gpt-5.1`Користите назив имплементације у API позивима. Он се може разликовати од назива основног модела

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

. Проверите
распоред повлачења модела Microsoft Foundry
[пре него што изаберете модел](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
.

GitHub Models је повучен 30. јула 2026.

### -1- Повезивање са сервером

Најпре направимо клијента:

#### TypeScript

Користите [извршиво решење за TypeScript](solution/typescript/README.md) са Node.js 26.14.0. Оно користи `@modelcontextprotocol/client@2.4.0` и фиксира модерно откривање:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Користите [упутство за решење у Python-у](./solution/python/README.md) да бисте инсталирали
зависности, подесили добављача и покренули комплетан клијент.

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

У претходном коду смо:

- Увезли потребне библиотеке за MCP
- Направили клијента

#### .NET

Користите [упутство за решење за .NET](./solution/dotnet/README.md) да бисте изградили
сервер и клијента пре покретања примера.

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

Покрените калкулаторски сервер као што је описано у
[упутству за решење за Java](./solution/java/README.md).

Најпре ћете морати да додате зависности LangChain4j у своју `pom.xml` датотеку. Додајте ове зависности да бисте омогућили интеграцију са MCP-ом и MiniMax API компатибилан са OpenAI-јем:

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

Подесите MiniMax API кључ и, по жељи, крајњу тачку и модел.
Подразумевани модел је `MiniMax-M3.1-Flash`; користите `MiniMax-M3` за други
тренутни модел. Изричите вредности за застареле или прилагођене моделе `MINIMAX_MODEL_ID` прослеђују се
без измена; доступност зависи од ваше крајње тачке. Ако `OPENAI_BASE_URL`
није подешено, `MINIMAX_REGION` подржава `global_en` и `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Да бисте уместо тога изабрали крајњу тачку према региону, изоставите `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Затим направите класу Java клијента:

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

У претходном коду смо:

- **Додали зависности LangChain4j**: Потребне за интеграцију са MCP-ом и MiniMax API компатибилан са OpenAI-јем
- **Увезли библиотеке LangChain4j**: За интеграцију са MCP-ом и функције OpenAI модела за ћаскање
- **Направили `ChatModel`**: Подесили да користи MiniMax са вашим MiniMax API кључем, крајњом тачком и подржаним ID-ом модела
- **Подесили HTTP пренос**: Повезује се са MCP сервером на адреси `http://127.0.0.1:8080/mcp` користећи Streamable HTTP.
- **Направили MCP клијента**: Који ће управљати комуникацијом са сервером
- **Користили уграђену подршку за MCP у LangChain4j-у**: Што поједностављује интеграцију LLM-ова и MCP сервера

#### Rust

Решење за Rust које се налази у складишту [решење за Rust](./solution/rust/README.md) покреће
[Rust пример first-server](../01-first-server/solution/rust/README.md) као подређени процес. Његов пројекат већ садржи ове зависности:
Не постоји званична Rust библиотека за OpenAI, међутим,

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> пакет `async-openai` је [библиотека коју одржава заједница](https://docs.rs/async-openai/latest/async_openai/) и која се често користи.

Отворите `src/main.rs` датотеку и замените њен садржај следећим кодом:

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

Овај код подешава Rust апликацију која се повезује са MCP сервером и
имплементацијом модела у Microsoft Foundry-у за LLM интеракције.

> [!IMPORTANT]
> Подесите `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, и
> `AZURE_OPENAI_DEPLOYMENT` пре покретања апликације.

Одлично, у следећем кораку ћемо навести могућности сервера.

### -2- Навођење могућности сервера

Сада ћемо се повезати са сервером и затражити његове могућности:

#### TypeScript

Преузмите комплетне шеме алата. Немојте слати моделу само њихове `properties` :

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

Ево шта смо додали:

- Навели смо ресурсе и алате и приказали их. За алате такође наводимо `input_schema` (алата `inputSchema` у MCP протоколу) који ћемо касније користити.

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

У претходном коду смо:

- Навели доступне алате на MCP серверу
- За сваки алат навели смо назив, опис и његову шему. Последње ћемо ускоро користити за позивање алата.

#### Java

Овај исечак за учење не тражи одобрење. Решење за
[Java](./solution/java/README.md) обмотава добављача како би захтевало
одобрење пре извршавања алата који је предложио модел.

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

У претходном коду смо:

- Направили `McpToolProvider` који аутоматски открива и региструје све алате са MCP сервера
- Добављач алата интерно обавља конверзију између MCP шема алата и формата алата LangChain4j-а
- Овај приступ уклања потребу за ручним навођењем алата и конверзијом

#### Rust

Алати се преузимају са MCP сервера помоћу методе `list_tools` . У својој `main` функцији, након подешавања MCP клијента, додајте следећи код:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Конвертовање могућности сервера у LLM алате

Следећи корак након навођења могућности сервера јесте њихово претварање у формат који LLM разуме. Када то урадимо, можемо да понудимо те могућности нашем LLM-у као алате.

#### TypeScript

Проследите комплетан MCP `inputSchema` као аргумент функције модела `parameters`. Сачувајте `type`, `properties`, `required`и сва угнежђена ограничења:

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

1. Најпре направимо следећу функцију за конверзију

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

    У горњој функцији `convert_to_llm_tools` узимамо одговор MCP алата и претварамо га у формат који LLM може да разуме.

2. Затим ажурирајмо код клијента тако да користи ову функцију, овако:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Овде додајемо позив функције `convert_to_llm_tool` да бисмо одговор MCP алата претворили у формат који касније можемо да проследимо LLM-у.

#### .NET

1. Додајмо код за претварање одговора MCP алата у формат који LLM може да разуме

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

У претходном коду смо:

- Направили функцију `ConvertFrom` која прихвата назив, опис и улазну шему.
- Направили OpenAI `ChatTool` на основу JSON шеме MCP алата.

2. Погледајмо како можемо да ажурирамо постојећи код да бисмо искористили ову функцију:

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

У претходном коду смо:

- Ажурирали функцију тако да одговор MCP алата претвори у LLM алат. Погледајмо додати код:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Проследите комплетан `Tool.JsonSchema` у `ConvertFrom`, укључујући `type`, `properties`и `required`. Прослеђивањем само `properties` губе се ограничења за проверу ваљаности. Локални модел за тестирање проверава комплетну шему.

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

У претходном коду смо:

- Дефинисали једноставан `Bot` интерфејс за интеракције на природном језику
- Користили LangChain4j-ов `AiServices` за аутоматско повезивање LLM-а са добављачем MCP алата
- Оквир аутоматски обрађује конверзију шеме алата и позивање функција у позадини
- Овај приступ уклања потребу за ручном конверзијом алата — LangChain4j обавља сав сложен посао претварања MCP алата у формат компатибилан са LLM-ом

#### Rust

Да бисмо одговор MCP алата претворили у формат који LLM може да разуме, додаћемо помоћну функцију која форматира листу алата. Додајте следећи код у своју `main.rs` датотеку, испод функције `main` . Ова функција ће се позивати приликом слања захтева LLM-у:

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

Одлично, сада смо спремни за обраду корисничких захтева, па пређимо на то.

### -4- Обрада корисничког упита

У овом делу кода обрађиваћемо корисничке захтеве.

#### TypeScript

Решење за [TypeScript](./solution/typescript/README.md) проверава ваљаност аргумената које је доставио модел и тражи одобрење
за њих. Следећи исечак за учење аутоматски позива алате; немојте га користити са алатима који имају споредне ефекте. Покрените
за локални модел за тестирање; позиви уживо ка Azure OpenAI-ју захтевају
`npm test` акредитиве и нису обухваћени тим тестом.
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

#### Додајмо потребне импорте за позивање LLM-а

1. Затим додајмо функцију која ће позивати LLM. Овај исечак за учење

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. аутоматски извршава позиве;
    решење за Python
    [уместо тога захтева одобрење.](./solution/python/README.md) Овај пример користи
    активан
    модел. Проверите `gpt-5.1` распоред повлачења модела Microsoft Foundry
    [када бирате модел за своју апликацију.](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    У претходном коду смо:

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

    У претходном коду смо:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Последњи корак: ажурирајмо главни код:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ето, то је био последњи корак. У коду изнад:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Следећи примери за учење извршавају предложене алате без одобрења.
Користите [.NET решење](./solution/dotnet/README.md) да бисте прегледали и одобрили
назив алата и аргументе пре извршавања.

1. Прикажимо мало кода за слање упита LLM-у:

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

    У претходном коду смо:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Још један корак: да видимо да ли LLM сматра да треба да позовемо функцију:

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

    У претходном коду смо:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Ево целог кода:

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

У претходном коду смо:

- Користили једноставне упите на природном језику за интеракцију са алатима MCP сервера
- Оквир LangChain4j аутоматски обавља следеће:
  - Претвара корисничке упите у позиве алата када је то потребно
  - Позива одговарајуће MCP алате на основу одлуке LLM-а
  - Управља током разговора између LLM-а и MCP сервера
- Метода `bot.chat()` враћа одговоре на природном језику, који могу да садрже резултате извршавања MCP алата
- Овај приступ пружа беспрекорно корисничко искуство, при чему корисници не морају да знају за основну имплементацију MCP-а

За цео клијент, укључујући `Bot` интерфејс, погледајте
[водич за Java решење](./solution/java/README.md).

#### Rust

Овде се обавља највећи део посла. Позваћемо LLM са почетним корисничким упитом, а затим обрадити одговор да бисмо утврдили да ли треба позвати неке алате. Ако треба, позваћемо те алате и наставити разговор са LLM-ом све док више не буде потребно позивати алате и не добијемо коначни одговор.

Следећи пример за учење извршава предложене алате без одобрења.
Користите [Rust решење](./solution/rust/README.md) да бисте прегледали и одобрили
назив алата и аргументе пре извршавања.

Позиваћемо LLM више пута, па ћемо дефинисати функцију која ће обављати позиве LLM-у. Додајте следећу функцију у своју `main.rs` датотеку:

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

Ова функција прихвата клијента LLM-а, листу порука (укључујући кориснички упит), алате са MCP сервера и шаље захтев LLM-у, а затим враћа одговор.

Одговор LLM-а садржаће низ `choices`. Треба да обрадимо резултат да бисмо утврдили да ли су присутни неки `tool_calls` . То нам говори да LLM тражи да се позове одређени алат са аргументима. Додајте следећи код на крај своје `main.rs` датотеке да бисте дефинисали функцију за обраду одговора LLM-а:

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

Ако су присутни `tool_calls` , издвајају се информације о алату, MCP серверу се шаље захтев за алатом и резултати се додају у поруке разговора. Затим се разговор наставља са LLM-ом, а поруке се ажурирају одговором асистента и резултатима позива алата.

Да бисмо издвојили информације о позиву алата које LLM враћа за MCP позиве, додаћемо још једну помоћну функцију која издваја све што је потребно за упућивање позива. Додајте следећи код на крај своје `main.rs` датотеке:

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

Када су сви делови спремни, можемо да обрадимо почетни кориснички упит и позовемо LLM. Ажурирајте своју `main` функцију тако да садржи следећи код:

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

Ово ће послати LLM-у почетни кориснички упит у коме се тражи збир два броја, а затим обрадити одговор како би се динамички обрадили позиви алата.

Одлично, успели сте!!

## Задатак

Узмите код из вежбе и проширите сервер додавањем још алата. Затим направите клијента са LLM-ом, као у вежби, и испробајте различите упите да бисте проверили да ли се сви алати сервера динамички позивају. Овакав начин прављења клијента пружа крајњем кориснику одлично искуство, јер може да користи упите уместо прецизних команди клијента, а да притом не мора да зна да се позива MCP сервер.

## Решење

[Решење](./solution/README.md)

## Кључне поуке

- Додавање LLM-а клијенту омогућава корисницима бољи начин интеракције са MCP серверима.
- Одговор MCP сервера треба да претворите у формат који LLM може да разуме.

## Проверите своје разумевање

Да ли модел директно извршава MCP алат? Не. Клијент прима
избор алата модела и позива сервер. Неки клијенти враћају резултат
моделу; примери за TypeScript и .NET га уместо тога исписују.

## Примери

- [Калкулатор на Java-и](../samples/java/calculator/README.md)
- [Калкулатор на .NET-у](../../../../03-GettingStarted/samples/csharp)
- [Калкулатор на JavaScript-у](../samples/javascript/README.md)
- [Калкулатор на TypeScript-у](../samples/typescript/README.md)
- [Калкулатор на Python-у](../../../../03-GettingStarted/samples/python)
- [Калкулатор на Rust-у](../../../../03-GettingStarted/samples/rust)

## Додатни ресурси

## Шта следи

- Следеће: [Коришћење сервера у Visual Studio Code-у](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
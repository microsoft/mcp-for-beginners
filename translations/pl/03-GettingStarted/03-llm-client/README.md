# Tworzenie klienta z modelem LLM

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez konfiguracji
i przygotowania usług. **Wymagania wstępne:** [Utwórz klienta](../02-client/README.md).
Niektóre przykłady wymagają zewnętrznej usługi modelu i danych uwierzytelniających.

**Ścieżka:** [Poprzednia lekcja: Utwórz klienta](../02-client/README.md) |
[Następna lekcja: VS Code](../04-vscode/README.md).

> [!NOTE]
> Przykłady klienta Java łączą się za pomocą Streamable HTTP pod adresem
> `http://127.0.0.1:8080/mcp`. Serwer kalkulatora Java negocjuje MCP
> `2026-07-28` za pomocą nowoczesnego mechanizmu wykrywania, bez powrotu do starszego mechanizmu.

Do tej pory utworzono serwer i klienta, który wywołuje go bezpośrednio. W tej
lekcji dodasz do klienta duży model językowy (LLM) . Model może
zinterpretować żądanie w języku naturalnym i zaproponować narzędzie MCP; klient
następnie przesyła wywołanie tego narzędzia do serwera. Sprawdzaj wywołania narzędzi przed zezwoleniem na
operacje wywołujące skutki uboczne. Rozwiązania w językach Python, TypeScript, .NET, Java i Rust
proszą o zatwierdzenie. W ćwiczeniu używaj wyłącznie zaufanych, niedestrukcyjnych narzędzi.
Poniższe fragmenty dydaktyczne nie wszystkie zawierają mechanizmy zatwierdzania; korzystaj z
podlinkowanych kompletnych rozwiązań zamiast kopiować niezabezpieczone fragmenty.
Prompty, definicje narzędzi oraz, w niektórych przykładach, wyniki działania narzędzi są przesyłane do
dostawcy modelu. Nie używaj danych wrażliwych i sprawdź jego warunki oraz koszty.

## Przegląd

Dowiedz się, jak klient udostępnia modelowi narzędzia serwera i obsługuje zasugerowane
wywołanie narzędzia.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Utworzyć klienta z modelem LLM.
- Płynnie współpracować z serwerem MCP za pomocą modelu LLM.
- Zapewnić lepsze doświadczenie użytkownika końcowego po stronie klienta.

## Podejście

Klient będzie współpracować z serwerem w następujący sposób:

1. Połączy się z serwerem i wyświetli jego narzędzia oraz ich schematy wejściowe.
1. Wyśle do modelu żądanie użytkownika i definicje narzędzi.
1. Jeśli model zasugeruje wywołanie narzędzia, wyśle je do serwera.
1. Sprawdzi wynik zwrócony przez serwer.

## Ćwiczenie: tworzenie klienta z modelem LLM

W tym ćwiczeniu nauczymy się dodawać model LLM do naszego klienta.
Wybierz jeden język i skorzystaj z podlinkowanego przewodnika po rozwiązaniu, aby poznać zależności,
polecenia, oczekiwane zachowanie i sposoby rozwiązywania problemów. Fragmenty kodu ilustrują
poszczególne kroki; nie wszystkie są samodzielnymi programami.

### Skonfiguruj dostawcę modelu

Przykłady w językach TypeScript, .NET i Rust korzystają z Microsoft Foundry.
[Przykład w języku Python](./solution/python/README.md) korzysta z dostawcy zgodnego z OpenAI,
a poniższy przykład w języku Java korzysta z MiniMax. Skonfiguruj tylko
dostawcę wymaganego przez wybrany język.

W przypadku TypeScript, .NET lub Rust utwórz zasób Microsoft Foundry,
wdróż aktywny model, taki jak `gpt-5.1`, i ustaw następujące zmienne środowiskowe:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

W wywołaniach API używaj nazwy wdrożenia. Może się ona różnić od nazwy
samego modelu. Zapoznaj się z
[harmonogramem wycofywania modeli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
przed wyborem modelu.

Usługa GitHub Models została wycofana 30 lipca 2026 r.

### -1- Połącz się z serwerem

Najpierw utwórzmy klienta:

#### TypeScript

Użyj [gotowego do uruchomienia rozwiązania TypeScript](solution/typescript/README.md) z Node.js 26.14.0. Rozwiązanie używa `@modelcontextprotocol/client@2.4.0` i wymusza nowoczesny mechanizm wykrywania:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Skorzystaj z [przewodnika po rozwiązaniu Python](./solution/python/README.md) , aby zainstalować
zależności, skonfigurować dostawcę i uruchomić kompletnego klienta.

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

W powyższym kodzie:

- Zaimportowaliśmy biblioteki potrzebne do obsługi MCP
- Utworzyliśmy klienta

#### .NET

Skorzystaj z [przewodnika po rozwiązaniu .NET](./solution/dotnet/README.md) , aby zbudować
serwer i klienta przed uruchomieniem przykładu.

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

Uruchom serwer kalkulatora zgodnie z opisem w
[przewodniku po rozwiązaniu Java](./solution/java/README.md).

Najpierw należy dodać zależności LangChain4j do pliku `pom.xml` . Dodaj te zależności, aby włączyć integrację z MCP i zgodne z OpenAI API MiniMax:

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

Ustaw klucz API MiniMax oraz, opcjonalnie, punkt końcowy i model.
Domyślnym modelem jest `MiniMax-M3.1-Flash`; użyj `MiniMax-M3` dla drugiego
aktualnego modelu. Jawnie określone starsze lub niestandardowe wartości `MINIMAX_MODEL_ID` są przekazywane
bez zmian; ich dostępność zależy od punktu końcowego. Jeśli `OPENAI_BASE_URL`
nie jest ustawione, `MINIMAX_REGION` obsługuje `global_en` oraz `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Aby zamiast tego wybrać punkt końcowy według regionu, pomiń `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Następnie utwórz klasę klienta Java:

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

W powyższym kodzie:

- **Dodaliśmy zależności LangChain4j**: Niezbędne do integracji z MCP i obsługi zgodnego z OpenAI API MiniMax
- **Zaimportowaliśmy biblioteki LangChain4j**: Na potrzeby integracji z MCP i funkcji modelu czatu OpenAI
- **Utworzyliśmy `ChatModel`**: Skonfigurowane do korzystania z MiniMax przy użyciu klucza API MiniMax, punktu końcowego i obsługiwanego identyfikatora modelu
- **Skonfigurowaliśmy transport HTTP**: Połączenie z serwerem MCP pod adresem `http://127.0.0.1:8080/mcp` za pomocą Streamable HTTP.
- **Utworzyliśmy klienta MCP**: Który będzie obsługiwać komunikację z serwerem
- **Wykorzystaliśmy wbudowaną obsługę MCP w LangChain4j**: Która upraszcza integrację modeli LLM z serwerami MCP

#### Rust

Znajdujące się w repozytorium [rozwiązanie Rust](./solution/rust/README.md) uruchamia
[przykład first-server w języku Rust](../01-first-server/solution/rust/README.md) jako
proces potomny. Jego projekt zawiera już następujące zależności:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Nie ma oficjalnej biblioteki OpenAI dla języka Rust, jednak pakiet `async-openai` jest [biblioteką utrzymywaną przez społeczność](https://docs.rs/async-openai/latest/async_openai/) , która jest powszechnie używana.

Otwórz plik `src/main.rs` i zastąp jego zawartość następującym kodem:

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

Ten kod konfiguruje aplikację Rust, która łączy się z serwerem MCP i
wdrożeniem modelu Microsoft Foundry na potrzeby interakcji z modelem LLM.

> [!IMPORTANT]
> Ustaw `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`oraz
> `AZURE_OPENAI_DEPLOYMENT` przed uruchomieniem aplikacji.

Świetnie, w następnym kroku wyświetlmy możliwości serwera.

### -2- Wyświetl możliwości serwera

Teraz połączymy się z serwerem i zapytamy o jego możliwości:

#### TypeScript

Pobierz kompletne schematy narzędzi. Nie wysyłaj do modelu tylko ich `properties` :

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

Oto co dodaliśmy:

- Wyświetlenie zasobów i narzędzi. W przypadku narzędzi wyświetlamy również `input_schema` (narzędzia `inputSchema` w protokole MCP) , którego użyjemy później.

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

W powyższym kodzie:

- Wyświetliliśmy narzędzia dostępne na serwerze MCP
- Dla każdego narzędzia wyświetliliśmy nazwę, opis i schemat. Schemat wykorzystamy wkrótce do wywoływania narzędzi.

#### Java

Ten fragment dydaktyczny nie prosi o zatwierdzenie.
[Rozwiązanie Java](./solution/java/README.md) opakowuje dostawcę tak, aby wymagać
zatwierdzenia przed wykonaniem narzędzia zasugerowanego przez model.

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

W powyższym kodzie:

- Utworzyliśmy `McpToolProvider` , który automatycznie wykrywa i rejestruje wszystkie narzędzia z serwera MCP
- Dostawca narzędzi wewnętrznie obsługuje konwersję schematów narzędzi MCP na format narzędzi LangChain4j
- To podejście eliminuje konieczność ręcznego wyświetlania i konwertowania narzędzi

#### Rust

Pobieranie narzędzi z serwera MCP odbywa się za pomocą metody `list_tools` . W funkcji `main` , po skonfigurowaniu klienta MCP, dodaj następujący kod:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Przekształć możliwości serwera w narzędzia dla modelu LLM

Po wyświetleniu możliwości serwera następnym krokiem jest przekształcenie ich do formatu zrozumiałego dla modelu LLM. Gdy to zrobimy, możemy udostępnić je modelowi LLM jako narzędzia.

#### TypeScript

Przekaż kompletny `inputSchema` MCP jako `parameters`funkcji modelu. Zachowaj `type`, `properties`, `required`i wszelkie zagnieżdżone ograniczenia w niezmienionej postaci:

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

1. Najpierw utwórzmy następującą funkcję konwertującą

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

    W powyższej funkcji `convert_to_llm_tools` pobieramy odpowiedź narzędzia MCP i przekształcamy ją do formatu zrozumiałego dla modelu LLM.

2. Następnie zaktualizujmy kod klienta, aby korzystał z tej funkcji:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Tutaj dodajemy wywołanie `convert_to_llm_tool` , aby przekształcić odpowiedź narzędzia MCP do postaci, którą możemy później przekazać modelowi LLM.

#### .NET

1. Dodajmy kod, który przekształci odpowiedź narzędzia MCP do postaci zrozumiałej dla modelu LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

W powyższym kodzie:

- Utworzyliśmy funkcję `ConvertFrom` , która przyjmuje nazwę, opis i schemat wejściowy.
- Utworzyliśmy OpenAI `ChatTool` ze schematu JSON narzędzia MCP.

2. Zobaczmy, jak możemy zaktualizować istniejący kod, aby wykorzystać powyższą funkcję:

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

W powyższym kodzie:

- Aktualizujemy funkcję, aby przekształcała odpowiedź narzędzia MCP w narzędzie dla modelu LLM. Przyjrzyjmy się dodanemu kodowi:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Przekaż kompletny `Tool.JsonSchema` do `ConvertFrom`, w tym `type`, `properties`oraz `required`. Przekazanie tylko `properties` powoduje utratę ograniczeń walidacyjnych. Lokalna atrapa modelu weryfikuje ten kompletny schemat.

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

W powyższym kodzie:

- Zdefiniowaliśmy prosty interfejs `Bot` do interakcji w języku naturalnym
- Użyliśmy `AiServices` z LangChain4j, aby automatycznie powiązać model LLM z dostawcą narzędzi MCP
- Framework automatycznie obsługuje w tle konwersję schematów narzędzi i wywoływanie funkcji
- To podejście eliminuje ręczną konwersję narzędzi — LangChain4j obsługuje całą złożoność przekształcania narzędzi MCP do formatu zgodnego z modelem LLM

#### Rust

Aby przekształcić odpowiedź narzędzia MCP do formatu zrozumiałego dla modelu LLM, dodamy funkcję pomocniczą, która formatuje listę narzędzi. Dodaj następujący kod do pliku `main.rs` poniżej funkcji `main` . Funkcja ta będzie wywoływana podczas wysyłania żądań do modelu LLM:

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

Świetnie, nie mamy jeszcze konfiguracji do obsługi żądań użytkownika, więc zajmijmy się tym w następnym kroku.

### -4- Obsłuż prompt użytkownika

W tej części kodu zajmiemy się obsługą żądań użytkownika.

#### TypeScript

Rozwiązanie [TypeScript](./solution/typescript/README.md) weryfikuje argumenty dostarczone
przez model i prosi o ich zatwierdzenie. Poniższy fragment dydaktyczny
wywołuje narzędzia automatycznie; nie używaj go z narzędziami wywołującymi skutki uboczne. Uruchom
`npm test` , aby użyć lokalnej atrapy modelu; rzeczywiste wywołania Azure OpenAI wymagają
danych uwierzytelniających i nie są objęte tym testem.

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

1. Dodajmy importy potrzebne do wywołania modelu LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Następnie dodajmy funkcję, która wywoła model LLM. Ten fragment dydaktyczny
    wykonuje wywołania automatycznie;
    [rozwiązanie Python](./solution/python/README.md) zamiast tego wymaga zatwierdzenia.
    Ten przykład korzysta z
    aktywnego modelu `gpt-5.1` . Sprawdź
    [harmonogram wycofywania modeli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    podczas wybierania modelu dla swojej aplikacji.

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

    W powyższym kodzie:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Ostatni krok: zaktualizujmy nasz główny kod:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    To już ostatni krok. W powyższym kodzie:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Poniższe fragmenty szkoleniowe wykonują sugerowane narzędzia bez zatwierdzenia.
Skorzystaj z [rozwiązania .NET](./solution/dotnet/README.md) aby przejrzeć i zatwierdzić
nazwę narzędzia i argumenty przed jego wykonaniem.

1. Zobaczmy kod wysyłający zapytanie do LLM:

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

    W poprzednim kodzie:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Na koniec sprawdźmy, czy LLM uzna, że powinniśmy wywołać funkcję:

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

    W poprzednim kodzie:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Oto cały kod:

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

W poprzednim kodzie:

- Użyliśmy prostych promptów w języku naturalnym do interakcji z narzędziami serwera MCP
- Framework LangChain4j automatycznie obsługuje:
  - konwertowanie promptów użytkownika na wywołania narzędzi, gdy jest to potrzebne
  - wywoływanie odpowiednich narzędzi MCP na podstawie decyzji LLM
  - zarządzanie przebiegiem konwersacji między LLM a serwerem MCP
- Metoda `bot.chat()` zwraca odpowiedzi w języku naturalnym, które mogą zawierać wyniki wykonania narzędzi MCP
- To podejście zapewnia płynną obsługę, dzięki której użytkownicy nie muszą znać szczegółów implementacji MCP

Pełną implementację klienta, w tym interfejs `Bot` znajdziesz w przewodniku po rozwiązaniu dla języka
[Java](./solution/java/README.md).

#### Rust

To tutaj odbywa się większość pracy. Wyślemy do LLM początkowy prompt użytkownika, a następnie przeanalizujemy odpowiedź, aby sprawdzić, czy trzeba wywołać jakieś narzędzia. Jeśli tak, wywołamy je i będziemy kontynuować konwersację z LLM, aż nie będą potrzebne kolejne wywołania narzędzi i otrzymamy ostateczną odpowiedź.

Poniższy fragment szkoleniowy wykonuje sugerowane narzędzia bez zatwierdzenia.
Skorzystaj z [rozwiązania w języku Rust](./solution/rust/README.md) aby przejrzeć i zatwierdzić
nazwę narzędzia i argumenty przed jego wykonaniem.

Będziemy wielokrotnie wywoływać LLM, więc zdefiniujmy funkcję, która będzie obsługiwać takie wywołanie. Dodaj następującą funkcję do swojego `main.rs` pliku:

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

Ta funkcja przyjmuje klienta LLM, listę wiadomości (zawierającą prompt użytkownika), narzędzia z serwera MCP i wysyła żądanie do LLM, zwracając odpowiedź.

Odpowiedź LLM będzie zawierać tablicę `choices`. Musimy przetworzyć wynik, aby sprawdzić, czy występują jakieś `tool_calls` . Dzięki temu dowiemy się, że LLM żąda wywołania określonego narzędzia z podanymi argumentami. Dodaj poniższy kod na końcu swojego `main.rs` pliku, aby zdefiniować funkcję obsługującą odpowiedź LLM:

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

Jeśli `tool_calls` występują, funkcja wyodrębnia informacje o narzędziu, wysyła do serwera MCP żądanie jego wywołania i dodaje wyniki do wiadomości konwersacji. Następnie kontynuuje konwersację z LLM, a wiadomości są aktualizowane o odpowiedź asystenta i wyniki wywołań narzędzi.

Aby wyodrębnić informacje o wywołaniu narzędzia zwrócone przez LLM w przypadku wywołań MCP, dodamy kolejną funkcję pomocniczą, która pobierze wszystkie dane potrzebne do wykonania wywołania. Dodaj poniższy kod na końcu swojego `main.rs` pliku:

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

Mając już wszystkie elementy, możemy obsłużyć początkowy prompt użytkownika i wywołać LLM. Zaktualizuj swoją `main` funkcję, dodając poniższy kod:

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

Spowoduje to wysłanie do LLM zapytania z początkowym promptem użytkownika, który prosi o zsumowanie dwóch liczb, a następnie przetworzenie odpowiedzi w celu dynamicznej obsługi wywołań narzędzi.

Świetnie, udało Ci się!!

## Zadanie

Weź kod z ćwiczenia i rozbuduj serwer o kilka dodatkowych narzędzi. Następnie utwórz klienta korzystającego z LLM, tak jak w ćwiczeniu, i przetestuj go za pomocą różnych promptów, aby sprawdzić, czy wszystkie narzędzia serwera są wywoływane dynamicznie. Dzięki takiemu sposobowi budowania klienta użytkownik końcowy będzie miał świetne doświadczenie: będzie mógł korzystać z promptów zamiast dokładnych poleceń klienta i nie będzie musiał wiedzieć, że wywoływany jest jakikolwiek serwer MCP.

## Rozwiązanie

[Rozwiązanie](./solution/README.md)

## Najważniejsze wnioski

- Dodanie LLM do klienta ułatwia użytkownikom interakcję z serwerami MCP.
- Odpowiedź serwera MCP trzeba przekonwertować do formatu zrozumiałego dla LLM.

## Sprawdź swoją wiedzę

Czy model bezpośrednio wykonuje narzędzie MCP? Nie. Klient otrzymuje
wybór narzędzia dokonany przez model i wywołuje serwer. Niektórzy klienci zwracają wynik do
modelu; przykłady w TypeScript i .NET zamiast tego go wyświetlają.

## Przykłady

- [Kalkulator w Javie](../samples/java/calculator/README.md)
- [Kalkulator w .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator w JavaScript](../samples/javascript/README.md)
- [Kalkulator w TypeScript](../samples/typescript/README.md)
- [Kalkulator w Pythonie](../../../../03-GettingStarted/samples/python)
- [Kalkulator w Rust](../../../../03-GettingStarted/samples/rust)

## Dodatkowe materiały

## Co dalej

- Dalej: [Korzystanie z serwera w Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
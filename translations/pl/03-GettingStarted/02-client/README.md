# Tworzenie klienta

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Początkujący. **Szacowany czas:** 45–90 minut, bez uwzględnienia konfiguracji.
**Wymagania wstępne:** [Twój pierwszy serwer](../01-first-server/README.md).

**Ścieżka:** [Poprzednia: Pierwszy serwer](../01-first-server/README.md) |
[Następna: Klient z LLM](../03-llm-client/README.md).

Klienci to niestandardowe aplikacje lub skrypty, które komunikują się bezpośrednio z serwerem MCP, aby pobierać zasoby, narzędzia i prompty. W przeciwieństwie do korzystania z narzędzia Inspector, które zapewnia graficzny interfejs do komunikacji z serwerem, napisanie własnego klienta umożliwia programową i zautomatyzowaną interakcję. Dzięki temu deweloperzy mogą integrować możliwości MCP z własnymi przepływami pracy, automatyzować zadania i tworzyć niestandardowe rozwiązania dostosowane do konkretnych potrzeb.

## Przegląd

Ta lekcja przedstawia koncepcję klientów w ekosystemie Model Context Protocol (MCP) . Dowiesz się, jak napisać własnego klienta i połączyć go z serwerem MCP.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Zrozumieć, co może robić klient.
- Napisać własnego klienta.
- Połączyć klienta z serwerem MCP i przetestować go, aby sprawdzić, czy serwer działa zgodnie z oczekiwaniami.

## Co jest potrzebne do napisania klienta?

Aby napisać klienta, musisz wykonać następujące czynności:

- **Zaimportować odpowiednie biblioteki**. Użyjesz tej samej biblioteki co poprzednio, ale innych konstrukcji.
- **Utworzyć instancję klienta**. Będzie to wymagało utworzenia instancji klienta i połączenia jej z wybraną metodą transportu.
- **Wybrać zasoby do wyświetlenia**. Serwer MCP udostępnia zasoby, narzędzia i prompty; musisz zdecydować, które z nich wyświetlić.
- **Zintegrować klienta z aplikacją hosta**. Gdy poznasz możliwości serwera, musisz zintegrować je z aplikacją hosta, tak aby po wpisaniu przez użytkownika promptu lub innego polecenia wywoływana była odpowiednia funkcja serwera.

Skoro wiemy już ogólnie, co zamierzamy zrobić, przyjrzyjmy się przykładowi.

### Które żądanie jest wysyłane jako pierwsze?

W `2026-07-28` nie ma `initialize` uzgadniania połączenia ani wymaganego pierwszego wywołania.
Każde żądanie zawiera wersję protokołu i możliwości klienta w `_meta`,
dlatego oba poniższe przypadki są prawidłowymi pierwszymi żądaniami:

| Pierwsze żądanie | Kiedy klient wybiera tę opcję | Co zwraca serwer |
| --- | --- | --- |
| `server/discover` | Najpierw chce poznać obsługiwane wersje i możliwości serwera. | `supportedVersions`, możliwości i informacje o serwerze. |
| `tools/list` (lub dowolne inne zwykłe żądanie) | Zna już wersję, której chce użyć. | Zwykły wynik albo `-32022` z obsługiwanymi wersjami, jeśli wersja jest nieprawidłowa. |

Serwery MUSZĄ implementować `server/discover`; klienci MOGĄ ją wywoływać. W kilku
poniższych przykładach najpierw odbywa się wykrywanie — to wybór tych klientów, a nie
zasada protokołu. Krok `first-request-without-discovery` w
[transkrypcie komunikacji 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) dowodzi, że
odwrotna kolejność również działa z prawdziwym serwerem.

Jeśli chcesz poćwiczyć lokalnie z kodem i uprawnieniami procesów, wykonaj
[ćwiczenie z wyszukiwaniem kodu w Pythonie przez stdio](./solution/python/code-lookup/README.md).
Wykorzystuje ono tymczasowe repozytorium i nie wymaga modelu ani konta w chmurze.

### Przykładowy klient

Przyjrzyjmy się temu przykładowemu klientowi:

### TypeScript

Ten kompletny klient działa z `solution/typescript` po `npm ci` i `npm run build`:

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

Klient dołączony do repozytorium `for...in` pętla wyświetla indeksy zasobów, a nie ich
nazwy. Nie wyświetla żadnych indeksów zasobów, gdy serwer nie zwraca konkretnych
zasobów; szablony są wyświetlane osobno.

## Ćwiczenie: Pisanie klienta

Jak wspomniano powyżej, omówmy kod dokładnie; jeśli chcesz, możesz równolegle go pisać.
Wybierz jeden język. Poniższe fragmenty kodu bazują na sobie nawzajem; w przypadku Pythona
umieść fragmenty wyświetlania i wywołania wewnątrz połączonego `async with`
bloku, zanim zostanie zakończony. Podlinkowane rozwiązania zawierają kompletne pliki.

### -1- Importowanie bibliotek

Zaimportuj biblioteki klienta i transportu. W przypadku **stdio**, klient uruchamia
serwer lokalny i wymienia z nim komunikaty za pośrednictwem standardowego wejścia i wyjścia.
Informacje o serwerze hostowanym osobno znajdziesz w sekcji
[Streamable HTTP](../06-http-streaming/README.md). Starszy transport HTTP+SSE
jest przestarzały; nie używaj go w nowych implementacjach.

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

W Javie utworzysz klienta łączącego się z serwerem MCP z poprzedniego ćwiczenia. Korzystając z tej samej struktury projektu Spring Boot w Javie, co w [Wprowadzeniu do serwera MCP](../../../../03-GettingStarted/01-first-server/solution/java), utwórz nową klasę Java o nazwie `SDKClient` w folderze `src/main/java/com/microsoft/mcp/sample/client/` i dodaj następujące importy:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Musisz dodać następujące zależności do pliku `Cargo.toml` .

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

Następnie możesz zaimportować niezbędne biblioteki do kodu klienta.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Przejdźmy do tworzenia instancji.

### -2- Tworzenie instancji klienta i transportu

Musimy utworzyć instancję transportu oraz klienta:

#### TypeScript

Jawnie przypnij wersję. `connect()` wykonuje `server/discover`; jeśli serwer nie obsługuje tej wersji, operacja kończy się niepowodzeniem zamiast po cichu przejść na starszą wersję.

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

W tym przykładzie `StdioServerParameters` wskazuje proces serwera.
`main` łączy klienta, wysyła żądanie wykrywania, weryfikuje odpowiedź
i przyjmuje możliwości ogłoszone przez serwer. Punkt wejścia uruchamia `main`
z `asyncio.run`.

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

W powyższym kodzie wykonaliśmy następujące czynności:

- Zaimportowaliśmy potrzebne biblioteki.
- Utworzyliśmy transport stdio i klienta `mcpClient`. Tego ostatniego użyjemy do wyświetlania i wywoływania funkcji serwera MCP.

Argument wskazuje skompilowany plik DLL serwera. Przed uruchomieniem tego klienta
[projekt serwera](./solution/server/README.md) należy zbudować.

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

W powyższym kodzie wykonaliśmy następujące czynności:

- Utworzyliśmy metodę main, która konfiguruje transport Streamable HTTP wskazujący na `http://localhost:8080`; komunikuje się on z domyślnym punktem końcowym MCP serwera, `/mcp`.
- Utworzyliśmy klasę klienta, która przyjmuje transport jako parametr konstruktora.
- Utwórz klienta synchronicznego z pakietu `io.modelcontextprotocol.modern` oficjalnego SDK i wykryj `2026-07-28`.
- Użyj `HttpClientMcpTransport` do obsługi żądań Streamable HTTP, bez starszej inicjalizacji i sesji protokołu.

#### Rust

Klient Rust dołączony do repozytorium uruchamia serwer z `03-GettingStarted/01-first-server/solution/rust`. Wykorzystuje wykrywanie z `2026-07-28` jako jedyną preferowaną wersją.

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

### -3- Wyświetlanie funkcji serwera

Teraz mamy klienta, który potrafi się połączyć po uruchomieniu programu. Nie wyświetla on jednak funkcji serwera, więc zajmijmy się tym teraz:

#### TypeScript

Sprawdź funkcje udostępniane przez serwer:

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

Wyświetlamy tutaj dostępne zasoby, `list_resources()` a także narzędzia, `list_tools` i drukujemy je.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Powyżej znajduje się przykład wyświetlania narzędzi serwera. Następnie drukujemy nazwę każdego narzędzia.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

W powyższym kodzie wykonaliśmy następujące czynności:

- Wywołaliśmy `client.tools().list()` , aby pobrać narzędzia serwera.
- Otrzymaliśmy obiekt `ListToolsResult` zawierający informacje o wszystkich narzędziach, w tym ich nazwy, opisy i schematy danych wejściowych.

Protokół nie definiuje już `ping`. Jeśli chcesz sprawdzić obsługę wersji lub możliwości, wywołaj `server/discover`.

Świetnie, zebraliśmy już wszystkie funkcje. Pytanie brzmi: kiedy ich używamy? Ten klient jest dość prosty — w tym sensie, że musimy jawnie wywoływać funkcje, gdy chcemy z nich skorzystać. W następnym rozdziale utworzymy bardziej zaawansowanego klienta, który będzie miał dostęp do własnego dużego modelu językowego (LLM). Na razie zobaczmy, jak wywoływać funkcje serwera:

#### Rust

W funkcji `main` , po połączeniu klienta odczytaj informacje o serwerze i wyświetl niektóre z jego funkcji. Nie ma `initialize` uzgadniania połączenia; każde żądanie zawiera własne metadane protokołu.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Wywoływanie funkcji

Aby wywołać funkcje, musimy podać prawidłowe argumenty, a w niektórych przypadkach także nazwę funkcji, którą chcemy wywołać.

#### TypeScript

Odczytaj powitanie, pobierz prompt do przeglądu i wywołaj dodawanie:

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

W powyższym kodzie wykonaliśmy następujące czynności:

- Wywołaliśmy zasób o nazwie `greeting` za pomocą `read_resource`.
- Wywołaliśmy narzędzie o nazwie `add` za pomocą `call_tool`.

#### .NET

1. Dodajmy kod wywołujący narzędzie:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Oto kod obsługujący wyświetlenie wyniku:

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

W powyższym kodzie wykonaliśmy następujące czynności:

- Wywołaliśmy narzędzia kalkulatora za pomocą `client.tool(...).arguments(...).call()` konstruktora nowoczesnego SDK.
- Każde wywołanie narzędzia określa jego nazwę oraz `Map` argumentów wymaganych przez to narzędzie.
- Narzędzia serwera oczekują określonych nazw parametrów, (takich jak „a” i „b” w działaniach matematycznych.).
- Wyniki są zwracane jako obiekty `CallToolResult` zawierające odpowiedź serwera.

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

### -5- Uruchamianie klienta

Aby uruchomić klienta, wpisz w terminalu następujące polecenie:

#### TypeScript

W katalogu `solution/typescript`uruchom:

```sh
npm ci
npm run build
npm run client
```

Klient uruchamia sąsiedni `build/index.js` serwer; nie trzeba uruchamiać go w osobnym terminalu.

#### Python

W katalogu `solution/python`postępuj zgodnie z
[instrukcjami konfiguracji](./solution/python/README.md), a następnie uruchom:

```sh
python client.py
```

#### .NET

Zbuduj sąsiedni [projekt serwera](./solution/server/README.md), a następnie uruchom
klienta z katalogu `solution/dotnet`:

```sh
dotnet run
```

#### Java

Najpierw upewnij się, że serwer MCP działa pod adresem `http://localhost:8080`. Następnie uruchom klienta:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Możesz też uruchomić kompletny projekt klienta udostępniony w katalogu z rozwiązaniem `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

W katalogu `solution/rust`postępuj zgodnie z
[instrukcją konfiguracji Rust](./solution/rust/README.md), a następnie uruchom:

```bash
cargo fmt
cargo run
```

## Zadanie

W tym zadaniu wykorzystasz zdobytą wiedzę o tworzeniu klienta, aby stworzyć własnego klienta.

Możesz użyć tego serwera i wywoływać go z kodu klienta. Sprawdź, czy uda Ci się dodać do serwera więcej funkcji, aby uczynić go ciekawszym.

### TypeScript

W zadaniu użyj tego serwera. Dodaj kolejne narzędzie, a następnie rozszerz klienta z przypiętą wersją, aby je wywoływał:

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

Zobacz oficjalne przykłady dodawania [promptów](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) i [zasobów](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Sprawdź też ten odnośnik, aby dowiedzieć się, jak wywoływać [prompty i zasoby](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

W [poprzedniej sekcji](../../../../03-GettingStarted/01-first-server)dowiedziałeś się, jak utworzyć prosty serwer MCP w Rust. Możesz dalej go rozwijać albo skorzystać z tego odnośnika, aby zobaczyć więcej przykładów serwerów MCP opartych na Rust: [Przykłady serwerów MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Rozwiązanie

Folder **z rozwiązaniami** zawiera klientów dla poszczególnych języków. Niektóre uruchamiają
serwer lokalny, a klient Java łączy się z serwerem uruchomionym osobno.
Możliwości i konfiguracja różnią się; postępuj zgodnie z plikiem README dla wybranego języka.

### 📁 Struktura rozwiązania

Wybierz język w [indeksie rozwiązań](./solution/README.md). Każde rozwiązanie
ma własne pliki projektu i instrukcję konfiguracji. Katalog `solution/server` zawiera dodatkowy serwer .NET.
zawiera dodatkowy serwer .NET.

### 🚀 Co zawiera każde rozwiązanie

Każde rozwiązanie dla danego języka zawiera projekt lub skrypt oraz plik README
zawierający instrukcje konfiguracji i uruchomienia.

### 📖 Korzystanie z rozwiązań

Postępuj zgodnie z plikiem README dla wybranego języka, aby zainstalować zależności, zbudować i uruchomić
klienta. **Przykładowy wynik w TypeScript** zawiera obiekt promptu i powitanie
szablon, tekst zasobu i wynik narzędzia. Na przykład:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Pełną dokumentację i instrukcje krok po kroku znajdziesz tutaj: **[📖 Dokumentacja rozwiązania](./solution/README.md)**

## 🎯 Kompletne przykłady

Te samodzielne przykłady ilustrują różne operacje klienta. Nie
implementują wszystkich tych samych funkcji ani nie korzystają z tego samego transportu.

### Dostępne kompletne przykłady

| Język | Plik | Opis |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Klient Java korzystający z Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Kompletny klient# korzystający z transportu stdio z automatycznym uruchamianiem serwera |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Klient TypeScript demonstrujący narzędzia, zasób i prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Asynchroniczny klient Python, który podąża za kursorami stronicowania, aby wyświetlić wszystkie dostępne narzędzia |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Aktualny klient Rust korzystający z Tokio do operacji asynchronicznych |

**Co go zastąpiło:** Duplikat wpisu dotyczącego Rust został usunięty, ponieważ korzystał z
przestarzałego cyklu życia i nieistniejącej ścieżki do sąsiedniego serwera. Użyj uruchamialnego
[rozwiązania Rust](./solution/rust/README.md), które wybiera nowoczesne wykrywanie.
Zobacz [dziennik zmian z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
zawierający informacje o usuniętym uzgadnianiu.

### Pierwsze kroki z kompletnymi przykładami

1. **Wybierz preferowany język** z powyższej tabeli
2. **Przejrzyj plik z kompletnym przykładem** aby poznać całą implementację
3. **Uruchom przykład** za pomocą [`complete_examples.md`](./complete_examples.md)
   lub skorzystaj z przewodnika po rozwiązaniu Rust
4. **Zmodyfikuj i rozszerz** przykład na potrzeby konkretnego zastosowania

Szczegółową dokumentację dotyczącą uruchamiania i dostosowywania tych przykładów znajdziesz tutaj: **[📖 Dokumentacja kompletnych przykładów](./complete_examples.md)**

### 💡 Rozwiązanie a kompletne przykłady

| **Folder rozwiązania** | **Kompletne przykłady** |
|--------------------|--------------------- |
| Pełna struktura projektu z plikami kompilacji | Implementacje w pojedynczym pliku |
| Gotowe do uruchomienia wraz z zależnościami | Przykłady kodu skupiające się na konkretnych zagadnieniach |
| Projekt dostosowany do konkretnego języka | Materiał edukacyjny |
| Narzędzia dostosowane do konkretnego języka | Porównanie między językami |

Oba podejścia są przydatne — użyj **folderu rozwiązania** w przypadku kompletnych projektów, a **kompletnych przykładów** do nauki i jako materiału referencyjnego.

## Najważniejsze wnioski

Oto najważniejsze wnioski dotyczące klientów z tego rozdziału:

- Mogą służyć zarówno do wykrywania funkcji serwera, jak i ich wywoływania.
- Mogą uruchomić serwer podczas własnego uruchamiania (jak w tym rozdziale) ale mogą też łączyć się z już działającymi serwerami.
- To świetny sposób na testowanie możliwości serwera, obok alternatyw takich jak Inspector, opisany w poprzednim rozdziale.

## Sprawdź swoją wiedzę

Dlaczego należy wyświetlić listę narzędzi przed wywołaniem jednego z nich? Lista informuje klienta, które narzędzia są
dostępne i jakich danych wejściowych każde z nich oczekuje.

## Dodatkowe materiały

- [Tworzenie klientów w MCP](https://modelcontextprotocol.io/quickstart/client)

## Przykłady

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Co dalej

- Dalej: [Tworzenie klienta z LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
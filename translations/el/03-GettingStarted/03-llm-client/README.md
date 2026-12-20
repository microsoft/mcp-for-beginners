# Δημιουργία πελάτη με LLM

Αυτό το μάθημα βασίζεται στην [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Αρχάριοι. **Εκτιμώμενος χρόνος:** 45–90 λεπτά, χωρίς τη ρύθμιση
και την παροχή υπηρεσιών. **Προαπαιτούμενο:** [Δημιουργία πελάτη](../02-client/README.md).
Ορισμένα παραδείγματα απαιτούν εξωτερική υπηρεσία μοντέλου και διαπιστευτήρια.

**Διαδρομή:** [Προηγούμενο: Δημιουργία πελάτη](../02-client/README.md) |
[Επόμενο: VS Code](../04-vscode/README.md).

> [!NOTE]
> Τα παραδείγματα Java συνδέονται μέσω Streamable HTTP στο
> `http://127.0.0.1:8080/mcp`. Ο διακομιστής αριθμομηχανής Java διαπραγματεύεται το MCP
> `2026-07-28` μέσω σύγχρονου εντοπισμού, χωρίς εφεδρική χρήση παλαιού τρόπου λειτουργίας.

Μέχρι στιγμής, δημιουργήσατε έναν διακομιστή και έναν πελάτη που τον καλεί απευθείας. Σε αυτό το
μάθημα, προσθέτετε ένα μεγάλο γλωσσικό μοντέλο (LLM) στον πελάτη. Το μοντέλο μπορεί να
ερμηνεύσει ένα αίτημα σε φυσική γλώσσα και να προτείνει ένα εργαλείο MCP· στη συνέχεια ο πελάτης
στέλνει αυτή την κλήση εργαλείου στον διακομιστή. Ελέγξτε τις κλήσεις εργαλείων πριν επιτρέψετε
λειτουργίες με παρενέργειες. Οι λύσεις για Python, TypeScript, .NET, Java και Rust
ζητούν έγκριση. Χρησιμοποιείτε μόνο αξιόπιστα εργαλεία που δεν προκαλούν καταστροφικές αλλαγές στην άσκηση.
Τα εκπαιδευτικά αποσπάσματα παρακάτω δεν περιλαμβάνουν όλα αυτούς τους ελέγχους έγκρισης· χρησιμοποιήστε τις
πλήρεις λύσεις στους συνδέσμους αντί να αντιγράψετε ένα απόσπασμα χωρίς προστασία.
Τα μηνύματα, οι ορισμοί εργαλείων και, σε ορισμένα παραδείγματα, τα αποτελέσματα των εργαλείων αποστέλλονται στον
πάροχο μοντέλου. Μη χρησιμοποιείτε ευαίσθητα δεδομένα και ελέγξτε τους όρους και το κόστος του.

## Επισκόπηση

Μάθετε πώς ένας πελάτης προσφέρει τα εργαλεία του διακομιστή σε ένα μοντέλο και χειρίζεται μια προτεινόμενη
κλήση εργαλείου.

## Μαθησιακοί στόχοι

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Δημιουργείτε πελάτη με LLM.
- Αλληλεπιδράτε απρόσκοπτα με διακομιστή MCP χρησιμοποιώντας LLM.
- Παρέχετε καλύτερη εμπειρία τελικού χρήστη από την πλευρά του πελάτη.

## Προσέγγιση

Δείτε πώς θα αλληλεπιδρά ο πελάτης με τον διακομιστή:

1. Συνδεθείτε στον διακομιστή και καταγράψτε τα εργαλεία του και τα σχήματα εισόδου τους.
1. Στείλτε ένα αίτημα χρήστη και τους ορισμούς εργαλείων στο μοντέλο.
1. Αν το μοντέλο προτείνει κλήση εργαλείου, στείλτε την κλήση στον διακομιστή.
1. Εξετάστε το αποτέλεσμα που επιστρέφει ο διακομιστής.

## Άσκηση: Δημιουργία πελάτη με LLM

Σε αυτή την άσκηση, θα μάθουμε να προσθέτουμε ένα LLM στον πελάτη μας.
Επιλέξτε μία γλώσσα και ακολουθήστε τον συνδεδεμένο οδηγό λύσης για τις εξαρτήσεις,
τις εντολές, την αναμενόμενη συμπεριφορά και την αντιμετώπιση προβλημάτων. Τα αποσπάσματα παρουσιάζουν
κάθε βήμα· δεν αποτελούν όλα αυτόνομα προγράμματα.

### Ρύθμιση παρόχου μοντέλου

Τα παραδείγματα TypeScript, .NET και Rust χρησιμοποιούν το Microsoft Foundry. Το
[παράδειγμα Python](./solution/python/README.md) χρησιμοποιεί έναν συμβατό με το OpenAI
πάροχο, ενώ το παρακάτω παράδειγμα Java χρησιμοποιεί το MiniMax. Ρυθμίστε μόνο τον
πάροχο που απαιτεί η γλώσσα που επιλέξατε.

Για TypeScript, .NET ή Rust, δημιουργήστε έναν πόρο Microsoft Foundry,
αναπτύξτε ένα ενεργό μοντέλο, όπως το `gpt-5.1`, και ορίστε αυτές τις μεταβλητές περιβάλλοντος:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Χρησιμοποιήστε το όνομα της ανάπτυξης στις κλήσεις API. Ενδέχεται να διαφέρει από το υποκείμενο όνομα
του μοντέλου. Ελέγξτε το
[χρονοδιάγραμμα απόσυρσης μοντέλων του Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
πριν επιλέξετε μοντέλο.

Το GitHub Models αποσύρθηκε στις 30 Ιουλίου 2026.

### -1- Σύνδεση στον διακομιστή

Ας δημιουργήσουμε πρώτα τον πελάτη μας:

#### TypeScript

Χρησιμοποιήστε την [εκτελέσιμη λύση TypeScript](solution/typescript/README.md) με Node.js 26.14.0. Χρησιμοποιεί `@modelcontextprotocol/client@2.4.0` και επιβάλλει τον σύγχρονο εντοπισμό:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Χρησιμοποιήστε τον [οδηγό λύσης Python](./solution/python/README.md) για να εγκαταστήσετε τις
εξαρτήσεις, να ρυθμίσετε τον πάροχο και να εκτελέσετε τον πλήρη πελάτη.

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

Στον προηγούμενο κώδικα:

- Εισαγάγαμε τις απαραίτητες βιβλιοθήκες για το MCP
- Δημιουργήσαμε έναν πελάτη

#### .NET

Χρησιμοποιήστε τον [οδηγό λύσης .NET](./solution/dotnet/README.md) για να δημιουργήσετε τον
διακομιστή και τον πελάτη πριν εκτελέσετε το παράδειγμα.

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

Εκκινήστε τον διακομιστή αριθμομηχανής όπως περιγράφεται στον
[οδηγό λύσης Java](./solution/java/README.md).

Αρχικά, θα χρειαστεί να προσθέσετε τις εξαρτήσεις LangChain4j στο `pom.xml` αρχείο σας. Προσθέστε αυτές τις εξαρτήσεις για να ενεργοποιήσετε την ενσωμάτωση MCP και το συμβατό με OpenAI API του MiniMax:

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

Ορίστε το κλειδί API του MiniMax και, προαιρετικά, το τελικό σημείο και το μοντέλο.
Το προεπιλεγμένο μοντέλο είναι το `MiniMax-M3.1-Flash`· χρησιμοποιήστε το `MiniMax-M3` για το άλλο
τρέχον μοντέλο. Οι ρητές τιμές παλαιού τύπου ή προσαρμοσμένες `MINIMAX_MODEL_ID` μεταβιβάζονται
χωρίς αλλαγή· η διαθεσιμότητα εξαρτάται από το τελικό σημείο σας. Αν `OPENAI_BASE_URL`
δεν έχει οριστεί, το `MINIMAX_REGION` υποστηρίζει τα `global_en` και `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Για να επιλέξετε αντί αυτού τελικό σημείο ανά περιοχή, παραλείψτε το `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Στη συνέχεια, δημιουργήστε την κλάση πελάτη Java:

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

Στον προηγούμενο κώδικα:

- **Προσθέσαμε τις εξαρτήσεις LangChain4j**: Απαιτούνται για την ενσωμάτωση MCP και το συμβατό με OpenAI API του MiniMax
- **Εισαγάγαμε τις βιβλιοθήκες LangChain4j**: Για την ενσωμάτωση MCP και τη λειτουργικότητα μοντέλου συνομιλίας OpenAI
- **Δημιουργήσαμε ένα `ChatModel`**: Ρυθμίστηκε για χρήση του MiniMax με το κλειδί API MiniMax, το τελικό σημείο και το υποστηριζόμενο αναγνωριστικό μοντέλου
- **Ρυθμίσαμε τη μεταφορά HTTP**: Σύνδεση στον διακομιστή MCP στη διεύθυνση `http://127.0.0.1:8080/mcp` μέσω Streamable HTTP.
- **Δημιουργήσαμε έναν πελάτη MCP**: Που θα χειρίζεται την επικοινωνία με τον διακομιστή
- **Χρησιμοποιήσαμε την ενσωματωμένη υποστήριξη MCP του LangChain4j**: Η οποία απλοποιεί την ενσωμάτωση μεταξύ LLM και διακομιστών MCP

#### Rust

Η λύση Rust που περιλαμβάνεται στο αποθετήριο [λύση Rust](./solution/rust/README.md) εκκινεί το
[παράδειγμα first-server Rust](../01-first-server/solution/rust/README.md) ως
θυγατρική διεργασία. Το έργο της περιλαμβάνει ήδη αυτές τις εξαρτήσεις:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Δεν υπάρχει επίσημη βιβλιοθήκη Rust για το OpenAI, ωστόσο το `async-openai` crate [που συντηρείται από την κοινότητα](https://docs.rs/async-openai/latest/async_openai/) χρησιμοποιείται ευρέως.

Ανοίξτε το `src/main.rs` αρχείο και αντικαταστήστε το περιεχόμενό του με τον ακόλουθο κώδικα:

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

Αυτός ο κώδικας ρυθμίζει μια εφαρμογή Rust που συνδέεται με έναν διακομιστή MCP και μια
ανάπτυξη μοντέλου Microsoft Foundry για αλληλεπιδράσεις LLM.

> [!IMPORTANT]
> Ορίστε τα `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, και
> `AZURE_OPENAI_DEPLOYMENT` πριν εκτελέσετε την εφαρμογή.

Ωραία, στο επόμενο βήμα ας καταγράψουμε τις δυνατότητες του διακομιστή.

### -2- Καταχώριση δυνατοτήτων διακομιστή

Τώρα θα συνδεθούμε στον διακομιστή και θα ζητήσουμε τις δυνατότητές του:

#### TypeScript

Ανακτήστε τα πλήρη σχήματα εργαλείων. Μη στέλνετε στο μοντέλο μόνο τα `properties` τους:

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

Δείτε τι προσθέσαμε:

- Καταγράψαμε πόρους και εργαλεία και τα εκτυπώσαμε. Για τα εργαλεία, καταγράψαμε επίσης `input_schema` (το `inputSchema` του εργαλείου στο πρωτόκολλο MCP,) το οποίο θα χρησιμοποιήσουμε αργότερα.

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

Στον προηγούμενο κώδικα:

- Καταγράψαμε τα διαθέσιμα εργαλεία στον διακομιστή MCP
- Για κάθε εργαλείο, καταγράψαμε το όνομα, την περιγραφή και το σχήμα του. Το τελευταίο θα χρησιμοποιήσουμε σύντομα για να καλέσουμε τα εργαλεία.

#### Java

Αυτό το εκπαιδευτικό απόσπασμα δεν ζητά έγκριση. Η
[λύση Java](./solution/java/README.md) περιβάλλει τον πάροχο ώστε να απαιτεί
έγκριση πριν από την εκτέλεση ενός εργαλείου που προτείνει το μοντέλο.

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

Στον προηγούμενο κώδικα:

- Δημιουργήσαμε έναν `McpToolProvider` που εντοπίζει και καταχωρίζει αυτόματα όλα τα εργαλεία από τον διακομιστή MCP
- Ο πάροχος εργαλείων χειρίζεται εσωτερικά τη μετατροπή μεταξύ των σχημάτων εργαλείων MCP και της μορφής εργαλείων LangChain4j
- Αυτή η προσέγγιση αφαιρεί την ανάγκη μη αυτόματης καταχώρισης και μετατροπής εργαλείων

#### Rust

Η ανάκτηση εργαλείων από τον διακομιστή MCP γίνεται με τη χρήση της `list_tools` μεθόδου. Στη `main` συνάρτησή σας, αφού ρυθμίσετε τον πελάτη MCP, προσθέστε τον ακόλουθο κώδικα:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Μετατροπή δυνατοτήτων διακομιστή σε εργαλεία LLM

Το επόμενο βήμα μετά την καταχώριση των δυνατοτήτων του διακομιστή είναι να τις μετατρέψουμε σε μορφή κατανοητή από το LLM. Μόλις το κάνουμε, μπορούμε να προσφέρουμε αυτές τις δυνατότητες ως εργαλεία στο LLM μας.

#### TypeScript

Μεταβιβάστε το πλήρες MCP `inputSchema` ως το όρισμα της συνάρτησης μοντέλου `parameters`. Διατηρήστε `type`, `properties`, `required`, καθώς και τυχόν ένθετους περιορισμούς, ανέπαφα:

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

1. Αρχικά, ας δημιουργήσουμε την ακόλουθη συνάρτηση μετατροπής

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

    Στην παραπάνω συνάρτηση `convert_to_llm_tools` λαμβάνουμε μια απόκριση εργαλείου MCP και τη μετατρέπουμε σε μορφή που μπορεί να κατανοήσει το LLM.

2. Στη συνέχεια, ας ενημερώσουμε τον κώδικα του πελάτη μας ώστε να αξιοποιεί αυτή τη συνάρτηση, ως εξής:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Εδώ, προσθέτουμε μια κλήση στη `convert_to_llm_tool` για να μετατρέψουμε την απόκριση εργαλείου MCP σε μορφή που μπορούμε να τροφοδοτήσουμε αργότερα στο LLM.

#### .NET

1. Ας προσθέσουμε κώδικα για τη μετατροπή της απόκρισης εργαλείου MCP σε κάτι που μπορεί να κατανοήσει το LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Στον προηγούμενο κώδικα:

- Δημιουργήσαμε μια συνάρτηση `ConvertFrom` που λαμβάνει όνομα, περιγραφή και σχήμα εισόδου.
- Δημιουργήσαμε ένα OpenAI `ChatTool` από το σχήμα JSON του εργαλείου MCP.

2. Ας δούμε πώς μπορούμε να ενημερώσουμε υπάρχοντα κώδικα ώστε να αξιοποιήσουμε αυτή τη συνάρτηση:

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

Στον προηγούμενο κώδικα:

- Ενημερώστε τη συνάρτηση ώστε να μετατρέπει την απόκριση εργαλείου MCP σε εργαλείο LLM. Ας επισημάνουμε τον κώδικα που προσθέσαμε:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Μεταβιβάστε το πλήρες `Tool.JsonSchema` στο `ConvertFrom`, συμπεριλαμβανομένων των `type`, `properties`και των `required`. Η μεταβίβαση μόνο του `properties` χάνει τους περιορισμούς επικύρωσης. Το τοπικό πρότυπο μοντέλου επαληθεύει αυτό το πλήρες σχήμα.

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

Στον προηγούμενο κώδικα:

- Ορίσαμε ένα απλό `Bot` περιβάλλον εργασίας για αλληλεπιδράσεις φυσικής γλώσσας
- Χρησιμοποιήσαμε το `AiServices` του LangChain4j για να συνδέσουμε αυτόματα το LLM με τον πάροχο εργαλείων MCP
- Το πλαίσιο χειρίζεται αυτόματα τη μετατροπή σχημάτων εργαλείων και τις κλήσεις συναρτήσεων στο παρασκήνιο
- Αυτή η προσέγγιση εξαλείφει τη μη αυτόματη μετατροπή εργαλείων — το LangChain4j αναλαμβάνει όλη την πολυπλοκότητα της μετατροπής εργαλείων MCP σε μορφή συμβατή με LLM

#### Rust

Για να μετατρέψουμε την απόκριση εργαλείου MCP σε μορφή που μπορεί να κατανοήσει το LLM, θα προσθέσουμε μια βοηθητική συνάρτηση που μορφοποιεί την καταχώριση εργαλείων. Προσθέστε τον ακόλουθο κώδικα στο `main.rs` αρχείο σας, κάτω από τη συνάρτηση `main` . Θα καλείται κατά την υποβολή αιτημάτων στο LLM:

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

Ωραία, δεν έχουμε ακόμη ρυθμίσει τον χειρισμό αιτημάτων χρηστών, οπότε ας ασχοληθούμε με αυτό στη συνέχεια.

### -4- Χειρισμός αιτήματος μηνύματος χρήστη

Σε αυτό το τμήμα του κώδικα, θα χειριστούμε αιτήματα χρηστών.

#### TypeScript

Η [λύση TypeScript](./solution/typescript/README.md) επικυρώνει και ζητά
έγκριση για ορίσματα που παρέχονται από το μοντέλο. Το παρακάτω εκπαιδευτικό απόσπασμα
καλεί αυτόματα εργαλεία· μην το χρησιμοποιείτε με εργαλεία που προκαλούν παρενέργειες. Εκτελέστε το
`npm test` για ένα τοπικό πρότυπο μοντέλου· οι ζωντανές κλήσεις Azure OpenAI απαιτούν
διαπιστευτήρια και δεν καλύπτονται από αυτή τη δοκιμή.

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

1. Ας προσθέσουμε ορισμένες εισαγωγές που απαιτούνται για την κλήση ενός LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Στη συνέχεια, ας προσθέσουμε τη συνάρτηση που θα καλεί το LLM. Αυτό το εκπαιδευτικό απόσπασμα
    εκτελεί κλήσεις αυτόματα· η
    [λύση Python](./solution/python/README.md) απαιτεί έγκριση.
    Αυτό το παράδειγμα χρησιμοποιεί το
    ενεργό `gpt-5.1` μοντέλο. Ελέγξτε το
    [χρονοδιάγραμμα απόσυρσης μοντέλων του Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    κατά την επιλογή μοντέλου για την εφαρμογή σας.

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

    Στον προηγούμενο κώδικα:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Τελικό βήμα, ας ενημερώσουμε τον κύριο κώδικά μας:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Ωραία, αυτό ήταν το τελικό βήμα· στον παραπάνω κώδικα:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Τα ακόλουθα εκπαιδευτικά αποσπάσματα εκτελούν τα προτεινόμενα εργαλεία χωρίς έγκριση.
Χρησιμοποιήστε τη [λύση .NET](./solution/dotnet/README.md) για να εξετάσετε και να εγκρίνετε
το όνομα του εργαλείου και τα ορίσματα πριν από την εκτέλεση.

1. Ας δούμε λίγο κώδικα για την υποβολή ενός αιτήματος προτροπής σε LLM:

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

    Στον προηγούμενο κώδικα:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Ένα τελευταίο βήμα: ας δούμε αν το LLM θεωρεί ότι πρέπει να καλέσουμε μια συνάρτηση:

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

    Στον προηγούμενο κώδικα:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Ο πλήρης κώδικας είναι ο εξής:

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

Στον προηγούμενο κώδικα:

- Χρησιμοποιήσαμε απλές προτροπές φυσικής γλώσσας για να αλληλεπιδράσουμε με τα εργαλεία του διακομιστή MCP
- Το πλαίσιο LangChain4j χειρίζεται αυτόματα:
  - Τη μετατροπή των προτροπών χρηστών σε κλήσεις εργαλείων, όταν χρειάζεται
  - Την κλήση των κατάλληλων εργαλείων MCP με βάση την απόφαση του LLM
  - Τη διαχείριση της ροής της συνομιλίας μεταξύ του LLM και του διακομιστή MCP
- Η `bot.chat()` μέθοδος επιστρέφει απαντήσεις σε φυσική γλώσσα, οι οποίες ενδέχεται να περιλαμβάνουν αποτελέσματα από εκτελέσεις εργαλείων MCP
- Αυτή η προσέγγιση προσφέρει μια απρόσκοπτη εμπειρία χρήσης, καθώς οι χρήστες δεν χρειάζεται να γνωρίζουν την υποκείμενη υλοποίηση MCP

Για τον πλήρη κώδικα του πελάτη, συμπεριλαμβανομένης της `Bot` διεπαφής, ανατρέξτε στον
[οδηγό λύσης Java](./solution/java/README.md).

#### Rust

Εδώ γίνεται το μεγαλύτερο μέρος της δουλειάς. Θα καλέσουμε το LLM με την αρχική προτροπή του χρήστη και, στη συνέχεια, θα επεξεργαστούμε την απάντηση για να δούμε αν χρειάζεται να κληθούν εργαλεία. Αν ναι, θα καλέσουμε αυτά τα εργαλεία και θα συνεχίσουμε τη συνομιλία με το LLM μέχρι να μην απαιτούνται άλλες κλήσεις εργαλείων και να έχουμε μια τελική απάντηση.

Το ακόλουθο εκπαιδευτικό απόσπασμα εκτελεί τα προτεινόμενα εργαλεία χωρίς έγκριση.
Χρησιμοποιήστε τη [λύση Rust](./solution/rust/README.md) για να εξετάσετε και να εγκρίνετε
το όνομα του εργαλείου και τα ορίσματα πριν από την εκτέλεση.

Θα κάνουμε πολλαπλές κλήσεις στο LLM, οπότε ας ορίσουμε μια συνάρτηση που θα χειρίζεται την κλήση του LLM. Προσθέστε την ακόλουθη συνάρτηση στο τέλος του αρχείου `main.rs` σας:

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

Αυτή η συνάρτηση δέχεται τον πελάτη LLM, μια λίστα μηνυμάτων (που περιλαμβάνει την προτροπή του χρήστη), τα εργαλεία από τον διακομιστή MCP και στέλνει ένα αίτημα στο LLM, επιστρέφοντας την απάντηση.

Η απάντηση από το LLM θα περιέχει έναν πίνακα από `choices`. Θα χρειαστεί να επεξεργαστούμε το αποτέλεσμα για να δούμε αν υπάρχουν `tool_calls` κλήσεις. Αυτό μας ενημερώνει ότι το LLM ζητά να κληθεί ένα συγκεκριμένο εργαλείο με ορίσματα. Προσθέστε τον ακόλουθο κώδικα στο τέλος του αρχείου `main.rs` σας για να ορίσετε μια συνάρτηση που θα χειρίζεται την απάντηση του LLM:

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

Αν `tool_calls` υπάρχουν, εξάγει τις πληροφορίες του εργαλείου, καλεί τον διακομιστή MCP με το αίτημα προς το εργαλείο και προσθέτει τα αποτελέσματα στα μηνύματα της συνομιλίας. Στη συνέχεια συνεχίζει τη συνομιλία με το LLM και ενημερώνει τα μηνύματα με την απάντηση του βοηθού και τα αποτελέσματα της κλήσης του εργαλείου.

Για να εξαγάγουμε τις πληροφορίες κλήσης εργαλείου που επιστρέφει το LLM για κλήσεις MCP, θα προσθέσουμε μια ακόμη βοηθητική συνάρτηση που θα εξάγει όλα όσα χρειάζονται για την κλήση. Προσθέστε τον ακόλουθο κώδικα στο τέλος του αρχείου `main.rs` σας:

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

Τώρα που έχουμε όλα τα απαραίτητα μέρη, μπορούμε να χειριστούμε την αρχική προτροπή του χρήστη και να καλέσουμε το LLM. Ενημερώστε τη συνάρτηση `main` σας ώστε να περιλαμβάνει τον ακόλουθο κώδικα:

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

Αυτό θα υποβάλει ερώτημα στο LLM με την αρχική προτροπή του χρήστη, ζητώντας το άθροισμα δύο αριθμών, και θα επεξεργαστεί την απάντηση ώστε να χειριστεί δυναμικά τις κλήσεις εργαλείων.

Τα καταφέρατε!

## Εργασία

Πάρτε τον κώδικα από την άσκηση και επεκτείνετε τον διακομιστή προσθέτοντας μερικά ακόμη εργαλεία. Στη συνέχεια δημιουργήστε έναν πελάτη με ένα LLM, όπως στην άσκηση, και δοκιμάστε τον με διαφορετικές προτροπές για να βεβαιωθείτε ότι καλούνται δυναμικά όλα τα εργαλεία του διακομιστή σας. Με αυτήν την προσέγγιση για τη δημιουργία ενός πελάτη, οι τελικοί χρήστες θα έχουν εξαιρετική εμπειρία, καθώς θα μπορούν να χρησιμοποιούν προτροπές αντί για συγκεκριμένες εντολές πελάτη και δεν θα χρειάζεται να γνωρίζουν ότι καλείται κάποιος διακομιστής MCP.

## Λύση

[Λύση](./solution/README.md)

## Βασικά συμπεράσματα

- Η προσθήκη ενός LLM στον πελάτη σας προσφέρει στους χρήστες έναν καλύτερο τρόπο αλληλεπίδρασης με τους διακομιστές MCP.
- Πρέπει να μετατρέψετε την απάντηση του διακομιστή MCP σε κάτι που μπορεί να κατανοήσει το LLM.

## Έλεγχος κατανόησης

Εκτελεί το μοντέλο απευθείας το εργαλείο MCP; Όχι. Ο πελάτης λαμβάνει την επιλογή εργαλείου του
μοντέλου και καλεί τον διακομιστή. Ορισμένοι πελάτες επιστρέφουν το αποτέλεσμα στο
μοντέλο· τα παραδείγματα TypeScript και .NET το εμφανίζουν αντί γι' αυτό.

## Παραδείγματα

- [Αριθμομηχανή Java](../samples/java/calculator/README.md)
- [Αριθμομηχανή .NET](../../../../03-GettingStarted/samples/csharp)
- [Αριθμομηχανή JavaScript](../samples/javascript/README.md)
- [Αριθμομηχανή TypeScript](../samples/typescript/README.md)
- [Αριθμομηχανή Python](../../../../03-GettingStarted/samples/python)
- [Αριθμομηχανή Rust](../../../../03-GettingStarted/samples/rust)

## Πρόσθετοι πόροι

## Επόμενα βήματα

- Επόμενο: [Χρήση διακομιστή μέσω του Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
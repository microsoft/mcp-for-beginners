# Δημιουργία πελάτη

Αυτό το μάθημα αφορά [την προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Αρχάριοι. **Εκτιμώμενη διάρκεια:** 45–90 λεπτά, χωρίς να υπολογίζεται η εγκατάσταση.
**Προαπαιτούμενο:** [Ο πρώτος σας διακομιστής](../01-first-server/README.md).

**Διαδρομή:** [Προηγούμενο: Πρώτος διακομιστής](../01-first-server/README.md) |
[Επόμενο: Πελάτης με LLM](../03-llm-client/README.md).

Οι πελάτες είναι προσαρμοσμένες εφαρμογές ή σκριπτ που επικοινωνούν απευθείας με έναν διακομιστή MCP για να ζητήσουν πόρους, εργαλεία και προτροπές. Σε αντίθεση με τη χρήση του εργαλείου επιθεώρησης, το οποίο παρέχει γραφικό περιβάλλον για αλληλεπίδραση με τον διακομιστή, η δημιουργία του δικού σας πελάτη επιτρέπει προγραμματιστικές και αυτοματοποιημένες αλληλεπιδράσεις. Έτσι, οι προγραμματιστές μπορούν να ενσωματώνουν δυνατότητες MCP στις δικές τους ροές εργασίας, να αυτοματοποιούν εργασίες και να δημιουργούν προσαρμοσμένες λύσεις που ανταποκρίνονται σε συγκεκριμένες ανάγκες.

## Επισκόπηση

Αυτό το μάθημα παρουσιάζει την έννοια των πελατών στο οικοσύστημα του Πρωτοκόλλου Περιβάλλοντος Μοντέλου (MCP) . Θα μάθετε πώς να γράψετε τον δικό σας πελάτη και να τον συνδέσετε με έναν διακομιστή MCP.

## Μαθησιακοί στόχοι

Στο τέλος αυτού του μαθήματος, θα μπορείτε να:

- Κατανοείτε τι μπορεί να κάνει ένας πελάτης.
- Γράφετε τον δικό σας πελάτη.
- Συνδέετε και να δοκιμάζετε τον πελάτη με έναν διακομιστή MCP, για να βεβαιωθείτε ότι ο διακομιστής λειτουργεί όπως αναμένεται.

## Τι χρειάζεται για τη δημιουργία ενός πελάτη;

Για να γράψετε έναν πελάτη, θα πρέπει να κάνετε τα εξής:

- **Εισαγωγή των κατάλληλων βιβλιοθηκών**. Θα χρησιμοποιήσετε την ίδια βιβλιοθήκη όπως και πριν, αλλά διαφορετικές δομές.
- **Δημιουργία στιγμιοτύπου πελάτη**. Αυτό περιλαμβάνει τη δημιουργία ενός στιγμιοτύπου πελάτη και τη σύνδεσή του με την επιλεγμένη μέθοδο μεταφοράς.
- **Επιλογή των πόρων προς καταχώριση**. Ο διακομιστής MCP διαθέτει πόρους, εργαλεία και προτροπές· εσείς πρέπει να αποφασίσετε ποια θα καταχωρίσετε.
- **Ενσωμάτωση του πελάτη σε μια εφαρμογή-οικοδεσπότη**. Αφού μάθετε τις δυνατότητες του διακομιστή, πρέπει να τις ενσωματώσετε στην εφαρμογή-οικοδεσπότη σας, ώστε όταν ένας χρήστης πληκτρολογεί μια προτροπή ή άλλη εντολή, να ενεργοποιείται η αντίστοιχη λειτουργία του διακομιστή.

Τώρα που έχουμε κατανοήσει σε γενικές γραμμές τι πρόκειται να κάνουμε, ας δούμε στη συνέχεια ένα παράδειγμα.

### Ποιο αίτημα έρχεται πρώτο;

Στο `2026-07-28` δεν υπάρχει `initialize` χειραψία ούτε υποχρεωτική πρώτη κλήση.
Κάθε αίτημα περιλαμβάνει την έκδοση του πρωτοκόλλου και τις δυνατότητες του πελάτη στο `_meta`,
οπότε και τα δύο παρακάτω είναι έγκυρα ως πρώτα αιτήματα:

| Πρώτο αίτημα | Πότε το επιλέγει ένας πελάτης | Τι επιστρέφει ο διακομιστής |
| --- | --- | --- |
| `server/discover` | Θέλει να μάθει τις υποστηριζόμενες εκδόσεις και τις δυνατότητες του διακομιστή πριν κάνει οτιδήποτε άλλο. | `supportedVersions`, τις δυνατότητες και τις πληροφορίες του διακομιστή. |
| `tools/list` (ή οποιοδήποτε άλλο συνηθισμένο αίτημα) | Γνωρίζει ήδη την έκδοση που θέλει. | Το συνηθισμένο αποτέλεσμα ή `-32022` με τις υποστηριζόμενες εκδόσεις, αν η έκδοση είναι λανθασμένη. |

Οι διακομιστές ΠΡΕΠΕΙ να υλοποιούν το `server/discover`· οι πελάτες ΜΠΟΡΟΥΝ να το καλούν. Αρκετά από τα
παραδείγματα παρακάτω κάνουν πρώτα ανακάλυψη· αυτό είναι επιλογή των συγκεκριμένων πελατών, όχι
κανόνας του πρωτοκόλλου. Το βήμα `first-request-without-discovery` του
[απομαγνητοφωνημένου ίχνους 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) αποδεικνύει ότι
η αντίστροφη σειρά λειτουργεί και με πραγματικό διακομιστή.

Για προαιρετική εξάσκηση με τοπικό κώδικα και δικαιώματα διεργασιών, δοκιμάστε την
[άσκηση αναζήτησης κώδικα με stdio στην Python](./solution/python/code-lookup/README.md).
Χρησιμοποιεί ένα προσωρινό αποθετήριο και δεν απαιτεί μοντέλο ή λογαριασμό cloud.

### Ένα παράδειγμα πελάτη

Ας δούμε αυτό το παράδειγμα πελάτη:

### TypeScript

Αυτός ο ολοκληρωμένος πελάτης εκτελείται από το `solution/typescript` μετά το `npm ci` και το `npm run build`:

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

του συμπεριλαμβανόμενου πελάτη `for...in` εμφανίζει ευρετήρια πόρων, όχι ονόματα
πόρων. Δεν εμφανίζει ευρετήρια πόρων όταν ο διακομιστής δεν καταχωρίζει συγκεκριμένους
πόρους· τα πρότυπα καταχωρίζονται ξεχωριστά.

## Άσκηση: Δημιουργία πελάτη

Όπως αναφέρθηκε παραπάνω, ας αφιερώσουμε χρόνο για να εξηγήσουμε τον κώδικα και, φυσικά, μπορείτε να γράφετε κώδικα παράλληλα, αν θέλετε.
Επιλέξτε μία γλώσσα. Τα παρακάτω αποσπάσματα κώδικα βασίζονται το ένα στο άλλο· για την Python,
τοποθετήστε τα αποσπάσματα καταχώρισης και κλήσης μέσα στο συνδεδεμένο μπλοκ `async with`
πριν από την έξοδό του. Οι συνδεδεμένες λύσεις παρέχουν ολοκληρωμένα αρχεία.

### -1- Εισαγωγή βιβλιοθηκών

Εισαγάγετε τις βιβλιοθήκες πελάτη και μεταφοράς. Με το **stdio**, ένας πελάτης εκκινεί έναν
τοπικό διακομιστή και ανταλλάσσει μηνύματα μέσω της τυπικής εισόδου και εξόδου του.
Για διακομιστή που φιλοξενείται ξεχωριστά, δείτε το
[Streamable HTTP](../06-http-streaming/README.md). Η παλαιότερη μεταφορά HTTP+SSE
έχει καταργηθεί· μην τη χρησιμοποιείτε σε νέες υλοποιήσεις.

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

Για την Java, θα δημιουργήσετε έναν πελάτη που συνδέεται με τον διακομιστή MCP από την προηγούμενη άσκηση. Χρησιμοποιώντας την ίδια δομή έργου Java Spring Boot από το [Ξεκινώντας με τον διακομιστή MCP](../../../../03-GettingStarted/01-first-server/solution/java), δημιουργήστε μια νέα κλάση Java με όνομα `SDKClient` στον φάκελο `src/main/java/com/microsoft/mcp/sample/client/` και προσθέστε τις παρακάτω εισαγωγές:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Θα χρειαστεί να προσθέσετε τις ακόλουθες εξαρτήσεις στο αρχείο `Cargo.toml` .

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

Στη συνέχεια, μπορείτε να εισαγάγετε τις απαραίτητες βιβλιοθήκες στον κώδικα του πελάτη σας.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Ας προχωρήσουμε στη δημιουργία στιγμιοτύπου.

### -2- Δημιουργία στιγμιοτύπων πελάτη και μεταφοράς

Θα χρειαστεί να δημιουργήσουμε ένα στιγμιότυπο της μεταφοράς και ένα του πελάτη:

#### TypeScript

Καθορίστε ρητά την έκδοση. `connect()` εκτελεί `server/discover`· ένας διακομιστής που δεν προσφέρει αυτήν την έκδοση αποτυγχάνει αντί να υποβαθμίσει σιωπηρά την έκδοση.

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

Σε αυτό το παράδειγμα, το `StdioServerParameters` προσδιορίζει τη διεργασία του διακομιστή.
`main` συνδέει τον πελάτη, στέλνει ένα αίτημα ανακάλυψης, επικυρώνει την απόκριση
και υιοθετεί τις δυνατότητες που ανακοινώνει ο διακομιστής. Το σημείο εισόδου εκτελείται `main`
με το `asyncio.run`.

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

Στον προηγούμενο κώδικα έχουμε:

- Εισαγάγει τις απαραίτητες βιβλιοθήκες.
- Δημιουργήσει μια μεταφορά stdio και έναν πελάτη `mcpClient`. Θα χρησιμοποιήσουμε τον τελευταίο για να καταχωρίζουμε και να καλούμε λειτουργίες στον διακομιστή MCP.

Το όρισμα δείχνει σε ένα μεταγλωττισμένο DLL διακομιστή. Δημιουργήστε το παρακείμενο έργο
[διακομιστή](./solution/server/README.md) πριν εκτελέσετε αυτόν τον πελάτη.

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

Στον προηγούμενο κώδικα έχουμε:

- Δημιουργήσει μια μέθοδο main που ρυθμίζει μια μεταφορά Streamable HTTP προς το `http://localhost:8080`· επικοινωνεί με το προεπιλεγμένο τελικό σημείο MCP του διακομιστή, `/mcp`.
- Δημιουργήσει μια κλάση πελάτη που δέχεται τη μεταφορά ως παράμετρο κατασκευαστή.
- Δημιουργήσει έναν σύγχρονο πελάτη από το `io.modelcontextprotocol.modern` πακέτο του επίσημου SDK και ανακαλύψει `2026-07-28`.
- Χρησιμοποιήσει το `HttpClientMcpTransport` για Streamable HTTP ανά αίτημα, χωρίς παλαιού τύπου αρχικοποίηση ή συνεδρίες πρωτοκόλλου.

#### Rust

Ο συμπεριλαμβανόμενος πελάτης Rust εκκινεί τον διακομιστή από το `03-GettingStarted/01-first-server/solution/rust`. Χρησιμοποιεί ανακάλυψη με το `2026-07-28` ως τη μοναδική προτιμώμενη έκδοσή του.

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

### -3- Καταχώριση των δυνατοτήτων του διακομιστή

Τώρα έχουμε έναν πελάτη που μπορεί να συνδεθεί, αν εκτελεστεί το πρόγραμμα. Ωστόσο, δεν καταχωρίζει τις δυνατότητές του, οπότε ας το κάνουμε στη συνέχεια:

#### TypeScript

Εξετάστε τις δυνατότητες που ανακοινώνει ο διακομιστής:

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

Εδώ καταχωρίζουμε τους διαθέσιμους πόρους, `list_resources()` και τα εργαλεία, `list_tools` και τα εμφανίζουμε.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Παραπάνω βλέπουμε ένα παράδειγμα καταχώρισης των εργαλείων του διακομιστή. Στη συνέχεια, εμφανίζουμε το όνομα κάθε εργαλείου.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Στον προηγούμενο κώδικα έχουμε:

- Καλέσει το `client.tools().list()` για να λάβουμε τα εργαλεία του διακομιστή.
- Λάβει ένα `ListToolsResult` που περιέχει πληροφορίες για όλα τα εργαλεία, όπως τα ονόματα, τις περιγραφές και τα σχήματα εισόδου τους.

Το πρωτόκολλο δεν ορίζει πλέον το `ping`. Όταν χρειάζεται να ελέγξετε την υποστήριξη εκδόσεων ή τις δυνατότητες, καλέστε το `server/discover`.

Ωραία, τώρα έχουμε καταγράψει όλες τις δυνατότητες. Το ερώτημα είναι: πότε τις χρησιμοποιούμε; Αυτός ο πελάτης είναι αρκετά απλός, με την έννοια ότι θα πρέπει να καλούμε ρητά τις λειτουργίες όταν τις χρειαζόμαστε. Στο επόμενο κεφάλαιο θα δημιουργήσουμε έναν πιο προηγμένο πελάτη που έχει πρόσβαση στο δικό του μεγάλο γλωσσικό μοντέλο, LLM. Προς το παρόν, ας δούμε πώς μπορούμε να καλέσουμε τις λειτουργίες του διακομιστή:

#### Rust

Στη `main` συνάρτηση, αφού συνδέσετε τον πελάτη, διαβάστε τις πληροφορίες του διακομιστή και καταχωρίστε ορισμένες από τις δυνατότητές του. Δεν υπάρχει `initialize` χειραψία· κάθε αίτημα περιέχει τα δικά του μεταδεδομένα πρωτοκόλλου.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Κλήση λειτουργιών

Για να καλέσουμε τις λειτουργίες, πρέπει να βεβαιωθούμε ότι καθορίζουμε τα σωστά ορίσματα και, σε ορισμένες περιπτώσεις, το όνομα αυτού που προσπαθούμε να καλέσουμε.

#### TypeScript

Διαβάστε τον χαιρετισμό, λάβετε την προτροπή αξιολόγησης και καλέστε την πρόσθεση:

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

Στον προηγούμενο κώδικα έχουμε:

- Καλέσει έναν πόρο με όνομα `greeting` χρησιμοποιώντας το `read_resource`.
- Καλέσει ένα εργαλείο με όνομα `add` χρησιμοποιώντας το `call_tool`.

#### .NET

1. Ας προσθέσουμε κώδικα για να καλέσουμε ένα εργαλείο:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Για να εμφανίσετε το αποτέλεσμα, ακολουθεί κώδικας για τον χειρισμό του:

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

Στον προηγούμενο κώδικα έχουμε:

- Καλέσει εργαλεία αριθμομηχανής χρησιμοποιώντας το σύγχρονο `client.tool(...).arguments(...).call()` builder του SDK.
- Κάθε κλήση εργαλείου καθορίζει το όνομα του εργαλείου και έναν `Map` χάρτη ορισμάτων
- που απαιτούνται από το συγκεκριμένο εργαλείο. (όπως «a», «b» για μαθηματικές πράξεις).
- Τα αποτελέσματα επιστρέφονται ως αντικείμενα `CallToolResult` που περιέχουν την απόκριση του διακομιστή.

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

### -5- Εκτέλεση του πελάτη

Για να εκτελέσετε τον πελάτη, πληκτρολογήστε την ακόλουθη εντολή στο τερματικό:

#### TypeScript

Από το `solution/typescript`, εκτελέστε:

```sh
npm ci
npm run build
npm run client
```

Ο πελάτης εκκινεί τον παρακείμενο διακομιστή `build/index.js` · δεν χρειάζεται ξεχωριστό τερματικό για τον διακομιστή.

#### Python

Από το `solution/python`, ακολουθήστε τις
[οδηγίες εγκατάστασης](./solution/python/README.md), και έπειτα εκτελέστε:

```sh
python client.py
```

#### .NET

Δημιουργήστε το παρακείμενο έργο [διακομιστή](./solution/server/README.md), και έπειτα εκτελέστε
τον πελάτη από το `solution/dotnet`:

```sh
dotnet run
```

#### Java

Πρώτα, βεβαιωθείτε ότι ο διακομιστής MCP εκτελείται στο `http://localhost:8080`. Στη συνέχεια, εκτελέστε τον πελάτη:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Εναλλακτικά, μπορείτε να εκτελέσετε ολόκληρο το έργο πελάτη που παρέχεται στον φάκελο της λύσης `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Από το `solution/rust`, ακολουθήστε τον
[οδηγό εγκατάστασης Rust](./solution/rust/README.md), και έπειτα εκτελέστε:

```bash
cargo fmt
cargo run
```

## Εργασία

Σε αυτήν την εργασία, θα αξιοποιήσετε όσα μάθατε για τη δημιουργία πελάτη, δημιουργώντας όμως έναν δικό σας πελάτη.

Ακολουθεί ένας διακομιστής που μπορείτε να καλέσετε μέσω του κώδικα πελάτη σας. Δείτε αν μπορείτε να προσθέσετε περισσότερες λειτουργίες στον διακομιστή, ώστε να γίνει πιο ενδιαφέρων.

### TypeScript

Χρησιμοποιήστε αυτόν τον τρέχοντα διακομιστή για την εργασία. Προσθέστε ένα ακόμη εργαλείο και, στη συνέχεια, επεκτείνετε τον πελάτη με καθορισμένη έκδοση ώστε να το καλεί:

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

Δείτε τα επίσημα παραδείγματα για την προσθήκη [προτροπών](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) και [πόρων](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Επίσης, δείτε αυτόν τον σύνδεσμο για το πώς να καλέσετε [προτροπές και πόρους](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Στην [προηγούμενη ενότητα](../../../../03-GettingStarted/01-first-server), μάθατε πώς να δημιουργήσετε έναν απλό διακομιστή MCP με Rust. Μπορείτε να συνεχίσετε να τον αναπτύσσετε ή να δείτε αυτόν τον σύνδεσμο για περισσότερα παραδείγματα διακομιστών MCP βασισμένων στη Rust: [Παραδείγματα διακομιστών MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Λύση

Ο φάκελος **λύσεων** περιέχει πελάτες ειδικούς για κάθε γλώσσα. Ορισμένοι εκκινούν έναν τοπικό
διακομιστή, ενώ ο πελάτης Java συνδέεται με έναν διακομιστή που εκτελείται ξεχωριστά.
Οι δυνατότητες και η ρύθμιση διαφέρουν· ακολουθήστε το README για τη γλώσσα σας.

### 📁 Δομή λύσεων

Επιλέξτε μια γλώσσα στο [ευρετήριο λύσεων](./solution/README.md). Κάθε λύση διαθέτει
τα δικά της αρχεία έργου και οδηγό εγκατάστασης. Ο `solution/server` κατάλογος
περιέχει έναν επιπλέον διακομιστή .NET.

### 🚀 Τι περιλαμβάνει κάθε λύση

Κάθε λύση ειδική για μια γλώσσα περιλαμβάνει ένα έργο ή σκριπτ και ένα README
με οδηγίες εγκατάστασης και εκτέλεσης.

### 📖 Χρήση των λύσεων

Ακολουθήστε το README της επιλεγμένης γλώσσας για να εγκαταστήσετε τις εξαρτήσεις και να δημιουργήσετε και να εκτελέσετε
τον πελάτη. **Παράδειγμα εξόδου TypeScript** περιλαμβάνει ένα αντικείμενο προτροπής και έναν χαιρετισμό
ένα πρότυπο, το κείμενο ενός πόρου και ένα αποτέλεσμα εργαλείου. Για παράδειγμα:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Για πλήρη τεκμηρίωση και αναλυτικές οδηγίες, δείτε: **[📖 Τεκμηρίωση λύσης](./solution/README.md)**

## 🎯 Πλήρη παραδείγματα

Αυτά τα αυτόνομα παραδείγματα παρουσιάζουν διαφορετικές λειτουργίες πελατών. Δεν
υλοποιούν όλα τις ίδιες δυνατότητες ούτε χρησιμοποιούν την ίδια μεταφορά.

### Διαθέσιμα πλήρη παραδείγματα

| Γλώσσα | Αρχείο | Περιγραφή |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Πελάτης Java που χρησιμοποιεί Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Πλήρης πελάτης C# που χρησιμοποιεί τη μεταφορά stdio με αυτόματη εκκίνηση διακομιστή |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Πελάτης TypeScript που παρουσιάζει εργαλεία, έναν πόρο και ένα prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Ασύγχρονος πελάτης Python που ακολουθεί τους δείκτες σελιδοποίησης για να παραθέσει όλα τα διαθέσιμα εργαλεία |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Σύγχρονος πελάτης Rust που χρησιμοποιεί το Tokio για ασύγχρονες λειτουργίες |

**Τι το αντικατέστησε:** Η διπλότυπη καταχώριση Rust αφαιρέθηκε, επειδή χρησιμοποιούσε
τον παλιό κύκλο ζωής και μια ανύπαρκτη διαδρομή για τον συνοδευτικό διακομιστή. Χρησιμοποιήστε τη λειτουργική
[λύση Rust](./solution/rust/README.md), η οποία επιλέγει σύγχρονη ανακάλυψη.
Δείτε το [αρχείο αλλαγών της 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
για το handshake που αφαιρέθηκε.

### Ξεκινώντας με τα πλήρη παραδείγματα

1. **Επιλέξτε τη γλώσσα που προτιμάτε** από τον παραπάνω πίνακα
2. **Εξετάστε το πλήρες αρχείο παραδείγματος** για να κατανοήσετε ολόκληρη την υλοποίηση
3. **Εκτελέστε το παράδειγμα** χρησιμοποιώντας [`complete_examples.md`](./complete_examples.md)
   ή τον οδηγό λύσης Rust
4. **Τροποποιήστε και επεκτείνετε** το παράδειγμα για τη δική σας περίπτωση χρήσης

Για λεπτομερή τεκμηρίωση σχετικά με την εκτέλεση και την προσαρμογή αυτών των παραδειγμάτων, δείτε: **[📖 Τεκμηρίωση πλήρων παραδειγμάτων](./complete_examples.md)**

### 💡 Λύση έναντι πλήρων παραδειγμάτων

| **Φάκελος λύσης** | **Πλήρη παραδείγματα** |
|--------------------|--------------------- |
| Πλήρης δομή έργου με αρχεία κατασκευής | Υλοποιήσεις σε ένα μόνο αρχείο |
| Έτοιμα για εκτέλεση με τις εξαρτήσεις τους | Εστιασμένα παραδείγματα κώδικα |
| Έργο ειδικό για κάθε γλώσσα | Εκπαιδευτικό υλικό αναφοράς |
| Εργαλεία ειδικά για κάθε γλώσσα | Σύγκριση μεταξύ γλωσσών |

Και οι δύο προσεγγίσεις είναι χρήσιμες — χρησιμοποιήστε τον **φάκελο λύσης** για πλήρη έργα και τα **πλήρη παραδείγματα** για μάθηση και αναφορά.

## Βασικά σημεία

Τα βασικά σημεία αυτού του κεφαλαίου σχετικά με τους πελάτες είναι τα εξής:

- Μπορούν να χρησιμοποιηθούν τόσο για την ανακάλυψη όσο και για την κλήση δυνατοτήτων στον διακομιστή.
- Μπορούν να εκκινήσουν έναν διακομιστή ενώ εκκινούνται οι ίδιοι (όπως σε αυτό το κεφάλαιο) αλλά οι πελάτες μπορούν επίσης να συνδεθούν σε διακομιστές που ήδη εκτελούνται.
- Είναι ένας εξαιρετικός τρόπος για να δοκιμάσετε τις δυνατότητες του διακομιστή, παράλληλα με εναλλακτικές όπως ο Inspector, όπως περιγράφηκε στο προηγούμενο κεφάλαιο.

## Έλεγχος κατανόησης

Γιατί να παραθέσετε τα εργαλεία πριν καλέσετε κάποιο; Η λίστα ενημερώνει τον πελάτη ποια εργαλεία είναι
διαθέσιμα και τι είσοδο αναμένει το καθένα.

## Πρόσθετοι πόροι

- [Δημιουργία πελατών στο MCP](https://modelcontextprotocol.io/quickstart/client)

## Δείγματα

- [Αριθμομηχανή Java](../samples/java/calculator/README.md)
- [Αριθμομηχανή .NET](../../../../03-GettingStarted/samples/csharp)
- [Αριθμομηχανή JavaScript](../samples/javascript/README.md)
- [Αριθμομηχανή TypeScript](../samples/typescript/README.md)
- [Αριθμομηχανή Python](../../../../03-GettingStarted/samples/python)
- [Αριθμομηχανή Rust](../../../../03-GettingStarted/samples/rust)

## Τι ακολουθεί

- Επόμενο: [Δημιουργία πελάτη με ένα LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
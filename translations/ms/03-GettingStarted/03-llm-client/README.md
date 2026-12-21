# Mencipta klien dengan LLM

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran perancangan:** 45–90 minit, tidak termasuk persediaan
dan penyediaan perkhidmatan. **Prasyarat:** [Mencipta klien](../02-client/README.md).
Sesetengah contoh memerlukan perkhidmatan model luaran dan kelayakan.

**Perjalanan:** [Sebelumnya: Mencipta klien](../02-client/README.md) |
[Seterusnya: VS Code](../04-vscode/README.md).

> [!NOTE]
> Contoh Java bersambung melalui Streamable HTTP pada
> `http://127.0.0.1:8080/mcp`. Pelayan kalkulator Java merundingkan MCP
> `2026-07-28` melalui penemuan moden tanpa sandaran legasi.

Setakat ini, anda telah mencipta pelayan dan klien yang memanggilnya secara terus. Dalam
pelajaran ini, anda menambahkan model bahasa besar (LLM) pada klien. Model ini boleh
mentafsir permintaan dalam bahasa semula jadi dan mencadangkan alat MCP; klien
kemudian menghantar panggilan alat itu kepada pelayan. Semak panggilan alat sebelum membenarkan
operasi yang mempunyai kesan sampingan. Penyelesaian Python, TypeScript, .NET, Java dan Rust
meminta kelulusan. Gunakan hanya alat yang dipercayai dan tidak memusnahkan untuk latihan ini.
Fragmen pengajaran di bawah tidak semuanya menyertakan pemeriksaan kelulusan ini; gunakan
penyelesaian lengkap yang dipautkan dan bukannya menyalin fragmen yang tidak dilindungi.
Gesaan, takrif alat dan, dalam sesetengah contoh, hasil alat dihantar kepada
penyedia model. Jangan gunakan data sensitif, dan semak terma serta kosnya.

## Gambaran keseluruhan

Ketahui cara klien menawarkan alat pelayan kepada model dan mengendalikan
panggilan alat yang dicadangkan.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Mencipta klien dengan LLM.
- Berinteraksi dengan pelayan MCP dengan lancar menggunakan LLM.
- Menyediakan pengalaman pengguna akhir yang lebih baik pada bahagian klien.

## Pendekatan

Beginilah cara klien akan berinteraksi dengan pelayan:

1. Sambung ke pelayan dan senaraikan alat serta skema inputnya.
1. Hantar permintaan pengguna dan takrif alat kepada model.
1. Jika model mencadangkan panggilan alat, hantar panggilan itu kepada pelayan.
1. Periksa hasil yang dikembalikan oleh pelayan.

## Latihan: Mencipta klien dengan LLM

Dalam latihan ini, kita akan mempelajari cara menambahkan LLM pada klien kita.
Pilih satu bahasa dan ikuti panduan penyelesaian yang dipautkan untuk kebergantungan,
arahan, tingkah laku yang dijangkakan dan penyelesaian masalah. Petikan kod menunjukkan
setiap langkah; semuanya bukan program kendiri.

### Konfigurasikan penyedia model anda

Contoh TypeScript, .NET dan Rust menggunakan Microsoft Foundry. Contoh
[Python](./solution/python/README.md) menggunakan penyedia yang serasi dengan OpenAI, manakala contoh Java di bawah menggunakan MiniMax. Konfigurasikan hanya
penyedia yang diperlukan oleh bahasa pilihan anda.
Bagi TypeScript, .NET atau Rust, cipta sumber Microsoft Foundry,

gunakan model aktif seperti
dan tetapkan pemboleh ubah persekitaran berikut: `gpt-5.1`, serta tetapkan pemboleh ubah persekitaran berikut:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Gunakan nama pelaksanaan dalam panggilan API. Nama itu mungkin berbeza daripada nama model
sebenar. Semak
[jadual persaraan model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
sebelum memilih model.

GitHub Models telah ditamatkan pada 30 Julai 2026.

### -1- Sambung ke pelayan

Mari kita cipta klien terlebih dahulu:

#### TypeScript

Gunakan [penyelesaian TypeScript yang boleh dijalankan](solution/typescript/README.md) dengan Node.js 26.14.0. Penyelesaian ini menggunakan `@modelcontextprotocol/client@2.4.0` dan menetapkan penemuan moden:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Gunakan [panduan penyelesaian Python](./solution/python/README.md) untuk memasang
kebergantungan, mengkonfigurasikan penyedia dan menjalankan klien lengkap.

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

Dalam kod sebelumnya, kita telah:

- Mengimport pustaka yang diperlukan untuk MCP
- Mencipta klien

#### .NET

Gunakan [panduan penyelesaian .NET](./solution/dotnet/README.md) untuk membina
pelayan dan klien sebelum menjalankan contoh.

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

Mulakan pelayan kalkulator seperti yang diterangkan dalam
[panduan penyelesaian Java](./solution/java/README.md).

Mula-mula, anda perlu menambahkan kebergantungan LangChain4j pada `pom.xml` fail anda. Tambahkan kebergantungan ini untuk mendayakan penyepaduan MCP dan API MiniMax yang serasi dengan OpenAI:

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

Tetapkan kunci API MiniMax anda dan, secara pilihan, titik akhir serta model.
Model lalai ialah `MiniMax-M3.1-Flash`; gunakan `MiniMax-M3` untuk model semasa yang lain. Nilai
legasi atau tersuai yang dinyatakan secara jelas akan dihantar `MINIMAX_MODEL_ID` tanpa perubahan; ketersediaannya bergantung pada titik akhir anda. Jika
tidak ditetapkan, `OPENAI_BASE_URL`
menyokong `MINIMAX_REGION` dan `global_en` Untuk memilih titik akhir mengikut rantau, tinggalkan `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Kemudian cipta kelas klien Java anda: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Dalam kod sebelumnya, kita telah:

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

Dalam kod sebelumnya, kita telah:

- **Menambahkan kebergantungan LangChain4j**: Diperlukan untuk penyepaduan MCP dan API MiniMax yang serasi dengan OpenAI
- **Mengimport pustaka LangChain4j**: Untuk penyepaduan MCP dan fungsi model sembang OpenAI
- **Mencipta `ChatModel`**: Dikonfigurasikan untuk menggunakan MiniMax dengan kunci API MiniMax, titik akhir dan ID model yang disokong
- **Menyediakan pengangkutan HTTP**: Sambung ke pelayan MCP di `http://127.0.0.1:8080/mcp` menggunakan Streamable HTTP.
- **Mencipta klien MCP**: Yang akan mengendalikan komunikasi dengan pelayan
- **Menggunakan sokongan MCP terbina dalam LangChain4j**: Yang memudahkan penyepaduan antara LLM dan pelayan MCP

#### Rust

Penyelesaian [Rust](./solution/rust/README.md) yang disertakan memulakan
[sampel Rust pelayan pertama](../01-first-server/solution/rust/README.md) sebagai
proses anak. Projeknya sudah mengandungi kebergantungan berikut:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Tiada pustaka Rust rasmi untuk OpenAI, namun `async-openai` crate ini ialah [pustaka yang diselenggarakan oleh komuniti](https://docs.rs/async-openai/latest/async_openai/) dan lazim digunakan.

Buka fail `src/main.rs` dan gantikan kandungannya dengan kod berikut:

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

Kod ini menyediakan aplikasi Rust yang bersambung ke pelayan MCP dan
pelaksanaan model Microsoft Foundry untuk interaksi LLM.

> [!IMPORTANT]
> Tetapkan `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, dan
> `AZURE_OPENAI_DEPLOYMENT` sebelum menjalankan aplikasi.

Bagus, seterusnya mari kita senaraikan keupayaan pada pelayan.

### -2- Senaraikan keupayaan pelayan

Sekarang kita akan bersambung ke pelayan dan meminta keupayaannya:

#### TypeScript

Dapatkan skema alat yang lengkap. Jangan hantar hanya `properties` kepada model:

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

Inilah yang kita tambahkan:

- Menyenaraikan sumber dan alat serta mencetaknya. Untuk alat, kita juga menyenaraikan `input_schema` (alat tersebut `inputSchema` dalam protokol MCP) yang akan kita gunakan kemudian.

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

Dalam kod sebelumnya, kita telah:

- Menyenaraikan alat yang tersedia pada Pelayan MCP
- Bagi setiap alat, menyenaraikan nama, perihalan dan skemanya. Skema tersebut akan kita gunakan sebentar lagi untuk memanggil alat.

#### Java

Fragmen pengajaran ini tidak meminta kelulusan. Penyelesaian
[Java](./solution/java/README.md) membalut penyedia untuk mewajibkan
kelulusan sebelum melaksanakan alat yang dicadangkan oleh model.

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

Dalam kod sebelumnya, kita telah:

- Mencipta `McpToolProvider` yang menemui dan mendaftarkan semua alat daripada pelayan MCP secara automatik
- Penyedia alat mengendalikan penukaran antara skema alat MCP dengan format alat LangChain4j secara dalaman
- Pendekatan ini mengabstrakkan proses penyenaraian dan penukaran alat secara manual

#### Rust

Pengambilan alat daripada pelayan MCP dilakukan menggunakan kaedah `list_tools` . Dalam fungsi `main` anda, selepas menyediakan klien MCP, tambahkan kod berikut:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Tukar keupayaan pelayan kepada alat LLM

Selepas menyenaraikan keupayaan pelayan, langkah seterusnya ialah menukarkannya kepada format yang difahami oleh LLM. Setelah berbuat demikian, kita boleh menyediakan keupayaan ini sebagai alat kepada LLM kita.

#### TypeScript

Hantar MCP yang lengkap `inputSchema` sebagai fungsi model `parameters`nya. Kekalkan `type`, `properties`, `required`serta sebarang kekangan bersarang tanpa perubahan:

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

1. Mula-mula, mari kita cipta fungsi penukar berikut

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

    Dalam fungsi di atas, `convert_to_llm_tools` kita mengambil respons alat MCP dan menukarkannya kepada format yang boleh difahami oleh LLM.

2. Seterusnya, mari kita kemas kini kod klien untuk menggunakan fungsi ini seperti berikut:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Di sini, kita menambahkan panggilan kepada `convert_to_llm_tool` untuk menukar respons alat MCP kepada sesuatu yang boleh kita suapkan kepada LLM kemudian.

#### .NET

1. Mari tambahkan kod untuk menukar respons alat MCP kepada sesuatu yang boleh difahami oleh LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Dalam kod sebelumnya, kita telah:

- Mencipta fungsi `ConvertFrom` yang menerima nama, perihalan dan skema input.
- Mencipta `ChatTool` OpenAI daripada skema JSON alat MCP.

2. Mari lihat cara mengemas kini sebahagian kod sedia ada untuk memanfaatkan fungsi di atas:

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

Dalam kod sebelumnya, kita telah:

- Mengemas kini fungsi untuk menukar respons alat MCP kepada alat LLM. Mari kita teliti kod yang ditambahkan:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Hantar yang lengkap `Tool.JsonSchema` kepada `ConvertFrom`, termasuk `type`, `properties`dan `required`. Menghantar hanya `properties` akan menyebabkan kekangan pengesahan hilang. Lekapan model setempat mengesahkan skema lengkap ini.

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

Dalam kod sebelumnya, kita telah:

- Mentakrifkan `Bot` antara muka ringkas untuk interaksi bahasa semula jadi
- Menggunakan `AiServices` LangChain4j untuk mengikat LLM dengan penyedia alat MCP secara automatik
- Rangka kerja ini mengendalikan penukaran skema alat dan panggilan fungsi secara automatik di sebalik tabir
- Pendekatan ini menghapuskan penukaran alat secara manual — LangChain4j mengendalikan semua kerumitan menukar alat MCP kepada format yang serasi dengan LLM

#### Rust

Untuk menukar respons alat MCP kepada format yang boleh difahami oleh LLM, kita akan menambahkan fungsi pembantu yang memformatkan penyenaraian alat. Tambahkan kod berikut pada fail `main.rs` anda di bawah fungsi `main` . Fungsi ini akan dipanggil apabila membuat permintaan kepada LLM:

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

Bagus, kita kini telah menyediakan semuanya untuk mengendalikan permintaan pengguna, jadi mari kita lakukan langkah itu seterusnya.

### -4- Kendalikan permintaan gesaan pengguna

Dalam bahagian kod ini, kita akan mengendalikan permintaan pengguna.

#### TypeScript

Penyelesaian [TypeScript](./solution/typescript/README.md) mengesahkan dan meminta
kelulusan bagi argumen yang dibekalkan model. Fragmen pengajaran berikut
memanggil alat secara automatik; jangan gunakannya dengan alat yang mempunyai kesan sampingan. Jalankan
`npm test` untuk lekapan model setempat; panggilan Azure OpenAI langsung memerlukan
kelayakan dan tidak diliputi oleh ujian tersebut.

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

1. Mari tambahkan beberapa import yang diperlukan untuk memanggil LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Seterusnya, mari tambahkan fungsi yang akan memanggil LLM. Fragmen pengajaran ini
    melaksanakan panggilan secara automatik;
    [penyelesaian Python](./solution/python/README.md) sebaliknya memerlukan kelulusan.
    Contoh ini menggunakan model
    aktif `gpt-5.1` . Semak
    [jadual persaraan model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    semasa memilih model untuk aplikasi anda.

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

    Dalam kod sebelumnya, kita telah:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Langkah terakhir, mari kemas kini kod utama kita:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Itu sahaja, langkah terakhir. Dalam kod di atas, kita:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Fragmen pengajaran berikut melaksanakan alat yang dicadangkan tanpa kelulusan.
Gunakan [penyelesaian .NET](./solution/dotnet/README.md) untuk menyemak dan meluluskan
nama alat dan argumen sebelum pelaksanaan.

1. Mari lihat kod untuk membuat permintaan gesaan LLM:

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

    Dalam kod sebelumnya, kita telah:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Satu langkah terakhir, mari lihat sama ada LLM berpendapat kita patut memanggil fungsi:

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

    Dalam kod sebelumnya, kita telah:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Berikut ialah kod penuh:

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

Dalam kod sebelumnya, kita telah:

- Menggunakan gesaan bahasa semula jadi yang ringkas untuk berinteraksi dengan alat pelayan MCP
- Rangka kerja LangChain4j mengendalikan secara automatik:
  - Penukaran gesaan pengguna kepada panggilan alat apabila diperlukan
  - Pemanggilan alat MCP yang sesuai berdasarkan keputusan LLM
  - Pengurusan aliran perbualan antara LLM dengan pelayan MCP
- Kaedah `bot.chat()` memulangkan respons bahasa semula jadi yang mungkin mengandungi hasil daripada pelaksanaan alat MCP
- Pendekatan ini memberikan pengalaman pengguna yang lancar, tanpa perlu mengetahui pelaksanaan MCP yang mendasarinya

Untuk klien lengkap, termasuk `Bot` antara muka, lihat
[panduan penyelesaian Java](./solution/java/README.md).

#### Rust

Di sinilah kebanyakan kerja dilakukan. Kita akan memanggil LLM dengan gesaan pengguna awal, kemudian memproses respons untuk melihat sama ada terdapat sebarang alat yang perlu dipanggil. Jika ada, kita akan memanggil alat tersebut dan meneruskan perbualan dengan LLM sehingga tiada lagi panggilan alat diperlukan dan kita memperoleh respons akhir.

Fragmen pengajaran berikut melaksanakan alat yang dicadangkan tanpa kelulusan.
Gunakan [penyelesaian Rust](./solution/rust/README.md) untuk menyemak dan meluluskan
nama alat dan argumen sebelum pelaksanaan.

Kita akan membuat beberapa panggilan kepada LLM, jadi mari takrifkan fungsi untuk mengendalikan panggilan LLM. Tambahkan fungsi berikut pada `main.rs` fail anda:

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

Fungsi ini menerima klien LLM, senarai mesej (termasuk gesaan pengguna), serta alat daripada pelayan MCP, kemudian menghantar permintaan kepada LLM dan memulangkan responsnya.

Respons daripada LLM akan mengandungi tatasusunan `choices`. Kita perlu memproses hasilnya untuk melihat sama ada terdapat sebarang `tool_calls` yang hadir. Ini memberitahu kita bahawa LLM meminta alat tertentu dipanggil dengan argumen. Tambahkan kod berikut pada penghujung `main.rs` fail anda untuk mentakrifkan fungsi bagi mengendalikan respons LLM:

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

Jika `tool_calls` hadir, fungsi ini mengekstrak maklumat alat, memanggil pelayan MCP dengan permintaan alat tersebut dan menambahkan hasilnya pada mesej perbualan. Kemudian, fungsi ini meneruskan perbualan dengan LLM dan mengemas kini mesej dengan respons pembantu serta hasil panggilan alat.

Untuk mengekstrak maklumat panggilan alat yang dipulangkan oleh LLM bagi panggilan MCP, kita akan menambahkan satu lagi fungsi pembantu untuk mengekstrak semua yang diperlukan bagi membuat panggilan tersebut. Tambahkan kod berikut pada penghujung `main.rs` fail anda:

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

Setelah semua bahagian tersedia, kini kita boleh mengendalikan gesaan pengguna awal dan memanggil LLM. Kemas kini fungsi `main` anda supaya merangkumi kod berikut:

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

Kod ini akan membuat pertanyaan kepada LLM dengan gesaan pengguna awal yang meminta jumlah dua nombor, kemudian memproses respons untuk mengendalikan panggilan alat secara dinamik.

Bagus, anda berjaya!

## Tugasan

Ambil kod daripada latihan dan kembangkan pelayan dengan menambahkan beberapa alat lagi. Kemudian, cipta klien dengan LLM seperti dalam latihan dan uji dengan pelbagai gesaan untuk memastikan semua alat pelayan anda dipanggil secara dinamik. Cara membina klien ini memberikan pengalaman pengguna yang hebat kerana pengguna boleh menggunakan gesaan, bukannya arahan klien yang khusus, tanpa menyedari bahawa pelayan MCP sedang dipanggil.

## Penyelesaian

[Penyelesaian](./solution/README.md)

## Perkara Penting

- Menambahkan LLM pada klien anda memberikan cara yang lebih baik untuk pengguna berinteraksi dengan pelayan MCP.
- Anda perlu menukar respons pelayan MCP kepada sesuatu yang boleh difahami oleh LLM.

## Uji pemahaman anda

Adakah model melaksanakan alat MCP secara langsung? Tidak. Klien menerima pilihan alat daripada
model dan memanggil pelayan. Sesetengah klien memulangkan hasilnya kepada
model; contoh TypeScript dan .NET mencetaknya sahaja.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Sumber Tambahan

## Langkah Seterusnya

- Seterusnya: [Menggunakan pelayan melalui Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
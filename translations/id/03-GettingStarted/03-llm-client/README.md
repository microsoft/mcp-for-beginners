# Membuat klien dengan LLM

Pelajaran ini menggunakan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk persiapan
dan penyediaan layanan. **Prasyarat:** [Membuat klien](../02-client/README.md).
Beberapa contoh memerlukan layanan model eksternal dan kredensial.

**Alur:** [Sebelumnya: Membuat klien](../02-client/README.md) |
[Berikutnya: VS Code](../04-vscode/README.md).

> [!NOTE]
> Contoh Java terhubung melalui Streamable HTTP di
> `http://127.0.0.1:8080/mcp`. Server kalkulator Java melakukan negosiasi MCP
> `2026-07-28` melalui penemuan modern tanpa fallback lama.

Sejauh ini, Anda telah membuat server dan klien yang memanggilnya secara langsung. Dalam
pelajaran ini, Anda menambahkan model bahasa besar (LLM) ke klien. Model dapat
menafsirkan permintaan dalam bahasa alami dan menyarankan alat MCP; klien
lalu mengirim pemanggilan alat tersebut ke server. Tinjau pemanggilan alat sebelum mengizinkan
operasi yang menimbulkan efek samping. Solusi Python, TypeScript, .NET, Java, dan Rust
meminta persetujuan. Untuk latihan ini, gunakan hanya alat tepercaya yang tidak merusak.
Fragmen pembelajaran di bawah ini tidak semuanya menyertakan pemeriksaan persetujuan; gunakan
solusi lengkap yang ditautkan, bukan menyalin fragmen tanpa perlindungan.
Prompt, definisi alat, dan pada beberapa contoh, hasil alat dikirim ke
penyedia model. Jangan gunakan data sensitif, dan periksa ketentuan serta biayanya.

## Ringkasan

Pelajari cara klien menawarkan alat server kepada model dan menangani
pemanggilan alat yang disarankan.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Membuat klien dengan LLM.
- Berinteraksi dengan server MCP secara lancar menggunakan LLM.
- Memberikan pengalaman pengguna akhir yang lebih baik di sisi klien.

## Pendekatan

Berikut cara klien berinteraksi dengan server:

1. Terhubung ke server dan daftarkan alat-alat beserta skema inputnya.
1. Kirim permintaan pengguna dan definisi alat ke model.
1. Jika model menyarankan pemanggilan alat, kirim pemanggilan tersebut ke server.
1. Periksa hasil yang dikembalikan oleh server.

## Latihan: Membuat klien dengan LLM

Dalam latihan ini, kita akan mempelajari cara menambahkan LLM ke klien.
Pilih satu bahasa dan ikuti panduan solusi tertautnya untuk dependensi,
perintah, perilaku yang diharapkan, dan pemecahan masalah. Cuplikan ini menggambarkan
setiap langkah; semuanya tidak berdiri sendiri sebagai program lengkap.

### Konfigurasikan penyedia model Anda

Contoh TypeScript, .NET, dan Rust menggunakan Microsoft Foundry. Contoh
[Python](./solution/python/README.md) menggunakan penyedia yang kompatibel dengan OpenAI,
dan contoh Java di bawah menggunakan MiniMax. Konfigurasikan hanya
penyedia yang diperlukan oleh bahasa pilihan Anda.

Untuk TypeScript, .NET, atau Rust, buat sumber daya Microsoft Foundry,
terapkan model aktif seperti `gpt-5.1`, lalu atur variabel lingkungan berikut:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Gunakan nama deployment dalam panggilan API. Nama tersebut mungkin berbeda dari nama model
dasarnya. Tinjau
[jadwal penghentian model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
sebelum memilih model.

GitHub Models dihentikan pada 30 Juli 2026.

### -1- Terhubung ke server

Mari kita buat klien terlebih dahulu:

#### TypeScript

Gunakan [solusi TypeScript yang dapat dijalankan](solution/typescript/README.md) dengan Node.js 26.14.0. Solusi ini menggunakan `@modelcontextprotocol/client@2.4.0` dan menetapkan penemuan modern:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Gunakan [panduan solusi Python](./solution/python/README.md) untuk memasang
dependensi, mengonfigurasi penyedia, dan menjalankan klien lengkap.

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

Dalam kode sebelumnya, kita telah:

- Mengimpor pustaka yang diperlukan untuk MCP
- Membuat klien

#### .NET

Gunakan [panduan solusi .NET](./solution/dotnet/README.md) untuk membangun
server dan klien sebelum menjalankan contoh.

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

Jalankan server kalkulator seperti yang dijelaskan dalam
[panduan solusi Java](./solution/java/README.md).

Pertama, Anda perlu menambahkan dependensi LangChain4j ke `pom.xml` berkas Anda. Tambahkan dependensi ini untuk mengaktifkan integrasi MCP dan API MiniMax yang kompatibel dengan OpenAI:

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

Atur kunci API MiniMax Anda dan, jika perlu, endpoint serta model.
Model default adalah `MiniMax-M3.1-Flash`; gunakan `MiniMax-M3` untuk model lain yang
saat ini. Nilai lama atau khusus yang ditetapkan secara eksplisit `MINIMAX_MODEL_ID` akan diteruskan
tanpa perubahan; ketersediaannya bergantung pada endpoint Anda. Jika `OPENAI_BASE_URL`
tidak diatur, `MINIMAX_REGION` mendukung `global_en` dan `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Untuk memilih endpoint berdasarkan wilayah, hilangkan `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Lalu buat kelas klien Java Anda:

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

Dalam kode sebelumnya, kita telah:

- **Menambahkan dependensi LangChain4j**: Diperlukan untuk integrasi MCP dan API MiniMax yang kompatibel dengan OpenAI
- **Mengimpor pustaka LangChain4j**: Untuk integrasi MCP dan fungsionalitas model obrolan OpenAI
- **Membuat `ChatModel`**: Dikonfigurasikan untuk menggunakan MiniMax dengan kunci API MiniMax, endpoint, dan ID model yang didukung
- **Menyiapkan transport HTTP**: Terhubung ke server MCP di `http://127.0.0.1:8080/mcp` menggunakan Streamable HTTP.
- **Membuat klien MCP**: Yang akan menangani komunikasi dengan server
- **Menggunakan dukungan MCP bawaan LangChain4j**: Yang menyederhanakan integrasi antara LLM dan server MCP

#### Rust

Solusi Rust [yang disertakan](./solution/rust/README.md) menjalankan
[contoh Rust first-server](../01-first-server/solution/rust/README.md) sebagai
proses anak. Proyeknya sudah menyertakan dependensi berikut:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> Belum ada pustaka Rust resmi untuk OpenAI, tetapi `async-openai` crate [yang dikelola komunitas](https://docs.rs/async-openai/latest/async_openai/) umum digunakan.

Buka berkas `src/main.rs` dan ganti isinya dengan kode berikut:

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

Kode ini menyiapkan aplikasi Rust yang terhubung ke server MCP dan
deployment model Microsoft Foundry untuk interaksi LLM.

> [!IMPORTANT]
> Atur `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, dan
> `AZURE_OPENAI_DEPLOYMENT` sebelum menjalankan aplikasi.

Bagus, selanjutnya mari kita daftarkan kemampuan server.

### -2- Mencantumkan kemampuan server

Sekarang kita akan terhubung ke server dan meminta kemampuan yang dimilikinya:

#### TypeScript

Ambil skema alat secara lengkap. Jangan hanya mengirim `properties` ke model:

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

Berikut yang kita tambahkan:

- Mencantumkan resource dan alat lalu mencetaknya. Untuk alat, kita juga mencantumkan `input_schema` (milik alat tersebut `inputSchema` dalam protokol MCP) yang akan kita gunakan nanti.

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

Dalam kode sebelumnya, kita telah:

- Mencantumkan alat yang tersedia di Server MCP
- Untuk setiap alat, mencantumkan nama, deskripsi, dan skemanya. Skema tersebut akan kita gunakan sebentar lagi untuk memanggil alat.

#### Java

Fragmen pembelajaran ini tidak meminta persetujuan. Solusi
[Java](./solution/java/README.md) membungkus penyedia untuk mewajibkan
persetujuan sebelum menjalankan alat yang disarankan model.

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

Dalam kode sebelumnya, kita telah:

- Membuat `McpToolProvider` yang secara otomatis menemukan dan mendaftarkan semua alat dari server MCP
- Penyedia alat menangani konversi antara skema alat MCP dan format alat LangChain4j secara internal
- Pendekatan ini mengabstraksi proses pencantuman dan konversi alat secara manual

#### Rust

Pengambilan alat dari server MCP dilakukan menggunakan metode `list_tools` . Dalam fungsi `main` Anda, setelah menyiapkan klien MCP, tambahkan kode berikut:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Mengonversi kemampuan server menjadi alat LLM

Setelah mencantumkan kemampuan server, langkah berikutnya adalah mengonversinya ke format yang dipahami LLM. Setelah itu, kita dapat menyediakan kemampuan ini sebagai alat untuk LLM kita.

#### TypeScript

Berikan MCP `inputSchema` secara lengkap sebagai `parameters`fungsi model. Pertahankan `type`, `properties`, `required`dan semua batasan bertingkat:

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

1. Pertama, mari buat fungsi konverter berikut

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

    Pada fungsi di atas `convert_to_llm_tools` kita mengambil respons alat MCP dan mengonversinya ke format yang dapat dipahami LLM.

2. Selanjutnya, mari perbarui kode klien agar menggunakan fungsi ini seperti berikut:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Di sini, kita menambahkan pemanggilan `convert_to_llm_tool` untuk mengonversi respons alat MCP menjadi sesuatu yang nantinya dapat kita berikan ke LLM.

#### .NET

1. Mari tambahkan kode untuk mengonversi respons alat MCP menjadi sesuatu yang dapat dipahami LLM

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Dalam kode sebelumnya, kita telah:

- Membuat fungsi `ConvertFrom` yang menerima nama, deskripsi, dan skema input.
- Membuat `ChatTool` OpenAI dari skema JSON alat MCP.

2. Mari lihat cara memperbarui kode yang sudah ada agar dapat memanfaatkan fungsi di atas:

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

Dalam kode sebelumnya, kita telah:

- Memperbarui fungsi untuk mengonversi respons alat MCP menjadi alat LLM. Mari soroti kode yang kita tambahkan:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Berikan `Tool.JsonSchema` secara lengkap ke `ConvertFrom`, termasuk `type`, `properties`, dan `required`. Hanya meneruskan `properties` akan menghilangkan batasan validasi. Fixture model lokal memverifikasi skema lengkap ini.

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

Dalam kode sebelumnya, kita telah:

- Mendefinisikan `Bot` antarmuka sederhana untuk interaksi bahasa alami
- Menggunakan `AiServices` LangChain4j untuk secara otomatis mengikat LLM dengan penyedia alat MCP
- Framework menangani konversi skema alat dan pemanggilan fungsi secara otomatis di balik layar
- Pendekatan ini menghilangkan konversi alat secara manual—LangChain4j menangani semua kerumitan konversi alat MCP ke format yang kompatibel dengan LLM

#### Rust

Untuk mengonversi respons alat MCP ke format yang dapat dipahami LLM, kita akan menambahkan fungsi pembantu yang memformat daftar alat. Tambahkan kode berikut ke berkas `main.rs` Anda, di bawah fungsi `main` . Fungsi ini akan dipanggil saat membuat permintaan ke LLM:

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

Bagus, kita sudah menyiapkan semuanya untuk menangani permintaan pengguna. Mari lanjutkan ke langkah berikutnya.

### -4- Menangani permintaan prompt pengguna

Di bagian kode ini, kita akan menangani permintaan pengguna.

#### TypeScript

Solusi [TypeScript](./solution/typescript/README.md) memvalidasi dan meminta
persetujuan untuk argumen yang diberikan model. Fragmen pembelajaran berikut
memanggil alat secara otomatis; jangan gunakan dengan alat yang menimbulkan efek samping. Jalankan
`npm test` untuk fixture model lokal; panggilan Azure OpenAI langsung memerlukan
kredensial dan tidak tercakup dalam pengujian tersebut.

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

1. Mari tambahkan beberapa impor yang diperlukan untuk memanggil LLM

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Selanjutnya, mari tambahkan fungsi yang akan memanggil LLM. Fragmen pembelajaran ini
    menjalankan pemanggilan secara otomatis;
    [solusi Python](./solution/python/README.md) mewajibkan persetujuan.
    Contoh ini menggunakan model
    aktif `gpt-5.1` . Periksa
    [jadwal penghentian model Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    saat memilih model untuk aplikasi Anda.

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

    Dalam kode sebelumnya, kita telah:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Langkah terakhir, mari perbarui kode utama kita:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    Nah, itu langkah terakhir. Pada kode di atas, kita:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Fragmen pengajaran berikut menjalankan alat yang disarankan tanpa persetujuan.
Gunakan [solusi .NET](./solution/dotnet/README.md) untuk meninjau dan menyetujui
nama dan argumen alat sebelum menjalankannya.

1. Mari kita lihat beberapa kode untuk membuat permintaan prompt ke LLM:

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

    Pada kode sebelumnya, kita telah:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Satu langkah terakhir, mari lihat apakah LLM menganggap kita perlu memanggil fungsi:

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

    Pada kode sebelumnya, kita telah:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Berikut kode lengkapnya:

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

Pada kode sebelumnya, kita telah:

- Menggunakan prompt bahasa alami sederhana untuk berinteraksi dengan alat server MCP
- Framework LangChain4j secara otomatis menangani:
  - Mengubah prompt pengguna menjadi pemanggilan alat bila diperlukan
  - Memanggil alat MCP yang sesuai berdasarkan keputusan LLM
  - Mengelola alur percakapan antara LLM dan server MCP
- Metode `bot.chat()` mengembalikan respons dalam bahasa alami yang mungkin mencakup hasil eksekusi alat MCP
- Pendekatan ini memberikan pengalaman pengguna yang lancar, sehingga pengguna tidak perlu mengetahui implementasi MCP yang mendasarinya

Untuk klien lengkap, termasuk `Bot` antarmuka, lihat
[panduan solusi Java](./solution/java/README.md).

#### Rust

Di sinilah sebagian besar pekerjaan dilakukan. Kita akan memanggil LLM dengan prompt awal pengguna, lalu memproses respons untuk mengetahui apakah ada alat yang perlu dipanggil. Jika ada, kita akan memanggil alat tersebut dan melanjutkan percakapan dengan LLM sampai tidak ada lagi alat yang perlu dipanggil dan kita mendapatkan respons akhir.

Fragmen pengajaran berikut menjalankan alat yang disarankan tanpa persetujuan.
Gunakan [solusi Rust](./solution/rust/README.md) untuk meninjau dan menyetujui
nama dan argumen alat sebelum menjalankannya.

Kita akan melakukan beberapa panggilan ke LLM, jadi mari definisikan fungsi yang akan menangani panggilan ke LLM. Tambahkan fungsi berikut ke `main.rs` file:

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

Fungsi ini menerima klien LLM, daftar pesan (termasuk prompt pengguna), alat dari server MCP, lalu mengirim permintaan ke LLM dan mengembalikan respons.

Respons dari LLM akan berisi larik `choices`Kita perlu memproses hasilnya untuk melihat apakah ada `tool_calls` yang tersedia. Ini memberi tahu kita bahwa LLM meminta agar alat tertentu dipanggil dengan argumen. Tambahkan kode berikut di bagian bawah `main.rs` file Anda untuk mendefinisikan fungsi yang menangani respons LLM:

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

Jika `tool_calls` tersedia, fungsi ini mengekstrak informasi alat, memanggil server MCP dengan permintaan alat tersebut, lalu menambahkan hasilnya ke pesan percakapan. Setelah itu, fungsi melanjutkan percakapan dengan LLM dan memperbarui pesan dengan respons asisten serta hasil pemanggilan alat.

Untuk mengekstrak informasi pemanggilan alat yang dikembalikan LLM untuk panggilan MCP, kita akan menambahkan fungsi pembantu lain untuk mengambil semua yang diperlukan guna melakukan pemanggilan tersebut. Tambahkan kode berikut di bagian bawah `main.rs` file:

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

Setelah semua bagian siap, kini kita dapat menangani prompt awal pengguna dan memanggil LLM. Perbarui fungsi `main` agar menyertakan kode berikut:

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

Kode ini akan mengajukan kueri kepada LLM dengan prompt awal pengguna yang meminta penjumlahan dua angka, lalu memproses respons untuk menangani pemanggilan alat secara dinamis.

Bagus, berhasil!!

## Tugas

Ambil kode dari latihan dan kembangkan server dengan menambahkan beberapa alat. Lalu buat klien dengan LLM, seperti dalam latihan, dan uji dengan berbagai prompt untuk memastikan semua alat server Anda dipanggil secara dinamis. Dengan cara ini, pengguna akhir mendapatkan pengalaman yang lebih baik karena dapat menggunakan prompt, alih-alih perintah klien yang spesifik, tanpa perlu mengetahui bahwa server MCP sedang dipanggil.

## Solusi

[Solusi](./solution/README.md)

## Hal-hal penting

- Menambahkan LLM ke klien Anda memberi pengguna cara yang lebih baik untuk berinteraksi dengan Server MCP.
- Anda perlu mengonversi respons Server MCP menjadi sesuatu yang dapat dipahami LLM.

## Uji pemahaman Anda

Apakah model menjalankan alat MCP secara langsung? Tidak. Klien menerima pilihan alat dari
model dan memanggil server. Beberapa klien mengembalikan hasilnya ke
model; contoh TypeScript dan .NET mencetaknya.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Sumber Daya Tambahan

## Selanjutnya

- Berikutnya: [Menggunakan server dengan Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
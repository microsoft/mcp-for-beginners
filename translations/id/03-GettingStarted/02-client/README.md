# Membuat klien

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan.
**Prasyarat:** [Server pertama Anda](../01-first-server/README.md).

**Rangkaian:** [Sebelumnya: Server pertama](../01-first-server/README.md) |
[Berikutnya: Klien dengan LLM](../03-llm-client/README.md).

Klien adalah aplikasi atau skrip khusus yang berkomunikasi langsung dengan Server MCP untuk meminta sumber daya, alat, dan prompt. Berbeda dengan penggunaan alat inspector, yang menyediakan antarmuka grafis untuk berinteraksi dengan server, menulis klien sendiri memungkinkan interaksi terprogram dan otomatis. Dengan demikian, pengembang dapat mengintegrasikan kemampuan MCP ke dalam alur kerja mereka, mengotomatiskan tugas, dan membangun solusi khusus yang disesuaikan dengan kebutuhan tertentu.

## Ikhtisar

Pelajaran ini memperkenalkan konsep klien dalam ekosistem Model Context Protocol (MCP) . Anda akan mempelajari cara menulis klien sendiri dan menghubungkannya ke Server MCP.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Memahami hal-hal yang dapat dilakukan klien.
- Menulis klien sendiri.
- Menghubungkan dan menguji klien dengan server MCP untuk memastikan server berfungsi sebagaimana mestinya.

## Apa saja yang diperlukan untuk menulis klien?

Untuk menulis klien, Anda perlu melakukan hal-hal berikut:

- **Impor pustaka yang tepat**. Anda akan menggunakan pustaka yang sama seperti sebelumnya, hanya konstruksi yang berbeda.
- **Membuat instance klien**. Ini mencakup pembuatan instance klien dan menghubungkannya ke metode transportasi yang dipilih.
- **Menentukan sumber daya yang akan dicantumkan**. Server MCP Anda dilengkapi sumber daya, alat, dan prompt; Anda perlu menentukan mana yang akan dicantumkan.
- **Mengintegrasikan klien ke aplikasi host**. Setelah mengetahui kemampuan server, Anda perlu mengintegrasikannya ke aplikasi host agar fitur server yang sesuai dapat dipanggil ketika pengguna mengetik prompt atau perintah lainnya.

Setelah memahami secara garis besar apa yang akan kita lakukan, mari kita lihat contoh berikutnya.

### Permintaan mana yang dikirim terlebih dahulu?

Di `2026-07-28` tidak ada `initialize` jabat tangan dan tidak ada panggilan pertama yang diwajibkan.
Setiap permintaan menyertakan versi protokol dan kemampuan kliennya di `_meta`,
jadi kedua hal berikut sah sebagai permintaan pertama:

| Permintaan pertama | Kapan klien memilihnya | Respons yang dikirim server |
| --- | --- | --- |
| `server/discover` | Klien ingin mengetahui versi yang didukung dan kemampuan server sebelum melakukan hal lain. | `supportedVersions`, kemampuan, dan informasi server. |
| `tools/list` (atau permintaan biasa lainnya) | Klien sudah mengetahui versi yang diinginkannya. | Hasil biasa, atau `-32022` dengan versi yang didukung jika versinya salah. |

Server WAJIB menerapkan `server/discover`; klien BOLEH memanggilnya. Beberapa
contoh di bawah melakukan penemuan terlebih dahulu; itu pilihan klien tersebut, bukan
aturan protokol. Langkah `first-request-without-discovery` di dalam
[transkrip wire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) membuktikan bahwa
urutan sebaliknya berfungsi pada server nyata.

Untuk latihan opsional menggunakan kode lokal dan izin proses, cobalah
[latihan pencarian kode stdio Python](./solution/python/code-lookup/README.md).
Latihan ini menggunakan repositori sementara dan tidak memerlukan model atau akun cloud.

### Contoh klien

Mari kita lihat contoh klien ini:

### TypeScript

Klien lengkap ini dijalankan dari `solution/typescript` setelah `npm ci` dan `npm run build`:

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

Klien yang disertakan `for...in` menampilkan indeks sumber daya, bukan nama sumber daya. Klien ini tidak menampilkan indeks sumber daya jika server tidak mencantumkan sumber daya konkret; templat dicantumkan secara terpisah.
Tidak ada indeks sumber daya yang ditampilkan jika server tidak mencantumkan sumber daya konkret; templat dicantumkan secara terpisah.
Templat dicantumkan secara terpisah.

## Latihan: Menulis klien

Seperti yang disebutkan di atas, mari kita bahas kodenya dengan santai, dan silakan ikuti dengan menulis kode jika Anda mau.
Pilih satu bahasa. Cuplikan berikut saling melengkapi; untuk Python,
letakkan cuplikan listing dan pemanggilan di dalam blok yang terhubung `async with`
sebelum blok tersebut berakhir. Solusi yang ditautkan menyediakan berkas lengkap.

### -1- Impor pustaka

Impor pustaka klien dan transportasi. Dengan **stdio**, klien meluncurkan server lokal
dan bertukar pesan melalui input dan output standarnya.
Untuk server yang dihosting secara terpisah, lihat
[Streamable HTTP](../06-http-streaming/README.md). Transportasi HTTP+SSE
yang lebih lama sudah usang; jangan gunakan untuk implementasi baru.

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

Untuk Java, Anda akan membuat klien yang terhubung ke server MCP dari latihan sebelumnya. Dengan menggunakan struktur proyek Java Spring Boot yang sama dari [Memulai dengan Server MCP](../../../../03-GettingStarted/01-first-server/solution/java), buat kelas Java baru bernama `SDKClient` di folder `src/main/java/com/microsoft/mcp/sample/client/` dan tambahkan impor berikut:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Anda perlu menambahkan dependensi berikut ke berkas `Cargo.toml` Anda.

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

Setelah itu, Anda dapat mengimpor pustaka yang diperlukan dalam kode klien.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Mari lanjut ke pembuatan instance.

### -2- Membuat instance klien dan transportasi

Kita perlu membuat instance transportasi dan instance klien:

#### TypeScript

Tetapkan revisi secara eksplisit. `connect()` melakukan `server/discover`; server yang tidak menawarkan versi ini akan gagal, alih-alih diam-diam menggunakan versi yang lebih rendah.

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

Dalam contoh ini, `StdioServerParameters` mengidentifikasi proses server.
`main` menghubungkan klien, mengirim permintaan penemuan, memvalidasi respons,
dan menggunakan kemampuan yang diiklankan server. Titik masuk dijalankan `main`
dengan `asyncio.run`.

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

Dalam kode sebelumnya, kita telah:

- Mengimpor pustaka yang diperlukan.
- Membuat transportasi stdio dan membuat klien `mcpClient`. Klien tersebut akan kita gunakan untuk mencantumkan dan memanggil fitur pada Server MCP.

Argumen ini menunjuk ke DLL server yang telah dikompilasi. Bangun proyek server saudara
[server](./solution/server/README.md) sebelum menjalankan klien ini.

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

Dalam kode sebelumnya, kita telah:

- Membuat metode main yang menyiapkan transportasi Streamable HTTP yang mengarah ke `http://localhost:8080`; transportasi ini berkomunikasi dengan titik akhir MCP default server, `/mcp`.
- Membuat kelas klien yang menerima transportasi sebagai parameter konstruktor.
- Membuat klien sinkron dari SDK resmi melalui paket `io.modelcontextprotocol.modern` dan melakukan penemuan `2026-07-28`.
- Gunakan `HttpClientMcpTransport` untuk Streamable HTTP per permintaan, tanpa inisialisasi lama atau sesi protokol.

#### Rust

Klien Rust yang disertakan memulai server dari `03-GettingStarted/01-first-server/solution/rust`. Klien ini menggunakan penemuan dengan `2026-07-28` sebagai satu-satunya versi pilihan.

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

### -3- Mencantumkan fitur server

Sekarang, kita memiliki klien yang dapat terhubung jika program dijalankan. Namun, klien ini belum benar-benar mencantumkan fiturnya, jadi mari kita lakukan itu berikutnya:

#### TypeScript

Periksa fitur yang diiklankan server:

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

Di sini kita mencantumkan sumber daya yang tersedia, `list_resources()` serta alat, `list_tools` dan mencetaknya.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Di atas adalah contoh cara mencantumkan alat di server. Untuk setiap alat, kita lalu mencetak namanya.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Dalam kode sebelumnya, kita telah:

- Memanggil `client.tools().list()` untuk mendapatkan alat server.
- Menerima `ListToolsResult` yang memuat informasi tentang semua alat, termasuk nama, deskripsi, dan skema inputnya.

Protokol tidak lagi mendefinisikan `ping`. Jika perlu memeriksa dukungan versi atau kemampuan, panggil `server/discover`.

Bagus, sekarang kita sudah mendapatkan semua fitur. Pertanyaannya, kapan kita menggunakannya? Klien ini cukup sederhana, dalam arti kita perlu memanggil fitur secara eksplisit saat menginginkannya. Di bab berikutnya, kita akan membuat klien yang lebih canggih dan memiliki akses ke model bahasa besar (LLM) miliknya sendiri. Namun untuk saat ini, mari kita lihat cara memanggil fitur pada server:

#### Rust

Di dalam fungsi `main` , setelah menghubungkan klien, baca informasi server dan cantumkan beberapa fiturnya. Tidak ada `initialize` jabat tangan; setiap permintaan membawa metadata protokolnya sendiri.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Memanggil fitur

Untuk memanggil fitur, kita perlu memastikan bahwa kita menentukan argumen yang benar dan, dalam beberapa kasus, nama fitur yang ingin dipanggil.

#### TypeScript

Baca salam, ambil prompt ulasan, dan panggil penjumlahan:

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

Dalam kode sebelumnya, kita telah:

- Memanggil sumber daya bernama `greeting` menggunakan `read_resource`.
- Memanggil alat bernama `add` menggunakan `call_tool`.

#### .NET

1. Mari tambahkan kode untuk memanggil alat:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Untuk mencetak hasilnya, berikut kode untuk menanganinya:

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

Dalam kode sebelumnya, kita telah:

- Memanggil alat kalkulator menggunakan `client.tool(...).arguments(...).call()` builder SDK modern.
- Setiap pemanggilan alat menentukan nama alat dan `Map` argumen yang diperlukan oleh alat tersebut.
- Alat server mengharapkan nama parameter tertentu (seperti "a", "b" untuk operasi matematika).
- Hasil dikembalikan sebagai objek `CallToolResult` yang berisi respons dari server.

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

### -5- Menjalankan klien

Untuk menjalankan klien, ketik perintah berikut di terminal:

#### TypeScript

Dari `solution/typescript`, jalankan:

```sh
npm ci
npm run build
npm run client
```

Klien akan memulai server saudaranya `build/index.js` ; tidak perlu terminal server terpisah.

#### Python

Dari `solution/python`, ikuti petunjuk
[penyiapan](./solution/python/README.md)di sana, lalu jalankan:

```sh
python client.py
```

#### .NET

Bangun proyek saudara [server](./solution/server/README.md), lalu jalankan
klien dari `solution/dotnet`:

```sh
dotnet run
```

#### Java

Pertama, pastikan server MCP Anda berjalan di `http://localhost:8080`. Kemudian jalankan klien:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Sebagai alternatif, Anda dapat menjalankan seluruh proyek klien yang disediakan di folder solusi `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Dari `solution/rust`, ikuti
[panduan penyiapan Rust](./solution/rust/README.md), lalu jalankan:

```bash
cargo fmt
cargo run
```

## Tugas

Dalam tugas ini, Anda akan menggunakan hal-hal yang telah dipelajari untuk membuat klien, tetapi kali ini Anda akan membuat klien sendiri.

Berikut server yang dapat Anda gunakan dan panggil melalui kode klien. Coba tambahkan lebih banyak fitur ke server agar lebih menarik.

### TypeScript

Gunakan server ini untuk tugas. Tambahkan alat lain, lalu perluas klien yang revisinya telah ditetapkan agar memanggilnya:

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

Lihat contoh resmi untuk menambahkan [prompt](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) dan [sumber daya](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Selain itu, lihat tautan ini untuk mengetahui cara memanggil [prompt dan sumber daya](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Di [bagian sebelumnya](../../../../03-GettingStarted/01-first-server), Anda telah mempelajari cara membuat server MCP sederhana dengan Rust. Anda dapat melanjutkan pengembangannya atau melihat tautan ini untuk contoh server MCP berbasis Rust lainnya: [Contoh Server MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Solusi

Folder **solusi** berisi klien khusus untuk tiap bahasa. Beberapa klien meluncurkan server lokal,
sedangkan klien Java terhubung ke server yang berjalan secara terpisah.
Kemampuan dan penyiapannya berbeda-beda; ikuti README untuk bahasa Anda.

### 📁 Struktur Solusi

Pilih bahasa di [indeks solusi](./solution/README.md). Setiap solusi
memiliki berkas proyek dan panduan penyiapannya sendiri. Direktori `solution/server` directory
berisi server .NET tambahan.

### 🚀 Isi Setiap Solusi

Setiap solusi khusus bahasa mencakup proyek atau skrip serta README
yang berisi petunjuk penyiapan dan menjalankannya.

### 📖 Menggunakan Solusi

Ikuti README untuk bahasa yang dipilih guna memasang dependensi, membangun, dan menjalankan
klien. **Contoh keluaran TypeScript** mencakup objek prompt dan salam
templat, teks resource, dan hasil alat. Contohnya:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Untuk dokumentasi lengkap dan petunjuk langkah demi langkah, lihat: **[📖 Dokumentasi Solusi](./solution/README.md)**

## 🎯 Contoh Lengkap

Contoh mandiri ini mengilustrasikan berbagai operasi klien. Contoh-contoh ini tidak
semuanya menerapkan fitur yang sama atau menggunakan transportasi yang sama.

### Contoh Lengkap yang Tersedia

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Klien Java yang menggunakan Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | C lengkap# klien yang menggunakan transportasi stdio dengan startup server otomatis |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Klien TypeScript yang menunjukkan tools, resource, dan prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Klien Python asinkron yang mengikuti kursor pagination untuk mencantumkan semua tool yang tersedia |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Klien Rust terkini yang menggunakan Tokio untuk operasi asinkron |

**Penggantinya:** Daftar Rust duplikat dihapus karena menggunakan
siklus hidup lama dan jalur server saudara yang tidak ada. Gunakan
[solusi Rust](./solution/rust/README.md), yang memilih discovery modern.
Lihat [catatan perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
tentang handshake yang dihapus.

### Memulai dengan Contoh Lengkap

1. **Pilih bahasa yang Anda sukai** dari tabel di atas
2. **Tinjau file contoh lengkap** untuk memahami implementasi secara menyeluruh
3. **Jalankan contoh** menggunakan [`complete_examples.md`](./complete_examples.md)
   atau panduan solusi Rust
4. **Ubah dan kembangkan** contoh sesuai kebutuhan spesifik Anda

Untuk dokumentasi terperinci tentang cara menjalankan dan menyesuaikan contoh-contoh ini, lihat: **[📖 Dokumentasi Contoh Lengkap](./complete_examples.md)**

### 💡 Solusi vs. Contoh Lengkap

| **Folder Solusi** | **Contoh Lengkap** |
|--------------------|--------------------- |
| Struktur proyek lengkap dengan file build | Implementasi satu file |
| Siap dijalankan dengan dependensi | Contoh kode yang terfokus |
| Proyek khusus bahasa | Referensi edukatif |
| Tooling khusus bahasa | Perbandingan lintas bahasa |

Kedua pendekatan sama-sama bermanfaat — gunakan **folder solusi** untuk proyek lengkap dan **contoh lengkap** untuk pembelajaran dan referensi.

## Intisari

Berikut intisari tentang klien dalam bab ini:

- Dapat digunakan untuk menemukan dan memanggil fitur di server.
- Dapat memulai server saat klien dijalankan ((seperti dalam bab ini),) tetapi klien juga dapat terhubung ke server yang sedang berjalan.
- Merupakan cara yang bagus untuk menguji kemampuan server, selain alternatif seperti Inspector yang dijelaskan di bab sebelumnya.

## Uji pemahaman Anda

Mengapa mencantumkan tools sebelum memanggilnya? Daftar tersebut memberi tahu klien tools mana yang
tersedia dan input apa yang diharapkan oleh masing-masing tool.

## Sumber Daya Tambahan

- [Membangun klien di MCP](https://modelcontextprotocol.io/quickstart/client)

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Selanjutnya

- Berikutnya: [Membuat klien dengan LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
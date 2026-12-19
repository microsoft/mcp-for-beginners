# Membina klien

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Pelayan pertama anda](../01-first-server/README.md).

**Perjalanan:** [Sebelumnya: Pelayan pertama](../01-first-server/README.md) |
[Seterusnya: Klien dengan LLM](../03-llm-client/README.md).

Klien ialah aplikasi atau skrip tersuai yang berkomunikasi secara langsung dengan Pelayan MCP untuk meminta sumber, alat dan gesaan. Tidak seperti menggunakan alat pemeriksa, yang menyediakan antara muka grafik untuk berinteraksi dengan pelayan, menulis klien sendiri membolehkan interaksi secara terprogram dan automatik. Ini membolehkan pembangun menyepadukan keupayaan MCP ke dalam aliran kerja mereka sendiri, mengautomasikan tugas dan membina penyelesaian tersuai yang memenuhi keperluan tertentu.

## Gambaran keseluruhan

Pelajaran ini memperkenalkan konsep klien dalam ekosistem Model Context Protocol (MCP) . Anda akan belajar cara menulis klien sendiri dan menyambungkannya kepada Pelayan MCP.

## Objektif pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Memahami perkara yang boleh dilakukan oleh klien.
- Menulis klien sendiri.
- Menyambungkan dan menguji klien dengan pelayan MCP untuk memastikan pelayan itu berfungsi seperti yang dijangka.

## Apakah yang diperlukan untuk menulis klien?

Untuk menulis klien, anda perlu melakukan perkara berikut:

- **Import pustaka yang betul**. Anda akan menggunakan pustaka yang sama seperti sebelum ini, cuma binaan yang berbeza.
- **Mewujudkan instans klien**. Ini melibatkan penciptaan instans klien dan penyambungannya kepada kaedah pengangkutan yang dipilih.
- **Tentukan sumber yang hendak disenaraikan**. Pelayan MCP anda mempunyai sumber, alat dan gesaan; anda perlu menentukan yang mana hendak disenaraikan.
- **Sepadukan klien dengan aplikasi hos**. Setelah mengetahui keupayaan pelayan, anda perlu menyepadukannya dengan aplikasi hos supaya apabila pengguna menaip gesaan atau arahan lain, ciri pelayan yang sepadan akan dipanggil.

Setelah memahami secara umum perkara yang akan kita lakukan, mari lihat satu contoh.

### Permintaan yang manakah datang dahulu?

Dalam `2026-07-28` tiada `initialize` jabat tangan dan tiada panggilan pertama yang diwajibkan.
Setiap permintaan membawa versi protokol dan keupayaan kliennya dalam `_meta`,
jadi kedua-dua permintaan berikut sah sebagai permintaan pertama:

| Permintaan pertama | Apabila klien memilihnya | Perkara yang dikembalikan oleh pelayan |
| --- | --- | --- |
| `server/discover` | Klien mahukan versi yang disokong dan keupayaan pelayan sebelum melakukan perkara lain. | `supportedVersions`, keupayaan dan maklumat pelayan. |
| `tools/list` (atau mana-mana permintaan biasa yang lain) | Klien sudah mengetahui versi yang dikehendakinya. | Hasil biasa, atau `-32022` dengan versi yang disokong jika versi itu salah. |

Pelayan MESTI melaksanakan `server/discover`; klien BOLEH memanggilnya. Beberapa
contoh di bawah membuat penemuan dahulu; itu ialah pilihan klien tersebut, bukan
peraturan protokol. Langkah `first-request-without-discovery` dalam
[transkrip wayar 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) membuktikan bahawa susunan
yang satu lagi berfungsi dengan pelayan sebenar.

Untuk latihan pilihan menggunakan kod setempat dan kebenaran proses, cuba
[latihan carian kod stdio Python](./solution/python/code-lookup/README.md).
Latihan ini menggunakan repositori sementara dan tidak memerlukan model atau akaun awan.

### Contoh klien

Mari kita lihat contoh klien ini:

### TypeScript

Klien lengkap ini dijalankan daripada `solution/typescript` selepas `npm ci` dan `npm run build`:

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

Gelung klien yang disertakan dalam repositori `for...in` mencetak indeks sumber, bukan nama sumber
. Ia tidak mencetak sebarang indeks sumber apabila pelayan tidak menyenaraikan sumber konkrit; templat disenaraikan secara berasingan.
Templat disenaraikan secara berasingan.

## Latihan: Menulis klien

Seperti yang dinyatakan di atas, mari kita luangkan masa untuk menerangkan kod ini; anda juga boleh menulis kod bersama-sama jika mahu.
Pilih satu bahasa. Snippet berikut dibina berdasarkan satu sama lain; untuk Python,
letakkan snippet penyenaraian dan pemanggilan di dalam blok tersambung `async with`
sebelum blok itu tamat. Penyelesaian yang dipautkan menyediakan fail lengkap.

### -1- Import pustaka

Import pustaka klien dan pengangkutan. Dengan **stdio**, klien melancarkan
pelayan setempat dan bertukar-tukar mesej melalui input dan output standardnya.
Untuk pelayan yang dihoskan secara berasingan, lihat
[Streamable HTTP](../06-http-streaming/README.md). Pengangkutan HTTP+SSE yang lebih lama
tidak lagi disokong; jangan gunakannya untuk pelaksanaan baharu.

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

Untuk Java, anda akan mencipta klien yang bersambung kepada pelayan MCP daripada latihan sebelumnya. Dengan menggunakan struktur projek Java Spring Boot yang sama daripada [Bermula dengan Pelayan MCP](../../../../03-GettingStarted/01-first-server/solution/java), cipta kelas Java baharu bernama `SDKClient` dalam folder `src/main/java/com/microsoft/mcp/sample/client/` dan tambahkan import berikut:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Anda perlu menambahkan kebergantungan berikut pada fail `Cargo.toml` anda.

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

Selepas itu, anda boleh mengimport pustaka yang diperlukan ke dalam kod klien anda.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Mari beralih kepada penginstanan.

### -2- Menginstankan klien dan pengangkutan

Kita perlu mencipta instans pengangkutan dan instans klien:

#### TypeScript

Tetapkan semakan secara eksplisit. `connect()` melaksanakan `server/discover`; pelayan yang tidak menawarkan versi ini akan gagal dan bukannya turun taraf secara senyap.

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

Dalam contoh ini, `StdioServerParameters` mengenal pasti proses pelayan.
`main` menyambungkan klien, menghantar permintaan penemuan, mengesahkan respons,
dan menggunakan keupayaan yang diiklankan oleh pelayan. Titik masuk dijalankan `main`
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

Dalam kod sebelumnya, kita telah:

- Mengimport pustaka yang diperlukan.
- Mencipta pengangkutan stdio dan klien `mcpClient`. Klien itu akan kita gunakan untuk menyenaraikan dan memanggil ciri pada Pelayan MCP.

Argumen ini merujuk kepada DLL pelayan yang telah dikompil. Bina
[projek pelayan](./solution/server/README.md) yang bersebelahan sebelum menjalankan klien ini.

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

Dalam kod sebelumnya, kita telah:

- Mencipta kaedah utama yang menyediakan pengangkutan Streamable HTTP yang menunjuk kepada `http://localhost:8080`; ia berkomunikasi dengan titik akhir MCP lalai pelayan, `/mcp`.
- Mencipta kelas klien yang menerima pengangkutan sebagai parameter pembina.
- Mencipta klien segerak daripada pakej `io.modelcontextprotocol.modern` SDK rasmi dan membuat penemuan `2026-07-28`.
- Gunakan `HttpClientMcpTransport` untuk Streamable HTTP bagi setiap permintaan, tanpa pemulaan legasi atau sesi protokol.

#### Rust

Klien Rust yang disertakan dalam repositori memulakan pelayan daripada `03-GettingStarted/01-first-server/solution/rust`. Ia menggunakan penemuan dengan `2026-07-28` sebagai satu-satunya versi pilihan.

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

### -3- Menyenaraikan ciri pelayan

Kini, kita mempunyai klien yang boleh bersambung apabila program dijalankan. Namun, klien itu sebenarnya tidak menyenaraikan cirinya, jadi mari kita lakukan perkara itu seterusnya:

#### TypeScript

Periksa ciri yang diiklankan oleh pelayan:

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

Di sini kita menyenaraikan sumber yang tersedia, `list_resources()` serta alat, `list_tools` dan mencetaknya.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Di atas ialah contoh cara kita boleh menyenaraikan alat pada pelayan. Bagi setiap alat, kita kemudian mencetak namanya.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Dalam kod sebelumnya, kita telah:

- Memanggil `client.tools().list()` untuk mendapatkan alat pelayan.
- Menerima `ListToolsResult` yang mengandungi maklumat tentang semua alat, termasuk nama, perihalan dan skema inputnya.

Protokol ini tidak lagi mentakrifkan `ping`. Apabila anda perlu menyemak sokongan versi atau keupayaan, panggil `server/discover`.

Bagus, kini kita telah mendapatkan semua ciri. Persoalannya sekarang, bila kita menggunakannya? Klien ini agak ringkas, maksudnya kita perlu memanggil ciri secara eksplisit apabila kita mahu menggunakannya. Dalam bab seterusnya, kita akan mencipta klien yang lebih canggih yang mempunyai akses kepada model bahasa besar (LLM) sendiri. Buat masa ini, mari lihat cara memanggil ciri pada pelayan:

#### Rust

Dalam fungsi `main` , selepas menyambungkan klien, baca maklumat pelayan dan senaraikan beberapa cirinya. Tiada `initialize` jabat tangan; setiap permintaan membawa metadata protokolnya sendiri.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Memanggil ciri

Untuk memanggil ciri, kita perlu memastikan bahawa kita menetapkan argumen yang betul dan, dalam sesetengah keadaan, nama perkara yang cuba dipanggil.

#### TypeScript

Baca ucapan salam, dapatkan gesaan semakan dan panggil operasi tambah:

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

Dalam kod sebelumnya, kita telah:

- Memanggil sumber bernama `greeting` menggunakan `read_resource`.
- Memanggil alat bernama `add` menggunakan `call_tool`.

#### .NET

1. Mari tambahkan kod untuk memanggil alat:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Untuk mencetak hasilnya, berikut ialah kod untuk mengendalikannya:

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

Dalam kod sebelumnya, kita telah:

- Memanggil alat kalkulator menggunakan pembina SDK moden `client.tool(...).arguments(...).call()` .
- Setiap panggilan alat menetapkan nama alat dan `Map` argumen yang diperlukan oleh alat tersebut.
- Alat pelayan menjangkakan nama parameter tertentu, (seperti "a", "b" untuk operasi matematik).
- Hasil dikembalikan sebagai objek `CallToolResult` yang mengandungi respons daripada pelayan.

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

Untuk menjalankan klien, taip perintah berikut dalam terminal:

#### TypeScript

Daripada `solution/typescript`, jalankan:

```sh
npm ci
npm run build
npm run client
```

Klien memulakan pelayan `build/index.js` yang bersebelahan; terminal pelayan yang berasingan tidak diperlukan.

#### Python

Daripada `solution/python`, ikuti arahan
[persediaannya](./solution/python/README.md), kemudian jalankan:

```sh
python client.py
```

#### .NET

Bina [projek pelayan](./solution/server/README.md)yang bersebelahan, kemudian jalankan
klien daripada `solution/dotnet`:

```sh
dotnet run
```

#### Java

Mula-mula, pastikan pelayan MCP anda sedang berjalan pada `http://localhost:8080`. Kemudian jalankan klien:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Sebagai alternatif, anda boleh menjalankan projek klien lengkap yang disediakan dalam folder penyelesaian `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Daripada `solution/rust`, ikuti
[panduan persediaan Rust](./solution/rust/README.md), kemudian jalankan:

```bash
cargo fmt
cargo run
```

## Tugasan

Dalam tugasan ini, anda akan menggunakan perkara yang telah dipelajari untuk mencipta klien, tetapi anda akan membina klien anda sendiri.

Berikut ialah pelayan yang boleh anda gunakan dan panggil melalui kod klien anda. Lihat sama ada anda boleh menambahkan lebih banyak ciri pada pelayan itu supaya lebih menarik.

### TypeScript

Gunakan pelayan semasa ini untuk tugasan. Tambah satu lagi alat, kemudian lanjutkan klien yang ditetapkan versinya supaya dapat memanggilnya:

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

Lihat contoh rasmi untuk menambahkan [gesaan](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) dan [sumber](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Selain itu, lihat pautan ini untuk mengetahui cara memanggil [gesaan dan sumber](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

Dalam bahagian [sebelumnya](../../../../03-GettingStarted/01-first-server), anda telah belajar cara mencipta pelayan MCP ringkas dengan Rust. Anda boleh terus mengembangkannya atau melihat pautan ini untuk contoh pelayan MCP berasaskan Rust yang lain: [Contoh Pelayan MCP](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Penyelesaian

Folder **penyelesaian** mengandungi klien khusus bahasa. Sesetengahnya melancarkan pelayan
setempat, manakala klien Java bersambung kepada pelayan yang dijalankan secara berasingan.
Keupayaan dan persediaan berbeza-beza; ikuti README untuk bahasa anda.

### 📁 Struktur Penyelesaian

Pilih bahasa dalam [indeks penyelesaian](./solution/README.md). Setiap penyelesaian
mempunyai fail projek dan panduan persediaannya sendiri. Direktori `solution/server` nya
mengandungi pelayan .NET tambahan.

### 🚀 Kandungan Setiap Penyelesaian

Setiap penyelesaian khusus bahasa merangkumi projek atau skrip serta README
yang mengandungi arahan persediaan dan cara menjalankannya.

### 📖 Menggunakan Penyelesaian

Ikuti README bahasa yang dipilih untuk memasang kebergantungan, membina dan menjalankan
klien. **Contoh output TypeScript** merangkumi objek gesaan dan ucapan salam
templat, teks sumber dan hasil alat. Contohnya:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Untuk dokumentasi lengkap dan arahan langkah demi langkah, lihat: **[📖 Dokumentasi Penyelesaian](./solution/README.md)**

## 🎯 Contoh Lengkap

Contoh kendiri ini menggambarkan pelbagai operasi klien. Contoh-contoh ini tidak
semuanya melaksanakan ciri yang sama atau menggunakan pengangkutan yang sama.

### Contoh Lengkap yang Tersedia

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Klien Java yang menggunakan Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Klien C lengkap yang menggunakan pengangkutan stdio dengan permulaan pelayan secara automatik# klien menggunakan pengangkutan stdio dengan permulaan pelayan secara automatik |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Klien TypeScript yang menunjukkan alat, sumber dan prompt |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Klien Python tak segerak yang mengikuti kursor penomboran halaman untuk menyenaraikan setiap alat yang tersedia |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Klien Rust semasa yang menggunakan Tokio untuk operasi tak segerak |

**Penggantinya:** Senarai Rust pendua telah dialih keluar kerana menggunakan
kitar hayat legasi dan laluan pelayan setara yang tidak wujud. Gunakan penyelesaian Rust yang boleh dijalankan
[Penyelesaian Rust](./solution/rust/README.md), yang memilih penemuan moden.
Lihat [log perubahan 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
untuk jabat tangan yang dialih keluar.

### Bermula dengan Contoh Lengkap

1. **Pilih bahasa pilihan anda** daripada jadual di atas
2. **Semak fail contoh lengkap** untuk memahami pelaksanaan sepenuhnya
3. **Jalankan contoh** menggunakan [`complete_examples.md`](./complete_examples.md)
   atau panduan penyelesaian Rust
4. **Ubah suai dan lanjutkan** contoh untuk kes penggunaan khusus anda

Untuk dokumentasi terperinci tentang cara menjalankan dan menyesuaikan contoh ini, lihat: **[📖 Dokumentasi Contoh Lengkap](./complete_examples.md)**

### 💡 Penyelesaian berbanding Contoh Lengkap

| **Folder Penyelesaian** | **Contoh Lengkap** |
|--------------------|--------------------- |
| Struktur projek penuh dengan fail binaan | Pelaksanaan dalam satu fail |
| Sedia untuk dijalankan dengan kebergantungan | Contoh kod yang berfokus |
| Projek khusus bahasa | Rujukan pendidikan |
| Perkakasan khusus bahasa | Perbandingan merentas bahasa |

Kedua-dua pendekatan ini bernilai - gunakan **folder penyelesaian** untuk projek lengkap dan **contoh lengkap** untuk pembelajaran dan rujukan.

## Perkara Utama

Perkara utama tentang klien dalam bab ini adalah seperti berikut:

- Boleh digunakan untuk menemukan dan menggunakan ciri pada pelayan.
- Boleh memulakan pelayan semasa klien itu sendiri dimulakan (seperti dalam bab ini) tetapi klien juga boleh menyambung kepada pelayan yang sedang berjalan.
- Cara yang bagus untuk menguji keupayaan pelayan berbanding alternatif seperti Inspector, seperti yang diterangkan dalam bab sebelumnya.

## Uji pemahaman anda

Mengapa perlu menyenaraikan alat sebelum memanggilnya? Senarai itu memberitahu klien alat yang
tersedia dan input yang diperlukan oleh setiap alat.

## Sumber Tambahan

- [Membina klien dalam MCP](https://modelcontextprotocol.io/quickstart/client)

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../../../../03-GettingStarted/samples/csharp)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../../../../03-GettingStarted/samples/python)
- [Kalkulator Rust](../../../../03-GettingStarted/samples/rust)

## Apa Seterusnya

- Seterusnya: [Mencipta klien dengan LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
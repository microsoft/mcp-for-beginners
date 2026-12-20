# İstemci oluşturma

Bu ders şu sürümü temel alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika.
**Ön koşul:** [İlk sunucunuz](../01-first-server/README.md).

**İzlenecek yol:** [Önceki: İlk sunucu](../01-first-server/README.md) |
[Sonraki: LLM kullanan istemci](../03-llm-client/README.md).

İstemciler, kaynakları, araçları ve istemleri talep etmek için doğrudan bir MCP Sunucusuyla iletişim kuran özel uygulamalar veya betiklerdir. Sunucuyla etkileşim kurmak için grafik bir arayüz sağlayan denetleyici aracını kullanmanın aksine, kendi istemcinizi yazmak programlı ve otomatik etkileşimler kurmanıza olanak tanır. Böylece geliştiriciler MCP özelliklerini kendi iş akışlarına entegre edebilir, görevleri otomatikleştirebilir ve belirli ihtiyaçlara göre uyarlanmış özel çözümler oluşturabilir.

## Genel Bakış

Bu derste Model Context Protocol içindeki istemci kavramı tanıtılır (MCP) ekosistemi. Kendi istemcinizi nasıl yazacağınızı ve bir MCP Sunucusuna nasıl bağlayacağınızı öğreneceksiniz.

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Bir istemcinin neler yapabileceğini anlamak.
- Kendi istemcinizi yazmak.
- İstemcinin beklendiği gibi çalıştığından emin olmak için onu bir MCP sunucusuna bağlayıp test etmek.

## İstemci yazmak için neler gerekir?

Bir istemci yazmak için şunları yapmanız gerekir:

- **Doğru kitaplıkları içe aktarın**. Öncekiyle aynı kitaplığı, ancak farklı yapıları kullanacaksınız.
- **Bir istemci örneği oluşturun**. Bunun için bir istemci örneği oluşturmanız ve seçilen taşıma yöntemine bağlamanız gerekir.
- **Hangi kaynakların listeleneceğine karar verin**. MCP sunucunuz kaynaklar, araçlar ve istemlerle birlikte gelir; hangilerini listeleyeceğinize karar vermeniz gerekir.
- **İstemciyi bir ana uygulamaya entegre edin**. Sunucunun özelliklerini öğrendikten sonra istemciyi ana uygulamanıza entegre etmeniz gerekir. Böylece kullanıcı bir istem veya başka bir komut girdiğinde ilgili sunucu özelliği çağrılır.

Şimdi neler yapacağımızı genel hatlarıyla anladığımıza göre, bir sonraki örneğe bakalım.

### İlk hangi istek gönderilir?

İçinde `2026-07-28` yoktur `initialize` el sıkışma ve yapılması zorunlu bir ilk çağrı.
Her istek, protokol sürümünü ve istemci özelliklerini `_meta`,
içerir; dolayısıyla aşağıdaki isteklerin ikisi de ilk istek olabilir:

| İlk istek | İstemci bunu seçtiğinde | Sunucunun döndürdüğü |
| --- | --- | --- |
| `server/discover` | Başka bir şey yapmadan önce desteklenen sürümleri ve sunucu özelliklerini öğrenmek ister. | `supportedVersions`, özellikler ve sunucu bilgileri. |
| `tools/list` (veya başka herhangi bir normal istek) | İstediği sürümü zaten biliyordur. | Normal sonuç veya `-32022` sürüm yanlışsa desteklenen sürümlerin listesi. |

Sunucular şunu uygulamak ZORUNDADIR: `server/discover`; istemciler bunu çağırabilir. Aşağıdaki örneklerin birkaçı önce keşif yapar; bu, söz konusu istemcilerin tercihidir, bir
kuralı değildir. Gerçek bir sunucuda diğer sıralamanın da işe yaradığını
protokol kuralı değil. Şu `first-request-without-discovery` adımı
[3.17 kablolu iletişim dökümünde](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) gösterir.
Bu adım, diğer sıralamanın gerçek bir sunucuda da çalıştığını kanıtlar.

Yerel kod ve işlem izinleriyle isteğe bağlı alıştırma yapmak için şu
[Python stdio kod arama alıştırmasını](./solution/python/code-lookup/README.md).
deneyin. Geçici bir depo kullanır ve model ya da bulut hesabı gerektirmez.

### Örnek bir istemci

Bu örnek istemciye göz atalım:

### TypeScript

Bu eksiksiz istemci şuradan çalıştırılır: `solution/typescript` sonra `npm ci` ve `npm run build`:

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

Depoya eklenmiş istemcinin `for...in` döngüsü, kaynak adlarını değil kaynak dizinlerini yazdırır. Sunucu somut kaynak listelemezse kaynak dizini yazdırmaz; şablonlar ayrı listelenir.
Sunucu somut kaynak listelemediğinde kaynak dizinlerini yazdırmaz; şablonlar ayrı listelenir.
Şablonlar ayrı listelenir.

## Alıştırma: İstemci yazma

Yukarıda belirttiğimiz gibi, kodu adım adım açıklayalım; isterseniz siz de yazıp deneyin.
Bir dil seçin. Aşağıdaki kod parçacıkları birbirinin üzerine eklenir. Python için
listeleme ve çağırma kod parçacıklarını, bağlı `async with`
bloğunun içine, çıkış yapmadan önce yerleştirin. Bağlantılı çözümler eksiksiz dosyalar sunar.

### -1- Kitaplıkları içe aktarma

İstemci ve taşıma kitaplıklarını içe aktarın. **stdio**, kullanıldığında istemci bir
yerel sunucu başlatır ve standart girdi-çıktısı üzerinden ileti alışverişinde bulunur.
Ayrı olarak barındırılan bir sunucu için bkz.
[Streamable HTTP](../06-http-streaming/README.md). Eski HTTP+SSE
taşıma yöntemi kullanımdan kaldırılmıştır; yeni uygulamalarda kullanmayın.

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

Java için, önceki alıştırmadaki MCP sunucusuna bağlanan bir istemci oluşturacaksınız. Şu kaynaktaki aynı Java Spring Boot proje yapısını kullanarak: [MCP Sunucusuyla Başlarken](../../../../03-GettingStarted/01-first-server/solution/java), adlı yeni bir Java sınıfı oluşturun: `SDKClient` ve aşağıdaki içe aktarmaları `src/main/java/com/microsoft/mcp/sample/client/` klasörüne ekleyin:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

Aşağıdaki bağımlılıkları `Cargo.toml` dosyanıza eklemeniz gerekir.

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

Ardından istemci kodunuzda gerekli kitaplıkları içe aktarabilirsiniz.

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

Şimdi örnek oluşturmaya geçelim.

### -2- İstemci ve taşıma örneği oluşturma

Taşıma yöntemi ve istemcimiz için birer örnek oluşturmamız gerekiyor:

#### TypeScript

Sürümü açıkça sabitleyin. `connect()` şunu gerçekleştirir: `server/discover`sürüm pazarlığı; bu sürümü sunmayan bir sunucu sessizce daha eski bir sürüme geçmek yerine hata verir.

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

Bu örnekte, `StdioServerParameters` sunucu sürecini belirtir.
`main` istemciyi bağlar, bir keşif isteği gönderir, yanıtı doğrular
ve sunucunun bildirdiği özellikleri benimser. Giriş noktası şunu çalıştırır: `main`
ile `asyncio.run`.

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

Önceki kodda şunları yaptık:

- Gerekli kitaplıkları içe aktardık.
- Bir stdio taşıma yöntemi oluşturduk ve bir istemci `mcpClient`oluşturduk. MCP Sunucusundaki özellikleri listelemek ve çağırmak için ikincisini kullanacağız.

Bağımsız değişken, derlenmiş bir sunucu DLL dosyasını belirtir. Bu istemciyi çalıştırmadan önce kardeş
[sunucu projesini](./solution/server/README.md) derleyin.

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

Önceki kodda şunları yaptık:

- Streamable HTTP taşıma yöntemini kurup şuraya yönlendiren bir main yöntemi oluşturduk: `http://localhost:8080`; sunucunun varsayılan MCP uç noktasıyla iletişim kurar. `/mcp`.
- Taşıma yöntemini kurucu parametresi olarak alan bir istemci sınıfı oluşturduk.
- Resmî SDK'nın `io.modelcontextprotocol.modern` paketinden eşzamanlı bir istemci oluşturup keşif yaptık. `2026-07-28`.
- Şunu kullanın: `HttpClientMcpTransport` Eski başlatma veya protokol oturumları olmadan, her istek için Streamable HTTP kullanmak üzere.

#### Rust

Depoya eklenmiş Rust istemcisi sunucuyu şuradan başlatır: `03-GettingStarted/01-first-server/solution/rust`. Yalnızca `2026-07-28` sürümünü tercih ederek keşif yapar.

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

### -3- Sunucu özelliklerini listeleme

Artık program çalıştırıldığında bağlanabilecek bir istemcimiz var. Ancak henüz özelliklerini listelemiyor; şimdi bunu yapalım:

#### TypeScript

Sunucunun bildirdiği özellikleri inceleyin:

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

Burada kullanılabilir kaynakları, `list_resources()` araçları `list_tools` listeliyor ve ekrana yazdırıyoruz.

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

Yukarıda sunucudaki araçları listelemeye dair bir örnek bulunuyor. Her araç için adını yazdırıyoruz.

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

Önceki kodda şunları yaptık:

- Şunu çağırdık: `client.tools().list()` sunucudaki araçları almak için.
- Şunu aldık: `ListToolsResult` tüm araçlarla ilgili bilgileri içeren bir nesne: adları, açıklamaları ve girdi şemaları.

Protokol artık şunu tanımlamıyor: `ping`. Sürüm desteğini veya özellikleri kontrol etmeniz gerektiğinde şunu çağırın: `server/discover`.

Harika, artık tüm özellikleri aldık. Peki, bunları ne zaman kullanacağız? Bu istemci oldukça basit; yani özellikleri istediğimizde açıkça çağırmamız gerekiyor. Bir sonraki bölümde, kendi büyük dil modeline, yani LLM'ye erişimi olan daha gelişmiş bir istemci oluşturacağız. Şimdilik sunucudaki özellikleri nasıl çağırabileceğimize bakalım:

#### Rust

işlevinde, istemciyi bağladıktan sonra sunucu bilgilerini okuyun ve bazı özelliklerini listeleyin. `main` el sıkışma yoktur; her istek kendi protokol üst verilerini taşır. `initialize` Her istek kendi protokol üst verilerini taşır.

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- Özellikleri çağırma

Özellikleri çağırmak için doğru bağımsız değişkenleri ve bazı durumlarda çağırmak istediğimiz özelliğin adını belirtmemiz gerekir.

#### TypeScript

Karşılamayı okuyun, inceleme istemini alın ve toplama işlemini çağırın:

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

Önceki kodda şunları yaptık:

- Şu adlı bir kaynağı çağırdık: `greeting` kullanarak `read_resource`.
- Şu adlı bir aracı çağırdık: `add` kullanarak `call_tool`.

#### .NET

1. Bir aracı çağırmak için biraz kod ekleyelim:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. Sonucu yazdırmak için aşağıdaki kodu kullanarak işleyebilirsiniz:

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

Önceki kodda şunları yaptık:

- Modern SDK'nın `client.tool(...).arguments(...).call()` oluşturucusunu kullanarak hesap makinesi araçlarını çağırdık.
- Her araç çağrısı, araç adını ve o aracın gerektirdiği bağımsız değişkenlerden `Map` birini
- belirtir. Sunucu araçları belirli parametre adları bekler ((matematik işlemlerinde "a", "b" gibi).).
- Sonuçlar `CallToolResult` sunucudan gelen yanıtı içeren nesneler olarak döndürülür.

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

### -5- İstemciyi çalıştırma

İstemciyi çalıştırmak için terminale aşağıdaki komutu yazın:

#### TypeScript

Şuradan `solution/typescript`, çalıştırın:

```sh
npm ci
npm run build
npm run client
```

İstemci, kardeş `build/index.js` sunucusunu başlatır; ayrı bir sunucu terminali gerekmez.

#### Python

Şuradan `solution/python`, kurulum talimatlarını
[izleyin](./solution/python/README.md)ve ardından çalıştırın:

```sh
python client.py
```

#### .NET

Kardeş [sunucu projesini](./solution/server/README.md)derleyin, ardından
istemciyi şuradan çalıştırın: `solution/dotnet`:

```sh
dotnet run
```

#### Java

Önce MCP sunucunuzun şu adreste çalıştığından emin olun: `http://localhost:8080`. Ardından istemciyi çalıştırın:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

Alternatif olarak, çözüm klasöründe sağlanan eksiksiz istemci projesini çalıştırabilirsiniz. `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

Şuradan `solution/rust`,
[Rust kurulum kılavuzunu](./solution/rust/README.md)izleyin ve ardından çalıştırın:

```bash
cargo fmt
cargo run
```

## Ödev

Bu ödevde, istemci oluşturmayı öğrenirken edindiklerinizi kullanacak, ancak kendi istemcinizi oluşturacaksınız.

İstemci kodunuzla çağırabileceğiniz bir sunucu aşağıda verilmiştir. Daha ilginç hale getirmek için sunucuya yeni özellikler ekleyip ekleyemeyeceğinize bakın.

### TypeScript

Ödev için mevcut sunucuyu kullanın. Başka bir araç ekleyin, ardından sabitlenmiş istemciyi bu aracı çağıracak şekilde genişletin:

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

İstem eklemeye yönelik örnekler için resmî örneklere bakın: [istemler](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) ve [kaynaklar](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

Ayrıca, nasıl çağrılacağını öğrenmek için şu bağlantıya göz atın: [istemler ve kaynaklar](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

önceki bölümde [basit bir MCP sunucusunu Rust ile nasıl oluşturacağınızı öğrendiniz. Bunun üzerine eklemeler yapabilir veya Rust tabanlı daha fazla MCP sunucusu örneği için şu bağlantıya göz atabilirsiniz:](../../../../03-GettingStarted/01-first-server), [MCP Sunucusu Örnekleri](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## Çözüm

Diller için istemciler **çözüm klasöründe** bulunur. Bazıları bir
yerel sunucu başlatırken Java istemcisi ayrı olarak çalıştırılan bir sunucuya bağlanır.
Özellikler ve kurulum yöntemleri farklıdır; dilinize ait README dosyasındaki talimatları izleyin.

### 📁 Çözüm Yapısı

Çözüm dizininde [bir dil seçin](./solution/README.md). Her çözümün kendi proje dosyaları ve kurulum kılavuzu vardır.
dizini `solution/server` ek bir .NET sunucusu içerir.
Ek bir .NET sunucusu içerir.

### 🚀 Her Çözümün İçeriği

Her dil için sunulan çözümde bir proje veya betik ile bir README bulunur; README
kurulum ve çalıştırma talimatlarını içerir.

### 📖 Çözümleri Kullanma

Bağımlılıkları yüklemek, derlemek ve çalıştırmak için seçtiğiniz dilin README dosyasındaki talimatları
izleyin. **TypeScript örnek çıktısı** bir istem nesnesi ve bir karşılama mesajı içerir
şablonunu, kaynak metnini ve bir araç sonucunu. Örneğin:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

Eksiksiz belgeler ve adım adım yönergeler için bkz.: **[📖 Çözüm Belgeleri](./solution/README.md)**

## 🎯 Eksiksiz Örnekler

Bağımsız bu örnekler farklı istemci işlemlerini gösterir. Hepsi
aynı özellikleri uygulamaz veya aynı aktarım yöntemini kullanmaz.

### Kullanılabilir Eksiksiz Örnekler

| Dil | Dosya | Açıklama |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTP kullanan Java istemcisi |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | Eksiksiz bir C# stdio aktarımını ve otomatik sunucu başlatmayı kullanan istemcisi |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | Araçları, bir kaynağı ve bir istemi gösteren TypeScript istemcisi |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | Kullanılabilir tüm araçları listelemek için sayfalama imleçlerini izleyen eşzamansız Python istemcisi |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | Eşzamansız işlemler için Tokio kullanan güncel Rust istemcisi |

**Bunun yerini ne aldı?:** Yinelenen Rust listesi kaldırıldı; çünkü
eski yaşam döngüsünü ve mevcut olmayan bir kardeş sunucu yolunu kullanıyordu. Çalıştırılabilir
[Rust çözümünü](./solution/rust/README.md), modern keşif yöntemini seçen çözümü kullanın.
Kaldırılan el sıkışma işlemi için [2026-07-28 değişiklik günlüğüne](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
bakın.

### Eksiksiz Örneklerle Başlarken

1. **Tercih ettiğiniz dili seçin** yukarıdaki tablodan
2. **Eksiksiz örnek dosyasını inceleyin** uygulamanın tamamını anlamak için
3. **Örneği çalıştırın** şunu kullanarak [`complete_examples.md`](./complete_examples.md)
   veya Rust çözüm kılavuzunu
4. **Örneği değiştirip genişletin** kendi kullanım durumunuza göre

Bu örnekleri çalıştırma ve özelleştirme hakkında ayrıntılı belgeler için bkz.: **[📖 Eksiksiz Örnekler Belgeleri](./complete_examples.md)**

### 💡 Çözüm ve Eksiksiz Örnekler

| **Çözüm Klasörü** | **Eksiksiz Örnekler** |
|--------------------|--------------------- |
| Derleme dosyalarıyla eksiksiz proje yapısı | Tek dosyalı uygulamalar |
| Bağımlılıklarıyla çalıştırmaya hazır | Odaklanmış kod örnekleri |
| Dile özgü proje | Eğitim amaçlı başvuru kaynağı |
| Dile özgü araçlar | Diller arası karşılaştırma |

Her iki yaklaşım da değerlidir; **çözüm klasörünü** eksiksiz projeler için, **eksiksiz örnekleri** öğrenme ve başvuru için kullanın.

## Önemli Çıkarımlar

Bu bölümde istemcilerle ilgili temel çıkarımlar şunlardır:

- Sunucudaki özellikleri keşfetmek ve çağırmak için kullanılabilir.
- Kendi kendisi başlarken bir sunucuyu da başlatabilir (bu bölümdeki gibi) ancak istemciler çalışan sunuculara da bağlanabilir.
- Önceki bölümde anlatılan Inspector gibi alternatiflerin yanı sıra sunucu özelliklerini denemek için harika bir yoldur.

## Anladıklarınızı kontrol edin

Bir aracı çağırmadan önce araçları neden listelersiniz? Liste, istemciye hangi araçların
kullanılabilir olduğunu ve her aracın hangi girdileri beklediğini bildirir.

## Ek Kaynaklar

- [MCP'de istemci oluşturma](https://modelcontextprotocol.io/quickstart/client)

## Örnekler

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../../../../03-GettingStarted/samples/python)
- [Rust Hesap Makinesi](../../../../03-GettingStarted/samples/rust)

## Sırada Ne Var?

- Sonraki: [LLM ile istemci oluşturma](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
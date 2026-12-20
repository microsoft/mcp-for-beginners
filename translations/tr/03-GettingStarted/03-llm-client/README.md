# LLM ile istemci oluşturma

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Başlangıç. **Tahmini süre:** Kurulum hariç 45–90 dakika
ve hizmetlerin sağlanması. **Ön koşul:** [İstemci oluşturma](../02-client/README.md).
Bazı örnekler harici bir model hizmeti ve kimlik bilgileri gerektirir.

**Öğrenme yolu:** [Önceki: İstemci oluşturma](../02-client/README.md) |
[Sonraki: VS Code](../04-vscode/README.md).

> [!NOTE]
> Java istemci örnekleri Streamable HTTP üzerinden bağlanır:
> `http://127.0.0.1:8080/mcp`Java hesap makinesi sunucusu MCP görüşmesini
> `2026-07-28` eski sürüm geri dönüşü olmadan modern keşif yoluyla gerçekleştirir.

Şimdiye kadar bir sunucu ve bu sunucuyu doğrudan çağıran bir istemci oluşturdunuz. Bu
derste istemciye bir büyük dil modeli (LLM) ekleyeceksiniz. Model
doğal dildeki bir isteği yorumlayıp bir MCP aracı önerebilir; istemci
daha sonra bu araç çağrısını sunucuya gönderir. Yan etkileri olan işlemlere
izin vermeden önce araç çağrılarını gözden geçirin. Python, TypeScript, .NET, Java ve Rust
çözümleri onay ister. Alıştırmada yalnızca güvenilir ve yıkıcı olmayan araçları kullanın.
Aşağıdaki öğretici parçaların tümünde bu onay kontrolleri bulunmaz; koruma içermeyen bir parçayı kopyalamak yerine
bağlantısı verilen eksiksiz çözümleri kullanın.
İstemler, araç tanımları ve bazı örneklerde araç sonuçları model sağlayıcısına gönderilir.
Hassas veriler kullanmayın; sağlayıcının koşullarını ve ücretlerini kontrol edin.

## Genel bakış

Bir istemcinin sunucu araçlarını modele nasıl sunduğunu ve önerilen bir
araç çağrısını nasıl işlediğini öğrenin.

## Öğrenme hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- LLM ile istemci oluşturmak.
- LLM kullanarak bir MCP sunucusuyla sorunsuz etkileşim kurmak.
- İstemci tarafında son kullanıcı deneyimini iyileştirmek.

## Yaklaşım

İstemcinin sunucuyla nasıl etkileşim kuracağı şöyledir:

1. Sunucuya bağlanın ve araçlarını, araçların girdi şemalarını listeleyin.
1. Kullanıcı isteğini ve araç tanımlarını modele gönderin.
1. Model bir araç çağrısı önerirse bu çağrıyı sunucuya gönderin.
1. Sunucunun döndürdüğü sonucu inceleyin.

## Alıştırma: LLM ile istemci oluşturma

Bu alıştırmada istemcimize bir LLM eklemeyi öğreneceğiz.
Bir dil seçin ve bağımlılıklar, komutlar, beklenen davranış ve sorun giderme
bilgileri için bağlantısı verilen çözüm kılavuzunu izleyin. Kod parçacıkları
her adımı gösterir; hepsi tek başına çalışan programlar değildir.

### Model sağlayıcınızı yapılandırın

TypeScript, .NET ve Rust örneklerinde Microsoft Foundry kullanılır.
[Python örneğinde](./solution/python/README.md) OpenAI ile uyumlu bir
sağlayıcı kullanılır; aşağıdaki Java örneğinde ise MiniMax kullanılır. Yalnızca seçtiğiniz dilin gerektirdiği sağlayıcıyı yapılandırın.
sağlayıcıyı yapılandırın.

TypeScript, .NET veya Rust için bir Microsoft Foundry kaynağı oluşturun,
şu örnekteki gibi etkin bir model dağıtın: `gpt-5.1`, ve şu ortam değişkenlerini ayarlayın:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

API çağrılarında dağıtım adını kullanın. Bu ad, temel alınan modelin
adından farklı olabilir. Modeli seçmeden önce
[Microsoft Foundry model kullanımdan kaldırma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
gözden geçirin.

GitHub Models, 30 Temmuz 2026'da kullanımdan kaldırıldı.

### -1- Sunucuya bağlanma

Önce istemcimizi oluşturalım:

#### TypeScript

Şunu kullanın: [çalıştırılabilir TypeScript çözümünü](solution/typescript/README.md) Node.js 26.14.0 ile kullanın. Çözüm `@modelcontextprotocol/client@2.4.0` kullanır ve modern keşfi sabitler:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

Bağımlılıkları yüklemek, sağlayıcıyı yapılandırmak ve eksiksiz istemciyi çalıştırmak için [Python çözüm kılavuzunu](./solution/python/README.md) kullanın:
bağımlılıkları yükleyin, sağlayıcıyı yapılandırın ve eksiksiz istemciyi çalıştırın.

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

Önceki kodda şunları yaptık:

- MCP için gerekli kitaplıkları içe aktardık
- Bir istemci oluşturduk

#### .NET

Örneği çalıştırmadan önce sunucuyu ve istemciyi derlemek için [.NET çözüm kılavuzunu](./solution/dotnet/README.md) kullanın:
örneği çalıştırmadan önce sunucuyu ve istemciyi derleyin.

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

Hesap makinesi sunucusunu şu bölümde açıklandığı gibi başlatın:
[Java çözüm kılavuzu](./solution/java/README.md).

Öncelikle, LangChain4j bağımlılıklarını `pom.xml` dosyanıza eklemeniz gerekir. MCP tümleştirmesini ve OpenAI ile uyumlu MiniMax API'sini etkinleştirmek için şu bağımlılıkları ekleyin:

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

MiniMax API anahtarınızı ve isteğe bağlı olarak uç noktayı ve modeli ayarlayın.
Varsayılan model `MiniMax-M3.1-Flash`; diğer `MiniMax-M3` güncel model için
kullanın. Açıkça belirtilen eski sürüm veya özel `MINIMAX_MODEL_ID` değerleri
olduğu gibi aktarılır; kullanılabilirlik uç noktanıza bağlıdır. Eğer `OPENAI_BASE_URL`
ayarlanmamışsa, `MINIMAX_REGION` şunları destekler: `global_en` ve `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

Bunun yerine uç noktayı bölgeye göre seçmek için şunu atlayın: `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

Ardından Java istemci sınıfınızı oluşturun:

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

Önceki kodda şunları yaptık:

- **LangChain4j bağımlılıklarını ekledik**: MCP tümleştirmesi ve OpenAI ile uyumlu MiniMax API'si için gerekli
- **LangChain4j kitaplıklarını içe aktardık**: MCP tümleştirmesi ve OpenAI sohbet modeli işlevselliği için
- **Bir `ChatModel`**: MiniMax API anahtarınızı, uç noktanızı ve desteklenen model kimliğini kullanacak şekilde yapılandırdık
- **HTTP aktarımını ayarladık**: Şu adresteki MCP sunucusuna bağlanmak için `http://127.0.0.1:8080/mcp` Streamable HTTP kullanarak.
- **Bir MCP istemcisi oluşturduk**: Sunucuyla iletişimi yönetecek
- **LangChain4j'nin yerleşik MCP desteğini kullandık**: LLM'ler ve MCP sunucuları arasındaki tümleştirmeyi basitleştiren

#### Rust

Depoda bulunan [Rust çözümü](./solution/rust/README.md) şunu başlatır:
[ilk-sunucu Rust örneğini](../01-first-server/solution/rust/README.md) bir alt
işlem olarak. Projede bu bağımlılıklar zaten bulunur:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> OpenAI için resmî bir Rust kitaplığı yoktur; ancak `async-openai` crate'i [topluluk tarafından sürdürülen](https://docs.rs/async-openai/latest/async_openai/) ve yaygın olarak kullanılan bir kitaplıktır.

Şunu `src/main.rs` dosyayı açın ve içeriğini aşağıdaki kodla değiştirin:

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

Bu kod, bir MCP sunucusuna ve LLM etkileşimleri için bir Microsoft Foundry model dağıtımına bağlanan bir Rust uygulaması kurar.
bir Microsoft Foundry model dağıtımına bağlanan bir Rust uygulaması kurar.

> [!IMPORTANT]
> Şunları ayarlayın: `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`, ve
> `AZURE_OPENAI_DEPLOYMENT` uygulamayı çalıştırmadan önce.

Harika, şimdi bir sonraki adımda sunucudaki özellikleri listeleyelim.

### -2- Sunucu özelliklerini listeleme

Şimdi sunucuya bağlanıp özelliklerini isteyeceğiz:

#### TypeScript

Araç şemalarının tamamını alın. Modele yalnızca şunları göndermeyin: `properties` öğesini:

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

Eklediklerimiz şöyle:

- Kaynakları ve araçları listeleyip yazdırdık. Araçlar için ayrıca MCP protokolündeki `input_schema` (aracın `inputSchema` şemasını da listeledik;) bunu daha sonra kullanacağız.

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

Önceki kodda şunları yaptık:

- MCP Sunucusunda kullanılabilen araçları listeledik
- Her araç için adını, açıklamasını ve şemasını listeledik. Araçları çağırırken birazdan bu şemayı kullanacağız.

#### Java

Bu öğretici parça onay istemez.
[Java çözümü](./solution/java/README.md) sağlayıcıyı sarmalayarak modelin önerdiği bir aracı çalıştırmadan önce
onay alınmasını sağlar.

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

Önceki kodda şunları yaptık:

- Bir `McpToolProvider` MCP sunucusundaki tüm araçları otomatik olarak keşfedip kaydeden
- araç sağlayıcısı, MCP araç şemaları ile LangChain4j'nin araç biçimi arasındaki dönüştürmeyi dahili olarak gerçekleştirir
- Bu yaklaşım, araçları elle listeleme ve dönüştürme işlemlerini soyutlar

#### Rust

MCP sunucusundan araçları almak için şu `list_tools` yöntemi kullanılır. `main` işlevinizde, MCP istemcisini ayarladıktan sonra aşağıdaki kodu ekleyin:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- Sunucu özelliklerini LLM araçlarına dönüştürme

Sunucu özelliklerini listeledikten sonraki adım, bunları LLM'nin anlayabileceği bir biçime dönüştürmektir. Bunu yaptıktan sonra bu özellikleri LLM'mize araç olarak sunabiliriz.

#### TypeScript

MCP'nin tamamını aktarın `inputSchema` model işlevinin `parameters`olarak. Şunları `type`, `properties`, `required`ve iç içe geçmiş tüm kısıtlamaları koruyun:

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

1. Önce şu dönüştürücü işlevini oluşturalım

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

    Yukarıdaki işlevde `convert_to_llm_tools` bir MCP araç yanıtını alıp LLM'nin anlayabileceği bir biçime dönüştürüyoruz.

2. Şimdi bu işlevden yararlanmak için istemci kodumuzu aşağıdaki gibi güncelleyelim:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    Burada, MCP araç yanıtını daha sonra LLM'ye aktarabileceğimiz bir şeye dönüştürmek için `convert_to_llm_tool` çağrısı ekliyoruz.

#### .NET

1. MCP araç yanıtını LLM'nin anlayabileceği bir şeye dönüştüren kodu ekleyelim

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

Önceki kodda şunları yaptık:

- Bir işlev oluşturduk: `ConvertFrom` bu işlev ad, açıklama ve girdi şemasını alır.
- Bir OpenAI `ChatTool` oluşturduk

2. Şimdi yukarıdaki işlevden yararlanmak için mevcut kodu nasıl güncelleyebileceğimize bakalım:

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

Önceki kodda şunları yaptık:

- MCP araç yanıtını LLM aracına dönüştürecek şekilde işlevi güncelledik. Eklediğimiz kodu vurgulayalım:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

Tamamını aktarın `Tool.JsonSchema` şunu `ConvertFrom`dahil ederek, `type`, `properties`ve `required`. Yalnızca `properties` aktarmak doğrulama kısıtlamalarının kaybolmasına neden olur. Yerel model fikstürü şemanın tamamını doğrular.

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

Önceki kodda şunları yaptık:

- Basit bir `Bot` doğal dil etkileşimleri için arayüz tanımladık
- LangChain4j'nin `AiServices` özelliğini kullanarak LLM'yi MCP araç sağlayıcısına otomatik olarak bağladık
- Çerçeve, araç şeması dönüştürme ve işlev çağırma işlemlerini arka planda otomatik olarak gerçekleştirir
- Bu yaklaşım elle araç dönüştürme gereksinimini ortadan kaldırır; LangChain4j, MCP araçlarını LLM ile uyumlu biçime dönüştürmenin tüm karmaşıklığını üstlenir

#### Rust

MCP araç yanıtını LLM'nin anlayabileceği bir biçime dönüştürmek için araç listesini biçimlendiren bir yardımcı işlev ekleyeceğiz. Aşağıdaki kodu `main.rs` dosyanıza, `main` işlevinin altına ekleyin. Bu işlev, LLM'ye istek gönderirken çağrılacak:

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

Harika, artık kullanıcı isteklerini işleyebilecek şekilde hazırız; sıradaki konu bu.

### -4- Kullanıcı istemi isteğini işleme

Kodun bu bölümünde kullanıcı isteklerini işleyeceğiz.

#### TypeScript

Şu [TypeScript çözümü](./solution/typescript/README.md) doğrulama yapar ve modelin sağladığı bağımsız değişkenler için onay ister.
Aşağıdaki öğretici parça araçları otomatik olarak çağırır; yan etkileri olan araçlarla kullanmayın. Yerel model fikstürünü test etmek için
kullanın; canlı Azure OpenAI çağrıları için
`npm test` kimlik bilgileri gerekir ve bu test kapsamında değildir.
kimlik bilgileri gerekir ve bu test kapsamında değildir.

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

1. LLM'yi çağırmak için gereken bazı içe aktarmaları ekleyelim

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. Şimdi LLM'yi çağıracak işlevi ekleyelim. Bu öğretici parça çağrıları
    otomatik olarak yürütür;
    [Python çözümü](./solution/python/README.md) bunun yerine onay gerektirir.
    Bu örnek şu etkin
    modeli kullanır. Model seçerken `gpt-5.1` şuraya bakın:
    [Microsoft Foundry model kullanımdan kaldırma takvimi](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    uygulamanız için bir model seçerken.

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

    Önceki kodda şunları yaptık:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. Son adım, ana kodumuzu güncelleyelim:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    İşte, son adım buydu; yukarıdaki kodda şunları yapıyoruz:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

Aşağıdaki eğitim parçaları, önerilen araçları onay almadan çalıştırır.
Şunu kullanın [.NET çözümünü](./solution/dotnet/README.md) gözden geçirip onaylamak için
çalıştırmadan önce araç adını ve bağımsız değişkenleri.

1. Bir LLM istem isteği göndermek için biraz kod görelim:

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

    Önceki kodda şunları yaptık:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. Son bir adım: LLM'nin bir işlev çağırmamız gerektiğini düşünüp düşünmediğine bakalım:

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

    Önceki kodda şunları yaptık:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

Kodun tamamı şöyle:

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

Önceki kodda şunları yaptık:

- MCP sunucusu araçlarıyla etkileşim kurmak için basit doğal dil istemleri kullandık
- LangChain4j çerçevesi şu işlemleri otomatik olarak gerçekleştirir:
  - Gerektiğinde kullanıcı istemlerini araç çağrılarına dönüştürme
  - LLM'nin kararına göre uygun MCP araçlarını çağırma
  - LLM ile MCP sunucusu arasındaki konuşma akışını yönetme
- Bu `bot.chat()` yöntemi, MCP araçlarının yürütülmesinden elde edilen sonuçları da içerebilen doğal dil yanıtları döndürür
- Bu yaklaşım, kullanıcıların temel MCP uygulamasını bilmelerine gerek kalmadan sorunsuz bir kullanıcı deneyimi sunar

Tam istemciyi ve `Bot` arayüzünü görmek için şu kaynağa bakın:
[Java çözüm kılavuzu](./solution/java/README.md).

#### Rust

İşin büyük kısmı burada gerçekleşiyor. İlk olarak kullanıcı istemiyle LLM'yi çağıracağız, ardından herhangi bir aracın çağrılması gerekip gerekmediğini görmek için yanıtı işleyeceğiz. Gerekiyorsa bu araçları çağırıp başka araç çağrısı gerekmeyene ve nihai yanıtı alana kadar LLM ile konuşmayı sürdüreceğiz.

Aşağıdaki eğitim parçası, önerilen araçları onay almadan çalıştırır.
Şunu kullanın [Rust çözümünü](./solution/rust/README.md) gözden geçirip onaylamak için
çalıştırmadan önce araç adını ve bağımsız değişkenleri.

Birden fazla LLM çağrısı yapacağız; bu nedenle LLM çağrısını yönetecek bir işlev tanımlayalım. Aşağıdaki işlevi `main.rs` dosyanıza ekleyin:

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

Bu işlev, LLM istemcisini, bir ileti listesini (kullanıcı istemi de dahil olmak üzere), MCP sunucusundaki araçları alır ve LLM'ye bir istek göndererek yanıtı döndürür.

LLM'den gelen yanıt bir dizi `choices`içerir. Sonucu işleyerek herhangi bir `tool_calls` bulunup bulunmadığını görmemiz gerekir. Bu, LLM'nin belirli bir aracın bağımsız değişkenlerle çağrılmasını istediğini anlamamızı sağlar. LLM yanıtını işleyen bir işlev tanımlamak için aşağıdaki kodu `main.rs` dosyanızın sonuna ekleyin:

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

Eğer `tool_calls` varsa, araç bilgilerini çıkarır, araç isteğiyle MCP sunucusunu çağırır ve sonuçları konuşma iletilerine ekler. Ardından LLM ile konuşmayı sürdürür; iletiler asistanın yanıtı ve araç çağrısı sonuçlarıyla güncellenir.

LLM'nin MCP çağrıları için döndürdüğü araç çağrısı bilgilerini çıkarmak üzere, çağrıyı yapmak için gereken her şeyi çıkaran başka bir yardımcı işlev ekleyeceğiz. Aşağıdaki kodu `main.rs` dosyanızın sonuna ekleyin:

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

Tüm parçalar hazır olduğuna göre, artık ilk kullanıcı istemini işleyip LLM'yi çağırabiliriz. Aşağıdakileri eklemek için `main` işlevinizi güncelleyin:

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

Bu kod, iki sayının toplamını isteyen ilk kullanıcı istemiyle LLM'ye bir sorgu gönderir ve araç çağrılarını dinamik olarak işlemek için yanıtı işler.

Harika, başardınız!

## Ödev

Alıştırmadaki kodu kullanarak sunucuya birkaç araç daha ekleyin. Ardından alıştırmadaki gibi bir LLM içeren istemci oluşturun ve sunucunuzdaki tüm araçların dinamik olarak çağrıldığından emin olmak için farklı istemlerle test edin. İstemciyi bu şekilde oluşturmak, son kullanıcıların kesin istemci komutları yerine istemler kullanabilmesini ve herhangi bir MCP sunucusunun çağrıldığından habersiz olmasını sağlayarak harika bir kullanıcı deneyimi sunar.

## Çözüm

[Çözüm](./solution/README.md)

## Önemli Çıkarımlar

- İstemcinize bir LLM eklemek, kullanıcıların MCP sunucularıyla etkileşim kurması için daha iyi bir yol sağlar.
- MCP sunucusu yanıtını, LLM'nin anlayabileceği bir biçime dönüştürmeniz gerekir.

## Anladıklarınızı kontrol edin

Model MCP aracını doğrudan mı yürütür? Hayır. İstemci, modelin
araç seçimini alır ve sunucuyu çağırır. Bazı istemciler sonucu modele
geri gönderir; TypeScript ve .NET örnekleri ise sonucu yazdırır.

## Örnekler

- [Java Hesap Makinesi](../samples/java/calculator/README.md)
- [.NET Hesap Makinesi](../../../../03-GettingStarted/samples/csharp)
- [JavaScript Hesap Makinesi](../samples/javascript/README.md)
- [TypeScript Hesap Makinesi](../samples/typescript/README.md)
- [Python Hesap Makinesi](../../../../03-GettingStarted/samples/python)
- [Rust Hesap Makinesi](../../../../03-GettingStarted/samples/rust)

## Ek Kaynaklar

## Sırada Ne Var?

- Sıradaki: [Visual Studio Code kullanarak bir sunucuyu kullanma](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
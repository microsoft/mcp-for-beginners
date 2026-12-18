# LLMクライアントの作成

このレッスンの対象 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き45～90分
とサービスのプロビジョニング。 **前提条件:** [クライアントの作成](../02-client/README.md).
一部の例では、外部モデルサービスと認証情報が必要です。

**学習の流れ:** [前へ：クライアントの作成](../02-client/README.md) |
[次へ：VS Code](../04-vscode/README.md).

> [!NOTE]
> Javaクライアントの例は、Streamable HTTPを介して接続します。
> `http://127.0.0.1:8080/mcp`。Javaの計算機サーバーは、MCPのネゴシエーションにおいて
> `2026-07-28` レガシー方式へのフォールバックなしで、最新のディスカバリーを使用します。

これまでに、サーバーと、サーバーを直接呼び出すクライアントを作成しました。この
レッスンでは、クライアントに大規模言語モデル（ (LLM) ）を追加します。モデルは
自然言語のリクエストを解釈してMCPツールを提案できます。クライアントは
その後、そのツール呼び出しをサーバーに送信します。副作用を伴う操作を許可する前に、ツール呼び出しを確認してください。
Python、TypeScript、.NET、Java、Rustの各ソリューションでは、承認を求めます。この演習では、信頼できる非破壊的なツールのみを使用してください。
以下の教材用コード断片には、こうした承認チェックがすべて含まれているわけではありません。ガードのないコード断片をコピーせず、リンク先の完全なソリューションを使用してください。
プロンプト、ツール定義、また一部の例ではツールの結果が、
モデルプロバイダーに送信されます。機密データは使用せず、プロバイダーの利用規約と料金を確認してください。
概要
クライアントがサーバーのツールをモデルに提供し、提案されたツール呼び出しを処理する方法を学びます。

## 学習目標

このレッスンを終えると、次のことができるようになります。
LLMを使用するクライアントを作成する。

## LLMを使用してMCPサーバーとシームレスにやり取りする。

クライアント側でエンドユーザーの操作性を向上させる。

- アプローチ
- クライアントがサーバーとやり取りする流れは次のとおりです。
- サーバーに接続し、ツールとその入力スキーマを一覧表示する。

## ユーザーのリクエストとツール定義をモデルに送信する。

モデルがツール呼び出しを提案した場合、その呼び出しをサーバーに送信する。

1. サーバーから返された結果を確認する。
1. 演習：LLMクライアントの作成
1. この演習では、クライアントにLLMを追加する方法を学びます。
1. 言語を1つ選び、依存関係、コマンド、想定される動作、トラブルシューティングについては、リンク先のソリューションガイドに従ってください。コードスニペットは各手順を示すものであり、すべてが単独で実行できるプログラムではありません。

## モデルプロバイダーの構成

TypeScript、.NET、Rustの例ではMicrosoft Foundryを使用します。
Pythonの例
ではOpenAI互換のプロバイダーを使用し、以下のJavaの例ではMiniMaxを使用します。選択した言語に必要なプロバイダーのみを構成してください。
TypeScript、.NET、またはRustの場合は、Microsoft Foundryリソースを作成し、

### などのアクティブなモデルをデプロイして、次の環境変数を設定します。

API呼び出しではデプロイ名を使用します。基盤となるモデル名とは異なる場合があります。モデルを選ぶ前に、
[Microsoft Foundryのモデル廃止スケジュール](./solution/python/README.md) を確認してください。
GitHub Modelsは2026年7月30日に廃止されました。
-1- サーバーに接続する

まず、クライアントを作成しましょう。
Node.js 26.14.0を使用する `gpt-5.1`実行可能なTypeScriptソリューション

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

を使用してください。このソリューションでは
が使われ、最新のディスカバリー方式が固定されています。
[Python](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
依存関係をインストールし、プロバイダーを構成して、完全なクライアントを実行するには、

Pythonソリューションガイド

### に従ってください。

先ほどのコードでは、次のことを行いました。

#### MCPに必要なライブラリをインポートした

クライアントを作成した [.NET](solution/typescript/README.md) を使用してください。例を実行する前に、 `@modelcontextprotocol/client@2.4.0` .NETソリューションガイド

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### に従って、サーバーとクライアントをビルドしてください。

Java [Javaソリューションガイド](./solution/python/README.md) の説明に従って計算機サーバーを起動してください。
まず、LangChain4jの依存関係を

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

ファイルに追加する必要があります。MCP統合とOpenAI互換のMiniMax APIを有効にするには、次の依存関係を追加してください。

- MiniMax APIキーを設定し、必要に応じてエンドポイントとモデルも設定してください。
- デフォルトのモデルは

#### です。ほかの現行モデルには

を使用してください。明示的に指定したレガシー値またはカスタム値は、そのまま渡されます。利用可能かどうかはエンドポイントによって異なります。 [が設定されていない場合、](./solution/dotnet/README.md) は
と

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

#### をサポートします。

代わりにリージョンでエンドポイントを選択するには、
[を省略してください。](./solution/java/README.md).

次に、Javaクライアントクラスを作成します。 `pom.xml` 先ほどのコードでは、次のことを行いました。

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

LangChain4jの依存関係を追加した
MCP統合とOpenAI互換のMiniMax APIに必要です `MiniMax-M3.1-Flash`LangChain4jライブラリをインポートした `MiniMax-M3` MCP統合とOpenAIチャットモデル機能に使用します
を作成した `MINIMAX_MODEL_ID` MiniMax APIキー、エンドポイント、およびサポートされているモデルIDを使用するように構成しました
HTTPトランスポートを設定した `OPENAI_BASE_URL`
Streamable HTTPを使用して、 `MINIMAX_REGION` にあるMCPサーバーに接続します。 `global_en` MCPクライアントを作成した `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

これにより、サーバーとの通信を処理します `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

LangChain4jに組み込まれたMCPサポートを使用した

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

これにより、LLMとMCPサーバーの統合が簡単になります

- **Rust**: チェックイン済みの
- **Rustソリューション**: は、
- **first-server Rustサンプル `ChatModel`**: を子プロセスとして起動します。そのプロジェクトには、次の依存関係がすでに含まれています。
- **OpenAI用の公式Rustライブラリはありませんが、**: クレートは `http://127.0.0.1:8080/mcp` コミュニティによって保守されているライブラリ
- **で、広く利用されています。**: ファイルを開き、内容を次のコードに置き換えてください。
- **このコードは、MCPサーバーとMicrosoft Foundryのモデルデプロイに接続してLLMとやり取りするRustアプリケーションをセットアップします。**: を設定し、

#### と

を設定してから、アプリケーションを実行してください。 [それでは次の手順として、サーバーの機能を一覧表示しましょう。](./solution/rust/README.md) -2- サーバーの機能を一覧表示する
[次に、サーバーに接続して機能を確認します。](../01-first-server/solution/rust/README.md) TypeScript
ツールスキーマをすべて取得してください。モデルに送るのは、それらの

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> だけにしないでください。 `async-openai` Python [追加した内容は次のとおりです。](https://docs.rs/async-openai/latest/async_openai/) リソースとツールを一覧表示し、それらを出力しました。ツールについては、MCPプロトコルにおける

ツールの `src/main.rs` も一覧表示しています。これは後で使用します。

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

.NET
先ほどのコードでは、次のことを行いました。

> [!IMPORTANT]
> MCPサーバーで利用可能なツールを一覧表示した `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`各ツールについて、名前、説明、スキーマを一覧表示した。後者は、まもなくツールを呼び出す際に使用します。
> `AZURE_OPENAI_DEPLOYMENT` Java

この教材用コード断片では承認を求めません。

### Javaソリューション

ではプロバイダーをラップし、モデルが提案したツールを実行する前に承認を必須とします。

#### 先ほどのコードでは、次のことを行いました。

MCPサーバーからすべてのツールを自動検出して登録する `properties` を作成した

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### ツールプロバイダーが、MCPツールスキーマとLangChain4jのツール形式との変換を内部で処理する

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

この方法ではツールの手動での一覧表示と変換処理を抽象化できます

- Rust `input_schema` (MCPサーバーからツールを取得するには、 `inputSchema` メソッドを使用します。) 関数で、MCPクライアントをセットアップした後、次のコードを追加してください。

#### -3- サーバーの機能をLLMツールに変換する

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

サーバーの機能を一覧表示した次の手順は、それらをLLMが理解できる形式に変換することです。そうすれば、これらの機能をLLMにツールとして提供できます。

- TypeScript
- 完全なMCPの

#### をモデル関数の

として渡してください。
[と、ネストされた制約もそのまま保持してください。](./solution/java/README.md) Python
まず、次の変換関数を作成しましょう。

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

上記の関数では、

- MCPツールのレスポンスを受け取り、LLMが理解できる形式に変換します。 `McpToolProvider` 次に、以下のようにこの関数を活用するようクライアントコードを更新しましょう。
- ここでは、後でLLMに渡せる形式にMCPツールのレスポンスを変換するため、
- の呼び出しを追加しています。

#### .NET

MCPツールのレスポンスをLLMが理解できる形式に変換するコードを追加しましょう。 `list_tools` 先ほどのコードでは、次のことを行いました。 `main` 関数を作成した

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### 名前、説明、入力スキーマを受け取る関数です。

MCPツールのJSONスキーマからOpenAIの

#### を作成した。

次に、この関数を活用できるよう既存のコードを更新する方法を見てみましょう。 `inputSchema` 先ほどのコードでは、次のことを行いました。 `parameters`この関数を更新して、MCPツールのレスポンスをLLMツールに変換します。追加したコードを確認しましょう。 `type`, `properties`, `required`完全な

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### を

1. に渡してください。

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

    、 `convert_to_llm_tools` 、および

2. も含めます。

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    だけを渡すと検証制約が失われます。ローカルモデルのフィクスチャで、この完全なスキーマを検証できます。 `convert_to_llm_tool` Java

#### 先ほどのコードでは、次のことを行いました。

1. シンプルな

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

自然言語でのやり取りに使うインターフェイスを定義した

- LangChain4jの `ConvertFrom` を使用して、LLMをMCPツールプロバイダーに自動的にバインドした
- フレームワークがツールスキーマの変換と関数呼び出しを自動的に内部処理する `ChatTool` この方法では手動でのツール変換が不要になります。LangChain4jが、MCPツールをLLM互換形式に変換する複雑な処理をすべて担います

2. Rust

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

MCPツールのレスポンスをLLMが理解できる形式に変換するため、ツール一覧を整形するヘルパー関数を追加します。次のコードを

- ファイル内の

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

関数の下に追加してください。これはLLMへのリクエスト時に呼び出されます。 `Tool.JsonSchema` これで、ユーザーのリクエストを処理する準備が整っていません。次にその方法を見ていきましょう。 `ConvertFrom`-4- ユーザープロンプトのリクエストを処理する `type`, `properties`コードのこの部分では、ユーザーのリクエストを処理します。 `required`TypeScript `properties` この

#### TypeScriptソリューション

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

では検証を行い、モデルが提示した引数について承認を求めます。以下の教材用コード断片はツールを自動的に呼び出すため、副作用を伴うツールには使用しないでください。ローカルモデルのフィクスチャには

- を実行してください。実際のAzure OpenAI呼び出しには `Bot` 認証情報が必要です。このテストでは対象外です。
- Python `AiServices` LLMを呼び出すために必要なインポートを追加しましょう。
- 次に、LLMを呼び出す関数を追加しましょう。この教材用コード断片は呼び出しを自動的に実行します。
- Pythonソリューション

#### では、代わりに承認を必須とします。

この例では、アクティブな `main.rs` モデルを使用します。アプリケーションで使用するモデルを選択する際は、 `main` Microsoft Foundryのモデル廃止スケジュール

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

を確認してください。

### 先ほどのコードでは、次のことを行いました。

LLMを呼び出すために必要なインポートを追加した

#### 次に、LLMを呼び出す関数を追加しましょう。この教材用コード断片は呼び出しを自動的に実行します。

Pythonソリューション [では、代わりに承認を必須とします。](./solution/typescript/README.md) この例では、アクティブなモデルを使用します。
アプリケーションで使用するモデルを選択する際は、Microsoft Foundryのモデル廃止スケジュールを確認してください。
先ほどのコードでは、次のことを行いました。
`npm test` 次に、LLMを呼び出す関数を追加しましょう。この教材用コード断片は呼び出しを自動的に実行します。
Pythonソリューションでは、代わりに承認を必須とします。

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

#### この例では、アクティブなモデルを使用します。

1. アプリケーションで使用するモデルを選択する際は、Microsoft Foundryのモデル廃止スケジュールを確認してください。

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. 先ほどのコードでは、次のことを行いました。
    LLMを呼び出すために必要なインポートを追加した
    [次に、LLMを呼び出す関数を追加しましょう。この教材用コード断片は呼び出しを自動的に実行します。](./solution/python/README.md) Pythonソリューションでは、代わりに承認を必須とします。
    この例では、アクティブな
    モデルを使用します。モデルを選択する際は、 `gpt-5.1` Microsoft Foundryのモデル廃止スケジュール
    [を確認してください。](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    先ほどのコードでは、次のことを行いました。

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

    先ほどのコードでは、次のことを行いました。

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. 最後に、メインコードを更新しましょう。

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    これで最後のステップです。上記のコードでは、次のことを行っています。

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

以下の学習用コードでは、提案されたツールを承認なしで実行します。
次の [.NETソリューションを使用して、](./solution/dotnet/README.md) 実行前に確認・承認する対象は
ツール名と引数です。

1. LLMにプロンプトを送信するコードを見てみましょう。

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

    直前のコードでは、次のことを行いました。

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. 最後に、LLMが関数を呼び出すべきだと判断するか確認しましょう。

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

    直前のコードでは、次のことを行いました。

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

コード全体を以下に示します。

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

直前のコードでは、次のことを行いました。

- MCPサーバーのツールとのやり取りに、シンプルな自然言語のプロンプトを使用しました
- LangChain4jフレームワークが、次の処理を自動的に行います。
  - 必要に応じてユーザープロンプトをツール呼び出しに変換する
  - LLMの判断に基づいて適切なMCPツールを呼び出す
  - LLMとMCPサーバー間の会話の流れを管理する
- この `bot.chat()` メソッドは、MCPツールの実行結果を含む場合がある自然言語の応答を返します
- この方法では、ユーザーが背後にあるMCPの実装を知る必要がなく、シームレスなユーザー体験を実現できます

次を含むクライアント全体と、 `Bot` インターフェースについては、
[Javaソリューションガイド](./solution/java/README.md).

#### Rust

処理の大半はここで行います。最初にユーザープロンプトをLLMに送り、その応答を処理して、ツールを呼び出す必要があるかどうかを確認します。必要であればツールを呼び出し、ツール呼び出しが不要になって最終応答が得られるまで、LLMとの会話を続けます。

以下の学習用コードでは、提案されたツールを承認なしで実行します。
次の [Rustソリューションを使用して、](./solution/rust/README.md) 実行前に確認・承認する対象は
ツール名と引数です。

LLMを複数回呼び出すため、LLMの呼び出しを処理する関数を定義しましょう。次の関数を `main.rs` ファイルに追加します。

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

この関数は、LLMクライアント、メッセージのリスト (（ユーザープロンプトを含む）)、MCPサーバーのツールを受け取り、LLMにリクエストを送信して応答を返します。

LLMからの応答には、 `choices`の配列が含まれます。結果を処理して、 `tool_calls` が含まれているかどうかを確認する必要があります。これにより、LLMが引数を指定して特定のツールを呼び出すよう要求していることがわかります。ツール呼び出しを処理する関数を定義するため、次のコードを `main.rs` ファイルの末尾に追加します。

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

が `tool_calls` 含まれている場合は、ツール情報を取り出し、ツールのリクエストを使ってMCPサーバーを呼び出し、その結果を会話メッセージに追加します。続いてLLMとの会話を続け、アシスタントの応答とツール呼び出しの結果でメッセージを更新します。

LLMがMCP呼び出し用に返すツール呼び出し情報を抽出するため、呼び出しに必要な情報をすべて取り出す別のヘルパー関数を追加します。次のコードを `main.rs` ファイルの末尾に追加します。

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

必要な要素がそろったので、最初のユーザープロンプトを処理してLLMを呼び出せるようになりました。次の `main` 関数に、以下のコードを追加します。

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

これにより、2つの数値の合計を求める最初のユーザープロンプトをLLMに送信し、その応答を処理してツール呼び出しを動的に処理します。

すばらしい、できました！!

## 課題

演習のコードを使って、さらにいくつかのツールを備えたサーバーを構築しましょう。次に、演習と同じようにLLMを使ったクライアントを作成し、さまざまなプロンプトで試して、サーバーのすべてのツールが動的に呼び出されることを確認してください。この方法でクライアントを構築すると、エンドユーザーは決まったクライアントコマンドではなくプロンプトを使えるようになり、MCPサーバーが呼び出されていることを意識せずに、優れたユーザー体験を得られます。

## 解答

[解答](./solution/README.md)

## 重要なポイント

- クライアントにLLMを追加すると、ユーザーがMCPサーバーとより簡単にやり取りできるようになります。
- MCPサーバーの応答を、LLMが理解できる形式に変換する必要があります。

## 理解度を確認する

モデルはMCPツールを直接実行しますか？いいえ。クライアントが
モデルのツール選択を受け取り、サーバーを呼び出します。一部のクライアントは結果を
モデルに返しますが、TypeScriptと.NETの例では結果を出力します。

## サンプル

- [Java電卓](../samples/java/calculator/README.md)
- [.NET電卓](../../../../03-GettingStarted/samples/csharp)
- [JavaScript電卓](../samples/javascript/README.md)
- [TypeScript電卓](../samples/typescript/README.md)
- [Python電卓](../../../../03-GettingStarted/samples/python)
- [Rust電卓](../../../../03-GettingStarted/samples/rust)

## その他のリソース

## 次のステップ

- 次へ： [Visual Studio Codeを使用してサーバーを利用する](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
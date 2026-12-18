# クライアントの作成

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップ時間を除き45～90分。
**前提条件:** [最初のサーバー](../01-first-server/README.md).

**学習の流れ:** [前へ：最初のサーバー](../01-first-server/README.md) |
[次へ：LLMを使うクライアント](../03-llm-client/README.md).

クライアントは、MCPサーバーと直接通信してリソース、ツール、プロンプトを要求する、カスタムアプリケーションまたはスクリプトです。サーバーと対話するためのグラフィカルインターフェイスを提供するインスペクターツールとは異なり、自分でクライアントを作成すると、プログラムによる自動化された対話が可能になります。これにより開発者は、MCPの機能を独自のワークフローに統合し、タスクを自動化して、特定のニーズに合わせたカスタムソリューションを構築できます。

## 概要

このレッスンでは、Model Context Protocolにおけるクライアントの概念を紹介します (MCP) エコシステムについて学びます。独自のクライアントを作成し、MCPサーバーに接続する方法を習得します。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- クライアントでできることを理解する。
- 独自のクライアントを作成する。
- クライアントをMCPサーバーに接続してテストし、サーバーが期待どおりに動作することを確認する。

## クライアントの作成に必要なこと

クライアントを作成するには、次のことが必要です。

- <strong>適切なライブラリをインポートする</strong>. 前回と同じライブラリを使いますが、使用する構成要素は異なります。
- <strong>クライアントをインスタンス化する</strong>. クライアントのインスタンスを作成し、選択したトランスポート方式に接続します。
- <strong>一覧表示するリソースを決める</strong>. MCPサーバーにはリソース、ツール、プロンプトが用意されています。どれを一覧表示するかを決める必要があります。
- <strong>クライアントをホストアプリケーションに統合する</strong>. サーバーの機能が分かったら、それをホストアプリケーションに統合します。これにより、ユーザーがプロンプトやその他のコマンドを入力したときに、対応するサーバー機能が呼び出されます。

これから行うことの概要が分かったところで、次は例を見てみましょう。

### 最初に送るリクエストは？

では `2026-07-28` は、 `initialize` ハンドシェイクも、必須の初回呼び出しもありません。
各リクエストにはプロトコルバージョンとクライアントの機能が含まれるため、 `_meta`,
次のどちらも最初のリクエストとして有効です。

| 最初のリクエスト | クライアントがこれを選ぶ場合 | サーバーが返す内容 |
| --- | --- | --- |
| `server/discover` | ほかの処理をする前に、サポートされているバージョンとサーバーの機能を知りたい。 | `supportedVersions`、機能、サーバー情報。 |
| `tools/list` (またはその他の通常のリクエスト) | 使用するバージョンはすでに決まっている。 | 通常の結果、または `-32022` バージョンが間違っている場合は、サポートされているバージョン。 |

サーバーは実装しなければなりません `server/discover`。クライアントは呼び出してもかまいません。以下の
例のいくつかでは、最初に探索を行います。これは各クライアントの選択であり、
プロトコル上の規則ではありません。 `first-request-without-discovery` の手順は、
[3.17のワイヤートランスクリプトで](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 実際のサーバーで
もう一方の順序も機能することを確認できます。

ローカルコードやプロセス権限を使った任意の練習をしたい場合は、
[Pythonのstdioコード検索演習を](./solution/python/code-lookup/README.md).
試してください。使い捨てのリポジトリを使用し、モデルやクラウドアカウントは必要ありません。

### クライアントの例

このクライアントの例を見てみましょう。

### TypeScript

この完全なクライアントは、 `solution/typescript` の後、 `npm ci` から実行します。 `npm run build`:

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

リポジトリに含まれるクライアントの `for...in` ループは、リソース名ではなくリソースのインデックスを出力します。
サーバーに具体的なリソースがない場合、リソースのインデックスは出力されません。
テンプレートは別に一覧表示されます。

## 演習：クライアントの作成

前述のとおり、コードを一緒に書き進めてもかまいません。ここでは時間をかけてコードを説明します。
言語を1つ選んでください。以下のコード例は順に積み重ねていきます。Pythonの場合は、
一覧表示と呼び出しのコードを、接続済みの `async with`
ブロック内に、終了する前に記述してください。リンク先の解答には完全なファイルが用意されています。

### -1- ライブラリをインポートする

クライアントとトランスポートのライブラリをインポートします。 **stdio**, では、クライアントが
ローカルサーバーを起動し、標準入力と標準出力を通じてメッセージをやり取りします。
別の場所でホストされているサーバーについては、
[Streamable HTTPを](../06-http-streaming/README.md)参照してください。旧式のHTTP+SSE
トランスポートは非推奨です。新しい実装では使用しないでください。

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

Javaでは、前の演習で作成したMCPサーバーに接続するクライアントを作成します。 [MCPサーバー入門](../../../../03-GettingStarted/01-first-server/solution/java)で使用したのと同じJava Spring Bootプロジェクト構成を使い、新しいJavaクラス `SDKClient` を作成して、 `src/main/java/com/microsoft/mcp/sample/client/` フォルダーに次のインポートを追加してください。

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

次の依存関係を `Cargo.toml` ファイルに追加する必要があります。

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

次に、クライアントコードで必要なライブラリをインポートできます。

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

それでは、インスタンス化に進みましょう。

### -2- クライアントとトランスポートのインスタンス化

トランスポートとクライアントのインスタンスを作成します。

#### TypeScript

リビジョンを明示的に固定してください。 `connect()` は `server/discover`を実行します。このバージョンを提供しないサーバーでは、暗黙的にダウングレードせずに失敗します。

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

この例では、 `StdioServerParameters` がサーバープロセスを指定します。
`main` はクライアントを接続して探索リクエストを送り、応答を検証し、
サーバーが通知した機能を取り込みます。エントリーポイントは `main`
で実行されます。 `asyncio.run`.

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

上記のコードでは、次のことを行いました。

- 必要なライブラリをインポートしました。
- stdioトランスポートを作成し、クライアントを作成しました `mcpClient`。後者は、MCPサーバーの機能を一覧表示したり呼び出したりするために使います。

引数は、コンパイル済みのサーバーDLLを指定します。このクライアントを実行する前に、隣接する
[サーバープロジェクトを](./solution/server/README.md) ビルドしてください。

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

上記のコードでは、次のことを行いました。

- Streamable HTTPトランスポートを設定するmainメソッドを作成しました。接続先は `http://localhost:8080`です。サーバーのデフォルトMCPエンドポイントと通信します。 `/mcp`.
- トランスポートをコンストラクターパラメーターとして受け取るクライアントクラスを作成しました。
- 公式SDKの `io.modelcontextprotocol.modern` パッケージから同期クライアントを作成し、探索を行います。 `2026-07-28`.
- を使用してください。 `HttpClientMcpTransport` リクエストごとのStreamable HTTP用です。レガシーな初期化やプロトコルセッションは必要ありません。

#### Rust

リポジトリに含まれるRustクライアントは、 `03-GettingStarted/01-first-server/solution/rust`からサーバーを起動します。探索には `2026-07-28` を唯一の優先バージョンとして使用します。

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

### -3- サーバーの機能を一覧表示する

プログラムを実行すると接続できるクライアントができました。しかし、実際には機能を一覧表示していないので、次にその方法を見ていきましょう。

#### TypeScript

サーバーが通知する機能を確認します。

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

ここでは、利用可能なリソース、 `list_resources()` ツール、 `list_tools` を一覧表示して出力します。

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

以下はサーバー上のツールを一覧表示する例です。各ツールについて、その名前を出力します。

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

上記のコードでは、次のことを行いました。

- を呼び出して `client.tools().list()` サーバーのツールを取得しました。
- すべてのツールに関する情報（名前、説明、入力スキーマなど）を含む `ListToolsResult` を受け取りました。

プロトコルでは、 `ping`はもう定義されていません。バージョンのサポートや機能を確認するには、 `server/discover`.

これで、すべての機能を取得できました。では、どのようなときに使うのでしょうか。このクライアントはとてもシンプルです。つまり、機能を使いたいときに明示的に呼び出す必要があります。次の章では、大規模言語モデル（LLM）を利用できる、より高度なクライアントを作成します。まずは、サーバーの機能を呼び出す方法を見ていきましょう。

#### Rust

の `main` 関数では、クライアントの接続後にサーバー情報を読み取り、いくつかの機能を一覧表示します。 `initialize` ハンドシェイクはありません。各リクエストにプロトコルのメタデータが含まれます。

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- 機能を呼び出す

機能を呼び出すには、適切な引数を指定する必要があります。また、呼び出す機能の名前が必要な場合もあります。

#### TypeScript

挨拶を読み取り、レビュー用のプロンプトを取得して、加算を呼び出します。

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

上記のコードでは、次のことを行いました。

- というリソースを `greeting` を使って呼び出しました。 `read_resource`.
- というツールを `add` を使って呼び出しました。 `call_tool`.

#### .NET

1. ツールを呼び出すコードを追加しましょう。

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. 結果を出力するには、次のコードで処理します。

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

上記のコードでは、次のことを行いました。

- 最新のSDKの `client.tool(...).arguments(...).call()` ビルダーを使って計算ツールを呼び出しました。
- 各ツール呼び出しでは、ツール名と、そのツールで必要な引数の `Map` を指定します。
- サーバーのツールは、特定のパラメーター名を想定しています (。たとえば、数学演算では「a」「b」です。).
- 結果は `CallToolResult` サーバーからの応答を含むオブジェクトとして返されます。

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

### -5- クライアントを実行する

クライアントを実行するには、ターミナルで次のコマンドを入力します。

#### TypeScript

から `solution/typescript`次を実行します。

```sh
npm ci
npm run build
npm run client
```

クライアントが隣接する `build/index.js` サーバーを起動するため、別のターミナルでサーバーを起動する必要はありません。

#### Python

から `solution/python`その
[セットアップ手順に](./solution/python/README.md)従ってから、次を実行します。

```sh
python client.py
```

#### .NET

隣接する [サーバープロジェクトを](./solution/server/README.md)ビルドしてから、
クライアントを実行します。 `solution/dotnet`:

```sh
dotnet run
```

#### Java

まず、MCPサーバーが `http://localhost:8080`で実行中であることを確認してください。その後、クライアントを実行します。

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

または、解答フォルダーに用意されている完全なクライアントプロジェクトを実行できます。 `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

から `solution/rust`に従って
[Rustセットアップガイドに](./solution/rust/README.md)進み、その後次を実行します。

```bash
cargo fmt
cargo run
```

## 課題

この課題では、クライアント作成で学んだことを活用して、独自のクライアントを作成します。

クライアントコードから呼び出せるサーバーを用意しました。さらに面白くするために、サーバーに機能を追加できるか試してみてください。

### TypeScript

課題にはこのサーバーを使用してください。ツールをもう1つ追加し、固定されたクライアントを拡張してそのツールを呼び出します。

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

公式の例で、 [プロンプト](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) と [リソースの追加方法を確認してください。](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

また、 [プロンプトとリソースの](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### 呼び出し方については、こちらのリンクも確認してください。

Rust [前のセクション](../../../../03-GettingStarted/01-first-server)では、RustでシンプルなMCPサーバーを作成する方法を学びました。そのサーバーを引き続き拡張することも、こちらのリンクでRustベースのMCPサーバーの例を確認することもできます。 [MCPサーバーの例](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## 解答

解答の <strong>フォルダー</strong> には言語ごとのクライアントが含まれています。一部は
ローカルサーバーを起動し、Javaクライアントは別途起動したサーバーに接続します。
機能やセットアップ方法は異なるため、使用する言語のREADMEに従ってください。

### 📁 解答の構成

使用する言語を [解答の一覧](./solution/README.md)から選んでください。各解答には
それぞれのプロジェクトファイルとセットアップガイドがあります。 `solution/server` ディレクトリには、
追加の.NETサーバーが含まれています。

### 🚀 各解答に含まれるもの

言語ごとの解答には、プロジェクトまたはスクリプトとREADMEが含まれています。READMEには
セットアップと実行手順が記載されています。

### 📖 解答の使用方法

選択した言語のREADMEに従って依存関係をインストールし、ビルドして実行します。
クライアントを **TypeScriptの出力例には、** プロンプトオブジェクトと挨拶が含まれています。
テンプレート、リソーステキスト、ツールの結果。たとえば、

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

完全なドキュメントと手順については、次を参照してください。 **[📖 ソリューションのドキュメント](./solution/README.md)**

## 🎯 完全なサンプル

これらの単独で動作するサンプルは、さまざまなクライアント操作を紹介しています。すべてが
同じ機能を実装しているわけでも、同じトランスポートを使用しているわけでもありません。

### 利用可能な完全なサンプル

| 言語 | ファイル | 説明 |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | Streamable HTTPを使用するJavaクライアント |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | stdioトランスポートとサーバーの自動起動を使用する完全なC# クライアント |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ツール、リソース、プロンプトを紹介するTypeScriptクライアント |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ページネーションのカーソルに従って利用可能なすべてのツールを一覧表示する非同期Pythonクライアント |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | 非同期処理にTokioを使用する最新のRustクライアント |

**この内容に置き換わったもの:** 重複していたRustの一覧は、
レガシーなライフサイクルと存在しない兄弟サーバーのパスを使用していたため削除されました。実行可能な
[Rustソリューション](./solution/rust/README.md)を使用してください。最新の検出方式が選択されます。
削除されたハンドシェイクについては、 [2026-07-28の変更履歴](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
を参照してください。

### 完全なサンプルを使って始める

1. <strong>好みの言語を選び</strong> 上の表から
2. <strong>完全なサンプルファイルを確認して</strong> 実装の全体像を把握しましょう
3. <strong>サンプルを実行し</strong> 次を使用します： [`complete_examples.md`](./complete_examples.md)
   またはRustソリューションガイド
4. <strong>サンプルを変更・拡張して</strong> 具体的なユースケースに合わせましょう

これらのサンプルの実行とカスタマイズに関する詳細なドキュメントは、次を参照してください。 **[📖 完全なサンプルのドキュメント](./complete_examples.md)**

### 💡 ソリューションと完全なサンプルの違い

| <strong>ソリューションフォルダー</strong> | <strong>完全なサンプル</strong> |
|--------------------|--------------------- |
| ビルドファイルを含む完全なプロジェクト構成 | 単一ファイルでの実装 |
| 依存関係を含み、そのまま実行可能 | 要点に絞ったコード例 |
| 言語固有のプロジェクト | 学習用リファレンス |
| 言語固有のツール | 言語間の比較 |

どちらのアプローチにも価値があります。完全なプロジェクトには <strong>ソリューションフォルダー</strong> を、学習やリファレンスには <strong>完全なサンプル</strong> を使用してください。

## 重要なポイント

この章でクライアントについて押さえておくべきポイントは次のとおりです。

- サーバーの機能を検出したり呼び出したりするために使用できます。
- 自身の起動時にサーバーを起動できます (（この章の例のように）) ただし、稼働中のサーバーにも接続できます。
- 前の章で説明したInspectorなどの代替手段と並べて、サーバーの機能を試すのに最適です。

## 理解度を確認する

ツールを呼び出す前に一覧表示するのはなぜですか？一覧によって、クライアントは利用可能なツールと、各ツールが求める入力を
把握できます。

## その他のリソース

- [MCPでクライアントを構築する](https://modelcontextprotocol.io/quickstart/client)

## サンプル

- [Java電卓](../samples/java/calculator/README.md)
- [.NET電卓](../../../../03-GettingStarted/samples/csharp)
- [JavaScript電卓](../samples/javascript/README.md)
- [TypeScript電卓](../samples/typescript/README.md)
- [Python電卓](../../../../03-GettingStarted/samples/python)
- [Rust電卓](../../../../03-GettingStarted/samples/rust)

## 次のステップ

- 次へ： [LLMを使ったクライアントの作成](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
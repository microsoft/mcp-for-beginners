# stdioトランスポートを使用するMCPサーバー

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 初級。 **所要時間の目安:** セットアップを除き45～90分。
**前提条件:** [最初のサーバー](../01-first-server/README.md).

**学習の流れ:** [前へ：VS Code](../04-vscode/README.md) |
[次へ：Streamable HTTP](../06-http-streaming/README.md).

クライアントがローカルのサーバープロセスを起動する場合は **stdio** を使用します。別の場所でホストされるサーバーには、認証
**Streamable HTTP** を使用します
とHTTPセキュリティ制御を備えています。どちらのトランスポートも、常にもう一方より安全
または高速というわけではありません。デプロイ境界に応じて選択してください。

stdioトランスポートは、子プロセスの標準
入力と出力を介してMCPメッセージを転送します。レガシーなHTTP+SSEトランスポートは非推奨ですが、これは
現在のStreamable HTTPにおけるSSEレスポンスが非推奨になったという意味ではありません。

## 概要

このレッスンでは、stdioトランスポートを使用してMCPサーバーを構築し、利用する方法を学びます。

## 学習目標

このレッスンを終えると、次のことができるようになります。

- stdioトランスポートを使用してMCPサーバーを構築する。
- Inspectorを使用してMCPサーバーをデバッグする。
- Visual Studio Codeを使用してMCPサーバーを利用する。
- クライアント管理のローカルプロセスにはstdioを、ホスト型サーバーにはHTTPを選択する。


## stdioトランスポートの仕組み

stdioトランスポートは、MCP仕様における2つの標準トランスポートのうちの1つです
`2026-07-28`。仕組みは次のとおりです。

- <strong>シンプルな通信</strong>: サーバーは標準入力からJSON-RPCメッセージを読み取り (`stdin`) 標準出力にメッセージを送信します (`stdout`).
- <strong>プロセスベース</strong>: クライアントはMCPサーバーをサブプロセスとして起動します。
- <strong>メッセージ形式</strong>: メッセージは、改行で区切られた個別のJSON-RPCリクエスト、通知、またはレスポンスです。
- <strong>ログ</strong>: サーバーはUTF-8文字列を標準エラー出力に書き込んでもかまいません (`stderr`) （ログ記録のため）。

### 主な要件：
- メッセージは改行で区切らなければならず、埋め込み改行を含めてはなりません
- サーバーは、 `stdout` 有効なMCPメッセージではない内容を
- クライアントはサーバーの `stdin` 有効なMCPメッセージではない内容を

### TypeScript

この [TypeScriptの例](#typescript-stdio-server-example) では、従来のハンドシェイク接続ではなく、最新の
サービスエントリを使用します。

### Python

この [Pythonの演習](#step-1-create-a-basic-stdio-server) では、SDK 1.xの `MCPServer`
(という `FastMCP` を作成し)、デコレーターでツールを登録して
stdioトランスポートを起動します `server.run(transport="stdio")`.

### .NET

この断片ではトランスポートを設定します。以下の完全な例では、さらに
クラスを `Tools` 定義します。

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

従来のHTTP+SSEトランスポートを使用するサーバーとは異なり、stdioサーバーは次の特徴があります。

- WebサーバーのセットアップやHTTPエンドポイントが不要
- クライアントによってサブプロセスとして起動される
- stdin/stdoutストリームを介して通信する
- 実装とデバッグがより簡単

## 演習：stdioサーバーの作成

サーバーを作成する際は、次の2点を念頭に置く必要があります。

- クライアントはサーバーをサブプロセスとして起動し、stdin/stdoutを介して通信するため、WebサーバーやHTTPエンドポイントは不要です。
- stdoutはJSON-RPCメッセージ用に予約されているため、すべてのログはstderrに出力する必要があります。

## 演習：シンプルなMCP stdioサーバーの作成

この演習では、MCPクライアントから呼び出せるツールを備えたローカルstdioサーバーを作成します。

### 前提条件

- Python 3.10以降
- MCP Python SDK： `pip install "mcp[cli]>=2.3.0,<3"`
- 非同期プログラミングの基本的な理解

## 非推奨のSSE方式との主な違い

ここでいう非推奨の方式とは、レガシーなHTTP+SSEトランスポートを指し、
Streamable HTTPで使用されるSSEレスポンス形式のことではありません。

**stdioトランスポート (現在の標準):**

- シンプルなサブプロセスモデル - クライアントがサーバーを子プロセスとして起動
- stdin/stdoutを介してJSON-RPCメッセージで通信
- HTTPサーバーのセットアップが不要
- ローカルサーバープロセス用のネットワークリスナーが不要
- デバッグと開発がより簡単

**HTTP+SSEトランスポート** (非推奨になった時期：
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- SSEエンドポイントを備えたHTTPサーバーが必要
- Webサーバー基盤を含む複雑なセットアップ
- HTTPエンドポイントに関する追加のセキュリティ上の考慮事項
- Webベースの用途では、現在はStreamable HTTPに置き換えられています

### stdioトランスポートを使用したサーバーの作成

stdioサーバーを作成するには、次の手順が必要です。

1. <strong>必要なライブラリをインポートする</strong> - MCPサーバーのコンポーネントとstdioトランスポートが必要です
2. <strong>サーバーインスタンスを作成する</strong> - サーバーの機能を定義します
3. <strong>ツールを定義する</strong> - 公開する機能を追加します
4. <strong>トランスポートを設定する</strong> - stdio通信を構成します
5. <strong>サーバーを実行する</strong> - サーバーを起動し、メッセージを処理します

順を追って作成していきましょう。

### ステップ1：基本的なstdioサーバーを作成する

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### ステップ2：ツールを追加する

次の関数を `server.py` の前に `if __name__ == "__main__"`
ブロックを追加してください。そうしないと、関数が登録される前にサーバーが起動します。

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### ステップ3：サーバーを実行する

コードを次の名前で保存し `server.py` 、コマンドラインから実行します。

```bash
python server.py
```

サーバーが起動し、stdinからの入力を待ちます。stdioトランスポートを介してJSON-RPCメッセージで通信します。

### ステップ4：Inspectorでテストする

MCP Inspectorを使用してサーバーをテストできます。

1. Inspectorを起動： `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. を選択し <strong>最新の</strong> プロトコル時代を選択してサーバーに接続します
3. 作成したツールをテストします

## stdioサーバーのデバッグ

### MCP Inspectorの使用

MCP Inspectorは、MCPサーバーのデバッグとテストに役立つツールです。stdioサーバーでの使い方は次のとおりです。

1. **Inspectorを実行する**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. <strong>最新のプロトコルモードを選択して接続し</strong>, サーバーをテストします。
   - サーバーの機能を確認する
   - さまざまなパラメーターでツールをテストする
   - JSON-RPCメッセージを監視する
   - 接続の問題をデバッグする

npmレジストリでInspector 2.18.0を入手できない場合は、
[CLIをソースからビルドする方法](../13-mcp-inspector/README.md#installation).

### を参照してください。

Inspectorは独自のサーバープロセスを起動します。VS Codeのデバッグ起動では別のプロセスが開始されるため、
そのブレークポイントではInspectorのサーバーを監視できません。
stderrログを使用するか、クライアントによって起動されたプロセスに
デバッガーをアタッチしてください。

### よくあるデバッグのヒント

- ログ記録には `stderr` を使用してください。MCPメッセージ用に予約されている `stdout` には絶対に書き込まないでください
- すべてのJSON-RPCメッセージが改行区切りであることを確認する
- 複雑な機能を追加する前に、まずシンプルなツールでテストする
- Inspectorを使用してメッセージ形式を確認する

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## stdioサーバーをClaude Desktopに接続する

MCP stdioサーバーを構築したら、そのMCPクライアントがサーバーのプロトコルバージョンに対応している場合、
別のホストとしてClaude Desktopに接続できます。
Copilotを使用するVS Codeについては、
[VS Codeのレッスン](../04-vscode/README.md) に従ってください。

### 設定

1. **MCPサーバーのエントリを** に追加します `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) または `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)。ファイルがない場合は作成し、既存のエントリは保持してください。
   例のパスをサーバーの絶対パスに置き換えます。

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   を `command` サーバーの依存関係をインストールした環境のPython実行ファイルに設定します。
   Windowsのパスではバックスラッシュを
   のように `\\` JSON内でエスケープしてください。

2. **Claudeを再起動する**: 新しいサーバー設定を読み込むため、Claudeを終了して再び開きます。

3. <strong>接続をテストする</strong>: Claudeとの会話を開始し、サーバーのツールを使ってみてください。
   - 「greetingツールを使って挨拶してくれますか？」
   - 「15と27の合計を計算して」
   - 「サーバー情報を教えて」

### TypeScript stdioサーバーの例

リポジトリに含まれる [TypeScriptのソリューション](solution/typescript/README.md) では、これら4つのツールを実装しています。完全なエントリーポイントは次のとおりです。

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### .NET stdioサーバーの例

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## まとめ

この更新されたレッスンでは、次の方法を学びました。

- 現在の **stdioトランスポートを使用してローカルMCPサーバーを構築する**
- 非推奨のHTTP+SSEトランスポートとstdioおよびStreamable HTTPの違いを理解する
- MCPクライアントから呼び出せるツールを作成する
- MCP Inspectorを使用してサーバーをデバッグする
- stdioサーバーをVS CodeおよびClaudeと連携させる

stdioを使用すれば、ローカルの子プロセス用にHTTPリスナーを開く必要はありません。ただし、認可、
安全なツール設計、またはリモートデプロイ向けの最新HTTPトランスポートに取って代わるものではありません。
。


## 演習：stdioサーバーをテストする

stdioサーバーを作成できたので、正しく動作するかテストしましょう。

### 前提条件

1. Inspector 2.18.0を使用するため、Node.jsとnpmが利用できること。
2. サーバーコードを次の名前で保存します `server.py`.

### Inspectorでテストする

1. **サーバーと一緒にInspectorを起動する**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **Webインターフェースを開き**, 最新のプロトコルモードを選択して接続します。

3. <strong>ツールをテストする</strong>: 
   - 次の `get_greeting` ツールをさまざまな名前で試します
   - 次の `calculate_sum` ツールをさまざまな数値でテストします
   - 次の `get_server_info` ツールを呼び出してサーバーのメタデータを確認します

4. <strong>通信を監視する</strong>: Inspectorには、クライアントとサーバー間でやり取りされるJSON-RPCメッセージが表示されます。

### 確認できる内容

サーバーが正しく起動すると、次の内容が表示されます。
- Inspectorに一覧表示されるサーバー機能
- テスト可能なツール
- 正常に行われるJSON-RPCメッセージのやり取り
- インターフェースに表示されるツールのレスポンス

### よくある問題と解決方法

**サーバーが起動しない:**
- すべての依存関係がインストールされているか確認します。 `pip install "mcp[cli]>=2.3.0,<3"`
- Pythonの構文とインデントを確認する
- コンソールにエラーメッセージがないか確認する

**ツールが表示されない:**
- デコレーターが `@server.tool()` 付いていることを確認する
- ツール関数が `main()`
- の前に定義されているか確認する

**サーバーが正しく設定されているか確認する:**
- 接続の問題
- サーバーがstdioトランスポートを正しく使用していることを確認する
- ほかのプロセスが干渉していないか確認する

## Inspectorコマンドの構文を確認する

サーバーにローカルツールを追加し、複数の入力でテストしてください。外部APIを呼び出す
場合は、機密データを送信しないようにし、その
レスポンスを信頼できないものとして扱ってください。
## 解答

[解答](./solution/README.md) 動作するコードを使った解答例を示します。

## 重要なポイント

この章の重要なポイントは次のとおりです。

- stdioトランスポートは、ローカルMCPサーバーに推奨される方式です。
- stdioトランスポートを使用すると、標準入力および標準出力ストリームを介してMCPサーバーとクライアントがシームレスに通信できます。
- InspectorとVisual Studio Codeのどちらも使用してstdioサーバーを直接利用できるため、デバッグと統合が簡単です。

## 理解度を確認する

stdioサーバーは診断ログをどこに書き込むべきですか？stderrを使用します。stdoutは
クライアントに送信するMCPメッセージ用です。

## サンプル 

- [Java電卓](../samples/java/calculator/README.md)
- [.NET電卓](../../../../03-GettingStarted/samples/csharp)
- [JavaScript電卓](../samples/javascript/README.md)
- [TypeScript電卓](../samples/typescript/README.md)
- [Python電卓](../../../../03-GettingStarted/samples/python) 

## 次のステップ

stdioトランスポートを使用したMCPサーバーの構築方法を学んだので、さらに高度なトピックを見ていきましょう。

- <strong>次へ</strong>: [MCPによるHTTPストリーミング (Streamable HTTP)](../06-http-streaming/README.md) - リモートサーバーでサポートされるもう1つのトランスポート方式について学ぶ
- <strong>応用</strong>: [MCPセキュリティのベストプラクティス](../../02-Security/README.md) - MCPサーバーにセキュリティを実装する
- <strong>本番環境</strong>: [デプロイ戦略](../09-deployment/README.md) - 本番環境向けにサーバーをデプロイする

## その他のリソース

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 現行の仕様
- [MCP SDKドキュメント](https://github.com/modelcontextprotocol) - 各言語のSDKリファレンス
- [コミュニティのサンプル](../../06-CommunityContributions/README.md) - コミュニティによるその他のサーバー例

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
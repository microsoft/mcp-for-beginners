# MCP stdio サーバー - .NET ソリューション

このレッスンでは、 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 公式のC# SDK 2.4.1を対象とします。

## 概要

このソリューションは HTTP リスナーを開くのではなく、標準入力と標準出力を介して通信します。SDK はディスカバリー、リクエストごとのバージョンおよび機能のメタデータ、さらに `resultType` フィールドを実装しています。

## 学習内容

stdio サーバーを起動し、4 つのツールを確認します。

## 前提条件

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) Inspector 2.18.0 用
- .NET の依存性注入に関する基本的な理解
- 次の [stdio のレッスン](../../README.md).

## セットアップ手順

このディレクトリから次のコマンドを実行します。

### 手順 1: 依存関係を復元する

```bash
dotnet restore
```

### 手順 2: プロジェクトをビルドする

```bash
dotnet build
```

## サーバーの実行

stdio サーバーは、以前の HTTP ベースのサーバーとは実行方法が異なります。Web サーバーを起動する代わりに、stdin/stdout を介して通信します。

```bash
dotnet run
```

<strong>重要</strong>: サーバーが停止したように見えますが、これは正常です! stdin からの JSON-RPC メッセージを待っています。
サーバーは受け取った名前と数値を stderr に記録します。機密情報を含まない
例を使い、ログを共有する前に内容を確認してください。

## サーバーのテスト

自動チェックを行う場合は、 [.NET のテスト手順](../../../tests/dotnet/README.md) 完全なリポジトリのクローンで実行してください。これらの手順では、プロトコルのバージョンを固定し、 `2026-07-28` ディスカバリーと 4 つすべてのツールをテストします。

### 方法 1: MCP Inspector を使用する (推奨)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

これにより、次のことができます。
1. サーバーをサブプロセスとして起動する
2. テスト用の Web インターフェースを開く
3. すべてのサーバーツールを対話的にテストする

### 方法 2: コマンドラインから直接テストする

対話型 UI を開かずにツールを一覧表示します。

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

npm レジストリに固定バージョンの Inspector がない場合、
[.NET のテスト手順](../../../tests/dotnet/README.md) ソースからビルドする方法を
説明しています。 `--protocol-era modern` CLI の古い
デフォルト設定を避けるには、

### 利用可能なツール

サーバーは次のツールを提供します。

- **add_numbers(a, b)**: 2 つの数値を加算します
- **multiply_numbers(a, b)**: 2 つの数値を乗算します
- **get_greeting(name)**: 名前に合わせた挨拶を生成します
- **get_server_info()**: サーバーに関する情報を取得します

C# のメソッドは、 `AddNumbers`, `MultiplyNumbers`などと呼ばれます。MCP C# SDK はこれらを snake_casesnake_case で公開するため、ツールを呼び出す際はこれらの名前を使ってください。

### Claude Desktop でのテスト

このサーバーを Claude Desktop で使うには、次の設定を `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

追加してください。まずビルドし、コンパイル済み DLL の絶対パスを指定してください。Claude
Desktop はこのフォルダーからサーバーを起動しないためです。これにより、ビルド出力が
stdio プロトコルのストリームに混入するのも防げます。

## プロジェクト構成

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## トランスポートの選択

このコンソールアプリケーションは、 `Host.CreateApplicationBuilder()` と `WithStdioServerTransport()`を使用します。ネットワークサービスには、別途用意された [Streamable HTTP のサンプル](../../../06-http-streaming/solution/dotnet/README.md)を使用してください。これは ASP.NET Core と `app.MapMcp()`.

**従来方式に関する注意:** HTTP+SSE は非推奨です。Streamable HTTP は引き続きサポートされていますが、非推奨の HTTP+SSE 方式と同じトランスポートではありません。

## 開発機能

- <strong>依存性注入</strong>: サービスとログ記録を完全に DI でサポート
- <strong>構造化ログ</strong>: を使用して stderr に適切にログを記録 `ILogger<T>`
- <strong>ツール属性</strong>: を使用した簡潔なツール定義 `[McpServerTool]` 属性
- <strong>非同期処理のサポート</strong>: すべてのツールが非同期処理に対応
- <strong>エラー処理</strong>: 適切なエラー処理とログ記録

## 開発のヒント

- ログ記録には `ILogger` を使用してください (stdout には絶対に直接書き込まないでください)
- テストの前に `dotnet build` を使ってビルドしてください
- Inspector でテストして視覚的にデバッグしてください
- すべてのログは stderr に出力されます。 `Program.cs` は `LogToStandardErrorThreshold = LogLevel.Trace` を設定します。コンソールロガーのデフォルトの出力先は stdout です
- サーバーは正常なシャットダウンシグナルを処理します

このソリューションでは、.NET と現行の MCP
仕様を使用した stdio トランスポートを紹介します。

## トラブルシューティング

Inspector がサーバーを起動できない場合は、 `dotnet build` 処理が完了していることと、
上記のパスにコンパイル済み DLL が存在することを確認してください。

## 理解度チェック

サーバーのログを stderr に出力すべきなのはなぜですか？stdout はクライアントとの MCP メッセージの送受信に使われるためです。

## まとめ

サーバーは HTTP ポートを開かずに、stdio を介してツール呼び出しを処理します。

## 次のステップ

次は [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
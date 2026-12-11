# このサンプルを実行する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) と公式のC# SDK 2.4.1。

モデルをローカルの計算サーバーに接続する.NETクライアントを実行します。

## 学習内容

MCPツールをモデルのツール定義に変換し、選択されたツールを実行する方法。

## 前提条件

> [!NOTE]
> 次のような稼働中のモデルをデプロイし、 `gpt-5.1` Microsoft Foundryで
> そのエンドポイント、APIキー、デプロイ名を設定します。
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

以下を使用します。 [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15).
リポジトリ全体をクローンし、このディレクトリからコマンドを実行してください。プロバイダーへの
リクエストには料金が発生する場合があります。固定の算術プロンプトとツール定義は
モデルプロバイダーに送信されます。変更する場合は、機密情報を含まない例を使用してください。
ツール呼び出しの引数が出力されるため、共有する前に出力を確認してください。

MCPクライアントでは、プロトコルバージョンを固定しているため、 `2026-07-28` ツールの検出やリクエストごとのメタデータが、従来のハンドシェイクに暗黙にフォールバックすることはありません。OpenAIクライアントはモデルを直接呼び出します。このサンプルでは、サーバーから開始するMCPサンプリングは使用しません。

## サーバーをビルドする

クライアントは、コンパイル済みの.NETサーバーを `02-client/solution/server`から起動するため、先にビルドしてください：

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## ライブラリをインストールする

```sh
dotnet restore
```

これにより、OpenAI .NETクライアントとModel Context Protocol SDKがインストールされます。

## 実行する

```sh
dotnet run
```

モデルが `add` ツールを選択したら、その名前と引数を確認し、
入力して `y` 承認します。拒否した場合や、対話形式でない入力の場合は、安全側に倒して失敗します。出力は
次のようになることがあります。モデルの選択と応答は異なる場合があります。

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

クライアントはサーバーのツール一覧を取得し、その定義をモデルに渡します。
モデルがツールを選択すると、結果を出力します。このサンプルでは、
ツールの結果をモデルに送り返して、追加の応答を生成することはありません。

## クラウド認証情報なしでテストする

リポジトリ全体をクローンしたうえで、 [.NETのテスト手順](../../../tests/dotnet/README.md)に従ってください。テストスイートはローカルのモックモデルエンドポイントを起動し、生成されたツール定義を確認するとともに、対話形式でないツール呼び出しが拒否されることを検証します。クラウドへの呼び出しは行わず、認証情報も必要ありません。

Microsoft Foundryで実際に実行するには、認証情報と稼働中のデプロイが必要です。
モックでは、クラウドの認証やモデルの利用可否は検証されません。

## トラブルシューティング

クライアントがサーバーを起動できない場合は、 `dotnet build` サーバーディレクトリで
が完了していることを確認してください。プロバイダーのエラーが発生した場合は、エンドポイント、デプロイ名、
およびAPIキーを同じターミナルで確認してください。キーを共有しないでください。

## 理解度チェック

オフラインのモックで、クラウドのデプロイへのアクセスを検証できますか？いいえ。
クラウドへのリクエストを行わずに、クライアントとMCPサーバーをテストします。

## まとめ

クライアントはMCPツールの定義をモデルに渡し、サーバーを呼び出します。

## 次のステップ

次に進み、 [VS Codeでサーバーを使用する方法を確認してください。](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
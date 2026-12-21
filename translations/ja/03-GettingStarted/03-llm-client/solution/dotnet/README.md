# このサンプルを実行する

このレッスンの対象は [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) および公式の C# SDK 2.4.1。

モデルをローカルの計算機サーバーに接続する .NET クライアントを実行します。

## 学習内容

MCP ツールをモデルのツール定義に変換し、選択されたツールを実行する方法。

## 前提条件

> [!NOTE]
> 次のようなアクティブなモデルをデプロイし、 `gpt-5.1` Microsoft Foundry で
> そのエンドポイント、API キー、デプロイ名を設定します。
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

次を使用します： [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (ランタイム 10.0.15).
リポジトリ全体をクローンし、このディレクトリからコマンドを実行してください。プロバイダーへの
リクエストには料金が発生する場合があります。固定の算術プロンプトとツール定義は
モデルプロバイダーに送信されます。内容を変更する場合は、機密情報を含まない例を使用してください。
ツール呼び出しの引数は出力されるため、共有する前に内容を確認してください。

MCP クライアントでは、プロトコルのバージョンを固定しているため、 `2026-07-28` ツールの検出やリクエストごとのメタデータが、気付かないうちにレガシーのハンドシェイクにフォールバックすることはありません。OpenAI クライアントはモデルを直接呼び出します。このサンプルでは、サーバー起点の MCP サンプリングは使用しません。

## サーバーをビルドする

クライアントは、コンパイル済みの .NET サーバーを次の場所から起動するため、 `02-client/solution/server`まずビルドしてください：

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## ライブラリをインストールする

```sh
dotnet restore
```

これにより、OpenAI .NET クライアントと Model Context Protocol SDK がインストールされます。

## 実行する

```sh
dotnet run
```

ツールを選択するモデルを使い、 `add` その名前と引数を確認して、
承認するには `y` を入力します。拒否した場合、または対話形式で入力できない場合は、安全のため処理が失敗します。出力は
次のようになります。モデルの選択や応答は異なる場合があります。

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

クライアントはサーバーのツールを一覧表示し、その定義をモデルに渡し、
モデルがツールを選択すると結果を出力します。このサンプルでは、
ツールの結果をモデルに返して次の応答を生成することはありません。

## クラウド認証情報なしでテストする

リポジトリ全体のクローンから、 [.NET のテスト手順](../../../tests/dotnet/README.md)に従ってください。テストスイートはローカルのモックモデルエンドポイントを起動し、生成されたツール定義を確認するとともに、非対話型のツール呼び出しが拒否されることを検証します。クラウドへの呼び出しは行わず、認証情報も必要ありません。

Microsoft Foundry で実際に実行するには、認証情報とアクティブなデプロイが必要です。
モックでは、クラウドの認証やモデルの利用可能性は検証されません。

## トラブルシューティング

クライアントがサーバーを起動できない場合は、 `dotnet build` がサーバーディレクトリで完了していることを確認してください。プロバイダーのエラーについては、同じターミナルでエンドポイント、デプロイ名、
および API キーを確認してください。キーは共有しないでください。
理解度を確認する

## オフラインのモックでクラウドデプロイへのアクセスを検証できますか？いいえ。

クラウドへのリクエストを行わずに、
クライアントと MCP サーバーをテストします。

## まとめ

クライアントは MCP ツールの定義をモデルに渡し、サーバーを呼び出します。

## 次のステップ

次に進み、 [VS Code でサーバーを使用する](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
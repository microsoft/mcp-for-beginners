# C# HTTP経由の電卓

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 公式C# SDK 2.4.1を使用します。

を使用します [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(ランタイム 10.0.15) と、リポジトリ全体のクローンを使用します。SDKはソフトウェアを構築するためのツールと
ライブラリのセットです。自動テストでは
Module 03とヘルパーを共有するため、このディレクトリだけをコピーしても不十分です。

これは [実践的な実装レッスン](../../README.md),
の一つで、セットアップとダウンロードを除いて所要時間は60～120分です。まず、
[最初のサーバー](../../../03-GettingStarted/01-first-server/README.md) のレッスンを
完了し、.NETプロジェクトの実行方法を学んでください。
電卓をHTTP経由で実行し、そのツールを呼び出して、リモートアクセスに必要な
追加の制御機能を確認します。

標準入出力経由で起動するサーバーとは異なり/出力 (`stdio`)、このサンプルは
HTTP経由でローカルにリッスンします。ネットワークトランスポートだからといって、サーバーを
リモートに公開しても安全とは限りません。

この `src/Calculator` 以前のサンプルの算術ツールを再利用し
さらに `next_five_prime_numbers`を追加します。これは `ModelContextProtocol.AspNetCore`
HTTPリクエストを処理します。素数判定ヘルパーはツールとして
公開されません。

この [Aspire](https://aspire.dev/get-started/what-is-aspire/) プロジェクトは
ローカルサーバーを連携させ、ダッシュボードを提供します。Aspireは電卓を直接実行するために必須ではありません。
。

ディスカバリーを使うと、クライアントはサーバーがサポートする機能を把握できます。SDKは
ディスカバリーと個別のリクエストを処理します。各リクエストにはプロトコルの詳細と
必要なHTTP `Mcp-Method`/`Mcp-Name` ヘッダーが含まれます。ヘッダーとは、HTTPリクエストに
付加される情報です。現在のプロトコルでは、接続レベルのセッションは確立されません。
。

## Azureなしでビルドしてテストする

リポジトリのルートから実行します。

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

テストでは算術演算を確認し、ループバックHTTP経由で公式SDKクライアントを使用します。これは
自分のマシン内にとどまります。サーバーを検出し、すべてのツールを一覧表示して呼び出し、
エラーとHTTPヘッダーを確認します。また、クライアントが結果を再利用できるかどうかを示す
キャッシュフィールドも確認します。サーバーはリソースやプロンプトを
公開しません。

テストスイートは、まず `Calculator` を直接起動し、次にAspire AppHostを起動して
割り当てられたHTTPアドレス経由で同じ確認を繰り返します。

ポータブルSDKを使用している場合は、 `DOTNET_HOST_PATH` に実行ファイルを設定し、 `DOTNET_ROOT` にインストールディレクトリを設定して、そのディレクトリを現在のプロセスの `PATH`の先頭に追加します。Aspireの子プロセスは `dotnet`; `DOTNET_ROOT` だけではSDK実行ファイルは選択されません。マシン全体の `PATH`.

想定される概要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aspireを使わずに電卓だけを実行するには、このディレクトリから次のコマンドを使用します。

```shell
dotnet run --project src/Calculator --launch-profile http
```

既定のアドレスは `http://127.0.0.1:5058/mcp`です。サーバーが受け付けるのは、設定されたローカルのHost名とアドレスだけです。
ヘッダーは、 `Origin` ブラウザーリクエストを開始したページのスキーム、ホスト、ポートを示します。リクエストでは
このヘッダーが
省略される場合があります。指定する場合は、リクエストのスキームと `Origin`アドレスが一致していなければなりません。これは認証のないローカルデモです。リモートにデプロイする前に、
認可と
適切なオリジンポリシーを追加してください。
をデプロイ先のホスト名に `AllowedHosts` 設定してください。
のままにしないでください。 `*`.

テスト中はターミナルを開いたままにし、サーバーを停止するにはCtrl+Cを押します。
ポートが使用中の場合は、別のプロセスを停止するか、別のループバックポートを
設定し、クライアントでも同じポートを使用してください。ビルドでSDKエラーが報告された場合は、
必要なSDKを確認してください。 `dotnet --list-sdks` を確認してください。

## サーバーをローカルで起動する

1. ターミナルで、 `04-PracticalImplementation/samples/csharp` ディレクトリに移動します。
1. 次のコマンドを実行してサーバーを起動します。

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   この `http` プロファイルにはHTTPS証明書は不要です。代わりに既定の `https` プロファイルを使用するには、まず次のコマンドで.NET開発証明書を信頼してください。 `dotnet dev-certs https --trust`.

1. ターミナルに表示されたログインリンクを使ってAspireダッシュボードを開きます。
   の **Resources** 一覧で、次のエンドポイントURLを確認します。 `calc-mcp`ポートは
   単独サーバーのポートと異なる場合があります。

   ![実行中の電卓とそのエンドポイントを表示するAspireダッシュボードのスクリーンショット。](../../../../../translated_images/ja/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP InspectorでStreamable HTTPをテストする

を使用します。 [Node.js 26.14.0](https://nodejs.org/) と
[ソースからビルドしたInspector CLI](../../README.md#inspector-cli-setup)を使用します。
単独の電卓を実行した状態で、2つ目のPowerShellターミナルを開き、
`INSPECTOR_CLI` セットアップの説明に従って設定し、次を実行します。

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

一覧には5つのツールが含まれ、素数呼び出しは次を返します。 `[11,13,17,19,23]`.
実際のダッシュボードのエンドポイントを使い、 `/mcp` を末尾に追加してAspireを
テストします。接続に失敗した場合は、サーバーが実行中であることと、
ポートが一致していることを確認してください。

## VS CodeのGitHub Copilot Chatでテストする

単独サーバーを実行した状態で、VS CodeのCopilotハーネスを選択します。
次を実行します。 **Chat: Open Customizations**, を選択し、 **MCP Servers**, を選択してから、 **Add Server**.
を選択します。HTTPサーバーを選び、 `http://127.0.0.1:5058/mcp`を入力します。
workspace-root `.mcp.json` の保存先が表示されたらそれを選ぶか、 **Global** >
**Copilot Global** を個人用の設定先として選びます。

または、この項目をワークスペースルートの `mcpServers` オブジェクトに追加します。
`.mcp.json` またはCopilotのユーザー設定に追加します。既存の項目は保持してください。
ファイルの場所とセットアップについては、 [設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を参照してください。

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

古い `.vscode/mcp.json` は、エディターが管理する `servers` 形式を使用します。
ローカル互換性のため、条件を満たす定義はCopilotに転送される場合がありますが、
Copilotハーネスはそのファイルを直接読み込みません。

チャットで「6780の後に続く素数を3つ」と尋ね、プロンプトが表示されたらツール呼び出しを承認します。
返された値を確認してください。ツールは素数を5つ返すため、
アシスタントは最初の3つを選ぶ必要があります。ツールを利用できない場合は、
サーバーが実行中であることを確認し、 **MCP Servers**.
でサーバーの状態を調べてください。
「111の後に続く素数を7つ」と尋ねたり、「24個のロリポップを子ども3人で均等に分ける方法」を尋ねたりして、
アシスタントがどのツールを使うか確認することもできます。

## Azureへのデプロイを検討する

ローカルテストではAzureへのデプロイや、クラウドへの実際の呼び出しは行いません。デプロイにより
料金が発生する場合があります。このデモを一般にアクセス可能にする前に認可を設定し、
クラウドでの動作は別途確認してください。

同梱の `azure.yaml` にはAzure Container Appsへのデプロイ方法が記載されていますが、
ローカルサンプルにはリモート認証や認可の仕組みはありません。
そのまま公開したり、デプロイ例のURLを自分のものとして使用したりしないでください。
に従い、 [リモートデプロイのチェックリスト](../../README.md#secure-a-remote-deployment),
に沿ってアクセス制御を設定・確認し、リソースをプロビジョニングする前に
クリーンアップの準備をしてください。

## 次のステップ

**確認事項:** HTTPアドレスがあれば、呼び出し元はこれらのツールを使用できますか？いいえ。
HTTPはリクエストを運びますが、リモートからアクセスできるサーバーには、呼び出し元を
認証し、その操作を認可する仕組みも必要です。

HTTPサーバーは算術ツールをローカルに公開します。HTTPだけでは、それらを
リモートユーザーから保護できません。 [レッスンの演習](../../README.md#exercise)
に戻るか、 [ベストプラクティス](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
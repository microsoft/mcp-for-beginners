# C# HTTP経由の電卓

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) 公式のC# SDK 2.4.1を対象としています。

以下を使用します： [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(ランタイム 10.0.15) およびリポジトリ全体のクローン。SDKはソフトウェアの構築に使うツールと
ライブラリのセットです。自動テストでは、
Module 03とヘルパーを共有するため、このディレクトリだけをコピーしても不十分です。

これは、 [実践的な実装レッスン](../../README.md),
の選択肢の1つで、セットアップとダウンロードを除いて60～120分かかります。まず、
[最初のサーバー](../../../03-GettingStarted/01-first-server/README.md) のレッスンを完了し、
.NETプロジェクトの実行方法を学んでください。
電卓をHTTP経由で実行し、そのツールを呼び出して、リモートアクセスに必要な
追加の制御を確認します。

標準入力/出力 (`stdio`)経由で起動するサーバーとは異なり、この例では
ローカルでHTTPをリッスンします。ネットワークトランスポートを使うだけでは、サーバーをリモートに公開しても
安全とは限りません。

この `src/Calculator` プロジェクトでは、以前のサンプルの算術ツールを再利用し、
さらに `next_five_prime_numbers`を追加しています。HTTPリクエストの処理には `ModelContextProtocol.AspNetCore`
を使用します。素数判定ヘルパーはツールとして公開せず、プライベートにしています。素数ツールが受け付ける開始数は最大1,000,000で、それを超える値を指定するとツールエラーが返されます。負の入力の場合、検索は2から始まります。
各リクエストで確認する候補は最大1,000個で、キャンセルにも対応しているため、
極端な入力でも検索が無制限に続くことはありません。
各リクエストで確認する候補は最大1,000個で、キャンセルにも対応しているため、
極端な入力でも検索が無制限に続くことはありません。

この [Aspire](https://aspire.dev/get-started/what-is-aspire/) プロジェクトは
ローカルサーバーを統括し、ダッシュボードを提供します。Aspireは電卓を直接実行するために必須ではありません。
電卓を直接実行するためにAspireは必須ではありません。

ディスカバリーを使うと、クライアントはサーバーがサポートする機能を確認できます。SDKはディスカバリーと独立したリクエストを処理します。各リクエストにはプロトコルの詳細と、必要な
HTTPヘッダーが含まれます。ヘッダーとは、HTTPリクエストに
付加される情報です。現在のプロトコルでは、 `Mcp-Method`/`Mcp-Name` 接続レベルのセッションは確立されません。
現在のプロトコルでは、
接続レベルのセッションは確立されません。

## Azureを使わずにビルドとテストを行う

リポジトリのルートから実行します：

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

テストでは算術処理を確認し、ループバックHTTP経由で公式SDKクライアントを使います。これは自分のマシン内にとどまります。
サーバーを検出し、すべてのツールを一覧表示して呼び出し、エラーとHTTPヘッダーを確認します。
また、キャッシュフィールドも確認します。これは、クライアントが結果を再利用できるかどうかを示します。
サーバーはリソースやプロンプトを公開しません。
サーバーはリソースやプロンプトを公開しません。

テストスイートはまず `Calculator` を直接起動し、次にAspire AppHostを起動して、
割り当てられたHTTPアドレス経由で同じ確認を繰り返します。

ポータブルSDKを使用している場合は、 `DOTNET_HOST_PATH` をその実行ファイルに、 `DOTNET_ROOT` をインストールディレクトリに設定し、そのディレクトリを現在のプロセスの `PATH`の先頭に追加してください。Aspireの子プロセスは `dotnet`; `DOTNET_ROOT` を単独で呼び出しますが、これだけではSDK実行ファイルは選択されません。マシン全体の `PATH`.

設定は変更しないでください。予想される概要：

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aspireを使わずに電卓だけを実行するには、このディレクトリから次のコマンドを使います：

```shell
dotnet run --project src/Calculator --launch-profile http
```

既定のアドレスは `http://127.0.0.1:5058/mcp`です。サーバーが受け付けるのは、設定されたローカルのHost名とアドレスのみです。
ヘッダーは、ブラウザーリクエストを開始したページの `Origin` スキーム、ホスト、ポートを示します。ブラウザーリクエストには
が含まれない場合があります。指定されている場合は、リクエストのスキームと
アドレスが一致している必要があります。これは認証のないローカルデモです。リモートにデプロイする前に、認証と `Origin`適切なオリジンポリシーを追加してください。
適切なオリジンポリシーを追加してください。
適切なオリジンポリシーを追加してください。
をデプロイ先のホスト名に設定し、 `AllowedHosts` ではなく
デプロイ先のホスト名を指定してください。 `*`.

テスト中はターミナルを開いたままにし、サーバーを停止するにはCtrl+Cを押してください。ポートが使用中の場合は、他のプロセスを停止するか、
別のループバックポートを設定してから、クライアントでも同じポートを使ってください。ビルドでSDKエラーが報告された場合は、
必要なSDKが
であることを確認してください。 `dotnet --list-sdks` 必要なSDKが

## ローカルでサーバーを起動する

1. ターミナルで、 `04-PracticalImplementation/samples/csharp` ディレクトリに移動します。
1. 次のコマンドを実行してサーバーを起動します：

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   この `http` プロファイルではHTTPS証明書は不要です。代わりに既定の `https` プロファイルを使う場合は、まず次のコマンドで.NET開発証明書を信頼してください： `dotnet dev-certs https --trust`.

1. ターミナルに表示されたログインリンクを使ってAspireダッシュボードを開きます。
   の <strong>リソース</strong> 一覧で、 `calc-mcp`のエンドポイントURLを確認します。ポートは
   スタンドアロンサーバーのポートと異なる場合があります。

   ![実行中の電卓とそのエンドポイントが表示されたAspireダッシュボードのスクリーンショット。](../../../../../translated_images/ja/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## MCP InspectorでStreamable HTTPをテストする

を使用します。 [Node.js 26.14.0](https://nodejs.org/) と、
[ソースからビルドしたInspector CLI](../../README.md#inspector-cli-setup)を使います。
スタンドアロンの電卓を実行した状態で、2つ目のPowerShellターミナルを開き、セットアップ手順に従って
`INSPECTOR_CLI` を設定してから、次を実行します：

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

一覧には5つのツールが含まれます。素数呼び出しは `[11,13,17,19,23]`.
を返します。 `/mcp` を使って実際のダッシュボードエンドポイントを指定し、Aspireをテストする場合は
を末尾に追加してください。接続に失敗する場合は、サーバーが実行中で、
ポートが一致していることを確認してください。

## VS CodeのGitHub Copilot Chatでテストする

スタンドアロンサーバーを実行した状態で、VS CodeのCopilotハーネスを選択します。
を実行し、 **Chat: Open Customizations**, を選択して、 **MCP Servers**, 、 **Add Server**.
の順に選択します。HTTPサーバーを選び、 `http://127.0.0.1:5058/mcp`を入力します。
workspace-root `.mcp.json` が提示された場合は保存先として選択するか、 **Global** >
**Copilot Global** を個人用の設定として選択します。

または、次のエントリをワークスペースルートの `mcpServers` オブジェクト、
`.mcp.json` またはCopilotのユーザー設定に追加します。既存のエントリは保持してください。
ファイルの場所とセットアップについては、 [設定リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を参照してください：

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

旧式の `.vscode/mcp.json` では、エディター管理の `servers` 形式を使用します。
ローカル互換性のため、条件を満たす定義はCopilotに転送される場合がありますが、
Copilotハーネスはそのファイルを直接読み取りません。

チャットで「6780の後に続く素数を3つ」と依頼し、求められた場合はツール呼び出しを承認します。
返された値を確認してください。ツールは素数を5つ返すため、アシスタントは最初の3つを選ぶ必要があります。
ツールが利用できない場合は、サーバーが実行中であることを確認し、
サーバーの状態を確認してください。 **MCP Servers**.
設定を追加しただけでは、ツール呼び出しが機能することは確認できません。
また、111の後に続く素数を7つ尋ねたり、24個のロリポップを3人の子どもで均等に分ける方法を尋ねたりして、
アシスタントがどのツールを使うか確認できます。

## Azureへのデプロイを検討する

ローカルテストではAzureにデプロイせず、クラウドへの実際の呼び出しも行いません。デプロイには料金が発生する場合があります。
このデモをインターネットからアクセス可能にする前に認証を設定し、クラウド上での動作は別途確認してください。
クラウド上での動作は別途確認してください。

含まれている `azure.yaml` ではAzure Container Appsへのデプロイについて説明していますが、
ローカルサンプルにはリモート認証や認可の仕組みはありません。
そのまま公開したり、デプロイ例のURLを自分のものとして使ったりしないでください。
の [リモートデプロイのチェックリスト](../../README.md#secure-a-remote-deployment),
に従い、アクセス制御を設定して検証し、リソースをプロビジョニングする前に、
リソースのクリーンアップ方法を決めてください。

## 次のステップ

**確認：:** HTTPアドレスがあれば、呼び出し元はこれらのツールを使えるのでしょうか？いいえ。
HTTPはリクエストを運びます。リモートからアクセスできるサーバーには、呼び出し元の
認証と、操作の認可も必要です。

HTTPサーバーは算術ツールをローカルに公開します。HTTPだけでは、リモートユーザーに対するセキュリティは確保されません。
そのため、 [レッスンの演習](../../README.md#exercise)
に戻るか、 [ベストプラクティス](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
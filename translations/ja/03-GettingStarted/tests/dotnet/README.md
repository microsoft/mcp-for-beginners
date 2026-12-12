# ローカルで .NET サンプルをテストする

このレッスンでは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
公式の C# SDK 2.4.1 を使用します。

## 学習内容

この任意の中級者向けリファレンスは、
[テストとデバッグ](../../08-testing/README.md).
の一部で、セットアップ時間を除き、所要時間の目安は45～90分です。
サンプルをビルドし、5つのサーバーを対象にローカルチェックを1回実行して、
ツールの結果と稼働中のモデルのテスト結果を見分けられるようになります。

## 前提条件

「 [.NET 最初のサーバー](../../01-first-server/solution/dotnet/README.md).
」を完了してください。クライアント、ツール、トランスポートについて復習するには、
[コア概念](../../../01-CoreConcepts/README.md).
を参照してください。リポジトリ全体をクローンし、PowerShell 7 と
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(ランタイム 10.0.15)を使用してください。ランタイムだけではサンプルをビルドできません。

SDK が `PATH`にない場合は、 `DOTNET_HOST_PATH` をその `dotnet`
実行ファイルに、 `DOTNET_ROOT` をインストール先のディレクトリに設定してください。

## チェックの仕組み

「 <em>スモークテスト</em> 」では、いくつかの基本的な操作をエンドツーエンドで確認します。このテストではまず、
コンパイル済みの Debug アセンブリ (DLL)を起動し、各サーバーの機能を検出して、
そのツールを呼び出します。モデルのリクエストにはローカルの代替実装が応答するため、クラウドの
認証情報は必要ありません。

## ビルドして実行する

### ステップ1：サンプルをビルドする

リポジトリのルートから、次の PowerShell ブロックを実行します。

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### ステップ2：スモークテストを実行する

同じターミナルで次を実行します。

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

実行が成功すると、最後の2行は次のようになります。

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell で SDK が見つからない場合は、 `& $dotnet --list-sdks` を実行して、
`10.0.404`を確認してください。DLL が見つからない場合は、リポジトリのルートからステップ1を再実行します。
ランナーが探すのは `bin/Debug/net10.0`であり、Release ビルドではありません。

## テストの対象

クライアントは `2026-07-28` を要求し、古いバージョンへのフォールバックは行いません。
クライアントは `server/discover` を使用して各サーバーがサポートする機能を調べ、 `tools/list`
ツールを一覧表示し、 `tools/call` それぞれを呼び出します。また、テストでは
結果の型、キャッシュ情報、順序の再現性、未サポートの
バージョンエラー (`-32022`)も確認します。HTTP リクエストにはルーティング情報が含まれるため、
旧式の初期化ハンドシェイクやセッションヘッダーは必要ありません。

算術の単体テストでは、素数やゼロ除算も含め、計算機を直接テストします。基本クライアントでは
と表示される必要があります。 `Result: Sum 4`モデルクライアントでは、
代替実装が `add`の呼び出しを要求します。対話形式での承認がない場合、
クライアントは MCP サーバーに送信する前に呼び出しを拒否します。

ランナーは実際の `02-client/client_example_csharp.cs`
を一時プロジェクトでコンパイルし、実際の stdio サーバーに対して実行します。

SDK のバージョンアップで変わる可能性のある動作を固定するため、3つのコントラクトチェックを行います。
各チェックではプロセス内のサーバーとクライアントを実行し、通信上の JSON を読み取ります。

- **プロトコルの固定.** クライアントの `McpClientOptions.ProtocolVersion` を
  `2026-07-28` に設定すると、そのバージョンが各リクエストの `_meta`に送信されます。サーバーが
  のみをサポートしている場合、 `2025-11-25`へのフォールバックは行わず、エラーになります。
  `initialize`.
- **null 許容の構造化出力.** ツールの出力 `null` スキーマで必須とされる
  メンバーを `null`として記述し、スカラー `null` の結果は
  受け入れられます。 `null` これを許可しないスキーマでは拒否されます。
- **注釈付きコンテンツ.** コンテンツの `annotations` (audience と priority) および
  resource-link `icons` が往復処理されます。不明な audience ロールは拒否されます。

null 許容と注釈付きコンテンツのチェックは、C# SDK 2.4.0 では失敗します。このバージョンでは
必須の `null` メンバーが削除され、注釈付きコンテンツに対して `-32603` が返されていました。バージョン
2.4.1 で両方の問題が修正されました。

これらのサーバーが公開するのはツールであり、リソースやプロンプトではありません。このテストスイートでは、
稼働中のクラウド呼び出し、Docker、デプロイ、対話型エディター、ネイティブの
事前コンパイル (スタンドアロン実行ファイルのビルド).
は確認しません。認証情報や有料サービスは必要ありません。

## Inspector CLI のチェック

個々の結果を自分で調べるには、Node.js 26.14.0 LTS と
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
を使用してください。この任意の手順は SDK のテストとは別です。

「 `--protocol-era modern` を渡すと、このレッスンのプロトコルをテストできます。
ではなく、コンパイル済みの DLL を起動してください。そうすることで `dotnet run` ビルド出力が接続に表示されないようにできます。レジストリに指定バージョンの Inspector がない場合は、古いバージョンではなく、対応するソースリリースを使用してください。
指定された Inspector
のバージョンがレジストリにない場合は、古いバージョンではなく、対応するソースリリースを使用してください。

「 [Inspector のソースからのビルドガイド](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
」に従ってバージョンを確認します。その PowerShell セッションでは、 `$inspector` に
ビルドした CLI ファイルの絶対パスが格納されています。このリポジトリのルートに戻り、最初のサーバーのツールを一覧表示して、
を呼び出します。 `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

一覧には `add`が含まれ、呼び出しはテキスト `Sum 6`を返します。HTTP の場合は、まず
HTTP サンプルを起動し、実行ファイルと DLL の引数を
`http://127.0.0.1:3001/mcp --transport http`に置き換えてください。ツール名は `add_numbers`;
で、その結果テキストは `6`です。CLI の JSON 出力では、ツールデータは `result`.
にラップされています。これらのコマンドでは、対話型の Inspector UI は確認しません。

## ネイティブ依存関係のスキャン

プロジェクトと依存パッケージを確認するには、
ステップ1と同じ PowerShell セッションを使用します。

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

スキャナーの終了コードだけでなく、出力も確認してください。コマンドが成功しても、脆弱なパッケージが報告されることがあります。
アドバイザリの取得元を利用できない場合は、スキャンが
問題なしという意味ではありません。

## 理解度チェック

モックされたモデル呼び出しでツールが実行されないのはなぜですか？テストは
対話形式の承認なしで実行されるため、クライアントが提案された呼び出しを拒否します。

## まとめと次のステップ

ローカルチェックでは、稼働中のモデルを呼び出さずに、実際のクライアントをサンプルに接続します。
「 [テストとデバッグ](../../08-testing/README.md) 」に戻り、
自分のサーバーで行うチェックを選んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
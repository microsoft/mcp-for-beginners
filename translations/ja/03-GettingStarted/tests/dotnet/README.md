# ローカルで .NET サンプルをテストする

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
公式の C# SDK 2.4.1 を使用します。

## 学習内容

この任意の中級者向けリファレンスは、
[テストとデバッグ](../../08-testing/README.md).
と併せて使用してください。セットアップを除き、このレッスンの所要時間の目安は45～90分です。
サンプルをビルドし、5つのサーバーを対象にローカルチェックを1回実行して、
ツールの結果と実際のモデルを使ったテストの違いを確認します。

## 前提条件

「 [.NETで最初のサーバーを作る](../../01-first-server/solution/dotnet/README.md).
」を完了してください。クライアント、ツール、トランスポートについて復習するには、
[基本概念](../../../01-CoreConcepts/README.md).
を参照してください。リポジトリ全体をクローンし、PowerShell 7と
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(ランタイム 10.0.15)を使用してください。ランタイムだけではサンプルをビルドできません。

SDK が `PATH`上にない場合は、 `DOTNET_HOST_PATH` をその `dotnet`
実行ファイルに設定し、 `DOTNET_ROOT` をインストールディレクトリに設定してください。

## チェックの仕組み

「 <em>スモークテスト</em> 」では、いくつかの重要な操作をエンドツーエンドで確認します。このテストでは、
コンパイル済みの Debug アセンブリ (（DLL）)を起動し、各サーバーの機能を検出して
ツールを呼び出します。ローカルの代替実装がモデルのリクエストに応答するため、クラウドの
認証情報は不要です。

## ビルドして実行する

### ステップ1：サンプルをビルドする

リポジトリのルートで、次の PowerShell ブロックを実行します。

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

実行が成功した場合、最後の2行は次のようになります。

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

PowerShell が SDK を見つけられない場合は、 `& $dotnet --list-sdks` を実行し、
`10.0.404`を探してください。DLL が見つからない場合は、リポジトリのルートでステップ1を再実行します。
ランナーが探すのは `bin/Debug/net10.0`であり、Release ビルドではありません。

## テスト対象

クライアントは `2026-07-28` を要求し、古いバージョンにはフォールバックしません。
また、 `server/discover` を使って各サーバーがサポートする機能を確認し、 `tools/list`
でツールを一覧表示して、 `tools/call` でそれぞれを呼び出します。テストではさらに、
結果の型、キャッシュ情報、順序の再現性、サポートされていない
バージョンのエラー (`-32022`)も確認します。HTTP リクエストにはルーティング情報が含まれているため、
従来の初期化ハンドシェイクやセッションヘッダーは必要ありません。

算術演算の単体テストでは、素数やゼロ除算を含め、計算機を直接テストします。基本クライアントには
が出力されます。 `Result: Sum 4`モデルクライアントでは、代替実装が
の呼び出しを要求します。対話的な承認がない場合、 `add`クライアントは
MCP サーバーに送信する前に呼び出しを拒否します。

ランナーは実際の `02-client/client_example_csharp.cs`
も一時プロジェクトでコンパイルし、実際の stdio サーバーに対して実行します。

バージョンアップで変わる可能性のある SDK の動作を固定するため、3つのコントラクトチェックを行います。
それぞれインプロセスのサーバーとクライアントを実行し、通信上の JSON を読み取ります。

- **プロトコルの固定.** クライアントで `McpClientOptions.ProtocolVersion` を
  `2026-07-28` に設定すると、各リクエストの `_meta`にそのバージョンが送信されます。
  次のバージョンのみをサポートする `2025-11-25`サーバーに対しては、古いバージョンの
  `initialize`.
- **フォールバックせずに失敗します。.** null 許容の構造化出力 `null` ツールの出力スキーマで必須となっている
  メンバーを `null`として記述し、スカラー `null` 結果は
  受け入れられます。 `null` を許可しないスキーマでは拒否されます。
- **注釈付きコンテンツ.** コンテンツの `annotations` (対象者と優先度) および
  リソースリンクは `icons` 往復変換されます。不明な対象者ロールは拒否されます。

null 許容と注釈付きコンテンツのチェックは、# SDK 2.4.0 では失敗します。このバージョンでは
必須の `null` メンバーが失われ、注釈付きコンテンツに対して `-32603` が返されていました。バージョン
2.4.1 で両方の問題が修正されました。

これらのサーバーが公開するのはツールであり、リソースやプロンプトではありません。このテストスイートでは、
クラウドへの実際の呼び出し、Docker、デプロイ、対話型エディター、ネイティブの
事前コンパイル公開 (（スタンドアロン実行ファイルのビルド）).
はテストしません。認証情報や有料サービスは不要です。

## Inspector CLI によるチェック

個々の結果を自分で確認する場合は、Node.js 26.14.0 LTS と
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
を使用してください。この任意の手順は SDK のテストとは別です。

「 `--protocol-era modern` を渡して、このレッスンのプロトコルをテストします。接続にビルド出力が表示されないよう、
ではなく、 `dotnet run` コンパイル済み DLL を起動してください。レジストリに指定バージョンの Inspector がない場合は、古いバージョンではなく、対応するソースリリースを使用してください。
「
Inspector ソースビルドガイド

」に従い、バージョンを確認するところまで進めてください。その PowerShell セッションで、 [にはビルドした CLI ファイルの絶対パスが格納されます。このリポジトリのルートに戻り、](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
最初のサーバーのツールを一覧表示して、 `$inspector` を呼び出します。
一覧には
が含まれ、呼び出しはテキストを返します `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

。HTTP の場合は、最初に `add`HTTP サンプルを起動し、実行ファイルと DLL の引数を `Sum 6`に置き換えてください。ツール名には
を使用し、その結果のテキストは
`http://127.0.0.1:3001/mcp --transport http`です。CLI の JSON 出力では、ツールデータが `add_numbers`;
にラップされています。 `6`これらのコマンドでは、対話型の Inspector UI はテストしません。 `result`.
ネイティブ依存関係のスキャン

## プロジェクトと依存パッケージを確認するには、

ステップ1と同じ PowerShell セッションで次を実行します。
スキャナーの出力と終了コードの両方を確認してください。コマンドが成功しても、

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

脆弱なパッケージが報告されることがあります。アドバイザリソースが利用できない場合も、
スキャンに問題がないことを意味しません。
理解度を確認する

## モックされたモデル呼び出しでは、なぜツールが実行されないのでしょうか。テストは

対話的な承認なしで実行されるため、クライアントが提案された呼び出しを拒否します。
まとめと次のステップ

## ローカルチェックでは、実際のモデルを呼び出さずに、実際のクライアントをサンプルに接続します。

「
テストとデバッグ [」に戻り、](../../08-testing/README.md) 自分のサーバーに適したチェックを
選んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
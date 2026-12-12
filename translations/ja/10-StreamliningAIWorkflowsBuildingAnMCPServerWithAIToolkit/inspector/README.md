# ワークショップのサーバーを確認する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspectorは、サーバーの
機能を一覧表示して呼び出すための任意のクライアントです。これを [ラボ2～4](../README.md#learning-path) で使用する前に
モジュールのPython環境をインストールします。Inspectorには **2.18.0**,
Node.js **26.14.0 LTS**, Git、およびソースリポジトリとnpmへのアクセスが必要です。
InspectorはPythonサーバーのランタイム依存関係に含めないでください。
この手順では、変更されないリビジョンとして固定された公式ソースを使用します
`20660ba5501e9a2637f46301782fdb4c595cad7e`としてタグ付けされた `2.18.0`.

このソースビルドにより、対応する
Inspectorパッケージがレジストリで入手できるかどうかに依存せずに済みます。依存関係の確認またはインストールに失敗した場合は、
古いInspectorに置き換えて続行するのではなく、問題を解決してから先に進んでください。

## 公式CLIをビルドする

PowerShellでModule 10ディレクトリから実行します。Windowsのチェックアウトが
最大パス長の制限に近づく場合は、代わりに短いパスにチェックアウトしてください。

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

次の結果が表示されます `2.18.0`。ソースリビジョンは固定されたままです。明示的なローカル
依存関係のオーバーライドにより、ワークショップで固定された公式のcross-spawn
7.1.1ソースとshell-quoteの固定バージョンが維持され、minimatchが更新されます。範囲を限定した
ロックファイルの更新では、成果物の完全性情報を次の実行前に記録します `npm ci`。生成された
ローカルロックファイルを保持してください。インストール時にはライフサイクルスクリプトを無効にします。ビルドは
明示的に確認してから実行する手順です。セットアップを通すために次を実行したり、 `npm audit fix` 完全性チェックを緩めたりしないでください。監査に失敗した場合や監査を利用できない場合は、問題のない結果とみなすのではなく、確認が必要です。公式レジストリに
接続できない場合は、承認済みのnpmレジストリを使用してください。
公式レジストリに接続できない場合は、承認済みのnpmレジストリを使用してください。
接続できない場合は、承認済みのnpmレジストリを使用してください。

## stdio経由で3つのラボすべてを実行する

を `$python` に設定します [モジュールの検証環境](../README.md#install-and-test-the-complete-module).
この `inspector` ドキュメントディレクトリではなく、Module 10から実行してください。

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

現代のEraでは `server/discover`ではなく `initialize`が使われます。ブラウザーの
結果には `MCP browser lesson`が含まれ、天気の結果には
シアトルの合成天気情報と表示されます。InspectorはCLIの結果を正規化するため、ワイヤーエンベロープの
`resultType: "complete"`が省略される場合があります。実際のSDKを使ったテストでは、この生のフィールドを検証します。
Git/エディターの例では
副作用を許可せずにツールを一覧表示します。その
[分離されたテストでは](../lab4/code/github_mcp_server/README.md#debug-and-test)
一時的なフィクスチャを実際に複製し、エディターの起動を記録します。

## Streamable HTTPを実行する

各サーバーを一度に1つずつ、ドキュメントに記載された `http` コマンドで起動します。別の
ターミナルでModule 10に戻り、 `$inspector` と `$modern` を再度設定してから、
次を実行します。

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ブラウザー、天気、Gitの各/エディターサーバーでも繰り返します。各リスナーを停止してから
そのポートを再利用してください。
[実際のSDKを使ったHTTPテスト](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)でルーティングヘッダーとメタデータを確認してください。HTTP 200応答だけでは
プロトコルに準拠しているとは言えません。

## オプションのWeb UIとビジュアルデバッグ

上記のCLI専用ビルドにはWeb UIやランチャーは含まれません。それらを
同じ検証済みソースからビルドするには、サブプロジェクトをインストールし、上流の
ビルドスクリプトを実行します。

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Inspectorが表示するトークンを含む完全なローカルURLを開いてください。
トークンとプロキシは非公開にし、ループバック
エンドポイントに接続して、機能を一覧表示し、フィクスチャツールを呼び出します。Inspectorの認証を無効にしたり、プロキシを公開したりしないでください。
Inspectorの認証を無効にしたり、プロキシを公開したりしないでください。

Webのオーバーライドは、npmがそのディレクトリを別プロジェクトとして扱うため、ルートのオーバーライドとは独立しています。
オプションのUIを利用できない場合は、
上記のCLIコマンドを使用してください。終了したらランチャーとサーバーを停止してください。

## トラブルシューティング

- ソースリビジョンが異なる場合は作業を中止し、タグとネットワーク上のソースを確認してください。
- インストールまたは監査に失敗した場合は、報告された依存関係またはレジストリの
  エラーを確認してください。チェックを回避しないでください。
- HTTP経由でクライアントが接続できない場合は、サーバーが表示された
  URLで実行中であること、および別のプロセスがポートを使用していないことを確認してください。

次に戻る： [ラボ2](../lab2/README.md), [ラボ3](../lab3/README.md)または
[ラボ4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
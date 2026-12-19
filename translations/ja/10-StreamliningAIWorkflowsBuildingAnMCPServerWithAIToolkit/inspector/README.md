# ワークショップサーバーを確認する

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspectorは、サーバーの
機能を一覧表示して呼び出すための任意のクライアントです。 [Labs 2–4](../README.md#learning-path) で使用します。
モジュールのPython環境をインストールした後にInspectorが必要です。 **2.18.0**,
Node.js **26.14.0 LTS**, Git、およびソースリポジトリとnpmへのアクセスも必要です。
InspectorはPythonサーバーの実行時依存関係に含めないでください。
この手順では、変更されない公式ソースのリビジョンを使用します
`20660ba5501e9a2637f46301782fdb4c595cad7e`でタグ付けされています `2.18.0`.

このソースビルドにより、対応するInspectorパッケージがレジストリで入手可能であることへの依存を避けられます。
依存関係の確認またはインストールに失敗した場合は、
古いInspectorに置き換えて先へ進むのではなく、問題を解決してください。

## 公式CLIをビルドする

PowerShellでModule 10ディレクトリから実行します。Windowsのチェックアウトが
最大パス長の上限に近づく場合は、代わりに短いパスにチェックアウトしてください。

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

次のようになります `2.18.0`。ソースリビジョンは固定されたままです。明示的なローカル
依存関係のオーバーライドにより、ワークショップで固定されている公式のcross-spawn
7.1.1のソースピンとshell-quoteのピンが維持され、minimatchが更新されます。範囲を限定した
ロックの更新により、アーティファクトの整合性情報が記録されてから `npm ci`が実行されます。作成された
ローカルのロックファイルを保持してください。インストール時はライフサイクルスクリプトを抑止し、
ビルドは内容を確認したうえで明示的に実行します。 `npm audit fix` を実行したり、整合性チェックを緩めたりして、セットアップを通そうとしないでください。
監査に失敗した場合や監査を利用できない場合は、成功したと判断せず、確認が必要です。
公式レジストリに接続できない場合は、承認済みのnpmレジストリを使用してください。
。

## stdio経由で3つのラボすべてを実行する

を `$python` に設定します [モジュールの検証環境](../README.md#install-and-test-the-complete-module).
このドキュメントのディレクトリではなく、Module 10から `inspector` 実行します。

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

現代版では `server/discover`ではなく `initialize`を使用します。ブラウザーの
結果には `MCP browser lesson`が含まれ、天気の結果には
シアトルの合成天気データであることが示されます。InspectorはCLIの結果を正規化し、ワイヤーエンベロープの
`resultType: "complete"`を省略することがあります。実際のSDKを使ったテストではこの生のフィールドを検証します。
Git/エディターの例では
副作用を許可せずにツールを一覧表示します。その
[分離されたテスト](../lab4/code/github_mcp_server/README.md#debug-and-test)
では、一時的なフィクスチャを実際にクローンし、エディターの起動を捕捉します。

## Streamable HTTPを実行する

ドキュメントに記載された `http` コマンドを使って、サーバーを一度に1つ起動します。別の
ターミナルでModule 10に戻り、 `$inspector` と `$modern` を再度設定してから、
次を実行します。

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ブラウザー、天気、Git/エディターの各サーバーでも同様に繰り返します。ポートを再利用する前に、各リスナーを
停止してください。
[実際のSDKを使ったHTTPテスト](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)でルーティングヘッダーとメタデータを確認してください。HTTP 200の応答だけでは、
プロトコルに準拠しているとは言えません。

## 任意のWeb UIとビジュアルデバッグ

上記のCLIのみのビルドには、Web UIやランチャーは含まれません。これらも
同じ検証済みソースからビルドするには、各サブプロジェクトをインストールし、上流の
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

Inspectorが表示する、トークンを含む完全なローカルURLを開きます。
トークンとプロキシは非公開にし、ループバック
エンドポイントに接続して機能を一覧表示し、フィクスチャツールを呼び出します。
Inspectorの認証を無効にしたり、プロキシを公開したりしないでください。

npmではそのディレクトリが独立したプロジェクトとして扱われるため、Web用のオーバーライドはルートのオーバーライドとは別です。
任意のUIを利用できない場合は、
上記のCLIコマンドを使用してください。作業が終わったら、ランチャーとサーバーを停止します。

## トラブルシューティング

- ソースリビジョンが異なる場合は、作業を中止し、タグとネットワーク上のソースを確認してください。
- インストールまたは監査に失敗した場合は、報告された依存関係またはレジストリの
  エラーを確認してください。チェックを回避しないでください。
- クライアントがHTTP経由で接続できない場合は、サーバーが表示された
  URLで実行中であることと、他のプロセスがポートを使用していないことを確認してください。

次に戻ります： [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)、または
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
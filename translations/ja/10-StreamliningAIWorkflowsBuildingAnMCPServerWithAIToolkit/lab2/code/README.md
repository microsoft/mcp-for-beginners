# ブラウザーエージェントのサンプル

CPythonを使用 **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, および任意のdebugpy **1.8.22**.
このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
このサーバーは、バージョンを固定していない外部の
MCPサーバーを起動せず、Playwrightを直接ラップします。

これは、次の [ラボ2](../README.md)に対応する実行可能なサンプルです。MCP
サーバーと、バンドルされたページ用のクライアントを起動し、クライアントは1つだけある読み取り専用ツールを呼び出します。
以下のコマンドを実行する前に、Python 3.13.17をインストールしてください。

## インストールと実行

このディレクトリからPowerShellで実行します。

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

認証情報を必要としないデフォルト設定ではstdioを使用します。サーバーを明示的に検出し、
プロトコル `2026-07-28`を出力して、タイトル
`MCP browser lesson` と3つの見出しを含むページ概要を返します。Chromiumは
`https://lesson.invalid/`に移動しますが、Playwrightはそのリクエストを
`lesson.html`から満たします。それ以外のネットワークリクエストはすべて中止されます。

uvを使う場合は、同期する前に `UV_PROJECT_ENVIRONMENT` 短い専用パスに設定してください。次のコマンドを実行します。
`$env:TEMP\mcp10-browser-uv` 次のコマンドを実行します。

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

次を参照してください:
[モジュールのセットアップとプラットフォームに関する注意事項](../../README.md#install-and-test-the-complete-module).

## Streamable HTTPを使用する

1つ目のターミナルで、このサンプルディレクトリに戻り、 `$python` 作成した環境の
インタープリターに設定します。pipの場合:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uvの場合は、プロジェクト環境を、 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

に使用したパスと同じパスに設定します。

```powershell
& $python .\browser_server.py http
```

サーバーを起動します: `$python` 2つ目のターミナルで、このサンプルディレクトリに戻り、
作成した環境のインタープリターに設定します。pipの場合:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uvの場合は、プロジェクト環境を、 `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

に使用したパスと同じパスに設定します。

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` 次に、どちらの環境でもクライアントを起動します:/はリスナーとHost
Origin許可リストを同時に変更します。
クライアントURLも更新してください。サーバーはループバックインターフェイスのみにバインドされます。この認証のない学習用サーバーをインターネットに公開しないでください。終了したらCtrl+Cで停止します。

## Microsoft Foundryでの推論（任意）

ツール対応の既存デプロイを使用してください。エンドポイントはHTTPSの
リソースベースURLである必要があります。プロジェクトURLや、末尾が `/openai/v1/`.
であるURLは使用できません。認証情報はソース管理に含めず、ターミナルまたは承認済みのシークレット管理ツールで設定してください。
例:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

これにより、有料の推論が有効になります。クライアントは
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
を、デプロイ名を指定して呼び出します。非同期呼び出しを使用し、推論の自動再試行は行わず、ツールループには上限を設けます。
MCP Samplingや、廃止されたGitHub Modelsエンドポイントは使用しません。
認証情報の不足やデプロイが利用できない場合に、ハードコードされたモデルで代用せず、プロバイダーのエラーを報告してください。
プロバイダーのエラーを報告してください。

## 確認、デバッグ、テスト

次を使用します: [共通のInspector手順](../../inspector/README.md) を
`browser_server.py stdio` またはHTTPエンドポイントと併用します。 `inspect_lesson_page`
を `{}`で呼び出します。Chromiumが見つからない場合、ツールエラーが発生します。システムのブラウザーに互換性があると決めつけず、ブラウザーのインストールコマンドを実行してください。
コマンドではなく、ブラウザーのインストールコマンドを実行してください。

Pythonのブレークポイントを使うには、VS Codeでこの仮想環境を選択し、
Python Debuggerからスクリプトを起動するか、次を実行します:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

デバッガーをポート5678にアタッチし、クライアントには別途接続します。
Toolkit用に事前設定されたデバッグプロファイルは含まれていません。

すべてのテストで、次を作成し、 [モジュールルートの検証環境](../../README.md#install-and-test-the-complete-module),
モジュールディレクトリから実行します:

```powershell
& $python -m pytest -q tests
```

これにより、実際のブラウザー実行、最新のstdio、/HTTPのディスカバリーとワイヤー
メタデータ、型付きプロバイダーツールメッセージ、および無効なプロバイダー呼び出しを検証します。実際の
Foundry推論とビジュアルホストには、別途対話的な検証が必要です。

## トラブルシューティング

- ブラウザーツールでChromiumが見つからないと表示されたら、
  `& $python -m playwright install chromium` 同じ環境で実行してください。
- HTTP接続に失敗する場合は、まずサーバーを起動し、URLとポートを確認して、
  そのポートを使用しているほかのサーバーを停止してください。
- もし `server/discover` がタイムアウトする場合は、選択したPythonのバージョンと
  環境を確認し、サーバーエラーがないか調べてください。タイムアウトはディスカバリーが
  完了しなかったことを意味します。実行が成功したものと見なしたり、古い
  プロトコルを黙って使用したりしないでください。stdioが引き続き利用できない場合は、ローカルの
  [Streamable HTTPの手順](#use-streamable-http) を代わりに試してください。
- もし `--model` で環境変数が不足していると表示されたら、上記で説明した3つの
  `AZURE_OPENAI_...` 値を設定してください。デプロイへのアクセスと
  プロバイダーのエラーの詳細を確認し、ソースファイルに認証情報を記載しないでください。

次に戻る: [ラボ2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
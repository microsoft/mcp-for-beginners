# ブラウザーエージェントのサンプル

CPython を使用 **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, および任意の debugpy **1.8.22**.
このレッスンの対象は [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
このサーバーは、バージョンが固定されていない外部の
MCP サーバーを起動する代わりに、Playwright を直接ラップします。

これは [Lab 2](../README.md)に対応する実行可能なサンプルです。MCP
サーバーは同梱ページ用で、クライアントは読み取り専用の単一ツールを呼び出します。
以下のコマンドを実行する前に、Python 3.13.17 をインストールしてください。

## インストールと実行

PowerShell でこのディレクトリから実行します：

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

認証情報不要のデフォルト設定では stdio を使用します。サーバーを明示的に検出し、
プロトコル `2026-07-28`を出力し、タイトル
`MCP browser lesson` と3つの見出しを含むページの概要を返します。Chromium は
`https://lesson.invalid/`に移動しますが、Playwright はそのリクエストを
`lesson.html`から処理し、それ以外のすべてのネットワークリクエストは中止します。

uv の場合は、 `UV_PROJECT_ENVIRONMENT` を専用の短いパスに設定し、
`$env:TEMP\mcp10-browser-uv` その後に同期します。次のコマンドを実行してください：

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

セットアップとプラットフォームに関する注意事項は、
[モジュール](../../README.md#install-and-test-the-complete-module).

## Streamable HTTP を使用する

1つ目のターミナルでこのサンプルディレクトリに戻り、 `$python` を
作成した環境のインタープリターに設定します。pip の場合：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv の場合は、プロジェクト環境を `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

サーバーを起動します：

```powershell
& $python .\browser_server.py http
```

2つ目のターミナルでこのサンプルディレクトリに戻り、 `$python` を
作成した環境のインタープリターに設定します。pip の場合：

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

uv の場合は、プロジェクト環境を `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

その後、どちらの環境でもクライアントを起動します：

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` を変更すると、リスナーと Host/Origin の許可リストも同時に変更されます。
クライアント URL も更新してください。サーバーはループバックにのみバインドされます。この
認証なしの学習用サーバーを公開しないでください。完了したら Ctrl+C で停止します。

## Microsoft Foundry による推論（任意）

ツールに対応した既存のデプロイを使用してください。エンドポイントには HTTPS の
リソースのベース URL を指定してください。プロジェクト URL や、末尾が `/openai/v1/`.
認証情報はソース
管理に含めず、ターミナルまたは承認済みのシークレットマネージャーに設定してください。例：

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

これにより、有料の推論が有効になります。クライアントは
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
を、デプロイ名を指定して非同期で呼び出します。推論の自動再試行は行わず、ツールループには上限を設けています。
MCP Sampling や、廃止された GitHub Models
エンドポイントは使用しません。認証情報がない場合やデプロイを利用できない場合に、固定モデルで代用せず、プロバイダーのエラーを報告してください。
または利用できないデプロイを固定モデルで置き換えるのではなく、プロバイダーのエラーを報告してください。

## 確認、デバッグ、テスト

次の [Inspector 共通手順](../../inspector/README.md) を
`browser_server.py stdio` または HTTP エンドポイントとともに使用します。 `inspect_lesson_page`
を指定して呼び出してください。 `{}`。Chromium がない場合、ツールエラーが発生します。ブラウザーのインストール
コマンドを実行してください。システムのブラウザーに互換性があると決めつけないでください。

Python のブレークポイントを使うには、VS Code でこの仮想環境を選択して、
Python Debugger からスクリプトを起動するか、次を実行します：

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

デバッガーをポート 5678 に接続し、クライアントは別途接続してください。
Toolkit 用のデバッグプロファイルは事前設定されていません。

すべてのテストでは、 [モジュールルートの検証環境](../../README.md#install-and-test-the-complete-module),
を作成し、モジュールディレクトリから実行します：

```powershell
& $python -m pytest -q tests
```

これにより、実際のブラウザー実行、最新の stdio/および HTTP のディスカバリーとワイヤー
メタデータ、型付きのプロバイダーツールメッセージ、無効なプロバイダー呼び出しを検証します。実際の
Foundry 推論とビジュアルホストには、別途、対話形式での検証が必要です。

## トラブルシューティング

- ブラウザーツールで Chromium が見つからないと表示された場合は、
  `& $python -m playwright install chromium` 同じ環境で実行してください。
- HTTP に接続できない場合は、先にサーバーを起動し、URL とポートを確認して、
  そのポートを使用している別のサーバーを停止してください。
- がタイムアウトする場合は、選択した Python のバージョンと `server/discover` 環境を確認し、サーバーエラーがないか調べてください。タイムアウトはディスカバリーが完了しなかったことを意味します。
  正常に実行できたものとして扱ったり、古いプロトコルを黙って使ったりしないでください。stdio が引き続き利用できない場合は、ローカルの
  代わりに、ローカルの
  Streamable HTTP の手順
  [を試してください。](#use-streamable-http) を試してください。
- で環境変数が不足していると表示された場合は、上記の3つの `--model` 値を設定してください。デプロイへのアクセスと
  `AZURE_OPENAI_...` プロバイダーのエラーの詳細を確認してください。
  ソースファイルに認証情報を記載しないでください。

に戻るには、 [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 実践的なPythonサーバーとクライアント

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPythonを使用し `3.13.17`、公式の `mcp` SDK `2.3.0`、pytestを使います `9.2.0`.
これは、 [実践的な実装レッスン](../../README.md):
の選択肢の1つです。セットアップとダウンロードを除き、レッスンには60～120分かかります。
Pythonを実行でき、ツールとリソースについて理解していることが前提です。
クライアントを実行してツール呼び出しを追跡し、プロンプトと
モデルの応答を区別します。
SDKは、MCPアプリケーションを構築するためのライブラリです。リソーステンプレートは、
たとえば次のようなリソースアドレスのまとまりを表します `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) では、次の機能を提供します。

| 種類 | 名前またはURI | 用途 |
| --- | --- | --- |
| ツール | `completion` | から模擬応答を返す `demo-model` |
| ツール | `add` | 2つの整数を加算する |
| リソース | `models://` | ローカルのデモ用モデルについて説明する |
| リソーステンプレート | `greeting://{name}` | 個人向けの挨拶を返す |
| プロンプト | `review_code` | コードレビュー用プロンプトを作成する |

モデルプロバイダーには接続しません。temperatureとトークンのパラメーターは、
実際にモデルが生成または使用したことを示すものではなく、説明用の入力です。
トークンとはモデルが使用するテキストの断片です。通常、temperatureは
モデルの応答の多様さに影響します。どちらの設定も、このシミュレーションには影響しません。

## インストールと実行

このディレクトリで、対象のPythonインタープリターを使って実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) は、独自のサーバーサブプロセスを起動し、終了します。
別のターミナルでサーバーを起動しないでください。
検出されたバージョン、ツール名、合計値、 `12`,
模擬された完了結果、モデルの説明、挨拶、レビュー用プロンプトを含むJSONを出力します。
たとえば、 `"sum": "12"` と `"greeting": "Hello, MCP Explorer!"`.

有効化がブロックされる場合は、
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
を実行し、次に `.\.venv\Scripts\python.exe client.py` 有効化せずに実行します。以下のテストでも
同じインタープリターを使用してください。インポートに失敗した場合は、
クライアントを実行しているインタープリターへのインストールが成功したか確認してください。

**Windowsの制限事項:** Python
`3.13.14` および `mcp` `2.3.0`でのテスト中に検出がタイムアウトしました。上記の設定でクライアントのバッファリングは無効になりますが、
SDKは `PYTHONUNBUFFERED` をサーバーのサブプロセスに引き継ぎません。そのプロセスのバッファリングを無効にするには、
を `env={"PYTHONUNBUFFERED": "1"}` で明示的に設定するか、
`StdioServerParameters` を追加してください。 `-u` またはサーバースクリプトより前に指定してください。Pythonの
引数に追加します。どちらの変更も、ページネーションのタイムアウトを解決することが確認された方法ではありません。

別のstdioクライアントからサーバーを起動できるようにするには、 `python server.py`.
このコマンドを直接起動すると、標準
入力/出力 (（stdio）)を介してMCPメッセージを待ち受けます。サーバーログは標準エラー (（stderr）)に出力され、
標準出力 (（stdout）)には出力されません。標準出力にはプロトコルメッセージが流れます。このサンプルにはリモートのリスナーも
OAuthもありません。OAuthは、
サービスへのアクセスを許可するためのフレームワークです。

## 現在のプロトコルでの検出を理解する

検出により、クライアントはサーバーがサポートする機能を把握できます。クライアントは
`mode="2026-07-28"` を選択するため、古いバージョンを気付かないうちに使用することはありません。SDKでは、
バージョンを選択すると、 `2.3.0`ローカルの検出結果もあらかじめ設定されます。
だけを呼び出すと、 `session.discover()` サーバーに問い合わせずに、保存済みの結果が返されることがあります。実際のサーバーを確認するには、クライアントが
を送信します。
`session.send_discover`応答を検証し、提示されたバージョンを確認してから、
その応答を使用します。

以降のリクエストには、プロトコルのバージョンとクライアントのメタデータ、つまり
クライアントを識別する情報が含まれます。この最新のフローでは、 `initialize` /
`notifications/initialized` の交換はありません。

## テストを実行する

```powershell
python -m pytest -q tests
```

5つのチェックでは、実際のSDKサーバーを起動してすべての機能をテストし、サポートされていないモデルや不正な引数を拒否することを確認します。また、ドキュメントに記載された2つのクライアントを実行し、
生のstdio結果のメタデータと、サポートされていないバージョンのエラーも検証します。
テストスイートでは、
も対象としています。
[ページネーション用のサーバーとクライアント](../../pagination/README.md)を含め、
すべてのページ、古いカーソルと無効なカーソル、リソースの欠落を確認します。

## サーバーを調べる

に従ってください。 [Inspector CLIのセットアップ](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspectorが同じインタープリターとインストール済みのSDKを起動できるよう、仮想環境を
有効にしたままにしてください。

## 確認して続行

の箇所を探します。 `add` の中の [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) と、その呼び出し箇所である [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
はなぜ `review_code` コードレビューそのものではないのでしょうか？これはプロンプトを返すだけで、モデルを
呼び出しません。

クライアントはサーバーを検出し、そのツール、リソース、プロンプトを使用します。
完了応答はシミュレーションであり、モデルによって生成されたものではありません。
「 [レッスンの演習](../../README.md#exercise) に戻るか、
[ページネーション](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
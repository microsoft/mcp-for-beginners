# Python実践サーバーとクライアント

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

CPythonを使用し `3.13.17`、公式の `mcp` SDK `2.3.0`とpytestを使用します `9.2.0`.
これは [実践的な実装レッスン](../../README.md):
レッスンにはセットアップとダウンロードを除いて60～120分かかります。
Pythonを実行でき、ツールとリソースについて理解している必要があります。
クライアントを実行し、ツール呼び出しを追跡し、プロンプトと
モデルの応答を区別します。
SDKとは、MCPアプリケーションを構築するためのライブラリです。リソーステンプレートは、次のようなリソースアドレスのまとまりを表します。
など `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) 次の機能を公開します。

| 種類 | 名前またはURI | 目的 |
| --- | --- | --- |
| ツール | `completion` | シミュレートされた応答を返す `demo-model` |
| ツール | `add` | 2つの整数を加算する |
| リソース | `models://` | ローカルのデモ用モデルを説明する |
| リソーステンプレート | `greeting://{name}` | 個人向けのあいさつを返す |
| プロンプト | `review_code` | コードレビュー用プロンプトを作成する |

モデルプロバイダーには接続しません。温度とトークンのパラメーターは
実際にモデルが生成したり利用したりした証拠ではなく、説明のための入力です。
トークンとはモデルが使用するテキストの断片です。通常、温度はモデルの応答が
どの程度多様になるかに影響します。どちらの設定も、このシミュレーションには影響しません。

## インストールして実行する

対象のPythonインタープリターを使って、このディレクトリから実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) 同じPythonインタープリターを使って、自身のサーバーサブプロセスを起動し、終了します。
別のターミナルで別のサーバーを起動しないでください。
検出されたバージョン、ツール名、合計値、 `12`,
シミュレートされた補完、モデルの説明、あいさつ、レビュー用プロンプトを含むJSONを出力します。
たとえば、 `"sum": "12"` を探してください。また、 `"greeting": "Hello, MCP Explorer!"`.

有効化がブロックされる場合は、次を実行して
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
から、 `.\.venv\Scripts\python.exe client.py` 有効化せずに実行してください。以下のテストでも
同じインタープリターを使用してください。インポートに失敗する場合は、
クライアントを実行しているインタープリターにインストールが成功したことを確認してください。

**Windowsでの制限:** テスト中、Python
`3.13.14` および `mcp` `2.3.0`で検出がタイムアウトしました。上記の設定によりクライアントの出力バッファーは無効になりますが、
SDKは `PYTHONUNBUFFERED` をサーバーのサブプロセスに渡しません。そのプロセスの出力バッファーを無効にするには、
を `env={"PYTHONUNBUFFERED": "1"}` で明示的に設定するか、
`StdioServerParameters` をサーバースクリプトの前に `-u` Pythonの引数として追加してください。
どちらの変更も、ページネーションのタイムアウトを解決することが確認された方法ではありません。

別のstdioクライアントからサーバーを起動できるようにするには、 `python server.py`.
このコマンドを直接起動すると、標準
入力/出力 (stdio)でMCPメッセージを待ち受けます。サーバーログは標準エラー (stderr)に出力され、
標準出力 (stdout)には出力されません。標準出力にはプロトコルメッセージが流れます。このサンプルにはリモートの
リスナーもOAuthもありません。OAuthとは、サービスへのアクセスを許可するためのフレームワークです。
。

## 現行プロトコルの検出を理解する

検出によって、クライアントはサーバーがサポートする機能を把握できます。クライアントは
`mode="2026-07-28"` 古いバージョンを知らずに使用してしまうことがないように選択します。
SDKでは `2.3.0`バージョンを選択すると、ローカルの検出結果も事前に設定されます。
だけを呼び出すと、 `session.discover()` サーバーに問い合わせずに、その保存済みの結果が返されることがあります。実際のサーバーを確認するには、クライアントが
を送信し、応答を検証して、提示されたバージョンを確認し、
`session.send_discover`その後、その応答を使用します。
。

以降のリクエストには、プロトコルのバージョンとクライアントのメタデータ、つまり
クライアントを識別する情報が含まれます。この新しいフローでは `initialize` /
`notifications/initialized` のやり取りはありません。

## テストを実行する

```powershell
python -m pytest -q tests
```

5つのチェックでは、実際のSDKサーバーを起動し、すべての機能を試し、未対応のモデルや不正な引数を拒否し、
ドキュメントに記載された2つのクライアントを実行し、生のstdio結果メタデータと未対応バージョンのエラーを検証します。
テストスイートではさらに、
ページネーション用のサーバーとクライアント、
[も対象にし、](../../pagination/README.md)すべての
ページ、古いカーソルや無効なカーソル、リソースの欠落を含めて確認します。

## サーバーを調べる

次の [Inspector CLIのセットアップ](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

を参照してください。Inspectorが同じインタープリターとインストール済みのSDKを起動できるように、
仮想環境を有効なままにしてください。

## 確認して続行する

次を `add` 内で探してください。 [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) と、 [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
なぜ `review_code` 自体はコードレビューではないのでしょうか？これはプロンプトを返すだけで、モデルを
呼び出しません。

クライアントはサーバーを検出し、そのツール、リソース、プロンプトを使用します。
補完の応答はシミュレートされたもので、モデルによって生成されたものではありません。戻るには
この [レッスンの演習](../../README.md#exercise) に戻るか、
[ページネーション](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
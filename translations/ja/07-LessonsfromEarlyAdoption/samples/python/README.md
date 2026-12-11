# 例示シナリオを実行する

このローカルアプリケーションでは、カスタマーサポートの参照情報の検索、
医療研修ケースの検索、財務計算を
公式のMCP Python SDKを通じて実行します。フィクスチャはすべて架空のものです。モデルは呼び出さず、
チケットを送信したり、電子カルテにアクセスしたり (電子カルテ)したり、財務上の
判断を下したり、外部サービスを利用したりすることはありません。

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

を対象としています。これは [早期導入から学ぶ](../../README.md).
のローカル演習です。実行と確認には、Pythonのインストールおよび
依存関係のダウンロードを除いて、10～15分かかります。

親レッスンでは、stdio、JSON-RPC、スキーマなどのMCP用語を説明します。
Pythonでは、デコレーターで関数をサーバーに登録し、Pydantic
モデルで構造化データを記述および検証します。

## 学習目標

- クライアントを実行し、3つの合成ツールの結果を確認する。
- 取得したプロンプト自体は、人によるレビューを強制しない理由を説明する。

## 必要要件

- Python 3.10以降。サンプルの基準環境はCPython `3.13.17`.
- `mcp==2.3.0`で、 `requirements.txt`.
- `pytest==9.2.0` でテスト用に固定されています。 `requirements-test.txt`.

SDKのバージョンとプロトコルのバージョンは別々です。

## インストールと実行

リポジトリのルートでターミナルを開き、サンプルディレクトリに移動します。

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

WindowsのPowerShellの場合：

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOSまたはLinuxでは、 `07-LessonsfromEarlyAdoption/samples/python`,
に移動し、 `python3` を使って環境を作成し、 `export PYTHONUNBUFFERED=1`を実行してから、
を `.\.venv\Scripts\python.exe` に置き換えます。 `./.venv/bin/python`.
認証情報は不要です。クライアントはstdio
サブプロセスを起動して終了します。待ち受け状態のネットワークサービスは残りません。

正常に実行されると、クライアントは以下を含むJSONを出力します。
ほかのフィールドも含まれます。

| フィールド | 期待される値 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

テストコマンドは、失敗がなく、合格したテスト数が0より大きい状態で
終了するはずです。クライアントは1回の実行で3つのツールを呼び出し、リソースを読み取り、
レビュー用プロンプトを取得します。モデルは呼び出しません。

を `server.py` 直接実行するのは、stdio MCPクライアントを接続するときだけにしてください。これは
標準入力でJSON-RPCを待ち受けます。対話型のターミナルアプリケーションではありません。
標準出力はプロトコルメッセージ用なので、診断情報を出力しないでください。

## トラブルシューティング

- **Pythonが見つからない:** Pythonをインストールしてターミナルを開き直し、
  `python --version` (または `python3 --version` （macOS）/（Linux）) を使って確認してください。
- **依存関係をインストールできない:** ネットワークへの接続とパッケージの
  入手可能性を確認してから、サンプルディレクトリでインストールコマンドを再実行してください。
  requirementsファイルでは直接依存関係を固定していますが、すべての推移的依存関係を固定しているわけではありません。
- **モジュールが見つからない:** インストールコマンドとクライアントコマンドの両方を、
  システムのインタープリターではなく、仮想環境のPythonで実行してください。
- **サーバーが待機状態に見える:** 直接起動した `server.py` を
  Ctrl+Cで停止し、代わりに `client.py` を実行してください。サーバーが想定しているのは、
  入力したコマンドではなく、標準入力上のプロトコルメッセージです。
- **`server/discover` タイムアウトする:** ターミナルで `PYTHONUNBUFFERED=1` が設定されていることを確認し、クライアントを再試行してください。
  これで解決するかは不明です。SDKはこの環境変数をサーバーの
  サブプロセスに渡さず、設定されていてもタイムアウトが発生したことがあります。
  問題が続く場合は、エラー全文、Pythonのバージョン、
  インストール済みパッケージのバージョンを記録してください。固定されていない推移的依存関係は、
  インストール環境によって異なる場合があります。
- **テストに失敗する、または出力が異なる:** Pythonとインストール済みSDKの
  バージョンを確認し、報告されたエラーを読んでください。

## 実装を読む

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) では、デコレーターを使ってツール、リソース、プロンプトを
`MCPServer` 登録します。Pydanticモデルによって、構造化されたツール出力スキーマが生成されます。
Pythonの `Literal` 型によって、サポートおよび医療の入力値を特定の値に限定します。
財務入力は10進数文字列のスキーマで制限します。サーバーは無効な入力に対して
明示的なツールエラーを返します。ツールのアノテーションは動作を説明しますが、
権限を付与または強制するものではありません。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) は、環境に組み込まれた独自の `sys.executable` をサブプロセス用に使用します。
このSDKでは、ピン留めされたクライアントモードだけが合成的なディスカバリーを提供するため、
明示的に `server/discover`を送信し、返されたバージョンを検証したうえで、
実際の結果を採用します。キャッシュされたディスカバリーを証拠として受け入れることはありません。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) では、両方のサポートトピック、
医療ケース、公開されているすべてのプリミティブ、損失と丸めの境界値を網羅しています。
無効な引数、リソースの欠落、 `-32602`ドキュメントに記載された
クライアント、生の最新形式の結果メタデータ、未対応バージョンもテストします。 `-32022`.

## 出典と制限事項

登録方法は、以下の公式ソースに準拠しています。
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [ツールとリソースの例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [プロンプトの例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [クライアントの実装](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [ディスカバリーと採用の実装](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

ドメインのフィクスチャと算術処理は、この教材用に作成した例であり、コピーしたものではありません。
顧客の実装でも、臨床用または/財務用モデルでもありません。テストしたのはローカルstdioのみです。
HTTP、認証、デプロイ、モデルルーティング、コンプライアンス、外部
サーバー、Windows以外での実行はテストしていません。SDKのレガシーな
互換性は無効化されておらず、これらのテストの対象外です。

## まとめと次のステップ

に戻り、 [3つのシナリオ](../../README.md#three-illustrative-scenarios)
の説明と出力を比較してください。このサンプルは合成データとレビュー用プロンプトを取得しますが、
承認を強制したり、モデルを呼び出したりはしません。その後、
親レッスンの理解度チェックに挑戦してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
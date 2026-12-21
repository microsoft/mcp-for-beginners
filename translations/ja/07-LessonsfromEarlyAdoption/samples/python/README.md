# 例示シナリオを実行する

このローカルアプリケーションでは、カスタマーサポートの参照情報検索、
医療トレーニングケースの検索、および金融計算を
公式MCP Python SDKを通じて実行します。すべてのフィクスチャは架空のものです。モデルへの呼び出し、
チケットの送信、電子健康記録へのアクセス (EHR)、金融上の
判断、外部サービスの利用は行いません。

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

を対象にしています。これは [早期導入からの教訓](../../README.md).
のローカル演習です。Pythonのインストールと
依存関係のダウンロードを除き、実行と確認に10～15分かかります。

親レッスンでは、stdio、JSON-RPC、スキーマなどのMCP用語を説明しています。
Pythonでは、デコレーターで関数をサーバーに登録し、Pydantic
モデルで構造化データを記述および検証します。

## 学習目標

- クライアントを実行し、3つの合成ツールの結果を特定する。
- 取得したプロンプト自体は人間によるレビューを強制しない理由を説明する。

## 必要条件

- Python 3.10以降。サンプルのベースラインはCPython `3.13.17`.
- `mcp==2.3.0`で、 `requirements.txt`.
- `pytest==9.2.0` でテスト用に固定されています。 `requirements-test.txt`.

SDKとプロトコルのバージョンは別々です。

## インストールと実行

リポジトリのルートでターミナルを開き、サンプルディレクトリに移動します。

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

WindowsのPowerShellでは、次のようにします。

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

macOSまたはLinuxでは、 `07-LessonsfromEarlyAdoption/samples/python`,
を使って `python3` で環境を作成し、 `export PYTHONUNBUFFERED=1`を実行してから、
を `.\.venv\Scripts\python.exe` に置き換えます。 `./.venv/bin/python`.
認証情報は不要です。クライアントはstdioサブプロセスを起動して終了し、
接続待ちのネットワークサービスを残しません。

正常に実行されると、クライアントは次の値を含むJSONを出力します。
ほかのフィールドも含まれます。

| フィールド | 想定される値 |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

テストコマンドは、失敗がなく、合格したテスト数がゼロではない状態で
終了します。クライアントは1回の実行で3つのツールを呼び出し、リソースを読み取り、
レビュープロンプトを取得します。モデルは呼び出しません。

を `server.py` 直接実行するのは、stdio MCPクライアントを接続するときだけにしてください。
標準入力でJSON-RPCを待ち受けるため、対話型のターミナルアプリケーションではありません。
そのストリームはプロトコルメッセージに使われるため、診断情報を標準出力に出さないでください。

## トラブルシューティング

- **Pythonが見つからない:** Pythonをインストールしてターミナルを開き直してください。
  `python --version` (または `python3 --version` （macOS）/（Linux）) を使って確認します。
- **依存関係をインストールできない:** ネットワーク接続とパッケージの
  入手可否を確認してから、サンプルディレクトリでインストールコマンドを再実行してください。
  requirementsファイルでは直接の依存関係は固定されていますが、すべての推移的依存関係が固定されているわけではありません。
- **モジュールが見つからない:** インストールコマンドとクライアントコマンドの両方を、
  システムのインタープリターではなく、仮想環境のPythonで実行してください。
- **サーバーが待機しているように見える:** 直接起動した `server.py` を
  Ctrl+Cで停止し、代わりに `client.py` を実行してください。サーバーは、入力されたコマンドではなく
  標準入力上のプロトコルメッセージを想定しています。
- **`server/discover` タイムアウトする:** が `PYTHONUNBUFFERED=1` ターミナルに設定されていることを確認し、
  クライアントを再試行してください。これで解決するかは不明です。SDKはその変数をサーバーの
  サブプロセスに渡さず、変数を設定していてもタイムアウトが発生しているためです。
  問題が続く場合は、エラー全文、Pythonのバージョン、
  インストール済みパッケージのバージョンを記録してください。固定されていない推移的依存関係は、
  インストールごとに異なる場合があります。
- **テストが失敗する、または出力が異なる:** Pythonとインストール済みSDKの
  バージョンを確認し、報告されたエラーを読んでください。

## 実装を読む

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) では、デコレーターを使ってツール、リソース、プロンプトを登録します。
`MCPServer` Pydanticモデルは、構造化されたツール出力スキーマを生成します。
Pythonの `Literal` 型はサポートと医療関連の入力を特定の値に制限し、
金融関連の入力は10進数文字列のスキーマで制限します。サーバーは、無効な入力に対して
明示的なツールエラーを返します。ツールの注釈は動作を説明しますが、権限を付与したり
強制したりするものではありません。

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) では、サブプロセスに環境固有の `sys.executable` を使用します。
このSDKでは、固定クライアントモードだけが合成的なディスカバリーを提供するため、
明示的に `server/discover`を送信し、返されたバージョンを検証してから、
実際の結果を採用します。キャッシュされたディスカバリーを根拠として受け入れることはありません。

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) では、サポートに関する両方のトピック、
医療ケース、公開されているすべてのプリミティブ、正確な損失と丸めの
境界、無効な引数、リソース欠落、 `-32602`文書化された
クライアント、最新の生の結果メタデータ、サポート対象外のバージョンを対象としています。 `-32022`.

## 出典と制限事項

登録方法は、次の公式ソースに準拠しています。
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [ツールとリソースの例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [プロンプトの例](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [クライアントの実装](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [ディスカバリーと採用の実装](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

ドメインのフィクスチャと計算は独自の教育用サンプルであり、
実際の顧客向け実装や臨床・/金融モデルをコピーしたものではありません。ローカルのstdioのみを
テストしました。HTTP、認証、デプロイ、モデルルーティング、コンプライアンス、外部
サーバー、Windows以外の環境での実行はテストしていません。SDKの従来の
互換性は無効化されておらず、これらのテストの対象にもなっていません。

## まとめと次のステップ

に戻り、 [3つのシナリオ](../../README.md#three-illustrative-scenarios)
の説明と出力を比較してください。このサンプルは合成データとレビュープロンプトを取得しますが、
承認を強制したりモデルを呼び出したりはしません。次に、
親レッスンの理解度チェックに取り組んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
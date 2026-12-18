# Python電卓MCPサンプル

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17** と **mcp==2.3.0を使用します**.

この任意のサンプルは [最初のサーバー](../../01-first-server/README.md).
ローカルのstdio接続を介して4つの算術ツールを公開します。AIサービスやAPIキーは
必要ありません。

## 学べること

ローカルの電卓を実行し、無効な除算がどのように報告されるかを確認します。

## 前提条件

上記の最初のサーバーのレッスンを確認し、CPython 3.13.17とMCP
Python SDKを使用します。

## セットアップと実行

このディレクトリで次を実行します。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
サーバーは標準入力でJSON-RPCを待ち受けます。最新のMCPホストを、この環境のPython実行ファイルと
スクリプトの絶対パスを使うように設定してください。
ウェブページを表示せず、クライアントの接続を待つのは正常な動作です。
停止するにはCtrl+Cを押します。

## 学習内容と確認事項

SDKは次のツールのスキーマを生成します： `add`, `subtract`, `multiply`、および `divide`.
各スキーマには、ツールが想定する入力が記述されています。stdioでは、クライアントと
サーバーは標準入出力を介して通信します。
ゼロ除算を行うと `isError: true`が返されます。成功したように見せかけた文字列ではありません。
このサンプルでは、バージョンを注入したりエラーレスポンスを書き換えたりする独自のストリームラッパーではなく、
SDK標準のディスカバリーとメタデータを使用します。

リポジトリのルートで次を実行します。

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

ワイヤープロトコルのテスト範囲については、 [共通テストマトリックス](../../tests/python/README.md) を参照してください。対象範囲は
と制限事項です。 `test_calculator.py` このサンプルはpytestでも単独で実行できます。

## トラブルシューティング

Pythonで `mcp`をインポートできない場合は、仮想環境を有効にして
`requirements.txt` をこのサンプルのディレクトリからインストールしてください。 `pytest` が見つからない場合は、
上記のテスト要件をインストールしてください。ホストはHTTPポートに接続するのではなく、stdioの
サブプロセスとしてサーバーを起動する必要があります。

実装例： [公式SDKのツール](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 理解度チェック

除数がゼロの場合はどうなりますか？ツールはエラー結果を返します。

## まとめ

ローカルサーバーは4つの算術ツールを公開し、ゼロ除算を拒否します。

## 次のステップ

次は [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
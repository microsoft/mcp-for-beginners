# Python計算機MCPサンプル

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17** と **mcp==2.3.0**.

この任意のサンプルは、 [最初のサーバー](../../01-first-server/README.md).
ローカルのstdio接続を介して4つの算術ツールを提供し、AIサービスやAPIキーを
必要としません。

## 学べること

ローカルの計算機を実行し、無効な除算がどのように報告されるかを確認します。

## 前提条件

上記の最初のサーバーのレッスンを確認し、MCP Python SDKとともにCPython 3.13.17を
使用してください。

## セットアップと実行

このディレクトリから実行します:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
サーバーは標準入力でJSON-RPCを待ち受けます。最新のMCPホストを、
この環境のPython実行ファイルとスクリプトの絶対パスを使って設定してください。
ウェブページを表示するのではなく、クライアントの接続を待つのが通常の動作です。
停止するにはCtrl+Cを押します。

## 学習内容と確認事項

SDKは次のツールのスキーマを生成します: `add`, `subtract`, `multiply`、および `divide`.
各スキーマには、ツールが想定する入力が記述されています。stdioでは、クライアントと
サーバーは標準入力と標準出力を介して通信します。
ゼロ除算では `isError: true`が返されます。成功を示す文字列ではありません。
このサンプルでは、バージョンの注入やエラーレスポンスの書き換えを行う独自のストリームラッパーではなく、
SDK標準のディスカバリーとメタデータを使用します。

リポジトリのルートから実行します:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

通信プロトコルのテスト範囲と [共通テストマトリクス](../../tests/python/README.md) については、
制限事項も確認してください。 `test_calculator.py` また、pytestで単独実行することもできます。

## トラブルシューティング

Pythonで `mcp`をインポートできない場合は、仮想環境を有効にして、
`requirements.txt` このサンプルディレクトリからインストールしてください。 `pytest` が見つからない場合は、
上記のテスト要件をインストールしてください。ホストはHTTPポートに接続するのではなく、stdioのサブプロセスとしてサーバーを起動する必要があります。
ソースパターン:

ソースパターン: [公式SDKツール](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## 理解度を確認する

除数がゼロの場合、どうなりますか？ツールはエラー結果を返します。

## まとめ

ローカルサーバーは4つの算術ツールを提供し、ゼロ除算を拒否します。

## 次のステップ

引き続き [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
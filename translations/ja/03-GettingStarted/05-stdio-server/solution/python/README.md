# 低レベルのPython stdioサーバー

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

標準入力と標準出力を介してMCPツールのリクエストを処理するサーバーを見ていきます。
ホストはサーバーをサブプロセスとして起動し、JSON-RPCメッセージを
(構造化されたリクエストとレスポンス) として、それらのストリームを通じて送受信します。

## 学習内容

低レベルのハンドラーを使ってツールを一覧表示し、呼び出しを検証する方法。

## 前提条件

CPython **3.13.17** と **mcp==2.3.0**.

## セットアップと実行

このディレクトリで、次のようにします。

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
サーバーはstdinで待機します。この環境の
Python実行ファイルと `server.py`.
の絶対パスを指定して、最新のMCPホストに接続してください。
診断出力はstderrに出力してください。stdoutにはJSON-RPCのみが出力されます。
サーバーは与えられた名前と数値をstderrに記録します。機密情報を含まない例の値を使い、ログを共有する前に確認してください。

## 学べること

低レベルの `Server` では `on_list_tools` と `on_call_tool` のハンドラーを登録します。
従来のデコレーターではなく、次のものを公開します。 `add`, `multiply`, `get_greeting`、および
`get_server_info`。 `MCPServer`とは異なり、低レベルのハンドラーでは次のものを検証する必要があります。
引数を検証する必要があります。この例では、各呼び出しを、公開されているJSON Schemaに照らして検証します。
スキーマには、想定される引数名と型が記述されています。
無効な引数や未知のツールに対しては、明示的なエラー結果が返されます。
たとえば、次を呼び出すと `add` を指定した場合 `{"a": 5, "b": 3}` テキストが返されます `8`.

リポジトリルートから [共通のPythonテスト](../../../tests/python/README.md) を実行してください。テストは実際のサブプロセスを検出して、すべてのツールを呼び出し、
最新の結果メタデータと未対応バージョンのエラーを確認します。
ソースコードの例：

公式の低レベルサーバーガイド [。](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## サーバーを試す

共通テストの依存関係をインストールした後、リポジトリの
ルートで、同じPython環境を使って次のコマンドを実行します。

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

選択したテストは成功するはずです。テストは独自のサーバーサブプロセスを起動するため、
終了したら、最初のターミナルでサーバーを停止してください。

## トラブルシューティング

インポートに失敗する場合は、サンプルと共通テストの依存関係が含まれる環境を有効にしてください。Windowsで検出がタイムアウトする場合は、
テスト用ターミナルで次の設定を試してから、コマンドを再実行してください。
`PYTHONUNBUFFERED=1` を設定します。
PowerShellでは、次のように設定します `$env:PYTHONUNBUFFERED = "1"`.

## 理解度を確認する

この低レベルのハンドラーは、ツールの引数をどう扱う必要がありますか？ツールを実行する前に、
公開されているスキーマに照らして検証します。

## まとめ

このサーバーはツールへの入力を検証し、stdioを介してMCPメッセージを送受信します。

## 次のステップ

続いて、 [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
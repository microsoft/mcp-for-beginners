# 低レベルのPython標準入出力サーバー

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

標準入力と標準出力を介してMCPツールのリクエストを処理するサーバーを見てみましょう。
ホストはサーバーをサブプロセスとして起動し、JSON-RPCメッセージを
(構造化されたリクエストとレスポンスとして) これらのストリームを介してやり取りします。

## 学習内容

低レベルのハンドラーを使ってツールを一覧表示し、呼び出しを検証する方法。

## 前提条件

CPython **3.13.17** と **mcp==2.3.0**.

## セットアップと実行

このディレクトリから：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
サーバーは標準入力で待機します。この環境の
Python実行ファイルと、 `server.py`.
診断出力はstderrに出力してください。stdoutにはJSON-RPCのみが流れます。
サーバーは、渡された名前と数値をstderrに記録します。機密情報を含まない
サンプル値を使い、ログを共有する前に確認してください。

## 学べること

低レベルの `Server` は受け取り、 `on_list_tools` および `on_call_tool` のハンドラーを使います。従来のデコレーターではありません。低レベルのAPIでは
代わりに、次の機能を公開します： `add`, `multiply`, `get_greeting`、および
`get_server_info`。一方、 `MCPServer`では、低レベルハンドラーが検証する必要があります
引数を検証します。この例では、各呼び出しを公開されているJSON Schemaに照らして検証します。
スキーマには、想定される引数名と型が記述されています。
無効な引数や不明なツールに対しては、明示的なエラー結果が返されます。
たとえば、 `add` を指定して呼び出すと、 `{"a": 5, "b": 3}` テキストが返されます `8`.

次を実行してください： [共通のPythonテスト](../../../tests/python/README.md) から
リポジトリのルートディレクトリで実行します。テストでは実際のサブプロセスが検出され、すべてのツールが呼び出され、
最新の結果メタデータと未対応バージョンのエラーが確認されます。

実装例： [公式の低レベルサーバーガイド](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## サーバーを試す

共通テストの要件をインストールした後、リポジトリのルートディレクトリで
同じPython環境を使って、次を実行します：

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

選択したテストが成功するはずです。テストでは独自のサーバーサブプロセスが起動するため、
終了したら、最初のターミナルでサーバーを停止してください。

## トラブルシューティング

インポートに失敗する場合は、サンプルと共通テストの要件が含まれる環境を有効にしてください。Windowsで検出がタイムアウトする場合は、
設定してから
`PYTHONUNBUFFERED=1` テスト用ターミナルでコマンドを再実行してください。
PowerShellでは、次のように設定します： `$env:PYTHONUNBUFFERED = "1"`.

## 理解度を確認する

この低レベルハンドラーはツール引数に対して何をする必要がありますか？公開されているスキーマに照らして
ツールを実行する前に検証します。

## まとめ

サーバーはツールの入力を検証し、stdioを介してMCPメッセージをやり取りします。

## 次のステップ

続いて [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
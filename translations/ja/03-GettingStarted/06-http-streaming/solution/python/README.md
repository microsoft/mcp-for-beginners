# HTTP経由でMCPの進捗をストリーミングする

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ツール呼び出し中に進捗を報告するローカルHTTPサーバーとクライアントを実行します。

## 学べること

Streamable HTTP経由でリクエスト単位の進捗通知を受信します。
これらの通知は、それを発生させたツールリクエストに属します。

## 前提条件

CPythonを使用し **3.13.17** と **mcp==2.3.0**.

## セットアップと実行

このディレクトリから：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
同じ環境を使い、2つ目のターミナルで次を実行します `python client.py`.
エンドポイントは `http://127.0.0.1:8000/mcp`.
増加していく進捗レポートが表示されます `1.0/3.0`, `2.0/3.0`, `3.0/3.0`、続いて
処理されたファイル名とメッセージが表示されます `hello`.

## 学べること

`process_files` は作業をシミュレートし、ディスクからファイルを読み取りません。
`ctx.report_progress` 通知をServer-Sent Eventsとして送信します (SSE) 内の
HTTP POST応答。通常のFastAPI `/stream` ルートはMCP
実装ではなく、ここでは使用されません。以前の `welcome.html` を提供していない
このサンプル

サーバーはステートレスです。各リクエストに独自のプロトコルコンテキストが含まれます。また、
ループバックインターフェースのみにバインドし (ローカルマシン) 、HostヘッダーとOriginヘッダーを検証して
受け入れるアドレスとブラウザーオリジンを制限します。
クライアントは最新のディスカバリーとリクエストごとのメタデータを使用します。次のものは送信せず
`initialize`、セッションヘッダーを使用したり、独立したGETストリームを開いたりしません。
有効にしないでください `json_response=True` ストリーミング進捗が必要な場合は。
この認証なしのローカルレッスンはインターネット向けのデプロイではありません。エンドポイントを他のユーザーに公開する前に、
認可のレッスンに進んでください。

次の [共通のPythonテスト](../../../tests/python/README.md) を
リポジトリのルートから実行します。実際のHTTP進捗、ルーティングヘッダー、バージョンエラー、および拒否されるHost
と/Originの値を検証します。

ソースのパターン： [SDKの進捗](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
と [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## トラブルシューティング

クライアントが接続できない場合は、最初のターミナルでサーバーがまだ実行中で、ポート8000がすでに使用されていないことを確認してください。インポートに失敗する場合は、
要件をインストールした環境を有効にしてください。
要件をインストールした環境を有効にしてください。

## 理解度を確認

は `process_files` ディスクからファイルを読み取りますか？いいえ。作業をシミュレートし、指定された名前について
進捗を報告します。

## まとめ

ローカルHTTPサーバーの実行中、クライアントはリクエスト単位の進捗を受信します。

## 次のステップ

次に進みましょう： [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
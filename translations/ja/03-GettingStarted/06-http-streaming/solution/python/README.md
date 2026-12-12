# HTTP経由でMCPの進捗をストリーミングする

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ツール呼び出し中に進捗を報告する、ローカルHTTPサーバーとクライアントを実行します。

## 学習内容

Streamable HTTP経由でリクエスト単位の進捗通知を受信します。
これらの通知は、通知を発生させたツールリクエストに属します。

## 前提条件

CPython **3.13.17** と **mcp==2.3.0**.

## セットアップと実行

このディレクトリで次を実行します：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOSまたはLinuxでは、次のコマンドで有効化します `source .venv/bin/activate`.
同じ環境を使う2つ目のターミナルで、次を実行します `python client.py`.
エンドポイントは次のとおりです `http://127.0.0.1:8000/mcp`.
進捗報告が順次増えていくことを確認してください `1.0/3.0`, `2.0/3.0`, `3.0/3.0`。続いて
処理済みのファイル名とメッセージが表示されます `hello`.

## 学習内容

`process_files` は作業をシミュレートします。ディスクからファイルを読み込むことはありません。
`ctx.report_progress` Server-Sent Eventsとして通知を送信します (SSE) の
HTTP POSTレスポンス。通常のFastAPI `/stream` ルートはMCPの
実装ではなく、ここでは使用しません。以前の `welcome.html` は、このサンプルでは提供されていません
。

サーバーはステートレスです。各リクエストはそれぞれ独自のプロトコルコンテキストを持ちます。サーバーは
ループバックインターフェースのみにバインドし (ローカルマシン) 、HostとOriginを検証して
受け入れるアドレスとブラウザーのオリジンを制限します。
クライアントは最新のディスカバリーとリクエスト単位のメタデータを使用します。クライアントは
`initialize`を送信せず、セッションヘッダーも使用せず、独立したGETストリームも開きません。
進捗のストリーミングが必要な場合は、 `json_response=True` を有効にしないでください。
認証のないこのローカル向けレッスンは、インターネットに公開するためのものではありません。他のユーザーにエンドポイントを公開する前に、
認可のレッスンに進んでください。

次を実行します： [共通のPythonテスト](../../../tests/python/README.md) をリポジトリの
ルートから実行します。このテストでは、実際のHTTP進捗、ルーティングヘッダー、バージョン
エラー、および拒否されたHostと/Originの値を検証します。

ソースコードの例： [SDKの進捗](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
と [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## トラブルシューティング

クライアントが接続できない場合は、最初のターミナルでサーバーが引き続き実行中か、ポート8000がすでに使用されていないかを確認してください。インポートに失敗する場合は、
requirementsをインストールした環境を有効化してください。
要件をインストールした環境を有効化してください。

## 理解度チェック

は `process_files` ディスクからファイルを読み込みますか？いいえ。作業をシミュレートし、指定された名前について進捗を報告します。
指定された名前について進捗を報告します。

## まとめ

ローカルHTTPサーバーの実行中、クライアントはリクエスト単位の進捗を受信します。

## 次のステップ

次に進みます： [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
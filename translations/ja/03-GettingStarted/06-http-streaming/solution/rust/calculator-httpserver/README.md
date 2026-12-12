# Rust Streamable HTTP サーバー

このレッスンは [MCP 仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Streamable HTTP 経由でローカルの Rust 計算機サーバーを実行します。

## 学習内容

HTTP 経由で加算ツールを提供し、テストします。

## 前提条件

公式の Rust SDK `rmcp` と、Inspector 用の Node.js を使用します。
Rust 1.100.1 を使用します (エディション 2024).
以下のコマンドは、このディレクトリから実行してください。
次のレッスンを確認してください： [Streamable HTTP のレッスン](../../../README.md).

## -1- 依存関係をインストールしてプロジェクトをビルドする

```bash
cargo build --locked
```

## -2- サンプルを実行する

```bash
cargo run --locked
```

サーバーは `http://127.0.0.1:8000` で待ち受け、Streamable HTTP 経由で MCP を提供します
次のアドレス `/mcp`。最初のサーバーの手順
[に記載されているとおり、ソースからビルドした Inspector 2.18.0 CLI を準備し、](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
その後、最新のプロトコルモードでテストします：

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

ツール呼び出しはテキストを返し、 `6` その内容は `isError: false`。PowerShell では、
`$env:INSPECTOR_CLI` の代わりに `"$INSPECTOR_CLI"` を使用し、末尾の各
`\` をバッククォートに置き換えてください。

これはローカルでの学習用サンプルであり、認証機能はありません。本番環境へのデプロイには使用しないでください。
ループバックにのみバインドし、 `Host` ヘッダーを確認します。ブラウザーからのリクエストで
`Origin` ヘッダーがある場合は拒否されます。コマンドラインクライアントは `Origin` ヘッダーがなければ許可されます。

各リクエストには、 `_meta` と標準の
`Mcp-Method` ヘッダーに含まれる (`Mcp-Name` ツール呼び出し用の)。サーバーはステートレスな
レスポンスを使用し、初期化ハンドシェイク、セッション ID、GET イベントストリームは使用しません。

## -3- サンプルをテストする

```bash
cargo test --locked
```

テストでは、未使用のループバックポートにバインドし、公式の Rust クライアントと生の HTTP リクエストを使って、探索、一覧表示、加算を実行します。
また、結果の型、一覧表示のキャッシュヒント、未対応のバージョン、拒否されるブラウザーのオリジンとホスト、
セッション ID が返されないこと、および GET エンドポイントがないことも確認します。
これらのテストでは、

## 学んだこと

リクエストごとのコンテキストを使用し、ステートレスな Streamable HTTP 経由で計算機ツールを提供する方法。

## トラブルシューティング

Inspector が接続できない場合は、サーバーがポート 8000 で実行されていること、
また、ほかのプロセスがそのポートを使用していないことを確認してください。

## 理解度チェック

ループバックサーバーは本番環境へのデプロイですか？ いいえ。呼び出し元を認証せず、
ローカルでの学習を目的としています。

## まとめ

このサーバーは、認証なしの加算ツールをローカルで HTTP 経由で提供します。

## 次のステップ

続けて [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
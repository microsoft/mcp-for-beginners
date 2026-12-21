# じゃんけんアプリの課題

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これはstdioスターターであり、別のプロジェクトにコピーするファイル一式ではありません。

## 学習内容

MCPアプリでツールの結果表示を拡張します。

## 前提条件

以下を確認し、 [MCP Appsのレッスン](../../README.md) に従って、Node.js 26.14.0 LTSを使用してください
また、リポジトリ全体をクローンしてください。

## ビルドと実行

このディレクトリから次の操作を行います。

```sh
cd my-app
npm ci
npm run build
```

次のコマンドを実行し、 `my-app`MCP Appsに対応した最新のホストを設定してサーバーを起動します
次の設定を使うか、 `node --import tsx main.ts`Inspectorで起動して呼び出します。

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

結果は勝ち、負け、または引き分けを示します。サーバーの手はランダムに選ばれます。
ホストまたはInspectorは、標準入力と標準出力を介してサーバーを起動します
(stdio)なので、別途 `npm start` をその接続用に実行しないでください。

## アプリを拡張する

この `play-rps` ツールは同梱の `ui://get-time/mcp-app.html` リソースにリンクしています。
の結果表示を `src/mcp-app.ts`で拡張してから再ビルドします。
[HTTPの完全なサンプル](../../code/typescript/README.md) に接続するには、
デスクトップのstdioホストを設定する代わりに、付属のブラウザーホストを使用してください。

## トラブルシューティング

UIリソースを読み込めない場合は、 `my-app` から再ビルドしてHTMLを生成してください。
Inspectorを使用してレジストリからインストールできない場合は、
[ソースからビルドする方法](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 理解度チェック

このstdioスターターにはブラウザーホストが含まれていますか？いいえ。リンク先のHTTP
サンプルとそのホストを使ってブラウザーでテストしてください。

## まとめ

ホストは、 `play-rps` ツールにリンクされたアプリリソースをレンダリングします。

## 次のステップ

変更内容を [HTTPの完全なサンプル](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
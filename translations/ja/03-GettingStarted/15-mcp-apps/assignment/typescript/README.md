# じゃんけんアプリの課題

このレッスンは次を対象としています [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これはstdioのスターターであり、別のプロジェクトにコピーするファイル一式ではありません。

## 学習内容

MCP Appでツール結果の表示を拡張します。

## 前提条件

次のレッスンを復習してください [MCP Appsのレッスン](../../README.md) また、Node.js 26.14.0 LTSを使用してください
リポジトリ全体をクローンした状態で。

## ビルドして実行する

このディレクトリで:

```sh
cd my-app
npm ci
npm run build
```

次のディレクトリ `my-app`で、MCP Appsに対応した最新のホストがサーバーを起動するよう設定します
を使う場合は `node --import tsx main.ts`を使うか、Inspectorで起動して呼び出します:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

結果は勝ち、負け、または引き分けを報告します。サーバーの選択はランダムです。
ホストまたはInspectorは、標準入力と標準出力を介してサーバーを起動します
(stdio)。そのため、その接続用に別途 `npm start` を実行しないでください。

## アプリを拡張する

この `play-rps` ツールは同梱された `ui://get-time/mcp-app.html` リソースにリンクしています。
内の結果表示を拡張し `src/mcp-app.ts`を再ビルドします。次の
[完全なHTTPの例](../../code/typescript/README.md) を使って接続し、
デスクトップのstdioホストを設定する代わりに、付属のブラウザーホストを使用してください。

## トラブルシューティング

UIリソースを読み込めない場合は、次の場所から再ビルドして `my-app` そのHTMLを生成してください。
Inspectorをレジストリからインストールできない場合は、次を参照してください:
[ソースからビルドする方法](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## 理解度チェック

このstdioスターターにはブラウザーホストが含まれていますか？いいえ。リンク先のHTTP
の例とそのホストを使って、ブラウザーでテストしてください。

## まとめ

ホストはアプリリソースを `play-rps` ツールにリンクして表示します。

## 次のステップ

変更内容を次のものと比較してください: [完全なHTTPの例](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
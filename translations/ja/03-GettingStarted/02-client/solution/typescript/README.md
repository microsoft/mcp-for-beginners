# このサンプルを実行する

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルのMCPサーバーを起動して通信するクライアントを実行します。

## 学習内容

プロンプトの取得、リソースの読み取り、ツールの呼び出しを行います。

## 前提条件

必要なもの： [Node.js](https://nodejs.org/) 26.14.0 LTS。サポート対象のLTSリリースを使用してください。
このサンプルは、 [クライアントのレッスン](../../README.md).
に付属しています。以下のコマンドをこのディレクトリから実行してください。

## -1- 依存関係をインストールする

```bash
npm ci
```

## -2- サンプルをビルドする

```bash
npm run build
```

これによりサーバー (`src/index.ts`) とクライアント (`src/client.ts`)
がコンパイルされます。 `build/`.

## -3- クライアントを実行する

```sh
npm run client
```

クライアントは標準入力と標準出力経由でサーバーを起動する (標準入出力)ため、
別のサーバー用ターミナルは必要ありません。プロンプトを取得し (再利用可能なメッセージ),
リソーステンプレート (リソースアドレスのパターン)を一覧表示して
`greeting://hello` を読み取り、 `add` を呼び出して終了します。

次のような結果が表示されます。

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

ツールの結果には、追加のメタデータが含まれる場合があります。

## トラブルシューティング

クライアントがサーバーを見つけられない場合は、まず `npm ci` と `npm run build` をこの
ディレクトリで実行してください。クライアントは `build/index.js` 自身を起動します。

## 理解度チェック

別のサーバー用ターミナルは必要ですか？いいえ。クライアントがstdioサーバーを起動します。

## まとめ

クライアントはサーバーを起動し、そのプロンプト、リソース、ツールを使用してから、サーバーを終了します。

## 次のステップ

続いて [LLMクライアントのレッスン](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
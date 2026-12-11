# このサンプルを実行する

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 学習内容

サーバーを起動し、ツール、リソース、プロンプトを確認します。

## 前提条件

必要なのは [Node.js](https://nodejs.org/) 26.14.0 LTS（ `npm` と `npx`を含みます）。サポート対象のLTSリリースを使用してください。
このサンプルは [最初のサーバー](../../README.md)に付属しています。次の機能を提供します。
加算ツール、挨拶リソース、コードレビュー用プロンプトです。コマンドは
このディレクトリから実行してください。

## 概念

ツールはアクションを実行し、リソースはデータを提供し、プロンプトは
再利用可能なメッセージを提供します。stdioはMCPメッセージをプロセスの標準
入力と出力を介して転送します。

## -1- 依存関係をインストールする

```bash
npm ci
```

## -2- サンプルをビルドする

```bash
npm run build
```

これは `src/index.ts` にコンパイルします `build/index.js`.

## -3- サンプルを実行する

```bash
npm start
```

サーバーはstdioトランスポートを使用するため、何も出力せず、stdinでクライアントを待ち受けます。停止するには `Ctrl+C` を押してください。

## -4- サンプルをテストする

手順3で起動したサーバーを実行し続ける必要はありません。Inspectorが独自のサーバーインスタンスを起動します。次のコマンドを実行してください。

```bash
npm run inspector
```

サンプルをテストできるビジュアルインターフェースを備えたWebサーバーが起動します。

サーバーが接続されたら、次の操作を行います。

- ツールの一覧を表示し、実行して `add`引数に2と4を指定すると、結果に6が表示されます。
- リソースとリソーステンプレートに移動して `greeting`名前を入力すると、指定した名前で挨拶が表示されます。
- プロンプトに移動して `review-code`コードを入力すると、そのコードのレビューを求めるプロンプトが表示されます。

### CLIモードでのテスト

起動したInspectorはNode.jsアプリです。次のコマンドを実行すると、CLIモードでも起動できます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

これによりサーバーのツールが一覧表示されます。出力には `add` ツールと、数値型の
`a` および `b` 入力が含まれます。以下のようになります（追加のメタデータが表示される場合があります）。

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

ツールを呼び出すには、次のように入力します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

返されるテキストには `3`が含まれます。以下のようになります（追加のメタデータが表示される
場合があります）。

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

挨拶リソースを読み取るには、次のように入力します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

返される内容には挨拶が含まれます。以下のようになります（追加の
メタデータが表示される場合があります）。

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> 詳しくは [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## トラブルシューティング

npmレジストリでInspector 2.18.0が見つからない場合は、
[ソースからビルドする手順](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
を使って、代わりにCLIをビルドしてください。ソースからビルドしたCLIはWeb UIとは別のものです。

## 理解度チェック

Inspectorを使うには、手順3で起動したサーバーを実行し続ける必要がありますか？いいえ。Inspectorは
独自のサーバーを起動します。

## まとめ

サーバーはstdioを介してツール、リソーステンプレート、プロンプトを公開します。

## 次のステップ

続いて [最初のクライアント](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
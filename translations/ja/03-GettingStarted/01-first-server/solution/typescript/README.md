# このサンプルを実行する

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## 学べること

サーバーを起動し、そのツール、リソース、プロンプトを確認します。

## 前提条件

必要なのは [Node.js](https://nodejs.org/) 26.14.0 LTSです。これには `npm` と `npx`が含まれています。サポート対象のLTSリリースを使用してください。
このサンプルは [最初のサーバー](../../README.md)に対応しています。サンプルには
加算ツール、あいさつ用リソース、コードレビュー用プロンプトが含まれています。以下のコマンドを
このディレクトリから実行してください。

## 概念

ツールはアクションを実行し、リソースはデータを提供し、プロンプトは再利用可能なメッセージを提供します。
Stdioは、プロセスの標準入出力を介してMCPメッセージを転送します。
入出力。

## -1- 依存関係をインストールする

```bash
npm ci
```

## -2- サンプルをビルドする

```bash
npm run build
```

これにより `src/index.ts` コンパイルされます `build/index.js`.

## -3- サンプルを実行する

```bash
npm start
```

サーバーはstdioトランスポートを使用するため、何も出力せず、stdin上でクライアントを待ちます。停止するには `Ctrl+C` を押してください。

## -4- サンプルをテストする

手順3で起動したサーバーを実行したままにする必要はありません。Inspectorがサーバーを独自に起動します。次のコマンドを実行してください。

```bash
npm run inspector
```

これにより、サンプルをテストできる視覚的なインターフェースを備えたWebサーバーが起動します。

サーバーに接続したら、次の操作を行います。

- ツールを一覧表示し、 `add`を試してください。引数に2と4を指定すると、結果に6が表示されます。
- リソースとリソーステンプレートに移動して、 `greeting`を選択し、名前を入力すると、指定した名前を含むあいさつが表示されます。
- プロンプトに移動して、 `review-code`を選択し、コードを入力すると、レビューを求めるプロンプトが表示されます。

### CLIモードでのテスト

起動したInspectorはNode.jsアプリです。次のコマンドを実行すると、CLIモードでも起動できます。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

サーバーのツール一覧を表示します。出力には `add` というツールがあり、数値型の
`a` および `b` を入力として受け取ります。以下のような形式です。追加のメタデータが表示されることもあります：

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

返されたテキストには `3`が含まれます。以下のような形式です。追加のメタデータ
が表示されることもあります：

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

あいさつリソースを読み取るには、次のように入力します。

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

返されたコンテンツにはあいさつが含まれます。以下のような形式です。追加の
メタデータが表示されることもあります：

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
に従って、代わりにCLIをビルドしてください。ソースからビルドしたCLIはWeb UIとは別のものです。

## 理解度を確認する

Inspectorを使うには、手順3で起動したサーバーを実行したままにする必要がありますか？いいえ。Inspectorは
独自にサーバーを起動します。

## まとめ

このサーバーはstdioを介して、ツール、リソーステンプレート、プロンプトを公開します。

## 次のステップ

次は [最初のクライアント](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
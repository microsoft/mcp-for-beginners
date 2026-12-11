# JavaScript計算機のサンプル

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この計算機はモジュール型SDK 2.4.0と最新のリクエストごとのstdioを使用します。起動
メッセージは標準エラー出力に送られ、標準出力はMCP JSON-RPCメッセージ専用です。次を使用してください：
Node.js 26.14.0 LTS。

このオプションのサンプルは [最初のサーバー](../../01-first-server/README.md).
に関連するもので、AIサービスやAPIキーなしでローカルMCPクライアントに算術ツールを公開します。

## 学べること

stdio経由で算術ツールを公開するローカルの計算機を実行し、テストします。

## 前提条件

上記の「最初のサーバー」のレッスンを確認し、Node.js 26.14.0 LTSを使用してください。
stdioは標準入力と標準出力を意味します。サーバーは
それらのストリームを介してローカルクライアントからリクエストを受け取ります。

以下は計算機の実装です： [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## インストール

から `03-GettingStarted/samples/javascript`、次を実行します：

```bash
npm install
```

## 実行

```bash
npm start
```

サーバーは標準入力からのMCPメッセージを待ち受けます。これはウェブサーバーではありません。
Ctrl+Cを押すと停止します。互換性のあるMCPホストからサブプロセスとして起動する必要があります。

## テスト

ローカルのstdioスモークテストを実行すると、サーバーが起動し、すべての計算機ツールを一覧表示して呼び出し、ゼロ除算を確認します：
：

```bash
npm test
```

このテストでは、ツールの検出、4つの算術演算、およびゼロ除算エラーを確認します。
依存関係が見つからない場合は、このディレクトリでインストール手順を実行してください。
サーバーが起動しない場合は、Node.js 26.14.0が選択されていることを確認してください。

## 理解度を確認する

なぜ `npm start` はウェブページを開かず、
クライアントからのstdio経由でMCPメッセージを待ち受けるのでしょうか。

## まとめ

この計算機はローカルのstdioクライアントに算術ツールを公開します。

## 次のステップ

次は [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
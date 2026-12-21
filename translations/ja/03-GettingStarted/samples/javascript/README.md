# JavaScript計算機のサンプル

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この計算機はモジュール型SDK 2.4.0と最新のリクエストごとのstdioを使用します。起動
メッセージはstderrに送られ、stdoutはMCP JSON-RPCメッセージ専用です。
Node.js 26.14.0 LTSを使用してください。

このオプションのサンプルは、 [最初のサーバー](../../01-first-server/README.md).
を補足するものです。AIサービスやAPIキーを使わず、ローカルのMCPクライアントに算術ツールを提供します。

## 学習内容

stdio経由で算術ツールを提供するローカルの計算機を実行してテストします。

## 前提条件

上記の最初のサーバーのレッスンを確認し、Node.js 26.14.0 LTSを使用してください。
stdioは標準入力と標準出力を意味します。サーバーは
これらのストリームを介してローカルクライアントからリクエストを受け取ります。

計算機の実装は次のとおりです。 [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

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

次のディレクトリで `03-GettingStarted/samples/javascript`を実行します。

```bash
npm install
```

## 実行

```bash
npm start
```

サーバーは標準入力でMCPメッセージを待ち受けます。Webサーバーではありません。
停止するにはCtrl+Cを押します。互換性のあるMCPホストからサブプロセスとして起動する必要があります。

## テスト

ローカルのstdioスモークテストを実行します。サーバーを起動し、すべての
計算機ツールを一覧表示して呼び出し、ゼロ除算を確認します。

```bash
npm test
```

このテストでは、ツールの検出、4つの算術演算、ゼロ除算時の
エラーを確認します。依存関係が不足している場合は、このディレクトリでインストール手順を実行してください。
サーバーが起動しない場合は、Node.js 26.14.0が選択されていることを確認してください。

## 理解度を確認する

なぜ `npm start` はWebページを開かないのでしょうか？このサーバーは、クライアントからstdio経由で
MCPメッセージを待ち受けます。

## まとめ

この計算機は、ローカルのstdioクライアントに算術ツールを提供します。

## 次のステップ

続けて [最初のクライアント](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
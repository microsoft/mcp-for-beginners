# MCP Apps

このレッスンの対象は [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 上級者向け（任意）。 **所要時間の目安:** 60～120分（
セットアップ時間を除く）。 **前提条件:** 「
[コア学習パス](../README.md#your-learning-path).

**任意の学習パス:** 「
[MRTRのエリシテーション](../../05-AdvancedTopics/mcp-protocol-features/README.md) を探索するか、
「 [学習パス](../README.md#your-learning-path).

MCP Appsを使うと、サーバーはツールの
結果とともにインタラクティブなインターフェースを提供できます。互換性のあるホストはそのインターフェースを表示できるため、学習者は別のフロントエンドを構築せずに
結果を操作できます。

## 概要

このレッスンでは、MCP Apps拡張機能を紹介し、互換性のあるホストでシンプルなアプリを作成して
試す方法を説明します。

## 学習目標

完全なTypeScriptサンプルは `code/typescript/my-app`から実行します。
`npm ci` の後に `npm test` をそのディレクトリから実行します。このテストではUIをビルドし、
stdio経由で公式SDKクライアントを使って、すべてのツールを呼び出し、すべてのリソースを読み込みます。
サンプルでは、モジュラーSDK 2.4.0、MCP Apps拡張機能2.0.4、
およびプロトコル `2026-07-28`.

このレッスンを終えると、次のことができるようになります。

- MCP Appsとは何かを説明する。
- MCP Appsを使う場面を説明する。
- 独自のMCP Appsを作成して統合する。

## MCP Appsの仕組み

MCP Appsの考え方は、基本的にレンダリング対象のコンポーネントとなる応答を提供することです。このようなコンポーネントには、ボタンのクリックやユーザー入力などの表示要素とインタラクティブな機能の両方を含められます。まずはサーバー側、つまりMCPサーバーから始めましょう。MCP Appコンポーネントを作成するには、ツールとアプリケーションリソースの両方を作成する必要があります。この2つはresourceUriによって結び付けられます。 
以下の断片で各要素を示します。すべてのインポート、リソース登録、および起動手順については、
[完全なサンプル](./code/typescript/README.md) を参照してください。
。

例を見てみましょう。何が関係し、それぞれがどのような役割を担うのかを図で確認しましょう。

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

この図は、コンポーネントとそのロジックを作成するためのアーキテクチャを示しています。

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

次に、バックエンドとフロントエンドそれぞれの役割を説明します。

### バックエンド

ここでは、次の2つを実現する必要があります。

- 操作対象のツールを登録する。
- コンポーネントを定義する。 

<strong>ツールの登録</strong>

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

前述のコードでは、動作を定義し、 `get-time`というツールを公開しています。入力は受け取りませんが、現在時刻を生成します。ユーザー入力を受け付ける必要があるツールには、 `inputSchema` を定義できます。 

<strong>コンポーネントの登録</strong>

同じファイルで、コンポーネントも登録する必要があります。

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

ここでは `resourceUri` を指定して、コンポーネントとそのツールを関連付けています。また、UIファイルを読み込んでコンポーネントを返すコールバックにも注目してください。

### コンポーネントのフロントエンド

バックエンドと同様、ここにも2つの要素があります。

- 純粋なHTMLで記述したフロントエンド。
- イベントやその処理（ツールの呼び出しや親ウィンドウへのメッセージ送信など）を扱うコード。

<strong>ユーザーインターフェース</strong>

ユーザーインターフェースを見てみましょう。

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

<strong>イベントの接続</strong>

最後はイベントの接続です。つまり、UIのどの部分にイベントハンドラーが必要か、イベントが発生したら何をするかを特定します。

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

上記のとおり、これはDOM要素をイベントに接続する通常のコードです。特に注目したいのは、 `callServerTool` の呼び出しで、最終的にバックエンドのツールを呼び出します。

## MCP Apps対応ホストと非対応ホスト

MCP Appsは、 `io.modelcontextprotocol/ui`.
という名前の、安定版の任意拡張機能です。これに対応するホストは、各リクエストの
`io.modelcontextprotocol/clientCapabilities` でこの拡張機能を通知します。
[拡張機能の概要](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
では、省略された拡張機能は非対応として扱うこと、またUI強化ツールを提供するサーバーも、
UI拡張機能に対応していないクライアント向けに、意味のあるテキストコンテンツを引き続き返すべきだと説明されています。
。

| 手順 | 拡張機能を通知するホスト `io.modelcontextprotocol/ui` | 拡張機能のないホスト |
| --- | --- | --- |
| ツールの一覧表示 | を読み取り、 `_meta.ui.resourceUri` を事前に読み込む場合があります。 `ui://` リソース。 | 通常のツールとして認識し、UIメタデータは利用しません。 |
| ツールの呼び出し | UIリソースをレンダリングします。通常は `_meta.ui.csp`を適用するサンドボックス化されたiframe内で表示し、その結果を渡します。 | ツールの `content`だけを表示します。たとえば、 `get-time`. |
| から得られる時刻文字列などです。 | 後続の操作 `callServerTool()` アプリはホストを通じて | を呼び出します。 |
| モデルまたはユーザーがツールを直接呼び出します。 | サーバーが前提にできること | 拡張機能が通知されたことだけです。ホストはそれでもレンダリングしないと判断できます。 |

レンダリングについては何も前提にできません。テキストの結果だけで意味が通じる必要があります。
このレッスンのサンプルにあるすべてのツールはテキスト結果を返すため、インターフェースをレンダリングできないホストでも動作します。サンプルの
[サーバーテスト](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) では、UI拡張機能を通知しない通常のSDKクライアントを使い、
すべてのツールを呼び出して、各結果のテキストを確認します。実践では、インターフェースにしか情報を載せないようにし、
プロトコル
への対応をMCP Appsへの対応とみなさず、 `2026-07-28` 代わりに通知された拡張機能を確認してください。
。

## ユーザー入力の処理

ここまでは、クリックするとツールを呼び出すボタンを持つコンポーネントを見てきました。入力欄などのUI要素を追加し、ツールに引数を送信できるか試してみましょう。FAQ機能を実装します。動作は次のとおりです。

- ボタンと入力要素を用意し、ユーザーが「Shipping」などの検索キーワードを入力できるようにします。これにより、バックエンドのツールを呼び出し、FAQデータを検索します。
- 前述のFAQ検索に対応するツール。

まず、バックエンドに必要な機能を追加しましょう。

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

ここでは、 `inputSchema` に値を設定し、 `zod` 次のようなスキーマを指定しています。

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

上記のスキーマでは、 `query` という入力パラメーターを宣言し、任意項目としてデフォルト値を「shipping」にしています。 

では次に、 *mcp-app.html* に進み、作成するUIを見てみましょう。

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

表示されるラベルで入力内容を示します。次に、
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

のイベントを設定します。

- 上記のコードでは、次のことを行います。
- インタラクティブなUI要素への参照を作成する。 `app.callServerTool()` ボタンのクリックを処理して入力要素の値を取り出し、さらに `name` を呼び出して `arguments` と `query` を値として渡す。 

を呼び出すと、実際には親ウィンドウにメッセージが送信され、そのウィンドウがMCPサーバーを呼び出します。 `callServerTool` 。

### 試してみる

実行すると、次のように表示されます。
以下の画像は例を示しています。ホストのインターフェースは異なる場合があります。

![読み込み中の応答と「Get FAQ Response」ボタンを表示したFAQ検索欄](../../../../translated_images/ja/faq.f78abe6b2cc68c83.webp)

次に、「warranty」のような入力で試した例です。

![「warranty」の検索結果に1年間の保証の応答とサーバー時刻を表示](../../../../translated_images/ja/faq-input.3e276f1c3d7e061e.webp)

このコードを実行するには、 [コードのセクション](./code/README.md)

## Visual Studio Codeでのテスト

サンプルサーバーを実行した状態で、 **Copilot** をVS Codeのセッション
対象として選択します。「 **MCP: Add Server**, 」を実行し、 **HTTP**, を選んで、
`http://127.0.0.1:3001/mcp`を入力します。サーバーに名前を付けてから、 **Global** >
**を選択します。**. 信頼に関する確認が表示されたら、内容を確認してから承認してください。他の設定先については、
[構成リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を参照してください。

ホストに `get-faq` を使うよう指示し、ツール呼び出しの詳細を確認します。モデルの選択と
ホストのインターフェースは異なる場合があります。

![VS CodeがSearch FAQツールの実行許可を求めています。](../../../../translated_images/ja/vscode-run.16cbab9436499f32.webp)

たとえば、ホストはFAQインターフェースを表示できます。

![保証に関する応答を表示した、VS CodeのFAQインターフェース。](../../../../translated_images/ja/vscode-ui.f2771dcfce25ca0f.webp)

## 課題

じゃんけんゲームを作成してください。次の要素を含めます。

UI：

- 選択肢のドロップダウンリスト
- 選択を送信するボタン
- 誰が何を選び、誰が勝ったかを表示するラベル

サーバー：

- 「choice」を入力として受け取るじゃんけんツールを用意します。また、コンピューター側の選択肢を表示して勝者を判定します。

## 解答

[解答](./assignment/README.md)

## まとめ

MCP Appsを使うと、サーバーはデータとともにインターフェースを提供できます。ホストは
インターフェースをiframe内に表示し、そのメッセージをサーバーに中継できます。
JavaScriptとReactのライブラリを使うと、この通信を管理できます。

## 重要なポイント

このレッスンで学んだことは次のとおりです。

- MCP Appsは、データとUI機能の両方を提供したい場合に役立つ新しい標準です。
- ホストはアプリのインターフェースをiframe内に分離できます。ただし、分離するだけでは、
  アプリやその権限、ホストのセキュリティ制御を確認する必要がなくなるわけではありません。

## 理解度を確認する

アプリをiframeに配置するだけで、安全だと信頼できるようになりますか？いいえ。
アプリ、権限、メッセージ処理、ホストのセキュリティ制御も確認してください。

## 次のステップ

「 [学習パス](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
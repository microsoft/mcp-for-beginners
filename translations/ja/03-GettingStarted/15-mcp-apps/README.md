# MCP Apps

このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**レベル:** 上級（任意）。 **所要時間の目安:** 60～120分（
セットアップ時間を除く）。 **前提条件:** でサーバーを構築してテストする
[コア学習パス](../README.md#your-learning-path).

**任意の学習パス:** を学ぶ
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) または
に戻る [学習パス](../README.md#your-learning-path).

MCP Appsを使うと、サーバーはツールの
結果とともにインタラクティブなインターフェースを提供できます。対応ホストはそのインターフェースを表示できるため、学習者は別途フロントエンドを構築せずに
結果を操作できます。

## 概要

このレッスンではMCP Apps拡張機能を紹介し、対応ホストでシンプルなアプリを構築して
試す方法を説明します。

## 学習目標

TypeScriptの完全なサンプルについては、 `code/typescript/my-app`を実行し、
`npm ci` に続けて `npm test` をそのディレクトリから実行してください。テストではUIをビルドし、
stdio経由で公式SDKクライアントを使ってすべてのツールを呼び出し、すべてのリソースを読み込みます。サンプルでは、モジュラーSDK 2.4.0、MCP Apps拡張機能 2.0.4、
およびプロトコル
を使用します。 `2026-07-28`.

このレッスンを終えると、次のことができるようになります。

- MCP Appsとは何かを説明する。
- MCP Appsを使う場面を理解する。
- 独自のMCP Appsを構築して統合する。

## MCP Appsの仕組み

MCP Appsの考え方は、本質的にレンダリング対象となるコンポーネントをレスポンスとして提供することです。このようなコンポーネントには、表示要素だけでなく、ボタンのクリックやユーザー入力などのインタラクティブな機能も含められます。まずはサーバー側、つまりMCPサーバーから始めましょう。MCP Appコンポーネントを作成するには、ツールとアプリケーションリソースの両方を作成する必要があります。この2つはresourceUriによって関連付けられます。 
以下の断片で各要素を説明します。すべてのインポート、リソースの
[完全なサンプル](./code/typescript/README.md) 登録、起動手順については
こちらを参照してください。

例を見てみましょう。どのような要素が関わり、それぞれが何をするのかを図で確認します。

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

この図は、コンポーネントとそのロジックを作成する際のアーキテクチャを示しています。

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

続いて、バックエンドとフロントエンドそれぞれの役割を説明しましょう。

### バックエンド

ここでは、次の2つを実現する必要があります。

- 操作対象となるツールを登録する。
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

先ほどのコードでは動作を定義し、 `get-time`というツールを公開しています。入力は不要ですが、現在時刻を生成します。ツールでユーザー入力を受け付ける必要がある場合は、 `inputSchema` を定義できます。 

<strong>コンポーネントの登録</strong>

同じファイル内で、コンポーネントも登録する必要があります。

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

ここでは `resourceUri` を指定して、コンポーネントとそのツールを関連付けている点に注目してください。また、UIファイルを読み込んでコンポーネントを返すコールバックも重要です。

### コンポーネントのフロントエンド

バックエンドと同様に、こちらにも2つの要素があります。

- 純粋なHTMLで記述されたフロントエンド。
- イベントを処理し、ツールの呼び出しや親ウィンドウへのメッセージ送信などの処理を行うコード。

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

最後の要素はイベントの接続です。つまり、UI内のどの部分にイベントハンドラーが必要か、イベントが発生したときに何をするかを特定します。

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

上記のとおり、これはDOM要素をイベントに紐付ける通常のコードです。注目すべきなのは、 `callServerTool` を呼び出す箇所で、これによってバックエンドのツールが呼び出されます。

## MCP Appsに対応するホストと対応しないホスト

MCP Appsは、 `io.modelcontextprotocol/ui`.
という名称の任意の安定版拡張機能です。対応ホストは、各リクエストの
`io.modelcontextprotocol/clientCapabilities` でこの拡張機能を通知します。
[拡張機能の概要](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
では、拡張機能が省略されている場合は非対応として扱うこと、またUI拡張機能に対応しないクライアントに対しても、UI強化ツールを提供するサーバーは
意味のあるテキストコンテンツを返すべきであると説明されています。
とあります。

| 手順 | 拡張機能を通知するホスト `io.modelcontextprotocol/ui` | 拡張機能のないホスト |
| --- | --- | --- |
| ツールの一覧表示 | を読み込み、 `_meta.ui.resourceUri` リソースを事前読み込みする場合もあります。 `ui://` 。 | 通常のツールとして認識し、UIメタデータは利用しません。 |
| ツールの呼び出し | UIリソースをレンダリングします。通常は、 `_meta.ui.csp`を適用するサンドボックス化されたiframe内で表示し、結果を渡します。 | ツールの `content`みを表示します。たとえば、 `get-time`. |
| から取得した時刻の文字列などです。 | 後続の操作 `callServerTool()` アプリはホスト経由で | を呼び出します。 |
| モデルまたはユーザーがツールを直接呼び出します。 | サーバーが想定できること | 拡張機能が通知されたことだけです。ホストがレンダリングしないこともあります。 |

レンダリングについては何も想定できません。テキストの結果だけで内容が完結している必要があります。
このレッスンのサンプルにあるすべてのツールはテキスト結果を返すため、インターフェースをレンダリングできないホストでも
[引き続き動作します。サンプルの](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) サーバーテスト
では、UI拡張機能を通知しない通常のSDKクライアントを使用し、
すべてのツールを呼び出して各結果のテキストを検証します。実践では、インターフェースにしか情報を載せないこと、またプロトコルの
対応を `2026-07-28` MCP Apps対応と見なすことは避け、代わりに通知された
拡張機能を確認してください。

## ユーザー入力への対応

ここまでは、クリックするとツールを呼び出すボタンを持つコンポーネントを見てきました。入力フィールドなどのUI要素を追加し、ツールに引数を渡せるか試してみましょう。FAQ機能を実装してみます。次のように動作するものとします。

- ボタンと入力欄を用意し、ユーザーが「配送」などのキーワードを入力できるようにします。これによりバックエンドのツールを呼び出し、FAQデータを検索します。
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

ここでは、 `inputSchema` に値を設定し、 `zod` このようなスキーマを与えています。

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

上記のスキーマでは、 `query` という入力パラメーターを宣言し、任意項目としてデフォルト値「shipping」を設定しています。 

では、次に *mcp-app.html* を見て、作成するUIを確認しましょう。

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

内のイベントを接続します。

- 上記のコードでは、次の処理を行います。
- インタラクティブなUI要素への参照を作成する。 `app.callServerTool()` ボタンのクリックを処理し、入力要素の値を取得して、さらに `name` を `arguments` および `query` を値として渡して呼び出す。 

実際に `callServerTool` を呼び出すと、親ウィンドウにメッセージが送信され、そのウィンドウがMCPサーバーを呼び出します。

### 試してみる

試してみると、次のように表示されます。
以下の画像はサンプルを示しています。ホストのインターフェースは異なる場合があります。

![FAQの検索語入力欄、読み込み中の応答、FAQ応答を取得ボタン](../../../../translated_images/ja/faq.f78abe6b2cc68c83.webp)

こちらは「warranty」などを入力して試した例です。

![保証期間の回答とサーバー時刻が表示された保証検索結果](../../../../translated_images/ja/faq-input.3e276f1c3d7e061e.webp)

このコードを実行するには、 [コードのセクション](./code/README.md)

## に進みます。

Visual Studio Codeでのテスト **サンプルサーバーを実行した状態で、** VS Codeセッションとして
を選択します。 **を実行し、**, を選んで、 **を選択し、**, を入力します。
`http://127.0.0.1:3001/mcp`サーバーに名前を付けてから、 **を選択します。** >
**Copilot Global**. 信頼に関する確認が表示された場合は、内容を確認してから承認してください。ほかの設定先については、
[構成リファレンス](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
を参照してください。

ホストに `get-faq` を使うよう依頼し、ツール呼び出しの詳細を確認します。モデルの
選択内容とホストのインターフェースは異なる場合があります。

![VS CodeがSearch FAQツールの実行許可を求めている画面。](../../../../translated_images/ja/vscode-run.16cbab9436499f32.webp)

たとえば、ホストはFAQインターフェースを表示することがあります。

![保証に関する回答が表示されたVS CodeのFAQインターフェース。](../../../../translated_images/ja/vscode-ui.f2771dcfce25ca0f.webp)

## 課題

じゃんけんゲームを作成してください。次の要素を含めます。

UI：

- 選択肢を含むドロップダウンリスト
- 選択を送信するボタン
- 各自の選択と勝者を表示するラベル

サーバー：

- 入力として「choice」を受け取るじゃんけんツールを用意します。コンピューターの選択肢も表示し、勝者を判定します。

## 解答

[解答](./assignment/README.md)

## まとめ

MCP Appsを使うと、サーバーはデータとともにインターフェースを提供できます。ホストは
そのインターフェースをiframe内に表示し、メッセージをサーバーに中継できます。
JavaScriptとReactのライブラリを使うと、この通信を管理できます。

## 重要なポイント

このレッスンでは、次のことを学びました。

- データとUI機能の両方を提供したい場合、MCP Appsは役立つ新しい標準です。
- ホストはアプリのインターフェースをiframe内に隔離できます。ただし、隔離するだけでは、
  アプリやその権限、ホストのセキュリティ制御を確認する必要がなくなるわけではありません。

## 理解度を確認する

アプリをiframeに配置するだけで、安全に信頼できるようになりますか？いいえ。
アプリ、権限、メッセージ処理、ホストのセキュリティ制御も確認してください。

## 次のステップ

次の場所に [戻ってください。](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# 例：基本ホスト

このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ローカルの参考用ホストで、現在のMCPサーバーに接続して
別オリジンのiframeサンドボックスを通じてツールUIを表示します。本番環境における
任意の信頼できないアプリケーションに対するセキュリティ境界ではありません。

この基本ホストは、ローカル開発中にMCP Appsをテストするためにも使用できます。

## 学習内容

ホストをローカルのアプリサーバーに接続し、ツールUIの表示方法を確認します。

## 前提条件

Node.js 26.14.0 LTSとブラウザーを使用します。リポジトリ全体をクローンし、
次を確認してください： [MCP Appsレッスン](../../../README.md).

## 主要ファイル

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Reactホスト
  ツールの選択、パラメーター設定、iframe管理を担当します。
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - 外側の
  iframeプロキシで、検証と双方向のメッセージ中継を行います。
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - サーバー接続、
  ツール呼び出しとAppBridgeのセットアップ。

## はじめに

次を実行して `npm test` Vitest 4でテーマの回帰テストを行い、
`npm run build` 両方のホストページの型チェックとバンドルを行います。
まず、 [アプリサーバー](../../../code/typescript/README.md).
をビルドして起動します。次に、このディレクトリからホストを起動します：

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

デフォルトでは、ホストは `http://127.0.0.1:3001/mcp` 固定された
`2026-07-28` 検出を使用し、SSEやレガシーフォールバックは使用しません。ホストの両ポート
8080と8081は空いている必要があります。サーバーは次のアドレスのみにバインドし、 `127.0.0.1` また、次を拒否します
許可リストにないHostとOrigin。異なるMCPエンドポイントを設定するには、JSON
配列を次に指定します： `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

ブラウザーでサーバーと `get-time` ツールを選択し、次に **呼び出し
ツール**. を選択します。返されたタイムスタンプと表示されたインターフェースを確認してください。タイムスタンプは
変わります。

## アーキテクチャ

この例では、UIを分離するために二重iframeサンドボックスパターンを使用します：

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**iframeが2つある理由?**

- 外側のiframeは別のオリジンで実行されます (（ポート8081）)これにより、直接の
  ホストへのアクセスを防ぎます。
- 内側のiframeはHTMLを `srcdoc` 経由で受け取り、sandbox
  属性によって制限されます。
- メッセージは外側のiframeを経由し、そこで検証および中継されます。

オリジンの分離とsandboxの制限により、ホストDOMへのアクセスを抑制します。
外部アプリのコンテンツを信頼する前に、メッセージの検証、CSP、許可するリソースドメイン、認可、
デプロイ設定を確認してください。

## トラブルシューティング

ホストが接続できない場合は、アプリサーバーが
`http://127.0.0.1:3001/mcp` で実行中であり、ポート8080と8081が空いていることを確認してください。
インターフェースが表示されない場合は、ツールの結果を確認し、アプリ
サーバーのUIを再ビルドしてください。

## 理解度チェック

iframeの制限があれば、アプリのセキュリティ対策を確認しなくてもよいでしょうか？いいえ。
メッセージの検証、権限、デプロイ設定も確認してください。

## まとめ

ホストはMCPサーバーに接続し、リンクされたアプリリソースを表示します。

## 次のステップ

次に戻ってください： [MCP Appsレッスン](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
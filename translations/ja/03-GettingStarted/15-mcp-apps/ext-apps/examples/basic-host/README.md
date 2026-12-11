# 例：基本ホスト

このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

現在のMCPサーバーに接続し、次を描画するローカル参照ホストです：
別オリジンのiframeサンドボックス経由のツールUIです。本番環境における
任意の信頼できないアプリケーション向けのセキュリティ境界ではありません。

この基本ホストは、ローカル開発中にMCP Appsをテストする用途にも使用できます。

## 学習内容

ホストをローカルアプリサーバーに接続し、ツールUIがどのように描画されるかを確認します。

## 前提条件

Node.js 26.14.0 LTSとブラウザーを使用してください。リポジトリ全体をクローンした状態から始め、
次を確認してください： [MCP Appsのレッスン](../../../README.md).

## 主なファイル

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Reactホスト
  ツールの選択、パラメーター、iframeの管理を行います。
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - 外側の
  iframeプロキシ。検証と双方向のメッセージ中継を行います。
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - サーバー接続、
  ツール呼び出し、AppBridgeのセットアップを行います。

## はじめに

次を実行して `npm test` Vitest 4でテーマのリグレッションを確認し、
`npm run build` ホストの両方のページを型チェックしてバンドルします。
まず、 [アプリサーバー](../../../code/typescript/README.md).
をビルドして起動します。次に、このディレクトリからホストを起動します：

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

デフォルトでは、ホストは `http://127.0.0.1:3001/mcp` 固定された
`2026-07-28` ディスカバリーを使用し、SSEや旧式のフォールバックは使用しません。両ホストのポート
8080と8081が空いている必要があります。サーバーは次のアドレスのみにバインドし、 `127.0.0.1` 次を拒否します：
許可リストにないHostsとOrigins。異なるMCPエンドポイントを設定するには、JSONの
配列を次の場所に指定します： `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

ブラウザーでサーバーと `get-time` ツールを選択し、次に **呼び出し
ツール**. を選択します。返されたタイムスタンプと描画されたインターフェースを確認してください。タイムスタンプは
変化します。

## アーキテクチャ

この例では、UIを分離するために二重iframeサンドボックスパターンを使用します：

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**iframeを2つ使う理由?**

- 外側のiframeは別オリジン（ (ポート8081)）で動作し、ホストへの直接的な
  アクセスを防ぎます。
- 内側のiframeはHTMLを `srcdoc` 経由で受け取り、サンドボックスの
  属性による制限を受けます。
- メッセージは外側のiframeを経由します。外側のiframeがメッセージを検証して中継します。

オリジンの分離とサンドボックスの制限により、ホストのDOMへのアクセスが抑制されます。
外部アプリのコンテンツを信頼する前に、メッセージの検証、CSP、許可するリソースドメイン、認可、
デプロイ設定を確認してください。

## トラブルシューティング

ホストが接続できない場合は、アプリサーバーが次の場所で実行されていることを確認し、
`http://127.0.0.1:3001/mcp` ポート8080と8081が空いていることも確認してください。
インターフェースが表示されない場合は、ツールの結果を確認し、アプリ
サーバーのUIを再ビルドしてください。

## 理解度チェック

iframeの制限があれば、アプリのセキュリティ制御の確認は不要ですか？いいえ。
メッセージの検証、権限、デプロイ設定も確認してください。

## まとめ

ホストはMCPサーバーに接続し、リンクされたアプリリソースを描画します。

## 次のステップ

次のレッスンに戻ってください： [MCP Appsのレッスン](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
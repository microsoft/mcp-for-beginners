# TypeScriptのゲートウェイポリシー

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

これは [Python fixture](../python/README.md) を移植したもので、モジュール式の
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` と
`@modelcontextprotocol/server`)を使用しています。チュートリアルはなく、テストのみです
スクリプトです。まず [レッスンの概要](../../README.md) をお読みください。

## 前提条件とセットアップ

Node.js 26.14.0を使用します。このディレクトリで:

```powershell
npm ci
```

`npm ci` に記載された正確なバージョンをインストールします `package-lock.json`。SDKパッケージは
2.4.0に固定されています。このラボではさらに `jose` を使ってラボ用トークンに署名し、検証します
と `zod` をツールの入力スキーマに使用します。

## 検証

```powershell
npm test
npm run build
```

テストが27件成功することを確認します。サマリーには `tests 27`, `pass 27`と表示され、
`fail 0`. `npm run build`
ソースとテストを厳格モードで型チェックし、 `dist/`.

テストはオフラインで実行されます。ループバックポートでリッスンするのはゲートウェイだけで、ポート番号は
オペレーティングシステムによって割り当てられます。ゲートウェイはMCPサーバーとプロバイダースタブをプロセス内で呼び出すため、
このポートで別個のサーバーやプロバイダーがリッスンすることはありません。

| テストグループ | 判定基準 |
| --- | --- |
| 「ルーティングヘッダーは本文と一致する必要がある」 | `Mcp-Method`, `Mcp-Name`、プロトコルバージョンも本文と一致すること。 `tools/list` がなくても `Mcp-Name` 成功する。 |
| 「Mcp-Param-Regionは注釈付きのregion引数と一致する」 | SDKクライアントは `Region`を反映し、無効な注釈やヘッダーと/本文の不一致を拒否する。 |
| 「認可情報はヘッダーではなく、トークンから取得する」 | 発行者、オーディエンス、有効期限のエラーは (401) スコープのエラーとは別に扱われる (403)。ID情報はトークンだけから取得される。 |
| 「追加認可」 | チャレンジ、同意、スコープの統合、1回の再試行、拒否、再試行回数の制限、RFC 9207 `iss`. |
| 「W3CトレースコンテキストがMCPホップをまたいで引き継がれる」 | 同じトレースID、新しいスパンIDを維持し、 `tracestate`機微なバゲージは破棄する。 |
| 「応答が破棄された場合、二重の副作用を起こさずに再試行する」 | 同じ操作キーで新しいリクエストIDを使うと、予約は1件だけ作成される。 |

このレッスンの [動作を検証する](../../README.md#verify-the-behavior) 表は、
各テスト名を判定基準に対応付けています。

## ファイル

| ファイル | 内容 |
| --- | --- |
| `src/gateway.ts` | ポリシーゲートウェイ、 `startStack()`および応答破棄の障害。 |
| `src/mcpParams.ts` | `x-mcp-header` スキャン、 `Mcp-Param-*` エンコーディング、ヘッダーと/本文の検証。 |
| `src/server.ts` | `McpServer` と `get_forecast` および `book_slot`、べき等性を備えた `BookingStore`と `ProviderStub`. |
| `src/client.ts` | `HostClient`: ヘッダーの反映、追加認可の回数制限、トレースコンテキスト、安全な再試行。 |
| `src/tokens.ts` | ラボ用の発行者: HS256トークン、スコープ階層、同意、および次とのコード交換 `iss`. |
| `src/tracing.ts` | W3C `traceparent` の解析、バゲージのフィルタリング、メモリ内スパンログ。 |
| `test/gateway.test.ts` | 27 `node:test` テストは次を通じて実行される `tsx`. |

## Python fixtureとの相違点

- TypeScript SDK 2.4.0は、無効な `x-mcp-header`
  注釈に対して警告を記録しますが、それでもツールを登録します。Pythonは `InvalidSignature`.
  そのため `src/mcpParams.ts` 注釈を独自にスキャンし、ゲートウェイはその
  スキャンを使用します。
- SDKはルーティングヘッダーのチェックを内部に保持するため、 `src/gateway.ts` が
  `Mcp-Method`, `Mcp-Name`とプロトコルバージョン自体をチェックします。
- Pythonのテストだけが、 `resources/read` URIチェック、 `Origin`
  GETリクエストの拒否、および新しいキーで二重予約が発生するデモを対象としています。
  TypeScriptゲートウェイも `Origin` ヘッダーとPOST以外のリクエストを拒否しますが、
  TypeScriptのテストでは、これらの経路を一切テストしていません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
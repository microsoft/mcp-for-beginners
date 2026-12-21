# TypeScriptでのゲートウェイポリシー

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この [Pythonフィクスチャ](../python/README.md) モジュール式の
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` と
`@modelcontextprotocol/server`)。テストのみで、手順解説はありません
スクリプトです。まず [レッスンの概要](../../README.md) を読んでください。

## 前提条件とセットアップ

Node.js 26.14.0を使用します。このディレクトリで、

```powershell
npm ci
```

`npm ci` 記載された正確なバージョンをインストールします `package-lock.json`。SDKパッケージ
は2.4.0に固定されています。このラボではさらに `jose` ラボトークンの署名と検証に使用し
、 `zod` ツール入力スキーマに使用します。

## 検証

```powershell
npm test
npm run build
```

テストは27件すべて成功することを想定しています。概要には `tests 27`, `pass 27`と表示され、さらに
`fail 0`. `npm run build`
ソースとテストをstrictモードで型チェックし、 `dist/`.

テストはオフラインで実行されます。ループバックポートで待ち受けるのはゲートウェイのみで、ポート番号は
OSが割り当てます。ゲートウェイはMCPサーバーとプロバイダースタブをプロセス内で呼び出すため、このポートで別途サーバーやプロバイダーが待ち受けることはありません。
このポートで別途サーバーやプロバイダーが待ち受けることはありません。

| テストグループ | 基準 |
| --- | --- |
| 「ルーティングヘッダーは本文と一致すること」 | `Mcp-Method`, `Mcp-Name`、プロトコルバージョンも本文と一致すること。 `tools/list` なしで `Mcp-Name` 成功する。 |
| 「Mcp-Param-Regionは注釈付きのregion引数を反映すること」 | SDKクライアントは `Region`を反映し、無効な注釈とヘッダー/本文の不一致は拒否されます。 |
| 「認可情報はヘッダーではなくトークンから取得すること」 | 発行者、対象者、有効期限の失敗は (401) スコープの失敗とは別に扱われ (403)、ID情報はトークンからのみ取得されます。 |
| 「ステップアップ認可」 | チャレンジ、同意、スコープの統合、1回の再試行、拒否、回数制限付き再試行、RFC 9207 `iss`. |
| 「W3CトレースコンテキストがMCPのホップをまたぐこと」 | 同じトレースID、新しいスパンIDが維持され、 `tracestate`機密性の高いbaggageは破棄されます。 |
| 「破棄された応答は副作用を二重に起こさず再試行されること」 | 同じ操作キーで新しいリクエストIDを使うと、予約は1件だけ作成されます。 |

レッスンの [動作を検証する](../../README.md#verify-the-behavior) 表では
各テスト名とその基準を対応付けています。

## ファイル

| ファイル | 内容 |
| --- | --- |
| `src/gateway.ts` | ポリシーゲートウェイ、 `startStack()`、および応答破棄の障害。 |
| `src/mcpParams.ts` | `x-mcp-header` スキャン、 `Mcp-Param-*` エンコーディング、およびヘッダー/本文の検証。 |
| `src/server.ts` | `McpServer` に加え、 `get_forecast` および `book_slot`、冪等性を備えた `BookingStore`、および `ProviderStub`. |
| `src/client.ts` | `HostClient`：ヘッダーの反映、回数制限付きステップアップ、トレースコンテキスト、安全な再試行。 |
| `src/tokens.ts` | ラボの発行者：HS256トークン、スコープ階層、同意、および次のものとのコード交換 `iss`. |
| `src/tracing.ts` | W3C `traceparent` の解析、baggageのフィルタリング、インメモリのスパンログ。 |
| `test/gateway.test.ts` | 27 `node:test` テストは次を通じて実行されます `tsx`. |

## Pythonフィクスチャとの相違点

- TypeScript SDK 2.4.0は、無効な `x-mcp-header`
  注釈に対して警告をログに記録しつつ、ツールを登録します。Pythonでは `InvalidSignature`.
  そのため、 `src/mcpParams.ts` が注釈を独自にスキャンし、ゲートウェイはその
  スキャンを使用します。
- SDKではルーティングヘッダーのチェックが内部に隠されているため、 `src/gateway.ts` チェックでは
  `Mcp-Method`, `Mcp-Name`とプロトコルバージョン自体を確認します。
- Pythonのテストのみが、次の `resources/read` URIチェック、 `Origin`
  およびGETの拒否、新しいキーによる二重予約のデモを対象とします。
  TypeScriptゲートウェイも次を拒否します。 `Origin` ヘッダーとPOST以外のリクエストですが、
  TypeScriptのテストではこれらの経路を検証していません。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# TypeScriptでカタログをキャッシュする

> このレッスンは [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この移植版の [キャッシュのレッスン](../README.md) では、同じカタログを提供します。使用するのは
TypeScript SDKです。テストでは、各シナリオでサーバーに到達したリクエスト数を数えます。
シナリオは
[リクエスト数の表](../README.md#count-the-requests-that-reach-the-server),
ので、まずPythonのレッスンを完了してください。

## 前提条件とセットアップ

Node.js 26.14.0を使用します。このディレクトリで次を実行します。

```powershell
npm ci
npm run build
```

モジュラー構成のclient、server、coreパッケージは2.4.0に、Zodは
4.6.7, `@types/node` 26.0.0に、TypeScriptは6.0.3に固定されています。

この `cross-spawn` overrideは、上流の7.1.1リリースコミットを固定します
`f408280b07671b1c24d22c7282259016da80403a`。これはリポジトリの慣例に従ったものです
。Windowsでプロセスを起動する依存関係にパッチを適用しています。npmは
ロックファイルのアーカイブ整合性を検証するため、TLSのバイパスは不要です。

## 実行

```powershell
npm run client
```

クライアントはstdio経由でサーバーを起動し、各readの戻り値を表示します。
Pythonのレッスンと同様に、応答番号が繰り返されていれば、クライアントがそのreadをキャッシュから提供したことを示します。
以下のとおりです。

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

実際の出力はさらに複数行にわたってインデントされています。各レポートreadでは、2つの
リクエストが発生します。1つは `input_required` ラウンドで、もう1つは回答を含む再試行です。
どちらもキャッシュされないため、番号が飛びます。

`npm start` stdio経由で同じカタログを提供するため、任意のMCPクライアントで利用できます。

## ファイルの概要

| ファイル | 役割 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | カタログサーバーと、 `RequestLog` サーバーに到達したすべてのリクエストを数えるもの、およびフィクスチャのベアラートークンの背後にあるプロセス内Streamable HTTPエンドポイントです。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 認可コンテキストごとの `createCatalogClient()`、および `readWithInput()` MRTRラウンド用のものです。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) と [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上記のstdioデモです。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | リクエスト数のシナリオごとに1つのテストがあります。 |

サーバーでは低レベルの `Server` を使用します。これは、カタログが独自の
ページを制御するためです。リストのヒントをサーバー全体に設定するには `cacheHints` を使用し、各readでは
`ttlMs` と `cacheScope` を返します。Pythonサーバーと同様です。

`createCatalogClient()` を固定し `2026-07-28`を渡し `cachePartition` 任意の共有
を指定し `responseCacheStore`MRTRの自動充足を無効にします。
次のセクションでは、その理由を説明します。

## TypeScriptクライアントのキャッシュの仕組み

TypeScriptクライアントはデフォルトでキャッシュを使用し、クライアントごとにプライベートなインメモリストアを持ちます。
Pythonクライアントとは異なる点があり、テストでその違いを確認できます。

| 動作 | Python `mcp` 2.3.0 | TypeScriptクライアント 2.4.0 |
| --- | --- | --- |
| カーソルなしのリスト | 最初のページだけをキャッシュします。 | すべてのページをたどり、最初のページのヒントの下に集約結果を1つキャッシュします。ここでは、キャッシュが空の状態でのリスト取得に2つのリクエストが送られます。 |
| カーソルを指定したリスト。 `""` | 常にサーバーに到達します。 `-32602` エラーが発生すると、キャッシュされた最初のページが削除されます。 | 常にサーバーに到達します。 `-32602` エラーが発生しても何も削除されないため、ラボでは `cacheMode: 'refresh'` を使って再開できます。 |
| プライベートなパーティション | `CacheConfig(partition=...)` | この `cachePartition` オプションです。 |
| クロック | `CacheConfig(clock=...)` | `Date.now`はクライアントの構築時に読み込まれます。テストでは `Date` を先にモックします。 |
| ストリーム上でのリスト変更またはリソース更新 `subscriptions/listen` ストリーム | SDKがエントリを自動的に削除します。 | SDKがエントリを自動的に削除します。 |
| 経由で取得された結果 `input_required`、またはシード付きの再試行 | キャッシュされません。 | `readResource()` 自動充足されたやり取りの最終結果をURIだけをキーにしてキャッシュし、そのエントリを後続のシード付き再試行に提供します。 |

仕様では、次を含む再試行からの結果は `inputResponses` または
`requestState` <strong>してはならない</strong> と定められています。また、クライアントは <strong>してはならない</strong> とされています。
メソッドまたはパラメーターが、元の応答を生成したリクエストと異なるリクエストに対して、キャッシュ済みの応答を
提供してはなりません。最後の行は両方の規則に違反しています。カナリアテストで
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` それが証明されます。シード付きの `json` 再試行では、キャッシュ済みの `csv` レポートが取得されます。

そこで、ラボのクライアントでは `inputRequired: { autoFulfill: false }`を設定します。次に
`readResource()` からの `input_required` 結果を
`UNSUPPORTED_RESULT_TYPE`で拒否し、 `readWithInput()` を使ってすべてのラウンドを実行します。これは応答キャッシュの読み書きを行いません。
`client.request()`。もしSDKのアップグレード後に
カナリアテストが失敗し始めたら、このガードを削除する前に
リリースノートを確認してください。

仕様では、各ページは個別にキャッシュ可能な応答として説明されています。
集約はSDKの設計上の選択です。サーバーがすべてのページに同じ
を適用するため、ここでは安全です。 `cacheScope` これは仕様が
求めているとおりです。

## 検証

```powershell
npm test
```

次を期待します。 `pass 8` および `fail 0`。テストでは、サーバーをプロセス内で
カスタム `fetch`を使用したStreamable HTTP経由で実行するため、ポートをリッスンするものはありません。
フィクスチャトークン `Bearer local-alice` と `Bearer local-bob` 検証済みの認証情報の代わりに使用するものであり、
実際の認証ではありません。

練習として、 `cachePartition()` が定数を返すようにして、
テストをもう一度実行してください。BobにAliceのキャッシュ済みプロフィールが提供されるため、呼び出し元を切り替えるテストが失敗します。
次のとおりです。

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

続行する前に、ハッシュを元に戻してください。

## ソースの来歴

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` および
  `ClientResponseCache` 公開された `dist` バンドル内の
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` と `acceptedContent()`.
- [キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  および [ページネーション仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# TypeScriptでカタログをキャッシュする

> このレッスンは [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

この移植版の [キャッシュのレッスン](../README.md) は同じカタログを提供します。
TypeScript SDKを使用します。テストでは、各
シナリオでサーバーに到達するリクエスト数を
[フェッチ数の表](../README.md#count-the-requests-that-reach-the-server),
で確認するため、先にPythonのレッスンを完了してください。

## 前提条件とセットアップ

Node.js 26.14.0を使用します。このディレクトリで：

```powershell
npm ci
npm run build
```

モジュラー形式のクライアント、サーバー、coreパッケージは2.4.0に、Zodは
4.6.7, `@types/node` は26.0.0、TypeScriptは6.0.3です。

この `cross-spawn` オーバーライドでは、上流の7.1.1リリースコミットを固定します
`f408280b07671b1c24d22c7282259016da80403a`。これはリポジトリの慣例に従ったもので
パッチ適用済みのWindowsプロセス起動依存関係に関するものです。npmは
ロックファイルのアーカイブ整合性を検証するため、TLSの回避は不要です。

## 実行してください

```powershell
npm run client
```

クライアントはstdio経由でサーバーを起動し、各読み取りで返された内容を出力します。
Pythonのレッスンと同様に、応答番号が繰り返されていれば、クライアントがその読み取りを
キャッシュから提供したことを示します：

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

実際の出力はさらに複数行にわたってインデントされています。各レポート読み取りには2つの
リクエストが必要です。まず `input_required` ラウンドを行い、その後、回答を含む再試行を行います。
どちらもキャッシュされないため、番号が飛びます。

`npm start` stdio経由であらゆるMCPクライアントに同じカタログを提供します。

## ファイルの説明

| ファイル | 役割 |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | カタログサーバー、サーバーに到達したすべてのリクエストの `RequestLog` と、フィクスチャのベアラートークンを背後に配置したプロセス内のStreamable HTTPエンドポイント。 |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` 認可コンテキストごとに `createCatalogClient()`、および `readWithInput()` MRTRラウンド用。 |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) と [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | 上記のstdioデモです。 |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | フェッチ数の各シナリオにつき1つのテスト。 |

サーバーは低レベルの `Server` を使用します。カタログ自身が
ページを制御するためです。リストのヒントはサーバー全体に対して `cacheHints` で設定し、
`ttlMs` と `cacheScope` をPythonサーバーと同様に各読み取りで返します。

`createCatalogClient()` 固定し `2026-07-28`を渡し、 `cachePartition` と
任意の共有 `responseCacheStore`を指定し、MRTRの自動充足を無効にします。
次のセクションでその理由を説明します。

## TypeScriptクライアントのキャッシュ動作

TypeScriptクライアントはデフォルトでキャッシュし、クライアントごとにプライベートなインメモリストアを持ちます。
Pythonクライアントとは異なる点があり、その違いはテストで確認できます：

| 動作 | Python `mcp` 2.3.0 | TypeScriptクライアント 2.4.0 |
| --- | --- | --- |
| カーソルなしのリスト | 最初のページのみをキャッシュします。 | すべてのページを取得し、最初のページのヒントをキーとして1つの集約結果をキャッシュします。ここではキャッシュが空の状態でリストを取得すると、2つのリクエストが送信されます。 |
| カーソル付きのリスト（ `""` | を含む）。常にサーバーに到達します。 `-32602` エラーが発生すると、キャッシュされた最初のページを破棄します。 | 常にサーバーに到達します。 `-32602` エラーが発生しても何も破棄されないため、ラボでは `cacheMode: 'refresh'` を指定して再開します。 |
| プライベートなパーティション | `CacheConfig(partition=...)` | オプション。 `cachePartition` オプション。 |
| クロック | `CacheConfig(clock=...)` | `Date.now`。クライアントの作成時に読み取ります。テストでは `Date` を最初にモックします。 |
| ストリーム上のリスト変更またはリソース更新 `subscriptions/listen` イベント | SDKがエントリを自動的に破棄します。 | SDKがエントリを自動的に破棄します。 |
| 経由で取得された結果 `input_required`、またはシード付きの再試行 | キャッシュされません。 | `readResource()` 自動充足されたやり取りの最終結果をURIのみをキーとしてキャッシュし、そのエントリを後続のシード付き再試行に提供します。 |

仕様では、 `inputResponses` または
`requestState` <strong>してはならない</strong> からの結果をキャッシュしてはならないと定めています。また、クライアントは <strong>してはならない</strong> 提供
メソッドまたはパラメーターが、元の結果を生成した
リクエストと異なるリクエストに対して、キャッシュ済みの応答を返すことを。最後の行は両方のルールに違反しています。カナリアテストで
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` シード付きの `json` 再試行がキャッシュ済みの `csv` レポートを取得することが確認できます。

そのため、ラボのクライアントでは `inputRequired: { autoFulfill: false }`を設定します。次に
`readResource()` を含む `input_required` 結果を
`UNSUPPORTED_RESULT_TYPE`で拒否し、 `readWithInput()` を通じてすべてのラウンドを実行します。
`client.request()`これは応答キャッシュを読み書きしません。
SDKのアップグレード後にカナリアテストが失敗するようになったら、
このガードを削除する前にリリースノートを確認してください。

仕様では、各ページを個別にキャッシュ可能な応答として扱います。
集約はSDKの設計上の選択です。サーバーが
を適用するため、ここでは安全です。 `cacheScope` 仕様で
求められているとおり、すべてのページに適用します。

## 検証

```powershell
npm test
```

次のようになります `pass 8` と `fail 0`。テストでは、カスタム設定の
を使ってサーバーをプロセス内で実行するため、ポートをリッスンしません。 `fetch`フィクスチャの
トークン `Bearer local-alice` は `Bearer local-bob` の代わりに使用する
検証済みの認証情報であり、実際の認証ではありません。

練習として、 `cachePartition()` が定数を返すようにして、
テストをもう一度実行してください。呼び出し元切り替えテストは、BobにAliceの
キャッシュ済みプロフィールが提供されるため失敗します：

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

続行する前にハッシュを元に戻してください。

## ソースの由来

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` と
  `ClientResponseCache` 公開された `dist` バンドル内のもの。
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` と `acceptedContent()`.
- [キャッシュ仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  と [ページネーション仕様](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
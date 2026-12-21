# TypeScript移行カード

> このレッスンは [MCP仕様2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、TypeScript製のMCPサーバーとクライアントをv1から
`@modelcontextprotocol/sdk` パッケージ (2025-11-25以前) v2.4.0の
モジュラーパッケージ (2026-07-28)へ移行します。ここに記載されているAPI名はすべて、SDKソースの
[v2.4.0タグ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
を確認済みです。

> [!IMPORTANT]
> ステップ5はNode.js 26.14.0およびPython 3.13.14で実行しました (2026-12-04)。
> ほかのスニペットは個別には実行していません。API名と引用した動作は、
> 各セクションでリンクしているタグ付きソースおよびドキュメントに基づいています。

公式ガイドは次の2つです。

- [v1.xからv2へのアップグレード](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  パッケージの移行。
- [2026-07-28改訂版への対応](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  プロトコルの移行。以下の行番号は、特に記載がない限りこのファイル内のものです。

## ステップ1：v1のモノリスを離れる

v1ではすべてが `@modelcontextprotocol/sdk`に含まれていました。v2では分割されています。

| パッケージ | バージョン | インポート元 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdioは `./stdio` サブパスにあります。 `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdioは `./stdio` サブパスにあります。 `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 定数。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Nodeアダプターは独自のバージョン系列を持ちます。 |

codemodはパッケージのルートで実行してください。 `./src`ではありません。こちらでは
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemodでほとんどの名称変更に対応できます。気づきやすい変更は次のとおりです。

- **Stdioのインポート先がサブパスに移動**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` になります
  `@modelcontextprotocol/client/stdio`.
- **可変長引数の `server.tool()` は削除されました**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。代わりに `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` が使われます `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。ローカルでの失敗は `SdkError`、HTTPでの失敗は
  `SdkHttpError` 型付きの `.status`.

## ステップ2：アップグレードだけでは、まだ2025-11-25のプロトコルを使用する

パッケージを移動しても、通信方式は変わりません。アップグレードガイドのステップ7にも記載されています
(`SKILL.md` L38-44)。引き続き
`server.connect(new StdioServerTransport())` を呼び出すサーバーは、2025年時代のクライアントにしか対応せず、
「2026-07-28に固定されたクライアントは接続できません」。クライアント側では、
デフォルトでは `Client.connect()` がv1.xと同じ2025年版の `initialize` ハンドシェイクを
バイト単位でそのまま実行します」 (L43-44).

そのため、手作業で構築したデフォルトのクライアントは、依然としてレガシークライアントです。

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ステップ3：クライアントでオプトインする

を `versionNegotiation` クライアントのオプションに追加します (L47-58、
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` は `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
、そして `getNegotiatedProtocolVersion()` は `client.ts` L1397およびL1386にあります。

| `mode` | 2025年版のみ対応するピアに対する動作 |
| --- | --- |
| 未指定、または `'legacy'` (デフォルト) | プローブしません。 `initialize`v1と同様です。 |
| `'auto'` | プローブし `server/discover`その後、フォールバックして `initialize`. `getProtocolEra()` を返します `'legacy'`. |
| `{ pin: '2026-07-28' }` | フォールバックしません。 `connect()` 次のエラーで拒否します。 `SdkError(EraNegotiationFailed)` (L57-58。「pin modeではフォールバックしない」は `versionNegotiation.ts` L528-530). |

pinの行は、このラボの「サイレントなダウングレードは失敗する」というルールで、SDKに組み込まれています。

### 何を `'auto'` 時代判定の根拠として扱うか

ガイドのプローブ方針 (L68-89) は、仕様の
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
および
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
の後方互換性ルールに準拠しており、認証についてはPython SDK 2.3.0より厳格です。

- **認証では時代を判定しない.** 「HTTPの `401` または `403` プローブ拒否は
  時代判定の根拠にはなりません」。 `connect()` は、コードが `SdkHttpError` である
  `ClientHttpAuthentication` または `ClientHttpForbidden`というエラーで拒否し、フォールバックしません
  (L75-82)。ソースでは、プローブによってこれは `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xxも時代判定の根拠にはならない.** 次のエラーで拒否します。
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **タイムアウト時の動作はトランスポートによって異なる.** stdioでは、 `timeoutMs`
  以内に応答がなければレガシーとみなされ、クライアントはフォールバックします。HTTPでは、次のエラーで拒否します。
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` は
  `versionNegotiation.ts` L53にあります。
- **stdioプローブは別プロセスで実行される.** では、 `StdioClientTransport`SDKは短命な2つ目のプロセスからプローブします。セッションを実行しているプロセス自身には
  プローブが行われます。
  は見えません `server/discover` (L91-98)。ガイドによると、rmcpサーバーは
  より前に届いたリクエストを受け取ると終了するためです `initialize`。そのため、TypeScriptで通信を
  記録しても、フォールバック時のプローブは、このラボのPythonトレースのようには表示されません。
  別プロセスを記録するか、 `getProtocolEra()`.

ガイドでは、デフォルトで `'auto'`を使うべきでないケースも説明しています。呼び出しごとにプロセスを起動するCLI
やデバッグツールなどです。プローブによって記録されるトランスクリプトが変わるためです (L118-123).

## ステップ4：サーバーで両方の時代に対応する

を基に構築したサーバーは `McpServer` 変わりません。変わるのはエントリポイントです。

**Stdio.** を `await server.connect(new StdioServerTransport())` に置き換えます
`serveStdio(() => buildServer())` からインポートした `@modelcontextprotocol/server/stdio`
(L197-213)を渡すと、2025年版の接続開始を拒否できます。 `{ legacy: 'reject' }` オプションは
として宣言されており、 `legacy?: 'serve' | 'reject'` にあります
`packages/server/src/server/serveStdio.ts` は `serveStdio` L375にあります。

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** を `createMcpHandler(factory)` から使用します `@modelcontextprotocol/server`
(L138-155、 `createMcpHandler.ts` L682)。デフォルトでは `legacy: 'stateless'`
セッションなしで2025年版のリクエストを処理し、 `'reject'` それらを拒否します
(`createMcpHandler.ts` L168)。Nodeでは、 `toNodeHandler(handler)`
で一度ラップします `@modelcontextprotocol/node` (L176、 `packages/middleware/node/src/toNodeHandler.ts`
L129)。セッションを使うv1のHTTPサーバーがある場合は、2025年版の通信を
`isLegacyRequest(request)` の前段にある `{ legacy: 'reject' }` ハンドラーへルーティングします
(L157-174).

SDK独自の
[両時代対応のサンプル](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
には両方の例があります。 `serveStdio(buildServer)` (`server.ts` L47) と
`createMcpHandler(buildServer)` (`server.ts` L50)を使い、クライアントは
で一度接続し、 `mode: 'legacy'` でもう一度接続します `mode: 'auto'` (`client.ts` L24-43).

## ステップ5：共通トランスクリプトを実行する

の [ステートレスコアレッスンのTypeScriptソリューション](../../17-stateless-core/solution/typescript/README.md)
は、すでに `serveStdio(..., { legacy: 'reject' })` および
`createMcpHandler(..., { legacy: 'reject' })` を使用し、パッケージは2.4.0に固定されています
。Nodeアダプターは2.1.2です。Node.js 26.14.0とPython 3.13.17を使用してください。
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

を実行すると `Ran 1 test` と `OK`. `npm test` が、このトランスクリプトを実行します。これは
レッスン独自の `test_protocol.py`の後に実行され、サンプルCIでは `npm test`も実行されます。テストでは
共通の
[ワイヤートランスクリプト](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)を再生します。同じものを
ほかのすべての言語でも再生します。

### 既知の問題：SDK 2.4.0のstdioでは、バージョン確認は接続開始時にしか行われない

仕様では、サーバーが要求されたバージョンに対応していない場合、
<strong>必ず</strong> で応答し、さらに「サーバーは `UnsupportedProtocolVersionError`各リクエストを個別に受け入れるか拒否する」
と定めています。
([プロトコルバージョンのネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0では、 `serveStdio` 接続開始時のメッセージだけを判定します。
最初のモダンなリクエストが `server/discover`ではない場合、接続は固定され
以降のリクエストはバージョン確認なしでサーバーに直接渡されます。
トランスクリプトの `unsupported-version` 手順でこれが判明しました。 `tools/list` における
`2026-07-28`後、 `tools/list` を主張する `1900-01-01` が、代わりに結果を返しました
ではなく `-32022`。HTTPハンドラーには影響しません。すべてのリクエストを確認するためです。

レッスンのサーバーでは、小さな `VersionCheckedStdio`
トランスポートを使って回避しています。これは `serveStdio`の `transport` オプション経由で渡します。このトランスポートは
未対応のバージョンを主張するリクエストすべてに `-32022` で応答し、
`supported` および `requested` の値を設定して、それ以外はすべて通過させます。
SDKのリリースでstdioのすべてのリクエストが確認されるようになったら、この回避策を削除してください。 **未検証:** 後のSDKリリースで
この問題が修正されるかどうかは未検証です。このコースから上流に問題報告は提出されていません。
。

## ステップ6：古いピアを使った演習を実行する

の [TypeScript版の古いピア向けソリューション](../solution/typescript/README.md) では、
`@modelcontextprotocol/client` 2.4.0を、Pythonソリューションと同じ固定されたPythonピアに対して実行し、ワイヤー上のすべてのメッセージを記録します。
Node.js
26.14.0とPython 3.10以降を使用してください。
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

を実行すると `tests 30` と `pass 30`になります。テストではステップ3のモード表を確認します。
`'auto'` は2026-07-28対応のピアに対してモダンな状態を維持し、レガシーのプローブ応答にはすべて `initialize`
へフォールバックし、 `{ pin: '2026-07-28' }` で拒否します
`EraNegotiationFailed` の前に `initialize`。また、ステップ3の箇条書きでは説明していない次の詳細も確認されました。
：

- **別プロセスのプローブは、時代情報を独自のトレースに残さない.** を使う場合、
  `StdioClientTransport`のセッショントレースには `server/discover`が記録されないため、
  どちらだったかを確認できません。 `2026-07-28` の空のサブクラスを使うと、セッション自身のプロセスでプローブが実行されるので、
  `StdioClientTransport` そこで
  を記録できます。
- **403が `InsufficientScopeError`.** として返る場合がある
  `SdkHttpError(ClientHttpForbidden)`単独の403では
  `error="insufficient_scope"` が返されますが、
  `InsufficientScopeError`を伴う403でOAuthプロバイダーがない場合は `SdkError`が返され、いずれも「未検証」ではありません。どちらも送信しません
  `initialize`.
- **stdioでは、プローブの権限エラーによって世代が実際に選択される.** もし
  プローブが受け取る `-32010`, `'auto'` はそれをレガシーとして扱い、送信する `initialize`.
  ピンモードを使うか、解決策の
  `refusePermissionFallback()` が行うように、自分でフォールバックを拒否してください。このガードはこのラボでの実践であり、
  仕様上のルールではありません。
- **出力検証ではまず `listTools()` が必要です.** `callTool()` が拒否するのは
  ツールの `outputSchema`に違反する構造化コンテンツで、どちらの世代でも同様だが、
  ただし、それ以前に `listTools()` がスキーマをキャッシュしていた場合に限る。

戻る： [レッスンの概要](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
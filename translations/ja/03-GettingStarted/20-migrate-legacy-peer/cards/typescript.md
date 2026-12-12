# TypeScript移行カード

> このレッスンの対象は [MCP仕様 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

このカードを使って、TypeScript MCPサーバーとクライアントをv1から
`@modelcontextprotocol/sdk` パッケージ (2025-11-25以前) v2.4.0の
モジュラーパッケージ (2026-07-28)です。ここに記載したAPI名はすべて
[v2.4.0タグ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
のSDKソースで確認済みです。

> [!IMPORTANT]
> ステップ5はNode.js 26.14.0とPython 3.13.14で実行した (2026-12-04)。
> 他のスニペットは個別には実行していません。API名と引用した動作は
> 各セクションにリンクされたタグ付きソースとドキュメントに基づいています。

公式ガイドは次の2つです。

- [v1.xからv2へのアップグレード](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  パッケージの移行。
- [2026-07-28リビジョンへの対応](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  プロトコルの移行。以下の行番号は、特に記載がない限りこのファイルを指します。

## ステップ1：v1のモノリスを離れる

v1ではすべてが `@modelcontextprotocol/sdk`に含まれていました。v2では分割されています。

| パッケージ | バージョン | そこからインポートするもの |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdioは `./stdio` サブパスにあります。 `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdioは `./stdio` サブパスにあります。 `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 定数。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Nodeアダプターには独自のバージョン系列があります。 |

codemodはパッケージのルートで実行してください。 `./src`ではありません。そこでは
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemodで大半の名前変更に対応できます。気づきやすい変更は次のとおりです。

- **Stdioのインポート先がサブパスに移動**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` になります
  `@modelcontextprotocol/client/stdio`.
- **可変長引数の `server.tool()` は削除されました**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。代わりに `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` が使用されます `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。ローカルの失敗は `SdkError`で、HTTPの失敗は
  `SdkHttpError` で、型付きの `.status`.

## ステップ2：アップグレードしただけでは、依然として2025-11-25を使用する

パッケージを移動しても、通信内容は変わりません。アップグレードガイドのステップ7にも記載されています
(`SKILL.md` L38-44)：引き続き
`server.connect(new StdioServerTransport())` を呼び出すサーバーが対応するのは、2025年版のクライアントだけです。また
「2026-07-28に固定されたクライアントは接続できません」。クライアント側では、
「デフォルトでは `Client.connect()` もv1.xと同じ2025年版の `initialize` ハンドシェイクを
バイト単位で実行します」 (L43-44).

つまり、独自に組み立てたデフォルトのクライアントは、依然としてレガシークライアントです。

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
と `getNegotiatedProtocolVersion()` は `client.ts` L1397とL1386にあります。

| `mode` | 2025年版のみのピアに接続した場合の動作 |
| --- | --- |
| 未指定または `'legacy'` (デフォルト) | プローブしません。 `initialize`。v1と同じです。 |
| `'auto'` | プローブします `server/discover`。その後、 `initialize`. `getProtocolEra()` を返します `'legacy'`. |
| `{ pin: '2026-07-28' }` | フォールバックしません。 `connect()` で拒否します `SdkError(EraNegotiationFailed)` (L57-58。「ピンモードではフォールバックなし」は `versionNegotiation.ts` L528-530). |

ピンの行は、このラボの「サイレントなダウングレードを失敗させる」というルールで、SDKに組み込まれています。

### が `'auto'` 時代の判定材料として扱うもの

ガイドにあるプローブの方針は (L68-89) 仕様の
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
および
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
の後方互換性ルールと一致しており、認証についてはPython SDK 2.3.0より厳格です。

- **認証で時代を判定することはない.** 「HTTP `401` または `403` プローブを拒否しても、
  時代を示す根拠にはなりません」。 `connect()` で拒否し、 `SdkHttpError` コードは
  `ClientHttpAuthentication` または `ClientHttpForbidden`であり、フォールバックしません
  (L75-82)。ソースでは、プローブはこれを `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xxも時代を示す根拠にはならない.** で拒否します
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **タイムアウト時の動作はトランスポートによって異なる.** stdioでは、 `timeoutMs`
  以内に応答がなければレガシーとみなし、クライアントはフォールバックします。HTTPでは
  `SdkError(RequestTimeout)` (で拒否します). `timeoutMs` は
  `versionNegotiation.ts` L53にあります。
- **stdioのプローブは別プロセスで実行される.** では `StdioClientTransport`、
  SDKは短時間だけ起動する2つ目のプロセスからプローブします。セッション自身のプロセスには
  見えません `server/discover` (L91-98)。ガイドによると、その理由はrmcpサーバーが、
  より前に届いたリクエストがあると終了する `initialize`ためです。したがって、フォールバック時のTypeScriptの通信
  記録には、このラボのPythonトレースのようにプローブが表示されません。兄弟プロセスの動作を記録するか、
  を確認してください。 `getProtocolEra()`.

またガイドには、次の用途では `'auto'`をデフォルトにすべきでないと記されています。呼び出しごとにプロセスを生成するCLI
やデバッグツールです。プローブによって記録されるトランスクリプトが変わるためです (L118-123).

## ステップ4：サーバーで両方の時代に対応する

上に構築されたサーバーは `McpServer` 変わりません。変更するのはエントリーポイントです。

**Stdio.** を `await server.connect(new StdioServerTransport())` に置き換えます
`serveStdio(() => buildServer())` から `@modelcontextprotocol/server/stdio`
(L197-213)を渡して、2025年版の接続開始を拒否します。 `{ legacy: 'reject' }` オプションは
として宣言されており `legacy?: 'serve' | 'reject'` L98にあります。また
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
からのものを `@modelcontextprotocol/node` (で一度だけラップします `packages/middleware/node/src/toNodeHandler.ts`
L129)。セッションを使うv1のHTTPサーバーがある場合は、2025年版のトラフィックをそこにルーティングします。前段に
`isLegacyRequest(request)` を置き、 `{ legacy: 'reject' }` ハンドラーを使います
(L157-174).

SDK独自の
[両時代対応の例](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
では、両方を示しています。 `serveStdio(buildServer)` (`server.ts` L47) と
`createMcpHandler(buildServer)` (`server.ts` L50)に接続するクライアントを使い、
一度は `mode: 'legacy'` でもう一度は `mode: 'auto'` (`client.ts` L24-43).

## ステップ5：共通のトランスクリプトを実行する

この [ステートレスコアレッスンのTypeScriptソリューション](../../17-stateless-core/solution/typescript/README.md)
はすでに `serveStdio(..., { legacy: 'reject' })` と
`createMcpHandler(..., { legacy: 'reject' })` を使い、パッケージのバージョンは2.4.0に固定されています
。Nodeアダプターは2.1.2です。Node.js 26.14.0とPython 3.13.17を使用します。
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

からは `Ran 1 test` と `OK`. `npm test` が、レッスン独自の
の後にこのトランスクリプトを実行することを確認してください。またサンプルCIでは `test_protocol.py`が実行されます `npm test`このテストは
共通の通信
[トランスクリプトを再生します](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)。これは
他のすべての言語で再生されるものと同じです。

### 既知の問題：SDK 2.4.0のstdioでは、接続開始時にしかバージョンを確認しない

仕様では、サーバーが要求されたバージョンを実装していない場合、
<strong>必ず</strong> で応答すると定めています。また「サーバーは `UnsupportedProtocolVersionError`各リクエストを個別に
受理または拒否する」としています。
([プロトコルバージョンのネゴシエーション](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

SDK 2.4.0では、 `serveStdio` 接続開始時のメッセージのみを判定します。
最初のモダンなリクエストが `server/discover`でない場合、以降のリクエストは接続先が固定され、
バージョン確認なしでサーバーにそのまま渡されます。
トランスクリプトの `unsupported-version` ステップでこれを検出しました。 `tools/list` の後、
`2026-07-28`が `tools/list` と主張する `1900-01-01` 結果ではなく値を返しました
。HTTPハンドラーには影響しません。リクエストごとに確認するためです。 `-32022`このレッスンのサーバーでは、小さな

トランスポートを使って回避しています。これは `VersionCheckedStdio`
の `serveStdio`オプションを通じて渡します。トランスポートは `transport` 未対応のバージョンを指定するリクエストにはすべて
で応答し、 `-32022` と
`supported` の値を設定して、それ以外はすべてそのまま通します。 `requested` すべてのstdioリクエストをSDKのリリースで確認するようになったら、
これを取り除いてください。 **未検証:** 後続のSDKリリースで
この問題が修正されるかどうか。このコースから上流に問題は報告されていません。
。

## ステップ6：旧ピアの演習を実行する

この [TypeScriptの旧ピア用ソリューション](../solution/typescript/README.md) は、
`@modelcontextprotocol/client` 2.4.0を、Pythonソリューションと同じ固定されたPythonピアに対して実行し、通信上のすべてのメッセージを記録します。Node.js
26.14.0とPython 3.10以降を使用します。
からは
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

を確認してください `tests 30` と `pass 30`。テストでは、ステップ3のモード表を確認します。
`'auto'` は2026-07-28のピアに対してモダンな状態を保ち、レガシーなプローブ応答すべてに対して `initialize`
へフォールバックし、 `{ pin: '2026-07-28' }` で拒否します
`EraNegotiationFailed` より前に `initialize`。また、ステップ3の箇条書きでは触れていない次の点も確認されました。
自分のトレースには兄弟プロセスのプローブが表示されない

- **を使うと、セッションのトレースには.** が含まれないため、
  `StdioClientTransport`いずれのことも `server/discover`証明できません。
  の空のサブクラスを使えば、セッション自身のプロセスでプローブが実行され、 `2026-07-28` それを記録できます。
  `StdioClientTransport` 403が
  として返る場合がある
- **単独の403では `InsufficientScopeError`.** が返りますが、
  `SdkHttpError(ClientHttpForbidden)`を伴う403でOAuthプロバイダーがない場合は
  `error="insufficient_scope"` が返ります。これは
  `InsufficientScopeError`ではありません `SdkError`。どちらも送信しません。
  `initialize`.
- **stdioでは、probeの権限エラーによって世代が選択される.** もし
  probeが受け取る `-32010`, `'auto'` それをレガシーとして扱い、 `initialize`.
  pinモードを使うか、フォールバックを自分で拒否するのは解答例の
  `refusePermissionFallback()` と同じです。そのガードはこのラボでの実践であり、
  仕様上のルールではない。
- **出力検証では `listTools()` が最初に必要となる。.** `callTool()` は
  ツールの `outputSchema`を、どちらの世代でも拒否するが、
  ただし、先行する `listTools()` がスキーマをキャッシュしていた場合に限る。

戻る： [レッスンの概要](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
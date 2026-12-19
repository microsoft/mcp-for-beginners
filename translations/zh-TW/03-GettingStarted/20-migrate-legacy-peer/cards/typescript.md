# TypeScript 遷移指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南將 TypeScript MCP 伺服器與用戶端從 v1
`@modelcontextprotocol/sdk` 套件 (2025-11-25 及更早版本) 遷移至 v2.4.0
模組化套件 (2026-07-28)。此處的每個 API 名稱都已對照 SDK 原始碼的
[v2.4.0 標籤](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
確認。

> [!IMPORTANT]
> 步驟 5 使用 Node.js 26.14.0 和 Python 3.13.14 執行 (2026-12-04)。
> 其他程式碼片段並未個別執行。其 API 名稱和引述的行為
> 均取自各節連結的標記版本原始碼與文件。

兩份官方指南如下：

- [從 v1.x 升級至 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  套件遷移。
- [支援 2026-07-28 修訂版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  通訊協定遷移。除非另有說明，以下行號皆指本檔案。

## 步驟 1：離開 v1 單體套件

v1 將所有內容都放在 `@modelcontextprotocol/sdk`。v2 則將其拆分：

| 套件 | 版本 | 從中匯入的內容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdio 位於 `./stdio` 子路徑： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdio 位於 `./stdio` 子路徑： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常數。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node 配接器有自己的版本序列。 |

請在套件根目錄執行 codemod，而不是在 `./src`執行，因為它也會改寫
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 會處理大多數重新命名項目。以下是你會注意到的項目：

- **Stdio 匯入改移至子路徑**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 變成
  `@modelcontextprotocol/client/stdio`.
- **可變參數的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。請改用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 現為 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。本機錯誤為 `SdkError`，HTTP 錯誤則為
  `SdkHttpError` ，並帶有具型別的 `.status`.

## 步驟 2：單靠升級仍使用 2025-11-25

移動套件不會改變線路上的通訊內容。升級指南在步驟 7 中也這麼說
(`SKILL.md` L38-44)：仍呼叫
`server.connect(new StdioServerTransport())` 的伺服器只會服務 2025 年版用戶端，而
「固定使用 2026-07-28 的用戶端無法連線至該伺服器」。在用戶端方面，
「預設情況下， `Client.connect()` 會執行與 v1 `initialize` 完全相同的交握
，逐位元組一致」 (L43-44).

因此，手動建構的預設用戶端仍是舊版用戶端：

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 步驟 3：在用戶端啟用

將 `versionNegotiation` 加入用戶端選項 (L47-58；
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

`VersionNegotiationMode` 位於 `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
而 `getNegotiatedProtocolVersion()` 位於 `client.ts` L1397 和 L1386。

| `mode` | 與僅支援 2025 年版的對端通訊時的結果 |
| --- | --- |
| 不存在或 `'legacy'` (預設值) | 不會探測。 `initialize`，和 v1 相同。 |
| `'auto'` | 會探測 `server/discover`，然後回退至 `initialize`. `getProtocolEra()` 會回傳 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不回退。 `connect()` 會以 `SdkError(EraNegotiationFailed)` (拒絕；「固定模式不會回退」見 `versionNegotiation.ts` L528-530). |

固定模式那一列就是本實驗的「靜默降級會失敗」規則，已內建於 SDK。

### 會將什麼 `'auto'` 視為時代版本的證據

指南中的探測政策 (L68-89) 符合規格的
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
與
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向下相容規則，而且在驗證方面比 Python SDK 2.3.0 更嚴格：

- **驗證永遠不會決定時代版本.** 「HTTP `401` 或 `403` 拒絕探測，都
  不會是時代版本的證據」。 `connect()` 會以 `SdkHttpError` 拒絕，其代碼為
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`，且不會回退
  (L75-82)。在原始碼中，探測會將其分類為 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 也不是時代版本的證據.** 會以
  `SdkHttpError(EraNegotiationFailed)` (拒絕（L82-83）。).
- **逾時的處理取決於傳輸方式.** 使用 stdio 時，若在 `timeoutMs`
  內沒有回應，就表示是舊版，因此用戶端會回退。使用 HTTP 時，則會以
  `SdkError(RequestTimeout)` (拒絕（L83-87）). `timeoutMs` 位於
  `versionNegotiation.ts` L53。
- **stdio 探測會在同級程序中執行.** 在 `StdioClientTransport`上，
  SDK 會透過一個短暫啟動的第二個程序進行探測。工作階段本身的程序
  不會看到 `server/discover` (（L91-98）。)指南給出的理由是：rmcp 伺服器會在收到任何早於
  的請求時結束。 `initialize`因此，TypeScript 的線路
  記錄不會像本實驗的 Python 追蹤記錄那樣顯示探測；若要記錄，請記錄同級程序，或檢查
  。 `getProtocolEra()`.

指南也說明了哪些情況不應預設使用 `'auto'`：每次呼叫都會啟動程序的 CLI
和除錯工具，因為探測會改變記錄的逐字稿 (L118-123).

## 步驟 4：讓伺服器同時支援兩個時代版本

以 `McpServer` 建置的伺服器本身不變，改變的是進入點。

**Stdio.** 將 `await server.connect(new StdioServerTransport())` 替換為
`serveStdio(() => buildServer())` （來自 `@modelcontextprotocol/server/stdio`
(L197-213）。傳入)以拒絕 2025 年版的連線。 `{ legacy: 'reject' }` 選項宣告為
，位於 `legacy?: 'serve' | 'reject'` L98；而
`packages/server/src/server/serveStdio.ts` 位於 L375。 `serveStdio` HTTP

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

**使用.** （來自 `createMcpHandler(factory)` L138-155； `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` ）。其預設)會在沒有工作階段的情況下服務 2025 年版請求，而 `legacy: 'stateless'`
會拒絕這類請求 `'reject'` （L168）。在 Node 上，請使用
(`createMcpHandler.ts` 包裝一次)（來自 `toNodeHandler(handler)`
L176； `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
）。如果你有具工作階段的 v1 HTTP 伺服器，請使用)放在
`isLegacyRequest(request)` 處理常式 `{ legacy: 'reject' }` 前面，將 2025 年版流量路由至該伺服器（L157-174）
(SDK 自己的).

雙時代版本範例
[展示了兩種方式：](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
（L47）和 `serveStdio(buildServer)` (`server.ts` （L50）) ，並使用一個用戶端
`createMcpHandler(buildServer)` (`server.ts` 分別連線)一次和
一次 `mode: 'legacy'` （L24-43） `mode: 'auto'` (`client.ts` 步驟 5：執行共用逐字稿).

## 「

無狀態核心課程」的 TypeScript 解答 [已使用](../../17-stateless-core/solution/typescript/README.md)
和 `serveStdio(..., { legacy: 'reject' })` ，套件固定為 2.4.0
`createMcpHandler(..., { legacy: 'reject' })` ，Node 配接器則為 2.1.2。請使用 Node.js 26.14.0 和 Python 3.13.17。從
執行。
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

預期 `Ran 1 test` 和 `OK`. `npm test` 會在課程自己的
之後執行此逐字稿，而範例 CI 會執行 `test_protocol.py`。此測試 `npm test`會重播共用的
線路逐字稿
[，也就是](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)所有其他語言重播的同一份逐字稿。
已知問題：SDK 2.4.0 的 stdio 只會在開啟時檢查版本

### 規格指出，如果伺服器不支援所要求的版本，就

必須
<strong>回應</strong> ，並且「伺服器 `UnsupportedProtocolVersionError`會獨立接受或拒絕每個請求」
通訊協定版本交涉
([在 SDK 2.4.0 中，](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

只會分類開啟連線的訊息。第一個非 `serveStdio` 的現代請求之後，連線就會固定使用該版本
，後續請求會直接傳給伺服器，不再進行版本檢查。 `server/discover`逐字稿的
步驟發現了這個問題：在
（位於 `unsupported-version` ）之後，一個 `tools/list` 聲稱使用
`2026-07-28`的請求 `tools/list` 卻收到結果，而不是 `1900-01-01` 。HTTP 處理常式不受影響，因為它會檢查每個請求。
課程中的伺服器透過一個小型 `-32022`傳輸層

解決此問題，並透過 `VersionCheckedStdio`
的 `serveStdio`選項傳入。此傳輸層會 `transport` 以
回應所有聲稱使用不支援版本的請求，並傳回 `-32022` 和
`supported` 的值，其餘內容則照常傳遞。等 SDK 版本推出並能檢查每個 stdio 請求後，就可以移除 `requested` 。
尚未驗證 **較新的 SDK 版本是否已修正此問題。這門課程尚未向上游回報問題。:** 步驟 6：執行舊版對端練習
「
TypeScript 舊版對端解答

## 」會使用 2.4.0，對照與 Python 解答相同、凍結版本的 Python 對端執行

，並記錄線路上的每則訊息。請使用 Node.js 26.14.0 和 Python 3.10 或更新版本。從 [執行。](../solution/typescript/README.md) 預期
`@modelcontextprotocol/client` 和
。測試確認了步驟 3 中的模式表：
對 2026-07-28 對端保持現代模式；對每一種舊版探測回應，都會回退至
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

；並會在 `tests 30` 之前以 `pass 30`拒絕。測試也觀察到以下細節，步驟 3 的項目並未提及：
`'auto'` 同級程序的探測會讓你自己的追蹤記錄看不到時代版本 `initialize`
使用 `{ pin: '2026-07-28' }` 時，工作階段的追蹤記錄中沒有
`EraNegotiationFailed` ，因此無法證明 `initialize`任何一種模式。
的空白子類別會在工作階段本身的程序中進行探測，方便你

- **記錄探測結果。.** 403 可能會以
  `StdioClientTransport`形式逸出 `server/discover`單純的 403 會得到
  ，但帶有 `2026-07-28` 的 403 若沒有 OAuth 提供者，則會得到
  `StdioClientTransport` ，這不是
  。兩者都不會傳送
- **。 `InsufficientScopeError`.** 同級程序的探測會隱藏錯誤時代版本
  `SdkHttpError(ClientHttpForbidden)`使用
  `error="insufficient_scope"` 時，工作階段的追蹤記錄沒有
  `InsufficientScopeError`，因此無法證明 `SdkError`任何一種模式。
  `initialize`.
- **在 stdio 上，探測時發生權限錯誤確實會選定一個世代.** 如果探測
  收到 `-32010`, `'auto'` 就會將其視為舊版並傳送 `initialize`.
  使用固定模式，或自行拒絕回退，就像解決方案的
  `refusePermissionFallback()` 也會如此。這項防護是本實驗的做法，而不是
  規格要求。
- **輸出驗證需要 `listTools()` 先.** `callTool()` 會拒絕
  會破壞工具的 `outputSchema`，在兩個世代中皆如此，但
  只有在先前的 `listTools()` 已快取該結構描述時。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
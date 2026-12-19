# TypeScript 遷移指南

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 TypeScript MCP 伺服器和用戶端從 v1
`@modelcontextprotocol/sdk` 套件 (2025-11-25 及之前的版本) 遷移至 v2.4.0
模組化套件 (2026-07-28)。此處列出的每個 API 名稱均已根據 SDK 原始碼的
[v2.4.0 標籤](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
核對。

> [!IMPORTANT]
> 第 5 步使用 Node.js 26.14.0 和 Python 3.13.14 執行 (2026-12-04)。
> 其他程式碼片段未有逐一執行。其 API 名稱和引述的行為
> 均來自各節連結的標記版本原始碼和文件。

兩份官方指南如下：

- [從 v1.x 升級至 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  套件遷移。
- [支援 2026-07-28 修訂版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  協定遷移。以下行號均指本檔案，另有註明者除外。

## 第 1 步：離開 v1 單體套件

v1 將所有內容都放在 `@modelcontextprotocol/sdk`之中。v2 將其拆分：

| 套件 | 版本 | 從中匯入的內容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。標準輸入輸出位於 `./stdio` 子路徑： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。標準輸入輸出位於 `./stdio` 子路徑： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常數。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node adapter 有獨立的版本序列。 |

請在套件根目錄執行 codemod，而不是在 `./src`中執行，因為它亦會改寫
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 會處理大部分重新命名。以下幾項較值得留意：

- <strong>標準輸入輸出匯入項目移至子路徑</strong>
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 變為
  `@modelcontextprotocol/client/stdio`.
- **可變參數的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。請使用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 現為 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。本機失敗會是 `SdkError`，而 HTTP 失敗會是
  `SdkHttpError` 並帶有具型別的 `.status`.

## 第 2 步：單靠升級仍會使用 2025-11-25

套件遷移不會改變線上協定。升級指南在第 7 步說明了這一點
(`SKILL.md` L38-44)：仍呼叫
`server.connect(new StdioServerTransport())` 的伺服器只會服務 2025 年版本的用戶端，而
「固定使用 2026-07-28 的用戶端無法連線至該伺服器」。在用戶端方面，
「預設情況下， `Client.connect()` 會執行相同的 2025 年 `initialize` 握手
，與 v1.x 完全一致，逐個位元組相同」 (L43-44).

因此，手動建立的預設用戶端仍是舊版用戶端：

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 第 3 步：在用戶端啟用新版本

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

| `mode` | 對端只支援 2025 年版本時的結果 |
| --- | --- |
| 缺少或 `'legacy'` (預設) | 不會探測。 `initialize`，與 v1 相同。 |
| `'auto'` | 會進行探測 `server/discover`，然後回退至 `initialize`. `getProtocolEra()` 會傳回 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不會回退。 `connect()` 會以 `SdkError(EraNegotiationFailed)` (拒絕；「固定模式下不會回退」見 `versionNegotiation.ts` L528-530). |

固定模式這一列，就是本實驗的「靜默降級失敗」規則，已內建於 SDK。

### 將 `'auto'` 視為版本世代判定依據的內容

指南的探測政策 (L68-89) 符合規格的
[標準輸入輸出](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
和
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向後相容規則；在驗證方面亦比 Python SDK 2.3.0 更嚴格：

- **驗證不會用來選擇版本世代.** 「HTTP `401` 或 `403` 拒絕探測都
  絕非版本世代判定依據。」 `connect()` 會以 `SdkHttpError` 拒絕，其代碼為
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`，而且不會回退
  (L75-82)。在原始碼中，探測會將其分類為 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 也不是版本世代判定依據.** 會以
  `SdkHttpError(EraNegotiationFailed)` (拒絕，見 L82-83).
- **逾時處理取決於傳輸方式.** 在標準輸入輸出中，若在 `timeoutMs`
  內沒有回應，便會視為舊版，因此用戶端會回退。在 HTTP 中則會以
  `SdkError(RequestTimeout)` (拒絕，見 L83-87). `timeoutMs` 位於
  `versionNegotiation.ts` L53。
- **標準輸入輸出探測會在同級程序中執行.** 在 `StdioClientTransport`上，
  SDK 會從一個短暫存在的第二個程序進行探測。工作階段本身的程序
  不會收到 `server/discover` (L91-98)。指南給出的原因是：rmcp 伺服器會在任何請求於
  之前送達時退出 `initialize`。因此，TypeScript 的線上
  記錄中不會像本實驗的 Python 追蹤記錄那樣顯示探測過程。請記錄同級程序，或查看
  。指南亦說明哪些情況不應預設使用 `getProtocolEra()`.

：每次呼叫都會啟動程序的 CLI `'auto'`和除錯工具，因為探測會改變記錄下來的對話內容
L118-123 (第 4 步：讓伺服器支援兩個版本世代).

## 以

建置的伺服器無須更改，只需更改其進入點。 `McpServer` 標準輸入輸出

**將.** 替換為 `await server.connect(new StdioServerTransport())` （來自
`serveStdio(() => buildServer())` ） `@modelcontextprotocol/server/stdio`
(L197-213)。傳入 `{ legacy: 'reject' }` 可拒絕 2025 年版本的連線。此
選項宣告為 `legacy?: 'serve' | 'reject'` ，位於
`packages/server/src/server/serveStdio.ts` L98；而 `serveStdio` 位於 L375。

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

**HTTP.** 使用 `createMcpHandler(factory)` （來自 `@modelcontextprotocol/server`
(） `createMcpHandler.ts` L138-155；L682)。其預設設定會 `legacy: 'stateless'`
在沒有工作階段的情況下處理 2025 年版本的請求，而 `'reject'` 則會拒絕這些請求
(`createMcpHandler.ts` L168)。在 Node 上，使用 `toNodeHandler(handler)`
（來自 `@modelcontextprotocol/node` (）包裝一次 `packages/middleware/node/src/toNodeHandler.ts`
L176；L129)。如果你有具工作階段的 v1 HTTP 伺服器，可在
`isLegacyRequest(request)` 之前放置一個 `{ legacy: 'reject' }` 處理常式，將 2025 年流量路由至該伺服器
(L157-174).

SDK 自己的
[雙版本世代範例](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
展示了兩者： `serveStdio(buildServer)` (`server.ts` L47) 和
`createMcpHandler(buildServer)` (`server.ts` L50)，用戶端會分別連線
一次，使用 `mode: 'legacy'` 另一次則使用 `mode: 'auto'` (`client.ts` L24-43).

## 第 5 步：執行共用對話記錄

這份 [無狀態核心課程的 TypeScript 解答](../../17-stateless-core/solution/typescript/README.md)
已使用 `serveStdio(..., { legacy: 'reject' })` 和
`createMcpHandler(..., { legacy: 'reject' })` ，並將套件固定在 2.4.0
，Node adapter 固定在 2.1.2。使用 Node.js 26.14.0 和 Python 3.13.17。從
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

預期 `Ran 1 test` 和 `OK`. `npm test` 會在課程本身的
之後執行此對話記錄， `test_protocol.py`而範例 CI 則會執行 `npm test`。測試會
重播共用的
[線上對話記錄](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)，即
所有其他語言重播的同一份記錄。

### 已知問題：SDK 2.4.0 的標準輸入輸出只會在開啟連線時檢查版本

規格指出，如果伺服器不支援所要求的版本，便
<strong>必須</strong> 以 `UnsupportedProtocolVersionError`回應，並指出「伺服器
會獨立接受或拒絕每個請求」
([協定版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

在 SDK 2.4.0 中， `serveStdio` 只會對開啟連線的訊息進行分類。在第一個不是
的現代請求之後，連線便會固定使用該版本 `server/discover`，其後的請求會直接傳給伺服器，不再檢查版本。對話記錄的
步驟發現了這個問題：在
位於 `unsupported-version` 之後，一個 `tools/list` 宣稱
`2026-07-28`的請求，竟然傳回結果，而不是 `tools/list` 。HTTP 處理常式不受影響，因為它會檢查每個請求。 `1900-01-01` 課程中的伺服器透過一個小型
傳輸層 `-32022`來避開此問題，並透過

的 `VersionCheckedStdio`
選項傳入。此傳輸層會 `serveStdio`對任何宣稱使用不支援版本的請求，回覆 `transport` 以及
和 `-32022` 值，並將其他內容照常傳送。待 SDK 版本改為檢查每個標準輸入輸出請求後，便可移除
`supported` 。 `requested` 尚未
確認 **是否有較新 SDK 版本已修正此問題。此課程尚未向上游提交相關問題。:** 未經驗證：
較新 SDK 版本是否已修正此問題。此課程尚未向上游提交相關問題。
課程。

## 第 6 步：執行舊版對端練習

這份 [TypeScript 舊版對端解答](../solution/typescript/README.md) 會以
`@modelcontextprotocol/client` 2.4.0 對照與 Python 解答相同、已凍結的 Python 對端
執行，並記錄線上的每個訊息。使用 Node.js
26.14.0 和 Python 3.10 或更新版本。從
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

預期 `tests 30` 和 `pass 30`。測試確認了第 3 步的模式表：
`'auto'` 在面對 2026-07-28 對端時維持現代版本，對所有舊版探測回應則回退至 `initialize`
，並會在 `{ pin: '2026-07-28' }` 之前以
`EraNegotiationFailed` 拒絕 `initialize`。測試亦觀察到以下細節，
這些在第 3 步的項目中未有說明：

- **同級探測不會在你自己的追蹤記錄中顯示版本世代.** 使用
  `StdioClientTransport`時，工作階段的追蹤記錄中不會出現 `server/discover`，因此
  無法證明 `2026-07-28` 兩者其中任何一項。使用
  `StdioClientTransport` 的空白子類別會在工作階段自己的程序中進行探測，你便可以
  記錄探測過程。
- **403 可能會以 `InsufficientScopeError`.** 形式逸出
  `SdkHttpError(ClientHttpForbidden)`單獨的 403 會產生
  `error="insufficient_scope"` ，但帶有
  `InsufficientScopeError`而且沒有 OAuth provider 的 403 會產生 `SdkError`，而這並非
  `initialize`.
- **在 stdio 上，探測遇到權限錯誤確實會選定一個世代.** 如果
  探測遇到 `-32010`, `'auto'` 便會將其視為舊版並傳送 `initialize`.
  使用固定模式，或自行拒絕回退，正如該解答的
  `refusePermissionFallback()` 也會如此處理。這項防護是本實驗室的做法，並非
  規格規則。
- **輸出驗證需要 `listTools()` 首先.** `callTool()` 會拒絕
  會破壞工具的 `outputSchema`，在兩個世代都如此，但
  僅當較早的一次 `listTools()` 曾快取結構描述。

返回 [課程概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
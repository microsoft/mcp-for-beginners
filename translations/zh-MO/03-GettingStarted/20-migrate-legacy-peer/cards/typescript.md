# TypeScript 遷移指南

> 本課程針對 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此指南，將 TypeScript MCP 伺服器和用戶端從 v1
`@modelcontextprotocol/sdk` 套件 (2025-11-25 及之前的版本) 升級至 v2.4.0
模組化套件 (2026-07-28)。此處的每個 API 名稱均已根據
[v2.4.0 標籤](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
中的 SDK 原始碼核對。

> [!IMPORTANT]
> 步驟 5 使用 Node.js 26.14.0 和 Python 3.13.14 執行 (2026-12-04)。
> 其他程式碼片段未有單獨執行。其 API 名稱和引述的行為
> 均來自各節連結的標籤原始碼和文件。

兩份官方指南是：

- [由 v1.x 升級至 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  套件的遷移。
- [支援 2026-07-28 修訂版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  協定的遷移。除非另有註明，以下行號均指本檔案。

## 步驟 1：離開 v1 單體套件

v1 將所有內容都放在 `@modelcontextprotocol/sdk`之中。v2 將其拆分：

| 套件 | 版本 | 從中匯入的內容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdio 位於 `./stdio` 子路徑： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdio 位於 `./stdio` 子路徑： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常數。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node 配接器有自己的版本序列。 |

請在套件根目錄執行 codemod，而非 `./src`，因為它亦會重寫
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 會處理大部分重新命名。你會注意到的包括：

- **Stdio 匯入項目改用子路徑**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 會改為
  `@modelcontextprotocol/client/stdio`.
- **可變參數的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。請改用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 現已成為 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。本機錯誤會是 `SdkError`，而 HTTP 錯誤會是
  `SdkHttpError` 並附有型別的 `.status`.

## 步驟 2：單靠升級仍會使用 2025-11-25

遷移套件不會改變通訊格式。升級指南在步驟 7 有此說明
(`SKILL.md` L38-44)：仍呼叫
`server.connect(new StdioServerTransport())` 的伺服器只會服務 2025 年版本的用戶端，而
「固定使用 2026-07-28 版本的用戶端無法連接至它」。在用戶端方面，
「預設情況下， `Client.connect()` 會執行相同的 2025 年版本 `initialize` 握手
，與 v1.x 完全一致，逐位元組相同」 (L43-44).

因此，手動建立的預設用戶端仍是舊版用戶端：

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 步驟 3：在用戶端啟用新版本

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

| `mode` | 對端僅支援 2025 年版本時的行為 |
| --- | --- |
| 缺少或 `'legacy'` (預設) | 不會探測。 `initialize`，與 v1 一樣。 |
| `'auto'` | 會進行探測 `server/discover`，然後退回使用 `initialize`. `getProtocolEra()` 會傳回 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不會退回使用其他版本。 `connect()` 會以以下錯誤拒絕： `SdkError(EraNegotiationFailed)` (L57-58；「固定模式下不會退回使用其他版本」見 `versionNegotiation.ts` L528-530). |

固定版本一列是本實驗的「靜默降級會失敗」規則，已內建於 SDK。

### 將 `'auto'` 視為版本年代的證據

指南中的探測政策 (L68-89) 符合規格的
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
及
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向後相容規則，而且在驗證方面比 Python SDK 2.3.0 嚴格：

- **驗證永遠不會用來選擇版本年代.** 「HTTP `401` 或 `403` 拒絕探測，
  都絕不會作為版本年代的證據。」 `connect()` 會以一個 `SdkHttpError` 代碼為
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`的錯誤拒絕，而且不會退回使用其他版本
  (L75-82)。在原始碼中，探測會將其分類為 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 亦不是版本年代的證據.** 會以以下錯誤拒絕：
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **逾時情況視傳輸方式而定.** 在 stdio 上，若在 `timeoutMs`
  內沒有回應，即表示使用舊版，因此用戶端會退回使用舊版。在 HTTP 上則會以以下錯誤拒絕：
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` 位於
  `versionNegotiation.ts` L53。
- **stdio 探測會在同級程序中執行.** 在 `StdioClientTransport`上，
  SDK 會從一個短暫存續的第二個程序進行探測。你自己的工作階段程序
  不會看到 `server/discover` (L91-98)。指南說明原因：rmcp 伺服器會在任何請求於
  之前到達時退出 `initialize`。因此，TypeScript 的通訊記錄
  不會像本實驗的 Python 記錄那樣顯示探測過程。請記錄同級程序，或檢查
  。指南亦說明哪些情況不應預設使用 `getProtocolEra()`.

：每次呼叫都會啟動新程序的 CLI `'auto'`及除錯工具，因為探測會改變記錄下來的對話內容
L118-123 (步驟 4：讓伺服器同時服務兩個版本年代).

## 以

建置的伺服器不變，改變的是其進入點。 `McpServer` Stdio

**將.** 替換為 `await server.connect(new StdioServerTransport())` ，取自
`serveStdio(() => buildServer())` L197-213 `@modelcontextprotocol/server/stdio`
(。傳入)，以拒絕 2025 年版本的連線請求。 `{ legacy: 'reject' }` 選項宣告為
，位於 `legacy?: 'serve' | 'reject'` L98，而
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

**使用.** ，取自 `createMcpHandler(factory)` L138-155； `@modelcontextprotocol/server`
(L682 `createMcpHandler.ts` 。其預設行為是)在沒有工作階段的情況下服務 2025 年版本的請求，而 `legacy: 'stateless'`
會拒絕這些請求 `'reject'` L168
(`createMcpHandler.ts` 。在 Node 上，使用)包裝一次，取自 `toNodeHandler(handler)`
L176； `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
。如果你有使用工作階段的 v1 HTTP 伺服器，請在)前方放置一個
`isLegacyRequest(request)` 處理常式，以便將 2025 年版本的流量路由至該處理常式 `{ legacy: 'reject' }` L157-174
(SDK 自己的).

雙版本年代範例
[展示了兩者：](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L47 `serveStdio(buildServer)` (`server.ts` 和) L50
`createMcpHandler(buildServer)` (`server.ts` ，以及一個分別使用)和
連接一次的用戶端 `mode: 'legacy'` L24-43 `mode: 'auto'` (`client.ts` 步驟 5：執行共用對話記錄).

## 「

無狀態核心課程的 TypeScript 解答 [已使用](../../17-stateless-core/solution/typescript/README.md)
和 `serveStdio(..., { legacy: 'reject' })` ，套件版本固定為 2.4.0
`createMcpHandler(..., { legacy: 'reject' })` ，Node 配接器則為 2.1.2。使用 Node.js 26.14.0 和 Python 3.13.17。從
預期
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

和 `Ran 1 test` 會在課程本身的 `OK`. `npm test` 之後執行此對話記錄
，抽樣 CI 執行 `test_protocol.py`。此測試 `npm test`重播共用的
通訊記錄
[，亦即](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)其他所有語言都會重播的同一份記錄。
已知問題：SDK 2.4.0 的 stdio 只會在開啟連線時檢查版本

### 規格指出，如果伺服器不支援所要求的版本，就

必須
<strong>以</strong> 回應，並指出「伺服器 `UnsupportedProtocolVersionError`會獨立接受或拒絕每項請求」
協定版本協商
([在 SDK 2.4.0 中，](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

只會分類開啟連線時的訊息。在第一個不屬於 `serveStdio` 的現代請求之後，連線便會固定使用該版本
，之後的請求會直接傳送至伺服器，不再檢查版本。 `server/discover`對話記錄中的
步驟捕捉到此問題：在
之後，一個 `unsupported-version` 聲稱使用 `tools/list` 的伺服器傳回了結果，而非
`2026-07-28`。HTTP 處理常式不受影響，因為它會檢查每項請求。 `tools/list` 本課程的伺服器透過一個小型 `1900-01-01` 傳輸方式
解決此問題，並透過 `-32022`的

選項傳入。此傳輸方式 `VersionCheckedStdio`
會以 `serveStdio`回應任何聲稱使用不受支援版本的請求，並會傳遞其他 `transport` 和
值；其餘內容則照常傳遞。待 SDK 版本能檢查每項 stdio 請求後，便可移除此項 `-32022` 。
`supported` 未經驗證 `requested` 較新 SDK 版本是否已修正此問題。此課程尚未就此提交任何上游問題。
步驟 6：執行舊版對端練習 **TypeScript 舊版對端解答:** 會以 2.4.0
對同一批凍結的 Python 對端執行，與 Python 解答一樣，並記錄通訊線上的每則訊息。請使用 Node.js
26.14.0 和 Python 3.10 或更新版本。從

## 預期

和 [。測試確認步驟 3 中的模式表：](../solution/typescript/README.md) 面對 2026-07-28 對端時會維持現代版本，對每種舊版探測回應均會退回使用
`@modelcontextprotocol/client` ，並會在
之前以
拒絕。測試亦觀察到以下細節，
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

這些內容並未在步驟 3 的項目中明確說明： `tests 30` 同級探測不會在你自己的記錄中顯示版本年代 `pass 30`使用
`'auto'` 時，工作階段記錄中沒有 `initialize`
，因此無法證明 `{ pin: '2026-07-28' }` 這兩者。若使用
`EraNegotiationFailed` 的空子類別，便會在工作階段自己的程序中進行探測，讓你可以 `initialize`記錄探測過程。
403 有可能以

- **形式傳出.** 使用
  `StdioClientTransport`時，工作階段記錄中沒有 `server/discover`，所以
  無法證明 `2026-07-28` 這兩者。
  `StdioClientTransport` 的空子類別會在工作階段自己的程序中進行探測，讓你可以
  記錄探測過程。
- **403 有可能以 `InsufficientScopeError`.** 形式傳出
  `SdkHttpError(ClientHttpForbidden)`單獨的 403 會傳回
  `error="insufficient_scope"` ，但附有
  `InsufficientScopeError`且沒有 OAuth 提供者的 403 會傳回 `SdkError`，這並非一個錯誤。兩者都不會傳送
  `initialize`.
- **在 stdio 上，探測發生權限錯誤，確實會選定一個世代.** 如果該
  探測收到 `-32010`, `'auto'` 會將其視為舊版並傳送 `initialize`.
  使用固定模式，或自行拒絕回退，就像解答中的
  `refusePermissionFallback()` 所做的那樣。這項防護是本實驗的做法，而非
  規格規則。
- **輸出驗證需要先執行 `listTools()` 這一步.** `callTool()` 會拒絕
  不符合工具的 `outputSchema`的結構化內容，兩個世代皆如此，但
  只有在較早的 `listTools()` 已快取該結構描述。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
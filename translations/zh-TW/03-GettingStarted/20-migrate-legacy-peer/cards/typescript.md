# TypeScript 遷移指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南將 TypeScript MCP 伺服器和用戶端從 v1
`@modelcontextprotocol/sdk` 套件 (2025-11-25 及更早版本) 升級至 v2.4.0
模組化套件 (2026-07-28)。此處的每個 API 名稱皆已對照 SDK 原始碼的
[v2.4.0 標籤](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
核對。

> [!IMPORTANT]
> 步驟 5 使用 Node.js 26.14.0 和 Python 3.13.14 執行 (2026-12-04)。
> 其他程式碼片段未個別執行。其 API 名稱和引述的行為
> 取自各節連結的標記版本原始碼和文件。

兩份官方指南如下：

- [從 v1.x 升級至 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  套件遷移。
- [支援 2026-07-28 修訂版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  通訊協定遷移。除非另有註明，以下行號皆指本檔案。

## 步驟 1：離開 v1 單體套件

v1 將所有內容都打包在 `@modelcontextprotocol/sdk`中。v2 將其拆分：

| 套件 | 版本 | 從中匯入的內容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdio 位於 `./stdio` 子路徑： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdio 位於 `./stdio` 子路徑： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常數。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node 配接器有自己的版本序列。 |

請在套件根目錄執行 codemod，而不是在 `./src`中執行，因為它也會改寫
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 會處理大多數重新命名。你會注意到的項目如下：

- **Stdio 匯入項目移至子路徑**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 會變成
  `@modelcontextprotocol/client/stdio`.
- **可變參數形式的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。請改用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 現在是 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。本機錯誤會是 `SdkError`，HTTP 錯誤則是
  `SdkHttpError` 搭配具型別的 `.status`.

## 步驟 2：只升級仍會使用 2025-11-25 版本通訊

遷移套件不會改變線路上的通訊內容。升級指南在步驟 7 中說明了這一點
(`SKILL.md` L38-44)：仍呼叫
`server.connect(new StdioServerTransport())` 的伺服器只會服務 2025 年時代的用戶端，而
「釘選至 2026-07-28 的用戶端無法連線至該伺服器」。在用戶端方面，
「預設情況下， `Client.connect()` 會執行與 v1 `initialize` 完全相同的交握
，連位元組都一樣」 (L43-44).

因此，手動建構的預設用戶端仍是舊版用戶端：

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## 步驟 3：在用戶端選擇啟用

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

| `mode` | 對上僅支援 2025 版本的對等端時會發生什麼情況 |
| --- | --- |
| 不存在或 `'legacy'` (預設) | 不會探測。 `initialize`，與 v1 相同。 |
| `'auto'` | 會進行探測 `server/discover`，然後回退至 `initialize`. `getProtocolEra()` 會傳回 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不會回退。 `connect()` 會以 `SdkError(EraNegotiationFailed)` (拒絕；「釘選模式不會回退」見 `versionNegotiation.ts` L528-530). |

釘選列是本實驗室的「無聲降級失敗」規則，已內建於 SDK。

### 會將什麼 `'auto'` 視為版本時代的判斷依據

指南中的探測政策 (L68-89) 符合規格中的
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
和
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向下相容規則；在驗證方面也比 Python SDK 2.3.0 更嚴格：

- **驗證永遠不會決定版本時代.** 「HTTP `401` 或 `403` 拒絕探測，
  永遠不會是版本時代的判斷依據。」 `connect()` 會以一個 `SdkHttpError` 錯誤碼為
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`的錯誤拒絕，且不會回退
  (L75-82)。在原始碼中，探測會將其分類為 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 也不是版本時代的判斷依據.** 會以
  `SdkHttpError(EraNegotiationFailed)` (拒絕).
- **逾時情況取決於傳輸方式.** 在 stdio 上，若在 `timeoutMs`
  內沒有收到回應，就會視為舊版，因此用戶端會回退。在 HTTP 上，則會以
  `SdkError(RequestTimeout)` (拒絕). `timeoutMs` 位於
  `versionNegotiation.ts` L53。
- **stdio 探測會在同級程序中執行.** 在 `StdioClientTransport`上，
  SDK 會從一個短暫存活的第二個程序執行探測。你自己的工作階段所屬程序
  不會看到 `server/discover` (L91-98)。指南說明原因：rmcp 伺服器會在收到任何於
  之前送達的請求時立即結束。因此，TypeScript 的線路 `initialize`記錄不會像本實驗室的 Python 追蹤記錄那樣顯示探測過程
  。請記錄同級程序，或查看
  。 `getProtocolEra()`.

指南也指出，以下情況不應預設使用 `'auto'`：每次呼叫都會啟動新程序的 CLI
和偵錯工具，因為探測會改變記錄的逐字稿 (L118-123).

## 步驟 4：在伺服器上同時服務兩個版本時代

以 `McpServer` 建置的伺服器不需要變更，入口點則需要。

**Stdio.** 將 `await server.connect(new StdioServerTransport())` 替換為
`serveStdio(() => buildServer())` （來自） `@modelcontextprotocol/server/stdio`
(L197-213)。傳入 `{ legacy: 'reject' }` 即可拒絕 2025 年時代的連線。此
選項宣告為 `legacy?: 'serve' | 'reject'` （位於）
`packages/server/src/server/serveStdio.ts` L98，而 `serveStdio` 位於 L375。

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

**HTTP.** 使用 `createMcpHandler(factory)` （來自） `@modelcontextprotocol/server`
(L138-155； `createMcpHandler.ts` L682)。其預設行為會在沒有工作階段的情況下服務 2025 年時代的請求，並且 `legacy: 'stateless'`
拒絕這些請求 `'reject'` L168
(`createMcpHandler.ts` 。在 Node 上，請用)（來自） `toNodeHandler(handler)`
L176； `@modelcontextprotocol/node` (L129 `packages/middleware/node/src/toNodeHandler.ts`
。如果你有具工作階段功能的 v1 HTTP 伺服器，請在)前面加上
`isLegacyRequest(request)` 處理常式 `{ legacy: 'reject' }` L157-174
(SDK 自己的).

雙版本時代範例
[展示了兩種情況：](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L47 `serveStdio(buildServer)` (`server.ts` 和) L50
`createMcpHandler(buildServer)` (`server.ts` ，並讓用戶端分別)使用
連線一次，再使用 `mode: 'legacy'` 連線一次 `mode: 'auto'` (`client.ts` L24-43).

## 步驟 5：執行共用逐字稿

此 [無狀態核心課程的 TypeScript 解答](../../17-stateless-core/solution/typescript/README.md)
已使用 `serveStdio(..., { legacy: 'reject' })` 和
`createMcpHandler(..., { legacy: 'reject' })` ，套件版本固定為 2.4.0
，Node 配接器則固定為 2.1.2。請使用 Node.js 26.14.0 和 Python 3.13.17。從
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

預期 `Ran 1 test` 和 `OK`. `npm test` 會在
課程本身的 `test_protocol.py`之後執行此逐字稿，範例 CI 也會執行 `npm test`。此測試
會重播共用的
[線路逐字稿](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)，
其他每種語言重播的都是同一份逐字稿。

### 已知問題：SDK 2.4.0 的 stdio 只會在開啟連線時檢查版本

規格指出，如果伺服器未實作要求的版本，就
<strong>必須</strong> 回應 `UnsupportedProtocolVersionError`，且「伺服器
會獨立接受或拒絕每個請求」
([通訊協定版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

在 SDK 2.4.0 中， `serveStdio` 只會分類開啟連線時的訊息。在第一個不屬於
的現代請求之後，連線便會固定版本 `server/discover`，之後的請求會直接傳給伺服器，不再檢查版本。逐字稿中的
步驟
發現了這個問題：在 `unsupported-version` 之後，位於 `tools/list` 的
`2026-07-28`宣稱使用 `tools/list` 的請求竟傳回結果，而不是 `1900-01-01` 。HTTP 處理常式不受影響，因為它會檢查每個請求。
課程中的伺服器使用一個小型 `-32022`傳輸層來避開此問題，並透過

的 `VersionCheckedStdio`
選項傳入。此傳輸層 `serveStdio`會對任何宣稱使用不支援版本的請求回覆 `transport` ，並將
和 `-32022` 值傳入，其餘內容則原樣傳遞。待 SDK 發布檢查每個 stdio 請求的版本後，就可以
`supported` 移除它。 `requested` 尚未確認
後續 SDK 版本是否已修正此問題。此課程 **尚未向上游提交任何問題回報。:** 步驟 6：執行舊版對等端練習
此
舊版對等端的 TypeScript 解答

## 會使用 2.4.0，對照與 Python 解答相同、已凍結的 Python 對等端執行

，並記錄線路上的每則訊息。請使用 Node.js [26.14.0 和 Python 3.10 或更新版本。從](../solution/typescript/README.md) 預期
`@modelcontextprotocol/client` 和
。測試會確認步驟 3 中的模式表：
對 2026-07-28 對等端維持現代模式，對每種舊版探測回覆都會回退至
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

，並在 `tests 30` 之前以 `pass 30`拒絕。測試也觀察到下列細節，
`'auto'` 這些細節在步驟 3 的項目中並未明確說明： `initialize`
同級程序探測不會出現在你自己的追蹤記錄中 `{ pin: '2026-07-28' }` 使用
`EraNegotiationFailed` 時，工作階段的追蹤記錄中沒有 `initialize`，因此無法證明
兩者。若使用

- **的空子類別，探測會在工作階段本身的程序中執行，你便可以.** 記錄該探測。
  `StdioClientTransport`403 可能以 `server/discover`的形式出現
  單獨的 403 會得到 `2026-07-28` ，但帶有
  `StdioClientTransport` 且沒有 OAuth 提供者的 403 會得到
  ，這不是
- **。兩者都不會傳送 `InsufficientScopeError`.** 。」}
  `SdkHttpError(ClientHttpForbidden)`？
  `error="insufficient_scope"` ？
  `InsufficientScopeError`？ `SdkError`？
  `initialize`.
- **在 stdio 上，探測程序發生權限錯誤時確實會選定一個版本世代.** 如果
  探測程序收到 `-32010`, `'auto'` 就會將其視為舊版並傳送 `initialize`.
  解答中的
  `refusePermissionFallback()` 所做的一樣。這項防護是本實驗的做法，並非
  規格規定。
- **輸出驗證得把 `listTools()` 放在前面.** `callTool()` 會拒絕
  違反工具的 `outputSchema`結構描述的結構化內容，不論在哪個版本世代都一樣，但
  只有在較早的 `listTools()` 已快取結構描述時。

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
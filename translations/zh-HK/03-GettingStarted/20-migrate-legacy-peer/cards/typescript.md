# TypeScript 遷移指南

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 TypeScript MCP 伺服器及用戶端由 v1
`@modelcontextprotocol/sdk` 套件 (及之前) 遷移至 v2.4.0
模組化套件 (2026-07-28)。此處的每個 API 名稱均已對照
[v2.4.0 標籤](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
中的 SDK 原始碼核實。

> [!IMPORTANT]
> Step 5 使用 Node.js 26.14.0 和 Python 3.13.14 執行 (2026-12-04)。
> 其他程式碼片段並無逐一執行。其 API 名稱及引述的行為
> 均來自各節連結的標記版本原始碼及文件。

兩份官方指南如下：

- [由 v1.x 升級至 v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  套件遷移。
- [支援 2026-07-28 修訂版](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  協定遷移。以下行號均指本檔案，另有註明者除外。

## 步驟 1：離開 v1 單體套件

v1 將所有內容都放在 `@modelcontextprotocol/sdk`之中。v2 則將其拆分：

| 套件 | 版本 | 從中匯入的內容 |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`。Stdio 位於 `./stdio` 子路徑： `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`。Stdio 位於 `./stdio` 子路徑： `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` 常數。 |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`。Node adapter 使用自己的版本序列。 |

請在套件根目錄執行 codemod，而不是在 `./src`，因為它亦會改寫
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod 會處理大部分重新命名。你會留意到的包括：

- **Stdio 匯入項目移至子路徑**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` 會變成
  `@modelcontextprotocol/client/stdio`.
- **可變參數的 `server.tool()` 已移除**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17)。請使用 `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` 現時為 `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9、L33-35)。本機錯誤會是 `SdkError`，而 HTTP 錯誤會是
  `SdkHttpError` 及具類型的 `.status`.

## 步驟 2：單靠升級仍然使用 2025-11-25

遷移套件並不會改變線上通訊格式。升級指南在步驟 7 說明了這一點
(`SKILL.md` L38-44)：仍呼叫
`server.connect(new StdioServerTransport())` 的伺服器只會服務 2025 年代的用戶端，而
「固定使用 2026-07-28 的用戶端無法連線至該伺服器」。在用戶端方面，
「預設情況下， `Client.connect()` 會執行與 v1 `initialize` 完全相同的握手
，逐位元組一致」 (L43-44).

因此，手動建立的預設用戶端仍然是舊版用戶端：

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
而 `getNegotiatedProtocolVersion()` 則位於 `client.ts` L1397 和 L1386。

| `mode` | 對端只支援 2025 版本時的結果 |
| --- | --- |
| 缺少或 `'legacy'` (預設值) | 不會探測。 `initialize`，與 v1 一樣。 |
| `'auto'` | 會先探測 `server/discover`，然後退回至 `initialize`. `getProtocolEra()` 會回傳 `'legacy'`. |
| `{ pin: '2026-07-28' }` | 不會退回。 `connect()` 會以 `SdkError(EraNegotiationFailed)` (L57-58；「固定模式下不會退回」見 `versionNegotiation.ts` L528-530). |

固定版本列是本實驗的「靜默降級會失敗」規則，已內置於 SDK。

### 甚麼 `'auto'` 會視為版本時代的證據

指南中的探測政策 (L68-89) 符合規格中的
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
及
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
向後相容規則；而且在驗證方面比 Python SDK 2.3.0 更嚴格：

- **驗證永遠不會用來選擇版本時代.** 「HTTP `401` 或 `403` 拒絕探測都
  永遠不會是版本時代的證據。」 `connect()` 會以 `SdkHttpError` 代碼為
  `ClientHttpAuthentication` 或 `ClientHttpForbidden`拒絕，且不會退回
  (L75-82)。在原始碼中，探測會將其分類為 `'auth-required'`
  (`versionNegotiation.ts` L410).
- **5xx 亦不是版本時代的證據.** 會以
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **逾時處理視乎傳輸方式.** 在 stdio 上，若在 `timeoutMs`
  內沒有回應，便代表舊版，因此用戶端會退回。HTTP 則會以
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` 位於
  `versionNegotiation.ts` L53。
- **stdio 探測會在同級程序中執行.** 在 `StdioClientTransport`上，
  SDK 會從短暫存在的第二個程序進行探測。工作階段本身的程序
  不會看到 `server/discover` (L91-98)。指南解釋，rmcp 伺服器會在任何請求於
  之前送達時退出 `initialize`。因此，TypeScript 線上
  記錄中的退回過程，不會像本實驗的 Python trace 那樣顯示探測
  。請記錄同級程序，或查看 `getProtocolEra()`.

指南亦指出哪些情況不應預設使用 `'auto'`：每次呼叫都會建立新程序的 CLI
及除錯工具，因為探測會改變記錄的逐字稿 (L118-123).

## 步驟 4：讓伺服器同時服務兩個版本時代

以 `McpServer` 建置的伺服器無須更改，只需更改其進入點。

**Stdio.** 將 `await server.connect(new StdioServerTransport())` 替換為
`serveStdio(() => buildServer())` （來自 `@modelcontextprotocol/server/stdio`
(L197-213)）。傳入 `{ legacy: 'reject' }` 以拒絕 2025 年代的連線。此
選項宣告為 `legacy?: 'serve' | 'reject'` （見
`packages/server/src/server/serveStdio.ts` L98），而 `serveStdio` 位於 L375。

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
(L138-155； `createMcpHandler.ts` L682)）。其預設行為是 `legacy: 'stateless'`
在沒有工作階段的情況下服務 2025 年代的請求，而 `'reject'` 會拒絕它們
(`createMcpHandler.ts` （見 L168)）。在 Node 上，請用 `toNodeHandler(handler)`
（來自 `@modelcontextprotocol/node` (L176； `packages/middleware/node/src/toNodeHandler.ts`
L129)）。如果你有使用工作階段的 v1 HTTP 伺服器，請在
`isLegacyRequest(request)` 前面加上 `{ legacy: 'reject' }` 處理常式，將 2025 流量路由至該伺服器
(L157-174).

SDK 自己的
[雙版本時代範例](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
展示了兩者： `serveStdio(buildServer)` (`server.ts` L47) 以及
`createMcpHandler(buildServer)` (`server.ts` L50)，用戶端會分別連線
一次使用 `mode: 'legacy'` ，另一次使用 `mode: 'auto'` (`client.ts` L24-43).

## 步驟 5：執行共用逐字稿

這份 [無狀態核心課程的 TypeScript 解答](../../17-stateless-core/solution/typescript/README.md)
已使用 `serveStdio(..., { legacy: 'reject' })` 及
`createMcpHandler(..., { legacy: 'reject' })` ，套件固定在 2.4.0
，Node adapter 則為 2.1.2。請使用 Node.js 26.14.0 和 Python 3.13.17。在
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

預期 `Ran 1 test` 及 `OK`. `npm test` 會在課程本身的
之後執行此逐字稿，並且範例 CI 會執行 `test_protocol.py`。該測試 `npm test`會重播共用的
線上通訊逐字稿
[，也就是](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)同一份
其他所有語言都會重播的逐字稿。

### 已知問題：SDK 2.4.0 的 stdio 只會在開啟連線時檢查版本

規格指出，如果伺服器不支援所要求的版本，便
<strong>必須</strong> 回應 `UnsupportedProtocolVersionError`，並指出「伺服器
會獨立接受或拒絕每項請求」
([協定版本協商](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

在 SDK 2.4.0 中， `serveStdio` 只會分類開啟連線時的訊息。收到第一個不是
的現代請求後，連線便會固定使用該版本 `server/discover`，之後的請求會直接傳送至伺服器，不再檢查版本。
逐字稿中的
步驟捕捉到此問題：在 `unsupported-version` 位於 `tools/list` 之後，一個
`2026-07-28`自稱使用 `tools/list` 的伺服器回傳了結果，而不是 `1900-01-01` 。HTTP 處理常式不受影響，因為它會檢查每項請求。
課程中的伺服器以一個小型 `-32022`傳輸方式繞過此問題，並透過

的 `VersionCheckedStdio`
選項傳入。此傳輸方式 `serveStdio`會對任何聲稱使用不支援版本的請求回覆 `transport` ，並將其他所有請求直接傳遞。它亦會處理
及 `-32022` 值。移除
`supported` 即可，前提是 SDK 發行版本已改為檢查每項 stdio 請求。 `requested` 未經驗證
較新的 SDK 發行版本是否已修正此問題。課程尚未就此向上游提交問題。 **未經驗證:** 較新的 SDK 發行版本
是否已修正此問題。課程尚未就此向上游提交問題。
。

## 步驟 6：執行舊版對端練習

這份 [TypeScript 舊版對端解答](../solution/typescript/README.md) 會以
`@modelcontextprotocol/client` 2.4.0 對照與 Python 解答相同、已凍結的 Python 對端
執行，並記錄線上的每則訊息。請使用 Node.js
26.14.0 及 Python 3.10 或更新版本。在
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

預期 `tests 30` 及 `pass 30`。測試確認了步驟 3 的模式表：
`'auto'` 面對 2026-07-28 對端時會維持現代模式，對每種舊版探測回應都會退回至 `initialize`
，並會以 `{ pin: '2026-07-28' }` 在
`EraNegotiationFailed` 之前拒絕。測試亦觀察到以下細節， `initialize`這些細節並未在步驟 3 的項目中說明：
。

- **同級探測會令你自己的 trace 看不到版本時代.** 使用
  `StdioClientTransport`時，工作階段的 trace 不會包含 `server/discover`，因此
  無法證明 `2026-07-28` 兩者。若使用
  `StdioClientTransport` 的空子類別，便會在工作階段本身的程序中探測，讓你可以
  記錄該過程。
- **403 有時會以 `InsufficientScopeError`.** 純 403 會產生
  `SdkHttpError(ClientHttpForbidden)`，但包含
  `error="insufficient_scope"` 且沒有 OAuth provider 的 403 會產生
  `InsufficientScopeError`，而這並非 `SdkError`。兩者都不會傳送
  `initialize`.
- **在 stdio 上，探測發生權限錯誤確實會選定一個世代.** 如果
  探測收到 `-32010`, `'auto'` 便會將其視為舊版並傳送 `initialize`.
  使用固定模式，或自行拒絕回退，正如解決方案的
  `refusePermissionFallback()` 做法一樣。這項防護是本實驗的做法，並非
  規格規則。
- **輸出驗證需要 `listTools()` 優先.** `callTool()` 會拒絕
  會破壞工具的結構化內容 `outputSchema`，在兩個世代皆如此，但
  只有在較早的 `listTools()` 已快取該結構描述。

返回 [課程概覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
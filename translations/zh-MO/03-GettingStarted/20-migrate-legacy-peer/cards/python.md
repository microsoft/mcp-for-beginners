# Python 遷移指南

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本指南，將 Python MCP 伺服器及用戶端從 SDK 1.x
(2025-11-25 或更早版本) 遷移至 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
實驗室中可執行的流程。此處所有程式碼片段及追蹤記錄均使用 `mcp==2.3.0`
在 Python 3.13 上執行。官方指南是
[遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 伺服器： `FastMCP` 變為 `MCPServer`

指南中的
[FastMCP 已重新命名為 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
一節說明了重新命名。該 `mcp.server.fastmcp` 套件已不再存在於
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

在工具內， `ctx.fastmcp` 現在是 `ctx.mcp_server`。你的 `@server.tool()`
函式其他方面毋須更改。在 stdio 上， `server.run()` 會回覆
`server/discover` 以及每個請求的 `_meta` 適用於 2026-07-28，且仍接受
與舊版用戶端進行 `initialize` 握手。因此，同一個程序可以
產生以下遷移前後的追蹤記錄。

## 用戶端：明確分層改為 `Client(target)`

在 1.x 中，你需要自行建立三個層次：傳輸、工作階段及
`initialize` 握手。這種分層方式在 2.3.0 中仍然可用，而且仍使用
2025-11-25。實驗室正是以此擷取遷移前的追蹤記錄 (`capture_before` 在
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

在 2.3.0 中， `Client` 會負責所有三個層次，並透過 `mode`
([用戶端預設為 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 最先傳送到線路上的內容 | 對於 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (預設值) | `server/discover`。遇到舊版回覆時，會退回至 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 甚麼也不做。用戶端不會先行探測，而是直接採用該版本。 | `2026-07-28` |
| `"legacy"` | `initialize`，與 1.x 完全逐位元組相同。 | `2025-11-25` |

第三欄是執行 `client.protocol_version` 時列印出的
片段在各種模式下的結果。該 `mode` 欄位及其文件字串位於
`mcp/client/client.py` L335-342，而 `Client.__aenter__` (L452-475) 會按此分支處理
： `"legacy"` 呼叫 `initialize`, `"auto"` 呼叫 `negotiate_auto`，而固定版本會
呼叫 `adopt` 而不進行探測 (L467).

### 使用前須知的兩個預設行為

- **`mode="auto"` 幾乎遇到任何錯誤都會退回至.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 會對每個 JSON-RPC `initialize()` 都呼叫
  錯誤，但不包括沒有共同版本時的 -32022 (L71-81)。在 HTTP 上，
  傳輸會將單獨的 401 轉為 JSON-RPC 錯誤，因此缺少令牌時
  連線會降級。測試
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄此情況。實驗室中的
  `negotiate()` 則較嚴格：權限錯誤或 HTTP 401/403 絕不會選取
  某個版本。
- **固定版本的用戶端 `mode` 不會先行探測.** 對於不會檢查
  的舊版伺服器， `initialize`第一個請求就是實際的 `tools/call`，而舊版
  伺服器會執行該請求。SDK 之後才拒絕回覆，因為結果沒有
  任何 `resultType`。測試
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
  用戶端發現問題前，呼叫已經執行。如果副作用很重要，請先使用
  進行探測 `negotiate()` 在本實驗室中，或使用 `mode="auto"` 並自行處理驗證
  。

中的探測逾時設定 `mode="auto"` 是 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是 `Client` 引數，因此實驗室的
`negotiate()` 會改為採用 `probe_timeout` ，而測試會傳入 0.5 秒。

## 擷取的追蹤記錄

以下是相同的 `get_forecast` 呼叫對相同的 `modern_peer.py`所產生的結果，取自
已提交的追蹤記錄。各行均以 `…`.

<strong>遷移前</strong> (`traces/before-2025-11-25.jsonl`)：先進行握手，然後傳送不帶其他內容的請求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>遷移後</strong> (`traces/after-2026-07-28.jsonl`)：先進行一次探測，然後每個請求
都會帶有自己的 `_meta`，而每個結果都會有 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

重新命名匯入項目看不出這些變化，但追蹤記錄可以：沒有 `initialize`，也沒有
`notifications/initialized`，而且每個請求都帶有版本。 `prove_revision()`
中的 `probe_client.py` 會讀取追蹤記錄，並為 `legacy 2025-11-25` 中的
第一個檔案傳回 `modern 2026-07-28` ，並為第二個檔案傳回
`test_committed_traces_prove_old_and_new` 會檢查這一點，而
`test_fresh_captures_match_the_committed_traces` 若新的擷取結果
與已提交的檔案不同便會失敗。

## SDK 2.3 會在 `x-mcp-header` 註冊工具時檢查

2026-07-28 的工具頁面指出 `x-mcp-header` 「只可套用於
具有基本類型的參數 (（integer、string、boolean）)。不允許
類型為 number 的參數」
([工具定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
從 2.3.0 開始，SDK 會在你註冊工具時執行此檢查，而非等到用戶端
呼叫工具時才檢查。
[2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，並 `Tool.from_function` 在 PR 中加入
`InvalidSignature` (PR #3620)。在已安裝的 SDK 中，該錯誤位於
`mcp/server/mcpserver/tools/base.py` L109，而相關規則位於
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 證明了這一點： `float`
參數會在裝飾器處觸發錯誤，而在 `str`
參數上使用相同的註釋則可成功註冊。如果 1.x 伺服器曾在某個 `float`,
`str | None`、list 或 enum 參數上使用標頭註釋，現在匯入時便會失敗。對於
可選標頭，版本說明提供了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 你可能會遇到的其他重新命名

根據 [遷移指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 現已改為 `MCPError`
  ([McpError 已重新命名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。請使用 `streamable_http_client`，或將
  URL 字串傳遞給 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ，而 `httpx-sse` 已由 `httpx2`
  ([httpx2 取代](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流程依賴伺服器啟動的取樣、引出或
  根目錄，指南建議傳入 `mode="legacy"`。使用 2026-07-28 版本建立的連線會
  拒絕這些功能，並回報 `NoBackChannelError`.

## 執行共用的逐字稿

這份 [無狀態核心課程](../../17-stateless-core/README.md) 包含一份
[線路逐字稿](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ，每種
語言的伺服器都必須重播。從
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

預期會得到 `Ran 1 test` 及 `OK`。此結果已在本指南中實際觀察到。

接著，從以下位置執行本實驗室的測試套件：
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

預期會得到 `Ran 20 tests` 及 `OK`.

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
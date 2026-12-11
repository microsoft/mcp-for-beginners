# Python 遷移速查表

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用本速查表，將 Python MCP 伺服器和用戶端從 SDK 1.x
(2025-11-25 及更早版本) 遷移至 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
實驗室中可執行的部分。此處的每個程式碼片段和追蹤記錄，都是使用 `mcp==2.3.0`
在 Python 3.13 上執行。官方指南是
[遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 伺服器： `FastMCP` 變為 `MCPServer`

指南中的
[FastMCP 已重新命名為 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
一節說明了此重新命名。該 `mcp.server.fastmcp` 套件已不存在於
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
函式其餘部分不必變更。在 stdio 上， `server.run()` 會回應
`server/discover` 以及每個請求的 `_meta` 對於 2026-07-28，且仍接受
一個 `initialize` 舊版用戶端的交握。這就是為什麼單一程序可以
產生以下變更前和變更後的兩種追蹤記錄。

## 用戶端：明確分層改為 `Client(target)`

在 1.x 中，你必須自行建立三層：傳輸、工作階段，以及
`initialize` 交握。這種分層在 2.3.0 上仍可運作，而且仍使用
2025-11-25。實驗室就是這樣擷取變更前的追蹤記錄 (`capture_before` 中的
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

在 2.3.0 中， `Client` 負責全部三層，並使用 `mode`
([用戶端預設採用 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 線上首先傳送的內容 | 針對 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (預設值) | `server/discover`。若收到舊版回覆，則會回退至 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 不會。用戶端不經探測便採用該版本。 | `2026-07-28` |
| `"legacy"` | `initialize`，逐位元組都與 1.x 相同。 | `2025-11-25` |

第三欄是執行 `client.protocol_version` 時列印的
以各種模式執行程式碼片段。該 `mode` 欄位及其 docstring 位於
`mcp/client/client.py` L335-342，而 `Client.__aenter__` (L452-475) 分支會依此
運作： `"legacy"` 呼叫 `initialize`, `"auto"` 呼叫 `negotiate_auto`，而
固定版本會呼叫 `adopt` 且不進行探測 (L467).

### 使用前須了解的兩個預設行為

- **`mode="auto"` 發生幾乎任何錯誤時都會回退.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 會對每個 JSON-RPC `initialize()` 錯誤進行回退
  ，但不包括 -32022 且沒有共同版本的情況 (L71-81)。透過 HTTP 時，
  傳輸會將單純的 401 轉成 JSON-RPC 錯誤，因此缺少權杖
  會使連線降級。測試
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 會記錄此情況。實驗室中的
  `negotiate()` 更嚴格：權限錯誤或 HTTP 401/403 絕不會選取
  某個版本世代。
- **固定版本的 `mode` 不會傳送探測.** 對於不會檢查
  的舊伺服器， `initialize`第一個請求就是實際的 `tools/call`，而舊版
  伺服器會執行它。之後 SDK 才會拒絕回覆，因為結果沒有
  。 `resultType`測試
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
  呼叫已執行，之後用戶端才察覺。如果副作用很重要，請先使用
  進行探測 `negotiate()` 在此實驗室中，或使用 `mode="auto"` 搭配自己的驗證
  處理方式。

中的探測逾時 `mode="auto"` 是 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是 `Client` 參數，因此實驗室的
`negotiate()` 會改用 `probe_timeout` ，而測試會傳入 0.5 秒。

## 擷取的追蹤記錄

以下是相同的 `get_forecast` 對相同 `modern_peer.py`的呼叫，取自
已提交的追蹤記錄。行尾以 `…`.

<strong>變更前</strong> (`traces/before-2025-11-25.jsonl`)：交握，接著是沒有額外資訊的請求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>變更後</strong> (`traces/after-2026-07-28.jsonl`)：一次探測，之後每個請求
都帶有自己的 `_meta`，且每個結果都有 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

重新命名匯入項目看不出這些差異。追蹤記錄則看得出來：沒有 `initialize`，沒有
`notifications/initialized`，而且每個請求都帶有版本。 `prove_revision()`
中的 `probe_client.py` 會讀取追蹤記錄並回傳 `legacy 2025-11-25` 用於
第一個檔案，以及 `modern 2026-07-28` 用於第二個檔案。
`test_committed_traces_prove_old_and_new` 會檢查這些內容，而
`test_fresh_captures_match_the_committed_traces` 若新的擷取結果
與已提交的檔案不同，就會失敗。

## SDK 2.3 在工具註冊時的檢查 `x-mcp-header` 當你註冊工具時

2026-07-28 的工具頁面指出 `x-mcp-header` 「MUST only be applied to
具有原始型別的參數 (integer、string、boolean)」。具有
type number 的參數不允許」
([工具定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
從 2.3.0 起，SDK 會在你註冊工具時強制執行此規則，而不是等到用戶端
呼叫它。
[2.3.0 版本資訊](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，並且 `Tool.from_function` 引發
`InvalidSignature` (PR #3620)。在已安裝的 SDK 中，該 raise 位於
`mcp/server/mcpserver/tools/base.py` L109，而規則位於
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 證明了這一點： `float`
參數會在裝飾器處引發錯誤，而相同註釋套用在 `str`
參數上則會成功註冊。如果 1.x 伺服器在 `float`,
`str | None`、list 或 enum 參數上有標頭註釋，現在會在匯入時失敗。對於
選用標頭，版本資訊提供了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 你還會遇到的其他重新命名

依據 [遷移指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 現在是 `MCPError`
  ([McpError 已重新命名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。請使用 `streamable_http_client`，或將
  URL 字串傳給 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` 以及 `httpx-sse` 已替換為 `httpx2`
  ([httpx2 置換](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流程依賴伺服器發起的 sampling、elicitation 或
  roots，指南指出應傳入 `mode="legacy"`。2026-07-28 連線
  會以 `NoBackChannelError`.

## 執行共用逐字稿

這個 [無狀態核心課程](../../17-stateless-core/README.md) 有一份
[線路逐字稿](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 每種
語言的伺服器都必須重播。從
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

預期會得到 `Ran 1 test` 和 `OK`。此結果已在本速查表中觀察到。

接著從
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

預期會得到 `Ran 20 tests` 和 `OK`.

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
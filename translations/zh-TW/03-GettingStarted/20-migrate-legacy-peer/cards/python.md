# Python 移轉指南卡

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此指南卡，將 Python MCP 伺服器和用戶端從 SDK 1.x
(2025-11-25 及更早版本) 移轉至 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
實驗室中可執行的流程。此處的每個程式碼片段和追蹤記錄，都是使用 `mcp==2.3.0`
在 Python 3.13 上執行。官方指南是
[移轉至 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 伺服器： `FastMCP` 會變成 `MCPServer`

指南中的
[FastMCP 更名為 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
章節說明了這項更名。 `mcp.server.fastmcp` 套件在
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
函式其餘部分不變。在 stdio 上， `server.run()` 會回應
`server/discover` 以及每個請求的 `_meta` 適用於 2026-07-28，且仍接受
一個 `initialize` 來自舊版用戶端的交握。這就是為什麼同一個程序可以
產生以下移轉前與移轉後的兩種追蹤記錄。

## 用戶端：明確分層改為 `Client(target)`

在 1.x 中，你必須自行建構三個層：傳輸、工作階段，以及
`initialize` 交握。這種分層在 2.3.0 仍可運作，而且仍使用
2025-11-25。實驗室就是這樣擷取移轉前的追蹤記錄 (`capture_before` 於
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

在 2.3.0 中， `Client` 負責所有三個層，並透過 `mode`
([用戶端預設使用 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 首先在線路上傳送的內容 | 對上 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (預設) | `server/discover`。若收到舊版回應，則會回退至 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 不會傳送任何內容。用戶端不經探測就採用該版本。 | `2026-07-28` |
| `"legacy"` | `initialize`，與 1.x 逐位元組相同。 | `2025-11-25` |

第三欄是執行 `client.protocol_version` 時印出的
程式碼片段，分別使用每種模式執行。 `mode` 欄位及其文件字串位於
`mcp/client/client.py` L335-342，以及 `Client.__aenter__` (L452-475) 分支
會依此處理： `"legacy"` 會呼叫 `initialize`, `"auto"` 會呼叫 `negotiate_auto`，而固定版本會
呼叫 `adopt` 而不進行探測 (L467).

### 使用前要先知道的兩個預設行為

- **`mode="auto"` 幾乎遇到任何錯誤都會回退.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 會呼叫 `initialize()` 每個 JSON-RPC
  錯誤，但不包括沒有共同版本的 -32022 (L71-81)。透過 HTTP 時，
  傳輸層會將單純的 401 轉換成 JSON-RPC 錯誤，因此缺少權杖
  會使連線降級。測試
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 記錄了這點。實驗室的
  `negotiate()` 更嚴格：權限錯誤或 HTTP 401/403 絕不會選擇
  任何版本年代。
- **固定版本的 `mode` 不會傳送探測.** 對於不會檢查
  的舊版伺服器， `initialize`第一個請求就是實際的 `tools/call`，而舊版
  伺服器會執行它。SDK 之後才拒絕回覆，因為結果中
  沒有 `resultType`。測試
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
  用戶端察覺之前，呼叫已經執行。如果副作用很重要，請先探測
  使用 `negotiate()` 在此實驗室中，或是使用 `mode="auto"` 並自行處理驗證
  。

中的探測逾時設定 `mode="auto"` 是 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是 `Client` 參數，因此實驗室的
`negotiate()` 改為使用 `probe_timeout` ，而測試傳入 0.5 秒。

## 擷取的追蹤記錄

以下是相同的 `get_forecast` 對相同的 `modern_peer.py`所進行的呼叫，取自
已提交的追蹤記錄。行內容以 `…`.

<strong>移轉前</strong> (`traces/before-2025-11-25.jsonl`)：交握，接著是未包裝的請求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>移轉後</strong> (`traces/after-2026-07-28.jsonl`)：一次探測，接著每個請求
都帶有自己的 `_meta`，且每個結果都有 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

光是更名匯入項目看不出這些差異。追蹤記錄則一目了然：沒有 `initialize`，沒有
`notifications/initialized`，而且每個請求都帶有版本。 `prove_revision()`
中的 `probe_client.py` 會讀取追蹤記錄並回傳 `legacy 2025-11-25` 第一個檔案的
第一個檔案和 `modern 2026-07-28` 第二個檔案的
`test_committed_traces_prove_old_and_new` 會檢查這些項目，而
`test_fresh_captures_match_the_committed_traces` 如果新的擷取結果
與已提交的檔案不同，就會失敗。

## SDK 2.3 的檢查 `x-mcp-header` 註冊工具時

2026-07-28 工具頁面指出 `x-mcp-header` 「只能套用於
基本型別的 (整數、字串、布林值)參數。具有
number 型別的參數是不允許的」
([工具定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
從 2.3.0 起，SDK 會在註冊工具時強制執行此規則，而不是等到用戶端
呼叫它時才執行。
[2.3.0 版本資訊](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，並且 `Tool.from_function` 提出
`InvalidSignature` (PR #3620)。已安裝的 SDK 中，這項 raise 位於
`mcp/server/mcpserver/tools/base.py` L109，規則則位於
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 證明了這點：該 `float`
參數會在裝飾器處引發錯誤，而在 `str`
參數上使用相同註釋則可完成註冊。如果 1.x 伺服器曾在 `float`,
`str | None`、清單或列舉參數上使用標頭註釋，現在就會在匯入時失敗。若是
選用的標頭，版本資訊提供了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 其他可能遇到的更名

根據 [移轉指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 現在是 `MCPError`
  ([McpError 更名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。請改用 `streamable_http_client`，或將
  URL 字串傳入 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` 以及 `httpx-sse` 已由 `httpx2`
  ([httpx2 取代](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流程仰賴伺服器發起的取樣、引導或
  根目錄，指南指出應傳入 `mode="legacy"`。2026-07-28 的連線
  會以 `NoBackChannelError`.

## 執行共用逐字稿

這份 [無狀態核心課程](../../17-stateless-core/README.md) 有一份
[線路逐字稿](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 每個
語言的伺服器都必須重播。從
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

預期會看到 `Ran 1 test` 和 `OK`。這是本指南卡觀察到的結果。

接著從本實驗室的
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

預期會看到 `Ran 20 tests` 和 `OK`.

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
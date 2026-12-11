# Python 遷移速查卡

> 本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用這張速查卡，將 Python MCP 伺服器和用戶端由 SDK 1.x
(2025-11-25 或之前) 遷移至 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
實驗室中可執行的路線。這裏的每段程式碼和每份追蹤記錄，均使用 `mcp==2.3.0`
在 Python 3.13 上執行。官方指南是
[遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 伺服器： `FastMCP` 改為 `MCPServer`

指南中的
[FastMCP 更名為 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
一節說明了這項更名。這個 `mcp.server.fastmcp` 套件在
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
函式則無須作其他改動。在 stdio 上， `server.run()` 會回覆
`server/discover` ，而每個請求的 `_meta` 適用於 2026-07-28，並且仍接受
來自舊版用戶端的 `initialize` 握手。正因如此，同一個程序可以產生以下轉換前後兩種追蹤記錄。
產生以下轉換前後兩種追蹤記錄。

## 用戶端：明確分層改為 `Client(target)`

在 1.x 中，你要自行建立三個層：傳輸、工作階段，以及
`initialize` 握手。這種分層在 2.3.0 仍然可用，而且仍使用
2025-11-25。實驗室就是這樣擷取轉換前的追蹤記錄 (`capture_before` 中的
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

在 2.3.0 中， `Client` 負責所有三個層，並使用 `mode`
([用戶端預設為 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 首先在傳輸上送出的內容 | 使用 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (預設) | `server/discover`。收到舊版回覆時，會改用 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 甚麼也不會發生。用戶端會直接採用該版本，不會先作探測。 | `2026-07-28` |
| `"legacy"` | `initialize`，與 1.x 逐字節相同。 | `2025-11-25` |

第三欄是執行 `client.protocol_version` 時輸出的
每種模式的程式碼片段。其 `mode` 欄位及其文件字串位於
`mcp/client/client.py` L335-342，而 `Client.__aenter__` (L452-475) 會按此分支處理：
呼叫 `"legacy"` 會呼叫 `initialize`, `"auto"` 會呼叫 `negotiate_auto`，而
固定版本則會呼叫 `adopt` 而不作探測 (L467).

### 使用前須知的兩個預設行為

- **`mode="auto"` 幾乎任何錯誤都會觸發後備處理.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 會處理 `initialize()` 每個 JSON-RPC
  錯誤；唯一例外是沒有共同版本時的 -32022 錯誤 (L71-81)。使用 HTTP 時，
  傳輸層會將單純的 401 轉換成 JSON-RPC 錯誤，因此缺少 token
  會令連線降級。測試
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 記錄了這點。實驗室中的
  `negotiate()` 更嚴格：權限錯誤或 HTTP 401/403 都不會選用
  任何時代版本。
- **固定版本的 `mode` 不會作探測.** 如果舊版伺服器不檢查
  ， `initialize`第一個請求就是你真正的 `tools/call`，而舊版
  伺服器會執行它。SDK 之後才拒絕回覆，因為結果沒有
  。 `resultType`測試
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
  用戶端發現問題前，呼叫已經執行。如果副作用很重要，請先用
  探測 `negotiate()` ，或使用 `mode="auto"` 並自行處理驗證
  。

中的探測逾時設定 `mode="auto"` 位於 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是 `Client` 引數，因此實驗室中的
`negotiate()` 會改為使用 `probe_timeout` ，而測試會以 0.5 秒作為逾時值。

## 擷取的追蹤記錄

以下是相同的 `get_forecast` 呼叫對同一個 `modern_peer.py`所產生的結果，摘自
已提交的追蹤記錄。各行以 `…`.

<strong>轉換前</strong> (`traces/before-2025-11-25.jsonl`)：先握手，然後直接傳送請求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>轉換後</strong> (`traces/after-2026-07-28.jsonl`)：先探測一次，然後每個請求
都會附帶自己的 `_meta`，而每個結果都有一個 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

只看更名後的匯入內容，無法看出這些變化；追蹤記錄則清楚顯示：沒有 `initialize`，沒有
`notifications/initialized`，而且每個請求都帶有版本。 `prove_revision()`
中的 `probe_client.py` 會讀取追蹤記錄並回傳 `legacy 2025-11-25` 第一個檔案的
，以及 `modern 2026-07-28` 第二個檔案的
`test_committed_traces_prove_old_and_new` 會檢查這些內容，而
`test_fresh_captures_match_the_committed_traces` 若新擷取的記錄
與已提交的檔案不同，就會失敗。

## SDK 2.3 對 `x-mcp-header` 註冊工具時的檢查

2026-07-28 的工具頁面指出 `x-mcp-header` 「MUST only be applied to
具有基本型別的參數 (integer、string、boolean)。具有
number 型別的參數並不允許」
([工具定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
自 2.3.0 起，SDK 會在你註冊工具時執行這項檢查，而不是等到用戶端
呼叫時才檢查。
[2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，並且 `Tool.from_function` 在
`InvalidSignature` (PR 中提出 #3620)。在已安裝的 SDK 中，相關錯誤位於
`mcp/server/mcpserver/tools/base.py` L109，規則則位於
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 證明了這一點： `float`
參數會在裝飾器處引發錯誤，而相同註解用於 `str`
參數則可以註冊。如果 1.x 伺服器曾在 `float`,
`str | None`、list 或 enum 參數上加上標頭註解，現在會在匯入時失敗。至於
可選標頭，版本說明提供了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 你會遇到的其他更名

根據 [遷移指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 現在是 `MCPError`
  ([McpError 更名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。請使用 `streamable_http_client`，或將
  URL 字串傳入 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` ，而 `httpx-sse` 則由 `httpx2`
  ([httpx2 替代](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流程依賴伺服器發起的 sampling、elicitation 或
  roots，指南建議傳入 `mode="legacy"`2026-07-28 的連線
  會以 `NoBackChannelError`.

## 執行共用逐字稿

這份 [無狀態核心課程](../../17-stateless-core/README.md) 有一份
[線路逐字稿](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 所有語言的伺服器都必須重播。從
開始
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

預期會有 `Ran 1 test` 和 `OK`。這是本速查卡中觀察到的結果。

然後從
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (執行本實驗室的測試套件，並查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

預期會有 `Ran 20 tests` 和 `OK`.

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
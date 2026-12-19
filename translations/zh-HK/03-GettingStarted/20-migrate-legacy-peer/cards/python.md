# Python 遷移速查卡

> 本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此速查卡，將 Python MCP 伺服器和用戶端從 SDK 1.x
(2025-11-25 及之前) 遷移至 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
實驗室可執行的路線。此處每段程式碼和追蹤記錄均以 `mcp==2.3.0`
在 Python 3.13 上執行。官方指南是
[遷移至 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 伺服器： `FastMCP` 變成 `MCPServer`

指南中的
[FastMCP 更名為 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
一節說明了此更名。 `mcp.server.fastmcp` 套件在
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
函式其他方面無須更改。在 stdio 上， `server.run()` 回應
`server/discover` 和每個請求的 `_meta` 適用於 2026-07-28，而且仍接受
一個 `initialize` 與較舊用戶端的握手。這就是為何同一個程序可以
產生以下遷移前和遷移後兩種追蹤記錄。

## 用戶端：明確分層變成 `Client(target)`

在 1.x 中，你要自行建立三個層：傳輸、工作階段，以及
`initialize` 握手。這種分層在 2.3.0 上仍可運作，而且仍使用
2025-11-25。實驗室就是這樣擷取遷移前追蹤記錄 (`capture_before` 中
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

在 2.3.0 中， `Client` 會管理全部三個層，並使用 `mode`
([用戶端預設為 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 最先在網絡上傳送甚麼 | 對 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (預設) | `server/discover`。收到舊版回應時，會回退至 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 沒有。用戶端會在沒有探測的情況下採用該版本。 | `2026-07-28` |
| `"legacy"` | `initialize`，逐個位元組都與 1.x 一樣。 | `2025-11-25` |

第三欄是執行 `client.protocol_version` 時印出的
在每種模式下執行該程式碼片段。此 `mode` 欄位及其 docstring 位於
`mcp/client/client.py` L335-342，而 `Client.__aenter__` (L452-475) 分支
依據它執行： `"legacy"` 呼叫 `initialize`, `"auto"` 呼叫 `negotiate_auto`，而
pin 呼叫 `adopt` 不作探測 (L467).

### 使用這些預設前，須先了解兩點

- **`mode="auto"` 幾乎遇到任何錯誤都會回退.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 會呼叫 `initialize()` 每個 JSON-RPC
  錯誤，但互相沒有共同版本的 -32022 除外 (L71-81)。透過 HTTP 時，
  傳輸層會將單純的 401 轉成 JSON-RPC 錯誤，因此缺少 token
  會令連線降級。測試
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 記錄了這一點。實驗室的
  `negotiate()` 更嚴格：權限錯誤或 HTTP 401/403 絕不會選取
  某個年代版本。
- **固定版本的 `mode` 不會傳送探測.** 對不會檢查
  的舊伺服器而言， `initialize`第一個請求就是你真正的 `tools/call`，而舊
  伺服器會執行它。SDK 之後才拒絕回覆，因為結果沒有
  任何 `resultType`。測試
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 顯示
  用戶端察覺之前，呼叫已經執行。如果副作用很重要，請先探測
  使用 `negotiate()` 在這個實驗室中，或使用 `mode="auto"` 並自行處理驗證
  。

在 `mode="auto"` 中的探測逾時時間是 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是 `Client` 引數，因此實驗室的
`negotiate()` 會改為採用 `probe_timeout` ，而測試會通過 0.5 秒。

## 擷取的追蹤記錄

以下是相同的 `get_forecast` 呼叫對相同 `modern_peer.py`，取自
已提交的追蹤記錄。行內容以 `…`.

<strong>遷移前</strong> (`traces/before-2025-11-25.jsonl`)：握手，然後是沒有封裝的請求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>遷移後</strong> (`traces/after-2026-07-28.jsonl`)：一次探測，然後每個請求
都帶有自己的 `_meta`，而且每個結果都有一個 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

更名的匯入不會呈現這些差異。追蹤記錄則會：沒有 `initialize`，沒有
`notifications/initialized`，而且每個請求都帶有版本。 `prove_revision()`
中的 `probe_client.py` 會讀取追蹤記錄，並為 `legacy 2025-11-25` 第一個檔案傳回
，以及為第二個檔案傳回 `modern 2026-07-28` 。
`test_committed_traces_prove_old_and_new` 會檢查這些內容，而
`test_fresh_captures_match_the_committed_traces` 若新的擷取結果
與已提交檔案不同，便會失敗。

## SDK 2.3 會在 `x-mcp-header` 註冊工具時檢查

2026-07-28 工具頁面指出 `x-mcp-header` 「只可套用於
原始型別的參數 (整數、字串、布林值)。具有
number 類型的參數是不允許的」
([工具定義](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
從 2.3.0 開始，SDK 會在你註冊工具時強制執行此規則，而不是等到用戶端
呼叫它時才執行。
[2.3.0 版本說明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，而且 `Tool.from_function` 引發
`InvalidSignature` (PR #3620)。在已安裝的 SDK 中，該錯誤在
`mcp/server/mcpserver/tools/base.py` L109，而規則位於
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 可證明這點： `float`
該參數會在裝飾器處引發錯誤，而相同註釋用於 `str`
參數則可以註冊。如果 1.x 伺服器在 `float`,
`str | None`、清單或列舉參數上使用標頭註釋，現在會在匯入時失敗。對於
選用標頭，版本說明提供了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 你會遇到的其他更名

根據 [遷移指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 現在是 `MCPError`
  ([McpError 更名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。請使用 `streamable_http_client`，或傳入
  URL 字串至 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` 而且 `httpx-sse` 已替換為 `httpx2`
  ([httpx2 交換](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流程依賴伺服器發起的取樣、引出或
  根目錄，指南建議傳入 `mode="legacy"`。2026-07-28 連線
  會以 `NoBackChannelError`.

## 執行共用對話記錄

這個 [無狀態核心課程](../../17-stateless-core/README.md) 有一份
[線路對話記錄](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 每種
語言的伺服器都必須重播。從
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

預期 `Ran 1 test` 和 `OK`。此結果是在本速查卡中觀察所得。

然後從
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (執行本實驗室的測試套件，查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

預期 `Ran 20 tests` 和 `OK`.

返回 [課程總覽](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
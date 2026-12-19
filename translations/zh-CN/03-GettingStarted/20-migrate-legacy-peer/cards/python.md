# Python 迁移卡

> 本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

使用此卡将 Python MCP 服务器和客户端从 SDK 1.x
(2025-11-25 及更早版本) 迁移到 MCP Python SDK 2.3.0 (2026-07-28)。Python 是
实验室中可运行的轨道。这里的每个代码片段和跟踪记录都使用 `mcp==2.3.0`
在 Python 3.13 上运行。官方指南是
[迁移到 v2](https://py.sdk.modelcontextprotocol.io/migration/).

## 服务器： `FastMCP` 变为 `MCPServer`

指南中的
[FastMCP 重命名为 MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
一节给出了重命名说明。 `mcp.server.fastmcp` 包在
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

在工具内部， `ctx.fastmcp` 现在是 `ctx.mcp_server`。你的 `@server.tool()`
函数在其他方面无需更改。在 stdio 上， `server.run()` 会返回
`server/discover` 以及每个请求的 `_meta` 针对 2026-07-28，并且仍接受
一个 `initialize` 来自较旧客户端的握手。这就是为什么同一进程能够
生成下面迁移前后的两组跟踪记录。

## 客户端：显式分层改为 `Client(target)`

在 1.x 中，你需要自行构建三层：传输层、会话层和
`initialize` 握手。这种分层在 2.3.0 中仍然可用，并且仍使用
2025-11-25。这就是实验室捕获迁移前跟踪记录的方式 (`capture_before` 在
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

在 2.3.0 中， `Client` 负责所有三层，并通过 `mode`
([客户端默认使用 mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | 首先在线路上传输的内容 | 针对 `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (默认) | `server/discover`。对于旧版响应，会回退到 `initialize`. | `2026-07-28` |
| `"2026-07-28"` | 没有。客户端无需探测便采用该版本。 | `2026-07-28` |
| `"legacy"` | `initialize`，与 1.x 逐字节相同。 | `2025-11-25` |

第三列是运行 `client.protocol_version` 时打印出的
片段所得到的结果。 `mode` 字段及其文档字符串位于
`mcp/client/client.py` L335-342，而 `Client.__aenter__` (L452-475) 分支以此为依据：
调用它： `"legacy"` 调用 `initialize`, `"auto"` 调用 `negotiate_auto`，而一个
固定版本会调用 `adopt` 且不进行探测 (L467).

### 依赖默认行为之前需要了解的两个要点

- **`mode="auto"` 几乎遇到任何错误都会回退.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) 会为每个 JSON-RPC `initialize()` 调用
  错误都这样处理，但如果错误为 -32022 且没有共同版本，则例外 (L71-81)。通过 HTTP 时，
  传输层会将单独的 401 转换为 JSON-RPC 错误，因此缺少令牌
  会使连接降级。测试
  `test_sdk_auto_mode_downgrades_on_a_bare_401` 对此进行了记录。实验室中的
  `negotiate()` 更严格：权限错误或 HTTP 401/403 都不会选择
  某个时代版本。
- **固定版本的 `mode` 不会发送探测请求.** 对于不检查
  的旧服务器，首个请求就是你真正的 `initialize`，旧版 `tools/call`服务器会执行它。SDK 随后会拒绝该响应，因为结果中
  没有
  。测试 `resultType`表明
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` 客户端发现问题之前，调用已经执行。如果副作用很重要，请先探测
  ，在本实验室中使用
  ，或使用 `negotiate()` 并自行处理身份验证。 `mode="auto"` 。
  身份验证。

中的探测超时时间 `mode="auto"` 是 `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68)。它不是一个 `Client` 参数，因此实验室中的
`negotiate()` 会使用 `probe_timeout` 代替，测试则传入 0.5 秒。

## 捕获的跟踪记录

以下是相同的 `get_forecast` 调用对同一 `modern_peer.py`的跟踪记录，来自
已提交的跟踪记录。行内容使用 `…`.

<strong>迁移前</strong> (`traces/before-2025-11-25.jsonl`)：先握手，然后发送不带封装的请求。

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

<strong>迁移后</strong> (`traces/after-2026-07-28.jsonl`)：先进行一次探测，然后每个请求
都携带自己的 `_meta`，且每个结果都有一个 `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

仅重命名导入看不出这些变化。跟踪记录则清楚地显示：没有 `initialize`，没有
`notifications/initialized`，并且每个请求都带有版本。 `prove_revision()`
中的 `probe_client.py` 会读取跟踪记录并返回 `legacy 2025-11-25` 第一个文件对应的结果，以及
第二个文件对应的结果。 `modern 2026-07-28` 会对此进行检查，而
`test_committed_traces_prove_old_and_new` 如果新的捕获结果
`test_fresh_captures_match_the_committed_traces` 与已提交的文件不同，就会失败。
SDK 2.3 检查

## 注册工具时的 `x-mcp-header` 内容

2026-07-28 的工具页面指出 `x-mcp-header` “MUST 仅应用于
具有原始类型的参数 (整数、字符串、布尔值)”。具有
number 类型的参数不允许使用”
([工具定义](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
从 2.3.0 开始，SDK 会在注册工具时执行此检查，而不是等到客户端
调用工具时才检查。
[2.3.0 发行说明](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
指出 `@mcp.tool()`, `add_tool`，并且 `Tool.from_function` 引发
`InvalidSignature` (PR #3620)。在已安装的 SDK 中，引发代码位于
`mcp/server/mcpserver/tools/base.py` L109，规则位于
`mcp/shared/inbound.py` L191-232。

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` 可以证明这一点： `float`
参数会在装饰器处引发错误，而将相同注解用于 `str`
参数则可以成功注册。如果 1.x 服务器在 `float`,
`str | None`、列表或枚举参数上有标头注解，现在会在导入时失败。对于
可选标头，发行说明给出了
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## 你可能还会遇到的其他重命名

根据 [迁移指南](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` 现在是 `MCPError`
  ([McpError 已重命名](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` 已移除。请使用 `streamable_http_client`，或将
  URL 字符串传递给 `Client`
  ([streamablehttp_client 已移除](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` 以及 `httpx-sse` 已替换为 `httpx2`
  ([httpx2 替换项](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- 如果你的 stdio 工作流依赖服务器发起的采样、信息征询或
  根目录，指南建议传入 `mode="legacy"`。2026-07-28 连接
  会拒绝这些请求，并返回 `NoBackChannelError`.

## 运行共享的对话记录

这份 [无状态核心课程](../../17-stateless-core/README.md) 包含一个
[线路对话记录](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) 每种
语言的服务器都必须重放。从
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

预期结果为 `Ran 1 test` 和 `OK`。该结果已在本迁移卡中验证。

然后从以下位置运行本实验室的测试套件
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (查看其
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

预期结果为 `Ran 20 tests` 和 `OK`.

返回到 [课程概览](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Thẻ chuyển đổi Python

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng thẻ này để chuyển máy chủ và ứng dụng khách MCP Python từ SDK 1.x
(ngày 2025-11-25 trở về trước) sang MCP Python SDK 2.3.0 (2026-07-28). Python là
nhánh có thể chạy của phòng thực hành. Mọi đoạn mã và dấu vết ở đây đều được chạy với `mcp==2.3.0`
trên Python 3.13. Hướng dẫn chính thức nằm tại
[Chuyển sang v2](https://py.sdk.modelcontextprotocol.io/migration/).

## Máy chủ: `FastMCP` trở thành `MCPServer`

Phần
[FastMCP được đổi tên thành MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
của hướng dẫn đề cập đến việc đổi tên. Gói `mcp.server.fastmcp` không còn tồn tại trong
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

Bên trong một công cụ, `ctx.fastmcp` nay là `ctx.mcp_server`. Các `@server.tool()`
hàm của bạn không thay đổi gì khác. Trên stdio, `server.run()` trả về
`server/discover` và mỗi yêu cầu `_meta` cho 2026-07-28, đồng thời vẫn chấp nhận
một `initialize` bắt tay từ một ứng dụng khách cũ hơn. Đó là lý do một tiến trình có thể
tạo ra cả dấu vết trước và sau bên dưới.

## Ứng dụng khách: phân lớp tường minh chuyển thành `Client(target)`

Trong 1.x, bạn tự xây dựng ba lớp: một phương tiện truyền tải, một phiên và một
`initialize` bắt tay. Cách phân lớp đó vẫn chạy trên 2.3.0 và vẫn sử dụng
2025-11-25. Đó là cách phòng thực hành ghi lại dấu vết trước (`capture_before` trong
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

Trong 2.3.0, `Client` quản lý cả ba lớp và chọn giao thức bằng `mode`
([Ứng dụng khách mặc định dùng mode='auto'](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | Dữ liệu đầu tiên được gửi qua mạng | Đối với `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (mặc định) | `server/discover`. Với phản hồi cũ, chuyển về `initialize`. | `2026-07-28` |
| `"2026-07-28"` | Không có gì. Ứng dụng khách dùng phiên bản mà không thăm dò. | `2026-07-28` |
| `"legacy"` | `initialize`, từng byte giống hệt 1.x. | `2025-11-25` |

Cột thứ ba là `client.protocol_version` được in ra khi chạy
đoạn mã với từng chế độ. Trường `mode` và chuỗi tài liệu của nó nằm tại
`mcp/client/client.py` L335-342, còn `Client.__aenter__` (L452-475) các nhánh
dựa vào nó: `"legacy"` gọi `initialize`, `"auto"` gọi `negotiate_auto`, và một
ghim gọi `adopt` mà không thăm dò (L467).

### Hai giá trị mặc định cần biết trước khi dựa vào chúng

- **`mode="auto"` chuyển về khi gặp gần như mọi lỗi.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) gọi `initialize()` cho mọi lỗi JSON-RPC
  ngoại trừ lỗi -32022 khi không có phiên bản chung (L71-81). Qua HTTP,
  phương tiện truyền tải chuyển một mã 401 đơn thuần thành lỗi JSON-RPC, vì vậy thiếu token
  làm kết nối bị hạ cấp. Bài kiểm thử
  `test_sdk_auto_mode_downgrades_on_a_bare_401` ghi lại điều đó. Phòng thực hành có
  `negotiate()` nghiêm ngặt hơn: lỗi quyền truy cập hoặc HTTP 401/403 không bao giờ chọn
  một thời kỳ.
- **Một phiên bản `mode` được ghim sẽ không gửi thăm dò.** Khi gặp máy chủ cũ không kiểm tra
  đối với `initialize`, yêu cầu đầu tiên chính là `tools/call`thực sự của bạn, và máy chủ
  cũ sẽ chạy nó. SDK từ chối phản hồi sau đó vì kết quả không có
  một `resultType`. Bài kiểm thử
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` cho thấy
  lệnh gọi đã chạy trước khi ứng dụng khách nhận ra. Nếu có tác dụng phụ, hãy thăm dò trước
  bằng `negotiate()` trong phòng thực hành này, hoặc dùng `mode="auto"` với cách xử lý xác thực của riêng bạn
  .

Thời gian chờ thăm dò trong `mode="auto"` là `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). Đây không phải là `Client` đối số, vì vậy
`negotiate()` của phòng thực hành dùng `probe_timeout` thay vào đó, và các bài kiểm thử đặt thời gian chờ 0,5 giây.

## Dấu vết được ghi lại

Đây là cùng một lệnh gọi `get_forecast` đối với cùng một `modern_peer.py`, lấy từ
các dấu vết đã commit. Các dòng được rút gọn bằng `…`.

**Trước** (`traces/before-2025-11-25.jsonl`): bắt tay, rồi đến các yêu cầu đơn thuần.

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**Sau** (`traces/after-2026-07-28.jsonl`): một lần thăm dò, rồi mỗi yêu cầu
đều mang theo `_meta`riêng, và mọi kết quả đều có `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

Việc đổi tên mục nhập không cho thấy điều này. Dấu vết thì có: không có `initialize`, không có
`notifications/initialized`, và mỗi yêu cầu đều có phiên bản. `prove_revision()`
trong `probe_client.py` đọc một dấu vết và trả về `legacy 2025-11-25` cho
tệp đầu tiên và `modern 2026-07-28` cho tệp thứ hai.
`test_committed_traces_prove_old_and_new` kiểm tra điều đó, còn
`test_fresh_captures_match_the_committed_traces` báo lỗi nếu một lần ghi lại mới
khác với các tệp đã commit.

## Các kiểm tra của SDK 2.3 `x-mcp-header` khi bạn đăng ký một công cụ

Trang công cụ 2026-07-28 ghi `x-mcp-header` "CHỈ được áp dụng cho
các tham số có kiểu nguyên thủy (số nguyên, chuỗi, giá trị boolean). Các tham số có
kiểu number thì không được phép"
([Định nghĩa công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
Từ phiên bản 2.3.0, SDK thực thi quy tắc đó khi bạn đăng ký công cụ, chứ không phải khi ứng dụng khách
gọi nó. Ghi chú phát hành
[phiên bản 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
cho biết `@mcp.tool()`, `add_tool`, và `Tool.from_function` phát sinh
`InvalidSignature` (PR #3620). Trong SDK đã cài đặt, đoạn phát sinh nằm tại
`mcp/server/mcpserver/tools/base.py` L109, còn các quy tắc nằm tại
`mcp/shared/inbound.py` L191-232.

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` chứng minh điều đó: tham số `float`
gây lỗi ngay tại decorator, còn cùng chú giải đó trên tham số `str`
thì đăng ký thành công. Nếu máy chủ 1.x có chú giải header trên tham số `float`,
`str | None`, list hoặc enum, giờ đây sẽ lỗi ngay lúc nhập. Với một header
tùy chọn, ghi chú phát hành đưa ra
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## Các tên khác cũng sẽ gặp phải

Theo [hướng dẫn chuyển đổi](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` nay là `MCPError`
  ([McpError được đổi tên](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` đã bị xóa. Hãy dùng `streamable_http_client`, hoặc truyền một
  chuỗi URL cho `Client`
  ([streamablehttp_client đã bị xóa](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` và `httpx-sse` được thay bằng `httpx2`
  ([hoán đổi httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- Nếu quy trình stdio của bạn dựa vào hoạt động lấy mẫu, gợi ý hoặc
  roots do máy chủ khởi tạo, hướng dẫn cho biết cần truyền `mode="legacy"`. Một kết nối 2026-07-28
  sẽ từ chối chúng bằng `NoBackChannelError`.

## Chạy bản ghi phiên dùng chung

Bài học [về phần lõi phi trạng thái](../../17-stateless-core/README.md) có một
[bản ghi phiên giao tiếp](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) mà máy chủ của mọi
ngôn ngữ phải phát lại. Từ
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

Kết quả mong đợi `Ran 1 test` và `OK`. Kết quả đó đã được quan sát cho thẻ này.

Sau đó chạy bộ kiểm thử của phòng thực hành này từ
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (để xem
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

Kết quả mong đợi `Ran 20 tests` và `OK`.

Quay lại [tổng quan bài học](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
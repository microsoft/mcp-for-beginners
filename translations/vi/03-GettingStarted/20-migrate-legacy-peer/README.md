# Di chuyển một peer tháng 11 và xác định giao thức nào đã chạy

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nâng cấp SDK không cho bạn biết kết nối đang sử dụng giao thức nào. Một
client được xây dựng cho 2026-07-28 vẫn có thể giao tiếp theo 2025-11-25 với một
server cũ mà không có lỗi nào xảy ra. Trong bài thực hành này, bạn thăm dò các peer cũ và mới, chỉ chuyển về
bản sửa đổi tháng 11 khi bạn cho phép, rồi ghi lại dấu vết trên dây
để chứng minh bản sửa đổi nào đã chạy.

Hãy hình dung như một cuộc gọi điện thoại mà bạn mở đầu bằng câu hỏi: “Bạn có nói phương
ngữ mới không?” Nếu họ trả lời bằng phương ngữ đó, bạn tiếp tục. Nếu họ nói: “Có, nhưng chỉ
những phiên bản này,” bạn chọn một phiên bản trong số đó và tiếp tục dùng phương ngữ mới. Nếu họ
bối rối hoặc không trả lời, bạn chuyển sang phương ngữ cũ, nhưng chỉ khi bạn được
phép. Còn nếu họ nói: “Bạn không được phép gọi số này,” bạn
không đổi phương ngữ. Bạn đi xin quyền trước.

## Mục tiêu học tập

- So sánh kết nối 2025-11-25 với kết nối 2026-07-28 trên dây.
- Thăm dò bằng `server/discover` và xử lý mọi kết quả mà đặc tả quy định.
- Tạo client yêu cầu 2026-07-28 để client báo lỗi rõ ràng thay vì hạ cấp.
- Không để lỗi quyền truy cập lọt vào logic dự phòng.
- Báo cáo tính năng không được hỗ trợ khác với tính năng bị lỗi.
- Tìm hiểu khác biệt khi di chuyển cho Python, TypeScript, C#, Java và Rust, rồi
  đối chiếu từng ngôn ngữ với cùng một bản ghi giao tiếp trên dây.

## Điều kiện tiên quyết

Hoàn thành [yêu cầu không trạng thái và các handle tường minh](../17-stateless-core/README.md)
trước. Nội dung này giới thiệu `server/discover`, theo từng yêu cầu `_meta`, và bản ghi giao tiếp trên dây dùng chung
được tái sử dụng trong bài thực hành này.

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Lời giải Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [Lời giải TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [Lời giải# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [Lời giải Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [Lời giải Java](solution/java/README.md) |

Bài thực hành chạy ngoại tuyến. Mọi peer đều là tiến trình cục bộ, không cần tài nguyên đám mây hay
thông tin xác thực. Python là lộ trình chính, còn các peer Python đã đóng băng
trong [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) phục vụ mọi ngôn ngữ. Các lời giải TypeScript,
C#, Rust và Java điều khiển chính các peer đó bằng SDK riêng và
ghi lại dấu vết riêng. Java SDK 2.2.0 không có cơ chế dự phòng tự động, nên lời giải Java
để người dùng chủ động chọn hạ cấp. Mỗi ngôn ngữ cũng có một thẻ
[di chuyển](#language-deltas). Go chỉ là ghi chú tham khảo.

## Những thay đổi giữa các bản sửa đổi

Bản [ghi chú thay đổi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
loại bỏ `initialize` bắt tay và phiên (SEP-2575, SEP-2567). Đây là những
thay đổi bạn có thể thấy trên dây:

| | 2025-11-25 (trước) | 2026-07-28 (sau) |
| --- | --- | --- |
| Mở kết nối | `initialize`, sau đó `notifications/initialized` | Thăm dò tùy chọn `server/discover` vị trí phiên bản |
| Nó nằm ở đâu | Trong quá trình bắt tay, một lần mỗi kết nối | Trong `_meta` trên mỗi yêu cầu |
| Danh tính máy chủ | `serverInfo` trong `initialize` kết quả | `io.modelcontextprotocol/serverInfo` trong kết quả `_meta` |
| Trạng thái | Một phiên cho mỗi kết nối (`Mcp-Session-Id` trên HTTP) | Không có; mỗi yêu cầu độc lập ([vòng đời](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| Kết quả | Các đối tượng kết quả thuần | Bao gồm `resultType`, chẳng hạn như `"complete"` (SEP-2322); kết quả dạng danh sách cũng bao gồm `ttlMs` và `cacheScope` (SEP-2549) |
| Không khớp phiên bản | Máy chủ chọn phiên bản trong phản hồi | `-32022` `UnsupportedProtocolVersionError` với `data.supported` ([cơ chế phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

Trong Python, thay đổi phía máy chủ khá nhỏ. `MCPServer` thay thế `FastMCP`, và
cùng tiến trình đó vẫn chấp nhận yêu cầu bắt tay từ client cũ. Vì vậy, cùng một máy chủ
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py), tạo ra cả dấu vết trước
và sau bên dưới:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

Thay đổi phía client là nơi cơ chế hạ cấp ẩn mình. Các lớp tự dựng vẫn dùng giao thức
2025-11-25 trên SDK 2.3.0. `Client` mặc định sẽ thăm dò:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

Thẻ [Python](cards/python.md) có đầy đủ phần trước và sau, cùng với bảng
chế độ và các dấu vết đã thu thập.

## Đọc dữ liệu trên dây: trước, sau và dự phòng

Đây là bản ghi có chú giải của bài thực hành. Nó được tạo từ ba dấu vết đã commit
trong [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces). Mỗi dòng `→` hoặc `←`
là một thông điệp JSON-RPC đã được rút gọn, với `…` ở những chỗ các trường bị lược bỏ.
`→` là chiều client gửi đến máy chủ, còn `←` là chiều máy chủ gửi đến client.

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

Các tệp dấu vết cũng chứa `event` những bản ghi như `probe` và `negotiated`.
Đó là ghi chú của client, không phải thông điệp truyền trên dây. `prove_revision()` bỏ qua
chúng và chỉ xác định thời kỳ dựa trên các thông điệp.

> [!TIP]
> Bản ghi này dùng để đọc. Bản được kiểm tra bằng máy nằm
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) trong
> bài học cốt lõi về trạng thái không lưu. [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> phát lại bản ghi đó với máy chủ của mọi ngôn ngữ, như minh họa trong
> [Đối chiếu mọi ngôn ngữ với cùng một bản ghi](#check-every-language-against-one-transcript).

## Quyết định khi nào nên chuyển sang chế độ dự phòng

Các [quy tắc tương thích ngược qua stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
quy định client hỗ trợ cả hai thời kỳ **NÊN** thăm dò bằng `server/discover`
trước bất kỳ yêu cầu nào khác. Kết quả sẽ quyết định thời kỳ:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

Cơ chế dự phòng **KHÔNG ĐƯỢC** phụ thuộc vào một mã lỗi cụ thể, vì các máy chủ cũ phản hồi yêu cầu
trước khi có`initialize` bằng các
lỗi (thường là `-32601` hoặc `-32602`) không phản hồi gì cả
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### Kết quả qua stdio

| Kết quả thăm dò | Quy định trong đặc tả | SDK 2.3.0 `negotiate()` | của bài thực hành này `mode="auto"` | Kiểm thử |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | Hiện đại. Chọn một phiên bản trong `supportedVersions`. | Hiện đại | Hiện đại | `test_discover_success_runs_modern` |
| (b) `-32022` có phiên bản tương thích | Hiện đại. Dùng phiên bản được liệt kê; không chuyển sang dự phòng. | Thử lại một lần với phiên bản đó | Thử lại một lần | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, không có phiên bản tương thích | Hiện đại. Không chuyển sang dự phòng. | `NoMutualVersionError` | Báo lỗi nếu `supported` chỉ liệt kê các phiên bản hiện đại; nếu không thì chuyển sang dự phòng | `test_no_mutual_version_never_falls_back` |
| `-32020` hoặc `-32021` | Các lỗi hiện đại đã được nhận diện cho biết máy chủ là hiện đại | `ModernPeerError` | Chuyển sang dự phòng | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, một lỗi khác, hoặc kết quả không phải là `DiscoverResult` | Cũ. Chuyển sang dự phòng. | Chỉ chuyển sang dự phòng nếu được phép | Chuyển sang dự phòng | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) Không có phản hồi trong thời hạn chờ | Cũ. Chuyển sang dự phòng. | Chỉ chuyển sang dự phòng nếu được phép; có thể cấu hình thời hạn chờ | Chuyển sang dự phòng sau 10 giây | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| Lỗi quyền truy cập (`-32010`, một mã do triển khai tự định nghĩa được bài thực hành này sử dụng) | Theo đúng nguyên văn, “mọi lỗi khác”, tức là cũ | `PermissionDeniedError`; không bao giờ chuyển sang dự phòng | Chuyển sang dự phòng | `test_permission_error_on_the_probe_never_falls_back` |

Cột SDK lấy từ `negotiate_auto` trong
`mcp/client/_probe.py` (L52-114). SDK thử lại khi có phiên bản tương thích `-32022` (L72-77)
và gửi `initialize` với mọi lỗi JSON-RPC khác (L80-81). Thời hạn chờ thăm dò
là `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

Dòng về quyền truy cập là điểm duy nhất bài thực hành cố ý không tuân theo nguyên văn
đặc tả. Trang
[về cơ chế phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
nói rằng bất kỳ điều gì ngoài lỗi hiện đại đã được nhận diện đều “cho biết đây là máy chủ cũ”.
Bài thực hành xem lỗi quyền truy cập là không đủ bằng chứng để kết luận theo hướng nào
và dừng lại. Client luôn có thể làm như vậy: client chỉ hỗ trợ phiên bản hiện đại sẽ
dù sao cũng thất bại ở đây, và một yêu cầu `initialize` được gửi khi chưa có quyền cũng không giải quyết được vấn đề
quyền truy cập.

### Kết quả qua Streamable HTTP

Trên HTTP, một client hỗ trợ cả hai thời kỳ **CÓ THỂ** thử yêu cầu hiện đại trước. Với
`400 Bad Request`, client **NÊN** kiểm tra nội dung phản hồi: lỗi hiện đại đã được nhận diện
có nghĩa là thử lại hoặc sửa yêu cầu; nội dung rỗng hoặc không được nhận diện có nghĩa là
chuyển sang dự phòng
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| Phản hồi | Bài thực hành này | Kiểm thử |
| --- | --- | --- |
| 400 với nội dung phản hồi rỗng | Có khả năng là máy chủ cũ. Chỉ chuyển sang dự phòng nếu được phép. | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 hoặc 403 | `PermissionDeniedError`, kể cả khi đã cho phép dùng máy chủ cũ | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx hoặc hết thời hạn chờ | `PeerUnavailableError`. Sự cố không phải là bằng chứng về thời kỳ. | Được xử lý bằng mã chính sách; không có peer cố định |

Quy tắc HTTP xét `400` nội dung phản hồi. Một `401` hoặc `403` xuất phát từ
[xác thực](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
, không phải cơ chế phiên bản, nên bài thực hành không bao giờ xem đó là dấu hiệu của một thời kỳ. Chính sách thăm dò của SDK TypeScript
cũng đưa ra kết luận tương tự. SDK 2.3.0 `mode="auto"` thì không: qua HTTP,
401 thuần sẽ trở thành lỗi JSON-RPC và client hạ cấp.
`test_sdk_auto_mode_downgrades_on_a_bare_401` ghi lại hành vi đó để bạn
thấy lý do bài thực hành bọc nó lại.

> [!IMPORTANT]
> Hạ cấp do thiếu token sẽ che khuất vấn đề thật. Client
> kết nối bằng 2025-11-25 rồi thất bại về sau, hoặc hoạt động với ít tính năng hơn, và
> không ai kiểm tra thông tin xác thực. Hãy báo lỗi quyền truy cập trước khi xét đến
> thời kỳ.

## Buộc lỗi hạ cấp âm thầm

Ma trận tương thích của đặc tả cho biết client chỉ hỗ trợ phiên bản hiện đại sẽ thất bại khi gặp máy chủ cũ, và client
NÊN **thăm dò trước để thất bại** một cách xác định
và “hiển thị cho người dùng một lỗi có thể hành động”
([về cơ chế phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
Bài thực hành áp dụng điều này theo hai cách:

1. **Khi kết nối.** `negotiate(allow_legacy=False)` phát sinh lỗi
   `DowngradeRefusedError` nếu thăm dò cho biết máy chủ cũ.
2. **Từ dấu vết.** `require_modern(records)` phát sinh lỗi `SilentDowngradeError`
   trừ khi dữ liệu trên dây cho thấy một `server/discover` thành công và mọi yêu cầu
   tiếp theo đều mang `2026-07-28` trong `_meta`. Dùng nó làm bước kiểm tra CI.

`test_client_requiring_modern_fails_loudly_on_old_peer` bao quát cả hai trường hợp.
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` cho thấy
vì sao cần có bước kiểm tra thứ hai: `Client(mode="2026-07-28")` không gửi thăm dò, nên
peer cũ chạy `tools/call` trước khi SDK từ chối phản hồi. Dấu vết
cho thấy lời gọi đã chạy, còn `require_modern` đánh dấu điều đó.

## Không được hỗ trợ không có nghĩa là thất bại

Khi một peer không quảng bá một khả năng hoặc không liệt kê một công cụ, bài thực hành này
báo cáo `unsupported` và không gửi gì. Một `failed` kết quả
đã được gửi đi nhưng có lỗi xảy ra: lỗi JSON-RPC, `isError`, hoặc một kết quả
vi phạm `outputSchema`hợp đồng của công cụ
nghĩa là bạn chọn một hướng khác. Thất bại nghĩa là bạn điều tra nguyên nhân.

Đặc tả [công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
quy định máy chủ **PHẢI** trả về kết quả có cấu trúc phù hợp với
và ứng dụng khách **NÊN** xác thực chúng. SDK 2.3.0 xác thực tại
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) và đưa ra lỗi "Invalid structured content returned by tool" (L1154). Phòng thực hành ghi nhận lỗi đó là
phòng thực hành báo cáo lỗi đó là `failed`, ở cả hai thời kỳ.

| Trường hợp | Kết quả | Kiểm thử |
| --- | --- | --- |
| `structuredContent` khớp `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` vi phạm `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| Đối tác cũ không có khả năng resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## Khác biệt giữa các ngôn ngữ

Mỗi SDK vẫn giữ 2025-11-25 làm mặc định ở đâu đó, vì vậy chỉ nâng cấp có thể
khiến bạn vẫn dùng bản sửa đổi cũ. Bảng này cho biết cần thay đổi gì. Mỗi thẻ có
thông tin chi tiết và các dòng mã nguồn.

| Ngôn ngữ | Trước (kiểu 2025-11-25) | Sau (2026-07-28) | Bẫy khi hạ cấp | Mã nguồn | Thẻ |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` với `mode="auto"` hoặc `mode="2026-07-28"` | Qua HTTP, `mode="auto"` hạ cấp khi chỉ nhận được 401; ghim phiên bản thì không gửi yêu cầu thăm dò | [Chuyển sang v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | Client, server và core 2.4.0 cùng `@modelcontextprotocol/node` 2.1.2; `serveStdio()` hoặc `createMcpHandler()` với `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | Mặc định `connect()` vẫn là bắt tay 2025 | [Hỗ trợ 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | Stateful HTTP; `ProtocolVersion` được giữ ở một bản sửa đổi cũ hơn | `ProtocolVersion = "2026-07-28"` trên tùy chọn máy chủ và ứng dụng khách; `WithHttpTransport(o => o.Stateless = true)` | Ứng dụng khách không ghim phiên bản sẽ chuyển về bản cũ sau 5 giây `DiscoverProbeTimeout`, điều mà lần khởi động lạnh có thể bỏ lỡ | [bản phát hành v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` và `.client`, bao gồm máy chủ stateless cũ | `io.modelcontextprotocol.modern.server.McpServer` và `.modern.client.McpClient`; Spring AI `protocol=MODERN` | Stateless cũ không phải 2026-07-28; Spring AI vẫn dùng bản cũ nếu không thiết lập | [bản phát hành v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` với `ClientLifecycleMode::Discover` hoặc `Auto`; `with_legacy_session_mode(false)` | `serve()` vẫn chạy `initialize` | [bản phát hành rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go và Ruby không nằm trong lộ trình của khóa học này. Các
[ghi chú tham khảo về Go và Ruby](cards/reference-go-ruby.md) đề cập đến
`StreamableHTTPOptions.Stateless` và bus đăng ký của Ruby 1.13.0.

> [!NOTE]
> Các hàng về khác biệt được lấy từ ghi chú phát hành và mã nguồn của từng SDK. Bản
> ghi chép chung dưới đây được chạy bằng mọi ngôn ngữ vào ngày 2026-12-04. Mỗi thẻ
> cho biết tác giả đã chạy những đoạn mã nào khác trong thẻ.

### Kiểm tra mọi ngôn ngữ bằng cùng một bản ghi chép

Máy chủ core stateless của từng ngôn ngữ phát lại cùng một quy trình gồm chín bước
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) với
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py). Chạy từng quy trình từ
`03-GettingStarted/17-stateless-core/solution/<language>`:

| Ngôn ngữ | Thư mục | Biên dịch | Kiểm thử bản ghi chép | Chạy tại đây |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | Có: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` sau đó `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | Có, cần giải pháp tạm thời cho stdio (xem bên dưới) |
| C# | `dotnet` | `dotnet restore` sau đó `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | Có: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | Có: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | Có: `Ran 1 test`, `OK` |

Các lệnh sử dụng đường dẫn Windows. Trên macOS hoặc Linux, hãy dùng dấu gạch chéo xuôi.
CI mẫu chạy cùng một bản ghi chép cho cả năm ngôn ngữ.

Bản ghi chép phát hiện một sai khác của SDK. TypeScript SDK 2.4.0 `serveStdio`
ngừng kiểm tra phiên bản giao thức sau yêu cầu hiện đại đầu tiên, nên một
phiên bản không được hỗ trợ đã đến được máy chủ thay vì trả về `-32022`. Giải pháp TypeScript bổ sung bước kiểm tra có nhãn cho từng yêu cầu. Thẻ
TypeScript
[Thẻ TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
giải thích điều này.

Ma trận [ma trận khả năng](capability-matrix.md) liệt kê, cho từng tính năng và
ngôn ngữ, kiểm thử chứng minh tính năng đó, các trường hợp dự kiến không được hỗ trợ,
và lý do một ô được đánh dấu UNVERIFIED.

Quan sát từ xa [quan sát từ xa có ngày tháng](remote-observations/README.md) cho thấy
vì sao cần phân biệt điều này: vào ngày 5 tháng 12, Microsoft Learn từ chối
cơ chế khám phá hiện đại, trong khi một kết nối cũ được chọn riêng đã thương lượng 2025-06-18.
Các bản ghi không làm thay đổi mục tiêu tháng 7 của khóa học. Phòng thực hành thông thường vẫn hoạt động ngoại tuyến.

## Các cấp và công cụ trả lời những câu hỏi khác nhau

- **Các cấp SDK.** Trong [danh sách SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust và Ruby thuộc Cấp 1, còn Java thuộc Cấp 2. Cấp không đảm bảo
  hỗ trợ phần mở rộng: trang [các cấp SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  nêu rằng các phần mở rộng như Tasks "không bắt buộc đối với bất kỳ cấp nào."
- **Ba bước kiểm tra, ba câu hỏi.** Khôi phục gói trả lời câu hỏi "Các
  phiên bản đã ghim có phân giải được không?" Một lần kiểm tra thành công bằng [Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  trả lời câu hỏi "Máy chủ này có phản hồi với ứng dụng khách này không?" Một
  [tình huống tuân thủ](https://github.com/modelcontextprotocol/conformance)
  thành công trả lời câu hỏi "Máy chủ có hoạt động như tình huống đó mong đợi không?"
  Conformance v0.1.16 được phát hành vào ngày 2026-03-27, trước bản sửa đổi 2026-07-28,
  vì vậy hãy kiểm tra xem tình huống có bao quát bản sửa đổi bạn nhắm đến hay không. Không bước nào trong
  ba bước cho bạn biết kết nối cụ thể đã chạy bản sửa đổi nào. Bản ghi
  theo dõi sẽ cho biết điều đó.

## Chạy phòng thực hành

Từ [`solution/python`](solution/python/README.md), cài đặt SDK đã ghim phiên bản
rồi thử một đối tác hiện đại, sau đó thử một đối tác cũ:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

Đầu ra dự kiến:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

Lệnh thứ hai thoát với mã 1, có chủ ý. Phần
[giải pháp Python](solution/python/README.md) liệt kê các đối tác còn lại: một đối tác im lặng,
một đối tác gửi dữ liệu rác và một đối tác từ chối với lỗi quyền truy cập.

## Xác minh

Từ `solution/python`, chạy:

```powershell
python -W error -m unittest -v test_migration
```

Kỳ vọng `Ran 25 tests` và `OK`. Bộ kiểm thử không cần mạng, và các kiểm thử
chờ đối tác im lặng sẽ thành công sau thời gian chờ 0,5 giây thay vì ngủ. Bộ kiểm thử
cũng kiểm tra rằng:

- Các bản ghi theo dõi trước, sau và dự phòng đã lưu trong kho chứng minh 2025-11-25,
  2026-07-28 và một lần chuyển về bản cũ có chủ ý; bản ghi mới cũng khớp với chúng
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 từ chối một `x-mcp-header` chú thích `float` trên một
  tham số khi bạn đăng ký công cụ (`test_x_mcp_header_is_validated_at_registration`).
  Đặc tả [công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  chỉ cho phép chú thích trên các tham số kiểu số nguyên, chuỗi và boolean.

Tệp README của [README giải pháp Python](solution/python/README.md#verify) ánh xạ cả 25
kiểm thử với nội dung chúng chứng minh.

## Nguồn gốc tài liệu

- Đặc tả 2026-07-28:
  [khả năng tương thích ngược của stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [khả năng tương thích ngược của Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [vòng đời](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  và [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, và
  `src/mcp/server/mcpserver/tools/base.py`. Ghi chú phát hành
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  mô tả việc xác thực tại thời điểm đăng ký `x-mcp-header` xác thực (#3620).
- Các mã nguồn TypeScript, C#, Java, Rust, Go và Ruby được liệt kê trong từng
  [thẻ](#language-deltas).
- Các đối tác cố định trong `solution/python` chỉ dùng thư viện tiêu chuẩn để tạo byte trên đường truyền của
  chúng, vì vậy việc nâng cấp SDK không thể làm thay đổi dữ liệu chúng gửi.

Quay lại [lộ trình học của mô-đun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
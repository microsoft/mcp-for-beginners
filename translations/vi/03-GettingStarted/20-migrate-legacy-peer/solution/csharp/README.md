# Di chuyển peer tháng 11 bằng C# SDK

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy cùng các peer MCP cũ và mới đã được cố định như
[giải pháp Python](../python/README.md) với C chính thức# SDK,
`ModelContextProtocol` 2.4.1, rồi chứng minh qua dữ liệu trên dây phiên bản nào đã chạy. Đọc
tổng quan [bài học](../../README.md) và [thẻ# C](../../cards/csharp.md)
trước tiên.

Bài tự kiểm tra trả lời các câu hỏi tương tự cho C# như các bài kiểm tra Python trả lời
cho Python:

- Client có kết nối được với 2026-07-28 mà không cần `initialize` bắt tay không?
- Nó có quay về 2025-11-25 chỉ khi bạn cho phép không?
- Việc âm thầm hạ cấp có bị báo lỗi rõ ràng không?
- “không được hỗ trợ” và “thất bại” có được phân biệt không?

## Điều kiện tiên quyết

- **..NET SDK 10.0.404.** Dự án nhắm đến `net10.0`.
- **Python 3.10 trở lên** trên `PATH` máy của bạn `python`. CI sử dụng 3.13.17. Các peer
  chỉ dùng thư viện chuẩn Python, nên không cần cài đặt
  bằng pip. Để sử dụng trình thông dịch khác, hãy đặt `PYTHON` biến môi trường,
  ví dụ `$env:PYTHON = "py"`.

Gói NuGet duy nhất là `ModelContextProtocol` 2.4.1. Sau khi `dotnet restore`,
bài tự kiểm tra không cần mạng: mọi peer đều chạy trên máy của bạn, còn peer HTTP
lắng nghe trên `127.0.0.1`.

## Thư mục này có gì

| Tệp | Vai trò |
| --- | --- |
| `MigrationLab.csproj` | Ứng dụng console. Coi các cảnh báo là lỗi. |
| `Program.cs` | Điểm vào. Chạy bài tự kiểm tra. `--trace-dir <folder>` cũng ghi một dấu vết JSON Lines cho mỗi kịch bản. |
| `SelfTest.cs` | Bảy kiểm tra. In `PASS` hoặc `FAIL` cho từng kiểm tra và thoát với mã 1 nếu có bất kỳ kiểm tra nào thất bại. |
| `LabPolicy.cs` | Các quy tắc của phòng thử nghiệm áp dụng trên SDK: `ProveRevision`, bộ bảo vệ dấu vết, `RequireModern` và một `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`bộ kiểm tra `outputSchema` nhỏ. |
| `Wire.cs` | Các bộ ghi và trình khởi chạy peer. |

Các peer không được sao chép. Bài tự kiểm tra khởi chạy các peer đã cố định trong
[`../python`](../python/README.md) bằng `python`, để mọi ngôn ngữ giao tiếp với
cùng một dữ liệu byte:

| Peer | Được dùng làm |
| --- | --- |
| `auth_error_peer.py` | Peer hiện đại: máy chủ nghiêm ngặt 2026-07-28. Khi có `WEATHER_TOKEN=let-me-in`, `get_forecast` thì hoạt động. Nếu không có, lệnh gọi thất bại với `-32010`. `--guard-discover` cũng từ chối phép thăm dò. |
| `legacy_peer.py` | Máy chủ 2025-11-25 đã cố định. `--discover-error` chọn cách phản hồi `server/discover`. |
| `broken_peer.py` | Peer đã tắt, không bao giờ phản hồi (`--mode silent`) hoặc ghi dữ liệu không phải JSON (`--mode garbage`). |
| `http_peer.py` | Máy chủ Streamable HTTP 2025-11-25 đã cố định, phản hồi `server/discover` bằng 400, 401 hoặc 403. |

## Chạy

Từ thư mục gốc của kho lưu trữ:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Đầu ra dự kiến. Dòng đầu tiên hiển thị đường dẫn đầy đủ trên máy của bạn, còn thời gian
có thể khác nhau:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

Lần chạy mất khoảng 10 giây, chủ yếu do khởi động các tiến trình Python. Mọi thời gian chờ
đều có giới hạn: peer im lặng có thời gian chờ phép thăm dò 0,5 giây, peer đã tắt sẽ báo lỗi
trong vòng 6 giây, và mỗi kịch bản có thời hạn 30 giây.

Để lưu lại dấu vết trên dây, hãy truyền vào một thư mục:

```powershell
dotnet run --no-build -- --trace-dir traces
```

Mỗi tệp chứa một đối tượng JSON cho mỗi thông điệp, với `seq`, `dir`
(`client->server` hoặc `server->client`), trạng thái HTTP đối với các kịch bản HTTP,
và JSON-RPC `message`. Các dấu vết C# không được đưa vào kho lưu trữ, vì mỗi lần chạy
đều kiểm tra cùng một số dữ kiện. Xóa thư mục khi bạn dùng xong.

## Cách ghi lại dữ liệu trên dây

SDK không tự ghi nhật ký dữ liệu trên dây, vì vậy phòng thử nghiệm ghi lại dữ liệu bên dưới client:

- **stdio.** `RecordingClientTransport` bọc `StdioClientTransport`. Nó
  ghi lại mọi `JsonRpcMessage` thông điệp client gửi đi và mọi thông điệp SDK
  nhận được.
- **HTTP.** `RecordingHandler`, một `DelegatingHandler` trên `HttpClient` mà nó
  `HttpClientTransport` sử dụng, ghi lại nội dung từng phần thân yêu cầu và phần thân
  trạng thái phản hồi.

`ProveRevision` Sau đó chỉ dựa vào các thông điệp đó để xác định thời kỳ. Một
`initialize` thành công `server/discover`, tiếp theo chỉ có
các yêu cầu mang `io.modelcontextprotocol/protocolVersion` trong `_meta`,
chứng minh rằng đang dùng phiên bản hiện đại. Mọi trường hợp khác đều chưa được chứng minh.

Dấu vết hiện đại, đã rút gọn. Không có `initialize` được gửi đi, và mỗi yêu cầu
đều mang phiên bản:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

Dấu vết chuyển về phiên bản cũ khi dùng `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## Mỗi kiểm tra chứng minh điều gì

Các quy tắc trong **in đậm** trích dẫn đặc tả. Các hàng được đánh dấu *thực tiễn* là lựa chọn kỹ thuật của
phòng thử nghiệm này, không phải yêu cầu của đặc tả.

| Kiểm tra | Điều được chứng minh | Quy tắc |
| --- | --- | --- |
| 1. Peer hiện đại, không có `initialize` | Khi `ProtocolVersion` được giữ nguyên `null`, client thương lượng 2026-07-28 với `auth_error_peer.py`. Dữ liệu trên dây chính xác là `server/discover`, `tools/list`, `tools/call`. Mọi yêu cầu đều mang phiên bản trong `_meta`. `structuredContent` khớp với `outputSchema`, và `RequireModern` thành công. | Một client hỗ trợ cả hai thời kỳ **NÊN** thăm dò bằng `server/discover` trước mọi yêu cầu khác ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. Peer cũ chuyển về phiên bản cũ | `-32601`, `-32602`, và `-32000` khi thăm dò đều dẫn đến `initialize`. `NegotiatedProtocolVersion` vẫn hoạt động, `2025-11-25`, `get_forecast` cho biết đang dùng phiên bản cũ và `ProveRevision` ném ra `RequireModern` . Kết quả khám phá rỗng sẽ ném ra `SilentDowngradeException`và không gửi `{}` nào `JsonException` Việc chuyển về phiên bản cũ `initialize`. | KHÔNG ĐƯỢC **phụ thuộc vào một mã lỗi cụ thể** stdio ([3. Client ghim phiên bản từ chối hạ cấp](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| Khi có | , client ném ra `ProtocolVersion = "2026-07-28"`“does not support the requested protocol version '2026-07-28'” `McpException` (sau phép thăm dò và trước) . Dữ liệu trên dây chỉ chứa `initialize`, và trường hợp này chưa được chứng minh. `server/discover`Client chỉ hỗ trợ phiên bản hiện đại | NÊN **thăm dò trước để thất bại một cách xác định và “hiển thị cho người dùng lỗi có thể hành động”** versioning ([4. Peer im lặng và peer đã tắt đều có giới hạn thời gian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| Peer bỏ qua phép thăm dò sẽ nhận | sau `notifications/cancelled` phép thăm dò 0,5 giây `DiscoverProbeTimeout`, rồi `initialize`, và kết thúc ở 2025-11-25. Nếu ghim phiên bản, cùng peer đó sẽ thất bại với `McpException`. Peer đã tắt, dù im lặng hay ghi dữ liệu rác, sẽ thất bại với `TimeoutException` trong vòng 6 giây, và dấu vết của nó vẫn chưa được chứng minh. | Máy chủ cũ phản hồi bằng “các lỗi do triển khai định nghĩa, (thường là `-32601` hoặc `-32602`) hoặc hoàn toàn không phản hồi” ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). Giới hạn 6 giây là *thực tiễn*. |
| 5. Xác thực không quyết định thời kỳ | Qua HTTP, 401 và 403 khi thăm dò sẽ ném ra `HttpRequestException`, và chỉ có `server/discover` được gửi đi. Phản hồi 400 rỗng sẽ chuyển về 2025-11-25, còn client ghim phiên bản sẽ từ chối. Qua stdio, SDK phản hồi một `-32010` phép thăm dò bằng cách gửi `initialize`. `LabPolicy.ConnectAsync` chặn yêu cầu đó `initialize` trước khi yêu cầu được gửi đi, nhưng vẫn cho phép một peer `-32601` chuyển về phiên bản cũ. | Client hỗ trợ cả hai thời kỳ **CÓ THỂ** thử yêu cầu hiện đại trước, và khi gặp `400 Bad Request` thì **NÊN** kiểm tra phần thân ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 và 403 xuất phát từ [ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), chứ không phải phiên bản. Từ chối chuyển về phiên bản cũ sau `-32010` là *thực tiễn*: một chủ ý của phòng thử nghiệm, khác với cách diễn đạt theo đúng nghĩa đen của đặc tả. |
| 6. Không được hỗ trợ không đồng nghĩa với thất bại | Với peer cũ, `resources` không được hỗ trợ vì `ServerCapabilities.Resources` là `null`, và không có `resources/list` nào được gửi đi. `get_alerts` không được hỗ trợ vì `tools/list` không bao gồm nó, và không có `tools/call` nào được gửi đi. Một `get_forecast` lệnh gọi không có token sẽ thất bại với `-32010`, và client vẫn ở 2026-07-28 mà không có `initialize`. | *Thực tiễn.* Không được hỗ trợ nghĩa là chọn một hướng khác. Thất bại nghĩa là cần điều tra. |
| 7. Trường hợp âm tính của lược đồ đầu ra | Khi có `--bad-output`, cả hai peer đều trả về `"temperature_c": "warm"` và không có `conditions`. `CallToolAsync` trả về kết quả đó mà không gặp lỗi ở cả hai thời kỳ. `TryToolAsync` kiểm tra nó với `outputSchema` và báo cáo `failed`. | Máy chủ **PHẢI** trả về kết quả có cấu trúc phù hợp với lược đồ đầu ra, còn client **NÊN** xác thực chúng ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

Mỗi kiểm tra đều thất bại vì đúng lý do. Khi tắt kiểm tra quyền trong
`RefusePermissionDowngrade` và kiểm tra lược đồ, các kiểm tra 5 và 7
đều thất bại và lần chạy thoát với mã 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## SDK 2.4.1 hoạt động như thế nào

Các hành vi này được xác nhận qua những lần chạy ở trên và từ
[`McpClientImpl.cs` ở v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
Bài tự kiểm tra xác nhận từng hành vi, vì vậy nếu thay đổi SDK làm thay đổi chúng thì
lần chạy sẽ thất bại.

- **Mọi lỗi JSON-RPC khi thăm dò đều khiến client chuyển về phiên bản cũ,** ngoại trừ `-32020`, `-32021`,
  và `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  Trường hợp này bao gồm cả `-32010`. SDK không xem lỗi quyền là trường hợp đặc biệt,
  đó là lý do phòng thử nghiệm bọc `ConnectAsync`.
- **HTTP 400 và 404 khiến client chuyển về phiên bản cũ. Các trạng thái khác thì không**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 hoặc 403 được hiển thị thành `HttpRequestException`, vì vậy qua HTTP, SDK
  đã từ chối xem lỗi quyền là vấn đề về thời kỳ.
- **Hết thời gian chờ phép thăm dò khiến client chuyển về phiên bản cũ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  Client cũng gửi `notifications/cancelled` cho phép thăm dò.
- **Client ghim phiên bản vẫn thăm dò,** rồi ném lỗi `McpException` trước
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  Thông báo ghi rằng máy chủ “có vẻ yêu cầu bắt tay initialize”,
  ngay cả khi phép thăm dò bị từ chối với `-32010`. Hãy xem dấu vết để tìm
  nguyên nhân thực sự.
- **Kết quả khám phá rỗng không phải là tín hiệu chuyển về phiên bản cũ.** `{}` ném lỗi
  `JsonException` vì thiếu các thành viên `DiscoverResult` bắt buộc. Bảng stdio trong
  bài học xem “kết quả không phải là một `DiscoverResult`” là
  phiên bản cũ, và phòng thử nghiệm Python chuyển về phiên bản cũ. Client C# thay vào đó báo lỗi rõ ràng.
- **Máy khách không xác thực `structuredContent`.** `CallToolAsync`
  trả về nội dung làm hỏng `outputSchema` mà không báo lỗi. Hãy tự xác thực nội dung đó
  bạn, như `TryToolAsync` vẫn làm.
- **Trình đọc stdio loại bỏ các dòng không phải JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  Một peer ghi dữ liệu rác trông giống hệt một peer im lặng, và bộ ghi
  không thể thấy những dòng đó vì nó nằm phía trên trình phân tích cú pháp.

`SchemaCheck` trong `LabPolicy.cs` chỉ bao gồm các từ khóa được dùng trong lược đồ của phòng thí nghiệm:
`type`, `enum`, `required`, `properties`, `items`, và `false` lược đồ. Trong
môi trường production, hãy dùng trình xác thực JSON Schema 2020-12 đầy đủ.

## CHƯA ĐƯỢC XÁC MINH

Các trường hợp này chưa được kiểm thử, vì vậy README này không đưa ra khẳng định nào về chúng ngoài những gì
mã nguồn SDK cho biết:

- **`-32022` khi có phiên bản chung hoặc khi không có phiên bản chung.** Các peer được cố định
  chỉ hỗ trợ một phiên bản hiện đại, nên không thể kích hoạt đường dẫn
  thử lại của SDK
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` và `-32021` trên probe.** Không có peer được cố định nào gửi chúng. Mã nguồn
  ném lại cả hai lỗi mà không có phương án dự phòng
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, chuyển hướng và thời gian chờ HTTP.** `http_peer.py` chỉ
  trả về 400, 401 và 403.
- **Linux và macOS.** Bài tự kiểm tra chỉ chạy thành công trên Windows. CI chạy bài kiểm tra này trên
  `ubuntu-24.04`, điều chưa được quan sát trong dự án này.
- **Khởi động nguội.** Các peer phản hồi có thời gian chờ 10 giây
  `DiscoverProbeTimeout`, như [C# thẻ](../../cards/csharp.md) gợi ý.
  Bài tự kiểm tra chưa được đo lường trên một tác nhân dựng bản đang chịu tải.
- **OAuth và `subscriptions/listen`.** Phòng thí nghiệm không bao quát cả hai trường hợp.

Quay lại [tổng quan bài học](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
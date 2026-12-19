# C# thẻ hướng dẫn chuyển đổi

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng thẻ này để chuyển một C# peer MCP từ bản sửa đổi 2025-11-25 sang
2026-07-28 bằng SDK C chính thức# 2.4.1. Thẻ này bao gồm bản vá
2.4.0 lên 2.4.1, HTTP không trạng thái, client ưu tiên discovery, API không còn được khuyến nghị và vị trí của phần mở rộng
Tasks.

## Chọn thư viện

- **SDK chính thức.** Dùng C# SDK 2.4.1 trên .NET SDK 10.0.404 (runtime 10.0.15),
  nhắm mục tiêu `net10.0`. C# thuộc Tier 1 trong
  [danh sách SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: lưu trữ, chèn phụ thuộc và stdio.
  - `ModelContextProtocol.AspNetCore` 2.4.1: máy chủ Streamable HTTP
    (`WithHttpTransport` và `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 có trong cả hai gói.
- **Một gói, cả hai bản sửa đổi.** Khác với Java, không có gói "hiện đại" riêng.
  Bạn chọn bản sửa đổi bằng `ProtocolVersion` ở phía máy chủ và
  các tùy chọn client.

## Từ 2.4.0 lên 2.4.1

[Phiên bản 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
được phát hành ngày 2026-12-04. Đây là bản vá tuần tự hóa, không phải thay đổi giao thức. Phần
[so sánh](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
không đụng đến mã discovery hay thương lượng của client. Có ba thay đổi:

- **Nội dung có chú thích
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  Trong 2.4.0, nội dung có `annotations` và liên kết tài nguyên có `icons`
  không thể tuần tự hóa. Client nhận được `-32603` "Đã xảy ra lỗi." Bản 2.4.1
  khắc phục lỗi này.
- **Thuộc tính null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  Các tùy chọn bộ tuần tự hóa mặc định giờ đây ghi `null` các thuộc tính do người dùng định nghĩa,
  trong `structuredContent` và trong đối số công cụ mà client gửi. Các
  kiểu giao thức vẫn bỏ qua thành viên null. Máy chủ Tasks giờ luôn ghi `ttlMs`
  (`null` có nghĩa là không giới hạn), và client Tasks 2.4.0 không thể đọc
  `"ttlMs": null`. Hãy nâng cấp client Tasks trước, hoặc đặt giới hạn hữu hạn cho kho lưu trữ
  `DefaultTimeToLive`.
- **Phương tiện lấy mẫu
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  Dữ liệu hình ảnh và âm thanh lấy mẫu không còn bị mã hóa base64 hai lần.

Không thay đổi nào trong số này ảnh hưởng đến các lệnh gọi mà bài học minh họa. Mọi ví dụ C# mẫu
được xây dựng bằng `0 Warning(s)` và `0 Error(s)` đều vượt qua bộ kiểm thử trên cả hai
phiên bản. Các kiểm tra hợp đồng trong
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) chứng minh hai bản
sửa lỗi. Trên 2.4.0, chúng thất bại vì đúng nguyên nhân:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## Máy chủ: HTTP không trạng thái là mặc định

`HttpServerTransportOptions.SessionMode` mặc định là
`HttpServerSessionMode.Stateless` kể từ 2026-07-28 (SEP-2567). `Stateless` là
một thuộc tính tiện ích dựa trên `SessionMode`: `Stateless = true` chọn
`HttpServerSessionMode.Stateless`. Các ví dụ trong bài học đặt giá trị này một cách tường minh để
thể hiện rõ ý định:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | yêu cầu 2026-07-28 | `initialize` client |
| --- | --- | --- |
| `Stateless` (mặc định) | Phục vụ theo từng yêu cầu. Không có `Mcp-Session-Id`; GET, DELETE và `/sse` đều bị tắt. | Không có phiên; mỗi yêu cầu hoạt động độc lập. |
| `Stateful` | Bị từ chối với `-32022`, vì vậy client hỗ trợ cả hai đường dẫn sẽ hạ cấp. | Tạo một phiên. |
| `StatefulForInitializeClients` | Phục vụ theo từng yêu cầu trên cùng endpoint. | Tạo một phiên. Dùng cách này để chuyển đổi client dần dần. |

Chế độ không trạng thái không thể gửi yêu cầu từ máy chủ đến client. Thay vào đó, hãy dùng các yêu cầu
nhiều lượt (`input_required`) ; xem
[bài học 18](../../18-multi-round-trip/README.md). Các tùy chọn chỉ có
ý nghĩa khi có phiên, chẳng hạn như `IdleTimeout`, `MaxIdleSessionCount`và
`EventStreamStore`, đã lỗi thời trong `MCP9006`.

`McpServerOptions.ProtocolVersion` quyết định những gì máy chủ chấp nhận:

- `null`: cả năm bản sửa đổi. `initialize` client nhận được phiên bản mà chúng yêu cầu
  , nếu không thì `2025-11-25`. Client discovery nhận được `2026-07-28`.
- `"2026-07-28"`: máy chủ từ chối `initialize`.
- Giá trị cũ hơn: máy chủ từ chối siêu dữ liệu theo từng yêu cầu của 2026-07-28.

## Client: discovery trước, dự phòng sau

`McpClientOptions.ProtocolVersion` kiểm soát quá trình thương lượng:

- **`null` (mặc định).** Client ưu tiên 2026-07-28 và thăm dò bằng
  `server/discover`. Nếu thăm dò gặp lỗi hoặc hết thời gian chờ, client quay về
  `initialize` bắt tay và hạ cấp xuống phiên bản mà máy chủ cung cấp.
- **`"2026-07-28"`.** Đây vừa là phiên bản được yêu cầu, vừa là phiên bản tối thiểu.
  Client không bao giờ hạ cấp; thay vào đó, nó ném `McpException` . Mỗi
  yêu cầu đều mang theo `io.modelcontextprotocol/protocolVersion` trong `_meta`.
- **Phiên bản cũ hơn, chẳng hạn `"2025-11-25"`.** Client bỏ qua bước thăm dò
  và sử dụng `initialize`.

Bước thăm dò chờ `DiscoverProbeTimeout`, mặc định là 5 giây. Một tiến trình con stdio khởi động lạnh, chẳng hạn
đang `dotnet` tải DLL trên máy tác vụ build bận rộn, có thể không kịp
thời gian này. Khi đó, client được ghim phiên bản sẽ ném lỗi "Máy chủ không hỗ trợ phiên bản giao thức được yêu cầu
'2026-07-28'", còn client không được ghim sẽ âm thầm quay về
`initialize`. Hãy tăng thời gian chờ cho các peer khởi động lạnh:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

Điều này xảy ra khi xác thực 2.4.1. Khi nhiều bộ kiểm thử chạy cùng lúc,
các kiểm thử client SDK stdio trong bài học 17 và 18 gặp lỗi đó. Chạy
riêng, cả hai bộ kiểm thử đều vượt qua hai lần.

## API không còn được khuyến nghị sẽ cảnh báo lúc biên dịch

Roots, sampling và logging dùng chung `MCP9005`chẩn đoán. Mỗi thông báo có nội dung
"Tính năng *này* không còn được khuyến nghị kể từ phiên bản đặc tả 2026-07-28
và có thể bị xóa trong phiên bản tương lai. Xem SEP-2577 để biết thêm thông tin."
Các thành viên bị ảnh hưởng:

- Roots: `McpClientHandlers.RootsHandler` và `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, cả hai `McpServer.SampleAsync`
  overload, `McpServer.AsSamplingChatClient`, và
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

Hãy xem mỗi cảnh báo là một nhiệm vụ chuyển đổi. Chuyển các yêu cầu từ máy chủ đến client sang
các yêu cầu nhiều lượt thay vì bỏ qua cảnh báo. Nếu bắt buộc phải
giữ lại một lệnh gọi cho peer cũ, chỉ tắt cảnh báo `MCP9005` quanh riêng lệnh gọi đó. Các
API lỗi thời khác cần tìm: `MCP9004` (SSE cũ), `MCP9006` (chỉ dành cho phiên
các tùy chọn HTTP), và `MCP9007` (`AuthorizationRedirectDelegate`; hãy dùng
`AuthorizationCallbackHandler`). Xem
[danh sách chẩn đoán](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
Các ví dụ C# trong kho lưu trữ này được build mà không có cảnh báo, nên không ví dụ nào
gọi các API này.

## Tasks là một gói riêng

Phần mở rộng Tasks được phát hành dưới dạng
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
Gói này chỉ phụ thuộc vào đúng `ModelContextProtocol [2.4.1]`, vì vậy hãy nâng cấp cả hai
cùng lúc. Gói không được đánh dấu là thử nghiệm.

- Máy chủ: `WithTasks(store)` công bố `io.modelcontextprotocol/tasks` và
  phục vụ `tasks/get`, `tasks/update`, đồng thời `tasks/cancel`.
- Client: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, và
  `CallToolWithPollingAsync`.

Có hai thiếu sót bạn cần tự xử lý:

- `InMemoryMcpTaskStore` không liên kết một tác vụ với bên gọi tác vụ đó.
- Trình `tasks/cancel` xử lý xác nhận yêu cầu ngay cả khi kho lưu trữ
  từ chối yêu cầu. Để từ chối hủy, kho lưu trữ phải ném lỗi.

Ví dụ [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
cho thấy cách bật tính năng, thăm dò, hủy và dùng kho lưu trữ liên kết từng tác vụ với bên gọi.

## Chạy thử

Dùng .NET SDK 10.0.404 và Python 3.13.17. Các bài kiểm thử Python chỉ dùng
thư viện chuẩn. Mỗi khối bắt đầu từ thư mục gốc của kho lưu trữ.

Lõi không trạng thái
([bài học 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

Nhiều lượt
([bài học 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Các kiểm thử smoke của Module 03 và kiểm tra hợp đồng SDK: build bảy dự án được liệt kê
trong [hướng dẫn kiểm thử .NET](../../tests/dotnet/README.md), sau đó chạy:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

Kết quả dự kiến trên 2.4.1:

- **Build thành công:** `0 Warning(s)` và `0 Error(s)` cho từng dự án.
- **Kiểm thử giao thức bài học 17:** `Ran 5 tests` và `OK`.
- **kiểm thử bản ghi bài học 17:** `Ran 1 test` đều vượt qua `OK`. Kiểm thử phát lại cả
  chín bước của bản ghi truyền tải dùng chung, từ
  `first-request-without-discovery` đến `missing-envelope`.
- **Kiểm thử giao thức bài học 18:** `Ran 5 tests` và `OK`.
- **Các kiểm thử smoke:** ba `PASS contract` dòng (ghim phiên bản giao thức, đầu ra có cấu trúc nullable
  và nội dung có chú thích), sau đó
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** năm `PASS` kiểm tra, rồi
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

Các kiểm tra này bao quát discovery, phần bao theo từng yêu cầu và lỗi phiên bản,
gợi ý bộ nhớ đệm, handle gắn với bên gọi, yêu cầu nhiều lượt và phần mở rộng
Tasks. Chúng không bao quát `subscriptions/listen` hay ủy quyền.

## Chạy bài thực hành với peer cũ

Bài [C# tự kiểm tra chuyển đổi](../solution/csharp/README.md) điều khiển các
peer Python trong [`solution/python`](../solution/python/README.md) bằng SDK
2.4.1. Bài này ghi lại dữ liệu truyền tải và chứng minh phiên bản nào đã chạy. Bạn cần Python
3.10 trở lên trên `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

Kết quả dự kiến là bảy `PASS` kiểm tra, sau đó
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

Lần chạy xác nhận hành vi client được mô tả ở trên, đồng thời cho thấy các chi tiết khác mà
thẻ này chưa đề cập:

- **Mọi lỗi JSON-RPC trong bước thăm dò đều dẫn đến hạ cấp,** bao gồm cả `-32601`,
  `-32602`, `-32000`và lỗi quyền `-32010`. Qua stdio, client
  không được ghim phiên bản gửi `initialize` sau một `-32010`. Bộ
  `ConnectAsync` bao của bài thực hành chặn bước đó `initialize` trước khi nó được gửi qua đường truyền.
- **HTTP 401 và 403 không dẫn đến hạ cấp.** Chúng được trả về dưới dạng
  `HttpRequestException`, và chỉ `server/discover` được gửi đi. Một phản hồi
  HTTP 400 rỗng sẽ dẫn đến hạ cấp.
- **Hết thời gian chờ thăm dò sẽ gửi `notifications/cancelled`,** rồi `initialize`.
- **Client được ghim phiên bản vẫn thăm dò,** rồi ném lỗi `McpException` trước khi
  `initialize`. Sau một `-32010`, thông báo vẫn nói máy chủ "có vẻ
  yêu cầu bắt tay initialize", vì vậy hãy đọc trace để biết nguyên nhân thực sự.
- **Kết quả `{}` discovery rỗng sẽ ném lỗi `JsonException`** thay vì hạ
  cấp.
- **Client không xác thực `structuredContent` dựa trên `outputSchema`.**
  Hãy tự xác thực.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
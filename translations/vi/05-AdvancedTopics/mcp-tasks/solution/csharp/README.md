# Tác vụ trong C# (.NET)

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Biến thể này sử dụng
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
gói chính thức thay vì tự viết phần mở rộng. Trước tiên, hãy đọc
[tổng quan bài học](../../README.md) trước. Phần [giải pháp Python](../python/README.md)
là bài thực hành đầy đủ. Ví dụ này nhỏ hơn. Nó trình bày cách bật tùy chọn,
handle tác vụ, thăm dò trạng thái, hủy và cách liên kết từng tác vụ với bên gọi đã
tạo tác vụ đó.

## Điều kiện tiên quyết

| Công cụ hoặc gói | Phiên bản |
| --- | --- |
| .NET SDK | 10.0.404 (mục tiêu `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks là một phần mở rộng nên được phát hành trong gói riêng. Gói lõi
`ModelContextProtocol` không bao gồm nó.

## Tệp

| Tệp | Chức năng |
| --- | --- |
| `TasksReport.csproj` | Dự án và các phiên bản gói được ghim. |
| `ReportTools.cs` | Công cụ `generate_report` chạy chậm. Nó không biết về tasks. |
| `OwnedTaskStore.cs` | Một `IMcpTaskStore` trình bao bọc liên kết từng tác vụ với bên gọi đã tạo tác vụ đó. |
| `Program.cs` | Máy chủ stdio. `AddReportServer` đăng ký công cụ và gọi `WithTasks(store)`. |
| `SelfTest.cs` | Năm kiểm tra chấp nhận đối với SDK thực, được chạy bằng `--self-test`. |

## Chạy bài tự kiểm tra

Trong thư mục này:

```powershell
dotnet run -- --self-test
```

Mã thoát là `0` chỉ khi mọi kiểm tra đều đạt. Kết quả dự kiến như sau. ID tác vụ
sẽ khác nhau mỗi lần chạy.

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

Bốn kiểm tra đầu tiên kết nối hai bên gọi, Alice và Bob, qua các luồng
trong bộ nhớ. Mỗi bên gọi có một phiên bản máy chủ riêng, nhưng cả hai dùng chung một kho lưu trữ tác vụ,
giống như hai người dùng đã đăng nhập vào cùng một triển khai. Kiểm tra cuối cùng khởi chạy chương trình này
dưới dạng máy chủ stdio trong một tiến trình con.

Mỗi máy khách ghim `McpClientOptions.ProtocolVersion` thành `2026-07-28`, vì vậy một
máy chủ chỉ hỗ trợ phiên bản cũ hơn sẽ khiến lần chạy thất bại. Nó không
chuyển về phiên bản cũ hơn.

## Chạy máy chủ

Nếu không có `--self-test`, chương trình là một máy chủ MCP stdio. Trỏ một máy chủ MCP
đến chương trình:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

Nhật ký được ghi vào stderr vì stdout dùng để truyền các thông điệp JSON-RPC.

## Cách hoạt động

Máy chủ chỉ cần bật tùy chọn một lần:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` thông báo `io.modelcontextprotocol/tasks` phần mở rộng và
phục vụ `tasks/get`, `tasks/update`, và `tasks/cancel`. Theo mặc định, mọi công cụ
đều có thể chạy dưới dạng tác vụ. Một lệnh gọi chỉ trở thành tác vụ khi yêu cầu bật tùy chọn này:

- `CallToolAsync` không bật tùy chọn, vì vậy kết quả được trả về trực tiếp cùng với
  `resultType: "complete"`.
- `CallToolAsTaskAsync` thêm phần mở rộng vào yêu cầu. Máy chủ trả về
  một `CreateTaskResult` cùng với `resultType: "task"`, một ID tác vụ và khoảng thời gian chờ trước khi thăm dò
  sau đó chạy công cụ ở chế độ nền.
- `GetTaskAsync(taskId)` trả về `working` cho đến khi tác vụ đạt trạng thái
  `completed`, `failed`, hoặc `cancelled`. Hãy chờ `PollIntervalMs` giữa các lần gọi.
- `CancelTaskAsync(taskId)` chỉ cho biết rằng bạn muốn dừng tác vụ. Tiếp tục
  thăm dò để xem trạng thái cuối cùng. Tác vụ đã hoàn tất vẫn giữ nguyên
  trạng thái.

## Liên kết tác vụ với bên gọi

`InMemoryMcpTaskStore` không theo dõi ai đã tạo tác vụ. Tự nó, bất kỳ
máy khách nào biết được ID tác vụ đều có thể đọc hoặc hủy tác vụ đó. `OwnedTaskStore`
bọc kho lưu trữ dùng chung một lần cho mỗi bên gọi:

- `CreateTaskAsync` ghi lại bên gọi làm chủ sở hữu.
- `GetTaskAsync` trả về `null` đối với tác vụ của bên gọi khác. Sau đó, SDK
  trả lời `-32602 Unknown task`, cùng lỗi như khi không tìm thấy ID, nên
  không ai có thể dò tìm ID tác vụ của bên gọi khác.
- `SetCancelledAsync` và `ResolveInputRequestsAsync` ném cùng lỗi đó
  đối với tác vụ của bên gọi khác.

Việc từ chối hủy phải **ném ra**. Trong SDK 2.4.1, trình `tasks/cancel` xử lý
bỏ qua `bool` mà `SetCancelledAsync` trả về. Sau đó, trình xử lý hủy
công việc đang chạy nếu công việc đó nằm trên cùng phiên bản máy chủ, và luôn
xác nhận. Kiểm tra `different caller denied` thất bại nếu kho lưu trữ bỏ qua
bên gọi hoặc trả về `false` thay vì ném lỗi.

## Hạn chế

- **Kho lưu trữ trong bộ nhớ.** Các tác vụ không tồn tại sau khi khởi động lại. Phần
  [giải pháp Python](../python/README.md) giới thiệu kho lưu trữ SQLite bền vững có thể
  tiếp tục một tác vụ từ tiến trình mới.
- **Danh tính bên gọi là một chuỗi cố định.** stdio chỉ có một người dùng cục bộ, vì vậy
  máy chủ sử dụng `local:stdio`. Qua HTTP, hãy xác định bên gọi từ
  danh tính đã xác thực. Việc liên kết HTTP đó **CHƯA ĐƯỢC XÁC MINH**: mẫu này
  không triển khai cũng như kiểm tra việc đó.
- **Nâng cấp đồng thời cả hai gói.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 phụ thuộc chính xác vào `ModelContextProtocol` 2.4.1 (`[2.4.1]`), vì vậy hãy ghim
  cả hai vào cùng một phiên bản. Hãy đọc
  [ghi chú phát hành](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  trước khi nâng cấp.
- **Nâng cấp máy khách trước.** Bắt đầu từ phiên bản 2.4.1, kết quả Tasks luôn bao gồm
  `ttlMs`, và thời hạn không giới hạn được gửi dưới dạng `"ttlMs": null`. Máy khách Tasks
  trên phiên bản 2.4.0 không thể đọc giá trị đó `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  Máy chủ này đặt `DefaultTimeToLive` thành 15 phút, vì vậy nó gửi một con số.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
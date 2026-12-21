# .NET mẫu: tác nhân được lưu trữ với Foundry Toolbox

**Tùy chọn – cần có đám mây.** Mẫu này thuộc về
[bài học 5.18](../README.md), nằm ngoài lộ trình miễn phí dành cho người mới bắt đầu.

> [!WARNING]
> **Yêu cầu Azure (các tài nguyên trả phí).** Bạn cần có gói đăng ký Azure, một
> dự án Microsoft Foundry có hộp công cụ và một mô hình đã triển khai. Những
> tài nguyên này có thể phát sinh chi phí trong thời gian tồn tại. Hãy làm theo
> [Dọn dẹp](#clean-up) khi hoàn tất.

<!-- Separate callouts. -->

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lưu ý về điểm cuối được lưu trữ:** Mục tiêu đó áp dụng cho mã
và công cụ cục bộ của khóa học này, chứ không áp dụng cho điểm cuối Foundry Toolbox được lưu trữ. Mẫu này không
xác nhận điểm cuối đó sử dụng phiên bản MCP nào. Hãy đọc lưu ý trong
[bài học 5.18](../README.md) trước khi dựa vào bất kỳ `2026-07-28` hành vi nào, và
theo dõi tiến độ trong [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nội dung ở đây

| Dự án | Mục đích |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Tác nhân được lưu trữ trên `http://localhost:8088`. Lấy các công cụ từ một hộp công cụ có `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Gửi câu hỏi đến tác nhân và hỏi bạn trước khi chạy bất kỳ công cụ nào cần được phê duyệt. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Kiểm tra phê duyệt. Không có phụ thuộc gói, nên dễ kiểm thử. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Kiểm thử nhanh ngoại tuyến cho phần kiểm tra phê duyệt. Không cần Azure. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Mẫu cho các thiết lập của bạn. Sao chép nó vào `.env`; không bao giờ commit `.env`. |

`HostedAgent` sử dụng `Microsoft.Agents.AI.Foundry` và
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, là các
gói tiền phát hành.

## Điều kiện tiên quyết

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Một gói đăng ký Azure, một dự án Foundry, một mô hình trò chuyện đã triển khai và một
  hộp công cụ. Để minh họa phê duyệt, hãy đánh dấu một công cụ trong hộp công cụ là
  `require_approval=always`. Xem
  [Lấy điểm cuối hộp công cụ](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure [CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  đã đăng nhập bằng `az login`, có quyền truy cập vào dự án.

## Thiết lập

Chạy các lệnh này từ `dotnet` thư mục này:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Chỉnh sửa `.env` và thiết lập:

- `FOUNDRY_PROJECT_ENDPOINT`: điểm cuối dự án của bạn,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: tên triển khai mô hình của bạn.
- `TOOLBOX_NAME`: tên hộp công cụ của bạn.

Tác nhân sẽ dừng và báo lỗi nếu thiếu bất kỳ mục nào trong số này. `AddFoundryToolboxes`
kết nối với điểm cuối dành cho người dùng của hộp công cụ, vì vậy mẫu này luôn sử dụng phiên bản mặc định của
hộp công cụ. Để dùng phiên bản mới, hãy nâng cấp nó; xem
[Ghim phiên bản hộp công cụ](../README.md#pin-a-toolbox-version).

## Chạy các bài kiểm thử ngoại tuyến

```bash
dotnet run --project tests
```

Lần chạy sẽ in `PASS` cho mỗi lần kiểm tra và thoát với mã khác 0 nếu có bất kỳ
lần kiểm tra nào thất bại.

## Chạy tác nhân và ứng dụng gọi

1. Khởi động tác nhân được lưu trữ trong một cửa sổ dòng lệnh:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Trong cửa sổ dòng lệnh thứ hai, đặt câu hỏi cần dùng công cụ yêu cầu bạn phê duyệt:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Khi tác nhân muốn dùng một công cụ cần được phê duyệt, ứng dụng gọi sẽ hiển thị
   tên và các đối số của công cụ, rồi hỏi `Approve this MCP tool call? (y/N):`. Nhập `n`
   ((hoặc nhấn Enter)) và xác nhận công cụ không chạy. Chạy ứng dụng gọi
   lại rồi nhập `y` để cho phép công cụ chạy.

Nếu bạn chuyển hướng dữ liệu đầu vào vào ứng dụng gọi, ứng dụng sẽ từ chối mọi yêu cầu phê duyệt
mà không hỏi. Ứng dụng gọi không bao giờ gửi `"store": false`, vì máy chủ cần có
trạng thái đã lưu để đối chiếu câu trả lời của bạn với yêu cầu của nó. Xem
[Phê duyệt là việc của mã bạn](../README.md#approval-is-your-codes-job).

## Dọn dẹp

1. Dừng tác nhân bằng Ctrl+C rồi xóa `.env`.
2. Xóa hộp công cụ và mọi tài nguyên khác mà bạn đã tạo. Làm theo
   [Dọn dẹp khi hoàn tất](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
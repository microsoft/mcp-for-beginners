# Chính sách gateway bằng TypeScript

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bản chuyển thể này của [bộ fixture Python](../python/README.md) sử dụng bộ mô-đun
SDK TypeScript 2.4.0 (`@modelcontextprotocol/client` và
`@modelcontextprotocol/server`). Chỉ có các bài kiểm thử, không có hướng dẫn từng bước
Hãy đọc [tổng quan bài học](../../README.md) trước.

## Điều kiện tiên quyết và thiết lập

Sử dụng Node.js 26.14.0. Trong thư mục này:

```powershell
npm ci
```

`npm ci` cài đặt các phiên bản chính xác trong `package-lock.json`. Các gói SDK
được ghim ở phiên bản 2.4.0. Phòng thực hành cũng sử dụng `jose` để ký và xác minh token của phòng thực hành
và `zod` cho lược đồ đầu vào của công cụ.

## Xác minh

```powershell
npm test
npm run build
```

Dự kiến có 27 bài kiểm thử đạt: phần tóm tắt hiển thị `tests 27`, `pass 27`, và
`fail 0`. `npm run build`
kiểm tra kiểu các mã nguồn và bài kiểm thử ở chế độ nghiêm ngặt, đồng thời ghi `dist/`.

Các bài kiểm thử chạy ngoại tuyến. Chỉ gateway lắng nghe trên một cổng loopback do
hệ điều hành chọn. Gateway gọi máy chủ MCP và phần giả lập nhà cung cấp
ngay trong tiến trình, vì vậy cổng này không có máy chủ hoặc bộ lắng nghe nhà cung cấp riêng.

| Nhóm kiểm thử | Tiêu chí |
| --- | --- |
| "các tiêu đề định tuyến phải khớp với phần thân" | `Mcp-Method`, `Mcp-Name`, và phiên bản giao thức phải khớp với phần thân; `tools/list` không có `Mcp-Name` đạt. |
| "Mcp-Param-Region phản ánh đối số vùng được chú thích" | Máy khách SDK phản ánh `Region`; các chú thích không hợp lệ và phần thân của tiêu đề/không khớp sẽ bị từ chối. |
| "ủy quyền lấy từ token, không bao giờ từ tiêu đề" | Các lỗi về bên phát hành, đối tượng nhận và thời hạn hết hiệu lực (401) được phân biệt với các lỗi về phạm vi quyền (403); danh tính chỉ lấy từ token. |
| "ủy quyền nâng cấp" | Thử thách, chấp thuận, hợp các phạm vi quyền, một lần thử lại, từ chối, số lần thử lại giới hạn và RFC 9207 `iss`. |
| "ngữ cảnh theo dõi W3C đi qua chặng MCP" | Cùng ID dấu vết, ID span mới, được giữ lại `tracestate`, và baggage nhạy cảm bị loại bỏ. |
| "phản hồi bị mất được thử lại mà không gây tác dụng phụ lần hai" | ID yêu cầu mới cùng khóa thao tác cũ chỉ tạo một lượt đặt chỗ. |

Bảng [Xác minh hành vi](../../README.md#verify-the-behavior) của bài học
ánh xạ từng tên bài kiểm thử với tiêu chí tương ứng.

## Tệp

| Tệp | Nội dung |
| --- | --- |
| `src/gateway.ts` | Gateway chính sách, `startStack()`và lỗi phản hồi bị mất. |
| `src/mcpParams.ts` | `x-mcp-header` quét, `Mcp-Param-*` mã hóa và xác thực tiêu đề/với phần thân. |
| `src/server.ts` | `McpServer` cùng `get_forecast` và `book_slot`, tính bất biến `BookingStore`, và `ProviderStub`. |
| `src/client.ts` | `HostClient`: phản ánh tiêu đề, nâng cấp có giới hạn, ngữ cảnh theo dõi và thử lại an toàn. |
| `src/tokens.ts` | Bộ phát hành của phòng thực hành: token HS256, phân cấp phạm vi quyền, chấp thuận và trao đổi mã với `iss`. |
| `src/tracing.ts` | W3C `traceparent` phân tích, lọc baggage và nhật ký span trong bộ nhớ. |
| `test/gateway.test.ts` | 27 `node:test` các bài kiểm thử được chạy bằng `tsx`. |

## Khác biệt so với bộ fixture Python

- SDK TypeScript 2.4.0 ghi cảnh báo khi một `x-mcp-header`
  chú thích không hợp lệ nhưng vẫn đăng ký công cụ. Python phát sinh `InvalidSignature`.
  Vì vậy `src/mcpParams.ts` tự quét các chú thích, còn gateway sử dụng kết quả
  quét đó.
- SDK giữ kín các bước kiểm tra tiêu đề định tuyến bên trong, vì vậy `src/gateway.ts` tự kiểm tra
  `Mcp-Method`, `Mcp-Name`, cũng như chính phiên bản giao thức.
- Chỉ các bài kiểm thử Python mới bao quát bước kiểm tra `resources/read` URI, `Origin`
  cũng như việc từ chối phương thức GET và minh họa đặt chỗ trùng bằng khóa mới. Bộ
  gateway TypeScript cũng từ chối `Origin` các tiêu đề và yêu cầu không phải POST, nhưng
  không có bài kiểm thử TypeScript nào kiểm tra các trường hợp đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
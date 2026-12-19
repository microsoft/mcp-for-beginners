# Máy chủ Rust Streamable HTTP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ máy tính Rust cục bộ qua Streamable HTTP.

## Bạn sẽ học được gì

Cung cấp và kiểm thử công cụ cộng qua HTTP.

## Điều kiện tiên quyết

Sử dụng SDK Rust chính thức `rmcp` 3.12.1 và Node.js cho Inspector.
Sử dụng Rust 1.100.1 (phiên bản 2024).
Chạy các lệnh bên dưới từ thư mục này.
Xem lại [bài học Streamable HTTP](../../../README.md).

## -1- Cài đặt các phần phụ thuộc và xây dựng dự án

```bash
cargo build --locked
```

## -2- Chạy ví dụ

```bash
cargo run --locked
```

Máy chủ lắng nghe tại `http://127.0.0.1:8000` và cung cấp MCP qua Streamable HTTP
tại `/mcp`. Chuẩn bị CLI Inspector 2.18.0 được xây dựng từ mã nguồn như mô tả trong hướng dẫn máy chủ đầu tiên
[hướng dẫn máy chủ đầu tiên](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
sau đó kiểm thử ở chế độ giao thức hiện đại:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Lệnh gọi công cụ trả về văn bản `6` với `isError: false`. Trong PowerShell, hãy dùng
`$env:INSPECTOR_CLI` thay cho `"$INSPECTOR_CLI"` và thay mỗi dấu
`\` ở cuối bằng dấu huyền.

Đây là ví dụ học tập cục bộ, không xác thực, không phải bản triển khai dành cho môi trường sản xuất.
Máy chủ chỉ liên kết với giao diện loopback và kiểm tra tiêu đề `Host` . Các yêu cầu từ trình duyệt có tiêu đề
`Origin` sẽ bị từ chối; các ứng dụng dòng lệnh không có `Origin` được phép.

Mỗi yêu cầu mang ngữ cảnh giao thức riêng trong `_meta` và tiêu đề tiêu chuẩn
`Mcp-Method` header (`Mcp-Name` cho các lệnh gọi công cụ). Máy chủ sử dụng phản hồi
không trạng thái, không có bắt tay khởi tạo, ID phiên hoặc luồng sự kiện GET.

## -3- Kiểm thử ví dụ

```bash
cargo test --locked
```

Các bài kiểm thử liên kết với một cổng loopback chưa được sử dụng và kiểm tra khả năng khám phá, liệt kê và phép cộng
bằng ứng dụng khách Rust chính thức và các yêu cầu HTTP thô. Chúng kiểm tra kiểu kết quả,
gợi ý bộ nhớ đệm của danh sách, các phiên bản không được hỗ trợ, nguồn gốc và máy chủ của trình duyệt bị từ chối,
cũng như việc không có ID phiên và điểm cuối GET.

## Bạn đã học được gì

Cung cấp công cụ máy tính qua Streamable HTTP không trạng thái với ngữ cảnh riêng cho từng yêu cầu.

## Khắc phục sự cố

Nếu Inspector không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên cổng 8000 không và
có tiến trình nào khác đang sử dụng cổng này không.

## Kiểm tra mức độ hiểu bài

Máy chủ loopback có phải là bản triển khai dành cho môi trường sản xuất không? Không. Máy chủ không xác thực
các ứng dụng gọi và được thiết kế để phục vụ việc học tập cục bộ.

## Tóm tắt

Máy chủ cung cấp công cụ cộng cục bộ, không xác thực qua HTTP.

## Tiếp theo

Tiếp tục với [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Ứng dụng Rust client Streamable HTTP

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một Rust client kết nối với máy chủ máy tính cục bộ riêng.

## Bạn sẽ học được

Khám phá và gọi một công cụ MCP qua Streamable HTTP.

## Điều kiện tiên quyết

Sử dụng SDK Rust chính thức `rmcp` phiên bản 3.12.1 và bản sao đầy đủ của kho lưu trữ có chứa
máy chủ ngang cấp.
Sử dụng Rust 1.100.1 (phiên bản 2024).
Xem lại [bài học Streamable HTTP](../../../README.md).

## -1- Chạy máy chủ Streamable HTTP

Từ thư mục client này, mở terminal và chạy:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Giữ terminal của máy chủ luôn mở. Mở một terminal khác trong thư mục client này
để thực hiện các bước tiếp theo.

## -2- Cài đặt các phần phụ thuộc và build dự án

```bash
cargo build --locked
```

## -3- Chạy ví dụ

```bash
cargo run --locked
```

Client liệt kê `add` công cụ và báo cáo `Result: 5`. Các chi tiết khám phá khác
tùy thuộc vào máy chủ.

Endpoint mặc định là `http://127.0.0.1:8000/mcp`. Để chọn một máy chủ cục bộ khác
hãy truyền URL của máy chủ: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Client chủ động chọn chế độ khám phá. SDK gửi phiên bản giao thức
và khả năng của client trong mọi yêu cầu `_meta`, cùng với tiêu đề chuẩn
`Mcp-Method` và `Mcp-Name` tiêu đề. Không sử dụng bắt tay khởi tạo hoặc session ID
.

## -4- Kiểm thử ví dụ

```bash
cargo test --locked
```

Bài kiểm thử chạy client này với một fixture loopback và kiểm tra metadata
và tiêu đề thực tế của yêu cầu, quá trình khám phá, liệt kê và phép cộng.

## Những gì bạn đã học

Khám phá và gọi công cụ qua Streamable HTTP không trạng thái.

## Khắc phục sự cố

Nếu client không thể kết nối, hãy kiểm tra máy chủ ngang cấp đang chạy trên
URL được cung cấp cho client và cổng không bị tiến trình khác chiếm dụng.

## Kiểm tra mức độ hiểu bài

HTTP client có khởi chạy máy chủ không? Không. Hãy khởi chạy máy chủ trong một terminal riêng
trước khi chạy client.

## Tóm tắt

Client khám phá và gọi máy chủ máy tính qua HTTP.

## Tiếp theo

Tiếp tục với [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
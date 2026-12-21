# Ứng dụng Rust client cho máy tính

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mẫu này sử dụng SDK Rust chính thức `rmcp` 3.12.1.

Chạy một ứng dụng client khởi động máy chủ máy tính Rust cục bộ.

## Bạn sẽ học được gì

Khám phá máy chủ và gọi công cụ cộng của máy chủ qua stdio.

## Điều kiện tiên quyết

Sử dụng Rust 1.100.1 (phiên bản edition 2024). Ứng dụng client này khởi động
[máy chủ Rust đầu tiên](../../../01-first-server/solution/rust/README.md) bằng
`cargo run --quiet --locked`; không cần cài đặt .NET.
Sử dụng bản sao đầy đủ của kho lưu trữ và chạy lệnh từ thư mục này.
Xem lại [bài học đầu tiên về client](../../README.md).

## -1- Cài đặt các phần phụ thuộc và xây dựng dự án

```bash
cargo build --locked
```

## -2- Chạy mẫu

```bash
cargo run --locked
```

Bạn không cần tự khởi động máy chủ. Ứng dụng client liệt kê `add` công cụ
và báo cáo `Result: 5`; nhật ký máy chủ cũng xuất hiện trên stderr. Các chi tiết khám phá khác
phụ thuộc vào máy chủ.

Ứng dụng client chủ động chọn chế độ khám phá thay vì chế độ
khởi tạo cũ của SDK. Mỗi yêu cầu mang theo phiên bản và các khả năng của client;
máy chủ từ chối các phiên bản không được hỗ trợ.

## -3- Kiểm thử mẫu

```bash
cargo test --locked
```

Bài kiểm thử nhanh khởi chạy ứng dụng client này, ứng dụng khám phá máy chủ Rust thực, liệt kê
các công cụ và gọi `add`.

## Bạn đã học được gì

Khởi động máy chủ dưới dạng tiến trình con và sử dụng tính năng khám phá, liệt kê công cụ và gọi công cụ
qua stdio.

## Khắc phục sự cố

Nếu ứng dụng client không thể khởi động máy chủ, hãy kiểm tra xem Rust và Cargo có sẵn
hay không, đồng thời kiểm tra xem giải pháp máy chủ đầu tiên được liên kết có tồn tại trong bản sao kho lưu trữ của bạn hay không.

## Kiểm tra mức độ hiểu bài

Bạn có khởi động máy chủ riêng không? Không. Ứng dụng client khởi chạy máy chủ dưới dạng tiến trình
con.

## Tóm tắt

Ứng dụng client khởi động máy chủ Rust và gọi công cụ cộng của máy chủ.

## Tiếp theo là gì

Tiếp tục với [bài học về ứng dụng client LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
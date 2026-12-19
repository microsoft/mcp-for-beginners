# Chạy mẫu này

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mẫu này sử dụng SDK Rust chính thức `rmcp` 3.12.1.

Chạy một ứng dụng khách kết nối mô hình với máy chủ máy tính cục bộ.

## Bạn sẽ học được gì

Cho phép mô hình chọn một công cụ và trả về kết quả của công cụ để tạo câu trả lời cuối cùng.

## Điều kiện tiên quyết

Sử dụng Rust 1.100.1 (phiên bản 2024); xem [hướng dẫn cài đặt chính thức](https://www.rust-lang.org/tools/install).
Sử dụng bản sao đầy đủ của kho lưu trữ có chứa máy chủ Rust lân cận và một mô hình được triển khai trên Microsoft
Foundry. Chạy các lệnh từ thư mục này. Các yêu cầu đến nhà cung cấp
có thể phát sinh phí.
Lời nhắc phép tính cố định và các định nghĩa công cụ sẽ được gửi đến nhà cung cấp,
cũng như kết quả công cụ khi mô hình chọn một công cụ. Hãy dùng các ví dụ không chứa thông tin nhạy cảm
nếu bạn thay đổi lời nhắc.

Ứng dụng khách gọi một mô hình Microsoft Foundry đã triển khai thông qua điểm cuối
Azure OpenAI v1.

> [!NOTE]
> Giá trị được truyền vào `model` là tên triển khai Foundry của bạn, không nhất thiết phải là
> tên mô hình nền tảng.

## -0- Cấu hình Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Biên dịch mẫu

```bash
cargo build --locked
```

## -2- Chạy mẫu

```bash
cargo run --locked
```

Ứng dụng khách khởi chạy máy chủ MCP máy tính từ `01-first-server/solution/rust`
chính nó (bằng `cargo run`), lấy danh sách công cụ của máy chủ và yêu cầu mô hình đã triển khai
cộng hai số. Nếu mô hình chọn `add`, ứng dụng khách hiển thị
tên và đối số được đề xuất để bạn phê duyệt. Nhập `y` để chạy
công cụ; mọi câu trả lời khác, hoặc chạy khi không có thiết bị đầu cuối tương tác, đều từ chối lời gọi.
Việc phê duyệt không chứng minh rằng công cụ an toàn. Nếu được phê duyệt, ứng dụng khách
gửi kết quả lại cho mô hình và in câu trả lời cuối cùng. Cách diễn đạt và hành vi của mô hình
có thể khác nhau. Kết quả có thể tương tự như sau:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Kết nối MCP sử dụng `server/discover` mà không cần bắt tay khởi tạo.
SDK đính kèm phiên bản và các khả năng của ứng dụng khách vào mọi yêu cầu.

## -3- Kiểm thử khi không có thông tin xác thực đám mây

```bash
cargo test --locked
```

Bài kiểm thử sử dụng mô hình giả lập cục bộ của điểm cuối mô hình và máy chủ MCP Rust thật.
Bài kiểm tra xác nhận rằng công cụ do mô hình chọn sẽ bị từ chối khi đầu vào không ở chế độ tương tác.
Trình trợ giúp phê duyệt cũng được kiểm thử với câu trả lời chấp thuận, từ chối và để trống.
Trình trợ giúp không gọi Azure và không yêu cầu khóa. Một lần chạy Foundry trực tiếp
cần có triển khai và thông tin xác thực của riêng bạn.

## Bạn đã học được gì

Chuyển đổi lược đồ công cụ MCP thành các định nghĩa hàm của mô hình và trả kết quả công cụ về cho mô hình.

## Khắc phục sự cố

Nếu máy chủ không thể khởi chạy, hãy kiểm tra xem bản sao đầy đủ có chứa máy chủ Rust
lân cận hay không. Nếu gặp lỗi từ nhà cung cấp, hãy kiểm tra điểm cuối, tên triển khai và khóa trong
cùng cửa sổ dòng lệnh, nhưng đừng chia sẻ khóa.

## Kiểm tra mức độ hiểu bài

Liệu `cargo test` có liên hệ với mô hình đám mây không? Không. Nó sử dụng mô hình giả lập cục bộ.

## Tóm tắt

Ứng dụng khách chạy công cụ do mô hình chọn và trả kết quả về cho mô hình.

## Tiếp theo là gì

Tiếp tục với [bằng cách sử dụng máy chủ trong VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
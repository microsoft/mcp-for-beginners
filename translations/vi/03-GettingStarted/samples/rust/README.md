# Mẫu máy tính Rust

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mẫu tùy chọn này đi kèm với [máy chủ đầu tiên của bạn](../../01-first-server/README.md)
và sử dụng SDK Rust chính thức `rmcp` 3.12.1.

Sử dụng Rust 1.100.1 (phiên bản 2024).

## Bạn sẽ học được gì

Chạy máy tính cục bộ và xác định cách máy tính báo lỗi phép chia không hợp lệ.

## Điều kiện tiên quyết

Xem lại bài học về máy chủ đầu tiên ở trên và sử dụng Rust 1.100.1. Inspector cũng
yêu cầu Node.js.

Đây là phần máy tính của [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Cài đặt

Từ `03-GettingStarted/samples/rust`, hãy chạy:

```bash
cargo build --locked
```

## Chạy

```bash
cargo run --locked
```

Máy chủ chờ máy khách trên stdin và dành stdout cho các thông điệp giao thức.
Stdio là kết nối đầu vào tiêu chuẩn và đầu ra tiêu chuẩn mà máy khách sử dụng.
Máy khách gửi kèm phiên bản giao thức và các khả năng của máy khách trong mỗi yêu cầu,
vì vậy không cần bắt tay khởi tạo. Máy khách có thể gọi `server/discover`
trước để tìm hiểu các chức năng mà máy chủ hỗ trợ, hoặc gửi một yêu cầu thông thường như
`tools/list` trước; cả hai đều hợp lệ.

## Kiểm thử

```bash
cargo test --locked
```

Các bài kiểm thử bao gồm phép tính số học, chia cho không và một máy khách SDK chính thức
khám phá máy chủ, liệt kê các công cụ theo thứ tự xác định và gọi từng công cụ.
Chia cho không là lỗi công cụ (`isError: true`), không phải kết quả văn bản thành công.

Chuẩn bị CLI Inspector 2.18.0 được biên dịch từ mã nguồn theo hướng dẫn
[về máy chủ đầu tiên](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Để kiểm tra một lệnh gọi công cụ, hãy chạy ở chế độ giao thức hiện đại:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Trong PowerShell, hãy dùng `$env:INSPECTOR_CLI` thay cho `"$INSPECTOR_CLI"` và
thay phần cuối `\` bằng dấu huyền ngược.
Kết quả phép cộng sẽ chứa `5`.

## Bạn đã học được gì

Cung cấp nhiều công cụ có kiểu dữ liệu qua stdio và báo lỗi tính toán một cách rõ ràng.

## Kiểm tra mức độ hiểu bài

Điều gì xảy ra khi số chia bằng không? Công cụ trả về một kết quả lỗi.

## Khắc phục sự cố

Nếu máy chủ không biên dịch được, hãy kiểm tra xem Rust và Cargo đã được cài đặt chưa và
bạn đã chạy lệnh biên dịch trong thư mục này chưa.

## Tóm tắt

Máy chủ cục bộ cung cấp các công cụ số học và từ chối phép chia cho không.

## Tiếp theo

Tiếp tục với [máy khách đầu tiên của bạn](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Phát trực tuyến tiến độ tính toán MCP qua HTTP

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ và máy khách Java truyền trực tuyến tiến độ tính toán qua HTTP.

## Điều kiện tiên quyết

Sử dụng Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 và MCP Java SDK 2.2.0.
Trước tiên hãy xem [bài học về Streamable HTTP](../../README.md) .

## Bạn sẽ học được gì

- Cung cấp phép tính số học dưới dạng công cụ MCP thực sự qua Streamable HTTP.
- Gửi thông báo tiến độ trước khi phép tính hoàn tất.
- Tiếp nhận tiến độ được truyền trực tuyến và kết quả cuối cùng bằng SDK chính thức.
- Trả về lỗi công cụ rõ ràng cho các thao tác không hợp lệ.

**Ghi chú về phiên bản cũ:** Bản trình diễn `GET /calculate` SSE tùy biến trước đây đã
được thay thế bằng `POST /mcp`. SSE vẫn đóng khung phản hồi POST truyền trực tuyến; nó
không phải là một giao thức truyền tải cũ riêng biệt hay kết nối GET có thể tiếp tục.

## Thiết lập

Trong `calculator-server` thư mục:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Máy chủ liên kết với `127.0.0.1:8080` và chỉ cho phép các tiêu đề Host và Origin từ loopback
. Máy chủ không yêu cầu phiên hay bước bắt tay khởi tạo.
Ví dụ cục bộ này không có xác thực; đừng công khai nó.

Trong một cửa sổ dòng lệnh khác, từ `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Trên macOS và Linux, hãy dùng `/` trong đường dẫn JAR.

## Cách hoạt động của truyền trực tuyến

`CalculatorController.calculate` là một `@McpTool` phương thức. Tham số
`McpSyncNotifier` của nó cho Spring AI biết cần truyền trực tuyến phản hồi.
`notifier.progress` phát các thông báo tiến độ trước khi công cụ trả về một
kết quả MCP cuối cùng. SDK xử lý khung HTTP và siêu dữ liệu yêu cầu.

Máy khách khám phá máy chủ và gọi:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Bạn sẽ thấy `Calculating: 7.0 mul 5.0`, `Calculation complete`, và một
kết quả công cụ chứa `35.0`. Mỗi kết quả đều có `resultType`.

## Các thao tác và lỗi

Công cụ `calculate` yêu cầu một giá trị số `a`, một giá trị số `b`, và một chuỗi `op` :
`add`, `sub`, `mul`, hoặc `div`. Phép chia cho số không và các thao tác không xác định sẽ tạo ra
lỗi công cụ thay vì một kết quả `NaN`.

## Thử nghiệm

`mvn clean verify` trong máy chủ sẽ mở một cổng cục bộ ngẫu nhiên và chạy một máy khách
SDK chính thức. Máy khách kiểm tra khả năng khám phá, danh sách công cụ, cả bốn thao tác,
các sự kiện tiến độ theo đúng thứ tự, các trường hợp lỗi và danh sách tài nguyên/và lời nhắc trống.
Không cần thông tin xác thực hay dịch vụ bên ngoài.

Khi máy chủ đang chạy, hãy kiểm tra công cụ từ dòng lệnh:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Việc chỉ định rõ thời đại giao thức tránh dùng mặc định cũ hơn của Inspector cho các mục tiêu
tùy biến. Nội dung công cụ cuối cùng là `35.0`.

Máy khách sử dụng `127.0.0.1:8080` làm điểm cuối cố định. Nếu cổng 8080 đang
được sử dụng, hãy dừng dịch vụ kia nếu bạn sở hữu nó, sau đó khởi động máy chủ. Dừng
các ứng dụng bằng Ctrl+C trong cửa sổ dòng lệnh đã khởi chạy chúng.

## Khắc phục sự cố

Nếu máy khách không thể kết nối, hãy kiểm tra xem máy chủ có đang chạy trên
`127.0.0.1:8080`hay không. Nếu không tìm thấy lệnh Maven, hãy cài đặt Maven 3.9.16 và
kiểm tra xem nó đã có trong PATH chưa.

## Kiểm tra mức độ hiểu bài

Khi nào máy khách nhận được thông báo tiến độ? Trong lúc yêu cầu đang được xử lý,
trước kết quả công cụ cuối cùng.

## Tóm tắt

Máy chủ truyền trực tuyến thông báo tiến độ trước khi trả về kết quả công cụ.

## Tiếp theo

Tiếp tục với [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
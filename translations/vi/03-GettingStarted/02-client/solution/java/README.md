# Ứng dụng khách máy tính MCP Java

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bài học sử dụng SDK Java MCP chính thức 2.2.0, được quản lý thông qua Spring AI 2.1.0,
trên Spring Boot 4.1.2.

## Bạn sẽ học được gì

- Khám phá máy chủ và liệt kê các công cụ.
- Gọi từng công cụ máy tính bằng các trình tạo yêu cầu có kiểu của SDK.
- Gửi các yêu cầu HTTP độc lập mà không cần phiên hoặc bước bắt tay khi khởi động.

## Điều kiện tiên quyết

- Java 25 LTS, chẳng hạn như Temurin 25.0.5.1+2.
- Maven 3.9.16 hoặc Maven wrapper đi kèm.
- Máy chủ [máy tính ở chương 1](../../../01-first-server/solution/java/README.md)
  đang chạy tại `http://127.0.0.1:8080/mcp` với `spring.ai.mcp.server.protocol=MODERN`.
- Xem lại [bài học ứng dụng khách đầu tiên](../../README.md).

## Xây dựng và kiểm thử

Từ thư mục này:

```powershell
.\mvnw.cmd clean verify
```

Trên macOS hoặc Linux, hãy dùng `./mvnw clean verify`.

## Chạy

Để máy chủ máy tính tiếp tục chạy trong một terminal khác:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Ứng dụng khách in ra thông tin khám phá, danh sách công cụ và kết quả của phép cộng,
phép trừ, phép nhân, phép chia, lũy thừa, căn bậc hai, phép lấy phần dư,
giá trị tuyệt đối và trợ giúp. Ví dụ, phép cộng trả về `5.00 + 3.00 = 8.00`.
Dấu phân cách thập phân tuân theo thiết lập vùng của bạn.

## Cách hoạt động của các yêu cầu

`SDKClient.java` sử dụng các gói hiện đại của SDK chính thức:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Tạo ứng dụng khách đồng bộ và khám phá máy chủ:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Gọi một công cụ:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK cung cấp siêu dữ liệu phiên bản và khả năng cho từng yêu cầu, cùng với
`MCP-Protocol-Version`, `Mcp-Method` và `Mcp-Name` các tiêu đề HTTP.
Máy chủ trả về kết quả kèm theo `resultType: "complete"` và siêu dữ liệu bộ nhớ đệm
cho quá trình khám phá và danh sách.

## Khắc phục sự cố

Nếu kết nối bị từ chối, trước tiên hãy khởi động máy chủ ở chương 1. Nếu quá trình khám phá
không thành công, hãy đảm bảo máy chủ sử dụng Spring AI 2.1.0 và `MODERN`, chứ không phải kiểu truyền tải dựa trên phiên cũ
này. Ứng dụng khách này không khởi động máy chủ nhúng.

## Kiểm tra mức độ hiểu bài

Tại sao phải khởi động máy chủ máy tính riêng? Ứng dụng khách này kết nối đến
điểm cuối Streamable HTTP của máy chủ thay vì khởi chạy một tiến trình máy chủ.

## Tóm tắt

Ứng dụng khách khám phá một máy chủ HTTP đang chạy và gọi các công cụ máy tính của máy chủ.

## Tiếp theo

Tiếp tục với [bài học ứng dụng khách LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Lõi phi trạng thái bằng Java

> Bài học này nhắm đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu cách khám phá, siêu dữ liệu theo từng yêu cầu, handle tường minh và
ủy quyền giữa các bản sao bằng SDK Java MCP chính thức. Đọc
[bài học và cảnh báo về danh tính chỉ dùng cục bộ](../../README.md) trước khi chạy
chế độ HTTP.

Bản chuyển đổi này chỉ dùng API hiện đại của SDK, `io.modelcontextprotocol.modern`. Bản này
không dùng `io.modelcontextprotocol.server` cũ và
`io.modelcontextprotocol.client` các gói hoặc Spring. Bản này hoạt động giống các giải pháp Python,
TypeScript và C# và vượt qua cùng bộ kiểm thử độc lập với ngôn ngữ.

## Điều kiện tiên quyết và thiết lập

Sử dụng Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x và Python 3.13.17 cho
các trình chạy kiểm thử dùng thư viện chuẩn. Trong thư mục này:

```powershell
mvn -B -ntp clean verify
```

Lệnh này biên dịch bằng `--release 25`, chạy ba bài kiểm thử JUnit và tạo hai
tệp JAR có thể chạy: `target\server.jar` và `target\client.jar`. Quá trình biên dịch xem
cảnh báo là lỗi.

Các phiên bản được ghim là:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` cùng với bộ
  ánh xạ JSON Jackson 3).
- `tomcat-embed-core` 11.0.29, vùng chứa servlet chạy SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, ghi nhật ký ra stderr để STDIO luôn sạch.
- JUnit 6.1.3.

Bản thân SDK đưa vào `reactor-core` 3.9.0-RC1, là phiên bản mà
`mcp-core` 2.2.0 khai báo. Mẫu này không ghi đè phiên bản đó.

Các tệp nguồn nằm trong `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` chứa hai công cụ và kho lưu trữ giỏ hàng dùng chung:
  các handle do máy chủ cấp, gắn với người gọi, thời hạn 300 giây và
  giới hạn 100 giỏ hàng.
- `StatelessServer.java` chạy một SDK `McpServer` trên STDIO, hoặc với `--http`
  chạy hai bản sao Tomcat phía sau một cổng kết nối.
- `LocalBoundary.java` là bộ lọc servlet có kiểm tra Origin, Host và
  mã thông báo giảng dạy. Bộ lọc chuyển người gọi đến SDK thông qua ngữ cảnh
  truyền tải.
- `Gateway.java` là cổng kết nối HTTP luân phiên, thêm một `X-Replica` header
  vào mỗi phản hồi.
- `StatelessClient.java` là ứng dụng khách SDK: khám phá, thăm dò phiên bản không được hỗ trợ, gợi ý bộ nhớ đệm và một handle tiếp tục hoạt động trên bản sao khác.
  là ứng dụng khách SDK: khám phá, thăm dò phiên bản không được hỗ trợ, gợi ý bộ nhớ đệm và một handle tiếp tục hoạt động trên bản sao khác.

## Chạy

```powershell
java -jar target\client.jar
```

Ứng dụng khách khởi chạy `target\server.jar` qua STDIO và in ra:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Ứng dụng khách ghim phiên bản đặc tả và thực hiện khám phá thực tế, không có
phương án dự phòng cũ.

Với HTTP, hãy để máy chủ này chạy:

```powershell
java -jar target\server.jar --http
```

Lệnh này in ra `{"url":"http://127.0.0.1:8017/mcp"}`. Dùng `--port 0` để chọn một cổng
chưa được sử dụng. Trong một cửa sổ dòng lệnh khác:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Mong đợi `Created on A; continued on B` (hoặc `B` rồi `A`) và
`Documents: guide`. Dừng máy chủ bằng Ctrl+C.

## Xác minh

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Mong đợi:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Kiểm thử giao thức:** năm bài kiểm thử thành công.
- **Kiểm thử bản ghi hội thoại:** một bài kiểm thử thành công, phát lại đủ chín bước của
  bản ghi giao tiếp dùng chung.
- **Trình kiểm tra:** hai công cụ được liệt kê theo thứ tự: `create_basket` rồi
  `add_document`.

Các bài kiểm thử tự khởi chạy và dừng máy chủ. Nguồn gốc API và giới hạn của bằng chứng
được nêu trong [bài học](../../README.md#inspector-and-source-provenance).

## SDK Java làm gì và không làm gì ở đây

SDK xử lý phần lõi của giao thức. Mẫu này dựa vào SDK để xử lý:

- `server/discover` và lớp bao `_meta` theo từng yêu cầu. Yêu cầu không có
  `_meta` sẽ nhận lỗi Invalid Params (`-32602`). Phiên bản không được hỗ trợ sẽ nhận
  `-32022`, trong đó các phiên bản được hỗ trợ được liệt kê trong `data.supported`.
- Gợi ý bộ nhớ đệm. `ToolsFeature.ofSync` có giá trị mặc định là `tools/list` và `ttlMs=0` và
  `cacheScope=private`. Kho lưu trữ trả về các công cụ theo thứ tự cố định.
- Kiểm tra xem các header `Mcp-Method` và `Mcp-Name` có khớp với nội dung phần thân hay không; nếu không khớp thì dùng
  `-32020` .
- Xác thực các đối số công cụ và kết quả có cấu trúc theo lược đồ đầu vào
  và đầu ra của từng công cụ.
- Kiểm tra header Host thông qua `DefaultServerTransportSecurityValidator`.
- Với HTTP, không có header phiên. Mỗi yêu cầu được xử lý riêng, nên
  cổng kết nối có thể chuyển yêu cầu đến một trong hai bản sao.

Mẫu tự bổ sung một số phần, còn một số phần chưa được triển khai:

- **Xác thực Origin.** Bài học chỉ chấp nhận `http` Origin cho
  `localhost` hoặc `127.0.0.1`; Origin rỗng và không phải loopback sẽ nhận mã 403.
- **Danh tính người gọi.** Việc ánh xạ bearer token sang người gọi là mã mẫu và
  chỉ chấp nhận hai mã thông báo giảng dạy cục bộ đã được tài liệu hóa. SDK cung cấp
  `contextExtractor` hook để chuyển người gọi đến các công cụ. Qua STDIO thì
  không có header, vì vậy người gọi được `local-process`.
- **Thăm dò phiên bản không được hỗ trợ.** Ứng dụng khách SDK luôn gửi phiên bản giao thức của chính nó.
  Ứng dụng khách tự tạo lớp bao `1900-01-01` yêu cầu và
  gửi yêu cầu qua phương thức `exchange` của bộ truyền tải SDK.
- **Các bản sao và cổng kết nối.** Cả hai bản sao chạy trong cùng một JVM và dùng chung kho lưu trữ giỏ hàng
  cùng khóa dùng để ký trạng thái yêu cầu qua nhiều lượt trao đổi. Một cụm gồm
  các tiến trình riêng biệt sẽ cần cơ sở dữ liệu và khóa dùng chung được cấu hình. Cổng
  kết nối là mã mẫu, không phải một phần của SDK.
- **Chưa được kiểm thử.** Các yêu cầu qua nhiều lượt trao đổi (`input_required`),
  `subscriptions/listen`, và tài nguyên được SDK hỗ trợ nhưng không được dùng
  trong bài học này, vì vậy các bài kiểm thử không kiểm tra chúng.
- **Không được hỗ trợ.** Phần mở rộng Tasks không được SDK Java 2.2.0 hỗ trợ
  ([máy chủ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [ứng dụng khách](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Mẫu này không khẳng định hỗ trợ phần mở rộng.
- **Độ ổn định API.** API hiện đại có thể thay đổi trong các bản phát hành nhỏ cho đến phiên bản 3.0.
- **Thư mục tạm.** Tomcat tạo các thư mục tạm trống bên dưới
  `%TEMP%\mcp-for-beginners-17-java`. Bạn có thể xóa chúng sau khi chạy.

## Những thay đổi khi chuyển đổi

Đây là những thay đổi so với máy chủ Java được viết cho phiên bản đặc tả 2025-11-25.
Nguồn:
[ghi chú phát hành SDK Java 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
và [changelog của đặc tả](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Để xem các thay đổi API trong nhánh 2.x, hãy xem
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **Chọn API.** Máy chủ thuộc giai đoạn phiên bản 2025-11-25 sử dụng API cũ
  `io.modelcontextprotocol.server.McpServer`. Máy chủ này sử dụng
  `io.modelcontextprotocol.modern.server.McpServer`. Bạn chọn giao thức bằng cách
  chọn gói; không có gì tự động chuyển đổi.
- **Bắt tay.** Việc `initialize` và `notifications/initialized` trao đổi
  đã bị loại bỏ. Máy chủ hiện đại từ chối `initialize` với lỗi phiên bản không được hỗ trợ. Ứng dụng khách gọi
  , hoặc gửi yêu cầu trực tiếp. `server/discover`, hoặc gửi yêu cầu trực tiếp.
- **Năng lực và phiên bản.** Trước đây, các thông tin này được thương lượng một lần cho mỗi kết nối. Giờ đây,
  mỗi yêu cầu đều mang theo chúng trong `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`, và
  `clientInfo`).
- **Phiên.** Không còn `Mcp-Session-Id` header và không có trạng thái theo từng phiên.
  Máy chủ không gửi header phiên. Trạng thái nằm trong các handle do máy chủ cấp,
  được gắn với người gọi.
- **Header HTTP.** Ứng dụng khách gửi `Mcp-Method` và `Mcp-Name`, còn máy chủ
  đối chiếu chúng với nội dung phần thân.
- **Danh mục.** Các đặc tả đăng ký trên máy chủ được thay thế bằng
  các kho lưu trữ do bạn triển khai, chẳng hạn như `McpSyncToolRepository`, có gợi ý
  bộ nhớ đệm.
- **Yêu cầu từ máy chủ đến ứng dụng khách.** Lấy mẫu, yêu cầu thông tin, roots và ping được
  thay thế bằng `input_required` kết quả. Roots, lấy mẫu và ghi nhật ký đã bị
  đánh dấu lỗi thời.

Tùy chọn phi trạng thái cũ (`McpStatelessSyncServer` cùng với
`HttpServletStatelessServerTransport`) không phải là giao thức 2026-07-28. Nó vẫn
sử dụng phiên bản 2025-11-25 và các phiên bản cũ hơn. Ghi chú phát hành 2.2.0 cho biết gói hiện đại
tồn tại “để phân biệt giao thức ‘hiện đại, phi trạng thái’ này với phần triển khai
‘cũ, phi trạng thái’”. Nếu bạn dùng Spring AI 2.1.0, hãy chọn rõ
`MODERN` chế độ; mặc định cũ không khiến máy chủ tuân thủ
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
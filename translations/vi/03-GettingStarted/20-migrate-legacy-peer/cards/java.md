# Thẻ di trú Java

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng thẻ này để chuyển một peer MCP Java từ bản sửa đổi 2025-11-25 sang
2026-07-28. Thẻ chỉ bao quát tính tương đương về tính năng cốt lõi và không có bài tập về tiện ích mở rộng.

## Chọn thư viện

- **SDK chính thức.** Sử dụng MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API 2026-07-28 nằm trong `io.modelcontextprotocol.modern.server` (điểm
  vào `McpServer`) và `io.modelcontextprotocol.modern.client` (điểm vào
  `McpClient`). Các gói cũ `io.modelcontextprotocol.server` và
  `io.modelcontextprotocol.client` vẫn không đổi và tiếp tục sử dụng
  các bản sửa đổi cũ hơn. Bạn chọn giao thức bằng cách chọn gói. Xem
  [ghi chú phát hành 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  và
  [hướng dẫn máy chủ hiện đại](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Chọn rõ ràng giao thức hiện đại. Nếu không có cài đặt
  này, máy chủ hoặc kết nối vẫn dùng giao thức cũ:
  - Máy chủ: `spring.ai.mcp.server.protocol=MODERN`. Xem
    [MCP 2026-07-28 (“Hiện đại”) Máy chủ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Máy khách: đặt `protocol: MODERN` trên mỗi
    `spring.ai.mcp.client.streamable-http.connections.<name>` điểm vào. Xem
    [MCP 2026-07-28 (“Hiện đại”) Kết nối](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** không phải SDK MCP chính thức. Danh sách
  [SDK](https://modelcontextprotocol.io/docs/sdk) nêu tên
  `modelcontextprotocol/java-sdk` dành cho Java. Một ví dụ LangChain4j không chứng minh sự phù hợp với
  2026-07-28.

## Stateless cũ không phải stateless tháng Bảy

Máy chủ stateless cũ của SDK (`McpStatelessSyncServer` với
`HttpServletStatelessServerTransport`) sử dụng 2025-11-25 và các bản sửa đổi trước đó
. Chạy máy chủ này mà không có session không biến nó thành máy chủ 2026-07-28.
Ghi chú phát hành 2.2.0 đưa giao thức mới vào gói riêng “để
phân biệt giao thức ‘hiện đại, stateless’ này với phần
triển khai ‘cũ, stateless’”.

## Những gì thay đổi

- Không có `initialize` bắt tay. Máy chủ hiện đại từ chối `initialize`
  với lỗi phiên bản không được hỗ trợ. Máy khách gọi `server/discover`, hoặc gửi
  yêu cầu trực tiếp.
- Mỗi yêu cầu mang theo phiên bản giao thức, khả năng của máy khách và thông tin
  máy khách trong `_meta`. Thiếu phong bì sẽ nhận lỗi Invalid Params (`-32602`), còn phiên bản
  không được hỗ trợ sẽ nhận lỗi `-32022`.
- Không có `Mcp-Session-Id` tiêu đề. Trạng thái nằm trong các handle do máy chủ cấp
  và được gắn với bên gọi.
- Máy khách HTTP gửi `Mcp-Method` và `Mcp-Name`, còn máy chủ kiểm tra chúng
  so với nội dung phần thân (`-32020` khi có sự không khớp).
- Các yêu cầu do máy chủ khởi tạo được thay bằng yêu cầu nhiều lượt khứ hồi: máy chủ
  trả về kết quả cùng với `resultType: "input_required"`. Roots,
  lấy mẫu và ghi nhật ký đã bị
  [khai tử](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Xem
  [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Cấp và tiện ích mở rộng

Java thuộc Cấp 2 trong [danh sách SDK](https://modelcontextprotocol.io/docs/sdk).
Trang [về các cấp SDK](https://modelcontextprotocol.io/community/sdk-tiers) cho biết
SDK Cấp 2 “được duy trì tích cực và đang hướng tới hỗ trợ đầy đủ đặc tả”. Một cấp
không bao giờ đảm bảo hỗ trợ tiện ích mở rộng: cùng trang đó cho biết
các tiện ích mở rộng giao thức như Tasks “không bắt buộc ở bất kỳ cấp nào”. Java SDK
2.2.0 liệt kê Tasks trong mục “Chưa được hỗ trợ” cho
[máy chủ](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
và liệt kê “Các tiện ích mở rộng, bao gồm Tasks” cho
[máy khách](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Đừng khẳng định Java hỗ trợ tiện ích mở rộng dựa trên thẻ này.

## Chạy kiểm tra tính tương đương

Bản chuyển Java của
[bài học cốt lõi stateless](../../17-stateless-core/solution/java/README.md) chạy
cùng các bài kiểm tra độc lập ngôn ngữ như các lời giải Python, TypeScript và C# .
Dùng Temurin JDK 25.0.5.1+2, Maven 3.9.x và Python 3.13.17. Từ
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Kết quả mong đợi:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **Kiểm tra giao thức:** `Ran 5 tests` và `OK`.
- **Kiểm tra transcript:** `Ran 1 test` và `OK`. Bài kiểm tra chạy lại đủ chín bước
  của transcript wire dùng chung.

Các kiểm tra này bao quát discovery, phong bì theo từng yêu cầu và lỗi phiên bản,
gợi ý bộ nhớ đệm với thứ tự công cụ cố định, cùng một handle gắn với bên gọi qua
hai bản sao. Chúng không bao quát yêu cầu nhiều lượt khứ hồi,
`subscriptions/listen`, tài nguyên hoặc bất kỳ tiện ích mở rộng nào.

## Chạy bài tập với peer cũ

Bài [tập peer cũ Java](../solution/java/README.md) kết nối các máy khách hiện đại và cũ của SDK 2.2.0
với cùng các peer Python đã đóng băng như trong lời giải Python
và kiểm tra wire. Dùng cùng JDK và Maven, cùng Python 3.10 trở
lên như `python`. Từ
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Kết quả mong đợi `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`Các bài kiểm tra
ghi nhận những điều sau về SDK 2.2.0:

- **Không có cơ chế dự phòng tự động.** Máy khách hiện đại không bao giờ gửi
  `initialize`, còn máy khách cũ luôn gửi. Chọn gói đồng nghĩa với
  chọn thời kỳ, vì vậy lời giải chỉ chuyển sang dự phòng khi bạn chủ động chọn.
- **Máy khách hiện đại không tự dò tìm.** Hãy gọi `discover()` trước.
  Nếu không gọi nó, một `tools/call` tới peer 2025-11-25 vẫn thành công mà không báo lỗi,
  vì máy khách xem một `resultType` vắng mặt là đã hoàn tất. Chỉ một trace
  mới phát hiện được điều đó.
- **Máy khách hiện đại không xác thực `structuredContent`** so với
  `outputSchema`. Lời giải xác thực bằng
  `JsonSchemaValidator`của SDK. Máy khách cũ chỉ xác thực khi bạn gọi
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 và 403 được nhận dưới dạng `McpHttpStatusException`** kèm trạng thái,
  tiêu đề và nội dung, nên thử thách `WWW-Authenticate` vẫn được giữ lại. Lời giải
  không bao giờ gửi `initialize` sau các phản hồi đó.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Triển khai các máy chủ MCP

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời lượng dự kiến:** 60–120 phút, không bao gồm thiết lập
và cấp phát. **Điều kiện tiên quyết:** [Kiểm thử](../08-testing/README.md) và
giai đoạn bảo mật được mô tả trong [lộ trình học tập](../README.md#your-learning-path).

**Hành trình:** [Trước: Kiểm thử](../08-testing/README.md) |
[Tiếp theo: Triển khai thực tế](../../04-PracticalImplementation/README.md).

Hãy đóng gói một máy chủ MCP hiện đại trước khi chọn nền tảng lưu trữ. Chỉ nâng cấp gói
thôi là chưa đủ: các ứng dụng khách đã triển khai phải sử dụng cơ chế khám phá hiện đại và
gửi siêu dữ liệu yêu cầu cùng các tiêu đề định tuyến HTTP trong mỗi lệnh gọi.

## Mục tiêu học tập

- Chọn giữa tiến trình con cục bộ và dịch vụ mạng.
- Đóng gói máy chủ hiện tại đã được đưa vào kho mã trong một container.
- Xác định các biện pháp kiểm soát quyền truy cập và mạng cần thiết trước khi triển khai lên đám mây.

## Các tiến trình con cục bộ

Một máy chủ stdio tự khởi chạy máy chủ. Hãy xây dựng
[máy chủ ưu tiên TypeScript](../01-first-server/solution/typescript/README.md)
với Node.js 26.14.0 LTS:
Chạy các lệnh sau từ `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Cấu hình máy chủ để khởi chạy `node` với đường dẫn tuyệt đối đến `build/index.js`.
Sử dụng máy chủ hỗ trợ `2026-07-28`; các ứng dụng khách tùy chỉnh phải ghim vào bản sửa đổi đó.
Không ghi thông tin chẩn đoán khi khởi động ra stdout.

## Các container HTTP cục bộ

Sử dụng phiên bản đã được đưa vào kho mã [máy tính Java](../samples/java/calculator/README.md),
vốn triển khai MCP hiện đại thay vì một máy chủ thời tiết cũ không liên quan.
Dockerfile của nó được xây dựng trên Java 25 với Maven 3.9.16.

Từ `03-GettingStarted/samples/java/calculator`, chạy:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Ghi đè địa chỉ cho phép dịch vụ nhận lưu lượng truy cập **bên trong container**.
Cổng trên máy chủ vẫn chỉ khả dụng qua loopback. Đừng thay đổi cấu hình gắn kết cổng trên máy chủ thành
`0.0.0.0` hoặc công khai nó trên Internet: ứng dụng tính toán cục bộ này không phải là một dịch vụ từ xa có
xác thực.

Kết nối Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

HTTP Streamable hiện đại sử dụng các yêu cầu POST tự chứa, chứ không dùng `/sse`,
`initialize`, ID phiên hoặc luồng thông báo GET độc lập. SDK
thiết lập `MCP-Protocol-Version`, `Mcp-Method`, và, đối với các thao tác có tên,
`Mcp-Name`nhất quán với phần thân JSON-RPC.

## Triển khai trên đám mây

Các dịch vụ container, Kubernetes và các nền tảng serverless phù hợp có thể lưu trữ
cùng một giao thức. Trước khi công khai ví dụ cục bộ này, hãy triển khai và xác minh:

1. HTTPS và cơ chế ủy quyền theo
   [các yêu cầu ủy quyền hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Các chính sách chính xác về Host và Origin đáng tin cậy cho endpoint được triển khai.
1. Lưu trữ bí mật, xác thực đối tượng nhận của token và ủy quyền cho mọi thao tác.
1. Giới hạn yêu cầu, hủy, thời gian chờ, kiểm tra tình trạng hoạt động và ghi nhật ký stderr hoặc telemetry.
1. Lưu trữ bền vững dùng chung cho các handle ứng dụng được chỉ định khi cần, kèm theo
   liên kết với bên gọi, thời hạn hết hiệu lực và ủy quyền cho từng thao tác.

Đừng dùng các phiên giao thức làm danh tính hoặc cơ chế ủy quyền. Hãy cấu hình
ứng dụng khách cho môi trường đã triển khai `/mcp` điểm cuối và xác minh quá trình khám phá, mọi
công cụ được cung cấp, việc từ chối tiêu đề định tuyến và lỗi phiên bản không được hỗ trợ `-32022`.

**Các giới hạn kiểm định:** các bài kiểm thử giao thức Java cục bộ chạy mà không cần tài nguyên đám mây.
Việc tạo image Docker, cấp phát nền tảng, ingress công khai và trong môi trường đám mây thực tế, việc
ủy quyền vẫn cần được kiểm tra trong môi trường của bạn.
Bài tập này không bao gồm việc triển khai lên đám mây hoặc tạo tài nguyên tính phí.

## Khắc phục sự cố

Nếu container cục bộ không thể khởi động, hãy kiểm tra đầu ra của Docker và xem cổng
8080 đã được sử dụng chưa. Nếu Inspector không thể kết nối, hãy kiểm tra xem container
có đang chạy và cổng máy chủ có được liên kết với loopback hay không.

## Kiểm tra mức độ hiểu của bạn

1. Tại sao ví dụ về container lại liên kết cổng trên máy chủ với `127.0.0.1`?
2. Một phiên giao thức MCP có phải là cơ chế xác thực không?

Việc liên kết loopback hạn chế quyền truy cập từ các máy chủ khác. Các phiên giao thức không phải là
cơ chế xác thực; thay vào đó, hãy áp dụng phân quyền cho mọi thao tác.

## Tóm tắt

Chạy các máy chủ cục bộ với mức độ phơi lộ hạn chế, đồng thời xác minh các biện pháp kiểm soát về truyền tải và ủy quyền
trước khi triển khai máy chủ để truy cập từ xa.

## Tài nguyên bổ sung

- [Tổng quan về Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Yêu cầu về truyền tải MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Các phương pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Tiếp theo là gì

Tiếp tục đến [triển khai thực tế](../../04-PracticalImplementation/README.md).
Để tìm hiểu sâu hơn nếu muốn, hãy khám phá [các chủ đề nâng cao về máy chủ](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
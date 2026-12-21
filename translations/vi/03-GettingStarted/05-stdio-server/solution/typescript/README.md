# Máy chủ stdio TypeScript

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một máy chủ MCP cục bộ giao tiếp qua đầu vào và đầu ra tiêu chuẩn.
Máy chủ lưu trữ khởi chạy máy chủ này dưới dạng tiến trình con và trao đổi các
yêu cầu và phản hồi JSON-RPC có cấu trúc qua các luồng đó.

## Bạn sẽ học được gì

Khám phá và gọi công cụ bằng phương thức truyền tải stdio.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS và SDK mô-đun 2.4.0.
Mẫu này đi kèm với [bài học về stdio](../../README.md).

## Thiết lập và chạy

Từ thư mục này:

```sh
npm ci
npm run build
npm run inspector
```

Chọn thời kỳ giao thức hiện đại trong Inspector. Để kiểm tra chỉ bằng CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Danh sách công cụ bao gồm `add`, `multiply`, `get_greeting`, và `get_server_info`.
Ví dụ: `add` với `a` được đặt thành `2` và `b` được đặt thành `3` trả về
`2 + 3 = 5`.

Nếu registry gói của bạn không tìm thấy Inspector 2.18.0, hãy dùng
[hướng dẫn biên dịch từ mã nguồn](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để thay thế bằng phương án chỉ dùng CLI.

Gọi `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, và `get_server_info()`.
`serveStdio(createServer)` xử lý việc khám phá và các phong bì yêu cầu hiện đại
(thông tin đi kèm mỗi yêu cầu). SDK bổ sung các trường trên wire `resultType`
và bộ nhớ đệm để mô tả tính đầy đủ và khả năng tái sử dụng của phản hồi; bên gọi không
khởi tạo phiên MCP. Thông tin chẩn đoán khi khởi động được ghi ra stderr, không bao giờ ra stdout.

`npm start` chờ dữ liệu đầu vào JSON-RPC và không mở cổng HTTP. Một máy chủ lưu trữ
thường tự khởi chạy tiến trình này. Hãy dùng máy chủ lưu trữ hỗ trợ `2026-07-28`
khám phá và cố định phiên bản đó thay vì cho rằng SDK sẽ dùng phiên bản mặc định.

## Khắc phục sự cố

Nếu Inspector không thể khởi chạy máy chủ, hãy kiểm tra xem `npm ci` và `npm run build`
đã hoàn tất trong thư mục này trước khi thử lại.

## Kiểm tra mức độ hiểu bài

Có phải `npm start` mở cổng HTTP không? Không. Máy chủ chờ các thông báo qua stdio.

## Tóm tắt

Máy chủ lưu trữ MCP khởi chạy máy chủ dưới dạng tiến trình con và trao đổi thông báo qua stdio.

## Tiếp theo

Tiếp tục với [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
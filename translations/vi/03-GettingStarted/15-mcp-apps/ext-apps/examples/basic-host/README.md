# Ví dụ: Máy chủ Cơ bản

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Một máy chủ tham chiếu cục bộ kết nối với các máy chủ MCP hiện tại và hiển thị
giao diện công cụ thông qua sandbox iframe có nguồn gốc riêng. Đây không phải là ranh giới bảo mật ở môi trường production
cho các ứng dụng tùy ý không đáng tin cậy.

Máy chủ cơ bản này cũng có thể được sử dụng để kiểm thử Ứng dụng MCP trong quá trình phát triển cục bộ.

## Bạn sẽ học được gì

Kết nối máy chủ với một máy chủ ứng dụng cục bộ và kiểm tra cách máy chủ đó hiển thị giao diện công cụ.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS và một trình duyệt. Bắt đầu từ bản sao đầy đủ của kho lưu trữ và
xem lại [bài học MCP Apps](../../../README.md).

## Các Tệp Chính

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React host
  để lựa chọn công cụ, thiết lập tham số và quản lý iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Bên ngoài
  proxy iframe có xác thực và chuyển tiếp thông điệp hai chiều.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Kết nối máy chủ,
  gọi công cụ và thiết lập AppBridge.

## Bắt đầu

Chạy `npm test` để kiểm tra hồi quy chủ đề bằng Vitest 4, và
`npm run build` để kiểm tra kiểu và đóng gói cả hai trang host.
Trước tiên, hãy build và khởi động [máy chủ ứng dụng](../../../code/typescript/README.md).
Sau đó, từ thư mục này, hãy khởi động host:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Theo mặc định, máy chủ kết nối tới `http://127.0.0.1:3001/mcp` bằng cơ chế khám phá được ghim
`2026-07-28` để khám phá, không dùng SSE hoặc cơ chế dự phòng cũ. Cả hai cổng máy chủ
8080 và 8081 phải còn trống. Các máy chủ chỉ lắng nghe trên `127.0.0.1` và từ chối
Host và Origin không được liệt kê. Định cấu hình các endpoint MCP khác bằng một mảng JSON
trong `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Trong trình duyệt, chọn máy chủ và `get-time` công cụ, sau đó chọn **Gọi
Công cụ**. Kiểm tra dấu thời gian được trả về và giao diện được hiển thị; dấu thời gian
có thể thay đổi.

## Kiến trúc

Ví dụ này sử dụng mẫu sandbox iframe kép để cô lập giao diện người dùng:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Tại sao lại sử dụng hai iframe?**

- iframe bên ngoài chạy trên một origin riêng biệt (cổng 8081), ngăn cản việc truy cập trực tiếp
  vào máy chủ lưu trữ.
- iframe bên trong nhận HTML thông qua `srcdoc` và bị hạn chế bởi sandbox
  các thuộc tính.
- Các thông điệp đi qua iframe bên ngoài, nơi xác thực và chuyển tiếp chúng.

Việc tách biệt origin và các hạn chế của sandbox làm giảm khả năng truy cập DOM của trang chủ.
Hãy xem xét việc xác thực thông điệp, CSP, các miền tài nguyên được phép, phân quyền,
và cấu hình triển khai trước khi tin tưởng nội dung ứng dụng bên ngoài.

## Khắc phục sự cố

Nếu máy chủ không thể kết nối, hãy kiểm tra xem máy chủ ứng dụng có đang chạy tại
`http://127.0.0.1:3001/mcp` và các cổng 8080 và 8081 còn trống.
Nếu giao diện không xuất hiện, hãy kiểm tra kết quả của công cụ và dựng lại giao diện người dùng của ứng dụng
máy chủ.

## Kiểm tra mức độ hiểu của bạn

Các hạn chế của iframe có thay thế việc đánh giá các biện pháp kiểm soát bảo mật của ứng dụng không? Không.
Cũng cần đánh giá việc xác thực thông điệp, quyền và cài đặt triển khai.

## Tóm tắt

Host kết nối với máy chủ MCP và hiển thị tài nguyên ứng dụng được liên kết với máy chủ đó.

## Tiếp theo là gì

Quay lại [bài học MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
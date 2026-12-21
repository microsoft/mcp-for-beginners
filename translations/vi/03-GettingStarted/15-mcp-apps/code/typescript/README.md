# Chạy ứng dụng MCP mẫu

Bài học này dựa trên [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một máy chủ MCP cục bộ cung cấp giao diện ứng dụng tương tác cho một
host tương thích.

## Bạn sẽ học được gì

Khởi động máy chủ, kết nối host và kiểm tra kết quả của một công cụ cùng giao diện của nó.

## Điều kiện tiên quyết

Hoàn thành [bài học về MCP Apps](../../README.md), sử dụng Node.js 26.14.0 LTS và
bắt đầu từ một bản sao đầy đủ của repository. Bạn sẽ cần VS Code với Copilot hoặc
host cơ bản đi kèm và một trình duyệt.

## Cài đặt

1. Điều hướng đến thư mục *my-app* đó
1. Chạy `npm ci` để cài đặt các dependency frontend và backend đã được khóa phiên bản.

Build các khai báo backend và giao diện frontend trước khi khởi động máy chủ:

```sh
npm run build
```

Quá trình build kiểm tra kiểu của backend và ghi gói giao diện vào `dist/mcp-app.html`.
Đầu ra được tạo không được commit. Chạy `npm test` để build lại và thử nghiệm
máy chủ mà không cần host có khả năng hiển thị giao diện.

## Chạy backend

`npm start` chạy hai tiến trình: Vite build lại giao diện ứng dụng (`mcp-app.html`)
khi có thay đổi, và `tsx` chạy máy chủ (`main.ts`). Script này cũng hoạt động trên
Windows.

Ứng dụng này có hai phần: backend và host.

Khởi động backend bằng cách chạy:

```sh
npm start
```

Lệnh này khởi động backend tại `http://127.0.0.1:3001/mcp`. Backend cung cấp `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, và công cụ ứng dụng
có tên `ping` (không phải phương thức ping của giao thức đã bị loại bỏ). Tất cả trừ `ping`
đều liên kết đến một tài nguyên giao diện (`ui://...`) mà host hiển thị.

Ứng dụng mẫu chỉ lắng nghe trên loopback và cho phép các origin của trình duyệt `http://127.0.0.1:8080`
và `http://localhost:8080`. Đừng công khai cổng được chuyển tiếp. Việc triển khai từ xa
cần cấu hình Host/Origin đáng tin cậy một cách rõ ràng, HTTPS và
xác thực; việc triển khai không thuộc phạm vi bài thực hành cục bộ này.

## Tùy chọn 1: Kiểm thử ứng dụng trong Visual Studio Code

Khi backend đang chạy, hãy chọn **Copilot** làm đích phiên VS Code.
Chạy **MCP: Add Server**, chọn **HTTP**, và nhập
`http://127.0.0.1:3001/mcp`. Đặt tên cho máy chủ, chọn **Global** >
**Copilot Global**, và xem xét mọi lời nhắc về độ tin cậy.

Yêu cầu Copilot sử dụng công cụ `get-faq` của máy chủ và kiểm tra kết quả của công cụ.
Một host hỗ trợ MCP Apps có thể hiển thị giao diện liên quan, như trong
ví dụ VS Code trước đây sau:

![Giao diện FAQ hiển thị câu trả lời về bảo hành và trường nhập câu hỏi.](../../../../../../translated_images/vi/vscode-ui.f2771dcfce25ca0f.webp)

## Tùy chọn 2: Kiểm thử ứng dụng bằng host

Bài học này bao gồm một bản sao của host cơ bản từ
<https://github.com/modelcontextprotocol/ext-apps> tại
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Host này có thể tự cài đặt và build, vì vậy bạn không cần sao chép repository
nguồn. Repository đó có thêm các host khác nếu bạn muốn thử.

Giữ backend từ bước trước tiếp tục chạy, sau đó trong một terminal riêng:

1. Điều hướng đến *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Cài đặt các dependency:

    ```sh
    npm ci
    ```

1. Build và khởi động host:

    ```sh
    npm start
    ```

    Lệnh này phục vụ host tại `http://localhost:8080` (và sandbox của nó trên cổng
    8081). Mở địa chỉ đó trong trình duyệt; host kết nối với backend tại
    `http://127.0.0.1:3001/mcp`. Host hiển thị bộ chọn máy chủ và công cụ:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/vi/mcp-app.50dd20a779bea32f.webp)

Host đi kèm cố định `2026-07-28` và không thử lại bằng phương thức truyền tải SSE
cũ. Hãy sử dụng Node.js 26.14.0 LTS và một host MCP Apps hỗ trợ
phiên bản giao thức này.

## Thử nghiệm ứng dụng

Hãy thử ứng dụng theo cách sau:

- Chọn nút **Call Tool** khi `get-time` được chọn. Dấu thời gian
  trả về sẽ khác nhau:

    ![Kết quả công cụ hiển thị dấu thời gian và chỉ báo đang tải giao diện.](../../../../../../translated_images/vi/tool-result.cfec4814ce8e0146.webp)

Kiểm tra kết quả công cụ và giao diện được hiển thị trước khi tiếp tục.

## Khắc phục sự cố

Nếu host không thể kết nối, hãy kiểm tra xem backend có còn chạy tại
`http://127.0.0.1:3001/mcp`hay không. Nếu giao diện không xuất hiện, hãy xác nhận rằng
host của bạn hỗ trợ MCP Apps và kiểm tra kết quả công cụ.

## Kiểm tra kiến thức

Ví dụ ứng dụng cục bộ có cung cấp xác thực cho môi trường production không? Không. Nó chỉ lắng nghe trên
loopback và cần các biện pháp kiểm soát bổ sung trước khi triển khai từ xa.

## Tóm tắt

Một host MCP Apps có thể hiển thị tài nguyên giao diện liên kết với một công cụ.

## Bước tiếp theo

Xem lại [host cơ bản](../../ext-apps/examples/basic-host/README.md) để tìm hiểu
cách host hiển thị các giao diện ứng dụng.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
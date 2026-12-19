# Ví dụ máy tính bằng JavaScript

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Máy tính này sử dụng SDK dạng mô-đun phiên bản 2.4.0 và cơ chế stdio hiện đại cho từng yêu cầu. Các thông báo khởi động
được gửi đến stderr; stdout được dành riêng cho các thông báo MCP JSON-RPC. Hãy sử dụng
Node.js 26.14.0 LTS.

Ví dụ không bắt buộc này đi kèm với [máy chủ đầu tiên của bạn](../../01-first-server/README.md).
Ví dụ cung cấp các công cụ số học cho một ứng dụng khách MCP cục bộ mà không cần dịch vụ AI hay khóa API.

## Bạn sẽ học được gì

Chạy và kiểm thử một máy tính cục bộ cung cấp các công cụ số học qua stdio.

## Điều kiện tiên quyết

Xem lại bài học về máy chủ đầu tiên ở trên và sử dụng Node.js 26.14.0 LTS.
Stdio là đầu vào và đầu ra tiêu chuẩn; máy chủ nhận yêu cầu từ một ứng dụng khách
cục bộ thông qua các luồng này.

Dưới đây là phần triển khai máy tính trong [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Cài đặt

Từ `03-GettingStarted/samples/javascript`, hãy chạy:

```bash
npm install
```

## Chạy

```bash
npm start
```

Máy chủ chờ thông báo MCP trên đầu vào tiêu chuẩn; đây không phải là máy chủ web.
Nhấn Ctrl+C để dừng máy chủ. Một máy chủ MCP tương thích phải khởi chạy máy chủ dưới dạng tiến trình con.

## Kiểm thử

Chạy kiểm thử nhanh stdio cục bộ, kiểm thử này khởi động máy chủ, liệt kê và gọi từng
công cụ máy tính, đồng thời kiểm tra phép chia cho không:

```bash
npm test
```

Bài kiểm thử kiểm tra việc khám phá, bốn phép toán số học và lỗi chia cho không.
Nếu thiếu các phần phụ thuộc, hãy chạy bước cài đặt trong thư mục này;
nếu máy chủ không khởi động, hãy kiểm tra xem Node.js 26.14.0 đã được chọn chưa.

## Kiểm tra mức độ hiểu bài

Tại sao `npm start` không mở một trang web? Máy chủ này chờ thông báo MCP
qua stdio từ một ứng dụng khách.

## Tóm tắt

Máy tính cung cấp các công cụ số học cho một ứng dụng khách stdio cục bộ.

## Tiếp theo

Tiếp tục với [ứng dụng khách đầu tiên của bạn](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
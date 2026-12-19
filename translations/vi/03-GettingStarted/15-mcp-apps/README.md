# MCP Apps

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Nâng cao; không bắt buộc. **Thời lượng ước tính:** 60–120 phút, không bao gồm
khâu thiết lập. **Điều kiện tiên quyết:** Xây dựng và kiểm thử một máy chủ trong
[lộ trình học tập cốt lõi](../README.md#your-learning-path).

**Đường dẫn tùy chọn:** Khám phá
[Khai thác MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) hoặc
quay lại [lộ trình học tập](../README.md#your-learning-path).

MCP Apps cho phép máy chủ cung cấp giao diện tương tác bên cạnh phần do một công cụ
tạo ra. Một ứng dụng chủ tương thích có thể hiển thị giao diện đó, để người học có thể làm việc
với kết quả mà không cần xây dựng một giao diện riêng.

## Tổng quan

Bài học này giới thiệu phần mở rộng MCP Apps và hướng dẫn cách xây dựng và
thử một ứng dụng đơn giản trong một máy chủ tương thích.

## Mục tiêu học tập

Để xem mẫu TypeScript đầy đủ trong `code/typescript/my-app`, hãy chạy
`npm ci` rồi `npm test` từ thư mục đó. Bài kiểm thử dựng giao diện
và dùng ứng dụng khách SDK chính thức qua stdio để gọi mọi công cụ và đọc mọi
tài nguyên. Các mẫu sử dụng SDK modular 2.4.0, phần mở rộng MCP Apps 2.0.4,
và giao thức `2026-07-28`.

Kết thúc bài học này, bạn sẽ có thể:

- Giải thích MCP Apps là gì.
- Khi nào nên sử dụng MCP Apps.
- Xây dựng và tích hợp MCP Apps của riêng bạn.

## MCP Apps - nó hoạt động như thế nào

Ý tưởng của MCP Apps là cung cấp một phản hồi về cơ bản là một thành phần để hiển thị. Thành phần như vậy có thể bao gồm cả hình ảnh trực quan và tính tương tác, chẳng hạn như nhấp vào nút, nhập liệu của người dùng và nhiều tính năng khác. Hãy bắt đầu từ phía máy chủ với MCP Server của chúng ta. Để tạo một thành phần MCP App, bạn cần tạo một công cụ và cả tài nguyên ứng dụng. Hai phần này được kết nối thông qua một resourceUri. 
Các đoạn dưới đây minh họa các phần; hãy sử dụng
[mẫu hoàn chỉnh](./code/typescript/README.md) để xem tất cả các lệnh import, đăng ký tài nguyên
và hướng dẫn khởi chạy.

Đây là một ví dụ. Hãy cùng hình dung có gì liên quan và phần nào làm gì:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Hình ảnh này mô tả kiến trúc để tạo một thành phần và logic của nó.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Đăng ký công cụ: registerAppTool()"]
    C["Đăng ký tài nguyên thành phần: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Trang Web Cha]
    H[Ứng dụng chủ]
    IFRAME[Khung IFrame]
    H -->|Chèn giao diện MCP App| IFRAME
  end

  subgraph Frontend[Frontend: MCP App bên trong IFrame]
    UI["Giao diện người dùng: mcp-app.html"]
    EH["Bộ xử lý sự kiện: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Nhấn kích hoạt gọi công cụ server| T
  T -->|Dữ liệu kết quả công cụ| EH
  EH -->|Gửi tin nhắn đến trang cha| H
```  

Tiếp theo, hãy thử mô tả trách nhiệm cho backend và frontend tương ứng.

### Phía backend

Có hai việc chúng ta cần hoàn thành ở đây:

- Đăng ký các công cụ mà chúng ta muốn tương tác.
- Định nghĩa thành phần.

**Đăng ký công cụ**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Đoạn mã trên mô tả hành vi, trong đó nó cung cấp một công cụ được gọi là `get-time`. Công cụ này không nhận đầu vào nhưng sẽ tạo ra thời gian hiện tại. Chúng ta có khả năng định nghĩa `inputSchema` cho các công cụ mà cần tiếp nhận dữ liệu nhập của người dùng.

**Đăng ký thành phần**

Trong cùng một tập tin, chúng ta cũng cần đăng ký thành phần:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Đăng ký tài nguyên, trả về HTML/JavaScript đã đóng gói cho giao diện người dùng.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Lưu ý cách chúng ta đề cập đến `resourceUri` để kết nối thành phần với các công cụ của nó. Điều thú vị là callback nơi chúng ta tải file UI và trả về thành phần.

### Frontend thành phần

Giống như backend, có hai phần ở đây:

- Frontend viết bằng HTML thuần.
- Mã xử lý các sự kiện và hành động, ví dụ gọi công cụ hoặc gửi tin nhắn đến cửa sổ cha.

**Giao diện người dùng**

Hãy xem giao diện người dùng.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Kết nối sự kiện**

Phần cuối cùng là kết nối sự kiện. Điều này có nghĩa là chúng ta xác định phần nào trong UI cần có trình xử lý sự kiện và làm gì khi sự kiện được kích hoạt:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Lấy tham chiếu phần tử
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Tạo phiên bản ứng dụng
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Xử lý kết quả công cụ từ máy chủ. Đặt trước `app.connect()` để tránh
// bỏ lỡ kết quả công cụ ban đầu.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Kết nối sự kiện nhấn nút
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` cho phép giao diện người dùng yêu cầu dữ liệu mới từ máy chủ
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Kết nối đến máy chủ
app.connect();
```

Như bạn thấy ở trên, đây là mã thông thường để gắn các phần tử DOM với sự kiện. Cần nhấn mạnh là gọi hàm `callServerTool` sẽ gọi công cụ ở phía backend.

## Máy chủ có và không hỗ trợ MCP Apps

MCP Apps là một phần mở rộng ổn định, tùy chọn có tên `io.modelcontextprotocol/ui`.
Ứng dụng chủ hỗ trợ tính năng này sẽ quảng bá phần mở rộng trong
`io.modelcontextprotocol/clientCapabilities` trong mỗi yêu cầu. Tài liệu
[tổng quan về phần mở rộng](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
hướng dẫn coi phần mở rộng bị lược bỏ là không được hỗ trợ, và rằng máy chủ cung cấp
các công cụ có giao diện người dùng nâng cao vẫn nên trả về nội dung văn bản có ý nghĩa cho các ứng dụng khách
không hỗ trợ phần mở rộng giao diện người dùng.

| Bước | Host quảng bá `io.modelcontextprotocol/ui` | Host không có tiện ích mở rộng |
| --- | --- | --- |
| Liệt kê công cụ | Đọc `_meta.ui.resourceUri` và có thể tải trước `ui://` tài nguyên. | Thấy một công cụ thông thường và không sử dụng siêu dữ liệu UI. |
| Gọi công cụ | Hiển thị tài nguyên UI, thường trong iframe được sandbox hóa, áp dụng `_meta.ui.csp`, rồi chuyển kết quả cho nó. | Chỉ hiển thị nội dung của công cụ `content`, chẳng hạn như chuỗi thời gian từ `get-time`. |
| Hành động tiếp theo | Ứng dụng gọi `callServerTool()` thông qua host. | Mô hình hoặc người dùng gọi trực tiếp các công cụ. |
| Điều máy chủ có thể giả định | Chỉ biết tiện ích mở rộng đã được quảng bá. Host vẫn có thể quyết định không hiển thị. | Không thể giả định gì về việc hiển thị. Kết quả văn bản phải tự nó đầy đủ. |

Mọi công cụ trong ví dụ của bài học này đều trả về kết quả dạng văn bản, nên vẫn hoạt động trong
một môi trường không thể hiển thị giao diện. Ví dụ có
[bài kiểm thử máy chủ](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) sử dụng một client SDK thuần
không công bố tiện ích mở rộng giao diện, gọi mọi công cụ và kiểm tra văn bản
trong mỗi kết quả. Theo thông lệ, đừng chỉ đưa thông tin vào giao diện, và
đừng coi việc hỗ trợ giao thức `2026-07-28` là hỗ trợ MCP Apps; hãy kiểm tra
tiện ích mở rộng được khai báo thay vào đó.

## Xử lý nhập liệu người dùng

Cho đến nay, chúng ta đã thấy một thành phần có một nút khi nhấn sẽ gọi một công cụ. Hãy thử thêm các phần tử UI như trường nhập liệu và xem có thể truyền tham số đến công cụ không. Hãy triển khai chức năng FAQ. Nó hoạt động như sau:

- Có một nút và một phần tử nhập liệu để người dùng gõ từ khóa tìm kiếm ví dụ "Shipping". Điều này sẽ gọi một công cụ phía backend làm chức năng tìm kiếm trong dữ liệu FAQ.
- Một công cụ hỗ trợ tìm kiếm FAQ như đã nói.

Trước hết hãy thêm hỗ trợ cần thiết cho phía backend:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Chúng ta thấy cách ta điền vào `inputSchema` và cung cấp cho nó một schema `zod` như sau:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Trong schema trên, chúng ta khai báo có tham số đầu vào là `query` và nó là tùy chọn với giá trị mặc định là "shipping".

Ok, tiếp theo sang *mcp-app.html* để xem giao diện người dùng cần tạo ra như thế nào:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Nhãn hiển thị xác định đầu vào. Tiếp theo, hãy kết nối các sự kiện trong
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

Trong đoạn mã trên chúng ta:

- Tạo các tham chiếu đến các phần tử UI có tính tương tác.
- Xử lý sự kiện nút bấm để lấy giá trị của phần tử nhập liệu và gọi `app.callServerTool()` với `name` và `arguments` trong đó đối số truyền `query` làm giá trị.

Thực tế khi gọi `callServerTool`, nó gửi một tin nhắn đến cửa sổ cha và cửa sổ đó gọi MCP Server.

### Thử nghiệm

Thử thao tác này, giờ chúng ta sẽ thấy nội dung sau:
Các hình ảnh này minh họa ví dụ; giao diện máy chủ có thể khác nhau.

![Trường truy vấn FAQ với phản hồi đang tải và nút Nhận phản hồi FAQ](../../../../translated_images/vi/faq.f78abe6b2cc68c83.webp)

và đây là khi thử với dữ liệu nhập như "warranty"

![Truy vấn bảo hành hiển thị phản hồi bảo hành một năm và thời gian máy chủ](../../../../translated_images/vi/faq-input.3e276f1c3d7e061e.webp)

Để chạy đoạn mã này, hãy vào phần [Code section](./code/README.md)

## Kiểm thử trong Visual Studio Code

Khi máy chủ mẫu đang chạy, hãy chọn **Copilot** làm đích cho phiên VS Code
Chạy **MCP: Add Server**, chọn **HTTP**, và nhập
`http://127.0.0.1:3001/mcp`. Đặt tên cho máy chủ, sau đó chọn **Global** >
**Copilot Global**. Xem xét mọi lời nhắc về độ tin cậy trước khi chấp nhận. Xem
[tài liệu tham khảo về cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết các đích cấu hình khác.

Yêu cầu máy chủ sử dụng `get-faq` và kiểm tra chi tiết lệnh gọi công cụ. Lựa chọn của mô hình
và giao diện máy chủ có thể khác nhau:

![VS Code yêu cầu quyền chạy công cụ Search FAQ.](../../../../translated_images/vi/vscode-run.16cbab9436499f32.webp)

Ví dụ: máy chủ có thể hiển thị giao diện Câu hỏi thường gặp:

![Giao diện FAQ trong VS Code hiển thị câu trả lời về bảo hành.](../../../../translated_images/vi/vscode-ui.f2771dcfce25ca0f.webp)

## Bài tập

Tạo một trò chơi oẳn tù tì. Nó cần gồm các phần sau:

Giao diện người dùng:

- một danh sách thả xuống với các tùy chọn
- một nút để gửi lựa chọn
- một nhãn hiển thị ai chọn gì và ai thắng

Máy chủ:

- cần có công cụ oẳn tù tì nhận "choice" làm đầu vào. Nó cũng hiển thị lựa chọn máy tính và xác định người chiến thắng

## Giải pháp

[Giải pháp](./assignment/README.md)

## Tóm tắt

MCP Apps cho phép máy chủ cung cấp giao diện cùng với dữ liệu. Một host có thể
hiển thị giao diện trong iframe và chuyển tiếp các thông điệp của giao diện đó đến máy chủ.
Các thư viện dành cho JavaScript và React giúp quản lý việc giao tiếp đó.

## Những điểm chính

Đây là những gì bạn đã học được:

- MCP Apps là một tiêu chuẩn mới có thể hữu ích khi bạn muốn cung cấp cả tính năng dữ liệu và giao diện người dùng.
- Các host có thể cô lập giao diện ứng dụng trong iframe. Bản thân việc cô lập không
  thay thế việc xem xét ứng dụng, các quyền của ứng dụng và các biện pháp kiểm soát bảo mật của host.

## Kiểm tra mức độ hiểu của bạn

Chỉ đặt ứng dụng trong iframe có khiến ứng dụng an toàn để tin cậy không? Không. Hãy xem xét
ứng dụng, các quyền, cách xử lý thông điệp và cả các biện pháp kiểm soát bảo mật của máy chủ lưu trữ.

## Tiếp theo

Quay lại [lộ trình học tập](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
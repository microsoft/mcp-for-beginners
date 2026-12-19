# Gỡ lỗi bằng MCP Inspector

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Sơ cấp. **Thời lượng dự kiến:** 30–45 phút, chưa tính thời gian thiết lập.
**Điều kiện tiên quyết:** [Máy chủ đầu tiên của bạn](../01-first-server/README.md) và
[Streamable HTTP](../06-http-streaming/README.md).

**Lộ trình:** [Trước: Streamable HTTP](../06-http-streaming/README.md) |
[Tiếp theo: Bảo mật MCP](../../02-Security/README.md).

> [!NOTE]
> Các ví dụ mạng trong hướng dẫn này sử dụng phương thức truyền tải **Streamable HTTP** và
> (`--transport http`) của máy chủ, cùng với `/mcp` endpoint. Phương thức truyền tải HTTP+SSE cũ hơn
> phương thức truyền tải (`/sse` endpoint) đã bị ngừng sử dụng trong đặc tả MCP `2025-03-26`; chỉ dùng
> `--transport sse` để kiểm tra các máy chủ cũ chưa chuyển đổi.

Công cụ **MCP Inspector** là công cụ gỡ lỗi thiết yếu, cho phép bạn kiểm tra và khắc phục sự cố máy chủ MCP một cách tương tác mà không cần ứng dụng máy chủ AI hoàn chỉnh. Hãy xem nó như “Postman dành cho MCP” — công cụ cung cấp giao diện trực quan để gửi yêu cầu, xem phản hồi và hiểu cách máy chủ hoạt động.

## Bạn sẽ học được gì

Kết nối Inspector với máy chủ, kiểm tra các công cụ và phản hồi của máy chủ, đồng thời dùng thông tin lỗi
để khắc phục sự cố của một yêu cầu.

## Tại sao nên dùng MCP Inspector?

Khi xây dựng máy chủ MCP, bạn thường gặp những thách thức sau:

- **"Máy chủ của tôi có đang chạy không?"** - Inspector hiển thị trạng thái kết nối
- **"Các công cụ của tôi đã được đăng ký đúng chưa?"** - Inspector liệt kê tất cả công cụ hiện có
- **"Định dạng phản hồi là gì?"** - Inspector hiển thị đầy đủ phản hồi JSON
- **"Tại sao công cụ này không hoạt động?"** - Inspector hiển thị thông báo lỗi chi tiết

## Điều kiện tiên quyết

- Node.js 26.14.0 LTS (dùng để kiểm tra bằng dòng lệnh)
- npm (được cài kèm với Node.js)
- Một máy chủ MCP để kiểm tra (xem [Mô-đun 3.1 - Máy chủ đầu tiên](../01-first-server/README.md))

## Cài đặt

Inspector 2.17.0 bị ảnh hưởng bởi một [cảnh báo bảo mật từ upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Thay vào đó, hãy dùng bản phát hành đã vá lỗi 2.18.0.

Các lệnh này yêu cầu Inspector 2.18.0 có sẵn trong registry npm của bạn.
Nếu registry không tìm thấy phiên bản đó, hãy dùng
[hướng dẫn xây dựng từ mã nguồn](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để thay thế bằng phương án chỉ dùng CLI, thay vì dùng một phiên bản cũ hơn.

### Tùy chọn 1: Chạy bằng npx (Khuyến nghị để kiểm tra nhanh)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Tùy chọn 2: Cài đặt toàn cục

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Tùy chọn 3: Thêm vào dự án

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Thêm vào `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Kết nối với máy chủ

Chọn thế hệ giao thức **hiện đại** trong giao diện người dùng. Các lệnh CLI phải bao gồm
`--protocol-era modern`; mục tiêu chạy một lần có thể mặc định dùng giao thức cũ.
Phương án xây dựng từ mã nguồn ở trên áp dụng cho CLI, không phải giao diện web.

Để xem ví dụ cục bộ hoàn chỉnh, hãy làm theo
[hướng dẫn máy chủ TypeScript đầu tiên](../01-first-server/solution/typescript/README.md):
cài đặt và xây dựng máy chủ, sau đó dùng lệnh Inspector CLI của máy chủ để liệt kê `add`
công cụ. Các lệnh bên dưới dùng đường dẫn máy chủ giữ chỗ; hãy thay bằng đường dẫn
đến máy chủ của riêng bạn.

### Máy chủ stdio (Tiến trình cục bộ)

Dành cho máy chủ giao tiếp qua đầu vào tiêu chuẩn/và đầu ra:

Inspector khởi chạy máy chủ với môi trường tối giản, vì vậy các biến shell
không được chuyển tiếp tự động. Chỉ dùng `-e` cho các giá trị không nhạy cảm.
Với máy chủ cần thông tin xác thực, hãy dùng cơ chế thông tin xác thực an toàn
phù hợp với môi trường của bạn thay vì đưa bí mật vào các đối số.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Các đối số lệnh có thể xuất hiện trong danh sách tiến trình và lịch sử shell. Đừng
đưa thông tin xác thực thật vào dòng lệnh.

### Máy chủ Streamable HTTP (Mạng)

Dành cho máy chủ đang chạy dưới dạng dịch vụ HTTP:

1. Trước tiên, khởi động máy chủ:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Khởi chạy Inspector và kết nối:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Tổng quan giao diện Inspector

Sơ đồ khái niệm sau minh họa một phiên Inspector; đây không phải là
ảnh chụp màn hình chính xác của giao diện hiện tại:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Kiểm tra công cụ

### Liệt kê các công cụ hiện có

Lược đồ đầu vào mô tả các tham số mà một công cụ chấp nhận.

1. Nhấp vào thẻ **Công cụ** tab
2. Inspector tự động gọi `tools/list`
3. Bạn sẽ thấy tất cả công cụ đã đăng ký cùng với:
   - Tên công cụ
   - Mô tả
   - Lược đồ đầu vào (các tham số)

### Gọi một công cụ

1. Chọn một công cụ trong danh sách
2. Điền các tham số bắt buộc vào biểu mẫu
3. Nhấp vào **Chạy công cụ**
4. Xem phản hồi trong bảng kết quả

**Ví dụ: Kiểm tra công cụ máy tính**

Đây là kết quả minh họa; văn bản chính xác tùy thuộc vào máy chủ.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Gỡ lỗi lỗi công cụ

Khi một công cụ gặp lỗi, Inspector sẽ hiển thị:

Phần sau là lỗi giao thức minh họa. Một số lỗi công cụ thay vào đó
trả về kết quả công cụ có `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Các mã lỗi thường gặp:
| Mã | Ý nghĩa |
|------|---------|
| -32700 | Lỗi phân tích cú pháp (JSON không hợp lệ) |
| -32600 | Yêu cầu không hợp lệ |
| -32601 | Không tìm thấy phương thức |
| -32602 | Tham số không hợp lệ |
| -32603 | Lỗi nội bộ |

---

## Kiểm tra tài nguyên

### Liệt kê tài nguyên

URI xác định một tài nguyên; loại MIME mô tả loại nội dung mà tài nguyên
trả về, chẳng hạn như `application/json`.

1. Nhấp vào thẻ **Tài nguyên** tab
2. Inspector gọi `resources/list`
3. Bạn sẽ thấy:
   - URI tài nguyên
   - Tên và mô tả
   - Loại MIME

### Đọc tài nguyên

1. Chọn một tài nguyên
2. Nhấp vào **Đọc tài nguyên**
3. Xem nội dung được trả về

**Kết quả minh họa:** Tài nguyên và nội dung trên máy chủ của bạn sẽ khác.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Kiểm tra prompt

### Liệt kê prompt

1. Nhấp vào thẻ **Prompt** tab
2. Inspector gọi `prompts/list`
3. Xem các mẫu prompt hiện có

### Lấy prompt

1. Chọn một prompt
2. Điền mọi đối số bắt buộc
3. Nhấp vào **Lấy prompt**
4. Xem các thông điệp prompt đã kết xuất

---

## Phân tích nhật ký thông điệp

Nhật ký thông điệp hiển thị các thông điệp của giao thức MCP. `2026-07-28` không có
`initialize` bắt tay, và không cần gửi yêu cầu nào trước. Mọi máy chủ PHẢI
triển khai `server/discover`; máy khách CÓ THỂ gọi phương thức này hoặc CÓ THỂ gửi một yêu cầu thông thường
trước, vì mỗi yêu cầu đều mang theo phiên bản và khả năng riêng
trong `_meta`.

Hai bản ghi trao đổi bên dưới là **ví dụ về hai thứ tự hợp lệ**, chứ không phải quy tắc
mà Inspector hay bất kỳ máy khách nào khác phải tuân theo. Chúng đã được rút gọn: lược bỏ
siêu dữ liệu yêu cầu bắt buộc và nội dung để dễ đọc. Hãy dùng ví dụ HTTP
[thủ công đầy đủ](../08-testing/README.md#manual-testing) cho các yêu cầu thô.

**Ví dụ A: máy khách này thực hiện bước khám phá trước.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Ví dụ B: máy khách này bỏ qua bước khám phá.** `tools/list` là yêu cầu hiện đại đầu tiên
và thành công:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Bước `first-request-without-discovery` trong
[bản ghi trao đổi wire 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) kiểm tra
Ví dụ B với một máy chủ thực. Chạy bằng
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Cần chú ý điều gì

- **Yêu cầu/cặp phản hồi**: Mỗi `→` nên có một phản hồi tương ứng `←`
- **Thông báo lỗi**: Tìm `"error"` trong các phản hồi
- **Thời gian**: Khoảng trễ lớn có thể cho thấy vấn đề về hiệu năng
- **Phiên bản giao thức**: Mỗi `_meta` của yêu cầu khai báo một phiên bản từ `supportedVersions`; phiên bản không được hỗ trợ sẽ trả về lỗi `-32022`

---

## Tích hợp VS Code

Bạn có thể chạy Inspector trực tiếp từ VS Code:

### Dùng launch.json

Mở mẫu [máy chủ TypeScript đầu tiên](../01-first-server/solution/typescript/README.md)
làm không gian làm việc của VS Code. Các cấu hình sau sử dụng
`build/index.js`; trước tiên hãy xây dựng mẫu.

Trước tiên, tạo một `MCP_INSPECTOR_API_TOKEN` ngẫu nhiên mới trong môi trường
dùng để khởi chạy VS Code. Ví dụ, trong shell có sẵn Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Khởi chạy VS Code từ môi trường đó để các tác vụ và cấu hình khởi chạy
kế thừa cùng giá trị. Đừng chia sẻ token.

Thêm vào `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Dùng Tasks

Thêm vào `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Tác vụ và trình duyệt dùng cùng một token được cung cấp qua môi trường. Tác vụ tắt
cửa sổ trình duyệt riêng của Inspector; mục `endsPattern` chờ thông báo sẵn sàng từ dịch vụ web. Giữ kín token và URL cục bộ.
Giữ kín token và URL cục bộ.

---

## Các tình huống gỡ lỗi thường gặp

### Tình huống 1: Không thể kết nối với máy chủ

**Triệu chứng:** Inspector hiển thị “Đã ngắt kết nối” hoặc bị treo ở trạng thái “Đang kết nối...”

**Danh sách kiểm tra:**
1. ✅ Lệnh máy chủ có chính xác không?
2. ✅ Tất cả phần phụ thuộc đã được cài đặt chưa?
3. ✅ Đường dẫn máy chủ là tuyệt đối hay tương đối với thư mục hiện tại?
4. ✅ Các biến môi trường bắt buộc đã được thiết lập chưa?

**Các bước gỡ lỗi:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Tình huống 2: Công cụ không xuất hiện

**Triệu chứng:** Thẻ Công cụ hiển thị danh sách trống

**Nguyên nhân có thể:**
1. Công cụ chưa được đăng ký trong quá trình khởi tạo máy chủ
2. Máy chủ gặp sự cố sau khi khởi động
3. `tools/list` trình xử lý trả về mảng rỗng

**Các bước gỡ lỗi:**
1. Kiểm tra nhật ký thông điệp để tìm `tools/list` phản hồi
2. Thêm ghi nhật ký vào mã đăng ký công cụ
3. Xác minh rằng `@mcp.tool()` các decorator hiện diện (Python)

### Tình huống 3: Công cụ trả về lỗi

**Triệu chứng:** Lệnh gọi công cụ trả về phản hồi lỗi

**Cách tiếp cận khi gỡ lỗi:**
1. Đọc kỹ thông báo lỗi
2. Kiểm tra kiểu tham số có khớp với lược đồ không
3. Thêm khối try/catch với thông báo lỗi chi tiết
4. Kiểm tra nhật ký máy chủ để tìm dấu vết ngăn xếp

**Ví dụ xử lý lỗi được cải thiện:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Tình huống 4: Nội dung tài nguyên trống

**Triệu chứng:** Tài nguyên được trả về nhưng nội dung trống hoặc null

**Danh sách kiểm tra:**
1. ✅ Đường dẫn tệp hoặc URI chính xác
2. ✅ Máy chủ có quyền đọc tài nguyên
3. ✅ Nội dung tài nguyên được trả về chính xác

---

## Các tính năng nâng cao của Inspector

### Tiêu đề tùy chỉnh (HTTP và SSE)

Các lệnh này dùng token giữ chỗ. Tránh truyền thông tin xác thực thật trên
dòng lệnh, nơi các tiến trình khác hoặc lịch sử shell có thể làm lộ chúng.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Dấu vết ngăn xếp cho lỗi Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (hoặc `DEBUG`) khiến Inspector in toàn bộ dấu vết ngăn xếp khi gặp lỗi. Để xem máy chủ đang làm gì, hãy xem đầu ra stderr của máy chủ; Inspector hiển thị đầu ra này trong giao diện web, cùng với các thông điệp trong bảng lịch sử.

### Ghi lại phiên

Inspector có thể xuất nhật ký thông điệp để phân tích sau:
1. Nhấp vào **Xuất nhật ký** trong bảng thông điệp
2. Lưu tệp JSON
3. Trước khi chia sẻ, hãy xóa thông tin xác thực, token, dữ liệu cá nhân và thông tin
   nhạy cảm khác khỏi nhật ký.

---

## Các phương pháp hay nhất

1. **Kiểm tra sớm và thường xuyên** - Dùng Inspector trong quá trình phát triển, không chỉ khi xảy ra sự cố
2. **Bắt đầu đơn giản** - Kiểm tra khả năng kết nối cơ bản trước khi gọi các công cụ phức tạp
3. **Kiểm tra lược đồ** - Nhiều lỗi xuất phát từ việc kiểu tham số không khớp
4. **Đọc thông báo lỗi** - Lỗi MCP thường mô tả rõ vấn đề
5. **Luôn mở Inspector** - Công cụ giúp phát hiện vấn đề trong quá trình phát triển

---

## Tóm tắt

Inspector giúp bạn khám phá và gọi các tính năng của máy chủ cũng như điều tra
phản hồi. Hãy dùng chế độ giao thức hiện đại cho các ví dụ trong bài học này.

## Kiểm tra mức độ hiểu bài

1. Inspector hiển thị gì khi bạn liệt kê các công cụ?
2. Một lần gọi công cụ cục bộ thành công có chứng minh rằng triển khai từ xa an toàn không?

Danh sách công cụ mô tả các công cụ hiện có trên máy chủ. Một lần gọi thành công giúp
kiểm tra hành vi, nhưng không xác lập tính bảo mật của một triển khai từ xa.

## Tiếp theo là gì

Tiếp tục đến bài [Bảo mật MCP](../../02-Security/README.md). Sau đó tìm hiểu lần lượt
[xác thực đơn giản](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), và
[bảo mật Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Sau đó, quay lại phần [kiểm thử](../08-testing/README.md) và
[triển khai](../09-deployment/README.md).

---

## Tài nguyên bổ sung

- [Kho lưu trữ GitHub MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Đặc tả MCP - Thông điệp giao thức](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Đặc tả JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
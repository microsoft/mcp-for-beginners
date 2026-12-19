# Thiết lập các ứng dụng máy chủ MCP phổ biến

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Người mới bắt đầu; không bắt buộc. **Thời gian dự kiến:** 45–90 phút, không bao gồm
việc thiết lập. **Điều kiện tiên quyết:** [Máy chủ đầu tiên của bạn](../01-first-server/README.md).

**Lộ trình tùy chọn:** Từ [máy chủ đầu tiên của bạn](../01-first-server/README.md);
sau đó quay lại [lộ trình học tập](../README.md#your-learning-path).

> [!NOTE]
> Các ví dụ HTTP trong hướng dẫn này sử dụng phương thức truyền tải **Streamable HTTP** được cung cấp tại
> điểm cuối của máy chủ `/mcp` điểm cuối (ví dụ `http://localhost:8080/mcp`).
> Phương thức truyền tải HTTP+SSE cũ (`/sse` điểm cuối) đã bị loại bỏ trong đặc tả MCP
> `2025-03-26`; chỉ sử dụng cho các máy chủ cũ chưa chuyển đổi.
> Các `localhost` ví dụ chỉ dùng cục bộ. Máy chủ từ xa cần HTTPS và
> cơ chế xác thực và ủy quyền phù hợp.

Hướng dẫn này trình bày cách cấu hình và sử dụng máy chủ MCP với các ứng dụng máy chủ AI phổ biến
mỗi ứng dụng máy chủ có cách cấu hình riêng. Hãy xem
tài liệu để biết ứng dụng hỗ trợ phiên bản giao thức và tính năng của máy chủ hay không.

## Bạn sẽ học được gì

Xác định máy chủ và các ứng dụng khách MCP của máy chủ đó, chọn kết nối cục bộ hoặc HTTP, và
xem xét các quyền mà máy chủ cần trước khi kết nối.

## Máy chủ MCP là gì?

Một **máy chủ MCP** là một ứng dụng AI tạo ứng dụng khách MCP cho mỗi
máy chủ mà ứng dụng kết nối. Máy chủ là giao diện bạn sử dụng; các ứng dụng khách
trao đổi thông điệp với máy chủ, nơi cung cấp công cụ và dữ liệu.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Điều kiện tiên quyết

- Một máy chủ MCP để kết nối (xem [Mô-đun 3.1 - Máy chủ đầu tiên](../01-first-server/README.md))
- Ứng dụng máy chủ đã được cài đặt trên hệ thống của bạn
- Hiểu biết cơ bản về các tệp cấu hình JSON

---

## 1. Claude Desktop

**Claude Desktop** là ứng dụng máy tính chính thức của Anthropic, hỗ trợ MCP nguyên bản.

### Cài đặt Claude Desktop

1. Tải Claude Desktop từ [claude.ai/tải xuống](https://claude.ai/download)
2. Cài đặt và đăng nhập bằng tài khoản Anthropic của bạn

### Cấu hình Claude Desktop

Claude Desktop sử dụng tệp cấu hình JSON để xác định máy chủ MCP.
Các đường dẫn và tên máy chủ ví dụ bên dưới chỉ là phần giữ chỗ; hãy thay chúng bằng
lệnh cho các máy chủ bạn đã cài đặt. Xem lại từng lệnh trước khi chạy.

**Vị trí tệp cấu hình:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Cấu hình mẫu:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Tùy chọn cấu hình

| Trường | Mô tả | Ví dụ |
|-------|-------------|---------|
| `command` | Tệp thực thi cần chạy | `"python"`, `"node"`, `"npx"` |
| `args` | Đối số dòng lệnh | `["-m", "my_server"]` |
| `env` | Biến môi trường | `{"API_KEY": "xxx"}` |
| `cwd` | Thư mục làm việc | `"/path/to/server"` |

> **Máy chủ từ xa:** `claude_desktop_config.json` khởi chạy các máy chủ cục bộ (stdio)
> . Để kết nối Claude Desktop với máy chủ Streamable HTTP từ xa, hãy mở
> **Cài đặt → Trình kết nối → Thêm trình kết nối tùy chỉnh** và nhập
> `https://.../mcp` URL của máy chủ. Xem [Kết nối với máy chủ MCP từ xa](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Kiểm tra thiết lập

1. Lưu tệp cấu hình
2. Khởi động lại hoàn toàn Claude Desktop (thoát rồi mở lại)
3. Mở cuộc trò chuyện mới
4. Tìm biểu tượng 🔌 cho biết máy chủ đã kết nối
5. Thử yêu cầu Claude sử dụng một trong các công cụ của bạn

### Khắc phục sự cố Claude Desktop

**Máy chủ không xuất hiện:**
- Kiểm tra cú pháp tệp cấu hình bằng trình xác thực JSON
- Đảm bảo đường dẫn lệnh chính xác
- Kiểm tra nhật ký Claude Desktop: Trợ giúp → Hiển thị nhật ký

**Máy chủ gặp sự cố khi khởi động:**
- Trước tiên, hãy kiểm tra máy chủ thủ công trong terminal
- Kiểm tra xem các biến môi trường đã được đặt chính xác chưa
- Đảm bảo tất cả các phần phụ thuộc đã được cài đặt

---

## 2. VS Code với GitHub Copilot

VS Code hỗ trợ MCP thông qua các phần mở rộng GitHub Copilot Chat.

### Điều kiện tiên quyết cho VS Code

1. Đã cài đặt VS Code 1.99 trở lên
2. Đã cài đặt phần mở rộng GitHub Copilot
3. Đã cài đặt phần mở rộng GitHub Copilot Chat

### Cấu hình VS Code

Đối với phiên Copilot mới, hãy làm theo [bài học VS Code](../04-vscode/README.md)
và sử dụng cấu hình Copilot nguyên bản. Các ví dụ bên dưới dùng định dạng cũ do
trình biên tập quản lý cho Local harness đã lỗi thời; các mục hiện có đủ điều kiện
có thể được chuyển tiếp đến Copilot. Xem [tài liệu tham khảo cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết các định dạng và giới hạn khác nhau.

**Cấu hình workspace cũ** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Sử dụng `"type": "http"` cho các máy chủ dùng phương thức truyền tải Streamable HTTP, và `"type": "sse"` chỉ dành cho các máy chủ vẫn dùng phương thức truyền tải HTTP+SSE cũ.

**Cấu hình người dùng cũ:** các mục người dùng do trình biên tập quản lý dùng cùng
`servers` định dạng, ví dụ:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Xem [Sử dụng máy chủ MCP trong VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) để biết tất cả các tùy chọn.

### Sử dụng MCP trong VS Code

1. Mở phiên trò chuyện và chọn **Copilot** làm mục tiêu phiên.
2. Chọn **Cấu hình công cụ** trong ô nhập trò chuyện để xem các công cụ MCP và bật hoặc tắt chúng
3. Dùng ngôn ngữ tự nhiên để gọi công cụ: "Tính 25 * nhân 48 bằng máy tính"

### Khắc phục sự cố VS Code

**Máy chủ MCP không tải:**
- Kiểm tra bảng Output → "MCP" để xem nhật ký lỗi
- Tải lại cửa sổ: Ctrl+Shift+P → "Developer: Reload Window"
- Trước tiên, xác minh máy chủ chạy độc lập

---

## 3. Cursor

**Cursor** là trình biên tập mã ưu tiên AI với hỗ trợ MCP tích hợp sẵn.

### Cài đặt Cursor

1. Tải Cursor từ [cursor.com](https://cursor.com)
2. Cài đặt và đăng nhập

### Cấu hình Cursor

Cursor sử dụng định dạng cấu hình tương tự Claude Desktop.

**Vị trí tệp cấu hình:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Cấu hình mẫu:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Mục `github` sử dụng máy chủ MCP từ xa chính thức của GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); gói npm cũ `@modelcontextprotocol/server-github` đã bị lưu trữ và không còn được duy trì. `${env:GITHUB_PAT}` đọc mã truy cập cá nhân GitHub từ môi trường của bạn, vì vậy mã thông báo không được lưu trong tệp.

### Sử dụng MCP trong Cursor

1. Mở cuộc trò chuyện AI của Cursor (Ctrl+L / Cmd+L)
2. Các công cụ MCP tự động xuất hiện trong gợi ý
3. Yêu cầu AI thực hiện tác vụ bằng các máy chủ đã kết nối

---

## 4. Cline

**Cline** là tác nhân lập trình mã nguồn mở chạy dưới dạng phần mở rộng VS Code, phần bổ trợ JetBrains và công cụ dòng lệnh. Cả ba đều dùng chung hỗ trợ MCP. Các phần bên dưới sử dụng CLI.

### Cài đặt Cline

```bash
npm install -g cline
```

### Cấu hình Cline

Trước tiên, đăng nhập hoặc cấu hình nhà cung cấp mô hình:

```bash
cline auth
```

Thêm máy chủ MCP bằng trình hướng dẫn tương tác. Với máy chủ stdio, mọi thứ sau `--` là lệnh và đối số của lệnh đó; máy chủ từ xa cần phương thức truyền tải và URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Trình hướng dẫn cần một terminal tương tác (TTY).

### Sử dụng Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Xem `cline --help` và [cline.bot](https://cline.bot) để biết tất cả các tùy chọn.

---

## 5. Windsurf

**Windsurf** là một trình biên tập mã khác dùng AI, có hỗ trợ MCP.

### Cấu hình Windsurf

Windsurf hiện là một phần của Devin Desktop, và cách thiết lập MCP đã thay đổi. Máy chủ MCP được cấu hình trong tệp `mcp_config.json` cho một dự án (được đưa vào kho lưu trữ) hoặc cho người dùng của bạn. Vị trí và định dạng tệp được mô tả trong [tài liệu MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Ứng dụng hỗ trợ các phương thức truyền tải stdio, Streamable HTTP và SSE.

---

## So sánh các loại phương thức truyền tải

Kiểm tra tài liệu hiện hành của ứng dụng máy chủ để biết các phương thức truyền tải và phiên bản giao thức
được hỗ trợ. MCP định nghĩa hai phương thức truyền tải tiêu chuẩn:

- **stdio** (đầu vào tiêu chuẩn/đầu ra) kết nối máy chủ với một tiến trình cục bộ do máy chủ khởi chạy.
- **Streamable HTTP** có thể kết nối với máy chủ cục bộ hoặc từ xa (điểm cuối thường
  `/mcp`).

HTTP+SSE cũ (`/sse`) đã lỗi thời. Một số ứng dụng máy chủ vẫn chấp nhận phương thức này cho các máy chủ
cũ, nhưng máy chủ mới nên sử dụng Streamable HTTP.

---

## Khắc phục sự cố thường gặp

### Máy chủ không khởi động

1. **Trước tiên, hãy kiểm tra máy chủ thủ công:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Kiểm tra đường dẫn lệnh:**
   - Ưu tiên sử dụng đường dẫn tuyệt đối
   - Đảm bảo tệp thực thi nằm trong PATH

3. **Xác minh các phần phụ thuộc:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Máy chủ kết nối nhưng công cụ không hoạt động

1. **Kiểm tra nhật ký máy chủ** - Hầu hết ứng dụng máy chủ đều có tùy chọn ghi nhật ký
2. **Xác minh việc đăng ký công cụ** - Dùng MCP Inspector để kiểm tra
3. **Kiểm tra quyền** - Một số công cụ cần quyền truy cập/mạng

### Biến môi trường không được truyền

- Một số ứng dụng máy chủ lọc biến môi trường
- Dùng trường cấu hình `env` một cách rõ ràng
- Tránh lưu dữ liệu nhạy cảm trong tệp cấu hình (dùng giải pháp quản lý bí mật)

---

## Các biện pháp bảo mật tốt nhất

1. **Không bao giờ đưa khóa API** vào tệp cấu hình
2. **Sử dụng biến môi trường** cho dữ liệu nhạy cảm
3. **Giới hạn quyền của máy chủ** chỉ ở mức cần thiết
4. **Xem xét mã máy chủ** trước khi cấp quyền truy cập vào hệ thống của bạn
5. **Sử dụng danh sách cho phép** để kiểm soát quyền truy cập hệ thống tệp và mạng

## Kiểm tra mức độ hiểu bài

Vì sao cần xem xét máy chủ trước khi thêm vào ứng dụng máy chủ? Các công cụ của máy chủ có thể truy cập
tệp hoặc mạng bằng những quyền được cấp trên máy của bạn.

## Tóm tắt

Máy chủ MCP kết nối với từng máy chủ thông qua một ứng dụng khách. Chọn phương thức truyền tải
được cả hai bên hỗ trợ và xem xét quyền của máy chủ trước khi kết nối.

---

## Tiếp theo là gì

Quay lại [lộ trình học tập](../README.md#your-learning-path). Để xem thêm
tài liệu liên quan, hãy xem [MCP Inspector](../13-mcp-inspector/README.md),
[máy chủ đầu tiên của bạn](../01-first-server/README.md), hoặc
[các chủ đề nâng cao](../../05-AdvancedTopics/README.md).

---

## Tài nguyên bổ sung

- [Tài liệu MCP của Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Sử dụng máy chủ MCP trong VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Đặc tả MCP - Phương thức truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Tài liệu MCP của Cursor](https://cursor.com/docs/context/mcp)
- [Danh mục máy chủ MCP chính thức](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Ví dụ cấu hình VS Code

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cấu hình máy chủ cục bộ cho Copilot trong VS Code, rồi so sánh định dạng cũ do trình soạn thảo quản lý
với định dạng cấu hình.

## Bạn sẽ học được gì

Thêm máy chủ stdio và kiểm tra kết quả của lệnh gọi công cụ.

## Điều kiện tiên quyết

Sử dụng VS Code cùng Copilot và [máy chủ đầu tiên bằng TypeScript](../../01-first-server/solution/typescript/README.md)
được xây dựng trong bản sao đầy đủ của kho lưu trữ.

## Thiết lập Copilot hiện tại

Tạo [máy chủ đầu tiên bằng TypeScript](../../01-first-server/solution/typescript/README.md).
Trong phiên Copilot, chạy **MCP: Add Server**, chọn **Command (stdio)**,
và nhập `node` theo sau là đường dẫn tuyệt đối đến tệp đã biên dịch `build/index.js`.
Đặt tên cho máy chủ `hello-mcp` và chọn **Global** > **Copilot Global**. Yêu cầu Copilot
sử dụng công cụ của nó `add` và kiểm tra kết quả công cụ. Xem [bài học](../README.md)
để biết các bước đầy đủ.

## Ví dụ cấu hình cũ

Cấu hình dưới đây là ví dụ cũ do trình soạn thảo quản lý dành cho
Local harness đã lỗi thời. Các mục đủ điều kiện có thể được chuyển tiếp đến Copilot, nhưng
lời nhắc đầu vào chỉ dành cho Local trong ví dụ .NET thì không thể. Xem
[tài liệu tham khảo về cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
trước khi sử dụng lại.

### mcp.json cũ do trình soạn thảo quản lý

Đây là tệp bạn có thể dùng làm tài liệu tham khảo, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Sao chép tệp vào một `.vscode` thư mục trong không gian làm việc mà bạn mở bằng VS Code.

Thay đổi mục máy chủ nếu cần để trỏ đến máy chủ của bạn, bao gồm cả lệnh đầy đủ để chạy máy chủ. Hãy dùng đường dẫn tuyệt đối hoặc `${workspaceFolder}`: đường dẫn tương đối như `build/index.js` chỉ hoạt động khi không gian làm việc bạn đã mở chính là thư mục của máy chủ.

Trong tệp ví dụ được nhắc đến ở trên, mục máy chủ trông như sau. Tệp giả định rằng bạn đã mở kho lưu trữ này làm không gian làm việc và khởi chạy máy chủ TypeScript từ [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), vì vậy trước tiên hãy biên dịch máy chủ đó:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Bạn có thể cần nhập thư mục gốc của kho lưu trữ GitHub; có thể lấy đường dẫn này từ lệnh `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Mục node.js tương ứng với việc chạy `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Mục .NET cũng hoạt động với `${workspaceFolder}` thay cho `${input:repository-root}` khi bạn đã mở kho lưu trữ làm không gian làm việc.

- Hãy sửa mục máy chủ này cho phù hợp với vị trí tệp máy chủ của bạn hoặc với những gì cần thiết để khởi chạy máy chủ, tùy theo môi trường chạy và vị trí máy chủ bạn chọn.

## Sử dụng các tính năng của máy chủ cũ

- Nhấp vào biểu tượng `play` sau khi bạn thêm *mcp.json* vào thư mục *.vscode* ,

    Bạn sẽ thấy biểu tượng công cụ thay đổi để hiển thị số lượng công cụ khả dụng tăng lên. Biểu tượng công cụ nằm ngay phía trên ô trò chuyện trong GitHub Copilot.

## Chạy công cụ trong giao diện cũ

- Nhập lời nhắc vào cửa sổ trò chuyện, phù hợp với mô tả công cụ của bạn. Ví dụ: để kích hoạt công cụ `add` hãy nhập nội dung như "cộng 3 vào 20".

    Bạn sẽ thấy một công cụ xuất hiện phía trên hộp văn bản trò chuyện, cho biết bạn có thể chọn để chạy công cụ như minh họa sau:

    ![Giao diện trò chuyện cũ yêu cầu phê duyệt để chạy công cụ cộng.](../../../../../translated_images/vi/vscode-agent.d5a0e0b897331060.webp)

    Chọn công cụ sẽ cho kết quả dạng số là "23" nếu lời nhắc của bạn giống như ví dụ trước.

## Khắc phục sự cố

Nếu Copilot không thể khởi động máy chủ, hãy kiểm tra xem máy chủ đã được biên dịch chưa và
đường dẫn tuyệt đối đã cấu hình có trỏ đến `build/index.js`.

## Kiểm tra mức độ hiểu bài

là gì `${workspaceFolder}` trong ví dụ do trình soạn thảo quản lý? Đó là
thư mục bạn đã mở trong VS Code, vì vậy đường dẫn máy chủ phải tương đối với thư mục đó. Cấu hình Copilot gốc sử dụng định dạng khác.
Thư mục cấu hình Copilot gốc sử dụng định dạng khác.

## Tóm tắt

Thiết lập Copilot hiện tại và cấu hình cũ do trình soạn thảo quản lý sử dụng các
định dạng khác nhau để đăng ký máy chủ.

## Tiếp theo

Tiếp tục với [phương thức truyền tải stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
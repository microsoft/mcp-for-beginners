# Chạy mẫu này

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ứng dụng khách này sử dụng một mô hình ngôn ngữ lớn (LLM) từ một nhà cung cấp: ứng dụng liệt kê các
công cụ của máy chủ MCP, chuyển chúng cho mô hình và gọi công cụ mà mô hình chọn.

## Bạn sẽ học được gì

Chuyển định nghĩa công cụ MCP cho mô hình và thực thi công cụ mà mô hình đã chọn.

## Điều kiện tiên quyết

Bạn cần [Node.js](https://nodejs.org/) 26.14.0 LTS và một bản triển khai mô hình trong
Microsoft Foundry (Azure OpenAI). Hãy dùng một bản phát hành Node.js LTS được hỗ trợ.
Chạy các lệnh bên dưới từ thư mục này. Các yêu cầu đến nhà cung cấp có thể phát sinh chi phí.

## -1- Cài đặt các phần phụ thuộc

```bash
npm ci
```

## -2- Cấu hình Microsoft Foundry

Để kiểm tra ngoại tuyến, hãy chạy `npm test`. Lệnh này xây dựng mẫu, mô phỏng điểm cuối mô hình
trên localhost và kiểm tra việc phê duyệt cũng như từ chối khi không có tương tác. Việc này
không xác minh bản triển khai Microsoft Foundry đang hoạt động.

Triển khai một mô hình đang hoạt động, chẳng hạn như `gpt-5.1` trong Microsoft Foundry, sau đó đặt:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Trong PowerShell, hãy đặt các giá trị tương tự bằng:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Thay các phần giữ chỗ bằng giá trị của riêng bạn. `AZURE_OPENAI_DEPLOYMENT` là
tên bản triển khai, có thể khác với tên mô hình. Đừng commit khóa.
Nhà cung cấp nhận được lời nhắc và phần mô tả công cụ. Hãy dùng các ví dụ không chứa thông tin nhạy cảm
và xem lại chính sách xử lý dữ liệu của nhà cung cấp.

## -3- Xây dựng mẫu

```bash
npm run build
```

## -4- Chạy ứng dụng khách

```sh
npm run client
```

Ứng dụng khách khởi chạy máy chủ (`build/index.js`) qua đầu vào tiêu chuẩn và
đầu ra (stdio) rồi thoát khi hoàn tất. Bạn sẽ thấy kết quả tương tự như sau:
Nếu mô hình chọn một công cụ, hãy xem lại tên và đối số của công cụ đó rồi nhập `y` để
phê duyệt. Việc từ chối hoặc đầu vào không tương tác sẽ khiến thao tác bị từ chối an toàn. Mô hình có thể
phản hồi mà không chọn công cụ nào.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Mẫu này in kết quả của công cụ; nó không gửi kết quả đó lại cho
mô hình để tạo câu trả lời cuối cùng. Nhật ký bao gồm đối số và kết quả của công cụ, vì vậy hãy dùng
đầu vào không nhạy cảm và xem lại nhật ký trước khi chia sẻ.

## Khắc phục sự cố

Nếu ứng dụng khách báo rằng `AZURE_OPENAI_ENDPOINT` và
`AZURE_OPENAI_API_KEY` là bắt buộc, hãy đặt cả hai trong cửa sổ dòng lệnh nơi bạn chạy
ứng dụng khách. Nếu không tìm thấy bản triển khai, hãy kiểm tra điểm cuối và
`AZURE_OPENAI_DEPLOYMENT` đối chiếu với bản triển khai Foundry của bạn.

## Kiểm tra mức độ hiểu bài

Bài kiểm tra ngoại tuyến có chứng minh bản triển khai Foundry của bạn hoạt động không? Không. Bài kiểm tra mô phỏng
điểm cuối mô hình và không kiểm tra quyền truy cập đám mây.

## Tóm tắt

Mô hình chọn một công cụ và ứng dụng khách MCP thực thi công cụ đó.

## Tiếp theo

Tiếp tục với [sử dụng máy chủ trong VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
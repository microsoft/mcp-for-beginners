# Chạy mẫu này

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Bạn sẽ học được gì

Khởi động máy chủ và kiểm tra công cụ, tài nguyên cũng như lời nhắc của máy chủ.

## Điều kiện tiên quyết

Bạn cần [Node.js](https://nodejs.org/) 26.14.0 LTS, bao gồm `npm` và `npx`. Hãy sử dụng một bản phát hành LTS được hỗ trợ.
Mẫu này đi kèm với [máy chủ đầu tiên của bạn](../../README.md). Mẫu này cung cấp một
công cụ cộng, tài nguyên lời chào và lời nhắc đánh giá mã. Chạy các lệnh
bên dưới từ thư mục này.

## Các khái niệm

Công cụ thực hiện một hành động, tài nguyên cung cấp dữ liệu và lời nhắc cung cấp một
thông điệp có thể tái sử dụng. Stdio truyền tải thông điệp MCP qua các luồng tiêu chuẩn
đầu vào và đầu ra của một tiến trình.

## -1- Cài đặt các phần phụ thuộc

```bash
npm ci
```

## -2- Biên dịch mẫu

```bash
npm run build
```

Lệnh này biên dịch `src/index.ts` thành `build/index.js`.

## -3- Chạy mẫu

```bash
npm start
```

Máy chủ sử dụng phương thức truyền tải stdio, vì vậy máy chủ không in gì và chờ một ứng dụng khách trên stdin. Nhấn `Ctrl+C` để dừng máy chủ.

## -4- Kiểm thử mẫu

Bạn không cần giữ máy chủ từ bước 3 chạy: inspector sẽ tự khởi chạy một bản sao của máy chủ. Chạy lệnh sau:

```bash
npm run inspector
```

Lệnh này sẽ khởi động một máy chủ web với giao diện trực quan cho phép bạn kiểm thử mẫu.

Sau khi kết nối với máy chủ:

- thử liệt kê các công cụ và chạy `add`, với các đối số 2 và 4, bạn sẽ thấy kết quả là 6.
- đi đến mục tài nguyên và mẫu tài nguyên rồi chọn `greeting`, nhập một tên và bạn sẽ thấy lời chào có tên mình đã cung cấp.
- đi đến mục lời nhắc và chọn `review-code`, nhập một đoạn mã và bạn sẽ thấy lời nhắc yêu cầu đánh giá đoạn mã đó.

### Kiểm thử ở chế độ CLI

Inspector bạn vừa chạy là một ứng dụng Node.js. Bạn cũng có thể khởi chạy ứng dụng ở chế độ CLI bằng cách chạy lệnh sau:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Lệnh này liệt kê các công cụ của máy chủ. Kết quả bao gồm một `add` công cụ có các đầu vào kiểu số
`a` và `b` , tương tự như sau; có thể xuất hiện thêm siêu dữ liệu:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Để gọi một công cụ, hãy nhập:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Văn bản trả về bao gồm `3`, tương tự như sau; có thể xuất hiện thêm siêu dữ liệu
:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Để đọc tài nguyên lời chào, hãy nhập:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Nội dung trả về bao gồm lời chào, tương tự như sau; có thể xuất hiện thêm
siêu dữ liệu:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Đọc thêm về [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Khắc phục sự cố

Nếu kho đăng ký npm của bạn không tìm thấy Inspector 2.18.0, hãy dùng
[hướng dẫn biên dịch từ mã nguồn](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để thay vào đó biên dịch CLI. CLI được biên dịch từ mã nguồn tách biệt với giao diện web.

## Kiểm tra mức độ hiểu bài

Inspector có cần máy chủ từ bước 3 tiếp tục chạy không? Không. Inspector
tự khởi động máy chủ của mình.

## Tóm tắt

Máy chủ cung cấp một công cụ, một mẫu tài nguyên và một lời nhắc qua stdio.

## Tiếp theo là gì

Tiếp tục với [ứng dụng khách đầu tiên của bạn](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
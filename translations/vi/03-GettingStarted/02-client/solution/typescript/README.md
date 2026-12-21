# Chạy mẫu này

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một máy khách khởi động và giao tiếp với máy chủ MCP cục bộ.

## Bạn sẽ học được gì

Lấy một lời nhắc, đọc một tài nguyên và gọi một công cụ.

## Điều kiện tiên quyết

Bạn cần [Node.js](https://nodejs.org/) 26.14.0 LTS. Hãy dùng một bản phát hành LTS còn được hỗ trợ.
Mẫu này đi kèm với [bài học về máy khách](../../README.md).
Chạy các lệnh dưới đây từ thư mục này.

## -1- Cài đặt các phần phụ thuộc

```bash
npm ci
```

## -2- Biên dịch mẫu

```bash
npm run build
```

Lệnh này biên dịch máy chủ (`src/index.ts`) và máy khách (`src/client.ts`)
thành `build/`.

## -3- Chạy máy khách

```sh
npm run client
```

Máy khách khởi động máy chủ thông qua đầu vào và đầu ra tiêu chuẩn (stdio), vì vậy bạn
không cần mở một cửa sổ dòng lệnh riêng cho máy chủ. Nó nhận một lời nhắc ((một thông điệp có thể tái sử dụng)),
liệt kê các mẫu tài nguyên ((các mẫu cho địa chỉ tài nguyên)), đọc
`greeting://hello` tài nguyên, gọi `add` công cụ, rồi thoát.

Bạn sẽ thấy kết quả tương tự như sau:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Kết quả của công cụ có thể bao gồm siêu dữ liệu bổ sung.

## Khắc phục sự cố

Nếu máy khách không tìm thấy máy chủ, trước tiên hãy chạy `npm ci` và `npm run build` trong thư mục này
trước. Máy khách khởi chạy `build/index.js` chính nó.

## Kiểm tra mức độ hiểu bài

Bạn có cần mở một cửa sổ dòng lệnh riêng cho máy chủ không? Không. Máy khách khởi động máy chủ stdio.

## Tóm tắt

Máy khách khởi động máy chủ, dùng lời nhắc, tài nguyên và công cụ của máy chủ, rồi đóng máy chủ.

## Tiếp theo là gì

Tiếp tục với [bài học về máy khách LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
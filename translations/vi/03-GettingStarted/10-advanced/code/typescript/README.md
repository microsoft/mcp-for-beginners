# Trình xử lý công cụ cấp thấp

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy máy chủ cục bộ với registry công cụ có kiểu và trình xử lý yêu cầu cấp thấp.

## Bạn sẽ học được

Liệt kê các công cụ và xác thực đối số trước khi gọi trình xử lý.

## Điều kiện tiên quyết

Sử dụng Node.js 26.14.0 LTS và SDK mô-đun 2.4.0. Ví dụ này duy trì một registry công cụ có kiểu
và cài đặt các trình xử lý phương thức chuỗi cấp thấp cho `tools/list`
và `tools/call` đến `McpServer.server`. Zod xác thực đối số trước khi
các hàm callback chạy; SDK bổ sung lớp bao yêu cầu và phản hồi hiện đại.
Trước tiên, hãy xem [bài học nâng cao về máy chủ](../../README.md) này.

## Cài đặt, biên dịch và chạy

Từ thư mục này:

```sh
npm ci
npm run build
npm start
```

Máy chủ ghi thông tin chẩn đoán khởi động vào stderr và chờ JSON-RPC trên
stdin. Không có gì xuất hiện trên stdout không có nghĩa là đã xảy ra lỗi. Dừng máy chủ bằng **Ctrl+C**.

## Kiểm thử

```sh
npm test
```

Bài kiểm thử biên dịch ví dụ, kiểm tra các hàm callback số học và lược đồ JSON,
đồng thời gọi cả hai công cụ thông qua ứng dụng khách SDK chính thức được ghim ở phiên bản `2026-07-28`.

Với Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Danh sách chứa `add` và `subtract`, mỗi công cụ đều yêu cầu giá trị số `a` và `b`.
Lệnh gọi trả về kết quả văn bản chứa câu trả lời của hàm callback `3`.
Kết quả công cụ cũng bao gồm các đối số đã cung cấp; hãy dùng các giá trị không nhạy cảm
khi thử ví dụ.

Dùng `--tool-name add2` để thử một công cụ không xác định, hoặc `--tool-arg a=1 c=2`
để bỏ qua đối số bắt buộc `b`. Inspector có thể từ chối tên không xác định trước khi điều phối;
một lệnh gọi trực tiếp sẽ đến được kết quả `isError: true` của máy chủ. Đối số không hợp lệ
trả về lỗi công cụ kèm thông báo chẩn đoán của Zod, chứ không trả về kết quả
phép tính số học thành công.

Xem [bộ kiểm thử giao thức dùng chung](../../../tests/javascript/README.md) để biết các bước kiểm tra
giao thức thô và phương án dự phòng Inspector dùng nguồn chính thức khi registry
không có bản phát hành đã ghim.

## Khắc phục sự cố

Nếu một lệnh không tìm thấy tệp hoặc gói đã biên dịch, hãy chạy `npm ci` và
`npm run build` trong thư mục này trước khi thử lại.

## Kiểm tra mức độ hiểu bài

Điều gì xảy ra khi bên gọi bỏ qua một đối số bắt buộc? Bộ xác thực sẽ báo
lỗi công cụ thay vì trả về kết quả phép tính số học.

## Tóm tắt

Registry mô tả các công cụ và xác thực đối số của chúng trước khi điều phối.

## Tiếp theo

Quay lại [bài học nâng cao về máy chủ](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
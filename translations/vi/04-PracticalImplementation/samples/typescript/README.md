# Máy chủ thực hành TypeScript

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`, và Zod
`4.6.7`. Đây là một lựa chọn trong
[bài học triển khai thực tế](../../README.md), ước tính 60–120
phút, không tính thời gian thiết lập và tải xuống. Hãy nắm kiến thức cơ bản về TypeScript và các công cụ MCP.
Bạn sẽ xây dựng và chạy máy chủ, thử nghiệm công cụ có kiểu và tài nguyên của nó, đồng thời
xác định phản hồi nào được mô phỏng.
SDK là thư viện dùng để xây dựng máy chủ. Mẫu tài nguyên xác định
các địa chỉ có phần biến đổi, còn bước xác thực kiểm tra kiểu của đối số công cụ.
Sự kiện giám sát là các thông điệp mà chương trình phát ra để ghi lại những gì đã xảy ra.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) minh họa việc đăng ký công cụ có kiểu, xác thực,
sự kiện giám sát và `test://{query}` mẫu tài nguyên. Các `demo-model`
kết quả hoàn tất và tìm kiếm được mô phỏng; không cần thông tin xác thực của nhà cung cấp
. Các tùy chọn hoàn tất không tạo thành một triển khai truyền phát hoặc tạo mô hình
thực sự.

## Cài đặt, biên dịch và chạy

Từ thư mục này:

```powershell
npm ci
npm run build
npm start
```

Máy chủ chờ máy khách qua đầu vào tiêu chuẩn/đầu ra (stdio). Nó sử dụng
`serveStdio` để khởi động giao thức hiện tại và từ chối các kết nối
cũ. Nhật ký được ghi vào luồng lỗi tiêu chuẩn (stderr), chứ không phải luồng đầu ra tiêu chuẩn (stdout),
nơi truyền tải các thông điệp giao thức.
Nhấn Ctrl+C để dừng máy chủ. Để thử nghiệm mà không dùng Inspector, hãy dừng máy chủ rồi chạy
các bài kiểm thử dùng chung bên dưới; chúng tự khởi chạy máy chủ riêng.

## Kiểm thử cả hai bản triển khai Node

Bộ kiểm thử dùng chung nằm trong
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Cài đặt cả phần phụ thuộc máy khách của nó:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Cơ chế khám phá giúp máy khách tìm hiểu những gì máy chủ hỗ trợ. Bốn bước kiểm tra khởi chạy
cả hai máy chủ và bao quát việc khám phá, thao tác với công cụ và tài nguyên, mô hình không hợp lệ,
và các phiên bản không được hỗ trợ. Chúng cũng kiểm tra
siêu dữ liệu kết quả và bộ nhớ đệm: siêu dữ liệu bộ nhớ đệm cho biết liệu kết quả có thể được
lưu trữ và sử dụng lại hay không.
Dự kiến có bốn bài kiểm thử đạt và không có lỗi. Nếu thiếu phần phụ thuộc, hãy kiểm tra
rằng `npm ci` đã thành công trong cả hai thư mục. Nếu thiếu bản dựng, hãy chạy lại
`npm run build` trong thư mục này.

## Kiểm tra máy chủ đã biên dịch

Trước tiên hãy làm theo [hướng dẫn thiết lập Inspector CLI](../../README.md#inspector-cli-setup) :

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Mẫu này không có trình lắng nghe HTTP hay triển khai OAuth. OAuth là một
khung cấp quyền truy cập vào các dịch vụ. Đừng công khai phương thức truyền tải quy trình con này như một
dịch vụ từ xa không có xác thực.

## Kiểm tra và tiếp tục

Tìm phần `completion` đăng ký có kiểu trong [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Nó trả về gì mà không liên hệ với mô hình?

Máy chủ sử dụng đăng ký công cụ có kiểu và xác thực dữ liệu đầu vào. Các kết quả hoàn tất
và tài nguyên được mô phỏng; không có nhà cung cấp nào được liên hệ. Quay lại
[bài tập của bài học](../../README.md#exercise) hoặc thử
[phân trang](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
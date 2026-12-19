# Máy chủ JavaScript thực hành

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng Node.js `26.14.0`, `@modelcontextprotocol/server` và ứng dụng khách kiểm thử `2.4.0`,
và Zod `4.6.7`. Đây là một lựa chọn trong
[bài học triển khai thực tế](../../README.md), ước tính mất 60–120
phút, không tính thời gian thiết lập và tải xuống. Có kiến thức cơ bản về JavaScript và các công cụ MCP.
Bạn sẽ chạy máy chủ, thử nghiệm một công cụ và tài nguyên, đồng thời xác định những
phản hồi nào được mô phỏng.
SDK là thư viện dùng để xây dựng máy chủ. Mẫu tài nguyên xác định
các địa chỉ có một phần biến đổi; việc xác thực lược đồ kiểm tra xem các đối số của công cụ
có đúng định dạng mong đợi hay không. Sự kiện giám sát là thông báo mà chương trình phát ra
để ghi lại những gì đã xảy ra.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) minh họa một công cụ hoàn tất, một tài nguyên theo mẫu
`search://{query}` , xác thực lược đồ và các sự kiện giám sát cục bộ.
Mã định danh mô hình là `demo-model`: phản hồi, số lượng token và độ trễ đều được
mô phỏng. Không có nhà cung cấp AI hay dịch vụ tìm kiếm nào được liên hệ, và đây không phải ví dụ về tạo nội dung
dạng luồng. Token là các phần văn bản được mô hình sử dụng; số lượng token trong ví dụ này
được mô phỏng, không phải số đo mức sử dụng mô hình.

## Cài đặt và chạy

Từ thư mục này:

```powershell
npm ci
npm start
```

Máy chủ chờ ứng dụng khách qua đầu vào tiêu chuẩn//đầu ra (stdio). Đừng nhập
lệnh shell vào đó. Nhật ký được gửi đến lỗi tiêu chuẩn (stderr); đầu ra tiêu chuẩn
(stdout) được dành riêng cho các thông điệp MCP.
Nhấn Ctrl+C để dừng máy chủ. Để thử nghiệm mà không cần Inspector, hãy dừng máy chủ
và chạy bộ kiểm thử dùng chung bên dưới; bộ kiểm thử tự khởi chạy máy chủ riêng.

Phần triển khai sử dụng các phương thức `registerTool` của SDK và `registerResource`
phương thức. `serveStdio` bắt đầu giao tiếp bằng giao thức hiện tại và
từ chối các lần mở kết nối cũ hơn. Chỉ liệt kê các phiên bản được hỗ trợ thì không
xác định cách gửi thông điệp.

## Chạy các bài kiểm thử giao thức dùng chung

Bộ kiểm thử khởi chạy cả máy chủ này lẫn biến thể TypeScript đã biên dịch:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Cơ chế khám phá cho phép ứng dụng khách tìm hiểu các chức năng máy chủ hỗ trợ. Bốn bài kiểm thử
kiểm tra hoạt động khám phá thực tế, công cụ hoàn tất, đầu vào mô hình không hợp lệ,
mẫu và thao tác đọc tài nguyên, danh sách công cụ nhất quán, yêu cầu và
siêu dữ liệu bộ nhớ đệm, các phiên bản không được hỗ trợ và việc không có các bắt tay kiểu cũ. Siêu dữ liệu bộ nhớ đệm
mô tả liệu một kết quả có thể được lưu trữ và sử dụng lại hay không.
Chúng sử dụng SDK chính thức thực tế và thông điệp stdio thô, không dùng giao thức giả lập.
Dự kiến có bốn bài kiểm thử đạt và không có lỗi. Nếu `npm ci` thất bại, hãy kiểm tra phiên bản Node
và kết nối với kho đăng ký gói. Nếu bộ kiểm thử không tìm thấy bản dựng
TypeScript, hãy lặp lại các bước cài đặt và biên dịch trước khi chạy `npm test`.

## Kiểm tra máy chủ

Trước tiên, hãy làm theo [hướng dẫn thiết lập Inspector CLI](../../README.md#inspector-cli-setup) trước.
Từ thư mục này:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Các lệnh Inspector tùy ý nếu không sẽ mặc định dùng giao thức đời cũ.
Mẫu này không có trình lắng nghe từ xa hay phần triển khai OAuth. OAuth là một
khuôn khổ để cấp quyền truy cập vào các dịch vụ; ở đây, ranh giới tin cậy là
tiến trình cục bộ khởi chạy máy chủ.

## Kiểm tra và tiếp tục

Tìm phần `completion` đăng ký trong [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Nó
trả về gì mà không liên hệ với mô hình?

Máy chủ xác thực dữ liệu đầu vào của công cụ và cung cấp một mẫu tài nguyên; cả phản hồi hoàn tất lẫn tìm kiếm của nó
đều được mô phỏng. Quay lại
[bài tập của bài học](../../README.md#exercise) hoặc thử
[phân trang.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
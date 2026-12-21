# Xác minh các mẫu Python của Mô-đun 03

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng CPython **3.13.17** và MCP Python SDK **2.3.0**.

## Bạn sẽ học gì

Hãy sử dụng tài liệu tham khảo tùy chọn, trình độ trung cấp này cùng với
[Kiểm thử và gỡ lỗi](../../08-testing/README.md).
Nội dung này nằm trong khoảng thời gian ước tính 45–90 phút của bài học đó, chưa tính thời gian thiết lập.
Bạn sẽ chạy các bước kiểm tra mẫu Python và phân biệt lưu lượng MCP thực với
các phản hồi của nhà cung cấp được mô phỏng.

## Điều kiện tiên quyết

Hoàn thành [Máy chủ Python đầu tiên](../../01-first-server/solution/python/README.md)
và đọc [Mô-đun 02](../../../02-Security/README.md) trước khi xem các ví dụ về xác thực
Để ôn lại về client, công cụ và phương thức truyền tải, hãy xem
[Các khái niệm cốt lõi](../../../01-CoreConcepts/README.md). Bắt đầu từ thư mục
gốc của kho lưu trữ khi môi trường ảo của bài học first-server đang hoạt động. Chạy
`python --version` để xác nhận trình thông dịch.

## Cách hoạt động của các bước kiểm tra

Một *fixture* chuẩn bị một bài kiểm tra và dọn dẹp sau đó. Các fixture này khởi chạy
máy chủ trên máy cục bộ và tạo khóa ký tạm thời. Nhà cung cấp mô hình
được mô phỏng; các yêu cầu đến máy chủ MCP là thật. Bạn không cần
tài khoản đám mây hay mã thông báo truy cập.

## Chạy bộ kiểm thử

### Bước 1: Cài đặt các gói kiểm thử

Trong môi trường đang hoạt động, chạy:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Bước 2: Chạy cả hai nhóm kiểm thử

Truyền cả hai thư mục cho pytest để kiểm tra các mẫu và máy tính:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Lần chạy thành công kết thúc bằng số lượng của pytest `passed` và không có lỗi. Nếu
pytest không thể nhập một gói, hãy dùng `python -m pip --version` để kiểm tra
môi trường trước khi lặp lại bước 1. Nếu kiểm thử thất bại, hãy chạy lại bước 2 với
`-x` để dừng ngay ở lỗi đầu tiên và xem tên của lỗi đó.

## Phạm vi kiểm tra theo thư mục gốc của mẫu

Tất cả đường dẫn bên dưới đều tương đối với `03-GettingStarted`. Để biết thuật ngữ về token,
(JWT và các khóa công khai dùng để xác minh JWT), hãy xem
[Xác thực đơn giản](../../11-simple-auth/README.md).
MRTR là viết tắt của [yêu cầu nhiều lượt trao đổi][mrtr]:
máy chủ có thể yêu cầu client cung cấp thêm dữ liệu.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Thư mục gốc của mẫu | Phạm vi |
| --- | --- |
| `01-first-server/solution/python` | Khám phá, cả hai công cụ và một mẫu |
| `02-client/solution/python` | Client được khởi chạy bên ngoài thư mục riêng; tùy chọn tra cứu mã qua stdio |
| `03-llm-client/solution/python` | Kết quả công cụ được trả về cho một mô hình được mô phỏng |
| `05-stdio-server/solution/python` | Bốn công cụ và các đối số không hợp lệ |
| `06-http-streaming/solution/python` | Tiến trình, định tuyến và tiêu đề HTTP |
| `10-advanced/code/python` | Định nghĩa công cụ, xác thực và client |
| `11-simple-auth/code/basic/python` | Xác minh token và `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Ký token; không có máy chủ MCP |
| `11-simple-auth/solution/python` | Xác minh token và `Admin.Write` |
| `16-foundry-toolbox/python` | Tiêu đề Bearer, danh sách công cụ và siêu dữ liệu phê duyệt đối chiếu với một máy chủ thay thế cục bộ; không có Azure |
| `samples/python` | Các công cụ máy tính, phép chia cho không và client |

Một số ví dụ dùng chung các hàm trợ giúp: hai mẫu xác thực sử dụng cùng
các bước kiểm tra token.
Chạy cả hai đường dẫn ở bước 2 để kiểm tra cả mã dùng chung lẫn
máy tính. Bộ kiểm thử cũng biên dịch các đoạn mã Python trong một số bài học
và chạy ngoại tuyến ví dụ kiểm thử cùng máy tính Toolkit.

## Kiểm tra giao thức và bảo mật

Khám phá yêu cầu máy chủ cho biết máy chủ hỗ trợ những gì. Các client ghim `mode="2026-07-28"`,
gửi một `server/discover` thực sự bằng
`client.session.send_discover("2026-07-28")`, xác thực `DiscoverResult`, rồi
chấp nhận nó. Trong SDK này, `session.discover()` chỉ trả về kết quả tổng hợp được
chế độ ghim cài đặt vào bộ nhớ đệm. Tự động quay lui về cách cũ và một
kết quả tổng hợp không phải là bằng chứng cho thấy có hỗ trợ phiên bản hiện đại.
Các kiểm thử khác kiểm tra trực tiếp thông điệp. Chúng kiểm tra loại kết quả,
liệu có thể tái sử dụng kết quả hay không, danh sách công cụ lặp lại có giữ nguyên
thứ tự hay không, và liệu phiên bản không được hỗ trợ có trả về `-32022`.
Các kiểm thử thực thi công cụ, tài nguyên và mẫu tài nguyên. Những
máy chủ này không cung cấp lời nhắc.

Các kiểm tra HTTP yêu cầu những yêu cầu POST có siêu dữ liệu phiên bản,/phương thức,/tên khớp nhau và không có
khởi tạo kiểu cũ, tiêu đề phiên hoặc luồng GET độc lập.
Các kiểm thử xác thực phân biệt thông tin xác thực bị thiếu hoặc không hợp lệ (401)
với thông tin xác thực không có quyền thực hiện thao tác (403). Chúng cũng
kiểm tra chữ ký, thời hạn hết hiệu lực, bên phát hành và bên nhận dự kiến của token.
Các kiểm thử MRTR sử dụng [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), một máy chủ
elicitation chỉ dùng để kiểm thử, thay cho các ví dụ Sampling đã bị loại bỏ. Chúng thực thi
các lệnh gọi stdio và HTTP thực, phê duyệt/từ chối/hủy, giả mạo dữ liệu, hết hạn,
đối số đã thay đổi, từ chối tiếp tục chéo giữa các công cụ và các bên gọi, cũng như
phát lại giống hệt nhau. Kiểm thử chủ thể đã xác thực vẫn dùng bộ xác minh JWT thực
từ giải pháp xác thực.

## Giới hạn

Bộ kiểm thử không kiểm tra nhà cung cấp mô hình thực, đăng nhập hay triển khai.
Fixture kiểm thử lưu bản ghi trong bộ nhớ; khởi động lại sẽ làm mất dữ liệu đó.
Trạng thái được niêm phong không ngăn việc phát lại giống hệt tạo ra một
bản ghi khác. Các thao tác thay đổi trong môi trường production cần tính bất biến lâu dài, gắn với bên gọi và
phân quyền theo từng thao tác. Fixture này không phải là một mẫu triển khai.

Đọc thêm: [kiểm thử SDK chính thức](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
và [phân quyền](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kiểm tra mức độ hiểu bài

Nếu một kiểm thử client-mô hình thành công, nó đã kiểm tra đường đi nào? Mô hình được mô phỏng
có thể yêu cầu một công cụ và nhận kết quả thông qua một client MCP và
máy chủ thực. Kiểm thử đó không sử dụng tài khoản nhà cung cấp đang hoạt động của bạn.

## Tóm tắt và bước tiếp theo

Bạn có thể dùng các bước kiểm tra cục bộ để thực thi công cụ, phương thức truyền tải và xác thực
mà không gửi dữ liệu đến nhà cung cấp. Quay lại
[Kiểm thử và gỡ lỗi](../../08-testing/README.md) để thiết kế bước kiểm tra của riêng bạn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
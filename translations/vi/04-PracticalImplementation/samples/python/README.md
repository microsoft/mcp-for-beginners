# Máy chủ và máy khách thực hành bằng Python

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng CPython `3.13.17`, SDK chính thức `mcp` SDK `2.3.0`, và pytest `9.2.0`.
Đây là một lựa chọn trong [bài học triển khai thực tế](../../README.md):
dành 60–120 phút cho bài học, chưa tính thời gian thiết lập và tải xuống. Bạn
nên thành thạo việc chạy Python và hiểu về công cụ cũng như tài nguyên.
Bạn sẽ chạy máy khách, theo dõi một lệnh gọi công cụ và phân biệt lời nhắc với
phản hồi của mô hình.
SDK là thư viện dùng để xây dựng ứng dụng MCP. Mẫu tài nguyên
mô tả một nhóm địa chỉ tài nguyên, chẳng hạn như `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) cung cấp các tính năng sau:

| Loại | Tên hoặc URI | Mục đích |
| --- | --- | --- |
| Công cụ | `completion` | Trả về phản hồi mô phỏng từ `demo-model` |
| Công cụ | `add` | Cộng hai số nguyên |
| Tài nguyên | `models://` | Mô tả mô hình trình diễn cục bộ |
| Mẫu tài nguyên | `greeting://{name}` | Trả về lời chào được cá nhân hóa |
| Lời nhắc | `review_code` | Tạo lời nhắc đánh giá mã |

Không có nhà cung cấp mô hình nào được liên hệ. Các tham số nhiệt độ và số lượng token là
đầu vào minh họa, không phải bằng chứng về việc tạo nội dung hay mức sử dụng thực tế của mô hình.
Token là các phần văn bản được mô hình sử dụng; nhiệt độ thường ảnh hưởng đến
mức độ đa dạng trong phản hồi của mô hình. Cả hai thiết lập đều không làm thay đổi mô phỏng này.

## Cài đặt và chạy

Từ thư mục này, hãy dùng trình thông dịch Python mục tiêu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) khởi chạy và đóng tiến trình con máy chủ riêng bằng cách sử dụng
cùng trình thông dịch Python. Đừng khởi động máy chủ khác trong một cửa sổ dòng lệnh riêng.
Lệnh này in ra JSON chứa phiên bản được phát hiện, tên công cụ, tổng `12`,
kết quả hoàn tất mô phỏng, mô tả mô hình, lời chào và lời nhắc đánh giá.
Ví dụ, hãy tìm `"sum": "12"` và `"greeting": "Hello, MCP Explorer!"`.

Nếu việc kích hoạt bị chặn, hãy chạy
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
sau đó `.\.venv\Scripts\python.exe client.py` mà không kích hoạt. Hãy dùng
cùng trình thông dịch đó cho các bài kiểm tra bên dưới. Nếu lệnh nhập bị lỗi, hãy kiểm tra xem
việc cài đặt có thành công với trình thông dịch chạy máy khách hay không.

**Hạn chế trên Windows:** Trong quá trình kiểm thử, việc phát hiện đã hết thời gian chờ với Python
`3.13.14` và `mcp` `2.3.0`. Thiết lập ở trên khiến máy khách xuất dữ liệu không đệm, nhưng
SDK không chuyển tiếp `PYTHONUNBUFFERED` đến tiến trình con máy chủ. Để tiến trình đó xuất dữ liệu không đệm,
hãy cấu hình rõ ràng `env={"PYTHONUNBUFFERED": "1"}` trong
`StdioServerParameters` hoặc thêm `-u` vào trước tập lệnh máy chủ trong các đối số Python của nó.
Cả hai thay đổi đều chưa được xác minh là có thể khắc phục lỗi hết thời gian chờ khi phân trang.

Để một máy khách stdio khác khởi chạy máy chủ, hãy cấu hình `python server.py`.
Chạy trực tiếp lệnh đó sẽ chờ các thông điệp MCP qua đầu vào tiêu chuẩn
đầu vào/đầu ra (stdio). Nhật ký máy chủ được gửi đến đầu ra lỗi tiêu chuẩn (stderr), không bao giờ gửi đến
đầu ra tiêu chuẩn (stdout), nơi truyền các thông điệp giao thức. Trong ví dụ này không có bộ lắng nghe từ xa
hay OAuth. OAuth là một khuôn khổ để cấp quyền truy cập vào
các dịch vụ.

## Tìm hiểu cách phát hiện theo giao thức hiện hành

Việc phát hiện cho phép máy khách tìm hiểu những gì máy chủ hỗ trợ. Máy khách chọn
`mode="2026-07-28"` để không âm thầm sử dụng một phiên bản cũ hơn
phiên bản. Trong SDK `2.3.0`, việc chọn phiên bản cũng điền sẵn một kết quả phát hiện cục bộ
Việc gọi `session.discover()` riêng lẻ có thể trả về kết quả đã lưu đó
mà không hỏi máy chủ. Để kiểm tra máy chủ thực tế, máy khách gửi
`session.send_discover`, xác thực phản hồi, kiểm tra phiên bản được cung cấp,
rồi sử dụng phản hồi đó.

Các yêu cầu tiếp theo mang theo phiên bản giao thức và siêu dữ liệu máy khách,
thông tin nhận dạng máy khách. Không có quá trình `initialize` /
`notifications/initialized` trao đổi trong luồng hiện đại này.

## Chạy các bài kiểm tra

```powershell
python -m pytest -q tests
```

Năm bước kiểm tra khởi chạy máy chủ SDK thực, kiểm thử mọi tính năng, từ chối
các mô hình không được hỗ trợ và đối số sai định dạng, thực thi cả hai máy khách được tài liệu hóa,
đồng thời xác minh siêu dữ liệu kết quả stdio thô và lỗi phiên bản không được hỗ trợ.
Bộ kiểm thử cũng bao gồm
[máy chủ và máy khách phân trang](../../pagination/README.md), bao gồm tất cả
các trang, con trỏ cũ và không hợp lệ, cùng các tài nguyên bị thiếu.

## Kiểm tra máy chủ

Làm theo hướng dẫn [thiết lập CLI Inspector](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Giữ môi trường ảo đang hoạt động để Inspector khởi chạy cùng trình thông dịch
và SDK đã cài đặt.

## Kiểm tra và tiếp tục

Tìm `add` trong [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) và lệnh gọi của nó trong [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Tại sao bản thân `review_code` không phải là một bài đánh giá mã? Nó trả về lời nhắc; nó không
gọi mô hình.

Máy khách phát hiện máy chủ và sử dụng các công cụ, tài nguyên cũng như lời nhắc của máy chủ.
Phản hồi hoàn tất được mô phỏng, không phải do mô hình tạo ra. Quay lại
bài [tập thực hành](../../README.md#exercise) hoặc thử
[phân trang](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
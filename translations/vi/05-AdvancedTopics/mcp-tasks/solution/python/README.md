# Tác vụ trong Python

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chọn sử dụng `io.modelcontextprotocol/tasks` tiện ích mở rộng, lưu một handle tác vụ,
khởi động lại, rồi thăm dò cùng handle đó để nhận kết quả. Hãy đọc
[tổng quan bài học](../../README.md) trước tiên.

## Điều kiện tiên quyết và thiết lập

Dùng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Chỉ cần ghim phiên bản MCP SDK 2.3.0. SQLite có sẵn trong Python.

## Tệp

| Tệp | Chức năng |
| --- | --- |
| `server.py` | Máy chủ báo cáo. `TasksExtension` phục vụ giao thức wire của Tasks và lưu trữ các tác vụ trong SQLite. |
| `client.py` | Các mô hình Tasks, `TaskClient`, `TasksClientExtension`, và bản demo stdio khởi động lại giữa tác vụ. |
| `wire_trace.py` | Chạy máy chủ qua Streamable HTTP trong bộ nhớ với hai client demo và ghi lại giao tiếp wire. |
| `fixtures/wire-trace-2026-07-28.json` | Bản ghi wire đã commit. |
| `test_tasks.py` | 21 bài kiểm thử, mỗi bài cho một hành vi trong [bài học](../../README.md#verify-the-behavior). |

## Chạy

```powershell
python -W error client.py
```

Máy khách khởi chạy `server.py` ba lần qua stdio. Mỗi tiến trình máy chủ
dùng chung một tệp SQLite, vì vậy tiến trình thứ ba có thể tiếp tục tác vụ mà tiến trình thứ hai
đã tạo. Máy khách in báo cáo JSON. Hãy so sánh báo cáo đó với
[đầu ra mong đợi](../../README.md#run-the-lab).

Máy khách xóa thư mục trạng thái của nó (`.task-state`) khi thoát. Để giữ lại
`tasks.db` và `handle.json` để bạn có thể kiểm tra chúng, hãy chạy
`python -W error client.py --keep-state`.

## Kiểm tra bản ghi wire

```powershell
python -W error wire_trace.py --check
```

Mong đợi một dòng bắt đầu bằng `Checked 8 exchanges` và kết thúc bằng
`every request sent 2026-07-28.` Bài kiểm tra cũng xác nhận rằng mọi
`tasks/*` yêu cầu đều gửi task ID trong `Mcp-Name` header.

Fixture ghi lại tên và phiên bản client riêng của SDK. Sau khi nâng cấp
SDK, hãy tạo lại fixture bằng `python -W error wire_trace.py` và xem lại
diff trước khi commit.

## Xác minh

```powershell
python -W error -m unittest -v test_tasks
```

Mong đợi 21 bài kiểm thử thành công. Hầu hết chạy với máy chủ Streamable HTTP trong bộ nhớ
với đồng hồ giả, vì vậy không có gì phải chờ và không có gì lắng nghe trên một cổng. Bài
kiểm thử khởi động lại đóng một máy chủ và máy khách, rồi mở máy chủ và máy khách mới
trên cùng một tệp SQLite. Bài kiểm thử client được ghi tài liệu chạy `client.py` dưới dạng một
tiến trình con.

Bạn cũng có thể chạy các bài kiểm thử tương tự bằng pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Mong đợi `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
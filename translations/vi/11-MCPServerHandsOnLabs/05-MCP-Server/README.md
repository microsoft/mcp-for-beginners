# Triển khai máy chủ MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Tệp [mã nguồn dùng chung](../../../../11-MCPServerHandsOnLabs/solution/server.py) sử dụng
cấp cao `MCPServer` lớp.
Dành 45–90 phút, không tính thời gian thiết lập. Hoàn thành [lab 04](../04-Database/README.md)
và cấu hình thông tin đăng nhập cơ sở dữ liệu bị giới hạn để chạy ứng dụng khách thực. Các
bài kiểm tra giao thức ngoại tuyến chỉ cần [thiết lập cục bộ](../solution/README.md#run-without-external-services).

## Mục tiêu học tập

- Xây dựng máy chủ MCP có cấu trúc rõ ràng bằng SDK chính thức hiện hành.
- Tích hợp nhóm kết nối và xử lý lỗi tường minh.
- Tạo các công cụ xem xét lược đồ và thực thi truy vấn.
- Giới hạn ngữ cảnh RLS trong phạm vi một thao tác.
- Thêm các bước kiểm tra tình trạng và khả năng quan sát.
- Kiểm thử cục bộ và kết nối với máy chủ VS Code tương thích.

## Tìm hiểu các điểm khởi tạo thành phần

Bộ [khởi tạo máy chủ](../../../../11-MCPServerHandsOnLabs/solution/server.py) chấp nhận `Repository`một
`Embedder`và một `Principal`. Bộ này đăng ký năm công cụ theo thứ tự ổn định.
Mã nguồn `main` dựng các phần phụ thuộc đó trong vòng đời SDK;
các bài kiểm thử đưa vào các ranh giới bên ngoài nhưng vẫn sử dụng bộ định tuyến SDK thực.

Hai lệnh nhập chính, được sao chép từ mã nguồn đã kiểm thử, là:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` có phạm vi theo yêu cầu. Nó cung cấp siêu dữ liệu giao thức hiện tại và phản hồi MRTR
đầu vào. Đây không phải nơi để lưu giữ lựa chọn kho của người dùng/cho các lần gọi sau,
và các hàm trợ giúp gửi thông báo nhật ký giao thức của nó đã lỗi thời kể từ
2026-07-28; thay vào đó, hãy ghi nhật ký qua `logging` mô-đun của Python vào stderr.

`dependencies` trong [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) mở và đóng nhóm kết nối asyncpg, thông tin xác thực Entra và ứng dụng khách HTTP. Khi khởi động, hệ thống từ chối vai trò siêu người dùng và
vai trò thời gian chạy. Hãy làm theo
`BYPASSRLS` để đảm bảo [lab 04](../04-Database/README.md) rằng
vai trò đó cũng không phải chủ sở hữu và chỉ có các quyền được cấp như dự định.

## Khám phá trước khi gọi công cụ

Chạy [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), không phải chuỗi khởi tạo cũ.
Ứng dụng sử dụng `Client(..., mode="2026-07-28")` và gửi tường minh
`client.session.send_discover("2026-07-28")` trước khi `client.call_tool`.
Ứng dụng xác thực phản hồi bằng `types.DiscoverResult.model_validate`, tiếp nhận
kết quả đó và kiểm tra `client.session.protocol_version` là `2026-07-28`.
Trong SDK 2.3.0, chế độ cố định tải trước dữ liệu khám phá tổng hợp: chỉ gọi
`client.session.discover()` có thể trả về bộ nhớ đệm đó mà không liên hệ với
máy chủ. Gửi yêu cầu một cách tường minh sẽ xác lập khả năng hỗ trợ thực tế của máy chủ.

SDK tạo siêu dữ liệu dành riêng cho từng yêu cầu và tuần tự hóa các
snake_case trường thành tên giao thức. Phản hồi truyền trên đường dây thành công có chứa
`resultType: "complete"`; phản hồi MRTR có chứa `resultType: "input_required"`.
Các phiên bản không được hỗ trợ sẽ thất bại với `-32022`, như kiểm thử trên đường dây đã ghi nhận.

Đừng thêm các tùy chọn khởi tạo/phiên kết nối. Các đối số kho dữ liệu và ngày tháng
thuộc về từng yêu cầu. Ứng dụng cố ý dùng stdio cho bài thực hành cục bộ;
Streamable HTTP từ xa cần có ranh giới
[ủy quyền riêng](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Chạy ứng dụng

Hoàn thành [các bước thiết lập](../solution/README.md) và cấp phát cơ sở dữ liệu trước.
Từ `solution`, với các giá trị môi trường đáng tin cậy được cung cấp:

```powershell
.\.venv\Scripts\python.exe client.py
```

Lệnh này khởi chạy máy chủ dưới dạng tiến trình con, khám phá máy chủ và yêu cầu
báo cáo Seattle cho `[2026-01-01, 2027-01-01)`. Với dữ liệu hạt giống tổng hợp,
báo cáo có áo mưa, hai đơn vị, doanh thu `"160.00"`. Lỗi sẽ khiến
ứng dụng khách thất bại thay vì in ra kết quả "thành công" nhưng trống.

Để máy chủ khác có thể khởi chạy tiến trình này, hãy cấu hình máy chủ đó thực thi `server.py`
bằng cùng môi trường ảo. Đừng tự in biểu ngữ hoặc thông tin chẩn đoán
ra stdout; giao vận stdio quản lý stdout. Nhật ký được ghi vào stderr.

## Kiểm tra tình trạng và lỗi

`health(store_id)` ủy quyền cho kho dữ liệu và kiểm tra cơ sở dữ liệu bằng cùng
đường đi nằm trong phạm vi giao dịch như các công cụ dữ liệu. Đây không phải là điểm cuối quản trị công khai, không cần xác thực
. `schema(store_id)` trả về siêu dữ liệu bảng/và cột
mà vai trò bị giới hạn có thể thấy, chứ không phải nội dung bản ghi khách hàng.

Chạy các bài kiểm tra giao thức ngoại tuyến trước khi kết nối với dịch vụ bên ngoài:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Các bài kiểm thử chạy mọi công cụ thông qua định tuyến SDK chính thức và kiểm tra giao thức
stdio thô một cách độc lập. Chúng không xác nhận cơ sở dữ liệu trực tiếp đã sẵn sàng.

## Thực hành

Theo dõi `sales_summary` trang trí, lược đồ, xác thực đối số,
kiểm tra danh tính, lệnh gọi kho lưu trữ và kết quả đã tuần tự hóa. Từ `solution`, chạy bài kiểm thử
hiện có cho yêu cầu không hợp lệ:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Kiểm tra trường hợp phạm vi ngày tháng và xác nhận bài kiểm thử đảm bảo không gọi phần phụ thuộc nào.
So sánh lỗi công cụ với lỗi giao thức do phiên bản không được hỗ trợ.

Kiểm tra mức độ hiểu bài: phạm vi ngày tháng không hợp lệ là lỗi công cụ; phiên bản giao thức không được hỗ trợ
bị từ chối ở ranh giới giao thức với `-32022`.

## Những điều bạn đã học

SDK cung cấp cơ chế giao thức; mã ứng dụng cung cấp các thao tác có phạm vi giới hạn
và cơ chế ủy quyền. [Trước: thiết kế cơ sở dữ liệu](../04-Database/README.md) |
[Tiếp theo: phát triển công cụ](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
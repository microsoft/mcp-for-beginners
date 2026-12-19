# Thiết lập môi trường

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Bản [thiết lập giải pháp](../solution/README.md) là runbook hướng dẫn chạy có thẩm quyền.
Dành 45–90 phút cho bài thực hành, chưa tính thời gian tải xuống và cấp phát tài nguyên đám mây.
Đọc [bảo mật](../02-Security/README.md) trước tiên và chuẩn bị Python, Git cùng một
trình soạn thảo. Cơ sở dữ liệu và Azure là tùy chọn cho bài thực hành ngoại tuyến.

## Mục tiêu học tập

- Cài đặt và cấu hình các công cụ phát triển.
- Cấp phát các tài nguyên Azure cần thiết cho những bài thực hành tùy chọn với nhà cung cấp.
- Thiết lập PostgreSQL và các container tùy chọn.
- Xác thực kết nối trước khi sử dụng MCP.
- Khắc phục sự cố cấu hình và lỗi phụ thuộc.
- Tìm hiểu cấu trúc tệp và quy trình phát triển.

## Bắt đầu ngoại tuyến

Cài đặt bản phát hành CPython được hỗ trợ từ
[trang tải Python](https://www.python.org/downloads/release/python-31317/).
Sử dụng Git và một trình soạn thảo. Từ thư mục gốc của kho lưu trữ trong PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Xác nhận rằng trình thông dịch hiển thị `3.13.17`. Bộ kiểm thử ngoại tuyến sử dụng các phụ thuộc bên ngoài chỉ dành cho kiểm thử cùng với SDK MCP thực tế. Bộ này không cần thông tin xác thực cho cơ sở dữ liệu
cơ sở dữ liệu/đám mây
. Nếu không có
`TEST_DATABASE_URL`; điều đó không có nghĩa là RLS đã vượt qua kiểm thử.

Trên macOS/Linux `.venv/bin/python` thay cho
đường dẫn tệp thực thi Windows và cú pháp biến môi trường của shell./của bạn.
Đừng tắt xác minh chứng chỉ để khắc phục sự cố tải gói.

## Cấu hình cơ sở dữ liệu thực

Sử dụng một cơ sở dữ liệu PostgreSQL **chuyên dụng, có thể loại bỏ** đã cài đặt pgvector.
Mức độ sẵn có của các phiên bản PostgreSQL và pgvector khác nhau tùy nhà cung cấp và
cách cài đặt. Sử dụng
[bài thực hành cơ sở dữ liệu](../04-Database/README.md) để tạo lược đồ, nạp dữ liệu ban đầu và
tạo một tài khoản đăng nhập bị hạn chế. Bảo mật tầng truyền tải (TLS) bảo vệ lưu lượng mạng
giữa ứng dụng và dịch vụ cơ sở dữ liệu.

Sao chép `.env.example` thành `.env` để tham khảo cấu hình riêng của bạn. Python
không tự động tải tệp này. Cung cấp các giá trị thông qua shell hoặc
cơ chế bí mật trong môi trường của máy chủ/. `.env` được Git bỏ qua và loại trừ khỏi
ngữ cảnh build container. Biến môi trường là một giá trị có tên được cung cấp
cho một tiến trình; tên nguồn dữ liệu (DSN) là chuỗi kết nối xác định
cơ sở dữ liệu và thông tin đăng nhập.

Đặt `DATABASE_URL` thành DSN của tài khoản đăng nhập thời gian chạy bị hạn chế, và đặt
`ALLOWED_STORES=seattle` trong cấu hình tiến trình đáng tin cậy. Đừng đưa mật khẩu
vào lịch sử lệnh hoặc tệp được theo dõi. Trong VS Code, sử dụng cấu hình dựa trên lời nhắc trong
bài thực hành [lab 09](../09-VS-Code/README.md).

## Chỉ thêm Microsoft Foundry khi cần

Các công cụ sức khỏe/lược đồ/bán hàng không cần triển khai embedding. Tính năng tìm kiếm và
nạp dữ liệu thì có. Hãy thực hiện theo quy trình cấp phát đã được tổ chức của bạn phê duyệt:

1. Chọn gói đăng ký Azure, khu vực, nhóm tài nguyên và ngân sách dự kiến.
1. Cấp phát tài nguyên Azure OpenAI trong Microsoft Foundry và triển khai một
   mô hình embedding hỗ trợ số chiều 1536 theo yêu cầu của mẫu.
1. Cấp cho/danh tính nạp dữ liệu trong thời gian chạy quyền tối thiểu cần thiết, chẳng hạn như
   `Cognitive Services OpenAI User`và giới hạn quyền đó trong tài nguyên tương ứng.
1. Đặt `AZURE_OPENAI_ENDPOINT` thành điểm cuối của tài nguyên và
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` đặt **thành tên triển khai của bạn**.
1. Đăng nhập cục bộ bằng danh tính Azure CLI đã được phê duyệt, hoặc sử dụng danh tính được quản lý trong môi trường Azure được phê duyệt.
   trong môi trường Azure được phê duyệt.

Điểm cuối tài nguyên không phải là URL dự án Foundry. Đừng phỏng đoán tên
triển khai mô hình, mức độ sẵn có, giới hạn token hoặc chi phí dựa trên ví dụ.
Hãy làm theo [hướng dẫn embeddings hiện hành](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Việc cấp phát trên đám mây và các lệnh gọi tính phí là bài thực hành tùy chọn, không thuộc
lệnh kiểm thử mặc định.

## Quy trình container tùy chọn

Sử dụng [Dockerfile được cung cấp](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) làm bài thực hành đóng gói stdio cục bộ
. Đọc [các ràng buộc triển khai](../10-Deployment/README.md)
trước khi chạy. Không cần cài đặt Docker, bật ảo hóa hoặc triển khai
hạ tầng đám mây để thực hiện theo lộ trình ngoại tuyến.

## Khắc phục sự cố từng lớp một

| Triệu chứng | Kiểm tra |
| --- | --- |
| Lỗi nhập SDK | Xác nhận trình thông dịch được chọn và `mcp==2.3.0` trong môi trường đó. |
| Thiếu biến môi trường | Cung cấp các giá trị đáng tin cậy cho `DATABASE_URL` và `ALLOWED_STORES`; đừng thêm giá trị mặc định dễ dãi. |
| Không truy cập được cơ sở dữ liệu | Kiểm tra riêng mật khẩu, TLS, tuyến mạng, tư cách thành viên vai trò, lược đồ và việc cài đặt pgvector. |
| Báo cáo trống | Xác minh dữ liệu giả lập ban đầu, ngày tháng và cửa hàng được phép truy cập. Đừng tắt RLS. |
| Nhà cung cấp trả về 401/403 | Kiểm tra đối tượng nhận token riêng của nhà cung cấp và vai trò được giới hạn theo tài nguyên của danh tính. |
| Nhà cung cấp trả về 404 | Kiểm tra điểm cuối tài nguyên và tên triển khai thực tế. |
| Lỗi về số chiều vector | Đảm bảo lược đồ, dữ liệu nạp vào, vector truy vấn và cấu hình triển khai khớp nhau. Nạp lại dữ liệu sau khi đổi mô hình. |
| Máy chủ sử dụng giao thức cũ | Cập nhật máy chủ hoặc dùng client chính thức; đừng chuyển mẫu này về cơ chế bắt tay. |

## Bài thực hành

Chạy lộ trình ngoại tuyến trong một môi trường ảo mới. Ghi lại trình thông dịch,
phiên bản SDK, kết quả lệnh và các mục bị bỏ qua một cách tường minh. Sau đó chọn có
cấp phát dịch vụ bên ngoài hay không; tách riêng các kết quả đó khỏi bằng chứng ngoại tuyến.

Kiểm tra kết quả: pytest sẽ hoàn tất mà không có lỗi. Nếu thiếu
`TEST_DATABASE_URL`thì kiểm thử cơ sở dữ liệu trực tiếp sẽ bị bỏ qua; việc bỏ qua đó không chứng minh
rằng cơ chế cô lập của PostgreSQL hoạt động.

## Những gì bạn đã học

Một quy trình thiết lập hữu ích bắt đầu bằng việc kiểm tra cục bộ có thể tái lập, chứ không phải triển khai lên đám mây.
[Trước: bảo mật](../02-Security/README.md) |
[Tiếp theo: thiết kế cơ sở dữ liệu](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
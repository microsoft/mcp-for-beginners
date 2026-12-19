# Giải pháp cơ sở dữ liệu bán lẻ và truy xuất

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng **CPython 3.13.17**, **mcp 2.3.0**, và tùy chọn **Inspector 2.18.0**.
Đây là ứng dụng có thể chạy dùng chung cho
[tất cả 13 bài thực hành của mô-đun 11](../README.md). Bắt đầu với
[phần giới thiệu](../00-Introduction/README.md), sau đó dùng hướng dẫn này để thiết lập.
Mỗi bài thực hành mất 45–90 phút, không tính thời gian thiết lập, tải xuống và cấp phát tài nguyên.

## Bạn sẽ xây dựng gì

Ứng dụng cung cấp các công cụ chỉ đọc về tình trạng hoạt động, lược đồ, tóm tắt doanh số, tìm kiếm ngữ nghĩa/lai,
và đề xuất. Máy chủ sử dụng `MCPServer` bộ định tuyến chính thức.
Các máy khách chủ động khám phá bằng `mode="2026-07-28"`. Nếu thiếu lựa chọn cửa hàng, hệ thống
sử dụng một yêu cầu nhiều lượt trao đổi (MRTR): máy chủ yêu cầu dữ liệu đầu vào và máy khách
thử lại với phản hồi đó. Các bài kiểm tra kiểm tra kết quả hoàn tất và kết quả yêu cầu đầu vào
trên luồng stdio thực tế.

Môi trường production sử dụng PostgreSQL/pgvector và Azure OpenAI trong Microsoft Foundry.
Các bài kiểm tra chỉ thay thế những ranh giới bên ngoài đó thông qua tiêm phụ thuộc vào hàm khởi tạo.
Không có công tắc giả lập cho production, cơ chế dự phòng vector giả, công cụ SQL tùy ý
hay trình lắng nghe HTTP không xác thực.

## Chạy mà không cần dịch vụ bên ngoài

Từ thư mục gốc của kho mã nguồn trong PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Xác nhận Python hiển thị `3.13.17`. Trên macOS/và Linux, thay bằng
`.venv/bin/python` và cú pháp tương ứng của shell.

Các yêu cầu kiểm thử bao gồm cả yêu cầu thời gian chạy. Tất cả phiên bản phụ thuộc trực tiếp khi chạy
đều được ghim trong [requirements.txt](../../../../11-MCPServerHandsOnLabs/solution/requirements.txt). Các yêu cầu kiểm thử
cũng cài đặt một trình phân tích cú pháp PostgreSQL để kiểm tra cú pháp SQL. Không cần đăng nhập đám mây,
cơ sở dữ liệu, trình nền Docker, dịch vụ trả phí hay máy chủ desktop.

Nếu thiếu `TEST_DATABASE_URL` thì sẽ có một lần bỏ qua rõ ràng cho kiểm thử cơ sở dữ liệu trực tiếp. Một
lần chạy ngoại tuyến thành công không có bài kiểm tra thất bại; lần bỏ qua này không xác minh RLS.
Các bộ giả lập ngoại tuyến là mã chỉ dành cho kiểm thử trong `tests/fakes.py` và
`tests/stdio_server.py`; đừng khởi chạy chúng làm máy chủ production.

## Cấu hình ứng dụng thực

Xem lại [.env.example](../../../../11-MCPServerHandsOnLabs/solution/.env.example). Bạn có thể sao chép tệp này vào máy cục bộ nếu cần, nhưng lưu ý rằng
Python không tự động tải `.env` . Hãy cung cấp các giá trị thông qua shell
hoặc máy chủ của bạn. Không bao giờ commit chuỗi kết nối hoặc token đã điền giá trị.

| Cài đặt | Ý nghĩa |
| --- | --- |
| `DATABASE_URL` | DSN PostgreSQL asyncpg bị giới hạn, được bảo vệ bằng mật khẩu; không phải thông tin đăng nhập/siêu người dùng dùng để cấp phát tài nguyên |
| `ALLOWED_STORES` | Các ID cửa hàng được phân tách bằng dấu phẩy, do người vận hành cục bộ đáng tin cậy chọn, ví dụ `seattle` |
| `AZURE_OPENAI_ENDPOINT` | Không bắt buộc cho đến khi tìm kiếm/được nhập dữ liệu: endpoint tài nguyên HTTPS không có đường dẫn dự án |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Tên của deployment embedding tương thích thực tế của bạn |
| `EMBEDDING_DIMENSIONS` | `1536`, khớp với lược đồ và bộ điều hợp |
| `INGEST_DATABASE_URL` | DSN nhập dữ liệu chỉ dành cho người vận hành; không bao giờ cung cấp cho máy chủ MCP |
| `TEST_DATABASE_URL` | Cơ sở dữ liệu dùng một lần có dữ liệu mẫu, chỉ tham gia khi chọn bật, sử dụng thông tin đăng nhập thời gian chạy bị giới hạn |

Đây là một ranh giới **tin cậy stdio cục bộ**. Không chấp nhận `ALLOWED_STORES` từ
người gọi công cụ, siêu dữ liệu máy khách hoặc tiêu đề HTTP chưa được xác minh. Đối với dịch vụ/nhiều người dùng
, hãy hoàn tất [thiết kế ủy quyền bổ sung](../02-Security/README.md)
trước khi mở trình lắng nghe.

## Cấp phát PostgreSQL

Dùng một cơ sở dữ liệu dùng một lần, chuyên biệt và mới, có pgvector cùng cấu hình phù hợp về
mật khẩu/TLS/và mạng. Với vai trò người vận hành cấp phát tài nguyên, hãy áp dụng
[schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) một lần, sau đó [seed.sql](../../../../11-MCPServerHandsOnLabs/solution/seed.sql).
Làm theo [bài thực hành về cơ sở dữ liệu](../04-Database/README.md) để thực hiện các bước về vai trò và/mật khẩu.

Lược đồ tạo một vai trò chỉ có quyền SELECT `mcp_reader` và bắt buộc bật RLS trên tất cả các bảng của tenant.
Cấp cho ứng dụng một tài khoản đăng nhập riêng, không phải chủ sở hữu, kế thừa vai trò này. Không bao giờ
cấp cho tài khoản đó quyền siêu người dùng, `BYPASSRLS`quyền ghi hoặc quyền tạo lược đồ tùy ý.
Khi khởi động, ứng dụng từ chối các vai trò rõ ràng có thể vượt qua cơ chế bảo vệ; quyền cấp ở cấp cơ sở dữ liệu/và quyền sở hữu vẫn cần được
người vận hành xem xét và xác minh trực tiếp.

Dữ liệu mẫu là dữ liệu tổng hợp với tổng số đã biết: doanh thu áo mưa ở Seattle là
`"160.00"` cho hai đơn vị; doanh thu găng tay làm vườn ở Redmond là `"36.00"` cho ba đơn vị.
Không có embedding nào được tạo giả trong tập lệnh seed.

## Chạy với các phụ thuộc thực

Khi đã cung cấp `DATABASE_URL` và `ALLOWED_STORES=seattle` , hãy chạy:

```powershell
$dsn = Read-Host "Restricted PostgreSQL DSN" -AsSecureString
$env:DATABASE_URL = [System.Net.NetworkCredential]::new('', $dsn).Password
Remove-Variable dsn
$env:ALLOWED_STORES = 'seattle'
.\.venv\Scripts\python.exe client.py
```

Nhập toàn bộ DSN thời gian chạy tại lời nhắc được che, ví dụ
`postgresql://zava_app:<password>@<host>:5432/zava_lab` bằng cách dùng
mật khẩu và máy chủ thực tế của bạn. Mã hóa phần trăm các ký tự dành riêng trong mật khẩu theo
yêu cầu của URI kết nối PostgreSQL. Đừng dán thông tin đăng nhập vào tệp được theo dõi
hoặc báo cáo lỗi.
Biến môi trường kết quả có thể được tiến trình này và các tiến trình con
đọc; hãy dùng thiết bị đầu cuối đáng tin cậy và xóa biến này khi hoàn tất bằng
`Remove-Item Env:DATABASE_URL`.

Máy khách dùng Python của môi trường này để khởi chạy `server.py`, chủ động
khám phá, rồi yêu cầu báo cáo doanh số Seattle. Lệnh máy chủ để chạy
chính máy chủ đó là `python server.py` bằng môi trường ảo này.
Máy chủ chờ đầu vào MCP stdio; đây không phải URL trình duyệt.

Chỉ tìm kiếm và nhập dữ liệu mới cần cấu hình Foundry. Hãy dùng
[bài thực hành tìm kiếm](../07-Semantic-Search/README.md) để cấp quyền cho danh tính nhà cung cấp riêng biệt, tạo vector thực bằng
và so sánh `python ingest.py`các kết quả
ngữ nghĩa/lai/và đề xuất. Việc đổi mô hình đòi hỏi phải
nhập dữ liệu lại cho tương thích, thay vì trộn lẫn các không gian vector.

## Xác minh khả năng cô lập PostgreSQL thực tế

Đặt `TEST_DATABASE_URL` thành thông tin đăng nhập thời gian chạy bị giới hạn cho
cơ sở dữ liệu chuyên biệt đã có dữ liệu mẫu. Sau đó chạy từ `solution`:

```powershell
$env:TEST_DATABASE_URL = $env:DATABASE_URL
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
Remove-Item Env:TEST_DATABASE_URL
```

Trước tiên, đặt `DATABASE_URL` bằng lời nhắc được che ở trên. Bài kiểm tra trực tiếp cần có
quyền truy cập vào cả hai cửa hàng đã có dữ liệu mẫu, vì vậy hãy dùng thông tin đăng nhập cơ sở dữ liệu bị giới hạn
từ bài thực hành 04, không dùng thông tin đăng nhập cấp phát tài nguyên. Hãy xóa cả hai biến môi trường khi
bạn hoàn tất các bài thực hành trực tiếp.

Bài kiểm tra không cấp phát tài nguyên,/xóa cơ sở dữ liệu, tạo vai trò hay triển khai bất kỳ thứ gì.
Bài kiểm tra xác thực việc RLS từ chối truy cập khi thiếu ngữ cảnh, cả hai cửa hàng trên một kết nối được tái sử dụng,
các thao tác đồng thời, dọn dẹp khi rollback và từ chối thao tác ghi. Nếu không có DSN,
pytest sẽ bỏ qua các bước kiểm tra này; các bộ giả lập không chứng minh được hành vi RLS thực tế.

## Bạn đã học được gì

Một ứng dụng nhất quán có thể hướng dẫn về định tuyến giao thức, truy cập cơ sở dữ liệu an toàn, truy xuất
và ranh giới vận hành mà không cần lặp lại các đoạn mã rời rạc, chưa hoàn chỉnh.
Quay lại [bản đồ bài học](../README.md) hoặc bắt đầu với
[phần giới thiệu](../00-Introduction/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
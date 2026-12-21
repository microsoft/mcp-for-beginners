# Kiểm thử và gỡ lỗi

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Thư mục [kiểm thử](../../../../11-MCPServerHandsOnLabs/solution/tests) chứa mã nguồn có thể thực thi, không phải mã giả.
Dành 45–90 phút, chưa tính thời gian thiết lập. Hoàn thành
[phát triển công cụ](../06-Tools/README.md) và
[thiết lập ngoại tuyến](../solution/README.md#run-without-external-services).
Các bước kiểm tra cơ sở dữ liệu trực tiếp và nhà cung cấp yêu cầu các dịch vụ tùy chọn trong bài thực hành 04
và 07; bạn vẫn có thể hoàn thành quy trình ngoại tuyến mà không cần chúng.

## Mục tiêu học tập

- Triển khai bộ kiểm thử đơn vị và tích hợp.
- Chọn ranh giới kiểm thử công cụ/và cơ sở dữ liệu phù hợp.
- Gỡ lỗi các sự cố về giao thức, ứng dụng, cơ sở dữ liệu và nhà cung cấp.
- Xác thực hiệu năng trong điều kiện tải thực tế.
- Theo dõi kết quả bằng dữ liệu đo lường có thể hành động.
- Tự động hóa các bước kiểm tra xác định trong CI.

## Chạy bộ kiểm thử ngoại tuyến

Từ `solution`, sau khi cài đặt `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| Tệp kiểm thử | Bằng chứng | Không chứng minh được |
| --- | --- | --- |
| `test_protocol.py` | Định tuyến máy chủ của client chính thức thực tế, mọi công cụ, thứ tự danh sách xác định, MRTR, xác thực, kho bị từ chối, lỗi phụ thuộc/Định tuyến máy chủ, mọi công cụ, thứ tự danh sách xác định, MRTR, xác thực, kho bị từ chối, lỗi phụ thuộc | Thực thi chính sách cơ sở dữ liệu |
| `test_stdio.py` | Truyền tải tiến trình con JSON-RPC thực tế, khám phá, `resultType`, lỗi phiên bản, lỗi thiếu tài nguyên, MRTR, ghi nhật ký stderr mà không có thông báo nhật ký giao thức | Ủy quyền HTTP hoặc khả năng tương tác với máy chủ |
| `test_database.py` | Cài đặt theo từng giao dịch, liên kết tham số, rollback/hợp đồng phát hành | Thực thi RLS bởi PostgreSQL |
| `test_embeddings.py` | Client HTTP thực tế với phương thức truyền tải được chèn vào, triển khai/nội dung/hợp đồng đối tượng nhận, lỗi nhà cung cấp | Yêu cầu Foundry trực tiếp |
| `test_documents.py` | Các câu lệnh mục tiêu hiện tại, Python/cú pháp SQL, cấu trúc JSON, trích đoạn mã nguồn, liên kết cục bộ | Đám mây/hành vi lúc chạy của cấu hình |
| `test_live_database.py` | RLS với vai trò bị hạn chế thực tế và tái sử dụng pool khi được cấu hình | HA trên đám mây hoặc quy mô sản xuất |

Các đối tượng giả lập kiểm thử triển khai các giao diện kho lưu trữ/và nhà cung cấp bên ngoài. Ứng dụng
không có chế độ giả lập hay cờ bỏ qua. Bộ kiểm thử giao thức chạy một
composition root chỉ dành cho kiểm thử với cùng cách đăng ký công cụ và SDK thực tế.

## Kiểm tra hành vi qua nhiều lượt trao đổi

Kiểm thử MRTR thủ công kiểm tra kết quả trung gian `InputRequiredResult`, xác nhận
phương thức/có cấu trúc lược đồ phù hợp, rồi thử lại với `ElicitResult`. Bài kiểm thử cũng thử phản hồi kho
không được ủy quyền và các kết quả từ chối/hủy. Bài kiểm thử JSON-RPC
quan sát cùng quy trình trên một đường ống stdio thực tế.

Client kiểm thử sử dụng chế độ hiện tại và gửi rõ ràng `server/discover`,
xác thực rồi chấp nhận phản hồi, đồng thời kiểm tra phiên bản giao thức được chọn.
Một bài kiểm thử hồi quy chạy điểm vào của client mẫu qua định tuyến SDK thực tế
và yêu cầu có yêu cầu khám phá, bất kể bộ nhớ đệm khám phá tổng hợp của chế độ cố định.
Bài kiểm thử không khởi tạo phiên cũ hay suy luận khả năng hỗ trợ giao thức chỉ dựa vào
phiên bản gói.
`input_required` là kết quả trung gian, không phải báo cáo hoàn tất thành công.

## Xác minh riêng PostgreSQL thực tế

Cấp phát và nạp dữ liệu ban đầu cho một cơ sở dữ liệu chuyên dụng như mô tả trong
[bài thực hành 04](../04-Database/README.md). Đặt `TEST_DATABASE_URL` thành thông tin đăng nhập lúc chạy bị hạn chế,
rồi chạy:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Bài kiểm thử không bao giờ tạo hay xóa cơ sở dữ liệu. Nó từ chối coi thông tin xác thực của superuser hoặc
`BYPASSRLS` là bằng chứng hợp lệ. Bài kiểm thử dùng pool một kết nối để
kiểm tra việc tái sử dụng ngữ cảnh, xác minh tổng Seattle và/Redmond đã biết, kiểm tra việc từ chối khi không có ngữ cảnh,
buộc rollback và thử ghi dữ liệu bị cấm.

Nếu không có DSN đó, pytest sẽ bỏ qua bước kiểm tra trực tiếp. Phần còn lại của bộ kiểm thử không
chứng minh PostgreSQL đã thực thi RLS. Hãy dùng cơ sở dữ liệu tạm thời đã nạp dữ liệu, không dùng
thông tin xác thực của môi trường production.

## Gỡ lỗi theo từng ranh giới

Bắt đầu với `test_protocol.py` để kiểm tra hành vi nghiệp vụ, sau đó `test_stdio.py` dùng
để kiểm tra/đóng khung dữ liệu tuần tự hóa. Khi gặp lỗi trực tiếp, hãy kiểm tra kết nối cơ sở dữ liệu bằng
thông tin đăng nhập bị hạn chế trước khi khởi chạy máy chủ MCP. Xác minh riêng cấu hình nhà cung cấp
bằng các công cụ được phê duyệt và nhật ký đã loại bỏ thông tin nhạy cảm.

Dùng điểm dừng trong `operation`, giao dịch của kho lưu trữ và bộ điều hợp
nhà cung cấp. Ghi nhật ký tên công cụ, kết quả và thời lượng, không ghi giá trị đầu vào hay mã thông báo truy cập.
Để stderr hiển thị cho người vận hành; không bao giờ thêm các lệnh chẩn đoán `print` vào
stdout của máy chủ stdio.

Máy chủ ghi nhật ký qua mô-đun Python `logging` vào stderr. Nhật ký giao thức MCP
không còn được khuyến nghị trong 2026-07-28, vì vậy mã mẫu không gọi hàm hỗ trợ ghi nhật ký của SDK. Bài kiểm thử giao thức xác nhận rằng yêu cầu có cung cấp
khóa
metadata `io.modelcontextprotocol/logLevel` vẫn không nhận được
`notifications/message`, dòng nhật ký của người vận hành xuất hiện trên stderr và
stdout vẫn chỉ chứa JSON-RPC thuần. Bài kiểm thử không gọi phương thức mức nhật ký lưu bền đã bị loại bỏ.
Chạy bộ kiểm thử với cảnh báo được coi là lỗi để chứng minh ứng dụng không dùng
hàm hỗ trợ SDK đã bị ngừng khuyến nghị nào:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Thiết kế bài kiểm thử tải có ý nghĩa

Độ trễ là thời gian một yêu cầu cần để hoàn tất. Độ trễ p95 là giá trị mà tại đó hoặc thấp hơn
95% độ trễ yêu cầu được quan sát. Một tác vụ tích hợp liên tục (CI)
tự động chạy các bước kiểm tra khi có thay đổi.

Dùng dữ liệu tổng hợp và các danh tính tải riêng biệt. Tăng mức đồng thời theo từng giai đoạn,
duy trì một tập dữ liệu truy vấn/cố định có liên quan. Đo độ trễ p50/p95/và p99, tỷ lệ hết thời gian chờ
, thời gian chờ pool, CPU cơ sở dữ liệu/I/O, việc điều tiết của nhà cung cấp và
tính đúng đắn giữa các kho. Bao gồm thao tác hủy, lỗi 429/và 5xx từ nhà cung cấp, bộ nhớ đệm lạnh, cùng một truy vấn chậm
khi một kho khác đang hoạt động.

Nêu rõ kích thước tập dữ liệu, giới hạn pool, cấu hình chỉ mục, phần cứng/và bậc dịch vụ,
cơ cấu yêu cầu và thời lượng quan sát. Vòng lặp công cụ giả lập chạy nhanh là một
phép đo vi mô về định tuyến, không phải kết quả về thông lượng production hay cách ly tenant.

## Quy ước CI

CI nên dùng CPython 3.13.17, cài đặt `solution/requirements-test.txt`và chạy
`python -m pytest -q` từ `solution`. Đánh dấu tác vụ là thất bại nếu mã thoát khác 0.
Các bước kiểm tra mặc định không cần thông tin xác thực trực tiếp. Chỉ dùng thông tin xác thực tích hợp
trong tác vụ được bảo vệ và bật tùy chọn; không cung cấp chúng cho mã không đáng tin cậy.

Bản dựng container, triển khai đám mây và tương tác UI là các bước kiểm tra riêng biệt,
không phải những điều có thể mặc nhiên suy ra từ một bài kiểm thử đơn vị thành công.

## Thực hành

Đưa một kho lưu trữ sai vào yêu cầu chỉ dùng trong kiểm thử và đưa một phản hồi nhà cung cấp
không đúng định dạng vào phương thức truyền tải giả lập. Xác nhận mỗi lỗi xuất hiện ở ranh giới mong đợi.
Sau đó hoàn tác các thay đổi và chạy lại. Ghi lại loại bằng chứng cần có
để kiểm tra từng phần phụ thuộc bên ngoài trong môi trường thực tế.

Kiểm tra mức độ hiểu bài: việc `test_database.py` thành công chỉ cho thấy hợp đồng giao dịch
được giả lập, không chứng minh RLS thực sự được thực thi. Cần chạy bài kiểm thử cơ sở dữ liệu trực tiếp đã cấu hình
để kiểm tra chính sách.

## Những điều bạn đã học

Bài kiểm thử chỉ xác lập được các thuộc tính tại những ranh giới mà chúng thực thi.
[Trước: tìm kiếm ngữ nghĩa](../07-Semantic-Search/README.md) |
[Tiếp theo: tích hợp VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
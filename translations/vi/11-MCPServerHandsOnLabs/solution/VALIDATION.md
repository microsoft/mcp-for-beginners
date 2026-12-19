# Bằng chứng kiểm định

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ngày kiểm định: **2026-12-03 UTC**. Môi trường: Windows x64, cô lập
**CPython 3.13.17** môi trường ảo, chính thức **mcp 2.3.0**.

## Tái hiện các bước kiểm tra

Từ `11-MCPServerHandsOnLabs/solution`, hãy dùng:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

Môi trường ảo được tạo bằng trình thông dịch CPython 3.13.17 đã chọn.
Các phần phụ thuộc được cài đặt thành công bằng pip thông thường và
xác minh chứng chỉ sau khi bắt tay TLS để tải gói của uv thất bại.
Không dùng gói toàn cục hoặc cờ bỏ qua TLS.

## Bằng chứng quan sát được

| Kiểm tra | Kết quả và phạm vi |
| --- | --- |
| Khôi phục phần phụ thuộc | ĐẠT trong môi trường cô lập mới bằng các yêu cầu đã ghim phiên bản |
| Bộ pytest mặc định | ĐẠT: **39 đạt, 1 bị bỏ qua**, khi coi cảnh báo là lỗi (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); không còn cảnh báo ngừng dùng SDK |
| Tính nhất quán của phần phụ thuộc | ĐẠT: `python -m pip check` không báo cáo yêu cầu nào bị lỗi |
| Biên dịch Python | ĐẠT: mã nguồn thời gian chạy và các bài kiểm tra biên dịch được |
| Kiểm tra lint Markdown | ĐẠT: markdownlint-cli2 0.24.2, 17 tệp Markdown, không có vấn đề; các dòng mã trong bảng dài/được miễn kiểm tra theo cấu hình giới hạn phạm vi của mô-đun |
| Ví dụ PowerShell | ĐẠT: tất cả khối mã PowerShell đều được phân tích bằng trình phân tích PowerShell gốc; các lệnh bên ngoài không được thực thi chỉ vì chúng phân tích cú pháp thành công |
| Định tuyến công cụ SDK chính thức | ĐẠT cho cả năm công cụ, cả hai chế độ tìm kiếm, xác thực, kho lưu trữ bị từ chối, hủy và các trường hợp lỗi phụ thuộc; quá trình khám phá trên dây được chỉ định rõ xác nhận/việc tiếp nhận phản hồi của máy chủ và xác nhận phiên bản đã chọn |
| JSON-RPC qua stdio | ĐẠT: khám phá, các kiểu kết quả bắt buộc, lỗi phiên bản không được hỗ trợ `-32022`, lỗi tài nguyên không tồn tại `-32602`, MRTR, ghi nhật ký của toán tử trên stderr và không có thông báo ghi nhật ký giao thức ngay cả khi `logLevel` được cung cấp |
| Ranh giới cơ sở dữ liệu | ĐẠT với pool được chèn: ngữ cảnh tenant cục bộ theo giao dịch, giá trị SQL được liên kết, rollback/giải phóng khi có lỗi và hủy |
| Ranh giới nhà cung cấp | ĐẠT với HTTP client thực và transport được chèn: triển khai, phạm vi, nội dung yêu cầu, xác thực vector và thông báo lỗi đã loại bỏ thông tin nhạy cảm |
| Ví dụ tài liệu | Trích đoạn mã nguồn Python và SQL/kiểm tra định dạng cấu hình/được chạy trong bộ pytest mặc định; đây không phải là việc thực thi dịch vụ bên ngoài |
| Inspector 2.17.0 | ĐẠT: bản hiện đại `tools/list` và `tools/call` cho cả năm công cụ đối với router ứng dụng stdio thực, với các phần phụ thuộc bên ngoài chỉ dành cho kiểm thử/được cung cấp bởi router ứng dụng stdio thực, với các phần phụ thuộc bên ngoài chỉ dành cho kiểm thử |

Inspector được xây dựng từ mã nguồn bản phát hành chính thức 2.17.0 tại
`2069a1a4d8c777360621f4c90c04017012bd5fae`, bằng Node.js **26.14.0**.
Đây là **bằng chứng về khả năng tương tác từ bản dựng mã nguồn**, không phải tuyên bố rằng
đã cài đặt tạo phẩm npm đã phát hành. Lệnh CLI sử dụng trình thông dịch Python của ứng dụng
và
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, và
`--connect-timeout 15000`Sau đó, mỗi công cụ được gọi với `--method tools/call`,
tham số `--tool-name`, và `--tool-args-json`.

SDK đánh dấu trình trợ giúp thông báo nhật ký của mình là không còn được khuyến nghị (SEP-2577). Ứng dụng
không còn gọi trình trợ giúp này: công cụ báo cáo ghi nhật ký số hàng đã được làm sạch
qua mô-đun `logging` của Python ra stderr. Trước thay đổi này, bộ kiểm thử
đã phát ra bốn `MCPDeprecationWarning` thông báo từ lời gọi trình trợ giúp; khi
coi cảnh báo là lỗi, bộ kiểm thử hiện chạy thành công. Kiểm thử dây stdio xác nhận
không có `notifications/message` nào được gửi ngay cả khi yêu cầu cung cấp
`io.modelcontextprotocol/logLevel`, dòng stderr xuất hiện và không có
thay đổi mức nhật ký tồn tại lâu dài.

### Xác thực lại thay đổi ghi nhật ký vào ngày 2026-12-04

Bộ kiểm thử được chạy lại vào ngày 2026-12-04 UTC với CPython 3.13.17 và các phần phụ thuộc đã ghim phiên bản
`mcp 2.3.0`. `httpx2` được phân giải thành **2.16.2** thay vì phiên bản đã ghim
**2.17.0**: chỉ mục gói có thể truy cập dừng ở 2.16.2 và máy chủ tệp PyPI
không hoàn tất được bắt tay TLS từ máy đó. `mcp 2.3.0` chỉ yêu cầu
`httpx2>=2.10.0`, nhưng phiên bản ghim chính xác **2.17.0 CHƯA ĐƯỢC XÁC MINH** tại đây. Không dùng
cờ bỏ qua TLS hoặc cài đặt toàn cục. Inspector đã **không được** chạy lại cho
thay đổi ghi nhật ký này; bằng chứng Inspector ở trên có trước thay đổi đó.

## Lỗi hồi quy khám phá ở chế độ cố định

SDK 2.3.0 tải trước dữ liệu khám phá tổng hợp cho `Client(mode="2026-07-28")`;
`session.discover()` có thể trả về dữ liệu đó mà không gửi yêu cầu. Ví dụ mẫu và
các bài kiểm thử giao thức hiện gọi `send_discover("2026-07-28")`, xác thực phản hồi thô
dưới dạng `DiscoverResult`, tiếp nhận phản hồi đó và kiểm tra `session.protocol_version`.

Bài kiểm thử hồi quy điểm vào mẫu mới thất bại với client ban đầu:
nó không thấy yêu cầu khám phá nào. Bài kiểm thử chạy đạt với client đã sửa thông qua
định tuyến SDK thực. Các bước kiểm tra tập trung về giao thức, stdio và tài liệu cho kết quả
**24 đạt** (vào thời điểm đó, cùng bốn cảnh báo từ trình trợ giúp nhật ký SDK, hiện đã được loại bỏ):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

Bộ kiểm thử đầy đủ được chạy lại với kết quả nêu trên. Bằng chứng Inspector trước đó
vẫn độc lập; Inspector không được chạy lại cho lần sửa client Python này.

## Chưa được xác minh rõ ràng

- **PostgreSQL trực tiếp/pgvector/RLS:** không có cơ sở dữ liệu kiểm thử đã cấu hình và có dữ liệu mẫu.
  `test_live_database.py` bỏ qua rõ ràng nếu không có `TEST_DATABASE_URL`.
  Mock và trình phân tích cú pháp SQL không được tính là bằng chứng về RLS.
- **Foundry:** không có điểm cuối trực tiếp, bản triển khai hoặc thông tin xác thực Azure; việc nạp dữ liệu thực tế,
  ủy quyền của nhà cung cấp, chất lượng độ tương đồng, độ trễ và cách xử lý hạn mức đều chưa được xác minh.
- **VS Code:** không có tương tác với ứng dụng máy tính hoặc kiểm thử khả năng tương tác chính xác với bản dựng máy chủ.
- **Container:** không có bản dựng Docker/được chạy hoặc xác thực/nền tảng của image cơ sở.
- **Đám mây:** không có triển khai Azure hoặc kiểm thử gateway/máy chủ ủy quyền HTTP,
  chuyển đổi dự phòng PostgreSQL HA/xác nhận tiếp nhận của Application Insights hoặc đo lường chi phí đám mây.
- **Tải/sao lưu:** không có kiểm thử chuẩn ở quy mô sản xuất hoặc kiểm thử/khôi phục bản sao lưu trực tiếp.

Đây là các bài thực hành nghiệm thu bên ngoài với điều kiện tiên quyết rõ ràng, không phải lý do
để giữ ứng dụng MCP có thể chạy ở giao thức cũ hơn. Bản
[bài học/sơ đồ nguồn](../README.md) phân biệt phần triển khai với công việc có hướng dẫn dành cho
người vận hành.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
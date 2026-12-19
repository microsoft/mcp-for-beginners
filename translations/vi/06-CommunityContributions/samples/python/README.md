# Ví dụ đóng góp CSV cục bộ

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian ước tính:** 45–90 phút, không bao gồm thời gian thiết lập và
tải xuống các phần phụ thuộc.

Máy chủ do chương trình học xây dựng này sử dụng SDK Python chính thức để minh họa
một đóng góp hữu ích không cần cơ sở dữ liệu, mô hình, khóa API hay dịch vụ mạng.
Nó sử dụng `mcp==2.3.0` và CPython `3.13.17`. Phiên bản Python tối thiểu của SDK
là 3.10; các môi trường chạy khác chưa được kiểm chứng đầy đủ cho ví dụ này.

## Bạn sẽ làm gì

Chạy một ứng dụng khách khởi chạy máy chủ cục bộ, tìm công cụ của máy chủ và yêu cầu công cụ
tóm tắt, lọc và chuyển đổi CSV (các giá trị được phân tách bằng dấu phẩy) văn bản. Sau đó thay đổi
bộ lọc của ứng dụng khách và dự đoán kết quả. Bạn cần biết cơ bản về Python, JSON,
terminal và cách gọi công cụ MCP như trong
[bài học cộng đồng](../../README.md).

Bạn cần một bản sao cục bộ của kho lưu trữ này, CPython `3.13.17`, một terminal,
và quyền truy cập mạng để cài đặt các gói đã ghim phiên bản. Không cần tài khoản hay khóa API.
Hãy dùng dữ liệu tổng hợp: đừng đưa dữ liệu CSV cá nhân hoặc bí mật vào
mã ví dụ, vấn đề công khai hoặc nhật ký.

## Thiết lập và chạy

Từ thư mục gốc của kho lưu trữ, vào thư mục ví dụ và tạo một môi trường Python
cô lập. Cài đặt gói cần có quyền truy cập mạng; chạy ví dụ thì không.
Không cần kết nối mạng.

Trên Windows PowerShell, khi CPython đã chọn được cài đặt trên `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

Trên macOS hoặc Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Hãy kiểm tra kết quả phiên bản trước khi tiếp tục. Các bài kiểm thử và ứng dụng khách đã chạy trên
Linux với CPython `3.13.17`. Các bước chính xác để tạo môi trường ảo mới và
CPython `3.13.17` trên macOS và Windows hiện **CHƯA ĐƯỢC KIỂM CHỨNG** vì chưa được chạy. Trên Windows với CPython
các lỗi đôi khi xảy ra khi tìm công cụ và hết thời gian chờ lúc tắt; `3.13.14`những lỗi này không nhất thiết cho thấy thiết lập có vấn đề.
Để chỉ chạy ứng dụng, hãy cài đặt
thay vào đó; lệnh kiểm thử `requirements.txt` cần có
Ứng dụng khách khởi chạy `requirements-test.txt`.

bằng cùng trình thông dịch, gửi `csv_server.py` thực tế, kiểm tra và sử dụng kết quả, liệt kê công cụ, rồi gọi cả
`server/discover`ba thao tác. Ứng dụng ghim phiên bản mới; nó không chuyển về quy trình bắt tay khởi tạo cũ. Lỗi được truyền lên thay vì được in ra như thể thao tác thành công. Máy chủ chỉ ghi thông điệp giao thức vào stdout;
còn thông tin chẩn đoán của SDK được ghi vào stderr.
Đầu ra JSON bao gồm
, một công cụ có tên
, bản tóm tắt với

, bộ lọc trả về Grace ở `protocol: "2026-07-28"`New York và hai bản ghi đã chuyển đổi.
`csv_processor`là danh sách thực tế mà `rowCount: 2`máy chủ quảng bá, không phải kỳ vọng được mã hóa cứng rằng nó chỉ hỗ trợ
một phiên bản. `supported_versions` Thử một bộ lọc khác
Mở
trong trình chỉnh sửa văn bản. Tìm

## và đổi

1. thành `client.py` . Lưu tệp. `filter_value="York"` Từ thư mục ví dụ, chạy lại ứng dụng khách bằng cùng trình thông dịch:
   `York` trong PowerShell hoặc `London`trên macOS
2. và Linux.
   `.\.venv\Scripts\python.exe client.py` Trong
   `.venv/bin/python client.py` , hãy mong đợi/là
3. và `results.filter`là `filteredRowCount` chứa Ada ở London thay vì Grace ở New York. Bản tóm tắt và `1` phần chuyển đổi vẫn chứa cả hai bản ghi. `data` Đổi
   trở lại thành
   và lưu. Chạy lại ứng dụng khách và các bài kiểm thử để
4. khôi phục và xác minh ví dụ ban đầu. `London` Tại sao bộ lọc khớp với London? Nó kiểm tra xem giá trị bộ lọc có xuất hiện `York` dưới dạng chuỗi con chính xác, phân biệt chữ hoa chữ thường, trong trường
   hay không.

Khắc phục sự cố
Phiên bản Python khác hoặc không tìm thấy lệnh `city` cài đặt CPython

## và đảm bảo trình thông dịch có phiên bản nằm trong đường dẫn của terminal.

- **Tạo lại môi trường ảo bằng trình thông dịch đó.:** Cài đặt gói thất bại
  `3.13.17` kiểm tra kết nối mạng rồi chạy lại lệnh cài đặt
  từ thư mục này. Các yêu cầu kiểm thử cũng cài đặt SDK.
- **hoặc:** dùng Python của môi trường ảo
  được hiển thị ở trên và cài đặt
- **`No module named mcp` vào môi trường đó. `pytest`:** bị hết thời gian chờ
  xác nhận môi trường ảo sử dụng phiên bản Python và các phần phụ thuộc `requirements-test.txt` được ghi trong tài liệu, rồi thử lại. Ứng dụng khách chờ
- **`server/discover` mười giây để nhận phản hồi; máy chủ khởi động chậm có thể vượt quá giới hạn này.:** Lỗi về tiêu đề CSV hoặc độ rộng hàng
  cung cấp các tiêu đề không trống và không trùng lặp
  và số trường giống nhau trong mỗi hàng. Xem các giới hạn bên dưới.
- **Ứng dụng khách hoặc bài kiểm thử thất bại sau khi thử nghiệm bộ lọc:** khôi phục
  trong
- **; bài kiểm thử ứng dụng khách được ghi trong tài liệu yêu cầu ví dụ ban đầu.:** Hợp đồng công cụ `York` Mọi lệnh gọi đều yêu cầu
  `client.py`văn bản CSV

## và

Thao tác `csv_data` (Đối số bổ sung) Kết quả có cấu trúc `operation`.

| Không có | Cột, số lượng, năm hàng mẫu đầu tiên | Số lượng và các bản ghi khớp |
| --- | --- | --- |
| `summary` | Không có | Số lượng và các bản ghi khớp |
| `filter` | `filter_column`, `filter_value` | Không có |
| `convert` | , tất cả hàng trong | `columns`, `rowCount`Các trường tóm tắt là `data` |

, và `columns`, `columnCount`, `rowCount`Các trường lọc là `sampleRows`.
, và `originalRowCount`, `filteredRowCount`Lọc theo chuỗi con chính xác `data`.

có phân biệt chữ hoa chữ thường **không phải biểu thức chính quy.** Giá trị lọc trống sẽ khớp với mọi hàng. Đối số lọc dùng cho
thao tác khác sẽ gây lỗi. Quá trình chuyển đổi giữ nguyên các giá trị dưới dạng chuỗi,
kể cả các mã định danh như
. CSV chỉ có hàng tiêu đề vẫn hợp lệ và trả về `"001"`không có hàng dữ liệu.
Máy chủ chấp nhận tối đa 16.384 byte UTF-8, 100 hàng dữ liệu và 32 cột.

Tiêu đề phải không trống và không trùng lặp; mỗi bản ghi phải có độ rộng bằng với
tiêu đề. Các dấu phẩy và ký tự xuống dòng nằm trong dấu ngoặc kép được hỗ trợ. Các bản ghi trống không có trường
bị từ chối vì không khớp độ rộng. Đầu vào bị thiếu, thao tác không được hỗ trợ,
CSV sai định dạng và vượt quá giới hạn sẽ tạo ra kết quả công cụ lỗi hiển thị được.
Máy chủ không chấp nhận URL, mở tệp, đánh giá công thức hoặc suy đoán

kiểu dữ liệu số. Quá trình chuyển đổi trả về các bản ghi tương thích với JSON; nó không
xuất bảng tính. Đây là các giới hạn ở cấp ứng dụng, không phải giới hạn ở cấp truyền tải
về kích thước thông điệp hoặc tốc độ yêu cầu. Máy chủ lưu trữ vẫn nên giới hạn thông điệp đầu vào,
mức đồng thời và tổng tài nguyên tiến trình. Bài thực hành cục bộ này không
minh họa việc triển khai HTTP từ xa, xác thực, xuất bản lên kho đăng ký
hoặc tích hợp giao diện người dùng của máy chủ lưu trữ.
Kiểm thử

## kiểm thử SDK chính thức đã cài đặt bằng tiến trình con thực tế qua

`python -m pytest -q` stdio, không dùng phương thức truyền tải giả lập. Nội dung bao gồm việc khám phá, lược đồ đầu vào
được tạo, cả ba thao tác, lọc chính xác, trường có dấu ngoặc kép, giữ nguyên
giá trị chuỗi, kết quả rỗng, đầu vào sai định dạng, các giới hạn chính xác và trường hợp
vi phạm giới hạn, cùng ứng dụng khách được ghi trong tài liệu. Một bài kiểm thử giao thức thô xác minh siêu dữ liệu
hiện đại, các phong bì kết quả đầy đủ và việc từ chối phiên bản không được hỗ trợ
mà không gửi
Không có bước biên dịch `initialize`.

hay xây dựng nào cho các tệp mã nguồn Python này. Cài đặt,/nhập mô-đun, kiểm thử và chạy ứng dụng khách từ đầu đến cuối là các bước
kiểm tra thực thi phù hợp; đây không phải bản dựng phân phối đã đóng gói.
Tài liệu tham khảo

## Hành vi CSV là mã của chương trình học, không phải thư viện chuẩn tích hợp sẵn của MCP.

Để tìm hiểu các API SDK được dùng ở đây, hãy xem:
, lược đồ suy ra từ kiểu và tên gói chính thức.

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`đăng ký công cụ và phục vụ qua stdio.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  cho các lỗi ứng dụng hiển thị được.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` chế độ ứng dụng khách ghim phiên bản và khám phá có kiểu
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  kết quả liệt kê/và gọi công cụ./và
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` Tài liệu tham khảo giao thức: `adopt`.

quản lý phiên bản MCP và khả năng tương thích
[Điểm chính](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Ứng dụng khách khám phá công cụ cục bộ và gọi công cụ bằng văn bản CSV. Máy chủ

trả về kết quả có cấu trúc, giữ nguyên chuỗi và từ chối đầu vào không hợp lệ.
Tiếp theo

## Quay lại

bài học cộng đồng [, hoặc tiếp tục đến](../../README.md)Bài học từ giai đoạn áp dụng ban đầu
[Bài học từ giai đoạn áp dụng ban đầu](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
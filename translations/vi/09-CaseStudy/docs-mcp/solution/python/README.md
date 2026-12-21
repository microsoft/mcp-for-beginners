# Tra cứu tài liệu và kế hoạch học tập với MCP

Sử dụng SDK Python MCP chính thức để tìm kiếm tài liệu và xây dựng một
kế hoạch học tập theo từng tuần. Cả hai kịch bản dòng lệnh đều chạy với một
máy chủ MCP cục bộ thực tế theo mặc định, không cần thông tin xác thực hoặc truy cập mạng sau khi cài đặt.
Các ứng dụng khách tương tự cũng hỗ trợ các điểm cuối Streamable HTTP từ xa.

Bài học này hướng tới [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Giải pháp này hỗ trợ [trường hợp tài liệu](../../README.md), một
bài tập trung cấp, dự kiến mất 45–90 phút, không tính thời gian thiết lập. Hãy hoàn thành
phần [giới thiệu về client](../../../../03-GettingStarted/02-client/README.md)
trước. Client yêu cầu tìm kiếm; máy chủ cục bộ cung cấp một tập hợp nhỏ,
bao gồm các tài liệu tham khảo được tuyển chọn. Phần hướng dẫn bên dưới kết nối với máy chủ cục bộ
qua Streamable HTTP bằng `--server`. Nếu không có `--server` (hoặc có
`--server demo`), client khởi chạy máy chủ cục bộ và giao tiếp qua
đầu vào và đầu ra tiêu chuẩn (stdio) thay vào đó.

## Điều kiện tiên quyết và cài đặt

Sử dụng Python 3.10 trở lên. Mẫu này đã được thử nghiệm với Python 3.13.17 và
`mcp==2.3.0`. Từ thư mục này:

```shell
python -m venv .venv
```

Kích hoạt môi trường:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Không cần mô hình Azure OpenAI, thông tin xác thực Azure hay triển khai trả phí.

## Khởi động máy chủ ngoại tuyến

Từ thư mục này, hãy khởi chạy bản demo trên địa chỉ loopback trong một cửa sổ terminal đã kích hoạt môi trường:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Hãy để ứng dụng tiếp tục chạy trong suốt các bài thực hành, rồi chạy các lệnh client bên dưới trong một
terminal thứ hai đã được kích hoạt ở cùng thư mục. Dừng máy chủ bằng Ctrl+C
khi hoàn tất. Loopback chỉ chấp nhận kết nối từ máy của bạn; bản demo này
không có xác thực và không phải là bản triển khai dành cho môi trường production.

## Tình huống 1: Tìm kiếm tài liệu

Chạy tìm kiếm tương tác:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Nhập `Azure Functions`, `Key Vault`, hoặc `MCP`; nhập `exit` hoặc `quit` để dừng.
Để chạy một truy vấn đơn có thể tái lập:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Máy chủ `demo_server.py` cung cấp công cụ `microsoft_docs_search` bằng cách sử dụng
`MCPServer`. Công cụ này tìm kiếm một tập hợp tài liệu tham khảo nhỏ được tuyển chọn và gắn nhãn
mọi phản hồi `OFFLINE DEMO`; công cụ không giả vờ truy xuất nội dung Learn trực tiếp.
Một chủ đề không khớp sẽ tạo ra thông báo rõ ràng "Không có tham chiếu cục bộ nào phù hợp".
Đối với lệnh truy vấn đơn, hãy mong đợi `MCP 2026-07-28: server discovery verified.`
và một `OFFLINE DEMO` kết quả chứa URL tổng quan về Azure Functions.

## Kịch bản 2: Tạo kế hoạch học tập

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Bỏ qua các đối số để nhập chủ đề và thời lượng theo cách tương tác. Thời lượng là
giới hạn trong 1–12 tuần để giới hạn các yêu cầu từ xa. Ứng dụng sẽ tìm kiếm
kiến thức nền tảng trong tuần 1, hướng dẫn trong các tuần trung cấp và một dự án/đánh giá trong
tuần cuối cùng. Kế hoạch một tuần bắt đầu với kiến thức nền tảng.

Đầu ra bao gồm một mục cho mỗi tuần và nội dung tài liệu của công cụ,
bao gồm mọi URL nguồn. Đây là kế hoạch dựa trên tìm kiếm có tính xác định, **không phải**
câu trả lời do LLM tạo ra hoặc giáo trình chứng chỉ đã được xác minh. Kết quả có thể trùng lặp
giữa các tuần; bản demo ngoại tuyến cố ý chỉ có một vài tài liệu tham khảo. Hãy xem xét
các nguồn và điều chỉnh bài tập theo mục tiêu học tập của bạn.
Với lệnh ở trên, hãy tìm `# Study plan: Azure Functions` và các mục
`## Week 1` đến `## Week 4`. Giá trị số tuần bằng không sẽ bị từ chối trước khi kết nối.

## Khắc phục sự cố

- **`No module named mcp`:** Kích hoạt môi trường ảo và chạy lại các
  lệnh cài đặt ở trên bằng cùng một `python` tệp thực thi.
- **Không thể kích hoạt trong PowerShell:** Chạy trực tiếp
  trình thông dịch của môi trường ảo bằng `-m pip` để cài đặt và chạy cả lệnh máy chủ
  và máy khách ở trên, thay `python` bằng `.\.venv\Scripts\python.exe`.
- **Không có tham chiếu cục bộ nào khớp:** Hãy thử `Azure Functions`, `Key Vault`, hoặc `MCP`.
  Bản demo ngoại tuyến không tìm kiếm các chủ đề tùy ý.
- **Không thể khám phá từ xa:** Kiểm tra URL và phiên bản mà nhà cung cấp hỗ trợ.
  Chỉ sử dụng `--legacy-server` có chủ đích cho một điểm cuối cũ hơn; điều đó không
  chứng minh khả năng hỗ trợ giao thức hiện tại.
- **Thiếu công cụ tìm kiếm:** Xác nhận máy chủ đã chọn cung cấp
  `microsoft_docs_search`; không phải máy chủ MCP nào cũng có công cụ đó.
- **Thao tác khám phá stdio cục bộ hết thời gian chờ:** Trên Windows với Python 3.13.14 và
  `mcp==2.3.0`, bản demo mặc định hết thời gian chờ khi thực hiện `server/discover` trong một
  môi trường. Đặt `$env:PYTHONUNBUFFERED = "1"` trong PowerShell cho phép
  một số lệnh gọi stdio thành công trong môi trường đó, nhưng không loại bỏ được mọi trường hợp
  hết thời gian chờ. Thay vào đó, hãy dùng [máy chủ HTTP loopback](#start-the-offline-server) nếu
  lệnh gọi vẫn thất bại. Kết quả có thể khác nhau tùy cấu hình.

## Các máy chủ từ xa hiện đại

Chọn điểm cuối hiện đại của riêng bạn với `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

Một [máy chủ ngoại tuyến](#start-the-offline-server) ở trên là một ví dụ. Hãy giữ nó
gắn với loopback; nó không có cơ chế xác thực.

Máy khách sử dụng **MCP 2026-07-28** một cách tường minh. Nó truyền `server/discover`,
xác thực trường tương ứng của máy chủ `supportedVersions`, chấp nhận kết quả đó, liệt kê các công cụ, và
sau đó gọi `microsoft_docs_search`. Chỉ riêng chế độ ngày của SDK cũng có thể khởi tạo quá trình khám phá
ở cục bộ, vì vậy việc chỉ định rõ `send_discover` là điều quan trọng khi kiểm tra máy chủ.
Không có một quy trình `initialize` bắt tay hiện đại. SDK cung cấp siêu dữ liệu theo từng yêu cầu
và các tiêu đề định tuyến HTTP, bao gồm `Mcp-Method` và `Mcp-Name` cho các lệnh gọi công cụ.

Một yêu cầu discovery bị từ chối sẽ kết thúc với mã thoát tiến trình khác 0. Ứng dụng khách không bao giờ
tự động hạ cấp. Nội dung văn bản không được mặc định là JSON; chỉ các kết quả có cấu trúc
mới được tuần tự hóa, còn lỗi từ công cụ, kết quả rỗng và nội dung phi văn bản không được hỗ trợ
sẽ dẫn đến lỗi rõ ràng thay vì biến thành một kế hoạch nghiên cứu thành công.

## Microsoft Learn: Khả năng tương tác với hệ thống cũ tường minh

Vào **ngày 3 tháng 12 năm 2026**, một yêu cầu SDK thực tế tới
`https://learn.microsoft.com/api/mcp` đã trả về
`Method 'server/discover' is not available.` Tìm kiếm trực tiếp và gói hai tuần
chỉ thành công khi có khả năng tương tác với hệ thống cũ được khai báo rõ ràng, thương lượng **2025-06-18**.
Điều đó không chứng minh rằng dịch vụ bên ngoài hỗ trợ MCP 2026-07-28.

Các [quan sát wire ngày 5 tháng 12](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
vẫn giữ lỗi khám phá hiện đại và một quá trình bắt tay cũ riêng biệt/danh mục
mục liệt kê. Họ lại ghi nhận ngày 2025-06-18 mà không gọi bất kỳ công cụ nào. Những bản ghi có ngày
này bổ sung chứ không thay thế cho quan sát ngày 3 tháng 12.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Đây là các lệnh gọi mạng chỉ đọc. `--legacy-server` in phiên bản thực tế đã thương lượng
ra stderr và yêu cầu phải chọn rõ ràng một điểm cuối. Chỉ sử dụng nó khi
bạn định kiểm thử một máy chủ bên ngoài cũ hơn, chứ không phải xác nhận khả năng hỗ trợ hiện đại.
Khi nhà cung cấp nâng cấp, hãy bỏ cờ này và chạy lại bước kiểm tra khám phá nghiêm ngặt.
Không cần khóa API hoặc tài khoản Azure cho các truy vấn Learn này.

## Xác thực ngoại tuyến có thể tái lập

Từ thư mục gốc của kho lưu trữ, sau khi cài đặt các gói phụ thuộc cần thiết cho mẫu này:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Các bài kiểm thử khởi chạy thực tế `MCPServer` các phiên bản, sử dụng bản đã cài đặt `Client`, và
Các bài kiểm thử HTTP kiểm tra những yêu cầu thực sự
được gửi qua loopback: khám phá, liệt kê công cụ/gọi công cụ, siêu dữ liệu phiên bản,
`Mcp-Method`, `Mcp-Name`, và không có bước bắt tay khởi tạo hoặc phiên
tiêu đề. Chúng cũng kiểm thử các tiến trình con CLI, chế độ mặc định stdio, hằng tuần
nội dung, giới hạn đầu vào và việc truyền lỗi. Chúng không kết nối đến dịch vụ đám mây.

Các bài kiểm thử ngoại tuyến không chứng minh rằng VS Code, các nhà cung cấp đã xác thực hoặc
các bản triển khai đám mây của bên thứ ba hỗ trợ phiên bản mục tiêu.

## Tình huống 3: Tài liệu trong trình chỉnh sửa

Để thiết lập Copilot gốc, hãy xem `mcpServers` ví dụ trong
[hướng dẫn trực tiếp trong trình chỉnh sửa](../scenario3/README.md). Tệp đi kèm
[tệp cấu hình](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) sử dụng định dạng do trình chỉnh sửa quản lý `servers`
chỉ để tương thích với Local harness hiện có; đừng dùng nó làm cấu hình gốc cho
workspace-root `.mcp.json`. VS Code tự xử lý khả năng tương thích giao thức, vì vậy
chỉ riêng cấu hình không xác nhận được khả năng hỗ trợ bản sửa đổi mục tiêu.

## Nguồn

- [SDK Python chính thức phiên bản v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Triển khai ứng dụng khách](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Triển khai khám phá phiên](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Quản lý phiên bản MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Máy chủ MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Tiếp theo là gì

Quay lại [nghiên cứu tình huống](../../README.md#check-your-understanding) để so sánh
các tìm kiếm cục bộ và từ xa, hoặc thử tùy chọn [nhánh VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Chạy các kịch bản minh họa

Ứng dụng cục bộ này thực hiện truy xuất tài liệu tham khảo hỗ trợ khách hàng,
truy xuất ca đào tạo y tế và phép tính tài chính thông qua
MCP Python SDK chính thức. Tất cả dữ liệu mẫu đều được dựng lên. Ứng dụng không gọi mô hình,
gửi phiếu hỗ trợ, truy cập hồ sơ sức khỏe điện tử (EHR), đưa ra quyết
định tài chính hoặc sử dụng dịch vụ bên ngoài.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là bài thực hành cục bộ cho [Bài học từ giai đoạn áp dụng ban đầu](../../README.md).
Dành 10–15 phút để chạy và kiểm tra ứng dụng, chưa tính thời gian cài đặt Python và
tải các phần phụ thuộc.

Bài học chính giải thích stdio, JSON-RPC, lược đồ và các thuật ngữ MCP khác.
Trong Python, decorator đăng ký một hàm với máy chủ, còn mô hình Pydantic
mô tả và xác thực dữ liệu có cấu trúc.

## Mục tiêu học tập

- Chạy ứng dụng khách và xác định kết quả của ba công cụ tổng hợp.
- Giải thích vì sao lời nhắc được truy xuất tự nó không đảm bảo có người kiểm tra.

## Yêu cầu

- Python 3.10 trở lên; phiên bản nền của ví dụ là CPython `3.13.17`.
- `mcp==2.3.0`, được khóa phiên bản trong `requirements.txt`.
- `pytest==9.2.0` dùng cho các bài kiểm thử, được khóa phiên bản trong `requirements-test.txt`.

Phiên bản SDK và giao thức là riêng biệt.

## Cài đặt và chạy

Mở terminal tại thư mục gốc của kho lưu trữ, sau đó chuyển đến thư mục mẫu:

```powershell
cd 07-LessonsfromEarlyAdoption\samples\python
```

Trong PowerShell trên Windows:

```powershell
python -m venv .venv
$env:PYTHONUNBUFFERED = "1"
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe client.py
.\.venv\Scripts\python.exe -m pytest tests -q
```

Trên macOS hoặc Linux, chuyển đến `07-LessonsfromEarlyAdoption/samples/python`,
dùng `python3` để tạo môi trường, chạy `export PYTHONUNBUFFERED=1`, và
thay `.\.venv\Scripts\python.exe` bằng `./.venv/bin/python`.
Không cần thông tin xác thực. Ứng dụng khách khởi chạy rồi đóng một tiến trình con
stdio; ứng dụng không duy trì dịch vụ mạng đang lắng nghe.

Khi chạy thành công, ứng dụng khách xuất ra JSON có chứa các giá trị sau, cùng với
các trường khác:

| Trường | Giá trị dự kiến |
| --- | --- |
| `protocol_version` | `"2026-07-28"` |
| `support.article_id` | `"KB-DEMO-001"` |
| `healthcare.case_id` | `"DEMO-001"` |
| `healthcare.synthetic` | `true` |
| `finance.expected_loss_usd` | `"12.00"` |
| `catalog.external_systems` | `[]` |

Lệnh kiểm thử sẽ kết thúc với số lượng kiểm thử thành công lớn hơn không và không có
lỗi. Trong một lần chạy, ứng dụng khách gọi ba công cụ, đọc tài nguyên và truy xuất
lời nhắc kiểm tra; ứng dụng không gọi mô hình.

Chạy `server.py` trực tiếp chỉ khi kết nối một ứng dụng khách MCP stdio. Tiến trình chờ
JSON-RPC trên stdin; đây không phải ứng dụng terminal tương tác. Không bao giờ in
thông tin chẩn đoán ra stdout vì luồng đó chứa các thông điệp giao thức.

## Khắc phục sự cố

- **Không tìm thấy Python:** Cài đặt Python rồi mở lại terminal; dùng
  `python --version` (hoặc `python3 --version` trên macOS/Linux) để kiểm tra.
- **Không thể cài đặt phần phụ thuộc:** Kiểm tra kết nối mạng và khả năng
  truy cập gói, rồi chạy lại lệnh cài đặt trong thư mục mẫu. Các tệp requirements khóa phiên bản của phần phụ thuộc trực tiếp nhưng không khóa mọi gói bắc cầu.
  Các tệp requirements khóa phiên bản của phần phụ thuộc trực tiếp nhưng không khóa mọi gói bắc cầu.
- **Không tìm thấy mô-đun:** Chạy cả lệnh cài đặt lẫn lệnh ứng dụng khách bằng
  Python của môi trường ảo, không phải trình thông dịch của hệ thống.
- **Máy chủ có vẻ đang chờ:** Dừng tiến trình `server.py` được khởi chạy trực tiếp bằng
  Ctrl+C rồi chạy `client.py` thay vào đó. Máy chủ chờ thông điệp giao thức trên
  stdin, không phải lệnh được nhập vào.
- **`server/discover` bị hết thời gian chờ:** Xác nhận `PYTHONUNBUFFERED=1` được đặt trong
  terminal rồi thử lại ứng dụng khách. Chưa rõ cách này có hữu ích hay không: SDK không
  truyền biến đó cho tiến trình con của máy chủ, và hiện tượng hết thời gian chờ vẫn xảy ra ngay cả
  khi biến đã được đặt. Nếu sự cố vẫn tiếp diễn, hãy ghi lại toàn bộ lỗi, phiên bản Python,
  và phiên bản các gói đã cài đặt. Các phần phụ thuộc bắc cầu không được khóa phiên bản có thể khác nhau
  giữa các lần cài đặt.
- **Bài kiểm thử thất bại hoặc đầu ra khác biệt:** Kiểm tra phiên bản Python và SDK đã cài đặt
  rồi đọc lỗi được báo cáo.

## Đọc phần triển khai

[server.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/server.py) đăng ký các công cụ, một tài nguyên và một lời nhắc bằng
`MCPServer` các decorator. Mô hình Pydantic tạo ra lược đồ đầu ra có cấu trúc cho công cụ.
Các kiểu `Literal` Python giới hạn đầu vào hỗ trợ và y tế ở những
giá trị cụ thể; lược đồ chuỗi thập phân giới hạn đầu vào tài chính. Máy chủ trả về
lỗi công cụ tường minh khi đầu vào không hợp lệ. Chú giải công cụ mô tả hành vi
nhưng không cấp hoặc thực thi quyền.

[client.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/client.py) sử dụng chính `sys.executable` của môi trường cho tiến trình con
này. Trong SDK này, chỉ chế độ ứng dụng khách được khóa phiên bản mới cung cấp khả năng khám phá tổng hợp,
vì vậy ứng dụng chủ động gửi `server/discover`, xác thực các phiên bản được trả về,
và dùng kết quả thực. Không chấp nhận kết quả khám phá đã lưu trong bộ nhớ đệm làm bằng chứng.

[tests/test_scenarios.py](../../../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) bao quát cả hai chủ đề hỗ trợ,
ca y tế, tất cả các thành phần nguyên thủy được công bố, ranh giới chính xác về hao hụt và làm tròn
các đối số không hợp lệ, tài nguyên bị thiếu `-32602`, ứng dụng khách được tài liệu hóa
siêu dữ liệu kết quả hiện đại thô của ứng dụng khách và phiên bản không được hỗ trợ `-32022`.

## Nguồn gốc và giới hạn

Việc đăng ký tuân theo mã nguồn chính thức tại
`modelcontextprotocol/python-sdk@2118f14f8a19bc158d8a1cf90af58d85d187f849`:

- [Ví dụ về công cụ và tài nguyên](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py).
- [Ví dụ về lời nhắc](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/prompts/tutorial001.py).
- [Phần triển khai ứng dụng khách](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/client.py).
- [Phần triển khai khám phá và áp dụng](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/src/mcp/client/session.py).

Các dữ liệu mẫu về lĩnh vực và phép tính là ví dụ giảng dạy nguyên bản, không sao chép từ
các hệ thống khách hàng hoặc mô hình lâm sàng/hay tài chính. Chỉ stdio cục bộ được
kiểm thử. HTTP, xác thực, triển khai, định tuyến mô hình, tuân thủ, máy chủ bên ngoài
và việc thực thi ngoài Windows chưa được kiểm thử. Tính tương thích ngược của SDK
không bị tắt và cũng không được các bài kiểm thử này bao quát.

## Tóm tắt và các bước tiếp theo

Quay lại [ba kịch bản](../../README.md#three-illustrative-scenarios)
và so sánh phần mô tả của chúng với đầu ra. Ví dụ này truy xuất dữ liệu tổng hợp
và lời nhắc kiểm tra; không thực thi việc phê duyệt hay gọi mô hình. Sau đó,
hãy thử phần kiểm tra kiến thức trong bài học chính.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
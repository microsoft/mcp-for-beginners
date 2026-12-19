# Ứng dụng khách Python MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Chạy một ứng dụng khách khởi động và giao tiếp với máy chủ MCP cục bộ.

## Bạn sẽ học được gì

Khám phá các khả năng của máy chủ, đọc tài nguyên và gọi một công cụ.

## Điều kiện tiên quyết

Sử dụng CPython **3.13.17** và **mcp==2.3.0**.

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Trên macOS hoặc Linux, kích hoạt bằng `source .venv/bin/activate`.
Client khởi chạy `server.py` qua stdio với `sys.executable`, khám phá
máy chủ, liệt kê các công cụ và tài nguyên, đọc `greeting://World`, và gọi
`add(1, 7)`. Kết quả của công cụ là `{"result": 8}`.
Stdio nghĩa là các tiến trình trao đổi thông điệp thông qua đầu vào và đầu ra tiêu chuẩn;
`sys.executable` xác định trình thông dịch Python đang chạy client.

## Những gì bạn học

`Client(..., mode="2026-07-28")` ngăn tự động chuyển dự phòng sang một kiểu
bắt tay cũ (một lần trao đổi thương lượng giao thức ban đầu). Chế độ ghim lưu vào bộ nhớ đệm một
kết quả khám phá tổng hợp: một giá trị được tạo
cục bộ thay vì nhận từ máy chủ. Do đó,
`session.discover()` có thể trả về mà không cần liên hệ với máy chủ. Máy khách
sử dụng tường minh `send_discover("2026-07-28")`, xác thực `DiscoverResult`, và
áp dụng kết quả được trả về cho các yêu cầu tiếp theo.
Các đối tượng kết quả có kiểu cung cấp `.tools`, `.resources`, và `.resource_templates`;
chúng không phải là các danh sách đơn thuần.

Từ thư mục gốc của kho lưu trữ, hãy chạy các
[bài kiểm thử Python dùng chung](../../../tests/python/README.md).
Chúng cũng thực thi ứng dụng khách từ một thư mục làm việc khác.

Để xem bài tập tùy chọn về tra cứu mã cục bộ, hãy xem
[tra cứu mã qua stdio](./code-lookup/README.md). Bài tập này tìm hiểu sự khác biệt
giữa việc chọn một thư mục, quyền của quy trình và việc dữ liệu mô hình bị lộ.

Mẫu nguồn: [các transport của client SDK chính thức](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Khắc phục sự cố

Nếu client không thể import `mcp`, hãy kích hoạt môi trường mà bạn đã cài đặt
các gói phụ thuộc. Nếu quá trình phát hiện không thành công, hãy kiểm tra đầu ra lỗi và xác minh rằng
các tệp client và server có trong thư mục giải pháp này.

## Kiểm tra mức độ hiểu của bạn

Tại sao máy khách này gửi một yêu cầu khám phá tường minh? Chỉ riêng chế độ ghim có thể
trả về kết quả tổng hợp được lưu trong bộ nhớ đệm thay vì liên hệ với máy chủ.

## Tóm tắt

Máy khách khởi chạy một máy chủ, khám phá các khả năng của máy chủ và gọi một công cụ.

## Tiếp theo là gì

Tiếp tục với [bài học về ứng dụng khách LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
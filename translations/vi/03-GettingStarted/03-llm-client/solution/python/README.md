# Kết nối mô hình với các công cụ MCP

Bài học này nhắm đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kết nối mô hình với máy tính MCP cục bộ thông qua ứng dụng khách Python.

## Bạn sẽ học được gì

Để mô hình chọn một công cụ và trả về kết quả của công cụ đó để đưa ra câu trả lời cuối cùng.

## Điều kiện tiên quyết

Dùng CPython **3.13.17**, **mcp==2.3.0**, và **openai==3.44.0**.
Bạn cần một nhà cung cấp tương thích với OpenAI và một mô hình đã cấu hình.
Xem [ví dụ ứng dụng khách Python](../../../02-client/solution/python/README.md)
để khám phá và dùng stdio (đầu vào và đầu ra tiêu chuẩn).

## Thiết lập và chạy

Từ thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Trên macOS hoặc Linux, dùng `source .venv/bin/activate` và
`[ -e .env ] || cp .env.example .env`. Bước sao chép giữ nguyên
`.env` tệp.
Điền `OPENAI_BASE_URL`, `OPENAI_API_KEY`, và `OPENAI_MODEL` vào `.env`.
một endpoint tương thích OpenAI, chẳng hạn như endpoint của tài nguyên Azure OpenAI của bạn
`https://<resource>.openai.azure.com/openai/v1/`, và tên mô hình đã triển khai.
Tuyệt đối không commit `.env` hoặc gửi thông tin xác thực của nhà cung cấp đến máy chủ MCP.
Giữ tệp ở chế độ riêng tư; các yêu cầu đến nhà cung cấp có thể phát sinh chi phí.
Nhà cung cấp nhận lời nhắc, mô tả công cụ và kết quả của công cụ. Hãy dùng
các ví dụ không nhạy cảm và xem xét chính sách xử lý dữ liệu của nhà cung cấp.

```powershell
python client.py
```

Xem lại tên và đối số công cụ được đề xuất, sau đó nhập `y` để chấp thuận
cuộc gọi. Nếu từ chối hoặc đầu vào không tương tác, thao tác sẽ mặc định bị từ chối mà không gọi
công cụ. Ứng dụng khách in câu trả lời cuối cùng của mô hình ra `Add 2 to 20`. Kết quả
phép tính chính xác là `22`, nhưng cách diễn đạt và hành vi của mô hình có thể khác nhau.

Ứng dụng khách khởi chạy `server.py` qua stdio, chủ động khám phá máy chủ hiện đại
máy chủ, cung cấp các lược đồ công cụ của nó cho mô hình, hỏi ý kiến trước khi thực thi công cụ MCP được chọn
công cụ, rồi trả kết quả của công cụ cho nhà cung cấp để đưa ra câu trả lời cuối cùng.
Tên công cụ không xác định và đối số JSON sai định dạng sẽ gây lỗi rõ ràng.

## Khắc phục sự cố

Nếu thiếu `OPENAI_` biến bắt buộc, hãy kiểm tra rằng `.env` nằm trong
thư mục này và chứa endpoint, khóa API cùng tên mô hình đã triển khai. Nếu
nhà cung cấp từ chối yêu cầu, hãy kiểm tra các giá trị đó và tình trạng
khả dụng của bản triển khai mà không chia sẻ khóa của bạn.

## Những điều bạn học và xác minh

Mô hình chọn công cụ; ứng dụng khách MCP thực thi công cụ đó. Lược đồ công cụ mô tả
các tham số đầu vào của công cụ. Việc giữ lại lệnh gọi công cụ ban đầu của assistant và
`tool_call_id` (mã định danh liên kết kết quả với lệnh gọi) trong cuộc trò chuyện với
nhà cung cấp cho phép mô hình sử dụng kết quả thay vì đoán.

Chạy [các bài kiểm thử Python dùng chung](../../../tests/python/README.md) từ
thư mục gốc của kho lưu trữ. Mock nhà cung cấp ngoại tuyến gửi yêu cầu `add(2, 20)` thông qua một
ứng dụng khách SDK thực và xác minh rằng `22` được trả về cho nhà cung cấp.
Việc thực thi trực tiếp trên đám mây cần thông tin xác thực của nhà cung cấp và mô hình đã triển khai.

Mẫu nguồn: [ứng dụng khách SDK chính thức](https://py.sdk.modelcontextprotocol.io/client/).

## Kiểm tra mức độ hiểu

Ai thực thi công cụ mà mô hình chọn? Ứng dụng khách MCP gọi máy chủ MCP,
rồi trả kết quả về cho mô hình.

## Tóm tắt

Ứng dụng khách thực thi công cụ do mô hình chọn và trả kết quả về cho mô hình.

## Tiếp theo

Tiếp tục với [dùng máy chủ trong VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
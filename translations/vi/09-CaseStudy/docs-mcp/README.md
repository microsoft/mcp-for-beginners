# Nghiên cứu tình huống: Tra cứu tài liệu và lập kế hoạch học tập bằng MCP

Đưa tài liệu vào terminal hoặc trình soạn thảo của bạn thông qua một công cụ MCP. Bài
học này sử dụng Python SDK chính thức để tìm kiếm tài liệu, sau đó tái sử dụng khả năng
tìm kiếm đó để xây dựng kế hoạch học tập theo từng tuần.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời lượng:** 45–90 phút, không tính thời gian cài đặt và
tải xuống. Hãy bắt đầu với bài thực hành client [của mô-đun 3](../../03-GettingStarted/02-client/README.md)
và [mô-đun 8](../../08-BestPractices/README.md). Bạn cần Python 3.10 trở lên
và một terminal; quá trình cài đặt cần có Internet. Bài thực hành cục bộ mặc định
không cần tài khoản hoặc kết nối mạng liên tục.

Client là chương trình yêu cầu một công cụ; server cung cấp công cụ đó.
*stdio* có nghĩa là các chương trình trao đổi thông điệp thông qua đầu vào và đầu ra tiêu chuẩn.
Hướng dẫn này sử dụng Streamable HTTP cho cả server cục bộ và ví dụ từ xa tùy chọn.
Không có `--server` (hoặc có `--server demo`), client Python
sẽ khởi chạy server cục bộ và thay vào đó sử dụng stdio.

## Mục tiêu học tập

- Kết nối client với server MCP qua stdio hoặc Streamable HTTP.
- Xác minh khả năng hỗ trợ MCP 2026-07-28 bằng một yêu cầu khám phá thực tế.
- Khám phá và gọi `microsoft_docs_search` với một truy vấn.
- Xử lý kết quả văn bản có kiểu, đầu ra có cấu trúc và lỗi công cụ.
- Chuyển một chủ đề và khoảng thời gian thành kế hoạch học tập dựa trên tài liệu được trả về.
- Cấu hình client của trình soạn thảo mà không nhầm lẫn cấu hình client với khả năng tương thích
  giao thức của server.

## Ranh giới giao thức và nhà cung cấp

Các ví dụ Python có thể chạy sử dụng `mcp==2.3.0` và MCP **2026-07-28** theo mặc định.
Chúng sử dụng một server SDK cục bộ thực tế cùng bộ tài liệu tham khảo ngoại tuyến được tuyển chọn và ghi nhãn rõ ràng.
Không cần mô hình hoặc tài khoản đám mây.

Vào ngày **3 tháng 12 năm 2026**, endpoint Microsoft Learn công khai đã từ chối một
yêu cầu khám phá hiện đại với `Method 'server/discover' is not available.`
Một lần chạy tương thích cũ được chỉ định rõ ràng đã thương lượng **2025-06-18** và truy xuất tài liệu thành công.
Vì vậy, ví dụ không bao giờ âm thầm hạ cấp: hoạt động hiện đại tại chỗ
và khả năng tương tác với hệ thống bên ngoài dùng giao thức cũ là hai bài thực hành riêng biệt.

MCP hiện đại dựa trên yêu cầu, không phải một phiên khởi tạo. Xem
[quản lý phiên bản và khả năng tương thích](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP là một phương thức truyền tải; điều đó không có nghĩa mọi kết quả tìm kiếm đều được
truyền theo từng token. Các ví dụ chờ kết quả công cụ có kiểu.

## Tình huống 1: Tìm kiếm tài liệu

Tìm cả hai nhánh trong [chỉ mục giải pháp](./solution/README.md). Làm theo
[hướng dẫn thiết lập Python](./solution/python/README.md), khởi chạy HTTP cục bộ
server như mô tả ở đó, rồi chạy lệnh từ `solution/python` thư mục trong
một terminal khác:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Client truyền `server/discover`, kiểm tra `supportedVersions`, liệt kê các công cụ,
và gọi `microsoft_docs_search`. Công cụ in tài liệu được trả về thay vì
giả định rằng mọi khối văn bản đều có cùng một cấu trúc JSON dành riêng cho nhà cung cấp.

Để sử dụng tương tác, bỏ `--query` và nhập một số truy vấn.
Kiểm tra [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) và phần dùng chung
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) để theo dõi luồng yêu cầu.

### Bài thực hành: Kết nối với Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Nếu yêu cầu khám phá nghiêm ngặt bị từ chối, hãy quan sát mã thoát khác 0; đừng mô tả điều đó
là một kết nối hiện đại thành công. Để chủ ý sử dụng dịch vụ bên ngoài cũ hơn,
hãy chạy lại với cờ tương thích được chỉ định rõ ràng:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Ghi lại phiên bản được thương lượng và in ra stderr. So sánh với bản minh họa hiện đại
cục bộ. Một lượt tìm kiếm thành công tự nó không xác định được giao thức thuộc thời kỳ nào.

## Tình huống 2: Tạo kế hoạch học tập hằng tuần

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI chấp nhận cùng các đầu vào về chủ đề và thời lượng như bài thực hành
trò chuyện web trước đây. Công cụ truy xuất tài liệu nguồn cho từng tuần và tạo Markdown
với các mục về kiến thức nền tảng, hướng dẫn và phần đánh giá/dự án cuối kỳ. Bỏ qua các đối số
để nhập giá trị tương tác.

Đầu ra là kế hoạch dựa trên tìm kiếm, không phải câu trả lời do LLM tạo ra hay một đề cương
chứng chỉ hoàn chỉnh. Các tài liệu tham khảo ngoại tuyến được giới hạn có chủ đích.
Đọc phần triển khai trong [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Bài thực hành: So sánh tài liệu học tập ngoại tuyến và trực tuyến

1. Tạo kế hoạch học tập cục bộ kéo dài bốn tuần cho `Azure Functions`.
2. Quan sát nhãn `OFFLINE DEMO` và bộ tài liệu nguồn nhỏ có chủ đích.
3. Tạo kế hoạch hai tuần dựa trên Learn bằng lệnh tương tác
   trong [README của giải pháp](./solution/python/README.md).
4. So sánh các nguồn được trả về, xác định nội dung lặp lại và điều chỉnh
   mục tiêu học tập của bạn. Hãy coi nội dung công cụ là dữ liệu nguồn, không phải chỉ dẫn cần thực thi.
5. Thử thời lượng bằng không và xác nhận ứng dụng từ chối thay vì
   tạo một kế hoạch không giới hạn hoặc trống.

## Tình huống 3: Sử dụng công cụ tài liệu trong VS Code

Để thiết lập GitHub Copilot gốc, hãy dùng định dạng `.mcp.json` ở thư mục gốc workspace
với `mcpServers`, hoặc thêm server vào **Copilot Global** từ phần
tùy chỉnh server MCP trong VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Đừng đặt định dạng gốc này trong `.vscode/mcp.json`; tệp do trình soạn thảo quản lý đó
sử dụng `servers` schema dành cho Local harness đã lỗi thời. Xem
[hướng dẫn trong trình soạn thảo](./solution/scenario3/README.md) để biết chi tiết thiết lập.
VS Code tự xử lý khả năng tương thích giao thức; JSON này không xác nhận rằng
server hỗ trợ MCP 2026-07-28. Các bước trong giao diện đồ họa chưa được kiểm thử tại đây.

## Kiểm tra mức độ hiểu bài

Vì sao kết quả ngoại tuyến lặp lại qua các tuần? Server cục bộ tìm kiếm trong một
danh sách nhỏ được tuyển chọn; nó không tìm kiếm web trực tiếp. Vì sao tìm kiếm trực tiếp
thành công không chứng minh khả năng hỗ trợ giao thức hiện tại? Server bên ngoài có thể thương lượng
một phiên bản cũ hơn. Để biết cách xử lý lỗi thiết lập và đầu ra mong đợi, xem
[giải pháp Python](./solution/python/README.md#troubleshooting).

## Tóm tắt

Bạn đã gọi một công cụ chỉ đọc cục bộ và sử dụng kết quả của nó trong kế hoạch học tập.
Hãy xác minh nguồn trước khi sử dụng và phân biệt khả năng tương tác với giao thức cũ
với hoạt động khám phá theo giao thức hiện tại.

## Tài nguyên bổ sung

- [Python SDK chính thức, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server MCP của Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Cấu hình server MCP trong VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Tiếp theo là gì

- Trước đó: [Mô-đun 8: Các phương pháp hay nhất](../../08-BestPractices/README.md)
- Chọn một nghiên cứu tình huống khác: [Tổng quan nghiên cứu tình huống](../README.md)
- Sau các nghiên cứu tình huống: [Mô-đun 5: Chủ đề nâng cao](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
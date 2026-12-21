# Bài thực hành 3: Xây dựng và gỡ lỗi máy chủ thời tiết

Xuất bản một công cụ thời tiết, tài nguyên và lời nhắc có kiểu bằng MCP SDK **2.3.0**,
sau đó kiểm tra hành vi của chúng qua stdio và Streamable HTTP.
Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Trình độ:** Trung cấp. **Thời lượng:** 45–90 phút, chưa tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây.

## Mục tiêu học tập

- Khai báo các ràng buộc đầu vào và đầu ra có cấu trúc của công cụ.
- Phân biệt lỗi thực thi công cụ với lỗi giao thức JSON-RPC.
- Cung cấp tài nguyên và lời nhắc bên cạnh công cụ.
- Gỡ lỗi máy chủ sử dụng giao thức hiện hành mà không cần bắt tay kiểu cũ.
- Kết nối máy chủ lưu trữ trên máy tính để bàn tương thích mà không giả định rằng đã có sẵn các tệp Toolkit được tạo tự động.

## Điều kiện tiên quyết

Hoàn thành [Bài thực hành 2](../lab2/README.md). Sử dụng CPython **3.13.17**, tùy chọn
debugpy **1.8.22**, và Inspector tùy chọn **2.18.0** với Node.js **26.14.0 LTS**.
Tất cả lệnh cài đặt/và chạy đều có trong [README của mẫu thời tiết](code/weather_mcp/README.md).

## Khảo sát máy chủ

Một **công cụ MCP** thực hiện một thao tác, một **tài nguyên** cung cấp dữ liệu được định danh bằng
URI, còn một **lời nhắc** là mẫu thông điệp có thể tái sử dụng. Một lược đồ mô tả
các trường và ràng buộc mà ứng dụng khách có thể kiểm tra trước khi gọi công cụ.

Mở [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` là lớp máy chủ cấp cao trong SDK 2.x; nó thay thế lớp của phiên bản 1.x
`FastMCP` tên. Hàm `get_weather` chấp nhận một
địa điểm không rỗng, có giới hạn và trả về một mô hình Pydantic. SDK tạo cả lược đồ đầu vào `Weather` lẫn đầu ra, đồng thời tạo ra
dữ liệu giảng dạy xác định thay vì dự báo ngẫu nhiên. `structuredContent`.

Công cụ trả về dữ liệu giảng dạy xác định thay vì dự báo ngẫu nhiên.
Trường `source` cho biết kết quả không phải dữ liệu thời tiết trực tiếp. Địa điểm trống hoặc chỉ chứa khoảng trắng
sẽ gây ra lỗi; lỗi không được trả về dưới dạng chuỗi thành công.

Tài nguyên `weather://guide` giải thích giới hạn này. Lời nhắc yêu cầu mô hình nêu rõ điều đó. Dùng Inspector để liệt kê và gọi cả ba loại khả năng; đừng nhầm mẫu lời nhắc với chỉ thị tự động chạy `weather_report`
công cụ.
công cụ tự động.
công cụ một cách tự động.

## Chạy và kết nối

Làm theo [hướng dẫn thiết lập mẫu](code/weather_mcp/README.md#install-and-run).
Điểm vào hỗ trợ `stdio`, `http`, cùng bí danh `streamable-http` .
HTTP lắng nghe tại `http://127.0.0.1:3001/mcp`, với các bước kiểm tra Host/và Origin tường minh,
phản hồi JSON và các yêu cầu không trạng thái.

Trong Toolkit Agent Builder sử dụng giao thức hiện hành, hãy thêm điểm cuối này làm máy chủ MCP Streamable HTTP tùy chỉnh và chọn một bản triển khai mô hình có sẵn. Hãy hỏi:
Hãy xác minh rằng câu trả lời nêu rõ dữ liệu tổng hợp.
`What does the Seattle weather fixture say, and is it a live forecast?`
Hãy xác minh rằng câu trả lời nêu rõ dữ liệu tổng hợp.

Nếu bạn không có bản triển khai được phê duyệt, hãy bỏ qua Agent Builder và dùng
Inspector hoặc các bài kiểm thử tự động bên dưới. Mẫu này không cung cấp hồ sơ khởi chạy Agent Builder
tự động.

## Gỡ lỗi và xác minh

Dùng [hướng dẫn thiết lập và lệnh CLI của Inspector](../inspector/README.md).
Khám phá máy chủ, liệt kê các công cụ/tài nguyên/lời nhắc, gọi `get_weather`, đọc
`weather://guide`, và lấy `weather_report` bằng đối số địa điểm.
Kiểm tra nội dung công cụ có cấu trúc và các gợi ý bộ nhớ đệm hiện có. CLI của Inspector
có thể bỏ qua phần bao ngoài trên dây của `resultType: "complete"`.
Với Seattle, kết quả mong đợi là `temperature_c` 21, `condition` `Sunny`, và một `source`
định danh kết quả là dữ liệu mẫu phục vụ giảng dạy. Các giá trị này không phải
dự báo cho bất kỳ thành phố nào.

Các [hướng dẫn gỡ lỗi của mẫu](code/weather_mcp/README.md#debug-and-test)
chỉ khởi chạy debugpy trên loopback. Đặt điểm ngắt trong `get_weather`, kết nối
VS Code rồi gọi nó từ ứng dụng khách. Việc tiến trình trình gỡ lỗi khởi chạy không
chứng minh rằng một máy chủ trực quan đã kết nối.

Trong môi trường xác thực ở thư mục gốc của mô-đun, hãy chạy:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Đây là các tuyến SDK thực, không chỉ là lời gọi trực tiếp đến hàm Python. Các bài kiểm thử bao gồm
siêu dữ liệu và tiêu đề định tuyến hiện hành, tài nguyên/lời nhắc, đầu vào không hợp lệ,
lỗi thiếu tài nguyên `-32602`, và các yêu cầu HTTP độc lập không cần
khởi tạo hoặc ID phiên.

## Kiểm tra và khắc phục sự cố

Tại sao lại cung cấp cả công cụ lẫn tài nguyên? Công cụ trả về một quan sát có cấu trúc
cho một địa điểm; tài nguyên giải thích cách diễn giải quan sát đó. Lời nhắc
là mẫu và bản thân nó không gọi công cụ. Địa điểm để trống là
lỗi, không phải dự báo.

Nếu cổng HTTP đang bận hoặc Inspector không thể kết nối, hãy dừng trình lắng nghe khác
và kiểm tra URL cùng giao thức truyền tải trong
[hướng dẫn khắc phục sự cố của mẫu](code/weather_mcp/README.md#troubleshooting).

Bạn đã khám phá cả ba loại khả năng và các giới hạn của chúng. Quay lại
[bài học trước: Bài thực hành 2](../lab2/README.md), hoặc tiếp tục đến
[Bài thực hành 4: Tự động hóa quy trình phát triển](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
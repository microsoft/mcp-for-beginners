# Bài thực hành 2: Kết nối tác tử trình duyệt với các công cụ MCP hiện đại

Xây dựng tác tử tự động hóa trình duyệt có khả năng khám phá công cụ, điều hướng trang bằng
Playwright và tùy chọn gửi kết quả công cụ đến mô hình Microsoft Foundry.
Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Trình độ:** Trung cấp. **Thời lượng:** 45–90 phút, không bao gồm khâu thiết lập, tải xuống,
và cấp phát tài nguyên đám mây.

## Mục tiêu học tập

- Phân biệt máy chủ tác tử, máy khách MCP, máy chủ MCP và API của nhà cung cấp mô hình.
- Khám phá các khả năng của máy chủ mà không cần quy trình bắt tay khởi tạo kiểu cũ.
- Điều hướng trang và trích xuất nội dung hiển thị bằng trình duyệt headless thực tế.
- Chuyển đổi lược đồ và kết quả công cụ MCP có kiểu thành thông điệp của nhà cung cấp mô hình.
- Giới hạn quyền, chi phí và vòng lặp gọi công cụ.

## Điều kiện tiên quyết

Hoàn thành [Bài thực hành 1](../lab1/README.md), sau đó cài đặt CPython **3.13.17**.
Mẫu này cố định phiên bản MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
và debugpy tùy chọn **1.8.22**. Lệnh cài đặt, cả hai kiểu truyền tải và các bài kiểm thử
nằm trong [mẫu có thể chạy](code/README.md).

## Cách công cụ trình duyệt hoạt động

Máy chủ [trình duyệt](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) sử dụng SDK Python và bao bọc
API Chromium của Playwright. Playwright điều khiển trình duyệt từ Python. Công cụ
duy nhất của máy chủ, `inspect_lesson_page`, tải một trang được đóng gói sẵn
thông qua cơ chế chặn yêu cầu của Playwright; mọi yêu cầu trình duyệt khác đều bị
hủy. Không cần tài khoản, thu thập dữ liệu trang web, tải tệp lên hay thay đổi trang web thực tế.
Đây là một bộ điều hợp trình duyệt được giới hạn có chủ đích, không phải là giải pháp thay thế
cho mọi công cụ trong dự án Playwright MCP bên ngoài.

## Chạy và kiểm tra tác tử

1. Làm theo [hướng dẫn thiết lập mẫu](code/README.md#install-and-run) và chạy `agent.py`
   mà không có `--model`.
2. Tìm `MCP 2026-07-28` và `"resultType": "complete"` trong kết quả đầu ra.
   Kết quả có cấu trúc gồm tiêu đề `MCP browser lesson` và ba
   đề mục: `Browser automation with MCP`, `Discover`, và `Inspect`.
3. So sánh văn bản được trả về với [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Thay đổi
   văn bản trong bản sao cục bộ, chạy lại tác tử và quan sát kết quả đầu ra đã thay đổi.
   Sau đó khôi phục văn bản ban đầu.

Mở [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Kết nối cố định
`mode="2026-07-28"` và gửi `client.session.send_discover("2026-07-28")`
một cách tường minh, sau đó xác thực và chấp nhận phản hồi. Kết quả khám phá được lưu trong bộ nhớ đệm hoặc tạo giả lập không phải là bằng chứng đầy đủ về phản hồi từ máy chủ.
phản hồi từ máy chủ.
SDK gắn phiên bản giao thức và các khả năng của máy khách vào từng yêu cầu;
không có quy trình bắt tay khởi tạo hay phiên giao thức ngầm định.

Phần tích hợp mô hình liệt kê các công cụ, chuyển từng công cụ `input_schema` cho nhà cung cấp,
ghi lại ID lệnh gọi công cụ của trợ lý, gọi công cụ đã chọn rồi trả về
toàn bộ kết quả có cấu trúc trong thông điệp công cụ tương ứng. Công cụ không xác định và
đối số sai định dạng sẽ báo lỗi rõ ràng. Giới hạn vòng lặp ở tám lượt gọi mô hình.

## Kết nối mô hình hoặc máy chủ trực quan

Đường dẫn [mô hình tùy chọn](code/README.md#optional-microsoft-foundry-inference)
sử dụng Azure OpenAI trong Microsoft Foundry Models thông qua `/openai/v1/` API. Cung cấp
tên triển khai của riêng bạn thông qua `AZURE_OPENAI_DEPLOYMENT`. Chạy với `--model`
sẽ phát sinh chi phí suy luận; lần chạy mặc định thì không.

Để dùng máy chủ trực quan trên máy tính, hãy khởi chạy `browser_server.py http` và thêm một máy chủ
Streamable HTTP tại `http://127.0.0.1:3001/mcp`. Sử dụng
[Inspector 2.18.0](../inspector/README.md) hoặc phiên bản Toolkit hỗ trợ
giao thức hiện tại. Đừng chọn tất cả công cụ từ danh mục bên ngoài chỉ
để kết nối hoạt động. Xác minh quá trình khám phá và chỉ bật công cụ cần thiết
cho bài tập này.

Nếu máy chủ vẫn gửi `initialize`, điều đó không chứng minh đường dẫn giao thức hiện tại của bài thực hành này.
Hãy dùng máy khách Python đã cố định phiên bản thay vì âm thầm hạ cấp.
Các tác tử do Foundry lưu trữ từ xa không thể truy cập điểm cuối loopback này.

## Kiểm thử và suy ngẫm

Từ thư mục mô-đun, hãy dùng [lệnh kiểm thử đầy đủ](../README.md#install-and-test-the-complete-module).
Bài kiểm thử trình duyệt chạy Chromium thực tế trên dữ liệu mẫu được đóng gói sẵn; các bài kiểm thử nhà cung cấp
dùng OpenAI SDK thực tế cùng các phản hồi HTTP có kiểu và định tuyến công cụ MCP thực tế.
Không sử dụng thông tin xác thực đám mây.

Giải thích ranh giới nào ngăn nội dung trang trở thành chỉ dẫn,
vì sao công cụ này không có tham số URL tùy ý, và các
`resultType`/`structuredContent` trường này khác với thông điệp trò chuyện của nhà cung cấp như thế nào.

**Đối chiếu:** Mô hình nhận văn bản trang dưới dạng dữ liệu công cụ không đáng tin cậy, trong khi
máy chủ giới hạn điều hướng vào trang được đóng gói sẵn. Kết quả MCP mô tả
lệnh gọi công cụ; thông điệp của nhà cung cấp chứa cuộc hội thoại và phản hồi của công cụ.
Chỉ dẫn của mô hình không phải là ranh giới thực thi.

Nếu thiếu Chromium, hãy chạy lại lệnh cài đặt trình duyệt trong môi trường mẫu
của bạn. Đối với lỗi kết nối hoặc lỗi từ nhà cung cấp, hãy xem
[hướng dẫn khắc phục sự cố của mẫu](code/README.md#troubleshooting).

Bạn đã khám phá một máy chủ và kiểm tra một trang được giới hạn. Hãy quay lại
bài học [trước: Bài thực hành 1](../lab1/README.md), hoặc tiếp tục đến
[Bài thực hành 3: Xây dựng và gỡ lỗi máy chủ thời tiết](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
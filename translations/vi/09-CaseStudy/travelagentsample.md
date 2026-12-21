# Nghiên cứu tình huống: Các tác nhân du lịch Azure AI

## Tổng quan

[Các tác nhân du lịch Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
là một ứng dụng tham chiếu đa tác nhân. Bộ điều phối của ứng dụng diễn giải một yêu cầu du lịch
và gọi các công cụ chuyên biệt thông qua các ứng dụng khách MCP. MCP chuẩn hóa các tương tác
với công cụ đó; bản thân MCP không điều phối các tác nhân hoặc lưu trữ cuộc trò chuyện.

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời gian:** 20–40 phút, không bao gồm thời gian thiết lập, tải xuống,
và cấp phát tài nguyên đám mây. Trước tiên, hãy hoàn thành [bài thực hành về tài liệu](./docs-mcp/README.md)
đầu tiên. Cuộc khảo sát này yêu cầu một trình duyệt và mã nguồn được liên kết; việc chạy
ứng dụng là tùy chọn.

Một *bộ điều phối* là mã ứng dụng điều phối các bước. Một máy khách MCP
kết nối ứng dụng đó với máy chủ, nơi cung cấp các thao tác được gọi là công cụ.

Mô tả này tuân theo
[README upstream tại revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
được rà soát vào ngày 3 tháng 12 năm 2026. Khả năng tương thích của ứng dụng bên ngoài với
MCP 2026-07-28 chưa được xác minh tại đây. Mô tả kiến trúc không phải là bằng chứng về
hỗ trợ giao thức hoặc mức độ sẵn sàng đưa vào production.

## Mục tiêu học tập

- Phân biệt điều phối ứng dụng với quyền truy cập công cụ MCP.
- Theo dõi yêu cầu của người dùng qua các dịch vụ chuyên biệt rồi quay lại giao diện người dùng.
- So sánh các framework điều phối trong khi vẫn giữ ranh giới công cụ nhất quán.
- Xác định triển khai, danh tính, suy luận mô hình và khả năng quan sát thuộc về đâu.

## Kiến trúc

![Giao diện ứng dụng du lịch, các bộ điều phối và máy chủ công cụ MCP được lưu trữ độc lập](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Ứng dụng phía nguồn mô tả ba tùy chọn điều phối độc lập:
**LangChain.js**, **LlamaIndex.TS**, và **Microsoft Agent Framework**. Mỗi
bộ điều phối phối hợp các tác tử và ứng dụng khách MCP. Các máy chủ MCP được triển khai
độc lập bằng Python, Node.js, Java và .NET.

Các trách nhiệm của tác nhân được ghi lại là:

| Thành phần | Trách nhiệm |
|---|---|
| Hiểu truy vấn của khách hàng | Trích xuất sở thích du lịch từ yêu cầu của người dùng. |
| Đề xuất điểm đến | Gợi ý điểm đến dựa trên những sở thích đó. |
| Lập kế hoạch hành trình | Xây dựng lịch trình và kế hoạch du lịch. |
| Echo Ping | Cung cấp một ví dụ máy chủ MCP nhỏ để kiểm tra kết nối. |

Các container hỗ trợ triển khai lên Azure Container Apps. README của dự án upstream
cũng mô tả việc đo lường bằng OpenTelemetry và Aspire Dashboard. Bộ
điều phối, nhà cung cấp mô hình và các máy chủ MCP là những thành phần riêng biệt: việc thay đổi một
điểm cuối mô hình không nhất thiết phải thay đổi lược đồ đầu vào của một công cụ.

Đừng giả định rằng mọi bản triển khai đều có Azure AI Search, rằng máy chủ MCP quản lý cuộc hội thoại hoặc các biện pháp kiểm soát danh tính được bật chỉ
vì ứng dụng chạy trên Azure. Hãy kiểm tra biến thể upstream được chọn
và cấu hình triển khai để xác nhận các thuộc tính đó.
và cấu hình triển khai để xác nhận các thuộc tính đó.

## Thực hiện yêu cầu đi công tác

Hãy xem xét yêu cầu: "Lên kế hoạch cho chuyến tham quan Paris kéo dài ba ngày với các bảo tàng và phương tiện công
cộng."

1. Giao diện gửi yêu cầu đến bộ điều phối ứng dụng đã chọn.
2. Thành phần phân tích truy vấn trích xuất điểm đến, thời lượng và
   sở thích. Phía máy chủ giữ lại mọi trạng thái hội thoại cần thiết.
3. Bộ điều phối sử dụng các ứng dụng khách MCP để gọi những công cụ điểm đến và
   công cụ hành trình phù hợp. Mỗi máy chủ tự xác thực các đối số của công cụ.
4. Bộ điều phối kết hợp kết quả từ các công cụ với đầu ra của mô hình rồi trả về một kế hoạch
   cho giao diện.
5. Hệ thống quan sát ghi lại từng lệnh gọi để có thể
   phân biệt lỗi với đề xuất chưa hoàn chỉnh hoặc không được hỗ trợ.

Đây là dấu vết khái niệm của các thành phần được tài liệu hóa, không phải là một lần thực thi đã được
ghi lại. Các đề xuất du lịch không phải là đặt chỗ đã được xác nhận. Bất kỳ tiện ích mở rộng
nào thực hiện đặt chỗ hoặc thanh toán đều cần được phê duyệt rõ ràng và được cấp quyền ở phía máy chủ;
chú thích của công cụ chỉ là gợi ý, không phải cơ chế thực thi quyền.

## Khảo sát thực hành

Hãy dùng hướng dẫn upstream về
[thiết lập và kiến trúc](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
cho phiên bản đã chọn thay vì sao chép một tập lệnh triển khai cũ.

1. Trong README được liên kết, tìm sơ đồ kiến trúc và chọn một
   bộ điều phối. Xác định giao diện người dùng, bộ điều phối và các máy chủ công cụ trên sơ đồ.
2. Ghi lại đường đi của yêu cầu Paris từ người dùng đến dịch vụ lập lịch trình
   và quay lại. So sánh đường đi đó với [dấu vết khái niệm ở trên](#follow-a-travel-request).
3. Tùy chọn: kiểm tra phần triển khai đã chọn để truy vết lược đồ của một công cụ và
   cách triển khai công cụ đó. Ghi lại đầu vào, đầu ra, nguồn dữ liệu và lỗi của công cụ.
4. Nếu chạy công cụ trong môi trường của riêng bạn, hãy kiểm tra phiên bản giao thức thực tế.
   Với MCP 2026-07-28, hãy gửi một yêu cầu với `2026-07-28` phiên bản trong
   `_meta` (ví dụ `server/discover`, sau đó kiểm tra `supportedVersions`),
   sau đó liệt kê và gọi một công cụ chỉ đọc. Một `initialize` bắt tay thành công chứng minh
   chỉ khả năng tương tác với phiên bản cũ, chứ không chứng minh hỗ trợ giao thức hiện tại.
5. So sánh cùng ranh giới công cụ đó trong một biến thể điều phối khác. Phân biệt
   trạng thái đặc thù của khung với thông điệp giao thức và logic nghiệp vụ.

Bản xem trước cục bộ ở thượng nguồn sử dụng Docker Model Runner và một mô hình lớn; đây
không thuộc bộ kiểm thử Python ngoại tuyến của mô-đun này. Việc triển khai Azure có thể tạo ra
các tài nguyên phát sinh chi phí. Hãy xem xét các điều kiện tiên quyết, ước tính chi phí, cài đặt danh tính,
và hướng dẫn dọn dẹp trước khi chạy.

Nếu đường dẫn nguồn đã thay đổi, hãy dùng README được ghim ở trên thay vì cho rằng
nhánh mới nhất vẫn giống hệt. Nếu mô hình cục bộ hoặc vùng chứa không khởi động được,
hãy kiểm tra các điều kiện tiên quyết và nhật ký ở upstream; bài tập sơ đồ không
yêu cầu triển khai.

## Kiểm tra mức độ hiểu của bạn

Thành phần nào điều phối các tác tử? Bộ điều phối làm việc đó; MCP truyền tải
các yêu cầu công cụ từ máy khách đến máy chủ. Một đề xuất không phải là đặt chỗ đã được xác nhận.
Đối với công cụ đặt chỗ, hãy yêu cầu phê duyệt rõ ràng và thực thi việc kiểm soát quyền truy cập tại
máy chủ, chứ không chỉ trong lời nhắc.

## Các mẫu có thể chuyển giao

Giữ việc điều phối trong ứng dụng, cung cấp các giao diện công cụ có phạm vi hẹp, và
xác thực dữ liệu tại ranh giới máy chủ. Sử dụng danh tính và quyền ủy quyền riêng cho từng yêu cầu
đối với các công cụ HTTP được bảo vệ thay vì dựa vào kết nối trước đó hoặc mã định danh phiên. Ưu tiên
luồng
[ủy quyền MCP hiện tại](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
cho các máy chủ từ xa được bảo vệ; lấy thông tin xác thực stdio từ môi trường.

Đây là các khuyến nghị thiết kế cho phần triển khai của bạn, không phải khẳng định rằng
mọi biến thể upstream đều đã triển khai chúng.

## Tài liệu tham khảo

- [Mã nguồn Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Quản lý phiên bản MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Ứng dụng khách tài liệu MCP hiện đại chạy cục bộ](./docs-mcp/solution/python/README.md)

## Tiếp theo là gì

- Trước đó: [Truy xuất tài liệu](./docs-mcp/README.md)
- Tình huống tiếp theo tùy chọn: [Cập nhật các mục Azure DevOps từ YouTube](./UpdateADOItemsFromYT.md)
- Quay lại: [Tổng quan về các nghiên cứu điển hình](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
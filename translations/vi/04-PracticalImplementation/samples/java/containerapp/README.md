# Máy tính kiểm tra an toàn nội dung

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sử dụng Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 và
LangChain4j 1.24.1. Máy khách MCP chọn rõ ràng `2026-07-28`, không có
phương án dự phòng cũ.

Đây là nhánh nâng cao tùy chọn của
[bài học triển khai thực hành](../../../README.md), ước tính mất 60–120
phút, không tính thời gian thiết lập, tải xuống và cấp phát tài nguyên đám mây. Bạn cần
thành thạo Java, chạy máy chủ MCP qua HTTP và sử dụng biến môi trường.
Các bài kiểm thử ngoại tuyến không cần tài nguyên Azure; bài tập web cần một
mô hình Microsoft Foundry đã triển khai, tài nguyên Azure Content Safety và một
máy chủ máy tính đang chạy. Các dịch vụ đám mây có thể phát sinh phí.

Bạn sẽ theo dõi lời nhắc qua bước sàng lọc, mô hình và công cụ máy tính, đồng thời
xác định những bước kiểm tra nào không thay thế việc xác thực hoặc phân quyền.
LangChain4j là thư viện Java kết nối mô hình với máy khách MCP. Một
điểm cuối là địa chỉ ứng dụng dùng để truy cập một dịch vụ. Một bản
triển khai mô hình là mô hình được cung cấp tại một điểm cuối dịch vụ.

## Kiến trúc hệ thống

Dự án này minh họa một ứng dụng web kiểm tra an toàn nội dung trước khi chuyển lời nhắc của người dùng đến dịch vụ máy tính thông qua Model Context Protocol (MCP).

![Sơ đồ tuần tự minh họa bước sàng lọc lời nhắc, các lệnh gọi máy tính và bước sàng lọc phản hồi.](../../../../../../translated_images/vi/plant.b079fed84e945b7c.webp)

Bước "Hiển thị cảnh báo" trong sơ đồ chưa đầy đủ đối với phản hồi không an toàn:
phần phân tích an toàn được hiển thị cũng bao gồm nội dung phản hồi bị gắn cờ.

### Cách hoạt động

1. **Đầu vào của người dùng**: Người dùng nhập lời nhắc tính toán vào giao diện web
2. **Sàng lọc an toàn nội dung (Đầu vào)**: Lời nhắc được phân tích bằng Azure Content Safety API
3. **Quyết định an toàn (Đầu vào)**:
   - Nếu nội dung an toàn (mức độ nghiêm trọng < 2 ở tất cả các danh mục), nội dung sẽ được chuyển đến máy tính
   - Nếu nội dung bị gắn cờ là có khả năng gây hại, quy trình sẽ dừng và trả về cảnh báo
4. **Tích hợp máy tính**: Nội dung an toàn được xử lý bằng LangChain4j, giao tiếp với máy chủ máy tính MCP
5. **Sàng lọc an toàn nội dung (Đầu ra)**: Phản hồi của bot được phân tích bằng Azure Content Safety API
6. **Quyết định an toàn (Đầu ra)**:
   - Nếu phản hồi của bot an toàn, phản hồi sẽ được hiển thị cho người dùng
   - Nếu phản hồi của bot bị gắn cờ là có khả năng gây hại, trường phản hồi
     hiển thị cảnh báo, nhưng phần phân tích an toàn được hiển thị vẫn bao gồm
     nội dung phản hồi bị gắn cờ
7. **Phản hồi**: Kết quả (nếu an toàn) được hiển thị cho người dùng cùng với cả hai phần phân tích an toàn

## Sử dụng Model Context Protocol với các dịch vụ máy tính

Dự án này minh họa cách sử dụng Model Context Protocol (MCP) để gọi các dịch vụ máy tính MCP từ LangChain4j. Phần triển khai sử dụng máy chủ MCP cục bộ chạy trên cổng 8080 để cung cấp các thao tác tính toán.

### Thiết lập Azure Content Safety

Trước khi sử dụng các tính năng an toàn nội dung, bạn cần tạo tài nguyên dịch vụ Azure Content Safety:

1. Đăng nhập vào [Azure Portal](https://portal.azure.com)
2. Nhấp vào "Create a resource" rồi tìm "Content Safety"
3. Chọn "Content Safety" rồi nhấp vào "Create"
4. Nhập tên duy nhất cho tài nguyên của bạn
5. Chọn gói đăng ký và nhóm tài nguyên (hoặc tạo nhóm mới)
6. Chọn một khu vực được hỗ trợ (xem [Tính khả dụng theo khu vực](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) để biết chi tiết)
7. Chọn bậc giá phù hợp
8. Nhấp vào "Create" để triển khai tài nguyên
9. Sau khi triển khai xong, nhấp vào "Go to resource"
10. Trong ngăn bên trái, bên dưới "Resource Management", chọn "Keys and Endpoint"
11. Sao chép một trong hai khóa và URL điểm cuối để dùng ở bước tiếp theo

### Cấu hình biến môi trường

Đặt điểm cuối mô hình Microsoft Foundry, khóa API và tên bản
triển khai hiện có trong cửa sổ dòng lệnh dùng để khởi động ứng dụng. Ví dụ sau
dành cho PowerShell; thay các giá trị giữ chỗ trên máy của bạn và tuyệt đối không đưa khóa vào kho mã:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

Trong trình bao POSIX, hãy dùng `export` thay vào đó:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Để sử dụng các tính năng an toàn nội dung, hãy đặt:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Ứng dụng cần thông tin xác thực hợp lệ. Nếu thiếu cài đặt Content Safety,
các giá trị giữ chỗ sẽ được dùng và không thể xác thực; nếu thiếu
điểm cuối mô hình, ứng dụng cũng không thể khởi động. Không dán bí mật vào lời nhắc hoặc
chia sẻ đầu ra dòng lệnh có chứa chúng.

### Khởi động máy chủ MCP máy tính

Trong một cửa sổ dòng lệnh khác, làm theo
[hướng dẫn về máy chủ máy tính Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
để tạo và chạy máy chủ trên localhost:8080. Hãy để máy chủ chạy trong khi sử dụng
ứng dụng. Máy khách kết nối đến `http://127.0.0.1:8080/mcp` qua giao thức Streamable
HTTP.

## Mô tả dự án

Dự án này minh họa việc tích hợp Model Context Protocol (MCP) với LangChain4j để gọi các dịch vụ máy tính. Các tính năng chính gồm:

- Sử dụng MCP để kết nối với dịch vụ máy tính thực hiện các phép toán cơ bản
- Kiểm tra an toàn nội dung hai lớp đối với cả lời nhắc của người dùng và phản hồi của bot
- Tích hợp với mô hình Microsoft Foundry đã triển khai thông qua LangChain4j
- Sử dụng phương thức truyền tải Streamable HTTP cho MCP (LangChain4j `StreamableHttpMcpTransport`)
- Được xây dựng bằng Java 25 LTS, Spring Boot 4.1.2 và LangChain4j 1.24.1

## Xây dựng và kiểm thử

```powershell
mvn clean verify
```

Chạy lệnh này từ `04-PracticalImplementation/samples/java/containerapp` và
dự kiến Maven sẽ trả về `BUILD SUCCESS`. Nếu không tìm thấy Maven hoặc Java, hãy kiểm tra
các phiên bản đã cài đặt và cửa sổ dòng lệnh `PATH`; nếu tải phần phụ thuộc thất bại, hãy kiểm tra
kết nối đến kho lưu trữ rồi thử lại sau khi xác định nguyên nhân lỗi.

Các bài kiểm thử ngoại tuyến khởi chạy máy chủ kiểm thử cục bộ và xác minh rằng máy khách MCP có thể
phát hiện, liệt kê và gọi công cụ bằng phiên bản cùng các tiêu đề HTTP bắt buộc.
Các bài kiểm thử khác thay thế mô hình và dịch vụ Content Safety bằng các đối tượng mô phỏng kiểm thử,
để có thể kiểm tra việc sàng lọc đầu vào và đầu ra mà không cần Azure. Danh sách công cụ
máy tính được cố định; máy khách không đăng ký nhận thay đổi danh sách công cụ.

Microsoft Entra ID là dịch vụ quản lý danh tính và quyền truy cập của Microsoft.
Content Safety trực tiếp, các lệnh gọi mô hình Microsoft Foundry, Entra ID và việc triển khai Azure
cần thông tin xác thực riêng và phải được kiểm tra độc lập.
Ứng dụng web mặc định liên kết với `127.0.0.1` ; hãy xem xét các biện pháp bảo vệ xác thực và
HTTP trước khi cho phép truy cập từ bên ngoài máy của bạn.

## Tích hợp Content Safety

Dự án sàng lọc cả đầu vào của người dùng lẫn phản hồi của hệ thống:

1. **Sàng lọc đầu vào**: Tất cả lời nhắc của người dùng đều được phân tích để phát hiện các danh mục nội dung có hại như ngôn từ thù ghét, bạo lực, tự làm hại bản thân và nội dung tình dục trước khi xử lý.

2. **Sàng lọc đầu ra**: Hệ thống kiểm tra phản hồi được tạo ra bằng
   cùng các bộ lọc an toàn nội dung. Phần phân tích hiển thị văn bản đã kiểm tra,
   bao gồm cả các phản hồi bị gắn cờ.

Việc sàng lọc giúp giảm rủi ro nhưng không đảm bảo phát hiện được mọi nội dung
có hại. Hãy xem xét các danh mục và ngưỡng của dịch vụ cho trường hợp sử dụng của bạn.

## Máy khách web

Ứng dụng có giao diện web thân thiện với người dùng, cho phép người dùng tương tác với hệ thống Máy tính kiểm tra an toàn nội dung:

### Các tính năng của giao diện web

- Biểu mẫu đơn giản, trực quan để nhập lời nhắc tính toán
- Xác thực an toàn nội dung hai lớp (đầu vào và đầu ra)
- Phản hồi theo thời gian thực về mức độ an toàn của lời nhắc và phản hồi
- Chỉ báo an toàn được mã hóa bằng màu để dễ diễn giải
- Thiết kế gọn gàng, thích ứng với nhiều thiết bị
- Các lời nhắc mẫu an toàn giúp định hướng người dùng

### Sử dụng máy khách web

1. Khởi động ứng dụng:
   ```sh
   mvn spring-boot:run
   ```

2. Mở trình duyệt và truy cập `http://localhost:8087`

3. Nhập lời nhắc tính toán vào vùng văn bản được cung cấp (ví dụ: "Tính tổng của 24.5 và 17.3")

4. Nhấp vào "Submit" để xử lý yêu cầu

5. Xem kết quả, bao gồm:
   - Phân tích an toàn nội dung của lời nhắc
   - Kết quả tính toán (nếu lời nhắc an toàn)
   - Phân tích an toàn nội dung của phản hồi từ bot
   - Mọi cảnh báo an toàn nếu đầu vào hoặc đầu ra bị gắn cờ

Với ví dụ trên, phản hồi thành công sẽ hiển thị kết quả là `41.8`
cùng cả hai phần phân tích an toàn. Cách diễn đạt của mô hình có thể khác nhau. Nếu ứng dụng không khởi động,
hãy kiểm tra các biến môi trường và xác nhận máy tính đang lắng nghe trên
cổng 8080. Nếu bước sàng lọc hoặc lệnh gọi mô hình thất bại, hãy kiểm tra điểm cuối,
bản triển khai, thông tin xác thực và quyền truy cập dịch vụ liên quan; đừng công khai thông tin xác thực khi
chia sẻ lỗi. Nhấn Ctrl+C trong mỗi cửa sổ dòng lệnh để dừng cả hai tiến trình cục bộ.
Khi hoàn tất, hãy xóa mọi tài nguyên đám mây chỉ được tạo riêng cho bài tập này.

## Kiểm tra và tiếp tục

**Kiểm tra:** Việc vượt qua bước sàng lọc đầu vào có nghĩa là phản hồi được tạo ra an toàn
hoặc người dùng được phép gọi công cụ không? Không. Ứng dụng sàng lọc
riêng phản hồi, và việc sàng lọc không cấp quyền cũng không đảm bảo
an toàn.

Ứng dụng sàng lọc lời nhắc, gọi mô hình và máy tính đối với đầu vào được chấp nhận,
rồi sàng lọc phản hồi. Ví dụ này là bản minh họa cục bộ, không phải
ranh giới bảo mật dùng trong môi trường sản xuất.
Quay lại [bài tập của bài học](../../../README.md#exercise) hoặc tiếp tục đến
[các phương pháp hay nhất](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
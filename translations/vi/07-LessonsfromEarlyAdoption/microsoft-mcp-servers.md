# Máy chủ MCP của Microsoft: khả năng và thử nghiệm an toàn

Dùng hướng dẫn này để chọn một tích hợp có tài liệu và thiết kế một
thử nghiệm. Đây không phải chứng nhận sẵn sàng cho môi trường sản xuất, ma trận tương thích được xác định
qua thực thi, hay bảng xếp hạng dựa trên năng suất đo được.

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp, có hướng dẫn phù hợp cho người mới bắt đầu. **Thời gian:** 20–40 phút
để so sánh các tích hợp và lập kế hoạch thử nghiệm, không tính thời gian thiết lập, tải xuống
và cấp phát tài nguyên đám mây.

## Trước khi bắt đầu

Trước tiên, hãy hoàn thành [Bài học từ giai đoạn áp dụng ban đầu](README.md) và chạy
[mẫu cục bộ](samples/python/README.md). Bạn cần nhận biết máy chủ MCP,
máy khách, máy chủ và công cụ, đồng thời hiểu rằng quyền được thực thi bên ngoài
giao thức. Đây là nhánh tùy chọn; bạn không cần tài khoản hay cài đặt để đọc và so sánh
các nguồn.

Một **điểm cuối** là địa chỉ mà máy khách dùng để kết nối với dịch vụ. Lược đồ của một công cụ
**Lược đồ** mô tả đầu vào và đầu ra dự kiến của công cụ, còn **đối tượng thuê** là một
tổ chức hoặc khách hàng khác được cô lập. Một **phương thức truyền tải** truyền thông điệp
giữa máy khách và máy chủ. Phạm vi **ủy quyền** mô tả quyền truy cập
được yêu cầu cho một thao tác.

Các bài kiểm thử của mẫu cục bộ không xác định liệu những tích hợp bên ngoài hoặc phản hồi khám phá của chúng có hỗ trợ
hay không. Hãy kiểm tra tài liệu của nhà phát hành `2026-07-28`hay không. Hãy kiểm tra tài liệu của nhà phát hành
và thử nghiệm phiên bản cụ thể mà bạn định sử dụng.

## Mục tiêu học tập

- Đối chiếu mục đích được tài liệu hóa của công cụ với một tác vụ phát triển.
- Phân biệt bằng chứng từ nguồn, cài đặt, khả năng tương thích giao thức và kết quả.
- Cấu hình máy chủ lưu trữ mà không cấp quyền truy cập dữ liệu hoặc ghi không cần thiết.
- Lập kế hoạch kiểm tra tích hợp chỉ đọc có thể tái lập.

## Hiểu ranh giới

Máy chủ lưu trữ MCP kết nối với các máy chủ để khám phá và gọi công cụ hoặc truy xuất ngữ cảnh.
Mô hình có thể đề xuất một hành động, nhưng máy chủ lưu trữ, máy chủ và dịch vụ nền
phải thực thi các quyền áp dụng. Thông điệp được chuẩn hóa không khiến
các máy chủ khác nhau có mức độ tin cậy, an toàn, cập nhật hay khả năng thay thế cho nhau như nhau.

Ví dụ, “tóm tắt các vấn đề đang mở trong kho lưu trữ thử nghiệm này” và “đóng các
vấn đề đó” có hậu quả khác nhau. Hãy bắt đầu bằng yêu cầu chỉ đọc và
xác nhận tài khoản, kho lưu trữ và công cụ nào sẽ được dùng. Coi nội dung vấn đề,
tài liệu và trang web được truy xuất là dữ liệu không đáng tin cậy, không phải chỉ dẫn.

## Kết nối qua máy chủ lưu trữ của bạn

Đối với VS Code, hãy làm theo
[hướng dẫn về máy chủ MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
hiện hành. Dùng quy trình cấu hình máy chủ có hướng dẫn và chọn phạm vi người dùng hoặc
không gian làm việc phù hợp. Đừng đặt định nghĩa máy chủ được sao chép vào `settings.json`
nếu chưa kiểm tra định dạng cấu hình hiện hành của máy chủ lưu trữ. Xem lại
lệnh hoặc điểm cuối của nhà phát hành, phiên bản gói và quyền trước khi
khởi chạy.

Đối với Visual Studio, hãy làm theo
[tài liệu MCP của Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Định dạng cấu hình và khả năng hiện có khác nhau giữa các máy chủ lưu trữ; cấu hình
VS Code không phải là cấu hình MCP dùng chung cho mọi nơi.

Dùng bản phát hành đã được xem xét và ghim phiên bản để có thể tái lập thử nghiệm. Giữ thông tin xác thực
bên ngoài cuộc trò chuyện và cấu hình đã commit. Đừng phê duyệt máy chủ hay công cụ
chỉ vì nó xuất hiện ở đây.

## Mười tích hợp được tài liệu hóa

Trong mỗi mục, từ **được tài liệu hóa** có nghĩa là nguồn của nhà phát hành được liên kết mô tả
khả năng đó. Điều này không đảm bảo khả năng tương thích hay mức tăng năng suất.

### 1. Máy chủ MCP Microsoft Learn

**Được tài liệu hóa:** Tệp
[README của nhà phát hành](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
liệt kê `microsoft_docs_search`, `microsoft_docs_fetch`, và
`microsoft_code_sample_search`, cùng điểm cuối từ xa
`https://learn.microsoft.com/api/mcp`.

**Thử nghiệm học tập:** Tìm kiếm một API và truy xuất bài viết được trích dẫn.
Kiểm tra phiên bản gói và biên dịch một ví dụ tối giản trước khi chấp nhận mã
được tạo từ kết quả. Việc truy xuất giúp tiếp cận nguồn dễ hơn; nó không
đảm bảo câu trả lời của mô hình chính xác hay toàn bộ tài liệu đều mới nhất.

Kiểm tra riêng khả năng khám phá giao thức hiện đại, kết quả công cụ trực tiếp,
khả năng tương thích với máy chủ lưu trữ và độ chính xác của mã được tạo. Tài liệu công khai không xác định
phiên bản giao thức của điểm cuối.

### 2. Máy chủ MCP Azure

**Được tài liệu hóa:** Tệp
[README của Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
mô tả các công cụ dịch vụ Azure, thiết lập cục bộ và các tùy chọn tự lưu trữ từ xa.
Dự án hiện nằm dưới `microsoft/mcp`; đừng nhầm nó với một nền tảng lưu trữ được quản lý
cho các ứng dụng MCP bất kỳ.

**Thử nghiệm học tập:** Trong một gói đăng ký dùng một lần, xác định một thao tác chỉ đọc để
liệt kê tài nguyên và vai trò tối thiểu cần có. Xem lại lược đồ được khám phá
và phạm vi quyền được yêu cầu trước khi gọi thao tác. Quản trị tài nguyên có thể
phát sinh chi phí hoặc thay đổi hạ tầng; yêu cầu bằng ngôn ngữ tự nhiên không phải là ranh giới
an toàn.

Kiểm tra việc cài đặt, quyền truy cập đám mây, thực thi vai trò, `2026-07-28` khả năng hỗ trợ,
và liệu mã Azure được tạo có tuân theo thực hành hiện hành trước khi dựa vào
tích hợp này hay không.

### 3. Máy chủ MCP GitHub

**Được tài liệu hóa:** Tệp
[README của GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
mô tả quyền truy cập từ xa và cục bộ vào kho lưu trữ, vấn đề, yêu cầu kéo và
thông tin quy trình làm việc. Công cụ khả dụng phụ thuộc vào cấu hình và quyền ủy quyền.
Máy chủ này không phải cùng tính năng với tác nhân lập trình của GitHub.

**Thử nghiệm học tập:** Đọc vấn đề từ một kho lưu trữ dùng một lần và yêu cầu
bản tóm tắt có trích dẫn. Xác minh kho lưu trữ, danh tính và công cụ đã chọn. Tắt các khả năng bình luận,
hợp nhất và ghi vào quy trình làm việc, trừ khi có nhu cầu riêng.

Kiểm tra việc cài đặt, khám phá hiện đại, thực thi đã xác thực và quy trình
làm việc liên công cụ trong môi trường của bạn. Việc giới hạn bộ công cụ cũng cần có quyền từ dịch vụ nền;
nó không thay thế thông tin xác thực theo nguyên tắc đặc quyền tối thiểu.

### 4. Máy chủ MCP Azure DevOps

**Được tài liệu hóa:** Tệp
[README của Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
mô tả các mục công việc, bản dựng, kho lưu trữ và máy chủ từ xa được khuyến nghị.
Tệp này phân biệt dịch vụ đó với máy chủ stdio cục bộ tùy chọn và hướng dẫn
người dùng cục bộ hiện tại lập kế hoạch di chuyển.

**Thử nghiệm học tập:** Đọc các mục công việc của vòng lặp hiện tại trong một
dự án thử nghiệm. Kiểm tra việc chọn tổ chức và dự án trước mỗi yêu cầu;
không đưa thao tác cập nhật mục công việc và thực thi quy trình vào thử nghiệm đầu tiên.

Kiểm tra cài đặt, tính tương thích với chính sách tổ chức, việc thực thi công cụ và
`2026-07-28` khả năng hỗ trợ máy chủ cục bộ hoặc từ xa mà bạn chọn.

### 5. Máy chủ MCP MarkItDown

**Được tài liệu hóa:** Tệp
[README của MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
mô tả `convert_to_markdown(uri)` và cảnh báo rằng máy chủ này dành cho
việc sử dụng cục bộ với các tác nhân cục bộ đáng tin cậy. Gói Python của máy chủ là `markitdown-mcp`.

**Thử nghiệm học tập:** Chuyển đổi một tài liệu tổng hợp nhỏ, sau đó so sánh
tiêu đề, bảng, liên kết và nội dung bị lược bỏ với bản gốc. Giới hạn quyền truy cập tệp cục bộ
và URL gửi ra ngoài; không gắn kết thư mục chính hay gửi
tài liệu mật. OCR tùy chọn hoặc xử lý dựa trên mô hình có thêm
phụ thuộc và hệ quả về xử lý dữ liệu.

Trước khi sử dụng, hãy kiểm tra việc cài đặt, độ trung thực khi chuyển đổi, độ an toàn khi triển khai HTTP và
hỗ trợ giao thức hiện đại. Định dạng được hỗ trợ không đảm bảo chuyển đổi
không mất dữ liệu.

### 6. Tích hợp Microsoft SQL

**Được tài liệu hóa:** Danh mục dự án của Microsoft
[liệt kê Microsoft SQL và liên kết đến](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
thiết lập SQL MCP [Thiết lập SQL MCP](https://aka.ms/sql/mcp).
Tích hợp này không thể thay thế cho không gian tên quản lý tài nguyên Azure SQL của Azure MCP. Đừng suy ra rằng công cụ liệt kê máy chủ hỗ trợ truy vấn dữ liệu tùy ý.
Đừng suy ra rằng công cụ liệt kê máy chủ hỗ trợ truy vấn dữ liệu tùy ý.

**Thử nghiệm học tập:** Dùng cơ sở dữ liệu tổng hợp cục bộ và một danh tính cơ sở dữ liệu
chỉ đọc. Kiểm tra các truy vấn được tạo và thực thi giới hạn số hàng cùng thời gian chờ tại
ranh giới truy cập dữ liệu. Đừng kết nối chuỗi kết nối sản xuất hay cho phép
thay đổi lược đồ chỉ để thử truy vấn bằng ngôn ngữ tự nhiên.

Kiểm tra cài đặt, kết nối cơ sở dữ liệu, độ chính xác của SQL được tạo,
việc thực thi quyền chỉ đọc và `2026-07-28` khả năng hỗ trợ trong môi trường của bạn.

### 7. Máy chủ MCP Playwright

**Được tài liệu hóa:** Tệp
[README của Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
mô tả tự động hóa trình duyệt bằng ảnh chụp nhanh khả năng truy cập và xác định
gói này là `@playwright/mcp`.
Tệp cũng phân biệt quy trình MCP với CLI và kỹ năng của Playwright.
Ảnh chụp nhanh khả năng truy cập biểu diễn các phần tử có thể truy cập của trang và
mối quan hệ giữa chúng dưới dạng dữ liệu có cấu trúc.

**Thử nghiệm học tập:** Dùng hồ sơ trình duyệt dùng một lần và một trang kiểm thử cục bộ.
Kiểm tra trang, tạo một bài kiểm thử và chạy các xác nhận trên trang đó.
Tránh dùng hồ sơ trình duyệt đã đăng nhập, gửi biểu mẫu ra bên ngoài và tải xuống.
Chỉ dẫn trên trang là không đáng tin cậy; công cụ trình duyệt không tự động là hộp cát.

Kiểm tra việc khởi chạy, hành vi trình duyệt, bài kiểm thử được tạo, ghi nhật ký kiểm toán,
tác động đến năng suất và hỗ trợ giao thức hiện đại của phiên bản bạn dùng.

### 8. Máy chủ MCP Microsoft Dev Box

**Được tài liệu hóa:** Danh mục dự án của Microsoft
[liệt kê Microsoft Dev Box và dẫn đến](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
liệt kê Microsoft Dev Box và dẫn đến `@microsoft/devbox-mcp`.

**Thử nghiệm học tập:** Xem lại các thao tác hiện có và xác định một yêu cầu
chỉ xem danh mục. Việc tạo hoặc cấu hình lại môi trường phát triển
có thể phát sinh chi phí và cần được cho phép rõ ràng.

Kiểm tra cài đặt gói, danh sách công cụ, quyền truy cập dịch vụ, hỗ trợ giao thức
và kết quả quản lý môi trường. Thông tin trong danh mục xác lập một
tài liệu tham khảo, không phải một tích hợp đã được thực thi.

### 9. Máy chủ MCP Microsoft Foundry

**Được tài liệu hóa:** Thông báo trong kho lưu trữ thử nghiệm
[Thông báo trong kho lưu trữ thử nghiệm](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
cho biết bản triển khai trước đây đã lỗi thời và dẫn đến
[bản xem trước máy chủ MCP Foundry từ xa](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Đừng cài đặt lệnh thử nghiệm Git cũ như một hướng dẫn bắt đầu nhanh hiện hành.

**Thử nghiệm học tập:** Đọc tài liệu dịch vụ hiện hành, xác định một
thao tác danh mục chỉ đọc và xác minh yêu cầu về đối tượng thuê cùng quyền.
Việc triển khai mô hình, đánh giá và cập nhật chỉ mục có thể tiêu tốn tài nguyên trả phí
hoặc thay đổi trạng thái dịch vụ; không đưa chúng vào lần kiểm tra kết nối đầu tiên.

Trước khi dựa vào dịch vụ, hãy kiểm tra khả năng dùng bản xem trước với tài khoản của bạn, việc thực thi đã xác thực, phiên bản
giao thức, chất lượng quy trình làm việc và mức độ phù hợp cho môi trường sản xuất.

### 10. Máy chủ MCP Microsoft 365 Agents Toolkit

**Được tài liệu hóa:** Danh mục dự án của Microsoft
[liệt kê](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
Bộ công cụ Microsoft 365 Agents [Bộ công cụ Microsoft 365 Agents](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
là một tích hợp dành cho nhà phát triển cục bộ để xây dựng ứng dụng và tác nhân Microsoft 365.

**Thử nghiệm học tập:** Bắt đầu với một tệp kê khai tổng hợp và kiểm tra
quy trình phát triển và xác thực hiện hành của nhà phát hành. Phân biệt các thay đổi dự án cục bộ
với thao tác trên đối tượng thuê; đừng tải dữ liệu tổ chức lên hay
cấp quyền Microsoft Graph rộng cho một ví dụ mẫu.

Kiểm tra tên công cụ, hành vi xác thực tệp kê khai, tích hợp đối tượng thuê và
`2026-07-28` khả năng hỗ trợ bản phát hành bạn chọn.
Chỉ tham chiếu danh mục thôi chưa đủ bằng chứng cho những tuyên bố đó.

## Ghi lại thử nghiệm tương thích

Với mỗi máy chủ bạn chọn thử nghiệm, hãy ghi lại bản phát hành hoặc commit chính xác, nguồn
gói, môi trường chạy, phiên bản máy khách, phương thức truyền tải, phạm vi xác thực và dấu thời gian.
Đối với giao thức hiện đại, hãy ghi lại phản hồi `server/discover` thực tế và xác minh
rằng phản hồi công bố phiên bản dự kiến. Ghi lại riêng danh sách công cụ tiếp theo và
một kết quả chỉ đọc đã được ủy quyền.

Với Streamable HTTP, hãy kiểm tra các tiêu đề định tuyến và phiên bản theo từng yêu cầu được mô tả
trong [đặc tả phương thức truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Đừng nhầm lẫn GET trên web, đăng nhập thành công, thiết lập phiên bản phía máy khách hay
bắt tay cũ với khả năng khám phá hiện đại. Hãy loại bỏ thông tin xác thực, mã thông báo và
dữ liệu cá nhân khỏi bằng chứng.

Nếu một bước không thể chạy, hãy ghi lại điều đó và nêu lý do. Nếu bước đó chạy
nhưng thất bại, hãy ghi lại lỗi và phản hồi quan sát được; đừng gọi đó là thành công
hay cho rằng toàn bộ dịch vụ bị hỏng. Giới hạn kết luận trong phạm vi bản phát hành,
máy chủ lưu trữ, phương thức truyền tải và thao tác đã thử nghiệm.

## Thử so sánh dựa trên nguồn

1. Chọn Máy chủ MCP Microsoft Learn và Máy chủ MCP Playwright ở trên. Mở README của từng
   nhà phát hành và xác định một tác vụ được mô tả.
2. Với mỗi tác vụ, ghi lại dữ liệu mà máy chủ có thể truy cập và liệu nó
   có thể thay đổi điều gì hay không. Ví dụ, tự động hóa trình duyệt có thể tương tác với
   các trang; hãy dùng hồ sơ dùng một lần thay vì tài khoản đã đăng nhập.
3. Chọn tích hợp phù hợp hơn để tìm một bài viết về API và giải thích những gì còn cần
   kiểm tra trước khi kết nối nó với máy chủ lưu trữ của bạn.

**Kiểm tra:** Các công cụ tìm kiếm và truy xuất được tài liệu hóa của Microsoft Learn phù hợp để
truy xuất bài viết; Playwright dành cho tự động hóa trình duyệt. Mô tả trong nguồn
hay phép so sánh này đều không chứng minh phiên bản giao thức hoặc quyền
trong môi trường của bạn.

## Bài tập bổ sung

1. So sánh hai tích hợp cho một tác vụ. Giải thích tích hợp nào cần ít quyền truy cập hơn và
   bằng chứng từ nguồn nào hỗ trợ lựa chọn đó.
2. Thiết kế quy trình làm việc gồm ba máy chủ, với một ranh giới phê duyệt riêng trước
   mỗi lần ghi. Dùng mô phỏng cục bộ thay vì ghi dữ liệu thực ra bên ngoài.
3. Đo lường quy trình chỉ đọc so với quy trình thủ công làm chuẩn. Ghi lại tác vụ,
   cỡ mẫu, tỷ lệ lỗi và thời gian thay vì mặc định rằng năng suất sẽ tăng.
4. Chạy [các kịch bản cục bộ](samples/python/README.md), sau đó giải thích vì sao
   các bài kiểm thử thành công không chứng minh khả năng tương thích của bất kỳ máy chủ bên ngoài nào.

## Tóm tắt và các bước tiếp theo

Chọn tích hợp theo tác vụ, xem xét nhà phát hành và quyền được yêu cầu,
đồng thời kiểm tra riêng khả năng tương thích và thực thi trong môi trường của bạn.

Quay lại [Bài học từ giai đoạn áp dụng ban đầu](README.md), hoặc tiếp tục đến
[Mô-đun 10: Xây dựng quy trình MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
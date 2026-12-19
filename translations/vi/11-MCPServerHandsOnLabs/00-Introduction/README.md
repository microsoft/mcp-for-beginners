# Giới thiệu về tích hợp cơ sở dữ liệu MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, SDK Python chính thức **mcp 2.3.0**, và tùy chọn
Inspector **2.18.0**. Bắt đầu với [giải pháp dùng chung](../solution/README.md).
Bài thực hành nâng cao này mất 45–90 phút, không tính thời gian thiết lập và tải xuống. Trước khi
bắt đầu, hãy hoàn thành [mô-đun 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
hoặc có kinh nghiệm tương đương về máy khách MCP/và máy chủ. Kiến thức cơ bản về Python và SQL sẽ hữu ích.

## Mục tiêu học tập

- Định nghĩa MCP và những lợi ích của MCP trong tích hợp cơ sở dữ liệu.
- Xác định các thành phần của máy chủ MCP kết nối với cơ sở dữ liệu.
- Hiểu các yêu cầu kinh doanh của Zava Retail, một doanh nghiệp hư cấu.
- Nhận biết các mẫu truy cập dữ liệu an toàn, có khả năng mở rộng.
- Xác định các công cụ và công nghệ được sử dụng trong lộ trình học tập.

## Tại sao nên kết nối trợ lý với cơ sở dữ liệu?

Dữ liệu huấn luyện của mô hình không chứa doanh số cửa hàng hôm nay. Một máy chủ MCP có thể
cung cấp cho mô hình các công cụ kết nối với hệ thống trực tiếp, yêu cầu người dùng phê duyệt việc sử dụng chúng,
và hiển thị kết quả. **máy chủ chủ** chứa một **máy khách MCP** có thể khám phá
và gọi **máy chủ**. Phản hồi bằng ngôn ngữ tự nhiên là phần việc của mô hình trên máy chủ chủ;/đó là công việc của mô hình trên máy chủ chủ;
máy chủ cơ sở dữ liệu trả về dữ kiện có cấu trúc, chứ không phải một tác nhân không bị giới hạn.

Zava Retail là một chuỗi cửa hàng hư cấu, gồm quản lý cửa hàng, quản lý khu vực và
một cửa hàng trực tuyến. Quản lý cửa hàng cần xem doanh số và hàng tồn kho của cửa hàng mình. Quản lý khu vực
có thể được phép truy cập nhiều cửa hàng. Không vai trò nào được phép có quyền truy cập chỉ vì
nêu tên một cửa hàng khác trong lời nhắc.

Hãy sử dụng các câu hỏi sau trong suốt các bài thực hành:

1. Những sản phẩm nào tạo ra doanh thu tại Seattle trong một khoảng thời gian xác định?
1. Những sản phẩm được phép nào có nét tương đồng với “quần áo chống thấm nước dùng khi làm vườn”?
1. Một danh tính chỉ được phép truy cập Seattle có thể đọc dữ liệu Redmond không, kể cả sau khi truy vấn thất bại?

## Thuật ngữ dùng trong các bài thực hành

Một **danh tính** là danh tính hoặc cấu hình đáng tin cậy có quyền hạn được
kiểm tra. Một **vai trò cơ sở dữ liệu** là một danh tính hoặc nhóm PostgreSQL có các
đặc quyền cụ thể. Một **nhóm kết nối** tái sử dụng một số lượng kết nối cơ sở dữ liệu
giới hạn; mỗi thao tác vẫn cần được cấp quyền riêng.
**Đầu vào/đầu ra (stdio)** kết nối các tiến trình thông qua luồng đầu vào và
đầu ra. JSON-RPC là định dạng thông điệp dùng cho các yêu cầu và phản hồi MCP.

Một **vector nhúng** là một danh sách số biểu diễn nội dung để so sánh
mức độ tương đồng. **pgvector** bổ sung khả năng lưu trữ và so sánh vector cho PostgreSQL.
Tạo sinh tăng cường truy xuất (RAG) sử dụng dữ liệu truy xuất được để làm cơ sở cho
phản hồi. Microsoft Entra ID là dịch vụ danh tính dùng để lấy thông tin xác thực riêng
cho nhà cung cấp Azure OpenAI tùy chọn.

## Theo dõi một yêu cầu

**Bảo mật cấp hàng (RLS)** là tính năng PostgreSQL lọc các hàng bằng cách sử dụng
các chính sách cơ sở dữ liệu. Một **đối tượng thuê** là một nhóm dữ liệu được bảo vệ riêng; trong
ví dụ này, mỗi cửa hàng là một đối tượng thuê. Một **yêu cầu qua nhiều lượt trao đổi (MRTR)** cho phép
máy chủ yêu cầu thông tin đầu vào còn thiếu và máy khách thử lại thao tác kèm thông tin đó.
Các khái niệm này sẽ được tìm hiểu trong những bài thực hành sau.

Máy khách gửi `server/discover`, sau đó gửi `tools/call` siêu dữ liệu hiện tại của từng yêu cầu
. `sales_summary` xác thực ngày và kiểm tra cửa hàng được yêu cầu so với danh tính đáng tin cậy. Một kho lưu trữ lấy một
kết nối từ nhóm, mở một giao dịch chỉ đọc và đặt ngữ cảnh RLS cục bộ cho giao dịch. PostgreSQL thực thi
một truy vấn tổng hợp cố định, có tham số và áp dụng các chính sách của mình. Máy chủ trả về
một
kết quả có các hàng được cấu trúc. `complete` kết quả có các hàng được cấu trúc.

Yêu cầu tiếp theo phải mang theo các đối số và thông tin cấp quyền riêng. Việc khám phá
không phải là đăng nhập, và lựa chọn cửa hàng trước đó không tự động cấp quyền. Giao thức hiện tại
không có bước bắt tay khởi tạo hay phiên MCP lâu dài nào có thể dùng làm
kho lưu trữ danh tính.

Đối với tìm kiếm sản phẩm, bộ điều hợp nhà cung cấp lấy một mã thông báo Microsoft Entra **riêng** Microsoft Entra
và yêu cầu tạo vector nhúng từ phần triển khai Azure OpenAI của đơn vị vận hành.
PostgreSQL so sánh vector đó với các vector sản phẩm đã lưu. Mô tả sản phẩm được truy xuất
là nội dung không đáng tin cậy, không phải chỉ dẫn dành cho trợ lý.

## Hiểu các ranh giới

| Lớp | Trách nhiệm | Không thay thế cho |
| --- | --- | --- |
| SDK MCP | Định tuyến, lược đồ, siêu dữ liệu yêu cầu, kết quả | Cấp quyền ở cấp nghiệp vụ |
| Ứng dụng | Danh sách cửa hàng được phép và các thao tác có giới hạn | Quyền cơ sở dữ liệu |
| PostgreSQL | Vai trò chỉ đọc, khóa ghép, RLS, thời gian chờ | Xác thực mã thông báo truy cập bên ngoài |
| Bộ điều hợp nhà cung cấp | Điểm cuối tường minh/phần triển khai và thông tin xác thực riêng | Quyền cung cấp dữ liệu của người dùng cho nhà cung cấp |
| Máy chủ chủ | Sự đồng ý dùng công cụ và cách trình bày kết quả | Cách ly đối tượng thuê bên trong máy chủ |

Ứng dụng có thể chạy được là một tiến trình **stdio cục bộ** do đơn vị vận hành cấu hình.
Biến `ALLOWED_STORES` môi trường của ứng dụng là cấu hình tiến trình đáng tin cậy,
không phải cơ chế xác thực HTTP. Bài thực hành về [bảo mật](../02-Security/README.md)
giải thích ranh giới bổ sung cần thiết khi triển khai HTTP cho nhiều người dùng.

## Lựa chọn công nghệ

Dùng asyncpg để truy cập PostgreSQL qua nhóm kết nối và pgvector để tính độ tương đồng cosine.
Dùng Azure OpenAI trong Microsoft Foundry để tạo vector nhúng thực tế, với tên phần triển khai
do đơn vị vận hành cung cấp. Không thể suy ra tính khả dụng của mô hình, giá, độ trễ hay số chiều vector
chỉ từ tên phần triển khai.

Lược đồ tối thiểu gồm cửa hàng, sản phẩm/hàng tồn kho, khách hàng, doanh số,
mục hàng và vector nhúng sản phẩm. Các bản ghi khởi tạo là dữ liệu tổng hợp. Không cần hồ sơ
khách hàng nhạy cảm và dữ liệu thanh toán để học nội dung này.

## Bài tập

Đọc [sơ đồ bài học](../README.md#choose-your-next-lab).
Với mỗi câu hỏi nghiệp vụ, hãy xác định công cụ, bước kiểm tra quyền, truy vấn SQL
và bằng chứng chứng minh tính chính xác. Giải thích vì sao các mô phỏng ngoại tuyến
không thể chứng minh PostgreSQL đã thực thi RLS.

Kiểm tra câu trả lời: `sales_summary` kiểm tra danh sách cửa hàng được phép trước khi chạy
truy vấn doanh số cố định. Chỉ thử nghiệm trên PostgreSQL mới có thể chứng minh các chính sách RLS
thực tế của hệ thống bảo đảm việc cách ly.

## Những điều bạn đã học

MCP tiêu chuẩn hóa việc truy cập công cụ, chứ không phải quyền truy cập mọi hàng. Các đối số
tường minh, cấp quyền ở cấp ứng dụng và cách ly ở cấp cơ sở dữ liệu phối hợp với nhau.
[Trước: mô-đun 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Tiếp theo: kiến trúc](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
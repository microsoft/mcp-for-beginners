# Các bài thực hành về cơ sở dữ liệu và truy xuất MCP

Bài học này dựa trên [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lộ trình nâng cao tùy chọn này tiếp nối mô-đun 10 và áp dụng các khái niệm MCP đã học
vào một tình huống bán lẻ. Xây dựng máy chủ phân tích bán lẻ chỉ đọc với PostgreSQL,
bảo mật cấp hàng (RLS), và truy xuất sản phẩm bằng Azure OpenAI trong Microsoft
Foundry. Sử dụng **CPython 3.13.17**, **mcp 2.3.0**, và, tùy chọn,
**MCP Inspector 2.18.0**.
Các [phụ thuộc được ghim phiên bản](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) và
[giải pháp có thể chạy](./solution/README.md) thuộc chương trình học này.
Sinh tăng cường truy xuất (RAG) sử dụng dữ liệu được truy xuất làm cơ sở cho
phản hồi của mô hình. Yêu cầu nhiều lượt trao đổi (MRTR) cho phép máy chủ yêu cầu máy khách cung cấp
đầu vào còn thiếu trước khi hoàn tất một thao tác.

## Chọn bài thực hành tiếp theo

13 bài thực hành này dùng chung một ứng dụng; chúng không phải các máy chủ riêng biệt. Hãy dự kiến
45–90 phút cho mỗi bài, không tính thời gian thiết lập, tải xuống và cấp phát tài nguyên đám mây.
Các bài đầu giải thích thiết kế; các bài sau dựa trên phần thiết lập và công việc
với cơ sở dữ liệu. Các bài tập về đám mây và máy chủ lưu trữ là tùy chọn và cần thêm dịch vụ.
Mẫu giảng dạy này không phải là chứng nhận sẵn sàng cho môi trường sản xuất.

| Bài học | Trọng tâm | Mã nguồn hoặc bài tập |
| --- | --- | --- |
| [00 Giới thiệu](./00-Introduction/README.md) | Lợi ích của MCP, yêu cầu bán lẻ, kiến trúc, các mẫu doanh nghiệp, công nghệ | Bài toán kinh doanh và ranh giới tin cậy |
| [01 Kiến trúc](./01-Architecture/README.md) | Các lớp, đa khách thuê, quản lý nhóm kết nối, vòng đời tài nguyên, lỗi và các đánh đổi | `server.py`, `retail.py`, `schema.sql` |
| [02 Bảo mật](./02-Security/README.md) | RLS, danh tính Azure, phân quyền, kiểm toán, kiểm thử và ứng phó với mối đe dọa | Kiểm tra danh tính, ngữ cảnh cục bộ của giao dịch, thiết kế phân quyền HTTP hiện tại |
| [03 Thiết lập](./03-Setup/README.md) | Công cụ, cấp phát Azure, container, kết nối, xử lý sự cố, quy trình làm việc | Thiết lập ngoại tuyến trước; các dịch vụ tùy chọn do người vận hành kiểm soát |
| [04 Cơ sở dữ liệu](./04-Database/README.md) | Lược đồ bán lẻ, pgvector, RLS, dữ liệu tổng hợp, hiệu năng, sao lưu và khôi phục | `schema.sql`, `seed.sql`, xác minh trên cơ sở dữ liệu thực |
| [05 Máy chủ](./05-MCP-Server/README.md) | Máy chủ SDK, quản lý nhóm kết nối, kiểm tra cấu trúc, thực thi truy vấn, ngữ cảnh, tình trạng, kiểm thử cục bộ | Chính thức `MCPServer`, khám phá, kết hợp qua stdio |
| [06 Công cụ](./06-Tools/README.md) | Xác thực, truy vấn an toàn, kiểm tra cấu trúc, phân tích, lỗi, tối ưu hóa | Năm công cụ được định tuyến và lựa chọn cửa hàng qua MRTR |
| [07 Tìm kiếm](./07-Semantic-Search/README.md) | Embedding, pgvector, tìm kiếm ngữ nghĩa/tìm kiếm kết hợp, tối ưu hóa, đề xuất | Bộ điều hợp nhà cung cấp, nạp dữ liệu, xếp hạng và các công cụ đề xuất |
| [08 Kiểm thử](./08-Testing/README.md) | Kiểm thử đơn vị/kiểm thử tích hợp, gỡ lỗi, tải thực tế, giám sát, CI | SDK ngoại tuyến/kiểm thử giao thức cùng bài kiểm thử RLS trực tiếp tùy chọn |
| [09 VS Code](./09-VS-Code/README.md) | Cài đặt máy chủ lưu trữ, trò chuyện, gỡ lỗi, prompt, không gian làm việc và nhiều máy chủ | Cấu hình stdio hiện tại và các đối số yêu cầu tường minh |
| [10 Triển khai](./10-Deployment/README.md) | Container nhiều giai đoạn, Container Apps, mạng, PostgreSQL HA, CI/CD, mở rộng quy mô, giám sát | Container stdio và bài tập triển khai từ xa có điều kiện; bài thực hành tùy chọn [hai bản sao](./10-Deployment/two-replicas/README.md) |
| [11 Giám sát](./11-Monitoring/README.md) | Application Insights, nhật ký, số liệu, cảnh báo, bảng điều khiển, hướng dẫn vận hành | Các bài tập về dữ liệu đo từ xa cục bộ và khả năng quan sát trên đám mây tùy chọn |
| [12 Các phương pháp hay nhất](./12-Best-Practices/README.md) | Hiệu năng, tăng cường bảo mật, mở rộng quy mô, vận hành, chi phí, cộng đồng | Bài tập tổng kết có thể đo lường và các điều kiện chấp nhận cho môi trường sản xuất |

## Bắt đầu tại đây

**Chặng trước:** [mô-đun 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Nếu bạn đã có kinh nghiệm tương đương về vận hành máy chủ và máy khách MCP,
hãy tiếp tục với giai đoạn tùy chọn này. Hiểu biết về Python, terminal,
SQL cơ bản và biến môi trường sẽ hữu ích.
Đọc [phần giới thiệu](./00-Introduction/README.md), sau đó làm các bài thực hành
theo thứ tự. Bắt đầu với [các bài kiểm thử ngoại tuyến](./solution/README.md#run-without-external-services)
trước khi cấp phát bất kỳ tài nguyên nào. Cần tải Python và các phụ thuộc;
không cần Azure, PostgreSQL, Docker hay VS Code để kiểm thử ngoại tuyến.

Ứng dụng cung cấp các thao tác đọc có tên và tham số thay vì cho phép
mô hình viết SQL không hạn chế. Bài học về truy vấn an toàn vẫn đề cập đến việc kiểm tra cấu trúc và
phân tích mà không coi bộ lọc từ khóa SQL là một ranh giới bảo mật.
Cửa hàng được chọn tường minh trong mỗi lần gọi; nếu chưa chọn, ứng dụng sử dụng
yêu cầu nhiều lượt trao đổi (MRTR), không dựa vào trạng thái kết nối.

## Chọn các bước kiểm tra phù hợp

Các bài kiểm thử ngoại tuyến kiểm tra **SDK chính thức thực tế**, khả năng khám phá, JSON-RPC qua stdio,
thành phần bắt buộc `resultType`, việc từ chối phiên bản, cả năm công cụ, MRTR, xác thực
đối số, ghi nhật ký vận hành vào stderr, và các ranh giới cơ sở dữ liệu/nhà cung cấp được đưa vào.
Chúng **không** chứng minh được RLS của PostgreSQL, chất lượng xếp hạng của pgvector, danh tính Azure,
khả năng sử dụng bản triển khai Foundry, khả năng tương tác với VS Code, việc xây dựng container,
hay hạ tầng Azure.

Bài kiểm thử cơ sở dữ liệu trực tiếp chỉ chạy khi `TEST_DATABASE_URL` xác định một cơ sở dữ liệu bài thực hành
đã được cấp phát, nạp dữ liệu ban đầu và có thể loại bỏ. Nếu không có thiết lập đó, pytest
sẽ bỏ qua bài kiểm thử trực tiếp; hãy dùng cơ sở dữ liệu thực để kiểm tra RLS. Lệnh kiểm thử mặc định
không triển khai tài nguyên đám mây, khởi động Docker hay phát sinh phí đám mây.

## Tài liệu tham khảo chính thức

- [Nhật ký thay đổi phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Phân quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Các phương pháp bảo mật hay nhất](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Cộng đồng MCP](https://modelcontextprotocol.io/community/communication)

Sau bài tập tổng kết, tiếp tục đến [mô-đun 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
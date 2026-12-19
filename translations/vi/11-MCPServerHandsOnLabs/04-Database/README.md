# Thiết kế cơ sở dữ liệu và lược đồ

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
SQL trong bài học này dùng để thiết lập cơ sở dữ liệu, không phải để tạo một máy chủ MCP độc lập.
Dành 45–90 phút, không tính thời gian cài đặt và cấp phát tài nguyên. Hoàn thành
[thiết lập](../03-Setup/README.md); bài thực hành trực tiếp cũng cần một bản cài đặt
PostgreSQL dùng một lần, pgvector, `psql`, và một vai trò cấp phát.

## Mục tiêu học tập

- Thiết kế lược đồ bán lẻ đa khách thuê.
- Sử dụng PostgreSQL với pgvector.
- Cấu hình RLS để cô lập dữ liệu.
- Tạo dữ liệu kiểm thử tổng hợp.
- Tối ưu truy vấn bán lẻ dựa trên các kế hoạch truy vấn đã đo lường.
- Triển khai và xác minh quy trình sao lưu/và khôi phục.

## Tạo mô hình bán lẻ mạch lạc

Đọc [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) từ đầu đến cuối trước khi áp dụng.
Tệp này tạo sáu bảng có khóa khách thuê:

| Bảng | Mục đích | Quan hệ quan trọng |
| --- | --- | --- |
| `stores` | Sổ đăng ký khách thuê | `store_id` khóa chính |
| `products` | Danh mục, giá và hàng tồn kho | `(store_id, product_id)` |
| `customers` | Hồ sơ khách hàng tổng hợp | `(store_id, customer_id)` |
| `sales` | Giao dịch mua của khách hàng có ghi ngày | Khóa ngoại khách hàng tổng hợp |
| `sale_items` | Số lượng và giá sản phẩm tại thời điểm bán | Khóa ngoại giao dịch và sản phẩm tổng hợp |
| `product_embeddings` | Vector tìm kiếm | Khóa ngoại sản phẩm tổng hợp |

Giá tại thời điểm bán thuộc về mặt hàng trong giao dịch, vì vậy các thay đổi giá danh mục sau này không
ghi đè doanh thu lịch sử. Các ràng buộc số ngăn giá âm và
tồn kho âm cũng như số lượng bán không dương. Khóa tổng hợp ngăn tham chiếu chéo giữa các cửa hàng,
ngay cả khi các cửa hàng dùng lại cùng một mã số/khách hàng.

Cả sáu bảng đều bật và bắt buộc dùng RLS. Chính sách SELECT so sánh `store_id`
với một thiết lập cục bộ theo giao dịch và không trả về hàng nào nếu thiết lập đó
bị thiếu/hoặc trống. Vai trò `mcp_reader` chỉ nhận quyền SELECT.

## Cấp phát cơ sở dữ liệu phòng thí nghiệm dùng một lần

Sử dụng một bản cài đặt PostgreSQL biệt lập có pgvector và một
trình lắng nghe vòng lặp được bảo vệ bằng mật khẩu hoặc dịch vụ riêng tư được phê duyệt. Không bật
xác thực trust, không để lộ máy chủ dùng chung, và không tái sử dụng cơ sở dữ liệu sản xuất.

Với tư cách người vận hành, hãy tạo một **cơ sở dữ liệu chuyên dụng mới, trống** bằng
công cụ cơ sở dữ liệu được phê duyệt của bạn. Ví dụ, khi đã cài đặt các công cụ `createdb` và `psql` của PostgreSQL
hãy chọn máy chủ và người dùng cấp phát dự định thông qua cấu hình libpq
được bảo vệ. Danh tính cấp phát cần có quyền
tạo cơ sở dữ liệu, vai trò và tiện ích mở rộng. Trên cụm dùng chung, trước tiên hãy kiểm tra xem
các tên vai trò `mcp_reader` và `mcp_ingest` đã được sử dụng chưa: vai trò được
chia sẻ trên toàn cụm.

Các lệnh sau được chạy từ `solution`. Hãy dùng lời nhắc nhập mật khẩu hoặc tệp thông tin xác thực được bảo vệ
thay vì nhúng mật khẩu vào lệnh:

```powershell
createdb --maintenance-db=postgres zava_lab
if ($LASTEXITCODE -ne 0) { throw "Database creation failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f schema.sql
if ($LASTEXITCODE -ne 0) { throw "Schema setup failed" }
psql -X -v ON_ERROR_STOP=1 -d zava_lab -f seed.sql
if ($LASTEXITCODE -ne 0) { throw "Seed setup failed" }
```

`createdb` thông thường không in gì nếu thành công; mỗi `psql` lệnh kết thúc bằng
`COMMIT`. Dừng lại nếu lệnh nào thất bại. Các tệp tạo đối tượng; chúng không xóa
cơ sở dữ liệu hiện có hay âm thầm ghi đè phòng thí nghiệm trước đó. Tệp dữ liệu mẫu yêu cầu một
siêu người dùng cấp phát vì RLS bắt buộc cũng áp dụng cho các chủ sở hữu thông thường.

Trong cụm chuyên dụng đó, hãy cấp phát một tài khoản đăng nhập không phải chủ sở hữu kế thừa quyền từ
`mcp_reader`. Dùng lời nhắc mật khẩu tương tác, không dùng mật khẩu SQL đã lưu vào mã nguồn:

```sql
CREATE ROLE zava_app LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_reader;
```

Trong psql, chạy `\password zava_app`, sau đó cấp quyền CONNECT trên cơ sở dữ liệu phòng thí nghiệm chuyên dụng
nếu chính sách truy cập cơ sở dữ liệu của bạn yêu cầu. Tách biệt vai trò cấp phát
và vai trò nạp dữ liệu khỏi `zava_app`. Xác minh rằng tài khoản đăng nhập lúc chạy không thể
tạo đối tượng trong `public` hoặc `retail`; thu hồi quyền tạo lược đồ public
nếu cấu hình mặc định của cụm vẫn cấp quyền đó.

Ở giai đoạn tạo embedding, hãy tạo một tài khoản đăng nhập **khác** kế thừa `mcp_ingest`
và đặt mật khẩu bằng cách nhập tương tác:

```sql
CREATE ROLE zava_ingest LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS
    IN ROLE mcp_ingest;
```

Lược đồ cấp cho nhóm này quyền đọc cùng với quyền INSERT/và UPDATE chỉ trên embeddings,
kèm các chính sách ghi giới hạn theo cửa hàng. Lược đồ không cấp quyền ghi lên giao dịch bán hàng/hay khách hàng, cũng không cấp quyền
thành viên cho tài khoản đăng nhập lúc chạy. Chỉ dùng tài khoản này cho `INGEST_DATABASE_URL`.

Tệp dữ liệu mẫu gồm hai cửa hàng, ba sản phẩm, khách hàng tổng hợp và
các giao dịch có tổng tiền đã biết. Tệp không chứa **embedding giả tạo**. Hãy chạy tệp này bằng
siêu người dùng cấp phát chuyên dụng; RLS bắt buộc không phải là lý do để
cấp quyền ghi cho vai trò lúc chạy.

## Xác minh khả năng cô lập thực tế

Cấu hình `TEST_DATABASE_URL` với tài khoản đăng nhập lúc chạy bị giới hạn và chạy
[bài kiểm thử RLS trực tiếp](../solution/README.md#verify-real-postgresql-isolation).
Bài kiểm thử kiểm tra ngữ cảnh bị thiếu, cả hai cửa hàng trên một nhóm kết nối, yêu cầu đồng thời,
dọn dẹp sau khi rollback và các thao tác ghi bị từ chối.

Các mô phỏng giao dịch ngoại tuyến không chứng minh được RLS. Trình phân tích cú pháp PostgreSQL không chứng minh được
tiện ích mở rộng pgvector tồn tại hoặc các quyền vai trò và chính sách hoạt động. Hãy chạy
bài kiểm thử trực tiếp trên cơ sở dữ liệu của bạn để kiểm tra các thuộc tính đó.

## Tìm hiểu về lưu trữ vector và chỉ mục

Ví dụ sử dụng `vector(1536)`, khoảng cách cosine và chỉ mục HNSW. Đây là một
lựa chọn lược đồ rõ ràng, không phải khẳng định về đầu ra của mọi mô hình. Embedding dùng khi nạp dữ liệu và
khi truy vấn phải sử dụng cùng một cấu hình mô hình/triển khai và cùng số chiều.
Xem lại [tìm kiếm ngữ nghĩa](../07-Semantic-Search/README.md) trước khi tạo vector.
Khoảng cách cosine so sánh hướng của các vector. Hierarchical Navigable Small World
((HNSW)) là chỉ mục giúp tìm các vector lân cận một cách hiệu quả.

Truy vấn giao dịch có giới hạn sử dụng một `(store_id, sold_on)` chỉ mục. Mô tả sản phẩm
có chỉ mục Generalized Inverted Index ((GIN)) để tìm kiếm toàn văn. Truy vấn xếp hạng kết hợp đơn giản
có thể không
sử dụng chỉ mục văn bản hoặc/vector nào một cách tối ưu; hãy giữ nguyên xếp hạng chính xác cho phòng thí nghiệm nhỏ,
sau đó đánh giá việc truy xuất ứng viên,/kết hợp kết quả và kế hoạch truy vấn chọn lọc theo khách thuê trên dữ liệu thực.

Sử dụng `EXPLAIN (ANALYZE, BUFFERS)` trên các truy vấn chỉ đọc đại diện trong cơ sở dữ liệu
. So sánh kế hoạch và kết quả trước/và sau khi lập chỉ mục. Đừng ép buộc
`enable_seqscan=off`, đặt các thiết lập máy chủ có đặc quyền trên các kết nối nhóm thông thường
hoặc tuyên bố số liệu thông lượng khi chưa đo lường.

## Bài thực hành sao lưu và khôi phục

Sử dụng `pg_dump`công cụ được phê duyệt, chỉ sao lưu cơ sở dữ liệu phòng thí nghiệm chuyên dụng của bạn ở
định dạng custom. Khôi phục vào một **cơ sở dữ liệu dùng một lần khác còn trống** bằng `pg_restore`
và dừng khi có lỗi. Vai trò là đối tượng cấp cụm; hãy tạo lại tư cách thành viên của
vai trò bị giới hạn một cách có chủ đích và xem xét các quyền sau khi khôi phục.

Xác minh số hàng, tổng doanh thu đã biết, số chiều vector, việc RLS từ chối truy cập khi không có
ngữ cảnh và kết quả cho cửa hàng được cấp quyền trên cơ sở dữ liệu đã khôi phục. Một tệp
có trên đĩa không đồng nghĩa với việc kiểm thử khôi phục thành công. Bảo vệ các tệp sao lưu như
dữ liệu nhạy cảm và tuân thủ chính sách lưu giữ của tổ chức bạn.

Kiểm tra mức độ hiểu: tài khoản đăng nhập lúc chạy không được sở hữu các bảng hoặc bỏ qua
RLS. Dữ liệu mẫu có doanh thu ở Seattle là `"160.00"` cho hai áo khoác đi mưa;
bài kiểm thử trực tiếp xác minh số liệu này trên cơ sở dữ liệu thực.

## Bạn đã học được gì

Tính toàn vẹn lược đồ, đặc quyền tối thiểu, RLS và phạm vi giao dịch củng cố lẫn nhau.
lẫn nhau. [Trước đó: thiết lập](../03-Setup/README.md) |
[Tiếp theo: triển khai máy chủ](../05-MCP-Server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
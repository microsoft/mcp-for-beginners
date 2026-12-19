# Tích hợp tìm kiếm ngữ nghĩa

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Các [bộ điều hợp nhà cung cấp và kho lưu trữ](../../../../11-MCPServerHandsOnLabs/solution/retail.py) cùng
[lệnh nạp dữ liệu](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) là mã nguồn có thể chạy cho giai đoạn này.
Dành 45–90 phút, không tính thời gian thiết lập và cấp phát tài nguyên đám mây. Hoàn thành
[phát triển công cụ](../06-Tools/README.md). Việc nạp dữ liệu và tìm kiếm trực tiếp cần
cơ sở dữ liệu từ bài thực hành 04 và cấu hình nhà cung cấp tùy chọn từ bài thực hành 03;
các bài kiểm thử bộ điều hợp không cần dịch vụ nào trong số đó.

## Mục tiêu học tập

- Tích hợp embedding Azure OpenAI trong Microsoft Foundry.
- Sử dụng độ tương đồng cosine của pgvector.
- Xây dựng tính năng tìm kiếm sản phẩm bằng ngôn ngữ tự nhiên.
- Kết hợp tín hiệu toàn văn và vector.
- Đo lường và tối ưu hóa truy vấn vector.
- Tạo đề xuất dựa trên độ tương đồng giữa các sản phẩm.

## Đảm bảo khả năng tương thích giữa nạp dữ liệu và truy xuất

Embedding là biểu diễn dạng số, không phải mã định danh tài liệu hay
quyền. Chỉ so sánh các vector được tạo bằng những cài đặt tương thích về
mô hình/triển khai và số chiều. Mẫu này yêu cầu 1536 chiều
và lưu trữ `vector(1536)`. Hãy chọn một bản triển khai hỗ trợ yêu cầu đó;
đừng suy đoán khả năng tương thích dựa trên tên triển khai do người dùng đặt.

Bộ điều hợp nhà cung cấp của ứng dụng sử dụng điểm cuối tài nguyên cùng với
`/openai/v1/embeddings`. Giá trị `model` là tên triển khai thực tế.
Bộ điều hợp lấy riêng một mã thông báo truy cập Entra cho nhà cung cấp và không chuyển tiếp
mã thông báo MCP. Xem [hướng dẫn embedding chính thức](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Không có phương án dự phòng bằng vector ngẫu nhiên hay thứ hạng bịa đặt. Lỗi HTTP sẽ được
hiển thị rõ; các vector sai định dạng, không hữu hạn, bằng không hoặc sai độ dài sẽ bị từ chối.
Bài kiểm thử nhà cung cấp được tiêm vào xác minh yêu cầu gửi đi và cấu trúc phản hồi,
nhưng cần có cuộc gọi trực tiếp với thông tin xác thực phù hợp để kiểm tra bản triển khai thực tế và danh tính.
phù hợp.

## Tạo vector sản phẩm

Hoàn thành phần [thiết lập cơ sở dữ liệu](../04-Database/README.md) và
[cấu hình nhà cung cấp](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Hãy xem lại nội dung mô tả trước khi gửi chúng đến bất kỳ nhà cung cấp bên ngoài nào. Các
bản ghi đi kèm là dữ liệu tổng hợp; dữ liệu danh mục/và dữ liệu khách hàng thực tế có thể có thêm
yêu cầu về vị trí lưu trữ dữ liệu và tính bảo mật.

Cung cấp `INGEST_DATABASE_URL` chỉ cho quy trình nạp dữ liệu của người vận hành, bằng cách sử dụng
tài khoản đăng nhập riêng có giới hạn kế thừa quyền `mcp_ingest` từ bài thực hành 04. Tài khoản này có thể đọc
mô tả sản phẩm và upsert embedding theo các chính sách giới hạn phạm vi cửa hàng, nhưng không thể
sửa đổi dữ liệu bán hàng hoặc khách hàng. Tài khoản này tách biệt với tài khoản đăng nhập lúc chạy. Quy trình nạp dữ liệu
không nhận văn bản tùy ý từ bên gọi MCP và không được cung cấp dưới dạng công cụ.

Trong `solution`, chạy:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Đồng thời cung cấp `DATABASE_URL` và `ALLOWED_STORES` theo mô tả trong phần
[thiết lập giải pháp](../solution/README.md#run-against-real-dependencies), cùng
các cài đặt nhà cung cấp từ bài thực hành 03. Chương trình nạp dữ liệu không hiển thị thông báo thành công:
nếu chương trình kết thúc bình thường thì nghĩa là đã hoàn tất; nếu thất bại, lỗi sẽ được in ra. Xóa
DSN nạp dữ liệu khỏi terminal sau đó bằng `Remove-Item Env:INGEST_DATABASE_URL`.

Quy trình nạp dữ liệu giới hạn mọi giao dịch theo cửa hàng, gọi nhà cung cấp thực tế bên ngoài
giao dịch, rồi gắn vector nhận được làm giá trị SQL. Quy trình này không
giữ giao dịch cơ sở dữ liệu mở trong lúc chờ yêu cầu embedding bên ngoài.
Chạy lại sẽ cập nhật các embedding `(store_id, product_id)` đã có.

Bài thực hành nhỏ này sử dụng một bản triển khai được cấu hình và không có bộ nhớ đệm embedding. Khi
di chuyển mô hình, hãy xây dựng lại kho vector trong một bảng có phiên bản/và chỉ mục
rồi chuyển truy vấn một cách nguyên tử; đừng trộn vector cũ/và mới. Khóa bộ nhớ đệm trong môi trường sản xuất
phải bao gồm khách thuê/phân loại dữ liệu, phiên bản mô hình, số chiều và
văn bản đã chuẩn hóa, đồng thời phải có giới hạn dung lượng, thời hạn hết hiệu lực và cơ chế vô hiệu hóa.

## So sánh truy xuất ngữ nghĩa và truy xuất kết hợp

Gọi `search_products` thông qua một máy chủ tương thích, chẳng hạn như tùy chọn
[thiết lập VS Code](../09-VS-Code/README.md), với:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

Đây là đối tượng đối số của công cụ. Công cụ kiểm tra quyền hạn **trước**
khi gọi nhà cung cấp, do đó các cửa hàng bị từ chối không tiêu tốn tài nguyên của nhà cung cấp
hay đọc cơ sở dữ liệu. Phần `client.py` được cung cấp chỉ minh họa `sales_summary` điều đó;
nó không thực thi tìm kiếm này. Nếu không có máy chủ tương thích, hãy dùng các bài kiểm thử
nhà cung cấp và giao thức ngoại tuyến; chúng không kiểm tra tìm kiếm trực tiếp.

Chế độ ngữ nghĩa xếp hạng theo `1 - cosine_distance`. Chế độ kết hợp kết hợp điểm đó
với điểm xếp hạng toàn văn của PostgreSQL bằng các trọng số mẫu được chỉ định rõ là 0.7 và 0.3.
Các điểm số này không phải xác suất mức độ liên quan đã hiệu chỉnh, và các trọng số không phải
lựa chọn tối ưu dựa trên bằng chứng. Tiêu chí phụ dựa trên mã sản phẩm xác định giúp ổn định
thứ hạng khi điểm số bằng nhau.

Truy vấn kết hợp cố định ưu tiên sự rõ ràng và phép đánh giá chính xác trên tập dữ liệu nhỏ.
Truy vấn này không khẳng định có khả năng truy xuất ứng viên HNSW hiệu quả. Với dữ liệu lớn hơn, hãy so sánh
các tập ứng viên được lọc theo khách thuê, kết hợp thứ hạng nghịch đảo và các chuẩn cơ sở chính xác
trước khi thay đổi hành vi truy xuất. Kết hợp thứ hạng nghịch đảo kết hợp các thứ hạng
dựa trên vị trí của từng mục trong danh sách; độ bao phủ đo lường số lượng mục liên quan mà một lượt tìm kiếm tìm thấy.
Hãy đánh giá độ bao phủ sau khi lọc bằng RLS.

## Đề xuất sản phẩm liên quan

`recommend_products(store_id, product_id, limit)` đọc vector của sản phẩm gốc
trong cùng ngữ cảnh cửa hàng, truy vấn các sản phẩm tương tự và loại trừ sản phẩm gốc.
Mã sản phẩm thuộc cửa hàng khác không vượt qua được RLS hay bước kiểm tra cửa hàng
của ứng dụng. Trường hợp thiếu embedding sẽ báo lỗi rõ ràng.

Tìm kiếm trả về mã sản phẩm nguồn, tên, nội dung mô tả và độ tương đồng. Máy chủ
có thể dùng các dữ kiện này làm ngữ cảnh cho quá trình tạo tăng cường bằng truy xuất, kèm trích dẫn
và sự tách biệt giữa chỉ thị với/dữ liệu. Mẫu này không tự tạo ra một bản triển khai mô hình hội thoại
hay âm thầm gửi kết quả tìm kiếm đến nhà cung cấp thứ hai.

## Thực hành

Chuẩn bị một tập nhỏ để đánh giá mức độ liên quan: văn bản truy vấn, cửa hàng được cấp quyền, sản phẩm mong đợi
và các mục cố ý chọn là không liên quan. So sánh độ bao phủ của tìm kiếm ngữ nghĩa và kết hợp ở
một giới hạn cố định, độ trễ và chi phí nhà cung cấp. Bao gồm kết quả rỗng và một cửa hàng
không có vector. Không bao giờ khẳng định có các phép đo này dựa trên phản hồi giả lập từ nhà cung cấp.

Trước tiên, chạy các bài kiểm thử bộ điều hợp nhà cung cấp từ `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Các bài kiểm thử sẽ hoàn tất mà không có lỗi; chúng sử dụng nhà cung cấp được tiêm vào.
Sau khi nạp dữ liệu trực tiếp, hãy xác minh số lượng vector/và số chiều cho mỗi cửa hàng, rồi chạy tìm kiếm
bằng vai trò lúc chạy. Ghi lại bản triển khai mô hình thực tế/cùng/phiên bản và ngày tháng
với các phép đo của bạn.

Kiểm tra mức độ hiểu: nếu embedding từ nhà cung cấp thất bại, tìm kiếm sẽ trả về
lỗi thay vì kết quả bịa đặt. Muốn so sánh mức độ liên quan trực tiếp thì cần
vector thực được tạo bằng các cài đặt mô hình và số chiều tương thích.

## Những gì bạn đã học

Truy xuất hữu ích đòi hỏi vector tương thích, cách ly khách thuê và mức độ liên quan được
đo lường. [Trước: phát triển công cụ](../06-Tools/README.md) |
[Tiếp theo: kiểm thử và gỡ lỗi](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
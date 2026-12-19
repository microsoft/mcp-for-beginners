# Phát triển công cụ

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Tất cả công cụ đều nằm trong [máy chủ chuẩn tắc](../../../../11-MCPServerHandsOnLabs/solution/server.py); đừng ghép
một ứng dụng thứ hai từ các đoạn mã rời rạc.
Dành 45–90 phút, không tính thời gian thiết lập. Hoàn thành
[phần triển khai máy chủ](../05-MCP-Server/README.md) và cài đặt
[các yêu cầu kiểm thử](../solution/README.md#run-without-external-services).

## Mục tiêu học tập

- Thiết kế công cụ với các tham số đã được xác thực.
- Triển khai quyền truy cập cơ sở dữ liệu chống SQL injection.
- Cung cấp khả năng khám phá lược đồ hữu ích.
- Xây dựng phân tích bán hàng tùy chỉnh.
- Hiển thị lỗi rõ ràng và giảm cấp mà không tạo dữ liệu giả.
- Giới hạn khối lượng công việc của công cụ và đo hiệu năng.

## Chọn một hợp đồng hẹp

| Công cụ | Đối số nghiệp vụ bắt buộc | Kết quả |
| --- | --- | --- |
| `health` | `store_id` | Trạng thái sẵn sàng của cơ sở dữ liệu |
| `schema` | `store_id` | Bảng bán lẻ hiển thị/siêu dữ liệu cột |
| `sales_summary` | `start`, `end`; `store_id` được cung cấp hoặc chọn thông qua MRTR | Tổng doanh thu của 50 sản phẩm hàng đầu |
| `search_products` | `store_id`, `query`; tùy chọn, có giới hạn `limit`, `mode` | Kết quả khớp sản phẩm theo ngữ nghĩa hoặc kết hợp |
| `recommend_products` | `store_id`, số lượng dương `product_id`; tùy chọn, có giới hạn `limit` | Các sản phẩm tương tự được cấp quyền, không bao gồm sản phẩm gốc |

Khoảng ngày có tính chất nửa mở `[start, end)` tối đa 366 ngày. Từ khóa tìm kiếm
dài từ 1–1000 ký tự; giới hạn kết quả từ 1–50. Mã định danh cửa hàng có định dạng
được giới hạn, nhưng **danh sách cho phép của chủ thể**, chứ không phải định dạng đó, mới cấp quyền truy cập.

Các chú thích công cụ chỉ đọc giúp máy chủ lưu trữ đưa ra quyết định. Chúng không thực thi
quyền hạn. Việc cấp quyền, giao dịch chỉ đọc, quyền SELECT-only, RLS
và tham số hóa mới thực hiện điều đó.

## Thay SQL tùy ý bằng các truy vấn có tên

Ứng dụng hỗ trợ khám phá lược đồ và phân tích doanh thu thông qua các
thao tác tường minh. Mô hình không thể gửi SQL, chọn vai trò kết nối
hoặc thiết lập trực tiếp ngữ cảnh RLS, hay cung cấp mã định danh tùy ý.

Xem lại `SALES_SQL` và `SEARCH_SQL` trong [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Mã cửa hàng, ngày tháng, vector, văn bản và giới hạn được truyền dưới dạng giá trị liên kết. Danh sách chặn từ khóa
hoặc kiểm tra chuỗi “chỉ SELECT” không phải là bộ phân tích cú pháp SQL hay ranh giới bảo mật.

Để thêm báo cáo mới, hãy chỉ định các tham số nghiệp vụ, viết truy vấn cố định,
giới hạn các phép nối theo tenant và kiểm thử việc cấp quyền cùng liên kết SQL trước khi đăng ký
công cụ. Nếu mã định danh cần thay đổi, hãy ánh xạ một enum tường minh, nhỏ gọn sang các đoạn SQL cố định
; placeholder liên kết giá trị, không liên kết cú pháp SQL.

## Thực hiện quy trình MRTR

Gọi `sales_summary` với ngày tháng nhưng không có cửa hàng:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Đây là đối tượng tham số của lệnh gọi công cụ, không phải một phong bì JSON-RPC thô hoàn chỉnh.
SDK bổ sung siêu dữ liệu yêu cầu hiện tại.

Máy chủ trả về `input_required` với một `inputRequests.store` mục có
phương thức là `elicitation/create` và có `params.requestedSchema` là một lược đồ đối tượng
. Một ứng dụng tương thích sẽ nhận lựa chọn, rồi gọi lại cùng công cụ
và các đối số cùng với `inputResponses`. Giữ nguyên các giá trị không trong suốt `requestState` nếu
SDK trả về một giá trị.

Trình xử lý sử dụng `ctx.input_responses` và `types.ElicitResult` trong Python,
không phỏng đoán thuộc tính theo kiểu camelCase trên wire. Trình xử lý kiểm tra chấp nhận/từ chối/hủy,
xác thực giá trị đã chọn và cấp quyền lại trước khi truy vấn. Không có thao tác cơ sở dữ liệu
nào diễn ra trong lượt hỏi hoặc khi hủy.

Quy trình hiện tại không cần mã tiếp tục ở cấp ứng dụng: ngày tháng vẫn được
nêu rõ, và câu trả lời về cửa hàng không phải là một quyền hạn. Đừng tin các phản hồi đầu vào được phát lại hoặc
không được yêu cầu là căn cứ cấp quyền. Nếu bài tập sau này bổ sung
thao tác cần phê duyệt, hãy gắn trạng thái/phê duyệt với người gọi đã xác thực và
hành động cụ thể; ví dụ chọn cửa hàng này không phải là phê duyệt cho các tác động phụ.

## Trả về dữ kiện và lỗi hữu ích

Báo cáo sử dụng một `CallToolResult` có nội dung dễ đọc với con người và
`structured_content`. Các công cụ khác trả về từ điển mà SDK đóng gói trong
các kết quả hiện tại. Cửa hàng bị từ chối, khoảng ngày không hợp lệ, thiếu embedding hoặc lỗi phụ thuộc
đều là lỗi, không bao giờ được trả về dưới dạng kết quả rỗng thành công.

Tìm kiếm không âm thầm trả về kết quả từ khóa nếu dịch vụ embedding gặp lỗi.
Hãy hiển thị lỗi để máy chủ lưu trữ có thể giải thích, thử lại theo một
chính sách có giới hạn rõ ràng hoặc chọn công cụ khác. Đừng tiết lộ phản hồi từ nhà cung cấp hay
chi tiết kết nối cơ sở dữ liệu cho mô hình.

## Thực hành

Trong `solution`, chạy các bài kiểm thử MRTR và xác thực:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

So sánh các lệnh gọi không có cửa hàng, đã hủy chọn cửa hàng và không được cấp quyền chọn cửa hàng trong
[mã nguồn kiểm thử](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Xác nhận
rằng lựa chọn Redmond với một chủ thể chỉ được phép truy cập Seattle không chạm đến kho lưu trữ
hay nhà cung cấp.

Thiết kế một báo cáo tồn kho có giới hạn bằng cột số lượng hàng hiện có của sản phẩm.
Nêu rõ quyền hạn và hợp đồng đầu ra trước khi thêm báo cáo. Đo
truy vấn trên dữ liệu thực thay vì xem thời gian chạy trong các bài kiểm thử ngoại tuyến nhỏ là kết quả
kiểm thử tải.

Kiểm tra mức độ hiểu bài: yêu cầu cửa hàng thông qua MRTR cung cấp đầu vào,
không phải quyền hạn. Máy chủ phải cấp quyền cho cửa hàng đã chọn trước khi truy cập
kho lưu trữ hoặc nhà cung cấp.

## Những điều bạn đã học

Công cụ tốt cung cấp các thao tác nghiệp vụ, không phải quyền hạn thô.
[Trước: triển khai máy chủ](../05-MCP-Server/README.md) |
[Tiếp theo: tìm kiếm ngữ nghĩa](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
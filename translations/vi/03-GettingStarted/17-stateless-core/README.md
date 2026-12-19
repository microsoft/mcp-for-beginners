# Yêu cầu không trạng thái và handle tường minh

Bài học này nhắm đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tạo một giỏ hàng trên máy chủ A, rồi thêm một tài liệu trên máy chủ B. Một
gateway luân phiên đơn thuần sẽ chuyển đổi giữa các yêu cầu mà không định tuyến cố định. Giỏ hàng là
dữ liệu ứng dụng, không phải phiên giao thức.

## Mục tiêu học tập

- Phát hiện máy chủ qua STDIO và chọn phiên bản giao thức được hỗ trợ.
- Gửi siêu dữ liệu yêu cầu độc lập cùng các tiêu đề định tuyến HTTP tương ứng.
- Chuyển handle do máy chủ cấp giữa các lần gọi và xác thực quyền cho mỗi lần sử dụng.
- Thay thế Roots bằng một đối số tài liệu nằm trong danh sách cho phép.
- Quan sát `resultType`, các gợi ý bộ nhớ đệm riêng tư và lỗi phiên bản trên đường truyền.

## Điều kiện tiên quyết

Hoàn thành [máy chủ đầu tiên của bạn](../01-first-server/README.md) và
[máy khách đầu tiên của bạn](../02-client/README.md). Chọn một cách triển khai cục bộ:

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Giải pháp Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Các gói mô-đun 2.4.0; bộ điều hợp Node 2.1.2 | [Giải pháp TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` và tích hợp ASP.NET Core 2.4.1 | [C# giải pháp](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API hiện đại) | [Giải pháp Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edition 2024 | `rmcp` 3.12.1 | [Giải pháp Rust](solution/rust/README.md) |

Không cần tài nguyên đám mây, API mô hình hay thông tin xác thực riêng tư. Các bản phát hành SDK ổn định đầu tiên có hỗ trợ được ghi trong
bảng phiên bản hỗ trợ tối thiểu
[Các mẫu này ghim phiên bản theo các mục tiêu mới hơn của kho mã, thay vì hạ cấp xuống các phiên bản tối thiểu đó. Cả năm máy chủ đều vượt qua cùng một](../../working/mcp-2026-07-28-migration.md#sdk-support).
Các mẫu này ghim phiên bản theo các mục tiêu mới hơn của kho mã, thay vì hạ cấp xuống các phiên bản tối thiểu đó. Cả năm máy chủ đều vượt qua cùng một
và `test_protocol.py` Các bản chuyển thể Java và Rust chỉ bao quát phần trao đổi cốt lõi: phát hiện,
`test_transcript.py` kiểm tra trên đường truyền. Các bản chuyển thể Java và Rust chỉ bao quát phần trao đổi cốt lõi: phát hiện, theo từng yêu cầu
kiểm tra trên đường truyền. Các bản chuyển thể Java và Rust chỉ bao quát phần trao đổi cốt lõi: phát hiện, siêu dữ liệu theo từng yêu cầu `_meta`, `-32022`có thứ tự `tools/list`,
và handle giỏ hàng. README của chúng liệt kê những phần không được bao quát.

## Chạy bài thực hành

Trong thư mục giải pháp đã chọn, làm theo các lệnh thiết lập. Chạy máy khách trước:
máy khách khởi chạy một máy chủ STDIO thực và kiểm tra phát hiện, thay vì giả định rằng việc ghim phiên bản gói chứng minh được tính tương thích. Ở chế độ HTTP, hãy khởi chạy máy chủ trong một cửa sổ dòng lệnh
rồi chạy máy khách bằng
trong một cửa sổ khác. `--url http://127.0.0.1:8017/mcp` trong một cửa sổ khác.

Chương trình HTTP khởi chạy hai trình nghe MCP độc lập và một gateway trong cùng một tiến trình. Cả hai trình nghe dùng chung một kho ứng dụng có giới hạn. Chương trình in ra:
Cả hai trình nghe dùng chung một kho ứng dụng có giới hạn. Chương trình in ra:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Máy khách tạo một giỏ hàng và truyền `basket_id` không thể đoán trước của nó
`add_document` cho `document: "guide"`Đầu ra bao gồm `guide`; Python cũng
in ra `Created on A; continued on B` (có thể đảo ngược thứ tự).
Các bài kiểm thử giao thức xác nhận rằng thao tác tạo và tiếp tục đến các bản sao khác nhau ở mọi ngôn ngữ.
Các bài kiểm thử giao thức xác nhận rằng thao tác tạo và tiếp tục đến các bản sao khác nhau ở mọi ngôn ngữ.

Mỗi yêu cầu HTTP đều mang theo `Mcp-Method`, `MCP-Protocol-Version`, và, đối với
`tools/call`, `Mcp-Name`. Gateway giữ nguyên các tiêu đề này; SDK kiểm tra
chúng với phong bì JSON-RPC. Siêu dữ liệu chứa phiên bản giao thức, khả năng của máy khách
và thông tin máy khách trong **mọi** lần gọi.

## Các ranh giới quan trọng

> [!WARNING]
> Các chuỗi công khai `Bearer local-alice` và `Bearer local-bob` là danh tính dùng để hướng dẫn
> chứ không phải phương thức xác thực trong môi trường thực tế. Bất kỳ người dùng cục bộ nào biết chúng đều có thể giả mạo một trong hai danh tính. Tất cả trình nghe chỉ liên kết với loopback, giới hạn Host,
> và chỉ chấp nhận các tiêu đề
> cho `http` hoặc `localhost` Các Origin rỗng, sai định dạng và các Origin khác đều bị từ chối. Đừng công khai hoặc tạo đường hầm đến các điểm cuối này. `127.0.0.1`.
> Các Origin rỗng, sai định dạng và các Origin khác đều bị từ chối. Đừng công khai hoặc tạo đường hầm đến các điểm cuối này.
> Các Origin rỗng, sai định dạng và các Origin khác đều bị từ chối. Đừng công khai hoặc tạo đường hầm đến các điểm cuối này.

Ranh giới tiến trình STDIO cung cấp danh tính cố định `local-process`.
Không có `clientInfo` hay đối số công cụ nào xác lập danh tính. Một
thông tin xác thực hướng dẫn HTTP không hợp lệ sẽ bị từ chối trước khi đến trình xử lý SDK.

Một giỏ hàng thuộc về người tạo ra nó, hết hạn sau năm phút và chỉ chứa các khóa tài liệu nằm trong danh sách cho phép. Danh tính khác không thể sử dụng nó. Hãy xem
như một phiếu nhận hàng, chứ không phải chìa khóa mở giỏ hàng của người khác: nó cho máy chủ biết bạn muốn nói đến giỏ hàng nào, nhưng không chứng minh bạn được phép sử dụng giỏ hàng đó. Máy chủ kiểm tra
`basket_id` như một phiếu nhận hàng, chứ không phải chìa khóa mở giỏ hàng của người khác: nó cho máy chủ biết bạn muốn nói đến giỏ hàng nào, nhưng không chứng minh bạn được phép sử dụng giỏ hàng đó. Máy chủ kiểm tra
như một phiếu nhận hàng, chứ không phải chìa khóa mở giỏ hàng của người khác: nó cho máy chủ biết bạn muốn nói đến giỏ hàng nào, nhưng không chứng minh bạn được phép sử dụng giỏ hàng đó. Máy chủ kiểm tra
danh tính của người gọi với chủ sở hữu giỏ hàng trong mỗi lần gọi.
`../private.txt`
không phải là đường dẫn để mở: đó là một khóa không xác định. Thêm lặp lại không tạo ra mục trùng lặp. Kho lưu trữ chứa tối đa 100 giỏ hàng còn hoạt động và biến mất khi khởi động lại.
không phải là đường dẫn để mở: đó là một khóa không xác định. Thêm lặp lại không tạo ra mục trùng lặp. Kho lưu trữ chứa tối đa 100 giỏ hàng còn hoạt động và biến mất khi khởi động lại.

Đây **không** phải là ví dụ về lưu trữ phân tán: các tiến trình riêng biệt sẽ
cần một cơ sở dữ liệu dùng chung có khả năng phân quyền và cập nhật nguyên tử. Việc tạo handle
không có tính lặp an toàn; đừng tự động thử lại sau khi nhận được phản hồi không chắc chắn.

## Quan sát tính tương thích, bộ nhớ đệm và lỗi

Kết quả thông thường có `resultType: "complete"`Kết quả danh sách khám phá/các gợi ý bộ nhớ đệm của SDK; bài thực hành này giữ danh sách công cụ ở mức
các gợi ý bộ nhớ đệm của SDK; bài thực hành này giữ danh sách công cụ ở mức `ttlMs: 0`,
`cacheScope: "private"`. Bài thực hành không triển khai bộ nhớ đệm hay tuyên bố có khả năng
cô lập lượt truy cập bộ nhớ đệm. Đừng bao giờ chia sẻ dữ liệu được lưu trong bộ nhớ đệm dành riêng cho người gọi chỉ vì tên phương thức
trùng khớp.

Các bài kiểm thử gửi một phiên bản không được hỗ trợ trong một tiến trình STDIO mới và mong đợi
`-32022`, sau đó minh họa một yêu cầu HTTP hợp lệ sau khi bị từ chối phiên bản.
Máy khách Python còn minh họa trực tiếp cách khôi phục chỉ đọc này.
Cơ chế tự thương lượng của TypeScript chỉ cho phép `2026-07-28`; C# ghim phiên bản đó.
Không thành phần nào âm thầm chuyển về quy trình bắt tay cũ.

Các bài kiểm thử tương tự kiểm tra thứ tự công cụ ổn định, siêu dữ liệu bị thiếu (`-32602`),
các tiêu đề được chỉ định không khớp (`-32020`), quyền sở hữu riêng tư, tài liệu không được phép
khóa, thao tác thêm lặp lại và siêu dữ liệu HTTP của các máy khách SDK thực tế. Một
bộ ghi kiểm thử trong suốt chuyển tiếp yêu cầu đến các máy chủ SDK thực; nó không
thay thế bằng máy chủ MCP giả lập. Các yêu cầu được chia thành từng khối riêng biệt đi thẳng qua
gateway mà không qua bộ ghi. Khi đệm một yêu cầu, gateway TypeScript
loại bỏ các tiêu đề đóng khung đến để `fetch` đóng khung chặng tiếp theo.

## Inspector và nguồn gốc mã nguồn

Sử dụng các lệnh Inspector 2.18.0 trong README của ngôn ngữ. Chọn rõ chế độ hiện đại:
mặc định của Inspector là chế độ cũ. `tools/list` sẽ hiển thị
`create_basket` và `add_document`; `tools/call create_basket` trả về một handle.
Lệnh Inspector khởi chạy một tiến trình STDIO mới, vì vậy handle không tồn tại qua các lần gọi CLI riêng biệt. Hãy dùng máy khách SDK hoặc bài kiểm thử cho luồng này.
Lệnh Inspector khởi chạy một tiến trình STDIO mới, vì vậy handle không tồn tại qua các lần gọi CLI riêng biệt. Hãy dùng máy khách SDK hoặc bài kiểm thử cho luồng này.

Các nguồn API làm căn cứ:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` và
  `src/mcp/server/mcpserver/server.py`
  ([bản phát hành](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([mã nguồn](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([mã nguồn](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Xem [quy tắc phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
và [danh mục tính năng không dùng nữa](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Các lần chạy được ghi lại và những giới hạn có trong [báo cáo chuyển đổi](../../working/mcp-2026-07-28-migration.md).

## Tiếp theo là gì

Tiếp tục với [đầu vào người dùng qua nhiều lượt trao đổi](../18-multi-round-trip/README.md),
quay lại [lộ trình học tập của mô-đun](../README.md#your-learning-path), hoặc tìm hiểu
[máy khách trực tiếp của nhà cung cấp](../03-llm-client/README.md) để tích hợp mô hình.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
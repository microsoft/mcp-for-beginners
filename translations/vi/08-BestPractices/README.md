# Các phương pháp hay nhất khi phát triển MCP

[![Video bài học về các phương pháp hay nhất khi phát triển MCP](../../../translated_images/vi/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video chỉ mang tính bổ trợ. Hãy dùng hướng dẫn có phiên bản và các ví dụ có thể chạy
bên dưới để tham khảo giao thức hiện hành.

## Tổng quan

Xây dựng các công cụ Model Context Protocol (MCP) đáng tin cậy bằng cách kiểm tra ba yếu tố:
thông điệp giữa máy khách và máy chủ, hành vi của ứng dụng và
các dịch vụ bên ngoài mà ứng dụng gọi. Chỉ vượt qua bài kiểm thử đơn vị không chứng minh rằng
máy khách và máy chủ có thể giao tiếp hoặc việc triển khai đã sẵn sàng cho môi trường sản xuất.

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bài học bao gồm một máy chủ và máy khách MCP Python chạy cục bộ, cùng với bài tập tùy chọn về
độ tin cậy của SQLite. Các ví dụ dùng dữ liệu hư cấu và không cần tài khoản đám mây
hay khóa API mô hình.

**Cấp độ:** Trung cấp. **Thời lượng:** 20–40 phút, không tính thời gian thiết lập và tải xuống.

## Trước khi bắt đầu

Hoàn thành [Thực hành triển khai](../04-PracticalImplementation/README.md)
hoặc bài tập tương đương về máy chủ và máy khách MCP đầu tiên. Bạn nên quen thuộc
với các hàm Python, đối tượng JSON, công cụ dòng lệnh và các thuật ngữ MCP
*máy khách*, *máy chủ*, và *công cụ*. Bạn không cần có kinh nghiệm triển khai lên môi trường sản xuất.

Bắt đầu bằng ví dụ tra cứu tài liệu bên dưới, rồi dùng các bài kiểm thử để liên hệ từng
thực hành với một kết quả có thể quan sát được. Sau phần kiểm tra kiến thức, hãy chọn
bài học tùy chọn về độ tin cậy hoặc tiếp tục với các nghiên cứu tình huống.

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Thiết kế các công cụ tập trung với đầu vào giới hạn và đầu ra có cấu trúc.
- Phân biệt lỗi giao thức với lỗi thực thi công cụ.
- Kết hợp các công cụ mà không che giấu lỗi hoặc lặp lại các thao tác ghi có kết quả chưa chắc chắn.
- Kiểm thử riêng hành vi ứng dụng, giao tiếp máy khách-máy chủ và thông điệp
  thô.
- Lập kế hoạch kiểm soát truy cập, giám sát, bộ nhớ đệm và kiểm thử hiệu năng mà không
  nhầm lẫn bài tập với việc triển khai lên môi trường sản xuất.

## Nguyên tắc cốt lõi của MCP

MCP sử dụng JSON-RPC 2.0 (các yêu cầu xác định một phương thức và có ID để đối chiếu
phản hồi), chứ không phải một tập hợp tuyến đường REST được chuẩn hóa như
`GET /tools` hoặc `POST /mcp/execute`. Với Streamable HTTP, gửi các phương thức JSON-RPC
đến điểm cuối POST MCP của máy chủ. Với stdio, trao đổi các thông điệp phân tách bằng ký tự xuống dòng
với tiến trình máy chủ thông qua các luồng đầu vào và đầu ra tiêu chuẩn.

Một SDK (bộ công cụ phát triển phần mềm) cung cấp mã để triển khai máy khách hoặc
máy chủ. Lược đồ mô tả cấu trúc và giới hạn của đầu vào hoặc đầu ra.
Ủy quyền xác định liệu người gọi đã được nhận diện có được phép thực hiện một hành động hay không.
Một thao tác được gọi là *lũy đẳng* khi việc lặp lại thao tác không lặp lại tác động của nó.

### Bắt đầu bằng khám phá và gọi công cụ

Ví dụ chạy cục bộ ở phần sau bài học này thực hiện các bước sau:

1. Máy khách hỏi máy chủ về các phiên bản giao thức và khả năng mà máy chủ
   hỗ trợ. Bước này được gọi là *khám phá* và sử dụng `server/discover`.
2. Máy khách kiểm tra xem máy chủ có hỗ trợ `2026-07-28` và gọi
   `search_documents`. Các bài kiểm thử cũng kiểm tra những công cụ hiện có.
3. Máy chủ trả về kết quả; máy khách kiểm tra lỗi công cụ và
   xác thực kết quả trước khi sử dụng.

Mỗi yêu cầu mang theo phiên bản giao thức, danh tính máy khách và các khả năng
của máy khách trong một đối tượng siêu dữ liệu có tên `_meta`. Siêu dữ liệu này không chứng minh
danh tính: các thao tác được bảo vệ vẫn cần xác thực và ủy quyền.
Trong bản sửa đổi này, yêu cầu không phụ thuộc vào quá trình bắt tay MCP hay phiên giao thức.

Với Streamable HTTP, hãy gửi các tiêu đề `MCP-Protocol-Version` và `Mcp-Method` .
Đồng thời gửi `Mcp-Name` cho `tools/call`, `resources/read`, và `prompts/get`.
Giá trị của mỗi tiêu đề phải khớp với trường tương ứng trong nội dung yêu cầu.
Bài tập chạy cục bộ dùng stdio nên không kiểm thử các tiêu đề HTTP này.

### Các tính năng cần kiểm tra khi cần

Ví dụ sử dụng một tập con nhỏ của MCP. Khi ứng dụng bổ sung các tính năng khác,
hãy kiểm thử riêng chúng:

| Nếu ứng dụng cần... | Hãy kiểm tra hành vi này |
| --- | --- |
| Kết quả hoặc phản hồi có thể tái sử dụng | `resultType` là `"complete"` hoặc `"input_required"`, hoặc `"task"` khi đã thương lượng phần mở rộng Tasks. Từ chối giá trị bạn không nhận diện. Khám phá, danh sách và thao tác đọc tài nguyên có kèm gợi ý bộ nhớ đệm: `ttlMs` mô tả thời gian có thể tái sử dụng phản hồi, còn `cacheScope` mô tả nơi có thể tái sử dụng phản hồi. |
| Thông báo thay đổi | Bật bằng `subscriptions/listen`. Thông báo thay đổi tách biệt với cập nhật tiến độ của một yêu cầu riêng lẻ. |
| Cần nhiều hơn một lượt trao đổi để hoàn tất yêu cầu | Một yêu cầu nhiều lượt trao đổi (MRTR) tiếp tục với cùng một `requestState` và một ID JSON-RPC mới. Trước khi tin cậy trạng thái đó, máy chủ xác minh tính toàn vẹn, người gọi, yêu cầu khởi tạo và thời hạn của nó. |
| Tác vụ chạy lâu | Dùng phần mở rộng Tasks tùy chọn thay vì API Tasks thử nghiệm từ `2025-11-25`. ID tác vụ không ngăn các thao tác ghi bị trùng lặp. |

Dùng SDK triển khai bản sửa đổi đã chọn, sau đó kiểm thử các thông điệp được gửi
qua phương thức truyền tải thực tế. Chỉ nhập thành công hoặc đặt phiên bản
không đủ để xác lập tính tương thích. Hỗ trợ các máy khách cũ là một
lựa chọn riêng cần có bài kiểm thử riêng. Các tài liệu [quy tắc quản lý phiên bản][versioning],
[liên kết phương thức truyền tải][http]và [nhật ký thay đổi][changelog] cung cấp thông tin chi tiết.

## Các phương pháp hay nhất chính thức của MCP

### Kiểm soát và ủy quyền của người dùng

Đặc tả [công cụ][tools] khuyến nghị có con người tham gia, hoạt động công cụ hiển thị được
và lời nhắc xác nhận, đặc biệt với các thao tác nhạy cảm. Đặc tả
không **bắt buộc** một giao diện người dùng cụ thể hay hộp thoại xác nhận mới
trước mỗi lần gọi công cụ. Hãy chọn chính sách phê duyệt của ứng dụng phù hợp với
rủi ro của thao tác; tuyệt đối không dùng phê duyệt thay cho việc máy chủ
ủy quyền.

Xác thực danh tính và quyền trên mọi yêu cầu được bảo vệ. Lấy
định danh chủ thể từ ngữ cảnh máy chủ hoặc phương thức truyền tải đáng tin cậy, không lấy từ
`caller_id`vai trò hoặc khách thuê do mô hình cung cấp. ID tài liệu hoặc mã xử lý được trả về chỉ định
trạng thái; nó không cấp quyền truy cập vào trạng thái đó.

Với các triển khai HTTP từ xa, hãy tuân theo [đặc tả ủy quyền][auth]
và các yêu cầu về phương thức truyền tải, bao gồm xác thực Origin,
xác thực phù hợp, giới hạn tốc độ và kích thước yêu cầu có giới hạn. Giới hạn
thông tin xác thực theo đúng bên phát hành và đối tượng dự định. Đừng chuyển tiếp
một token thượng nguồn như thông tin xác thực đa dụng.

### Ranh giới đầu vào, đầu ra và tính năng

Mô tả đầu vào bằng JSON Schema và áp dụng cùng các ràng buộc đó khi thực thi.
Dùng các thao tác hẹp như `search_documents(category, limit)` thay vì
một công cụ thực thi SQL đa dụng. Gắn giá trị cơ sở dữ liệu bằng chỗ giữ chỗ;
đừng tạo SQL bằng cách nối các đối số hoặc dựa vào việc lọc từ khóa.

Chỉ trả về những trường mà bên gọi cần. Khi công cụ khai báo một `outputSchema`,
thì `structuredContent` phải tuân thủ. Hãy xem mô tả công cụ, chú giải,
văn bản tài nguyên và nội dung từ hệ thống phía sau là dữ liệu, không phải chỉ dẫn hay thẩm quyền.

Đừng tạo các phụ thuộc mới vào Roots, Sampling, Logging hoặc Dynamic
Client Registration đã lỗi thời. Danh mục [các tính năng đã lỗi thời][deprecated] giải thích
các lộ trình di chuyển và khoảng thời gian tương thích.

## Ví dụ triển khai thực tế

### Chạy ví dụ tra cứu tài liệu

Yêu cầu: **Python 3.13**, bao gồm `sqlite3`, và kết nối internet để
cài đặt các phần phụ thuộc đã ghim phiên bản. Từ thư mục gốc của kho mã, tạo môi trường
ảo và kích hoạt môi trường đó:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Trên macOS hoặc Linux, dùng `python3 -m venv .venv` và
`source .venv/bin/activate` thay thế. Sau đó chạy lệnh sau từ thư mục gốc
của kho mã. Biến môi trường giúp các luồng tiêu chuẩn của Python không đệm dữ liệu cho
máy khách và tiến trình máy chủ con của nó:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

Trên macOS hoặc Linux, đặt `export PYTHONUNBUFFERED=1` thay thế và dùng dấu gạch chéo xuôi
trong các đường dẫn.

Máy khách tự khởi chạy và dừng máy chủ stdio của nó. JSON trên đầu ra tiêu chuẩn chứa hai hướng dẫn và một
tài liệu tham khảo:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Lệnh kiểm thử kết thúc bằng `Ran 7 tests` và `OK`. Để kiểm tra một ranh giới,
mở `test_practices.py` và tìm
`test_workflow_does_not_report_partial_success`: một lần tra cứu bắt buộc thất bại phải
làm quy trình thất bại thay vì trả về danh sách đọc chưa đầy đủ.

Nếu không tìm thấy `python` , hãy cài Python 3.13 rồi mở lại thiết bị đầu cuối. Nếu
`No module named 'mcp'` xuất hiện, hãy kích hoạt cùng môi trường ảo đã dùng
để cài đặt rồi chạy lại lệnh `pip install` . Nếu `server/discover`
hết thời gian chờ, hãy xác nhận rằng `PYTHONUNBUFFERED` được thiết lập trong thiết bị đầu cuối đang chạy
máy khách. Trên Windows, thiết lập này vẫn có thể xảy ra tình trạng hết thời gian chờ. Nếu tình trạng này
tiếp diễn, hãy chạy lại lệnh và kiểm tra lỗi. Bạn có thể tiếp tục với tài liệu đồng hành về
[độ tin cậy](./reliability-sidecars/README.md)
trong khi tìm hiểu nguyên nhân. Nếu một bài kiểm thử thất bại, hãy xác minh rằng nó chạy từ thư mục gốc của kho mã
với các phần phụ thuộc đã ghim phiên bản; đừng coi kết quả một phần là thành công.

Mở mã nguồn đầy đủ thay vì ghép lại một SDK từ các đoạn rời rạc:

- [Thao tác máy chủ và cơ sở dữ liệu](../../../08-BestPractices/samples/python/server.py)
- [Máy khách SDK và quy trình có giới hạn](../../../08-BestPractices/samples/python/client.py)
- [Các bài kiểm thử ứng dụng, SDK và dữ liệu trên đường truyền](../../../08-BestPractices/samples/python/test_practices.py)
- [Phần phụ thuộc đã ghim phiên bản](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> Đây là bài tập stdio cục bộ với danh tính minh họa cố định và cơ sở dữ liệu
> tạm thời. Đây không phải dịch vụ từ xa, đã xác thực, dành cho nhiều người dùng.
> Bộ lọc chủ sở hữu minh họa nơi danh tính đáng tin cậy ràng buộc truy vấn; nó
> không triển khai xác thực hay bộ giới hạn tốc độ cho môi trường sản xuất.

### Giữ công cụ tập trung

`search_documents` nhận một danh mục và một giới hạn. Các chú giải kiểu Python
và ràng buộc Pydantic tạo ra lược đồ đầu vào của SDK: danh mục là một
tập giá trị cho phép và giới hạn là số nguyên nghiêm ngặt từ 1 đến 20. Mô hình không thể chọn
đường dẫn cơ sở dữ liệu hay người gọi thông qua các đối số được khai báo của công cụ.

Trình xử lý ủy quyền cho `query_documents`, thành phần này tự kiểm tra riêng các
đầu vào của ứng dụng. Nhờ vậy, có thể kiểm thử lời gọi trực tiếp mà không cần chạy máy chủ MCP.
Thành phần này mở cơ sở dữ liệu đã cấu hình ở chế độ chỉ đọc và chọn các
cột tường minh, theo thứ tự xác định, với giới hạn được liên kết:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

Đây là trích đoạn từ `query_documents`, không phải chương trình độc lập.
Xem hướng dẫn [liên kết tham số SQLite][sqlite] để biết API nền tảng.
Trong dịch vụ đã triển khai, lấy `caller_id` từ ngữ cảnh yêu cầu đã xác minh và
dùng tài khoản cơ sở dữ liệu có quyền tối thiểu cần thiết.

### Làm rõ hợp đồng về kết quả và lỗi

`SearchResult` định nghĩa `matches` và `returned_count`. SDK tạo ra lược đồ
đầu ra và phát nội dung có cấu trúc cùng với một khối nội dung văn bản JSON.
là độ dài của trang kết quả có giới hạn này, không phải ước tính về `returned_count` tổng số kết quả khớp.
Kết quả rỗng là một truy vấn thành công nhưng không có bản ghi phù hợp. Lỗi cơ sở dữ liệu

không phải là kết quả rỗng: trình xử lý ghi lại ngoại lệ trên
và phát sinh `stderr`
của SDK `ToolError` với thông báo rõ ràng, hữu ích. Thành phần này
không trả đường dẫn cơ sở dữ liệu hay nội dung ngoại lệ cho máy khách.

Hợp đồng lỗi của [công cụ][tools] phân biệt lỗi giao thức (một yêu cầu
không thể được xử lý dưới dạng thông điệp MCP) với lỗi công cụ (thao tác được yêu cầu
thất bại):

| Lỗi | Cách xử lý dự kiến |
| --- | --- |
| JSON-RPC không hợp lệ hoặc phương thức không xác định | Lỗi giao thức; kiểm tra mã lỗi. |
| Phiên bản giao thức không được hỗ trợ | Chọn phiên bản được cả hai bên hỗ trợ hoặc dừng lại. |
| Lỗi xác thực hoặc thực thi công cụ | Kết quả công cụ có `isError: true`. |
| Tài nguyên không xác định | Tham số không hợp lệ (`-32602`), không phải `-32002`. |
| Ngắt kết nối sau khi gửi thao tác ghi | Chưa rõ kết quả; hãy đối soát trước. |

Phiên bản không được hỗ trợ tạo ra `UnsupportedProtocolVersionError` (`-32022`).
Không bao giờ coi kết quả công cụ báo lỗi là đầu ra nghiệp vụ thành công.

Máy khách kiểm tra `is_error` và xác thực `structured_content` dựa trên
`SearchResult` trước khi sử dụng. Đừng suy ra rằng công cụ thành công chỉ dựa vào HTTP 200.

## Các phương pháp hay nhất về kiểm thử

### Kiểm thử ứng dụng

Các bài kiểm thử `QueryTests` trong ví dụ xác minh kết quả theo phạm vi chủ sở hữu, thứ tự xác định,
giới hạn, trang kết quả rỗng hợp lệ, đầu vào không hợp lệ, giá trị có dấu nháy và hành vi khi thiếu cơ sở dữ liệu.
Dữ liệu kiểm thử tạm thời giúp cô lập các bài kiểm thử và được xóa sau mỗi lần chạy.
Không cần tài khoản đám mây hay LLM.

Chỉ thay thế dịch vụ bên ngoài bằng đối tượng giả lập khi cần cô lập
dịch vụ đó. Ví dụ, một máy khách MCP giả lập có thể kiểm thử cách xử lý lỗi của quy trình, nhưng
không thể chứng minh thông điệp thực, quy trình khám phá, lược đồ hay phương thức truyền tải hoạt động.

### Kiểm thử SDK và dữ liệu trên đường truyền

`ProtocolTests` khởi chạy tiến trình máy chủ thực và dùng máy khách MCP đã cài đặt.
Chúng gửi `server/discover`, kiểm tra bản sửa đổi được cung cấp và dùng
phản hồi trước khi liệt kê và gọi công cụ. Điều này quan trọng vì SDK được kiểm thử
có thể điền bộ nhớ đệm khám phá từ `Client(..., mode="2026-07-28")` mà không
hỏi máy chủ. Chỉ đặt phiên bản không phải là bằng chứng máy chủ hỗ trợ phiên bản đó.

Bài kiểm thử SDK kiểm tra lược đồ công cụ, kết quả có cấu trúc và văn bản JSON, cùng các lời gọi
không hợp lệ. Một bài kiểm thử stdio thô riêng biệt kiểm tra chính các thông điệp,
bao gồm siêu dữ liệu yêu cầu, `resultType`, gợi ý bộ nhớ đệm, danh tính máy chủ và
lỗi phiên bản không được hỗ trợ. Cách này có thể phát hiện những khác biệt mà SDK che khuất.

Bài kiểm thử quy trình con chạy lệnh ứng dụng đã được ghi lại và phân tích kết quả.
Bài kiểm thử lỗi quy trình kiểm tra để bảo đảm rằng một lần tra cứu bắt buộc thất bại không bị biến thành
danh sách bài đọc một phần nhưng vẫn thành công.

Đây là các bài kiểm thử hồi quy tập trung, **không phải bộ kiểm thử tuân thủ MCP hoàn chỉnh**.
Chúng không kiểm tra tiêu đề HTTP, kiểm tra Origin, OAuth, đăng ký nhận thông báo, MRTR,
Tasks hoặc tải thực tế. Hãy bổ sung bài kiểm thử cho các tính năng và cấu hình triển khai bạn sử dụng
trước khi tuyên bố hỗ trợ.

### Tự động hóa kiểm thử

Chạy các `unittest` lệnh đã được ghi lại trong CI với phiên bản phụ thuộc được ghim
đã cài đặt. Để các mã thoát khác 0 khiến công việc thất bại, đồng thời lưu lại phiên bản môi trường chạy,
các phiên bản phụ thuộc, lệnh và kết quả làm bằng chứng.

Tách riêng ba loại bằng chứng:

1. Kiểm thử ứng dụng xác lập hành vi nghiệp vụ và cách xử lý lỗi.
2. Kiểm thử giao thức xác lập hành vi truyền tải và tính năng đã được kiểm thử.
3. Kiểm thử triển khai xác lập hành vi với proxy, nhà cung cấp danh tính,
   cơ sở dữ liệu, giới hạn tài nguyên và cấu hình khả năng quan sát của bạn.

Kiểm thử đầu cuối dựa trên mô hình cung cấp thêm bằng chứng về việc chọn công cụ,
quy trình phê duyệt và cách trình bày kết quả. Kiểm thử này không thay thế các bài
kiểm thử giao thức có thể lặp lại.
Hãy dùng dữ liệu giả lập và danh tính kiểm thử có đặc quyền tối thiểu, thay vì
mã bearer token được mã hóa cứng.

## Các mẫu thiết kế quy trình MCP

### Chuỗi và kết hợp

Dùng [của ứng dụng khách `reading_list`](../../../08-BestPractices/samples/python/client.py) làm ví dụ kết hợp nhỏ. Ví dụ thực hiện hai lần tra cứu độc lập, xác thực cả hai
kết quả, rồi tạo một đầu ra được khóa theo danh mục. Quy trình có thời hạn
10 giây và tạo chính xác hai tác vụ con.
Một ví dụ là thử lại thao tác tạo phiếu hỗ trợ có tính lũy đẳng sẽ không tạo thêm phiếu

thứ hai. Tra cứu chỉ đọc đơn giản hơn, nhưng vẫn cần thời hạn và xử lý lỗi.
Với chuỗi xử lý tài liệu, hãy nêu rõ từng bước chuyển tiếp:
Giai đoạn

Hợp đồng cần xác thực trước giai đoạn tiếp theo

| Tìm nạp | ID tài liệu được cấp quyền, số byte có giới hạn và loại phương tiện được hỗ trợ. |
| --- | --- |
| Trích xuất | Văn bản cùng trạng thái trích xuất; không tóm tắt nếu trích xuất thất bại. |
| Phân loại | Giá trị thuộc tập danh mục đã được ghi lại, kèm thông tin nguồn gốc. |
| Tóm tắt | Bản tóm tắt được liên kết với ID nguồn và phiên bản nội dung. |
| Chỉ truyền các trường cần thiết, không truyền toàn bộ kết quả công cụ trước đó. Lưu trạng thái | giữa các lần gọi bằng một mã định danh rõ ràng nếu cần, và cấp quyền cho mỗi lần sử dụng |

mã định danh đó. Đừng dựa vào việc kết nối ghi nhớ lần gọi trước.
Bộ điều phối và xử lý song song
Nếu bộ điều phối chọn giữa các bộ trích xuất, hãy dùng ánh xạ định dạng-sang-bộ xử lý thuộc danh sách cho phép.

### Từ chối các định dạng không được hỗ trợ thay vì nhập mã động hoặc

tạo tên công cụ từ đầu vào tùy ý. Kiểm tra lại quyền tại
đích đến; định tuyến không chuyển giao thẩm quyền.
Chỉ song song hóa các công việc độc lập. Ví dụ
sẽ hủy

các công việc ở nhánh song song khi một nhánh bắt buộc thất bại và không báo thành công cho đến khi cả hai `TaskGroup` nhánh hoàn tất. Với cách phân nhánh theo kích thước đầu vào, hãy dùng hàng đợi có giới hạn và số lượng worker
thay vì tạo một tác vụ cho mỗi tài liệu. Xác định rõ có cho phép kết quả một phần hay không,
và biểu diễn chúng một cách tường minh.
Khôi phục lỗi và thử lại an toàn
Chỉ thử lại một phần phụ thuộc chỉ đọc khi gặp lỗi tạm thời đã được ghi lại, với

### số lần thử có giới hạn, thời hạn tổng thể, thời gian chờ tăng dần, độ lệch ngẫu nhiên và mọi

hướng dẫn áp dụng. Không thử lại lỗi xác thực hoặc lỗi quyền.
Gắn nhãn nguồn và độ mới của phương án dự phòng đã được phê duyệt, thay vì âm thầm
`Retry-After` thay thế bằng dữ liệu có ngữ nghĩa khác.
Đối với thao tác ghi, hết thời gian chờ hoặc bị hủy không chứng minh rằng hành động chưa
được cam kết. Giữ nguyên khóa thao tác ổn định, liên kết khóa với người gọi, phiên bản công cụ

và các đầu vào xác định hiệu ứng, sau đó đối chiếu trạng thái có thẩm quyền trước lần
thử tiếp theo. Các lần tiếp tục MRTR cũng không khiến hiệu ứng phụ trở thành lũy đẳng.
Bảo vệ tính toàn vẹn của lần tiếp tục và thực thi việc chỉ dùng một lần hoặc
loại bỏ trùng lặp ở phía máy chủ khi ứng dụng yêu cầu.
Bài học bổ trợ về thiết kế công cụ
Thiết kế công cụ để mô hình có thể chọn và ứng dụng khách có thể tin cậy

## đào sâu hơn về kết quả có cấu trúc, các giới hạn của JSON Schema 2020-12,

[vi phạm lược đồ đầu ra, quy tắc tên công cụ, thứ tự ổn định](./tool-design/README.md)
và ghim các định nghĩa đã được rà soát
để từ chối sử dụng nếu mô tả thay đổi. Các bài kiểm thử chạy `tools/list` ngoại tuyến với ứng dụng khách trong cùng tiến trình:
Bài học bổ trợ về độ tin cậy
Thử lại an toàn cho công cụ MCP: mẫu sidecar về độ tin cậy

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## bao gồm

[sáu bài kiểm thử tiêm lỗi xác định, bao quát mất phản hồi, khôi phục sau khi khởi động lại,][sidecar] đầu vào thay đổi, xác nhận không chắc chắn và tiếp nhận đồng thời.
Từ thư mục gốc của kho mã, chạy:
Các tiện ích này chỉ dùng Python và SQLite. Chúng là

mã ứng dụng thông thường,

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

không phải điểm cuối giao thức MCP **Các bài kiểm thử vượt qua chứng minh thuật toán
khôi phục, chứ không chứng minh tuân thủ giao thức. Định nghĩa công cụ được đề xuất trong bài bổ trợ**. minh họa một hợp đồng bộ chuyển đổi; tiện ích không đăng ký hoặc xác thực định nghĩa đó.
Điểm kiểm tra thao tác là bằng chứng về những gì ứng dụng của bạn đã ghi nhận.
Đọc lại có thẩm quyền từ đích đến xác lập hiệu ứng bên ngoài.

Nếu bằng chứng đó thiếu hoặc mâu thuẫn, hãy dừng lại thay vì phỏng đoán rằng
có thể thử lại an toàn.
Tối ưu hóa hiệu năng
Bộ nhớ đệm và giới hạn tài nguyên

## Đo lường trước khi dùng bộ nhớ đệm. Ví dụ tài liệu trả về tối đa 20 bản ghi nhỏ,

### không duy trì bộ nhớ đệm kết quả và dùng thời gian chờ khi khóa SQLite. Thời gian

chờ đó
không phải
thời hạn thực thi truy vấn nói chung. Thời hạn quy trình của ứng dụng khách **giới hạn thời gian chờ; việc hủy không bảo đảm rằng công việc cơ sở dữ liệu chặn đã dừng ngay lập tức.** Đối với bộ nhớ đệm kết quả dùng trong môi trường thực tế, hãy đưa phạm vi cấp quyền,
các đối số đã chuẩn hóa, phiên bản lược đồ và phiên bản dữ liệu liên quan vào khóa bộ nhớ đệm.
Xác thực lại quyền truy cập bộ nhớ đệm, giới hạn thời gian lưu giữ và vô hiệu hóa sau khi có thay đổi.

Không bao giờ dùng lại kết quả đã lưu của một bên thuê cho bên thuê khác.
Gợi ý bộ nhớ đệm của giao thức là một hợp đồng khác. Hãy tuân theo
và
đối với discovery, danh sách và tài nguyên; chúng không tự động

khiến kết quả công cụ bất kỳ có thể được lưu vào bộ nhớ đệm. Trả về danh sách công cụ theo thứ tự xác định. `ttlMs` Giới hạn mức đồng thời, độ dài hàng đợi, kích thước tải trọng, nhóm kết nối và thời hạn
`cacheScope` của các hệ thống phụ thuộc. Dùng bộ giới hạn tốc độ nguyên tử tại ranh giới triển khai thích hợp;
bộ đếm chỉ trong một tiến trình không phải hạn ngạch dùng chung giữa nhiều bản sao.

Khả năng quan sát và kiểm thử tải
Chỉ dành riêng stdio
cho thông điệp MCP. Gửi thông tin chẩn đoán đến

### và dùng OpenTelemetry để truy vết có cấu trúc. Không ghi nhật ký token, nội dung tài liệu

hoặc mã định danh người dùng thô. Dùng nhãn có số lượng giá trị giới hạn, chẳng hạn tên công cụ `stdout` và kết quả, thay vì ID yêu cầu làm nhãn chỉ số. `stderr`
Ghi lại phân bố độ trễ
ví dụ p50, p95 và p99
, thông lượng, tỷ lệ

lỗi, thời gian chờ trong hàng đợi, bộ nhớ, CPU và mức bão hòa của hệ thống phụ thuộc. Phân biệt lỗi ứng dụng (với lỗi truyền tải. Đặt ngưỡng chấp nhận dựa trên khối lượng công việc và mục tiêu dịch vụ đã nêu,)không dựa trên một giá trị trung bình không giải thích.
Kiểm thử tải trên phương thức truyền tải thực tế bằng các yêu cầu MCP hợp lệ và dữ liệu giả lập thực tế.
Bao gồm giai đoạn làm nóng, tăng tải, tải ổn định và khôi phục. Xác minh rằng
kết quả vẫn chính xác khi có đồng thời, giới hạn tốc độ và lỗi được tiêm vào.

Một bài kiểm thử HTTP chung trên một
tuyến tùy chỉnh không chứng minh được khả năng
tương tác MCP hoặc năng lực xử lý.
Các triển khai SDK có liên kết đến mã nguồn `/execute` Dùng các dự án hoàn chỉnh trong
Module 04

## khi so sánh cách đăng ký SDK và thiết lập phương thức truyền tải giữa các ngôn ngữ:

Máy chủ Python [và](../04-PracticalImplementation/README.md)
ứng dụng khách

- [Máy chủ TypeScript](../../../04-PracticalImplementation/samples/python/server.py)
  Máy chủ JavaScript [C](../../../04-PracticalImplementation/samples/python/client.py).
- [công cụ](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [và](../../../04-PracticalImplementation/samples/javascript/index.js).
- [máy chủ ứng dụng# Ứng dụng Java](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  Các dự án đó có các phụ thuộc và yêu cầu xác thực riêng. [Các bài kiểm thử Module 08 không biên dịch hoặc chứng nhận các dự án đó. Hãy kiểm tra README của từng dự án](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [để biết phiên bản mục tiêu và cách thiết lập trước khi chạy.](../04-PracticalImplementation/samples/java/containerapp/README.md).

Ví dụ Python cục bộ dùng cùng các
API thực tế
với dự án Python. Ví dụ không

đưa vào một giao diện thay thế, `MCPServer`, `@server.tool()`,
`Client`các lớp phản hồi công cụ tự tạo hoặc `StdioServerParameters` các điểm cuối REST tùy chỉnh như thể chúng là API SDK MCP.
Thực hành `ITool` Trước tiên, dùng các bài kiểm thử hiện có để trả lời những câu hỏi sau:
Điều gì xảy ra khi một trong hai lần tra cứu bắt buộc thất bại?

## Vì sao một bài kiểm thử cục bộ thành công không chứng minh rằng người dùng từ xa được cấp quyền?

Nếu mất phản hồi khi tạo phiếu hỗ trợ, có an toàn không nếu tạo lại phiếu?

1. Kiểm tra câu trả lời: quy trình thất bại; ví dụ dùng một danh tính minh họa cố định
2. thay vì xác thực từ xa; và không rõ kết quả của thao tác ghi,
3. vì vậy hãy đối chiếu trước khi thử lại.

Với phần mở rộng tùy chọn, hãy mở rộng quy trình xử lý tài liệu để chấp nhận TXT, PDF,
và DOCX thông qua các tham chiếu tài liệu rõ ràng,
được cấp quyền. Trước tiên triển khai một định dạng, sau đó bổ sung:

Một lược đồ có đầu vào giới hạn, đầu ra được ghi lại và lỗi định dạng không được hỗ trợ.
Kiểm thử đơn vị cho việc trích xuất và phân loại bằng dữ liệu giả lập.
Bài kiểm thử tích hợp SDK xác minh discovery thực tế và kết quả có cấu trúc.

1. Bài kiểm thử lỗi ngăn việc tóm tắt sau khi trích xuất thất bại.
2. Một lô xử lý song song có giới hạn, với chính sách rõ ràng về lỗi một phần.
3. Thiết kế riêng về tính lũy đẳng và đối chiếu trước khi thêm bất kỳ thao tác ghi nào.
4. Ghi lại chính xác các lệnh và kết quả quan sát được. Phân biệt những gì bạn đã kiểm thử với
5. những gì chưa kiểm thử. Dữ liệu giả lập cục bộ không chứng minh được khả năng xác thực
6. trong môi trường thực tế, hiệu năng hoặc triển khai trên đám mây.

Tóm tắt
Các công cụ tập trung, có giới hạn và lỗi tường minh giúp kiểm thử quy trình dễ dàng hơn.
Kiểm thử riêng hành vi ứng dụng, thông điệp MCP thực tế và các biện pháp kiểm soát triển khai.

## Với thao tác ghi có kết quả không chắc chắn, hãy kiểm tra đích đến trước khi thử lại.

Tài liệu tham khảo bổ sung
Đặc tả
MCP

## Phiên bản hóa và khả năng tương thích

- [Công cụ, lược đồ, kết quả và lỗi `2026-07-28` HTTP truyền theo luồng][spec]
- [Yêu cầu nhiều lượt trao đổi][versioning]
- [Phần mở rộng Tasks][tools]
- [Các tính năng đã lỗi thời][http]
- [SDK Python][mrtr]
- [Cộng đồng nhà phát triển Microsoft Foundry](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Tiếp theo là gì][deprecated]
- [Trước đó:](https://github.com/modelcontextprotocol/python-sdk)
- [Triển khai thực tế](https://aka.ms/foundrydevs)

## Tùy chọn:

Thử lại an toàn và sidecar về độ tin cậy [đào sâu hơn về trường hợp ghi có kết quả không chắc chắn và quay lại bài học này.](../04-PracticalImplementation/README.md).
Tiếp theo: [Nghiên cứu tình huống][sidecar] Bài kiểm thử quy trình con chạy lệnh ứng dụng đã được ghi lại và phân tích kết quả.
Bài kiểm thử lỗi quy trình kiểm tra để bảo đảm rằng một lần tra cứu bắt buộc thất bại không bị biến thành
danh sách bài đọc một phần nhưng vẫn thành công. [Các nghiên cứu tình huống](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
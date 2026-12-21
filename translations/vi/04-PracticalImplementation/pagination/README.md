# Phân trang và tập kết quả lớn

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Trình độ:** Trung cấp. **Thời lượng ước tính:** 45–90 phút, chưa tính thời gian thiết lập
và tải xuống. Sử dụng CPython `3.13.17` và `mcp` SDK `2.3.0`.

Trước khi bắt đầu, hãy hoàn thành [phần triển khai thực hành](../README.md) hoặc
thoải mái chạy một ứng dụng khách và máy chủ Python qua đầu vào tiêu chuẩn/đầu ra
(`stdio`). Cursor là dấu trang do máy chủ cung cấp để chuyển đến trang tiếp theo; một
cursor không trong suốt là giá trị mà ứng dụng khách coi như dữ liệu không diễn giải.

Tìm hiểu cách trả về các trang có giới hạn, chuyển tiếp cursor không trong suốt, duy trì thứ tự ổn định
và từ chối cursor không hợp lệ. Bộ
[máy chủ](../../../../04-PracticalImplementation/pagination/server.py) và [ứng dụng khách](../../../../04-PracticalImplementation/pagination/client.py) có thể chạy được sử dụng SDK chính thức.

## Vì sao cần phân trang?

Việc trả về toàn bộ cơ sở dữ liệu hoặc thư mục có thể làm cạn bộ nhớ, trì hoãn phản hồi
hữu ích đầu tiên và vượt quá giới hạn ngữ cảnh hoặc ngân sách yêu cầu của ứng dụng khách. Tải và
xử lý từng trang có giới hạn.

MCP hỗ trợ phân trang bằng cursor trên `tools/list`, `resources/list`,
`prompts/list`, và `resources/templates/list`. Một trang chứa các mục và, khi
có trang tiếp theo, `nextCursor`. Ứng dụng khách gửi chính xác giá trị đó dưới dạng
`cursor` trong yêu cầu tiếp theo. Giá trị bị thiếu hoặc null `nextCursor` kết thúc quá trình duyệt.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Chạy ví dụ hoàn chỉnh

Từ thư mục này, dùng Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Ứng dụng khách tự khởi chạy tiến trình con và in tên của cả mười hai mục dưới dạng JSON.
Bộ kiểm thử bao gồm danh mục này, một bộ dữ liệu kiểm thử có cursor rỗng, bài thực hành về bộ nhớ đệm
và ví dụ Python thực hành.
Tìm `"items": ["Item 001", ... "Item 012"]` và
`"supported_versions"` chứa `2026-07-28`. JSON chính xác được in trên
một dòng. Để dừng sớm, nhấn Ctrl+C.

Nếu PowerShell chặn kích hoạt, hãy dùng trực tiếp trình thông dịch thay thế:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
sau đó `.\.venv\Scripts\python.exe client.py` và
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` sau khi
cài đặt. Nếu không nhập được mô-đun, hãy kiểm tra lệnh cài đặt đã chạy thành công
trong môi trường đang hoạt động hay chưa.

**Khắc phục sự cố trên Windows:** Việc khám phá có thể hết thời gian chờ ngay cả khi có
`PYTHONUNBUFFERED=1`. Nếu ứng dụng khách hoặc các bài kiểm thử hết thời gian chờ khi đợi
`server/discover`, hãy kiểm tra các phiên bản Python và `mcp` , ghi lại lỗi,
và đừng cho rằng danh mục đã được duyệt hết.

Danh mục công khai, bất biến và được cố ý giữ nhỏ: mười hai tài nguyên
được cung cấp theo từng trang gồm bốn mục. Danh mục này không minh họa hiệu năng cơ sở dữ liệu hay
ủy quyền. Cả hai điểm cuối đều là tiến trình stdio cục bộ, không phải dịch vụ từ xa.

## Tìm hiểu cách triển khai

### Các hàm callback của máy chủ

[server.py](../../../../04-PracticalImplementation/pagination/server.py) sử dụng `on_list_resources` callback
cấp thấp của SDK vì cần kiểm soát rõ ràng việc phân trang. Callback là hàm mà
SDK gọi khi có yêu cầu. Callback này nhận các
tham số phân trang và trả về một `ListResourcesResult`. SDK bổ sung thông tin chi tiết của máy chủ
và gợi ý bộ nhớ đệm: private có nghĩa là kết quả không dành cho bộ nhớ đệm dùng chung,
còn thời hạn bằng không có nghĩa là không nên tái sử dụng kết quả này như một kết quả mới.

Máy chủ chỉ nhận diện các dấu trang chính xác mà nó có thể cấp cho phiên bản
danh mục `v1`. Nó không chuyển đổi đầu vào tùy ý thành độ lệch danh sách mà không kiểm tra.
Cursor rỗng, sai định dạng, vượt phạm vi hoặc đã cũ sẽ trả về `-32602`
(`Invalid Params`), thay vì âm thầm bắt đầu lại từ trang đầu tiên. Máy chủ này
không bao giờ cấp `""`, vì vậy ở đây cursor rỗng đơn giản là cursor mà máy chủ không
cấp. Máy chủ khác có thể cấp `""` làm cursor thực; xem
[Phân biệt cursor rỗng với cursor bị lược bỏ](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` chỉ phân giải các URI có trong cùng danh mục; một
mục không xác định cũng trả về `-32602`.

Biểu diễn dạng chuỗi của các dấu trang này không phải là API dành cho ứng dụng khách. Ứng dụng khách
không được phân tích cú pháp, tăng giá trị hoặc tự tạo dấu trang.

### Duyệt bằng ứng dụng khách

[client.py](../../../../04-PracticalImplementation/pagination/client.py) chọn giao thức hiện tại và gửi
`server/discover` để hỏi máy chủ hỗ trợ những gì. SDK cũng có sẵn một kết quả khám phá
được điền sẵn khi chọn phiên bản. Chỉ riêng kết quả cục bộ đó
không chứng minh được máy chủ đã nhận yêu cầu, vì vậy ứng dụng khách kiểm tra và
sử dụng phản hồi thực tế.

Quá trình duyệt sau đó:

1. Yêu cầu trang đầu tiên mà không có cursor.
2. Xử lý các mục được trả về và đọc tài nguyên của chúng.
3. Chuyển tiếp `next_cursor` nguyên trạng.
4. Chỉ dừng khi không còn cursor tiếp theo. Phép kiểm tra là `cursor is None`, vì vậy
   cursor chuỗi rỗng vẫn tiếp tục quá trình duyệt.
5. Từ chối cursor lặp lại thay vì lặp vô hạn.

Trợ giúp `iter_pages(client)` trong [client.py](../../../../04-PracticalImplementation/pagination/client.py) thực hiện các bước 1,
3, 4 và 5, đồng thời lần lượt tạo ra từng trang.

Ví dụ nhỏ này tích lũy tên của mười hai mục để kết quả dễ đọc.
Với tập dữ liệu lớn, hãy xử lý hoặc tạo từng trang bên trong vòng lặp thay vì
giữ lại tất cả các mục. Đồng thời, giới hạn tổng số trang, thời gian đã trôi qua và số lần đọc
tài nguyên tiếp theo theo ngân sách của ứng dụng.

## Phân biệt cursor rỗng với cursor bị lược bỏ

Yêu cầu không có `cursor` sẽ lấy trang đầu tiên. Yêu cầu có
`cursor: ""` sẽ lấy trang mà máy chủ chỉ định bằng chuỗi rỗng.
Đây là các yêu cầu khác nhau, vì vậy hãy xử lý chúng khác nhau.

Đặc tả [phân trang](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
quy định:

- Ứng dụng khách **PHẢI** coi cursor là mã thông báo không trong suốt.
- Chuỗi rỗng là cursor hợp lệ, vì vậy **KHÔNG ĐƯỢC** coi đó là
  hết kết quả.
- Ứng dụng khách **NÊN** coi trường `nextCursor` bị thiếu là đã hết kết quả.
- Cursor không hợp lệ **NÊN** dẫn đến lỗi có mã `-32602`.
- Ứng dụng khách **KHÔNG ĐƯỢC** giả định kích thước trang cố định.

Đặc tả [bộ nhớ đệm](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
bổ sung rằng máy chủ **PHẢI** áp dụng cùng một `cacheScope` cho tất cả các trang phản hồi
của một yêu cầu danh sách nhất định.

Thực hành: trong Python, so sánh cursor với `None`. `if not cursor` và
`if cursor:` cả hai đều coi `""` là “không còn trang nào”, khiến quá trình duyệt dừng sớm
và âm thầm bỏ sót phần còn lại của danh sách. Trong TypeScript, hãy so sánh với
`undefined` thay vì kiểm tra tính đúng sai.

Các [bài kiểm thử phân trang](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) sử dụng một máy chủ
kiểm thử nhỏ có trang đầu tiên `nextCursor` là `""`. Các bài kiểm thử kiểm tra riêng
từng trường hợp:

| Kiểm thử | Yêu cầu | Điều được chứng minh |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Không có cursor | Máy chủ trả về trang đầu tiên và trường `nextCursor` của trang đó `""`cho biết còn kết quả tiếp theo. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Máy chủ trả về trang thứ hai, không phải trang đầu tiên. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Quá trình duyệt gửi yêu cầu không có cursor, sau đó `""`, rồi `page-3`, trả về đủ năm mục và mọi trang có cùng `ttlMs` và `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Trang đầu tiên được lưu trong bộ nhớ đệm, sau đó `cursor: ""` | Ứng dụng khách SDK chỉ lưu trang không có cursor. Yêu cầu `""` vẫn được gửi đến máy chủ. |

Để tự kiểm tra các bài kiểm thử, hãy đổi `if cursor is None` trong `iter_pages` thành
`if not cursor` rồi chạy chúng. Bài kiểm thử quá trình duyệt sẽ thất bại vì chỉ lấy
trang đầu tiên. Sau đó hãy hoàn tác thay đổi.

## Chọn chiến lược cursor

| Dữ liệu | Cách tiếp cận phù hợp | Hạn chế quan trọng |
| --- | --- | --- |
| Danh mục bất biến | Dấu trang chính xác có phiên bản | Từ chối phiên bản cũ |
| Bảng thay đổi | Khóa ổn định cùng khóa phân định thứ tự | Xác định cách xử lý khi chèn/và xóa |
| Báo cáo ảnh chụp tại một thời điểm cố định | ID ảnh chụp và khóa cuối cùng | Làm hết hạn các ảnh chụp được giữ lại |
| Truy vấn riêng tư | Trạng thái được bảo vệ và gắn với người gọi | Ủy quyền lại cho mỗi trang |

Khi các hàng có cùng giá trị sắp xếp, khóa phân định thứ tự là một giá trị duy nhất bổ sung,
chẳng hạn ID mục, giúp giữ thứ tự nhất quán cho chúng.

Không trong suốt không có nghĩa là được mã hóa hay không thể đoán. Cursor không phải là thông tin xác thực
hay quyền đọc một mục. Base64 biểu diễn dữ liệu dưới dạng văn bản và dễ dàng
được giải mã; đó không phải là mã hóa. Chỉ dùng Base64 không đảm bảo tính toàn vẹn hay
tính bảo mật. Với dữ liệu nhạy cảm, hãy ràng buộc mọi trạng thái cursor với người gọi đã được xác minh, truy vấn, thứ tự sắp xếp, phiên bản tập dữ liệu và thời hạn. Từ chối trạng thái bị sửa đổi hoặc
hết hạn, và tránh đưa bí mật vào cursor.
Với cơ sở dữ liệu, hãy áp dụng việc sắp xếp, lọc và giới hạn trang ngay tại nguồn dữ liệu.

Tải mọi hàng rồi mới cắt lấy một phần không giải quyết được áp lực bộ nhớ.
Đừng cho rằng thứ tự lặp qua một thư mục ổn định giữa các yêu cầu trang.
Xác thực hành vi

## Các

bài kiểm thử giao thức [sử dụng ứng dụng khách SDK thực tế](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) và tiến trình con. Chúng xác minh:
Cả ba trang đều có giới hạn, đúng thứ tự, đầy đủ và không chồng lặp.

- Trang cuối không có cursor tiếp nối.
- Yêu cầu lặp lại trang đầu tiên cho kết quả xác định.
- Cursor không hợp lệ và đã cũ gây lỗi thay vì trả về một trang có vẻ thành công.
- Có thể đọc các tài nguyên đã liệt kê; tài nguyên không xác định sẽ gây lỗi.
- Các kiểu kết quả hiện tại và trường bộ nhớ đệm đều có mặt.
- Các

bài kiểm thử phân trang [kiểm tra riêng biệt cursor](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) bị lược bỏ và cursor chuỗi rỗng, như đã mô tả trong
Phân biệt cursor rỗng với cursor bị lược bỏ
[Từ thư mục này, chạy cả hai tệp:](#tell-an-empty-cursor-from-an-omitted-one).
Với

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

thiết lập Inspector CLI [, chạy:](../README.md#inspector-cli-setup)Lệnh liệt kê của Inspector có thể tự động theo các cursor và hiển thị đủ cả

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

mười hai mục. Dùng các bài kiểm thử SDK để kiểm tra từng trang gồm bốn mục.
Tiếp tục tìm hiểu

## Hãy tự hỏi

**Vì sao ứng dụng khách phải chuyển tiếp:** nguyên trạng? Máy chủ `nextCursor` quy định ý nghĩa của dấu trang; việc tự tạo hoặc thay đổi nó có thể chọn
sai trang hoặc gây lỗi cursor không hợp lệ.
Bạn đã duyệt ba trang có giới hạn và hiểu rằng cursor không phải là quyền

ủy quyền. Quay lại phần
triển khai thực hành [, hoặc](../README.md)tiếp tục đến
các phương pháp hay nhất [và](../../08-BestPractices/README.md) nghiên cứu tình huống
[. Để tìm hiểu sâu hơn về quản lý ngữ cảnh,](../../09-CaseStudy/README.md)hãy xem bài học tùy chọn về
thiết kế ngữ cảnh [.](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
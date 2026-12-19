# Đầu vào người dùng qua nhiều lượt

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yêu cầu người dùng chọn kiểu ghi chú mà không giữ yêu cầu công cụ ban đầu ở trạng thái
đang mở. Máy chủ trả về `input_required`; máy khách nhận quyết định rồi
thử lại với ID yêu cầu mới. Công cụ chỉ xem trước văn bản: nó không gọi
mô hình, lưu tệp hay thực hiện hành động trong thế giới thực.

## Mục tiêu học tập

- Khai báo khả năng gợi ý biểu mẫu trong khả năng của máy khách ở mỗi yêu cầu.
- Nhận biết `input_required`, `inputRequests`, và các giá trị được bảo vệ `requestState`.
- Phản hồi nguyên trạng trạng thái bằng `inputResponses` và ID JSON-RPC mới.
- Xử lý chấp nhận, từ chối, hủy, câu trả lời sai định dạng và trạng thái hết hạn.
- Gắn một lần tiếp tục với bên gọi và các đối số mà không tuyên bố ngăn chặn phát lại
  hoặc coi đầu vào của người dùng là sự cho phép.
- Từ chối một `resultType` mà máy khách không nhận ra thay vì coi
  là hoàn tất.
- Thu thập bí mật bằng gợi ý chế độ URL: hiển thị đích chính xác, yêu cầu
  đồng ý, tuyệt đối không tải trước và thử lại yêu cầu ban đầu để lấy kết quả.

## Điều kiện tiên quyết

Hoàn thành [bài học về máy khách](../02-client/README.md) và
[các yêu cầu không trạng thái](../17-stateless-core/README.md). Chọn một phương án triển khai:

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Lời giải Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Các gói mô-đun 2.4.0; bộ điều hợp Node 2.1.2 | [Lời giải TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` và tích hợp ASP.NET Core 2.4.1 | [Lời giải# C](solution/dotnet/README.md) |

Không cần tài nguyên đám mây hay thông tin xác thực của mô hình. Đây là các phiên bản
được ghim cho mục tiêu của kho lưu trữ, không phải phiên bản sớm nhất có hỗ trợ; xem
[bảng mức hỗ trợ tối thiểu](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java chỉ có máy khách chế độ URL; xem
[bài tập tương đương (Java)](#parity-exercise-java). Rust chưa được triển khai ở đây;
việc thiếu Rust không chứng minh SDK bị giới hạn tính năng.

## Chạy và quan sát quá trình trao đổi

Làm theo README của ngôn ngữ bạn dùng. Theo mặc định, máy khách khởi chạy một máy chủ STDIO thực.
Để dùng HTTP, khởi chạy máy chủ bằng `--http`, rồi truyền
`--url http://127.0.0.1:8018/mcp` cho máy khách.

| Giai đoạn | Hành vi thực tế |
| --- | --- |
| Trước khi nhập liệu | Máy khách gọi `preview_note` với `topic: "MCP"` và siêu dữ liệu khả năng gợi ý biểu mẫu. |
| Cần đầu vào | Máy chủ hoàn tất yêu cầu đó bằng `resultType: "input_required"`, một `style` yêu cầu đầu vào có phương thức là `elicitation/create`, cùng trạng thái tiếp tục được bảo vệ. |
| Quyết định của người dùng | Máy khách hỏi `brief`, `detailed`, `decline`, hoặc `cancel`. Đầu vào không nhận diện được không phải là chấp thuận. Máy chủ không đẩy yêu cầu nào đến máy khách. |
| Thử lại | Máy khách gọi cùng công cụ với các đối số giống hệt, ID JSON-RPC mới, chính xác `requestState`, và `inputResponses.style`. Mọi siêu dữ liệu bắt buộc đều được gửi lại. |
| Hoàn tất | Máy chủ xác thực trạng thái và câu trả lời, rồi trả về `resultType: "complete"`. Chấp nhận `brief` tạo ra `brief note about MCP`; từ chối/hoặc hủy sẽ tạo kết quả lỗi, không có ghi chú. |

Python và TypeScript thể hiện rõ hai lần gọi. C# dùng trình xử lý gợi ý
của SDK và tự động thử lại; các kiểm thử trên giao thức xác minh ID mới,
trạng thái nguyên vẹn, đối số và phản hồi đầu vào thay vì mặc định chúng đúng.

Yêu cầu đầu vào biểu mẫu mà không có khả năng đó sẽ trả về `-32021`. Python và C#
kiểm tra rõ điều này ở mỗi lần gọi công cụ. Trình trợ giúp gợi ý của TypeScript kiểm tra
khi trả về một yêu cầu đầu vào, kể cả khi hỏi lại do thiếu câu trả lời. Nó không yêu cầu gợi ý để trả về bản xem trước đã hoàn tất. Cả ba máy khách SDK đều tiếp tục khai báo khả năng biểu mẫu khi thử lại.
Cả ba
máy khách SDK đều tiếp tục khai báo khả năng biểu mẫu khi thử lại.

### Kiểm tra `resultType` trước khi hành động

Giao thức [cơ bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
đặt ra ba quy tắc cho kết quả:

- Một kết quả **PHẢI** bao gồm `resultType`. Máy chủ dùng phiên bản sửa đổi 2026-07-28
  mà thiếu trường này đã gửi một kết quả không hợp lệ.
- Một `resultType` giá trị mà máy khách không nhận ra **PHẢI** được xem là
  không hợp lệ. Tập giá trị được hỗ trợ gồm các giá trị cốt lõi, `complete` và
  `input_required`, cùng các giá trị từ phần mở rộng được khai báo qua
  khả năng. Máy khách này không khai báo khả năng nào.
- Máy khách **PHẢI** coi trường `resultType` không có `complete` chỉ áp dụng
  để tương thích ngược với máy chủ dùng các phiên bản giao thức cũ hơn, vốn
  không gửi trường này.

SDK Python từ chối kết quả công cụ không có `resultType` trên kết nối
2026-07-28, nhưng chấp nhận chuỗi không xác định như `"mystery"`. Máy khách Python
khắc phục thiếu sót đó bằng một bước `known()` kiểm tra nhỏ để phát sinh lỗi
thay vì in kết quả. `test_result_type.py` xác minh cả hai trường hợp với
máy chủ thực.

## Bảo vệ trạng thái tiếp tục

> [!WARNING]
> Chế độ HTTP dùng các danh tính dùng cho mục đích giảng dạy `Bearer local-alice` công khai
> `Bearer local-bob`và
> . Đây không phải xác thực dùng trong sản phẩm: người dùng cục bộ khác có thể mạo danh một trong hai. Bộ lắng nghe chỉ gắn với loopback, giới hạn Host
> và từ chối các tiêu đề Origin từ trình duyệt. Đừng để lộ hoặc tạo đường hầm tới chúng.

Máy chủ xác định danh tính tại ranh giới cục bộ này, không bao giờ từ `clientInfo`
hay đối số công cụ. STDIO dùng ranh giới tiến trình và `local-process`.
Các triển khai dùng trong sản phẩm cần thông tin xác thực được xác thực độc lập và
cơ chế phân quyền cho từng lần gọi.

| Triển khai | Bảo vệ trạng thái |
| --- | --- |
| Python | `RequestStateSecurity` bằng khóa ngẫu nhiên chỉ tồn tại trong tiến trình, thời hạn hết hạn, ràng buộc yêu cầu của SDK và hàm gọi lại để ràng buộc bên gọi. |
| TypeScript | `createRequestStateCodec` bằng khóa ngẫu nhiên và thời hạn hết hạn; phương thức ký/ràng buộc bên gọi cùng các giá trị chủ đề của công cụ được bảo vệ/và kiểm tra khi thử lại. Mã thông báo được ký, **không được mã hóa**. |
| C# | Bảo vệ dữ liệu ASP.NET Core tạm thời, có giới hạn thời gian; bên gọi, phương thức, công cụ và chủ đề được bảo vệ sẽ được kiểm tra khi thử lại. Không khóa nào được ghi vào hồ sơ người dùng. |

Trạng thái hết hạn sau mười phút. Các kiểm thử đặt `SAMPLE_STATE_TTL_SECONDS=1` thành
để kiểm tra việc hết hạn mà không cần chờ lâu. Tất cả cách triển khai đều mất khóa khi
khởi động lại. Một triển khai thực tế trên nhiều phiên bản cần khóa được chia sẻ an toàn và
ranh giới danh tính nhất quán.

Giữ mã thông báo ở dạng không thể đọc đối với máy khách và đừng đưa bí mật vào chúng. Tính toàn vẹn và
thời hạn hết hạn không khiến mã thông báo chỉ dùng được một lần. Kiểm thử cố ý phát lại một lần
tiếp tục hợp lệ và nhận lại cùng bản xem trước vô hại. Một công cụ có tác dụng thay đổi dữ liệu sẽ
cần tính lũy đẳng bền vững, ràng buộc bên gọi hoặc tiêu thụ nonce theo giao dịch.
Xác thực đầu vào và sự đồng ý của người dùng không thay thế cho việc phân quyền.

## Xác minh hành vi

Mỗi ngôn ngữ chạy cùng năm kiểm thử với máy chủ SDK thực. Các kiểm thử bao phủ
cả hai phương thức truyền tải, máy khách SDK thực, khả năng được khai báo, chấp nhận/từ chối/
hủy, kiểu không hợp lệ, câu trả lời còn thiếu, giả mạo, thay đổi bên gọi/và chủ đề,
hết hạn và phát lại an toàn. Bộ ghi HTTP chuyển tiếp kiểm tra ID thử lại mới của máy khách SDK và việc phản hồi trạng thái chính xác. Các kiểm thử chỉ cung cấp câu trả lời xác định
cho máy khách được khởi chạy trong kiểm thử; máy khách thông thường sẽ chờ người dùng lựa chọn.
Máy khách thông thường sẽ chờ lựa chọn của người dùng.

Dùng Inspector 2.18.0 ở chế độ hiện đại để khám phá từng máy chủ và liệt kê `preview_note`.
Lần kiểm tra Inspector 2.17.0 được ghi nhận chỉ bao gồm **khám phá công cụ**, chứ không phải hoàn tất tương tác MRTR; hãy dùng máy khách SDK hoặc các kiểm thử để thực hiện toàn bộ trao đổi đầu vào.
Hãy dùng máy khách SDK hoặc các kiểm thử để thực hiện toàn bộ trao đổi đầu vào.

Các kiểm thử HTTP chỉ bắt đầu sau khi máy chủ phản hồi một `server/discover`
yêu cầu thực. Trình trợ giúp dùng chung `readiness.py` thử lại với thời gian chờ tăng dần trong tối đa 20
giây rồi thất bại kèm lỗi gần nhất, nên máy chạy chậm không gây ra lỗi
giả. Máy chủ cũng bắt đầu lắng nghe trước khi in URL.

## Hỏi trong trình duyệt mà không để lộ thông tin xác thực

Biểu mẫu giống như trả lời thành tiếng câu hỏi của nhân viên lễ tân: nhân viên
nghe được câu trả lời rồi chuyển tiếp. Chế độ URL giống như nhân viên lễ tân chỉ
cho bạn một buồng kín riêng của ngân hàng. Bạn nhập mã PIN trong
buồng, và nhân viên lễ tân không bao giờ nghe thấy. Khi bạn quay lại, nhân viên
lễ tân hỏi ngân hàng lần nữa, và ngân hàng cho biết bạn đã hoàn tất hay chưa.

Trong bài thực hành này, nhân viên lễ tân là máy khách MCP, buồng kín là một trang nhỏ do
máy chủ lưu trữ tại `127.0.0.1`, còn việc hỏi lại là thử lại lần gọi công cụ
ban đầu. Công cụ `demo_forecast` cần một khóa API giả trước khi trả về dự báo
giả. Khóa không bao giờ đến máy khách, nhật ký của nó hay mô hình.
Phần này chỉ được triển khai bằng Python.

### Chọn chế độ biểu mẫu hoặc chế độ URL

| | Chế độ biểu mẫu (`preview_note`) | Chế độ URL (`demo_forecast`) |
| --- | --- | --- |
| Máy chủ gửi | `mode: "form"`, `message`, và `requestedSchema` | `mode: "url"`, `message`, và `url`; không có trường nào |
| Người dùng trả lời | Trong giao diện riêng của máy khách | Trên trang của máy chủ, trong trình duyệt |
| Máy khách gửi lại | `accept` cùng với `content`, `decline`, hoặc `cancel` | `accept` (chỉ sự đồng ý), `decline`, hoặc `cancel`; không có nội dung |
| Ai thấy câu trả lời | Máy khách, rồi đến máy chủ | Chỉ máy chủ |
| Dùng cho | Các lựa chọn không nhạy cảm, chẳng hạn kiểu ghi chú | Mật khẩu, khóa API, mã truy cập, thông tin thanh toán |
| Máy khách chọn tham gia | `elicitation.form` (một đối tượng `elicitation` rỗng cũng có nghĩa là biểu mẫu) | `elicitation.url` |

> [!IMPORTANT]
> Máy chủ **KHÔNG ĐƯỢC** dùng chế độ biểu mẫu để yêu cầu mật khẩu, khóa API, mã truy cập
> hoặc thông tin thanh toán, và **PHẢI** dùng chế độ URL cho các thông tin đó
> ([Gợi ý: mô hình tương tác với người dùng](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Không bao giờ thêm trường mật khẩu vào biểu mẫu, kể cả bản trình diễn.

### Theo dõi quá trình trao đổi

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Chọn tham gia.** Máy khách khai báo
   `{"elicitation": {"form": {}, "url": {}}}` trong khả năng của mỗi yêu cầu
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Máy chủ **KHÔNG ĐƯỢC**
   gửi chế độ mà máy khách không hỗ trợ
   ([khả năng](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Nếu không có `url`, máy chủ trả về lỗi `-32021` với
   `data.requiredCapabilities` và không tạo liên kết. Không có phương án dự phòng bằng biểu mẫu,
   vì bí mật không thể dùng chế độ biểu mẫu. SDK Python khai báo cả hai chế độ
   bất cứ khi nào bạn truyền vào bất kỳ `elicitation_callback`nào, nên `url_client.py` hủy
   các yêu cầu biểu mẫu mà nó không hiển thị.
2. **Tương quan một cách kín đáo.** Liên kết kết thúc bằng một ID ngẫu nhiên dài 32 ký tự. Nó không chứa
   tên người dùng, thành phố hay khóa. Máy chủ lưu bên sở hữu và thời hạn hết hạn trong bộ nhớ
   riêng, đồng thời đặt cùng ID đó vào `requestState`, nội dung này `MCPServer` được niêm phong để
   máy khách không thể đọc hay thay đổi.
3. **Yêu cầu đồng ý.** Máy khách hiển thị máy chủ nào đang yêu cầu, lý do,
   URL đầy đủ và máy chủ được làm nổi bật, kèm cảnh báo về Punycode, văn bản
   trước `@`, và các trang không dùng HTTPS. Chỉ `open` mới mở trình duyệt; mọi
   câu trả lời khác đều là hủy. Máy khách không bao giờ truy cập URL hay siêu dữ liệu của URL.
4. **Hoàn tất ngoài luồng.** Trang chỉ chấp nhận khóa từ chính người
   đã bắt đầu yêu cầu, chỉ từ chính origin của trang và chỉ một lần.
5. **Thử lại để lấy kết quả.** `accept` có nghĩa là “Tôi đã đồng ý”, không phải “Tôi đã hoàn tất”.
   Máy khách thử lại `tools/call` yêu cầu ban đầu bằng ID JSON-RPC mới,
   các đối số giống hệt, chính xác `requestState`, và `inputResponses.connect`.
   Máy chủ kiểm tra kho dữ liệu riêng. Nếu trang chưa hoàn tất, máy chủ
   trả về một `input_required` khác với cùng liên kết, và máy khách không
   yêu cầu đồng ý lần nữa
   ([yêu cầu chế độ URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Phiên bản sửa đổi 2026-07-28 đã loại bỏ `notifications/elicitation/complete` và trường
`elicitationId` . Máy khách biết kết quả bằng cách thử lại
yêu cầu ban đầu; máy chủ cần tương quan các lần thử lại sẽ đặt mã định danh riêng
`requestState` ([mục 11 trong nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Đừng chờ thông báo hoàn tất.

### Chạy bài thực hành chế độ URL

Trong `solution/python`, với môi trường từ
[giải pháp Python](solution/python/README.md) đang hoạt động:

```powershell
python -W error url_client.py
```

Nhập `open`. Trình duyệt mặc định sẽ mở trang. Đăng nhập với tên `local-process`,
nhập một khóa tự tạo, chẳng hạn `demo-key-12345` (8–64 chữ cái, chữ số, dấu gạch nối hoặc
dấu gạch dưới), rồi chọn **Kết nối**. Quay lại terminal và nhấn Enter.
Cổng và ID liên kết sẽ khác nhau mỗi lần chạy:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Nếu nhấn Enter trước khi hoàn tất, bạn sẽ thấy một
`input_required` dòng và `The server says the browser step isn't finished yet.`
Chạy lại rồi nhập `decline` để thấy kết quả không thành công rõ ràng:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Dùng `--no-browser` để in URL thay vì mở trình duyệt. Với HTTP,
chạy `python -W error url_server.py --http` trong một terminal và
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` trong terminal khác.
Máy khách gửi `Bearer local-alice`, vì vậy hãy đăng nhập vào trang với tên `local-alice`.
Các lần đăng nhập dùng để hướng dẫn này là công khai; trang thật sẽ có cách đăng nhập riêng, chẳng hạn
một phiên OpenID Connect.

### Cách bài thực hành đáp ứng các quy tắc bảo mật

Tất cả quy tắc đều xuất phát từ
[trang thu thập yêu cầu](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
trừ khi có ghi chú khác.

| Quy tắc | Mức độ | Trong bài thực hành này |
| --- | --- | --- |
| Cho biết máy chủ nào đang yêu cầu thông tin | Máy khách **PHẢI** | Lời nhắc nêu tên máy chủ và phương thức truyền tải. |
| Đưa ra tùy chọn từ chối và hủy rõ ràng | Máy khách **PHẢI** | `decline` và `cancel` tại lời nhắc; `cancel` trong lúc chờ. |
| Không tìm nạp trước URL hoặc siêu dữ liệu của URL | Máy khách **KHÔNG ĐƯỢC** | Máy khách không bao giờ kết nối đến trang; các bài kiểm thử tính mọi yêu cầu đến trang. |
| Không mở URL nếu chưa có sự đồng ý rõ ràng | Máy khách **KHÔNG ĐƯỢC** | Chỉ `open` mới khởi chạy trình duyệt. |
| Hiển thị URL đầy đủ trước khi được đồng ý | Máy khách **PHẢI** | `Full URL:` dòng, trong đó các ký tự không phải ASCII được mã hóa. |
| Làm nổi bật tên miền; cảnh báo về Punycode | Máy khách **NÊN** | `Destination: >>> host <<<` và cảnh báo. |
| Mở URL để máy khách và mô hình không thể thấy nội dung hoặc dữ liệu nhập | Máy khách **PHẢI** | Trình duyệt hệ thống sẽ mở URL; máy khách không bao giờ đọc trang. |
| Không đưa dữ liệu người dùng cuối hoặc quyền truy cập đã xác thực trước vào URL | Máy chủ **KHÔNG ĐƯỢC** | Liên kết chỉ chứa ID ngẫu nhiên; trang vẫn yêu cầu đăng nhập. |
| Người hoàn tất bước này phải là người đã bắt đầu bước đó | Máy chủ **PHẢI** | Thông tin đăng nhập trên trang phải khớp với người gọi đã tạo liên kết. |
| Gắn yêu cầu thu thập thông tin với danh tính máy khách và người dùng | Máy chủ **PHẢI** | Liên kết và `requestState` được niêm phong được gắn với người gọi. |
| Thông tin xác thực không đi qua máy khách; máy chủ không gửi chúng cho máy khách | **PHẢI** ([phần về luồng OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Kết quả công cụ chỉ cho biết khóa vẫn nằm trên máy chủ. |
| Xử lý việc từ chối và hủy | Máy chủ **PHẢI** | Máy chủ loại bỏ liên kết và trả về kết quả lỗi. |
| Dùng HTTPS ngoài môi trường phát triển | Máy chủ **NÊN** | HTTP trên loopback chỉ dành cho bài thực hành này. |

Các lựa chọn này nhằm mục đích thực hành, không phải quy tắc của giao thức: mỗi liên kết chỉ dùng được một lần và
hết hạn cùng trạng thái yêu cầu sau mười phút; trang kiểm tra `Host`
và `Origin` và gửi `no-store` cùng Chính sách bảo mật nội dung nghiêm ngặt.
Chế độ URL kết nối đến dịch vụ bên thứ ba; đây không phải là đăng nhập vào máy chủ MCP.
Máy chủ **KHÔNG ĐƯỢC** dựa vào chế độ URL để tự xác thực người dùng.

### Xác minh chế độ URL

Trong `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Mong đợi `Ran 27 tests` và `OK`. Các bài kiểm thử trả lời thay cho người dùng thông qua các callback được chèn vào
và đóng vai trò trình duyệt bằng máy khách HTTP cục bộ, nên không có trình duyệt thật nào
được mở.

| Điều đã được chứng minh | Các bài kiểm thử trong `test_url_mode.py` trừ khi có ghi chú khác |
| --- | --- |
| Chủ động bật cục bộ | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Đích đến chính xác và sự đồng ý | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Không tìm nạp trước | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Tương quan ẩn danh | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Bí mật không đi qua máy khách | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Thử lại để nhận kết quả; không `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Biểu mẫu hay URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Từ chối cho kết quả không thành công rõ ràng | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Cùng một người dùng bắt đầu và hoàn tất | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Không xác định `resultType` không hợp lệ | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Bài tập đảm bảo tính tương đương (Java)

Chuyển máy khách chế độ URL sang API hiện đại của Java SDK
(`io.modelcontextprotocol.modern`). Có lời giải mẫu trong
[máy khách chế độ URL bằng Java](solution/java/README.md). Đây chỉ là máy khách; nó giao tiếp
với Python `url_server.py`.

1. Khai báo `elicitation.url` trong khả năng của máy khách ở mỗi yêu cầu.
2. Khi một công cụ trả về `input_required` kèm yêu cầu chế độ URL, hãy in
   tên máy chủ, URL đầy đủ và máy chủ lưu trữ, rồi đọc `open`, `decline`, hoặc
   `cancel`.
3. Chỉ mở URL sau khi `open`, bằng cách `java.awt.Desktop.browse` hoặc bằng cách
   in URL. Không gửi bất kỳ yêu cầu HTTP nào đến URL đó từ máy khách.
4. Thử lại yêu cầu ban đầu `tools/call` với ID yêu cầu mới, cùng
   các đối số, chính xác là `requestState`, và `inputResponses.connect`.
5. Từ chối mọi `resultType` không thuộc `complete` hoặc `input_required`.
6. Trỏ nó đến `url_server.py --http` và kiểm tra để đảm bảo nó in ra cùng các dòng
   `complete:` và `error: decline:` như máy khách Python.

Lời giải mẫu có 4 bài kiểm thử JUnit, và `parity_check.py` chạy 6 kịch bản
đối chiếu từng dòng bản ghi giữa Java và Python. Vẫn còn một thiếu sót:
Java SDK 2.2.0 chấp nhận kết quả không có `resultType` như thể là `complete`, ngay cả từ máy chủ
2026-07-28; một bài kiểm thử đảm bảo tính tương đương ghi nhận điều đó. Việc mở trình duyệt thật
**CHƯA ĐƯỢC XÁC MINH**; các bước kiểm tra tự động sử dụng `--no-browser`.

## Nội dung được thay thế

Elicitation sử dụng mẫu hiện hành
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Nó không biến các payload Sampling hoặc Roots đã lỗi thời thành API được khuyến nghị.
Để tạo nội dung cho mô hình, hãy dùng các
[máy khách nhà cung cấp trực tiếp](../03-llm-client/README.md) hoặc
[gọi trực tiếp một mô hình (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Để cung cấp ngữ cảnh, hãy dùng [các đối số tài liệu nằm trong danh sách cho phép](../17-stateless-core/README.md).
Xem [nơi bài học 3.14 đã chuyển](../14-sampling/README.md) và
[registry đã lỗi thời](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Nguồn gốc

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  và `src/mcp/server/mcpserver/tools/base.py`;
  [hướng dẫn MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  và `packages/server/src/server/requestStateCodec.ts`
  ([nguồn](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  và `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([nguồn](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Chế độ URL sử dụng các kiểu `mcp==2.3.0` được cài đặt `ElicitRequestURLParams` và
  `InputRequiredResult` (`mcp_types/_types.py`). Khả năng của máy khách được lấy
  từ `ClientSession` (`mcp/client/session.py`), khai báo cả chế độ biểu mẫu lẫn chế độ URL khi
  được thiết lập. `elicitation_callback` được đặt.
- Đặc tả: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [các yêu cầu nhiều vòng trao đổi (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` quy tắc](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  và [nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Các lần chạy đã ghi lại và những hạn chế được nêu trong [báo cáo di chuyển](../../working/mcp-2026-07-28-migration.md).
Quay lại [lộ trình học tập của mô-đun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
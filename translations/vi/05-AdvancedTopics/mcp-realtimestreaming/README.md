# Xử lý dữ liệu thời gian thực qua MCP

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Các ví dụ có thể chạy dùng Python **3.13.17** và `mcp` **2.3.0** từ
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống
và cấp phát tài nguyên đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Broker là một dịch vụ nhận và phân phối sự kiện giữa các ứng dụng.
Đăng ký Pulsar xác định cách các consumer chia sẻ và xác nhận thông điệp.
Server-sent events (SSE) là cách để máy chủ gửi sự kiện qua HTTP.

## Mục tiêu học tập

- Phân biệt luồng dữ liệu của broker với luồng phản hồi MCP.
- Xử lý một lô sự kiện có giới hạn với tiến độ theo từng yêu cầu.
- Áp dụng các chính sách kiểm soát luồng, hủy, thứ tự và phát lại.
- Chọn giữa một handle tác vụ, một đăng ký và tiến độ yêu cầu, đồng thời
  khôi phục sau sự cố của từng loại.
- Thiết kế tích hợp Kafka/Pulsar đằng sau một điểm cuối MCP có khả năng tương tác.

## Chạy ví dụ

Bắt đầu với `stream_observations` trong
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Tệp này xử lý 1–10
quan sát tổng hợp, báo cáo tiến độ sau mỗi quan sát và trả về kết quả
có cấu trúc cuối cùng. Các giá trị tổng hợp là dữ liệu mẫu tường minh, không phải
phương án dự phòng khi broker gặp sự cố trong môi trường production.

Từ `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Bài kiểm thử gọi thông qua SDK chính thức, xác minh thứ tự quan sát và ba
lần cập nhật tiến độ, đồng thời kiểm tra kết quả cuối cùng `resultType: "complete"`.
Trong đầu ra của client, hãy tìm kết quả chứa ba quan sát với các giá trị
sequence `0`, `1`và `2`. Nếu lệnh import Python thất bại, hãy kích hoạt
môi trường từ [phần thiết lập mô-đun](../README.md#run-and-validate).
Bộ điều hợp [hàng đợi](../../../../05-AdvancedTopics/samples/queue_transport.py) minh họa các hàng đợi giới hạn
mỗi hàng đợi một thông điệp và việc dọn dẹp truyền tải một cách xác định.

## Ba loại luồng khác nhau

| Luồng | Mục đích | Thời gian tồn tại |
| --- | --- | --- |
| Chủ đề broker | Sự kiện bền vững và điểm kiểm tra | Độc lập với MCP |
| Phản hồi công cụ/tiến độ | Báo cáo công việc cho một thao tác | Yêu cầu đó |
| `subscriptions/listen` | Thông báo thay đổi khi được chọn | Một luồng POST |

Đừng gửi dữ liệu đo từ xa tùy ý dưới dạng thông báo thay đổi tài nguyên MCP hoặc giữ
một yêu cầu công cụ mở vô thời hạn như một đăng ký broker chung. Hãy cung cấp các truy vấn
có giới hạn, ảnh chụp trạng thái hoặc handle con trỏ do máy chủ tạo phù hợp với
ứng dụng. Handle phải hết hạn, có thể thu hồi và được cấp quyền mỗi lần sử dụng.

MCP không có quá trình khởi tạo trên toàn kết nối hay phiên giao thức. Một
luồng phản hồi bị ngắt sẽ làm mất yêu cầu đang xử lý; Streamable HTTP hiện tại không
tiếp tục qua ID sự kiện SSE hoặc `Last-Event-ID`. Con trỏ ở cấp ứng dụng có thể
hỗ trợ phát lại có chủ đích, nhưng đó không phải là khả năng tiếp tục truyền tải.

## Hỏi lại sau, báo cho tôi khi có thay đổi, hoặc cho tôi biết tiến độ

Khi client không thể chỉ chờ phản hồi, nó đang đặt một trong ba
câu hỏi. MCP 2026-07-28 trả lời mỗi câu bằng một cơ chế khác nhau, và mỗi cơ chế
gặp sự cố theo cách khác nhau. Hãy chọn dựa trên câu hỏi bạn đang đặt ra, không phải từ
“streaming”:

| Mẫu | Cơ chế MCP | Luồng được dùng | Ai bắt đầu | Điều gì xảy ra khi có sự cố | Client làm gì tiếp theo | Bài thực hành |
| --- | --- | --- | --- | --- | --- | --- |
| **Hỏi lại sau** | Phần mở rộng Tasks, `io.modelcontextprotocol/tasks`. Đây là phần mở rộng Beta mà bạn chủ động chọn dùng, không phải giao thức cốt lõi. Một lệnh gọi trả về handle tác vụ; sau đó bạn dùng `tasks/get`, `tasks/update`, và `tasks/cancel`. | Không có luồng nào được giữ mở. Mỗi lần thăm dò là một yêu cầu ngắn với phản hồi riêng. | Client khai báo phần mở rộng. Máy chủ quyết định có trả về handle hay không cho từng yêu cầu. | Một lệnh gọi khác của `tasks/get` nhận được `-32602`. Một `tasks/cancel` được xác nhận khi tác vụ vẫn còn `working`. | Lưu ID tác vụ trong bộ nhớ lưu trữ bền vững và thăm dò tại `pollIntervalMs` cho đến khi tác vụ đạt trạng thái kết thúc. | [Bài thực hành Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Báo cho tôi khi danh mục thay đổi** | Cốt lõi `subscriptions/listen`, với các bộ lọc như `toolsListChanged` hoặc `resourceSubscriptions`, một xác nhận và các thông báo được gắn thẻ bằng ID đăng ký. | Luồng phản hồi tồn tại lâu của chính yêu cầu lắng nghe. | Client, bằng cách nêu tên các loại thông báo mà nó muốn nhận. | Luồng kết thúc mà không có `subscriptions/listen` kết quả. Thay đổi xảy ra khi luồng bị ngắt sẽ không được phát lại. | Lắng nghe lại bằng ID yêu cầu mới, chờ xác nhận mới rồi đọc lại những gì bạn phụ thuộc vào. | [Bài thực hành đăng ký](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Cho tôi biết tiến độ của yêu cầu này** | Cốt lõi `notifications/progress`, khớp với `progressToken` mà yêu cầu đã gửi trong `_meta`. | Luồng phản hồi của chính yêu cầu đó. | Client, bằng cách gửi một `progressToken`. Máy chủ quyết định có báo cáo hay không. | Phản hồi bị mất sau khi tiến độ đạt 2 trên 2. Không có gì tiếp tục luồng hoặc gửi lại phản hồi. | Đọc lại để biết kết quả, hoặc gửi yêu cầu mới với ID yêu cầu mới. Khi ghi dữ liệu, hãy gửi kèm khóa thao tác. | [Bài thực hành đăng ký, luồng lệnh gọi](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Bạn có thể kết hợp chúng. Bài thực hành đăng ký giữ một luồng lắng nghe mở
trong khi gọi một công cụ báo cáo tiến độ; client phân biệt hai luồng
dựa trên `subscriptionId` và `progressToken`.

### Ghi lại và kiểm tra các bản dấu vết

Mỗi bản dấu vết sự cố dưới đây đến từ một lần chạy thực tế mã máy chủ của chính các bài thực hành,
không phải ví dụ được viết thủ công. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) chạy
từng tình huống trong một tiến trình Python riêng, ghi lại mọi thông điệp và đưa vào
một sự cố. Từ `05-AdvancedTopics/mcp-realtimestreaming/traces`, hãy chạy:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` chạy lại cả hai bài thực hành và so sánh một bản ghi mới với các dữ liệu mẫu
. Lệnh này in ra `Checked 3 fixtures: a fresh capture of each lab matches.`
Chạy tập lệnh mà không có `--check` để ghi lại dữ liệu mẫu sau khi bài thực hành thay đổi.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) chỉ đọc các dữ liệu mẫu đã lưu nên
không cần mạng. Lệnh kết thúc bằng `Ran 19 tests` và `OK`, mỗi bài kiểm thử được
đặt tên theo khẳng định mà nó kiểm tra, chẳng hạn
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Mỗi đoạn trích được rút gọn thành một dòng cho mỗi thông điệp:

- `->` là từ client đến máy chủ, `<-` là từ máy chủ đến client và `XX` là thông điệp từ máy chủ
  mà bộ chuyển tiếp kiểm thử đã loại bỏ.
- `#` các dòng cho thấy ứng dụng client nhìn thấy gì hoặc bước mà bài thực hành đã thực hiện.
- Các đoạn trích lược bỏ `jsonrpc`, phiên bản giao thức theo từng yêu cầu, `_meta` (thông tin client
  và các khả năng), gợi ý bộ nhớ đệm, TTL, dấu thời gian tác vụ,
  `isError: false`, nội dung `type`, và `uri` cùng `mimeType` trong
  kết quả đọc tài nguyên. Chúng cũng lược bỏ các trao đổi `server/discover` và `tools/list`
  . Chúng giữ lại `progressToken` và ID đăng ký. Các dữ liệu mẫu
  chứa mọi thông điệp, còn `test_readme_excerpts_come_from_the_fixtures`
  kiểm tra từng dòng đoạn trích đối chiếu với chúng.

### Bản dấu vết sự cố: hỏi lại sau

Nguồn: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
được ghi lại từ [bài thực hành Tasks bằng Python](../mcp-tasks/solution/python/README.md)
qua Streamable HTTP trong bộ nhớ. Mỗi cặp `->` và `<-` là một POST cùng với phản hồi
HTTP của nó. Alice và Bob là hai client riêng biệt, mỗi client có bearer token
riêng, vì vậy mỗi client bắt đầu ở ID yêu cầu 1 với `server/discover`. `<taskId>`
thay thế ID tác vụ ngẫu nhiên; dữ liệu mẫu không bao giờ ghi lại `Authorization`
header.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Điều bản ghi cho thấy:** handle tác vụ không phải thông tin xác thực, và xác nhận hủy
không có nghĩa là công việc đã kết thúc. Yêu cầu của Bob bị từ chối, còn tác vụ của Alice
vẫn ở trạng thái `working` cho đến khi một lần thăm dò sau đó cho thấy `cancelled`.

Trong một phản hồi `tasks/get` , `resultType: "complete"` mô tả chính phản hồi đó,
còn `status` mô tả tác vụ. Các quy tắc này đến từ
[đặc tả Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Hủy tác vụ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “Khi thành công, máy chủ **PHẢI** xác nhận yêu cầu bằng một
  rỗng.” Trạng thái có thể quan sát của tác vụ "**CÓ THỂ** vẫn là `working` (hoặc một trạng thái
  khác chưa kết thúc) sau khi xác nhận.” “Việc hủy là
  **mang tính hợp tác**: Yêu cầu báo hiệu ý định, còn máy chủ quyết định có
  và khi nào thực hiện hay không.”
- [Các cân nhắc về bảo mật](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “Máy chủ **PHẢI** thực hiện kiểm tra xác thực và phân quyền cho từng yêu cầu
  liên quan đến tác vụ để đảm bảo client có quyền truy cập vào
  tác vụ.”
- [Thăm dò tác vụ](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “Client **NÊN** lưu ID tác vụ vào bộ nhớ lưu trữ bền vững để việc thăm dò có thể
  tiếp tục sau sự cố hoặc khởi động lại.”

Với một “ `taskId`” không hợp lệ hoặc không tồn tại, phần
[lỗi giao thức](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
của đặc tả nêu rằng “Máy chủ **PHẢI** trả về lỗi này cho `tasks/get`”, tức là `-32602`. Phần
đặc tả không định nghĩa lỗi cho tác vụ của một người gọi khác. Trả về cùng
`-32602` lỗi đó là
[thực hành](../mcp-tasks/README.md#practice-in-this-lab)của bài thực hành, để người gọi không thể
biết được liệu tác vụ của người khác có tồn tại hay không. Đặc tả cũng cho phép client ngừng
thăm dò sau khi gọi `tasks/cancel`. Nếu kết quả quan trọng với bạn, hãy tiếp tục
thăm dò: công việc vẫn có thể hoàn tất dưới dạng `completed`.

### Bản dấu vết sự cố: báo cho tôi khi danh mục thay đổi

Nguồn:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
được ghi lại từ [bài thực hành đăng ký](../../03-GettingStarted/19-subscriptions/README.md)
qua các luồng trong bộ nhớ của SDK chính thức, truyền tải cùng thông điệp như
stdio. `A`, `writer`, và `B` là ba kết nối client đến cùng một máy chủ và
một bảng. ID yêu cầu là ID do SDK tạo ra, không có gì bị che đi.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Điều bản ghi cho thấy:** luồng lắng nghe mới nhận ID mới và
xác nhận mới, nhưng không nhận thay đổi đã bỏ lỡ. Client chỉ biết về
`Missed during disconnect` thay đổi đó bằng cách đọc lại bảng, lúc này đã chuyển từ
bản sửa đổi 0 sang bản sửa đổi 1.

Các quy tắc này đến từ trang
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Xác nhận](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “Máy chủ **PHẢI** gửi `notifications/subscriptions/acknowledged` làm
  thông điệp đầu tiên mang ID đăng ký trong `_meta` dưới
  `io.modelcontextprotocol/subscriptionId`".
- [Đóng kết nối một cách êm thấm](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  một truyền tải đóng mà không có kết quả hoàn tất “cho biết đã xảy ra sự cố
  ngắt kết nối ngoài dự kiến, mà client **CÓ THỂ** coi là tín hiệu để
  kết nối lại.” Với stdio, “client **PHẢI** gửi lại `subscriptions/listen` để
  thiết lập lại các đăng ký — máy chủ không giữ trạng thái đăng ký
  qua các lần kết nối lại.”

Không có gì trên luồng mới gửi lại thay đổi đã bỏ lỡ, nên đọc lại sau
xác nhận mới là cách client bắt kịp. Bài thực hành đăng ký theo dõi cập nhật của một
tài nguyên. Các bộ lọc `toolsListChanged`, `promptsListChanged`, và
`resourcesListChanged` dùng cùng luồng lắng nghe, xác nhận và cơ chế
khôi phục, nhưng bản dấu vết này không kiểm tra chúng.

### Bản dấu vết sự cố: cho tôi biết tiến độ của yêu cầu này

Nguồn: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
được ghi lại từ các công cụ `import_tasks` và `add_task` của bài thực hành đăng ký qua
cùng các luồng trong bộ nhớ. Kết nối `C` đã có luồng lắng nghe
`listen-1` mở. Bộ chuyển tiếp loại bỏ hai phản hồi: `import_tasks` kết quả sau
cả hai thông báo tiến độ, và phản hồi cho một `add_task`. Bộ
hết thời gian chờ sau một giây của SDK sau đó báo cáo `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Điều bản ghi cho thấy:** tiến độ đạt 2 trên 2, nhưng phản hồi không bao giờ đến, nên
tiến độ cho khách hàng biết công việc đang diễn ra, chứ không phải kết thúc ra sao. Khách hàng
biết kết quả của lần nhập bằng cách đọc, và thử lại thao tác ghi như một yêu cầu mới
(ID 4, không phải 3) với cùng khóa thao tác mà máy chủ không áp dụng
hai lần.

Các quy tắc này xuất phát từ đặc tả:

- [Nhật ký thay đổi, thay đổi lớn 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Các thông báo trong phạm vi yêu cầu, chẳng hạn như `notifications/progress` và
  `notifications/message` tiếp tục được gửi trên luồng phản hồi của
  yêu cầu mà chúng liên quan đến, chứ không phải trên `subscriptions/listen` luồng".
- [Nhật ký thay đổi, thay đổi lớn 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Luồng phản hồi bị ngắt sẽ làm mất yêu cầu đang được xử lý; các ứng dụng khách **PHẢI**
  gửi lại yêu cầu đó như một yêu cầu mới với ID yêu cầu mới".
- [Tiến độ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Các thông báo tiến độ **PHẢI** dừng sau khi hoàn tất".
- [Hủy](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  trên stdio, "Ứng dụng khách **PHẢI** gửi một `notifications/cancelled`
  thông báo tham chiếu đến ID yêu cầu." Trên Streamable HTTP, "Việc đóng
  luồng phản hồi SSE là tín hiệu hủy."

Trên các luồng trong bộ nhớ này, cũng như trên stdio, bản cập nhật lắng nghe và tiến độ
dùng chung một kênh; `subscriptionId` và `progressToken` tách chúng ra. Trên
Streamable HTTP, tiến độ sẽ được truyền qua luồng SSE riêng của `tools/call` POST.
phản hồi. `-32001` là mã thời gian chờ của Python SDK, không phải lỗi đặc tả:
nhật ký thay đổi để `-32000` tùy `-32019` định nghĩa khi triển khai. Phần
`operation_key` lập luận là thực tiễn kỹ thuật của phòng thực hành, không phải tính năng của giao thức; hãy xem
tính năng; xem [các tiện ích hỗ trợ độ tin cậy](../../08-BestPractices/reliability-sidecars/README.md).

## Kết nối Kafka hoặc Pulsar phía sau một công cụ

Giữ máy chủ MCP tiêu chuẩn làm giao diện công khai và sử dụng một
trình tiêu thụ nội bộ. Với Kafka, hãy xác định chủ đề/quyền phân vùng,
quyền sở hữu nhóm trình tiêu thụ, việc xác nhận offset và xử lý trùng lặp. Với Pulsar,
hãy xác định loại đăng ký, xác nhận, xác nhận tiêu cực và
chính sách gửi lại. Đừng dùng chủ đề hoặc đăng ký do mô hình cung cấp để vượt qua
danh sách cho phép.

Giới hạn hàng đợi nội bộ và dùng cơ chế điều tiết ngược thay vì để bộ nhớ tăng không giới hạn.
Truyền thời hạn và yêu cầu hủy, đồng thời đóng các trình tiêu thụ trong quá trình
dọn dẹp vòng đời. Tách biệt xác nhận đã nhận với xử lý thành công.
Chỉ ghi lại điểm kiểm tra an toàn sau khi bất biến của ứng dụng được thỏa mãn.
MCP cũng như trình môi giới đều không tự động bảo đảm tác động phụ chỉ xảy ra đúng một lần.

Với IoT, hãy dùng thời gian sự kiện và chấp nhận các chỉ số đến muộn. Với các quyết định tài chính hoặc vận hành,
đừng đánh đồng độ trễ thấp với tính chính xác; hãy xác định chính sách dữ liệu cũ và
không theo thứ tự. Với phân tích, hãy tách các khối lượng công việc phát lại/và nạp bù khỏi
các yêu cầu tương tác, đồng thời bảo vệ hạn mức dùng chung.

## Kiểm tra và giới hạn của bằng chứng

Thay trình tạo quan sát tổng hợp bằng một trình môi giới do bạn kiểm soát, đồng thời giữ nguyên
giao diện công cụ có giới hạn. Kiểm thử sự kiện trùng lặp và không theo thứ tự, lỗi trình tiêu thụ,
con trỏ hết hạn, yêu cầu hủy và hàng đợi nội bộ đầy. Đo
cả độ tuổi sự kiện từ đầu đến cuối lẫn độ trễ yêu cầu.

Ví dụ cục bộ kiểm tra ranh giới MCP; nó không chứng minh kết nối Kafka
Kafka/hoặc Pulsar đang hoạt động, khả năng phát lại bền vững, triển khai trên đám mây, thông lượng hay
một nền tảng xử lý sự kiện hoàn chỉnh. Hãy kiểm thử những điều đó với các trình môi giới đã được cấp phát.

Các dấu vết lỗi sử dụng phương tiện truyền tải trong bộ nhớ và đồng hồ giả. Chúng không thể hiện
sự cố mạng thực tế, luồng phản hồi Streamable HTTP bị ngắt giữa chừng
khi truyền tiến độ, hoặc phòng thực hành# C Tasks.

## Kiểm tra và ôn tập

Luồng tiến độ của một lần gọi công cụ có phải là một đăng ký trình môi giới bền vững không?
Không. Luồng này thuộc về yêu cầu đó; phát lại bền vững và điểm kiểm tra là những mối quan tâm riêng của
ứng dụng và trình môi giới. Ví dụ cục bộ xử lý một lô dữ liệu tổng hợp có giới hạn,
không phải các sự kiện trực tiếp.

Máy chủ đã xác nhận `tasks/cancel`. Công việc đã dừng chưa? Không
nhất thiết. Việc hủy mang tính hợp tác, vì vậy hãy tiếp tục thăm dò nếu kết quả
quan trọng. Và nếu luồng lắng nghe bị ngắt, hãy lắng nghe lại và đọc lại: luồng mới
sẽ không phát lại những gì bạn đã bỏ lỡ.

## Tiếp theo

**Trước:** [tìm kiếm trên web](../web-search-mcp/README.md) ·
**Sau:** [tìm kiếm web theo thời gian thực](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
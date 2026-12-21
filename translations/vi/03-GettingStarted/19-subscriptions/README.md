# Đăng ký theo dõi và sự kiện thay đổi

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Học cách nhận biết thay đổi thay vì liên tục thăm dò. Máy khách mở một
`subscriptions/listen` luồng, cho biết những thay đổi nó quan tâm và tải lại
dữ liệu chỉ khi máy chủ báo có thay đổi. Bạn cũng sẽ học cách xử lý khi
luồng kết thúc, vì các sự kiện bạn bỏ lỡ sẽ không bao giờ được phát lại.

Hãy hình dung đăng ký theo dõi như thông báo giao hàng. Bạn không liên tục kiểm tra
trước cửa nhà. Bạn đợi tin nhắn rồi mới ra lấy bưu kiện. Nếu điện thoại
tắt, khi bật lại bạn kiểm tra trước cửa một lần.

## Mục tiêu học tập

- Mở một `subscriptions/listen` luồng với bộ lọc thông báo.
- Kiểm tra bộ lọc được xác nhận và ID đăng ký.
- Tải lại tài nguyên khi một `ResourceUpdated` sự kiện đến và hiểu vì sao
  SDK xóa bản sao đã lưu trong bộ nhớ đệm trước.
- Phân biệt việc đóng bình thường với luồng bị ngắt.
- Lắng nghe lại và tải lại sau khi bất kỳ luồng nào kết thúc.
- Phân biệt luồng lắng nghe với một lệnh gọi riêng báo tiến độ,
  bằng cách sử dụng bản ghi dấu vết giao tiếp.
- Thử lại thao tác ghi bị mất phản hồi mà không áp dụng hai lần, bằng cách dùng khóa thao tác ở cấp ứng dụng.
  khóa thao tác ở cấp ứng dụng.

## Điều kiện tiên quyết

Hoàn thành [bài học về máy khách](../02-client/README.md) và
[các yêu cầu phi trạng thái](../17-stateless-core/README.md). Phòng thực hành
[về bộ nhớ đệm](../../04-PracticalImplementation/caching/README.md) giải thích
`ttlMs` và `cache_mode`, nội dung được sử dụng trong bài học này.

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Lời giải Python](solution/python/README.md) |

Không cần tài nguyên đám mây hay thông tin xác thực mô hình. Phòng thực hành chỉ sử dụng
giao vận stdio. Các phiên bản TypeScript và C# chưa được triển khai ở đây; sự
vắng mặt của chúng không chứng minh rằng SDK có hạn chế.

## Cách đăng ký theo dõi hoạt động

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Máy khách chọn những sự kiện muốn nhận bằng các trường bộ lọc này. Tất cả đều
không bắt buộc; bỏ trống trường nào nghĩa là bạn sẽ không nhận sự kiện đó.

| Trường bộ lọc | Sự kiện máy khách nhận được |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` cho các URI được liệt kê |

Đặc tả [về đăng ký theo dõi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
đặt ra các quy tắc sau:

- Máy chủ **không được** gửi loại thông báo mà máy khách không yêu cầu.
- Máy chủ **phải** gửi `notifications/subscriptions/acknowledged` trước.
  Bộ lọc của nó là tập con mà máy chủ đồng ý áp dụng. Máy khách **nên**
  so sánh bộ lọc đó với nội dung đã yêu cầu.
- Mọi thông điệp trên luồng đều mang
  `io.modelcontextprotocol/subscriptionId` trong `_meta`. Giá trị của nó là
  ID JSON-RPC của `subscriptions/listen` yêu cầu. Trên stdio, máy khách
  **phải** dùng nó để khớp thông báo với đăng ký theo dõi tương ứng.
- Một máy khách **có thể** duy trì nhiều đăng ký theo dõi cùng lúc.
- Máy chủ tự kết thúc một đăng ký theo dõi **nên** trả lời
  `subscriptions/listen` yêu cầu ban đầu bằng một `complete` kết quả. Đó là một lần
  đóng bình thường.
- Trên stdio, sau khi kết nối lại, máy khách **phải** gửi
  `subscriptions/listen` lại. Máy chủ không lưu trạng thái đăng ký theo dõi.

## Chạy bài thực hành

Làm theo [README của lời giải Python](solution/python/README.md). Máy khách
khởi chạy máy chủ dưới dạng tiến trình con, sau đó:

1. Đọc bảng trống.
2. Lắng nghe các cập nhật cho `board://tasks`.
3. Thêm một tác vụ, đợi sự kiện rồi đọc lại bảng.
4. Gọi `import_tasks` với hàm gọi lại tiến độ trong khi luồng lắng nghe vẫn
   mở. Tiến độ đến cùng lệnh gọi; một sự kiện thay đổi đến trên
   luồng lắng nghe.
5. Gọi `drain_subscriptions`, khiến máy chủ đóng bình thường mọi
   luồng đang mở, như có thể xảy ra khi triển khai.
6. Thêm một tác vụ khác khi không có ai đang lắng nghe.
7. Lắng nghe lại, rồi đọc bảng hai lần: một lần từ bộ nhớ đệm và một lần
   với `cache_mode="refresh"`.

Kết quả dự kiến, đã rút gọn khoảng trắng. Giá trị `revision` của bảng là số lượng tác vụ
:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Đầu ra | Ý nghĩa |
| --- | --- |
| `honored` | Máy chủ chấp nhận toàn bộ bộ lọc. Hãy so sánh với yêu cầu của bạn. |
| `board_after_event` | Giá trị `ttlMs` của bảng là 60 giây, vậy mà lần đọc vẫn trả về dữ liệu mới. SDK xóa bảng đã lưu trong bộ nhớ đệm trước khi chuyển sự kiện cho bạn. |
| `import_progress` | `[done, total]` cặp từ `notifications/progress`. Chúng thuộc về `import_tasks` lệnh gọi, không phải đăng ký theo dõi. |
| `import_event` | Lô thao tác tạo ra một sự kiện thay đổi trên luồng lắng nghe. |
| `first_stream_end` | Vòng lặp kết thúc mà không có lỗi, nghĩa là máy chủ chủ ý đóng luồng. |
| `cached_board_revision` | Tác vụ thứ tư được thêm vào khi không ai lắng nghe. Không có sự kiện nào đến, nên bộ nhớ đệm vẫn giữ phiên bản 3. |
| `refetched_board` | Tải lại sau khi lắng nghe lại sẽ trả về thay đổi bạn đã bỏ lỡ. |

## Phân biệt luồng lắng nghe với luồng lệnh gọi

Đăng ký theo dõi và lệnh gọi báo tiến độ là hai yêu cầu riêng biệt, mỗi yêu cầu
có thông điệp riêng. Đừng nhầm lẫn chúng:

| Bạn muốn biết | Gửi yêu cầu với | Thông điệp chứa |
| --- | --- | --- |
| “Báo cho tôi khi bảng thay đổi” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, bằng ID của yêu cầu lắng nghe |
| “Cho tôi biết yêu cầu này đang tiến triển thế nào” | Bất kỳ yêu cầu nào có `_meta.progressToken` | `params.progressToken`, bằng mã thông báo mà yêu cầu đó gửi |

Hãy ghi lại lưu lượng thực tế để thấy điều này. `--record` chạy máy chủ phía sau
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), một proxy stdio
ghi một đối tượng JSON cho mỗi thông điệp:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Đoạn trích từ một lần chạy được ghi lại này cho thấy hai luồng đan xen trên cùng một
kết nối stdio, đã rút gọn thành một dòng cho mỗi thông điệp:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Trình kiểm tra sẽ đánh dấu dấu vết là lỗi nếu một yêu cầu khác với `server/discover` thiếu
phiên bản giao thức `2026-07-28`, nếu phần xác nhận không có ID đăng ký theo dõi, nếu
bản cập nhật không được liên kết với yêu cầu lắng nghe, nếu lệnh gọi báo tiến độ
dùng lại ID lắng nghe, nếu tiến độ có chứa ID đăng ký theo dõi, hoặc nếu
lệnh gọi không bao giờ trả về kết quả. Dòng cuối cùng của dấu vết đầy đủ thường là lỗi
cho yêu cầu `listen-2` đang mở, `-32000 Connection closed`: máy khách đã đóng
kết nối mà chưa kết thúc lượt lắng nghe đó.

Trình ghi hoạt động với mọi ngôn ngữ. Đặt nó phía trước lệnh máy chủ
mà máy khách khởi chạy:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Thử lại thao tác ghi bị mất mà không tạo bản sao

Các giao vận ngày 2026-07-28 không tiếp tục lại phản hồi bị mất. Khi phản hồi không
đến, máy khách chỉ có thể gửi lại yêu cầu, và lần thử lại là một **yêu cầu
mới với ID JSON-RPC mới**. Giao thức không thể cho máy khách biết liệu
lần thử đầu tiên đã chạy hay chưa. Với thao tác đọc thì không sao. Với thao tác ghi, nó có thể
áp dụng thay đổi hai lần.

`add_task` chấp nhận một giá trị `operation_key` tùy chọn có độ dài từ 8 đến 128 ký tự. Máy
khách tạo một khóa cho mỗi thay đổi dự định thực hiện và gửi cùng khóa đó trong
mọi lần thử lại thay đổi đó. Máy chủ ghi lại kết quả cho từng khóa. Một yêu cầu
lặp lại sẽ trả về `Already applied: <original message>` và không ghi hoặc
phát lại.

Các bài kiểm tra mô phỏng phản hồi bị mất: bộ chuyển tiếp ghi lại bỏ phản hồi đầu tiên,
`add_task` nên máy khách hết thời gian chờ sau một giây với
`MCPError(-32001, "Request 'tools/call' timed out")`, rồi SDK gửi
`notifications/cancelled`. Thao tác ghi đã được thực hiện. Sau đó máy khách thử lại:

| Thử lại | Bảng sau đó | Cập nhật trên đường truyền | Phản hồi của lần thử lại |
| --- | --- | --- | --- |
| Có `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Không có khóa | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> SDK Python gộp các sự kiện giống hệt nhau mà bạn chưa đọc, vì vậy luồng
> lắng nghe trả về một sự kiện trong **cả hai** lần chạy, dù máy chủ đã gửi hai sự kiện
> khi không có khóa. Hãy xem sự kiện là tín hiệu để tải lại, không phải nhật ký thay đổi.
> Đếm các thay đổi từ dữ liệu hoặc từ lưu lượng trên đường truyền, không phải từ các sự kiện được trả về.

Đây là các thông lệ kỹ thuật, không phải quy tắc giao thức:

- Thử lại khi hết thời gian chờ và khi kết nối bị ngắt, bằng cùng một khóa. Đừng âm thầm
  thử lại lỗi xác thực hoặc phân quyền. Kết quả công cụ có
  `isError: true` nghĩa là lệnh gọi đã chạy; đừng thử lại một cách mù quáng.
- Hủy là một yêu cầu, không phải sự bảo đảm. Máy chủ có thể hoàn tất thao tác ghi
  trước khi nhận được `notifications/cancelled`.
- Bảng này chỉ có một người dùng, nên các khóa áp dụng trên toàn bảng. Một dịch vụ thực tế sẽ giới hạn phạm vi khóa theo người gọi và công cụ, hết hạn chúng sau một khoảng thời gian lưu giữ, đồng thời
  lưu từng khóa trong cùng giao dịch với thao tác ghi.
  lưu từng khóa trong cùng giao dịch với thao tác ghi.

## Xử lý mọi cách kết thúc luồng

Sự kiện không bao giờ được phát lại, vì vậy mọi cách kết thúc đều dẫn đến cùng một cách khôi phục: lắng nghe
lại, rồi tải lại mọi thứ bạn phụ thuộc vào, bỏ qua bản sao trong bộ nhớ đệm. Khác biệt
chỉ nằm ở cách bạn biết luồng đã kết thúc.

| Cách kết thúc | SDK Python thực hiện gì | Bạn cần làm gì |
| --- | --- | --- |
| Đóng bình thường: máy chủ gửi một `complete` kết quả | Vòng lặp `async for` kết thúc bình thường | Lắng nghe lại khi bạn sẵn sàng, rồi tải lại |
| Luồng bị ngắt: kết nối lỗi mà không có kết quả | Vòng lặp phát sinh `SubscriptionLost` | Kết nối lại nếu cần, lắng nghe lại, rồi tải lại |
| Mã của bạn thoát khỏi khối `async with` khối | SDK hủy `subscriptions/listen` yêu cầu | Không cần làm gì, trừ khi bạn vẫn cần sự kiện |
| Có hơn 1.024 sự kiện chưa đọc | SDK kết thúc luồng với trạng thái mất kết nối và phát sinh `SubscriptionLost` | Đọc sự kiện kịp thời; lắng nghe lại và tải lại |

Đừng liên tục gọi `listen()` trên một máy khách đã mất kết nối. Bài kiểm tra
[kết nối bị ngắt](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) minh họa
trình tự khôi phục:

1. Phát hiện `SubscriptionLost` khi đầu ra giao vận của máy chủ đóng mà không có
   kết quả `subscriptions/listen` cuối cùng.
2. Thoát khỏi ngữ cảnh đăng ký theo dõi và máy khách cũ để các tác vụ của chúng được dọn dẹp.
3. Mở một **giao vận và máy khách mới**. Bộ nhớ đệm phản hồi dùng chung vẫn có thể chứa một bảng trông có vẻ mới nhưng đã lỗi thời; kết nối lại không làm dữ liệu trở nên mới.
   một bảng trông có vẻ mới nhưng đã lỗi thời; kết nối lại không làm dữ liệu trở nên mới.
4. Gửi `subscriptions/listen` lại rồi kiểm tra xác nhận và bộ lọc mới.
5. Đọc bảng bằng `cache_mode="refresh"` để đối chiếu các thay đổi bị bỏ lỡ.
6. Xử lý các sự kiện tiếp theo như bình thường. SDK xóa mục tương ứng trước
   khi chuyển từng sự kiện cho bạn, nên các lần đọc đó không cần `refresh`.

Bài kiểm tra giữ bảng trong bộ nhớ trong khi thay kết nối. Nó đóng
một giao vận luồng bộ nhớ của SDK để tạo EOF, thay vì chèn
`SubscriptionLost` hoặc gọi công cụ đóng êm trên luồng đầu tiên.
Sau đó, bài kiểm tra thực hiện thay đổi khi mất kết nối, chứng minh rằng không sự kiện nào bị bỏ lỡ được phát lại
và nhận một bản cập nhật mới sau khi khôi phục. Đây là bài kiểm tra mất giao vận có tính xác định,
không phải bài kiểm tra lỗi TCP hay khởi động lại tiến trình con.

Vòng lặp khôi phục trong môi trường thực tế nên báo tình trạng mất kết nối, áp dụng
thời gian chờ lùi có giới hạn kèm độ ngẫu nhiên và tuân thủ yêu cầu hủy. Đừng âm thầm thử lại lỗi xác thực
hoặc phân quyền. Xác thực lại ngữ cảnh phân quyền trước khi dùng lại
bộ nhớ đệm dùng chung; [việc phân vùng bộ nhớ đệm](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
vẫn áp dụng sau khi kết nối lại.

> [!TIP]
> Tải lại *sau khi* luồng mới được xác nhận, không phải trước đó. Nếu không, thay đổi được thực hiện
> giữa lúc tải lại và lúc xác nhận sẽ bị bỏ lỡ.

## Tìm hiểu máy chủ

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) sử dụng API cấp thấp `Server` để có thể
giữ tham chiếu đến trình xử lý lượt lắng nghe:

- `InMemorySubscriptionBus` truyền các sự kiện trong cùng một tiến trình. `add_task`
  phát `ResourceUpdated(uri="board://tasks")` qua đó sau khi thay đổi
  bảng.
- `ListenHandler(bus)` phục vụ `subscriptions/listen`. Nó gửi phần
  xác nhận, lọc sự kiện theo từng luồng và gắn thẻ ID đăng ký theo dõi vào mỗi khung dữ liệu.
  ID đăng ký theo dõi. `drain_subscriptions` gọi phương thức `close()` của nó, phương thức này
  bắt đầu đóng bình thường mọi luồng và không chờ chúng kết thúc.
- Kết quả của bảng có `ttlMs: 60000`. Các sự kiện cập nhật được gửi đến sẽ loại bỏ bản sao trong bộ nhớ đệm của ứng dụng
  trước khi hết hạn, nhưng các sự kiện bị bỏ lỡ thì không thể làm vậy. Hãy làm mới sau khi lắng nghe lại.

`MCPServer` tạo bus và bộ xử lý cho bạn. Hãy xuất bản từ một công cụ bằng
`await ctx.notify_resource_updated(uri)` hoặc
`await ctx.notify_tools_changed()`. Truyền `subscriptions=False` để tắt
`subscriptions/listen` .

Bảng và bus nằm trong bộ nhớ: khởi động lại tiến trình con ví dụ sẽ làm mất các
tác vụ. Hãy dùng bộ lưu trữ ứng dụng lâu bền nếu bạn cần khôi phục trạng thái sau khi
máy chủ khởi động lại; chỉ kết nối lại sẽ không khiến dữ liệu được lưu bền.

Bus trong bộ nhớ chỉ tiếp cận được các ứng dụng khách kết nối với cùng một tiến trình. Nếu bạn
chạy nhiều bản sao phía sau bộ cân bằng tải, hãy truyền `MCPServer` hoặc
`ListenHandler` một `SubscriptionBus` được hỗ trợ bởi dịch vụ đăng ký xuất bản dùng chung
để mọi bản sao đều nhận được mọi sự kiện.

## Xác minh hành vi

Từ [`solution/python`](solution/python/README.md), hãy chạy 14 bài kiểm thử trong
`test_subscriptions.py`. Chúng sử dụng các ứng dụng khách SDK thực và xác minh rằng:

- Phản hồi xác nhận chứa ID đăng ký và bộ lọc được yêu cầu.
- Sự kiện cập nhật loại bỏ bảng đã lưu trong bộ nhớ đệm, vì vậy lần đọc tiếp theo sẽ truy vấn máy chủ.
- Nếu không có đăng ký, bảng đã lưu trong bộ nhớ đệm vẫn cũ cho đến khi TTL hết hạn
  hoặc bạn làm mới.
- Một sự kiện chỉ đến được các luồng có bộ lọc khớp với sự kiện đó.
- Đóng một cách nhẹ nhàng kết thúc vòng lặp mà không gây lỗi; lần lắng nghe thứ hai nhận ID
  mới, và việc truy vấn lại sẽ trả về thay đổi đã bỏ lỡ.
- EOF của phương tiện truyền tải gây ra `SubscriptionLost`. Một ứng dụng khách và phương tiện truyền tải mới
  lắng nghe lại bằng ID mới, làm mới bảng vẫn còn trong bộ nhớ đệm, không nhận lại
  các sự kiện đã bỏ lỡ, và nhận các bản cập nhật tiếp theo như bình thường.
- Thông tin tiến trình từ `import_tasks` mang mã thông báo tiến trình của lệnh gọi và không có
  ID đăng ký, trong khi sự kiện thay đổi đến trên luồng lắng nghe.
- Lần thử lại sau khi mất phản hồi sử dụng ID JSON-RPC mới. Khi có khóa thao tác,
  bảng chứa một tác vụ và dữ liệu truyền tải có một bản cập nhật. Không có khóa thì
  bảng chứa hai tác vụ và dữ liệu truyền tải có hai bản cập nhật.
- Bộ kiểm tra dấu vết từ chối một bản cập nhật không được liên kết, thông tin tiến trình mang
  ID đăng ký, và một yêu cầu khai báo `2025-11-25`.
- `add_task` từ chối tiêu đề để trống và khóa thao tác ngắn hơn tám
  ký tự; `import_tasks` từ chối lô trống.
- Ứng dụng khách được tài liệu hướng dẫn in ra kết quả đã trình bày trước đó, và dấu vết stdio được
  ghi lại của ứng dụng vượt qua bộ kiểm tra.

## Nội dung này thay thế những gì

`subscriptions/listen` thay thế `resources/subscribe`,
`resources/unsubscribe`, cùng với luồng sự kiện GET HTTP độc lập. Trên HTTP,
mỗi yêu cầu lắng nghe có luồng phản hồi riêng, và ứng dụng khách hủy bằng cách
đóng luồng đó. Trên kết nối đã thương lượng phiên bản giao thức cũ hơn,
SDK Python phát sinh `ListenNotSupportedError` và hướng dẫn bạn dùng API
`subscribe_resource()` cũ hơn. Xem
[nhật ký thay đổi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
và [những thay đổi trong 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Nguồn gốc

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`, và
  `src/mcp/server/mcpserver/context.py`.
- Vật liệu kiểm thử về mất kết nối truyền tải sử dụng
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Đặc tả Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Quay lại [lộ trình học mô-đun](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
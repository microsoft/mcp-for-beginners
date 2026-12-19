# Thử lại an toàn cho các công cụ MCP: Mẫu sidecar tăng độ tin cậy

Không nhận được phản hồi không có nghĩa là hành động chưa xảy ra. Một công cụ xử lý phiếu hỗ trợ
có thể tạo phiếu `T-0001` rồi mất kết nối trước khi máy khách nhận được
kết quả. Nếu máy khách cứ thử lại một cách mù quáng, nó có thể tạo `T-0002`.

Bài học này hướng dẫn cách nhận biết kết quả chưa chắc chắn đó, giữ một
định danh ổn định cho hành động dự kiến và kiểm tra hệ thống phiếu trước khi thử
lại. Bài thực hành Python đi kèm chạy cục bộ bằng thư viện chuẩn
và SQLite.

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Trình độ:** Trung cấp. **Thời lượng:** 60–120 phút, chưa tính thời gian thiết lập và tải xuống.
Nhánh tùy chọn này tuân theo [các phương pháp hay nhất khi phát triển MCP](../README.md);
hoàn tất tra cứu tài liệu trước. Bạn nên thành thạo việc đọc Python,
chạy lệnh và nhận biết các công cụ MCP cùng đối tượng JSON. Không cần tài khoản đám mây
hay khóa API mô hình.

## Mục tiêu học tập

Sau bài học này, bạn sẽ có thể:

- Giải thích vì sao mất phản hồi không chứng minh rằng thao tác ghi đã thất bại.
- Phân biệt khóa thao tác với ID yêu cầu, tác vụ hoặc phiếu.
- Dùng các bài kiểm thử được cung cấp để so sánh việc thử lại mù quáng với thử lại có bảo vệ.
- Quyết định khi nào cần đối soát kết quả và khi nào nên dừng thay vì thử lại.
- Phân biệt khôi phục ở cấp giao thức cho tác vụ, đăng ký và tiến độ với
  khôi phục của sidecar riêng.

## Vì sao hết thời gian chờ có nghĩa là “chưa rõ kết quả”

Giả sử máy khách gọi `create_support_ticket` với khóa thao tác
`op-login-ticket-0001`. Khóa thao tác là một định danh ổn định cho một
hành động dự kiến, được dùng lại nếu cần thử lại hành động đó:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Kết nối bị lỗi sau khi phiếu được tạo nhưng trước khi kết quả được trả về.
Máy khách chỉ biết rằng phản hồi bị thiếu. Nó không biết liệu
phiếu có bị thiếu hay không. Dùng lại khóa thao tác cho phép công cụ tìm và trả về
`T-0001` thay vì tạo `T-0002`.

## Sidecar tăng độ tin cậy làm gì

Sidecar tăng độ tin cậy là mã ứng dụng lưu giữ trạng thái khôi phục xung quanh một
công cụ. Nó có thể là thư viện, phần mềm trung gian, dịch vụ dùng cơ sở dữ liệu hoặc đơn giản là
một phần trong quá trình triển khai công cụ. Nó không nhất thiết phải là một tiến trình riêng,
và cũng không phải là tính năng của giao thức MCP.

Sidecar có bốn nhiệm vụ:

1. lưu hành động dự kiến trước khi gọi hệ thống bên ngoài;
2. chỉ cho phép một worker nhận quyền xử lý hành động đó;
3. ghi nhớ đủ trạng thái để khôi phục sau sự cố; và
4. kiểm tra hệ thống bên ngoài khi kết quả chưa chắc chắn.

Trong MCP `2026-07-28`, MCP không có
phiên ở cấp giao thức, nên khóa thao tác là một đối số công cụ thông thường
được hỗ trợ bằng trạng thái ứng dụng bền vững. Mẫu này cũng hoạt động với các
phiên bản MCP trước đó.

## Bốn ID giải quyết những vấn đề khác nhau

Các định danh này có liên quan nhưng không thể thay thế cho nhau:

| Định danh | Định danh cho đối tượng nào | Có tồn tại qua lần thử lại không? |
| --- | --- | --- |
| ID JSON-RPC | Một yêu cầu và phản hồi | Không; dùng ID yêu cầu mới |
| ID tác vụ MCP | Một tác vụ chạy lâu | Có; giữ lại để thăm dò trạng thái |
| Khóa thao tác | Một hành động dự kiến | Có; dùng lại cho hành động đó |
| ID phiếu | Kết quả đã lưu | Có; trả về sau khi xác minh |

Thông báo tiến độ và ngữ cảnh theo dõi giúp bạn quan sát một yêu cầu.
Hủy yêu cầu công việc dừng lại. Không yếu tố nào trong số đó ngăn tạo phiếu trùng lặp.

## Tạo lớp bảo vệ

Tạo khóa thao tác trước lần gọi công cụ đầu tiên và lưu cùng
quy trình làm việc. Mọi lần thử tạo cùng một phiếu dự kiến đều dùng chung khóa:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Phiếu dự kiến khác sẽ có khóa mới. Trong môi trường sản xuất, hãy tạo một giá trị
không thể đoán được, thay vì đưa dữ liệu khách hàng vào khóa.

Sau đây là định nghĩa công cụ MCP được đề xuất cho bộ chuyển đổi bao quanh hàm trợ giúp.
Bài thực hành bên dưới gọi các phương thức Python thông thường: nó không đăng ký định nghĩa này,
xác thực các lược đồ hay cung cấp một điểm cuối MCP trên dây truyền.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Danh tính người gọi đã xác thực lấy từ ngữ cảnh máy chủ, không phải từ
đầu vào công cụ do mô hình cung cấp. Phạm vi của mỗi thao tác đã lưu gồm:

- người gọi, bên thuê hoặc tài khoản dịch vụ đó;
- tên và phiên bản công cụ; và
- hàm băm của các đầu vào đã chuẩn hóa, xác định hành động bên ngoài.

Hàm băm đầu vào trả lời một câu hỏi đơn giản: “Lần thử lại này có yêu cầu cùng một
phiếu không?” Nếu khóa đã thuộc về một tiêu đề khác, hãy từ chối lệnh gọi.
Trả về kết quả cũ cho đầu vào đã thay đổi sẽ che giấu lỗi hợp đồng.

Lưu quyền xử lý bằng một thao tác cơ sở dữ liệu nguyên tử. “Nguyên tử” có nghĩa là hai worker
không thể cùng thấy một bản ghi trống rồi đều trở thành chủ sở hữu. Khóa cục bộ trong tiến trình
là chưa đủ nếu một phiên bản máy chủ khác có thể nhận lần thử lại.

Quy trình làm việc tạo khóa khi hành động đang ở trạng thái `planned`. Sau đó, ví dụ
lưu các trạng thái sau:

- `claimed`: một worker đã giữ chỗ cho thao tác;
- `completed`: hệ thống phiếu đã trả về kết quả; và
- `verified`: một lần đọc từ hệ thống phiếu xác nhận kết quả.

Sự cố có thể khiến trạng thái đã lưu vẫn là `claimed` ngay cả khi phiếu đã được
tạo. Hãy coi mọi yêu cầu chưa ở trạng thái kết thúc là chưa chắc chắn cho đến khi có bằng chứng bên ngoài
làm rõ. Đừng cho rằng `claimed` có nghĩa là “chưa có gì xảy ra”.

## Khôi phục trước khi thử lại

Khi lệnh gọi công cụ thất bại, hãy xác định điều gì đã biết trước khi gửi một lần ghi
ra bên ngoài khác:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Lỗi xác thực xảy ra trước khi gọi API phiếu là một lỗi đã biết.
Đừng thử lại cùng đầu vào không hợp lệ: hãy sửa trước. Nếu việc sửa đổi làm thay đổi
phiếu dự kiến, hãy tạo khóa mới cho hành động mới đó.

Nếu yêu cầu có thể đã đến hệ thống phiếu, trước tiên hãy đối soát.
Đối soát có nghĩa là so sánh yêu cầu đã lưu với bản ghi phiếu có thẩm quyền.
Trả về phiếu hiện có khi tìm thấy chính xác một bản ghi khớp.
Chỉ thử lại khi chắc chắn phiếu không tồn tại và hợp đồng của hệ thống phụ trợ
cho phép thực hiện lần thử khác một cách an toàn.

“Không tìm thấy” không phải lúc nào cũng là kết luận chắc chắn. Nhà cung cấp có chức năng tìm kiếm
nhất quán cuối cùng có thể cần chờ trong một khoảng thời gian giới hạn rồi kiểm tra lại. Nếu không thể
tìm kiếm hệ thống, kết quả mâu thuẫn hoặc không thể khử trùng lặp một lần
thử khác một cách an toàn, hãy dừng và báo cáo `outcome unknown`. Việc dừng ở đây đôi khi được gọi là
“đóng khi có lỗi”: quy trình làm việc từ chối đoán.

## Bằng chứng, Tác vụ và hủy

Phản hồi của công cụ cho biết công cụ đã báo cáo điều gì. Điểm kiểm tra đã lưu cho biết
quy trình làm việc đã ghi nhận điều gì. Bằng chứng đáng tin cậy nhất đến từ hệ thống sở hữu
kết quả: trong ví dụ này, đó là lần đọc từ hệ thống phiếu tìm thấy chính xác một
phiếu khớp.

Hãy chọn bằng chứng phù hợp với mức độ rủi ro. ID thông báo của nhà cung cấp có thể đủ cho
một thông báo rủi ro thấp. Thanh toán, triển khai và hành động phá hủy có thể
cần bằng chứng về trạng thái nhà cung cấp, sổ cái hoặc rà soát thủ công.

Phần mở rộng MCP Tasks bổ trợ mẫu này cho công việc chạy lâu. ID tác vụ
cho phép máy khách tiếp tục thăm dò trạng thái sau khi mất kết nối, nhưng không định danh
hay khử trùng lặp chính phiếu đó. Khi dùng Tasks, các định danh liên kết
như sau:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Hủy là cơ chế hợp tác, không phải hoàn tác. Phiếu vẫn có thể được tạo
sau khi xác nhận hủy, vì vậy kết quả chưa chắc chắn vẫn cần được
đối soát.

## Khôi phục với từng cách chờ

Sidecar trả lời một câu hỏi: thao tác ghi của tôi đã xảy ra chưa? MCP 2026-07-28 cung cấp cho
máy khách ba cách khác để chờ công việc, và mỗi cách gặp lỗi khác nhau. Không cách nào
trong số đó tự trả lời câu hỏi ấy cho bạn:

| Mẫu | Cơ chế MCP | Luồng sử dụng | Ai bắt đầu | Điều gì xảy ra khi lỗi | Máy khách làm gì tiếp theo | Bài thực hành |
| --- | --- | --- | --- | --- | --- | --- |
| **Hỏi lại sau** | Phần mở rộng Tasks, `io.modelcontextprotocol/tasks`: phần mở rộng Beta mà bạn chủ động chọn dùng, không thuộc giao thức lõi. Lệnh gọi trả về một ID tác vụ để thăm dò bằng `tasks/get`. | Không giữ luồng nào mở. Mỗi lần thăm dò là một yêu cầu riêng. | Máy khách khai báo phần mở rộng. Máy chủ quyết định theo từng yêu cầu việc có trả về tác vụ hay không. | Một `tasks/cancel` được xác nhận khi tác vụ vẫn đang `working`. | Giữ ID tác vụ bên cạnh khóa thao tác. Sau khi hủy, hãy đối soát trước khi ghi lại. | [Bài thực hành Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Báo tôi khi danh mục thay đổi** | Lõi `subscriptions/listen`. | Luồng phản hồi dài hạn của yêu cầu listen. | Máy khách, bằng cách nêu các loại thông báo mà nó muốn nhận. | Luồng kết thúc mà không có kết quả. Thay đổi diễn ra khi luồng ngừng hoạt động sẽ không được gửi lại. | Lắng nghe lại bằng ID yêu cầu mới, rồi đọc lại bản ghi mà bạn phụ thuộc vào. | [Bài thực hành Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Cho tôi biết tiến độ của yêu cầu này** | Lõi `notifications/progress` của yêu cầu `progressToken`. | Luồng phản hồi của yêu cầu đó. | Máy khách, bằng cách gửi một `progressToken`. Máy chủ quyết định có báo cáo hay không. | Phản hồi bị mất sau khi thao tác ghi đã chạy. | Gửi yêu cầu mới với ID yêu cầu mới và **cùng** khóa thao tác. | [Bài thực hành Subscriptions](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Hãy tách biệt hai lớp:

- **Cơ chế giao thức** quyết định yêu cầu, luồng hoặc handle nào được dùng tiếp theo.
  Không thể tiếp tục một phản hồi bị mất: “Luồng phản hồi bị ngắt làm mất yêu cầu đang
  được xử lý; máy khách **PHẢI** gửi lại dưới dạng yêu cầu mới với một ID yêu cầu
  mới” ([nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Để tiếp tục nhận thay đổi sau khi luồng listen bị ngắt, bạn mở một luồng mới,
  và ID tác vụ cho phép bạn thăm dò lại.
- **Khôi phục sidecar cục bộ** là một thông lệ kỹ thuật: khóa thao tác,
  quyền xử lý nguyên tử, đối soát với hệ thống lưu hồ sơ và dừng lại khi
  chưa rõ kết quả. Chỉ lớp này mới ngăn lần thử lại tạo ra
  `T-0002`. Nó chạy trong mã của bạn, bất kể giao thức hoạt động ra sao.

Các dấu vết bên dưới lấy từ những lần chạy thực tế của bài thực hành qua các phương tiện truyền tải trong bộ nhớ, nên
chúng không thể hiện việc mất kết nối mạng thật. Bài học về
[truyền trực tuyến theo thời gian thực](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
trình bày đầy đủ từng dấu vết cùng các lệnh ghi lại và kiểm tra chúng.
Mỗi trích đoạn hiển thị một dòng cho mỗi thông điệp, với `->` cho chiều máy khách đến máy chủ, `<-`
cho chiều máy chủ đến máy khách, `XX` cho phản hồi bị bộ chuyển tiếp kiểm thử loại bỏ và `#` cho những gì
ứng dụng máy khách nhìn thấy. Các trích đoạn lược bỏ `jsonrpc`, siêu dữ liệu yêu cầu và
một số trường kết quả; bài học đó liệt kê mọi phần bị lược bỏ.

### Xác nhận hủy không phải là hoàn tác

Từ [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
trong đó `<taskId>` che một ID ngẫu nhiên:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Điều nó cho thấy:** máy chủ đã xác nhận việc hủy, nhưng lần thăm dò tiếp theo vẫn
hiển thị `working`.
[đặc tả Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
cho biết trạng thái "**CÓ THỂ** vẫn ở trạng thái `working` (hoặc một trạng thái chưa kết thúc khác)
sau xác nhận hủy, và **CÓ THỂ** cuối cùng chuyển sang một trạng thái kết thúc khác với
`cancelled` nếu công việc hoàn tất trước khi việc hủy có hiệu lực.” Nếu
công việc đó là ghi phiếu, bạn vẫn cần đối soát.

### Thay đổi bị bỏ lỡ sẽ không được gửi lại

Từ [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
sau khi kết nối `A`với luồng listen `listen-1` bị ngắt:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Điều nó cho thấy:** luồng mới có ID mới và xác nhận mới, nhưng
lần ghi diễn ra khi không có luồng nào mở chỉ được phát hiện qua thao tác đọc.
Hãy coi thông báo là gợi ý để đọc hệ thống lưu hồ sơ, không phải nhật
ký thay đổi.

### Phản hồi bị mất cần dùng lại cùng khóa thao tác

Từ [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
trong đó bộ chuyển tiếp kiểm thử loại bỏ phản hồi cho một lệnh gọi `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Điều nó cho thấy:** đây là câu chuyện `T-0001` trong các thông điệp MCP thực tế. Thao tác ghi
đã chạy trước khi phản hồi bị mất. Lần thử lại là yêu cầu mới có (ID 4) và cùng
khóa thao tác, vì vậy máy chủ trả về kết quả ban đầu thay vì thêm một
tác vụ thứ hai. `-32001` là mã lỗi timeout của chính Python SDK, không phải lỗi đặc tả.

## Chạy bài thực hành tiêm lỗi

Mẫu dùng hai tệp SQLite: một tệp đại diện cho kho thao tác, tệp còn lại
đại diện cho hệ thống phiếu bên ngoài. Không có giao dịch nào bao trùm
cả hai tệp. Lỗi được tiêm vào sau khi phiếu được ghi nhận nhưng trước khi
sidecar ghi lại trạng thái hoàn tất.

Phương thức Python trực tiếp chấp nhận `caller_id` làm đại diện cho ngữ cảnh máy chủ
đã xác thực. Đừng thêm `caller_id` vào lược đồ đầu vào MCP do mô hình kiểm soát
.

Hãy dự đoán kết quả trước khi chạy các bài kiểm thử:

| Luồng xử lý | Kết quả sau lần thử lại | Số lượng phiếu |
| --- | --- | --- |
| Thử lại mù quáng | Tạo `T-0002` sau khi mất phản hồi cho `T-0001` | 2 |
| Thử lại có bảo vệ | Tìm và trả về `T-0001` | 1 |

Cài đặt Python 3.13 cùng mô-đun tiêu chuẩn `sqlite3` mô-đun. Từ thư mục
gốc của kho lưu trữ, hãy chạy:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Trên Windows, các lệnh tương tự cũng chạy được trong PowerShell; nếu cần, hãy thay
`python` bằng `py -3.13`. Lệnh kết thúc bằng `Ran 6 tests` và `OK`.
Lệnh tạo các tệp SQLite tạm thời rồi xóa chúng sau khi chạy kiểm thử.

Nếu không tìm thấy Python, hãy cài đặt Python 3.13 rồi mở lại cửa sổ dòng lệnh. Nếu lệnh
báo `No module named 'sqlite3'`, hãy dùng bản cài đặt Python
có SQLite. Nếu không tìm thấy kiểm thử nào, hãy kiểm tra xem thư mục hiện tại của bạn có phải là
`08-BestPractices/reliability-sidecars/python` hay không, rồi chạy lại lệnh.

Sáu bài kiểm thử cho thấy rằng:

1. thử lại mù quáng sẽ tạo ra bản sao;
2. khi mất phản hồi rồi khởi động lại, một phiếu sẽ được khôi phục từ yêu cầu nhận quyền sở hữu đã lưu bền vững;
3. thử lại đã xác minh sẽ dùng lại kết quả đã lưu;
4. dữ liệu đầu vào đã thay đổi hoặc bằng chứng bên ngoài mâu thuẫn sẽ bị từ chối;
5. yêu cầu nhận quyền sở hữu đã tồn tại nhưng không có bằng chứng bên ngoài thì sẽ dừng an toàn; và
6. các yêu cầu nhận quyền sở hữu đồng thời chỉ cho phép một bên sở hữu, mà không làm thoái lui kết quả đã xác minh.

Mở ví dụ:

- [Bản triển khai Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Các bài kiểm thử xác định](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Theo dõi `test_guarded_retry_reconciles_after_response_loss` trong tệp kiểm thử:
xác định vị trí lời gọi đầu tiên bị mất phản hồi, vị trí sidecar đã khởi động lại
dùng lại khóa, cùng các xác nhận về số lượng phiếu và trạng thái cuối cùng. Hãy so sánh
với `test_naive_retry_repeats_a_committed_effect`. Sau đó giải thích vì sao một
khóa mới cho cùng hành động sẽ vô hiệu hóa cơ chế bảo vệ.

Kiểm tra phần giải thích của bạn: lời gọi đầu tiên để lại một bản ghi `claimed` bền vững
sau khi phiếu được tạo. Sidecar đã khởi động lại tìm phiếu bằng
cùng khóa, trả về `T-0001`và ghi lại `verified`; số lượng phiếu vẫn là
một. Khóa mới xác định một thao tác khác và không thể khôi phục yêu cầu nhận quyền sở hữu đó.

Bây giờ hãy theo dõi `test_existing_claim_without_evidence_does_not_repeat_effect` và
`test_same_key_with_different_input_is_rejected`. Với mỗi trường hợp, hãy ghi lại
trạng thái đã lưu hoặc dữ liệu đầu vào đã thay đổi, ngoại lệ được đưa ra và việc có tạo
phiếu thứ hai hay không. So sánh ghi chú của bạn với các xác nhận: yêu cầu nhận quyền sở hữu chưa rõ kết quả
sẽ đưa ra `OperationInProgress`, dữ liệu đầu vào đã thay đổi sẽ đưa ra `OperationKeyConflict`,
và không trường hợp nào trong số đó cho phép tạo thêm phiếu. Bài kiểm thử xung đột cũng
kiểm tra rằng bằng chứng bên ngoài không khớp sẽ đưa ra `ReconciliationConflict`.

Cuối cùng, hãy phác thảo cách thao tác ghi của riêng bạn có thể tra cứu bản ghi của đích
theo khóa thao tác. Nếu đích không thể xác định liệu hành động đã được
cam kết hay chưa, hãy mô tả cách bạn sẽ thông báo kết quả chưa rõ cho một
người vận hành thay vì phỏng đoán.

Ví dụ cố ý không đề cập đến các hợp đồng thuê cho yêu cầu nhận quyền sở hữu cũ. Chính sách
tiếp quản trong môi trường sản xuất cần có hợp đồng thuê với thời hạn giới hạn, chuyển quyền sở hữu nguyên tử và một bước kiểm tra bên ngoài khác
trước khi thực thi.

## Bản triển khai tùy chọn của cộng đồng

Agent Enhancer Utilities là một bản triển khai cộng đồng của
mẫu ở cấp ứng dụng này. Bộ lập kế hoạch của nó chọn cách tiếp cận khôi phục, còn
điểm kiểm tra ghi lại trạng thái yêu cầu nhận quyền sở hữu và kết quả chưa rõ. Công cụ miền hoặc máy chủ MCP
vẫn thực hiện và xác minh hành động thực tế. Dịch vụ này không thuộc
đặc tả MCP và không bắt buộc phải dùng trong bài học này.

| Khái niệm trong bài học | Thành phần của Agent Enhancer | Giới hạn quan trọng |
| --- | --- | --- |
| Kế hoạch khôi phục | `workflow-guard-planner` | Không gọi công cụ miền |
| Nhận quyền sở hữu và khôi phục | `workflow-checkpoint` | `external_proof` vẫn `false` |
| Phát lại chính xác sidecar | `lab.invoke_tool` | Dùng khóa idempotency riêng |
| Xác minh hành động thực tế | Tìm kiếm ở đích/đọc lại | Do MCP miền quản lý |

Để thử lại chính xác một lần gọi sidecar, `lab.invoke_tool` chấp nhận một khóa bên ngoài
`idempotency_key`. Khóa đó xác định lần gọi sidecar; nó không phải là
khóa nghiệp vụ `operation_key` được dùng cho phiếu.

Hợp đồng công khai có gắn thẻ và ví dụ tùy chọn có kết nối mạng có tại
đây:

- [Hợp đồng Sidecar về độ tin cậy v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Ví dụ về bộ lập kế hoạch và miền giả lập](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Các liên kết này minh họa mẫu ứng dụng. Chúng không khẳng định rằng
dịch vụ được lưu trữ tuân thủ MCP `2026-07-28`, và trạng thái điểm kiểm tra không bao giờ được tính
là bằng chứng bên ngoài về phiếu.

## Danh sách kiểm tra cho môi trường sản xuất

- [ ] Tạo và lưu khóa thao tác trước lần thử đầu tiên gọi hệ thống bên ngoài.
- [ ] Ràng buộc khóa với bên gọi, phiên bản công cụ và giá trị băm của dữ liệu đầu vào đã chuẩn hóa.
- [ ] Từ chối dữ liệu đầu vào đã thay đổi khi dùng khóa hiện có.
- [ ] Chỉ cho phép một bên sở hữu bằng thao tác nguyên tử trên kho lưu trữ dùng chung.
- [ ] Chuyển tiếp khóa cho nhà cung cấp phía sau khi nhà cung cấp hỗ trợ idempotency.
- [ ] Đối soát các kết quả chưa rõ trước khi thực hiện thao tác ghi khác.
- [ ] Lưu giữ kết quả đã xác minh và bằng chứng trong toàn bộ khoảng thời gian thử lại.
- [ ] Dừng để xem xét khi không thể xác định an toàn kết quả bên ngoài.

## Tóm tắt và các bước tiếp theo

Hết thời gian chờ khiến kết quả của thao tác ghi không rõ. Hãy giữ nguyên khóa thao tác,
xác minh bản ghi ở đích và dừng lại nếu thiếu bằng chứng hoặc có mâu thuẫn. Ví dụ cục bộ
minh họa cách khôi phục ở cấp ứng dụng, chứ không phải một điểm cuối MCP
hay một bản triển khai hoàn chỉnh cho môi trường sản xuất.

Trước đó: [Các phương pháp hay nhất khi phát triển MCP](../README.md).
Tiếp theo: [Nghiên cứu điển hình](../../09-CaseStudy/README.md).

## Tài liệu tham khảo

- [Đặc tả MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` hướng dẫn về công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Phần mở rộng MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` đăng ký theo dõi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` hủy](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Đặc tả JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
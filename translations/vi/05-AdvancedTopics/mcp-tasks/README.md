# Phần mở rộng Tasks: trả về một task, không phải promise

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Một số lệnh gọi công cụ mất nhiều thời gian hơn mức khách nên chờ. Với phần mở rộng Tasks,
máy chủ có thể phản hồi một `tools/call` bằng tay cầm task thay vì
một kết quả. Khách lưu tay cầm đó, ngắt kết nối rồi hỏi lại sau.
Khách vẫn có thể hỏi lại sau khi khởi động lại.

Hãy hình dung task như phiếu gửi áo ở phòng giữ đồ. Bạn gửi áo và nhận
phiếu thay vì chờ ở quầy. Bạn có thể rời đi, quay lại chỉ với
phiếu rồi hỏi áo đã sẵn sàng chưa. Tuy nhiên, phiếu không chứng minh
áo là của bạn, nên nhân viên vẫn kiểm tra danh tính của bạn.

> [!IMPORTANT]
> Tasks là một **phần mở rộng**, chính thức của MCP, không thuộc giao thức cốt lõi. Trang
> [tổng quan về các phần mở rộng](https://modelcontextprotocol.io/extensions/overview)
> liệt kê phần này là **Beta**, trên lộ trình đưa vào Core (được kiểm tra ngày 2026-12-04; trang này
> không nêu ngày chuyển giai đoạn). Khách và máy chủ chỉ sử dụng tính năng này sau khi
> thương lượng bật nó. Python SDK 2.3.0 không có triển khai Tasks tích hợp sẵn.
> Các loại task duy nhất của SDK là những loại thử nghiệm cũ hơn từ 2025-11-25. Phòng thực hành này
> tự triển khai hợp đồng wire của phần mở rộng bằng các hook mở rộng của SDK:
> ở `Extension` và `MethodBinding` ở phía máy chủ, còn `ClientExtension`
> và `ResultClaim` ở phía khách.

## Mục tiêu học tập

- Bật tùy chọn sử dụng `io.modelcontextprotocol/tasks` cho mỗi yêu cầu và chứng minh rằng
  máy chủ không bao giờ dùng Tasks với khách chưa bật tùy chọn.
- Xử lý cả hai dạng kết quả từ một công cụ: một kết quả `CallToolResult` tức thì
  và một `CreateTaskResult` với `resultType: "task"`.
- Lưu tay cầm task, khởi động lại khách và máy chủ, rồi thăm dò cùng
  tay cầm đó cho đến khi hoàn tất bằng `tasks/get`.
- Tuân thủ khoảng thời gian gợi ý `pollIntervalMs`của máy chủ và dùng backoff
  có jitter khi máy chủ không gợi ý khoảng thời gian.
- Trả lời yêu cầu đầu vào giữa chừng của một task bằng `tasks/update`.
- Đọc kết quả và lỗi ở trạng thái cuối, đồng thời xem `tasks/cancel` là một yêu cầu
  chứ không phải sự đảm bảo.
- Từ chối tay cầm task đối với người gọi khác.
- Áp dụng các quy tắc thương lượng phần mở rộng chung từ SEP-2133 cho mọi
  phần mở rộng, không chỉ Tasks.

## Điều kiện tiên quyết

Hoàn thành bài học về [yêu cầu không trạng thái](../../03-GettingStarted/17-stateless-core/README.md),
[yêu cầu nhiều lượt trao đổi](../../03-GettingStarted/18-multi-round-trip/README.md),
và [các tính năng giao thức nâng cao](../mcp-protocol-features/README.md). Bài học về
nhiều lượt trao đổi giải thích `inputRequests` và `inputResponses`, những tính năng được
Tasks sử dụng lại.

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [lời giải Python](solution/python/README.md) |

Không cần tài nguyên đám mây hoặc thông tin xác thực mô hình. Bản minh họa sử dụng
vận chuyển stdio. Các bài kiểm thử cũng chạy máy chủ qua Streamable HTTP, trong
bộ nhớ, với hai khách minh họa. Dành khoảng 60 đến 75 phút.

## Khi nào nên dùng task

Một số tính năng MCP xử lý tình huống "việc này mất thời gian". Chúng trả lời những
câu hỏi khác nhau.

| Cơ chế | Câu hỏi được trả lời | Thời gian tồn tại |
| --- | --- | --- |
| Thông báo tiến độ | "Yêu cầu này đang tiến triển thế nào?" | Chỉ trong khi luồng phản hồi của yêu cầu còn mở. Xem [các tính năng giao thức nâng cao](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Đăng ký theo dõi | "Báo cho tôi khi danh mục thay đổi." | Chỉ trong khi một `subscriptions/listen` luồng còn mở. Xem [đăng ký theo dõi](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Tôi sẽ hỏi lại sau." | Máy chủ giữ trạng thái của task nên trạng thái vẫn còn sau khi ngắt kết nối, cho đến khi TTL hết hạn. |
| Khóa idempotency hoặc khóa thao tác | "Bạn đã thực hiện việc này chưa?" | Miễn là ứng dụng của bạn lưu khóa đó. Đây là lựa chọn thiết kế ứng dụng, không phải tính năng MCP. |

Khóa idempotency ngăn lệnh gọi được thử lại thực hiện lặp lại một tác dụng phụ. Mã
ID công việc mà một công cụ trả về dưới dạng văn bản chỉ là nội dung trong kết quả thông thường. Trong cả hai
trường hợp, một khách MCP tổng quát không thể thăm dò kết quả, và máy chủ không bao giờ
trả về `resultType: "task"`. Với Tasks, chính giao thức định nghĩa
tay cầm, phương thức thăm dò, trao đổi đầu vào và các trạng thái cuối, vì vậy
bất kỳ khách nào hỗ trợ phần mở rộng đều có thể theo dõi task.

## Thương lượng một phần mở rộng

Các phần mở rộng tuân theo cùng quy tắc bất kể bạn sử dụng phần mở rộng nào. Trang
[quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
nêu rằng:

- Định danh phần mở rộng **PHẢI** tuân theo quy tắc đặt tên `_meta` khóa, với một
  tiền tố bắt buộc. Một định danh như `tasks` đứng riêng không hợp lệ.
- Nếu một bên hỗ trợ phần mở rộng còn bên kia thì không, bên hỗ trợ
  PHẢI **hoặc** quay lại hành vi của giao thức cốt lõi hoặc từ chối
  yêu cầu bằng lỗi phù hợp.
- Các phần mở rộng **NÊN** mô tả hành vi dự phòng dự kiến.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) bổ sung quy định rằng
tiền tố của nhà cung cấp **NÊN** là tên miền đảo ngược, chẳng hạn như
`io.modelcontextprotocol` hoặc `com.example`. Các phần mở rộng chính thức dùng tiền tố
`io.modelcontextprotocol` .

Trong phiên bản 2026-07-28 không có bước bắt tay, nên việc thương lượng diễn ra trên mỗi yêu cầu.
Khách khai báo phần mở rộng trong trường `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Máy chủ quảng bá cùng định danh trong trường `capabilities.extensions` của
kết quả `server/discover` của nó. Giá trị `{}` có nghĩa là "được hỗ trợ, không có thiết lập nào."

Phòng thực hành này mô tả cách dự phòng như sau:

| Khách không khai báo Tasks và gọi... | Máy chủ... | Lý do |
| --- | --- | --- |
| `generate_report` | Chạy báo cáo đồng bộ và trả về kết quả hoàn chỉnh thông thường. | Chuyển về hành vi cốt lõi là khả thi, nên máy chủ có thể suy giảm chức năng một cách an toàn. |
| `generate_report` với `require_approval: true` | Trả về lỗi `-32021` với `data.requiredCapabilities.extensions`. | Cần có task để yêu cầu phê duyệt giữa chừng, nên máy chủ phải từ chối yêu cầu. |
| `tasks/get`, `tasks/update`hoặc `tasks/cancel` | Trả về lỗi `-32021`. | Đặc tả Tasks yêu cầu điều này với các khách không khai báo phần mở rộng. |

SDK cũng thực thi quy tắc tiền tố. Định nghĩa một lớp con `Extension` của
với định danh không có tiền tố sẽ phát sinh lỗi `TypeError` ngay khi Python đọc
lớp đó.

## Cách một task hoạt động

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

Task luôn ở một trong năm trạng thái.

| Trạng thái | Trạng thái cuối | Nội dung `tasks/get` bao gồm |
| --- | --- | --- |
| `working` | Không | `pollIntervalMs` khi máy chủ gợi ý |
| `input_required` | Không | `inputRequests`, chứa mọi yêu cầu đang chờ xử lý |
| `completed` | Có | `result`, kết quả của yêu cầu ban đầu, kể cả khi yêu cầu có `isError: true` |
| `failed` | Có | `error`, lỗi JSON-RPC kết thúc task |
| `cancelled` | Có | Không có gì thêm |

## Chạy phòng thực hành

Thiết lập [lời giải Python](solution/python/README.md), rồi chạy lệnh này từ
`solution/python`:

```powershell
python -W error client.py
```

Khách khởi chạy ba tiến trình máy chủ riêng biệt qua stdio. Cả ba dùng
cùng một tệp SQLite. Bạn sẽ thấy kết quả tương tự như sau:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Kết quả | Ý nghĩa |
| --- | --- |
| `protocolVersion` | Khách và máy chủ đã sử dụng 2026-07-28. |
| `withoutExtension` | Không bật tùy chọn sử dụng thì cùng công cụ đó trả về kết quả thông thường. Không có task nào được tạo. |
| `approvalWithoutExtension` | Lệnh gọi không thể hoàn tất nếu thiếu task đã bị từ chối bằng `-32021`. |
| `handle` | Sau khi bật tùy chọn, máy chủ trả về tay cầm task. Khách lưu tay cầm rồi ngắt kết nối. |
| `input requested` | Một khách mới, kết nối với một tiến trình máy chủ mới, thăm dò tay cầm đã lưu và phát hiện task cần được phê duyệt. |
| `resumed` | Sau khi được phê duyệt, task hoàn tất với cùng nội dung báo cáo. |

### Đọc dấu vết trên wire

Một lần chạy qua Streamable HTTP được lưu tại
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Dấu vết cho thấy tám lượt trao đổi: `server/discover`, `tools/call` trả về một
task, bốn lượt `tasks/get` thăm dò, một `tasks/update`, và lượt cuối cùng `tasks/get`.
Mọi yêu cầu đều mang `io.modelcontextprotocol/protocolVersion: 2026-07-28`
trong `_meta`. ID task được thay bằng `<taskId>`. Đây là lượt thăm dò phát hiện
task đang chờ đầu vào:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

Đoạn trích này lược bỏ một số trường, chẳng hạn như `createdAt`, `ttlMs`,
trường `requestedSchema`của yêu cầu gợi ý và trường `_meta`của máy chủ. Lưu ý rằng
`tasks/get` kết quả sử dụng `resultType: "complete"`. Chỉ `CreateTaskResult`
trong `tools/call` sử dụng `"task"`.

Để kiểm tra dấu vết đã commit, hãy chạy `python -W error wire_trace.py --check`
từ `solution/python`.

## Nắm rõ các quy tắc

Các quy tắc này bắt nguồn từ
[đặc tả Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
trừ khi bảng có ghi khác. Các từ khóa khớp chính xác với đặc tả.

| Quy tắc | Từ khóa | Vị trí trong phòng thực hành | Nguồn |
| --- | --- | --- | --- |
| Máy chủ trả về `CreateTaskResult` cho khách không bao gồm phần mở rộng trong yêu cầu đó | **KHÔNG ĐƯỢC** | `intercept_tool_call` kiểm tra các phần mở rộng được khai báo trong yêu cầu trước. | [Thương lượng khả năng][spec-negotiation] |
| Máy chủ trả về `CreateTaskResult` theo quyết định của mình, cho từng yêu cầu | **CÓ THỂ** | `word_count` luôn trả lời ngay lập tức. `generate_report` trả về một task. | [Thương lượng khả năng][spec-negotiation] |
| Khách khai báo đã sẵn sàng xử lý cả `CallToolResult` hoặc `CreateTaskResult` | **PHẢI** | `TasksClientExtension` khai báo `resultType: "task"`. | [Thương lượng khả năng][spec-negotiation] |
| Máy chủ không thể phục vụ khách không khai báo nếu thiếu task thì trả về `-32021` và nêu tên phần mở rộng | **PHẢI** | `require_approval` khi chưa bật tùy chọn | [Thương lượng khả năng][spec-negotiation] |
| `resultType` là `"task"` trên `CreateTaskResult` và không bao giờ xuất hiện trong bất kỳ kết quả nào khác | **PHẢI**, **KHÔNG ĐƯỢC** | Tay cầm sử dụng `"task"`. `tasks/*` kết quả sử dụng `"complete"`. | [Kết quả đa hình][spec-polymorphic] |
| Máy chủ chỉ trả về `CreateTaskResult` sau khi task được tạo bền vững | **KHÔNG ĐƯỢC** | Lệnh chèn SQLite được commit trước khi tay cầm được trả về. | [Tạo task][spec-creation] |
| Khách tôn trọng `pollIntervalMs`, giá trị có thể thay đổi trong khi task đang chạy | **NÊN**, **CÓ THỂ** | `TaskClient.wait` sử dụng khoảng thời gian mới nhất: 250 ms khi đang xử lý, 1000 ms khi chờ đầu vào. | [Thăm dò task][spec-polling] |
| Khách lưu giữ ID task để có thể tiếp tục thăm dò sau khi khởi động lại | **NÊN** | `save_handle` và `load_handle` | [Thăm dò task][spec-polling] |
| Với `input_required`, `inputRequests` chứa mọi yêu cầu đang chờ xử lý | **PHẢI** | `tasks/get` trả về `approval-1` cho đến khi được trả lời. | [Thăm dò task][spec-polling] |
| Khách xem mỗi mục `inputRequests` là tương đương với yêu cầu độc lập tương ứng | **PHẢI** | Chính sách trả lời mặc định, `decline_all`, từ chối mọi thứ mà con người chưa xem xét. | [Yêu cầu cập nhật task][spec-update] |
| Mỗi `inputRequests` khóa là duy nhất trong suốt thời gian tồn tại của task | **PHẢI** | `approval-1` chỉ được phát ra một lần. Khách trả lời mỗi khóa một lần. | [Yêu cầu cập nhật task][spec-update] |
| Máy chủ xác nhận `tasks/update` bằng kết quả trống và bỏ qua các khóa không có yêu cầu nào đang chờ | **PHẢI**, **NÊN** | Các khóa không xác định và lặp lại được xác nhận nhưng không có tác dụng. | [yêu cầu cập nhật tác vụ][spec-update] |
| Việc hủy sử dụng `tasks/cancel`, không bao giờ dùng `notifications/cancelled` | **KHÔNG ĐƯỢC** | `TaskClient.cancel` | [hủy tác vụ][spec-cancel] |
| Sau khi xác nhận hủy, trạng thái có thể vẫn là `working` và có thể kết thúc ở trạng thái khác với `cancelled` | **CÓ THỂ** | Tác vụ đang chạy dừng ở bước tiếp theo. Tác vụ đã hoàn tất vẫn giữ nguyên `completed`. | [hủy tác vụ][spec-cancel] |
| `failed` không bao giờ được dùng cho kết quả công cụ có `isError: true`. Tác vụ thất bại bao gồm `error`và nên bao gồm `statusMessage` | **KHÔNG ĐƯỢC**, **PHẢI**, **NÊN** | là `completed` với `isError`. Lỗi của bộ kết xuất là `failed` với `-32603`. | [lỗi thực thi tác vụ][spec-exec-errors] |
| Với Streamable HTTP, máy khách đặt `Mcp-Name` thành `params.taskId` cho `tasks/get`, `tasks/update`, và `tasks/cancel` | **PHẢI** | Các mô hình yêu cầu đặt `name_param = "taskId"`, vì vậy SDK điền tiêu đề này. | [tiêu đề định tuyến][spec-routing] |
| Một `taskId` không hợp lệ hoặc không xác định trả về `-32602` | **PHẢI** cho `tasks/get`, **NÊN** cho cập nhật và hủy | Cả ba phương thức đều trả về `-32602` "Không thể truy xuất tác vụ: Không tìm thấy tác vụ". | [lỗi giao thức][spec-protocol-errors] |
| Một máy khách không khai báo nhưng gửi `tasks/get`, `tasks/update`, hoặc `tasks/cancel` nhận được `-32021` | **PHẢI** | `_load` gọi `require_client_extension`. | [lỗi giao thức][spec-protocol-errors] |
| ID tác vụ có đủ entropy để bên thứ ba không thể đoán được | **PHẢI** | `secrets.token_urlsafe(32)` | [cân nhắc về bảo mật][spec-security] |
| Máy chủ xác thực và phân quyền cho mọi yêu cầu tác vụ | **PHẢI** | Mỗi tác vụ được lưu cùng chủ sở hữu và chỉ được tải cho chủ sở hữu đó. | [cân nhắc về bảo mật][spec-security] |
| Sau TTL, máy chủ có thể đánh dấu tác vụ là `failed` và xóa tác vụ | **CÓ THỂ** | Lab xóa tác vụ hết hạn và trả về `-32602` "Tác vụ đã hết hạn". | [thăm dò tác vụ][spec-polling] |
| Qua HTTP, máy chủ từ chối một `Mcp-Name` có giá trị không khớp với nội dung phần thân bằng HTTP 400 và `-32020` | **PHẢI** (cốt lõi) | `check_routing_header` | [xác thực máy chủ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Thực hành trong lab này

Đây không phải là yêu cầu của đặc tả. Đây là các thông lệ kỹ thuật
giúp lab an toàn hơn hoặc dễ theo dõi hơn.

- **Cùng một lỗi cho tác vụ của người gọi khác.** Đặc tả yêu cầu
  kiểm tra phân quyền trên mọi yêu cầu tác vụ nhưng không xác định lỗi cho
  người gọi không đúng. Lab trả về cùng lỗi `-32602` "Không tìm thấy tác vụ" như khi
  không tìm thấy tác vụ, để người gọi không thể biết liệu tác vụ của người khác
  có tồn tại hay không.
- **Backoff có jitter.** Khi máy chủ đề xuất một khoảng thời gian, máy khách
  chờ khoảng thời gian đó cộng thêm tối đa 10% jitter ngẫu nhiên, giúp phân tán nhiều
  máy khách. Nếu không có đề xuất, thời gian chờ tăng dần từ 1 giây đến tối đa 30
  giây.
- **`Mcp-Name` xác thực cho `tasks/*`.** Bảng tiêu đề cốt lõi liệt kê
  `Mcp-Name` chỉ cho `tools/call`, `resources/read`, và `prompts/get`, và
  SDK chỉ kiểm tra các phương thức đó. Vì đặc tả Tasks yêu cầu máy khách
  gửi `Mcp-Name` để định tuyến, lab áp dụng quy tắc Xác thực máy chủ cốt lõi
  cũng cho `tasks/*` để bộ định tuyến và máy chủ không bao giờ bất đồng về
  yêu cầu đang nhắm đến tác vụ nào.
- **Worker lười.** Báo cáo mô phỏng tiến thêm một bước mỗi lần
  tác vụ được tải, dựa trên đồng hồ. Điều này giúp các bài kiểm thử có tính xác định.
  Máy chủ thực tế chạy công việc ở chế độ nền hoặc trong hàng đợi.
- **Lưu trữ SQLite.** SQLite là đủ để chứng minh tác vụ vẫn tồn tại sau khi
  khởi động lại. Một triển khai có nhiều phiên bản máy chủ cần bộ nhớ dùng chung,
  hoặc định tuyến theo `Mcp-Name` đến phiên bản đang giữ tác vụ.
- **Principal cục bộ trên stdio.** Stdio không có xác thực, vì vậy mọi tác vụ
  stdio đều thuộc về người dùng cục bộ. Qua HTTP, tác vụ thuộc về
  người gọi đã xác thực.
- **Mã thông báo demo cố định.** Các bài kiểm thử HTTP chấp nhận `alice-token` và
  `bob-token`. Máy chủ thực tế xác thực mã thông báo do máy chủ ủy quyền
  cấp.

> [!WARNING]
> ID tác vụ không chứng minh rằng người gọi được phép xem tác vụ đó. Đặc tả
> cho phép máy chủ coi ID tác vụ là mã thông báo bearer cho trạng thái mà máy chủ lưu trữ, nhưng
> vẫn yêu cầu kiểm tra xác thực và phân quyền trên mọi yêu cầu
> tác vụ. Gắn mỗi tác vụ với người gọi đã tạo ra tác vụ đó.

## Tìm hiểu máy chủ

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) định nghĩa một lớp tiện ích mở rộng.
`intercept_tool_call` chạy trước khi SDK xử lý công cụ theo cách thông thường, vì vậy nó có thể
chọn dạng kết quả:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` đăng ký `tasks/get`, `tasks/update`, và `tasks/cancel` dưới dạng
`MethodBinding` các đối tượng mà SDK chỉ phục vụ ở phiên bản giao thức
2026-07-28. Mọi phương thức tác vụ đều tải tác vụ theo cùng thứ tự sau:

1. Kiểm tra rằng `Mcp-Name` khớp với `params.taskId` trên HTTP.
2. Kiểm tra rằng yêu cầu này đã khai báo tiện ích mở rộng.
3. Chỉ tải tác vụ cho người gọi sở hữu tác vụ đó.
4. Xóa tác vụ và trả về lỗi nếu TTL của nó đã hết.
5. Tiến hành công việc mô phỏng đến thời điểm hiện tại.

`tasks/cancel` chỉ ghi nhận ý định. Tác vụ đang chạy dừng tại ranh giới
bước tiếp theo. Tác vụ đang chờ đầu vào không có công việc nào đang thực hiện, vì vậy nó được
hủy ngay lập tức. Tác vụ đã kết thúc giữ nguyên trạng thái cuối.

Lab không triển khai `tasks/result` hoặc `tasks/list`. Chúng thuộc về
API tác vụ thử nghiệm cũ hơn và không có trong tiện ích mở rộng này.

## Tìm hiểu máy khách

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) cung cấp cho bạn hai cách sử dụng tác vụ.

- **Trong suốt.** `TasksClientExtension` khai báo tiện ích mở rộng và yêu cầu
  kết quả bằng `resultType: "task"`. `Client.call_tool` sau đó thăm dò tác vụ
  cho bạn và trả về `CallToolResult`cuối cùng, để mã của bạn trông giống như
  một lệnh gọi không sử dụng tác vụ.
- **Tường minh.** `session.call_tool(..., allow_claimed=True)` trả về
  handle thô. Lưu nó lại, rồi sau đó truyền cho `TaskClient.wait`, phương thức này thăm dò, trả lời
  mỗi yêu cầu đầu vào đúng một lần và trả về trạng thái cuối.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` chuyển một tác vụ ở trạng thái cuối thành kết quả mà `tools/call` sẽ
trả về. Nó phát sinh `MCPError` cho `failed` và `TaskCancelledError` cho
`cancelled`.

> [!NOTE]
> Bản demo tự động chấp thuận yêu cầu đầu vào để có thể chạy mà không cần
> bạn. Trong một host thực tế, hãy hiển thị yêu cầu lấy thông tin cho một người, như cách bạn sẽ làm với một yêu cầu
> trực tiếp `elicitation/create` . Tác vụ không phải là kênh có mức độ tin cậy cao hơn.

## Xác minh hành vi

Từ [`solution/python`](solution/python/README.md), chạy 21 bài kiểm thử trong
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Hầu hết bài kiểm thử cũng kiểm tra một trường hợp phủ định, nên chúng sẽ thất bại vì đúng lý do nếu
hành vi bị lỗi.

| Bài kiểm thử | Điều được chứng minh |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Nếu không chọn tham gia, lệnh gọi trả về kết quả hoàn chỉnh và kho tác vụ vẫn trống. Cùng lệnh gọi đó khi chọn tham gia sẽ tạo một tác vụ. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, và `tasks/cancel` từ máy khách không khai báo trả về `-32021` và nêu tên tiện ích mở rộng. Lệnh hủy bị từ chối không có tác dụng. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Lệnh gọi không thể chạy nếu không có tác vụ sẽ bị từ chối và không tạo tác vụ nào. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` quảng bá tiện ích mở rộng ở phiên bản 2026-07-28. Mã định danh không có tiền tố sẽ bị từ chối. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Máy khách đã chọn tham gia nhận kết quả ngay lập tức từ `word_count` và nhận một tác vụ từ `generate_report`. Đối số không hợp lệ trả về lỗi công cụ, không phải tác vụ. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` trả về kết quả cuối cùng của một tác vụ. |
| `test_task_survives_client_and_server_restart` | Một máy chủ mới và một máy khách mới dùng cùng tệp SQLite tiếp tục handle đã lưu cho đến khi hoàn tất. Handle đã lưu không chứa chủ sở hữu. Kho trống trả về "Không tìm thấy tác vụ". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Khi tắt jitter và dùng đồng hồ giả, máy khách chờ chính xác các khoảng thời gian được đề xuất (250 ms, sau đó 1000 ms khi chờ đầu vào). Mỗi `tasks/*` yêu cầu đều mang ID tác vụ trong `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Thực hành: jitter chỉ cộng thêm thời gian và không vượt quá 10%. Nếu không có đề xuất, thời gian chờ tăng gấp đôi đến tối đa 30 giây. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Một `Mcp-Name` không đúng hoặc bị thiếu sẽ trả về HTTP 400 và `-32020`. Giá trị đúng trả về tác vụ. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` trả lời `approval-1`, rồi tác vụ tiếp tục và hoàn tất. Các khóa không xác định và lặp lại bị bỏ qua. |
| `test_declined_input_completes_with_tool_error_not_failed` | Một phê duyệt bị từ chối kết thúc ở trạng thái `completed` với `isError: true`, không phải `failed`. |
| `test_completed_task_carries_the_tool_result` | Tác vụ đã hoàn tất mang theo kết quả công cụ. Tác vụ đang chạy chưa có kết quả. |
| `test_failed_task_carries_the_json_rpc_error` | Tác vụ thất bại mang theo `-32603` và thông báo trạng thái. `final_result` phát sinh lỗi đó. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Sau khi xác nhận hủy, tác vụ vẫn ở trạng thái `working`. Nó chỉ `cancelled` sau bước tiếp theo. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Hủy tác vụ đã kết thúc sẽ giữ nguyên trạng thái `completed`. Tác vụ đang chờ đầu vào bị hủy ngay lập tức. |
| `test_different_principal_is_denied_the_handle` | Một người gọi khác có ID tác vụ hợp lệ nhận được "Không tìm thấy tác vụ" từ cả ba phương thức tác vụ. Tác vụ của chủ sở hữu vẫn hoàn tất. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID tác vụ không xác định và đã hết hạn trả về `-32602`, và tác vụ hết hạn sẽ bị xóa. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Dấu vết đã xác nhận gửi 2026-07-28 trong mọi yêu cầu. Phiên bản bị hạ cấp hoặc `Mcp-Name` bị thiếu đều được phát hiện. |
| `test_fresh_capture_matches_the_committed_trace` | Bản ghi mới khớp với dấu vết đã xác nhận. |
| `test_documented_client_resumes_in_new_processes` | `client.py` chạy trong các tiến trình con thực, in báo cáo đã trình bày trước đó và xóa thư mục trạng thái. |

## Khắc phục sự cố

| Triệu chứng | Nguyên nhân và cách khắc phục |
| --- | --- |
| `-32021` "Máy khách không khai báo tiện ích mở rộng bắt buộc" | Yêu cầu không khai báo `io.modelcontextprotocol/tasks`. Truyền `extensions=[TasksClientExtension()]` cho `Client`. Việc khai báo áp dụng cho từng yêu cầu, vì vậy mọi yêu cầu tác vụ đều phải bao gồm nó. |
| `-32602` "Không thể truy xuất tác vụ: Không tìm thấy tác vụ" | ID không đúng, tác vụ thuộc về người gọi khác, hoặc máy chủ được khởi chạy với một `--db` tệp khác. |
| `-32602` "Không thể truy xuất tác vụ: Tác vụ đã hết hạn" | TTL 15 phút của tác vụ đã hết. Hãy bắt đầu một tác vụ mới. |
| HTTP 400 với `-32020` | `Mcp-Name` không khớp với `params.taskId`. Gửi các mô hình yêu cầu tác vụ từ `client.py`, chúng sẽ tự đặt tiêu đề cho bạn. |
| `UnexpectedClaimedResult` | Bạn đã gọi `session.call_tool` trên kết quả tác vụ mà không có `allow_claimed=True`. Hãy dùng `Client.call_tool`, hoặc truyền `allow_claimed=True` và tự xử lý handle. |
| `test_fresh_capture_matches_the_committed_trace` gặp lỗi sau khi nâng cấp SDK | Bản ghi dấu vết lưu tên và phiên bản ứng dụng khách của SDK. Hãy tạo lại bằng `python -W error wire_trace.py` và xem lại phần diff. |

## Nội dung được thay thế

Đặc tả ngày 2025-11-25 có một
[tiện ích tác vụ thử nghiệm](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
trong giao thức lõi. Tiện ích này dùng một `task` tham số trong yêu cầu, một phương thức
`tasks/result` chặn, và `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) đã chuyển
tác vụ sang tiện ích mở rộng này và thay đổi thiết kế:

- Máy chủ quyết định với mỗi yêu cầu xem có trả về một tác vụ hay không. Ứng dụng khách chỉ
  khai báo rằng nó có thể xử lý tác vụ.
- `tasks/get` trả về kết quả cuối cùng ngay trong phản hồi, vì vậy không có `tasks/result`.
- Không có `tasks/list`, nên một bên gọi không thể phát hiện
  tác vụ của bên gọi khác.
- Đầu vào trong quá trình thực thi sử dụng `inputRequests` và `tasks/update`cùng các cấu trúc
  như yêu cầu nhiều vòng trao đổi.

Tiện ích mở rộng này không tương thích trên dây với phiên bản thử nghiệm. Đừng
sao chép các phiên bản `tasks/result` hoặc `tasks/list` ví dụ cũ vào một bản triển khai hiện tại.
Máy chủ của bài thực hành này trả lời cả hai phương thức bằng `-32601` Method
not found.

Bài thực hành này là phần tiếp nối thực hành của đoạn Tasks trong
[các tính năng giao thức nâng cao](../mcp-protocol-features/README.md#logging-and-extensions),
không cố ý quảng bá Tasks. Đối với các tiện ích mở rộng Beta khác, hãy xem
[các tiện ích mở rộng Beta](../mcp-beta-extensions/README.md).

## Hạn chế

Các phần này chưa được kiểm nghiệm. Hãy xem chúng là **UNVERIFIED**.

- Các ngôn ngữ khác. Tài liệu ở đây chỉ mô tả giải pháp Python.
- OAuth, TLS và trình lắng nghe mạng thực. Các bài kiểm tra HTTP sử dụng một
  transport ASGI trong bộ nhớ và các token demo cố định.
- `notifications/tasks` qua `subscriptions/listen`. Máy chủ **MAY** đẩy
  trạng thái tác vụ theo cách này, nhưng bài thực hành này chỉ thăm dò.
- Giới hạn tốc độ ở phía máy chủ đối với các ứng dụng khách thăm dò nhanh hơn
  `pollIntervalMs`.
- Định tuyến theo `Mcp-Name` trên nhiều phiên bản máy chủ.
- Các `-32601` phản hồi cho `tasks/result` và `tasks/list` đã được kiểm tra
  bằng yêu cầu thủ công, không phải bằng bài kiểm tra.

## Nguồn gốc tài liệu

- [Tổng quan về tiện ích mở rộng Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  và [tổng quan về tiện ích mở rộng](https://modelcontextprotocol.io/extensions/overview),
  nêu giai đoạn Beta. Các giai đoạn được định nghĩa trong
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Đặc tả Tasks và lược đồ, được ghim vào `modelcontextprotocol/ext-tasks`
  bản commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  và
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: tiện ích mở rộng Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  và [SEP-2133: Tiện ích mở rộng](https://modelcontextprotocol.io/seps/2133-extensions).
- Các trang Core ngày 2026-07-28:
  [thương lượng tiện ích mở rộng](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [mã lỗi](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  và [xác thực máy chủ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel đã cài đặt): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` xử lý),
  `mcp/server/request_state.py` (`authenticated_principal`), và
  `mcp_types/_types.py` (các loại tác vụ chỉ có trong phiên bản 2025-11-25).

Quay lại [lộ trình học tập mô-đun](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
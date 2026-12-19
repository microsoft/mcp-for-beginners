# Xây dựng agent được lưu trữ bằng Foundry Toolbox

**Tùy chọn – cần đám mây.** Bài học này không thuộc lộ trình miễn phí dành cho người mới bắt đầu.

**Giai đoạn 5 · Nâng cao · Tùy chọn.** **Thời gian ước tính:** 60–90 phút,
không bao gồm thời gian cấp phát tài nguyên đám mây. **Điều kiện tiên quyết:**
[Foundry Toolbox là gì?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(bài học 3.16) và
[Tích hợp MCP với agent Foundry](../mcp-foundry-agent-integration/README.md)
(bài học 5.13).

> [!WARNING]
> **Cần Azure (và tài nguyên trả phí).** Bạn cần đăng ký Azure, một
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project có toolbox và một model đã triển khai. Các tài nguyên này có thể phát sinh chi phí
> trong thời gian chúng tồn tại. Nếu bạn đang theo lộ trình miễn phí dành cho người mới bắt đầu, hãy bỏ qua bài học này;
> không có nội dung nào về sau trong khóa học phụ thuộc vào bài học này. Khi hoàn tất, hãy làm theo hướng dẫn
> [Dọn dẹp sau khi hoàn tất](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lưu ý về endpoint được lưu trữ:** Mục tiêu đó áp dụng cho mã cục bộ và
công cụ của khóa học này, không áp dụng cho dịch vụ được lưu trữ của Microsoft. Bài học này không xác nhận phiên bản MCP mà endpoint Foundry Toolbox được lưu trữ sử dụng, và khóa học chưa
kiểm tra endpoint đó với
Endpoint đó chưa được kiểm tra với `2026-07-28`. Các ví dụ ở đây gọi toolbox
thông qua thư viện agent của Microsoft, vì vậy chúng không in ra phiên bản giao thức.
Trước khi dựa vào bất kỳ `2026-07-28` hành vi nào, hãy kiểm tra
[tài liệu Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
và chạy
[tập lệnh liệt kê của bài học 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
để in ra phiên bản mà toolbox của bạn thương lượng. Theo dõi tiến độ tại
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Bạn sẽ học được gì

Sau khi hoàn thành bài học này, bạn sẽ có thể:

- Chạy agent được lưu trữ bằng Python hoặc .NET, lấy các công cụ từ một
  toolbox.
- Chứng minh rằng `require_approval=always` tự nó không ngăn cuộc gọi công cụ, đồng thời
  thêm bước kiểm tra phê duyệt ở phía bên gọi để hỏi người dùng trước.
- Ghim agent vào một phiên bản toolbox và giải thích cách thức quảng bá phiên bản.
- Giải thích khi nào nên bật tìm kiếm công cụ cho toolbox lớn.
- Mô tả cách toolbox đăng nhập vào công cụ phía sau thay cho người dùng.

## Toolkit, Toolbox và cầu nối là những thứ khác nhau

**Foundry Toolkit** là tiện ích mở rộng VS Code có thể tạo mã khởi đầu cho một
toolbox. **Foundry Toolbox** là endpoint MCP được quản lý mà bài học này sử dụng. Còn
**cầu nối MCP** trong [bài học 5.13](../mcp-foundry-agent-integration/README.md) là
một mẫu trong khóa học, trong đó mã của bạn chuyển các công cụ MCP cho agent. Xem
[bảng so sánh](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
và các mục trong bảng thuật ngữ về
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) và
[cầu nối MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Cách các ví dụ hoạt động cùng nhau

Mỗi ví dụ có hai chương trình:

- Một **agent được lưu trữ** cung cấp giao thức Responses trên
  `http://localhost:8088`. Nó kết nối với toolbox của bạn qua MCP bằng token Microsoft Entra và cho phép model chọn công cụ.
  Nó kết nối với toolbox bằng token Microsoft Entra và cho phép model chọn công cụ.
- Một chương trình **bên gọi** nhỏ gửi câu hỏi đến agent. Khi agent muốn
  chạy một công cụ cần phê duyệt, bên gọi hiển thị tên công cụ và
  các đối số rồi hỏi bạn `y/N` trước khi bất cứ thứ gì được chạy.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Mô tả bằng văn bản:* bạn hỏi bên gọi một câu hỏi, rồi bên gọi gửi câu hỏi đó đến
agent được lưu trữ. Agent liệt kê các công cụ của toolbox. Khi model chọn một
công cụ cần phê duyệt, agent trả về yêu cầu phê duyệt thay vì
gọi công cụ. Bên gọi hiển thị tên công cụ và các đối số rồi hỏi bạn `y`.
Bên gọi gửi câu trả lời của bạn trở lại trong cùng cuộc hội thoại. Agent gọi công cụ
chỉ khi bạn đã phê duyệt; nếu không, agent sẽ trả lời mà không dùng công cụ.

| Ngôn ngữ | Agent được lưu trữ | Bên gọi | Kiểm tra phê duyệt |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Hướng dẫn thiết lập và chạy có trong [README của Python](python/README.md) và
[README của .NET](dotnet/README.md).

## Việc phê duyệt là trách nhiệm của mã bạn

Trong toolbox, bạn có thể đánh dấu một công cụ là `require_approval=always`
([Định cấu hình require_approval trên một công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Thiết lập đó là **siêu dữ liệu**. Endpoint MCP của toolbox **không chặn**
`tools/call` việc gọi công cụ đó, vì vậy agent vẫn có thể gọi nó mà không cần ai được
hỏi. Câu như "luôn hỏi trước" trong lời nhắc hệ thống cũng không
thực thi được điều gì. Mã chạy agent phải tạm dừng, hỏi
người dùng và chỉ tiếp tục sau khi nhận được câu trả lời đồng ý. Xem
[Thực thi phê duyệt công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Các framework agent có hỗ trợ, nhưng bản thân chúng không phải bước kiểm tra:

- Trong Python, `FoundryToolbox` đọc `require_approval` siêu dữ liệu
  của công cụ khi bạn không thiết lập `approval_mode`, và chuyển lệnh gọi công cụ đó thành một
  `mcp_approval_request`.
- Trong .NET, `AddFoundryToolboxes` bao bọc `always` các công cụ để chúng tạo ra một
  yêu cầu phê duyệt thay vì chạy.

Cả hai chỉ **tạo** yêu cầu. Vẫn cần có thứ gì đó hiển thị yêu cầu cho một người
và gửi câu trả lời trở lại. Trong các ví dụ này, đó là bên gọi, còn quyết định
được thực hiện bằng một hàm nhỏ mà bạn có thể kiểm thử:

- Hàm chỉ phê duyệt khi bạn nhập `y` hoặc `yes`.
- Hàm **từ chối** mọi nội dung khác, kể cả dòng trống.
- Hàm **từ chối** khi không có ai để hỏi (ví dụ như khi đầu vào được chuyển qua pipe hoặc
  chương trình chạy trong CI).
- Hàm **từ chối** yêu cầu chưa nhận được, hoặc yêu cầu thiếu tên công cụ hay có
  đối số không phải là một đối tượng JSON.
- Hàm gửi câu trả lời dưới dạng `mcp_approval_response` với giá trị
  `approval_request_id`tương ứng, trong cùng cuộc hội thoại (`previous_response_id`).

Python (`approval.py`, bản rút gọn; phiên bản đầy đủ cũng in ra lý do từ chối):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) tuân theo các quy tắc tương tự trong `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Không tắt tính năng lưu trữ phản hồi.** Agent được lưu trữ giữ lại từng yêu cầu
> phê duyệt đang chờ để có thể ghép câu trả lời của bạn với yêu cầu đó. Nếu bên gọi gửi
> `"store": false`, máy chủ Python sẽ không lưu trạng thái đó và
> `mcp_approval_response` không thể ghép khớp. Các ví dụ không bao giờ đặt `store`.

Learn khuyến nghị sử dụng `require_approval: never` trừ khi môi trường chạy của bạn có thể tạm dừng,
thu thập câu trả lời rồi tiếp tục. Các ví dụ này làm được điều đó, vì vậy chúng giữ lại
`always`. Hãy so sánh với nội dung phê duyệt khác trong khóa học:

- Hướng dẫn phê duyệt trong [Thêm LLM vào ứng dụng khách](../../03-GettingStarted/03-llm-client/README.md).
- phê duyệt có kiểu trong`yes` phê duyệt có kiểu trong [bài học 5.13](../mcp-foundry-agent-integration/README.md).
- [Phê duyệt là trách nhiệm của agent](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  trong bài học 3.16.
- Mô-đun [bảo mật](../../02-Security/README.md).

## Ghim phiên bản toolbox

Mỗi thay đổi đối với toolbox sẽ tạo một **phiên bản**
([Quản lý phiên bản toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Phiên bản đầu tiên trở thành `default_version`của toolbox. Các phiên bản sau không
đến được agent cho đến khi bạn
[quảng bá một phiên bản làm mặc định](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolbox có hai endpoint
([Lấy endpoint MCP của toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Vai trò | Endpoint | Cách hoạt động |
| --- | --- | --- |
| Người dùng | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Luôn cung cấp phiên bản hiện tại `default_version` |
| Nhà phát triển | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Cung cấp chính xác phiên bản đó |

Chọn loại phù hợp
([Chọn endpoint toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Theo phiên bản mặc định** (endpoint dành cho người dùng). Việc quảng bá phiên bản mới sẽ thay đổi
  các công cụ của agent mà không cần triển khai lại. Theo mặc định, cả hai ví dụ đều hoạt động như vậy.
- **Ghim một phiên bản** (endpoint dành cho nhà phát triển). Agent của bạn giữ nguyên các công cụ
  cho đến khi bạn thay đổi cấu hình. Hãy dùng cách này để kiểm thử phiên bản trước khi
  quảng bá phiên bản đó hoặc triển khai thay đổi lần lượt cho từng agent.

Trong ví dụ Python, ghim một phiên bản bằng cách đặt `TOOLBOX_ENDPOINT` thành
endpoint dành cho nhà phát triển; thiết lập này được ưu tiên hơn `TOOLBOX_NAME`. Ví dụ .NET
sử dụng `AddFoundryToolboxes` với tên toolbox, kết nối đến
endpoint dành cho người dùng và theo phiên bản mặc định.

## Tìm công cụ trong toolbox lớn

Khi toolbox có nhiều công cụ, việc gửi tất cả mô tả của chúng đến model
lãng phí ngữ cảnh và khiến khả năng chọn sai cao hơn.
[Tìm kiếm công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
giải quyết vấn đề này. Thêm `{"type": "toolbox_search"}` vào toolbox hoặc chọn **Tìm kiếm
công cụ** trong Foundry Toolkit. Sau đó `tools/list` ẩn các công cụ của toolbox và
thay vào đó trả về hai công cụ trợ giúp
([Cách thức hoạt động của tính năng tìm kiếm công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` nhận đầu vào ngôn ngữ tự nhiên `query` và một tham số `limit`
  (mặc định là 5, tối đa là 10) rồi trả về các định nghĩa công cụ phù hợp nhất,
  được xếp hạng bằng BM25.
- `call_tool` chạy công cụ được tìm thấy theo tên.

Learn gợi ý dùng tính năng tìm kiếm công cụ khi toolbox có hơn 10–15 công cụ. Để giúp tìm thấy các công cụ
quan trọng một cách dễ dàng, hãy đặt `pin` hoặc `additional_search_text` trên một công cụ
([Tinh chỉnh khả năng khám phá công cụ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Quy trình phê duyệt vẫn được áp dụng: bước kiểm tra của bên gọi thấy **tên công cụ** thực tế và
các đối số trong yêu cầu phê duyệt, vì vậy hãy đọc kỹ chúng trước khi phê duyệt
`call_tool` yêu cầu. Các ví dụ không cần thay đổi mã để sử dụng tính năng tìm kiếm công cụ.

## Đăng nhập thay cho người dùng

Agent của bạn luôn đăng nhập vào toolbox bằng danh tính Entra của chính nó (thông tin xác thực
nhà phát triển của bạn khi chạy cục bộ). Một số công cụ phía sau cũng cần
biết **người dùng nào** đang gửi yêu cầu, chẳng hạn như chỉ đọc thư hoặc
tệp của người dùng đó. Bạn thiết lập điều này trong **kết nối project**, của công cụ,
không phải trong mã ([Định cấu hình ủy quyền người dùng Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Chọn kiểu xác thực cho kết nối
([Chọn kiểu xác thực](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Kiểu xác thực | Ai thực hiện | Ghi chú |
| --- | --- | --- |
| `UserEntraToken` | Foundry hoặc danh tính của agent, thay mặt người dùng | Sử dụng ngữ cảnh người dùng từ yêu cầu agent gửi đến |
| `AgentOnBehalfOfUser` (**Bản xem trước**) | Danh tính của agent, thay mặt người dùng | Yêu cầu `AgentBlueprint` lược đồ endpoint |
| `OAuth2` | Người dùng đăng nhập vào công cụ trong cuộc hội thoại | Người dùng hoàn tất một bước chấp thuận OAuth riêng |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Mô tả bằng văn bản:* người dùng đăng nhập vào ứng dụng khách, ứng dụng này gửi
yêu cầu đến agent được lưu trữ. Agent gọi toolbox bằng token của chính nó và
ID lệnh gọi của yêu cầu. Toolbox tra cứu kết nối của công cụ, lấy một
token được ủy quyền cho người dùng đó rồi gọi công cụ phía sau. Công cụ trả về
chỉ dữ liệu mà người dùng đó được phép xem.

Hãy ghi nhớ các quy tắc sau:

- Các tích hợp agent được lưu trữ chuyển ID lệnh gọi của yêu cầu đến toolbox
  thay bạn (trong `x-agent-foundry-call-id` header). Không bao giờ mã hóa cứng giá trị này hoặc dùng lại giá trị
  từ một yêu cầu khác.
- [Công cụ OpenAPI không hỗ trợ chuyển tiếp danh tính OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  ngay cả trong toolbox. Hãy dùng xác thực ẩn danh, dựa trên khóa hoặc danh tính được quản lý
  cho các công cụ đó.
- Kiểm thử bằng hai người dùng khác nhau và xác nhận mỗi người chỉ thấy dữ liệu của chính họ.
  Không ghi nhật ký token hoặc liên kết chấp thuận.

Để tìm hiểu các khái niệm, xem
[Các tùy chọn ủy quyền người dùng](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
và
[Kết nối agent với toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Tính năng xem trước

Các tính năng toolbox này đang ở trạng thái **Xem trước**. Chúng có thể thay đổi và có thể không
khả dụng ở mọi khu vực:

- **Kỹ năng** (**Bản xem trước**):
  [Kỹ năng](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Bộ kết nối được quản lý** (**Bản xem trước**): các máy chủ MCP được quản lý, vận hành bởi
  [không gian tên của bộ kết nối](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tác vụ chạy lâu** (**Bản xem trước**):
  [Các thao tác chạy lâu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn liên kết tính năng này với đặc tả MCP `2025-11-25`. Khóa học này
  chưa kiểm thử tính năng này với `2026-07-28`; xem
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** xác thực (**Bản xem trước**): xem
  [Đăng nhập thay mặt người dùng](#sign-in-on-the-users-behalf).

Các ví dụ không phụ thuộc vào bất kỳ tính năng Bản xem trước nào.

## Chạy các ví dụ

1. Tạo hoặc dùng lại một toolbox có ít nhất một công cụ. Để thấy bước kiểm tra phê duyệt
   hoạt động, hãy đánh dấu một công cụ `require_approval=always`. Làm theo
   [Lấy điểm cuối của toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ở bài 3.16.
2. Làm theo [README Python](python/README.md) hoặc
   [README .NET](dotnet/README.md) để thiết lập `.env`, khởi chạy tác tử và chạy
   trình gọi.
3. Đặt câu hỏi cần dùng công cụ phê duyệt. Trả lời `n` trước và xác nhận rằng
   công cụ không chạy. Sau đó hỏi lại và trả lời `y`.
4. Chạy các bài kiểm thử ngoại tuyến. Chúng kiểm tra quy tắc phê duyệt mà không cần Azure.

## Ngôn ngữ khác

Microsoft duy trì các tích hợp toolbox cho **chỉ Python và .NET** nên
bài học này không có ví dụ về TypeScript, Java hoặc Rust. Một ngôn ngữ khác
sẽ cần một ứng dụng khách MCP Streamable HTTP thuần, cách đăng nhập Entra riêng cho
`https://ai.azure.com/.default`và cách triển khai riêng cho
hợp đồng thời gian chạy của tác tử được lưu trữ
([Dùng toolbox với tác tử được lưu trữ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Các ví dụ cho ngôn ngữ khác đang được lên kế hoạch. Chúng đang chờ kiểm thử với
đặc tả MCP `2026-07-28`; theo dõi tiến độ tại
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Dọn dẹp sau khi hoàn tất

Xóa những gì bạn đã tạo để ngừng phát sinh chi phí. Dùng
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` phiên bản 1.25 trở lên cùng với `microsoft.foundry` phần mở rộng):

1. Dừng tác tử cục bộ (Ctrl+C) và xóa tệp `.env`
   của bạn. Nếu bạn chạy máy chủ Python, bạn cũng có thể xóa thư mục trạng thái cục bộ của máy chủ
   (`~/.agentserver/state_stores`, hoặc thư mục trong `AGENTSERVER_STATE_ROOT`).
2. Xóa toolbox. Điểm cuối của nó sẽ ngừng hoạt động sau đó:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Nếu toolbox được khai báo trong `azure.yaml`, `azd deploy --all`
   sẽ tạo lại nó; hãy xóa nó khỏi `azure.yaml` nữa.
3. Xóa mọi kết nối bạn chỉ tạo cho bài học này:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Nếu `azd` đã tạo dự án Foundry cho bài học này, hãy chạy `azd down` từ
   thư mục đó. Thao tác này sẽ xóa vĩnh viễn nhóm tài nguyên của dự án và
   mọi thứ trong đó, vì vậy đừng chạy lệnh này trên một dự án dùng chung. Nếu bạn chọn
   một **dự án** hiện có, `azd down` sẽ giữ nguyên dự án, nhóm tài nguyên của dự án
   và mọi tác tử được lưu trữ mà bạn đã triển khai; hãy xóa riêng những thứ bạn không còn cần
   nữa (ví dụ: trong cổng thông tin Foundry).
5. Nếu bạn tạo một nhóm tài nguyên chỉ dành cho bài học này, thay vào đó bạn có thể xóa nhóm đó trong
   cổng thông tin Azure.

Xem [Dọn dẹp tài nguyên](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Khắc phục sự cố

| Triệu chứng | Cần kiểm tra gì |
| --- | --- |
| Tác tử thoát với lỗi thiếu thiết đặt | Sao chép `.env.example` sang `.env` và điền mọi giá trị. |
| Nhận HTTP 401 hoặc 403 từ toolbox | Đăng nhập lại bằng `az login`, và kiểm tra vai trò của bạn trên dự án. Xem [Xác thực tác tử với toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Tác tử khởi chạy nhưng không có công cụ | Kiểm tra `TOOLBOX_NAME` và đảm bảo phiên bản mặc định có công cụ. Xem [Khắc phục sự cố kết nối](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Không xuất hiện lời nhắc phê duyệt | Công cụ chưa được đánh dấu `require_approval=always` trong phiên bản mà tác tử của bạn sử dụng. Kiểm tra phiên bản hoặc ghim phiên bản đó. |
| Câu trả lời phê duyệt bị từ chối | Trình gọi gửi câu trả lời trong một cuộc hội thoại mới hoặc bộ nhớ đã tắt. Hãy gửi câu trả lời cùng với `previous_response_id` và đừng đặt `store` thành `false`. |
| Trình gọi từ chối mà không hỏi | Đầu vào không tương tác (được chuyển qua đường ống hoặc chạy trong CI). Chạy trình gọi trong cửa sổ dòng lệnh. |
| Vấn đề khác | Xem [hướng dẫn khắc phục sự cố bài 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) và [Khắc phục sự cố](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Không bao giờ đưa mã thông báo vào yêu cầu hỗ trợ. |

## Kiểm tra mức độ hiểu bài

1. Một công cụ được đánh dấu `require_approval=always`. Điều gì ngăn một lệnh gọi chưa được phê duyệt?
   *Mã của bạn: trình gọi hỏi người dùng và chỉ chấp thuận khi họ trả lời đồng ý rõ ràng.
   Điểm cuối toolbox không chặn lệnh gọi.*
2. Trình gọi của bạn chạy trong CI mà không có cửa sổ dòng lệnh. Bước kiểm tra phê duyệt nên làm gì?
   *Từ chối lệnh gọi.*
3. Bạn đã tạo phiên bản 3 của toolbox, nhưng các tác tử vẫn dùng phiên bản 2. Vì sao?
   *Phiên bản 3 chưa được đặt làm mặc định. Hãy đặt phiên bản đó làm mặc định hoặc ghim các tác tử vào
   điểm cuối dành cho nhà phát triển của phiên bản 3.*
4. Khi nào nên bật tìm kiếm công cụ? *Khi toolbox có nhiều công cụ (Tài liệu hướng dẫn
   khuyến nghị khi có hơn 10–15 công cụ).*

## Tóm tắt và bước tiếp theo

Bạn đã chạy một tác tử được lưu trữ lấy công cụ từ toolbox Foundry, và
đã thêm bước kiểm tra phê duyệt trong mã của riêng bạn vì toolbox không thực thi
`require_approval`. Bạn cũng đã tìm hiểu cách ghim phiên bản, tìm kiếm trong toolbox lớn,
và đăng nhập thay mặt người dùng. Hãy nhớ [dọn dẹp](#clean-up-when-you-finish),
sau đó quay lại [tổng quan về Chủ đề nâng cao](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
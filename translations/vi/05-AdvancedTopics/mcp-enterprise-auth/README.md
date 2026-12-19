# Ai phát hành token này và token dành cho ai?

> Bài học này hướng tới [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mỗi access token trả lời hai câu hỏi: ai phát hành và token dành cho ai. Trong
bài thực hành này, bạn chạy song song ba cách lấy token cho máy chủ MCP,
với các fixture cục bộ. Sau đó, bạn đọc bên phát hành (`iss`), chủ thể
(`sub`)và đối tượng (`aud`)của từng token, đồng thời quan sát các máy chủ từ chối token
trả lời sai một trong hai câu hỏi.

Hãy hình dung một tòa nhà văn phòng. Một **thẻ khách** tượng trưng cho việc người dùng ủy quyền: lễ tân
in thẻ cho một vị khách, để vào một tầng, sau khi khách đăng nhập. Một **thẻ xe
giao hàng** tượng trưng cho thông tin xác thực client: nó cho phép xe vào, nhưng không đại diện
cho người nào nên không thể mở văn phòng của ai. Một **thẻ nhân viên** do trụ sở
chính cấp tượng trưng cho ủy quyền do doanh nghiệp quản lý (EMA): trụ sở chính xác nhận
nhân viên, và lễ tân địa phương đổi thư xác nhận đó lấy thẻ vào tầng. Không ai
dùng trực tiếp thư của trụ sở chính để mở cửa.

Bài thực hành bao gồm hai tiện ích mở rộng ủy quyền ở trạng thái Stable, một thay đổi trong cách client
tìm metadata và các bước kiểm tra ngăn token bị sử dụng sai:

- [Ủy quyền do doanh nghiệp quản lý](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)
  (`io.modelcontextprotocol/enterprise-managed-authorization`, SEP-990, Stable)
- [Thông tin xác thực client OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials)
  (`io.modelcontextprotocol/oauth-client-credentials`, SEP-1046, Stable)
- [Khám phá máy chủ ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery)
  cho các bên phát hành có đường dẫn (SEP-2351)
- [Refresh token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
  mà máy chủ ủy quyền có thể từ chối cấp (SEP-2207)
- Kiểm tra bên phát hành trong phản hồi ủy quyền
  ([RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207)), và thông tin
  xác thực client được lưu riêng theo từng bên phát hành

> [!IMPORTANT]
> Mọi thứ ở đây đều là fixture phục vụ giảng dạy. Nhà cung cấp danh tính, các máy chủ
> ủy quyền và máy chủ MCP là các đối tượng Python ký token bằng khóa
> ES256 dùng một lần và đồng hồ cố định. Các yêu cầu không bao giờ rời khỏi tiến trình. Đừng sao chép
> các fixture vào môi trường sản xuất. Thay vào đó, hãy dùng nhà cung cấp danh tính và MCP SDK của bạn.

## Mục tiêu học tập

- Vẽ ba luồng: người dùng ủy quyền với mã ủy quyền và PKCE,
  giao tiếp máy với máy (M2M) với tiện ích mở rộng thông tin xác thực client, và
  trao đổi một xác nhận danh tính lấy access token trong EMA.
- Nêu bên phát hành, chủ thể và đối tượng của mọi token trong từng luồng, và
  giải thích tại sao ID token, ID-JAG và access token có ba
  đối tượng khác nhau.
- So sánh danh tính dịch vụ với người dùng được ủy quyền thông qua nhà cung cấp
  danh tính doanh nghiệp (IdP).
- Phát hiện khi máy chủ ủy quyền không công bố một tiện ích mở rộng và
  chuyển về luồng cốt lõi hoặc xử lý lỗi một cách rõ ràng.
- Tạo các URL metadata cho bên phát hành có đường dẫn, theo thứ tự MCP yêu cầu.
- Xử lý khi máy chủ ủy quyền từ chối cấp refresh token,
  mà không yêu cầu thêm quyền truy cập.
- Phân biệt ba bước kiểm tra bên phát hành: bên phát hành trong metadata, trong phản hồi
  ủy quyền và trong access token.
- Lưu thông tin xác thực client theo khóa là bên phát hành của máy chủ ủy quyền và đăng ký theo
  thứ tự được khuyến nghị.

## Kiến thức cần có

Đọc các phần OAuth trong [bảo mật MCP](../../02-Security/README.md).
[Bài học Entra ID](../mcp-security-entra/README.md) và
[bản demo OAuth 2.0](../mcp-oauth2-demo/README.md) giới thiệu một tenant thực và một máy chủ ủy quyền
Spring. Bài thực hành này không cần đến cả hai.

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Lời giải Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Không có; TypeScript `6.0.3` để build | [Lời giải TypeScript](solution/typescript/README.md) |
| HTTP | Bất kỳ trình xem Markdown nào | Không có | [Bản ghi](#run-the-lab) |

Không cần tài nguyên đám mây, tài khoản hay quyền truy cập mạng. Bản chuyển đổi
TypeScript chạy hợp đồng cốt lõi với cùng các bên phát hành cục bộ. Bản này không lặp lại
mọi bài kiểm thử Python; xem README của bản đó.

Dự kiến dành 60 đến 90 phút.

## Làm quen với các bên

| Bên | Định danh | Vai trò |
| --- | --- | --- |
| IdP doanh nghiệp | `https://idp.example.com` | Đăng nhập người dùng và cấp ID token cùng ID-JAG |
| Máy chủ ủy quyền MCP, tenant 1 | `https://auth.example.com/tenant1` | Cấp access token cho cả hai máy chủ MCP. Định danh bên phát hành của nó có đường dẫn. |
| Máy chủ ủy quyền MCP, tenant 2 | `https://auth.example.com/tenant2` | Chỉ được dùng khi máy chủ ghi chú chuyển đi |
| Máy chủ MCP A | `https://mcp.example.com/notes` | Các công cụ ghi chú: `list_my_notes`, `create_note`, `index_stats` |
| Máy chủ MCP B | `https://mcp.example.com/reports` | Công cụ báo cáo: `nightly_summary` |
| Người dùng | `00u-alice` (tài chính), `00u-bob` (bán hàng) | Chính sách doanh nghiệp cấp quyền đọc và ghi cho nhóm tài chính, chỉ đọc cho nhóm bán hàng |

Các client gồm `notes-desktop` (một ứng dụng desktop mà người dùng đăng nhập),
`notes-agent` (một tác nhân AI được IdP doanh nghiệp xác nhận), và hai dịch vụ
không có người dùng: `notes-indexer` và `nightly-report-bot`.

## Ba cách lấy access token

### Người dùng ủy quyền bằng mã ủy quyền và PKCE

Đây là luồng MCP cốt lõi. Alice dùng một ứng dụng desktop. Ứng dụng chuyển trình duyệt của cô
đến máy chủ ủy quyền MCP kèm một thử thách PKCE
([RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636)) và một `resource`
tham số ([RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707)) chỉ định
máy chủ MCP. Access token được trả về có chủ thể là Alice và dành cho một
máy chủ đó.

```mermaid
sequenceDiagram
    autonumber
    participant U as Alice in a browser
    participant C as notes-desktop
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    C->>RS: tools/call list_my_notes, no token
    RS-->>C: 401 with resource_metadata URL
    C->>RS: GET protected resource metadata (RFC 9728)
    RS-->>C: authorization_servers, scopes_supported
    C->>AS: GET authorization server metadata (SEP-2351 order)
    C->>U: Open /authorize with code_challenge (S256)<br/>and resource=https://mcp.example.com/notes
    U->>AS: Sign in and consent
    AS-->>C: Redirect with code and iss=https://auth.example.com/tenant1
    Note over C: Check iss (RFC 9207) before<br/>sending the code anywhere
    C->>AS: POST /token with code, code_verifier, resource
    AS-->>C: Access token, sub 00u-alice, aud the notes server
    C->>RS: tools/call list_my_notes with Bearer token
    RS-->>C: 200, acting for 00u-alice via notes-desktop
```

Khi `create_note` trả về `403 insufficient_scope`, ứng dụng chạy
[luồng nâng cấp xác thực](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow)
và yêu cầu hợp của những quyền đã yêu cầu trước đó và những quyền mà thử thách
chỉ định (SEP-2350). Xem [bản ghi 01](transcripts/01-user-delegation.md).

### Máy với máy bằng tiện ích mở rộng thông tin xác thực client

Một tác vụ chạy hằng đêm không có người dùng. Nó chứng minh danh tính của chính mình bằng một
xác nhận client đã ký ([RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523)) và sử dụng
loại cấp quyền `client_credentials` . Không có trình duyệt hay màn hình chấp thuận.

```mermaid
sequenceDiagram
    autonumber
    participant B as nightly-report-bot
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/reports
    B->>RS: tools/call nightly_summary, no token
    RS-->>B: 401 with resource_metadata URL
    B->>RS: GET protected resource metadata (RFC 9728)
    B->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>B: grant_types_supported includes client_credentials
    Note over B: Sign a client assertion<br/>iss and sub = nightly-report-bot<br/>aud = the authorization server issuer
    B->>AS: POST /token, grant_type=client_credentials<br/>client_assertion, resource, scope=reports:read
    AS-->>B: Access token, sub nightly-report-bot, no refresh token
    B->>RS: tools/call nightly_summary with Bearer token
    RS-->>B: 200, acting for nobody
```

Xem [bản ghi 02](transcripts/02-client-credentials.md). Bản ghi cũng cho thấy
`notes-indexer`, một dịch vụ thứ hai xác thực bằng client secret.

### Ủy quyền do doanh nghiệp quản lý

Alice đã đăng nhập vào một tác nhân AI thông qua IdP của công ty, nên tác nhân
giữ ID token của cô. Tác nhân yêu cầu IdP đổi ID token đó lấy một
Khoản cấp quyền bằng JWT xác nhận danh tính (ID-JAG) bằng cách trao đổi token
([RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693)). Sau đó, tác nhân gửi
ID-JAG đến máy chủ ủy quyền MCP bằng khoản cấp quyền JWT bearer. Alice không thấy
màn hình chấp thuận, và chính sách của IdP quyết định tác nhân được phép làm gì.

```mermaid
sequenceDiagram
    autonumber
    participant A as notes-agent
    participant IdP as Enterprise IdP<br/>https://idp.example.com
    participant AS as MCP authorization server<br/>https://auth.example.com/tenant1
    participant RS as MCP server<br/>https://mcp.example.com/notes
    Note over A,IdP: Alice signed in to the agent with SSO.<br/>The agent holds her ID token.
    A->>RS: tools/call list_my_notes, no token
    RS-->>A: 401 with resource_metadata URL
    A->>RS: GET protected resource metadata (RFC 9728)
    A->>AS: GET authorization server metadata (SEP-2351 order)
    AS-->>A: authorization_grant_profiles_supported includes id-jag
    A->>IdP: POST /token, token exchange (RFC 8693)<br/>subject_token = ID token<br/>audience = https://auth.example.com/tenant1<br/>resource = https://mcp.example.com/notes
    Note over IdP: Enterprise policy: may Alice use<br/>this agent with this server and scope?
    IdP-->>A: ID-JAG, typ oauth-id-jag+jwt
    A->>AS: POST /token, grant_type=jwt-bearer<br/>assertion = ID-JAG
    Note over AS: Check signature, iss, aud,<br/>client_id, resource, expiry
    AS-->>A: Access token, aud the notes server, no refresh token
    A->>RS: tools/call list_my_notes with Bearer token
    RS-->>A: 200, acting for 00u-alice via notes-agent
```

Xem [bản ghi 03](transcripts/03-enterprise-managed-authorization.md). Yêu cầu
cuối cùng trong bản ghi gửi ID-JAG trực tiếp đến máy chủ MCP, và máy chủ từ chối token đó.

## Đọc bên phát hành và đối tượng của từng token

### Bên phát hành và đối tượng trong quá trình trao đổi ID-JAG

Ba token, hai bên phát hành, ba đối tượng. Mỗi token chỉ có hiệu lực tại
chặng tiếp theo. Các nhãn là giá trị claim thực trong fixture, và một bài kiểm thử
so sánh chúng với các token được truyền đi.

```mermaid
flowchart LR
    idp(["Enterprise IdP<br/>https://idp.example.com"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/notes"])
    idt["ID token<br/>typ: jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: notes-agent-sso"]
    jag["ID-JAG<br/>typ: oauth-id-jag+jwt<br/>iss: https://idp.example.com<br/>sub: 00u-alice<br/>aud: https://auth.example.com/tenant1<br/>resource: https://mcp.example.com/notes"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: 00u-alice<br/>aud: https://mcp.example.com/notes"]
    idp -->|"issues at SSO"| idt
    idt -->|"subject_token in token exchange at the IdP"| jag
    jag -->|"assertion in the JWT bearer grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
    jag -.->|"sent directly: 401 invalid_token"| rs
```

- Đối tượng của **ID token**'là client SSO (`notes-agent-sso`). Token này chứng minh
  Alice đã đăng nhập vào tác nhân. Nó không có giá trị ở nơi nào khác.
- Đối tượng của **ID-JAG**'là định danh bên phát hành của máy chủ ủy quyền MCP. Đặc tả EMA
  nêu rằng trường trao đổi token `audience` "**PHẢI** là định danh bên phát hành
  của Máy chủ Ủy quyền Tài nguyên", và `resource`, nếu được đặt,
  "**PHẢI** là Định danh Tài nguyên của Máy chủ MCP"
  ([EMA mục 4](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx)).
- Đối tượng của **access token**'là máy chủ MCP. Máy chủ ủy quyền
  "**PHẢI**" giới hạn token "cho Máy chủ MCP được xác định bởi claim `resource` trong
  ID-JAG" (EMA mục 5.1).

Máy chủ MCP chỉ chấp nhận token `at+jwt` định dạng
([RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068)) từ máy chủ
ủy quyền của chính nó, với chính nó là đối tượng. Đó là lý do máy chủ không bao giờ chấp nhận
ID-JAG, dù Alice là chủ thể của cả hai.

### Bên phát hành và đối tượng trong hợp đồng thông tin xác thực client

Trong M2M, client tự phát hành xác nhận của mình và không có người dùng ở bất kỳ đâu.

```mermaid
flowchart LR
    bot(["Service client<br/>nightly-report-bot"])
    mas(["MCP authorization server<br/>https://auth.example.com/tenant1"])
    rs(["MCP server<br/>https://mcp.example.com/reports"])
    ca["Client assertion<br/>typ: client-authentication+jwt<br/>iss: nightly-report-bot<br/>sub: nightly-report-bot<br/>aud: https://auth.example.com/tenant1"]
    acc["Access token<br/>typ: at+jwt<br/>iss: https://auth.example.com/tenant1<br/>sub: nightly-report-bot<br/>aud: https://mcp.example.com/reports"]
    bot -->|"signs with its own key"| ca
    ca -->|"client_assertion in the client_credentials grant"| mas
    mas -->|"issues"| acc
    acc -->|"Authorization: Bearer"| rs
```

Tiện ích mở rộng thông tin xác thực client quy định rằng các trường `iss` và `sub` của xác nhận là
client ID, còn trường `aud` là định danh bên phát hành của máy chủ ủy quyền "với tư cách
giá trị duy nhất", không phải URL của endpoint token
([Thông tin xác thực client OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#jwt-bearer-assertions-recommended)).
Fixture từ chối xác nhận gửi đến endpoint token và
cũng từ chối xác nhận được phát lại.

### Mọi token trong bài thực hành

| Token | Bên phát hành (`iss`) | Chủ thể (`sub`) | Đối tượng (`aud`) | Đại diện cho | Được kiểm tra bởi |
| --- | --- | --- | --- | --- | --- |
| Access token ủy quyền của người dùng | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, thông qua `notes-desktop` | Máy chủ MCP A |
| Xác nhận client | `nightly-report-bot` | `nightly-report-bot` | `https://auth.example.com/tenant1` | Không ai. Nó chứng minh danh tính của client. | Máy chủ ủy quyền MCP |
| Access token từ thông tin xác thực client | `https://auth.example.com/tenant1` | `nightly-report-bot` | `https://mcp.example.com/reports` | Chính dịch vụ | Máy chủ MCP B |
| ID token | `https://idp.example.com` | `00u-alice` | `notes-agent-sso` | Alice, đăng nhập vào tác nhân | Tác nhân |
| ID-JAG | `https://idp.example.com` | `00u-alice` | `https://auth.example.com/tenant1` | Alice, thông qua `notes-agent` | Máy chủ ủy quyền MCP |
| Access token EMA | `https://auth.example.com/tenant1` | `00u-alice` | `https://mcp.example.com/notes` | Alice, thông qua `notes-agent` | Máy chủ MCP A |

Token dành cho máy chủ B bị từ chối tại máy chủ A; token có cả hai
máy chủ trong đối tượng, token từ tenant 2, token chỉ định bên phát hành gốc
`https://auth.example.com`và token hết hạn cũng vậy. Mỗi token đều nhận
`401 invalid_token`.

## Danh tính dịch vụ so với ủy quyền của người dùng

Cả hai tiện ích mở rộng đều bỏ qua trình duyệt nên dễ bị nhầm lẫn. Điểm khác biệt là
token nói về ai. Ở đây, `notes-indexer` dùng thông tin xác thực client và
`notes-agent` dùng EMA với cùng một máy chủ ghi chú.

| Câu hỏi | Thông tin xác thực client (danh tính dịch vụ) | Ủy quyền do doanh nghiệp quản lý (ủy quyền của người dùng) |
| --- | --- | --- |
| Tiện ích mở rộng | `io.modelcontextprotocol/oauth-client-credentials` (Stable) | `io.modelcontextprotocol/enterprise-managed-authorization` (Stable) |
| Ai khởi tạo | Một tác vụ theo lịch, không có người dùng hiện diện | Alice, thông qua tác nhân AI mà cô đã đăng nhập |
| Ai xác nhận bên gọi | Chính client, bằng secret hoặc xác nhận đã ký | IdP doanh nghiệp, bằng ID-JAG về Alice |
| Khoản cấp quyền tại máy chủ ủy quyền MCP | `client_credentials` | `urn:ietf:params:oauth:grant-type:jwt-bearer` |
| Chuyển hướng trình duyệt | Không có | Không có. Tác nhân không bao giờ truy cập endpoint ủy quyền của máy chủ ủy quyền MCP. |
| Access token `sub` | `notes-indexer`, client | `00u-alice`, người dùng |
| Access token `client_id` | `notes-indexer` | `notes-agent` |
| Access token `aud` | `https://mcp.example.com/notes` | `https://mcp.example.com/notes` |
| Ai giới hạn phạm vi | Giới hạn mà máy chủ ủy quyền cho phép đối với client đó (`notes:read`) | Chính sách IdP cho nhóm của người dùng, sau đó là máy chủ ủy quyền |
| `list_my_notes` (đại diện cho người dùng) | 403 `user_delegation_required` | 200, đại diện cho `00u-alice` |
| `index_stats` (công cụ dịch vụ) | 200, không có người dùng: dịch vụ hoạt động với tư cách chính nó | 200, đại diện cho `00u-alice` |
| Refresh token | Không. Yêu cầu token mới bằng cùng thông tin xác thực. | Không. Lấy ID-JAG mới từ IdP. |

Token client credentials có `sub` bằng `client_id`. Máy chủ notes
xem đó là “không có người dùng” và từ chối các công cụ hoạt động thay mặt cho người dùng. Đó là chính sách của máy chủ
trong bài thực hành này, không phải quy tắc của phần mở rộng. Máy chủ của bạn quyết định những
công cụ nào một dịch vụ có thể gọi. Không bao giờ để một client ID tình cờ khớp với
subject của người dùng hoạt động với tư cách người dùng đó; máy chủ ủy quyền trong bài thực hành này từ chối
đăng ký một client như vậy.

Chính sách cũng hoạt động theo cách tương tự thông qua EMA. Bob làm việc trong bộ phận kinh doanh, nên IdP chỉ cấp cho anh ấy
`notes:read` chỉ. Khi `create_note` yêu cầu `notes:write`, agent nâng
quyền, IdP vẫn chỉ cho phép đọc và agent dừng lại với
`403 insufficient_scope` thay vì thử lại.

## Thương lượng phần mở rộng và dự phòng khi không có phần mở rộng

Các phần mở rộng là tùy chọn: “Các phần mở rộng là tùy chọn và không bao giờ được kích hoạt theo mặc định”
([EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization)).
Mỗi bên nêu rõ những gì mình hỗ trợ:

- Client liệt kê phần mở rộng trong mỗi yêu cầu
  `_meta["io.modelcontextprotocol/clientCapabilities"].extensions`. Các
  bản ghi cho thấy phần mở rộng này có mặt trong mọi `tools/call`.
- Đối với EMA, client kiểm tra siêu dữ liệu của máy chủ ủy quyền MCP để tìm
  `urn:ietf:params:oauth:grant-profile:id-jag` trong
  `authorization_grant_profiles_supported` (EMA mục 6), và siêu dữ liệu của IdP để tìm
  siêu dữ liệu cho `urn:ietf:params:oauth:token-type:id-jag` trong
  `identity_chaining_requested_token_types_supported`.
- Đối với client credentials, máy chủ ủy quyền liệt kê `client_credentials`
  trong `grant_types_supported`. Máy chủ MCP cũng có thể quảng bá phần mở rộng trong
  các `server/discover` khả năng của mình; phần mở rộng gọi điều này là tùy chọn nhưng
  được khuyến nghị.

Khi một bên không hỗ trợ phần mở rộng, “bên hỗ trợ cần
dự phòng về hành vi của giao thức cốt lõi hoặc từ chối yêu cầu bằng một
lỗi thích hợp nếu phần mở rộng là bắt buộc”
([Khả năng suy giảm linh hoạt](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)).
Bài thực hành kiểm tra cả hai trường hợp:

| Tình huống | Hành động của client | Quyền truy cập được cấp |
| --- | --- | --- |
| Máy chủ ủy quyền không quảng bá hồ sơ ID-JAG và agent có phương án dự phòng | Sử dụng luồng mã ủy quyền cốt lõi. Không bao giờ gọi IdP. | Tương tự `notes:read` những gì nó đã yêu cầu |
| Tương tự, nhưng agent yêu cầu EMA | Phát sinh `ExtensionUnavailable` trước khi gửi bất kỳ yêu cầu token nào | Không có gì |
| Máy chủ ủy quyền không hỗ trợ `client_credentials` | Phát sinh `ExtensionUnavailable`. Không gửi thông tin xác thực. | Không có gì |
| Máy chủ MCP không quảng bá phần mở rộng client credentials | Vẫn hoạt động: siêu dữ liệu của máy chủ ủy quyền quyết định | `reports:read` chỉ |

Dự phòng không bao giờ có nghĩa là yêu cầu thêm. Client dự phòng yêu cầu các
scope mà máy chủ MCP chỉ định, không phải bất cứ thứ gì mà phần mở rộng có thể cho phép. Xem
[bản ghi 04](transcripts/04-extension-not-advertised.md).

## Tìm siêu dữ liệu của issuer có đường dẫn

Issuer của Tenant 1 có đường dẫn: `https://auth.example.com/tenant1`. Có hai
cách đưa một `/.well-known/` tên vào URL như vậy:

- **Chèn đường dẫn** đặt tên well-known giữa host và đường dẫn.
- **Nối vào đường dẫn** thêm tên well-known sau đường dẫn.

Đối với URL issuer có thành phần đường dẫn, “client **PHẢI** thử các endpoint theo thứ tự ưu tiên
sau đây”
([Khám phá máy chủ ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery),
SEP-2351):

1. Siêu dữ liệu máy chủ ủy quyền OAuth 2.0 với cách chèn đường dẫn:
   `https://auth.example.com/.well-known/oauth-authorization-server/tenant1`
2. Khám phá OpenID Connect với cách chèn đường dẫn:
   `https://auth.example.com/.well-known/openid-configuration/tenant1`
3. Khám phá OpenID Connect với cách nối vào đường dẫn:
   `https://auth.example.com/tenant1/.well-known/openid-configuration`

Đối với issuer không có đường dẫn, chẳng hạn IdP, client thử
`/.well-known/oauth-authorization-server` rồi đến
`/.well-known/openid-configuration` ở thư mục gốc.

```python
def authorization_server_metadata_urls(issuer: str) -> list[str]:
    origin, path = _split_issuer(issuer)
    if not path:
        return [origin + OAUTH_SUFFIX, origin + OIDC_SUFFIX]
    return [
        origin + OAUTH_SUFFIX + path,
        origin + OIDC_SUFFIX + path,
        origin + path + OIDC_SUFFIX,
    ]
```

Fixture có thể phục vụ siêu dữ liệu của Tenant 1 tại cả ba URL. Nó cũng
phục vụ một bản mồi ở thư mục gốc của host, trong đó issuer được ghi là `https://auth.example.com`
và cung cấp một `notes:admin` scope. Client dừng ở kết quả đầu tiên `200`, không bao giờ
yêu cầu URL gốc và từ chối mọi tài liệu có `issuer` không khớp chính xác với
issuer mà nó đang tra cứu. Đặc tả nêu rằng nếu các issuer khác nhau,
“client **KHÔNG ĐƯỢC** sử dụng siêu dữ liệu”. MCP Python SDK tạo cùng một
danh sách và một bài kiểm thử so sánh hai danh sách. Xem
[bản ghi 05](transcripts/05-pathful-issuer-discovery.md), trong đó hai
URL đầu tiên trả về `404`.

## Đừng trông cậy vào refresh token

Các quy tắc về [refresh token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens)
(SEP-2207) trao quyền cho client chứ không đưa ra lời hứa. Client "**CÓ THỂ** thêm
`offline_access` vào tham số `scope` khi máy chủ ủy quyền liệt kê
nó trong `scopes_supported`, và client "**KHÔNG ĐƯỢC** cho rằng refresh token sẽ được
cấp; AS vẫn có quyền quyết định”. Máy chủ MCP "**NÊN**" KHÔNG
`offline_access` liệt kê trong siêu dữ liệu tài nguyên được bảo vệ của chúng.

Tenant 1 liệt kê `offline_access` và grant `refresh_token` , nhưng trong tình
huống này, nó từ chối cấp refresh token. Nó cấp `notes:read` và bỏ
`offline_access`.

```mermaid
flowchart TD
    ask["Request notes:read offline_access"] --> got{"Refresh token in the response?"}
    got -->|"No: granted notes:read only"| use["Use the access token until it expires"]
    use --> again["Authorize again with the same scopes"]
    got -->|"Yes"| refresh["Refresh with the same or fewer scopes"]
    again --> ok["Same access as before, never more"]
    refresh --> ok
```

Client không thử lại với scope bổ sung và không gửi yêu cầu refresh khi không có token để dùng.
Khi access token hết hạn, client ủy quyền lại
với đúng các scope đã yêu cầu lần đầu. Xem
[bản ghi 06](transcripts/06-refresh-token-declined.md).

Hai quy tắc liên quan luôn đúng trong toàn bộ bài thực hành:

- Refresh không bao giờ mở rộng scope. Yêu cầu refresh xin nhiều hơn
  lần cấp ban đầu sẽ bị `invalid_scope`
  ([RFC 6749 mục 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6)),
  refresh token không thể chuyển sang tài nguyên khác, và mỗi refresh token được xoay vòng chỉ dùng một lần. Mọi yêu cầu thêm scope đều có nghĩa là phải hỏi người dùng lại.
  Mọi yêu cầu thêm scope đều có nghĩa là phải hỏi người dùng lại.
- Access token EMA không đi kèm refresh token. Máy chủ ủy quyền
  “KHÔNG NÊN trả về Refresh Token” cho ID-JAG, và client nhận ID-JAG mới
  khi access token hết hạn
  ([ID-JAG mục 4.4.3](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html#section-4.4.3)).

## Kiểm tra ba issuer khác nhau

“Issuer” xuất hiện trong ba bước kiểm tra riêng biệt, mỗi bước ngăn chặn một
kiểu tấn công khác nhau:

| Bước kiểm tra | So sánh | Với | Quy tắc | Khi không khớp |
| --- | --- | --- | --- | --- |
| Issuer trong siêu dữ liệu | `issuer` trong tài liệu siêu dữ liệu | Issuer dùng để tạo URL | [RFC 8414 mục 3.3](https://datatracker.ietf.org/doc/html/rfc8414#section-3.3) | Không sử dụng siêu dữ liệu |
| Issuer trong phản hồi ủy quyền | `iss` trong chuyển hướng quay lại ứng dụng của bạn | Issuer nơi bạn đã chuyển hướng người dùng đến | [RFC 9207 mục 2.4](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | Không đổi mã và không hiển thị lỗi |
| Issuer của access token | `iss` claim trong token | Máy chủ ủy quyền riêng của máy chủ MCP | [RFC 9068 mục 4](https://datatracker.ietf.org/doc/html/rfc9068#section-4) | `401 invalid_token` |

Bước kiểm tra thứ hai ngăn chặn tấn công nhầm lẫn, trong đó máy chủ ủy quyền độc hại
lừa ứng dụng của bạn gửi mã của máy chủ khác cho nó. Client MCP "**PHẢI**
áp dụng bước xác thực trong RFC9207 Mục 2.4 trước khi truyền
mã ủy quyền đến bất kỳ endpoint token nào” và so sánh bằng phép so sánh chuỗi đơn giản
không chuyển đổi chữ hoa/thường hoặc chuẩn hóa dấu gạch chéo cuối
([Xác thực phản hồi ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation)).

| `authorization_response_iss_parameter_supported` | `iss` trong phản hồi | Hành động của client |
| --- | --- | --- |
| `true` | Có mặt | So sánh với issuer đã ghi nhận |
| `true` | Không có | Từ chối phản hồi |
| `false` hoặc không có | Có mặt | So sánh với issuer đã ghi nhận |
| `false` hoặc không có | Không có | Tiếp tục |

Các bài kiểm thử của bài thực hành chạy từng hàng trong bảng đó với
`validate_authorization_response_iss`của MCP Python SDK và xác nhận rằng trường hợp không khớp sẽ dừng
client trước khi gửi bất kỳ yêu cầu token nào. Ví dụ TypeScript trong
[Bảo mật MCP](../../02-Security/samples/cimd-dcr-auth/README.md) cũng có cùng các
bước kiểm tra trong
[`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts):
“issuer không khớp phải dừng trước khi trao đổi token”.

> [!WARNING]
> Subject của token không cho biết ai đã phát hành token đó. ID-JAG và access token đều liên quan đến
> . Luôn kiểm tra `00u-alice`, và `iss`, `aud`cùng nhau, đồng thời chỉ tin cậy các issuer mà bạn đã cấu hình. `typ`
> và chỉ tin cậy các issuer mà bạn đã cấu hình.

## Đăng ký một lần cho mỗi máy chủ ủy quyền

Các client hỗ trợ mọi tùy chọn "**NÊN**" đăng ký theo thứ tự này
([Đăng ký client](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)):

1. Thông tin client được đăng ký trước cho máy chủ ủy quyền đó.
2. Tài liệu siêu dữ liệu Client (CIMD), khi máy chủ ủy quyền thiết lập
   `client_id_metadata_document_supported`.
3. Đăng ký client động (DCR), hiện đã lỗi thời và được giữ lại để
   tương thích ngược.
4. Hỏi người dùng.

Thông tin xác thực thuộc về máy chủ ủy quyền đã cấp chúng. Client
"**PHẢI** liên kết thông tin xác thực đó với máy chủ ủy quyền cụ thể
đã cấp chúng, dựa trên `issuer` định danh của máy chủ ủy quyền”, và
"**KHÔNG ĐƯỢC** tái sử dụng thông tin xác thực client từ một máy chủ ủy quyền khác”
(cùng trang, Ràng buộc với máy chủ ủy quyền).

Trong [bản ghi 07](transcripts/07-client-registration.md), máy chủ notes
chuyển từ Tenant 1 sang Tenant 2. Ba client máy tính để bàn giữ thông tin `notes-desktop`,
do Tenant 1 cấp, vì vậy không client nào gửi thông tin đó đến Tenant 2:

- Client CIMD sử dụng client ID HTTPS của nó, hoạt động với mọi máy chủ ủy quyền
  hỗ trợ CIMD. Nó không bao giờ gọi endpoint đăng ký.
- Client DCR bỏ qua `application_type` sẽ bị từ chối, vì OIDC
  xem nó là `web` và một ứng dụng `web` không thể dùng URI chuyển hướng loopback. Client DCR
  phải "**PHẢI** chỉ định một `application_type`".
- Client DCR gửi `application_type: "native"` thành công và lưu
  client ID mới dưới issuer của Tenant 2.

DCR cũng không thể tạo danh tính dịch vụ. Máy chủ ủy quyền trong
bài thực hành này chỉ đăng ký client công khai với các grant `authorization_code` và
`refresh_token` grant, còn tài liệu CIMD không thể tự cấp cho mình
`client_credentials`.

## Gửi siêu dữ liệu yêu cầu mà máy chủ có thể kiểm tra

Mỗi yêu cầu MCP trong các bản ghi đều mang theo `Mcp-Method` và `Mcp-Name`
các header cùng với phần thân JSON-RPC
([HTTP truyền luồng](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)).
Máy chủ MCP fixture kiểm tra token, sau đó từ chối yêu cầu có header
không khớp với phần thân bằng HTTP `400` và lỗi JSON-RPC `-32020`, trước khi
chạy bất kỳ công cụ nào. Client
cũng gửi phiên bản giao thức và thông tin client trong `_meta` trên mỗi
yêu cầu, vì không có phiên nào lưu giữ chúng.

## Chạy bài thực hành

Làm theo [giải pháp Python](solution/python/README.md) để thiết lập, sau đó chạy
bản demo từ `solution/python`:

```powershell
python -W error demo.py
```

Bản demo chạy tám tình huống và in ra một báo cáo JSON. Các bản ghi HTTP
được commit cho thấy cùng các yêu cầu trên đường truyền:

| Bản ghi | Nội dung cần chú ý |
| --- | --- |
| [01 Ủy quyền người dùng](transcripts/01-user-delegation.md) | PKCE, `resource`, `iss` trong chuyển hướng, nâng quyền lên `notes:read notes:write` |
| [02 Client credentials](transcripts/02-client-credentials.md) | Client assertion, `sub` bằng `client_id`, `403 user_delegation_required` |
| [03 Ủy quyền do doanh nghiệp quản lý](transcripts/03-enterprise-managed-authorization.md) | Trao đổi token `audience`, grant JWT bearer, máy chủ MCP từ chối ID-JAG |
| [04 Không quảng bá phần mở rộng](transcripts/04-extension-not-advertised.md) | Không có yêu cầu gửi đến IdP, dự phòng sang luồng mã ủy quyền |
| [05 Khám phá issuer có đường dẫn](transcripts/05-pathful-issuer-discovery.md) | Hai `404` câu trả lời, sau đó là siêu dữ liệu tại URL thứ ba |
| [06 Mã thông báo làm mới bị từ chối](transcripts/06-refresh-token-declined.md) | `offline_access` được yêu cầu, `notes:read` được cấp, ủy quyền lại |
| [07 Đăng ký ứng dụng khách](transcripts/07-client-registration.md) | CIMD, một yêu cầu DCR bị từ chối, sau đó `application_type` `native` |

### Kết quả dự kiến

Báo cáo được rút gọn ở đây: một số khóa được lược bỏ và mọi giá trị được hiển thị
khớp chính xác với bản demo. Một bài kiểm thử đối chiếu khối này với `demo.py`.

```json
{
  "user_delegation": {
    "steps": ["authorize:pre-registered", "step-up", "authorize:pre-registered"],
    "granted_scopes": ["notes:read", "notes:write"],
    "create_note": {"status": 200, "acting_for": "00u-alice", "via_client": "notes-desktop"}
  },
  "client_credentials": {
    "reports_server_extensions": ["io.modelcontextprotocol/oauth-client-credentials"],
    "nightly_summary": {"status": 200, "acting_for": null, "via_client": "nightly-report-bot", "audience": "https://mcp.example.com/reports"},
    "list_my_notes": {"status": 403, "error": "user_delegation_required"},
    "refresh_tokens_issued": 0
  },
  "enterprise_managed": {
    "steps": ["token-exchange", "jwt-bearer"],
    "audiences": {
      "id_token": "notes-agent-sso",
      "id_jag": "https://auth.example.com/tenant1",
      "access_token": "https://mcp.example.com/notes"
    },
    "id_jag_presented_to_mcp_server": {"status": 401, "error": "invalid_token"},
    "refresh_tokens_issued": 0
  },
  "enterprise_policy": {
    "alice_scopes": ["notes:read", "notes:write"],
    "bob_create_note": {"status": 403, "error": "insufficient_scope"},
    "bob_scopes": ["notes:read"]
  },
  "extension_not_advertised": {
    "steps": ["fallback:authorization_code"],
    "fallback_steps": ["authorize:pre-registered"],
    "idp_requests": 0
  },
  "pathful_discovery": {
    "metadata_requests": [
      {"url": "https://auth.example.com/.well-known/oauth-authorization-server/tenant1", "status": 404},
      {"url": "https://auth.example.com/.well-known/openid-configuration/tenant1", "status": 404},
      {"url": "https://auth.example.com/tenant1/.well-known/openid-configuration", "status": 200}
    ],
    "root_decoy_requested": false
  },
  "refresh_declined": {
    "requested_scopes": ["notes:read offline_access", "notes:read offline_access"],
    "granted_scopes": ["notes:read", "notes:read"],
    "refresh_token_issued": false,
    "refresh_requests": 0,
    "steps": ["authorize:pre-registered", "reauthorize", "authorize:pre-registered"]
  },
  "client_registration": {
    "cimd": {"steps": ["authorize:cimd"], "client_id": "https://client.example.com/oauth/client-metadata.json"},
    "dcr_native": {"steps": ["authorize:dcr"]},
    "credentials_by_issuer": {
      "https://auth.example.com/tenant1": "notes-desktop (pre-registered)",
      "https://auth.example.com/tenant2": "tenant2-dcr-1 (dcr)"
    },
    "registration_requests": 2
  }
}
```

## Xác minh hành vi

Từ `solution/python`, chạy:

```powershell
python -W error -m pytest -q
```

Kỳ vọng có 33 bài kiểm thử đạt. Mỗi bài kiểm thử kết thúc bằng một cuộc kiểm tra kiểm toán, đọc nhật ký
yêu cầu, xác minh từng mã thông báo đã được cấp hoặc chấp nhận, rồi đối chiếu với
các giới hạn lấy từ cấu hình: phạm vi mà mỗi máy chủ MCP xác định, hạn mức của từng
dịch vụ và chính sách IdP của từng nhóm. Mã thông báo làm mới cũng được kiểm tra
theo quyền cấp mà nó bắt nguồn từ đó. Vì vậy, không bài kiểm thử nào có thể đạt khi một luồng nào đó âm thầm
mở rộng quyền truy cập, và một bài kiểm thử siêu cấp chứng minh rằng kiểm toán phát hiện được từng kiểu mở rộng.

| Tiêu chí | Bài kiểm thử |
| --- | --- |
| Issuer và audience trong sơ đồ trao đổi ID-JAG khớp với mã thông báo thực tế | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Issuer và audience trong sơ đồ hợp đồng thông tin xác thực ứng dụng khách khớp với mã thông báo thực tế | `test_c1_client_credentials_contract_issuers_and_audiences` |
| Bảng danh tính dịch vụ so với ủy quyền người dùng khớp với dữ liệu cố định | `test_c2_service_identity_versus_user_delegation_table` |
| Chỉ siêu dữ liệu cục bộ, đã tắt socket | `test_c3_all_metadata_comes_from_local_fixtures` |
| Issuer có đường dẫn: chèn, rồi nối thêm, theo thứ tự SEP-2351 | `test_c4_pathful_issuer_insertion_then_appending_order` |
| Máy chủ ủy quyền từ chối mã thông báo làm mới, rồi ứng dụng khách ủy quyền lại với cùng các phạm vi | `test_c5_as_declines_refresh_token_client_reauthorizes_same_scope` |
| Ủy quyền người dùng với PKCE và `resource` | `test_user_delegation_auth_code_pkce_resource_indicator` |
| Ba audience riêng biệt, và máy chủ MCP không bao giờ chấp nhận ID-JAG | `test_c1_id_jag_exchange_issuers_and_audiences` |
| Mã thông báo có audience sai bị từ chối | `test_wrong_audience_token_rejected` |
| Dự phòng khi EMA không được quảng bá | `test_ema_not_advertised_falls_back_to_standard_user_delegation`, `test_ema_required_but_not_advertised_fails_cleanly` |
| Không hỗ trợ thông tin xác thực ứng dụng khách | `test_client_credentials_not_supported_fails_cleanly` |
| RFC 9207 `iss` không khớp bị từ chối trước khi yêu cầu mã thông báo | `test_rfc9207_iss_mismatch_rejected_before_token_request`, `test_rfc9207_decision_table_matches_sdk` |
| Ba bước kiểm tra issuer riêng biệt | `test_three_issuer_checks_are_distinct` |
| Làm mới không bao giờ mở rộng phạm vi | `test_refresh_never_broadens_scope` |
| EMA gia hạn bằng ID-JAG mới, không dùng mã thông báo làm mới | `test_ema_access_token_has_no_refresh_and_renews_with_new_id_jag` |
| Máy chủ ủy quyền từ chối ID-JAG không hợp lệ: sai `aud`, `resource`, `client_id`, `typ`, hoặc khóa ký, hết hạn, không có subject, hoặc phạm vi vượt quá ID-JAG | `test_as_rejects_id_jag_claim_violations` |
| IdP áp dụng chính sách nhóm và các quy tắc audience khi trao đổi mã thông báo | `test_idp_enforces_policy_on_token_exchange` |
| Thông tin xác thực ứng dụng khách nằm trong hạn mức của từng dịch vụ | `test_client_credentials_limits`, `test_client_id_colliding_with_user_subject_is_refused` |
| Cả hai endpoint mã thông báo đều từ chối nhiều phương thức xác thực ứng dụng khách bằng HTTP 400 `invalid_request` | `test_token_endpoints_reject_multiple_client_authentication_methods` |
| `Mcp-Method` và `Mcp-Name` phải khớp với phần thân | `test_mcp_request_headers_must_match_body` |
| Thông tin xác thực được lập chỉ mục theo issuer | `test_credentials_keyed_by_issuer_after_server_moves` |
| Thứ tự đăng ký, CIMD và DCR `application_type` | `test_registration_priority_pre_registered_then_cimd_then_dcr`, `test_cimd_client_id_is_portable_and_preferred_over_dcr`, `test_dcr_application_type_native_for_loopback_redirect`, `test_dcr_cannot_register_a_service_identity` |
| Các provider của MCP Python SDK hoạt động với dữ liệu cố định | `test_sdk_client_credentials_provider_with_secret`, `test_sdk_private_key_jwt_provider`, `test_sdk_identity_assertion_provider`, `test_fixture_token_verifier_matches_sdk_protocol` |
| Kiểm toán phát hiện việc mở rộng quyền | `test_audit_detects_each_kind_of_broadening` |
| Bản ghi và README này khớp với dữ liệu cố định | `test_transcripts_match_fixtures`, `test_readme_matches_fixtures` |

Bản [TypeScript](solution/typescript/README.md) chạy các bài kiểm thử bằng
cùng một quy trình kiểm toán. Từ `solution/typescript`, chạy `npm ci`, `npm run build`, và
`npm test`. Chúng bao quát ba audience, trường hợp từ chối audience sai,
cơ chế dự phòng và trường hợp thất bại rõ ràng, trường hợp không khớp RFC 9207 `iss` mã thông báo làm mới bị từ chối,
khám phá issuer có đường dẫn và thông tin xác thực được lập chỉ mục theo issuer.

## Thử nghiệm với tenant thực

Để chạy lại bài thực hành này với nhà cung cấp danh tính thực, trước tiên hãy kiểm tra siêu dữ liệu
đã công bố của họ. Tìm `authorization_grant_profiles_supported` trên máy chủ ủy quyền MCP
và `identity_chaining_requested_token_types_supported`
trên IdP. Nếu thiếu một trong hai, nhà cung cấp không hỗ trợ EMA và
ứng dụng khách của bạn nên dùng cơ chế dự phòng như trong bản ghi 04. Sau đó so sánh các mã thông báo đã giải mã
với bảng trong [Mọi mã thông báo trong bài thực hành](#every-token-in-the-lab).

> [!NOTE]
> Bài thực hành này chưa được chạy với Microsoft Entra ID, Okta hay bất kỳ
> IdP được lưu trữ nào khác. Việc một nhà cung cấp cụ thể có cấp ID-JAG hay không, và với những claim nào,
> **CHƯA ĐƯỢC XÁC MINH** ở đây. Bài học [Entra ID](../mcp-security-entra/README.md)
> trình bày một thiết lập ủy quyền người dùng hoạt động với tenant thực.

## Những điều bài thực hành này không xác minh

Những nội dung này nằm ngoài phạm vi chạy của các bài kiểm thử và mỗi nội dung đều được đánh dấu **CHƯA ĐƯỢC XÁC MINH**:

- Hành vi của các nhà cung cấp danh tính thực, bao gồm Microsoft Entra ID và Okta.
- Mạng và TLS thực. Tất cả yêu cầu đều là lời gọi hàm trong cùng tiến trình.
- Các phần của bài thực hành Python không được bản TypeScript lặp lại, chẳng hạn như
  bài kiểm thử provider SDK và đăng ký CIMD và DCR. README của bản đó liệt kê các mục này.
- Kiểm tra lint Markdown và kết xuất Mermaid của README này.
- Mức độ tuân thủ đầy đủ của máy chủ MCP. Máy chủ dữ liệu cố định chỉ trả lời `tools/call` mà thôi.
  Đối tượng capabilities của nó là đối tượng mà một kết quả `server/discover` sẽ mang theo,
  nhưng nó không cung cấp phương thức `server/discover` .
- Xác nhận SAML hoặc mã thông báo làm mới của IdP làm subject trao đổi mã thông báo.
- Quản lý khóa trong môi trường production. Dữ liệu cố định tạo khóa tạm thời khi khởi động.

## Mối liên hệ với các bài học khác

- [Bảo mật MCP](../../02-Security/README.md) giới thiệu OAuth cho MCP và có
  mẫu CIMD và DCR bằng TypeScript.
- [Entra ID](../mcp-security-entra/README.md) cấp các mã thông báo truy cập Entra thông thường
  để ủy quyền người dùng. Bài này không trình bày trao đổi ID-JAG.
- [Bản demo OAuth 2.0](../mcp-oauth2-demo/README.md) chạy một máy chủ ủy quyền Spring
  với `client_credentials`. Bản này có trước hợp đồng của phần mở rộng
  thông tin xác thực ứng dụng khách, chẳng hạn như audience của client assertion.

## Nguồn tham khảo

Đã kiểm tra ngày 2026-12-03 dựa trên các trang đã xuất bản bên dưới. Cả hai phần mở rộng ủy quyền
đều được liệt kê là **Ổn định** trong
[tổng quan về các phần mở rộng](https://modelcontextprotocol.io/extensions/overview).

### Nguồn quy phạm

| Chủ đề | Nguồn | Trạng thái |
| --- | --- | --- |
| EMA: trao đổi mã thông báo `audience` và `resource` (MUST), audience của mã thông báo truy cập (MUST), khám phá thông qua `authorization_grant_profiles_supported` | [Tổng quan về EMA](https://modelcontextprotocol.io/extensions/auth/enterprise-managed-authorization), [Đặc tả EMA 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/enterprise-managed-authorization/2026-07-28/enterprise-managed-authorization.mdx) các mục 4, 5.1, 6 | SEP-990, Ổn định |
| Định dạng ID-JAG, `typ` `oauth-id-jag+jwt`, không có mã thông báo làm mới (SHOULD NOT), siêu dữ liệu IdP | [draft-ietf-oauth-identity-assertion-authz-grant-04](https://www.ietf.org/archive/id/draft-ietf-oauth-identity-assertion-authz-grant-04.html) các mục 4.4.1, 4.4.3, 7 | Bản nháp Internet của IETF |
| Thông tin xác thực ứng dụng khách: assertion `iss`, `sub`, và `aud` (chỉ issuer), khả năng của ứng dụng khách trong `_meta`, quảng bá tùy chọn của máy chủ | [Thông tin xác thực ứng dụng khách OAuth](https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials), [đặc tả 2026-07-28](https://github.com/modelcontextprotocol/ext-auth/blob/main/specification/stable/oauth-client-credentials/2026-07-28/oauth-client-credentials.mdx) | SEP-1046, Ổn định |
| Các phần mở rộng là tùy chọn; hãy dùng cơ chế dự phòng hoặc từ chối khi không được hỗ trợ | [Tổng quan về các phần mở rộng](https://modelcontextprotocol.io/extensions/overview#graceful-degradation) | Hiện tại |
| Thứ tự khám phá issuer có đường dẫn (MUST), issuer siêu dữ liệu phải khớp chính xác (MUST) | [Khám phá máy chủ ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/authorization-server-discovery) | SEP-2351, 2026-07-28 |
| `offline_access` (MAY), không giả định có mã thông báo làm mới (MUST NOT), không nằm trong siêu dữ liệu tài nguyên (SHOULD NOT) | [Mã thông báo làm mới](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#refresh-tokens) | SEP-2207, 2026-07-28 |
| Yêu cầu nâng cấp quyền bao gồm hợp của các phạm vi | [Luồng ủy quyền nâng cấp quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | SEP-2350, 2026-07-28 |
| Phản hồi ủy quyền `iss` xác thực (MUST), không chuẩn hóa (MUST NOT) | [Xác thực phản hồi ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation), [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207#section-2.4) | 2026-07-28 |
| Thứ tự đăng ký (SHOULD), `application_type` (MUST), thông tin xác thực được lập chỉ mục theo issuer (MUST) | [Đăng ký ứng dụng khách](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration) | 2026-07-28; DCR đã lỗi thời |
| Làm mới không thể mở rộng phạm vi | [RFC 6749 mục 6](https://datatracker.ietf.org/doc/html/rfc6749#section-6) | RFC |
| URL siêu dữ liệu và issuer phải khớp | [RFC 8414](https://datatracker.ietf.org/doc/html/rfc8414) các mục 3.1 và 3.3 | RFC |
| Mã thông báo truy cập `typ` `at+jwt` và `iss` và `aud` các bước kiểm tra | [RFC 9068](https://datatracker.ietf.org/doc/html/rfc9068) mục 4 | RFC |
| Trao đổi mã thông báo, grant JWT bearer và client assertion, PKCE, chỉ báo tài nguyên, siêu dữ liệu tài nguyên được bảo vệ | [RFC 8693](https://datatracker.ietf.org/doc/html/rfc8693), [RFC 7523](https://datatracker.ietf.org/doc/html/rfc7523), [RFC 7636](https://datatracker.ietf.org/doc/html/rfc7636), [RFC 8707](https://datatracker.ietf.org/doc/html/rfc8707), [RFC 9728](https://datatracker.ietf.org/doc/html/rfc9728) | RFC |

### Thực hành trong bài thực hành, không phải đặc tả

- Lỗi `user_delegation_required` và quy tắc cấm mã thông báo dịch vụ
  gọi công cụ người dùng là chính sách máy chủ của bài thực hành này.
- Chính sách nhóm của IdP, hạn mức phạm vi theo từng dịch vụ và
  lựa chọn loại bỏ `offline_access` của máy chủ ủy quyền là các thiết lập dữ liệu cố định.
- Ủy quyền lại với cùng các phạm vi sau khi mã thông báo làm mới bị từ chối là một
  thực hành an toàn theo MUST NOT nêu trên. Đặc tả không
  quy định ứng dụng khách sẽ làm gì tiếp theo.
- Từ chối ID ứng dụng khách trùng với subject người dùng, từ chối các assertion
  bị phát lại và giới hạn thời hạn assertion ở 300 giây là những lựa chọn
  tăng cường bảo mật.
- `X-Fixture-User` đóng vai trò phiên trình duyệt. Máy chủ ủy quyền thực
  sử dụng cookie và trang đăng nhập.

Quay lại [Chủ đề nâng cao](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
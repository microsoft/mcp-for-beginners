# So sánh Skills, Server Cards và Events

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards và Events là các phần mở rộng chính thức của MCP. Cả ba đều
đang ở giai đoạn **Beta**: "Rất hoan nghênh việc sử dụng thực tế. Các thay đổi gây mất tương thích sẽ được ghi lại." Mỗi phần
đều dễ bị nhầm với một thứ không phải là nó, và không phần nào cho phép
thực hiện bất kỳ hành động nào. Trang này giải thích mỗi phần chuẩn hóa điều gì, luồng
hoạt động ra sao và những gì nó không chứng minh.

Hãy hình dung một khách sạn. Skill là quy trình in sẵn mà quầy lễ tân đưa
cho bạn, có đóng dấu quầy đã đưa cho bạn. Server Card là tấm biển ở
trước cửa. Event giống như quầy gọi điện đến phòng bạn khi có bưu kiện. Bạn sẽ
đọc quy trình trước khi làm theo, đối chiếu tấm biển với người ở
quầy, rồi vẫn tự quyết định có xuống nhận bưu kiện hay không.

Các phần mở rộng mặc định bị tắt. Máy chủ quảng bá một phần mở rộng trong
`server/discover`, và máy khách chỉ sử dụng phần đó sau khi chọn bật và thấy
Bộ SDK Python mà phòng thực hành này ghim phiên bản, `mcp==2.3.0`, không có hỗ trợ tích hợp sẵn
cho bất kỳ phần nào trong ba phần: tìm kiếm mã nguồn của nó không thấy `skills/list`,
`skills/get`, `events/list`, `events/poll`, hoặc `server-card`. Vì vậy,
phần duy nhất có thể chạy trên trang này là bài tự chọn về Server Card, được
phòng thực hành tự triển khai.

## Tổng quan nhanh

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Phần mở rộng** | `io.modelcontextprotocol/skills` | MCP Server Card, loại phương tiện `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Giai đoạn** | Beta, chưa nêu đích đến | Beta, chưa nêu đích đến | Beta, chưa nêu đích đến |
| **Nhãn Beta trên trang tổng quan phần mở rộng kể từ** | 2026-10-29 (khi đặc tả cũng chuyển sang `specification/beta/` ngày đó) | 2026-10-29 | 2026-11-20 (đặc tả được thêm vào ở giai đoạn Beta ngày 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Cuối cùng. Mở ngày 2026-04-23, hợp nhất ngày 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Cuối cùng. Mở ngày 2026-01-21, hợp nhất ngày 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Cuối cùng. Mở ngày 2026-10-05, hợp nhất ngày 2026-11-19. |
| **Điều được chuẩn hóa** | Cung cấp Agent Skills qua MCP: `skills/list`, `skills/get`, tùy chọn `resources/directory/read`, và một mục skill có frontmatter cùng bản kê tệp kèm mã băm. Tệp được đọc bằng `resources/read`. | Tài liệu JSON mô tả danh tính và thông tin kết nối của một máy chủ trước khi bạn kết nối, được tìm thấy qua AI Catalog tại `/.well-known/ai-catalog.json` | Đăng ký nhận sự kiện từ hệ thống nguồn với các đối số: `events/list`, sau đó thăm dò bằng (`events/poll`), đẩy bằng (`events/stream`), hoặc gửi qua webhook (`events/subscribe`) kèm con trỏ có thể tiếp tục |
| **Bên cung cấp** | Một máy chủ MCP đã kết nối, thông qua kết nối MCP của bạn | Người vận hành máy chủ, tại một nguồn gốc HTTP. Catalog có thể trỏ đến các thẻ trên những miền khác. | Một máy chủ MCP đã kết nối, làm cầu nối tới hệ thống nguồn, chẳng hạn như thư hoặc sự cố |
| **Thời điểm đọc** | Sau khi `server/discover` quảng bá phần mở rộng, khi máy chủ lưu trữ tạo danh sách skill hoặc mô hình hay người dùng chọn skill | Trước khi kết nối với máy chủ HTTP từ xa, chẳng hạn như để cấu hình kết nối | Sau khi `server/discover` quảng bá phần mở rộng, khi bạn đăng ký và mỗi lần có sự kiện đến |
| **Điều không được chứng minh** | Rằng skill an toàn hoặc do người bạn nghĩ là tác giả viết. Mã băm chứng minh tệp khớp với mục kê, chứ không chứng minh mục kê hay tệp đáng tin cậy. Tên skill không thể hiện quyền tác giả hay sự chứng thực. | Bất cứ điều gì có tính thẩm quyền. Máy khách KHÔNG ĐƯỢC xem nội dung thẻ là có tính thẩm quyền đối với các quyết định bảo mật hoặc kiểm soát truy cập. Mức hỗ trợ phần mở rộng có thể khác nhau tùy người dùng. Thẻ không liệt kê công cụ. | Rằng dữ liệu tải lên là đúng sự thật hoặc an toàn. Dữ liệu tải lên không đáng tin cậy, giống như kết quả công cụ. Việc nhận một sự kiện không bao giờ cho phép tác tử hành động. |
| **Không giống với** | Skills của nhà cung cấp, chẳng hạn như [skills trong các tác tử Microsoft Foundry (bản xem trước)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), do bạn tạo và quản lý phiên bản trong sản phẩm đó. Skills trên hệ thống tệp cục bộ, mà máy chủ lưu trữ KHÔNG ĐƯỢC để skill do MCP cung cấp giả dạng. Một công cụ, vốn chạy trên máy chủ thay vì hướng dẫn mô hình. | Một registry `server.json`, nơi nhà phát hành gửi nội dung lên MCP Registry trong một không gian tên đã xác thực. `server/discover`, vốn hoạt động trực tiếp theo từng kết nối. Một catalog theo từng người dùng về các công cụ bạn được phép gọi. | `notifications/tools/list_changed` và phần còn lại của họ `list_changed` , chỉ cho biết một danh sách đã thay đổi và không mang theo đối số, dữ liệu tải lên hay con trỏ. `notifications/resources/updated`. Tasks, theo dõi một thao tác do chính máy khách khởi chạy. |
| **Hỗ trợ trong `mcp==2.3.0`** | Không có | Không có. Phòng thực hành này dùng mã riêng để tải và xác thực thẻ. | Không có |
| **Trong phòng thực hành này** | Chỉ so sánh, không chạy | Bài tự chọn [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Chỉ so sánh, không chạy |

Để xem danh sách trong registry, Server Card, `server/discover`, và `tools/list`
cạnh nhau, hãy xem
[Bốn cách tìm hiểu về một máy chủ](README.md#four-ways-to-learn-about-a-server).

## Khám phá Skills gắn với nguồn gốc

Danh tính của một skill là cặp gồm nhãn mà máy chủ lưu trữ đặt cho máy chủ đã cung cấp
skill đó và URI của skill. Hai máy chủ đều có thể cung cấp
`skill://refunds/SKILL.md`, nhưng đó là hai skill không liên quan với nhau.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Máy chủ khai báo `resources` và `io.modelcontextprotocol/skills` trong
   `server/discover`. Máy khách gọi `skills/list` và `skills/get` chỉ sau khi
   thấy khai báo đó.
2. `skills/list` trả về frontmatter của từng skill và bản kê đầy đủ các
   tệp cùng mã băm SHA-256 và kích thước. Khi máy chủ lưu trữ chỉ có URI,
   `skills/get` trả về mục duy nhất đó. URI không xác định sẽ trả về `-32602`.
3. Khi máy chủ lưu trữ đọc một tệp được liệt kê, nó PHẢI xác minh kích thước và mã băm, đồng thời
   KHÔNG ĐƯỢC sử dụng nội dung không khớp. Nó cũng PHẢI đối chiếu
   `SKILL.md` frontmatter với mục kê.
4. Máy chủ lưu trữ PHẢI gắn thẻ nội dung skill bằng máy chủ nguồn gốc tại thời điểm nội dung
   được đưa vào ngữ cảnh mô hình, và PHẢI nhận diện máy chủ bằng nhãn do máy chủ lưu trữ gán,
   không phải bằng `serverInfo.name`.
5. Nếu máy chủ lưu trữ lưu lại một quyết định phê duyệt, nó PHẢI gắn quyết định đó với mọi `uri` và
   `digest` trong mục kê. Một tập hợp khác đồng nghĩa quyết định phê duyệt bị thu hồi, và
   máy chủ lưu trữ PHẢI hỏi lại trước khi tải hoặc thực thi.

Khám phá không đồng nghĩa với cấp quyền. Máy chủ lưu trữ PHẢI xem nội dung skill là đầu vào không đáng tin cậy
và KHÔNG ĐƯỢC xem nó có thẩm quyền cao hơn ngữ cảnh khác. Mã thực thi phía máy chủ lưu trữ
và trường `allowed-tools` cần có phê duyệt rõ ràng cho từng skill. Đặc tả
cho phép máy chủ lưu trữ yêu cầu phê duyệt trước cả khi tải; cách làm của phòng thực hành này là
thực hiện như vậy và hỏi lại bất cứ khi nào bản kê thay đổi.

Bài tự chọn [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
kiểm tra từng bước được đánh số dựa trên các ảnh chụp trạng thái đã ghi lại trong
`SkillsElectiveTests` trong
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Phòng thực hành này không có máy chủ `skills/list` trực tiếp.

## Truy xuất Server Card công khai

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Máy khách thực hiện khám phá ở cấp miền NÊN thử
   `/.well-known/ai-catalog.json`.
2. Mục Server Card có một `identifier`, một `type` của
   `application/mcp-server-card+json`, và chính xác một trong hai trường `url` hoặc `data`.
3. Máy khách NÊN gửi `Accept: application/mcp-server-card+json` khi
   nhận thẻ. Máy chủ CÓ THỂ lưu thẻ tại
   `<streamable-http-url>/server-card`.
4. Trong môi trường sản xuất, thẻ được lưu trữ PHẢI dùng HTTPS. HTTP chỉ dành cho phát triển cục bộ
   mà thôi, đó là lý do bài tự chọn chỉ chạy trên `127.0.0.1`.
5. Máy khách NÊN xác minh các nội dung khai báo trong thẻ với kết nối trực tiếp và
   ưu tiên các giá trị lúc chạy nếu chúng khác nhau. Máy khách KHÔNG ĐƯỢC xem nội dung thẻ
   là có tính thẩm quyền đối với các quyết định bảo mật hoặc kiểm soát truy cập.

Khám phá không đồng nghĩa với cấp quyền. Thẻ là mô tả công khai được cung cấp trước.
Thẻ không liệt kê công cụ, không dành riêng cho từng người dùng và mức hỗ trợ phần mở rộng được
thương lượng trong `server/discover`.

## Truyền tải Events từ hệ thống nguồn

Trình tự này minh họa việc truyền tải bằng thăm dò. Đẩy và webhook truyền cùng một
dạng sự kiện.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Máy khách KHÔNG ĐƯỢC gửi yêu cầu `events/*` đến máy chủ chưa
   quảng bá phần mở rộng.
2. `events/list` mô tả từng loại sự kiện. Máy khách đăng ký bằng tên
   và đối số, còn một `null` con trỏ có nghĩa là "bắt đầu từ bây giờ".
3. Mỗi lần phát sinh là `{eventId, name, timestamp, data, cursor}`. Máy khách
   lưu con trỏ và tiếp tục từ đó.
4. `truncated: true` có nghĩa là sự kiện có thể đã bị bỏ lỡ. Máy khách NÊN xem
   đó là một khoảng trống và lưu con trỏ mới.
5. Dữ liệu tải lên PHẢI được xử lý thận trọng như kết quả công cụ, và
   máy khách NÊN làm sạch hoặc cách ly chúng trước khi đưa đến mô hình.

Khám phá không đồng nghĩa với cấp quyền. Việc nhận một sự kiện không cho phép tác tử
hành động. Các lệnh gọi công cụ tiếp theo của tác tử phải qua quy trình cấp quyền MCP thông thường, và trong
một máy chủ lưu trữ như phòng thực hành này, phải qua cùng cổng phê duyệt công cụ.

> [!NOTE]
> Ba luồng này đang ở giai đoạn Beta và là tùy chọn. Bạn không cần chúng để hoàn thành
> phòng thực hành. Hãy xem [tổng quan về các phần mở rộng](https://modelcontextprotocol.io/extensions/overview)
> để biết giai đoạn hiện tại trước khi dựa vào bất kỳ phần nào trong số chúng.

## Nguồn gốc thông tin

Giai đoạn và ngày của các giai đoạn:

- [Tổng quan về phần mở rộng](https://modelcontextprotocol.io/extensions/overview),
  là nguồn của từng nhãn giai đoạn và mô tả Beta. Lịch sử của trang này tại
  `modelcontextprotocol/modelcontextprotocol` ghi lại các nhãn:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills và Server
  Cards) và `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Chuyển đặc tả Skills sang giai đoạn đặc tả/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Thêm đặc tả phần mở rộng Events ở giai đoạn Beta", 2026-11-19.
- Ngày của các yêu cầu kéo SEP lấy từ GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  và [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Các luồng và quy tắc:

- Skills:
  [tổng quan](https://modelcontextprotocol.io/extensions/skills/overview) và
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (thương lượng khả năng L35-67, URI skill L196-205, tính toàn vẹn L476-512,
  các cân nhắc về bảo mật L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) và
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, mục catalog L33-43, luồng máy khách L102-126,
  tính nhất quán L146-179, vị trí lưu trữ L181-200, bảo mật truyền tải
  L287-290).
- Events:
  [tổng quan](https://modelcontextprotocol.io/extensions/events/overview) và
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (giới thiệu L11-17, phương án dự phòng L78, con trỏ thăm dò L281, khoảng trống L689,
  dữ liệu tải lên không đáng tin cậy L823-831, cấp quyền L837-843).
- Skills của nhà cung cấp:
  [Sử dụng skills với các tác tử Microsoft Foundry (bản xem trước)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Tính năng đó có thể sử dụng skills do MCP cung cấp hay không CHƯA ĐƯỢC XÁC MINH.
- Hỗ trợ SDK: tìm kiếm trong gói `mcp==2.3.0` đã cài đặt đối với tên phương thức
  và mã định danh phần mở rộng nêu trên không cho kết quả nào.

Quay lại [phòng thực hành](README.md) hoặc đến [Đóng góp cộng đồng](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Chính sách gateway: cấp quyền cho yêu cầu mà gateway thực sự chuyển tiếp

> Bài học này hướng tới [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nhiều hệ thống triển khai MCP đặt một gateway trước máy chủ. Gateway định tuyến,
giới hạn tốc độ và cấp quyền cho lưu lượng, thường không phân tích cú pháp JSON. Kể từ
2026-07-28, các máy khách HTTP sao chép phương thức JSON-RPC, tên công cụ hoặc tài nguyên,
và các đối số công cụ được chọn vào header HTTP để gateway có thể thực hiện việc này
với chi phí thấp. Những header đó là thông tin do máy khách khai báo, không phải sự thật đã được xác nhận. Trong bài thực hành này,
bạn xây dựng một gateway xác minh rằng các header khớp với phần thân, xác thực
token, rồi cấp quyền dựa trên token và phần thân mà nó chuyển tiếp, chứ không bao giờ chỉ dựa trên
một header.

Hãy hình dung quầy lễ tân của một tòa nhà văn phòng. Nhãn khách của bạn ghi "Tầng 3,
gặp Sam." Nhân viên bảo vệ kiểm tra xem nhãn có khớp với lịch hẹn trong
sổ khách hay không, kiểm tra giấy tờ tùy thân của bạn và đưa ra quyết định dựa trên lịch hẹn và
giấy tờ đó. Nếu nhãn không khớp với lịch hẹn, bạn phải quay lại quầy lễ tân,
và chỉ riêng nhãn thì không bao giờ mở được cửa.

## Mục tiêu học tập

- Kiểm tra `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, và `Mcp-Param-*`
  so với phần thân JSON-RPC, từ chối trường hợp không khớp bằng HTTP 400 và `-32020`.
- Chú thích một đối số công cụ không bí mật bằng `x-mcp-header`, và nhận biết các
  chú thích mà đặc tả cấm.
- Tách biệt xác thực (chữ ký, nhà phát hành, đối tượng nhận, thời hạn hết hiệu lực) khỏi
  cấp quyền (phạm vi quyền), và chứng minh rằng các header được sao chiếu không bao giờ cấp quyền truy cập.
- Trả về một challenge `403 insufficient_scope` , sau đó thực hiện quy trình nâng quyền có giới hạn
  yêu cầu hợp của các phạm vi quyền và xử lý trường hợp người dùng từ chối.
- Truyền các trường W3C `traceparent`, `tracestate`, và `baggage` qua chặng MCP đến
  nhà cung cấp phía sau, đồng thời loại bỏ baggage nhạy cảm trên đường truyền.
- Thử lại một thao tác ghi bị mất phản hồi bằng ID yêu cầu mới và cùng
  khóa thao tác, để thao tác ghi chỉ diễn ra một lần.

## Điều kiện tiên quyết

Hoàn thành [Lời chào MCP được bảo vệ bằng OAuth](../mcp-oauth2-demo/README.md),
[Định tuyến yêu cầu công cụ MCP](../mcp-routing/README.md), và
[Yêu cầu phi trạng thái và handle tường minh](../../03-GettingStarted/17-stateless-core/README.md).
Ví dụ [cấp quyền CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
giới thiệu các bước kiểm tra header và RFC 9207 mà bài thực hành này tiếp nối.

| Ngôn ngữ | Môi trường chạy | SDK được ghim phiên bản | Hướng dẫn |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Lời giải Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` và `@modelcontextprotocol/client` 2.4.0 | [Lời giải TypeScript](solution/typescript/README.md) |

Bạn không cần đăng ký dịch vụ đám mây, nhà cung cấp danh tính thật hay thông tin xác thực
môi trường sản xuất. Mọi thứ chạy trên `127.0.0.1` với một nhà phát hành cục bộ có khóa ký
được cố ý công khai, vì vậy đừng bao giờ tái sử dụng khóa đó. Chính sách Azure API Management
ở cuối bài học này là phần tùy chọn, chưa được kiểm thử.

## Luồng xử lý yêu cầu

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

Mỗi lời giải đều có bốn phần giống nhau:

| Thành phần | Python | TypeScript | Chức năng |
| --- | --- | --- | --- |
| Gateway | `gateway.py` | `src/gateway.ts` | Kiểm tra tính hợp lệ, xác thực, cấp quyền, ghi nhận một span và chuyển tiếp chính xác các byte đã kiểm tra. |
| Máy chủ MCP | `server.py` | `src/server.ts` | Cung cấp `get_forecast(region)` và `book_slot(operation_key, region, slot)`, kiểm tra lại phạm vi quyền và gọi nhà cung cấp. |
| Máy khách host | `client.py` | `src/client.ts` | Sao chép header, nâng phạm vi quyền, truyền ngữ cảnh trace và thử lại an toàn khi mất phản hồi. |
| Nhà phát hành của bài thực hành | `tokens.py` | `src/tokens.ts` | Tạo và xác minh token HS256, đồng thời chạy quy trình chấp thuận và trao đổi mã giả lập. |

## Chạy bài thực hành

Từ [`solution/python`](solution/python/README.md), cài đặt SDK được ghim phiên bản và
chạy máy khách host. Máy khách khởi động nhà cung cấp, máy chủ MCP và gateway
trên các cổng loopback còn trống.

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

Kết quả dự kiến:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| Kết quả | Ý nghĩa |
| --- | --- |
| `tools/list` | Không công cụ nào bị loại, nên cả hai chú thích `x-mcp-header` đều hợp lệ. |
| `same_trace` | Span của máy chủ có cùng trace ID với host. |
| `provider hop` | Host đã gửi `tenant=contoso,user.email=alice@example.com`. Chỉ thành phần `tenant` có trong danh sách cho phép mới đến được nhà cung cấp. |
| `step-up consent` | Token có `forecast:read`. Challenge `book_slot` yêu cầu `slots:book`, và máy khách đã yêu cầu hợp của cả hai. |
| `book_slot` | Gateway đã loại bỏ phản hồi đầu tiên sau khi việc đặt chỗ được ghi nhận. Lần thử lại dùng ID yêu cầu mới và cùng khóa thao tác, nên kho dữ liệu trả lại kết quả đặt chỗ thay vì tạo thêm một lượt đặt chỗ. |

Lời giải TypeScript chỉ có các bài kiểm thử. Từ
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## Kiểm tra các header định tuyến so với phần thân

Máy khách Streamable HTTP gửi các header này trong mọi yêu cầu POST. Gateway có thể
đọc chúng mà không cần phân tích cú pháp JSON, nên trước hết phải xác minh chúng là đúng.

| Header | Nguồn trong phần thân | Bắt buộc đối với |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | Mọi yêu cầu |
| `Mcp-Method` | `method` | Mọi yêu cầu |
| `Mcp-Name` | `params.name` | `tools/call` và `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

Một phương thức không chỉ định tên nào, chẳng hạn `tools/list` hoặc `server/discover`, không có
`Mcp-Name`, và gateway chấp nhận phương thức đó:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

Nếu bắt đầu với một yêu cầu hợp lệ và thay đổi một chi tiết, gateway sẽ từ chối yêu cầu
trước khi chuyển tiếp bất cứ thứ gì. Đây là những trường hợp kiểm thử tiêu cực mà
[ví dụ bảo mật 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
gửi đến máy chủ của nó:

| Thay đổi đối với yêu cầu hợp lệ | Kết quả | Kiểm thử Python |
| --- | --- | --- |
| Xóa `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| Gửi `Mcp-Method: tools/list` với phần thân `tools/call` loại | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| Gửi `tools/call` mà không có `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| Gửi `resources/read` với `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| Xóa `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| Gửi `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` với `data.supported` | `test_older_protocol_version_rejected_400_32022` |

Yêu cầu `tools/list` hợp lệ ở trên, không có `Mcp-Name`, là
`test_tools_list_without_mcp_name_passes`.

Đối với `resources/read`, `Mcp-Name` chứa URI, ví dụ
`Mcp-Name: forecast://regions`. Một giá trị không thể truyền dưới dạng ASCII thuần túy sẽ dùng
giá trị đánh dấu `=?base64?...?=` , và gateway giải mã giá trị đó trước khi so sánh.

Gateway thực hiện các bước kiểm tra theo một thứ tự cố định, và mỗi lỗi đều dừng
yêu cầu trước khi bất cứ thứ gì được chuyển tiếp:

1. Từ chối yêu cầu từ trình duyệt `Origin` (403), phần thân không phải JSON (415), hoặc phần thân vượt quá
   64 KB (413).
2. Xác thực bearer token (401).
3. Phân tích cú pháp một yêu cầu JSON-RPC (`-32700` hoặc `-32600`).
4. Từ chối header định tuyến bị lặp, trường `MCP-Protocol-Version`
   (`-32020`)bị thiếu, hoặc phiên bản mà gateway không hỗ trợ (`-32022`).
5. Kiểm tra `Mcp-Method` và `Mcp-Name` so với phần thân (`-32020`).
6. Tra cứu công cụ hoặc phương thức trong chính sách gateway. Mọi mục không được liệt kê đều nhận
   403 `access_denied`.
7. Kiểm tra từng header `Mcp-Param-*` so với các đối số công cụ (`-32020`).
8. Kiểm tra phạm vi quyền (403 `insufficient_scope`).
9. Ghi nhận một span của gateway và chuyển tiếp các byte đã được kiểm tra.

Header không khớp với phần thân sẽ nhận HTTP 400 và lỗi JSON-RPC,
ví dụ:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## Sao chép đối số không bí mật bằng `Mcp-Param-Region`

Máy chủ có thể yêu cầu máy khách sao chép một đối số công cụ vào header `Mcp-Param-{Name}`
. Vùng dự báo không phải thông tin bí mật, nên máy chủ Python chú thích vùng này:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` sau đó trả về lược đồ thuộc tính này, và máy khách gửi
`Mcp-Param-Region: north` trong mỗi lần gọi:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

Theo đặc tả, một chú thích không hợp lệ khi giá trị của nó rỗng, không phải
token theo RFC 9110, hoặc trùng với chú thích khác khi không phân biệt chữ hoa chữ thường. Nó
cũng không hợp lệ trên tham số `number`, `object`, hoặc `array` , hoặc trên một thuộc tính
được truy cập qua `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
hoặc `$ref`. Máy khách phải loại công cụ có chú thích không hợp lệ khỏi
danh sách công cụ. Python SDK còn đi xa hơn và từ chối đăng ký công cụ đó.

> [!IMPORTANT]
> Proxy, bộ cân bằng tải và nhật ký có thể thấy giá trị header. Không bao giờ chú thích
> mật khẩu, khóa API, token hoặc dữ liệu cá nhân. Đặc tả quy định máy chủ
> **KHÔNG NÊN** làm điều này.

Gateway cũng chuyển tiếp header `Mcp-Param-*` mà nó không nhận biết, theo yêu cầu của
đặc tả, nhưng header đó không bao giờ làm thay đổi quyết định chính sách.

## Xác thực, rồi cấp quyền dựa trên phần thân

Gateway thực hiện hai bước kiểm tra riêng biệt, và có bài kiểm thử cho từng lỗi
độc lập.

**Xác thực** trả lời câu hỏi "Ai đang gọi?" Gateway xác minh
chữ ký, `iss`, `aud`, và `exp`. Token từ nhà phát hành khác sẽ bị từ chối ngay cả
khi mang mọi phạm vi quyền, và token được tạo cho tài nguyên khác cũng bị từ chối
vì đối tượng nhận phải là URL của gateway này. Cả hai đều nhận 401 `invalid_token`.
Yêu cầu không có token nhận 401 không kèm mã lỗi, cùng với `scope` và
`resource_metadata` để máy khách biết bắt đầu từ đâu:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**Cấp quyền** trả lời câu hỏi "Bên gọi này có được phép làm điều mà phần thân yêu cầu không?" Gateway
đọc tên công cụ từ phần thân (sau khi xác nhận các header khớp với phần thân) và
tra cứu phạm vi quyền cần thiết. `slots:admin` bao hàm `slots:book`, vì
máy chủ phải tính đến hệ phân cấp phạm vi quyền. Khi thiếu phạm vi quyền, một challenge duy nhất
sẽ liệt kê mọi phạm vi quyền mà thao tác cần:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

Các header được sao chiếu không bao giờ cấp quyền. Yêu cầu có header chỉ định
`get_forecast` trong khi phần thân gọi `book_slot` sẽ không vượt qua bước kiểm tra header trước khi
bất kỳ logic phạm vi quyền nào chạy. Danh tính của bên gọi chỉ đến từ claim `sub`
của token. Gateway bỏ qua `clientInfo` và chỉ chuyển tiếp các header trong danh sách cho phép
nên một header như `X-User: admin` không bao giờ đến được máy chủ.

Máy chủ MCP xác thực lại cùng token và kiểm tra lại phạm vi quyền, nên một yêu cầu
bỏ qua gateway vẫn không thể làm nhiều hơn những gì token cho phép. Khi
máy chủ gọi nhà cung cấp, nó dùng thông tin xác thực riêng, không bao giờ dùng token của người dùng.

## Nâng quyền khi thiếu phạm vi quyền

Khi host nhận được `403 insufficient_scope`, nó:

1. Đọc `scope` từ challenge.
2. Yêu cầu hợp của các phạm vi quyền đã yêu cầu trước đó và các phạm vi
   quyền trong challenge. Trong Python, `union_scopes()` từ `mcp.client.auth.utils` thực hiện việc này.
3. Chạy quy trình chấp thuận. Nhà phát hành của bài thực hành gọi một callback chấp thuận mà bài kiểm thử có thể thiết lập
   để chấp thuận, từ chối hoặc chỉ cấp một số phạm vi quyền.
4. Xác thực `iss` trong phản hồi ủy quyền có khớp với issuer đã ghi nhận hay không
   trước khi đổi mã (RFC 9207).
5. Thử lại yêu cầu ban đầu một lần với token mới và ID yêu cầu mới.

Máy khách chỉ cho phép nâng cấp quyền một lần cho mỗi máy chủ và thao tác. Nếu người dùng
từ chối, máy khách phát sinh `StepUpDeclined`, giữ nguyên token hiện có và
không nhắc lại cho thao tác đó. Các lệnh gọi mà token cũ đã cho phép
vẫn tiếp tục hoạt động. Nếu issuer chỉ cấp một phần các phạm vi quyền, lần thử lại
cũng thất bại và máy khách dừng thay vì lặp vô hạn.

> [!NOTE]
> Issuer thử nghiệm không có chuyển hướng trình duyệt, PKCE, khám phá hay đăng ký
> máy khách. Nó chỉ minh họa logic đồng ý, hợp nhất phạm vi quyền, `iss`và thử lại. Hãy dùng
> mẫu ủy quyền [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> hoặc nhà cung cấp danh tính thực để thực hiện đầy đủ luồng mã ủy quyền.

## Duy trì dấu vết xuyên qua bước chuyển tiếp MCP

Máy chủ đưa ngữ cảnh dấu vết W3C vào `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

Mỗi bước chuyển tiếp bắt đầu một span con có cùng trace ID và span ID mới:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

Các span của gateway và máy chủ là span ngang hàng vì gateway chuyển tiếp
nguyên vẹn nội dung phần thân, do đó `_meta.traceparent` vẫn chỉ đến span của máy chủ. Để
gateway trở thành nút cha của máy chủ, nó sẽ phải viết lại phần thân vừa
xác thực.

Ở bước chuyển tiếp đến nhà cung cấp, máy chủ gửi dấu vết trong các tiêu đề HTTP tiêu chuẩn. Nó
chỉ chuyển tiếp `tracestate` khi `traceparent` được phân tích cú pháp, và chỉ giữ lại
các khóa baggage nằm trong danh sách cho phép. Nó loại bỏ các thuộc tính thành viên được phân tách bằng dấu chấm phẩy
vì danh sách cho phép khóa không cho phép các thuộc tính đó. Việc này loại bỏ
`user.email` cả dưới dạng thành viên riêng lẻ lẫn dưới dạng thuộc tính của `tenant`. Giá trị
`traceparent` không hợp lệ không làm lệnh gọi thất bại. Máy chủ bắt đầu một dấu vết mới và loại bỏ
`tracestate`, theo yêu cầu của W3C Trace Context.

## Thử lại khi mất phản hồi mà không gây tác dụng phụ lần hai

Vào ngày 2026-07-28, luồng phản hồi bị lỗi làm mất yêu cầu đang xử lý. Không có
cơ chế `Last-Event-ID` phát lại. Máy khách phải gửi lại yêu cầu với
ID yêu cầu mới, vì vậy ứng dụng của bạn phải bảo đảm việc thử lại an toàn.

Gateway thử nghiệm chuyển tiếp một lệnh gọi `book_slot` , cho phép thao tác đặt chỗ được ghi nhận, rồi
trả về một luồng sự kiện rỗng. Máy khách không nhận được phản hồi và phát sinh
`ResponseLost`. Sau đó, nó gửi lại các đối số tương tự, bao gồm cùng
`operation_key`, nhưng dùng ID JSON-RPC mới. Kho lưu trữ đặt chỗ được khóa theo bên gọi
và khóa thao tác, nên trả về lượt đặt chỗ đầu tiên với `replayed: true`
thay vì đặt chỗ lần nữa. Một bài kiểm thử tương ứng cho thấy khóa mới sẽ đặt chỗ
hai lần, còn một bài khác cho thấy dùng lại khóa với các đối số khác nhau sẽ thất bại.

> [!TIP]
> Tạo khóa thao tác một lần cho mỗi ý định của người dùng, trước lần
> thử đầu tiên, và dùng lại khóa đó cho mọi lần thử lại của ý định ấy.

## Yêu cầu quy phạm và thực hành trong phòng thử nghiệm

| Quy tắc | Cấp độ | Nguồn | Bằng chứng trong phòng thử nghiệm |
| --- | --- | --- | --- |
| Gửi `Mcp-Method` trong mọi yêu cầu và `Mcp-Name` trong `tools/call`, `resources/read`, và `prompts/get` | BẮT BUỘC | [Tiêu đề yêu cầu tiêu chuẩn](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | Kiểm thử định tuyến |
| Từ chối bằng mã 400 nếu thiếu tiêu đề định tuyến hoặc tiêu đề không khớp, và `-32020` | PHẢI | [Xác thực phía máy chủ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Kiểm thử định tuyến |
| Trung gian dựa vào các tiêu đề được phản chiếu phải từ chối nếu thiếu phiên bản hoặc phiên bản cũ hơn | NÊN | [Xác thực phía máy chủ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | Kiểm thử phiên bản |
| Máy chủ có thể chú thích tham số; máy khách phản chiếu các chú thích đó và loại bỏ công cụ có chú thích không hợp lệ | CÓ THỂ / PHẢI | [Tiêu đề tùy chỉnh từ tham số công cụ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` kiểm thử |
| Không chú thích tham số nhạy cảm | KHÔNG NÊN | [Công cụ: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` là giá trị duy nhất được chú thích |
| Xác thực giá trị tiêu đề dựa trên phần thân; chuyển tiếp các `Mcp-Param-*` tiêu đề không được nhận diện | PHẢI | [Hành vi máy chủ đối với tiêu đề tùy chỉnh](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` kiểm thử |
| Xác thực tiêu đề `Origin` và từ chối giá trị không hợp lệ bằng mã 403 | PHẢI | [Bảo mật và điểm cuối](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | Kiểm thử Origin |
| Xác thực audience của token; trả về mã 401 nếu token không hợp lệ hoặc hết hạn | PHẢI | [Xử lý token](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | Kiểm thử xác thực |
| Không chuyển tiếp token của máy khách đến API phía trên | KHÔNG ĐƯỢC | [Các lưu ý về bảo mật](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | Kiểm thử thông tin xác thực của nhà cung cấp |
| Trả về mã 403 với `insufficient_scope`, `scope`, và `resource_metadata`, liệt kê tất cả phạm vi quyền cần thiết trong một thử thách | NÊN | [Lỗi thiếu phạm vi quyền khi chạy](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | Kiểm thử phạm vi quyền |
| Tính đến hệ phân cấp phạm vi quyền | PHẢI | [Luồng ủy quyền nâng cấp quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` kiểm thử |
| Yêu cầu hợp các phạm vi quyền, chỉ thử lại tối đa vài lần và theo dõi số lần thử | NÊN | [Luồng ủy quyền nâng cấp quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | Kiểm thử nâng cấp quyền |
| Xác thực giá trị `iss` nếu có, trước khi đổi mã | PHẢI | [Xác thực phản hồi ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | Kiểm thử RFC 9207 |
| Khi có, `traceparent`, `tracestate`, và `baggage` tuân theo định dạng W3C | PHẢI | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | Kiểm thử dấu vết |
| Gửi lại yêu cầu từ luồng bị lỗi với ID yêu cầu mới | PHẢI | [Mục 9 trong nhật ký thay đổi](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | Kiểm thử phản hồi bị mất |
| Từ chối công cụ không xác định, chỉ cho phép tiêu đề chuyển tiếp nằm trong danh sách, lọc baggage, dùng khóa thao tác | Thực hành | Phòng thử nghiệm này | Tất cả nhóm kiểm thử |

## Ánh xạ các bước kiểm tra sang Azure API Management (không bắt buộc)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) phác họa các bước kiểm tra tương tự dưới dạng chính sách Azure API
Management, theo
[Cấu hình ranh giới APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
Nó sử dụng `validate-jwt` để xác thực, phân tích phần thân bằng
`preserveContent: true`, so sánh `Mcp-Method`, `Mcp-Name`, và
`Mcp-Param-Region` với phần thân, kiểm tra phạm vi quyền từ token đã xác thực, rồi
chuyển tiếp yêu cầu bằng `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` là phần tùy chọn chưa được kiểm thử. Phần này chưa được triển khai hay chạy. Hãy kiểm thử
> trong một phiên bản API Management phi sản xuất trước khi dựa vào nó. Các bài kiểm thử
> Python và TypeScript là hành vi tham chiếu.

## Những khác biệt giữa các SDK bạn sẽ nhận thấy

- **Chú thích không hợp lệ:** Python phát sinh `InvalidSignature` khi bạn đăng ký
  công cụ. TypeScript 2.4.0 ghi cảnh báo nhưng vẫn đăng ký, vì vậy bài kiểm thử
  TypeScript kiểm tra bộ quét chú thích riêng của gateway.
- **Kiểm tra định tuyến:** Phần `classify_inbound_request()` của Python kiểm tra `Mcp-Name`.
  SDK TypeScript giữ các bước kiểm tra sự hiện diện và tên ở bên trong, nên
  `src/gateway.ts` tự thực hiện chúng.
- **Thử thách khi thiếu token:** Cả hai gateway thử nghiệm đều không gửi mã lỗi khi
  thiếu token, theo khuyến nghị trong mục 3.1 của RFC 6750. SDK TypeScript tự
  thêm `requireBearerAuth` của nó `invalid_token`.
- **Cấu trúc liên kết:** Python chạy gateway, máy chủ và nhà cung cấp dưới dạng ba trình lắng nghe
  loopback. TypeScript chỉ chạy gateway trên loopback và gọi
  máy chủ cùng nhà cung cấp ngay trong tiến trình.

## Xác minh hành vi

Python có 44 bài kiểm thử trong `test_gateway.py`, còn TypeScript có 27 bài kiểm thử trong
`test/gateway.test.ts`. Chúng chạy ngoại tuyến và dùng các cổng loopback tạm thời.

| Tiêu chí | Kiểm thử Python | Kiểm thử TypeScript |
| --- | --- | --- |
| Yêu cầu hợp lệ không có `Mcp-Name` được chấp nhận | `test_tools_list_without_mcp_name_passes` | "Danh sách tools/không có Mcp-Name vẫn được chấp nhận" |
| `Mcp-Name` là URI trên `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | Chưa được chuyển đổi |
| Thiếu hoặc không khớp `Mcp-Method` bị trả về mã 400 và `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "Thiếu Mcp-Method bị từ chối với mã 400 và -32020", "Mcp-Method không khớp với phần thân bị từ chối" |
| Thiếu hoặc không khớp `Mcp-Name` bị từ chối và không được chuyển tiếp | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name không khớp với phần thân bị từ chối và không được chuyển tiếp", "lệnh gọi tools/không có Mcp-Name bị từ chối và không được chuyển tiếp" |
| Phiên bản giao thức được kiểm tra | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "Thiếu phiên bản giao thức trả về -32020 và phiên bản cũ hơn trả về -32022" |
| Tiêu đề lặp lại, `Origin`, và GET bị từ chối | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "Tiêu đề định tuyến lặp lại bị từ chối" |
| Chú thích `Mcp-Param-Region` hợp lệ được phản chiếu và xác thực | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "Lược đồ được liệt kê có x-mcp-header và máy khách SDK phản chiếu nó" |
| Chú thích không hợp lệ bị từ chối | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "Chú thích x-mcp-header hợp lệ và không hợp lệ" |
| Tiêu đề/không khớp với phần thân hoặc bị thiếu `Mcp-Param` bị từ chối | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "Tiêu đề Region không khớp với phần thân bị từ chối và không được chuyển tiếp", "Tiêu đề Region bị thiếu bị từ chối" |
| Tiêu đề `Mcp-Param` không được nhận diện vẫn được chuyển tiếp và không cấp quyền nào | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | Chưa được chuyển đổi |
| Xác thực: thiếu token, issuer, audience, thời hạn, chữ ký | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "Thiếu token trả về mã 401 kèm siêu dữ liệu tài nguyên và không có mã lỗi", "Token từ sai issuer trả về mã 401 dù có đủ mọi phạm vi quyền", "Token dành cho tài nguyên khác trả về mã 401", "Token hết hạn trả về mã 401" |
| Ủy quyền: phạm vi quyền, tách biệt với issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "Thiếu phạm vi quyền trả về mã 403 insufficient_scope kèm phạm vi quyền cần yêu cầu" |
| Tiêu đề được ánh xạ và `clientInfo` không cấp quyền | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "Tiêu đề được ánh xạ không cấp quyền: tiêu đề chỉ định một công cụ được phép, còn phần thân chỉ định công cụ khác", "danh tính lấy từ token, không phải clientInfo hay tiêu đề" |
| Máy chủ kiểm tra lại phạm vi quyền | `test_server_rechecks_scope_when_gateway_bypassed` | "máy chủ kiểm tra lại phạm vi quyền khi bỏ qua gateway" |
| Nâng cấp quyền: thử thách, đồng ý, hợp nhất, thử lại một lần | `test_step_up_challenge_consent_union_and_single_retry` | "thử thách, đồng ý, hợp nhất phạm vi quyền và thử lại một lần" |
| Từ chối nâng cấp quyền vẫn giữ quyền truy cập hiện có và không lặp lại | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "từ chối vẫn giữ quyền truy cập hiện có và không lặp lại" |
| Giới hạn số lần thử lại khi nâng cấp quyền | `test_step_up_bounded_when_issuer_grants_subset` | "giới hạn số lần thử lại khi issuer chỉ cấp một phần phạm vi quyền" |
| RFC 9207 `iss` được kiểm tra trước khi đổi mã | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: iss sai hoặc bị thiếu sẽ dừng trước khi đổi token" |
| Cùng trace ID và liên kết cha chính xác đến nhà cung cấp | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "cùng trace ID, span ID mới, giữ tracestate, loại bỏ baggage nhạy cảm" |
| `tracestate` được giữ lại, baggage nhạy cảm bị loại bỏ, token người dùng không được chuyển tiếp | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "cùng trace ID, span ID mới, giữ tracestate, loại bỏ baggage nhạy cảm" |
| Giá trị `traceparent` không hợp lệ bắt đầu một dấu vết mới | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent không hợp lệ bắt đầu một dấu vết mới thay vì làm lệnh gọi thất bại" |
| Phản hồi bị mất: ID mới, cùng khóa, một tác dụng phụ, không có `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "ID yêu cầu mới, cùng khóa thao tác, một lượt đặt chỗ" |
| Phản hồi bị mất khi không còn lần thử lại sẽ phát sinh `ResponseLost` | `test_fresh_key_retry_would_double_book` | “khi hết số lần thử lại, phản hồi bị mất sẽ hiển thị dưới dạng ResponseLost” |
| Một khóa mới tạo đặt chỗ hai lần, còn khóa được dùng lại với đối số mới sẽ thất bại | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | Chưa được chuyển |
| Kết quả demo được ghi lại trong tài liệu khớp | `test_documented_demo_output` | Không áp dụng |

## Những gì bài thực hành này không đề cập

- Nhà cung cấp danh tính thực, chuyển hướng trình duyệt, PKCE, máy chủ ủy quyền
  khám phá, đăng ký ứng dụng khách và mã thông báo làm mới.
- SDK OpenTelemetry và bộ xuất. Bài thực hành ghi các span vào bộ nhớ để các bài kiểm thử
  có thể xác nhận chúng.
- Lưu bộ nhớ đệm phản hồi tại cổng gateway. Kiểm tra từng kết quả `cacheScope` trước khi một
  bộ trung gian dùng chung lưu vào bộ nhớ đệm.
- Phần mở rộng Tasks, giới hạn tốc độ và quản lý khóa trong môi trường thực tế.

## Nguồn gốc

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`, và
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (từ chối một giá trị không hợp lệ `x-mcp-header` khi đăng ký) và
  `src/mcp/client/auth/utils.py` (`union_scopes` và
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) và
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- Các mẫu trong bài thực hành tuân theo `02-Security/samples/cimd-dcr-auth` trong
  kho lưu trữ này mà không thay đổi nó.
- [Giao vận HTTP có thể truyền luồng](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [Ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  và [nhật ký thay đổi ngày 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/), và
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

Quay lại các bài học về [Chủ đề nâng cao](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
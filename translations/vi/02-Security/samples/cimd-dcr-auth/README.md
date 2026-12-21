# Mẫu ủy quyền CIMD

Bài học này hướng đến [Đặc tả MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Phòng thực hành nâng cao tùy chọn. Thời gian dự kiến:** 60–120 phút, không tính thời gian thiết lập,
tải xuống, cấu hình nhà cung cấp và cấp phát đám mây. Hãy hoàn thành
[bài học bảo mật](../../README.md), [xác thực đơn giản](../../../03-GettingStarted/11-simple-auth/README.md),
và [bài học OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md) trước.
Phòng thực hành này yêu cầu một nhà cung cấp ủy quyền bên ngoài tương thích và một điểm cuối
HTTPS công khai; các bài kiểm thử cục bộ thì không cần.
Các [thuật ngữ nâng cao](../../README.md#terms-for-the-advanced-references)
định nghĩa JWT, PKCE và các khái niệm ủy quyền liên quan.

Mẫu TypeScript này so sánh hai cách mà một ứng dụng khách OAuth có thể lấy danh tính
trước khi truy cập máy chủ MCP được bảo vệ:

- **Tài liệu siêu dữ liệu ID ứng dụng khách (CIMD)** sử dụng một URL HTTPS ổn định làm
  `client_id`. Đây là cơ chế được ưu tiên cho các ứng dụng khách và máy chủ ủy quyền
  không có mối quan hệ nào từ trước.
- **Đăng ký ứng dụng khách động (DCR)** yêu cầu máy chủ ủy quyền cấp
  một ID ứng dụng khách không mang ý nghĩa tại thời điểm chạy. MCP `2026-07-28` chỉ giữ DCR để đảm bảo
  khả năng tương thích ngược.

Mẫu này sử dụng MCP TypeScript SDK v2 ổn định và
MCP `2026-07-28` mô hình yêu cầu không trạng thái. Mẫu được thiết kế cho máy chủ ủy quyền OAuth 2.1/OpenID
Connect bên ngoài như Auth0. Máy chủ MCP là máy chủ tài nguyên: nó xác thực mã thông báo truy cập nhưng không xác thực người dùng hay cấp
mã thông báo.
(trống)

**Mục tiêu:** [MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28/),
máy chủ TypeScript/ứng dụng khách/lõi **2.4.0**, bộ điều hợp Node **2.1.2**, và bộ điều hợp
Express **2.0.2**. Máy chủ từ chối lưu lượng truy cập cũ; các ứng dụng khách kiểm thử ghim
phiên bản sửa đổi thay vì bật cơ chế dự phòng cũ tự động. Hãy tuân theo
[các yêu cầu ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
và [các biện pháp bảo mật tốt nhất](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

## Mục tiêu học tập

Sau khi hoàn thành mẫu này, bạn sẽ có thể:

- Giải thích vì sao CIMD được ưu tiên hơn DCR cho các ứng dụng khách MCP mới.
- Công bố một tài liệu CIMD hợp lệ cho ứng dụng khách gốc công khai.
- Cấu hình máy chủ tài nguyên MCP để khám phá OAuth và xác thực JWT.
- Thử nghiệm CIMD và DCR với cùng một máy chủ MCP và máy chủ ủy quyền.
- Thực thi phạm vi OAuth bên trong một công cụ MCP.
- Xác định trách nhiệm nào thuộc về ứng dụng khách, máy chủ tài nguyên và
  máy chủ ủy quyền.

## Kiến trúc

```mermaid
flowchart LR
    Client[MCP Inspector or client]
    CIMD[HTTPS client metadata document]
    AS[OAuth authorization server]
    MCP[MCP resource server]

    Client -->|CIMD: URL client_id| AS
    AS -->|fetch and validate| CIMD
    Client -->|DCR fallback: POST registration_endpoint| AS
    AS -->|access token| Client
    Client -->|Bearer token and MCP request| MCP
    MCP -->|discover keys and validate token| AS
```

Máy chủ ủy quyền lựa chọn và xác thực cơ chế đăng ký.
Máy chủ MCP chỉ thấy `client_id` tuyên bố đã được xác minh cuối cùng. URL HTTPS
có đường dẫn mang hình thức của mã định danh CIMD; điều đó không chứng minh nhà cung cấp
đã xác thực tài liệu siêu dữ liệu. ID không mang ý nghĩa không đủ để chứng minh DCR vì một
ứng dụng khách được đăng ký trước cũng có thể dùng ID không mang ý nghĩa; tùy chọn
`DCR_CLIENT_ID_PREFIX` thiết lập này cung cấp gợi ý minh họa dành riêng cho nhà cung cấp.

## Thứ tự ưu tiên đăng ký

Các ứng dụng khách MCP hỗ trợ mọi cơ chế nên sử dụng thứ tự sau:

1. Dùng thông tin ứng dụng khách đã đăng ký trước nếu thông tin đó đã có sẵn.
2. Dùng CIMD khi máy chủ ủy quyền quảng bá
   `client_id_metadata_document_supported: true`.
3. Chỉ dùng DCR làm phương án dự phòng khi máy chủ quảng bá
   `registration_endpoint`.
4. Yêu cầu người dùng cung cấp thông tin ứng dụng khách đã đăng ký trước nếu không có lựa chọn nào ở trên
   khả dụng.

## Bố cục dự án

```text
src/
  config.ts          Environment validation
  app.ts             Protected HTTP application and modern-only handler
  dcr.ts             DCR compatibility request
  mcp.ts             MCP tools and scope checks
  oauth.ts           Authorization metadata and JWT verification
  register-dcr.ts    DCR command-line helper
  registration.ts    CIMD document and mechanism classification
  server.ts          Express, OAuth discovery, and MCP endpoint
test/
  dcr.test.ts
  oauth.test.ts
  registration.test.ts
  server.test.ts
  flow.test.ts       Local authorization-code/PKCE exchange through the SDK
  fixture.ts         Isolated test issuer, keys, and resource server
  inspector.test.ts  Optional real Inspector CLI integration
```

## Điều kiện tiên quyết

- Node.js **26.14.0 LTS** hoặc mới hơn. Các tập lệnh sử dụng `--env-file` và `--import`.
- Một máy chủ ủy quyền OAuth 2.1/OpenID Connect hỗ trợ:
  - Luồng mã ủy quyền với S256 PKCE.
  - OAuth Protected Resource Metadata và Resource Indicators.
  - Mã thông báo truy cập JWT và điểm cuối JWKS.
  - CIMD, cùng DCR nếu bạn muốn so sánh phương án dự phòng cũ.
- MCP Inspector **2.18.0** hoặc một ứng dụng khách MCP hiện đại được chỉ định rõ ràng `2026-07-28` .
- Một URL HTTPS công khai cho tài liệu CIMD. Đường hầm phát triển phù hợp
  cho phòng thực hành; hãy dùng tên miền ổn định trong môi trường sản xuất.

## Cài đặt và kiểm thử

Từ thư mục gốc của kho lưu trữ, chuyển đến thư mục mẫu:

```bash
cd 02-Security/samples/cimd-dcr-auth
```

Trong PowerShell, hãy dùng `cd 02-Security\samples\cimd-dcr-auth` thay vào đó. Sau đó chạy:

```bash
npm ci
npm run build
npm test
```

Các bài kiểm thử sử dụng khóa ký cục bộ tạm thời, một bên phát hành kiểm thử loopback và
cùng ứng dụng HTTP cùng bộ xác minh JWT được dùng bởi `npm start`. Chúng không cần tài khoản máy chủ
ủy quyền. Lần chạy thành công sẽ kết thúc mà không có bài kiểm thử nào thất bại.
Các bài kiểm thử bao gồm:

- Hình thức tài liệu CIMD và các ràng buộc URL.
- Phân loại chính xác các ID ứng dụng khách dạng URL và dạng không mang ý nghĩa.
- Xử lý yêu cầu và phản hồi DCR.
- Từ chối các điểm cuối DCR không an toàn, ngoại trừ loopback.
- Xác thực chữ ký JWT, bên phát hành, đối tượng nhận, thời hạn, ID ứng dụng khách và phạm vi.
- Khám phá và cả hai công cụ qua HTTP thực, không cần tiêu đề bắt tay hay phiên.
- `resultType`gợi ý bộ nhớ đệm riêng tư, tiêu đề HTTP bắt buộc và `-32022` lỗi.
- Kiểm tra/Origin, phân tích Bearer, từ chối mã thông báo và nâng cấp phạm vi qua HTTP `403` .
- Trao đổi mã ủy quyền S256 với `resource` và thông tin xác thực được khóa theo bên phát hành
  bằng ứng dụng khách SDK chính thức. Bộ giả lập mô phỏng sự đồng ý của người dùng;
  đây không phải là kiểm thử đăng nhập qua trình duyệt tương tác hay nhà cung cấp thực.
- Kiểm tra RFC 9207 trước khi trao đổi mã, bao gồm trường `iss` không có
  quảng bá và trường `iss` bị thiếu khi hỗ trợ được quảng bá.
- Đăng ký mới sau khi chọn một máy chủ ủy quyền khác.

Bộ giả lập không tải URL CIMD công khai và cũng không triển khai máy chủ
ủy quyền cho môi trường sản xuất. Việc lưu trữ tài liệu HTTPS công khai, cấu hình sự đồng ý của nhà cung cấp,
xác thực CIMD, chính sách mã thông báo làm mới và cấu hình bảng điều khiển vẫn cần
được xác minh thủ công.

### Tích hợp Inspector

Đặt `INSPECTOR_CLI` thành đường dẫn tuyệt đối đến điểm vào CLI Inspector đã cài đặt hoặc được xây dựng từ mã nguồn
2.18.0, rồi chạy:

```powershell
$env:INSPECTOR_CLI = "C:\path\to\inspector\clients\cli\build\index.js"
npm run test:inspector
```

Lệnh này khởi chạy các dịch vụ loopback biệt lập, chạy Inspector thực với
`--transport http --protocol-era modern --connect-timeout 15000`, liệt kê các
công cụ, gọi cả hai công cụ bằng JWT kiểm thử đã xác minh, rồi tắt mọi thứ.
Lệnh này không sử dụng trạng thái OAuth đã lưu của bạn.

## Cấu hình máy chủ ủy quyền

Tên điều khiển chính xác tùy theo nhà cung cấp. Hãy cấu hình các khả năng sau:

1. Tạo một máy chủ API hoặc tài nguyên có mã định danh khớp chính xác với URL MCP của bạn,
   bao gồm `/mcp`, ví dụ `http://127.0.0.1:3001/mcp`.
2. Sử dụng mã thông báo truy cập RS256 và bao gồm một `client_id` hoặc `azp` tuyên bố.
3. Thêm `tool:greet` quyền hoặc phạm vi.
4. Bật luồng mã ủy quyền với S256 PKCE cho ứng dụng khách gốc công khai.
5. Bật Client ID Metadata Documents.
6. Chỉ để so sánh, hãy bật Dynamic Client Registration.
7. Đảm bảo siêu dữ liệu máy chủ ủy quyền quảng bá:
   - `issuer`
   - `authorization_endpoint`
   - `token_endpoint`
   - `jwks_uri`
   - `client_id_metadata_document_supported: true`
   - `registration_endpoint` khi DCR được bật
   - `code_challenge_methods_supported: ["S256"]`
   - `authorization_response_iss_parameter_supported: true` khi phản hồi
     bao gồm RFC 9207 `iss`

### Ví dụ Auth0

Với Auth0, hãy bật Client ID Metadata Document Registration, OIDC Dynamic
Application Registration và khả năng tương thích Resource Parameter. Tạo một API
có mã định danh là URL MCP chính xác và thêm `tool:greet` quyền.
Cho phép người dùng kiểm thử và các ứng dụng khách bên thứ ba yêu cầu quyền đó.

Bảng điều khiển của nhà cung cấp và các tính năng khả dụng thay đổi theo thời gian. Hãy kiểm tra
tài liệu của nhà cung cấp trước khi dùng các thiết lập này ngoài phạm vi phòng thực hành.

## Cấu hình mẫu

Tạo `.env` từ ví dụ:

```powershell
Copy-Item .env.example .env
```

Trên các shell tương thích với bash:

```bash
cp .env.example .env
```

Đặt các giá trị sau:

```dotenv
MCP_SERVER_URL=http://127.0.0.1:3001/mcp
AUTHORIZATION_SERVER_ISSUER=https://your-tenant.example.com/
AUTHORIZATION_SERVER_METADATA_URL=https://your-tenant.example.com/.well-known/openid-configuration
CLIENT_METADATA_URL=https://your-public-host.example.com/client-metadata.json
OAUTH_REDIRECT_URIS=http://127.0.0.1:6274/oauth/callback
DCR_CLIENT_ID_PREFIX=tpc_
```

Các chi tiết quan trọng:

- `AUTHORIZATION_SERVER_ISSUER` phải khớp chính xác với `issuer` trong siêu dữ liệu máy chủ ủy quyền được khám phá, bao gồm cả dấu gạch chéo ở cuối.
  (trống)
- `MCP_SERVER_URL` phải khớp với đối tượng nhận của mã thông báo truy cập.
- `CLIENT_METADATA_URL` phải dùng HTTPS, có đường dẫn không phải đường dẫn gốc và là
  URL công khai phục vụ tuyến siêu dữ liệu. Chuỗi truy vấn và đoạn URL bị
  từ chối để tuyến và `client_id` luôn giống hệt nhau.
- `OAUTH_REDIRECT_URIS` là danh sách cho phép phân tách bằng dấu phẩy. Giá trị mặc định là callback loopback của
  MCP Inspector.
- `DCR_CLIENT_ID_PREFIX` là tùy chọn và dành riêng cho nhà cung cấp. Để trống nếu
  nhà cung cấp của bạn không có tiền tố DCR đáng tin cậy.

## Công bố tài liệu CIMD

Khởi chạy một đường hầm chuyển tiếp nguồn HTTPS công khai đến `127.0.0.1:3001`.
Đặt `CLIENT_METADATA_URL` thành nguồn đó cộng với `/client-metadata.json`, rồi chạy:

```bash
npm run build
npm start
```

Xác minh cả hai tài liệu khám phá:

```bash
curl http://127.0.0.1:3001/health
curl http://127.0.0.1:3001/client-metadata.json
curl http://127.0.0.1:3001/.well-known/oauth-protected-resource/mcp
```

Điểm cuối health trả về `{"status":"ok"}`; các điểm cuối siêu dữ liệu trả về
JSON. Kiểm tra `client_id` trong siêu dữ liệu ứng dụng khách và mã định danh tài nguyên
trong siêu dữ liệu tài nguyên được bảo vệ, đối chiếu với các URL đã cấu hình.

Trường `client_id` được trả về từ URL siêu dữ liệu HTTPS công khai phải giống hệt từng byte
với URL đó. Máy chủ ủy quyền phải xác thực tài liệu và
URI chuyển hướng của tài liệu trước khi cấp mã thông báo.

> [!NOTE]
> Mẫu lưu trữ tài liệu ứng dụng khách và máy chủ tài nguyên MCP trong cùng một tiến trình
> để giữ cho phòng thực hành gọn nhẹ. Trong môi trường sản xuất, ứng dụng khách MCP tự sở hữu và lưu trữ tài liệu CIMD
> độc lập với máy chủ tài nguyên.

## So sánh CIMD và DCR

Khởi chạy MCP Inspector:

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

Dùng Streamable HTTP và kết nối đến `http://127.0.0.1:3001/mcp`.
Dùng Inspector 2.18.0 ở **chế độ giao thức** hiện đại; không chọn phương án dự phòng
cũ tự động. Nếu registry chưa phát hành 2.18.0, hãy dùng
[nguồn bản phát hành chính thức](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
thay vì dùng một phiên bản Inspector cũ hơn.

### CIMD (Ưu tiên)

1. Nhập URL công khai `CLIENT_METADATA_URL` làm OAuth Client ID.
2. Yêu cầu `tool:greet` cùng mọi phạm vi danh tính mà nhà cung cấp yêu cầu.
3. Hoàn tất đăng nhập và chấp thuận.
4. Gọi `registration-info`. Lệnh này báo cáo `mechanism: "cimd"`.
5. Gọi `greet` với `{"name":"Ada"}`. Với `tool:greet`, kết quả văn bản của lệnh là
   `Hello, Ada.` Nếu thiếu phạm vi đó, máy chủ sẽ gửi yêu cầu xác thực thay thế.

### DCR (Phương án dự phòng tương thích)

1. Xóa trạng thái OAuth đã lưu của Inspector.
2. Để trống OAuth Client ID để Inspector có thể dùng
   `registration_endpoint`.
3. đã quảng bá. Hoàn tất đăng nhập và chấp thuận.
4. Gọi `registration-info`.
5. Nếu `DCR_CLIENT_ID_PREFIX` khớp với ID do nhà cung cấp tạo, công cụ
   báo cáo `mechanism: "dcr"`; nếu không, công cụ sẽ báo cáo chính xác
   `opaque-client-id`.

Bạn cũng có thể minh họa trực tiếp yêu cầu đăng ký:

```bash
npm run build
npm run register:dcr
```

Trình trợ giúp in ID ứng dụng khách được trả về nhưng không bao giờ in bí mật ứng dụng khách.
Hãy coi mọi bí mật được trả về là thông tin nhạy cảm và lưu trữ trong kho bí mật phù hợp.

## Khắc phục sự cố

- **Thiếu biến môi trường:** Kiểm tra `.env` đối chiếu với `.env.example` rồi khởi động lại máy chủ. Đừng chia sẻ mã thông báo hoặc bí mật khi yêu cầu trợ giúp.
  (trống)
- **Sai lệch bên phát hành hoặc đối tượng nhận:** So sánh chính xác bên phát hành đã cấu hình,
  bao gồm dấu gạch chéo ở cuối, với siêu dữ liệu của nhà cung cấp. Đối tượng nhận của mã thông báo
  phải khớp với `MCP_SERVER_URL`, bao gồm cả `/mcp`.
- **Phạm vi không đủ:** Yêu cầu `tool:greet` từ nhà cung cấp và lấy
  mã thông báo mới trước khi gọi `greet`.
- **Không tải được CIMD:** Xác minh rằng URL siêu dữ liệu HTTPS công khai có thể
  được nhà cung cấp truy cập và khớp chính xác với URL được trả về `client_id`.
  Hỗ trợ và thiết lập chấp thuận tùy thuộc nhà cung cấp.
- **Không có gói Inspector:** Dùng bản phát hành mã nguồn chính thức được liên kết
  ở trên; bộ kiểm thử cục bộ không cần Inspector.

Dừng máy chủ bằng Ctrl+C và dừng đường hầm phát triển khi hoàn tất.

## Công cụ

| Công cụ | Phạm vi bắt buộc | Mục đích |
| --- | --- | --- |
| `registration-info` | Ứng dụng khách đã xác minh | Báo cáo loại ID ứng dụng khách |
| `greet` | `tool:greet` | Minh họa việc ủy quyền theo từng công cụ |

## Ghi chú bảo mật

- Xác thực chữ ký JWT thông qua điểm cuối JWKS của máy chủ ủy quyền.
- Yêu cầu bên phát hành và đối tượng nhận phải khớp chính xác.
- Yêu cầu các trường thời hạn và ID ứng dụng khách.
- Không bao giờ chấp nhận mã thông báo được cấp cho tài nguyên khác.
- Không bao giờ chuyển tiếp mã thông báo MCP đến API phía sau.
- Ràng buộc thông tin xác thực DCR với bên phát hành đã tạo ra chúng.
- Khóa mã thông báo và đăng ký theo bên phát hành; đăng ký lại khi đổi
  máy chủ ủy quyền. Trước khi trao đổi mã, hãy so sánh mọi trường
  `iss` hiện có với bên phát hành đã ghi nhận trước khi chuyển hướng, ngay cả khi trường đó chưa được
  quảng bá. Từ chối nếu thiếu trường `iss` khi siêu dữ liệu quảng bá hỗ trợ.
- Xác thực chính xác các URI chuyển hướng CIMD.
- Áp dụng biện pháp kiểm soát SSRF khi máy chủ ủy quyền truy xuất URL CIMD.
- Thực thi chính sách về địa chỉ đã phân giải và chuyển hướng đối với OAuth/các lần truy xuất CIMD, giới hạn
  kích thước phản hồi/thời gian chờ và lưu lượng mạng đi ra bị hạn chế. Phòng thực hành cục bộ này kiểm tra
  các lược đồ điểm cuối được cấu hình và danh tính issuer, chứ không phải một
  chính sách SSRF đa dụng cho siêu dữ liệu công khai bất kỳ.
- Sử dụng HTTPS cho các điểm cuối ủy quyền và siêu dữ liệu bên ngoài loopback
  trong môi trường phát triển.
- Không suy luận về DCR từ client ID không minh bạch trừ khi nhà cung cấp công bố một
  quy ước định danh đáng tin cậy.

## Hành vi hiện tại trên đường truyền

Mỗi yêu cầu đều mang theo phiên bản giao thức dành riêng, thông tin client và các khả năng
trong `_meta`. Ngoài ra, HTTP yêu cầu `MCP-Protocol-Version`, `Mcp-Method`,
và `Mcp-Name` cho `tools/call`. SDK cung cấp và xác thực các trường này.
Sử dụng `server/discover`, không phải `initialize`; GET và DELETE trả về `405`.
Máy chủ xác thực `Host` và một giá trị `Origin`có trong yêu cầu, xác minh từng JWT và
gửi thử thách `greet` với `403 insufficient_scope` trước khi gọi nếu cần.
`registration-info` vẫn hoạt động với token đã xác minh nhưng thiếu `tool:greet`.

SDK phát ra `resultType: "complete"` và mặc định các kết quả khám phá có thể lưu vào bộ nhớ đệm ở dạng/danh sách
thành `ttlMs: 0`, `cacheScope: "private"`. Mẫu này chỉ công bố các công cụ: không triển khai tài nguyên, lời nhắc, đăng ký theo dõi hoặc tương tác MRTR.
Mẫu này chỉ công bố các công cụ: không triển khai tài nguyên, lời nhắc, đăng ký theo dõi hoặc tương tác MRTR.
Để biết hướng dẫn về MRTR, trình xử lý trạng thái tường minh, cách ly hệ thống tệp và ghi nhật ký theo từng yêu cầu,
hãy xem [danh sách kiểm tra của mô-đun](../../README.md#secure-the-current-request-model).

### Ghi chú về tính năng cũ

[Roots, Sampling, Logging và DCR đã bị ngừng sử dụng, nhưng chưa bị loại bỏ](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Trợ giúp DCR tùy chọn so sánh các cơ chế đăng ký; nó không bật
việc phục vụ giao thức MCP cũ. Với client mới, hãy ưu tiên CIMD hoặc đăng ký trước.

## Tài liệu tham khảo

- [Đặc tả ủy quyền MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Đăng ký client MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/client-registration)
- [Các phương pháp bảo mật tốt nhất cho MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Hướng dẫn ủy quyền MCP TypeScript SDK v2](https://ts.sdk.modelcontextprotocol.io/v2/serving/authorization)
- [Đăng ký client OAuth động (RFC 7591)](https://datatracker.ietf.org/doc/html/rfc7591)
- [Bản nháp Tài liệu siêu dữ liệu Client ID OAuth](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-client-id-metadata-document-00)

## Lời cảm ơn

Cách tiếp cận giảng dạy song song được lấy cảm hứng từ
[Sambego/auth0-xmcp-cimd](https://github.com/Sambego/auth0-xmcp-cimd). Mẫu
này là một bản triển khai nguyên gốc, không phụ thuộc nhà cung cấp, được xây dựng bằng SDK chính thức
MCP TypeScript SDK v2 cho chương trình học này.

## Những gì bạn đã học

Máy chủ cục bộ xác thực token trong mỗi yêu cầu và yêu cầu `tool:greet`
cho `greet`. CIMD và DCR là các cách để nhận diện hoặc đăng ký client; cả hai đều không
thay thế việc xác thực token hoặc cấp quyền của máy chủ tài nguyên.

## Tiếp tục hành trình của bạn

**Trước:** [bài học về bảo mật](../../README.md) và
[bài học về OAuth](../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).
**Tiếp theo:** [bảo mật Microsoft Entra](../../../05-AdvancedTopics/mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
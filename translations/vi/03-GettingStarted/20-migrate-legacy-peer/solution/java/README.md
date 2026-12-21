# Bài tập về peer cũ trong Java

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là phiên bản Java của bài tập về peer cũ/và peer hiện đại. Bạn
kết nối
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
với cùng các peer cố định mà [lời giải Python](../python/README.md) sử dụng,
sau đó chứng minh qua dữ liệu truyền trên đường truyền phiên bản giao thức nào đã chạy. Bài tập chỉ bao gồm các tính năng cốt lõi
Không có bài tập về tiện ích mở rộng cho Java.

Java SDK 2.2.0 không tự động chuyển về phiên bản cũ. Client hiện đại của nó
(`io.modelcontextprotocol.modern.client`) chỉ giao tiếp bằng 2026-07-28 và không bao giờ
gửi `initialize`. Client cũ của nó (`io.modelcontextprotocol.client`)
giao tiếp bằng các phiên bản 2025 và luôn bắt đầu với `initialize`. Cả hai đều không
chuyển sang chế độ còn lại. Vì vậy, lời giải này biến việc hạ cấp thành lựa chọn rõ ràng,
tự chọn; các bài kiểm thử cho thấy một client yêu cầu 2026-07-28
sẽ báo lỗi rõ ràng khi gặp peer cũ thay vì âm thầm chạy 2025-11-25.

Trước tiên, hãy đọc [bài học](../../README.md) và
[thẻ hướng dẫn chuyển đổi Java](../../cards/java.md) . Chúng giải thích các quy tắc mà bộ
kiểm thử này kiểm tra.

## Điều kiện tiên quyết

- Temurin JDK 25 (đã kiểm tra với 25.0.5.1+2) và Maven 3.9.x (đã kiểm tra với
  3.9.11).
- Python 3.10 trở lên trên máy của bạn `PATH` với `python`. Các peer chỉ dùng
  thư viện chuẩn Python, vì vậy bạn không cần cài đặt gì cho chúng. Nếu
  trình thông dịch của bạn có tên khác, hãy đặt biến `PYTHON` môi trường, chẳng hạn
  như `$env:PYTHON = "python3"`.

Dự án cố định phiên bản `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 để ghi nhật ký và JUnit 6.1.3.

## Chạy các bài kiểm thử

Từ thư mục này:

```powershell
mvn -B -ntp verify
```

Kết quả mong đợi là `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` và
`BUILD SUCCESS` trong khoảng 20 giây. Mỗi bài kiểm thử khởi chạy tiến trình peer riêng
và dừng tiến trình đó khi bài kiểm thử kết thúc. Để chạy một lớp, hãy thêm
`-Dtest=SilentDowngradeTest`.

Lệnh chạy cũng cố ý in ra một số dòng nhật ký của SDK. Đây là những dòng dự kiến:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: peer cũ trả lời phép thăm dò bằng `{}`.
- `Ignoring a malformed message from the server` và
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  peer rác, lần lượt được bộ truyền tải hiện đại rồi bộ truyền tải cũ ghi nhận.
- `Tool call result validation failed`: client cũ từ chối
  `--bad-output`.
- `MCP server process failed with code 1`: Windows báo mã thoát này
  khi client cũ dừng một peer.

## Cách hoạt động của bộ kiểm thử

Bộ kiểm thử không bao gồm máy chủ MCP. Các bài kiểm thử khởi chạy những peer Python
từ `../python` với `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| Peer | Mô tả |
| --- | --- |
| `auth_error_peer.py` | Máy chủ stdio nghiêm ngặt dùng 2026-07-28. `get_forecast` yêu cầu `WEATHER_TOKEN=let-me-in`, nếu không sẽ trả về `-32010`. Máy chủ trả lời `initialize` bằng `-32022`. Khi có token, đây là peer hiện đại. |
| `legacy_peer.py` | Máy chủ stdio cố định dùng 2025-11-25. `--discover-error` quyết định cách trả lời `server/discover`: `-32601`, `-32602`, `-32000`, `{}`, hoặc im lặng. |
| `broken_peer.py` | Peer không hoạt động, im lặng hoặc gửi dữ liệu rác. |
| `http_peer.py` | Máy chủ Streamable HTTP cố định dùng 2025-11-25, trả lời `server/discover` bằng 400, 401 hoặc 403. |
<!-- markdownlint-enable MD013 -->

Các lớp trong `src/main/java/com/microsoft/mcp/sample/migration` thực hiện phần việc của
phòng thực hành:

- `Negotiator` là chính sách kết nối. Nó thăm dò bằng `server/discover`
  thông qua client hiện đại rồi xác định thời kỳ dựa trên phản hồi. Nó chỉ chuyển
  sang client cũ khi `Options.allowLegacy()` là true.
  `Options.strict()` không bao giờ chuyển về phiên bản cũ.
- `RecordingTransport` và `RecordingLegacyTransport` bọc các bộ truyền tải của chính SDK và ghi lại mọi thông điệp JSON-RPC vào một
  đưa ra quyết định chỉ dựa trên dấu vết để xác định phiên bản nào đã chạy. `WireTrace`.
- `RevisionProof.prove()` ném lỗi
  `requireModern()` trừ khi dấu vết cho thấy một `SilentDowngrade` thành công
  và mọi yêu cầu tiếp theo đều mang `server/discover` trong `2026-07-28`
  . Hãy dùng nó làm cơ chế bảo vệ CI. `_meta`và
- `Exercise.tryTool()` trả về một `tryResources()` khi peer không quảng bá một khả năng hoặc liệt kê một công cụ `Outcome`:
  `unsupported` không có gì được gửi đi
  (khi một yêu cầu đã được gửi đi nhưng gặp lỗi, hoặc), `failed` có một lớp con cho mỗi kết quả của chính sách: `ok`.
- `NegotiationException` , và
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`. Các bài kiểm thử kiểm tra kiểu, không chỉ `SilentDowngrade`việc có lỗi xảy ra.
  Cách ghi lại dữ liệu trên đường truyền

### Cả hai client của SDK đều nhận bộ truyền tải do bạn tạo và truyền vào. Client hiện đại

có một phương thức,
`McpClientTransport` , vì vậy `exchange()`ghi lại từng yêu cầu trước khi chuyển yêu cầu đó đến bộ truyền tải thực, đồng thời `RecordingTransport`
ghi lại từng thông điệp phản hồi.
thực hiện `RecordingLegacyTransport` tương tự với các phương thức
và `sendMessage()` của client cũ. `connect()` Mọi thông điệp client gửi đều đi qua lớp bọc, nên danh sách các phương thức đã gửi

là đầy đủ. Khi bài kiểm thử xác nhận rằng client chỉ gửi đúng
, và
`server/discover`, `tools/list`, điều đó chứng minh không có `tools/call`nào được gửi đi. Peer không cần phải phối hợp.
`initialize` Mỗi bài kiểm thử chứng minh điều gì

## Tên bài kiểm thử được hiển thị dưới dạng

. Mỗi lớp tương ứng với lớp Python `Class.method`trong
có tên kết thúc bằng [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) thay vì
`Tests` . Ví dụ, `Test`tương ứng với `StdioCompatibilityTest` Bài kiểm thử
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| Điều được chứng minh | Quy tắc | Với peer hiện đại, client nghiêm ngặt thương lượng |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | . Client chỉ gửi đúng `2026-07-28`, nên không có `server/discover`, `tools/list`, `tools/call`, khớp với `initialize`. `structuredContent` , và `outputSchema`đạt. `requireModern()` Client hỗ trợ hai thời kỳ | NÊN "**thăm dò bằng** trước khi gửi bất kỳ yêu cầu nào khác" `server/discover` stdio ([Một](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | liệt kê `-32022` khiến SDK thử lại `2026-07-28` một lần. Kết quả là phiên bản hiện đại, không chuyển về phiên bản cũ, ngay cả khi cho phép dùng phiên bản cũ. Sử dụng bộ truyền tải giả. `server/discover` "Client | NÊN **chọn một phiên bản được cả hai bên hỗ trợ từ** danh sách rồi thử lại yêu cầu" `supported` quản lý phiên bản ([Một](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | chỉ liệt kê `-32022` sẽ ném lỗi `2099-01-01` , ngay cả khi cho phép dùng phiên bản cũ. Sử dụng bộ giả. `NoMutualVersion`Quản lý phiên bản: "hoặc báo lỗi cho người dùng nếu không có phiên bản tương thích"; stdio: "Không | được **chuyển về** và `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` ném lỗi `-32021` . Sử dụng bộ giả. `ModernPeer`"một lỗi JSON-RPC hiện đại được nhận diện ... cho biết máy chủ là hiện đại" | quản lý phiên bản ([, và](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`tất cả đều chuyển về `{}` tại `initialize` khi cho phép dùng phiên bản cũ. Dấu vết là `2025-11-25` , và `server/discover`, `initialize`, `notifications/initialized`, `tools/list`từ chối nó vì `requireModern()` "Việc chuyển về phiên bản cũ `legacy`. | KHÔNG ĐƯỢC **phụ thuộc vào một mã lỗi cụ thể duy nhất"** stdio (Không có phản hồi trong thời gian chờ thăm dò 1 giây thì sẽ chuyển về phiên bản cũ nếu được phép. Client nghiêm ngặt ném lỗi) |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | "không có phản hồi khi khám phá máy chủ trong 1 giây" `DowngradeRefused` (thay vào đó./"không phản hồi trong thời gian chờ hợp lý: máy chủ là phiên bản cũ") stdio | Peer im lặng hoặc gửi dữ liệu rác sẽ khiến (ném lỗi trong vòng 7 giây, kể cả sau khi đã chuyển về phiên bản cũ. Dấu vết vẫn) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | Thực hành: giới hạn thời gian chờ `PeerUnavailable` Client nghiêm ngặt khi kết nối với `unproven`. | và |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | sẽ ném lỗi `legacy_peer` (`-32601` với thông báo "khám phá máy chủ `-32000`) thất bại với -32601 `DowngradeRefused` Không tìm thấy phương thức/. Peer có thể là máy chủ 2025-11-25, nhưng client này yêu cầu 2026-07-28 và sẽ không chuyển về phiên bản cũ để khởi tạo." Chỉ có (được gửi đi.)Client hiện đại khi kết nối với máy chủ cũ: "Trên stdio, client `server/discover` NÊN | gửi **đầu tiên để lỗi xảy ra một cách xác định; sau đó client hiển thị cho người dùng thông báo lỗi có thể xử lý được"** quản lý phiên bản `server/discover` Client hiện đại thuần túy, không thăm dò, gửi ([đến](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | . Peer xử lý yêu cầu đó theo quy tắc 2025, còn SDK trả về dự báo mà không có lỗi. Chỉ có `tools/call` nhận ra: "dấu vết cho thấy chưa được xác minh: các yêu cầu đã được trả lời, nhưng không có quá trình bắt tay hoặc khám phá nào thành công". `legacy_peer`"việc thăm dò vẫn được `requireModern()` KHUYẾN NGHỊ | một số máy chủ cũ ... sẽ xử lý một phương thức không xác định được thời kỳ **chẳng hạn như**: theo ngữ nghĩa của phiên bản cũ" (stdio `tools/call`) Client cũ của SDK gửi (và) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | và nhận được `initialize` . Chỉ khi chọn gói đó thì bạn mới nhận được phiên bản 2025. `notifications/initialized` vẫn từ chối dấu vết vì `2025-11-25`Thực hành: biến việc hạ cấp thành lựa chọn rõ ràng `requireModern()` Dấu vết trong đó cả `legacy`. | và |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | đều thành công chứng minh `server/discover` , và `initialize` từ chối dấu vết đó. `conflict`Thực hành: bộ kiểm tra dấu vết của phòng thực hành `requireModern()` khi thăm dò sẽ | ném lỗi |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` , ngay cả khi cho phép dùng phiên bản cũ. (`--guard-discover`) Điểm phòng thực hành cố ý làm khác với nguyên văn đặc tả; xem `PermissionDenied`Quyết định thời điểm chuyển về phiên bản cũ | Khi không có token, thời kỳ vẫn là hiện đại và [là](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | với thông báo "lỗi JSON-RPC -32010: Bị từ chối quyền: hãy đặt `get_forecast` vẫn đạt. `failed` Thực hành: sửa thông tin xác thực, không hạ cấp WEATHER_TOKEN". `requireModern()` Khi thăm dò nhận HTTP 401 hoặc 403, sẽ ném lỗi | , và chỉ có |
| `PermissionTest.http401And403NeverTriggerDowngrade` | được gửi đi. SDK `PermissionDenied`giữ nguyên `server/discover` thử thách `McpHttpStatusException` hoặc `WWW-Authenticate` Thực hành: 401 và 403 xuất phát từ (`resource_metadata=` ủy quyền `insufficient_scope`). | , không phải quản lý phiên bản. [Ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)chứ không phải quản lý phiên bản |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | Một phản hồi 400 rỗng khiến client nghiêm ngặt ném lỗi `DowngradeRefused`. Khi cho phép chế độ cũ, client HTTP cũ sẽ dự phòng tại cùng URL, và `get_forecast` hoạt động mà không cần bất kỳ thông tin xác thực nào. Vì vậy, chế độ dự phòng không được bật mặc định. | "Trên `400 Bad Request`, client **NÊN** "; "Nếu nội dung phản hồi rỗng hoặc không phải lỗi JSON-RPC hiện đại được nhận diện, hãy chuyển sang `initialize`" ([HTTP có thể truyền tải](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | Hợp lệ `structuredContent` có hiệu lực `ok` trong cả hai thời kỳ. | "Máy chủ **PHẢI** cung cấp kết quả có cấu trúc phù hợp với lược đồ này" ([công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | Với `--bad-output`, client hiện đại trả về nội dung sai mà không kiểm tra, vì vậy `Exercise` xác thực nội dung đó và báo cáo `failed` ("Nội dung có cấu trúc không hợp lệ: ..."). Client cũ tự từ chối nội dung đó ("Xác thực kết quả lời gọi công cụ thất bại"). Nội dung sai vẫn được truyền đi, nên công cụ đã thực sự chạy. | "Client **NÊN** xác thực kết quả có cấu trúc theo lược đồ này" (công cụ) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | Trong cả hai thời kỳ, `resources` và `get_alerts` công cụ đều `unsupported`. Sau khi kết nối, yêu cầu duy nhất được gửi đi là `tools/list`; cả `resources/list` lẫn `tools/call` đều không được gửi đi. | Thực tế: không được hỗ trợ và thất bại cần cách khắc phục khác nhau; xem [Không được hỗ trợ không có nghĩa là thất bại](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | Trình bảo vệ dấu vết của Java cho kết quả khớp với bản Python trên các bản ghi trong `../python/traces`: `before` là `legacy` tại `2025-11-25`, `after` đạt `requireModern()` mà không có `initialize`, và `fallback` là `legacy` sau một `-32601` phản hồi thăm dò. | Thực tế: kiểm tra từng ngôn ngữ bằng cùng một bản ghi |
<!-- markdownlint-enable MD013 -->

## Hành vi SDK được quan sát

Các kết quả này thu được từ những lần chạy thử vào ngày 2026-12-05 với Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 và Python 3.13.14 trên Windows.

- **Không tự động dự phòng.** Client hiện đại không bao giờ gửi `initialize`, và
  bạn không thể thay đổi danh sách phiên bản của nó: phương thức `protocolVersions()` của trình tạo
  là private trong package (`McpClient.java` L165), và danh sách mặc định là
  `[2026-07-28]` (L91). Client cũ luôn gửi `initialize`. Để
  hỗ trợ cả hai thời kỳ, mã của bạn chọn client; như `Negotiator` cũng thực hiện.
- **Không tự động thăm dò.** Client hiện đại chỉ gọi `server/discover` khi
  bạn gọi `discover()`. Nếu không gọi phương thức này, một lời gọi đến đối tác cũ có thể thành công
  mà bạn không nhận ra, như `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` cho thấy.
- **Không có `resultType` được tính là `complete`.** Phản hồi năm 2025 không có
  `resultType`, và client hiện đại vẫn chấp nhận phản hồi đó. Tài liệu
  [README Java của bài học 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  mô tả cùng khoảng trống này.
- **Một `{}` phản hồi được giải mã thành `DiscoverResult`.** SDK tự điền các giá trị mặc định
  và ghi nhật ký cảnh báo. `Negotiator` kiểm tra phản hồi thô để tìm
  `supportedVersions`, vì vậy `{}` được tính là giao thức cũ.
- **Client hiện đại không kiểm tra `outputSchema`.** `Exercise` xác thực
  `structuredContent` bằng chính `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **Client cũ kiểm tra `outputSchema`** khi bạn bật
  `enableCallToolSchemaCaching(true)`. Sau đó, nó ném ra lỗi
  `IllegalArgumentException` ("Xác thực kết quả lời gọi công cụ thất bại"). Khi
  bật bộ nhớ đệm, nó cũng gửi `tools/list` bên trong `initialize()`, đó là lý do
  dấu vết dự phòng kết thúc bằng `tools/list`.
- **`-32022` được thử lại một lần** bằng phiên bản đầu tiên trong danh sách phiên bản của client mà
  danh sách của lỗi `supported` có chứa. Nếu không, client sẽ ném ra lỗi
  `McpException`. `-32021` đến dưới dạng `McpMissingClientCapabilityException`,
  một lớp con của `McpException`.
- **Lỗi HTTP vẫn giữ nguyên chi tiết.** `McpHttpStatusException` có
  `statusCode()`, `headers()`, và `body()`, để bạn có thể đọc
  `WWW-Authenticate` thử thách và bắt đầu quy trình xác thực.
- **Phương thức truyền tải stdio hiện đại loại bỏ các dòng không phải JSON-RPC**, vì vậy một
  đối tác gửi dữ liệu rác trông giống như không phản hồi: quá trình thăm dò kết thúc bằng
  `McpTimeoutException`.
- **Cơ chế dự phòng stdio khởi động lại tiến trình đối tác.** Hai client không dùng chung một
  phương thức truyền tải, vì vậy client cũ khởi chạy một tiến trình mới. Qua HTTP, nó
  dùng lại URL.

## Các trường hợp không được hỗ trợ như dự kiến

Đây là những tính năng Java SDK 2.2.0 không cung cấp. Các bài kiểm thử xem chúng là
đúng như dự kiến, chứ không phải lỗi:

- **Chế độ tự động hỗ trợ cả hai thời kỳ.** phương thức của Python `mode="auto"` và của TypeScript
  `versionNegotiation: { mode: 'auto' }` không có phiên bản tương đương trong Java; bằng chứng nằm ở
  Hành vi SDK được quan sát [Hành vi SDK được quan sát](#observed-sdk-behavior). Vì vậy,
  phương thức của Python `test_sdk_auto_mode_downgrades_on_a_bare_401` không có phiên bản Java
  tương ứng: không có chế độ tự động chuyển xuống phiên bản cũ.
- **Chọn phiên bản giao thức trên client hiện đại.**
- **Xác thực lược đồ đầu ra trên client hiện đại.** `Exercise` thực hiện việc đó.
- **Từ chối trường hợp không có `resultType`.** Kết quả đã giải mã không cho biết
  trường đó có bị thiếu hay không, vì vậy trình bảo vệ dấu vết là cách kiểm tra duy nhất.
- **Các phần mở rộng, bao gồm Tasks.** Xem
  [thẻ](../../cards/java.md#tier-and-extensions).

## SDK chính thức, không phải LangChain4j

Bộ kiểm thử này sử dụng `io.modelcontextprotocol.sdk:mcp`, SDK Java chính thức trên
danh sách [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j không phải là
SDK MCP chính thức, và một ví dụ LangChain4j không chứng minh sự tuân thủ vào ngày 2026-07-28
Spring AI 2.1.0 được xây dựng dựa trên SDK chính thức, nhưng vẫn dùng giao thức
cũ trừ khi bạn đặt `protocol: MODERN`; xem
[thẻ](../../cards/java.md#choose-the-library).

## CHƯA ĐƯỢC XÁC MINH

- **CI mẫu.** Thư mục được đăng ký trong `.github/samples.json`, và
  `python .github/scripts/samples_ci.py --run` đã vượt qua khi chạy cục bộ (19 bài kiểm thử).
  Nó vẫn chưa chạy trong GitHub Actions. Tác vụ Maven cần Python trên
  runner để khởi chạy các đối tác.
- **macOS và Linux.** Chỉ Windows đã được chạy thử. Các đối tác và thời gian chờ không
  phụ thuộc vào hệ điều hành, nhưng các dòng nhật ký có thể khác nhau.
- **Spring AI `protocol: MODERN`.** Bộ kiểm thử sử dụng trực tiếp SDK.
- **`-32022`, `-32020`, và `-32021` từ một đối tác thực.** Không có đối tác cố định nào gửi
  chúng, vì vậy các bài kiểm thử này sử dụng phương thức truyền tải giả lập.
- **HTTP 5xx, 405, 3xx và thời gian chờ HTTP.** `Negotiator` xem chúng là một sự cố
  gián đoạn dịch vụ (`PeerUnavailable`), nhưng không có đối tác cố định nào gửi chúng, nên không có bài kiểm thử nào
  bao quát chúng.
- **Dòng dữ liệu rác trong dấu vết.** Phương thức truyền tải stdio hiện đại loại bỏ dòng đó
  trước khi `RecordingTransport` nhìn thấy nó, vì vậy dấu vết không thể thể hiện dòng này.
- **`modern_peer.py`.** Cần có Python SDK. Bộ kiểm thử này sử dụng thư viện
  tiêu chuẩn `auth_error_peer.py` cùng với token làm đối tác hiện đại, vì vậy
  bạn không cần cài đặt gì cho Python.
- **Các kiểm tra Python khác.** `RegistrationTests` kiểm tra việc đăng ký của máy chủ Python và
  `x-mcp-header` đăng ký, đồng thời
  `test_fresh_captures_match_the_committed_traces` ghi lại các bản ghi lần nữa
  bằng Python SDK. Bộ kiểm thử này chỉ kiểm tra phía client nên không có cả hai.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Bài thực hành old-peer bằng TypeScript

> Bài học này nhắm đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là phiên bản TypeScript của bài thực hành old-peer/và modern-peer của bài học.
Bạn kết nối client TypeScript chính thức với cùng các peer cố định mà
[giải pháp Python](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) sử dụng, rồi chứng minh qua luồng dữ liệu xem phiên bản giao thức nào
đã chạy. Các bài kiểm thử cho thấy SDK 2.4.0 quay về 2025-11-25 ở đâu, từ chối ở đâu và cách khiến việc hạ cấp âm thầm thất bại.
.

Trước tiên, hãy đọc [bài học](../../README.md) và
[thẻ hướng dẫn chuyển đổi TypeScript](../../cards/typescript.md) . Chúng giải thích các
quy tắc mà bộ kiểm thử này kiểm tra.

## Bạn cần gì

- Node.js 26.14.0.
- Python 3.10 trở lên trên `PATH` của bạn `python`. Các peer chỉ dùng
  thư viện chuẩn Python, vì vậy bạn không cần cài đặt gì cho chúng. Nếu
  trình thông dịch của bạn có tên `python3`, hãy đặt `PYTHON=python3` trước khi chạy
  các bài kiểm thử.

Client được `@modelcontextprotocol/client` ghim phiên bản 2.4.0. TypeScript được
ghim phiên bản 6.0.3 và `@types/node` ghim phiên bản 26.0.0. Bản `cross-spawn` ghi đè
commit phát hành upstream 7.1.1 `f408280b07671b1c24d22c7282259016da80403a`,
theo cùng quy ước của kho lưu trữ mà [giải pháp lõi không trạng thái](../../../17-stateless-core/solution/typescript/README.md)
sử dụng. npm kiểm tra tính toàn vẹn của tệp lưu trữ trong lockfile.

## Chạy các bài kiểm thử

Từ thư mục này:

```powershell
npm ci
npm run build
npm test
```

Mong đợi `tests 30`, `pass 30` và `fail 0` hoàn tất trong chưa đến 15 giây. Mỗi bài kiểm thử
khởi chạy tiến trình peer riêng và dừng tiến trình đó khi bài kiểm thử kết thúc.

## Bộ kiểm thử hoạt động như thế nào

Các bài kiểm thử không bao gồm máy chủ MCP. Chúng khởi chạy các peer Python từ
`../python` bằng `python <peer>.py`:

| Peer | Mô tả |
| --- | --- |
| `auth_error_peer.py` | Máy chủ stdio nghiêm ngặt 2026-07-28. `get_forecast` cần `WEATHER_TOKEN=let-me-in`, nếu không nó trả về `-32010`. Nó phản hồi `initialize` với `-32022`. |
| `legacy_peer.py` | Máy chủ stdio cố định 2025-11-25. `--discover-error` quyết định cách phản hồi `server/discover`. |
| `broken_peer.py` | Một peer đã chết, im lặng hoặc ghi dữ liệu rác. |
| `http_peer.py` | Máy chủ Streamable HTTP cố định 2025-11-25 phản hồi `server/discover` bằng mã 400, 401 hoặc 403. |

Các hàm trợ giúp trong `src` thực hiện công việc của bài thực hành:

- `trace.ts` ghi lại mọi thông điệp JSON-RPC, qua stdio (`recordTransport`) hoặc
  HTTP (`recordingFetch`). `proveRevision()` chỉ dựa vào dấu vết để xác định
  phiên bản nào đã chạy. `requireModern()` ném lỗi `SilentDowngradeError` trừ khi
  dấu vết cho thấy một `server/discover` thành công và mọi yêu cầu tiếp theo
  đều mang `2026-07-28` trong `_meta`. Hãy dùng nó làm chốt kiểm tra CI.
- `peers.ts` khởi chạy các peer. `InPlaceStdioClientTransport` là một lớp con
  rỗng của `StdioClientTransport`. SDK 2.4.0 chỉ chạy phép dò stdio trên một tiến trình ngang hàng tồn tại ngắn hạn khi dùng lớp cơ sở, vì vậy lớp con giữ phép dò trên tiến trình của phiên, nơi dấu vết có thể ghi nhận nó.
  SDK 2.4.0 chỉ chạy phép dò stdio trên một tiến trình ngang hàng tồn tại ngắn hạn khi dùng lớp cơ sở, vì vậy lớp con giữ phép dò trên tiến trình của phiên, nơi dấu vết có thể ghi nhận nó.
  SDK 2.4.0 chỉ chạy phép dò stdio trên một tiến trình ngang hàng tồn tại ngắn hạn khi dùng lớp cơ sở, vì vậy lớp con giữ phép dò trên tiến trình của phiên, nơi dấu vết có thể ghi nhận nó.
- `outcomes.ts` báo cáo `unsupported` khi peer không công bố một
  khả năng hoặc liệt kê công cụ, mà không gửi yêu cầu. Nó báo cáo
  `failed` khi một yêu cầu đã được gửi đi và gây lỗi.
- `policy.ts` chứa quy tắc cấp quyền của bài thực hành, được mô tả trong
  [Hành vi SDK quan sát được](#observed-sdk-behavior).

## Mỗi bài kiểm thử chứng minh điều gì

Tên bài kiểm thử được hiển thị dưới dạng `suite > test`.

| Bài kiểm thử | Điều được chứng minh | Quy tắc |
| --- | --- | --- |
| peer 2026-07-28 ở chế độ tự động > phát hiện 2026-07-28, không bao giờ gửi initialize và nhận nội dung có cấu trúc hợp lệ theo schema | `mode: 'auto'` trả về `getProtocolEra() === 'modern'` và `2026-07-28`. Dấu vết `server/discover`, `tools/list`, `tools/call`, mọi yêu cầu đều mang `2026-07-28` trong `_meta`, và `requireModern()` thành công. | stdio: client tương thích hai thời kỳ "**NÊN** thăm dò bằng `server/discover` trước khi gửi bất kỳ yêu cầu nào khác" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| peer 2026-07-28 ở chế độ tự động > thăm dò trên tiến trình ngang hàng với StdioClientTransport cơ sở, vì vậy dấu vết phiên không thể chứng minh thời kỳ giao thức | Với `StdioClientTransport`cơ sở, dấu vết phiên bắt đầu từ `tools/list`, nên `proveRevision()` báo cáo `unproven` và `requireModern()` ném lỗi, mặc dù `getProtocolEra()` cho biết `modern`. | Thực hành: chứng minh thời kỳ giao thức từ luồng dữ liệu bạn đã ghi lại |
| peer 2025-11-25 ở chế độ tự động > chuyển về initialize khi server/discover trả về method-not-found, invalid-params, lỗi do triển khai định nghĩa hoặc kết quả rỗng (4 bài kiểm thử) | `-32601`, `-32602`, `-32000` và kết quả rỗng đều chuyển về `initialize` tại `2025-11-25`. Lệnh gọi vẫn hoạt động, còn `requireModern()` ném lỗi. | stdio: "Việc chuyển về **KHÔNG ĐƯỢC** phụ thuộc vào một mã lỗi cụ thể nào" |
| peer 2025-11-25 ở chế độ tự động > hiển thị initialize nhưng không hiển thị phép thăm dò khi StdioClientTransport cơ sở thăm dò trên tiến trình ngang hàng | Khi dùng phép thăm dò trên tiến trình ngang hàng, dấu vết phiên hiển thị `initialize` và `notifications/initialized` không có `server/discover`. | Thực hành, như trên |
| hạ cấp âm thầm sẽ thất bại > chế độ ghim từ chối peer 2025-11-25 trước initialize | `{ pin: '2026-07-28' }` từ chối với `SdkError` mã `EraNegotiationFailed`. Chỉ có `server/discover` được gửi đi. | [Quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): client hiện đại kết nối máy chủ cũ: "Trên stdio, client **NÊN** gửi `server/discover` trước để lỗi xảy ra một cách xác định" |
| hạ cấp âm thầm sẽ thất bại > chế độ ghim với phép thăm dò trên tiến trình ngang hàng không bao giờ khởi chạy tiến trình riêng của phiên | Với phép thăm dò trên tiến trình ngang hàng, chế độ ghim thất bại trước khi tiến trình phiên gửi bất cứ thứ gì. | Thực hành, như trên |
| hạ cấp âm thầm sẽ thất bại > chế độ mặc định giao tiếp bằng 2025-11-25 mà không thăm dò, và chốt kiểm tra dấu vết phát hiện điều đó | Chế độ mặc định (`'legacy'`) gửi `initialize` trước, kết nối bằng `2025-11-25`, và lệnh gọi hoạt động. Chỉ `requireModern()` nhận biết được. | Thực hành: chốt kiểm tra dấu vết của bài thực hành |
| hạ cấp âm thầm sẽ thất bại > chế độ mặc định thất bại rõ ràng khi gặp peer chỉ hỗ trợ 2026-07-28 | Peer nghiêm ngặt từ chối `initialize` với `UnsupportedProtocolVersionError` (`-32022`) và `supported: ['2026-07-28']`, vì vậy `connect()` từ chối. | [Quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix): client cũ kết nối máy chủ hiện đại sẽ thất bại, và mã lỗi do triển khai định nghĩa. Máy chủ chỉ hỗ trợ phiên bản hiện đại "**NÊN** nêu tên các phiên bản giao thức mà nó hỗ trợ trong mọi lỗi trả về cho một yêu cầu `initialize` " |
| peer không bao giờ phản hồi phép thăm dò > được xem là cũ trên stdio sau khi phép thăm dò hết thời gian chờ 500 ms ở chế độ tự động | Không có phản hồi trong `probe.timeoutMs` chuyển về `initialize`. | stdio: "không phản hồi trong thời gian chờ hợp lý: máy chủ là phiên bản cũ" |
| peer không bao giờ phản hồi phép thăm dò > thất bại ở chế độ ghim thay vì chuyển về phiên bản cũ | Cùng sự im lặng đó bị từ chối với `EraNegotiationFailed` ở chế độ ghim. | Quản lý phiên bản, như trên: thất bại một cách xác định |
| peer không bao giờ phản hồi phép thăm dò > thất bại trong thời hạn quy định khi peer đã chết (im lặng hoặc gửi dữ liệu rác) | Peer đã chết bị từ chối với `SdkError` mã `RequestTimeout` trong thời gian chờ phép thăm dò và yêu cầu. Dấu vết vẫn `unproven`. | Thực hành: giới hạn mọi thời gian chờ |
| xác thực không bao giờ chọn phiên bản giao thức qua Streamable HTTP > lỗi 401 khi thăm dò khiến kết nối bị từ chối() và không bao giờ gửi initialize | Lỗi 401 bị từ chối với `SdkHttpError` mã `ClientHttpAuthentication`, trạng thái 401. Trao đổi HTTP duy nhất là phép thăm dò. | Thực hành: 401 và 403 xuất phát từ [ủy quyền](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), không phải quản lý phiên bản |
| xác thực không bao giờ chọn phiên bản giao thức qua Streamable HTTP > lỗi 403 kèm insufficient_scope được chuyển tiếp thành InsufficientScopeError và không bao giờ gửi initialize | Lỗi 403 kèm `WWW-Authenticate: Bearer error="insufficient_scope"` bị từ chối với `InsufficientScopeError`, đây không phải là `SdkError`. Không có `initialize`. | Như trên |
| xác thực không bao giờ chọn phiên bản giao thức qua Streamable HTTP > lỗi 403 trần khi thăm dò bị từ chối với ClientHttpForbidden | Lỗi 403 không có header đó bị từ chối với `SdkHttpError` mã `ClientHttpForbidden`. Bài kiểm thử phản hồi phép thăm dò bằng một `fetch` bản giả lập cục bộ. | Như trên |
| sự cố ngừng hoạt động không phải bằng chứng về phiên bản giao thức qua Streamable HTTP > lỗi 500 khi thăm dò bị từ chối với EraNegotiationFailed | Lỗi 500 bị từ chối với `SdkHttpError` mã `EraNegotiationFailed`, trạng thái 500. Dùng bản giả lập. | Thực hành: sự cố ngừng hoạt động không phải bằng chứng về phiên bản giao thức |
| sự cố ngừng hoạt động không phải bằng chứng về phiên bản giao thức qua Streamable HTTP > không có phản hồi trong thời gian chờ phép thăm dò sẽ bị từ chối với RequestTimeout | Phép thăm dò bị treo sẽ bị từ chối với `SdkError` mã `RequestTimeout` qua HTTP. Nó không chuyển về phiên bản cũ. Dùng bản giả lập. | Như trên |
| phản hồi 400 rỗng cho phép thăm dò > chuyển về 2025-11-25 ở chế độ tự động | Phản hồi 400 rỗng chuyển về `initialize`, sau đó `tools/list` và `tools/call` hoạt động. | Streamable HTTP: khi nhận 400, client "**NÊN** kiểm tra nội dung phản hồi"; nội dung rỗng có nghĩa là "chuyển về `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| phản hồi 400 rỗng cho phép thăm dò > thất bại ở chế độ ghim thay vì chuyển về phiên bản cũ | Cùng phản hồi 400 đó bị từ chối với `EraNegotiationFailed` ở chế độ ghim. | Như trên |
| không được hỗ trợ không có nghĩa là thất bại > báo cáo một khả năng bị thiếu và một công cụ bị thiếu là không được hỗ trợ mà không gửi yêu cầu đến chúng | `resources` và `get_alerts` là `unsupported`. Cả hai đều không `resources/list` hoặc `tools/call` được gửi đi. | Thực hành: trường hợp không được hỗ trợ và thất bại cần cách khắc phục khác nhau |
| lỗi quyền là thất bại, không bao giờ là lý do để hạ cấp > lệnh gọi tools bị từ chối/là thất bại, và phiên vẫn dùng 2026-07-28 | `-32010` trên `tools/call` là `failed`, phiên bản giao thức vẫn là `modern`, và không có `initialize` được gửi đi. Khi có token, lệnh gọi sẽ `ok`. | Thực hành: sửa thông tin xác thực, không hạ cấp |
| lỗi quyền là thất bại, không bao giờ là lý do để hạ cấp > Chế độ tự động của SDK 2.4.0 xem phép thăm dò stdio bị từ chối là phiên bản cũ và gửi initialize | Với `--guard-discover`, phép thăm dò nhận được `-32010`, và `'auto'` vẫn gửi `initialize` dù vậy. Ghi nhận hành vi của SDK. | stdio, theo đúng câu chữ: "mọi lỗi khác ... máy chủ là phiên bản cũ" |
| lỗi quyền là thất bại, không bao giờ là lý do để hạ cấp > chốt kiểm tra của bài thực hành dừng phép thăm dò stdio bị từ chối trước initialize | `refusePermissionFallback()` từ chối `connect()` với `PermissionDeniedError` trước khi `initialize` được gửi. | Thực hành: chủ ý làm khác với nguyên văn của bài thực hành |
| lỗi quyền là thất bại, không bao giờ là lý do để hạ cấp > chế độ ghim cũng dừng phép thăm dò stdio bị từ chối trước initialize | Chế độ ghim từ chối với `EraNegotiationFailed`, và chỉ có `server/discover` được gửi đi. | Quản lý phiên bản, như trên: thất bại một cách xác định |
| nội dung có cấu trúc không khớp với lược đồ đầu ra > bị client từ chối và được báo là thất bại (hiện đại, cũ) | Với `--bad-output`, `callTool()` phát sinh lỗi `ProtocolError` `-32602` "Structured content does not match the tool's output schema", ở cả hai thời kỳ. Nội dung không hợp lệ đã được gửi qua đường truyền, nên công cụ đã thực sự chạy. | [Công cụ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema): “Máy chủ **PHẢI** cung cấp kết quả có cấu trúc phù hợp với lược đồ này” và “Client **NÊN** xác thực kết quả có cấu trúc theo lược đồ này” |
| nội dung có cấu trúc không khớp với lược đồ đầu ra > không được SDK 2.4.0 kiểm tra khi callTool() chạy trước listTools() | Nếu trước đó không có lệnh `listTools()`, `callTool()` trả về nội dung không hợp lệ mà không báo lỗi. Ghi lại hành vi của SDK. | Như trên |

## Hành vi SDK quan sát được

Các kết quả này được lấy từ những lần chạy thử nghiệm vào ngày 2026-12-05 với SDK 2.4.0, Node.js 26.14.0
và Python 3.13.14 trên Windows.

- **Thăm dò stdio chạy trong một tiến trình ngang hàng.** Bản cơ sở
  `StdioClientTransport` thăm dò trong một tiến trình thứ hai có thời gian chạy ngắn, vì vậy
  dấu vết phiên của bạn không bao giờ hiển thị `server/discover`. Hãy dùng một lớp con, chẳng hạn
  `InPlaceStdioClientTransport`, nếu bạn cần thăm dò xuất hiện trong cùng dấu vết.
- **Xác thực trên HTTP không bao giờ xác định thời kỳ.** Mã 401 trả về
  `SdkHttpError(ClientHttpAuthentication)` và mã 403 không kèm thông tin gì trả về
  `SdkHttpError(ClientHttpForbidden)`. Mã 403 kèm
  `error="insufficient_scope"` trả về `InsufficientScopeError` thay vào đó: đường dẫn
  nâng cấp phạm vi của lớp truyền tải sẽ phát sinh lỗi này nếu bạn chưa cấu hình một nhà cung cấp
  OAuth, và lỗi sẽ đến `connect()` mà không thay đổi. Hãy bắt cả hai lỗi nếu
  bạn xử lý mã 403. Python SDK 2.3.0 chuyển về chế độ dự phòng khi gặp mã 401 không kèm thông tin gì; TypeScript SDK
  2.4.0 thì không.
- **Lỗi quyền trên thăm dò stdio có xác định thời kỳ.** `'auto'`
  xử lý `-32010` như mọi lỗi không nhận dạng khác và gửi `initialize`.
  Điều đó tuân theo đúng câu chữ của quy tắc stdio, nhưng che giấu vấn đề thực sự.
  Hãy dùng chế độ ghim phiên bản hoặc một điều kiện bảo vệ như `refusePermissionFallback()`.
- **Việc xác thực đầu ra cần bộ nhớ đệm đã được làm nóng.** `callTool()` kiểm tra
  `structuredContent` dựa trên `outputSchema` được lưu vào bộ nhớ đệm bởi một lệnh
  `listTools()`, ở cả hai thời kỳ. Nếu không có lệnh gọi đó, nội dung sẽ không được xác thực. Đó là
  lý do `tryTool()` liệt kê công cụ trước.
- **Một tiến trình ngang hàng stdio đã dừng sẽ dẫn đến `initialize`.** Không có phản hồi khi thăm dò stdio
  có nghĩa là chế độ cũ, vì vậy `'auto'` gửi `initialize` rồi hết thời gian chờ với lỗi
  `RequestTimeout`. Hãy truyền `{ timeout }` cho `connect()` để giới hạn thời gian chờ đó.

## Chưa được đề cập

**CHƯA ĐƯỢC XÁC MINH:**

- **Linux và macOS.** Bộ kiểm thử chỉ chạy trên Windows. CI mẫu chạy bộ kiểm thử này trên
  Linux, và chưa có lần chạy CI nào thực thi nó.
- **Việc `-32022` thử lại để khắc phục.** kiểm tra rằng client
  thử lại một lần bằng phiên bản chung sau `-32022`. Bản chuyển thể này thì không, vì
  việc đó đòi hỏi một client trước tiên phải đưa ra một phiên bản không xác định. Tùy chọn
  `supportedProtocolVersions` của SDK có thể cho phép điều đó, nhưng chưa được thử.
- **`-32020` và `-32021` trên thăm dò.** Không có tiến trình ngang hàng giả lập nào gửi chúng, nên
  cách SDK xử lý chúng chưa được chạy thử.
- **Công khai `npm ci`.** Tệp lock ghi lại proxy npm nội bộ mà các tệp lock khác đã được commit
  sử dụng. `npm ci` từ registry công khai đã không được
  chạy.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
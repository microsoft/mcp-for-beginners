# Thẻ hướng dẫn di chuyển TypeScript

> Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dùng thẻ này để chuyển máy chủ và máy khách MCP TypeScript từ
`@modelcontextprotocol/sdk` gói (2025-11-25 trở về trước) sang
các gói mô-đun (2026-07-28). Mọi tên API ở đây đều đã được đối chiếu với
[thẻ v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
của mã nguồn SDK.

> [!IMPORTANT]
> Bước 5 được chạy với Node.js 26.14.0 và Python 3.13.14 (2026-12-04). Các
> đoạn mã khác chưa được chạy riêng. Tên API và hành vi được trích dẫn
> lấy từ mã nguồn đã gắn thẻ và tài liệu được liên kết trong từng phần.

Hai hướng dẫn chính thức là:

- [Nâng cấp từ v1.x lên v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  việc chuyển gói.
- [Hỗ trợ bản sửa đổi 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  việc chuyển giao thức. Số dòng bên dưới chỉ tệp này, trừ khi có ghi chú khác.

## Bước 1: Rời khỏi nguyên khối v1

v1 đóng gói mọi thứ trong `@modelcontextprotocol/sdk`. v2 tách chúng ra:

| Gói | Phiên bản | Bạn nhập gì từ gói đó |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio nằm trong `./stdio` đường dẫn phụ: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio nằm trong `./stdio` đường dẫn phụ: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` các hằng số. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Bộ chuyển đổi Node có chuỗi phiên bản riêng. |

Chạy codemod ở thư mục gốc của gói, không phải `./src`, vì nó cũng viết lại
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod xử lý hầu hết các tên đã đổi. Những thay đổi bạn sẽ nhận thấy:

- **Các import Stdio chuyển sang đường dẫn phụ**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` trở thành
  `@modelcontextprotocol/client/stdio`.
- **Hàm `server.tool()` nhận số lượng đối số thay đổi tùy ý đã bị loại bỏ**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Hãy dùng `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` hiện là `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Lỗi cục bộ là `SdkError`, còn lỗi HTTP là
  `SdkHttpError` với kiểu `.status`.

## Bước 2: Chỉ nâng cấp thôi thì vẫn giao tiếp bằng 2025-11-25

Việc chuyển gói không làm thay đổi dữ liệu truyền qua dây. Hướng dẫn nâng cấp cũng nói vậy ở bước 7
(`SKILL.md` L38-44): máy chủ vẫn gọi
`server.connect(new StdioServerTransport())` chỉ phục vụ các máy khách thời kỳ 2025, và
“máy khách được ghim ở 2026-07-28 không thể kết nối với nó”. Ở phía máy khách,
“Theo mặc định, `Client.connect()` thực hiện cùng một quy trình bắt tay `initialize` thời kỳ 2025
như v1.x, từng byte một” (L43-44).

Vì vậy, máy khách mặc định tự tạo vẫn là máy khách cũ:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Bước 3: Bật chế độ này ở máy khách

Thêm `versionNegotiation` vào các tùy chọn của máy khách (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` nằm ở `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
và `getNegotiatedProtocolVersion()` nằm ở `client.ts` L1397 và L1386.

| `mode` | Điều gì xảy ra khi kết nối với đối tác chỉ hỗ trợ 2025 |
| --- | --- |
| không có hoặc `'legacy'` (mặc định) | Không thăm dò. `initialize`, như ở v1. |
| `'auto'` | Thăm dò `server/discover`, rồi chuyển về `initialize`. `getProtocolEra()` trả về `'legacy'`. |
| `{ pin: '2026-07-28' }` | Không chuyển về. `connect()` từ chối với `SdkError(EraNegotiationFailed)` (L57-58; “không chuyển về trong chế độ ghim” ở `versionNegotiation.ts` L528-530). |

Dòng chế độ ghim là quy tắc “hạ cấp âm thầm sẽ thất bại” của bài thực hành này, được tích hợp trong SDK.

### Điều gì `'auto'` được xem là bằng chứng về thời kỳ

Chính sách thăm dò trong hướng dẫn (L68-89) phù hợp với các quy tắc tương thích ngược của đặc tả về
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
và
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, và nghiêm ngặt hơn SDK Python 2.3.0 về xác thực:

- **Xác thực không bao giờ quyết định thời kỳ.** “Một phản hồi HTTP `401` hoặc `403` việc từ chối thăm dò
  không bao giờ là bằng chứng về thời kỳ.” `connect()` từ chối bằng một `SdkHttpError` có mã là
  `ClientHttpAuthentication` hoặc `ClientHttpForbidden`, và không chuyển về
  (L75-82). Trong mã nguồn, phép thăm dò phân loại trường hợp này là `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Phản hồi 5xx cũng không phải bằng chứng về thời kỳ.** Nó từ chối với
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Thời gian chờ phụ thuộc vào phương tiện truyền tải.** Trên stdio, không nhận được câu trả lời trong vòng `timeoutMs`
  có nghĩa là giao thức cũ, nên máy khách chuyển về. Trên HTTP, nó từ chối với
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` nằm ở
  `versionNegotiation.ts` L53.
- **Phép thăm dò stdio chạy trong một tiến trình song song.** Trên `StdioClientTransport`,
  SDK thực hiện thăm dò từ một tiến trình thứ hai tồn tại trong thời gian ngắn. Tiến trình riêng của phiên làm việc
  không thấy `server/discover` (L91-98). Lý do trong hướng dẫn: máy chủ rmcp thoát
  khi có bất kỳ yêu cầu nào đến trước `initialize`. Vì vậy, bản ghi
  giao tiếp qua dây của TypeScript khi chuyển về sẽ không hiển thị phép thăm dò như dấu vết Python của bài thực hành này
  thể hiện. Hãy ghi lại tiến trình song song hoặc kiểm tra `getProtocolEra()`.

Hướng dẫn cũng nêu rõ những ai không nên mặc định dùng `'auto'`: CLI khởi chạy một tiến trình cho mỗi lần gọi
và công cụ gỡ lỗi, vì phép thăm dò làm thay đổi bản ghi phiên trao đổi (L118-123).

## Bước 4: Phục vụ cả hai thời kỳ trên máy chủ

Máy chủ được xây dựng trên `McpServer` không thay đổi. Điểm vào của nó thì có.

**Stdio.** Thay `await server.connect(new StdioServerTransport())` bằng
`serveStdio(() => buildServer())` từ `@modelcontextprotocol/server/stdio`
(L197-213). Truyền `{ legacy: 'reject' }` để từ chối các kết nối mở theo giao thức thời kỳ 2025. Tùy chọn
được khai báo là `legacy?: 'serve' | 'reject'` tại
`packages/server/src/server/serveStdio.ts` L98, còn `serveStdio` nằm ở L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Dùng `createMcpHandler(factory)` từ `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Mặc định, nó `legacy: 'stateless'`
phục vụ các yêu cầu thời kỳ 2025 mà không cần phiên, và `'reject'` từ chối chúng
(`createMcpHandler.ts` L168). Trên Node, bọc nó một lần bằng `toNodeHandler(handler)`
từ `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Nếu bạn có máy chủ HTTP v1 có phiên, hãy định tuyến lưu lượng 2025 đến máy chủ đó bằng cách đặt
`isLegacyRequest(request)` phía trước một bộ xử lý `{ legacy: 'reject' }` yêu cầu
(L157-174).

Ví dụ
[hỗ trợ cả hai thời kỳ](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
của SDK `serveStdio(buildServer)` (`server.ts` cho thấy cả hai:) L47
`createMcpHandler(buildServer)` (`server.ts` và)L50
, với một máy khách kết nối `mode: 'legacy'` một lần bằng `mode: 'auto'` (`client.ts` và một lần bằng).

## L24-43

Bước 5: Chạy bản ghi phiên trao đổi dùng chung [Giải pháp TypeScript của bài học cốt lõi không trạng thái](../../17-stateless-core/solution/typescript/README.md)
đã sử dụng `serveStdio(..., { legacy: 'reject' })` và
`createMcpHandler(..., { legacy: 'reject' })` với các gói được ghim ở phiên bản 2.4.0
và bộ chuyển đổi Node ở phiên bản 2.1.2. Dùng Node.js 26.14.0 và Python 3.13.17. Từ
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Mong đợi `Ran 1 test` và `OK`. `npm test` chạy bản ghi phiên trao đổi này sau
kiểm thử riêng của bài học `test_protocol.py`, và các lần chạy CI mẫu `npm test`. Bài kiểm thử
phát lại bản ghi phiên trao đổi dùng chung
[qua dây](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), chính là bản mà
mọi ngôn ngữ khác đều phát lại.

### Sự cố đã biết: stdio của SDK 2.4.0 chỉ kiểm tra phiên bản khi mở kết nối

Đặc tả quy định rằng nếu máy chủ không triển khai phiên bản được yêu cầu thì
**BẮT BUỘC** phản hồi bằng `UnsupportedProtocolVersionError`, và rằng “máy chủ
chấp nhận hoặc từ chối từng yêu cầu độc lập”
([Thương lượng phiên bản giao thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Trong SDK 2.4.0, `serveStdio` chỉ phân loại các thông điệp mở đầu. Sau
yêu cầu hiện đại đầu tiên không phải là `server/discover`, kết nối được ghim phiên bản
và các yêu cầu tiếp theo được chuyển thẳng đến máy chủ mà không kiểm tra phiên bản. Bước
trong bản ghi phiên trao đổi `unsupported-version` đã phát hiện điều này: sau `tools/list` tại
`2026-07-28`, một `tools/list` tuyên bố `1900-01-01` đã trả về kết quả thay vì
từ chối bằng `-32022`. Bộ xử lý HTTP không bị ảnh hưởng vì nó kiểm tra mọi yêu cầu.

Máy chủ của bài học khắc phục vấn đề này bằng một `VersionCheckedStdio`
phương tiện truyền tải nhỏ, được truyền qua `serveStdio`tùy chọn `transport` . Phương tiện truyền tải
trả lời mọi yêu cầu tuyên bố phiên bản không được hỗ trợ bằng `-32022` các giá trị
`supported` và `requested` , đồng thời chuyển tiếp mọi thứ khác. Hãy bỏ
khi có bản phát hành SDK kiểm tra mọi yêu cầu stdio. **CHƯA ĐƯỢC XÁC MINH:** liệu một
bản phát hành SDK sau này có khắc phục vấn đề này hay không. Chưa có vấn đề nào được báo cáo lên dự án gốc từ
khóa học này.

## Bước 6: Chạy bài thực hành với đối tác cũ

Giải pháp [TypeScript cho đối tác cũ](../solution/typescript/README.md) chạy
`@modelcontextprotocol/client` 2.4.0 với cùng các đối tác Python đã đóng băng như
giải pháp Python và ghi lại mọi thông điệp trên dây. Dùng Node.js
26.14.0 và Python 3.10 trở lên. Từ
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Mong đợi `tests 30` và `pass 30`. Các bài kiểm thử xác nhận bảng chế độ ở Bước 3:
`'auto'` duy trì chế độ hiện đại khi kết nối với đối tác 2026-07-28, chuyển về `initialize`
với mọi câu trả lời thăm dò giao thức cũ, và `{ pin: '2026-07-28' }` từ chối bằng
`EraNegotiationFailed` trước khi `initialize`. Các bài kiểm thử cũng ghi nhận những chi tiết sau,
không được nêu rõ trong các gạch đầu dòng ở Bước 3:

- **Phép thăm dò song song ẩn thời kỳ khỏi dấu vết của chính bạn.** Với
  `StdioClientTransport`, dấu vết của phiên không có `server/discover`, nên
  không thể chứng minh `2026-07-28` điều nào. Một lớp con rỗng của
  `StdioClientTransport` thực hiện thăm dò ngay trong tiến trình của phiên, nơi bạn có thể
  ghi lại nó.
- **Phản hồi 403 có thể được chuyển thành `InsufficientScopeError`.** Phản hồi 403 đơn thuần cho ra
  `SdkHttpError(ClientHttpForbidden)`, nhưng phản hồi 403 có
  `error="insufficient_scope"` mà không có nhà cung cấp OAuth sẽ cho ra
  `InsufficientScopeError`, đây không phải là một `SdkError`. Cả hai đều không gửi
  `initialize`.
- **Trên stdio, lỗi quyền truy cập khi thăm dò sẽ xác định một kỷ nguyên.** Nếu
  thăm dò nhận được `-32010`, `'auto'` thì xem đó là kiểu cũ và gửi `initialize`.
  Hãy dùng chế độ ghim, hoặc tự từ chối phương án dự phòng như cách giải pháp của bạn
  `refusePermissionFallback()` thực hiện. Biện pháp bảo vệ đó là thông lệ của bài thực hành này, chứ không phải
  quy tắc trong đặc tả.
- **Việc xác thực đầu ra cần `listTools()` trước tiên.** `callTool()` từ chối
  nội dung có cấu trúc vi phạm `outputSchema`, trong cả hai kỷ nguyên, nhưng
  chỉ khi một `listTools()` đã lưu bộ schema vào bộ nhớ đệm.

Quay lại [tổng quan bài học](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
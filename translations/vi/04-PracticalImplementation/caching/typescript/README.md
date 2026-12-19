# Lưu bộ nhớ đệm danh mục trong TypeScript

> Bài học này nhắm tới [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bản chuyển thể này của [bài học về bộ nhớ đệm](../README.md) cung cấp cùng danh mục bằng
SDK TypeScript. Các bài kiểm thử đếm số yêu cầu đến máy chủ trong từng
tình huống trong
[bảng số lần fetch](../README.md#count-the-requests-that-reach-the-server),
vì vậy hãy hoàn thành bài học Python trước.

## Điều kiện tiên quyết và thiết lập

Sử dụng Node.js 26.14.0. Trong thư mục này:

```powershell
npm ci
npm run build
```

Các gói client, server và core dạng mô-đun được ghim ở phiên bản 2.4.0, Zod ở phiên bản
4.6.7, `@types/node` 26.0.0 và TypeScript ở phiên bản 6.0.3.

Bản `cross-spawn` ghim commit phát hành 7.1.1 ở upstream
`f408280b07671b1c24d22c7282259016da80403a`, theo quy ước của kho mã
đối với phần phụ thuộc tạo tiến trình trên Windows đã được vá. npm xác minh tính toàn vẹn của tệp lưu trữ trong
lockfile; không cần bỏ qua TLS.

## Chạy

```powershell
npm run client
```

Client khởi chạy server qua stdio và in nội dung trả về của mỗi lần đọc.
Giống như trong bài học Python, số phản hồi lặp lại nghĩa là client đã phục vụ
lần đọc đó từ bộ nhớ đệm:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Đầu ra thực tế được thụt lề thành nhiều dòng hơn. Mỗi lần đọc báo cáo cần hai
yêu cầu: một lượt `input_required` round, sau đó là lần thử lại mang theo câu trả lời.
Cả hai đều không được lưu vào bộ nhớ đệm, nên các số bị nhảy.

`npm start` phục vụ cùng danh mục qua stdio cho mọi client MCP.

## Tìm hiểu các tệp

| Tệp | Chức năng |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Server danh mục, một `RequestLog` cho mọi yêu cầu đến server và một endpoint Streamable HTTP trong cùng tiến trình, được bảo vệ bằng bearer token fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` cho ngữ cảnh ủy quyền, `createCatalogClient()`, và `readWithInput()` cho các lượt MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) và [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Bản demo stdio ở trên. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Mỗi tình huống số lần fetch có một bài kiểm thử. |

Server sử dụng `Server` cấp thấp vì danh mục tự kiểm soát các
trang của nó. Nó đặt gợi ý danh sách trên toàn server bằng `cacheHints` và trả về
`ttlMs` và `cacheScope` trong mỗi lần đọc, giống như server Python.

`createCatalogClient()` ghim `2026-07-28`, truyền vào `cachePartition` và một
dùng chung tùy chọn `responseCacheStore`, đồng thời tắt tính năng tự hoàn tất MRTR.
Phần tiếp theo giải thích lý do.

## Cách client TypeScript lưu vào bộ nhớ đệm

Theo mặc định, client TypeScript lưu vào bộ nhớ đệm bằng một kho lưu trữ trong bộ nhớ riêng cho mỗi
client. Client này khác client Python ở những điểm mà các bài kiểm thử thể hiện rõ:

| Hành vi | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Liệt kê không có cursor | Chỉ lưu trang đầu tiên vào bộ nhớ đệm. | Đi qua tất cả các trang và lưu một kết quả tổng hợp dưới các gợi ý của trang đầu tiên. Một lần liệt kê khi bộ nhớ đệm còn trống gửi hai yêu cầu ở đây. |
| Liệt kê có cursor, bao gồm `""` | Luôn gọi đến server. Lỗi `-32602` sẽ xóa trang đầu tiên đã lưu trong bộ nhớ đệm. | Luôn gọi đến server. Lỗi `-32602` không xóa gì cả, nên bài thực hành chuyển tiếp `cacheMode: 'refresh'` để bắt đầu lại. |
| Phân vùng riêng | `CacheConfig(partition=...)` | Tùy chọn `cachePartition` này. |
| Đồng hồ | `CacheConfig(clock=...)` | `Date.now`, được đọc khi bạn khởi tạo client. Các bài kiểm thử giả lập `Date` trước. |
| Thay đổi danh sách hoặc cập nhật tài nguyên trên `subscriptions/listen` luồng | SDK tự động xóa mục đó khỏi bộ nhớ đệm. | SDK tự động xóa mục đó khỏi bộ nhớ đệm. |
| Một kết quả nhận được qua `input_required`, hoặc lần thử lại đã được tạo sẵn | Không bao giờ được lưu vào bộ nhớ đệm. | `readResource()` lưu kết quả cuối cùng của một lần trao đổi được tự động hoàn tất vào bộ nhớ đệm, chỉ mục theo URI và phục vụ mục đó cho lần thử lại đã được tạo sẵn sau đó. |

Đặc tả quy định rằng kết quả từ lần thử lại mang theo `inputResponses` hoặc
`requestState` **KHÔNG ĐƯỢC** lưu vào bộ nhớ đệm. Đặc tả cũng quy định client **KHÔNG ĐƯỢC** phục vụ
phản hồi đã lưu trong bộ nhớ đệm cho một yêu cầu có phương thức hoặc tham số khác với
yêu cầu tạo ra phản hồi đó. Hàng cuối cùng vi phạm cả hai quy tắc. Bài kiểm thử canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` chứng minh điều đó: một lần thử lại đã tạo sẵn `json` nhận được báo cáo `csv` đã lưu trong bộ nhớ đệm.

Vì vậy, client trong bài thực hành đặt `inputRequired: { autoFulfill: false }`thành giá trị này. Sau đó,
`readResource()` từ chối một kết quả `input_required` có
`UNSUPPORTED_RESULT_TYPE`, và `readWithInput()` điều khiển từng lượt qua
`client.request()`, nơi không đọc hoặc ghi bộ nhớ đệm phản hồi. Nếu bài kiểm thử
canary bắt đầu thất bại sau khi nâng cấp SDK, hãy xem ghi chú phát hành trước khi
gỡ bỏ chốt bảo vệ này.

Đặc tả mô tả mỗi trang là một phản hồi có thể được lưu vào bộ nhớ đệm độc lập.
Kết quả tổng hợp là lựa chọn thiết kế của SDK; ở đây nó vẫn an toàn vì
server áp dụng cùng một `cacheScope` cho mọi trang, như đặc tả
yêu cầu.

## Xác minh

```powershell
npm test
```

Mong đợi `pass 8` và `fail 0`. Các bài kiểm thử chạy server trong cùng tiến trình qua
Streamable HTTP với một `fetch`tùy chỉnh, vì vậy không có gì lắng nghe trên một cổng. Các
token fixture `Bearer local-alice` và `Bearer local-bob` được dùng thay cho thông tin xác thực
đã xác thực; chúng không phải xác thực thực sự.

Để thực hành kiểm tra, hãy khiến `cachePartition()` trả về một giá trị cố định rồi chạy lại các bài
kiểm thử. Bài kiểm thử chuyển đổi người gọi thất bại vì Bob được phục vụ hồ sơ đã lưu trong bộ nhớ đệm của Alice:
hồ sơ

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Khôi phục hàm băm trước khi tiếp tục.

## Nguồn gốc

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` và
  `ClientResponseCache` trong gói `dist` được phát hành.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` và `acceptedContent()`.
- [Đặc tả bộ nhớ đệm](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  và [đặc tả phân trang](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
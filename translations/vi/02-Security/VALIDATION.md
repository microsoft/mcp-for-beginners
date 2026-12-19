# Bằng chứng chuyển đổi Module 02

Ghi nhận ngày **3 tháng 12, 2026 (UTC)**. Báo cáo này bao quát các bài học Module 02 bằng tiếng Anh
và `samples/cimd-dcr-auth`, không phải toàn bộ chương trình học.
Việc chuyển đổi này dựa trên bản cập nhật phần phụ thuộc riêng biệt trong
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Bản này không gộp, sửa đổi hoặc thay thế yêu cầu kéo đó.

## Mục tiêu và nguồn gốc

- Giao thức: [MCP `2026-07-28`][spec], bản sửa đổi ổn định chính thức mới nhất
  được ghi nhận vào ngày xác thực.
- Môi trường chạy: Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript chính thức: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, được xây dựng từ mã nguồn bản phát hành chính thức tại commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI được xây dựng có `--version` trả về `2.17.0`.

Mẫu này tuân theo các khai báo SDK đã xác minh và những nguồn thượng nguồn sau:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory phục vụ hiện đại][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([đăng ký primitive và các thử thách phạm vi][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([điều phối OAuth và liên kết issuer][oauth]).

Đây là các tham chiếu mã nguồn, không phải tuyên bố rằng mẫu của khóa học được sao chép
từ một mẫu thượng nguồn. Các bài kiểm thử của khóa học là mã tích hợp gốc.

## Kết quả chạy lệnh gốc

Chạy từ `02-Security/samples/cimd-dcr-auth` với môi trường chạy nêu trên:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Kiểm tra | Kết quả ghi nhận |
| --- | --- |
| Cài đặt từ lockfile sạch | Đạt |
| Build TypeScript nghiêm ngặt | Đạt |
| Kiểm thử gốc | 21 đạt, bao gồm 12 bài kiểm thử gốc |
| Tích hợp CLI Inspector thực tế | 1 đạt: liệt kê công cụ, gọi cả hai công cụ |
| Lần npm audit gốc trước đó | Mã thoát 0; không có phát hiện nào được trả về |
| Làm mới audit lần cuối | CHƯA XÁC MINH: HTTP 429; lỗi TLS trực tiếp tới registry |

`test:inspector` yêu cầu `INSPECTOR_CLI` để chỉ định điểm vào CLI 2.17.0 đã cài đặt hoặc
được xây dựng từ mã nguồn. Lệnh chạy tệp đó bằng cùng một tệp thực thi Node
với trình chạy kiểm thử. Lệnh không cài đặt Inspector trên toàn cục hoặc
sử dụng thông tin xác thực OAuth đã lưu của người dùng.

Gói npm của Inspector chưa được xác thực: registry được cấu hình
không cung cấp gói 2.17.0 trong quá trình chuẩn bị audit. Việc chạy thành công
ở đây là bằng chứng cho bản dựng từ **mã nguồn**, chứ không phải bằng chứng
rằng `npx` có thể phân giải bản phát hành đó trong mọi registry.

Lần làm mới thông tin tư vấn cuối cùng đối với registry được cấu hình trả về HTTP
`429 Too Many Requests`. Một yêu cầu riêng tới `registry.npmjs.org` đã thất bại
trong bước bắt tay TLS; không tắt xác minh TLS. Một lần audit thành công
trước đó không phát hiện vấn đề nào, nhưng cả hai lần làm mới thất bại đều không phải audit sạch.

## Những gì các bài kiểm thử thực thi

Máy chủ tài nguyên sử dụng cùng factory ứng dụng và bộ xác minh JWT trong
kiểm thử và khi khởi động thông thường. Không có cơ chế bỏ qua xác thực trong môi trường production.
Issuer cô lập chỉ tồn tại trong `test/` và tạo khóa ký mới
cho mỗi fixture.

- HTTP thực tế `server/discover`, `tools/list`, và cả hai `tools/call`
  thao tác; metadata yêu cầu hiện đại và các header được sao chép.
- `resultType: "complete"`, discovery riêng tư/gợi ý cache cho danh sách,
  phiên bản `-32022`, từ chối khởi tạo kiểu cũ và `405` đối với
  các thao tác GET theo kiểu phiên/và DELETE.
- Xác minh JWT, thông tin xác thực bị thiếu hoặc sai định dạng, thời hạn, issuer,
  audience, danh tính client, phạm vi, Host và hành vi Origin.
- `403 insufficient_scope` với thử thách phạm vi có thể khám phá trước khi
  `greet` chạy; `registration-info` vẫn khả dụng cho các bên gọi đã được xác minh.
- Trao đổi authorization code S256 của SDK chính thức với resource indicator.
  Issuer kiểm thử liên kết code với challenge, client, URI chuyển hướng
  và resource, sau đó cấp JWT thực được máy chủ tài nguyên chấp nhận.
- Kiểm tra issuer theo RFC 9207 trước khi trao đổi, so sánh issuer chính xác và
  đăng ký theo khóa issuer khi chọn một máy chủ authorization khác.
- Yêu cầu DCR/khả năng tương thích phản hồi, mã định danh CIMD/cấu trúc tài liệu và
  bảo toàn lỗi dịch vụ dưới dạng lỗi thay vì coi đó là
  thành công xác thực hoặc chuyển về trạng thái token người dùng không hợp lệ.

Mẫu này không quảng bá tài nguyên, prompt, đăng ký, handle trạng thái ứng dụng hoặc tương tác
MRTR. Các yêu cầu bảo mật của chúng được giải thích trong bài học, chứ không được trình bày như phạm vi kiểm thử đã triển khai.
Các yêu cầu bảo mật của chúng được giải thích trong bài học, chứ không được trình bày như phạm vi kiểm thử đã triển khai.

## Tài liệu và giới hạn phạm vi kiểm thử

Cả sáu bài học bảo mật tiếng Anh và README của mẫu đều nêu mục tiêu
bản sửa đổi và các nguồn bảo mật authorization hiện hành/hiện hành. Các sửa chữa liên kết tham chiếu được cung cấp
đã được bao gồm. Bản dịch và hình ảnh đã dịch không thay đổi;
quy trình dịch phải tạo lại chúng từ các nguồn tiếng Anh này.

Nguồn dịch, tính tương đối so với `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Kiểm tra Markdown theo phạm vi với cấu hình tiêu chuẩn vẫn **không đạt** do định dạng hiện có:
659 phát hiện so với 666 ở mốc bảo mật không thay đổi, trên
bảy tài liệu gốc. So sánh riêng khi loại trừ độ dài dòng
cho kết quả 272 so với 278 phát hiện. Việc chuyển đổi không tuyên bố đạt lint sạch
hoặc vô hiệu hóa các quy tắc lint trên toàn kho lưu trữ.

Kiểm tra liên kết Markdown trong phạm vi đã phân giải cả 37 liên kết tệp cục bộ và kiểm tra
các anchor mô hình yêu cầu mới. Trong số 77 URL bên ngoài riêng biệt, 75 phản hồi
thành công. Trang ISO 27001 trả về HTTP 403 và bài viết API Management trên
Microsoft Tech Community được liên kết trả về HTTP 400; cả hai đều
**chưa được xác minh**, chưa được xác nhận là hỏng, cũng không bị âm thầm tính là thành công.
Liên kết HTML thô, URL bên trong khối mã và các anchor không liên quan không
thuộc phạm vi kiểm tra này.

Các bài kiểm thử OAuth mô phỏng sự chấp thuận và chuyển hướng bằng issuer loopback.
Chúng không phải là bài kiểm thử trình duyệt với nhà cung cấp danh tính thực. CIMD công khai qua HTTPS/không phải bài kiểm thử trình duyệt với nhà cung cấp danh tính thực. Việc lưu trữ và truy xuất CIMD công khai qua HTTPS
việc lưu trữ và truy xuất, sự chấp thuận thực của người dùng, cấu hình bảng điều khiển nhà cung cấp,
chính sách refresh token, triển khai đám mây và kiểm soát SSRF trong môi trường production/đầu ra
vẫn **chưa được xác minh**. Hãy dùng một nhà cung cấp authorization được duy trì
và áp dụng [hướng dẫn authorization hiện hành][auth] và [hướng dẫn bảo mật][security]
trước khi triển khai.

Audit phần phụ thuộc là kết quả tại một thời điểm của trình quản lý gói, không phải
sự chứng nhận an toàn, giải quyết cảnh báo GitHub hay audit hành vi của mọi
công cụ. Hồ sơ cảnh báo thô và dữ liệu audit riêng tư không được đưa vào
báo cáo công khai này.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
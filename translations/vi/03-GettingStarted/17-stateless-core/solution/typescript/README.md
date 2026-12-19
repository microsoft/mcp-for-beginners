# Lõi không trạng thái bằng TypeScript

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu về thương lượng hiện đại, siêu dữ liệu theo từng lệnh gọi, handle tường minh và
định tuyến luân phiên. Đọc [bài học và cảnh báo về danh tính chỉ dùng cục bộ](../../README.md)
trước khi chạy chế độ HTTP.

## Điều kiện tiên quyết và thiết lập

Sử dụng Node.js 26.14.0 và Python 3.13.17 cho trình chạy kiểm thử dùng thư viện chuẩn.
Trong thư mục này:

```powershell
npm ci
npm run build
```

Client mô-đun/máy chủ/các gói lõi được ghim ở phiên bản 2.4.0, adapter Node được ghim ở
phiên bản 2.1.2, Zod ở phiên bản 4.6.7 và TypeScript ở phiên bản 6.0.3. Phiên bản thấp nhất được SDK mô-đun hỗ trợ
là 2.0.0; mẫu này sử dụng mục tiêu mới hơn của kho lưu trữ.

Lệnh `cross-spawn` ghim commit bản phát hành 7.1.1 từ upstream
`f408280b07671b1c24d22c7282259016da80403a`, theo quy ước của kho lưu trữ
dành cho phần phụ thuộc tạo tiến trình Windows đã được vá. npm xác minh tính toàn vẹn của kho lưu trữ trong
tệp khóa; không cần bỏ qua TLS.

## Chạy

```powershell
npm run client
```

Client thăm dò một máy chủ STDIO thực bằng cơ chế tự thương lượng chỉ dành cho phiên bản hiện đại.
Kết quả dự kiến gồm thông tin khám phá, hai tên công cụ và một kết quả có chứa `guide`.

Để dùng HTTP, hãy để máy chủ này tiếp tục chạy:

```powershell
npm start -- --http
```

Trong một cửa sổ dòng lệnh khác:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Kết quả dự kiến có `guide` trong kết quả. Các bài kiểm thử xác minh rằng bản sao được trả về khác
với bản sao lúc tạo. Dừng máy chủ bằng Ctrl+C.

## Xác minh

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Kết quả dự kiến là năm bài kiểm thử thành công từ `test_protocol.py`, sau đó là một bài kiểm thử thành công từ
phần dùng chung `test_transcript.py`, cùng hai công cụ được liệt kê. Các bài kiểm thử tự khởi chạy và dừng
các máy chủ của chúng. Nguồn gốc API và các giới hạn của bằng chứng được nêu trong [bài học](../../README.md#inspector-and-source-provenance).

## Vì sao máy chủ bọc transport STDIO

Đặc tả quy định rằng máy chủ **MUST** trả lời một yêu cầu có phiên bản giao thức mà nó
không triển khai bằng `UnsupportedProtocolVersionError` (`-32022`), và rằng
máy chủ chấp nhận hoặc từ chối từng yêu cầu một cách độc lập
([Thương lượng phiên bản giao thức](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
của SDK 2.4.0 `serveStdio` chỉ kiểm tra phiên bản khi kết nối được mở.
Sau yêu cầu hiện đại đầu tiên, SDK chuyển tiếp các yêu cầu tiếp theo mà không kiểm tra.

`server.ts` vì vậy, nó chuyển tiếp một `VersionCheckedStdio` transport nhỏ tới
`serveStdio`. Nó trả về `-32022` cho mọi yêu cầu khai báo một
phiên bản không được hỗ trợ và chuyển tiếp mọi yêu cầu khác. Bản ghi trao đổi dùng chung có bước
`unsupported-version` này sẽ thất bại nếu thiếu nó. Trình xử lý HTTP đã kiểm tra mọi
yêu cầu, nên không cần wrapper. Thẻ
[hướng dẫn chuyển đổi TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
có thông tin chi tiết.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
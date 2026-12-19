# Đầu vào nhiều lượt trao đổi trong TypeScript

Bài học này hướng đến [Thông số kỹ thuật MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu các trợ giúp elicitation có kiểu, trạng thái có chữ ký, đầu vào tường minh từ người dùng và cơ chế thử lại
với ID mới. Đọc về [ranh giới danh tính và phát lại](../../README.md#protect-continuation-state).

## Điều kiện tiên quyết và thiết lập

Dùng Node.js 26.14.0 và Python 3.13.17 để chạy bộ kiểm thử thư viện chuẩn.
Trong thư mục này:

```powershell
npm ci
npm run build
```

Các gói máy khách mô-đun/máy chủ/lõi được ghim ở phiên bản 2.4.0, bộ chuyển đổi Node ở phiên bản
2.1.2, Zod phiên bản 4.6.7 và TypeScript phiên bản 6.0.3. Mức hỗ trợ tối thiểu của SDK mô-đun
là 2.0.0; ví dụ này sử dụng mục tiêu mới hơn của kho lưu trữ.

Mục `cross-spawn` ghi đè ghim commit phát hành upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, theo quy ước của kho lưu trữ
đối với phần phụ thuộc tạo tiến trình Windows đã được vá. npm xác minh tính toàn vẹn của tệp lưu trữ trong
tệp khóa; không cần bỏ qua TLS.

## Chạy

```powershell
npm run client
```

Mong đợi `input_required: original request has ended`. Nhập `brief` khi
được nhắc. Mảng `complete:` content chứa `brief note about MCP`.
Lặp lại với `decline` hoặc `cancel`; mong đợi kết quả lỗi không có ghi chú.

Đối với HTTP, hãy để máy chủ này chạy:

```powershell
npm start -- --http
```

Trong một cửa sổ terminal khác:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Tương tác vẫn như cũ. Dừng máy chủ bằng Ctrl+C.

## Xác minh

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Mong đợi năm bài kiểm thử đạt và `preview_note` công cụ. Các bài kiểm thử tự khởi chạy và dừng
máy chủ riêng của chúng. Inspector kiểm tra khả năng khám phá; các bài kiểm thử máy khách SDK kiểm tra
toàn bộ quy trình trao đổi. Xem [mã nguồn API và bằng chứng](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
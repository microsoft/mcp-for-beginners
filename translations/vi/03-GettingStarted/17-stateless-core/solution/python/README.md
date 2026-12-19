# Lõi không trạng thái trong Python

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu về khám phá, siêu dữ liệu theo từng lệnh gọi, handle tường minh và
ủy quyền giữa các replica. Đọc [bài học và cảnh báo về danh tính chỉ dùng cục bộ](../../README.md)
trước khi chạy chế độ HTTP.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này, tạo và kích hoạt môi trường ảo,
sau đó cài đặt đúng các phiên bản đã ghim:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Các phiên bản được ghim là MCP SDK 2.3.0, Uvicorn 0.54.0 và httpx2 2.17.0.
Phiên bản tối thiểu được SDK hỗ trợ là 2.0.0; mục tiêu của kho lưu trữ là 2.3.0.

## Chạy

```powershell
python -W error client.py
```

Mong đợi phát hiện `2026-07-28`, từ chối
phiên bản không được hỗ trợ có chủ ý (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, và
`Documents: guide`. Cả hai lệnh gọi STDIO đều báo cáo replica `stdio`.

Đối với HTTP, hãy để máy chủ này chạy:

```powershell
python -W error server.py --http
```

Trong một cửa sổ dòng lệnh khác với cùng môi trường:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Mong đợi các replica khác nhau khi tạo và tiếp tục, cùng với `Documents: guide`.
Dừng máy chủ bằng Ctrl+C.

Gateway chuyển tiếp ngay lập tức các phần dữ liệu phản hồi, bao gồm cả
xác nhận đăng ký. Chỉ `subscriptions/listen` không có thời hạn chờ đọc; các lệnh gọi thông thường
vẫn giữ thời hạn chờ năm giây cho upstream. Nó đóng phản hồi upstream
khi luồng downstream kết thúc. Xem [bài học 3.19](../../../19-subscriptions/README.md)
để tìm hiểu về các sự kiện thay đổi và việc đăng ký lắng nghe lại; danh mục của nhóm công cụ này không thay đổi.
Phiên bản máy chủ được chỉ định cung cấp siêu dữ liệu nhận dạng phản hồi được khuyến nghị
Siêu dữ liệu nhận dạng đó không bao giờ thay thế thông tin xác thực dùng trong bài học.

## Xác minh

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Mong đợi năm bài kiểm thử thành công và hai công cụ được liệt kê. Các bài kiểm thử tự khởi chạy và dừng
máy chủ của chúng. Nguồn gốc API và giới hạn của bằng chứng được nêu trong [bài học](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
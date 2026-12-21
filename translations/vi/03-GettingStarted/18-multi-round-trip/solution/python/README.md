# Đầu vào nhiều lượt khứ hồi trong Python

Bài học này nhắm đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tìm hiểu cách trả về `input_required`, bảo vệ trạng thái, nhận quyết định của người dùng và
thử lại với bản sao trạng thái chính xác. Đọc về
[danh tính và ranh giới phát lại của bài học](../../README.md#protect-continuation-state).

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS//Linux, hãy kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Các phiên bản được ghim là MCP SDK 2.3.0, Uvicorn 0.54.0 và httpx2 2.17.0.
Phiên bản SDK tối thiểu được hỗ trợ là 2.0.0; ví dụ này sử dụng phiên bản mục tiêu mới hơn của kho lưu trữ.

## Chạy

```powershell
python -W error client.py
```

Hãy chờ `input_required: original request has ended`. Nhập `brief` khi được nhắc, sau đó chờ
rồi thử lại với `complete: brief note about MCP`. Thử lại với `decline`
hoặc `cancel`; không có ghi chú nào được tạo. Máy khách không bao giờ tự động gửi lời chấp thuận.

Với HTTP, hãy để máy chủ này chạy:

```powershell
python -W error server.py --http
```

Trong một thiết bị đầu cuối khác với cùng môi trường:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Tương tác cũng giống như vậy. Dừng máy chủ bằng Ctrl+C.

## Chạy bài thực hành chế độ URL

`url_server.py` cung cấp `demo_forecast`, nơi thu thập khóa API giả trên
trang loopback riêng của nó. `url_client.py` hiển thị URL chính xác và hỏi trước khi
mở trình duyệt, không bao giờ tự truy xuất URL và thử lại lệnh gọi ban đầu
để biết kết quả. Trước tiên hãy đọc
[hướng dẫn chi tiết của bài học](../../README.md#ask-in-the-browser-without-exposing-credentials)
trước.

```powershell
python -W error url_client.py
```

Nhập `open`, đăng nhập vào trang với tư cách `local-process`, nhập một khóa chẳng hạn như
`demo-key-12345`, rồi nhấn Enter trong thiết bị đầu cuối. Hãy chờ
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Nhập `decline` thay vào đó để xem
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Thêm `--no-browser` để in URL thay vì mở trình duyệt.

Với HTTP, hãy để `python -W error url_server.py --http` chạy, rồi thực hiện lệnh:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Đăng nhập vào trang với tư cách `local-alice`, danh tính mà máy khách này gửi.

Cả hai máy khách đều từ chối `resultType` mà chúng không nhận diện thay vì xem đó
là hoàn tất; xem
[Kiểm tra resultType trước khi hành động](../../README.md#check-resulttype-before-you-act).

## Xác minh

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Hãy chờ năm bài kiểm tra giao thức thành công, `Ran 27 tests` với `OK` cho chế độ URL
và `resultType` các bài kiểm tra, cùng với công cụ `preview_note` . Các bài kiểm tra khởi chạy và dừng
máy chủ riêng của chúng và đợi mỗi máy chủ HTTP phản hồi trước khi bắt đầu.
Inspector kiểm tra khả năng khám phá; các bài kiểm tra máy khách SDK thực hiện toàn bộ lượt khứ hồi.
Xem [mã nguồn API và bằng chứng](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Đăng ký theo dõi trong Python

Bài học này hướng đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lắng nghe các thay đổi trên bảng, truy xuất lại dữ liệu sau mỗi sự kiện và khôi phục khi máy chủ
đóng luồng. Hãy đọc [tổng quan bài học](../../README.md) trước tiên.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, hãy kích hoạt bằng `source .venv/bin/activate` thay vào đó.
Chỉ có một phiên bản được ghim: MCP SDK 2.3.0.

## Chạy

```powershell
python -W error client.py
```

Ứng dụng khách khởi chạy `server.py` qua stdio, thực hiện một vòng đời đăng ký theo dõi
và in báo cáo JSON. Hãy so sánh với
[kết quả đầu ra mong đợi](../../README.md#run-the-lab).

## Xác minh

```powershell
python -W error -m unittest -v test_subscriptions
```

Mong đợi 14 bài kiểm tra đạt. Hầu hết kết nối trực tiếp với một máy chủ chạy trong cùng tiến trình.
Thay vào đó, bài kiểm tra mất kết nối truyền bộ điều phối JSON-RPC của SDK qua các luồng trong bộ nhớ,
đóng đầu ra của máy chủ mà không có kết quả hoàn tất, rồi mở một
kết nối mới. Bài kiểm tra xác nhận `SubscriptionLost`, lắng nghe lại, một ảnh chụp nhanh mới
sau khi bỏ lỡ một thay đổi, không phát lại sự kiện và phân phối các sự kiện mới.
Các bài kiểm tra thử lại định tuyến máy chủ qua `recording_relay` từ
`wire_recorder.py`, loại bỏ phản hồi đầu tiên `add_task` và thử lại có hoặc không có
một `operation_key`. Bài kiểm tra ứng dụng khách được ghi lại chạy ứng dụng khách stdio dưới dạng
tiến trình con với `--record`, sau đó kiểm tra dấu vết đã ghi.

## Ghi lại dấu vết giao tiếp

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Để ghi lại bất kỳ máy chủ stdio nào, bằng bất kỳ ngôn ngữ nào, hãy đặt trình ghi trước
lệnh của máy chủ: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Xem [Phân biệt luồng lắng nghe với luồng gọi](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
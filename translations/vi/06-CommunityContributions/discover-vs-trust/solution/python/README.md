# Khám phá không đồng nghĩa với tin cậy trong Python

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Xác thực danh sách trong registry cục bộ, ghim các định nghĩa công cụ mà một người đã phê duyệt,
và giữ đầu ra của công cụ dưới dạng dữ liệu được trích dẫn. Trước tiên, hãy đọc [tổng quan bài thực hành](../../README.md)
.

## Điều kiện tiên quyết và thiết lập

Sử dụng Python 3.13.17. Trong thư mục này:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS/Linux, kích hoạt bằng `source .venv/bin/activate` thay vào đó. Mục duy nhất được
ghim là MCP SDK 2.3.0. Kiểm tra schema sử dụng `jsonschema`, mà SDK
đã cài đặt sẵn.

## Chạy

```powershell
python -W error client.py
```

Ứng dụng khách xác thực ba danh sách trong `fixtures`, khởi chạy `server.py` qua
stdio ba lần và in báo cáo JSON. Hãy so sánh báo cáo đó với
[đầu ra mong đợi](../../README.md#run-the-lab).

Phần tự chọn là Beta và không bắt buộc. Mỗi lần chạy khởi động fixture trên một
`127.0.0.1` cổng trống, sau đó dừng fixture:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Các tệp

| Tệp | Mục đích |
| --- | --- |
| `trust_gate.py` | Xác thực danh sách, đối chiếu gói, danh sách cho phép được khóa theo nguồn gốc, băm định nghĩa, cổng kiểm soát công cụ và đầu ra được trích dẫn |
| `server.py` | Fixture `MCPServer` fixture. Chạy nó bằng `--variant trusted` hoặc `--variant changed` qua stdio. Với phần tự chọn, `loopback_http` phục vụ nó trên `127.0.0.1` cùng AI Catalog và Server Card. |
| `client.py` | Hướng dẫn qua ba lần chạy |
| `server_card.py` | Việc truy xuất, xác thực và so sánh thẻ của phần tự chọn Beta với `server/discover` |
| `server_card_elective.py` | Chạy phần tự chọn cho một biến thể thẻ |
| `skill_gate.py` | Cổng kiểm soát phía máy chủ của phần tự chọn Skills: kiểm tra manifest, phê duyệt gắn với nguồn gốc, đọc xác minh theo nhu cầu và `allowed-tools` cấp quyền |
| `fixtures/skills.json` | Ba ảnh chụp `skills/list` được ghi lại: đáng tin cậy, có thêm một tệp và có mô tả đã thay đổi |
| `test_discover_vs_trust.py` | 37 bài kiểm thử ngoại tuyến |
| `fixtures/` | Một danh sách hợp lệ, một danh sách không hợp lệ, một danh sách sai namespace và metadata gói cục bộ cùng dấu đánh dấu của nó `mcp-name` dấu đánh dấu |
| `schema/` | Các schema registry và Server Card đã ghim, giấy phép của chúng và [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) cùng URL, commit và mã băm SHA-256 |

## Xác minh

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Kỳ vọng có 37 bài kiểm thử đạt. Bạn cũng có thể chạy chúng bằng
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Các bài kiểm thử không sử dụng mạng ngoài `127.0.0.1` và không cần thông tin xác thực; fixture
không bao giờ ghi dữ liệu ở bất kỳ đâu. Hầu hết kết nối với máy chủ chạy trong cùng tiến trình. Các bài kiểm thử phần tự chọn
khởi động fixture HTTP trên một cổng loopback trống, còn các bài kiểm thử script được ghi lại tài liệu
chạy `client.py` và `server_card_elective.py` dưới dạng tiến trình con với
cảnh báo được xem là lỗi.

| Lớp kiểm thử | Điều kiểm thử chứng minh |
| --- | --- |
| `ListingTests` | Danh sách hợp lệ vượt qua kiểm tra. Danh sách không hợp lệ không đạt schema đã ghim, còn danh sách sai namespace không đạt kiểm tra namespace và quyền sở hữu. Từ chối các namespace giả mạo, gói không khớp, dấu đánh dấu npm hoặc OCI sai, dải phiên bản và byte schema đã thay đổi. |
| `DiscoveryIsNotPermissionTests` | Một công cụ đã được khám phá vẫn chưa thể được gọi cho đến khi có trong danh sách cho phép. `readOnlyHint` không cấp quyền phê duyệt. Việc phê duyệt dựa trên nguồn gốc đã cấu hình, chứ không phải `serverInfo`. |
| `ToolPoisoningTests` | Định nghĩa không thay đổi sẽ vượt qua kiểm tra. Mô tả đã thay đổi, công cụ mới hoặc thay đổi chỉ ở phần chú thích sẽ bị chặn cho đến khi có người phê duyệt. Đầu ra đã thay đổi và văn bản được chèn vào vẫn là dữ liệu được trích dẫn, kèm nguồn gốc của chúng. |
| `ServerCardElectiveTests` | Phần tự chọn Beta: thẻ chính xác khớp với `server/discover` và không cấp quyền nào; thẻ bị sai lệch không được chọn thay cho `server/discover`, thẻ không hợp lệ không đạt schema, HTTP thuần không chạy trên loopback bị từ chối, và mục trong catalog phải có đúng một trong số `url` hoặc `data`. |
| `DocumentedScriptsTests` | Cả hai script đều chạy bằng `-W error`, không ghi gì vào stderr và in ra các kết quả chính. |

Quay lại [tổng quan bài thực hành](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
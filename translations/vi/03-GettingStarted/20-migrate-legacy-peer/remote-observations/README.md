# Quan sát một endpoint được lưu trữ mà không mặc định phiên bản của nó

Bài học này nhắm đến [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Phòng thực hành di trú cục bộ chứng minh hành vi tháng 7 của khóa học. Một dịch vụ được lưu trữ là
một quan sát riêng, không phải lời bảo đảm. Các bản ghi có ngày này cho thấy endpoint công khai
[MCP của Microsoft Learn](https://github.com/MicrosoftDocs/mcp) trả lời
một ứng dụng khách SDK. Không có công cụ nào được gọi, không cung cấp thông tin xác thực và không sử dụng
tài nguyên trả phí nào.

## Quan sát ngày 5 tháng 12 năm 2026

Ứng dụng khách: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Thời điểm bắt đầu UTC | Chế độ và bằng chứng | Kết quả | Điều được chứng minh |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Bắt buộc theo phiên bản mới](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), một `server/discover` yêu cầu sử dụng phiên bản tháng 7 `_meta` | HTTP 200 kèm JSON-RPC `-32601`: `Method 'server/discover' is not available.` Ứng dụng khách thoát với mã 1 và không gửi `initialize`. | Thăm dò này không xác lập khả năng hỗ trợ phiên bản tháng 7. Chỉ riêng thành công HTTP không có nghĩa là RPC thành công. Bản thân lỗi không xác định được phiên bản cũ hơn. |
| 01:47:56.823829 | [Phiên bản cũ được chỉ định rõ](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), một kết nối riêng với `initialize`, `notifications/initialized`, và `tools/list` | Yêu cầu bắt tay dùng phiên bản 2025-11-25 và máy chủ chọn **2025-06-18**. Trang danh mục duy nhất liệt kê `microsoft_docs_search`, `microsoft_code_sample_search`, và `microsoft_docs_fetch`, không có con trỏ trang tiếp theo. | Kết nối được ghi lại sử dụng phiên bản 2025-06-18. Việc liệt kê công cụ không chứng minh chúng đã được thực thi, hành vi tháng 7, việc gửi thông báo đăng ký hoặc khả năng hỗ trợ phần mở rộng. |

Lỗi phiên bản mới là trường hợp không được hỗ trợ như dự kiến trong quan sát có ghi ngày này,
không phải là sự cho phép tự động hạ cấp. Lệnh thứ hai bên dưới là một lựa chọn tương thích riêng biệt,
được chỉ định rõ. HTTP 401 hoặc 403 là lỗi cấp quyền,
không phải bằng chứng về một giao thức cũ hơn; trình quan sát đưa ra lỗi thay vì ghi nhận một
quan sát phiên bản cũ thành công.

Đây là các khung JSON-RPC đã giải mã và các quan sát trạng thái HTTP, không phải bản
ghi lại gói tin. `event` các bản ghi là ghi chú của trình ghi. SDK phiên bản cũ cũng đã thử thực hiện các thao tác
dọn dẹp giao vận; hai bản ghi trạng thái HTTP 405 không có phương thức RPC và
không xác định phiên bản giao thức. Không dấu vết nào ghi lại thông tin xác thực HTTP,
cookie hoặc mã phiên.
Chỉ thị của máy chủ và nội dung mô tả công cụ trong bản ghi là dữ liệu không đáng tin cậy,
không phải chỉ thị dành cho người đọc hay sự cho phép gọi công cụ.

## Tái hiện có chủ đích

Phòng thực hành thông thường và CI vẫn chạy ngoại tuyến. Sau khi
[thiết lập Python](../solution/python/README.md#prerequisites-and-setup), hãy chạy từ
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Với quan sát ở trên, dự kiến mã thoát **1**, `Wire evidence: unproven`,
và lỗi khám phá. Đừng tự động thử lại ở chế độ phiên bản cũ. Để chủ động tạo một
quan sát độc lập ở chế độ phiên bản cũ:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Dự kiến mã thoát **0** và
`Wire evidence: legacy (initialize negotiated 2025-06-18)` cho phiên bản dịch vụ
được ghi lại. Các phản hồi trong tương lai có thể khác. Cả hai lệnh đều có giới hạn tổng thể 45 giây
và lưu dấu thời gian UTC, phiên bản ứng dụng khách cùng các khung dữ liệu. Trình quan sát
có endpoint công khai cố định, không có tùy chọn thông tin xác thực và không có `tools/call` đường dẫn.
Nếu không có `--live`, chương trình sẽ thất bại trước khi kết nối hoặc ghi nhận quan sát.

Hãy giữ một tệp mới có ghi ngày mỗi khi kiểm tra lại; đừng ghi đè các bản ghi lịch sử
để khiến một bài kiểm tra đạt yêu cầu. Hãy phân loại kết quả thay đổi dựa trên bằng chứng trên đường truyền.

## Xác minh ngoại tuyến

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` sử dụng các máy ngang hàng loopback để kiểm tra việc từ chối, khả năng liệt kê ở chế độ phiên bản cũ được chỉ định rõ,
lỗi cấp quyền và tùy chọn bật trực tiếp. Chương trình cũng đọc các bản ghi đã commit
và chứng minh rằng **không cái nào** đáp ứng `require_modern`. Các bước kiểm tra này chạy
trong CI mẫu mà không gửi yêu cầu nào đến Microsoft Learn. Chúng bảo vệ cách diễn giải
bằng chứng có ghi ngày, chứ không đảm bảo dịch vụ trực tiếp tiếp tục khả dụng.

## Giới hạn

- Hai ví dụ được lưu trữ của Foundry Toolbox vẫn **CHƯA ĐƯỢC XÁC MINH**: không sử dụng endpoint dự án hay thông tin xác thực thật nào. Xem
  bài học 3.16 [và](../../16-foundry-toolbox/README.md)
  bài học Foundry nâng cao [Đây là ứng dụng khách Python kết nối với một máy chủ từ xa công khai, không phải Inspector,](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- VS Code, trình duyệt, tenant đã xác thực hay chứng nhận đa máy chủ.
  Thông tin quảng bá
- không phải là bằng chứng cho thấy một thông báo đã được gửi. `listChanged` Các tác vụ, Ứng dụng, cấp quyền và việc thực thi công cụ chưa được thử nghiệm từ xa.
  Quan sát ngày
- 3 tháng 12 [được lưu giữ như lịch sử; các bản ghi này bổ sung bằng chứng có thể tái tạo mà không](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  thay đổi mục tiêu tháng 7 của khóa học.
  .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
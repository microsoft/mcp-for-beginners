# Ghi chú tham khảo về Go và Ruby

> Bài học này nhắm đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là ghi chú tham khảo, không phải một lộ trình. Khóa học không có
giải pháp Go hoặc Ruby, nên không có gì ở đây để chạy đối chiếu với bản ghi dùng chung. Mỗi
ghi chú trả lời một câu hỏi mà nhóm di trú thường đặt ra, kèm liên kết đến
bản phát hành trả lời câu hỏi đó.

> [!NOTE]
> **CHƯA XÁC MINH:** Go và Ruby đều không được cài đặt hoặc chạy trong bài thực hành này. Mọi
> phát biểu dưới đây đều được trích dẫn hoặc diễn giải từ mã nguồn gắn thẻ và ghi chú phát hành
> được liên kết ở đây.

## Go 1.9.0: HTTP có trạng thái âm thầm thương lượng hạ cấp

Go SDK 1.9.0 là bản phát hành sửa lỗi và tăng cường độ bền. Ghi chú
[phát hành](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
cho biết bản phát hành này “không bổ sung phiên bản giao thức mới nào: `2026-07-28` vẫn là phiên bản mới nhất
mà SDK thương lượng”. Hỗ trợ cho 2026-07-28 được bổ sung trong
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
và bản phát hành đó nêu cài đặt cần kiểm tra:

> Transport Streamable HTTP chấp nhận yêu cầu ở phiên bản giao thức
> `2026-07-28` chỉ khi `StreamableHTTPOptions.Stateless = true`. Nếu bạn muốn
> đưa giao thức mới lên HTTP, hãy đặt `Stateless = true`; nếu bạn muốn
> giữ các phiên làm việc có trạng thái, ứng dụng khách của bạn sẽ thương lượng hạ xuống `2025-11-25`.

Trường này là `Stateless bool` trên `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 tại v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Chú thích của nó liên hệ trường này với MCP không trạng thái
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Trong
chế độ không trạng thái, trình xử lý chỉ chấp nhận `POST`, và `GET` và `DELETE` nhận được
`405 Method Not Allowed` (L157, L414-423).

**Vì sao điều này quan trọng với bài thực hành.** Máy chủ Go có trạng thái không làm ứng dụng khách hiện đại
gặp lỗi. Nó trả lời, và ứng dụng khách chuyển sang 2025-11-25. Python SDK 2.3.0 thậm chí còn
có chú thích về trường hợp này: máy chủ trả lời `server/discover` nhưng
không quảng bá phiên bản hiện đại nào (“mặc định Streamable có trạng thái của go-sdk thực hiện
điều này”) sẽ nhận được phương án `initialize` dự phòng (`mcp/client/_probe.py` L104-111). Đó là
tình trạng âm thầm hạ cấp mà `require_modern()` cơ chế bảo vệ của bài thực hành này phát hiện. Nếu bạn
di trú một máy chủ HTTP Go, hãy đặt `Stateless = true` và kiểm tra dấu vết, chứ không chỉ
bản dựng.

## Ruby 1.13.0: bus đăng ký cho nhiều hơn một tiến trình

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
bổ sung một bus đăng ký có thể cắm được
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Vấn
đề mà nó giải quyết liên quan đến khả năng mở rộng: một `subscriptions/listen` luồng nằm trong
tiến trình đã chấp nhận nó, nên thay đổi được một worker hoặc bản sao khác công bố sẽ không bao giờ đến được luồng đó. PR gọi đây là “mảnh trạng thái liên tiến trình còn lại duy nhất
trong vòng đời hiện đại”
.

- Truyền một bus cho transport Streamable HTTP bằng `subscription_bus:`
  từ khóa
  ([`streamable_http_transport.rb` L262 tại v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Nó phải phản hồi với `publish` và `subscribe`, nếu không transport sẽ phát sinh lỗi
  `ArgumentError` (L380-382).
- Mặc định `MCP::Server::SubscriptionBus` là trong cùng tiến trình
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Hướng dẫn [về đăng ký](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  phác thảo một bus được Redis hỗ trợ. SDK không đi kèm bộ điều hợp trình môi giới nào.

**So sánh với Python.** Bài học
[về đăng ký](../../19-subscriptions/README.md) sử dụng Python
`InMemorySubscriptionBus` và lưu ý rằng các bản sao nằm sau bộ cân bằng tải cần có
một dịch vụ `SubscriptionBus` được hỗ trợ bởi dịch vụ đăng ký-phát hành dùng chung. PR của Ruby
cho biết nó chuyển cùng điểm mở rộng như của Python `SubscriptionBus` và TypeScript
`ServerEventBus`. Câu hỏi thiết kế giống nhau ở cả ba: tiến trình nào giữ luồng, và làm sao để một thay đổi được thực hiện ở nơi khác đến được luồng đó?
?

## Các bậc không phải là cam kết về tính năng

Trong [danh sách SDK](https://modelcontextprotocol.io/docs/sdk), Go và Ruby đều là
Tier 1. Trang [về các bậc SDK](https://modelcontextprotocol.io/community/sdk-tiers)
cho biết các phần mở rộng giao thức như Tasks “không bắt buộc đối với bất kỳ bậc nào”. Hãy kiểm tra
ghi chú của từng bản phát hành để tìm tính năng bạn cần.

Quay lại [tổng quan bài học](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Ngữ cảnh tường minh và các handle do máy chủ cấp

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ví dụ sử dụng Python **3.13.17** và chính thức `mcp` SDK **2.3.0**.

**Giai đoạn 5 · Nâng cao · Ước tính 60–120 phút**, không bao gồm thiết lập, tải xuống,
và cấp phát đám mây. Hoàn thành [Mô-đun 09](../../09-CaseStudy/README.md)
và chuẩn bị [môi trường kiểm thử cục bộ](../README.md#run-and-validate).
Handle là một mã định danh không rõ cấu trúc, dùng để tham chiếu đến trạng thái do máy chủ lưu giữ. OS là
hệ điều hành.

## Mục tiêu học tập

- Truyền ngữ cảnh một cách tường minh thông qua đối số của công cụ và URI tài nguyên.
- Phân biệt việc chọn ngữ cảnh với quyền truy cập dữ liệu.
- Tạo, sử dụng, hết hạn và thu hồi một handle ngữ cảnh opaque.
- Thiết kế trạng thái giữa các lần gọi mà không cần phiên giao thức.

## Vì sao nội dung này thay thế Roots

Một ứng dụng thường cần nhiều lời gọi cùng tham chiếu đến một tài liệu. Điều đó
không đòi hỏi máy khách phải công bố các thư mục gốc của hệ thống tệp hoặc máy chủ phải ghi nhớ
một kết nối đã được khởi tạo. Hãy chọn một trong ba mẫu hiện có:

| Yêu cầu | Mẫu |
| --- | --- |
| Ngữ cảnh nhỏ | Truyền tên tài liệu nằm trong danh sách cho phép làm đối số |
| Nội dung có thể định địa chỉ | Đọc `lesson://documents/weather` |
| Trạng thái giữa các lần gọi | Truyền mã định danh opaque do máy chủ tạo làm đối số |

Cả URI lẫn handle đều không phải là quyết định cấp quyền. Một đường dẫn hệ thống tệp được cung cấp
không cấp quyền đọc chính đường dẫn đó.

## Chạy ví dụ

Từ `05-AdvancedTopics`, hãy cài đặt các [gói phụ thuộc được ghim](../../../../05-AdvancedTopics/requirements.txt)
trong môi trường ảo, rồi chạy:

```powershell
python samples\advanced_client.py
```

Máy [chủ](../../../../05-AdvancedTopics/samples/advanced_server.py) sử dụng một danh sách nhỏ về tài liệu công khai
được cho phép thay vì chấp nhận các đường dẫn hệ thống tệp tùy ý. Máy
[máy khách](../../../../05-AdvancedTopics/samples/advanced_client.py) mở `weather`, chuyển tiếp
handle được trả về cho `read_context`và đóng nó trong một `finally` khối. Nó sử dụng
`Client(..., mode="2026-07-28")`; không có quá trình bắt tay khởi tạo.

Thành phần `ContextStore` liên kết mỗi handle với principal của hệ điều hành cục bộ và đặt thời hạn cho handle
sau 60 giây, đồng thời kiểm tra lại danh sách cho phép tài liệu mỗi lần đọc. Việc thu hồi
sẽ xóa handle. Các handle không xác định, hết hạn, sai chủ sở hữu hoặc đã bị thu hồi đều tạo ra
cùng một lỗi để bên gọi không thể phân biệt handle của người dùng khác.

Đây là một **ví dụ về ngữ cảnh chỉ dùng stdio**. Việc liên kết với người dùng hệ điều hành phù hợp
với một tiến trình con được khởi chạy cục bộ, chứ không phải máy chủ HTTP từ xa dùng chung. Một phiên bản được triển khai
phải lấy danh tính chủ thể từ phần mềm trung gian xác thực đã được xác thực,
không phải từ đối số của công cụ, siêu dữ liệu của máy khách hoặc một tiêu đề yêu cầu tùy ý.
Hãy lưu các handle trong một hệ thống phụ trợ dùng chung có phân quyền nếu cần nhiều bản sao sử dụng chúng.
Duy trì thời hạn hết hiệu lực và các bước kiểm tra quyền cho từng thao tác, ngay cả khi handle
không thể bị đoán trước về mặt mật mã.

## Chứng minh handle của bên gọi A bị từ chối khi được bên gọi B sử dụng

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` trong
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) chạy trong cùng một tiến trình hai
ứng dụng khách truy cập vào một ... dùng chung `ContextStore`, với các chủ thể `alice` và `bob`,
và thương lượng `2026-07-28`. Alice mở một ngữ cảnh và nhận được một handle. Bob
phát lại chính handle đó và nhận được cùng một `Context unavailable` lỗi như
một handle giả mạo, nên lỗi này không tiết lộ rằng handle đó tồn tại. Thao tác của Bob
`close_context` cũng thất bại, và Alice vẫn có thể đọc sau đó. Xóa
`entry.principal != principal` phần kiểm tra trong `ContextStore.read` thì bài kiểm thử này
sẽ thất bại. Một handle xác định trạng thái; nó không bao giờ cấp quyền cho bên gọi.

## MRTR không phải là một phiên

Khi một công cụ cần thêm dữ liệu đầu vào không nhạy cảm, hãy trả về một `InputRequiredResult`
và để ứng dụng khách thử lại thao tác ban đầu với `inputResponses`.
Bài [học về giao thức](../mcp-protocol-features/README.md) minh họa luồng đó.
Nếu bạn sử dụng `requestState`, hãy ràng buộc trạng thái được bảo vệ tính toàn vẹn với chủ thể,
thao tác, các tham số và thời hạn ngắn; thực thi việc chỉ sử dụng một lần ở phía máy chủ khi
thao tác yêu cầu điều đó. Ví dụ này không cần `requestState` vì
lựa chọn đối tượng của nó chỉ ảnh hưởng đến một bản tóm tắt chỉ đọc.

## Bài tập

Chạy các bài kiểm thử ngữ cảnh, rồi thêm tài liệu thứ ba vào danh sách cho phép của máy chủ.
Xác minh rằng tên không xác định, chuỗi truy cập vượt cấp, chủ sở hữu không đúng, handle hết hạn,
và handle đã đóng đều gây lỗi. Giải thích nơi xác thực sẽ cung cấp danh tính trong
một môi trường triển khai từ xa.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Lịch sử: Roots từng hoạt động như thế nào

> [!NOTE]
> Trước đây `2026-07-28`, máy chủ có thể gửi một yêu cầu không được yêu cầu trước `roots/list` yêu cầu
> để tìm hiểu những thư mục nào máy khách công khai. Roots không còn được khuyến nghị trong
> `2026-07-28` và có thể bị loại bỏ kể từ ngày 2027-07-28; tuy nhiên, điều đó
> không có nghĩa là chắc chắn sẽ bị loại bỏ. Máy chủ vẫn cần roots để
> tương thích thì hãy yêu cầu chúng trong một `input_required` kết quả, chứ không phải dưới dạng một
> yêu cầu do máy chủ khởi tạo. Roots chưa bao giờ là ranh giới kiểm soát truy cập: máy
> khách không thực thi chúng, vì vậy máy chủ vẫn phải cấp quyền cho mọi đường dẫn.
> Thay vào đó, hãy hướng dẫn về các đối số tường minh, URI tài nguyên và handle do máy chủ tạo,
> như bài học này thực hiện.

## Kiểm tra và ôn lại

Việc sở hữu một handle có chứng minh rằng bên gọi được phép đọc tài liệu không? Không.
Máy chủ phải kiểm tra bên gọi và thời hạn hết hạn trong mỗi lần đọc. Ví dụ cục bộ này liên kết
handle với người dùng hệ điều hành; một dịch vụ dùng chung cần một danh tính đã xác thực
và bộ nhớ dùng chung phù hợp.

## Tài liệu tham khảo

- [Các tính năng không còn được khuyến nghị và các tính năng thay thế](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Vòng đời không trạng thái](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Các yêu cầu nhiều lượt khứ hồi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Tiếp theo là gì

**Trước đó:** [nội dung đa phương thức](../mcp-multi-modality/README.md) ·
**Tiếp theo:** [định tuyến](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
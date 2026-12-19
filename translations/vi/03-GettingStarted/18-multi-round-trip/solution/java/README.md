# Ứng dụng khách elicitation chế độ URL bằng Java

> Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là bản chuyển thể bằng Java của `url_client.py`, ứng dụng khách trong bài học
[phòng thực hành chế độ URL](../../README.md#run-the-url-mode-lab). Ứng dụng chỉ dùng
API (`io.modelcontextprotocol.modern`) hiện đại của
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
và giao tiếp với `url_server.py`. Bài thực hành này không có máy chủ Java.

Ứng dụng khách hiển thị tên máy chủ, URL đầy đủ và máy chủ đích, sau đó
hỏi trước khi mở bất cứ thứ gì. Ứng dụng không bao giờ gửi yêu cầu đến chính URL đó, và
chỉ biết kết quả bằng cách thử lại lời gọi ban đầu `tools/call`.

## Điều kiện tiên quyết

- Temurin JDK 25 (đã kiểm tra với 25.0.5.1+2) và Maven 3.9.x.
- Môi trường [của giải pháp Python](../python/README.md) để chạy
  `url_server.py` và kiểm tra tính tương đương.

## Biên dịch và kiểm thử

Trong `solution/java`:

```powershell
mvn -B -ntp verify
```

Mong đợi `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` và
`BUILD SUCCESS`. Quá trình biên dịch tạo ra `target/url-client.jar`.

## Chạy

Qua STDIO, ứng dụng khách khởi chạy `../python/url_server.py` với `python` từ
của bạn `PATH`. Kích hoạt môi trường Python, sau đó trong `solution/java`:

```powershell
java -jar target/url-client.jar
```

Thêm `--python <path>` để dùng một trình thông dịch khác, `--no-browser` để in
URL thay vì mở trình duyệt, hoặc `--city` để đổi thành phố.

Nhập `open`. Trình duyệt mặc định của bạn sẽ mở trang. Đăng nhập với tên `local-process`,
nhập một khóa giả bất kỳ, chẳng hạn `demo-key-12345`, rồi chọn **Kết nối**. Quay lại
terminal và nhấn Enter.

Đối với HTTP, khởi chạy máy chủ trong `solution/python` khi môi trường của nó đang hoạt động:

```powershell
python -W error url_server.py --http
```

Sau đó, trong một terminal khác ở `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

Ứng dụng khách gửi `Bearer local-alice`, vì vậy hãy đăng nhập vào trang với tên `local-alice`.
Lần chạy này dùng `--no-browser`, và đã nhấn Enter một lần trước khi bước trình duyệt
hoàn tất. Cổng và ID liên kết sẽ khác nhau ở mỗi lần chạy:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

Khởi động lại máy chủ, chạy lại ứng dụng khách và nhập `decline` để thấy một trường hợp
không thành công rõ ràng:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## Xác minh tính tương đương với ứng dụng khách Python

Khi môi trường Python đang hoạt động, trong `solution/java`, sau khi biên dịch:

```powershell
python -W error parity_check.py
```

Mong đợi `Ran 6 tests` và `OK`. Mỗi kịch bản khởi chạy một `url_server.py`,
mới vì máy chủ ghi nhớ khóa đã kết nối. Tập lệnh nhập các
câu trả lời của người dùng và đóng vai trò trình duyệt: tải trang, rồi gửi biểu mẫu bằng
chính `Origin`của trang. Không có trình duyệt thật nào được mở. Các bài kiểm thử chứng minh:

- `test_http_open_connect_and_retry`: sau khi che cổng và ID liên kết, bản ghi phiên làm việc của
  Java và Python giống hệt nhau. Cả hai đều hiển thị bước đồng ý, một lần
  thử lại sớm, bước trình duyệt, rồi đến `complete:`.
- `test_http_decline`: bản ghi phiên làm việc giống hệt nhau và kết thúc bằng `error: decline:`.
- `test_http_unrecognized_answer_cancels`: bản ghi phiên làm việc giống hệt nhau; một câu trả lời
  không được nhận diện sẽ hủy thao tác và không bao giờ mở trình duyệt.
- `test_stdio_open_connect_and_retry`: bản ghi phiên làm việc qua STDIO giống hệt nhau, với
  bước `local-process` đăng nhập.
- `test_unknown_result_type_is_invalid_not_complete`: proxy thay đổi
  cuối cùng `resultType` thành `mystery`, và ứng dụng khách Java thất bại thay vì
  in ra kết quả.
- `test_known_gap_absent_result_type_is_accepted_as_complete`: proxy loại bỏ
  cuối cùng `resultType`, và ứng dụng khách Java chấp nhận kết quả là hoàn tất.
  Xem [Java SDK làm gì và không làm gì ở đây](#what-the-java-sdk-does-and-doesnt-do-here).

Các bài kiểm thử JUnit trong `UrlClientTest` bao quát việc kiểm tra URL, thoát ký tự điều khiển
và ký tự trông giống nhau, yêu cầu đồng ý, cũng như không mở liên kết hai lần.

## Các bước thực hành và bằng chứng

Đây là sáu bước trong bài thực hành về tính tương đương của Java.

1. **Quảng bá `elicitation.url` trong mỗi yêu cầu.** Ứng dụng khách chỉ đăng ký
   một trình xử lý URL với `ToolSpec.urlElicitation`, và SDK tạo các
   khả năng của ứng dụng khách cho mỗi yêu cầu từ những trình xử lý đã đăng ký. `url_server.py`
   từ chối yêu cầu không có `elicitation.url` với `-32021` trước khi tạo
   liên kết, vì vậy cả lời gọi đầu tiên lẫn lần thử lại sớm đều chứng minh điều đó.
2. **Hiển thị máy chủ, URL đầy đủ và máy chủ, sau đó yêu cầu.** Xem
   `UrlModeUser.consent`; các bản ghi phiên làm việc khớp với ứng dụng khách Python.
3. **Chỉ mở sau khi `open`.** Chỉ `open` gọi `java.awt.Desktop.browse` (hoặc
   in URL với `--no-browser`). Ứng dụng khách không có đường đi mã nào gửi
   yêu cầu đến URL. `onlyOpenStartsTheBrowser` kiểm tra quy tắc đồng ý.
4. **Thử lại lời gọi ban đầu.** Mỗi lần `callOnce()` gửi một yêu cầu JSON-RPC mới
   với ID mới. Lần thử lại giữ nguyên các đối số, chính xác `requestState`,
   và `inputResponses.connect`. Máy chủ chấp nhận trạng thái đã niêm phong, vốn được máy chủ
   ràng buộc với bên gọi và các đối số, rồi hoàn tất.
5. **Từ chối một `resultType`.** không xác định
   `test_unknown_result_type_is_invalid_not_complete` SDK thực hiện việc này, như
   `resultType` cho thấy. Trường
6. **không có là một thiếu sót đã biết, được mô tả ở phần tiếp theo..** In các dòng giống ứng dụng khách Python
   Bốn bài kiểm thử bản ghi phiên làm việc `complete:` so sánh toàn bộ đầu ra, bao gồm các dòng `error: decline:` và

## .

- **Java SDK làm gì và không làm gì ở đây:** `ToolSpec.callOnce()` Có `CallToolResult` trả về một
  `InputRequiredResult`hoặc một
  `input_required` , vì vậy ứng dụng khách tự chạy các lượt và in từng `call()` dòng, giống như ứng dụng khách Python.
  sẽ chạy các lượt
  [cho bạn thông qua trình xử lý đã đăng ký; xem](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **Tự chạy các lượt:** Có
  Mỗi yêu cầu chỉ khai báo những chế độ elicitation có một
  trình xử lý. Ứng dụng khách này chỉ khai báo chế độ URL. Ứng dụng khách Python khai báo đồng thời chế độ form
- **và URL, vì SDK của nó quảng bá cả hai cho cùng một hàm callback.:** Không `resultType`từ chối trường
  không có. Từ 2026-07-28, kết quả `resultType`bao gồm `complete` , và ứng dụng khách xem giá trị bị thiếu là
  chỉ
  `complete` đối với máy chủ ở các phiên bản cũ hơn. Java SDK 2.2.0 giải mã giá trị bị thiếu thành
  cho mọi máy chủ, và các bản ghi đã giải mã không cho biết liệu giá trị đó `url_client.py` có bị thiếu hay không, vì vậy ứng dụng khách này không thể bổ sung bước kiểm tra.
- **từ chối giá trị đó.:** Khác theo thiết kế `cancel`.
  Đầu vào kết thúc ở terminal được tính là `EOFError`.
- **Ứng dụng khách Python dừng với một:** Khác theo thiết kế `java.net.URI`Ứng dụng khách phân tích URL bằng
  , cách này `urlsplit`nghiêm ngặt hơn so với `URI` của Python. Ứng dụng hủy một URL không
  thể phân tích được.
  Ứng dụng đọc máy chủ từ authority thô, vì vậy các máy chủ không phải ASCII vẫn nhận được cảnh báo
- **Punycode.:** CHƯA ĐƯỢC XÁC MINH `Desktop.browse`Mở trình duyệt thật bằng
  . Các bài kiểm thử tự động `--no-browser`dùng
- **, do đó không khởi chạy trình duyệt nào.:** Chưa được đề cập
  Máy chủ chế độ URL bằng Java, chế độ form, Tasks và các tiện ích mở rộng khác.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
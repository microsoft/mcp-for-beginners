# Sử dụng máy chủ MCP trong ứng dụng GitHub Copilot

Bài học này tập trung vào [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Trước:** [Tổng quan Mô-đun 12](../README.md)

**Cấp độ:** Trung cấp. **Thời gian:** 45–90 phút, không bao gồm thời gian cài đặt,
tải xuống các phần phụ thuộc và cấp phát tài nguyên đám mây.

Kết nối một máy chủ tài liệu và một máy tính cục bộ với
[ứng dụng GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Ứng dụng này là **máy chủ chủ quản**: máy khách MCP của ứng dụng kết nối với từng máy chủ và cung cấp các công cụ đã chọn
khả dụng cho tác nhân. Một **công cụ** là một thao tác mà máy chủ cung cấp, chẳng hạn
như phép cộng hai số. Chỉ riêng lời nhắc không chứng minh công cụ đã chạy; hãy kiểm tra
lệnh gọi công cụ và kết quả của nó.

Các bài tập sử dụng hai cách giao tiếp, được gọi là **phương thức truyền tải**. HTTP kết nối
đến một điểm cuối mạng, hay URL. Với **stdio**, , ứng dụng khởi chạy một máy chủ cục bộ
tiến trình và trao đổi thông điệp thông qua đầu vào và đầu ra tiêu chuẩn của nó.

## Mục tiêu học tập

- Tìm và quản lý các máy chủ MCP trong ứng dụng.
- Kết nối máy chủ tài liệu được lưu trữ và kiểm tra kết quả công cụ của máy chủ đó.
- Đăng ký máy chủ stdio cục bộ bằng tệp thực thi và các đối số.
- Phân biệt cài đặt truyền tải, xác thực và khả năng tương thích giao thức.

## Trước khi bắt đầu

Bạn cần [ứng dụng GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
một tài khoản đã đăng nhập được phép sử dụng ứng dụng đó và quyền thêm máy chủ MCP.
Bài thực hành Microsoft Learn cần có quyền truy cập internet. Bài thực hành máy tính
cần một phiên cục bộ, một bản sao của kho lưu trữ này và CPython 3.13.17.
Không cần tài nguyên đám mây hoặc khóa API.

Đối với bài thực hành cục bộ, hãy tạo môi trường ảo và cài đặt
[các phần phụ thuộc của mẫu calculator](../../03-GettingStarted/samples/python/README.md).
Ứng dụng có thể không kế thừa môi trường đã kích hoạt trong terminal hoặc
thư mục làm việc của bạn, vì vậy hãy ghi lại các đường dẫn tuyệt đối đến tệp thực thi Python của ứng dụng và đến
`mcp_calculator_server.py`.

Các bước làm theo [hướng dẫn tùy chỉnh ứng dụng](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Ảnh chụp màn hình hiển thị bố cục cũ hơn. Giao diện ứng dụng hiện tại và kết nối
với các máy chủ này chưa được kiểm thử ở đây, vì vậy nhãn và lời nhắc có thể khác.
Nếu bạn bị cản trở bởi chính sách của tổ chức, hãy hỏi quản trị viên.

## Bước 1: Tìm các điều khiển MCP

1. Trong thanh bên của ứng dụng, chọn **Tùy chỉnh**, sau đó **MCP**.
2. Duyệt qua các máy chủ hiện có hoặc chọn tùy chọn thêm máy chủ tùy chỉnh.
3. Để quản lý máy chủ đã cài đặt, hãy mở **Đã cài đặt**.

Các máy chủ MCP được cấu hình ở cấp kho lưu trữ và qua CLI cũng khả dụng trong ứng dụng,
theo hướng dẫn chính thức. Hãy kiểm tra phạm vi của cấu hình trước khi
thay đổi: cài đặt cá nhân và máy chủ được định nghĩa trong kho lưu trữ không phải là cùng một thiết lập. Đừng sao chép cài đặt VS Code vào ứng dụng hoặc cho rằng mọi ứng dụng khách
đều sử dụng cùng một lược đồ cấu hình.
.

Hãy kiểm tra nhà phát hành, nguồn, quyền truy cập được yêu cầu và lệnh khởi chạy của máy chủ
trước khi cài đặt. Máy chủ cục bộ chạy mã trên máy khởi chạy nó.
Chỉ bật những công cụ cần thiết cho bài tập và xem xét quyền của các công cụ trước khi
cho phép thực thi. Đừng cho rằng việc thêm máy chủ sẽ cấp quyền truy cập không hạn chế
hoặc mọi phiên bản ứng dụng đều cần khởi động lại; hãy kiểm tra trạng thái và mọi hướng dẫn tải lại
.

## Bước 2: Kết nối Microsoft Learn

Máy chủ [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
tìm kiếm tài liệu chính thức và truy xuất các bài viết cùng mẫu mã. Điểm cuối được công bố của máy chủ
sử dụng Streamable HTTP và không yêu cầu xác thực.
Streamable HTTP có thể trả về phản hồi dưới dạng luồng sự kiện. Sự kiện do máy chủ gửi
(SSE) là định dạng được dùng cho luồng như vậy; phương thức truyền tải SSE cũ là một
tùy chọn riêng biệt.

1. Trong **Tùy chỉnh** > **MCP**, tìm kiếm Microsoft Learn. Nếu có trong danh sách, hãy chọn
   nó và xem lại các lời nhắc cài đặt. Nếu không có trong danh sách, hãy thêm một máy chủ
   tùy chỉnh bằng các giá trị sau:

   | Cài đặt | Giá trị |
   | --- | --- |
   | Tên | `Microsoft Learn` |
   | Giao thức truyền tải | HTTP (Streamable HTTP), không phải giao thức truyền tải SSE cũ |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Xác thực | Không có; đừng thêm thông tin xác thực |

2. Xác nhận điểm cuối và hoàn tất cài đặt. Trong mục **Đã cài đặt**, hãy kiểm tra
   trạng thái kết nối và mọi lỗi được báo cáo.
3. Trong một cuộc trò chuyện có sẵn máy chủ, hãy gửi:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Kiểm tra lệnh gọi công cụ, các đối số của lệnh gọi và tài liệu được trả về
   liên kết. Câu trả lời từ mô hình mà không có kết quả công cụ không phải là bằng chứng cho thấy
   kết nối này đã hoạt động. Nếu không có công cụ, hãy kiểm tra trạng thái máy chủ,
   các hạn chế chính sách và lỗi, thay vì xem câu trả lời là thành công.

Điểm cuối đã trả về kết quả bằng cách sử dụng phiên bản cũ `2025-03-26` bản sửa đổi.
Khả năng hỗ trợ `2026-07-28` chưa được xác lập; một lần tìm kiếm thành công
không chứng minh được ứng dụng của bạn đã sử dụng phiên bản nào.

Việc mở endpoint trong trình duyệt không phải là một bài kiểm tra MCP. Tài liệu Learn
lưu ý rằng việc truy cập bằng trình duyệt có thể trả về HTTP 405. Kết nối thất bại cũng không phải là
lý do để tắt xác minh TLS hoặc thêm thông tin xác thực vào endpoint công khai này.

## Bước 3: Kết nối máy chủ stdio của riêng bạn

Sử dụng [máy tính Python](../../03-GettingStarted/samples/python/README.md).
Nó cung cấp `add`, `subtract`, `multiply`, và `divide`, và không cần khóa API
hoặc cơ sở dữ liệu.

1. Trong terminal, chuyển đến `03-GettingStarted/samples/python` trong bản sao của bạn,
   hãy kích hoạt môi trường ảo được mô tả trong README mẫu, rồi chạy:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Sau khi kích hoạt môi trường, các lệnh tương tự cũng hoạt động trên macOS và Linux.
   Kết quả mong đợi là `1 passed`. Bài kiểm thử khởi chạy máy tính bằng `-u` tùy chọn
   để xuất không đệm. Bài kiểm thử kiểm tra máy tính qua stdio, chứ không kiểm tra kết nối
   tới ứng dụng. Hãy xử lý mọi lỗi phụ thuộc hoặc lỗi kiểm thử trước khi tiếp tục.
2. Trong **Tùy chỉnh** > **MCP**, , hãy thêm một máy chủ tùy chỉnh với các cài đặt sau.
   Tên trường chính xác tùy thuộc vào phiên bản ứng dụng; ảnh chụp màn hình cũ bên dưới
   gọi phương thức truyền tải là stdio **Cục bộ**.

   | Cài đặt | Giá trị |
   | --- | --- |
   | Tên | `Calculator` |
   | Phương thức truyền tải | stdio (Cục bộ), không phải HTTP hay SSE cũ |
   | Lệnh | Đường dẫn tuyệt đối đến tệp thực thi Python của môi trường ảo của bạn |
   | Đối số | `-u`, sau đó là đường dẫn tuyệt đối đến `mcp_calculator_server.py`, dưới dạng hai đối số |
   | Biến môi trường | Mẫu này không yêu cầu biến nào |

   Ví dụ, trên Windows, lệnh có thể là
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   và đối số tập lệnh có thể là
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Thay cả hai bằng đường dẫn thực tế của bạn. Nếu đường dẫn có dấu cách, hãy giữ
   tệp thực thi riêng biệt với các đối số của nó. Nhập `-u` trước đường dẫn tập lệnh,
   và giữ nguyên đường dẫn tập lệnh dưới dạng một đối số theo quy tắc nhập đối số
   của biểu mẫu. Cấu hình này thiết lập quy trình máy chủ của ứng dụng riêng biệt với bài kiểm thử.

   ![Ảnh chụp màn hình biểu mẫu máy chủ tùy chỉnh cũ, hiển thị phương thức truyền tải Cục bộ, lệnh, đối số và biến môi trường.](../../../../translated_images/vi/config-stdio.7f605ca4d41a23a1.webp)

   Các giá trị giữ chỗ của máy chủ hệ thống tệp trong ảnh chụp màn hình không dùng cho bài tập máy tính này.
   Ứng dụng chủ khởi chạy tiến trình stdio; đừng khởi chạy một
   trình nghe HTTP riêng hoặc nhập URL. Ngoài Windows, hãy chọn tệp thực thi Python của môi trường ảo
   dành cho hệ điều hành đó.

3. Lưu cấu hình và kiểm tra trạng thái máy chủ cũng như các công cụ được cung cấp.
4. Trong cuộc trò chuyện có máy chủ này, hãy gửi:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Xác nhận rằng `add` lệnh gọi đã thực sự chạy với các đối số đó và
   trả về `8`Tùy ý, hãy lặp lại với `divide`, bằng cách dùng `a=10` và `b=0`, để
   kiểm tra lỗi của công cụ thay vì diễn giải lỗi đó thành một kết quả hợp lệ.

Với stdio, stdout truyền tải các thông điệp MCP. Thông tin chẩn đoán của máy chủ nên được ghi ra stderr
thay vào đó. Một tiến trình đang chờ đầu vào MCP trong terminal không chứng minh được là đã xảy ra lỗi hay
thành công; hãy dùng một MCP client để kiểm tra việc khám phá, liệt kê và gọi thực thi.

Kết nối giữa ứng dụng và máy tính cùng cách hiển thị lỗi chưa được
kiểm thử ở đây. Bài kiểm thử độc lập không xác định được phiên bản nào mà ứng dụng
đã cài đặt của bạn sẽ sử dụng.

## Bước 4: Cấu hình xác thực và biến môi trường

Đối với máy chủ HTTP yêu cầu xác thực, hãy làm theo hướng dẫn của nhà cung cấp
. Ưu tiên luồng đăng nhập OAuth được máy chủ hỗ trợ khi nhà cung cấp
yêu cầu OAuth, một giao thức cấp quyền truy cập giới hạn vào một dịch vụ. Một OAuth
client ID xác định một client; nó không phải là access
token và chỉ nhập nó thì không hoàn tất quá trình cấp quyền.

Nếu nhà cung cấp yêu cầu rõ ràng tiêu đề API-key, chỉ nhập tiêu đề đó vào
cấu hình máy chủ được chỉ định và xác nhận cách máy chủ lưu trữ thông tin đó. Đừng dán
token vào lời nhắc, ảnh chụp màn hình, mã nguồn hoặc cấu hình dùng chung. Hãy dùng
HTTPS cho các điểm cuối từ xa; giữ mọi trình nghe HTTP dùng cho phát triển chỉ liên kết với
địa chỉ loopback trên máy đang chạy ứng dụng khách.

![Ảnh chụp màn hình biểu mẫu máy chủ HTTP phiên bản cũ, hiển thị URL, header và trường ID ứng dụng khách OAuth tùy chọn.](../../../../translated_images/vi/config-http.b30537274d2c549a.webp)

Dạng cũ này minh họa các trường dành riêng cho phương thức truyền tải, chứ không phải khả năng hỗ trợ đã được xác minh
cho quy trình OAuth của mọi nhà cung cấp. Việc lưu trữ thông tin xác thực, đăng ký OAuth,
làm mới mã thông báo và các kết nối đã xác thực chưa được kiểm thử ở đây.

Với stdio, hãy cung cấp các biến môi trường cần thiết cho tiến trình con thay
vì đưa bí mật vào các đối số lệnh của nó. Đừng cho rằng các biến tùy ý từ shell tương tác sẽ được kế thừa.
Máy tính không yêu cầu bí mật nào.
Hãy xem xét quyền của máy chủ ngay cả khi không cần thông tin xác thực.

## Kiểm tra tính tương thích của giao thức riêng biệt

Bản [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
là nền tảng cơ sở, không phải là khẳng định bao quát về mọi host và dịch vụ bên ngoài.

- [Quản lý phiên bản](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  mỗi yêu cầu hiện đại đều mang siêu dữ liệu giao thức; không có `initialize`
  bắt tay. Máy chủ triển khai `server/discover`, mà máy khách có thể dùng để
  tìm hiểu các phiên bản và khả năng được hỗ trợ.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  các yêu cầu sử dụng POST, tiêu đề phiên bản và phương thức, cùng siêu dữ liệu yêu cầu tương ứng.
  `tools/call` cũng yêu cầu `Mcp-Name`. Các phiên giao thức và luồng SSE GET cũ
  đã bị loại bỏ. Phản hồi cho một yêu cầu vẫn có thể là luồng SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  một tiến trình con cục bộ giao tiếp qua stdin và stdout. Việc chọn stdio
  không tự nó đồng nghĩa với việc chọn giao thức hiện đại.

Tùy chọn truyền tải **SSE** kiểu cũ không giống với phản hồi SSE cho một
yêu cầu Streamable HTTP. Chỉ sử dụng tùy chọn này khi cố ý kết nối một dịch vụ cũ
với ứng dụng khách tương thích. Ghi nhận mọi kết nối legacy là legacy,
không phải là bằng chứng về khả năng tương thích hiện đại.

Bài kiểm tra độc lập của trình tính toán kiểm tra quá trình khám phá hiện đại và các lệnh gọi; nó không
chứng minh bản sửa đổi mà ứng dụng đã chọn. Với kết nối của riêng bạn, hãy ghi lại máy chủ
bản dựng, phiên bản máy chủ, phương thức truyền tải, bản sửa đổi giao thức được quan sát, đối số của công cụ,
và kết quả hoặc lỗi. Các phiên bản SDK và chỉ báo kết nối màu xanh không phải là
bằng chứng ở cấp đường truyền.

## Khắc phục sự cố

| Triệu chứng | Cần kiểm tra gì |
| --- | --- |
| Không thấy Microsoft Learn trong danh sách | Thêm dịch vụ này dưới dạng máy chủ HTTP tùy chỉnh bằng URL ở trên; kiểm tra chính sách của tổ chức và quyền truy cập mạng. |
| Máy tính không khởi động | Kiểm tra đường dẫn tuyệt đối đến Python và tập lệnh, phương thức truyền tải stdio đã chọn, và xem các phần phụ thuộc đã được cài đặt trong môi trường Python đó chưa. Chạy lại lệnh pytest. |
| Bài kiểm tra máy tính hết thời gian chờ trên `server/discover` | Kiểm tra phiên bản Python và SDK, rồi chạy lại bài kiểm tra. Bài kiểm tra khởi động máy chủ bằng `-u`; nếu vẫn không thành công, hãy ghi lại lỗi thay vì cho rằng kết nối hoạt động. |
| Kết nối máy tính của ứng dụng hết thời gian chờ | Kiểm tra xem `-u` có đứng trước đường dẫn tập lệnh trong các đối số máy chủ của ứng dụng hay không. Nếu kết nối vẫn không thành công, hãy kiểm tra trạng thái máy chủ và lỗi. |
| Công cụ không khả dụng trong cuộc trò chuyện | Kiểm tra trạng thái máy chủ và các công cụ đã bật trong **Đã cài đặt**, sau đó xem lại mọi lời nhắc cấp quyền hoặc lỗi. Xác nhận cuộc trò chuyện đang sử dụng môi trường có máy chủ khả dụng. |
| Phản hồi không có lệnh gọi công cụ | Yêu cầu rõ ràng sử dụng công cụ có tên đó và kiểm tra lời gọi. Đừng xem câu trả lời không có hỗ trợ từ công cụ là kết nối thành công. |
| Phép chia cho số không trả về lỗi | Đây là kết quả dự kiến: ví dụ này từ chối số chia bằng không. Hãy thử dùng số chia khác không để nhận kết quả thành công. |

Đừng tắt xác minh TLS hoặc chia sẻ thông tin xác thực để khắc phục lỗi.

## Tóm tắt

Bạn đã tìm hiểu cách cấu hình một máy chủ HTTP được lưu trữ và một máy chủ stdio cục bộ,
rồi phân biệt lời gọi công cụ thực sự với câu trả lời chưa được xác minh. Hãy coi
việc xác thực, quyền sử dụng công cụ và khả năng tương thích giao thức là các bước kiểm tra riêng biệt
khi kết nối các dịch vụ của riêng bạn.

Cuối cùng, hãy giải thích vì sao một kết quả thành công `add` không chứng minh rằng ứng dụng
đã sử dụng `2026-07-28`: một kết nối cũ tương thích cũng có thể cho ra kết quả tương tự.
Khi hoàn tất, hãy tắt hoặc xóa máy chủ máy tính trong **Tùy chỉnh** >
**Đã cài đặt** nếu bạn không còn cần đến nó.

Quay lại phần [tổng quan mô-đun](../README.md#finish-the-journey) để chọn một
dự án tiếp theo hoặc chia sẻ những gì bạn đã học.

## Tài nguyên bổ sung

- [Tùy chỉnh ứng dụng GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Tài liệu tham khảo về cấu hình kho lưu trữ ứng dụng](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Sử dụng `.github/github-app.yml` cho cài đặt kho lưu trữ ứng dụng; đừng cho rằng đây là
  lược đồ cấu hình máy chủ MCP.
- [Máy chủ MCP của Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Các kênh giao tiếp cộng đồng MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
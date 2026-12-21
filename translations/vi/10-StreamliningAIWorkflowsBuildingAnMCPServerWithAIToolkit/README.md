# Xây dựng quy trình MCP với Microsoft Foundry Toolkit

Bài học trước trong hành trình: [Mô-đun 07: Bài học từ giai đoạn áp dụng ban đầu](../07-LessonsfromEarlyAdoption/README.md).
Áp dụng các khái niệm MCP vào tác tử trình duyệt, máy chủ thời tiết và quy trình biên tập Git
Git được cấp quyền/và quy trình biên tập.
Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Đây là phần mở rộng **trình độ trung cấp** của lộ trình dành cho người mới. Trước tiên, hãy hoàn thành
các bài học trước về ứng dụng khách, máy chủ và công cụ MCP. Mỗi bài thực hành mất
**45–90 phút**, không tính thời gian cài đặt phần mềm, tải xuống và cung cấp tài nguyên đám mây. Các bài thực hành nối tiếp nhau; trang Inspector là tài liệu
tham khảo tùy chọn dùng trong Bài thực hành 2–4.
tham khảo tùy chọn dùng trong Bài thực hành 2–4.

Một **tác tử** là ứng dụng sử dụng mô hình và công cụ để thực hiện một
tác vụ. Thành phần **máy chủ chủ** chạy tác tử, một ứng dụng khách MCP **kết nối** nó với một
**máy chủ**, và máy chủ cung cấp các khả năng như công cụ. Công cụ thực hiện
một thao tác; tài nguyên cung cấp dữ liệu; lời nhắc cung cấp mẫu thông điệp có thể tái sử dụng
Mẫu. Một **triển khai** là phiên bản mô hình có tên của nhà cung cấp.
Ví dụ: tác tử Python trong bài thực hành trình duyệt là máy chủ chủ, `mcp.Client` là
ứng dụng khách, còn bộ điều hợp trình duyệt là máy chủ.
**stdio** kết nối ứng dụng khách và máy chủ cục bộ thông qua đầu vào và đầu ra tiêu chuẩn.
Streamable HTTP thay vào đó sử dụng các yêu cầu HTTP; `127.0.0.1` là địa chỉ loopback của
máy tính hiện tại, không phải địa chỉ mạng công cộng.

## Lộ trình học tập

| Bài thực hành | Bạn sẽ học được gì | Mẫu có thể chạy |
| --- | --- | --- |
| [1: Khám phá mô hình và tác tử](lab1/README.md) | So sánh các bản triển khai, thiết kế lời nhắc và xác định ranh giới máy chủ chủ/ứng dụng khách/máy chủ | Không có máy chủ MCP trong bài thực hành chỉ dùng giao diện này |
| [2: Kết nối tác tử trình duyệt](lab2/README.md) | Khám phá công cụ, tự động hóa Chromium và chuyển các lệnh gọi công cụ đến nhà cung cấp mô hình | [Bộ điều hợp trình duyệt và tác tử](lab2/code/README.md) |
| [3: Xây dựng máy chủ thời tiết](lab3/README.md) | Công bố công cụ, tài nguyên và lời nhắc có kiểu; gỡ lỗi stdio và HTTP | [Mẫu thời tiết](lab3/code/weather_mcp/README.md) |
| [4: Tự động hóa quy trình phát triển](lab4/README.md) | Cấp quyền sao chép GitHub và khởi chạy trình biên tập; kiểm thử mà không ghi dữ liệu ra bên ngoài | [Mẫu/trình biên tập Git](lab4/code/github_mcp_server/README.md) |

Video hội thảo [video hội thảo](https://youtu.be/r34Csn3rkeQ) và ảnh chụp màn hình gốc
có trước đợt chuyển đổi này. Hãy dùng mã và lệnh đã được kiểm tra trong kho thay vì
dựng lại các tệp mẫu Toolkit cũ.

## Phiên bản và điều kiện tiên quyết

Mốc cơ sở có thể tái tạo là CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, và Inspector tùy chọn **2.18.0** với Node.js **26.14.0 LTS**.
Các phiên bản cố định của nhà cung cấp mô hình và thư viện trình duyệt là những phiên bản đã được kiểm tra là có sẵn,
không có nghĩa là chúng là các gói mới nhất được phát hành.

Trước tiên, hãy cài Python và Git. Đối với các bài thực hành trực quan, hãy cài VS Code,
các phần mở rộng Python và Python Debugger, cùng
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot là tùy chọn. Không cần tài nguyên hay thông tin xác thực Azure cho
các quy trình trình duyệt/và thời tiết mặc định hoặc các bài kiểm thử tự động.

**Microsoft Foundry** là tên sản phẩm hiện tại. Nhãn giao diện Toolkit và
tính khả dụng của nhà cung cấp tùy thuộc vào phiên bản phần mở rộng và tài khoản. Tên triển khai mô hình
thuộc về tài nguyên của bạn; đừng thay bằng tên mô hình trong
ảnh chụp màn hình cũ. Tác tử tùy chọn sử dụng
[Azure OpenAI trong API v1 của Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
tại `/openai/v1/`, không phải điểm cuối GitHub Models đã ngừng hoạt động hay API xem trước đã cũ.

## Cài đặt và kiểm thử toàn bộ mô-đun

Chạy các lệnh PowerShell này từ thư mục hiện tại. Đường dẫn môi trường ảo ngắn
giúp tránh giới hạn độ dài đường dẫn tối đa cũ của Windows trong `pywin32` phần phụ thuộc.
Hãy dùng môi trường mới thay vì tái sử dụng trình thông dịch của dự án khác.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Kết quả mong đợi là có một số lượng kiểm thử khác không và không có lỗi. Lần chạy mặc định của tác tử khởi chạy
Chromium, mở một trang được đóng gói sẵn và in ra `resultType: "complete"` với
`structuredContent.title` được đặt thành `MCP browser lesson`. Tác tử không gọi mô hình.
Trên macOS/Linux, hãy dùng `python3`, một đường dẫn ngắn như `/tmp/mcp10-env`, và
của môi trường đó `bin/python`; các điều kiện tiên quyết hệ thống của Playwright trên Linux có thể yêu cầu
`python -m playwright install --with-deps chromium`.

Các tệp khóa đã lưu trữ ghi lại phiên bản và mã băm chính xác của các phần phụ thuộc. Thay vào đó, nếu muốn dùng pip, hãy
cài uv **0.13.10** rồi chạy:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Đây là các bài học chạy từ mã nguồn, không phải các bản phân phối Python đã cài đặt. Nếu
không truy cập được máy chủ lưu trữ gói, hãy dùng máy nhân bản được phê duyệt hoặc xử lý sự cố TLS;
đừng tắt xác minh chứng chỉ. Xem
[hướng dẫn thiết lập Inspector](inspector/README.md) để biết cách tùy chọn dựng từ mã nguồn.

### Thay đổi phần phụ thuộc

Hãy giữ `pyproject.toml`, `uv.lock`, và `requirements.lock` đồng bộ với nhau. Sau khi
cố ý thay đổi phần phụ thuộc, hãy dùng phiên bản uv được ghi nhận để tạo lại
cả hai tệp khóa từ thư mục này:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Khi cần, hãy cập nhật mốc phiên bản ở trên. Quy trình xác thực Sample
kiểm tra xem tệp kê khai có khớp với `uv.lock` và các yêu cầu có mã băm được kiểm tra có khớp với bản xuất đã đóng băng hay không. Sau đó, quy trình kiểm thử cả hai
cách cài đặt được ghi nhận trong các môi trường sạch riêng biệt, bao gồm các bài kiểm thử ứng dụng khách HTTP cục bộ
và máy chủ/cũng như
quy trình trang cục bộ mặc định của tác tử trình duyệt. Các bước kiểm tra này không
xác minh quyền truy cập mô hình trực tiếp tùy chọn, đăng nhập Azure hay thao tác ghi ra GitHub bên ngoài.

## Tìm hiểu kết nối

Trong các ví dụ này, quá trình khám phá cho phép ứng dụng khách tìm hiểu danh tính máy chủ,
các phiên bản được hỗ trợ và khả năng. Ứng dụng khách dùng
`Client(..., mode="2026-07-28")` sau đó là
`client.session.send_discover("2026-07-28")`, xác thực phản hồi có kiểu,
và áp dụng phản hồi đó. Cách này bỏ qua bộ nhớ đệm khám phá tổng hợp được điền ở
chế độ phiên bản tường minh. Cách này kiểm tra phiên bản được quảng bá và không bao giờ
chuyển về `initialize`. SDK 2.3.0 xử lý thông tin phiên bản theo từng yêu cầu, khả năng ứng dụng khách
và siêu dữ liệu danh tính, các tiêu đề HTTP `Mcp-Method`/`Mcp-Name` , danh tính máy chủ,
gợi ý bộ nhớ đệm và `resultType`. Mỗi yêu cầu HTTP đều độc lập; các
ví dụ không dùng `Mcp-Session-Id`, SSE có thể tiếp tục hoặc trạng thái kết nối ngầm định.

Các bài kiểm thử thực thi những tuyến SDK dành cho công cụ, tài nguyên và lời nhắc. Chúng sử dụng
dữ liệu thời tiết tổng hợp, một kho Git cục bộ tạm thời, một lệnh gọi trình biên tập được ghi nhận
và phản hồi nhà cung cấp được mô phỏng. Chúng không tạo kho lưu trữ GitHub,
mở trình biên tập, triển khai lên Azure hay phát sinh chi phí mô hình.

## Kết nối và triển khai an toàn

Ưu tiên stdio cho các công cụ trên máy tính. HTTP chỉ liên kết với `127.0.0.1`; danh sách cho phép Host/và Origin
được bật. Tác tử lưu trữ trên đám mây không thể truy cập địa chỉ loopback cục bộ của bạn.
Các máy chủ HTTP trong bài thực hành không có xác thực và không phải dịch vụ sản xuất.
Đừng đưa chúng ra ngoài qua đường hầm công cộng hoặc đổi địa chỉ liên kết
thành `0.0.0.0` để tìm lối tắt.

Đối với môi trường sản xuất, hãy triển khai TLS, cơ chế cấp quyền MCP bằng mã thông báo ràng buộc đối tượng,
quyền dùng công cụ theo từng người dùng, danh sách cho phép nguồn tường minh, hạn mức, thời gian chờ
và các tiến trình làm việc được cô lập. Đừng chuyển tiếp thông tin xác thực của nhà cung cấp đến máy chủ MCP hoặc
coi văn bản trang do máy chủ cung cấp/là thẩm quyền để thực hiện thay đổi. Hãy xem
[các phương pháp bảo mật MCP tốt nhất](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
trước khi triển khai.

## Khắc phục sự cố

- Nếu `python --version` không phải 3.13.17, hãy cài phiên bản đó và tạo lại
  môi trường trước khi cài tệp khóa.
- Nếu chưa cài Chromium, hãy chạy lại lệnh `playwright install chromium` lệnh
  bằng cùng một `$python` trình thông dịch được dùng để chạy tác tử.
- Nếu cổng 3001 đang được sử dụng, hãy dừng máy chủ kia trước khi khởi động máy chủ tiếp theo
  hoặc đặt `PORT` và cập nhật URL của ứng dụng khách.
- Nếu `server/discover` hết thời gian chờ, hãy kiểm tra phiên bản Python, môi trường và
  lỗi máy chủ. Chỉ khi quá trình khám phá hoàn tất thì lần chạy mới được xem là thành công.
- Bài kiểm thử dùng fixture không chứng minh rằng nhà cung cấp trực tiếp, thao tác sao chép GitHub
  hay máy chủ máy tính để bàn hoạt động. Hãy làm riêng các bước trực tiếp tùy chọn của từng bài thực hành.

## Các bước tiếp theo

Bắt đầu với [Bài thực hành 1](lab1/README.md). Sau Bài thực hành 4, hãy tiếp tục với
[Mô-đun 11: Bài thực hành thực tế về máy chủ MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
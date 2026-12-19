# C# máy tính qua HTTP

Bài học này áp dụng cho [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) với C chính thức# SDK 2.4.1.

Sử dụng [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) và một bản sao đầy đủ của kho lưu trữ. SDK là một tập hợp các công cụ và
thư viện để xây dựng phần mềm. Bài kiểm thử tự động dùng chung một trình trợ giúp với
Module 03, vì vậy chỉ sao chép thư mục này là chưa đủ.

Đây là một lựa chọn trong [bài học triển khai thực tế](../../README.md),
ước tính mất 60–120 phút, không bao gồm thời gian thiết lập và tải xuống. Trước tiên, hãy hoàn thành
[máy chủ đầu tiên](../../../03-GettingStarted/01-first-server/README.md) bài học
và tìm hiểu cách chạy một dự án .NET.
Bạn sẽ chạy ứng dụng máy tính qua HTTP, gọi các công cụ của ứng dụng và xác định
các cơ chế kiểm soát bổ sung cần thiết để truy cập từ xa.

Không giống như một máy chủ được khởi chạy qua đầu vào tiêu chuẩn/đầu ra (`stdio`), ví dụ này
lắng nghe cục bộ qua HTTP. Một phương thức truyền tải qua mạng tự nó không khiến máy chủ trở nên
an toàn để công khai từ xa.

Dự án `src/Calculator` tái sử dụng các công cụ số học của mẫu trước đó
và bổ sung `next_five_prime_numbers`. Nó sử dụng `ModelContextProtocol.AspNetCore`
để xử lý các yêu cầu HTTP. Hàm trợ giúp kiểm tra số nguyên tố của nó là hàm riêng tư thay vì
được cung cấp dưới dạng công cụ.
Các giá trị lớn hơn sẽ trả về lỗi công cụ. Đầu vào âm bắt đầu tìm kiếm từ 2.
Mỗi yêu cầu kiểm tra tối đa 1.000 ứng viên và hỗ trợ hủy, vì vậy
các đầu vào cực lớn không thể khiến quá trình tìm kiếm kéo dài vô hạn.

Các [Aspire](https://aspire.dev/get-started/what-is-aspire/) dự án
điều phối máy chủ cục bộ và cung cấp bảng điều khiển. Không cần Aspire
để chạy trực tiếp ứng dụng máy tính.

Khám phá cho phép máy khách tìm hiểu những gì máy chủ hỗ trợ. SDK xử lý
việc khám phá và các yêu cầu độc lập: mỗi yêu cầu mang theo chi tiết giao thức và
HTTP bắt buộc `Mcp-Method`/`Mcp-Name` tiêu đề. Tiêu đề là thông tin
được đính kèm vào một yêu cầu HTTP. Giao thức hiện tại không thiết lập một
phiên ở cấp kết nối.

## Xây dựng và kiểm thử mà không cần Azure

Từ thư mục gốc của kho lưu trữ:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Các bài kiểm thử kiểm tra phép tính và sử dụng một ứng dụng khách SDK chính thức qua HTTP loopback,
vẫn nằm trên máy của bạn. Chúng phát hiện máy chủ, liệt kê và gọi từng
công cụ, đồng thời kiểm tra lỗi và tiêu đề HTTP. Chúng cũng kiểm tra các trường bộ nhớ đệm, vốn
mô tả liệu ứng dụng khách có thể sử dụng lại một kết quả hay không. Máy chủ không cung cấp
tài nguyên hoặc lời nhắc.

Bộ kiểm thử khởi chạy `Calculator` trực tiếp, sau đó khởi động Aspire AppHost và
lặp lại các bước kiểm tra thông qua địa chỉ HTTP được gán cho nó.

Nếu bạn đang sử dụng SDK di động, hãy đặt `DOTNET_HOST_PATH` trỏ đến tệp thực thi của SDK, `DOTNET_ROOT` thành thư mục cài đặt của SDK và thêm thư mục đó vào đầu giá trị của tiến trình hiện tại `PATH`. `dotnet`; `DOTNET_ROOT` một mình không chọn tệp thực thi SDK. Đừng thay đổi giá trị trên toàn hệ thống `PATH`.

Tóm tắt dự kiến:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Để chạy riêng máy tính mà không cần Aspire, hãy sử dụng lệnh này từ thư mục này:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Địa chỉ mặc định là `http://127.0.0.1:5058/mcp`. Máy chủ chỉ chấp nhận
tên Host và địa chỉ cục bộ đã cấu hình. Một `Origin` tiêu đề xác định
lược đồ, máy chủ và cổng của trang đã khởi tạo yêu cầu từ trình duyệt. Một yêu cầu
có thể không gửi `Origin`; nếu gửi, giá trị này phải khớp với lược đồ và
địa chỉ của yêu cầu. Đây là bản demo cục bộ không xác thực. Trước khi triển khai từ xa, hãy thêm
xác thực và
chính sách nguồn gốc phù hợp. Đặt `AllowedHosts` thành tên máy chủ triển khai của bạn
thay vì `*`.

Hãy để terminal mở trong khi kiểm thử và nhấn Ctrl+C để dừng máy chủ. Nếu
cổng đang bị chiếm, hãy dừng tiến trình khác hoặc cấu hình một cổng khác
trên loopback, sau đó dùng cùng cổng đó trong ứng dụng khách của bạn. Nếu quá trình dựng báo
lỗi SDK, hãy kiểm tra `dotnet --list-sdks` để tìm SDK bắt buộc.

## Khởi động máy chủ cục bộ

1. Trong terminal, điều hướng đến `04-PracticalImplementation/samples/csharp` thư mục.
1. Thực thi lệnh sau để khởi động máy chủ:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Hồ sơ `http` không cần chứng chỉ HTTPS. Để sử dụng hồ sơ mặc định `https` thay vào đó, trước tiên hãy tin cậy chứng chỉ phát triển .NET bằng `dotnet dev-certs https --trust`.

1. Mở bảng điều khiển Aspire bằng liên kết đăng nhập được in trong terminal.
   Trong danh sách **Tài nguyên** hãy ghi lại URL điểm cuối của `calc-mcp`.
   có thể khác với cổng của máy chủ độc lập.

   ![Ảnh chụp màn hình bảng điều khiển Aspire hiển thị ứng dụng máy tính đang chạy và điểm cuối của ứng dụng.](../../../../../translated_images/vi/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Kiểm tra Streamable HTTP với MCP Inspector

Sử dụng [Node.js 26.14.0](https://nodejs.org/) và
[CLI Inspector được biên dịch từ mã nguồn](../../README.md#inspector-cli-setup). Khi
máy tính độc lập đang chạy, hãy mở một cửa sổ PowerShell thứ hai, đặt
`INSPECTOR_CLI` như mô tả trong phần thiết lập đó, rồi chạy:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Danh sách có năm công cụ; lệnh gọi chính trả về `[11,13,17,19,23]`.
Sử dụng điểm cuối bảng điều khiển thực tế và thêm `/mcp` nếu đang kiểm thử Aspire
thay vào đó. Nếu kết nối không thành công, hãy xác nhận rằng máy chủ đang chạy và
cổng khớp.

## Kiểm thử bằng GitHub Copilot Chat trong VS Code

Khi máy chủ độc lập đang chạy, hãy chọn Copilot harness trong VS Code.
Chạy **Chat: Open Customizations**, chọn **MCP Servers**, rồi **Add Server**.
Chọn máy chủ HTTP và nhập `http://127.0.0.1:5058/mcp`. Chọn
workspace-root `.mcp.json` làm đích đến khi được hỏi, hoặc **Global** >
**Copilot Global** cho cấu hình cá nhân của bạn.

Ngoài ra, hãy thêm mục này vào `mcpServers` đối tượng trong thư mục gốc của không gian làm việc
`.mcp.json` hoặc cấu hình Copilot dành cho người dùng của bạn. Giữ nguyên mọi mục hiện có;
xem [tài liệu tham khảo về cấu hình](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết vị trí tệp và cách thiết lập:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Phiên bản cũ hơn `.vscode/mcp.json` sử dụng định dạng do trình chỉnh sửa quản lý `servers` cho
Khả năng tương thích cục bộ; các định nghĩa đủ điều kiện có thể được chuyển tiếp đến Copilot, nhưng
bộ chạy Copilot không đọc trực tiếp tệp đó.

Trong cuộc trò chuyện, hãy yêu cầu “3 số nguyên tố sau 6780” và phê duyệt lệnh gọi công cụ nếu
được nhắc. Kiểm tra các giá trị được trả về: công cụ trả về năm số nguyên tố, vì vậy
trợ lý phải chọn ba số đầu tiên. Nếu không có công cụ, hãy xác nhận
máy chủ đang chạy và kiểm tra trạng thái của máy chủ trong **Máy chủ MCP**.
Chỉ thêm cấu hình thôi chưa xác nhận được rằng lệnh gọi công cụ hoạt động.
Bạn cũng có thể yêu cầu bảy số nguyên tố sau 111, hoặc hỏi cách chia đều 24 viên kẹo
cho ba đứa trẻ, rồi kiểm tra xem trợ lý sử dụng những công cụ nào.

## Cân nhắc triển khai Azure

Các bài kiểm thử cục bộ không triển khai lên Azure hoặc thực hiện các lệnh gọi đám mây trực tiếp. Việc triển khai
có thể phát sinh phí. Hãy cấu hình xác thực trước khi công khai bản demo này
để mọi người có thể truy cập, và xác minh riêng hành vi trên đám mây.

Mã đi kèm `azure.yaml` mô tả một bản triển khai Azure Container Apps, nhưng
mẫu cục bộ không cung cấp tính năng xác thực hoặc ủy quyền từ xa.
Đừng xuất bản nguyên trạng hoặc dùng URL triển khai mẫu làm URL của riêng bạn. Hãy làm theo
đúng [danh sách kiểm tra triển khai từ xa](../../README.md#secure-a-remote-deployment),
cấu hình và xác minh các biện pháp kiểm soát truy cập, đồng thời sắp xếp việc dọn dẹp tài nguyên trước khi
cấp phát.

## Tiếp theo là gì?

**Kiểm tra:** Địa chỉ HTTP có cấp quyền cho bên gọi sử dụng các công cụ này không? Không.
HTTP truyền tải các yêu cầu; một máy chủ có thể truy cập từ xa cũng cần phải
xác thực bên gọi và cấp quyền cho các thao tác của họ.

Máy chủ HTTP cung cấp các công cụ số học cục bộ; chỉ HTTP không bảo mật
chúng cho người dùng từ xa. Quay lại [bài tập của bài học](../../README.md#exercise)
hoặc tiếp tục đến [các phương pháp hay nhất](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
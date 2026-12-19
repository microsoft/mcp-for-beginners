# Kiểm tra các máy chủ workshop

Bài học này hướng đến [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector là ứng dụng khách tùy chọn để liệt kê và gọi
các khả năng của máy chủ. Sử dụng công cụ này với [Bài thực hành 2–4](../README.md#learning-path) sau khi
cài đặt môi trường Python của mô-đun. Bạn cần Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, và quyền truy cập vào kho mã nguồn cùng npm.
Giữ Inspector tách biệt khỏi các phần phụ thuộc thời gian chạy của máy chủ Python.
Quy trình này sử dụng mã nguồn chính thức tại bản sửa đổi bất biến
`20660ba5501e9a2637f46301782fdb4c595cad7e`, được gắn thẻ `2.18.0`.

Bản dựng từ mã nguồn này tránh phụ thuộc vào tính khả dụng trên registry của gói Inspector tương ứng. Nếu quá trình xem xét hoặc cài đặt phần phụ thuộc thất bại, hãy xử lý
vấn đề đó trước khi tiếp tục, thay vì dùng một phiên bản Inspector cũ hơn.
Trước khi tiếp tục, hãy xử lý vấn đề đó thay vì thay thế bằng Inspector cũ hơn.

## Bản dựng CLI chính thức

Chạy từ thư mục Module 10 trong PowerShell. Nếu đường dẫn đến bản checkout trên Windows của bạn
gần chạm giới hạn độ dài đường dẫn tối đa, hãy dùng đường dẫn checkout ngắn hơn:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Dự kiến `2.18.0`. Bản sửa đổi mã nguồn vẫn được cố định. Các bản ghi đè phần phụ thuộc cục bộ được chỉ định rõ ràng giữ nguyên mã nguồn cross-spawn chính thức bất biến của workshop
được ghim ở phiên bản 7.1.1 và ghim shell-quote, đồng thời cập nhật minimatch. Bản cập nhật lockfile có phạm vi hẹp
ghi lại tính toàn vẹn của tạo tác trước khi
; giữ lại `npm ci`lockfile cục bộ được tạo ra. Quá trình cài đặt tắt các tập lệnh vòng đời; bản dựng là
một bước rõ ràng đã được xem xét. Đừng chạy
hoặc nới lỏng các bước kiểm tra tính toàn vẹn `npm audit fix` để hoàn tất cài đặt. Nếu quá trình kiểm tra bảo mật thất bại hoặc không khả dụng, cần xem xét lại; không được tuyên bố kết quả là sạch. Hãy dùng registry npm được phê duyệt nếu không thể truy cập
registry chính thức.
không thể truy cập.
được.

## Chạy thử cả ba bài thực hành qua stdio

Đặt `$python` thành [môi trường xác thực của mô-đun](../README.md#install-and-test-the-complete-module).
Chạy từ Module 10, không phải từ thư mục `inspector` tài liệu này:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Kỷ nguyên hiện đại dùng `server/discover`chứ không phải `initialize`. Hãy chờ kết quả trên trình duyệt
bao gồm `MCP browser lesson`, và kết quả thời tiết xác định đây là
thời tiết tổng hợp cho Seattle. Inspector chuẩn hóa kết quả CLI và có thể lược bỏ phần
`resultType: "complete"`; các bài kiểm thử real-SDK xác minh trường thô đó. Ví dụ
Git/trình soạn thảo
cố ý chỉ liệt kê các công cụ mà không cấp quyền thực hiện tác động phụ. Các bài kiểm thử
[cô lập](../lab4/code/github_mcp_server/README.md#debug-and-test)
thực sự sao chép một fixture tạm thời và ghi lại quá trình khởi chạy trình soạn thảo.

## Chạy thử Streamable HTTP

Khởi động từng máy chủ một bằng lệnh được ghi trong tài liệu. Trong một `http` cửa sổ terminal khác, quay lại Module 10 và đặt
và `$inspector` một lần nữa, sau đó `$modern` chạy:
lặp lại với các máy chủ browser, weather và

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Git editor. Dừng từng bộ lắng nghe/trước khi dùng lại cổng của nó. Kiểm tra các tiêu đề định tuyến và siêu dữ liệu trong
các bài kiểm thử HTTP real-SDK
[; chỉ riêng phản hồi HTTP 200](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)không chứng minh được sự tuân thủ giao thức.
không chứng minh được sự tuân thủ giao thức.

## Giao diện web tùy chọn và gỡ lỗi trực quan

Bản dựng chỉ có CLI ở trên không bao gồm giao diện web hoặc trình khởi chạy. Để dựng các phần đó
từ cùng một mã nguồn đã xác minh, hãy cài đặt các dự án con của chúng và chạy các tập lệnh dựng
của dự án upstream:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Mở URL cục bộ đầy đủ do Inspector in ra, bao gồm mọi mã thông báo. Giữ riêng tư
mã thông báo và proxy, kết nối với endpoint loopback
liệt kê các khả năng và gọi công cụ fixture. Đừng tắt
xác thực Inspector hoặc công khai proxy.

Các bản ghi đè cho web tách biệt với các bản ghi đè ở thư mục gốc vì npm coi
thư mục đó là một dự án riêng. Nếu giao diện tùy chọn không khả dụng,
hãy dùng các lệnh CLI ở trên. Dừng trình khởi chạy và máy chủ khi hoàn tất.

## Khắc phục sự cố

- Nếu bản sửa đổi mã nguồn khác với dự kiến, hãy dừng lại và kiểm tra thẻ cùng nguồn mạng.
- Nếu quá trình cài đặt hoặc kiểm tra bảo mật thất bại, hãy xem xét phần phụ thuộc hoặc lỗi registry được báo cáo
  ; đừng bỏ qua các bước kiểm tra.
- Nếu máy khách không thể kết nối qua HTTP, hãy xác minh máy chủ đang chạy tại
  URL được hiển thị và không có tiến trình nào khác đang chiếm cổng.

Quay lại [Bài thực hành 2](../lab2/README.md), [Bài thực hành 3](../lab3/README.md)hoặc
[Bài thực hành 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
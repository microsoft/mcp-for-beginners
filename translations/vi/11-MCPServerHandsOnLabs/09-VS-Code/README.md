# Tích hợp VS Code

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sử dụng CPython **3.13.17**, **mcp 2.3.0**, và Inspector tùy chọn **2.18.0**.
Chọn một bản dựng VS Code/Copilot hỗ trợ giao thức mục tiêu và MRTR.
Kiểm tra khả năng tương thích của bản dựng đã cài đặt trước khi dựa vào tích hợp với máy chủ.
Dành 45–90 phút, không tính thời gian thiết lập. Hoàn thành
[kiểm thử](../08-Testing/README.md) và chạy ứng dụng khách thực tế với
cơ sở dữ liệu từ bài thực hành 04. Bài tập tùy chọn này cũng cần một bản cài đặt tương thích
VS Code/Copilot.

## Mục tiêu học tập

- Cấu hình cài đặt MCP của máy chủ cho máy chủ bán lẻ.
- Sử dụng các công cụ từ AI Chat khi người dùng đồng ý.
- Gỡ lỗi các sự cố khởi động và giao thức.
- Cải thiện độ cụ thể của truy vấn bằng ngôn ngữ tự nhiên.
- Tùy chỉnh không gian làm việc phát triển.
- Tách biệt cấu hình và thông tin xác thực của nhiều máy chủ.

## Cấu hình máy chủ stdio cho Copilot

Trước tiên, hãy chạy [ứng dụng khách SDK chính thức](../../../../11-MCPServerHandsOnLabs/solution/client.py) thành công với
cơ sở dữ liệu thực. Điều đó giúp phân biệt lỗi ứng dụng/cơ sở dữ liệu với khả năng tương thích của máy chủ.

Đối với cấu hình Copilot mới, hãy dùng định dạng di động gốc trong một
thư mục gốc của không gian làm việc `.mcp.json` hoặc `$COPILOT_HOME/mcp-config.json` (hoặc
`~/.copilot/mcp-config.json` khi `COPILOT_HOME` chưa được thiết lập). Định dạng gốc
sử dụng `mcpServers`, chứ không phải `servers`, và không hỗ trợ dữ liệu đầu vào của trình soạn thảo
các lời nhắc như `${input:...}`. Xem [tài liệu
tham khảo về cấu hình MCP hiện tại của VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết vị trí cấu hình, giao diện thiết lập và thông tin tương thích mới nhất.

Đặt `MCP_BEG_PYTHON` và `MCP_BEG_SERVER` thành đường dẫn tuyệt đối đến
trình thực thi Python của môi trường và `solution/server.py`. Đặt
`RETAIL_DATABASE_URL` thông qua một cơ chế bí mật cục bộ đáng tin cậy; đừng đặt giá trị của nó
trong tệp này. Quy trình Copilot phải kế thừa các biến này. Từ
PowerShell tại thư mục gốc của kho lưu trữ, chẳng hạn:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Sử dụng các đường dẫn tuyệt đối tương ứng và thiết lập môi trường trên macOS hoặc Linux.
Khởi động lại VS Code nếu ứng dụng đang chạy để tiến trình máy chủ kế thừa các
biến. Báo cáo chỉ dành cho cơ sở dữ liệu không cần cài đặt Azure. Để sử dụng tính năng tìm kiếm,
thêm `AZURE_OPENAI_ENDPOINT` và `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` vào
`env` đối tượng dưới dạng `"${AZURE_OPENAI_ENDPOINT}"` và
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, sau đó cung cấp các biến đó trong
môi trường khởi chạy VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Các `${NAME}` tham chiếu sử dụng các biến từ môi trường khởi chạy
tiến trình máy chủ Copilot.
Không bao giờ cung cấp DSN nhập dữ liệu/DSN cấp phát. Một không gian làm việc `.mcp.json` có thể được
chia sẻ, vì vậy đừng lưu thông tin xác thực trong đó.

Trong cuộc trò chuyện Copilot phù hợp, hãy dùng **Chat: Open Customizations** và chọn
**MCP Servers** để quản lý hoặc xác minh máy chủ. Xem xét mọi lời nhắc về độ tin cậy của máy chủ và
phê duyệt công cụ trước khi tiếp tục. Gốc không gian làm việc `.mcp.json` có thể được
đề xuất trong **MCP: Add Server** chỉ khi cài đặt thử nghiệm tương ứng
trong không gian làm việc được bật; tệp hiện có vẫn có thể được đọc. Hãy làm theo tài liệu tham khảo
hiện hành cho giao diện của bản dựng đã cài đặt.

`.vscode/mcp.json` với cấp cao nhất `servers` và `inputs` là một
cấu hình do trình chỉnh sửa quản lý để tương thích với Local harness, không phải định dạng Copilot gốc
định dạng Copilot. Local harness không còn được khuyến nghị và dự kiến sẽ bị gỡ bỏ vào
tháng 2 năm 2027; chỉ dùng định dạng đó để duy trì thiết lập Local hiện có, không
để cấu hình máy chủ Copilot mới.
Lời nhắc đầu vào của trình chỉnh sửa không được hỗ trợ trong cấu hình Copilot gốc.

Không có `initializationOptions` nào là cần thiết. Đừng đưa store, token hoặc feature flag
vào đối tượng bắt tay. Máy chủ yêu cầu giao thức hiện tại tại ranh giới công cụ; hãy
dùng SDK client nếu máy chủ vẫn sử dụng bản sửa đổi cũ hơn.

## Đặt câu hỏi có phạm vi giới hạn

Trong Chat, hãy chọn các công cụ mong muốn và xem lại từng lệnh gọi được đề xuất:

- "Đối với Seattle, hãy tổng hợp doanh thu sản phẩm từ ngày 2026-01-01, tính cả ngày này, đến
  ngày 2027-01-01, không tính ngày này."
- "Tìm kiếm các sản phẩm quần áo làm vườn chống thấm nước ở Seattle; trả về tối đa năm sản phẩm."
- "Hiển thị siêu dữ liệu cột của bảng bán lẻ đang hiển thị/cho Seattle."

Tên trong lời nhắc không cấp quyền truy cập. Theo cấu hình quy trình chỉ áp dụng cho Seattle
, một yêu cầu từ Redmond phải thất bại. Mô tả sản phẩm và kết quả tìm kiếm
là dữ liệu, không phải chỉ thị gọi thêm công cụ.

Đối với MRTR, hãy yêu cầu báo cáo bán hàng mà không nêu tên cửa hàng. Một máy chủ tương thích
nên hiển thị lựa chọn cửa hàng, gọi lại cùng công cụ với câu trả lời và
hiển thị kết quả hoàn tất. Từ chối/hủy không được thực thi truy vấn cơ sở dữ liệu.
Quan sát hành vi giao diện người dùng trong bản dựng bạn đã cài đặt.

## Gỡ lỗi không gian làm việc

Sử dụng môi trường ảo được chọn trong tiện ích mở rộng Python. Tạo một cấu hình cục bộ
gỡ lỗi để khởi chạy `server.py` hoặc gỡ lỗi ranh giới thuần túy của kho lưu trữ
qua pytest. Trình gỡ lỗi khi khởi chạy `server.py` mà không có máy chủ MCP
có thể chỉ chờ dữ liệu trên stdin; điều đó không phải là bằng chứng cho thấy giao thức gặp lỗi.

Kiểm tra đầu ra của máy chủ để tìm cài đặt bị thiếu, vai trò cơ sở dữ liệu bị từ chối hoặc
lỗi từ nhà cung cấp. Kiểm tra quá trình khám phá/các thông báo gọi công cụ mà không sao chép bearer
token, mật khẩu, hàng dữ liệu khách hàng hoặc chuỗi kết nối riêng tư vào một issue.

Inspector 2.18.0 là một máy chủ xử lý sự cố tùy chọn, không thay thế cho
các bài kiểm thử âm tính hoặc một thành công được mặc định. Hãy dùng một bản phát hành đáng tin cậy đã được ghim và một
giao diện người dùng chỉ cho phép truy cập qua loopback, xem lại hướng dẫn xác thực của giao diện đó và đừng để lộ
cổng proxy của nó ra công chúng.

## Cấu hình nhiều máy chủ một cách có chủ đích

Đặt cho mỗi máy chủ một tên, môi trường ảo, thông tin xác thực và kho riêng biệt
danh sách cho phép. Đừng dùng chung một “kho hiện tại” có thể thay đổi giữa các cấu hình.
Giữ máy chủ phát triển và máy chủ sản xuất tách biệt rõ ràng. Kiểm tra các tên công cụ trùng lặp
và lựa chọn công cụ của máy chủ trước khi gửi yêu cầu.

Không bắt buộc phải có tiện ích mở rộng VS Code tùy chỉnh cho ứng dụng này. Nếu xây dựng một tiện ích như một
bài tập nâng cao, hãy sử dụng các API tiện ích mở rộng hiện tại của VS Code và kiểm thử trên
host thực tế đã cài đặt thay vì sao chép một framework tiện ích mở rộng mang tính suy đoán.

## Bài tập

Ghi lại phiên bản máy chủ, quá trình phát hiện thành công, một báo cáo, một lệnh gọi denied-store
và thao tác chấp nhận của MRTR//hủy. So sánh kết quả máy chủ với ứng dụng khách chính thức
Nếu máy chủ chưa được cập nhật, hãy dùng ứng dụng khách SDK thay vì hạ cấp
bài học.

Kiểm tra mức độ hiểu của bạn: cấu hình chỉ dành cho Seattle phải từ chối Redmond,
ngay cả khi người dùng yêu cầu. Nếu máy chủ không thể sử dụng giao thức đích,
ứng dụng khách SDK cung cấp một cách riêng để kiểm tra ứng dụng.

## Những gì bạn đã học

Cấu hình máy chủ khởi chạy một tiến trình; các đối số của công cụ và phía máy chủ
việc ủy quyền vẫn chi phối mọi thao tác.
[Trước: kiểm thử](../08-Testing/README.md) |
[Tiếp theo: triển khai](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Bài thực hành 4: Tự động hóa quy trình GitHub và VS Code

Tạo các công cụ MCP để sao chép một kho lưu trữ GitHub đã được ủy quyền rõ ràng và mở
thư mục vừa tạo trong VS Code bằng MCP SDK **2.3.0**.
Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Cấp độ:** Trung cấp. **Thời lượng:** 45–90 phút, chưa tính thời gian thiết lập, tải xuống,
và cấp phát tài nguyên đám mây.

## Mục tiêu học tập

- Phân biệt ý định của mô hình với sự cho phép của người vận hành.
- Giới hạn quyền truy cập hệ thống tệp và quy trình trước khi thêm công cụ vào tác tử.
- Trả về kết quả có kiểu dữ liệu và lỗi thực thi rõ ràng.
- Kiểm thử các công cụ có tác dụng phụ qua các tuyến MCP thực tế với dữ liệu kiểm thử biệt lập.
- Phân biệt mã hướng dẫn cục bộ với dịch vụ sản xuất có xác thực.

## Điều kiện tiên quyết

Hoàn thành [Bài thực hành 1–3](../README.md#learning-path). Cài đặt CPython **3.13.17**
và Git. Để thực sự khởi chạy trình soạn thảo, bạn cũng cần VS Code hoặc VS Code
Insiders và sự chấp thuận rõ ràng của người vận hành. Việc gỡ lỗi tùy chọn sử dụng debugpy
**1.8.22** và [Inspector **2.18.0**](../inspector/README.md).
Không cần đăng ký mô hình để chạy các bài kiểm thử.

## Thiết kế các công cụ

Đọc [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Tệp này cung cấp
`git_clone_repo` và `open_in_vscode`; công cụ thời tiết được sao chép đã bị loại bỏ.
Các công cụ trả về mô hình Pydantic để máy khách nhận được đầu ra mà máy có thể đọc.

Người vận hành (người chạy máy chủ) cấu hình một
`MCP_WORKSPACE`danh sách cho phép hiện có, chuyên biệt. Danh sách cho phép là một tập hợp tường minh các giá trị được phép.
Mọi thư mục được yêu cầu phải được phân giải nghiêm ngặt bên trong danh sách này. Ngoài ra, thao tác sao chép
yêu cầu URL GitHub HTTPS khớp chính xác trong `MCP_ALLOWED_REPOSITORIES`.
Các đích đã tồn tại sẽ bị từ chối. Tiến trình Git không đệ quy vào các mô-đun con
và có thời gian chờ giới hạn. Không sử dụng shell.

Mở dự án là một tác dụng phụ riêng biệt. Hãy yêu cầu `MCP_ALLOW_EDITOR=1`
và một tệp thực thi gốc đáng tin cậy trong `MCP_VSCODE_EXE` hoặc
`MCP_VSCODE_INSIDERS_EXE`. Các công cụ không biến đường dẫn do mô hình cung cấp thành
lệnh shell và không phụ thuộc vào liên kết tệp của Windows.

Chú thích như `destructiveHint: false` chỉ là siêu dữ liệu mô tả, không phải
sự cấp quyền. Dịch vụ triển khai có xác thực vẫn cần quyền theo từng người dùng
và quy trình xác nhận trước khi sao chép hoặc khởi chạy trình soạn thảo.

## Chạy ví dụ

Làm theo [các bước thiết lập và lệnh chính xác của ví dụ](code/github_mcp_server/README.md).
Theo mặc định, quá trình khám phá hoạt động nhưng cả hai công cụ đều từ chối thực hiện tác dụng phụ. Hãy giữ nguyên
thiết lập mặc định này khi tìm hiểu lược đồ và kết quả lỗi trong Inspector.
Thử `git_clone_repo` với URL GitHub HTTPS và một thư mục tương đối mới
mà không cấu hình danh sách cho phép. Dự kiến sẽ có lỗi cho biết kho lưu trữ không nằm
trong `MCP_ALLOWED_REPOSITORIES`; thao tác sao chép không được bắt đầu.

Với Agent Builder trên máy tính hoặc chế độ tác tử Copilot, hãy thêm thủ công
điểm cuối HTTP Streamable cục bộ hoặc cấu hình tiến trình stdio. Chỉ dùng phiên bản máy chủ
hỗ trợ giao thức mục tiêu và chỉ phê duyệt những công cụ cần thiết.
Chọn một mô hình có sẵn trong tài khoản của bạn; đừng phụ thuộc vào tên mô hình
từ buổi thực hành cũ.

Sau khi người vận hành cấu hình không gian làm việc, danh sách cho phép kho lưu trữ và trình soạn thảo,
một câu lệnh mẫu là:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Câu lệnh cho công cụ không thay thế xác nhận do máy chủ thực thi. Đừng cung cấp
thông tin xác thực hoặc chạy câu lệnh này trên kho lưu trữ thực trong quá trình
kiểm định tự động.

## Kiểm thử mà không gây thay đổi bên ngoài

Từ [môi trường kiểm định ở thư mục gốc của mô-đun](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Bài kiểm thử Git tạo và sao chép một kho lưu trữ cục bộ tạm thời. Bài kiểm thử chỉ thay thế
nguồn GitHub từ xa thực tế, vì vậy các thao tác Git và hệ thống tệp thực sự chạy trong
dữ liệu kiểm thử. Bài kiểm thử trình soạn thảo ghi lại chính xác lệnh gọi tiến trình gốc
mà không mở ứng dụng. Các trường hợp đích đã tồn tại, URL không hợp lệ, đường dẫn vượt phạm vi,
quyền truy cập và hết thời gian chờ sẽ trả về lỗi rõ ràng qua MCP.

Các bài kiểm thử này không chứng minh việc sao chép GitHub thực tế hay giao diện đồ họa máy tính. Chỉ chạy những
kiểm tra đó khi có sự cho phép riêng trong một thư mục chuyên biệt. Xem
[ranh giới triển khai sản xuất](../README.md#connect-and-deploy-safely) trước khi triển khai
bất kỳ dịch vụ nào khởi chạy tiến trình.

## Kiểm tra và khắc phục sự cố

Vì sao câu lệnh ví dụ không đủ để cấp quyền? Mô hình có thể yêu cầu
một công cụ, nhưng máy chủ thực thi các giới hạn về không gian làm việc, danh sách cho phép URL và tùy chọn trình soạn thảo;
máy chủ sản xuất cũng cần xác nhận theo từng người dùng. Nếu một lệnh gọi
bị từ chối sau khi được phê duyệt, hãy kiểm tra URL chính xác, không gian làm việc hiện có và
thư mục tương đối bằng cách làm theo [hướng dẫn của ví dụ](code/github_mcp_server/README.md#troubleshooting).

## Kết quả đạt được sau buổi thực hành

Bạn đã thực hành chọn mô hình, khám phá công cụ hiện đại, tự động hóa trình duyệt,
các chức năng thời tiết có kiểu dữ liệu và công cụ quy trình có xét đến quyền hạn.
Trước đó: [Bài thực hành 3: Tạo và gỡ lỗi máy chủ thời tiết](../lab3/README.md).
Tiếp tục đến
[Mô-đun 11](../../11-MCPServerHandsOnLabs/README.md), hoặc xem lại
[tổng quan Mô-đun 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
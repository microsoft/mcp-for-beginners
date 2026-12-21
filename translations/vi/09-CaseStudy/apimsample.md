# Nghiên cứu tình huống: Đưa REST API vào API Management dưới dạng máy chủ MCP

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời lượng:** 20–40 phút, không tính thời gian thiết lập tài khoản và
cấp phát đám mây. Hãy hoàn thành [tài liệu tình huống](./docs-mcp/README.md)
và xem trước [bảo mật](../02-Security/README.md) . Bài thực hành miễn phí
bên dưới chỉ yêu cầu kịch bản ví dụ; phần hướng dẫn tùy chọn trên cổng thông tin
yêu cầu có gói đăng ký Azure, một phiên bản API Management, REST API đã nhập,
VS Code và quyền truy cập Copilot. Tài nguyên Azure có thể phát sinh phí.

Điểm cuối API là địa chỉ của một thao tác. Cổng nằm phía trước một
API và áp dụng các quy tắc đã cấu hình cho yêu cầu. Mã thông báo web JSON (JWT) có thể mang theo
các xác nhận quyền được dùng để ủy quyền; giới hạn tốc độ giới hạn số yêu cầu trong một khoảng thời gian.

## Mục tiêu học tập

- Giải thích cách một thao tác API trở thành công cụ MCP thông qua cổng.
- Chọn một thao tác chỉ đọc và xác định nhu cầu truy cập cũng như giới hạn tốc độ của thao tác đó.

Azure API Management đặt một cổng phía trước các API. Tùy theo cấu hình,
cổng có thể kiểm tra thông tin xác thực, giới hạn tốc độ yêu cầu và định tuyến
yêu cầu đến các điểm cuối phụ trợ. Dịch vụ này cũng cung cấp
[các tính năng cổng AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Vì sao kết hợp MCP với Azure API Management?

Công cụ MCP có thể sử dụng một thao tác API hiện có. API Management hiển thị các thao tác được chọn
thông qua máy chủ MCP, đồng thời áp dụng các chính sách cổng mà bạn cấu hình.

## Tổng quan

Tình huống này tìm hiểu cách hiển thị các thao tác API được chọn dưới dạng công cụ MCP.

Quy trình tùy chọn trên cổng thông tin làm theo
[hướng dẫn về API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Cần kiểm tra riêng khả năng hỗ trợ bản sửa đổi mục tiêu của triển khai.
Để xác minh khả năng hỗ trợ MCP 2026-07-28 cho điểm cuối Streamable HTTP,
hãy dùng ứng dụng khách SDK hiện đại tuân thủ nghiêm ngặt
để gửi `server/discover`, kiểm tra `supportedVersions`và chạy thử
`tools/list` cùng một thao tác chỉ đọc `tools/call`. Ứng dụng
[khách dùng trong tài liệu](./docs-mcp/solution/python/README.md) minh họa
ranh giới khám phá; triển khai APIM cũng cần thiết lập xác thực riêng.

## Tính năng chính

- Chọn những thao tác được hiển thị dưới dạng công cụ.
- Cấu hình các chính sách, chẳng hạn như giới hạn tốc độ, cho những thao tác đó.

## Thực hành mà không cần triển khai

Hãy tưởng tượng một API có `GET /orders/{id}` và `DELETE /orders/{id}`. Chọn thao tác
chỉ đọc `GET` làm công cụ đầu tiên. Ghi lại mã đơn hàng bắt buộc,
quyền cần thiết của người gọi và điều gì sẽ xảy ra khi không tìm thấy
đơn hàng. Giới hạn tốc độ giúp bảo vệ năng lực xử lý nhưng không cấp quyền truy cập; đừng
hiển thị thao tác xóa nếu không có nhu cầu nghiệp vụ và phê duyệt rõ ràng.

## Tùy chọn: Nhập API

Nếu phiên bản API Management của bạn chưa có API, hãy làm theo
[hướng dẫn Nhập và phát hành API phụ trợ](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Tùy chọn: Hiển thị API dưới dạng máy chủ MCP

Để hiển thị các điểm cuối API, hãy làm theo các bước sau:

1. Đi đến Cổng Azure tại địa chỉ sau <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Đi đến phiên bản API Management của bạn.

1. Trong menu bên trái, chọn APIs > MCP Servers > + Create new MCP Server.

1. Trong mục API, chọn REST API để hiển thị dưới dạng máy chủ MCP.

1. Chọn một hoặc nhiều Thao tác API để hiển thị dưới dạng công cụ. Bạn có thể chọn tất cả thao tác hoặc chỉ một số thao tác cụ thể.

    ![Chọn các phương thức cần hiển thị](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Chọn **Tạo**.

1. Đi đến tùy chọn menu **APIs** và **MCP Servers**, bạn sẽ thấy nội dung sau:

    ![Xem máy chủ MCP trong ngăn chính](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Máy chủ MCP đã được tạo và các thao tác API được hiển thị dưới dạng công cụ. Máy chủ MCP xuất hiện trong ngăn MCP Servers. Cột URL hiển thị điểm cuối của máy chủ MCP mà bạn có thể gọi để kiểm tra hoặc dùng trong ứng dụng khách.

## Tùy chọn: Cấu hình chính sách

Chính sách là các quy tắc XML được áp dụng cho yêu cầu. Ví dụ sau giới hạn số lần gọi
theo địa chỉ IP của ứng dụng khách. Giới hạn tốc độ không thay thế xác thực hoặc ủy quyền.

Sau đây là cách thiết lập chính sách giới hạn tốc độ cho máy chủ MCP:

1. Trong cổng thông tin, bên dưới APIs, chọn **MCP Servers**.

1. Chọn máy chủ MCP bạn đã tạo.

1. Trong menu bên trái, bên dưới MCP, chọn **Policies**.

1. Trong trình chỉnh sửa chính sách, thêm hoặc chỉnh sửa các chính sách bạn muốn áp dụng cho công cụ của máy chủ MCP. Chính sách được định nghĩa theo định dạng XML. Ví dụ: bạn có thể thêm chính sách giới hạn số lần gọi đến các công cụ của máy chủ MCP (trong ví dụ này là 5 lần gọi trong mỗi 30 giây cho từng địa chỉ IP của ứng dụng khách). Sau đây là XML dùng để giới hạn tốc độ:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Đây là hình ảnh trình chỉnh sửa chính sách:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Thử ngay

Hãy kiểm tra xem máy chủ MCP có hoạt động như mong đợi không.

> [!NOTE]
> Hiện Azure API Management cung cấp máy chủ này thông qua điểm cuối
> HTTP `/mcp` Streamable. Cơ chế truyền tải HTTP+SSE `/sse` cũ hơn đã bị khai tử và
> chỉ nên dùng với các ứng dụng khách cũ.

VS Code với GitHub Copilot là ứng dụng máy chủ; ứng dụng này tạo một ứng dụng khách MCP
cho mỗi máy chủ đã cấu hình. Để thiết lập gốc, hãy dùng **MCP: Add Server** và lưu
máy chủ vào **Copilot Global** hoặc, nếu có tùy chọn, vào gốc không gian làm việc `.mcp.json`.
Các vị trí gốc này sử dụng `mcpServers` lược đồ:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Không dùng `.vscode/mcp.json` cho thiết lập Copilot mới. Tệp do trình chỉnh sửa quản lý đó
sử dụng `servers` lược đồ cho Local harness đã bị khai tử. Xem
[hướng dẫn cấu hình MCP của VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
để biết các vị trí hiện tại và thông tin chi tiết về khả năng tương thích.

Nếu sản phẩm APIM của bạn yêu cầu khóa đăng ký, hãy cấu hình
**Ocp-Apim-Subscription-Key**. Cơ chế truy cập dành riêng cho APIM này không phải là
mã thông báo OAuth bearer. Cung cấp khóa mà không có `Bearer` tiền tố và không lưu khóa
trong tệp cấu hình dùng chung. Cấu hình gốc có thể tham chiếu đến một
biến môi trường:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Đặt `APIM_KEY` trong môi trường khả dụng cho máy chủ Copilot. Đối với
triển khai MCP được bảo vệ bằng OAuth, hãy làm theo
[hướng dẫn bảo mật MCP của APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
và [đặc tả ủy quyền MCP hiện hành](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
khóa đăng ký không thể thay thế cho việc ủy quyền người dùng.

Ảnh chụp màn hình APIM trong các liên kết minh họa thiết lập cũ do trình chỉnh sửa quản lý và có thể
không khớp với giao diện Copilot hiện tại. Các bước giao diện VS Code và điểm cuối từ xa chưa
được kiểm thử trong bài học này.

### Sử dụng chế độ Agent

Sau khi thêm máy chủ thông qua vị trí gốc của Copilot, hãy mở chế độ Agent
và kiểm tra xem các công cụ của máy chủ có được liệt kê hay không. Giao diện hiện tại có thể khác
với ảnh chụp màn hình được liên kết, vốn minh họa quy trình thiết lập cũ.

Bạn sẽ thấy biểu tượng Tools như sau, nơi liệt kê các công cụ được hiển thị từ máy chủ:

![Các công cụ từ máy chủ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Nhấp vào biểu tượng công cụ để xem danh sách công cụ như sau:

    ![Công cụ](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Nhập lời nhắc vào cuộc trò chuyện để gọi công cụ. Ví dụ: nếu bạn chọn công cụ lấy thông tin về đơn hàng, bạn có thể hỏi tác nhân về một đơn hàng. Đây là ví dụ về lời nhắc:

    ```text
    get information from order 2
    ```

    Lúc này, bạn sẽ thấy biểu tượng công cụ yêu cầu xác nhận trước khi gọi công cụ. Chọn tiếp tục chạy công cụ; bạn sẽ thấy kết quả như sau:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Kiểm tra và khắc phục sự cố

Với công cụ chỉ đọc thông tin đơn hàng, hãy chờ nhận được phản hồi về đơn hàng mà người gọi được
ủy quyền đọc hoặc một lỗi rõ ràng nếu đơn hàng không tồn tại. Phản hồi cụ thể
phụ thuộc vào hệ thống phụ trợ; mã đơn hàng trong ví dụ không đảm bảo tồn tại.
Nếu máy chủ không xuất hiện trong VS Code, hãy kiểm tra URL và cấu hình theo
[hướng dẫn cấu hình MCP của VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Nếu yêu cầu bị từ chối, hãy kiểm tra khóa đăng ký APIM và chính sách ủy quyền;
không bao giờ dán khóa vào tệp được quản lý bằng hệ thống kiểm soát phiên bản. Nếu khám phá không thành công, hãy xác minh
phiên bản giao thức được cổng đã triển khai hỗ trợ thay vì mặc định rằng điểm cuối
HTTP đang dùng là phiên bản hiện hành.

## Tóm tắt

Cổng hiển thị các thao tác API được chọn dưới dạng công cụ và áp dụng các chính sách
đã cấu hình. Việc chọn thao tác, ủy quyền và giới hạn tốc độ là những quyết định riêng biệt.
Khi không còn cần đến các tài nguyên được tạo cho bài thực hành này, hãy xóa chúng theo
chính sách dọn dẹp và lưu giữ của tổ chức bạn.


## Tài liệu tham khảo

Sau đây là một số tài liệu để tìm hiểu thêm:

- [Hướng dẫn về Azure API Management và MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Mẫu Python: Bảo mật máy chủ MCP từ xa bằng Azure API Management (thử nghiệm)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Bài thực hành về ủy quyền ứng dụng khách MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Dùng phần mở rộng Azure API Management cho VS Code để nhập và quản lý API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Đăng ký và khám phá máy chủ MCP từ xa trong Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Cổng AI](https://github.com/Azure-Samples/AI-Gateway) Kho lưu trữ tuyệt vời minh họa nhiều khả năng AI với Azure API Management
- [Các hội thảo thực hành về Cổng AI](https://azure-samples.github.io/AI-Gateway/)  Có các hội thảo sử dụng Cổng Azure, một cách tuyệt vời để bắt đầu đánh giá các khả năng AI.

## Tiếp theo là gì

- Tình huống tùy chọn trước đó: [Azure DevOps và YouTube](./UpdateADOItemsFromYT.md)
- Tình huống tùy chọn tiếp theo: [Đăng nội dung lên mạng xã hội](./publora-social-publishing.md)
- Quay lại: [Tổng quan về các nghiên cứu tình huống](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
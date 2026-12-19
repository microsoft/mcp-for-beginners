# Sử dụng máy chủ với Microsoft Foundry Toolkit cho Visual Studio Code

Bài học này sử dụng [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Cơ bản; tùy chọn. **Thời lượng dự kiến:** 45–90 phút, chưa tính
thời gian thiết lập. **Điều kiện tiên quyết:** [Máy chủ đầu tiên của bạn](../01-first-server/README.md).

**Lộ trình tùy chọn:** Từ [máy chủ đầu tiên của bạn](../01-first-server/README.md);
sau đó quay lại [lộ trình học tập](../README.md#your-learning-path).

Khi xây dựng tác tử AI, không chỉ là tạo ra những phản hồi thông minh; bạn còn cần giúp tác tử có khả năng thực hiện hành động. Đó là lúc Model Context Protocol (MCP) phát huy tác dụng. MCP giúp tác tử dễ dàng truy cập các công cụ và dịch vụ bên ngoài theo cách nhất quán. Hãy hình dung như bạn đang cắm tác tử vào một hộp công cụ mà nó có thể *thực sự* sử dụng.
Đây chỉ là phép so sánh, không phải sản phẩm Microsoft Foundry Toolbox; xem
[Toolkit, Toolbox và cầu nối](#toolkit-vs-toolbox-vs-bridge).

Giả sử bạn kết nối một tác tử với máy chủ MCP máy tính. Tác tử của bạn lập tức có thể thực hiện phép tính chỉ bằng cách nhận lời nhắc như “47 nhân 89 bằng bao nhiêu?”—không cần viết cứng logic hay xây dựng API tùy chỉnh.

## Tổng quan

Bài học này hướng dẫn cách kết nối máy chủ MCP máy tính với một tác tử bằng
[Microsoft Foundry Toolkit cho Visual Studio Code](https://aka.ms/AIToolkit),
để tác tử có thể thực hiện các phép tính thông qua ngôn ngữ tự nhiên.

Microsoft Foundry Toolkit đơn giản hóa việc phát triển và kiểm thử các ứng dụng AI tạo sinh
với các mô hình chạy cục bộ và được lưu trữ trên đám mây.

*Lưu ý*: Toolkit hiện hỗ trợ các mẫu MCP bằng Python và TypeScript.

## Toolkit, Toolbox và cầu nối

Ba tên gọi tương tự nhưng mang ý nghĩa khác nhau
([bảng thuật ngữ](../../00-Introduction/glossary.md#foundry-toolkit)).

| Tên | Nó là gì | Sử dụng khi | Tìm hiểu thêm |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Tiện ích mở rộng VS Code, được sử dụng trong bài học này | Bạn phát triển tác tử và máy chủ MCP trong trình soạn thảo | [Tổng quan về Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Điểm cuối MCP được quản lý trong dự án Foundry, dành cho nhiều công cụ: máy chủ MCP, OpenAPI, A2A, tìm kiếm web, v.v. | Nhiều tác tử cần chung một điểm cuối được quản trị; cần Azure (tài nguyên trả phí) | [Tổng quan về Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Cầu nối MCP** | Một mẫu hình trong khóa học: mã máy chủ của bạn cung cấp công cụ MCP cho tác tử Foundry dưới dạng công cụ hàm | Bạn muốn mã của mình phê duyệt và thực thi từng lệnh gọi | [Bài 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) và [gọi hàm](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit có thể tạo mã khởi đầu cho một toolbox. Công cụ Toolbox được đánh dấu
`require_approval=always` không chặn `tools/call`, vì vậy mã của tác tử phải
[hỏi người dùng trước](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Lưu ý về giao thức:** Khả năng tương thích của Toolbox với MCP 2026-07-28 chưa được
> kiểm thử; khóa học này không đưa ra tuyên bố nào về khả năng tương thích. Theo dõi vấn đề này tại
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mục tiêu học tập

Khi kết thúc bài học này, bạn sẽ có thể:

- Sử dụng máy chủ MCP với Microsoft Foundry Toolkit.
- Cấu hình tác tử để phát hiện và sử dụng các công cụ do máy chủ MCP cung cấp.
- Sử dụng các công cụ MCP thông qua ngôn ngữ tự nhiên.

## Cách tiếp cận

Sau đây là cách tiếp cận tổng quát:

- Tạo một tác tử và xác định lời nhắc hệ thống cho tác tử.
- Tạo máy chủ MCP có các công cụ máy tính.
- Kết nối Agent Builder với máy chủ MCP.
- Kiểm thử việc gọi công cụ của tác tử thông qua ngôn ngữ tự nhiên.

Tuyệt, giờ khi đã hiểu quy trình, hãy cấu hình một tác tử AI để tận dụng các công cụ bên ngoài thông qua MCP, qua đó nâng cao khả năng của tác tử!

## Điều kiện tiên quyết

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit cho Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 và một dự án Microsoft Foundry có triển khai mô hình.
  Các yêu cầu mô hình có thể phát sinh chi phí.

## Bài thực hành: Sử dụng máy chủ

Trong bài thực hành này, bạn sẽ xây dựng, chạy và cải tiến một tác tử AI với các công cụ từ
máy chủ MCP bên trong Visual Studio Code bằng Microsoft Foundry Toolkit.

### -0- Bước chuẩn bị, thêm triển khai Microsoft Foundry GPT-5.1

Tạo tài nguyên Microsoft Foundry, triển khai **GPT-5.1**, và thêm phần triển khai
vào **My Models**. Xem lại
[lịch ngừng cung cấp mô hình](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
khi chọn một triển khai.

1. Mở **Microsoft Foundry Toolkit** từ **Thanh hoạt động**.
1. Trong mục **Danh mục** chọn **Mô hình** để mở **Danh mục mô hình**. Chọn **Mô hình** sẽ mở **Danh mục mô hình** trong một tab trình soạn thảo mới.
1. Kết nối dự án Microsoft Foundry của bạn và chọn phần triển khai **GPT-5.1** .
1. Nhấp vào **+ Thêm** để thêm phần triển khai vào danh sách **My Models** .
1. Trong **Thanh hoạt động**, xác nhận rằng phần triển khai xuất hiện trong danh sách.

### -1- Tạo tác tử

Trình tạo **Agent (Prompt) Builder** cho phép bạn tạo và tùy chỉnh các tác tử AI của riêng mình. Trong phần này, bạn sẽ tạo một tác tử mới và gán một mô hình để xử lý cuộc hội thoại.

1. Mở **Microsoft Foundry Toolkit** từ **Thanh hoạt động**.
1. Trong mục **Công cụ** chọn **Agent (Prompt) Builder**. Chọn **Agent (Prompt) Builder** sẽ mở **Agent (Prompt) Builder** trong một tab trình soạn thảo mới.
1. Nhấp vào nút **+ New Agent** . Tiện ích mở rộng sẽ khởi chạy trình hướng dẫn thiết lập qua **Bảng lệnh**.
1. Nhập tên **Calculator Agent** rồi nhấn **Enter**.
1. Trong **Agent (Prompt) Builder**, hãy chọn phần triển khai Foundry **GPT-5.1** của bạn.

### -2- Tạo lời nhắc hệ thống cho tác tử

Sau khi tạo khung tác tử, đã đến lúc xác định tính cách và mục đích của tác tử. Trong phần này, bạn sẽ dùng tính năng **Generate system prompt** để mô tả hành vi dự kiến của tác tử—trong trường hợp này là tác tử máy tính—và yêu cầu mô hình viết lời nhắc hệ thống cho bạn.

1. Trong mục **Lời nhắc** nhấp vào nút **Generate system prompt** . Nút này mở trình tạo lời nhắc, sử dụng AI để tạo lời nhắc hệ thống cho tác tử.
1. Trong cửa sổ **Generate a prompt** nhập nội dung sau: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Nhấp vào nút **Generate** . Một thông báo sẽ xuất hiện ở góc dưới bên phải để xác nhận lời nhắc hệ thống đang được tạo. Khi tạo xong, lời nhắc sẽ xuất hiện trong trường **System prompt** của **Agent (Prompt) Builder**.
1. Xem lại **System prompt** và chỉnh sửa nếu cần.

### -3- Tạo máy chủ MCP

Giờ đây bạn đã xác định lời nhắc hệ thống cho tác tử—định hướng hành vi và phản hồi của tác tử—đã đến lúc trang bị cho tác tử các khả năng thiết thực. Trong phần này, bạn sẽ tạo một máy chủ MCP máy tính với các công cụ thực hiện phép cộng, trừ, nhân và chia. Máy chủ này sẽ giúp tác tử thực hiện các phép tính theo thời gian thực để đáp lại lời nhắc bằng ngôn ngữ tự nhiên.

![Ảnh chụp màn hình phần dưới của giao diện Calculator Agent trong Microsoft Foundry Toolkit cho Visual Studio Code.](../../../../translated_images/vi/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit có các mẫu để tạo máy chủ MCP. Chúng ta sẽ
dùng mẫu Python cho máy chủ MCP máy tính.

Trong bài thực hành cục bộ này, hãy chỉ liên kết máy chủ với loopback. Không gửi thông tin nhạy cảm
trong lời nhắc hoặc chia sẻ thông tin xác thực; nhà cung cấp mô hình sẽ nhận được các lời nhắc.

*Lưu ý*: Toolkit hiện hỗ trợ các mẫu MCP bằng Python và TypeScript.

1. Trong mục **Công cụ** của **Agent (Prompt) Builder**, nhấp vào nút **+ MCP Server** . Tiện ích mở rộng sẽ khởi chạy trình hướng dẫn thiết lập qua **Bảng lệnh**.
1. Chọn **+ Add Server**.
1. Chọn **Create a New MCP Server**.
1. Chọn **python-weather** làm mẫu.
1. Chọn **Thư mục mặc định** để lưu mẫu máy chủ MCP.
1. Nhập tên máy chủ sau: **Calculator**
1. Một cửa sổ Visual Studio Code mới sẽ mở ra. Chọn **Yes, I trust the authors**.
1. Dùng terminal (**Terminal** > **New Terminal**), tạo môi trường ảo: `python -m venv .venv`
1. Dùng terminal để kích hoạt môi trường ảo:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Mở **pyproject.toml** và đảm bảo rằng phần phụ thuộc được ghim vào SDK Python phiên bản 2.x được dùng trong bài học này: `mcp` của bài học này: `"mcp[cli]>=2.3.0,<3"`.
1. Dùng terminal để cài đặt các phần phụ thuộc: `pip install -e .[dev]`
1. Trong chế độ xem **Explorer** của **Thanh hoạt động**, mở rộng thư mục **src** và chọn **server.py** để mở tệp trong trình soạn thảo.
1. Thay mã trong tệp **server.py** bằng nội dung sau rồi lưu:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Mở **src/\_\_init\_\_.py**. Trong mcp 2.x, `host` và `port` được truyền vào `server.run()` thay vì được thiết lập trên `server.settings`. Nếu mẫu có chứa `server.settings.port = port` và `server.settings.host = "127.0.0.1"`, hãy xóa hai dòng đó và thay đổi lệnh gọi `server.run(...)` trong cùng nhánh để máy chủ sử dụng truyền tải Streamable HTTP (điểm cuối `/mcp`) thay cho truyền tải SSE đã lỗi thời:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Mở **.aitk/mcp.json**. Nếu mục máy chủ sử dụng `"type": "sse"` với URL kết thúc bằng `/sse`, hãy thay đổi để Agent Builder kết nối với điểm cuối Streamable HTTP (giữ nguyên tên máy chủ và cổng do mẫu tạo ra):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Chạy tác tử với máy chủ MCP máy tính

Giờ đây tác tử đã có công cụ, đã đến lúc sử dụng chúng! Trong phần này, bạn sẽ gửi lời nhắc cho tác tử để kiểm tra và xác nhận liệu tác tử có sử dụng công cụ phù hợp từ máy chủ MCP máy tính hay không.

![Ảnh chụp màn hình Calculator Agent gọi các công cụ máy tính MCP trong Microsoft Foundry Toolkit.](../../../../translated_images/vi/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Bạn sẽ chạy máy chủ MCP máy tính trên máy cục bộ. Trình **Agent
Builder** lưu trữ một máy khách MCP kết nối với máy chủ.

1. Nhấn `F5` để bắt đầu gỡ lỗi máy chủ MCP. Trình **Agent (Prompt) Builder** sẽ mở trong một tab trình soạn thảo mới. Trạng thái máy chủ hiển thị trong terminal.
1. Trong trường **Lời nhắc người dùng** của **Agent (Prompt) Builder**, nhập lời nhắc sau: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Nhấp vào nút **Run** để tạo phản hồi của tác tử.
1. Xem lại kết quả của tác tử. Kết quả số học chính xác là **$55**.
1. Kiểm tra chi tiết lệnh gọi công cụ. Mô hình có thể chọn các công cụ khác nhau hoặc trả lời
   mà không sử dụng công cụ nào. Một lượt chạy có sử dụng công cụ có thể gồm các bước sau:
    - Tác tử chọn các công cụ **nhân** và **trừ** .
    - Các giá trị tương ứng `a` và `b` được gán cho công cụ **nhân** .
    - Các giá trị tương ứng `a` và `b` được gán cho công cụ **trừ** .
    - Phản hồi từ từng công cụ được cung cấp trong mục tương ứng **Phản hồi công cụ**.
    - Đầu ra cuối cùng của mô hình được cung cấp trong mục cuối cùng **Phản hồi mô hình**.
1. Gửi thêm lời nhắc để kiểm thử tác tử kỹ hơn. Bạn có thể sửa lời nhắc hiện tại trong trường **Lời nhắc người dùng** bằng cách nhấp vào trường và thay thế lời nhắc hiện tại.
1. Sau khi kiểm thử tác tử xong, bạn có thể dừng máy chủ bằng cách dùng **terminal** và nhập **CTRL/CMD+C** để thoát.

## Khắc phục sự cố

Nếu cài đặt phần phụ thuộc không thành công, hãy kiểm tra phiên bản Python và đầu ra
của terminal, sau đó thử lại sau khi kích hoạt môi trường ảo. Nếu tác tử
không thể kết nối, hãy kiểm tra cổng đã tạo và đầu ra trong terminal của máy chủ.

## Bài tập

Thử thêm một mục công cụ vào tệp **server.py** của bạn (ví dụ: trả về căn bậc hai của một số). Gửi thêm lời nhắc yêu cầu tác tử sử dụng công cụ mới (hoặc các công cụ hiện có). Nhớ khởi động lại máy chủ để tải các công cụ vừa thêm.

## Giải pháp

[Giải pháp](./solution/README.md)

## Điểm chính cần ghi nhớ

Sau đây là những điểm chính rút ra từ chương này:

- Microsoft Foundry Toolkit có thể sử dụng máy chủ MCP và các công cụ của chúng.
- Bạn có thể thêm công cụ mới vào máy chủ MCP, mở rộng khả năng của tác tử để đáp ứng các yêu cầu thay đổi.
- Microsoft Foundry Toolkit có các mẫu máy chủ MCP để tạo công cụ tùy chỉnh.

## Kiểm tra mức độ hiểu bài

Sau khi thêm công cụ vào máy chủ đang chạy, bạn cần làm gì? Khởi động lại
máy chủ, sau đó kiểm tra xem máy chủ chủ có phát hiện và gọi công cụ mới hay không.

## Tài nguyên bổ sung

- [Tài liệu Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Tiếp theo

Quay lại [lộ trình học tập](../README.md#your-learning-path) để tiếp tục
các bài học cốt lõi và giai đoạn bảo mật.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
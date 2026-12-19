# 📘 Lời giải bài tập: Mở rộng máy chủ MCP máy tính bằng công cụ căn bậc hai

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hoàn thành [bài tập Foundry Toolkit](../README.md) trước. Phần
mã Python bên dưới mở rộng một máy chủ máy tính; đây chưa phải là ứng dụng hoàn chỉnh
cho đến khi bạn thêm khối khởi động.

## Bạn sẽ học được gì

Đăng ký công cụ tính căn bậc hai và xử lý các giá trị âm.

## Điều kiện tiên quyết

Sử dụng Python 3.13.17 và môi trường được mô tả trong
[thiết lập máy tính Python](../../samples/python/README.md).

## Tổng quan
Trong bài tập này, bạn đã cải tiến máy chủ MCP máy tính bằng cách thêm một công cụ mới để tính căn bậc hai của một số. Bổ sung này cho phép tác nhân AI xử lý các câu hỏi toán học nâng cao hơn, chẳng hạn như “Căn bậc hai của 16 là bao nhiêu?” hoặc “Tính √49” bằng các câu lệnh ngôn ngữ tự nhiên.

## 🛠️ Triển khai công cụ căn bậc hai
Để thêm chức năng này, bạn đã định nghĩa một hàm công cụ mới trong tệp server.py. Đây là phần triển khai:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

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
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Để chạy ví dụ này dưới dạng máy chủ stdio, hãy lưu mã vào `server.py` và thêm:

```python
if __name__ == "__main__":
    server.run()
```

Sử dụng [thiết lập máy tính Python](../../samples/python/README.md) để tạo
môi trường ảo và cài đặt SDK đã ghim phiên bản. Chạy `python server.py` từ
thư mục chứa tệp của bạn. Tiến trình này chờ một ứng dụng MCP gửi dữ liệu qua đầu vào
tiêu chuẩn; nó không mở trang web.

## 🔍 Cách hoạt động

- **Nhập `math` mô-đun**: Để thực hiện các phép toán ngoài số học cơ bản, Python cung cấp mô-đun tích hợp sẵn `math` mô-đun. Mô-đun này bao gồm nhiều hàm và hằng số toán học. Bằng cách nhập mô-đun này bằng `import math`, bạn có thể dùng các hàm như `math.sqrt()`, hàm tính căn bậc hai của một số.
- **Định nghĩa hàm**: Trình `@server.tool()` trang trí đăng ký `sqrt` hàm dưới dạng công cụ mà tác nhân AI của bạn có thể truy cập.
- **Tham số đầu vào**: Hàm nhận một đối số duy nhất `a` có kiểu `float`.
- **Xử lý lỗi**: Nếu `a` là số âm, hàm sẽ phát sinh lỗi `ToolError`
  thay vì gọi `math.sqrt()` với một giá trị không được hỗ trợ. Kiểm tra kết quả
  công cụ trong ứng dụng khách để xem lỗi được hiển thị như thế nào.
- **Giá trị trả về**: Với đầu vào không âm, hàm trả về căn bậc hai của `a` bằng phương thức tích hợp sẵn của Python `math.sqrt()` .

## 🔄 Khởi động lại máy chủ
Sau khi thêm công cụ `sqrt` , bạn cần khởi động lại máy chủ MCP để đảm bảo tác nhân nhận biết và có thể sử dụng chức năng mới được thêm.

## 💬 Câu lệnh mẫu để kiểm tra công cụ mới
Sau đây là một số câu lệnh ngôn ngữ tự nhiên bạn có thể dùng để kiểm tra chức năng căn bậc hai:

- “Căn bậc hai của 25 là bao nhiêu?”
- “Tính căn bậc hai của 81.”
- “Tìm căn bậc hai của 0.”
- “Căn bậc hai của 2,25 là bao nhiêu?”

Tác nhân có thể chọn gọi `sqrt`; hãy kiểm tra chi tiết lệnh gọi công cụ để xác nhận.
Ví dụ, `sqrt(25)` trả về `5.0`; đầu vào âm sẽ phát sinh lỗi `ToolError`.

## Khắc phục sự cố

Nếu ứng dụng khách không thấy `sqrt`, hãy khởi động lại máy chủ sau khi lưu các thay đổi
và kiểm tra để chắc chắn ứng dụng khách khởi chạy bản cập nhật của `server.py`.

## Kiểm tra mức độ hiểu bài

Điều gì xảy ra nếu `sqrt` nhận một số âm? Nó sẽ phát sinh lỗi `ToolError`
thay vì trả về kết quả dạng số.

## ✅ Tóm tắt
Sau khi hoàn thành bài tập này, bạn đã:

- Mở rộng máy chủ MCP máy tính bằng một công cụ `sqrt` .
- Cho phép tác nhân AI xử lý phép tính căn bậc hai thông qua các câu lệnh ngôn ngữ tự nhiên.
- Thực hành thêm công cụ mới và khởi động lại máy chủ để tích hợp thêm chức năng.

Bạn có thể tiếp tục thử nghiệm bằng cách thêm các công cụ toán học khác, chẳng hạn như lũy thừa hoặc hàm logarit, để nâng cao hơn nữa khả năng của tác nhân!

## Tiếp theo là gì

Quay lại [bài học Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Kiểm thử và gỡ lỗi

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Trung cấp. **Thời lượng dự kiến:** 45–90 phút, không bao gồm thời gian thiết lập.
**Điều kiện tiên quyết:** [Inspector](../13-mcp-inspector/README.md) và giai đoạn bảo mật
được mô tả trong [lộ trình học tập](../README.md#your-learning-path).

**Lộ trình:**
[Trước: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Tiếp theo: Triển khai](../09-deployment/README.md).

Trước khi bắt đầu kiểm thử máy chủ MCP, bạn cần hiểu các công cụ hiện có và những phương pháp tốt nhất để gỡ lỗi. Kiểm thử hiệu quả giúp đảm bảo máy chủ hoạt động như mong đợi, đồng thời giúp bạn nhanh chóng xác định và khắc phục sự cố. Phần sau trình bày các phương pháp được đề xuất để xác thực việc triển khai MCP của bạn.

## Tổng quan

Bài học này trình bày cách chọn phương pháp kiểm thử phù hợp và công cụ kiểm thử hiệu quả nhất.

Cổng kiểm tra upstream đã ghim [cả hai vai trò: 37 kịch bản máy chủ bắt buộc và 32 kịch bản ứng dụng khách Python SDK bắt buộc](../../.github/conformance/README.md) hiện kiểm thử
cùng với các kiểm soát âm tính và bằng chứng wire được lưu giữ. Một
tác vụ máy chủ có xét đến đường cơ sở vẫn báo cáo các lỗi đã biết; đó không phải là một
lần kiểm tra tuân thủ thành công. Cổng kiểm tra ứng dụng khách không có đường cơ sở lỗi, và ngoại lệ
mock cũ được ghi nhận không phải là bằng chứng wire của tháng 7.
—

## Mục tiêu học tập

Kết thúc bài học này, bạn sẽ có thể:

- Mô tả các phương pháp kiểm thử khác nhau.
- Sử dụng các công cụ khác nhau để kiểm thử mã hiệu quả.


## Kiểm thử máy chủ MCP

MCP cung cấp các công cụ giúp bạn kiểm thử và gỡ lỗi máy chủ:

- **MCP Inspector**: Một công cụ dòng lệnh có thể chạy dưới dạng CLI hoặc công cụ trực quan.
- **Kiểm thử thủ công**: Bạn có thể dùng một công cụ như curl để gửi yêu cầu web, nhưng bất kỳ công cụ nào có thể thực hiện HTTP đều dùng được.
- **Kiểm thử đơn vị**: Bạn có thể dùng khung kiểm thử mình ưa thích để kiểm thử các tính năng của cả máy chủ lẫn ứng dụng khách.

### Sử dụng MCP Inspector

Inspector được xây dựng bằng Node.js. Lệnh `npx` có thể tải xuống một gói
nếu gói đó chưa có sẵn trên máy; npm có thể lưu gói đã tải xuống vào bộ nhớ đệm.

Công cụ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) giúp bạn:

- **Khám phá khả năng của máy chủ**: Tự động phát hiện các tài nguyên, công cụ và prompt hiện có
- **Kiểm thử việc thực thi công cụ**: Thử các tham số khác nhau và xem phản hồi theo thời gian thực
- **Xem siêu dữ liệu máy chủ**: Kiểm tra thông tin, lược đồ và cấu hình của máy chủ

Tạo [máy chủ đầu tiên bằng TypeScript](../01-first-server/solution/typescript/README.md)
và chạy lệnh sau trong thư mục của máy chủ:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Lệnh này khởi động Inspector và máy chủ cục bộ đã chọn. Mở
liên kết hiển thị để vào giao diện web, chọn thời kỳ giao thức hiện đại, rồi
kết nối để kiểm tra các công cụ, tài nguyên và prompt của máy chủ.

Hình ảnh sau cho thấy Inspector 0.10.2 trước khi kết nối với một máy chủ cục bộ;
giao diện hiện tại có thể khác.

![Inspector phiên bản cũ hiển thị máy chủ Node stdio chưa kết nối.](../../../../translated_images/vi/connect.141db0b2bd05f096.webp)

Bạn cũng có thể chạy công cụ này ở chế độ CLI; trong trường hợp đó, hãy thêm `--cli` thuộc tính. Sau đây là ví dụ chạy công cụ ở chế độ “CLI” để liệt kê tất cả công cụ trên máy chủ:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Nếu registry npm của bạn không tìm thấy Inspector 2.18.0, hãy dùng
[hướng dẫn xây dựng từ mã nguồn](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
để thay thế bằng cách chỉ dùng CLI.

### Kiểm thử thủ công

Ngoài việc chạy công cụ Inspector để kiểm thử khả năng của máy chủ, một cách tương tự khác là chạy ứng dụng khách có thể dùng HTTP, chẳng hạn như curl.

Các yêu cầu HTTP hiện đại hoạt động độc lập. Không có bắt tay khởi tạo hay
ID phiên giao thức. Khởi động máy chủ TypeScript có xác thực cơ bản [máy chủ TypeScript có xác thực cơ bản](../11-simple-auth/code/basic/typescript/README.md)
trên `http://127.0.0.1:8000/mcp`và đặt `MCP_TOKEN` thành một giá trị bí mật được tạo cục bộ
trong cả hai cửa sổ shell. Ví dụ Bash sau dùng curl; trong PowerShell,
hãy dùng `curl.exe` và cú pháp biến môi trường tương ứng.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Các kết quả wire thành công chứa `resultType: "complete"`. Việc khám phá và các danh sách
cũng kèm siêu dữ liệu bộ nhớ đệm, chẳng hạn như `ttlMs` và `cacheScope`. Các phương thức tiện ích của Inspector và SDK
có thể chuẩn hóa và loại bỏ các trường này: hãy kiểm tra phản hồi thô
khi xác thực hợp đồng wire. Các phiên bản không được hỗ trợ trả về lỗi
`-32022`. Thiếu thông tin xác thực sẽ trả về HTTP 401; Host và Origin bị từ chối
sẽ trả về 403. Mẫu này không cung cấp luồng GET độc lập.

Dùng [bộ kiểm thử giao thức JS/TS tự động](../tests/javascript/README.md) để
kiểm tra các hợp đồng này một cách nhất quán mà không cần thông tin xác thực đám mây.

### Kiểm thử đơn vị

Tạo kiểm thử đơn vị cho các công cụ và tài nguyên để đảm bảo chúng hoạt động như mong đợi. Sau đây là một đoạn mã kiểm thử mẫu.
Cài đặt [các yêu cầu kiểm thử Python dùng chung](../tests/python/README.md),
lưu ví dụ này thành `test_example.py`, rồi chạy trong cùng môi trường:

```sh
python -m pytest -q test_example.py
```

Lần chạy thành công sẽ báo cáo một kiểm thử.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Đoạn mã trên thực hiện những việc sau:

- Sử dụng khung pytest, cho phép bạn tạo kiểm thử dưới dạng hàm và dùng các câu lệnh assert.
- Tạo một máy chủ MCP với một `add` công cụ.
- Dùng câu lệnh `assert` để kiểm tra một số điều kiện nhất định có được đáp ứng hay không.

Để xem thêm ví dụ, hãy tham khảo [các kiểm thử phương thức danh sách của Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Với tệp trên, bạn có thể kiểm thử máy chủ của mình để đảm bảo các khả năng được tạo đúng như mong đợi.

Tất cả SDK chính đều có các phần kiểm thử tương tự, vì vậy bạn có thể điều chỉnh cho môi trường chạy đã chọn.

### Ba công cụ, ba câu hỏi

Kết quả thành công từ một công cụ không trả lời được câu hỏi của công cụ khác:

| Bằng chứng | Câu hỏi được trả lời | Điều không được chứng minh |
| --- | --- | --- |
| Một lệnh gọi thành công trong Inspector 2.18.0 | Ứng dụng khách này có thể kết nối với máy chủ và nhận kết quả một lần không? | Đã chạy phiên bản giao thức nào, hoặc máy chủ xử lý đầu vào không hợp lệ ra sao |
| Khôi phục gói | Phiên bản SDK đã ghim có được cài đặt không? | Rằng mã sử dụng API hiện đại hoặc thương lượng `2026-07-28` |
| Một kịch bản kiểm tra tuân thủ upstream đạt yêu cầu | Máy chủ có đáp ứng một yêu cầu cụ thể được nêu trong đặc tả không? | Rằng các công cụ của bạn đúng, hoặc các kịch bản chưa chạy sẽ đạt yêu cầu |

Kho lưu trữ này chạy cổng kiểm tra tuân thủ upstream đã ghim trong CI. Tài liệu
[hướng dẫn về cổng kiểm tra tuân thủ](../../.github/conformance/README.md) nêu rõ chính xác
phiên bản gói, commit và các kịch bản, đồng thời có một máy chủ bị cố ý làm hỏng
để buộc tác vụ thất bại. Hãy dùng nó làm mẫu cho CI của bạn: ghim
bộ kiểm thử, ghi lại các kịch bản đã chạy và giữ lại một mẫu kiểm thử âm tính.

## Kiểm tra mức độ hiểu bài

Tại sao cần kiểm thử một đối số công cụ không hợp lệ? Việc này kiểm tra xem đầu vào không hợp lệ có tạo ra
lỗi thay vì bị nhầm là kết quả thành công hay không.

## Tóm tắt

Dùng Inspector để khám phá tương tác, HTTP thô để xem chi tiết wire và
kiểm thử tự động để thực hiện các phép kiểm tra có thể lặp lại.

## Ví dụ 

- [Máy tính Java](../samples/java/calculator/README.md)
- [Máy tính .NET](../samples/csharp/README.md)
- [Máy tính JavaScript](../samples/javascript/README.md)
- [Máy tính TypeScript](../samples/typescript/README.md)
- [Máy tính Python](../samples/python/README.md)

## Tài nguyên bổ sung

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Tiếp theo là gì

- Tiếp theo: [Triển khai](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
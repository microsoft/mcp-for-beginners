# Cách sử dụng máy chủ nâng cao

Bài học này hướng đến [đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Cấp độ:** Nâng cao; không bắt buộc. **Thời lượng dự kiến:** 60–120 phút, không bao gồm
thời gian thiết lập. **Điều kiện tiên quyết:** Xây dựng và kiểm thử một máy chủ trong
[lộ trình học cốt lõi](../README.md#your-learning-path).

**Lộ trình tùy chọn:** Từ [lộ trình học](../README.md#your-learning-path);
sau đó quay lại hoặc khám phá
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bạn sẽ học được gì

So sánh cách đăng ký cấp cao với các trình xử lý cấp thấp, đồng thời xác thực
đối số của công cụ bằng Pydantic hoặc Zod.

Các đoạn mã dưới đây minh họa từng phần riêng lẻ của quá trình triển khai.
Để xem hướng dẫn thiết lập đầy đủ và các ví dụ có thể chạy, hãy chọn hướng dẫn
[Python hoặc TypeScript](./code/README.md).

Có hai loại máy chủ khác nhau được cung cấp trong SDK MCP: máy chủ thông thường và máy chủ cấp thấp. Thông thường, bạn sẽ dùng máy chủ thông thường để bổ sung tính năng. Tuy nhiên, trong một số trường hợp, bạn có thể muốn dựa vào máy chủ cấp thấp, chẳng hạn như:

- Kiến trúc tốt hơn. Có thể tạo một kiến trúc rõ ràng với cả máy chủ thông thường lẫn máy chủ cấp thấp, nhưng có thể nói rằng việc này dễ hơn đôi chút với máy chủ cấp thấp.
- Kiểm soát giao thức. Máy chủ cấp thấp cung cấp các trình xử lý yêu cầu có kiểu
  trực tiếp. Với các lệnh gọi mô hình do ứng dụng khách thực hiện, hãy dùng
  [các ứng dụng khách LLM từ nhà cung cấp trực tiếp](../03-llm-client/README.md), chứ không phải tính năng
  Sampling đã lỗi thời. Với dữ liệu đầu vào không nhạy cảm của người dùng, hãy dùng
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Máy chủ thông thường và máy chủ cấp thấp

Sau đây là cách tạo Máy chủ MCP bằng máy chủ thông thường

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Điểm mấu chốt là bạn thêm rõ ràng từng công cụ, tài nguyên hoặc lời nhắc mà bạn muốn máy chủ có. Làm như vậy hoàn toàn ổn.  

### Cách tiếp cận máy chủ cấp thấp

Với cách tiếp cận cấp thấp, bạn xử lý trực tiếp các phương thức giao thức. Với
các công cụ trong ví dụ này, hãy định nghĩa hai trình xử lý:

- Liệt kê tất cả công cụ. Một hàm chịu trách nhiệm xử lý mọi yêu cầu liệt kê công cụ.
- Xử lý lệnh gọi tất cả công cụ. Ở đây cũng vậy, chỉ có một hàm xử lý các lệnh gọi công cụ

Nghe có vẻ có thể sẽ tốn ít công hơn, phải không? Thay vì đăng ký một công cụ, tôi chỉ cần đảm bảo công cụ được liệt kê khi liệt kê tất cả công cụ và được gọi khi có yêu cầu gọi công cụ đến. 

Hãy xem mã lúc này trông như thế nào:

**Python:** Trong SDK 2.x (`mcp>=2.3.0,<3`), hãy truyền các trình xử lý bất đồng bộ vào
`Server` hàm khởi tạo. Mỗi trình xử lý nhận ngữ cảnh yêu cầu và các tham số có kiểu
rồi trả về một đối tượng kết quả đầy đủ. Bài tập minh họa
[trình xử lý liệt kê](#-3--handle-tool-listing).

Trình xử lý liệt kê [TypeScript](#-3--handle-tool-listing) cũng xuất hiện trong cùng
bài tập.

Các trình xử lý này trả về định nghĩa công cụ. Mỗi công cụ có tên và lược đồ
đầu vào; bài tập Python cũng bao gồm phần mô tả. Có thể đặt các định nghĩa
trong một thư mục riêng, chẳng hạn như:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Thật tuyệt, chúng ta có thể tạo một kiến trúc trông khá gọn gàng.

Còn việc gọi công cụ thì sao? Có phải cũng theo ý tưởng tương tự, một trình xử lý để gọi bất kỳ công cụ nào không? Đúng vậy, chính xác. Đây là mã cho việc đó:

**Python:** Xem [trình xử lý gọi](#-4--handle-calling-a-tool) trong bài tập.
Trình xử lý này chọn công cụ theo tên, xác thực các đối số rồi trả về kết quả công cụ.

Ví dụ [TypeScript](#-3--handle-tool-listing) bao gồm cả hai trình xử lý: nó
tìm công cụ theo tên, xác thực các đối số và gọi hàm callback của công cụ.

## Cải thiện cách tiếp cận bằng xác thực

Các trình xử lý công cụ cũng phải xác thực những đối số nhận được. Trong ví dụ này, Python dùng
Pydantic còn TypeScript dùng Zod. Ý tưởng là:

- Chuyển logic tạo một tính năng (công cụ, tài nguyên hoặc lời nhắc) vào thư mục riêng tương ứng.
- Thêm cách xác thực yêu cầu đầu vào, chẳng hạn như yêu cầu gọi một công cụ.

### Tạo một tính năng

Các tính năng có những trường bắt buộc khác nhau. Bài tập về [công cụ](#-2--creating-a-tool)
định nghĩa một `add` công cụ và lược đồ đầu vào của nó. Trình xử lý Python xác thực
các đối số bằng Pydantic; lỗi xác thực được trình xử lý gọi báo cho ứng dụng khách.
trình xử lý gọi.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

Trình xử lý gọi [TypeScript](#-3--handle-tool-listing) phân tích cú pháp các
đối số đầu vào bằng lược đồ Zod của công cụ trước khi gọi hàm callback. Điều này
tách biệt việc xác thực và logic công cụ khỏi các trình xử lý yêu cầu của máy chủ.

## Bài tập: Tạo máy chủ cấp thấp

Trong bài tập này, chúng ta sẽ thực hiện những việc sau:

1. Tạo máy chủ cấp thấp xử lý việc liệt kê và gọi công cụ.
1. Triển khai một kiến trúc để bạn có thể tiếp tục xây dựng dựa trên đó.
1. Thêm xác thực để đảm bảo các lệnh gọi công cụ được xác thực đúng cách.

### -1- Tạo kiến trúc

Việc đầu tiên cần giải quyết là tạo một kiến trúc giúp chúng ta mở rộng quy mô khi thêm tính năng. Kiến trúc sẽ trông như sau:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Giờ đây, chúng ta đã thiết lập một kiến trúc giúp dễ dàng thêm công cụ mới vào thư mục tools. Bạn có thể làm tương tự để thêm các thư mục con cho tài nguyên và lời nhắc.

### -2- Tạo công cụ

Tiếp theo, hãy xem việc tạo công cụ trông như thế nào. Trước tiên, cần tạo công cụ trong thư mục con *tool* của nó như sau:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Từ điển `add` chứa tên, phần mô tả, lược đồ đầu vào và trình xử lý.

Ngoài ra còn có *schema.py* được dùng để định nghĩa lược đồ đầu vào cho công cụ:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Chúng ta cũng cần điền nội dung vào *__init__.py* để đảm bảo thư mục tools được xem là một mô-đun. Ngoài ra, chúng ta cần hiển thị các mô-đun bên trong thư mục đó như sau:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Chúng ta có thể tiếp tục bổ sung vào tệp này khi thêm công cụ mới.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Ở đây, chúng ta tạo một từ điển gồm các thuộc tính:

- name: tên của công cụ.
- rawSchema: lược đồ Zod, được dùng để xác thực các yêu cầu gọi công cụ này.
- inputSchema: lược đồ JSON được cung cấp cho ứng dụng khách khi chúng liệt kê công cụ.
- callback: được dùng để gọi công cụ.

Tệp `schema.ts` định nghĩa lược đồ đầu vào:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Tệp `index.ts` tập hợp các công cụ cho máy chủ:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Tốt rồi, tiếp theo hãy xử lý việc liệt kê các công cụ.

### -3- Xử lý việc liệt kê công cụ

Tiếp theo, để xử lý việc liệt kê công cụ, chúng ta cần thiết lập một trình xử lý yêu cầu. Đây là phần cần thêm vào tệp máy chủ:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Ở đây, chúng ta triển khai hàm `handle_list_tools` rồi truyền hàm đó cho máy chủ làm `on_list_tools=handle_list_tools`. Trong hàm này, chúng ta cần tạo danh sách công cụ. Lưu ý rằng mỗi công cụ cần có tên, phần mô tả và lược đồ đầu vào (`input_schema` trong Python, `inputSchema` trên dây truyền). `convert_to_json` chuyển mô hình Pydantic thành lược đồ JSON; xem [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) để biết cách triển khai.   

**TypeScript**

Dùng `setRequestHandler` với chuỗi phương thức `"tools/list"` để cài đặt trình xử lý liệt kê:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Tốt rồi, vậy là chúng ta đã xử lý xong phần liệt kê công cụ. Tiếp theo, hãy xem cách gọi công cụ.

### -4- Xử lý lệnh gọi công cụ

Để gọi một công cụ, chúng ta cần thiết lập một trình xử lý yêu cầu khác, lần này tập trung xử lý yêu cầu chỉ định tính năng cần gọi và các đối số cần dùng.

**Python**

Hãy triển khai một hàm như `handle_call_tool` rồi truyền hàm đó cho máy chủ làm `on_call_tool=handle_call_tool`. Trong hàm này, chúng ta cần phân tích tên công cụ và các đối số, đồng thời đảm bảo các đối số hợp lệ với công cụ tương ứng. Chúng ta có thể xác thực đối số ngay trong hàm này hoặc ở bước tiếp theo, bên trong công cụ thực tế.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

Diễn tiến như sau:

- Tên công cụ và các đối số của nó được lấy từ tham số yêu cầu, `params.name` và `params.arguments`.

- Công cụ được gọi bằng `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Việc xác thực đối số diễn ra trong thuộc tính `handler` trỏ đến một hàm; nếu xác thực thất bại, hàm sẽ phát sinh ngoại lệ. 

Vậy là chúng ta đã hiểu đầy đủ cách liệt kê và gọi công cụ bằng máy chủ cấp thấp.

Xem [ví dụ đầy đủ](./code/README.md) tại đây

## Bài tập

Thêm một công cụ vào thư mục tools và chỉ mục của thư mục đó. Với tài nguyên hoặc lời nhắc,
hãy thêm các trình xử lý và đăng ký tương ứng.

Dùng [các ví dụ hoàn chỉnh](./code/README.md) làm điểm khởi đầu.

## Tóm tắt

Trong chương này, chúng ta đã tìm hiểu cách thức hoạt động của cách tiếp cận máy chủ cấp thấp và cách nó giúp tạo ra một kiến trúc tốt để tiếp tục phát triển. Chúng ta cũng đã thảo luận về việc xác thực và được hướng dẫn cách dùng các thư viện xác thực để tạo lược đồ xác thực đầu vào.

## Kiểm tra mức độ hiểu bài

Vì sao cần xác thực đối số trong trình xử lý cấp thấp? Bên gọi có thể gửi dữ liệu đầu vào không hợp lệ;
trình xử lý phải từ chối dữ liệu đó thay vì cho rằng nó khớp với lược đồ đã công bố.

## Tiếp theo

Quay lại [lộ trình học](../README.md#your-learning-path) hoặc khám phá
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
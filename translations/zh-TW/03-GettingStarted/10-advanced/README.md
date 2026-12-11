# 進階伺服器用法

本課程以 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；選修。 **預估時間:** 60–120 分鐘，不含
設定時間。 **先備條件:** 在
[核心學習路徑](../README.md#your-learning-path).

**選修路徑:** 從 [學習路徑](../README.md#your-learning-path);
然後返回該路徑，或探索
[MRTR 引導](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 你將學到什麼

比較高階註冊與低階處理常式，並使用 Pydantic 或 Zod 驗證工具
引數。

以下程式碼片段展示實作中的個別部分。
如需完整設定和可執行範例，請選擇
[Python 或 TypeScript 指南](./code/README.md).

MCP SDK 提供兩種不同類型的伺服器：一般伺服器和低階伺服器。一般來說，你會使用一般伺服器來新增功能。不過在某些情況下，你可能會想使用低階伺服器，例如：

- 更完善的架構。一般伺服器和低階伺服器都能建立整潔的架構，但可以說使用低階伺服器會稍微容易一些。
- 協定控制。低階伺服器會直接公開具型別的請求處理常式
  。若要執行由用戶端擁有的模型呼叫，請使用
  [直接呼叫供應商的 LLM 用戶端](../03-llm-client/README.md)，而不是已棄用的
  抽樣。對於非敏感的使用者輸入，請使用
  [MRTR 引導](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 一般伺服器與低階伺服器

以下是使用一般伺服器建立 MCP 伺服器的方式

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

重點是，你必須明確新增伺服器需要的每個工具、資源或提示。這樣做並沒有問題。  

### 低階伺服器作法

使用低階作法時，你會直接處理協定方法。在這個範例中，針對
工具，定義兩個處理常式：

- 列出所有工具。由一個函式負責處理所有列出工具的要求。
- 處理所有工具呼叫。這裡也只用一個函式處理工具呼叫

聽起來可能比較省事，對吧？因此，我不必註冊工具，只要確保列出所有工具時會列出該工具，而且收到工具呼叫請求時會呼叫它即可。 

來看看程式碼現在的樣子：

**Python:** 在 SDK 2.x 中 (`mcp>=2.3.0,<3`)，將非同步處理常式傳入
`Server` 建構函式。每個處理常式都會收到請求上下文和具型別的參數
並傳回完整的結果物件。練習中展示了
[列出工具的處理常式](#-3--handle-tool-listing).

而 [TypeScript 列出工具的處理常式](#-3--handle-tool-listing) 則出現在相同的
練習中。

這些處理常式會傳回工具定義。每個工具都有名稱和輸入
結構描述；Python 練習中也包含說明。定義可以
放在獨立資料夾中，例如：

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

太好了，我們可以讓架構看起來相當整潔。

那麼呼叫工具呢？作法也一樣嗎，也就是不論是哪個工具，都用同一個處理常式呼叫？沒錯，以下是相關程式碼：

**Python:** 請參閱 [呼叫處理常式](#-4--handle-calling-a-tool) （位於練習中）。
它會選取指定名稱的工具、驗證其引數，並傳回工具結果。

而 [TypeScript 範例](#-3--handle-tool-listing) 則包含這兩個處理常式：它
會找到指定名稱的工具、驗證引數，並呼叫其回呼函式。

## 透過驗證改善作法

工具處理常式也必須驗證收到的引數。此範例中的 Python 使用
Pydantic，而 TypeScript 使用 Zod。做法如下：

- 將建立功能的邏輯 (（工具、資源或提示）) 移至各自專屬的資料夾。
- 新增驗證機制，以驗證傳入的請求，例如呼叫工具的請求。

### 建立功能

不同功能需要不同的欄位。 [工具練習](#-2--creating-a-tool)
會定義一個 `add` 工具及其輸入結構描述。Python 處理常式會使用 Pydantic 驗證其
引數；如果驗證失敗，呼叫處理常式會向用戶端回報
驗證錯誤。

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

此 [TypeScript 呼叫處理常式](#-3--handle-tool-listing) 會在呼叫回呼函式之前，使用工具的 Zod 結構描述剖析傳入的
引數。這樣便能將驗證和工具邏輯，從伺服器的請求處理常式中
分離。

## 練習：建立低階伺服器

在這個練習中，我們將會：

1. 建立一個低階伺服器，用來處理工具清單和工具呼叫。
1. 實作可供擴充的架構。
1. 新增驗證，確保工具呼叫都經過適當驗證。

### -1- 建立架構

首先，我們要處理的是建立一個能隨著功能增加而擴充的架構，以下是架構的樣子：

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

現在我們已經建立好架構，可以輕鬆地在 tools 資料夾中新增工具。你也可以依照這個做法，為資源和提示新增子目錄。

### -2- 建立工具

接著來看看如何建立工具。首先，必須在其 <em>工具</em> 子目錄中建立，如下所示：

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

字典 `add` 包含名稱、說明、輸入結構描述和處理常式。

另外還有 *schema.py* 用來定義工具所使用的輸入結構描述：

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

我們也需要填入 *__init__.py* ，確保 tools 目錄會被視為模組。此外，我們還需要像這樣匯出其中的模組：

```python
from .add import add

tools = {
  add["name"] : add
}
```

新增更多工具時，可以繼續在這個檔案中新增內容。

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

這裡我們會建立一個包含下列屬性的字典：

- name：工具的名稱。
- rawSchema：Zod 結構描述，用來驗證呼叫此工具的傳入請求。
- inputSchema：列出工具時提供給用戶端的 JSON 結構描述。
- callback：用來呼叫工具。

這個 `schema.ts` 檔案會定義輸入結構描述：

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

這個 `index.ts` 檔案會彙整伺服器的工具：

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

很好，接下來繼續處理工具清單。

### -3- 處理工具清單

接著，為了處理工具清單，我們需要設定請求處理常式。以下是需要新增到伺服器檔案中的內容：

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

在這裡，我們實作函式 `handle_list_tools` 並在之後將它傳入伺服器作為 `on_list_tools=handle_list_tools`。在這個函式中，我們需要產生工具清單。請注意，每個工具都需要有名稱、說明和輸入結構描述 (`input_schema` 在 Python 中， `inputSchema` 在傳輸線上). `convert_to_json` 會將 Pydantic 模型轉換為 JSON 結構描述；實作方式請參閱 [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) 。   

**TypeScript**

使用 `setRequestHandler` 搭配方法字串 `"tools/list"` 來安裝列出工具的處理常式：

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

很好，現在我們已經完成列出工具的部分，接著來看看如何呼叫工具。

### -4- 處理工具呼叫

若要呼叫工具，我們需要設定另一個請求處理常式，這次要專門處理指定要呼叫哪個功能及其引數的請求。

**Python**

我們來實作一個像這樣的函式 `handle_call_tool` 並將它傳入伺服器作為 `on_call_tool=handle_call_tool`。在這個函式中，我們需要剖析工具名稱和引數，並確保引數符合該工具的要求。我們可以在這個函式中驗證引數，也可以在下游的實際工具中驗證。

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

以下是處理流程：

- 工具名稱和引數來自請求參數， `params.name` 而且 `params.arguments`.

- 工具會透過 `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`呼叫。引數驗證是在 `handler` 屬性中進行，該屬性指向一個函式；如果驗證失敗，就會擲回例外。 

好了，現在我們已經完整了解如何使用低階伺服器列出和呼叫工具。

請參閱 [完整範例](./code/README.md) 。

## 作業

在 tools 目錄中新增一個工具，並將它加入索引。如果要新增資源或提示，
也請新增相應的處理常式和註冊項目。

請以 [完整範例](./code/README.md) 作為起點。

## 摘要

在本章中，我們了解了低階伺服器的運作方式，以及它如何協助我們建立可持續擴充的良好架構。我們也討論了驗證，並學習如何使用驗證程式庫建立輸入驗證用的結構描述。

## 確認你的理解

為什麼要在低階處理常式中驗證引數？呼叫端可能會傳送無效輸入；
處理常式必須拒絕這類輸入，而不能假設它符合所公布的結構描述。

## 下一步

返回 [學習路徑](../README.md#your-learning-path) 或探索
[MRTR 引導](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
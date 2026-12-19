# 進階伺服器使用方式

本課程以 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；選修。 **預估時間:** 60–120 分鐘，不含
設定。 **先備知識:** 在
[核心學習路徑](../README.md#your-learning-path).

**選修路徑:** 從 [學習路徑](../README.md#your-learning-path);
接著返回該路徑，或探索
[MRTR 引導](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 您將學到什麼

比較高階註冊與低階處理常式，並使用 Pydantic 或 Zod 驗證工具
參數。

以下程式碼片段展示實作中的個別部分。
如需完整設定和可執行範例，請選擇
[Python 或 TypeScript 指南](./code/README.md).

MCP SDK 中有兩種不同類型的伺服器：一般伺服器和低階伺服器。通常，您會使用一般伺服器來新增功能。不過，在某些情況下，您會想使用低階伺服器，例如：

- 更好的架構。一般伺服器和低階伺服器都能建立清晰的架構，但可以說低階伺服器稍微容易一些。
- 控制通訊協定。低階伺服器會直接公開具型別的要求處理常式
  。對於由用戶端負責的模型呼叫，請使用
  [直接呼叫供應商的 LLM 用戶端](../03-llm-client/README.md)，而非已棄用的
  取樣。對於非敏感的使用者輸入，請使用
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

重點是，您需要明確新增伺服器要提供的每個工具、資源或提示。這樣做並沒有問題。  

### 低階伺服器作法

採用低階作法時，您會直接處理通訊協定方法。對於此範例中的
工具，請定義兩個處理常式：

- 列出所有工具。由一個函式負責處理所有列出工具的要求。
- 處理所有工具呼叫。這裡也只會有一個函式處理工具呼叫

聽起來可能比較省工，對吧？所以我不必註冊工具，只需要確保列出所有工具時會列出該工具，並在收到呼叫工具的要求時呼叫它。 

來看看程式碼現在會是什麼樣子：

**Python:** 在 SDK 2.x 中 (`mcp>=2.3.0,<3`)，將非同步處理常式傳入
`Server` 建構函式。每個處理常式都會收到要求脈絡和具型別的參數
，並傳回完整的結果物件。練習中展示了
[列出工具的處理常式](#-3--handle-tool-listing).

。 [TypeScript 列出工具的處理常式](#-3--handle-tool-listing) 也出現在相同的
練習中。

這些處理常式會傳回工具定義。每個工具都有名稱和輸入
結構描述；Python 練習也包含說明。定義可以
放在個別資料夾中，例如：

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

太好了，我們可以讓架構看起來相當清晰。

那呼叫工具呢？也是用類似的方式，由一個處理常式負責呼叫任一工具嗎？沒錯，以下是相關程式碼：

**Python:** 請參閱 [呼叫處理常式](#-4--handle-calling-a-tool) 的練習。
它會選取指定名稱的工具、驗證其參數，並傳回工具結果。

。 [TypeScript 範例](#-3--handle-tool-listing) 包含兩個處理常式：它會
找出指定名稱的工具、驗證參數，並呼叫其回呼函式。

## 透過驗證改善作法

工具處理常式也必須驗證收到的參數。此範例的 Python 使用
Pydantic，而 TypeScript 使用 Zod。作法如下：

- 將建立功能的邏輯 (工具、資源或提示) 移至各自的專屬資料夾。
- 新增驗證傳入要求的方法，例如要求呼叫工具的要求。

### 建立功能

不同功能需要的欄位各不相同。 [工具練習](#-2--creating-a-tool)
會定義一個 `add` 工具及其輸入結構描述。Python 處理常式會使用 Pydantic 驗證其
參數；驗證錯誤會由
呼叫處理常式回報給用戶端。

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

請參閱 [TypeScript 呼叫處理常式](#-3--handle-tool-listing) 。它會在呼叫回呼函式之前，使用工具的 Zod 結構描述剖析傳入的
參數。如此可將驗證和工具邏輯與伺服器的要求處理常式分開。
如此可將驗證和工具邏輯與伺服器的要求處理常式分開。

## 練習：建立低階伺服器

在這個練習中，我們將進行以下操作：

1. 建立一個低階伺服器，處理工具清單和工具呼叫。
1. 實作可供後續擴充的架構。
1. 新增驗證，確保正確驗證工具呼叫。

### -1- 建立架構

首先要處理的是建立能隨著新增功能而擴充的架構，架構如下：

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

現在我們已建立架構，可輕鬆在 tools 資料夾中新增工具。您也可以依此為資源和提示新增子目錄。

### -2- 建立工具

接下來看看如何建立工具。首先，必須在其 *tool* 子目錄中建立，例如：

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

這個 `add` 字典包含名稱、說明、輸入結構描述和處理常式。

另外還有 *schema.py* 用來定義工具所使用的輸入結構描述：

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

我們也需要填入 *__init__.py* ，確保 tools 目錄會被視為模組。此外，我們也需要像這樣公開其中的模組：

```python
from .add import add

tools = {
  add["name"] : add
}
```

新增其他工具時，可以持續在這個檔案中新增內容。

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

在這裡，我們會建立包含以下屬性的字典：

- name，工具的名稱。
- rawSchema，Zod 結構描述，用來驗證呼叫此工具的傳入要求。
- inputSchema，列出工具時向用戶端公布的 JSON 結構描述。
- callback，用來呼叫工具。

這個 `schema.ts` 檔案會定義輸入結構描述：

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

這個 `index.ts` 檔案會收集伺服器使用的工具：

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

很好，接下來處理工具清單。

### -3- 處理工具清單

接下來，若要處理工具清單，我們需要為此設定要求處理常式。以下是要加入伺服器檔案的內容：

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

在這裡，我們會實作函式 `handle_list_tools` ，之後再將它傳給伺服器作為 `on_list_tools=handle_list_tools`。在這個函式中，我們需要產生工具清單。請注意，每個工具都需要名稱、說明和輸入結構描述。在 Python 中， (`input_schema` 在 Python 中， `inputSchema` 在線路傳輸時). `convert_to_json` 會將 Pydantic 模型轉換為 JSON 結構描述，實作請參閱 [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) 。   

**TypeScript**

使用 `setRequestHandler` 並搭配字串方法 `"tools/list"` 來安裝列出工具的處理常式：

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

很好，現在我們已完成列出工具的部分，接下來看看如何呼叫工具。

### -4- 處理工具呼叫

若要呼叫工具，我們需要設定另一個要求處理常式，專門處理指定要呼叫哪項功能及其參數的要求。

**Python**

讓我們實作類似 `handle_call_tool` 的函式，並將它傳給伺服器作為 `on_call_tool=handle_call_tool`。在該函式中，我們需要解析工具名稱及其參數，並確保參數對該工具而言有效。我們可以在這個函式中驗證參數，也可以在下游的實際工具中驗證。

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

以下是執行流程：

- 工具名稱及其參數來自要求參數， `params.name` 而且 `params.arguments`.

- 工具會透過 `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`呼叫。參數驗證會在 `handler` 屬性中進行；該屬性指向一個函式，若驗證失敗就會擲回例外。 

這樣一來，我們就完整了解如何使用低階伺服器列出和呼叫工具。

請參閱 [完整範例](./code/README.md) 。

## 作業

在 tools 目錄及其索引中新增工具。若要新增資源或提示，
也請新增相應的處理常式和註冊。

請使用 [完整範例](./code/README.md) 作為起點。

## 摘要

本章介紹了低階伺服器的運作方式，以及如何運用它建立可持續擴充的良好架構。我們也討論了驗證，並示範如何使用驗證程式庫建立輸入驗證結構描述。

## 確認您已了解

為什麼要在低階處理常式中驗證參數？呼叫端可能會傳送無效輸入；
處理常式必須拒絕這些輸入，而不是假設輸入符合公布的結構描述。

## 接下來

返回 [學習路徑](../README.md#your-learning-path) 或探索
[MRTR 引導](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
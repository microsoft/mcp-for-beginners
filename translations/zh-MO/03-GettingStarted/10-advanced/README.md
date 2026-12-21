# 進階伺服器用法

本課程適用於 [MCP 規格 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**程度:** 進階；選修。 **預計時間:** 60–120 分鐘，不包括
設定時間。 **先備知識:** 在
[核心學習路徑](../README.md#your-learning-path).

**選修路徑:** 從 [學習路徑](../README.md#your-learning-path);
然後返回該路徑，或探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## 你將學到的內容

比較高階註冊與低階處理程序，並使用 Pydantic 或 Zod 驗證工具
引數。

以下程式碼片段展示了實作中的個別部分。
如需完整設定及可執行範例，請選擇
[Python 或 TypeScript 指南](./code/README.md).

MCP SDK 提供兩種不同類型的伺服器：一般伺服器和低階伺服器。通常，你會使用一般伺服器來新增功能。不過，在某些情況下，你會想使用低階伺服器，例如：

- 更佳的架構。一般伺服器和低階伺服器都可以建立清晰的架構，但可以說，使用低階伺服器會稍為容易一些。
- 協定控制。低階伺服器會直接公開具型別的請求處理程序
  。對於由用戶端擁有的模型呼叫，請使用
  [直接提供者 LLM 用戶端](../03-llm-client/README.md)，而非已棄用的
  抽樣。對於非敏感的使用者輸入，請使用
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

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

重點是，你需要明確新增伺服器所需的每個工具、資源或提示。這樣做並沒有問題。  

### 低階伺服器的做法

採用低階做法時，你會直接處理協定方法。對於本例中的
工具，請定義兩個處理程序：

- 列出所有工具。一個函式負責處理所有列出工具的請求。
- 處理所有工具呼叫。這裡也只用一個函式來處理工具呼叫

這樣聽起來似乎可能更省工，對吧？因此，我不必註冊工具，只需確保它會在列出所有工具時出現，並在收到呼叫工具的請求時被呼叫。 

來看看程式碼現在的樣子：

**Python:** 在 SDK 2.x 中 (`mcp>=2.3.0,<3`)，將非同步處理程序傳入
`Server` 建構函式。每個處理程序都會接收請求內容和具型別的參數
，並傳回完整的結果物件。練習會展示
[列出工具的處理程序](#-3--handle-tool-listing).

。 [TypeScript 列出工具的處理程序](#-3--handle-tool-listing) 也會出現在同一個
練習中。

這些處理程序會傳回工具定義。每個工具都有名稱和輸入
結構描述；Python 練習也包含說明。定義可以
放在獨立的資料夾中，例如：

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

太好了，我們可以將架構整理得相當清晰。

那麼呼叫工具呢？是否也是同一個做法，由一個處理程序負責呼叫任何工具？沒錯，以下是相關程式碼：

**Python:** 請參閱 [呼叫處理程序](#-4--handle-calling-a-tool) （位於練習中）。
它會選取指定名稱的工具、驗證其引數，並傳回工具結果。

。 [TypeScript 範例](#-3--handle-tool-listing) 包含兩個處理程序：它會
找出指定名稱的工具、驗證引數，並呼叫其回呼函式。

## 透過驗證改進做法

工具處理程序亦必須驗證所接收的引數。本例中的 Python 使用
Pydantic，而 TypeScript 使用 Zod。做法是：

- 將建立功能的邏輯 (（工具、資源或提示）) 移至專屬資料夾。
- 加入一種方法，以驗證傳入的請求，例如要求呼叫工具的請求。

### 建立功能

不同功能所需的欄位各有不同。 [工具練習](#-2--creating-a-tool)
定義一個 `add` 工具及其輸入結構描述。Python 處理程序會使用 Pydantic 驗證其
引數；若驗證失敗，呼叫處理程序會向用戶端回報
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

。 [TypeScript 呼叫處理程序](#-3--handle-tool-listing) 會在呼叫回呼函式前，使用工具的 Zod 結構描述剖析傳入的
引數。這樣可將驗證及工具邏輯與伺服器的請求處理程序分開。
。

## 練習：建立低階伺服器

在本練習中，我們會完成以下事項：

1. 建立一個低階伺服器，用來處理列出及呼叫工具。
1. 實作一個可供後續擴充的架構。
1. 加入驗證，確保工具呼叫都經過妥善驗證。

### -1- 建立架構

首先要處理的是建立一個能隨着功能增加而擴展的架構，以下是它的樣子：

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

現在我們已建立好架構，可以輕鬆地在 tools 資料夾中新增工具。你也可以參考這個做法，為資源和提示新增子目錄。

### -2- 建立工具

接下來看看如何建立工具。首先，需要在其 <em>工具</em> 子目錄中建立，例如：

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

。 `add` 字典包含名稱、說明、輸入結構描述和處理函式。

另外還有 *schema.py* ，用來定義工具所使用的輸入結構描述：

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

我們亦需要填寫 *__init__.py* ，確保 tools 目錄會被視為模組。此外，還需要像以下這樣公開其中的模組：

```python
from .add import add

tools = {
  add["name"] : add
}
```

新增更多工具時，可以繼續在這個檔案中加入內容。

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

在這裡，我們會建立一個包含以下屬性的字典：

- name，即工具的名稱。
- rawSchema，即 Zod 結構描述，用來驗證要求呼叫此工具的傳入請求。
- inputSchema，即列出工具時向用戶端公布的 JSON 結構描述。
- callback，用來呼叫工具。

該 `schema.ts` 檔案會定義輸入結構描述：

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

該 `index.ts` 檔案會彙整伺服器所需的工具：

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

很好，接下來處理如何列出工具。

### -3- 處理工具清單

接下來，要處理工具清單，我們需要為此設定一個請求處理程序。以下是需要在伺服器檔案中新增的內容：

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

在這裡，我們會實作函式 `handle_list_tools` ，然後將其作為 `on_list_tools=handle_list_tools`傳入伺服器。在這個函式中，我們需要產生工具清單。請注意，每個工具都必須有名稱、說明和輸入結構描述 (`input_schema` （Python 中） `inputSchema` （在線路傳輸時）). `convert_to_json` 會將 Pydantic 模型轉換成 JSON 結構描述，實作請參閱 [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) 。   

**TypeScript**

使用 `setRequestHandler` 和方法字串 `"tools/list"` 來安裝列出工具的處理程序：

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

要呼叫工具，我們需要設定另一個請求處理程序，這次要專門處理指定呼叫哪項功能及其引數的請求。

**Python**

讓我們實作類似 `handle_call_tool` 的函式，並將其作為 `on_call_tool=handle_call_tool`傳入伺服器。在這個函式中，我們需要解析工具名稱及其引數，並確保引數符合該工具的要求。我們可以在這個函式中驗證引數，也可以在下游的實際工具中驗證。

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

- 工具名稱及其引數來自請求參數， `params.name` 而 `params.arguments`.

- 工具會透過 `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`呼叫。引數驗證會在 `handler` 屬性中進行；該屬性指向一個函式，如果驗證失敗，就會引發例外。 

好了，現在我們已全面了解如何使用低階伺服器列出及呼叫工具。

請參閱 [完整範例](./code/README.md) 。

## 作業

在 tools 目錄中新增一個工具，並將其加入索引。如要新增資源或提示，
也請加入相應的處理程序和註冊項目。

請以 [完整範例](./code/README.md) 作為起點。

## 摘要

本章介紹了低階伺服器的運作方式，以及它如何協助我們建立一個可持續擴充的良好架構。我們亦討論了驗證，並示範如何使用驗證程式庫建立輸入驗證結構描述。

## 檢查你的理解

為甚麼要在低階處理程序中驗證引數？呼叫方可能會傳送無效輸入；
處理程序必須拒絕這些輸入，而不是假設它們符合已公布的結構描述。

## 下一步

返回 [學習路徑](../README.md#your-learning-path) 或探索
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
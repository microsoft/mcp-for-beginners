# উন্নত সার্ভার ব্যবহার

এই পাঠটি লক্ষ্য করে [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**স্তর:** উন্নত; ঐচ্ছিক। **পরিকল্পিত সময়:** ৬০–১২০ মিনিট, বাদে
সেটআপ। **পূর্বশর্ত:** এখানে সার্ভার তৈরি ও পরীক্ষা করুন
[মূল শেখার পথে](../README.md#your-learning-path).

**ঐচ্ছিক পথ:** থেকে [শেখার পথ](../README.md#your-learning-path);
তারপর এখানে ফিরে আসুন অথবা ঘুরে দেখুন
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## আপনি যা শিখবেন

উচ্চ-স্তরের নিবন্ধনকে নিম্ন-স্তরের হ্যান্ডলারের সঙ্গে তুলনা করা এবং টুলের
আর্গুমেন্ট Pydantic বা Zod ব্যবহার করে যাচাই করা।

নিচের কোডের অংশগুলো বাস্তবায়নের পৃথক অংশ দেখায়।
সম্পূর্ণ সেটআপ ও চালানো যায় এমন উদাহরণের জন্য বেছে নিন
[Python বা TypeScript গাইড](./code/README.md).

MCP SDK-তে প্রকাশিত সার্ভার দুই ধরনের: আপনার স্বাভাবিক সার্ভার এবং নিম্ন-স্তরের সার্ভার। সাধারণত, এতে বৈশিষ্ট্য যোগ করতে নিয়মিত সার্ভার ব্যবহার করবেন। তবে কিছু ক্ষেত্রে নিম্ন-স্তরের সার্ভারের ওপর নির্ভর করতে চাইতে পারেন, যেমন:

- উন্নত আর্কিটেকচার। নিয়মিত সার্ভার এবং নিম্ন-স্তরের সার্ভার—দুটো দিয়েই পরিষ্কার আর্কিটেকচার তৈরি করা সম্ভব, তবে বলা যায় যে নিম্ন-স্তরের সার্ভার দিয়ে এটি করা সামান্য সহজ।
- প্রোটোকল নিয়ন্ত্রণ। নিম্ন-স্তরের সার্ভার টাইপযুক্ত অনুরোধ হ্যান্ডলারগুলো সরাসরি প্রকাশ করে
  । ক্লায়েন্টের মালিকানাধীন মডেল কলের জন্য ব্যবহার করুন
  [সরাসরি প্রদানকারীর LLM ক্লায়েন্ট](../03-llm-client/README.md)—অবচিত
  স্যাম্পলিং। সংবেদনশীল নয় এমন ব্যবহারকারীর ইনপুটের জন্য ব্যবহার করুন
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## নিয়মিত সার্ভার বনাম নিম্ন-স্তরের সার্ভার

নিয়মিত সার্ভার ব্যবহার করে MCP Server তৈরি করলে তা দেখতে এমন হয়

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

মূল কথা হলো, সার্ভারে যে টুল, রিসোর্স বা প্রম্পট চান, প্রতিটিই স্পষ্টভাবে যোগ করতে হবে। এতে কোনো সমস্যা নেই।  

### নিম্ন-স্তরের সার্ভার পদ্ধতি

নিম্ন-স্তরের পদ্ধতিতে, আপনি সরাসরি প্রোটোকল মেথড পরিচালনা করেন। এই উদাহরণের
টুলগুলোর জন্য দুটি হ্যান্ডলার সংজ্ঞায়িত করুন:

- সব টুলের তালিকা তৈরি। টুলের তালিকা তৈরির সব অনুরোধের দায়িত্বে থাকবে একটি ফাংশন।
- সব টুল কল পরিচালনা। এখানেও, একটি টুল কলের অনুরোধগুলো পরিচালনার দায়িত্বে থাকবে একটি মাত্র ফাংশন

শুনতে তো কম কাজ মনে হচ্ছে, তাই না? তাহলে টুল নিবন্ধন না করে, শুধু নিশ্চিত করলেই হবে যে সব টুলের তালিকা তৈরির সময় টুলটি তালিকাভুক্ত হয় এবং টুল কলের অনুরোধ এলে সেটি কল করা হয়। 

কোডটি এখন কেমন দেখায়, দেখা যাক:

**Python:** SDK 2.x-এ (`mcp>=2.3.0,<3`)অ্যাসিঙ্ক হ্যান্ডলারগুলো
`Server` কনস্ট্রাক্টরে দিন। প্রতিটি হ্যান্ডলার একটি অনুরোধের কনটেক্সট এবং টাইপযুক্ত প্যারামিটার পায়
এবং একটি সম্পূর্ণ ফলাফল অবজেক্ট ফেরত দেয়। অনুশীলনে দেখানো হয়েছে
[তালিকা তৈরির হ্যান্ডলারটি](#-3--handle-tool-listing).

অনুশীলনে [TypeScript-এর তালিকা তৈরির হ্যান্ডলারটি](#-3--handle-tool-listing) একই
অনুশীলনে রয়েছে।

এই হ্যান্ডলারগুলো টুলের সংজ্ঞা ফেরত দেয়। প্রতিটি টুলের একটি নাম ও ইনপুট
স্কিমা থাকে; Python অনুশীলনে একটি বিবরণও রয়েছে। সংজ্ঞাগুলো
আলাদা ফোল্ডারে রাখা যেতে পারে, যেমন:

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

দারুণ, আমাদের আর্কিটেকচারকে বেশ পরিষ্কার দেখানো সম্ভব।

টুল কল করার ক্ষেত্রেও কি একই ধারণা—যে কোনো টুল কল করার জন্য একটি হ্যান্ডলার? হ্যাঁ, ঠিক তাই। এর কোডটি দেখুন:

**Python:** দেখুন [অনুশীলনের কল হ্যান্ডলারটি](#-4--handle-calling-a-tool) ।
এটি নামযুক্ত টুলটি বেছে নেয়, এর আর্গুমেন্ট যাচাই করে এবং একটি টুল ফলাফল ফেরত দেয়।

অনুশীলনের [TypeScript উদাহরণে](#-3--handle-tool-listing) দুটি হ্যান্ডলারই
আছে: এটি নামযুক্ত টুলটি খুঁজে বের করে, আর্গুমেন্ট যাচাই করে এবং এর কলব্যাক কল করে।

## যাচাইকরণের মাধ্যমে পদ্ধতির উন্নতি

টুল হ্যান্ডলারগুলোকে প্রাপ্ত আর্গুমেন্টও যাচাই করতে হবে। এই উদাহরণে Python ব্যবহার করে
Pydantic, আর TypeScript ব্যবহার করে Zod। উদ্দেশ্য হলো:

- বৈশিষ্ট্য তৈরির লজিক (টুল, রিসোর্স বা প্রম্পট) তার নির্দিষ্ট ফোল্ডারে সরানো।
- যেমন, টুল কল করার অনুরোধসহ আগত অনুরোধ যাচাই করার ব্যবস্থা যোগ করা।

### একটি বৈশিষ্ট্য তৈরি

বৈশিষ্ট্যগুলোর প্রয়োজনীয় ফিল্ড ভিন্ন ভিন্ন হয়। [টুল অনুশীলনে](#-2--creating-a-tool)
একটি `add` টুল এবং এর ইনপুট স্কিমা সংজ্ঞায়িত করা হয়েছে। Python হ্যান্ডলারটি এর
আর্গুমেন্ট Pydantic দিয়ে যাচাই করে; যাচাইয়ের ত্রুটি ক্লায়েন্টকে জানায়
কল হ্যান্ডলার।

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

অনুশীলনের [TypeScript কল হ্যান্ডলারটি](#-3--handle-tool-listing) কলব্যাক চালানোর আগে টুলের Zod স্কিমা দিয়ে আগত
আর্গুমেন্ট পার্স করে। এর ফলে যাচাই এবং টুলের লজিক সার্ভারের অনুরোধ
হ্যান্ডলারগুলো থেকে আলাদা থাকে।

## অনুশীলন: একটি নিম্ন-স্তরের সার্ভার তৈরি

এই অনুশীলনে আমরা যা করব:

1. টুলের তালিকা তৈরি ও টুল কল পরিচালনা করে এমন একটি নিম্ন-স্তরের সার্ভার তৈরি করব।
1. এমন একটি আর্কিটেকচার বাস্তবায়ন করব যার ওপর ভিত্তি করে আরও কাজ করা যায়।
1. টুল কল সঠিকভাবে যাচাই হচ্ছে কি না তা নিশ্চিত করতে ভ্যালিডেশন যোগ করব।

### -১- একটি আর্কিটেকচার তৈরি

প্রথমে আমাদের এমন একটি আর্কিটেকচার তৈরি করতে হবে, যা আরও বৈশিষ্ট্য যোগ করার সঙ্গে সঙ্গে সহজে সম্প্রসারণ করা যায়। এটি দেখতে এমন:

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

এখন আমরা এমন একটি আর্কিটেকচার তৈরি করেছি, যাতে tools ফোল্ডারে সহজেই নতুন টুল যোগ করা যায়। রিসোর্স ও প্রম্পটের জন্যও সাবডিরেক্টরি তৈরি করতে পারেন।

### -২- একটি টুল তৈরি

এরপর দেখা যাক, একটি টুল তৈরি করতে হয় কীভাবে। প্রথমে, এটি তার *tool* সাবডিরেক্টরিতে তৈরি করতে হবে, যেমন:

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

এই `add` ডিকশনারিতে রয়েছে নাম, বিবরণ, ইনপুট স্কিমা এবং হ্যান্ডলার।

এছাড়াও রয়েছে *schema.py* যা আমাদের টুলে ব্যবহৃত ইনপুট স্কিমা সংজ্ঞায়িত করতে কাজে লাগে:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

আমাদের আরও পূরণ করতে হবে *__init__.py* যাতে tools ডিরেক্টরিকে একটি মডিউল হিসেবে বিবেচনা করা হয়। এ ছাড়া, এর মধ্যে থাকা মডিউলগুলোও এভাবে প্রকাশ করতে হবে:

```python
from .add import add

tools = {
  add["name"] : add
}
```

আরও টুল যোগ করার সঙ্গে সঙ্গে এই ফাইলে যোগ করতে থাকব।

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

এখানে আমরা প্রপার্টিগুলো নিয়ে একটি ডিকশনারি তৈরি করি:

- name—এটি টুলটির নাম।
- rawSchema—এটি Zod স্কিমা, যা এই টুল কল করার আগত অনুরোধ যাচাই করতে ব্যবহৃত হবে।
- inputSchema—ক্লায়েন্টরা টুলের তালিকা চাইলে তাদের জানানো JSON স্কিমা।
- callback—এটি টুলটি চালু করতে ব্যবহৃত হয়।

এই `schema.ts` ফাইলটি ইনপুট স্কিমা সংজ্ঞায়িত করে:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

এই `index.ts` ফাইলটি সার্ভারের টুলগুলো একত্র করে:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

চমৎকার, এবার আমাদের টুলগুলোর তালিকা তৈরি করা যাক।

### -৩- টুলের তালিকা তৈরি পরিচালনা

এরপর, আমাদের টুলগুলোর তালিকা তৈরি পরিচালনা করতে একটি অনুরোধ হ্যান্ডলার সেট আপ করতে হবে। সার্ভার ফাইলে যা যোগ করতে হবে তা হলো:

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

এখানে, আমরা ফাংশনটি বাস্তবায়ন করি `handle_list_tools` এবং পরে সেটিকে সার্ভারে এভাবে দিই `on_list_tools=handle_list_tools`। এই ফাংশনে আমাদের টুলের একটি তালিকা তৈরি করতে হবে। খেয়াল করুন, প্রতিটি টুলের একটি নাম, বিবরণ এবং ইনপুট স্কিমা থাকতে হবে (`input_schema` Python-এ, `inputSchema` তার পাঠানোর সময়). `convert_to_json` Pydantic মডেলটিকে JSON স্কিমায় রূপান্তর করে; বাস্তবায়ন দেখতে [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) দেখুন।   

**TypeScript**

ব্যবহার করুন `setRequestHandler` এবং মেথড স্ট্রিংটি দিয়ে `"tools/list"` তালিকা তৈরির হ্যান্ডলার ইনস্টল করুন:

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

চমৎকার, এখন টুলের তালিকা তৈরির অংশটি সমাধান হয়েছে। এবার দেখা যাক, কীভাবে টুল কল করা যায়।

### -৪- টুল কল পরিচালনা

টুল কল করতে, আমাদের আরেকটি অনুরোধ হ্যান্ডলার সেট আপ করতে হবে। এবার সেটি এমন অনুরোধ পরিচালনায় মনোযোগ দেবে, যেখানে কোন বৈশিষ্ট্যটি কল করতে হবে এবং কী আর্গুমেন্ট দিতে হবে তা নির্দিষ্ট করা থাকে।

**Python**

চলুন, এই ধরনের একটি ফাংশন বাস্তবায়ন করি `handle_call_tool` এবং সেটিকে সার্ভারে এভাবে দিই `on_call_tool=handle_call_tool`। এই ফাংশনের মধ্যে টুলের নাম ও আর্গুমেন্ট বের করতে হবে এবং নিশ্চিত করতে হবে যে আর্গুমেন্টগুলো সংশ্লিষ্ট টুলের জন্য বৈধ। এই ফাংশনে অথবা পরবর্তী ধাপে প্রকৃত টুলের ভেতরে আর্গুমেন্ট যাচাই করা যায়।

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

এখানে যা ঘটে:

- টুলের নাম এবং এর আর্গুমেন্ট অনুরোধের প্যারামিটার থেকে আসে, `params.name` এবং `params.arguments`.

- টুলটি কল করা হয় `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`। আর্গুমেন্ট যাচাই করা হয় `handler` প্রপার্টিতে, যা একটি ফাংশনকে নির্দেশ করে; যাচাই ব্যর্থ হলে এটি একটি এক্সেপশন ছুড়ে দেয়। 

এই তো, নিম্ন-স্তরের সার্ভার ব্যবহার করে টুলের তালিকা তৈরি ও টুল কল করার সম্পূর্ণ ধারণা এখন আমাদের জানা হলো।

দেখুন [সম্পূর্ণ উদাহরণটি](./code/README.md) এখানে

## অ্যাসাইনমেন্ট

tools ডিরেক্টরি ও এর ইনডেক্সে একটি টুল যোগ করুন। রিসোর্স বা প্রম্পটের জন্য,
সংশ্লিষ্ট হ্যান্ডলার ও নিবন্ধনও যোগ করুন।

ব্যবহার করুন [সম্পূর্ণ উদাহরণগুলোকে](./code/README.md) শুরুর ভিত্তি হিসেবে।

## সারসংক্ষেপ

এই অধ্যায়ে আমরা দেখেছি নিম্ন-স্তরের সার্ভার পদ্ধতি কীভাবে কাজ করে এবং কীভাবে এটি এমন একটি সুন্দর আর্কিটেকচার তৈরি করতে সাহায্য করতে পারে, যার ওপর ভিত্তি করে আরও কাজ করা যায়। আমরা ভ্যালিডেশন নিয়েও আলোচনা করেছি এবং ইনপুট যাচাইয়ের স্কিমা তৈরি করতে ভ্যালিডেশন লাইব্রেরি কীভাবে ব্যবহার করতে হয় তা দেখানো হয়েছে।

## আপনার বোধগম্যতা যাচাই করুন

নিম্ন-স্তরের হ্যান্ডলারে আর্গুমেন্ট যাচাই করবেন কেন? কোনো কলকারী অবৈধ ইনপুট পাঠাতে পারে;
হ্যান্ডলারকে সেটি প্রত্যাখ্যান করতে হবে, বিজ্ঞাপিত স্কিমার সঙ্গে মেলে বলে ধরে নেওয়া যাবে না।

## এরপর কী

ফিরে যান [শেখার পথে](../README.md#your-learning-path) অথবা ঘুরে দেখুন
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
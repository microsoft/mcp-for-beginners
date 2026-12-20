# การใช้งานเซิร์ฟเวอร์ขั้นสูง

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ขั้นสูง; ไม่บังคับ **เวลาโดยประมาณ:** 60–120 นาที ไม่รวม
เวลาเตรียมการ **ข้อกำหนดเบื้องต้น:** สร้างและทดสอบเซิร์ฟเวอร์ใน
[เส้นทางการเรียนรู้หลัก](../README.md#your-learning-path).

**เส้นทางเพิ่มเติม:** จาก [เส้นทางการเรียนรู้](../README.md#your-learning-path);
จากนั้นกลับมาเรียนต่อหรือสำรวจ
[การร้องขอข้อมูลจากผู้ใช้ผ่าน MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## สิ่งที่คุณจะได้เรียนรู้

เปรียบเทียบการลงทะเบียนระดับสูงกับตัวจัดการระดับต่ำ และตรวจสอบความถูกต้องของ
อาร์กิวเมนต์ของเครื่องมือโดยใช้ Pydantic หรือ Zod

ส่วนย่อยของโค้ดด้านล่างแสดงองค์ประกอบแต่ละส่วนของการนำไปใช้งาน
ดูวิธีตั้งค่าฉบับสมบูรณ์และตัวอย่างที่รันได้จากคู่มือ
[Python หรือ TypeScript](./code/README.md).

ใน SDK ของ MCP มีเซิร์ฟเวอร์อยู่สองประเภทที่แตกต่างกัน ได้แก่ เซิร์ฟเวอร์ทั่วไปและเซิร์ฟเวอร์ระดับต่ำ โดยปกติแล้วคุณจะใช้เซิร์ฟเวอร์ทั่วไปเพื่อเพิ่มฟีเจอร์ต่าง ๆ แต่ในบางกรณี คุณอาจต้องใช้เซิร์ฟเวอร์ระดับต่ำ เช่น:

- สถาปัตยกรรมที่ดีกว่า คุณสามารถสร้างสถาปัตยกรรมที่สะอาดโดยใช้ทั้งเซิร์ฟเวอร์ทั่วไปและเซิร์ฟเวอร์ระดับต่ำได้ แต่ก็อาจกล่าวได้ว่าการใช้เซิร์ฟเวอร์ระดับต่ำนั้นทำได้ง่ายกว่าเล็กน้อย
- การควบคุมโปรโตคอล เซิร์ฟเวอร์ระดับต่ำเปิดเผยตัวจัดการคำขอที่มีชนิดข้อมูลกำกับ
  โดยตรง สำหรับการเรียกใช้โมเดลที่ฝั่งไคลเอ็นต์เป็นผู้จัดการ ให้ใช้
  [ไคลเอ็นต์ LLM ของผู้ให้บริการโดยตรง](../03-llm-client/README.md)แทน API ที่เลิกใช้แล้ว
  การสุ่มตัวอย่าง สำหรับข้อมูลนำเข้าจากผู้ใช้ที่ไม่ละเอียดอ่อน ให้ใช้
  [การร้องขอข้อมูลจากผู้ใช้ผ่าน MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## เซิร์ฟเวอร์ทั่วไปเทียบกับเซิร์ฟเวอร์ระดับต่ำ

ตัวอย่างการสร้าง MCP Server ด้วยเซิร์ฟเวอร์ทั่วไปมีลักษณะดังนี้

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

ประเด็นคือคุณต้องเพิ่มเครื่องมือ ทรัพยากร หรือพรอมป์ต์แต่ละรายการที่ต้องการให้เซิร์ฟเวอร์มีอย่างชัดเจน ซึ่งก็ไม่ใช่เรื่องผิดแต่อย่างใด  

### แนวทางเซิร์ฟเวอร์ระดับต่ำ

แนวทางระดับต่ำช่วยให้คุณจัดการเมธอดของโปรโตคอลได้โดยตรง สำหรับ
เครื่องมือในตัวอย่างนี้ ให้กำหนดตัวจัดการสองตัว:

- แสดงรายการเครื่องมือทั้งหมด ฟังก์ชันหนึ่งจะรับผิดชอบคำขอทั้งหมดที่ต้องการแสดงรายการเครื่องมือ
- จัดการการเรียกใช้เครื่องมือทั้งหมด ในกรณีนี้ก็มีเพียงฟังก์ชันเดียวที่จัดการการเรียกใช้เครื่องมือ

ฟังดูเหมือนอาจต้องทำงานน้อยลงใช่ไหม แทนที่จะลงทะเบียนเครื่องมือ ฉันก็แค่ต้องแน่ใจว่าเครื่องมือนั้นอยู่ในรายการเมื่อแสดงเครื่องมือทั้งหมด และถูกเรียกใช้เมื่อมีคำขอเรียกใช้เครื่องมือเข้ามา 

มาดูกันว่าโค้ดจะมีหน้าตาเป็นอย่างไร:

**Python:** ใน SDK 2.x (`mcp>=2.3.0,<3`)ให้ส่งตัวจัดการแบบ async ไปยัง
`Server` ตัวสร้าง แต่ละตัวจะได้รับบริบทคำขอและพารามิเตอร์ที่มีชนิดข้อมูลกำกับ
และส่งคืนออบเจ็กต์ผลลัพธ์แบบเต็ม แบบฝึกหัดแสดง
[ตัวจัดการการแสดงรายการ](#-3--handle-tool-listing).

ตัวจัดการการแสดงรายการของ [TypeScript](#-3--handle-tool-listing) อยู่ในแบบฝึกหัดเดียวกัน
ด้วย

ตัวจัดการเหล่านี้ส่งคืนคำจำกัดความของเครื่องมือ เครื่องมือแต่ละรายการมีชื่อและ
สคีมาข้อมูลนำเข้า; แบบฝึกหัด Python ยังมีคำอธิบายด้วย คุณสามารถจัดเก็บคำจำกัดความไว้
ในโฟลเดอร์แยกต่างหากได้ เช่น:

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

ยอดเยี่ยมเลย เราสามารถจัดโครงสร้างสถาปัตยกรรมให้ดูเป็นระเบียบได้

แล้วการเรียกใช้เครื่องมือล่ะ ใช้แนวคิดเดียวกันหรือไม่ คือมีตัวจัดการหนึ่งตัวสำหรับเรียกใช้เครื่องมือ ไม่ว่าเครื่องมือใดก็ตาม ใช่แล้ว มาดูโค้ดกัน:

**Python:** ดู [ตัวจัดการการเรียกใช้](#-4--handle-calling-a-tool) ในแบบฝึกหัด
ตัวจัดการนี้จะเลือกเครื่องมือตามชื่อ ตรวจสอบความถูกต้องของอาร์กิวเมนต์ และส่งคืนผลลัพธ์ของเครื่องมือ

ตัวอย่าง [TypeScript](#-3--handle-tool-listing) มีตัวจัดการทั้งสองแบบ โดยจะ
ค้นหาเครื่องมือตามชื่อ ตรวจสอบความถูกต้องของอาร์กิวเมนต์ และเรียกใช้ callback ของเครื่องมือ

## ปรับปรุงแนวทางด้วยการตรวจสอบความถูกต้อง

ตัวจัดการเครื่องมือต้องตรวจสอบความถูกต้องของอาร์กิวเมนต์ที่ได้รับด้วย ตัวอย่างนี้ใช้
Pydantic ใน Python และใช้ Zod ใน TypeScript แนวคิดคือ:

- ย้ายตรรกะสำหรับสร้างฟีเจอร์ (เครื่องมือ ทรัพยากร หรือพรอมป์ต์) ไปไว้ในโฟลเดอร์เฉพาะของฟีเจอร์นั้น
- เพิ่มวิธีตรวจสอบความถูกต้องของคำขอขาเข้า เช่น คำขอเรียกใช้เครื่องมือ

### สร้างฟีเจอร์

ฟีเจอร์แต่ละอย่างต้องการฟิลด์ที่แตกต่างกัน แบบฝึกหัด [เครื่องมือ](#-2--creating-a-tool)
กำหนด `add` เครื่องมือและสคีมาข้อมูลนำเข้า ตัวจัดการ Python ตรวจสอบความถูกต้องของ
อาร์กิวเมนต์ด้วย Pydantic; ตัวจัดการการเรียกใช้จะแจ้งข้อผิดพลาดในการตรวจสอบความถูกต้องให้ไคลเอ็นต์ทราบผ่าน
ตัวจัดการการเรียกใช้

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

ตัวจัดการการเรียกใช้ของ [TypeScript](#-3--handle-tool-listing) จะแยกวิเคราะห์
อาร์กิวเมนต์ขาเข้าด้วยสคีมา Zod ของเครื่องมือก่อนเรียกใช้ callback ซึ่ง
ช่วยแยกการตรวจสอบความถูกต้องและตรรกะของเครื่องมือออกจากตัวจัดการคำขอของเซิร์ฟเวอร์

## แบบฝึกหัด: สร้างเซิร์ฟเวอร์ระดับต่ำ

ในแบบฝึกหัดนี้ เราจะทำสิ่งต่อไปนี้:

1. สร้างเซิร์ฟเวอร์ระดับต่ำที่จัดการการแสดงรายการและการเรียกใช้เครื่องมือ
1. นำสถาปัตยกรรมที่คุณสามารถต่อยอดได้มาใช้
1. เพิ่มการตรวจสอบความถูกต้องเพื่อให้แน่ใจว่าการเรียกใช้เครื่องมือได้รับการตรวจสอบอย่างถูกต้อง

### -1- สร้างสถาปัตยกรรม

สิ่งแรกที่เราต้องจัดการคือสถาปัตยกรรมที่จะช่วยให้เราขยายระบบได้เมื่อเพิ่มฟีเจอร์มากขึ้น โดยมีหน้าตาดังนี้:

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

ตอนนี้เราได้ตั้งค่าสถาปัตยกรรมที่ช่วยให้เพิ่มเครื่องมือใหม่ในโฟลเดอร์ tools ได้อย่างง่ายดายแล้ว คุณสามารถทำตามแนวทางนี้เพื่อเพิ่มไดเรกทอรีย่อยสำหรับทรัพยากรและพรอมป์ต์ได้

### -2- สร้างเครื่องมือ

ต่อไปมาดูการสร้างเครื่องมือกัน ขั้นแรกต้องสร้างเครื่องมือไว้ในไดเรกทอรีย่อย *tool* ดังนี้:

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

ในที่นี้ `add` พจนานุกรมประกอบด้วยชื่อ คำอธิบาย สคีมาข้อมูลนำเข้า และตัวจัดการ

นอกจากนี้ยังมี *schema.py* ซึ่งใช้กำหนดสคีมาข้อมูลนำเข้าที่เครื่องมือของเราใช้:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

เรายังต้องเติมข้อมูลใน *__init__.py* เพื่อให้แน่ใจว่าไดเรกทอรี tools จะได้รับการจัดการเป็นโมดูล นอกจากนี้ เรายังต้องเปิดเผยโมดูลภายในไดเรกทอรีดังนี้:

```python
from .add import add

tools = {
  add["name"] : add
}
```

เราสามารถเพิ่มรายการในไฟล์นี้ได้เมื่อเพิ่มเครื่องมือใหม่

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

ในที่นี้เราสร้างพจนานุกรมที่ประกอบด้วยพร็อพเพอร์ตีดังนี้:

- name คือชื่อของเครื่องมือ
- rawSchema คือสคีมา Zod ที่ใช้ตรวจสอบความถูกต้องของคำขอขาเข้าเพื่อเรียกใช้เครื่องมือนี้
- inputSchema คือสคีมา JSON ที่แสดงให้ไคลเอ็นต์เห็นเมื่อแสดงรายการเครื่องมือ
- callback ใช้สำหรับเรียกใช้เครื่องมือ

ไฟล์ `schema.ts` ใช้กำหนดสคีมาข้อมูลนำเข้า:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

ไฟล์ `index.ts` รวบรวมเครื่องมือสำหรับเซิร์ฟเวอร์:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

ยอดเยี่ยม ต่อไปมาจัดการการแสดงรายการเครื่องมือกัน

### -3- จัดการการแสดงรายการเครื่องมือ

ต่อไป เพื่อจัดการการแสดงรายการเครื่องมือ เราต้องตั้งค่าตัวจัดการคำขอ โดยเพิ่มโค้ดต่อไปนี้ในไฟล์เซิร์ฟเวอร์:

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

ในที่นี้ เราเขียนฟังก์ชัน `handle_list_tools` แล้วส่งให้เซิร์ฟเวอร์ในฐานะ `on_list_tools=handle_list_tools`. ในฟังก์ชันนี้ เราต้องสร้างรายการเครื่องมือ สังเกตว่าเครื่องมือแต่ละรายการต้องมีชื่อ คำอธิบาย และสคีมาข้อมูลนำเข้า (`input_schema` ใน Python `inputSchema` เมื่อส่งผ่านสาย). `convert_to_json` จะแปลงโมเดล Pydantic เป็นสคีมา JSON ดูการทำงานได้ที่ [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) สำหรับการนำไปใช้   

**TypeScript**

ใช้ `setRequestHandler` ร่วมกับสตริงเมธอด `"tools/list"` เพื่อติดตั้งตัวจัดการการแสดงรายการ:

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

ยอดเยี่ยม ตอนนี้เราแก้ปัญหาส่วนการแสดงรายการเครื่องมือเรียบร้อยแล้ว ต่อไปมาดูวิธีเรียกใช้เครื่องมือกัน

### -4- จัดการการเรียกใช้เครื่องมือ

หากต้องการเรียกใช้เครื่องมือ เราต้องตั้งค่าตัวจัดการคำขออีกตัว คราวนี้จะมุ่งจัดการคำขอที่ระบุว่าจะเรียกใช้ฟีเจอร์ใดและใช้อาร์กิวเมนต์อะไร

**Python**

มาสร้างฟังก์ชันในลักษณะเดียวกับ `handle_call_tool` แล้วส่งให้เซิร์ฟเวอร์ในฐานะ `on_call_tool=handle_call_tool`. ภายในฟังก์ชันนี้ เราต้องแยกชื่อเครื่องมือและอาร์กิวเมนต์ออกมา แล้วตรวจสอบว่าอาร์กิวเมนต์ถูกต้องสำหรับเครื่องมือนั้น เราสามารถตรวจสอบอาร์กิวเมนต์ในฟังก์ชันนี้หรือส่งต่อไปตรวจสอบในเครื่องมือจริงก็ได้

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

สิ่งที่เกิดขึ้นมีดังนี้:

- ชื่อเครื่องมือและอาร์กิวเมนต์มาจากพารามิเตอร์ของคำขอ `params.name` และ `params.arguments`.

- เครื่องมือจะถูกเรียกใช้ด้วย `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`การตรวจสอบความถูกต้องของอาร์กิวเมนต์เกิดขึ้นในพร็อพเพอร์ตี `handler` ซึ่งชี้ไปยังฟังก์ชัน หากการตรวจสอบไม่ผ่าน ก็จะเกิดข้อยกเว้น 

เพียงเท่านี้ เราก็เข้าใจการแสดงรายการและการเรียกใช้เครื่องมือด้วยเซิร์ฟเวอร์ระดับต่ำอย่างครบถ้วนแล้ว

ดู [ตัวอย่างฉบับเต็ม](./code/README.md) ได้ที่นี่

## งานที่ได้รับมอบหมาย

เพิ่มเครื่องมือในไดเรกทอรี tools และในดัชนี หากเป็นทรัพยากรหรือพรอมป์ต์
ให้เพิ่มตัวจัดการและการลงทะเบียนที่เกี่ยวข้องด้วย

ใช้ [ตัวอย่างฉบับสมบูรณ์](./code/README.md) เป็นจุดเริ่มต้น

## สรุป

ในบทนี้ เราได้เรียนรู้การทำงานของแนวทางเซิร์ฟเวอร์ระดับต่ำและวิธีที่แนวทางนี้ช่วยให้เราสร้างสถาปัตยกรรมที่ดีและต่อยอดได้ นอกจากนี้ เรายังพูดถึงการตรวจสอบความถูกต้อง และได้ดูวิธีใช้ไลบรารีสำหรับตรวจสอบความถูกต้องเพื่อสร้างสคีมาสำหรับตรวจสอบข้อมูลนำเข้า

## ตรวจสอบความเข้าใจ

เหตุใดจึงต้องตรวจสอบความถูกต้องของอาร์กิวเมนต์ในตัวจัดการระดับต่ำ ผู้เรียกอาจส่งข้อมูลนำเข้าที่ไม่ถูกต้อง
ตัวจัดการจึงต้องปฏิเสธข้อมูลดังกล่าว แทนที่จะถือว่าตรงกับสคีมาที่แจ้งไว้

## ขั้นตอนถัดไป

กลับไปที่ [เส้นทางการเรียนรู้](../README.md#your-learning-path) หรือสำรวจ
[การร้องขอข้อมูลจากผู้ใช้ผ่าน MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
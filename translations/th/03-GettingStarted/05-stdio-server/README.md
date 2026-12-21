# เซิร์ฟเวอร์ MCP ที่ใช้การส่งข้อมูลแบบ stdio

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** เริ่มต้น **เวลาที่คาดว่าจะใช้:** 45–90 นาที ไม่รวมเวลาติดตั้ง
**ข้อกำหนดเบื้องต้น:** [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md).

**เส้นทางการเรียนรู้:** [ก่อนหน้า: VS Code](../04-vscode/README.md) |
[ถัดไป: Streamable HTTP](../06-http-streaming/README.md).

ใช้ **stdio** เมื่อไคลเอ็นต์เรียกใช้โปรเซสเซิร์ฟเวอร์ภายในเครื่อง ใช้
**Streamable HTTP** สำหรับเซิร์ฟเวอร์ที่โฮสต์แยกต่างหาก พร้อมการยืนยันตัวตน
และมาตรการควบคุมความปลอดภัย HTTP ไม่มีรูปแบบการส่งข้อมูลใดปลอดภัยกว่า
หรือเร็วกว่าเสมอไป ให้เลือกตามขอบเขตการติดตั้งใช้งานของคุณ

การส่งข้อมูลแบบ stdio รับส่งข้อความ MCP ผ่านอินพุตและเอาต์พุตมาตรฐาน
ของโปรเซสลูก ส่วนการส่งข้อมูล HTTP+SSE แบบเดิมเลิกใช้แล้ว แต่นั่นไม่ได้หมายความว่า
การตอบกลับ SSE ภายใน Streamable HTTP รุ่นปัจจุบันจะเลิกใช้ด้วย

## ภาพรวม

บทเรียนนี้ครอบคลุมวิธีสร้างและใช้งานเซิร์ฟเวอร์ MCP โดยใช้การส่งข้อมูลแบบ stdio

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- สร้างเซิร์ฟเวอร์ MCP โดยใช้การส่งข้อมูลแบบ stdio
- ดีบักเซิร์ฟเวอร์ MCP โดยใช้ Inspector
- ใช้งานเซิร์ฟเวอร์ MCP ผ่าน Visual Studio Code
- เลือกใช้ stdio สำหรับโปรเซสภายในเครื่องที่ไคลเอ็นต์จัดการ และใช้ HTTP สำหรับเซิร์ฟเวอร์ที่โฮสต์


## การส่งข้อมูลแบบ stdio - วิธีการทำงาน

การส่งข้อมูลแบบ stdio เป็นหนึ่งในสองรูปแบบการส่งข้อมูลมาตรฐานในข้อกำหนด MCP
`2026-07-28`ต่อไปนี้คือวิธีการทำงาน:

- **การสื่อสารอย่างง่าย**: เซิร์ฟเวอร์อ่านข้อความ JSON-RPC จากอินพุตมาตรฐาน (`stdin`) และส่งข้อความไปยังเอาต์พุตมาตรฐาน (`stdout`).
- **ทำงานตามโปรเซส**: ไคลเอ็นต์เรียกใช้เซิร์ฟเวอร์ MCP เป็นโปรเซสย่อย
- **รูปแบบข้อความ**: ข้อความเป็นคำขอ การแจ้งเตือน หรือการตอบกลับ JSON-RPC แต่ละรายการ โดยคั่นด้วยอักขระขึ้นบรรทัดใหม่
- **การบันทึกล็อก**: เซิร์ฟเวอร์ MAY เขียนสตริง UTF-8 ไปยังข้อผิดพลาดมาตรฐาน (`stderr`) เพื่อใช้บันทึกล็อก

### ข้อกำหนดสำคัญ:
- ข้อความ MUST คั่นด้วยอักขระขึ้นบรรทัดใหม่ และ MUST NOT มีอักขระขึ้นบรรทัดใหม่แทรกอยู่ภายใน
- เซิร์ฟเวอร์ MUST NOT เขียนสิ่งใดลงใน `stdout` ที่ไม่ใช่ข้อความ MCP ที่ถูกต้อง
- ไคลเอ็นต์ MUST NOT เขียนสิ่งใดไปยัง `stdin` ของเซิร์ฟเวอร์ที่ไม่ใช่ข้อความ MCP ที่ถูกต้อง

### TypeScript

ตัวอย่าง [TypeScript](#typescript-stdio-server-example) ใช้ส่วนเริ่มให้บริการแบบสมัยใหม่
แทนการเชื่อมต่อ handshake แบบเดิม

### Python

แบบฝึกหัด [Python](#step-1-create-a-basic-stdio-server) สร้าง `MCPServer`
(ชื่อ `FastMCP` ใน SDK 1.x)ลงทะเบียนเครื่องมือด้วย decorator และเริ่มการ
ส่งข้อมูลแบบ stdio โดยใช้ `server.run(transport="stdio")`.

### .NET

ส่วนนี้กำหนดค่าการส่งข้อมูล ตัวอย่างฉบับสมบูรณ์ด้านล่างยัง
กำหนดคลาส `Tools` ด้วย

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;

var builder = Host.CreateApplicationBuilder(args);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

// The console logger writes to stdout by default; stdout carries the JSON-RPC
// messages, so send all log output to stderr instead
builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

var app = builder.Build();
await app.RunAsync();
```

ต่างจากเซิร์ฟเวอร์ที่ใช้การส่งข้อมูล HTTP+SSE แบบเดิม เซิร์ฟเวอร์ stdio:

- ไม่จำเป็นต้องตั้งค่าเว็บเซิร์ฟเวอร์หรือ HTTP endpoint
- ไคลเอ็นต์เรียกใช้เป็นโปรเซสย่อย
- สื่อสารผ่านสตรีม stdin/และ stdout
- นำไปใช้งานและดีบักได้ง่ายกว่า

## แบบฝึกหัด: สร้างเซิร์ฟเวอร์ stdio

ในการสร้างเซิร์ฟเวอร์ เราต้องคำนึงถึงสองเรื่อง:

- ไคลเอ็นต์เรียกใช้เซิร์ฟเวอร์เป็นโปรเซสย่อยและสื่อสารกับเซิร์ฟเวอร์ผ่าน stdin/และ stdout ดังนั้นจึงไม่จำเป็นต้องมีเว็บเซิร์ฟเวอร์หรือ HTTP endpoint
- สงวน stdout ไว้สำหรับข้อความ JSON-RPC ดังนั้นการบันทึกล็อกทั้งหมดต้องส่งไปที่ stderr

## แล็บ: สร้างเซิร์ฟเวอร์ MCP stdio อย่างง่าย

ในแล็บนี้ ให้สร้างเซิร์ฟเวอร์ stdio ภายในเครื่องที่มีเครื่องมือซึ่งไคลเอ็นต์ MCP เรียกใช้ได้

### ข้อกำหนดเบื้องต้น

- Python 3.10 ขึ้นไป
- MCP Python SDK: `pip install "mcp[cli]>=2.3.0,<3"`
- ความเข้าใจพื้นฐานเกี่ยวกับการเขียนโปรแกรมแบบ async

## ความแตกต่างที่สำคัญจากแนวทาง SSE ที่เลิกใช้แล้ว

ในที่นี้ แนวทางที่เลิกใช้แล้วหมายถึงการส่งข้อมูล HTTP+SSE แบบเดิม ไม่ใช่
รูปแบบการตอบกลับ SSE ที่ Streamable HTTP ใช้

**การส่งข้อมูลแบบ stdio (มาตรฐานปัจจุบัน):**

- รูปแบบโปรเซสย่อยอย่างง่าย - ไคลเอ็นต์เรียกใช้เซิร์ฟเวอร์เป็นโปรเซสลูก
- สื่อสารผ่าน stdin/และ stdout โดยใช้ข้อความ JSON-RPC
- ไม่จำเป็นต้องตั้งค่าเซิร์ฟเวอร์ HTTP
- ไม่มีตัวรับการเชื่อมต่อเครือข่ายสำหรับโปรเซสเซิร์ฟเวอร์ภายในเครื่อง
- ดีบักและพัฒนาได้ง่ายกว่า

**การส่งข้อมูลแบบ HTTP+SSE** (เลิกใช้ตั้งแต่
[MCP 2025-03-26](https://modelcontextprotocol.io/specification/2025-03-26/basic/transports#backwards-compatibility)):

- ต้องมีเซิร์ฟเวอร์ HTTP ที่มี SSE endpoint
- ตั้งค่าซับซ้อนขึ้น เนื่องจากต้องมีโครงสร้างพื้นฐานเว็บเซิร์ฟเวอร์
- มีข้อควรพิจารณาด้านความปลอดภัยเพิ่มเติมสำหรับ HTTP endpoint
- ปัจจุบัน Streamable HTTP เข้ามาแทนที่สำหรับกรณีใช้งานบนเว็บ

### สร้างเซิร์ฟเวอร์ด้วยการส่งข้อมูลแบบ stdio

ในการสร้างเซิร์ฟเวอร์ stdio เราต้อง:

1. **นำเข้าไลบรารีที่จำเป็น** - เราต้องใช้คอมโพเนนต์เซิร์ฟเวอร์ MCP และการส่งข้อมูลแบบ stdio
2. **สร้างอินสแตนซ์เซิร์ฟเวอร์** - กำหนดเซิร์ฟเวอร์พร้อมความสามารถต่าง ๆ
3. **กำหนดเครื่องมือ** - เพิ่มฟังก์ชันที่เราต้องการเปิดให้ใช้งาน
4. **ตั้งค่าการส่งข้อมูล** - กำหนดค่าการสื่อสารแบบ stdio
5. **เรียกใช้เซิร์ฟเวอร์** - เริ่มเซิร์ฟเวอร์และจัดการข้อความ

มาสร้างทีละขั้นตอนกัน:

### ขั้นตอนที่ 1: สร้างเซิร์ฟเวอร์ stdio พื้นฐาน

```python
import logging

from mcp.server import MCPServer

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create the server
server = MCPServer("example-stdio-server")

@server.tool()
def get_greeting(name: str) -> str:
    """Generate a personalized greeting"""
    return f"Hello, {name}! Welcome to MCP stdio server."

if __name__ == "__main__":
    # Run the server over the stdio transport
    server.run(transport="stdio")
```

### ขั้นตอนที่ 2: เพิ่มเครื่องมือเพิ่มเติม

เพิ่มฟังก์ชันเหล่านี้ใน `server.py` ก่อนบล็อก `if __name__ == "__main__"`
มิฉะนั้นเซิร์ฟเวอร์จะเริ่มทำงานก่อนที่จะลงทะเบียนฟังก์ชันเหล่านี้

```python
@server.tool()
def calculate_sum(a: int, b: int) -> int:
    """Calculate the sum of two numbers"""
    return a + b

@server.tool()
def calculate_product(a: int, b: int) -> int:
    """Calculate the product of two numbers"""
    return a * b

@server.tool()
def get_server_info() -> dict:
    """Get information about this MCP server"""
    return {
        "server_name": "example-stdio-server",
        "version": "1.0.0",
        "transport": "stdio",
        "capabilities": ["tools"]
    }
```

### ขั้นตอนที่ 3: เรียกใช้เซิร์ฟเวอร์

บันทึกโค้ดเป็น `server.py` แล้วเรียกใช้จากบรรทัดคำสั่ง:

```bash
python server.py
```

เซิร์ฟเวอร์จะเริ่มทำงานและรอรับอินพุตจาก stdin โดยสื่อสารผ่านข้อความ JSON-RPC บนการส่งข้อมูลแบบ stdio

### ขั้นตอนที่ 4: ทดสอบด้วย Inspector

คุณสามารถทดสอบเซิร์ฟเวอร์โดยใช้ MCP Inspector:

1. เริ่ม Inspector: `npx @modelcontextprotocol/inspector@2.18.0 python server.py`
2. เลือก **ยุคโปรโตคอลสมัยใหม่** แล้วเชื่อมต่อกับเซิร์ฟเวอร์ของคุณ
3. ทดสอบเครื่องมือที่คุณสร้าง

## ดีบักเซิร์ฟเวอร์ stdio ของคุณ

### ใช้ MCP Inspector

MCP Inspector เป็นเครื่องมือที่มีประโยชน์สำหรับดีบักและทดสอบเซิร์ฟเวอร์ MCP ต่อไปนี้คือวิธีใช้กับเซิร์ฟเวอร์ stdio ของคุณ:

1. **เรียกใช้ Inspector**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **เลือกโหมดโปรโตคอลสมัยใหม่แล้วเชื่อมต่อ**, จากนั้นทดสอบเซิร์ฟเวอร์ของคุณ:
   - ดูความสามารถของเซิร์ฟเวอร์
   - ทดสอบเครื่องมือด้วยพารามิเตอร์ที่แตกต่างกัน
   - ตรวจสอบข้อความ JSON-RPC
   - ดีบักปัญหาการเชื่อมต่อ

หาก registry ของ npm ไม่มี Inspector 2.18.0 ให้ดู
[ทางเลือกในการ build จากซอร์สของ CLI](../13-mcp-inspector/README.md#installation).

### ใช้ VS Code

Inspector เรียกใช้โปรเซสเซิร์ฟเวอร์ของตัวเอง การเปิดดีบักแยกต่างหากใน VS Code
จะเริ่มโปรเซสอีกตัวหนึ่ง ดังนั้น breakpoint ใน VS Code จะไม่ตรวจจับโปรเซสเซิร์ฟเวอร์ของ Inspector
ให้ใช้ล็อก stderr หรือเชื่อมต่อ debugger เข้ากับโปรเซสที่เรียกใช้โดย
ไคลเอ็นต์

### เคล็ดลับการดีบักที่พบบ่อย

- ใช้ `stderr` เพื่อบันทึกล็อก - ห้ามเขียนลงใน `stdout` เนื่องจากสงวนไว้สำหรับข้อความ MCP
- ตรวจสอบให้แน่ใจว่าข้อความ JSON-RPC ทั้งหมดคั่นด้วยอักขระขึ้นบรรทัดใหม่
- ทดสอบด้วยเครื่องมือง่าย ๆ ก่อนเพิ่มฟังก์ชันที่ซับซ้อน
- ใช้ Inspector เพื่อตรวจสอบรูปแบบข้อความ

<!-- markdownlint-disable-next-line MD033 -->
<a id="consuming-your-stdio-server-in-vs-code"></a>

## เชื่อมต่อเซิร์ฟเวอร์ stdio กับ Claude Desktop

เมื่อสร้างเซิร์ฟเวอร์ MCP stdio แล้ว คุณสามารถเชื่อมต่อกับ Claude Desktop
เป็นโฮสต์แยกต่างหากได้ หากไคลเอ็นต์ MCP รองรับเวอร์ชันโปรโตคอลของเซิร์ฟเวอร์
สำหรับ VS Code ที่ใช้ Copilot ให้ทำตาม
[บทเรียน VS Code](../04-vscode/README.md) แทน

### การกำหนดค่า

1. **เพิ่มรายการเซิร์ฟเวอร์ MCP** ลงใน `%APPDATA%\Claude\claude_desktop_config.json`
   (Windows) หรือ `~/Library/Application Support/Claude/claude_desktop_config.json`
   (Mac)สร้างไฟล์หากยังไม่มี และเก็บรายการเดิมไว้
   แทนที่พาธตัวอย่างด้วยพาธแบบสัมบูรณ์ไปยังเซิร์ฟเวอร์ของคุณ:

   ```json
   {
     "mcpServers": {
       "example-stdio-server": {
         "command": "python",
         "args": ["path/to/your/server.py"]
       }
     }
   }
   ```

   ตั้งค่า `command` เป็นไฟล์ปฏิบัติการ Python ในสภาพแวดล้อมที่คุณ
   ติดตั้งการขึ้นต่อกันของเซิร์ฟเวอร์แล้ว สำหรับพาธ Windows ให้ใส่ escape ให้เครื่องหมายแบ็กสแลช
   เป็น `\\` ใน JSON

2. **รีสตาร์ต Claude**: ปิดแล้วเปิด Claude อีกครั้งเพื่อโหลดการกำหนดค่าเซิร์ฟเวอร์ใหม่

3. **ทดสอบการเชื่อมต่อ**: เริ่มการสนทนากับ Claude แล้วลองใช้เครื่องมือของเซิร์ฟเวอร์:
   - "ช่วยทักทายฉันด้วยเครื่องมือทักทายได้ไหม"
   - "คำนวณผลบวกของ 15 กับ 27"
   - "ข้อมูลเซิร์ฟเวอร์คืออะไร"

### ตัวอย่างเซิร์ฟเวอร์ stdio ด้วย TypeScript

โซลูชัน [TypeScript](solution/typescript/README.md) ที่เช็กอินไว้ใช้เครื่องมือทั้งสี่รายการนี้ จุดเริ่มต้นฉบับสมบูรณ์คือ:

```typescript
#!/usr/bin/env node
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "example-stdio-server", version: "1.0.0" });
  const numbers = z.object({
    a: z.number().describe("First number"),
    b: z.number().describe("Second number"),
  });
  server.registerTool("add", { description: "Add two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} + ${b} = ${a + b}` }] }));
  server.registerTool("multiply", { description: "Multiply two numbers", inputSchema: numbers },
    async ({ a, b }) => ({ content: [{ type: "text", text: `${a} * ${b} = ${a * b}` }] }));
  server.registerTool("get_greeting", {
    description: "Generate a personalized greeting",
    inputSchema: z.object({ name: z.string() }),
  }, async ({ name }) => ({
    content: [{ type: "text", text: `Hello, ${name}! Welcome to the MCP stdio server.` }],
  }));
  server.registerTool("get_server_info", { description: "Get information about this server" }, async () => ({
    content: [{ type: "text", text: JSON.stringify({
      server_name: "example-stdio-server",
      version: "1.0.0",
      transport: "stdio",
      protocol: "2026-07-28",
    }) }],
  }));
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("MCP server serving modern stdio (2026-07-28)");
```

### ตัวอย่างเซิร์ฟเวอร์ stdio ด้วย .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);

builder.Logging.AddConsole(options => options.LogToStandardErrorThreshold = LogLevel.Trace);

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithTools<Tools>();

var app = builder.Build();
await app.RunAsync();

[McpServerToolType]
public class Tools
{
    [McpServerTool, Description("Get a personalized greeting")]
    public string GetGreeting(string name)
    {
        return $"Hello, {name}! Welcome to MCP stdio server.";
    }

    [McpServerTool, Description("Calculate the sum of two numbers")]
    public int CalculateSum(int a, int b)
    {
        return a + b;
    }
}
```

## สรุป

ในบทเรียนฉบับปรับปรุงนี้ คุณได้เรียนรู้วิธี:

- สร้างเซิร์ฟเวอร์ MCP ภายในเครื่องโดยใช้ **การส่งข้อมูลแบบ stdio**
- แยกความแตกต่างระหว่างการส่งข้อมูล HTTP+SSE ที่เลิกใช้แล้ว กับ stdio และ Streamable HTTP
- สร้างเครื่องมือที่ไคลเอ็นต์ MCP เรียกใช้ได้
- ดีบักเซิร์ฟเวอร์โดยใช้ MCP Inspector
- ผสานเซิร์ฟเวอร์ stdio เข้ากับ VS Code และ Claude

stdio ช่วยให้โปรเซสลูกภายในเครื่องไม่ต้องเปิดตัวรับการเชื่อมต่อ HTTP แต่ไม่ได้
ใช้แทนการให้สิทธิ์ การออกแบบเครื่องมืออย่างปลอดภัย หรือการส่งข้อมูล HTTP สมัยใหม่สำหรับ
การติดตั้งใช้งานระยะไกล


## แบบฝึกหัด: ทดสอบเซิร์ฟเวอร์ stdio

เมื่อสร้างเซิร์ฟเวอร์ stdio แล้ว มาทดสอบกันเพื่อให้แน่ใจว่าทำงานได้อย่างถูกต้อง

### ข้อกำหนดเบื้องต้น

1. ต้องมี Node.js และ npm สำหรับ Inspector 2.18.0
2. บันทึกโค้ดเซิร์ฟเวอร์เป็น `server.py`.

### ทดสอบด้วย Inspector

1. **เริ่ม Inspector พร้อมเซิร์ฟเวอร์ของคุณ**:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0 python server.py
   ```

2. **เปิดเว็บอินเทอร์เฟซ**, เลือกโหมดโปรโตคอลสมัยใหม่ แล้วเชื่อมต่อ

3. **ทดสอบเครื่องมือ**: 
   - ลองใช้เครื่องมือ `get_greeting` ด้วยชื่อที่แตกต่างกัน
   - ทดสอบเครื่องมือ `calculate_sum` ด้วยตัวเลขหลายค่า
   - เรียกใช้เครื่องมือ `get_server_info` เพื่อดูข้อมูลเมตาของเซิร์ฟเวอร์

4. **ตรวจสอบการสื่อสาร**: Inspector จะแสดงข้อความ JSON-RPC ที่แลกเปลี่ยนระหว่างไคลเอ็นต์กับเซิร์ฟเวอร์

### สิ่งที่ควรเห็น

เมื่อเซิร์ฟเวอร์เริ่มทำงานอย่างถูกต้อง คุณควรเห็น:
- รายการความสามารถของเซิร์ฟเวอร์ใน Inspector
- เครื่องมือที่พร้อมสำหรับการทดสอบ
- การแลกเปลี่ยนข้อความ JSON-RPC ที่สำเร็จ
- การตอบกลับจากเครื่องมือที่แสดงในอินเทอร์เฟซ

### ปัญหาที่พบบ่อยและวิธีแก้ไข

**เซิร์ฟเวอร์เริ่มทำงานไม่ได้:**
- ตรวจสอบว่าติดตั้งการขึ้นต่อกันทั้งหมดแล้ว: `pip install "mcp[cli]>=2.3.0,<3"`
- ตรวจสอบไวยากรณ์และการเยื้องของ Python
- ค้นหาข้อความแสดงข้อผิดพลาดในคอนโซล

**ไม่พบเครื่องมือ:**
- ตรวจสอบว่ามี decorator `@server.tool()` อยู่
- ตรวจสอบว่ากำหนดฟังก์ชันเครื่องมือก่อน `main()`
- ตรวจสอบว่ากำหนดค่าเซิร์ฟเวอร์อย่างถูกต้อง

**ปัญหาการเชื่อมต่อ:**
- ตรวจสอบว่าเซิร์ฟเวอร์ใช้การส่งข้อมูลแบบ stdio อย่างถูกต้อง
- ตรวจสอบว่าไม่มีโปรเซสอื่นรบกวน
- ตรวจสอบไวยากรณ์คำสั่ง Inspector

## งานที่มอบหมาย

เพิ่มเครื่องมือภายในเครื่องลงในเซิร์ฟเวอร์ แล้วทดสอบด้วยอินพุตหลายรูปแบบ หาก
คุณเลือกเรียกใช้ API ภายนอก หลีกเลี่ยงการส่งข้อมูลที่ละเอียดอ่อน และถือว่า
การตอบกลับนั้นไม่น่าเชื่อถือ
## โซลูชัน

[โซลูชัน](./solution/README.md) นี่คือตัวอย่างโซลูชันพร้อมโค้ดที่ใช้งานได้

## ประเด็นสำคัญ

ประเด็นสำคัญจากบทนี้มีดังต่อไปนี้:

- การส่งข้อมูลแบบ stdio เป็นกลไกที่แนะนำสำหรับเซิร์ฟเวอร์ MCP ภายในเครื่อง
- การส่งข้อมูลแบบ stdio ช่วยให้เซิร์ฟเวอร์ MCP และไคลเอ็นต์สื่อสารกันได้อย่างราบรื่นผ่านสตรีมอินพุตและเอาต์พุตมาตรฐาน
- คุณสามารถใช้ทั้ง Inspector และ Visual Studio Code เพื่อใช้งานเซิร์ฟเวอร์ stdio ได้โดยตรง ทำให้การดีบักและการผสานรวมทำได้ง่าย

## ตรวจสอบความเข้าใจ

เซิร์ฟเวอร์ stdio ควรเขียนบันทึกการวินิจฉัยไว้ที่ใด ใช้ stderr ส่วน stdout ใช้ส่ง
ข้อความ MCP ไปยังไคลเอ็นต์

## ตัวอย่าง 

- [เครื่องคิดเลข Java](../samples/java/calculator/README.md)
- [เครื่องคิดเลข .NET](../../../../03-GettingStarted/samples/csharp)
- [เครื่องคิดเลข JavaScript](../samples/javascript/README.md)
- [เครื่องคิดเลข TypeScript](../samples/typescript/README.md)
- [เครื่องคิดเลข Python](../../../../03-GettingStarted/samples/python) 

## เรียนรู้ต่อไป

เมื่อเรียนรู้วิธีสร้างเซิร์ฟเวอร์ MCP ด้วยการส่งข้อมูลแบบ stdio แล้ว คุณสามารถศึกษาเรื่องขั้นสูงเพิ่มเติมได้:

- **ถัดไป**: [การสตรีม HTTP ด้วย MCP (Streamable HTTP)](../06-http-streaming/README.md) - เรียนรู้เกี่ยวกับกลไกการส่งข้อมูลอีกแบบที่รองรับสำหรับเซิร์ฟเวอร์ระยะไกล
- **ขั้นสูง**: [แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยของ MCP](../../02-Security/README.md) - นำระบบรักษาความปลอดภัยมาใช้ในเซิร์ฟเวอร์ MCP ของคุณ
- **การใช้งานจริง**: [กลยุทธ์การติดตั้งใช้งาน](../09-deployment/README.md) - ติดตั้งเซิร์ฟเวอร์ของคุณเพื่อใช้งานจริง

## แหล่งข้อมูลเพิ่มเติม

- [SSE](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events)
- [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - ข้อกำหนดปัจจุบัน
- [เอกสาร MCP SDK](https://github.com/modelcontextprotocol) - เอกสารอ้างอิง SDK สำหรับทุกภาษา
- [ตัวอย่างจากชุมชน](../../06-CommunityContributions/README.md) - ตัวอย่างเซิร์ฟเวอร์เพิ่มเติมจากชุมชน

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
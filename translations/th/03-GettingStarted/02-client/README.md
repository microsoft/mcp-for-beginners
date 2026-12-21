# การสร้างไคลเอนต์

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ระดับเริ่มต้น **เวลาโดยประมาณ:** 45–90 นาที ไม่รวมเวลาตั้งค่า
**ข้อกำหนดเบื้องต้น:** [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md).

**เส้นทางการเรียนรู้:** [ก่อนหน้า: เซิร์ฟเวอร์แรก](../01-first-server/README.md) |
[ถัดไป: ไคลเอนต์ที่ใช้ LLM](../03-llm-client/README.md).

ไคลเอนต์คือแอปพลิเคชันหรือสคริปต์ที่กำหนดขึ้นเอง ซึ่งสื่อสารกับ MCP Server โดยตรงเพื่อร้องขอทรัพยากร เครื่องมือ และพรอมต์ ต่างจากการใช้เครื่องมือตรวจสอบซึ่งมีอินเทอร์เฟซแบบกราฟิกสำหรับโต้ตอบกับเซิร์ฟเวอร์ การเขียนไคลเอนต์ของคุณเองช่วยให้โต้ตอบแบบเขียนโปรแกรมและทำงานอัตโนมัติได้ นักพัฒนาจึงสามารถผสานความสามารถของ MCP เข้ากับเวิร์กโฟลว์ของตน ทำงานต่าง ๆ โดยอัตโนมัติ และสร้างโซลูชันแบบกำหนดเองให้ตรงกับความต้องการเฉพาะได้

## ภาพรวม

บทเรียนนี้จะแนะนำแนวคิดเรื่องไคลเอนต์ในระบบนิเวศของ Model Context Protocol (MCP) คุณจะได้เรียนรู้วิธีเขียนไคลเอนต์ของตนเองและเชื่อมต่อกับ MCP Server

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- เข้าใจว่าไคลเอนต์ทำอะไรได้บ้าง
- เขียนไคลเอนต์ของคุณเอง
- เชื่อมต่อและทดสอบไคลเอนต์กับ MCP server เพื่อให้แน่ใจว่าเซิร์ฟเวอร์ทำงานตามที่คาดไว้

## การเขียนไคลเอนต์ต้องทำอะไรบ้าง

การเขียนไคลเอนต์ต้องทำสิ่งต่อไปนี้:

- **นำเข้าไลบรารีที่ถูกต้อง**. คุณจะใช้ไลบรารีเดียวกับก่อนหน้านี้ แต่ใช้โครงสร้างประกอบคนละแบบ
- **สร้างอินสแตนซ์ไคลเอนต์**. ขั้นตอนนี้เกี่ยวข้องกับการสร้างอินสแตนซ์ไคลเอนต์และเชื่อมต่อกับวิธีการขนส่งที่เลือก
- **ตัดสินใจว่าจะระบุรายการทรัพยากรใด**. MCP server ของคุณมีทรัพยากร เครื่องมือ และพรอมต์ คุณต้องตัดสินใจว่าจะระบุรายการใด
- **ผสานไคลเอนต์เข้ากับแอปพลิเคชันโฮสต์**. เมื่อทราบความสามารถของเซิร์ฟเวอร์แล้ว คุณต้องผสานเซิร์ฟเวอร์เข้ากับแอปพลิเคชันโฮสต์ เพื่อให้เมื่อผู้ใช้พิมพ์พรอมต์หรือคำสั่งอื่น ฟีเจอร์ที่เกี่ยวข้องของเซิร์ฟเวอร์จะถูกเรียกใช้งาน

เมื่อเข้าใจภาพรวมแล้วว่าเรากำลังจะทำอะไร ต่อไปมาดูตัวอย่างกัน

### คำขอใดมาก่อน

ใน `2026-07-28` ไม่มี `initialize` การจับมือเชื่อมต่อ และไม่มีการเรียกครั้งแรกที่บังคับ
ทุกคำขอจะระบุเวอร์ชันของโปรโตคอลและความสามารถของไคลเอนต์ไว้ใน `_meta`,
ดังนั้นคำขอทั้งสองแบบต่อไปนี้จึงใช้เป็นคำขอแรกได้:

| คำขอแรก | เมื่อไคลเอนต์เลือกใช้วิธีนี้ | สิ่งที่เซิร์ฟเวอร์ตอบกลับ |
| --- | --- | --- |
| `server/discover` | ไคลเอนต์ต้องการทราบเวอร์ชันที่รองรับและความสามารถของเซิร์ฟเวอร์ก่อนทำอย่างอื่น | `supportedVersions`ความสามารถและข้อมูลเซิร์ฟเวอร์ |
| `tools/list` (หรือคำขอทั่วไปอื่นใด) | ไคลเอนต์ทราบเวอร์ชันที่ต้องการอยู่แล้ว | ผลลัพธ์ทั่วไป หรือ `-32022` พร้อมเวอร์ชันที่รองรับ หากระบุเวอร์ชันไม่ถูกต้อง |

เซิร์ฟเวอร์ต้องรองรับ `server/discover`; ไคลเอนต์อาจเรียกใช้ก็ได้ ตัวอย่างหลายรายการด้านล่างเริ่มจากการค้นหาข้อมูล ซึ่งเป็นทางเลือกของไคลเอนต์เหล่านั้น ไม่ใช่กฎของ
โปรโตคอล ตัวอย่างด้านล่างบางรายการเริ่มจากการค้นหาข้อมูล นั่นเป็นทางเลือกของไคลเอนต์เหล่านั้น ไม่ใช่
กฎของโปรโตคอล ขั้นตอน `first-request-without-discovery` ขั้นตอน
[บันทึกการสื่อสารผ่านสาย 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) แสดงให้เห็นว่า
ลำดับอีกแบบหนึ่งก็ใช้ได้กับเซิร์ฟเวอร์จริง

หากต้องการฝึกเพิ่มเติมกับโค้ดในเครื่องและสิทธิ์ของโปรเซส ลองทำ
[แบบฝึกหัดค้นหาโค้ดด้วย Python stdio](./solution/python/code-lookup/README.md).
แบบฝึกหัดนี้ใช้คลังโค้ดชั่วคราวและไม่ต้องใช้โมเดลหรือบัญชีคลาวด์

### ตัวอย่างไคลเอนต์

มาดูตัวอย่างไคลเอนต์นี้กัน:

### TypeScript

ไคลเอนต์ฉบับสมบูรณ์นี้ทำงานจาก `solution/typescript` หลังจาก `npm ci` และ `npm run build`:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);

// List prompts
const prompts = await client.listPrompts();

// Get a prompt
const prompt = await client.getPrompt({
  name: "review-code",
  arguments: {
    code: "console.log(\"hello\");"
  }
});

console.log("Prompt: ", prompt.messages[0].content);

// List resources
const resources = await client.listResources();
for(let resource in resources.resources) {
  console.log("Resource: ", resource);
}

// List resource templates
const templates = await client.listResourceTemplates();
for(let template of templates.resourceTemplates) {
  console.log("Resource template: ", template.name);
}

// Read a resource
const resource = await client.readResource({
  uri: "greeting://hello"
});
const content = resource.contents[0];
console.log("Resource: ", "text" in content ? content.text : content.blob);

// Call a tool
const result = await client.callTool({
  name: "add",
  arguments: {
    a: 1,
    b: 8
  }
});

console.log("Tool result: ", result);

await client.close();
```

ไคลเอนต์ที่รวมไว้ในคลังโค้ด `for...in` ลูปจะแสดงดัชนีทรัพยากร ไม่ใช่ชื่อทรัพยากร
หากเซิร์ฟเวอร์ไม่มีทรัพยากรที่เป็นรูปธรรมอยู่ในรายการ ก็จะไม่แสดงดัชนีทรัพยากรใด ๆ
ส่วนเทมเพลตจะแสดงแยกต่างหาก

## แบบฝึกหัด: การเขียนไคลเอนต์

ดังที่กล่าวไว้ข้างต้น เรามาอธิบายโค้ดอย่างละเอียดกัน และหากต้องการก็เขียนโค้ดตามไปพร้อมกันได้เลย
เลือกหนึ่งภาษา โค้ดตัวอย่างต่อไปนี้ต่อยอดจากกัน สำหรับ Python ให้วางโค้ดแสดงรายการและเรียกใช้งานไว้ภายใน
บล็อกที่เชื่อมต่อแล้ว ก่อนออกจากบล็อก ไฟล์โซลูชันที่ลิงก์ไว้มีไฟล์ฉบับสมบูรณ์ `async with`
บล็อก

### -1- นำเข้าไลบรารี

นำเข้าไลบรารีไคลเอนต์และการขนส่ง สำหรับ **stdio**, ไคลเอนต์จะเปิดใช้
เซิร์ฟเวอร์ในเครื่อง และแลกเปลี่ยนข้อความผ่านอินพุตและเอาต์พุตมาตรฐานของเซิร์ฟเวอร์
สำหรับเซิร์ฟเวอร์ที่โฮสต์แยกต่างหาก โปรดดู
[Streamable HTTP](../06-http-streaming/README.md). การขนส่ง HTTP+SSE
แบบเก่าถูกเลิกใช้แล้ว อย่านำไปใช้กับการติดตั้งใช้งานใหม่

#### TypeScript

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
```

#### Python

```python
from mcp import Client, StdioServerParameters
```

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
```

#### Java

สำหรับ Java คุณจะสร้างไคลเอนต์ที่เชื่อมต่อกับ MCP server จากแบบฝึกหัดก่อนหน้า โดยใช้โครงสร้างโปรเจกต์ Java Spring Boot เดิมจาก [เริ่มต้นใช้งาน MCP Server](../../../../03-GettingStarted/01-first-server/solution/java)ให้สร้างคลาส Java ใหม่ชื่อ `SDKClient` ในโฟลเดอร์ `src/main/java/com/microsoft/mcp/sample/client/` แล้วเพิ่มคำสั่งนำเข้าต่อไปนี้:

```java
import java.util.Map;
import io.modelcontextprotocol.modern.client.McpClient;
import io.modelcontextprotocol.modern.client.transport.HttpClientMcpTransport;
import io.modelcontextprotocol.modern.client.transport.McpClientTransport;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.ListToolsResult;
```

#### Rust

คุณต้องเพิ่ม dependency ต่อไปนี้ลงในไฟล์ `Cargo.toml` ของคุณ

```toml
[package]
name = "calculator-client"
version = "0.1.0"
edition = "2024"

[dependencies]
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

จากนั้น คุณสามารถนำเข้าไลบรารีที่จำเป็นในโค้ดไคลเอนต์ได้

```rust
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use tokio::process::Command;
```

ต่อไปมาดูการสร้างอินสแตนซ์กัน

### -2- สร้างอินสแตนซ์ไคลเอนต์และการขนส่ง

เราต้องสร้างอินสแตนซ์ของการขนส่งและอินสแตนซ์ของไคลเอนต์:

#### TypeScript

ระบุ revision อย่างชัดเจน `connect()` ดำเนินการ `server/discover`; หากเซิร์ฟเวอร์ไม่รองรับเวอร์ชันนี้ ระบบจะล้มเหลวแทนที่จะลดเวอร์ชันลงโดยไม่แจ้งให้ทราบ

```typescript
const transport = new StdioClientTransport({
  command: "node",
  args: ["./build/index.js"]
});

const client = new Client(
  {
    name: "example-client",
    version: "1.0.0"
  },
  { versionNegotiation: { mode: { pin: "2026-07-28" } } }
);

await client.connect(transport);
```

#### Python

```python
from mcp.types import DiscoverResult
import asyncio
from pathlib import Path
import sys
from mcp import Client, StdioServerParameters

async def main() -> None:
    parameters = StdioServerParameters(
        command=sys.executable, args=[str(Path(__file__).with_name("server.py"))],
    )
    async with Client(parameters, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        print(discovery.supported_versions)

if __name__ == "__main__":
    asyncio.run(main())
```

ในตัวอย่างนี้ `StdioServerParameters` ใช้ระบุโปรเซสของเซิร์ฟเวอร์
`main` เชื่อมต่อไคลเอนต์ ส่งคำขอค้นหาข้อมูล และตรวจสอบการตอบกลับ
พร้อมนำความสามารถที่เซิร์ฟเวอร์ประกาศไว้มาใช้ จุดเริ่มต้นจะทำงาน `main`
ด้วย `asyncio.run`.

#### .NET

```csharp
using Microsoft.Extensions.Configuration;
using Microsoft.Extensions.Hosting;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var builder = Host.CreateApplicationBuilder(args);

builder.Configuration
    .AddEnvironmentVariables()
    .AddUserSecrets<Program>();

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- นำเข้าไลบรารีที่จำเป็น
- สร้างการขนส่ง stdio และสร้างไคลเอนต์ `mcpClient`ซึ่งเราจะใช้เพื่อแสดงรายการและเรียกใช้ฟีเจอร์ต่าง ๆ บน MCP Server

อาร์กิวเมนต์นี้ชี้ไปยัง DLL ของเซิร์ฟเวอร์ที่คอมไพล์แล้ว ให้บิลด์
[โปรเจกต์เซิร์ฟเวอร์ที่อยู่ข้างเคียง](./solution/server/README.md) ก่อนเรียกใช้ไคลเอนต์นี้

#### Java

```java
public class SDKClient {
    
    public static void main(String[] args) {
        var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
        new SDKClient(transport).run();
    }
    
    private final McpClientTransport transport;

    public SDKClient(McpClientTransport transport) {
        this.transport = transport;
    }

    public void run() {
        var client = McpClient.sync(this.transport).build();
        System.out.println("Server = " + client.discover());
        
        // Your client logic goes here
    }
}
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- สร้างเมธอดหลักที่ตั้งค่าการขนส่ง Streamable HTTP ซึ่งชี้ไปยัง `http://localhost:8080`; การขนส่งนี้สื่อสารกับ MCP endpoint เริ่มต้นของเซิร์ฟเวอร์ `/mcp`.
- สร้างคลาสไคลเอนต์ที่รับการขนส่งเป็นพารามิเตอร์ของ constructor
- สร้างไคลเอนต์แบบซิงโครนัสจากแพ็กเกจ `io.modelcontextprotocol.modern` ของ SDK ทางการ แล้วค้นหาข้อมูล `2026-07-28`.
- ใช้ `HttpClientMcpTransport` สำหรับการขนส่ง Streamable HTTP ในแต่ละคำขอ โดยไม่ใช้การเริ่มต้นระบบแบบเก่าหรือเซสชันโปรโตคอล

#### Rust

ไคลเอนต์ Rust ที่รวมไว้ในคลังโค้ดจะเริ่มเซิร์ฟเวอร์จาก `03-GettingStarted/01-first-server/solution/rust`ไคลเอนต์นี้ใช้การค้นหาข้อมูลโดยมี `2026-07-28` เป็นเวอร์ชันเดียวที่ต้องการ

```rust
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .join("../../../01-first-server/solution/rust");

    let client = ClientConfig::default()
        .with_protocol_version(ProtocolVersion::V_2026_07_28)
        .serve_with_lifecycle(
            TokioChildProcess::new(Command::new("cargo").configure(|cmd| {
                cmd.args(["run", "--quiet", "--locked"])
                    .current_dir(server_dir);
            }))
            .map_err(RmcpError::transport_creation::<TokioChildProcess>)?,
            ClientLifecycleMode::Discover {
                preferred_versions: vec![ProtocolVersion::V_2026_07_28],
            },
        )
        .await?;

    // Discovery has completed; later requests carry their own protocol context.

    // TODO: List tools

    // TODO: Call add tool with arguments = {"a": 3, "b": 2}

    client.cancel().await?;
    Ok(())
}
```

### -3- แสดงรายการฟีเจอร์ของเซิร์ฟเวอร์

ตอนนี้เรามีไคลเอนต์ที่เชื่อมต่อได้เมื่อเรียกใช้โปรแกรมแล้ว อย่างไรก็ตาม ไคลเอนต์ยังไม่ได้แสดงรายการฟีเจอร์ของเซิร์ฟเวอร์ มาทำขั้นตอนนั้นต่อกันเลย:

#### TypeScript

ตรวจสอบฟีเจอร์ที่เซิร์ฟเวอร์ประกาศไว้:

```typescript
const tools = await client.listTools();
const resources = await client.listResources();
const templates = await client.listResourceTemplates();
const prompts = await client.listPrompts();
```

#### Python

```python
# Inside the connected Client block:
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
print([tool.name for tool in tools.tools])
templates = await client.list_resource_templates()
print([template.uri_template for template in templates.resource_templates])
```

ตรงนี้เราจะแสดงรายการทรัพยากรที่มี `list_resources()` และเครื่องมือ `list_tools` แล้วพิมพ์รายการเหล่านั้นออกมา

#### .NET

```csharp
Console.WriteLine("Listing tools");
var tools = await mcpClient.ListToolsAsync();
foreach (var tool in tools)
{
    Console.WriteLine($"Connected to server with tools: {tool.Name}");
}
```

ด้านบนเป็นตัวอย่างวิธีแสดงรายการเครื่องมือบนเซิร์ฟเวอร์ จากนั้นเราจะพิมพ์ชื่อของเครื่องมือแต่ละรายการออกมา

#### Java

```java
// List and demonstrate tools
ListToolsResult toolsList = client.tools().list();
System.out.println("Available Tools = " + toolsList);
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- เรียก `client.tools().list()` เพื่อรับเครื่องมือของเซิร์ฟเวอร์
- ได้รับ `ListToolsResult` ซึ่งมีข้อมูลเกี่ยวกับเครื่องมือทั้งหมด รวมถึงชื่อ คำอธิบาย และสคีมาอินพุต

โปรโตคอลไม่ได้กำหนด `ping`ไว้อีกต่อไป หากต้องการตรวจสอบการรองรับเวอร์ชันหรือความสามารถ ให้เรียก `server/discover`.

เยี่ยมเลย ตอนนี้เราเก็บข้อมูลฟีเจอร์ทั้งหมดไว้แล้ว คำถามคือเราจะใช้ฟีเจอร์เหล่านี้เมื่อใด ไคลเอนต์นี้ค่อนข้างเรียบง่าย กล่าวคือเราต้องเรียกใช้ฟีเจอร์เหล่านั้นเองอย่างชัดเจนเมื่อต้องการ ในบทถัดไป เราจะสร้างไคลเอนต์ที่ซับซ้อนขึ้น ซึ่งเข้าถึงโมเดลภาษาขนาดใหญ่ของตนเอง หรือ LLM ได้ แต่ตอนนี้มาดูกันว่าเราจะเรียกใช้ฟีเจอร์บนเซิร์ฟเวอร์ได้อย่างไร:

#### Rust

ในฟังก์ชัน `main` หลังจากเชื่อมต่อไคลเอนต์แล้ว ให้อ่านข้อมูลเซิร์ฟเวอร์และแสดงรายการฟีเจอร์บางส่วน ไม่มี `initialize` การจับมือเชื่อมต่อ แต่ละคำขอมีข้อมูลเมตาของโปรโตคอลเป็นของตัวเอง

```rust
let server_info = client.peer_info();
println!("Server info: {:?}", server_info);

// List tools
let tools = client.list_tools(Default::default()).await?;
println!("Available tools: {:?}", tools);
```

### -4- เรียกใช้ฟีเจอร์

ในการเรียกใช้ฟีเจอร์ เราต้องระบุอาร์กิวเมนต์ให้ถูกต้อง และในบางกรณีก็ต้องระบุชื่อสิ่งที่เราต้องการเรียกใช้ด้วย

#### TypeScript

อ่านข้อความทักทาย รับพรอมต์สำหรับการตรวจสอบ และเรียกใช้การบวก:

```typescript
const resource = await client.readResource({ uri: "greeting://Ada" });
const prompt = await client.getPrompt({ name: "review-code", arguments: { code: "const x = 1;" } });
const result = await client.callTool({ name: "add", arguments: { a: 1, b: 8 } });
console.log(resource.contents, prompt.messages, result.content);
await client.close();
```

#### Python

```python
from mcp.types import TextResourceContents

resource = await client.read_resource("greeting://World")
for content in resource.contents:
    if isinstance(content, TextResourceContents):
        print(content.text)
result = await client.call_tool("add", {"a": 1, "b": 7})
if result.is_error:
    raise RuntimeError(str(result.content))
print(result.structured_content)
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- เรียกใช้ทรัพยากรชื่อ `greeting` โดยใช้ `read_resource`.
- เรียกใช้เครื่องมือชื่อ `add` โดยใช้ `call_tool`.

#### .NET

1. มาเพิ่มโค้ดสำหรับเรียกใช้เครื่องมือกัน:

  ```csharp
  var result = await mcpClient.CallToolAsync(
      "add",
      new Dictionary<string, object?>() { ["a"] = 1, ["b"] = 3  },
      cancellationToken:CancellationToken.None);
  ```

1. สำหรับพิมพ์ผลลัพธ์ออกมา ให้ใช้โค้ดต่อไปนี้จัดการ:

  ```csharp
  Console.WriteLine("Result: " + ((TextContentBlock)result.Content[0]).Text);
  // Result: Sum 4
  ```

#### Java

```java
// Call various calculator tools
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
System.out.println("Add Result = " + resultAdd);

CallToolResult resultSubtract = client.tool("subtract").arguments(Map.of("a", 10.0, "b", 4.0)).call();
System.out.println("Subtract Result = " + resultSubtract);

CallToolResult resultMultiply = client.tool("multiply").arguments(Map.of("a", 6.0, "b", 7.0)).call();
System.out.println("Multiply Result = " + resultMultiply);

CallToolResult resultDivide = client.tool("divide").arguments(Map.of("a", 20.0, "b", 4.0)).call();
System.out.println("Divide Result = " + resultDivide);

CallToolResult resultHelp = client.tool("help").arguments(Map.of()).call();
System.out.println("Help = " + resultHelp);
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- เรียกใช้เครื่องมือเครื่องคิดเลขโดยใช้ `client.tool(...).arguments(...).call()` builder ของ SDK รุ่นใหม่
- การเรียกใช้เครื่องมือแต่ละครั้งจะระบุชื่อเครื่องมือและ `Map` ของอาร์กิวเมนต์ที่เครื่องมือนั้นต้องการ
- เครื่องมือของเซิร์ฟเวอร์คาดหวังชื่อพารามิเตอร์ที่เฉพาะเจาะจง (เช่น "a", "b" สำหรับการดำเนินการทางคณิตศาสตร์).
- ผลลัพธ์จะส่งกลับมาเป็น `CallToolResult` ออบเจ็กต์ที่มีการตอบกลับจากเซิร์ฟเวอร์

#### Rust

```rust
// Call add tool with arguments = {"a": 3, "b": 2}
let a = 3;
let b = 2;
let tool_result = client
    .call_tool(
        CallToolRequestParams::new("add").with_arguments(
            serde_json::json!({ "a": a, "b": b })
                .as_object()
                .cloned()
                .unwrap_or_default(),
        ),
    )
    .await?;
println!("Result of {:?} + {:?}: {:?}", a, b, tool_result);
```

### -5- เรียกใช้ไคลเอนต์

เมื่อต้องการเรียกใช้ไคลเอนต์ ให้พิมพ์คำสั่งต่อไปนี้ในเทอร์มินัล:

#### TypeScript

จาก `solution/typescript`ให้เรียกใช้:

```sh
npm ci
npm run build
npm run client
```

ไคลเอนต์จะเริ่ม `build/index.js` เซิร์ฟเวอร์ที่อยู่ข้างเคียง ไม่จำเป็นต้องเปิดเทอร์มินัลเซิร์ฟเวอร์แยกต่างหาก

#### Python

จาก `solution/python`ให้ทำตาม
[คำแนะนำการตั้งค่า](./solution/python/README.md)จากนั้นเรียกใช้:

```sh
python client.py
```

#### .NET

บิลด์ [โปรเจกต์เซิร์ฟเวอร์ที่อยู่ข้างเคียง](./solution/server/README.md)แล้วเรียกใช้
ไคลเอนต์จาก `solution/dotnet`:

```sh
dotnet run
```

#### Java

ก่อนอื่น ตรวจสอบให้แน่ใจว่า MCP server ทำงานอยู่ที่ `http://localhost:8080`จากนั้นเรียกใช้ไคลเอนต์:

```bash
# Build you project
./mvnw clean compile

# Run the client
./mvnw exec:java -Dexec.mainClass="com.microsoft.mcp.sample.client.SDKClient"
```

อีกทางเลือกหนึ่ง คุณสามารถเรียกใช้โปรเจกต์ไคลเอนต์ฉบับสมบูรณ์ที่ให้ไว้ในโฟลเดอร์โซลูชันได้ `03-GettingStarted\02-client\solution\java`:

```bash
# Navigate to the solution directory
cd 03-GettingStarted/02-client/solution/java

# Build and run the JAR
./mvnw clean package
java -jar target/calculator-client-0.0.1-SNAPSHOT.jar
```

#### Rust

จาก `solution/rust`ให้ทำตาม
[คู่มือการตั้งค่า Rust](./solution/rust/README.md)จากนั้นเรียกใช้:

```bash
cargo fmt
cargo run
```

## งานที่มอบหมาย

ในงานนี้ คุณจะนำสิ่งที่ได้เรียนรู้เกี่ยวกับการสร้างไคลเอนต์มาใช้สร้างไคลเอนต์ของคุณเอง

นี่คือเซิร์ฟเวอร์ที่คุณใช้เรียกผ่านโค้ดไคลเอนต์ได้ ลองเพิ่มฟีเจอร์ให้เซิร์ฟเวอร์เพื่อทำให้มีประโยชน์ยิ่งขึ้น

### TypeScript

ใช้เซิร์ฟเวอร์ปัจจุบันนี้ทำงานที่มอบหมาย เพิ่มเครื่องมืออีกหนึ่งรายการ แล้วขยายไคลเอนต์ที่ระบุเวอร์ชันไว้ให้เรียกใช้เครื่องมือนั้นได้:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b


# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


if __name__ == "__main__":
    mcp.run()
```

### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

ดูตัวอย่างอย่างเป็นทางการสำหรับการเพิ่ม [พรอมต์](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Prompts) และ [ทรัพยากร](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/samples/EverythingServer.Core/Resources).

นอกจากนี้ ดูลิงก์นี้เพื่อเรียนรู้วิธีเรียกใช้ [พรอมต์และทรัพยากร](https://github.com/modelcontextprotocol/csharp-sdk/tree/main/src/ModelContextProtocol.Core/Client).

### Rust

ใน [ส่วนก่อนหน้า](../../../../03-GettingStarted/01-first-server)คุณได้เรียนรู้วิธีสร้าง MCP server อย่างง่ายด้วย Rust แล้ว คุณสามารถต่อยอดจากงานนั้น หรือดูลิงก์นี้เพื่อดูตัวอย่าง MCP server ที่พัฒนาด้วย Rust เพิ่มเติม: [ตัวอย่าง MCP Server](https://github.com/modelcontextprotocol/rust-sdk/tree/main/examples/servers)

## โซลูชัน

ใน **โฟลเดอร์โซลูชัน** มีไคลเอนต์สำหรับแต่ละภาษา บางตัวจะเปิดใช้
เซิร์ฟเวอร์ในเครื่อง ส่วนไคลเอนต์ Java จะเชื่อมต่อกับเซิร์ฟเวอร์ที่ทำงานแยกต่างหาก
ความสามารถและขั้นตอนการตั้งค่าแตกต่างกัน โปรดทำตาม README สำหรับภาษาที่คุณเลือก

### 📁 โครงสร้างโซลูชัน

เลือกภาษาใน [ดัชนีโซลูชัน](./solution/README.md). แต่ละโซลูชันจะมี
ไฟล์โปรเจกต์และคู่มือการตั้งค่าของตนเอง ไดเรกทอรี `solution/server` นี้
มีเซิร์ฟเวอร์ .NET เพิ่มเติม

### 🚀 สิ่งที่มีในแต่ละโซลูชัน

โซลูชันสำหรับแต่ละภาษามีโปรเจกต์หรือสคริปต์ และมี README
พร้อมคำแนะนำการตั้งค่าและเรียกใช้

### 📖 วิธีใช้โซลูชัน

ทำตาม README ของภาษาที่เลือกเพื่อติดตั้ง dependency บิลด์ และเรียกใช้
ไคลเอนต์ **ตัวอย่างผลลัพธ์ของ TypeScript** มีออบเจ็กต์พรอมต์และข้อความทักทาย
เทมเพลต ข้อความทรัพยากร และผลลัพธ์จากเครื่องมือ ตัวอย่างเช่น:

```text
Prompt:  { type: 'text', text: 'Please review this code:\n\nconsole.log("hello");' }
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { _meta: ..., content: [ { type: 'text', text: '9' } ] }
```

ดูเอกสารฉบับสมบูรณ์และคำแนะนำทีละขั้นตอนได้ที่: **[📖 เอกสารประกอบโซลูชัน](./solution/README.md)**

## 🎯 ตัวอย่างฉบับสมบูรณ์

ตัวอย่างแบบแยกเดี่ยวเหล่านี้แสดงการดำเนินการของไคลเอ็นต์ที่แตกต่างกัน โดยไม่ได้
ใช้คุณลักษณะหรือการขนส่งแบบเดียวกันทั้งหมด

### ตัวอย่างฉบับสมบูรณ์ที่มีให้

| ภาษา | ไฟล์ | คำอธิบาย |
|----------|------|-------------|
| **Java** | [`client_example_java.java`](../../../../03-GettingStarted/02-client/client_example_java.java) | ไคลเอ็นต์ Java ที่ใช้ Streamable HTTP |
| **C#** | [`client_example_csharp.cs`](../../../../03-GettingStarted/02-client/client_example_csharp.cs) | ไคลเอ็นต์ C แบบสมบูรณ์# ที่ใช้การขนส่ง stdio พร้อมเริ่มเซิร์ฟเวอร์โดยอัตโนมัติ |
| **TypeScript** | [`client_example_typescript.ts`](../../../../03-GettingStarted/02-client/client_example_typescript.ts) | ไคลเอ็นต์ TypeScript ที่สาธิตการใช้เครื่องมือ ทรัพยากร และพรอมป์ต์ |
| **Python** | [`client_example_python.py`](../../../../03-GettingStarted/02-client/client_example_python.py) | ไคลเอ็นต์ Python แบบอะซิงโครนัสที่ติดตามเคอร์เซอร์การแบ่งหน้าเพื่อแสดงรายการเครื่องมือที่มีทั้งหมด |
| **Rust** | [`solution/rust/README.md`](./solution/rust/README.md) | ไคลเอ็นต์ Rust รุ่นปัจจุบันที่ใช้ Tokio สำหรับการทำงานแบบอะซิงโครนัส |

**สิ่งที่มาแทนที่:** นำรายการ Rust ที่ซ้ำกันออก เนื่องจากใช้
วงจรการทำงานแบบเก่าและพาธเซิร์ฟเวอร์ที่อยู่ข้างเคียงซึ่งไม่มีอยู่จริง ให้ใช้
[โซลูชัน Rust](./solution/rust/README.md)ซึ่งเลือกใช้การค้นหาแบบสมัยใหม่
ดู [บันทึกการเปลี่ยนแปลงวันที่ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
สำหรับแฮนด์เชกที่นำออกไป

### เริ่มต้นใช้งานตัวอย่างฉบับสมบูรณ์

1. **เลือกภาษาที่คุณต้องการ** จากตารางด้านบน
2. **ตรวจสอบไฟล์ตัวอย่างฉบับสมบูรณ์** เพื่อทำความเข้าใจการนำไปใช้งานทั้งหมด
3. **เรียกใช้ตัวอย่าง** โดยใช้ [`complete_examples.md`](./complete_examples.md)
   หรือคู่มือโซลูชัน Rust
4. **แก้ไขและต่อยอด** ตัวอย่างให้เหมาะกับกรณีการใช้งานของคุณ

ดูเอกสารโดยละเอียดเกี่ยวกับการเรียกใช้และปรับแต่งตัวอย่างเหล่านี้ได้ที่: **[📖 เอกสารประกอบตัวอย่างฉบับสมบูรณ์](./complete_examples.md)**

### 💡 โซลูชันกับตัวอย่างฉบับสมบูรณ์

| **โฟลเดอร์โซลูชัน** | **ตัวอย่างฉบับสมบูรณ์** |
|--------------------|--------------------- |
| โครงสร้างโปรเจกต์ครบถ้วนพร้อมไฟล์สำหรับสร้าง | การนำไปใช้งานในไฟล์เดียว |
| พร้อมเรียกใช้และมีทรัพยากรที่ต้องใช้ครบถ้วน | ตัวอย่างโค้ดที่เน้นเฉพาะจุด |
| โปรเจกต์เฉพาะภาษา | เอกสารอ้างอิงเพื่อการเรียนรู้ |
| เครื่องมือเฉพาะภาษา | การเปรียบเทียบข้ามภาษา |

ทั้งสองแนวทางมีประโยชน์ โดยใช้ **โฟลเดอร์โซลูชัน** สำหรับโปรเจกต์ฉบับสมบูรณ์ และใช้ **ตัวอย่างฉบับสมบูรณ์** เพื่อการเรียนรู้และใช้อ้างอิง

## ประเด็นสำคัญ

ประเด็นสำคัญเกี่ยวกับไคลเอ็นต์ในบทนี้มีดังต่อไปนี้:

- ใช้ค้นหาและเรียกใช้ความสามารถต่าง ๆ บนเซิร์ฟเวอร์ได้
- สามารถเริ่มเซิร์ฟเวอร์ได้ในขณะที่ตัวไคลเอ็นต์เริ่มทำงาน (เช่นในบทนี้) แต่ไคลเอ็นต์ก็เชื่อมต่อกับเซิร์ฟเวอร์ที่กำลังทำงานอยู่ได้เช่นกัน
- เป็นวิธีที่ยอดเยี่ยมในการทดสอบความสามารถของเซิร์ฟเวอร์ ควบคู่ไปกับทางเลือกอื่น ๆ เช่น Inspector ตามที่อธิบายไว้ในบทก่อนหน้า

## ตรวจสอบความเข้าใจ

ทำไมจึงต้องแสดงรายการเครื่องมือก่อนเรียกใช้เครื่องมือ รายการดังกล่าวช่วยให้ไคลเอ็นต์ทราบว่าเครื่องมือใด
ใช้งานได้บ้าง และเครื่องมือแต่ละรายการต้องการข้อมูลนำเข้าอะไร

## แหล่งข้อมูลเพิ่มเติม

- [การสร้างไคลเอ็นต์ใน MCP](https://modelcontextprotocol.io/quickstart/client)

## ตัวอย่าง

- [เครื่องคิดเลข Java](../samples/java/calculator/README.md)
- [เครื่องคิดเลข .NET](../../../../03-GettingStarted/samples/csharp)
- [เครื่องคิดเลข JavaScript](../samples/javascript/README.md)
- [เครื่องคิดเลข TypeScript](../samples/typescript/README.md)
- [เครื่องคิดเลข Python](../../../../03-GettingStarted/samples/python)
- [เครื่องคิดเลข Rust](../../../../03-GettingStarted/samples/rust)

## ขั้นตอนถัดไป

- ถัดไป: [สร้างไคลเอ็นต์ด้วย LLM](../03-llm-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
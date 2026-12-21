# การสร้างไคลเอ็นต์ด้วย LLM

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ผู้เริ่มต้น **เวลาที่คาดไว้:** 45–90 นาที ไม่รวมการตั้งค่า
และการจัดเตรียมบริการ **ข้อกำหนดเบื้องต้น:** [สร้างไคลเอ็นต์](../02-client/README.md).
ตัวอย่างบางส่วนต้องใช้บริการโมเดลภายนอกและข้อมูลรับรอง

**เส้นทางการเรียนรู้:** [ก่อนหน้า: สร้างไคลเอ็นต์](../02-client/README.md) |
[ถัดไป: VS Code](../04-vscode/README.md).

> [!NOTE]
> ตัวอย่าง Java เชื่อมต่อผ่าน Streamable HTTP ที่
> `http://127.0.0.1:8080/mcp`เซิร์ฟเวอร์เครื่องคิดเลข Java เจรจา MCP
> `2026-07-28` ผ่านการค้นหาแบบสมัยใหม่โดยไม่มีการย้อนกลับไปใช้วิธีเดิม

จนถึงตอนนี้ คุณได้สร้างเซิร์ฟเวอร์และไคลเอ็นต์ที่เรียกใช้เซิร์ฟเวอร์นั้นโดยตรงแล้ว ใน
บทเรียนนี้ คุณจะเพิ่มโมเดลภาษาขนาดใหญ่ (LLM) ลงในไคลเอ็นต์ โมเดลสามารถ
ตีความคำขอภาษาธรรมชาติและเสนอเครื่องมือ MCP ได้ จากนั้นไคลเอ็นต์
จะส่งการเรียกใช้เครื่องมือนั้นไปยังเซิร์ฟเวอร์ โปรดตรวจสอบการเรียกใช้เครื่องมือก่อนอนุญาตให้
ดำเนินการที่มีผลข้างเคียง ตัวอย่าง Python, TypeScript, .NET, Java และ Rust
จะขออนุมัติ ใช้เฉพาะเครื่องมือที่เชื่อถือได้และไม่ก่อให้เกิดความเสียหายสำหรับแบบฝึกหัดนี้
ส่วนตัวอย่างประกอบการสอนด้านล่างไม่ได้มีการตรวจสอบเพื่อขออนุมัติครบทุกส่วน โปรดใช้
โซลูชันฉบับสมบูรณ์ที่ลิงก์ไว้ แทนการคัดลอกตัวอย่างที่ไม่มีการป้องกัน
พรอมป์ต์ คำจำกัดความเครื่องมือ และในบางตัวอย่าง ผลลัพธ์จากเครื่องมือจะถูกส่งไปยัง
ผู้ให้บริการโมเดล อย่าใช้ข้อมูลที่ละเอียดอ่อน และตรวจสอบข้อกำหนดกับค่าใช้จ่าย

## ภาพรวม

เรียนรู้วิธีที่ไคลเอ็นต์เสนอเครื่องมือของเซิร์ฟเวอร์ให้โมเดล และจัดการ
การเรียกใช้เครื่องมือที่โมเดลเสนอ

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- สร้างไคลเอ็นต์ที่ใช้ LLM
- โต้ตอบกับเซิร์ฟเวอร์ MCP ได้อย่างราบรื่นโดยใช้ LLM
- มอบประสบการณ์ผู้ใช้ปลายทางที่ดียิ่งขึ้นในฝั่งไคลเอ็นต์

## แนวทาง

วิธีที่ไคลเอ็นต์จะโต้ตอบกับเซิร์ฟเวอร์มีดังนี้:

1. เชื่อมต่อกับเซิร์ฟเวอร์และแสดงรายการเครื่องมือพร้อมสคีมาอินพุตของแต่ละเครื่องมือ
1. ส่งคำขอของผู้ใช้และคำจำกัดความเครื่องมือไปยังโมเดล
1. หากโมเดลเสนอการเรียกใช้เครื่องมือ ให้ส่งการเรียกใช้นั้นไปยังเซิร์ฟเวอร์
1. ตรวจสอบผลลัพธ์ที่เซิร์ฟเวอร์ส่งกลับมา

## แบบฝึกหัด: การสร้างไคลเอ็นต์ด้วย LLM

ในแบบฝึกหัดนี้ เราจะเรียนรู้วิธีเพิ่ม LLM ลงในไคลเอ็นต์
เลือกหนึ่งภาษา แล้วทำตามคู่มือโซลูชันที่ลิงก์ไว้สำหรับการติดตั้งการขึ้นต่อกัน
คำสั่ง ลักษณะการทำงานที่คาดหวัง และการแก้ไขปัญหา ตัวอย่างโค้ดแสดงให้เห็น
แต่ละขั้นตอน แต่ไม่ได้เป็นโปรแกรมที่ทำงานได้ด้วยตัวเองทุกตัว

### กำหนดค่าผู้ให้บริการโมเดล

ตัวอย่าง TypeScript, .NET และ Rust ใช้ Microsoft Foundry ส่วน
[ตัวอย่าง Python](./solution/python/README.md) ใช้ผู้ให้บริการที่เข้ากันได้กับ OpenAI
และตัวอย่าง Java ด้านล่างใช้ MiniMax กำหนดค่าเฉพาะ
ผู้ให้บริการที่จำเป็นสำหรับภาษาที่คุณเลือกเท่านั้น

สำหรับ TypeScript, .NET หรือ Rust ให้สร้างทรัพยากร Microsoft Foundry
ปรับใช้โมเดลที่พร้อมใช้งาน เช่น `gpt-5.1`และตั้งค่าตัวแปรสภาพแวดล้อมต่อไปนี้:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

ใช้ชื่อการปรับใช้ในการเรียก API ซึ่งอาจแตกต่างจากชื่อโมเดลพื้นฐาน
ตรวจสอบ
[กำหนดการเลิกใช้งานโมเดล Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ก่อนเลือกโมเดล

GitHub Models เลิกให้บริการเมื่อวันที่ 30 กรกฎาคม 2026

### -1- เชื่อมต่อกับเซิร์ฟเวอร์

มาเริ่มสร้างไคลเอ็นต์กันก่อน:

#### TypeScript

ใช้ [โซลูชัน TypeScript ที่รันได้](solution/typescript/README.md) กับ Node.js 26.14.0 ซึ่งใช้ `@modelcontextprotocol/client@2.4.0` และกำหนดให้ใช้การค้นหาแบบสมัยใหม่:

```typescript
import { Client } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";

const client = new Client({ name: "example-client", version: "1.0.0" }, {
  versionNegotiation: { mode: { pin: "2026-07-28" } },
});
await client.connect(new StdioClientTransport({ command: process.execPath, args: ["build/index.js"] }));
```

#### Python

ใช้ [คู่มือโซลูชัน Python](./solution/python/README.md) เพื่อติดตั้ง
การขึ้นต่อกัน กำหนดค่าผู้ให้บริการ และเรียกใช้ไคลเอ็นต์ฉบับสมบูรณ์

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

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- นำเข้าไลบรารีที่จำเป็นสำหรับ MCP
- สร้างไคลเอ็นต์

#### .NET

ใช้ [คู่มือโซลูชัน .NET](./solution/dotnet/README.md) เพื่อสร้าง
เซิร์ฟเวอร์และไคลเอ็นต์ก่อนเรียกใช้ตัวอย่าง

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });
```

#### Java

เริ่มเซิร์ฟเวอร์เครื่องคิดเลขตามที่อธิบายไว้ใน
[คู่มือโซลูชัน Java](./solution/java/README.md).

ก่อนอื่น คุณต้องเพิ่มการขึ้นต่อกันของ LangChain4j ลงใน `pom.xml` ไฟล์ เพิ่มการขึ้นต่อกันเหล่านี้เพื่อเปิดใช้การผสานรวม MCP และ API ของ MiniMax ที่เข้ากันได้กับ OpenAI:

```xml
<properties>
    <java.version>25</java.version>
    <langchain4j.version>1.24.1</langchain4j.version>
</properties>

<!-- The LangChain4j BOM pins every LangChain4j module to the matching release -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependencies>
    <!-- LangChain4j MCP Integration (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-mcp</artifactId>
    </dependency>

    <!-- OpenAI Official API Client (the BOM selects the matching version) -->
    <dependency>
        <groupId>dev.langchain4j</groupId>
        <artifactId>langchain4j-open-ai-official</artifactId>
    </dependency>

    <!-- Spring Boot Starter (optional, for production apps) -->
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-actuator</artifactId>
    </dependency>
</dependencies>
```

ตั้งค่าคีย์ API ของ MiniMax และกำหนดปลายทางกับโมเดลหากต้องการ
โมเดลเริ่มต้นคือ `MiniMax-M3.1-Flash`ใช้ `MiniMax-M3` สำหรับโมเดลปัจจุบัน
ค่าเดิมที่ระบุไว้อย่างชัดเจนหรือค่าที่กำหนดเองจะถูกส่งผ่าน `MINIMAX_MODEL_ID` โดยไม่มีการเปลี่ยนแปลง
ความพร้อมใช้งานขึ้นอยู่กับปลายทางของคุณ หาก `OPENAI_BASE_URL`
ไม่ได้ตั้งค่า `MINIMAX_REGION` รองรับ `global_en` และ `cn_zh`.

```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

หากต้องการเลือกปลายทางตามภูมิภาคแทน ให้ละเว้น `OPENAI_BASE_URL`:

```bash
unset OPENAI_BASE_URL
export MINIMAX_REGION=cn_zh
```

จากนั้นสร้างคลาสไคลเอ็นต์ Java ของคุณ:

```java
import dev.langchain4j.mcp.McpToolProvider;
import dev.langchain4j.mcp.client.DefaultMcpClient;
import dev.langchain4j.mcp.client.McpClient;
import dev.langchain4j.mcp.client.transport.McpTransport;
import dev.langchain4j.mcp.client.transport.http.StreamableHttpMcpTransport;
import dev.langchain4j.model.chat.ChatModel;
import dev.langchain4j.model.openaiofficial.OpenAiOfficialChatModel;
import dev.langchain4j.service.AiServices;
import dev.langchain4j.service.tool.ToolProvider;

import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.TreeSet;

public class LangChain4jClient {

    private static final String DEFAULT_BASE_URL = "https://api.minimax.io/v1";
    private static final String DEFAULT_MODEL_ID = "MiniMax-M3.1-Flash";
    private static final Map<String, String> REGIONAL_BASE_URLS = Map.of(
            "global_en", "https://api.minimax.io/v1",
            "cn_zh", "https://api.minimaxi.com/v1");

    public static void main(String[] args) throws Exception {
        ChatModel model = OpenAiOfficialChatModel.builder()
                .baseUrl(resolveBaseUrl())
                .apiKey(requireEnv("OPENAI_API_KEY"))
                .timeout(Duration.ofSeconds(60))
                .modelName(resolveModelName())
                .build();

        // Create MCP transport for connecting to server
        McpTransport transport = StreamableHttpMcpTransport.builder()
                .url("http://127.0.0.1:8080/mcp")
                .timeout(Duration.ofSeconds(60))
                .build();

        // Create MCP client
        McpClient mcpClient = new DefaultMcpClient.Builder()
                .protocolVersion("2026-07-28")
                .subscribeToToolListChanges(false)
                .transport(transport)
                .build();
    }

    private static String resolveBaseUrl() {
        String baseUrl = System.getenv("OPENAI_BASE_URL");
        if (baseUrl != null && !baseUrl.isBlank()) {
            return baseUrl;
        }

        String region = System.getenv("MINIMAX_REGION");
        if (region == null || region.isBlank()) {
            return DEFAULT_BASE_URL;
        }

        String regionalBaseUrl = REGIONAL_BASE_URLS.get(region);
        if (regionalBaseUrl == null) {
            throw new IllegalArgumentException("Unsupported MINIMAX_REGION value: " + region
                    + ". Supported values: " + new TreeSet<>(REGIONAL_BASE_URLS.keySet()));
        }
        return regionalBaseUrl;
    }

    private static String resolveModelName() {
        String modelId = System.getenv("MINIMAX_MODEL_ID");
        if (modelId == null || modelId.isBlank()) {
            return DEFAULT_MODEL_ID;
        }
        // Preserve explicit legacy and custom model IDs.
        return modelId;
    }

    private static String requireEnv(String name) {
        String value = System.getenv(name);
        if (value == null || value.isBlank()) {
            throw new IllegalStateException(name + " environment variable is not set");
        }
        return value;
    }
}
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- **เพิ่มการขึ้นต่อกันของ LangChain4j**: จำเป็นสำหรับการผสานรวม MCP และ API ของ MiniMax ที่เข้ากันได้กับ OpenAI
- **นำเข้าไลบรารี LangChain4j**: สำหรับการผสานรวม MCP และฟังก์ชันโมเดลแชต OpenAI
- **สร้าง `ChatModel`**: กำหนดค่าให้ใช้ MiniMax ด้วยคีย์ API ของ MiniMax ปลายทาง และ ID โมเดลที่รองรับ
- **ตั้งค่าการขนส่งผ่าน HTTP**: เชื่อมต่อกับเซิร์ฟเวอร์ MCP ที่ `http://127.0.0.1:8080/mcp` โดยใช้ Streamable HTTP
- **สร้างไคลเอ็นต์ MCP**: ซึ่งจะจัดการการสื่อสารกับเซิร์ฟเวอร์
- **ใช้การรองรับ MCP ที่มีมาให้ใน LangChain4j**: ซึ่งช่วยให้การผสานรวม LLM กับเซิร์ฟเวอร์ MCP ง่ายขึ้น

#### Rust

ไฟล์ [โซลูชัน Rust](./solution/rust/README.md) ที่รวมอยู่ในที่เก็บจะเริ่ม
[ตัวอย่าง Rust ของ first-server](../01-first-server/solution/rust/README.md) เป็น
โปรเซสลูก โดยโปรเจ็กต์มีการขึ้นต่อกันเหล่านี้อยู่แล้ว:

```toml
[dependencies]
async-openai = { version = "0.29.0", features = ["byot"] }
rmcp = { version = "3.12.1", features = ["client", "transport-child-process"] }
serde_json = "1.0.141"
tokio = { version = "1.46.1", features = ["rt-multi-thread"] }
```

> [!NOTE]
> ยังไม่มีไลบรารี Rust อย่างเป็นทางการสำหรับ OpenAI แต่ `async-openai` crate [เป็นไลบรารีที่ชุมชนดูแล](https://docs.rs/async-openai/latest/async_openai/) และมีการใช้งานกันอย่างแพร่หลาย

เปิดไฟล์ `src/main.rs` และแทนที่เนื้อหาด้วยโค้ดต่อไปนี้:

```rust
use async_openai::{Client, config::OpenAIConfig};
use rmcp::{
    RmcpError,
    model::{CallToolRequestParams, ClientConfig, ListToolsResult, ProtocolVersion},
    service::{ClientLifecycleMode, ClientServiceExt, RoleClient, RunningService},
    transport::{ConfigureCommandExt, TokioChildProcess},
};
use serde_json::{Value, json};
use std::error::Error;
use tokio::process::Command;

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    // Initial message
    let mut messages = vec![json!({"role": "user", "content": "What is the sum of 3 and 2?"})];

    // Setup OpenAI client
    let endpoint = std::env::var("AZURE_OPENAI_ENDPOINT")?;
    let api_key = std::env::var("AZURE_OPENAI_API_KEY")?;
    let openai_client = Client::with_config(
        OpenAIConfig::new()
            .with_api_base(format!("{}/openai/v1", endpoint.trim_end_matches('/')))
            .with_api_key(api_key),
    );

    // Setup MCP client (point to 01-first-server/solution/rust)
    let server_dir = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
        .parent() // solution
        .and_then(|p| p.parent()) // 03-llm-client
        .and_then(|p| p.parent()) // 03-GettingStarted
        .map(|p| p.join("01-first-server/solution/rust"))
        .expect("Failed to resolve server directory path");

    let mcp_client = ClientConfig::default()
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

    // TODO: Get MCP tool listing 

    // TODO: LLM conversation with tool calls

    Ok(())
}
```

โค้ดนี้ตั้งค่าแอปพลิเคชัน Rust ให้เชื่อมต่อกับเซิร์ฟเวอร์ MCP และการปรับใช้โมเดล
Microsoft Foundry สำหรับการโต้ตอบด้วย LLM

> [!IMPORTANT]
> ตั้งค่า `AZURE_OPENAI_ENDPOINT`, `AZURE_OPENAI_API_KEY`และ
> `AZURE_OPENAI_DEPLOYMENT` ก่อนเรียกใช้แอปพลิเคชัน

เยี่ยมเลย ขั้นต่อไป เรามาแสดงรายการความสามารถของเซิร์ฟเวอร์กัน

### -2- แสดงรายการความสามารถของเซิร์ฟเวอร์

ตอนนี้เราจะเชื่อมต่อกับเซิร์ฟเวอร์และขอข้อมูลความสามารถของเซิร์ฟเวอร์:

#### TypeScript

ดึงสคีมาของเครื่องมือให้ครบถ้วน อย่าส่งเฉพาะ `properties` ไปยังโมเดล:

```typescript
const toolsResult = await client.listTools();
const tools = toolsResult.tools.map(tool => ({
  type: "function" as const,
  function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
}));
```

#### Python

```python
resources = await client.list_resources()
print([str(resource.uri) for resource in resources.resources])
tools = await client.list_tools()
for tool in tools.tools:
    print(tool.name, tool.input_schema)
```

สิ่งที่เราเพิ่มมีดังนี้:

- แสดงรายการทรัพยากรและเครื่องมือ แล้วพิมพ์รายการเหล่านั้น สำหรับเครื่องมือ เรายังแสดง `input_schema` (ของเครื่องมือ `inputSchema` ในโปรโตคอล MCP) ซึ่งเราจะใช้ในภายหลัง

#### .NET

```csharp
async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        // TODO: convert tool definition from MCP tool to LLm tool     
    }

    return toolDefinitions;
}
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- แสดงรายการเครื่องมือที่มีในเซิร์ฟเวอร์ MCP
- แสดงชื่อ คำอธิบาย และสคีมาของแต่ละเครื่องมือ ซึ่งเราจะใช้สคีมานี้เรียกใช้เครื่องมือในไม่ช้า

#### Java

ตัวอย่างประกอบการสอนนี้ไม่ได้ขออนุมัติ ส่วน
[โซลูชัน Java](./solution/java/README.md) จะครอบผู้ให้บริการเพื่อให้ต้องมีการ
อนุมัติก่อนเรียกใช้เครื่องมือที่โมเดลเสนอ

```java
// Create a tool provider that automatically discovers MCP tools
ToolProvider toolProvider = McpToolProvider.builder()
        .mcpClients(List.of(mcpClient))
        .build();

// The MCP tool provider automatically handles:
// - Listing available tools from the MCP server
// - Converting MCP tool schemas to LangChain4j format
// - Managing tool execution and responses
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- สร้าง `McpToolProvider` ซึ่งค้นหาและลงทะเบียนเครื่องมือทั้งหมดจากเซิร์ฟเวอร์ MCP โดยอัตโนมัติ
- ผู้ให้บริการเครื่องมือจัดการการแปลงระหว่างสคีมาของเครื่องมือ MCP กับรูปแบบเครื่องมือของ LangChain4j ภายใน
- แนวทางนี้ช่วยซ่อนขั้นตอนการแสดงรายการและแปลงเครื่องมือด้วยตนเอง

#### Rust

การดึงเครื่องมือจากเซิร์ฟเวอร์ MCP ทำได้โดยใช้เมธอด `list_tools` ในฟังก์ชัน `main` ของคุณ ให้เพิ่มโค้ดต่อไปนี้หลังจากตั้งค่าไคลเอ็นต์ MCP แล้ว:

```rust
// Get MCP tool listing 
let tools = mcp_client.list_tools(Default::default()).await?;
```

### -3- แปลงความสามารถของเซิร์ฟเวอร์เป็นเครื่องมือ LLM

ขั้นตอนถัดจากการแสดงรายการความสามารถของเซิร์ฟเวอร์ คือแปลงความสามารถเหล่านั้นให้อยู่ในรูปแบบที่ LLM เข้าใจ เมื่อทำเช่นนั้นแล้ว เราจะมอบความสามารถเหล่านี้เป็นเครื่องมือให้ LLM ได้

#### TypeScript

ส่ง `inputSchema` ที่สมบูรณ์ของ MCP เป็น `parameters`ของฟังก์ชันโมเดล โดยคง `type`, `properties`, `required`และข้อกำหนดที่ซ้อนกันทั้งหมดไว้ครบถ้วน:

```typescript
import type { Tool } from "@modelcontextprotocol/client";

function openAiToolAdapter(tool: Tool) {
  return {
    type: "function" as const,
    function: { name: tool.name, description: tool.description, parameters: tool.inputSchema },
  };
}
```

#### Python

1. ก่อนอื่น มาสร้างฟังก์ชันแปลงข้อมูลต่อไปนี้กัน

    ```python
    def convert_to_llm_tool(tool):
        return {
            "type": "function",
            "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            },
        }
    ```

    ในฟังก์ชันด้านบน `convert_to_llm_tools` เรานำผลตอบกลับของเครื่องมือ MCP มาแปลงเป็นรูปแบบที่ LLM เข้าใจได้

2. จากนั้น มาแก้ไขโค้ดไคลเอ็นต์ให้ใช้ฟังก์ชันนี้ ดังนี้:

    ```python
    functions = [convert_to_llm_tool(tool) for tool in tools.tools]
    ```

    ตรงนี้ เราเพิ่มการเรียกใช้ `convert_to_llm_tool` เพื่อแปลงผลตอบกลับของเครื่องมือ MCP ให้เป็นสิ่งที่เราส่งให้ LLM ได้ในภายหลัง

#### .NET

1. มาเพิ่มโค้ดเพื่อแปลงผลตอบกลับของเครื่องมือ MCP ให้อยู่ในรูปแบบที่ LLM เข้าใจได้

```csharp
ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- สร้างฟังก์ชัน `ConvertFrom` ที่รับชื่อ คำอธิบาย และสคีมาอินพุต
- สร้าง OpenAI `ChatTool` จากสคีมา JSON ของเครื่องมือ MCP

2. มาดูวิธีแก้ไขโค้ดเดิมเพื่อใช้ประโยชน์จากฟังก์ชันข้างต้นกัน:

    ```csharp
    async Task<List<ChatTool>> GetMcpTools()
    {
        Console.WriteLine("Listing tools");
        var tools = await mcpClient.ListToolsAsync();

        List<ChatTool> toolDefinitions = [];

        foreach (var tool in tools)
        {
            Console.WriteLine($"Connected to server with tools: {tool.Name}");
            Console.WriteLine($"Tool description: {tool.Description}");
            Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

            var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
            Console.WriteLine($"Tool definition: {def}");
            toolDefinitions.Add(def);
        }

        return toolDefinitions;
    }
    ```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- อัปเดตฟังก์ชันให้แปลงผลตอบกลับของเครื่องมือ MCP เป็นเครื่องมือ LLM มาดูโค้ดที่เราเพิ่มกัน:

   ```csharp
   var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
   Console.WriteLine($"Tool definition: {def}");
   toolDefinitions.Add(def);
   ```

ส่ง `Tool.JsonSchema` ที่สมบูรณ์ไปยัง `ConvertFrom`รวมถึง `type`, `properties`และ `required`การส่งเฉพาะ `properties` จะทำให้ข้อกำหนดการตรวจสอบความถูกต้องสูญหาย ชุดทดสอบโมเดลภายในเครื่องจะตรวจสอบสคีมาฉบับสมบูรณ์นี้

#### Java

```java
// Create a Bot interface for natural language interaction
public interface Bot {
    String chat(String prompt);
}

// Configure the AI service with LLM and MCP tools
Bot bot = AiServices.builder(Bot.class)
        .chatModel(model)
        .toolProvider(toolProvider)
        .build();
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- กำหนด `Bot` อินเทอร์เฟซอย่างง่ายสำหรับการโต้ตอบด้วยภาษาธรรมชาติ
- ใช้ `AiServices` ของ LangChain4j เพื่อผูก LLM เข้ากับผู้ให้บริการเครื่องมือ MCP โดยอัตโนมัติ
- เฟรมเวิร์กจัดการการแปลงสคีมาของเครื่องมือและการเรียกใช้ฟังก์ชันเบื้องหลังโดยอัตโนมัติ
- แนวทางนี้ช่วยขจัดการแปลงเครื่องมือด้วยตนเอง โดย LangChain4j จัดการความซับซ้อนทั้งหมดในการแปลงเครื่องมือ MCP ให้อยู่ในรูปแบบที่ LLM ใช้ได้

#### Rust

หากต้องการแปลงผลตอบกลับของเครื่องมือ MCP ให้อยู่ในรูปแบบที่ LLM เข้าใจได้ เราจะเพิ่มฟังก์ชันตัวช่วยเพื่อจัดรูปแบบรายการเครื่องมือ เพิ่มโค้ดต่อไปนี้ลงในไฟล์ `main.rs` ใต้ฟังก์ชัน `main` โค้ดนี้จะถูกเรียกใช้เมื่อส่งคำขอไปยัง LLM:

```rust
fn format_tools(tools: &ListToolsResult) -> Result<Vec<Value>, Box<dyn Error>> {
    let tools_json = serde_json::to_value(tools)?;
    let tools_array = tools_json["tools"]
        .as_array()
        .ok_or("Missing MCP tools list")?;

    let formatted_tools = tools_array
        .iter()
        .map(|tool| {
            json!({
                "type": "function",
                "function": {
                    "name": tool["name"],
                    "description": tool["description"],
                    "parameters": tool["inputSchema"]
                }
            })
        })
        .collect();

    Ok(formatted_tools)
}
```

เยี่ยมเลย ตอนนี้เราพร้อมจัดการคำขอจากผู้ใช้แล้ว มาทำขั้นตอนนั้นกันต่อ

### -4- จัดการคำขอพรอมป์ต์จากผู้ใช้

ในส่วนนี้ของโค้ด เราจะจัดการคำขอจากผู้ใช้

#### TypeScript

โซลูชัน [TypeScript](./solution/typescript/README.md) ตรวจสอบความถูกต้องและขอ
อนุมัติอาร์กิวเมนต์ที่โมเดลระบุ ตัวอย่างประกอบการสอนต่อไปนี้
เรียกใช้เครื่องมือโดยอัตโนมัติ อย่าใช้กับเครื่องมือที่มีผลข้างเคียง เรียกใช้
`npm test` สำหรับชุดทดสอบโมเดลภายในเครื่อง ส่วนการเรียก Azure OpenAI จริงต้องใช้
ข้อมูลรับรอง และไม่ครอบคลุมในการทดสอบนั้น

```typescript
import { Client, type Tool } from "@modelcontextprotocol/client";
import { StdioClientTransport } from "@modelcontextprotocol/client/stdio";
import type { Transport } from "@modelcontextprotocol/client";
import OpenAI from "openai";
import { z } from "zod"; // Import zod for schema validation

class MyClient {
    private openai: OpenAI;
    private client: Client;
    constructor(){
      const endpoint = process.env.AZURE_OPENAI_ENDPOINT;
      const apiKey = process.env.AZURE_OPENAI_API_KEY;
      if (!endpoint || !apiKey) {
        throw new Error("AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY are required");
      }

        this.openai = new OpenAI({
        baseURL: `${endpoint.replace(/\/$/, "")}/openai/v1/`,
        apiKey,
        });



        this.client = new Client(
            {
                name: "example-client",
                version: "1.0.0"
            },
            {
              capabilities: {},
              versionNegotiation: { mode: { pin: "2026-07-28" } }
            }
            );    
    }

    async connectToServer(transport: Transport) {
        await this.client.connect(transport);
        console.error("MCPClient started on stdin/stdout");
        try {
          await this.run();
        } finally {
          // Close the connection so the process can exit
          await this.client.close();
        }
    }

    openAiToolAdapter(tool: Tool) {
          return {
            type: "function" as const, // Explicitly set type to "function"
            function: {
              name: tool.name,
              description: tool.description,
              parameters: tool.inputSchema,
            },
          };
    }

    async callTools(
        tool_calls: OpenAI.Chat.Completions.ChatCompletionMessageToolCall[]
      ) {
        for (const tool_call of tool_calls) {
          if (tool_call.type !== "function") {
            throw new Error(`Unsupported tool call type: ${tool_call.type}`);
          }
          const toolName = tool_call.function.name;
          const args = tool_call.function.arguments;

          console.log(`Calling tool ${toolName} with args ${JSON.stringify(args)}`);


          // 2. Call the server's tool 
          const toolResult = await this.client.callTool({
            name: toolName,
            arguments: z.record(z.string(), z.unknown()).parse(JSON.parse(args)),
          });

          console.log("Tool result: ", toolResult);

          // 3. Do something with the result
          // TODO  

         }
    }

    async run() {
        console.log("Asking server for available tools");
        const toolsResult = await this.client.listTools();
        const tools = toolsResult.tools.map((tool) => {
            return this.openAiToolAdapter({
              name: tool.name,
              description: tool.description,
              inputSchema: tool.inputSchema,
            });
        });

        const messages: OpenAI.Chat.Completions.ChatCompletionMessageParam[] = [
            {
                role: "user",
                content: "What is the sum of 2 and 3?",
            },
        ];

        console.log("Querying LLM: ", messages[0].content);
        let response = this.openai.chat.completions.create({
          model: process.env.AZURE_OPENAI_DEPLOYMENT ?? "gpt-5.1",
          max_completion_tokens: 1000,
            messages,
            tools: tools,
        });    

        // 1. Go through the LLM response, for each choice, check if it has tool calls
        for (const choice of (await response).choices) {
          const message = choice.message;
          if (message.tool_calls) {
              console.log("Making tool call")
              await this.callTools(message.tool_calls);
          }
        }
    }

}

let client = new MyClient();
 const transport = new StdioClientTransport({
            command: "node",
            args: ["./build/index.js"]
        });

await client.connectToServer(transport);
```

#### Python

1. มาเพิ่มคำสั่งนำเข้าบางรายการที่จำเป็นสำหรับการเรียกใช้ LLM กัน

    ```python
    import json
    import os
    from openai import AsyncOpenAI
    ```

2. ต่อไป มาเพิ่มฟังก์ชันที่จะเรียกใช้ LLM ตัวอย่างประกอบการสอนนี้
    เรียกใช้เครื่องมือโดยอัตโนมัติ ส่วน
    [โซลูชัน Python](./solution/python/README.md) กำหนดให้ต้องได้รับอนุมัติก่อน
    ตัวอย่างนี้ใช้โมเดล
    ที่ยังใช้งานอยู่ `gpt-5.1` ตรวจสอบ
    [กำหนดการเลิกใช้งานโมเดล Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
    เมื่อเลือกโมเดลสำหรับแอปพลิเคชันของคุณ

    ```python
    async def answer(client: Client, provider: AsyncOpenAI, model: str, prompt: str) -> str:
        """Return tool results to the model before requesting its final answer."""
        tools = (await client.list_tools()).tools
        definitions = [
            {"type": "function", "function": {
                "name": tool.name,
                "description": tool.description or tool.name,
                "parameters": tool.input_schema,
            }}
            for tool in tools
        ]
        allowed = {tool.name for tool in tools}
        messages = [{"role": "user", "content": prompt}]
        response = await provider.chat.completions.create(model=model, messages=messages, tools=definitions)
        message = response.choices[0].message
        messages.append(message.model_dump(exclude_none=True))
        for call in message.tool_calls or []:
            if call.type != "function" or call.function.name not in allowed:
                raise ValueError("Provider requested an unadvertised tool")
            arguments = json.loads(call.function.arguments)
            if not isinstance(arguments, dict):
                raise ValueError("Tool arguments must be a JSON object")
            result = await client.call_tool(call.function.name, arguments)
            messages.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": result.model_dump_json(by_alias=True, exclude_none=True),
            })
        if message.tool_calls:
            response = await provider.chat.completions.create(model=model, messages=messages)
            message = response.choices[0].message
        if not message.content:
            raise RuntimeError("The provider returned no final answer")
        return message.content
    ```

    ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

    - Passed our functions, that we found on the MCP server and converted, to the LLM.
    - Then we called the LLM with said functions.
    - Then, we're inspecting the result to see what functions we should call, if any.
    - Finally, we pass an array of functions to call.

3. ขั้นตอนสุดท้าย มาอัปเดตโค้ดหลักกัน:

    ```python
    # Inside the connected Client block; configure these values in .env.
    async with AsyncOpenAI(
        base_url=os.environ["OPENAI_BASE_URL"], api_key=os.environ["OPENAI_API_KEY"],
    ) as provider:
        print(await answer(client, provider, os.environ["OPENAI_MODEL"], "Add 2 to 20"))
    ```

    แค่นั้นเอง นั่นคือขั้นตอนสุดท้าย ในโค้ดด้านบนเรา:

    - Calling an MCP tool via `call_tool` using a function that the LLM thought we should call based on our prompt.
    - Printing the result of the tool call to the MCP Server.

#### .NET

โค้ดตัวอย่างการสอนต่อไปนี้เรียกใช้เครื่องมือที่แนะนำโดยไม่ต้องขออนุมัติ
ใช้ [โซลูชัน .NET](./solution/dotnet/README.md) เพื่อตรวจสอบและอนุมัติ
ชื่อเครื่องมือและอาร์กิวเมนต์ก่อนเรียกใช้

1. มาดูโค้ดสำหรับส่งคำขอพรอมป์ต์ไปยัง LLM กัน:

    ```csharp
    var tools = await GetMcpTools();

    for (int i = 0; i < tools.Count; i++)
    {
        var tool = tools[i];
        Console.WriteLine($"MCP Tools def: {i}: {tool}");
    }

    // 0. Define the chat history and the user message
    var userMessage = "add 2 and 4";

    chatHistory.Add(new UserChatMessage(userMessage));


    // 2. Define options, including the tools
    var options = new ChatCompletionOptions
    {
        Tools = { tools[0] }
    };

    // 3. Call the model  

    ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
    var content = response.Content.FirstOrDefault()?.Text;

    ```

    ในโค้ดก่อนหน้านี้ เราได้:

    - Fetched tools from the MCP server, `var tools = await GetMcpTools()`.
    - Defined a user prompt `userMessage`.
    - Constructor an options object specifying model and tools.
    - Made a request towards the LLM.

2. ขั้นตอนสุดท้าย มาดูกันว่า LLM คิดว่าเราควรเรียกใช้ฟังก์ชันหรือไม่:

    ```csharp
    // 4. Check if the response contains a function call
    for (int i = 0; i < response.ToolCalls.Count; i++)
    {
        var call = response.ToolCalls[i];
        Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
        //Tool call 0: add with arguments {"a":2,"b":4}

        var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
        var result = await mcpClient.CallToolAsync(
            call.FunctionName,
            dict!,
            cancellationToken: CancellationToken.None
        );

        var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
        if (textBlock != null)
        {
            Console.WriteLine(textBlock.Text);
        }

    }
    ```

    ในโค้ดก่อนหน้านี้ เราได้:

    - Looped through a list of function calls.
    - For each tool call, parse out name and arguments and call the tool on the MCP server using the MCP client. Finally we print the results.

โค้ดทั้งหมดมีดังนี้:

```csharp
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;
using System.Text.Json;

var endpoint = Environment.GetEnvironmentVariable("AZURE_OPENAI_ENDPOINT");
var apiKey = Environment.GetEnvironmentVariable("AZURE_OPENAI_API_KEY");
var deployment = Environment.GetEnvironmentVariable("AZURE_OPENAI_DEPLOYMENT") ?? "gpt-5.1";
if (string.IsNullOrWhiteSpace(endpoint) || string.IsNullOrWhiteSpace(apiKey))
{
    Console.WriteLine("Please set AZURE_OPENAI_ENDPOINT and AZURE_OPENAI_API_KEY.");
    return;
}

var client = new ChatClient(
    model: deployment,
    credential: new ApiKeyCredential(apiKey),
    options: new OpenAIClientOptions
    {
        Endpoint = new Uri($"{endpoint.TrimEnd('/')}/openai/v1/")
    });
var chatHistory = new List<ChatMessage>
{
    new SystemChatMessage("You are a helpful assistant that knows about AI")
};

var clientTransport = new StdioClientTransport(new()
{
    Name = "Demo Server",
    Command = Environment.GetEnvironmentVariable("DOTNET_HOST_PATH") ?? "dotnet",
    Arguments = [Path.GetFullPath(Path.Combine(AppContext.BaseDirectory,
        "../../../../../../02-client/solution/server/bin/Debug/net10.0/server.dll"))],
    InheritEnvironmentVariables = false,
    EnvironmentVariables = new Dictionary<string, string?>
    {
        ["DOTNET_ROOT"] = Environment.GetEnvironmentVariable("DOTNET_ROOT")
    },
});

Console.WriteLine("Setting up stdio transport");

await using var mcpClient = await McpClient.CreateAsync(clientTransport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

ChatTool ConvertFrom(string name, string description, JsonElement jsonElement)
{ 
    return ChatTool.CreateFunctionTool(
        functionName: name,
        functionDescription: description,
        functionParameters: BinaryData.FromString(jsonElement.GetRawText()));
}

async Task<List<ChatTool>> GetMcpTools()
{
    Console.WriteLine("Listing tools");
    var tools = await mcpClient.ListToolsAsync();

    List<ChatTool> toolDefinitions = [];

    foreach (var tool in tools)
    {
        Console.WriteLine($"Connected to server with tools: {tool.Name}");
        Console.WriteLine($"Tool description: {tool.Description}");
        Console.WriteLine($"Tool parameters: {tool.JsonSchema}");

        var def = ConvertFrom(tool.Name, tool.Description, tool.JsonSchema);
        Console.WriteLine($"Tool definition: {def}");
        toolDefinitions.Add(def);
    }

    return toolDefinitions;
}

// 1. List tools on mcp server

var tools = await GetMcpTools();
for (int i = 0; i < tools.Count; i++)
{
    var tool = tools[i];
    Console.WriteLine($"MCP Tools def: {i}: {tool}");
}

// 2. Define the chat history and the user message
var userMessage = "add 2 and 4";

chatHistory.Add(new UserChatMessage(userMessage));

// 3. Define options, including the tools
var options = new ChatCompletionOptions
{
    Tools = { tools[0] }
};

// 4. Call the model  

ChatCompletion response = await client.CompleteChatAsync(chatHistory, options);
var content = response.Content.FirstOrDefault()?.Text;

// 5. Check if the response contains a function call
for (int i = 0; i < response.ToolCalls.Count; i++)
{
    var call = response.ToolCalls[i];
    Console.WriteLine($"Tool call {i}: {call.FunctionName} with arguments {call.FunctionArguments}");
    //Tool call 0: add with arguments {"a":2,"b":4}

    var dict = JsonSerializer.Deserialize<Dictionary<string, object>>(call.FunctionArguments);
    var result = await mcpClient.CallToolAsync(
        call.FunctionName,
        dict!,
        cancellationToken: CancellationToken.None
    );

    var textBlock = result.Content.OfType<TextContentBlock>().FirstOrDefault();
    if (textBlock != null)
    {
        Console.WriteLine(textBlock.Text);
    }

}

// 6. Print the generic response
Console.WriteLine($"Assistant response: {content}");
```

#### Java

```java
try {
    // Execute natural language requests that automatically use MCP tools
    String response = bot.chat("Calculate the sum of 24.5 and 17.3 using the calculator service");
    System.out.println(response);

    response = bot.chat("What's the square root of 144?");
    System.out.println(response);

    response = bot.chat("Show me the help for the calculator service");
    System.out.println(response);
} finally {
    mcpClient.close();
}
```

ในโค้ดก่อนหน้านี้ เราได้:

- ใช้พรอมป์ต์ภาษาธรรมดาแบบง่ายเพื่อโต้ตอบกับเครื่องมือของเซิร์ฟเวอร์ MCP
- เฟรมเวิร์ก LangChain4j จัดการสิ่งต่อไปนี้โดยอัตโนมัติ:
  - แปลงพรอมป์ต์ของผู้ใช้เป็นการเรียกใช้เครื่องมือเมื่อจำเป็น
  - เรียกใช้เครื่องมือ MCP ที่เหมาะสมตามการตัดสินใจของ LLM
  - จัดการลำดับการสนทนาระหว่าง LLM กับเซิร์ฟเวอร์ MCP
- เมธอด `bot.chat()` จะส่งคืนคำตอบภาษาธรรมดา ซึ่งอาจมีผลลัพธ์จากการเรียกใช้เครื่องมือ MCP รวมอยู่ด้วย
- แนวทางนี้มอบประสบการณ์การใช้งานที่ราบรื่น โดยผู้ใช้ไม่จำเป็นต้องรู้เกี่ยวกับการทำงานเบื้องหลังของ MCP

หากต้องการดูไคลเอ็นต์ฉบับสมบูรณ์ รวมถึง `Bot` อินเทอร์เฟซ โปรดดู
[คู่มือโซลูชัน Java](./solution/java/README.md).

#### Rust

งานส่วนใหญ่เกิดขึ้นในส่วนนี้ เราจะเรียกใช้ LLM ด้วยพรอมป์ต์เริ่มต้นของผู้ใช้ จากนั้นประมวลผลคำตอบเพื่อตรวจสอบว่าจำเป็นต้องเรียกใช้เครื่องมือหรือไม่ หากจำเป็น เราจะเรียกใช้เครื่องมือเหล่านั้นและสนทนากับ LLM ต่อไปจนกว่าจะไม่ต้องเรียกใช้เครื่องมือเพิ่มเติม และได้รับคำตอบสุดท้าย

โค้ดตัวอย่างการสอนต่อไปนี้เรียกใช้เครื่องมือที่แนะนำโดยไม่ต้องขออนุมัติ
ใช้ [โซลูชัน Rust](./solution/rust/README.md) เพื่อตรวจสอบและอนุมัติ
ชื่อเครื่องมือและอาร์กิวเมนต์ก่อนเรียกใช้

เราจะเรียกใช้ LLM หลายครั้ง ดังนั้นมากำหนดฟังก์ชันที่จะจัดการการเรียกใช้ LLM กัน เพิ่มฟังก์ชันต่อไปนี้ลงใน `main.rs` ไฟล์:

```rust
async fn call_llm(
    client: &Client<OpenAIConfig>,
    messages: &[Value],
    tools: &ListToolsResult,
) -> Result<Value, Box<dyn Error>> {
    let model = std::env::var("AZURE_OPENAI_DEPLOYMENT").unwrap_or_else(|_| "gpt-5.1".to_string());
    let response = client
        .chat()
        .create_byot(json!({
            "messages": messages,
            "model": model,
            "tools": format_tools(tools)?,
        }))
        .await?;
    Ok(response)
}
```

ฟังก์ชันนี้รับไคลเอ็นต์ LLM รายการข้อความ (ซึ่งรวมถึงพรอมป์ต์ของผู้ใช้)และเครื่องมือจากเซิร์ฟเวอร์ MCP แล้วส่งคำขอไปยัง LLM และส่งคืนคำตอบ

คำตอบจาก LLM จะมีอาร์เรย์ของ `choices`เราจะต้องประมวลผลผลลัพธ์เพื่อตรวจสอบว่ามี `tool_calls` อยู่หรือไม่ ซึ่งทำให้เราทราบว่า LLM กำลังร้องขอให้เรียกใช้เครื่องมือเฉพาะพร้อมอาร์กิวเมนต์ เพิ่มโค้ดต่อไปนี้ที่ส่วนท้ายของ `main.rs` ไฟล์เพื่อกำหนดฟังก์ชันสำหรับจัดการคำตอบจาก LLM:

```rust
async fn process_llm_response(
    llm_response: &Value,
    mcp_client: &RunningService<RoleClient, ClientConfig>,
    openai_client: &Client<OpenAIConfig>,
    mcp_tools: &ListToolsResult,
    messages: &mut Vec<Value>,
) -> Result<(), Box<dyn Error>> {
    let Some(message) = llm_response
        .get("choices")
        .and_then(|c| c.as_array())
        .and_then(|choices| choices.first())
        .and_then(|choice| choice.get("message"))
    else {
        return Err("Model response is missing choices[0].message".into());
    };

    // Print content if available
    if let Some(content) = message.get("content").and_then(|c| c.as_str()) {
        println!("🤖 {}", content);
    }

    // Handle tool calls
    if let Some(tool_calls) = message.get("tool_calls").and_then(|tc| tc.as_array()) {
        messages.push(message.clone()); // Add assistant message

        // Execute each tool call
        for tool_call in tool_calls {
            let (tool_id, name, args) = extract_tool_call_info(tool_call)?;
            println!("⚡ Calling tool: {}", name);

            let result =
                mcp_client
                    .call_tool(CallToolRequestParams::new(name).with_arguments(
                        serde_json::from_str::<serde_json::Map<String, Value>>(&args)?,
                    ))
                    .await?;

            // Add tool result to messages
            messages.push(json!({
                "role": "tool",
                "tool_call_id": tool_id,
                "content": serde_json::to_string_pretty(&result)?
            }));
        }

        // Continue conversation with tool results
        let response = call_llm(openai_client, messages, mcp_tools).await?;
        Box::pin(process_llm_response(
            &response,
            mcp_client,
            openai_client,
            mcp_tools,
            messages,
        ))
        .await?;
    }
    Ok(())
}
```

หาก `tool_calls` มีอยู่ ฟังก์ชันนี้จะแยกข้อมูลเครื่องมือออกมา เรียกใช้เซิร์ฟเวอร์ MCP ด้วยคำขอเรียกใช้เครื่องมือ และเพิ่มผลลัพธ์ลงในข้อความสนทนา จากนั้นจะสนทนากับ LLM ต่อ และอัปเดตข้อความด้วยคำตอบจากผู้ช่วยและผลลัพธ์จากการเรียกใช้เครื่องมือ

เพื่อแยกข้อมูลการเรียกใช้เครื่องมือที่ LLM ส่งกลับมาสำหรับการเรียก MCP เราจะเพิ่มฟังก์ชันตัวช่วยอีกฟังก์ชันเพื่อแยกข้อมูลทั้งหมดที่จำเป็นสำหรับการเรียกใช้ เพิ่มโค้ดต่อไปนี้ที่ส่วนท้ายของ `main.rs` ไฟล์:

```rust
fn extract_tool_call_info(tool_call: &Value) -> Result<(String, String, String), Box<dyn Error>> {
    let tool_id = tool_call
        .get("id")
        .and_then(|id| id.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool call id")?
        .to_string();
    let function = tool_call.get("function").ok_or("Missing function")?;
    let name = function
        .get("name")
        .and_then(|n| n.as_str())
        .filter(|value| !value.is_empty())
        .ok_or("Missing tool name")?
        .to_string();
    let args = function
        .get("arguments")
        .and_then(|a| a.as_str())
        .ok_or("Missing tool arguments")?
        .to_string();
    Ok((tool_id, name, args))
}
```

เมื่อมีองค์ประกอบทั้งหมดพร้อมแล้ว ตอนนี้เราก็สามารถจัดการพรอมป์ต์เริ่มต้นของผู้ใช้และเรียกใช้ LLM ได้แล้ว อัปเดตฟังก์ชัน `main` ของคุณให้มีโค้ดต่อไปนี้:

```rust
// LLM conversation with tool calls
let response = call_llm(&openai_client, &messages, &tools).await?;
process_llm_response(
    &response,
    &mcp_client,
    &openai_client,
    &tools,
    &mut messages,
)
.await?;
mcp_client.cancel().await?;
```

โค้ดนี้จะส่งคำขอไปยัง LLM ด้วยพรอมป์ต์เริ่มต้นของผู้ใช้ที่ขอให้บวกตัวเลขสองจำนวน แล้วประมวลผลคำตอบเพื่อจัดการการเรียกใช้เครื่องมือแบบไดนามิก

เยี่ยม ทำได้แล้ว!!

## แบบฝึกหัด

นำโค้ดจากแบบฝึกหัดไปต่อยอดเซิร์ฟเวอร์ด้วยการเพิ่มเครื่องมืออีกสองสามรายการ จากนั้นสร้างไคลเอ็นต์ที่ใช้ LLM เหมือนในแบบฝึกหัด แล้วทดสอบด้วยพรอมป์ต์ที่หลากหลายเพื่อให้แน่ใจว่าเครื่องมือทั้งหมดในเซิร์ฟเวอร์ของคุณถูกเรียกใช้แบบไดนามิก วิธีสร้างไคลเอ็นต์เช่นนี้ช่วยให้ผู้ใช้ปลายทางได้รับประสบการณ์ที่ดี เพราะสามารถใช้พรอมป์ต์แทนคำสั่งไคลเอ็นต์ที่ตายตัว และไม่จำเป็นต้องรู้ว่ามีการเรียกใช้เซิร์ฟเวอร์ MCP อยู่เบื้องหลัง

## เฉลย

[เฉลย](./solution/README.md)

## ประเด็นสำคัญ

- การเพิ่ม LLM ลงในไคลเอ็นต์ช่วยให้ผู้ใช้โต้ตอบกับเซิร์ฟเวอร์ MCP ได้ดียิ่งขึ้น
- คุณต้องแปลงคำตอบจากเซิร์ฟเวอร์ MCP ให้อยู่ในรูปแบบที่ LLM เข้าใจได้

## ทดสอบความเข้าใจของคุณ

โมเดลเรียกใช้เครื่องมือ MCP โดยตรงหรือไม่ ไม่ใช่ ไคลเอ็นต์จะได้รับตัวเลือกเครื่องมือของ
โมเดลและเรียกใช้เซิร์ฟเวอร์ ไคลเอ็นต์บางตัวจะส่งผลลัพธ์กลับไปยัง
โมเดล แต่ตัวอย่าง TypeScript และ .NET จะแสดงผลลัพธ์แทน

## ตัวอย่าง

- [เครื่องคิดเลข Java](../samples/java/calculator/README.md)
- [เครื่องคิดเลข .NET](../../../../03-GettingStarted/samples/csharp)
- [เครื่องคิดเลข JavaScript](../samples/javascript/README.md)
- [เครื่องคิดเลข TypeScript](../samples/typescript/README.md)
- [เครื่องคิดเลข Python](../../../../03-GettingStarted/samples/python)
- [เครื่องคิดเลข Rust](../../../../03-GettingStarted/samples/rust)

## แหล่งข้อมูลเพิ่มเติม

## ขั้นตอนถัดไป

- ถัดไป: [การใช้งานเซิร์ฟเวอร์ผ่าน Visual Studio Code](../04-vscode/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
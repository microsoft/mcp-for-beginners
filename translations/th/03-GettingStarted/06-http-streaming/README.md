# Streamable HTTP กับ Model Context Protocol (MCP)

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** เริ่มต้น **เวลาโดยประมาณ:** 45–90 นาที ไม่รวมเวลาติดตั้ง
**ข้อกำหนดเบื้องต้น:** [การขนส่งแบบ stdio](../05-stdio-server/README.md) และ
ความคุ้นเคยพื้นฐานกับ HTTP

**ลำดับการเรียนรู้:** [ก่อนหน้า: การขนส่งแบบ stdio](../05-stdio-server/README.md) |
[ถัดไป: MCP Inspector](../13-mcp-inspector/README.md).

บทเรียนนี้จะแนะนำการสตรีมด้วย Streamable HTTP ตัวอย่างในเครื่องจะใช้
HTTP บน loopback ส่วนการติดตั้งใช้งานระยะไกลต้องใช้ HTTPS รวมถึงการควบคุมการอนุญาต
และเครือข่ายอย่างเหมาะสม คุณจะได้เรียนรู้เกี่ยวกับการขนส่ง การแจ้งความคืบหน้า และ
การย้ายจากการขนส่ง HTTP+SSE แบบเก่า

## สิ่งที่คุณจะได้เรียนรู้

- เลือกใช้ stdio หรือ Streamable HTTP สำหรับการติดตั้งใช้งาน
- อธิบายการแจ้งความคืบหน้าที่ผูกกับคำขอ
- เรียกใช้ตัวอย่าง HTTP ในเครื่อง และระบุการควบคุมที่จำเป็นสำหรับการติดตั้งใช้งานระยะไกล

> [!NOTE]
> โซลูชันที่รวมไว้ในซอร์สโค้ดนี้กำหนดเป้าหมายเป็น **ข้อกำหนด MCP `2026-07-28`**.
> คำขอ Streamable HTTP ในปัจจุบันมีข้อมูลครบในตัว
> คำขอ POST ที่มี `MCP-Protocol-Version` และ `Mcp-Method` ส่วนหัว พร้อมกับ
> `Mcp-Name` เมื่อจำเป็น โปรดดู
> [มีอะไรเปลี่ยนแปลงใน MCP: ข้อกำหนด 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> ก่อนนำตัวอย่างเหล่านี้ไปใช้ในการพัฒนาระบบใหม่

## กลไกการขนส่งและการสตรีมใน MCP

ส่วนนี้จะสำรวจกลไกการขนส่งต่าง ๆ ที่มีใน MCP และบทบาทของกลไกเหล่านั้นในการรองรับความสามารถด้านการสตรีม เพื่อการสื่อสารแบบเรียลไทม์ระหว่างไคลเอ็นต์กับเซิร์ฟเวอร์

### กลไกการขนส่งคืออะไร

กลไกการขนส่งกำหนดวิธีแลกเปลี่ยนข้อมูลระหว่างไคลเอ็นต์กับเซิร์ฟเวอร์ MCP รองรับการขนส่งหลายประเภทเพื่อให้เหมาะกับสภาพแวดล้อมและข้อกำหนดที่แตกต่างกัน:

- **stdio**: อินพุตมาตรฐาน/และเอาต์พุตมาตรฐาน เหมาะกับเครื่องมือในเครื่องและเครื่องมือที่ใช้ CLI เรียบง่าย แต่ไม่เหมาะกับเว็บหรือคลาวด์
- **HTTP+SSE**: การขนส่งระยะไกลแบบเก่า ซึ่งเลิกใช้แล้วใน MCP `2025-03-26`
    และถูกแทนที่ด้วย Streamable HTTP ไม่ควรใช้กับการพัฒนาระบบใหม่
- **Streamable HTTP**: การขนส่งแบบสตรีมที่ใช้ HTTP รุ่นใหม่ รองรับการแจ้งเตือนและปรับขนาดได้ดีกว่า แนะนำสำหรับสถานการณ์ใช้งานจริงและคลาวด์ส่วนใหญ่

### ตารางเปรียบเทียบ

ดูตารางเปรียบเทียบด้านล่างเพื่อทำความเข้าใจความแตกต่างระหว่างกลไกการขนส่งเหล่านี้:

| การขนส่ง | สถานะ | การแจ้งเตือน | การใช้งานทั่วไป |
|---|---|---|---|
| stdio | ปัจจุบัน | รองรับ | โปรเซสย่อยในเครื่อง |
| HTTP+SSE | เลิกใช้แล้ว | รองรับ | การติดตั้งใช้งานระยะไกลแบบเก่า |
| Streamable HTTP | ปัจจุบัน | รองรับ | เซิร์ฟเวอร์ระยะไกลและคลาวด์ |

> **เคล็ดลับ:** การเลือกการขนส่งที่เหมาะสมส่งผลต่อประสิทธิภาพ ความสามารถในการปรับขนาด และประสบการณ์ของผู้ใช้ **Streamable HTTP** เป็นตัวเลือกที่แนะนำสำหรับแอปพลิเคชันสมัยใหม่ที่ปรับขนาดได้และพร้อมใช้งานบนคลาวด์

การขนส่งมาตรฐานคือ stdio และ Streamable HTTP ส่วน HTTP+SSE พบได้ใน
ตัวอย่างรุ่นเก่าเท่านั้น

## การสตรีม: แนวคิดและเหตุผล

การทำความเข้าใจแนวคิดพื้นฐานและเหตุผลเบื้องหลังการสตรีมเป็นสิ่งสำคัญต่อการพัฒนาระบบสื่อสารแบบเรียลไทม์ที่มีประสิทธิภาพ

**การสตรีม** เป็นเทคนิคในการเขียนโปรแกรมเครือข่ายที่ช่วยให้ส่งและรับข้อมูลเป็นชุดย่อยที่จัดการได้ หรือเป็นลำดับของเหตุการณ์ แทนการรอให้การตอบกลับทั้งหมดพร้อมก่อน ซึ่งมีประโยชน์เป็นพิเศษสำหรับ:

- ไฟล์หรือชุดข้อมูลขนาดใหญ่
- การอัปเดตแบบเรียลไทม์ (เช่น แชต แถบความคืบหน้า).
- การคำนวณที่ใช้เวลานาน ซึ่งคุณต้องการแจ้งให้ผู้ใช้ทราบความคืบหน้า

สิ่งที่ควรรู้เกี่ยวกับการสตรีมโดยสรุปมีดังนี้:

- ระบบจะทยอยส่งข้อมูล ไม่ได้ส่งทั้งหมดในคราวเดียว
- ไคลเอ็นต์สามารถประมวลผลข้อมูลได้ทันทีที่ได้รับ
- ช่วยลดความหน่วงที่ผู้ใช้รับรู้และปรับปรุงประสบการณ์การใช้งาน

### เหตุใดจึงใช้การสตรีม

เหตุผลในการใช้การสตรีมมีดังต่อไปนี้:

- ผู้ใช้ได้รับข้อมูลตอบกลับทันที ไม่ต้องรอจนจบ
- ช่วยให้สร้างแอปพลิเคชันแบบเรียลไทม์และ UI ที่ตอบสนองได้ดี
- ใช้ทรัพยากรเครือข่ายและการประมวลผลได้มีประสิทธิภาพยิ่งขึ้น

### ตัวอย่าง: การสตรีม HTTP ทั่วไปและ MCP ในปัจจุบัน

ตัวอย่าง Python ใช้ MCP ในปัจจุบัน ส่วนตัวอย่างเปรียบเทียบ Java WebFlux แบบสั้น
ด้านล่างเป็น HTTP ทั่วไป **ไม่ใช่การติดตั้งใช้งาน MCP**: เอนด์พอยต์ GET นี้
ไม่ได้ติดตั้งการค้นหาความสามารถ เครื่องมือ หรือข้อมูลเมตาของคำขอ สำหรับการติดตั้งใช้งาน MCP ด้วย Java ในปัจจุบันอย่างครบถ้วน
ให้ใช้คู่มือ [เซิร์ฟเวอร์และไคลเอ็นต์](solution/java/README.md),
ซึ่งรายงานความคืบหน้าระหว่าง `calculate` การเรียกใช้เครื่องมือ

#### Python

**เซิร์ฟเวอร์ (Python โดยใช้แอป HTTP อย่างเป็นทางการของ MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**ไคลเอ็นต์ (Python โดยใช้ไคลเอ็นต์ MCP อย่างเป็นทางการ):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

เซิร์ฟเวอร์รายงานการแจ้งความคืบหน้าสามครั้งก่อนส่งผลลัพธ์เครื่องมือที่สมบูรณ์หนึ่งรายการกลับมา
SDK จัดการสตรีมการตอบกลับ POST และเชื่อมโยงความคืบหน้า
กับ callback ของการเรียกใช้ โดยไม่ต้องใช้ `requests` หรือการพึ่งพา FastAPI

#### Java

**เซิร์ฟเวอร์ (Java โดยใช้ Spring Boot และ Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**ไคลเอ็นต์ (Java โดยใช้ Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**หมายเหตุการติดตั้งใช้งาน Java:**

- ใช้สแตกแบบ reactive ของ Spring Boot ร่วมกับ `Flux` สำหรับการสตรีม
- `ServerSentEvent` รองรับการสตรีมเหตุการณ์แบบมีโครงสร้าง โดยใช้ประเภทเหตุการณ์
- `WebClient` ร่วมกับ `bodyToFlux()` รองรับการรับข้อมูลสตรีมแบบ reactive
- `delayElements()` จำลองเวลาประมวลผลระหว่างเหตุการณ์
- เหตุการณ์สามารถมีประเภทได้ เช่น (`info`, `result`) เพื่อให้ไคลเอ็นต์จัดการได้ดียิ่งขึ้น

### เปรียบเทียบ: การสตรีมแบบดั้งเดิมกับการสตรีม MCP

ความแตกต่างระหว่างการสตรีมแบบดั้งเดิมกับการสตรีมใน MCP แสดงได้ดังนี้:

| คุณลักษณะ                | การสตรีม HTTP แบบดั้งเดิม         | การสตรีม MCP (การแจ้งเตือน)      |
|------------------------|-------------------------------|-------------------------------------|
| การตอบกลับหลัก          | แบ่งเป็นชังก์                       | ส่งครั้งเดียวเมื่อสิ้นสุด                      |
| การอัปเดตความคืบหน้า       | ส่งเป็นชังก์ข้อมูล           | ส่งเป็นการแจ้งเตือน               |
| ข้อกำหนดของไคลเอ็นต์    | ต้องประมวลผลสตรีม           | callback ความคืบหน้าของ SDK ต่อการเรียกใช้      |
| กรณีใช้งาน               | ไฟล์ขนาดใหญ่ สตรีมโทเค็น AI | ความคืบหน้าที่ผูกกับคำขอ             |

### คำแนะนำ

เลือกใช้เอนด์พอยต์ HTTP ทั่วไป เช่น ตัวอย่างเปรียบเทียบ Java `/calculate`
หรือ MCP โดยพิจารณาจากสัญญาการทำงานของไคลเอ็นต์ เอนด์พอยต์ทั่วไปอาจเหมาะกับ
สตรีมข้อมูลอย่างง่าย ส่วนการแจ้งความคืบหน้าของ MCP ช่วยรายงานสถานะของ
การเรียกใช้เครื่องมือที่ใช้เวลานาน โดยแยกผลลัพธ์สุดท้ายไว้อย่างชัดเจน

## การสตรีมใน MCP

ใน MCP การตอบกลับสุดท้ายของเครื่องมือยังคงเป็นผลลัพธ์ JSON-RPC ที่สมบูรณ์
ขณะที่คำขอกำลังทำงาน สตรีมการตอบกลับของคำขออาจมี
`notifications/progress` ข้อความที่เชื่อมโยงกับโทเค็นความคืบหน้าของคำขอนั้น

### วิธีการทำงาน

ผลลัพธ์หลักยังคงส่งกลับมาเป็นการตอบกลับเดียว อย่างไรก็ตาม ระหว่างประมวลผลสามารถส่งการแจ้งเตือนเป็นข้อความแยกต่างหากเพื่ออัปเดตไคลเอ็นต์แบบเรียลไทม์ได้ ไคลเอ็นต์ต้องสามารถจัดการและแสดงการแจ้งเตือนเหล่านี้ได้

### แบบฝึกหัด: รับความคืบหน้าที่ผูกกับคำขอ

เริ่ม [เซิร์ฟเวอร์ Python ในเครื่อง](./solution/python/README.md)ไคลเอ็นต์นี้
ใช้เครื่องมือที่รวมไว้ในซอร์สโค้ดนี้ `process_files` แทนการสมมติว่าบริการภายนอกที่
โฮสต์ไว้รองรับข้อกำหนดปัจจุบัน ไม่มีข้อมูลออกจาก loopback

เมื่อเปิดใช้งานสภาพแวดล้อมเสมือนด้วย CPython 3.13.17 แล้ว ให้ติดตั้ง SDK:

```sh
python -m pip install "mcp==2.3.0"
```

บันทึกไฟล์นี้เป็น `progress_client.py` แล้วเรียกใช้ `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

คาดว่าจะได้รับการอัปเดตความคืบหน้าที่เพิ่มขึ้นสามครั้ง ตามด้วยผลลัพธ์ไฟล์ที่สมบูรณ์
สคริปต์จะตรวจสอบ `is_error` เนื่องจากเครื่องมืออาจทำงานล้มเหลวได้ แม้ HTTP จะสำเร็จก็ตาม
ความคืบหน้าเป็นส่วนหนึ่งของการตอบกลับ POST นี้ ไม่จำเป็นต้องมีเซสชันโปรโตคอลถาวร
สตรีม GET แบบแยกเดี่ยว หรือตัวระบุเซสชัน

## การแจ้งเตือนคืออะไร

เราได้กล่าวถึงคำว่า การแจ้งเตือน แล้วคำนี้หมายถึงอะไรในบริบทของ MCP

การแจ้งเตือนคือข้อความ JSON-RPC ที่ไม่มี `id` และไม่
ได้รับการตอบกลับ MCP ใช้การแจ้งเตือนสำหรับความคืบหน้า การยกเลิก และ
เหตุการณ์ทางเดียวอื่น ๆ

MCP `2026-07-28` ไม่มีขั้นตอนจับมือเพื่อเริ่มต้นระบบหรือ
`notifications/initialized`SDK จะส่งข้อมูลเมตาของคำขอแยกกัน
ในแต่ละการดำเนินการ

ตัวอย่างรูปแบบข้อความ JSON ของการแจ้งเตือนมีดังนี้:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

ไคลเอ็นต์ระบุโทเค็นความคืบหน้าไว้ในข้อมูลเมตาของคำขอเริ่มต้น
ใช้ callback ความคืบหน้าของ SDK แทนการสร้างโทเค็นด้วยตนเอง
ความคืบหน้าไม่ใช่ช่องทางนอกแบนด์ แต่เป็นส่วนหนึ่งของคำขอที่กำลังทำงาน
สำหรับการวินิจฉัย ให้ใช้ stderr กับ stdio หรือระบบสังเกตการณ์ที่มีโครงสร้าง เช่น
OpenTelemetry แทนฟีเจอร์ Logging ของโปรโตคอลที่เลิกใช้แล้ว

## การติดตั้งใช้งานการแจ้งเตือนใน MCP

หากต้องการติดตั้งใช้งานการแจ้งเตือนใน MCP คุณต้องตั้งค่าทั้งฝั่งเซิร์ฟเวอร์และไคลเอ็นต์ให้รองรับการอัปเดตแบบเรียลไทม์ ซึ่งช่วยให้แอปพลิเคชันแจ้งข้อมูลตอบกลับแก่ผู้ใช้ได้ทันทีระหว่างการทำงานที่ใช้เวลานาน

### ฝั่งเซิร์ฟเวอร์: การส่งการแจ้งเตือน

เริ่มจากฝั่งเซิร์ฟเวอร์ ใน MCP คุณกำหนดเครื่องมือที่ส่งการแจ้งเตือนระหว่างประมวลผลคำขอได้ เซิร์ฟเวอร์ใช้วัตถุ context (โดยทั่วไปคือ `ctx`) เพื่อส่งข้อความไปยังไคลเอ็นต์

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

เครื่องมือ `process_files` จะรายงานความคืบหน้าระหว่างประมวลผลไฟล์
`ctx.report_progress(...)` ส่ง `notifications/progress`; ไม่ได้ใช้ callback การบันทึกข้อมูล
ที่เลิกใช้แล้ว

เปิดใช้การสตรีมการตอบกลับ HTTP ต่อไปเพื่อรองรับความคืบหน้า และระบุ
`progress_callback` เมื่อเรียกใช้เครื่องมือ เซิร์ฟเวอร์ที่รวมไว้ในซอร์สโค้ดทำงานดังนี้:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

ในตัวอย่าง .NET นี้ เครื่องมือ `ProcessFiles` จะถูกกำหนดด้วยแอตทริบิวต์ `[McpServerTool]` และส่งการแจ้งความคืบหน้าสามครั้งไปยังไคลเอ็นต์ระหว่างประมวลผลแต่ละไฟล์ SDK จะใส่พารามิเตอร์ `IProgress<ProgressNotificationValue>` ให้โดยอัตโนมัติ (พารามิเตอร์นี้จะไม่ปรากฏในสคีมาของอินพุตเครื่องมือ)และการเรียกใช้แต่ละครั้ง `progress.Report(...)` จะส่งข้อความ `notifications/progress` ไปยังไคลเอ็นต์

หากต้องการเปิดใช้การแจ้งเตือนในเซิร์ฟเวอร์ MCP ของ .NET ให้ตรวจสอบว่าคุณใช้การขนส่ง Streamable HTTP จากแพ็กเกจ `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### ฝั่งไคลเอ็นต์: การรับการแจ้งเตือน

ไคลเอ็นต์ต้องติดตั้งตัวจัดการข้อความเพื่อประมวลผลและแสดงการแจ้งเตือนทันทีที่ได้รับ

#### Python

ใน [ไคลเอ็นต์สำหรับแบบฝึกหัด](#exercise-consume-request-scoped-progress),
`show_progress` จะจัดการความคืบหน้าของการเรียกใช้ การค้นหาความสามารถผ่านสายอย่างชัดเจนจะติดตั้งความสามารถของเซิร์ฟเวอร์ก่อน
; SDK จะเชื่อมโยงการอัปเดตกับ `call_tool`คำขอเริ่มต้น
ของคำขอ

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

ในตัวอย่าง .NET นี้ ไคลเอ็นต์ส่ง `IProgress<ProgressNotificationValue>`
ตัวจัดการ `CallToolAsync`ให้กับ . SDK จะผูกโทเค็นความคืบหน้าเข้ากับคำขอ
และกำหนดเส้นทางข้อความ `notifications/progress` ที่ตรงกันไปยังตัวจัดการนั้น
การกำหนดเวลาของ callback อาจส่งผลต่อเวลาที่ผลลัพธ์ปรากฏ สำหรับการแจ้งเตือน
ประเภทอื่น ๆ คุณสามารถลงทะเบียนตัวจัดการด้วย `client.RegisterNotificationHandler(...)`.

สำหรับ Streamable HTTP ให้เปิดใช้การสตรีมการตอบกลับต่อไป และกำหนด callback ความคืบหน้า
ให้กับคำขอ ส่วน stdio ก็รองรับการแจ้งเตือนเช่นกัน

## การแจ้งความคืบหน้าและสถานการณ์ใช้งาน

ส่วนนี้อธิบายแนวคิดของการแจ้งความคืบหน้าใน MCP เหตุผลที่มีความสำคัญ และวิธีติดตั้งใช้งานด้วย Streamable HTTP นอกจากนี้ยังมีงานมอบหมายเชิงปฏิบัติเพื่อช่วยทบทวนความเข้าใจ

การแจ้งความคืบหน้าคือข้อความแบบเรียลไทม์ที่เซิร์ฟเวอร์ส่งไปยังไคลเอ็นต์ระหว่างการทำงานที่ใช้เวลานาน แทนที่จะรอให้กระบวนการทั้งหมดเสร็จสิ้น เซิร์ฟเวอร์จะแจ้งสถานะปัจจุบันให้ไคลเอ็นต์ทราบอย่างต่อเนื่อง ช่วยเพิ่มความโปร่งใสและประสบการณ์ของผู้ใช้ รวมทั้งทำให้การดีบักง่ายขึ้น

**ตัวอย่าง:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### วิธีติดตั้งใช้งานการแจ้งความคืบหน้า

วิธีติดตั้งใช้งานการแจ้งความคืบหน้าใน MCP มีดังนี้:

- **ฝั่งเซิร์ฟเวอร์:** ใช้ `ctx.report_progress(progress, total, message)` เมื่อ
  ประมวลผลแต่ละรายการ ก่อนส่งผลลัพธ์สุดท้ายกลับมา
- **ฝั่งไคลเอ็นต์:** ติดตั้งตัวจัดการข้อความที่รับฟังและแสดงการแจ้งเตือนทันทีที่ได้รับ ตัวจัดการนี้จะแยกการแจ้งเตือนออกจากผลลัพธ์สุดท้าย

แบบฝึกหัด [นี้](#exercise-consume-request-scoped-progress) ประกอบด้วย
ไคลเอ็นต์ Python ที่สมบูรณ์และลิงก์ไปยังเซิร์ฟเวอร์ของไคลเอ็นต์

## ข้อควรพิจารณาด้านความปลอดภัย

ความปลอดภัยควรเป็นสิ่งสำคัญอันดับแรกในการติดตั้งใช้งานเซิร์ฟเวอร์ทุกชนิด โดยเฉพาะเมื่อใช้การขนส่งผ่าน HTTP เช่น Streamable HTTP ใน MCP

เมื่อติดตั้งใช้งานเซิร์ฟเวอร์ MCP ที่ใช้การขนส่งผ่าน HTTP ความปลอดภัยเป็นประเด็นสำคัญอย่างยิ่งที่ต้องใส่ใจทั้งช่องทางการโจมตีและกลไกการป้องกันหลายประการ

### ภาพรวม

ความปลอดภัยเป็นเรื่องสำคัญเมื่อต้องเปิดให้เข้าถึงเซิร์ฟเวอร์ MCP ผ่าน HTTP Streamable HTTP เพิ่มพื้นที่เสี่ยงต่อการโจมตีใหม่ ๆ และจำเป็นต้องกำหนดค่าอย่างรอบคอบ

ข้อควรพิจารณาด้านความปลอดภัยที่สำคัญมีดังนี้:

- **การตรวจสอบ Host และ Origin**: ตรวจสอบ Host ของ HTTP และส่วนหัว `Origin`
  ตามที่การขนส่งกำหนด เพื่อช่วยป้องกันการโจมตี DNS rebinding
  การตรวจสอบ Origin ไม่ใช่การยืนยันตัวตน ไคลเอ็นต์ที่ไม่ใช่เบราว์เซอร์สามารถละเว้นส่วนหัวนี้ได้
- **การผูกกับ loopback**: สำหรับการพัฒนาในเครื่อง ให้ผูกกับที่อยู่ loopback
  เช่น `127.0.0.1` แทนการผูกกับอินเทอร์เฟซสาธารณะ
- **การยืนยันตัวตน**: ติดตั้งระบบยืนยันตัวตน (เช่น คีย์ API หรือ OAuth) สำหรับการติดตั้งใช้งานจริง
- **CORS**: กำหนดค่า Cross-Origin Resource Sharing (CORS) เพื่อจำกัดการเข้าถึง
- **HTTPS**: ใช้ HTTPS ในระบบใช้งานจริงเพื่อเข้ารหัสการรับส่งข้อมูล

### แนวทางปฏิบัติที่ดีที่สุด

นอกจากนี้ แนวทางปฏิบัติที่ดีที่สุดในการรักษาความปลอดภัยของเซิร์ฟเวอร์สตรีมมิง MCP มีดังนี้:

- อย่าเชื่อถือคำขอขาเข้าโดยไม่ตรวจสอบ
- ตรวจสอบการเข้าถึงและข้อผิดพลาด โดยไม่บันทึกข้อมูลรับรองหรือข้อมูลอินพุตที่ละเอียดอ่อน
- อัปเดตการพึ่งพาเป็นประจำเพื่อแก้ไขช่องโหว่ด้านความปลอดภัย

### ความท้าทาย

คุณอาจพบความท้าทายต่อไปนี้เมื่อติดตั้งใช้งานการรักษาความปลอดภัยในเซิร์ฟเวอร์สตรีมมิง MCP:

- การสร้างสมดุลระหว่างความปลอดภัยกับความสะดวกในการพัฒนา
- การรับรองความเข้ากันได้กับสภาพแวดล้อมไคลเอ็นต์ที่หลากหลาย

## การอัปเกรดจาก SSE เป็น Streamable HTTP

สำหรับแอปพลิเคชันที่ใช้การขนส่ง HTTP+SSE แบบเดิม ให้ย้ายไปใช้ Streamable
HTTP. Server-Sent Events (SSE) ยังคงเป็นรูปแบบการตอบกลับภายใน Streamable HTTP

### เหตุใดจึงควรอัปเกรด

ใช้ Streamable HTTP รุ่นใหม่สำหรับเซิร์ฟเวอร์ MCP ระยะไกล SSE ยังคงใช้เข้ารหัส
ความคืบหน้าในการตอบกลับ POST ได้ แต่ไม่ใช่เหตุผลที่จะคงการขนส่ง HTTP+SSE แบบแยกเดี่ยวหรือเซสชันโปรโตคอลที่เลิกใช้แล้ว
ไว้

### ขั้นตอนการย้ายระบบ

ต่อไปนี้คือวิธีย้ายจาก HTTP+SSE ไปใช้ Streamable HTTP:

- **อัปเดตเซิร์ฟเวอร์** ให้เป็นแอป HTTP แบบไร้สถานะตามที่แสดงในโซลูชันที่เช็กอินไว้
- **กำหนดเวอร์ชันไคลเอ็นต์** เป็น `2026-07-28` และค้นหาความสามารถจริงอย่างชัดเจน
- **แนบฟังก์ชันเรียกกลับสำหรับความคืบหน้า** ให้กับการเรียกใช้เครื่องมือที่ใช้เวลานานแต่ละครั้ง
- **ทดสอบสัญญาการรับส่งข้อมูล**: ข้อมูลเมตาของคำขอ ส่วนหัวสำหรับการกำหนดเส้นทาง ผลลัพธ์ที่สมบูรณ์
  การตรวจสอบ Host และ/Origin ที่ไม่รองรับ

### การรักษาความเข้ากันได้

ตัวอย่างเหล่านี้ปฏิเสธการเจรจาแบบเดิมแทนที่จะลดระดับการทำงานโดยไม่แจ้งให้ทราบ
ย้ายไคลเอ็นต์และเซิร์ฟเวอร์พร้อมกัน หากจำเป็นต้องมีปลายทางแยกต่างหากเพื่อรองรับความเข้ากันได้ในระบบจริง
ให้แยกปลายทางนั้นออกมาและบันทึกกำหนดการเลิกใช้งาน โดยปลายทางดังกล่าวไม่ได้เป็นส่วนหนึ่ง
ของตัวอย่างที่ใช้ข้อกำหนดปัจจุบันเหล่านี้

### ความท้าทาย

โปรดจัดการความท้าทายต่อไปนี้ระหว่างการย้ายระบบ:

- ตรวจสอบให้แน่ใจว่าได้อัปเดตไคลเอ็นต์ทั้งหมดแล้ว
- จัดการความแตกต่างในการส่งการแจ้งเตือน

### งาน: สร้างแอป MCP สำหรับสตรีมมิงด้วยตนเอง

**สถานการณ์:**
สร้างเซิร์ฟเวอร์และไคลเอ็นต์ MCP โดยเซิร์ฟเวอร์จะประมวลผลรายการ (เช่น ไฟล์หรือเอกสาร) และส่งการแจ้งเตือนสำหรับแต่ละรายการที่ประมวลผล ไคลเอ็นต์ควรแสดงการแจ้งเตือนแต่ละรายการเมื่อได้รับ

**ขั้นตอน:**

1. สร้างเครื่องมือฝั่งเซิร์ฟเวอร์ที่ประมวลผลรายการและส่งการแจ้งเตือนสำหรับแต่ละรายการ
2. สร้างไคลเอ็นต์ที่มีฟังก์ชันเรียกกลับสำหรับความคืบหน้าแยกตามการเรียกใช้ เพื่อแสดงการอัปเดต
3. ทดสอบการติดตั้งใช้งานโดยเรียกใช้ทั้งเซิร์ฟเวอร์และไคลเอ็นต์ แล้วสังเกตการแจ้งเตือน

[โซลูชัน](./solution/README.md)

## สรุป

Streamable HTTP ส่งคำขอที่สมบูรณ์ในตัวเอง และสามารถส่งการแจ้งเตือนความคืบหน้า
ระหว่างที่คำขอกำลังทำงาน ตัวอย่างการวนกลับภายในเครื่องจำเป็นต้องมี
มาตรการควบคุมความปลอดภัยเพิ่มเติมก่อนนำไปใช้งานจากระยะไกล

## ตรวจสอบความเข้าใจ

การแจ้งเตือนความคืบหน้าที่มีขอบเขตเฉพาะคำขอจะมาถึงที่ใด ในสตรีมการตอบกลับ
ของคำขอที่ทำให้เกิดการแจ้งเตือนเหล่านั้น ก่อนการตอบกลับขั้นสุดท้าย

## อ่านเพิ่มเติมและขั้นตอนถัดไป

หากต้องการเรียนรู้ต่อเกี่ยวกับการสตรีม MCP และเพิ่มพูนความรู้ ส่วนนี้มีแหล่งข้อมูลเพิ่มเติมและขั้นตอนถัดไปที่แนะนำสำหรับการสร้างแอปพลิเคชันขั้นสูงยิ่งขึ้น

### อ่านเพิ่มเติม

- [Microsoft: อ่านสตรีมการตอบกลับ HTTP ใน .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Server-Sent Events (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS ใน ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: คำขอแบบสตรีมมิง](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### ขั้นตอนถัดไป

- ลองสร้างเครื่องมือ MCP ขั้นสูงยิ่งขึ้นที่ใช้การสตรีมสำหรับการวิเคราะห์แบบเรียลไทม์ แชต หรือการแก้ไขร่วมกัน
- ลองผสานการสตรีม MCP เข้ากับเฟรมเวิร์กส่วนหน้า (เช่น React, Vue เป็นต้น) เพื่ออัปเดต UI แบบเรียลไทม์
- ถัดไป: [การดีบักด้วย MCP Inspector](../13-mcp-inspector/README.md).
- ไม่บังคับ: [ใช้ Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
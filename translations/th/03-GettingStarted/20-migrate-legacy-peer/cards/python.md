# การ์ดการย้ายระบบ Python

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ใช้การ์ดนี้เพื่อย้ายเซิร์ฟเวอร์และไคลเอ็นต์ MCP ของ Python จาก SDK 1.x
(วันที่ 2025-11-25 และก่อนหน้า) ไปยัง MCP Python SDK 2.3.0 (2026-07-28). Python เป็น
แทร็กที่รันได้ในแล็บ ทุก snippet และ trace ในเอกสารนี้ทดสอบด้วย `mcp==2.3.0`
บน Python 3.13 คู่มืออย่างเป็นทางการคือ
[การย้ายไป v2](https://py.sdk.modelcontextprotocol.io/migration/).

## เซิร์ฟเวอร์: `FastMCP` กลายเป็น `MCPServer`

ส่วน
[เปลี่ยนชื่อ FastMCP เป็น MCPServer](https://py.sdk.modelcontextprotocol.io/migration/#fastmcp-renamed-to-mcpserver)
ในคู่มืออธิบายการเปลี่ยนชื่อ ส่วน `mcp.server.fastmcp` ไม่มีแพ็กเกจนี้อีกต่อไปใน
2.3.0.

```python
# Before: SDK 1.x
from mcp.server.fastmcp import FastMCP

server = FastMCP("modern-weather")
```

```python
# After: SDK 2.3.0 (solution/python/modern_peer.py)
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

ภายในเครื่องมือ `ctx.fastmcp` ตอนนี้คือ `ctx.mcp_server`. ส่วน `@server.tool()`
ฟังก์ชันของคุณไม่เปลี่ยนแปลงไปจากเดิม ในการสื่อสารผ่าน stdio `server.run()` ตอบกลับ
`server/discover` และสำหรับแต่ละคำขอ `_meta` สำหรับ 2026-07-28 และยังคงยอมรับ
การ `initialize` จับมือจากไคลเอ็นต์รุ่นเก่า นั่นจึงเป็นเหตุผลที่โปรเซสเดียวสร้าง
trace ทั้งก่อนและหลังได้ดังที่แสดงด้านล่าง

## ไคลเอ็นต์: การแบ่งชั้นอย่างชัดเจนเปลี่ยนเป็น `Client(target)`

ใน 1.x คุณสร้างสามชั้นด้วยตัวเอง ได้แก่ transport, session และ
`initialize` การจับมือ การแบ่งชั้นดังกล่าวยังทำงานบน 2.3.0 และยังสื่อสารด้วย
2025-11-25 นี่คือวิธีที่แล็บบันทึก trace ก่อนการเปลี่ยนแปลง (`capture_before` ใน
`probe_client.py`).

```python
# Before: explicit transport, session, and handshake
from mcp import ClientSession, StdioServerParameters, stdio_client

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        init = await session.initialize()  # always 2025-11-25 here
        result = await session.call_tool("get_forecast", {"city": "Seattle"})
```

ใน 2.3.0 `Client` จัดการทั้งสามชั้นและเลือกโปรโตคอลด้วย `mode`
([ไคลเอ็นต์ใช้ mode='auto' เป็นค่าเริ่มต้น](https://py.sdk.modelcontextprotocol.io/migration/#client-defaults-to-modeauto)):

```python
# After: one object, and you choose how it negotiates
from mcp import Client, StdioServerParameters

params = StdioServerParameters(command="python", args=["modern_peer.py"])
async with Client(params) as client:  # mode="auto"
    result = await client.call_tool("get_forecast", {"city": "Seattle"})
    print(client.protocol_version, result.structured_content)
```

| `mode` | สิ่งแรกที่ส่งผ่านสาย | เมื่อเชื่อมต่อกับ `modern_peer.py` |
| --- | --- | --- |
| `"auto"` (ค่าเริ่มต้น) | `server/discover`. เมื่อตอบกลับแบบเดิม จะ fallback ไปใช้ `initialize`. | `2026-07-28` |
| `"2026-07-28"` | ไม่มีอะไร ไคลเอ็นต์ใช้เวอร์ชันนั้นโดยไม่ตรวจสอบก่อน | `2026-07-28` |
| `"legacy"` | `initialize`, เหมือนกับ 1.x ทุกไบต์ | `2025-11-25` |

คอลัมน์ที่สามคือผลลัพธ์ที่พิมพ์ออกมา `client.protocol_version` จากการเรียกใช้
snippet ด้วยแต่ละโหมด ฟิลด์ `mode` และ docstring ของฟิลด์นี้อยู่ที่
`mcp/client/client.py` L335-342 และ `Client.__aenter__` (L452-475) เป็นเงื่อนไขที่ตรวจสอบ
ฟิลด์นี้: `"legacy"` เรียกใช้ `initialize`, `"auto"` เรียกใช้ `negotiate_auto`และการ
การกำหนดเวอร์ชันตายตัวเรียกใช้ `adopt` โดยไม่มีการตรวจสอบก่อน (L467).

### ค่าเริ่มต้นสองข้อที่ควรรู้ก่อนนำไปใช้

- **`mode="auto"` fallback เมื่อเกิดข้อผิดพลาดเกือบทุกประเภท.** `negotiate_auto`
  (`mcp/client/_probe.py` L52-114) เรียกใช้ `initialize()` สำหรับข้อผิดพลาด JSON-RPC ทุกประเภท
  ยกเว้น -32022 ที่ไม่มีเวอร์ชันร่วมกัน (L71-81). เมื่อใช้ HTTP
  transport จะเปลี่ยน 401 ที่ไม่มีเนื้อหาให้เป็นข้อผิดพลาด JSON-RPC ดังนั้นเมื่อไม่มีโทเค็น
  จะลดระดับการเชื่อมต่อ การทดสอบ
  `test_sdk_auto_mode_downgrades_on_a_bare_401` บันทึกกรณีนี้ไว้ ส่วน
  `negotiate()` เข้มงวดกว่า: ข้อผิดพลาดด้านสิทธิ์หรือ HTTP 401/403 จะไม่เลือก
  ยุคใดเลย
- **การกำหนดเวอร์ชันตายตัว `mode` ไม่ส่งการตรวจสอบก่อน.** เมื่อเชื่อมต่อกับเซิร์ฟเวอร์รุ่นเก่าที่ไม่ได้ตรวจสอบ
  หา `initialize`คำขอแรกจะเป็น `tools/call`จริงของคุณ และเซิร์ฟเวอร์รุ่นเก่า
  จะทำงานนั้น จากนั้น SDK จึงปฏิเสธคำตอบ เพราะผลลัพธ์ไม่มี
  ไม่มี `resultType`. การทดสอบ
  `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` แสดงให้เห็นว่า
  การเรียกทำงานไปแล้วก่อนที่ไคลเอ็นต์จะตรวจพบ หากมีผลข้างเคียง ให้ตรวจสอบก่อน
  ด้วย `negotiate()` ในแล็บนี้ หรือใช้ `mode="auto"` พร้อมจัดการการยืนยันตัวตนของคุณเอง
  .

ระยะหมดเวลาของการตรวจสอบใน `mode="auto"` คือ `DISCOVER_TIMEOUT_SECONDS = 10.0`
(`mcp/client/session.py` L68). ค่านี้ไม่ใช่ `Client` อาร์กิวเมนต์ ดังนั้น
`negotiate()` ของแล็บจึงใช้ `probe_timeout` แทน และการทดสอบกำหนดให้เป็น 0.5 วินาที

## trace ที่บันทึกไว้

นี่คือการเรียก `get_forecast` แบบเดียวกันเมื่อเชื่อมต่อกับ `modern_peer.py`เดียวกัน จาก
trace ที่ commit ไว้ โดยตัดบรรทัดให้สั้นด้วย `…`.

**ก่อน** (`traces/before-2025-11-25.jsonl`): มีการจับมือ จากนั้นจึงเป็นคำขอเปล่า

```json
{"seq": 1, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "migration-lab", "version": "1.0.0"}}}}
{"seq": 2, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"capabilities": {…}, "protocolVersion": "2025-11-25", "serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}
{"seq": 3, "dir": "client->server", "message": {"jsonrpc": "2.0", "method": "notifications/initialized"}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}}}}
```

**หลัง** (`traces/after-2026-07-28.jsonl`): ตรวจสอบหนึ่งครั้ง จากนั้นทุกคำขอ
จะมี `_meta`ของตัวเอง และทุกผลลัพธ์จะมี `resultType`.

```json
{"seq": 2, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 1, "method": "server/discover", "params": {"_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", "io.modelcontextprotocol/clientInfo": {"name": "migration-lab", "version": "1.0.0"}, "io.modelcontextprotocol/clientCapabilities": {}}}}}
{"seq": 3, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 1, "result": {"cacheScope": "private", "capabilities": {…}, "resultType": "complete", "supportedVersions": ["2026-07-28"], "ttlMs": 0, "_meta": {"io.modelcontextprotocol/serverInfo": {"name": "modern-weather", "version": "2.0.0"}}}}}
{"seq": 7, "dir": "client->server", "message": {"jsonrpc": "2.0", "id": 3, "method": "tools/call", "params": {"name": "get_forecast", "arguments": {"city": "Seattle"}, "_meta": {"io.modelcontextprotocol/protocolVersion": "2026-07-28", …}}}}
{"seq": 8, "dir": "server->client", "message": {"jsonrpc": "2.0", "id": 3, "result": {"content": […], "isError": false, "resultType": "complete", "structuredContent": {"city": "Seattle", "temperature_c": 21.5, "conditions": "sunny"}, "_meta": {…}}}}
```

การเปลี่ยนชื่อ import ไม่ได้แสดงสิ่งเหล่านี้ แต่ trace แสดงให้เห็นว่าไม่มี `initialize`, ไม่มี
`notifications/initialized`และมีเวอร์ชันในทุกคำขอ `prove_revision()`
ใน `probe_client.py` อ่าน trace และส่งคืน `legacy 2025-11-25` สำหรับ
ไฟล์แรก และ `modern 2026-07-28` สำหรับไฟล์ที่สอง
`test_committed_traces_prove_old_and_new` ตรวจสอบเรื่องนี้ และ
`test_fresh_captures_match_the_committed_traces` จะล้มเหลวหากการบันทึกใหม่
แตกต่างจากไฟล์ที่ commit ไว้

## การตรวจสอบใน SDK 2.3 `x-mcp-header` เมื่อลงทะเบียนเครื่องมือ

หน้าเครื่องมือของ 2026-07-28 ระบุว่า `x-mcp-header` "MUST ใช้กับ
พารามิเตอร์ที่มีชนิดข้อมูลพื้นฐานเท่านั้น (integer, string, boolean). พารามิเตอร์ที่มี
ชนิด number ไม่ได้รับอนุญาต"
([คำจำกัดความของเครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)).
ตั้งแต่ 2.3.0 เป็นต้นไป SDK จะบังคับใช้ข้อกำหนดนี้เมื่อลงทะเบียนเครื่องมือ ไม่ใช่เมื่อไคลเอ็นต์
เรียกใช้ โดย
[บันทึกประจำรุ่น 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
ระบุว่า `@mcp.tool()`, `add_tool`และ `Tool.from_function` ยกข้อผิดพลาด
`InvalidSignature` (PR #3620). ใน SDK ที่ติดตั้งไว้ การยกข้อผิดพลาดอยู่ที่
`mcp/server/mcpserver/tools/base.py` L109 และกฎอยู่ที่
`mcp/shared/inbound.py` L191-232

```python
from typing import Annotated

from pydantic import Field

@server.tool()  # raises InvalidSignature: ... invalid x-mcp-header annotation ...
def by_number(region: Annotated[float, Field(json_schema_extra={"x-mcp-header": "Region"})]) -> str:
    return str(region)
```

`test_x_mcp_header_is_validated_at_registration` พิสูจน์เรื่องนี้: พารามิเตอร์ `float`
จะทำให้เกิดข้อผิดพลาดที่ decorator และ annotation เดียวกันบนพารามิเตอร์ `str`
จะลงทะเบียนได้ หากเซิร์ฟเวอร์ 1.x มี annotation ของ header บนพารามิเตอร์ `float`,
`str | None`ที่เป็น list หรือ enum ตอนนี้จะเกิดข้อผิดพลาดขณะ import สำหรับ
header ที่ไม่บังคับ บันทึกประจำรุ่นระบุให้ใช้
`Annotated[str | None, WithJsonSchema({"type": "string", "x-mcp-header": "Region"})] = None`.

## การเปลี่ยนชื่ออื่นที่คุณจะพบ

จาก [คู่มือการย้ายระบบ](https://py.sdk.modelcontextprotocol.io/migration/):

- `McpError` ตอนนี้คือ `MCPError`
  ([เปลี่ยนชื่อ McpError](https://py.sdk.modelcontextprotocol.io/migration/#mcperror-renamed-to-mcperror)).
- `streamablehttp_client` ถูกนำออกแล้ว ให้ใช้ `streamable_http_client`หรือส่ง
  สตริง URL ไปยัง `Client`
  ([streamablehttp_client ถูกนำออกแล้ว](https://py.sdk.modelcontextprotocol.io/migration/#streamablehttp_client-removed)).
- `httpx` และ `httpx-sse` ถูกแทนที่ด้วย `httpx2`
  ([การสลับไปใช้ httpx2](https://py.sdk.modelcontextprotocol.io/migration/#httpx-and-httpx-sse-replaced-by-httpx2)).
- หากเวิร์กโฟลว์ stdio ของคุณอาศัย sampling, elicitation หรือ
  roots ที่เริ่มต้นโดยเซิร์ฟเวอร์ คู่มือระบุให้ส่ง `mode="legacy"`. การเชื่อมต่อ 2026-07-28
  ปฏิเสธสิ่งเหล่านี้ด้วย `NoBackChannelError`.

## เรียกใช้ transcript ร่วม

บทเรียนหลักแบบ [stateless](../../17-stateless-core/README.md) มี
[transcript บนสาย](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) หนึ่งชุดที่เซิร์ฟเวอร์ของทุก
ภาษาต้องเล่นซ้ำ ตั้งแต่
`03-GettingStarted\17-stateless-core\solution\python`:

```powershell
python -m pip install -r requirements.txt
python -W error ..\..\test_transcript.py -- python -W error server.py
```

คาดว่าจะได้ `Ran 1 test` และ `OK`. ผลลัพธ์นี้สังเกตได้จากการ์ดนี้

จากนั้นเรียกใช้ชุดทดสอบของแล็บนี้จาก
`03-GettingStarted\20-migrate-legacy-peer\solution\python` (เพื่อดู
[README](../solution/python/README.md)):

```powershell
python -W error -m unittest -v test_migration
```

คาดว่าจะได้ `Ran 20 tests` และ `OK`.

กลับไปยัง [ภาพรวมบทเรียน](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
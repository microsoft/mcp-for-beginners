# การทดสอบและการดีบัก

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ระดับกลาง **เวลาโดยประมาณในการวางแผน:** 45–90 นาที ไม่รวมเวลาตั้งค่า
**ข้อกำหนดเบื้องต้น:** [Inspector](../13-mcp-inspector/README.md) และขั้นตอนด้านความปลอดภัย
ที่อธิบายไว้ใน [เส้นทางการเรียนรู้](../README.md#your-learning-path).

**เส้นทางการเรียนรู้:**
[ก่อนหน้า: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[ถัดไป: การปรับใช้](../09-deployment/README.md).

ก่อนเริ่มทดสอบเซิร์ฟเวอร์ MCP คุณควรทำความเข้าใจเครื่องมือที่มีให้ใช้และแนวทางปฏิบัติที่ดีที่สุดสำหรับการดีบัก การทดสอบอย่างมีประสิทธิภาพช่วยให้มั่นใจว่าเซิร์ฟเวอร์ทำงานตามที่คาดไว้ และช่วยให้คุณระบุและแก้ไขปัญหาได้อย่างรวดเร็ว ส่วนต่อไปนี้จะอธิบายแนวทางที่แนะนำสำหรับตรวจสอบความถูกต้องของการติดตั้งใช้งาน MCP

## ภาพรวม

บทเรียนนี้ครอบคลุมวิธีเลือกแนวทางการทดสอบและเครื่องมือทดสอบที่มีประสิทธิภาพสูงสุด

ชุดทดสอบ [เกณฑ์ตรวจสอบจากต้นทางที่ตรึงเวอร์ชันไว้](../../.github/conformance/README.md) ครอบคลุมการทดสอบ
ทั้งสองบทบาท ได้แก่ สถานการณ์ทดสอบเซิร์ฟเวอร์ที่กำหนด 37 รายการ และสถานการณ์ทดสอบไคลเอนต์ Python SDK ที่กำหนด 32 รายการ
พร้อมการทดสอบเชิงลบและหลักฐานการสื่อสารที่เก็บรักษาไว้ งานเซิร์ฟเวอร์ที่ผ่าน
การตรวจสอบโดยคำนึงถึงค่าพื้นฐานยังคงรายงานข้อผิดพลาดที่ทราบอยู่ ไม่ได้หมายความว่า
ผ่านการตรวจสอบความสอดคล้องอย่างสมบูรณ์ ส่วนเกณฑ์ตรวจสอบไคลเอนต์ไม่มีค่าพื้นฐานสำหรับข้อผิดพลาด และข้อยกเว้น
สำหรับ legacy-mock ที่มีบันทึกไว้ไม่ถือเป็นหลักฐานการสื่อสารในเดือนกรกฎาคม

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- อธิบายแนวทางการทดสอบรูปแบบต่าง ๆ
- ใช้เครื่องมือต่าง ๆ เพื่อทดสอบโค้ดของคุณได้อย่างมีประสิทธิภาพ


## การทดสอบเซิร์ฟเวอร์ MCP

MCP มีเครื่องมือที่ช่วยให้คุณทดสอบและดีบักเซิร์ฟเวอร์ได้ดังนี้:

- **MCP Inspector**: เครื่องมือบรรทัดคำสั่งที่ใช้งานได้ทั้งในรูปแบบเครื่องมือ CLI และเครื่องมือแบบภาพ
- **การทดสอบด้วยตนเอง**: คุณสามารถใช้เครื่องมืออย่าง curl เพื่อส่งคำขอเว็บได้ แต่ใช้เครื่องมือใดก็ได้ที่ส่งคำขอ HTTP ได้
- **การทดสอบหน่วย**: คุณสามารถใช้เฟรมเวิร์กทดสอบที่ต้องการเพื่อทดสอบฟีเจอร์ของทั้งเซิร์ฟเวอร์และไคลเอนต์ได้

### การใช้ MCP Inspector

Inspector สร้างขึ้นด้วย Node.js ส่วน `npx` คำสั่งนี้สามารถดาวน์โหลดแพ็กเกจได้
หากแพ็กเกจนั้นยังไม่มีในเครื่อง โดย npm อาจแคชแพ็กเกจที่ดาวน์โหลดไว้

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ช่วยให้คุณทำสิ่งต่อไปนี้ได้:

- **ค้นหาความสามารถของเซิร์ฟเวอร์**: ตรวจหารีซอร์ส เครื่องมือ และพรอมป์ต์ที่พร้อมใช้งานโดยอัตโนมัติ
- **ทดสอบการเรียกใช้เครื่องมือ**: ลองใช้พารามิเตอร์ต่าง ๆ และดูการตอบกลับได้แบบเรียลไทม์
- **ดูข้อมูลเมตาของเซิร์ฟเวอร์**: ตรวจสอบข้อมูลเซิร์ฟเวอร์ สคีมา และการกำหนดค่า

สร้าง [เซิร์ฟเวอร์ TypeScript ตัวแรก](../01-first-server/solution/typescript/README.md)
แล้วเรียกใช้คำสั่งต่อไปนี้จากไดเรกทอรีของเซิร์ฟเวอร์:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

คำสั่งนี้จะเริ่ม Inspector และเซิร์ฟเวอร์ภายในเครื่องที่เลือกไว้ เปิด
ลิงก์ที่แสดงเพื่อไปยังอินเทอร์เฟซเว็บ เลือกยุคของโปรโตคอลสมัยใหม่ แล้ว
เชื่อมต่อเพื่อตรวจสอบเครื่องมือ รีซอร์ส และพรอมป์ต์ของเซิร์ฟเวอร์

ภาพต่อไปนี้แสดง Inspector 0.10.2 ก่อนเชื่อมต่อเซิร์ฟเวอร์ภายในเครื่อง
อินเทอร์เฟซปัจจุบันอาจแตกต่างออกไป

![Inspector เวอร์ชันก่อนหน้าที่แสดงเซิร์ฟเวอร์ Node แบบ stdio ซึ่งยังไม่ได้เชื่อมต่อ](../../../../translated_images/th/connect.141db0b2bd05f096.webp)

คุณยังสามารถเรียกใช้เครื่องมือนี้ในโหมด CLI ได้ โดยเพิ่ม `--cli` แอตทริบิวต์ ตัวอย่างต่อไปนี้แสดงการเรียกใช้เครื่องมือในโหมด "CLI" เพื่อแสดงรายการเครื่องมือทั้งหมดบนเซิร์ฟเวอร์:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

หากรีจิสทรี npm ของคุณค้นหา Inspector 2.18.0 ไม่พบ ให้ใช้
[คำแนะนำในการสร้างจากซอร์สโค้ด](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
เพื่อเป็นทางเลือกที่ใช้ได้เฉพาะ CLI

### การทดสอบด้วยตนเอง

นอกจากการเรียกใช้เครื่องมือ inspector เพื่อทดสอบความสามารถของเซิร์ฟเวอร์แล้ว อีกแนวทางที่คล้ายกันคือเรียกใช้ไคลเอนต์ที่รองรับ HTTP เช่น curl

คำขอ HTTP สมัยใหม่เป็นอิสระต่อกัน ไม่มีแฮนด์เชกสำหรับเริ่มต้นหรือ
ID เซสชันโปรโตคอล เริ่มเซิร์ฟเวอร์ TypeScript ที่มีการยืนยันตัวตนแบบ [พื้นฐาน](../11-simple-auth/code/basic/typescript/README.md)
โดย `http://127.0.0.1:8000/mcp`กำหนดค่า `MCP_TOKEN` เป็นความลับที่สร้างขึ้นภายในเครื่อง
ในเชลล์ทั้งสอง ตัวอย่าง Bash ต่อไปนี้ใช้ curl หากใช้ PowerShell
ให้ใช้ `curl.exe` และรูปแบบไวยากรณ์ของตัวแปรสภาพแวดล้อมที่เกี่ยวข้อง

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

ผลลัพธ์การสื่อสารที่สำเร็จจะมี `resultType: "complete"`การค้นหาและรายการต่าง ๆ ยังมีข้อมูลเมตาแคช เช่น
และ `ttlMs` ด้วย Inspector และ SDK `cacheScope`เมธอดอำนวยความสะดวกอาจปรับรูปแบบฟิลด์เหล่านี้จนไม่ปรากฏ ตรวจสอบการตอบกลับดิบ
เมื่อยืนยันสัญญาการสื่อสาร ส่วนแก้ไขโปรโตคอลที่ไม่รองรับจะส่งกลับข้อผิดพลาด
ข้อผิดพลาด
`-32022`ข้อมูลรับรองที่ขาดหายไปจะส่งกลับ HTTP 401 ส่วน Host และ Origin ที่ถูกปฏิเสธ
จะส่งกลับ 403 ตัวอย่างนี้ไม่มีสตรีม GET แบบแยกเดี่ยว

ใช้ [ชุดทดสอบโปรโตคอล JS/TS แบบอัตโนมัติ](../tests/javascript/README.md) เพื่อ
ตรวจสอบสัญญาเหล่านี้ซ้ำได้อย่างสม่ำเสมอโดยไม่ต้องใช้ข้อมูลรับรองบนคลาวด์

### การทดสอบหน่วย

สร้างการทดสอบหน่วยสำหรับเครื่องมือและรีซอร์สของคุณ เพื่อให้มั่นใจว่าทำงานตามที่คาดไว้ ต่อไปนี้คือตัวอย่างโค้ดทดสอบ
ติดตั้ง [ข้อกำหนดการทดสอบ Python ที่ใช้ร่วมกัน](../tests/python/README.md),
บันทึกตัวอย่างนี้เป็นไฟล์ `test_example.py`แล้วเรียกใช้ในสภาพแวดล้อมเดียวกัน:

```sh
python -m pytest -q test_example.py
```

เมื่อรันผ่าน จะแสดงผลการทดสอบหนึ่งรายการ

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

โค้ดก่อนหน้านี้ทำสิ่งต่อไปนี้:

- ใช้เฟรมเวิร์ก pytest ซึ่งช่วยให้คุณสร้างการทดสอบเป็นฟังก์ชันและใช้คำสั่ง assert ได้
- สร้างเซิร์ฟเวอร์ MCP พร้อม `add` เครื่องมือ
- ใช้คำสั่ง `assert` เพื่อตรวจสอบว่าเงื่อนไขบางอย่างเป็นจริง

ดูตัวอย่างเพิ่มเติมได้ที่ [การทดสอบเมธอด list ของ Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

เมื่อมีไฟล์ข้างต้นแล้ว คุณสามารถทดสอบเซิร์ฟเวอร์ของตนเองเพื่อให้แน่ใจว่ามีการสร้างความสามารถต่าง ๆ ตามที่ควร

SDK หลักทั้งหมดมีส่วนการทดสอบในลักษณะเดียวกัน คุณจึงปรับใช้ให้เหมาะกับรันไทม์ที่เลือกได้

### สามเครื่องมือ สามคำถาม

ผลลัพธ์สีเขียวจากเครื่องมือหนึ่งไม่ได้ตอบคำถามของเครื่องมืออื่น:

| หลักฐาน | คำถามที่ตอบได้ | สิ่งที่ไม่ได้พิสูจน์ |
| --- | --- | --- |
| การเรียกใช้สำเร็จใน Inspector 2.18.0 | ไคลเอนต์นี้เข้าถึงเซิร์ฟเวอร์และรับผลลัพธ์ได้หนึ่งครั้งหรือไม่ | โปรโตคอลเวอร์ชันใดที่ทำงานอยู่ หรือเซิร์ฟเวอร์จัดการข้อมูลนำเข้าที่ไม่ถูกต้องอย่างไร |
| การกู้คืนแพ็กเกจ | ติดตั้ง SDK เวอร์ชันที่ตรึงไว้ได้หรือไม่ | โค้ดใช้ API สมัยใหม่หรือเจรจาต่อรองได้หรือไม่ `2026-07-28` |
| สถานการณ์ทดสอบความสอดคล้องจากต้นทางที่ผ่าน | เซิร์ฟเวอร์เป็นไปตามข้อกำหนดที่ระบุไว้ข้อหนึ่งของสเปกหรือไม่ | เครื่องมือของคุณถูกต้อง หรือสถานการณ์ทดสอบที่คุณไม่ได้เรียกใช้จะผ่านหรือไม่ |

รีโพซิทอรีนี้เรียกใช้เกณฑ์ตรวจสอบความสอดคล้องจากต้นทางที่ตรึงเวอร์ชันไว้ใน CI คู่มือ
[เกณฑ์ตรวจสอบความสอดคล้อง](../../.github/conformance/README.md) ระบุ
เวอร์ชันแพ็กเกจ คอมมิต และสถานการณ์ทดสอบที่แน่นอน รวมถึงเซิร์ฟเวอร์ที่จงใจทำให้ผิดพลาด
ซึ่งต้องทำให้งานล้มเหลว ใช้เป็นแบบอย่างสำหรับ CI ของคุณเอง โดยตรึงเวอร์ชัน
ชุดทดสอบ บันทึกว่าสถานการณ์ใดทำงานบ้าง และเก็บฟิกซ์เจอร์เชิงลบไว้หนึ่งรายการ

## ตรวจสอบความเข้าใจ

เหตุใดจึงควรทดสอบอาร์กิวเมนต์ของเครื่องมือที่ไม่ถูกต้อง การทดสอบนี้ตรวจสอบว่าข้อมูลนำเข้าที่ไม่ถูกต้องทำให้เกิด
ข้อผิดพลาด แทนที่จะถูกเข้าใจผิดว่าเป็นผลลัพธ์ที่สำเร็จ

## สรุป

ใช้ Inspector เพื่อสำรวจแบบโต้ตอบ ใช้ HTTP ดิบเพื่อตรวจสอบรายละเอียดการสื่อสาร และ
ใช้การทดสอบอัตโนมัติเพื่อตรวจสอบซ้ำได้อย่างสม่ำเสมอ

## ตัวอย่าง 

- [เครื่องคิดเลข Java](../samples/java/calculator/README.md)
- [เครื่องคิดเลข .NET](../samples/csharp/README.md)
- [เครื่องคิดเลข JavaScript](../samples/javascript/README.md)
- [เครื่องคิดเลข TypeScript](../samples/typescript/README.md)
- [เครื่องคิดเลข Python](../samples/python/README.md)

## แหล่งข้อมูลเพิ่มเติม

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## ถัดไปคืออะไร

- ถัดไป: [การปรับใช้](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# การใช้เซิร์ฟเวอร์ด้วย Microsoft Foundry Toolkit for Visual Studio Code

บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** เริ่มต้น; ไม่บังคับ **เวลาที่คาดว่าจะใช้:** 45–90 นาที ไม่รวม
การตั้งค่า **ข้อกำหนดเบื้องต้น:** [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md).

**เส้นทางเสริม:** เริ่มจาก [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md);
จากนั้นกลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path).

เมื่อสร้างเอเจนต์ AI คุณไม่ได้แค่สร้างคำตอบอัจฉริยะเท่านั้น แต่ยังต้องทำให้เอเจนต์ดำเนินการได้ด้วย นี่คือจุดที่ Model Context Protocol (MCP) เข้ามามีบทบาท MCP ช่วยให้เอเจนต์เข้าถึงเครื่องมือและบริการภายนอกได้อย่างง่ายดายและเป็นมาตรฐานเดียวกัน ลองนึกภาพว่าเป็นการเสียบเอเจนต์เข้ากับกล่องเครื่องมือที่เอเจนต์สามารถ *นำไปใช้* ได้จริง
นี่เป็นเพียงการเปรียบเทียบ ไม่ใช่ผลิตภัณฑ์ Microsoft Foundry Toolbox ดูข้อมูลได้ที่
[Toolkit กับ Toolbox กับ bridge](#toolkit-vs-toolbox-vs-bridge).

ลองนึกภาพว่าคุณเชื่อมต่อเอเจนต์กับเซิร์ฟเวอร์ MCP เครื่องคิดเลขของคุณ ทันใดนั้นเอเจนต์ก็สามารถคำนวณได้ เพียงได้รับพรอมต์อย่าง “47 คูณ 89 ได้เท่าไร” โดยไม่ต้องเขียนตรรกะตายตัวหรือสร้าง API แบบกำหนดเอง

## ภาพรวม

บทเรียนนี้ครอบคลุมวิธีเชื่อมต่อเซิร์ฟเวอร์ MCP เครื่องคิดเลขกับเอเจนต์โดยใช้
[Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit),
เพื่อให้เอเจนต์คำนวณผ่านภาษาธรรมชาติได้

Microsoft Foundry Toolkit ช่วยให้การพัฒนาและทดสอบแอปพลิเคชัน
AI แบบสร้างสรรค์ด้วยโมเดลที่โฮสต์ในเครื่องและบนคลาวด์เป็นเรื่องง่ายขึ้น

*หมายเหตุ*: ปัจจุบัน Toolkit รองรับเทมเพลต MCP สำหรับ Python และ TypeScript

## Toolkit กับ Toolbox กับ bridge

ชื่อสามชื่อที่คล้ายกันนี้มีความหมายต่างกัน
([อภิธานศัพท์](../../00-Introduction/glossary.md#foundry-toolkit)).

| ชื่อ | คืออะไร | ใช้เมื่อใด | ดูเพิ่มเติม |
| --- | --- | --- | --- |
| **Foundry Toolkit** | ส่วนขยาย VS Code ที่ใช้ในบทเรียนนี้ | คุณพัฒนาเอเจนต์และเซิร์ฟเวอร์ MCP ในตัวแก้ไขของคุณ | [ภาพรวม Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | ปลายทาง MCP ที่มีการจัดการในโปรเจ็กต์ Foundry สำหรับเครื่องมือหลายประเภท ได้แก่ เซิร์ฟเวอร์ MCP, OpenAPI, A2A, การค้นหาเว็บ และอื่นๆ | เอเจนต์หลายตัวต้องใช้ปลายทางที่มีการกำกับดูแลร่วมกัน; ต้องใช้ Azure (ทรัพยากรแบบชำระเงิน) | [ภาพรวม Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | รูปแบบที่ใช้ในหลักสูตร: โค้ดโฮสต์ของคุณนำเสนอเครื่องมือ MCP ให้เอเจนต์ Foundry ในรูปแบบเครื่องมือฟังก์ชัน | คุณต้องการให้โค้ดของคุณอนุมัติและเรียกใช้การเรียกใช้แต่ละครั้ง | [บทเรียน 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) และ [การเรียกใช้ฟังก์ชัน](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit สามารถสร้างโค้ดเริ่มต้นสำหรับ toolbox ได้ เครื่องมือ Toolbox ที่กำหนดเป็น
`require_approval=always` ไม่บล็อกการทำงาน `tools/call`ดังนั้นโค้ดของเอเจนต์จึงต้อง
[ถามผู้ใช้ก่อน](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **หมายเหตุเกี่ยวกับโพรโทคอล:** ยังไม่ได้
> ทดสอบความเข้ากันได้ของ Toolbox กับ MCP 2026-07-28; หลักสูตรนี้ไม่ได้ยืนยันความเข้ากันได้ ติดตามสถานะได้ที่
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- ใช้เซิร์ฟเวอร์ MCP ด้วย Microsoft Foundry Toolkit
- กำหนดค่าเอเจนต์เพื่อให้ค้นพบและใช้เครื่องมือที่เซิร์ฟเวอร์ MCP มีให้ได้
- ใช้เครื่องมือ MCP ผ่านภาษาธรรมชาติ

## แนวทาง

ภาพรวมของแนวทางที่เราจะใช้มีดังนี้:

- สร้างเอเจนต์และกำหนดพรอมต์ระบบ
- สร้างเซิร์ฟเวอร์ MCP ที่มีเครื่องมือเครื่องคิดเลข
- เชื่อมต่อ Agent Builder กับเซิร์ฟเวอร์ MCP
- ทดสอบการเรียกใช้เครื่องมือของเอเจนต์ผ่านภาษาธรรมชาติ

เยี่ยม ตอนนี้เมื่อเข้าใจขั้นตอนแล้ว เรามากำหนดค่าเอเจนต์ AI ให้ใช้ประโยชน์จากเครื่องมือภายนอกผ่าน MCP เพื่อเพิ่มขีดความสามารถกัน!

## ข้อกำหนดเบื้องต้น

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 และโปรเจ็กต์ Microsoft Foundry ที่มีการปรับใช้โมเดล
  การเรียกใช้โมเดลอาจมีค่าใช้จ่าย

## แบบฝึกหัด: การใช้เซิร์ฟเวอร์

ในแบบฝึกหัดนี้ คุณจะสร้าง เรียกใช้ และปรับปรุงเอเจนต์ AI ที่ใช้เครื่องมือจาก
เซิร์ฟเวอร์ MCP ภายใน Visual Studio Code โดยใช้ Microsoft Foundry Toolkit

### -0- ขั้นตอนเตรียมการ: เพิ่มการปรับใช้ Microsoft Foundry GPT-5.1

สร้างทรัพยากร Microsoft Foundry ปรับใช้ **GPT-5.1**, และเพิ่มการปรับใช้
ไปยัง **My Models**. ตรวจสอบ
[กำหนดการเลิกใช้โมเดล](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
เมื่อเลือกการปรับใช้

1. เปิด **Microsoft Foundry Toolkit** จาก **Activity Bar**.
1. ในส่วน **Catalog** เลือก **Models** เพื่อเปิด **Model Catalog**. การเลือก **Models** จะเปิด **Model Catalog** ในแท็บตัวแก้ไขใหม่
1. เชื่อมต่อโปรเจ็กต์ Microsoft Foundry แล้วเลือกการปรับใช้ **GPT-5.1** ของคุณ
1. คลิก **+ Add** เพื่อเพิ่มการปรับใช้ไปยังรายการ **My Models** ของคุณ
1. ใน **Activity Bar**, ตรวจสอบว่าการปรับใช้ปรากฏในรายการ

### -1- สร้างเอเจนต์

เครื่องมือ **Agent (Prompt) Builder** ช่วยให้คุณสร้างและปรับแต่งเอเจนต์ที่ขับเคลื่อนด้วย AI ได้ ในส่วนนี้ คุณจะสร้างเอเจนต์ใหม่และกำหนดโมเดลเพื่อขับเคลื่อนการสนทนา

1. เปิด **Microsoft Foundry Toolkit** จาก **Activity Bar**.
1. ในส่วน **Tools** เลือก **Agent (Prompt) Builder**. การเลือก **Agent (Prompt) Builder** จะเปิด **Agent (Prompt) Builder** ในแท็บตัวแก้ไขใหม่
1. คลิกปุ่ม **+ New Agent** ส่วนขยายจะเปิดตัวช่วยตั้งค่าผ่าน **Command Palette**.
1. ป้อนชื่อ **Calculator Agent** แล้วกด **Enter**.
1. ใน **Agent (Prompt) Builder**, เลือกการปรับใช้ **GPT-5.1** ของ Foundry

### -2- สร้างพรอมต์ระบบสำหรับเอเจนต์

เมื่อสร้างโครงร่างเอเจนต์แล้ว ก็ถึงเวลากำหนดบุคลิกและจุดประสงค์ ในส่วนนี้ คุณจะใช้คุณลักษณะ **Generate system prompt** เพื่ออธิบายพฤติกรรมที่ต้องการของเอเจนต์ ซึ่งในกรณีนี้คือเอเจนต์เครื่องคิดเลข แล้วให้โมเดลเขียนพรอมต์ระบบให้

1. ในส่วน **Prompts** คลิกปุ่ม **Generate system prompt** ปุ่มนี้จะเปิดตัวสร้างพรอมต์ที่ใช้ AI เพื่อสร้างพรอมต์ระบบให้เอเจนต์
1. ในหน้าต่าง **Generate a prompt** ป้อนข้อความต่อไปนี้: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. คลิกปุ่ม **Generate** การแจ้งเตือนจะปรากฏที่มุมขวาล่างเพื่อยืนยันว่ากำลังสร้างพรอมต์ระบบ เมื่อสร้างพรอมต์เสร็จแล้ว พรอมต์จะปรากฏในช่อง **System prompt** ของ **Agent (Prompt) Builder**.
1. ตรวจสอบ **System prompt** และแก้ไขหากจำเป็น

### -3- สร้างเซิร์ฟเวอร์ MCP

เมื่อกำหนดพรอมต์ระบบของเอเจนต์ที่ควบคุมพฤติกรรมและคำตอบแล้ว ก็ถึงเวลามอบความสามารถที่ใช้งานได้จริงให้เอเจนต์ ในส่วนนี้ คุณจะสร้างเซิร์ฟเวอร์ MCP เครื่องคิดเลขที่มีเครื่องมือสำหรับบวก ลบ คูณ และหาร เซิร์ฟเวอร์นี้จะช่วยให้เอเจนต์คำนวณแบบเรียลไทม์เพื่อตอบสนองต่อพรอมต์ภาษาธรรมชาติ

![ภาพหน้าจอส่วนล่างของอินเทอร์เฟซ Calculator Agent ใน Microsoft Foundry Toolkit for Visual Studio Code](../../../../translated_images/th/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit มีเทมเพลตสำหรับสร้างเซิร์ฟเวอร์ MCP เราจะ
ใช้เทมเพลต Python สำหรับเซิร์ฟเวอร์ MCP เครื่องคิดเลข

ให้เซิร์ฟเวอร์ผูกกับ loopback สำหรับแบบฝึกหัดภายในเครื่องนี้ อย่าส่งข้อมูลที่ละเอียดอ่อน
ในพรอมต์หรือแชร์ข้อมูลรับรอง ผู้ให้บริการโมเดลจะได้รับพรอมต์

*หมายเหตุ*: ปัจจุบัน Toolkit รองรับเทมเพลต MCP สำหรับ Python และ TypeScript

1. ในส่วน **Tools** ของ **Agent (Prompt) Builder**, คลิกปุ่ม **+ MCP Server** ส่วนขยายจะเปิดตัวช่วยตั้งค่าผ่าน **Command Palette**.
1. เลือก **+ Add Server**.
1. เลือก **Create a New MCP Server**.
1. เลือก **python-weather** เป็นเทมเพลต
1. เลือก **Default folder** เพื่อบันทึกเทมเพลตเซิร์ฟเวอร์ MCP
1. ป้อนชื่อเซิร์ฟเวอร์ต่อไปนี้: **Calculator**
1. หน้าต่าง Visual Studio Code ใหม่จะเปิดขึ้น เลือก **Yes, I trust the authors**.
1. ใช้เทอร์มินัล (**Terminal** > **New Terminal**)สร้างสภาพแวดล้อมเสมือน: `python -m venv .venv`
1. ใช้เทอร์มินัลเปิดใช้งานสภาพแวดล้อมเสมือน:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. เปิด **pyproject.toml** และตรวจสอบให้แน่ใจว่าตรึง `mcp` dependency ไว้ที่ Python SDK เวอร์ชัน 2.x ที่ใช้ในบทเรียนนี้: `"mcp[cli]>=2.3.0,<3"`.
1. ใช้เทอร์มินัลติดตั้ง dependencies: `pip install -e .[dev]`
1. ในมุมมอง **Explorer** ของ **Activity Bar**, ขยายไดเรกทอรี **src** แล้วเลือก **server.py** เพื่อเปิดไฟล์ในตัวแก้ไข
1. แทนที่โค้ดในไฟล์ **server.py** ด้วยโค้ดต่อไปนี้ แล้วบันทึก:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. เปิด **src/\_\_init\_\_.py**. ใน mcp 2.x ค่า `host` และ `port` จะถูกส่งไปยัง `server.run()` แทนที่จะกำหนดไว้ใน `server.settings`หากเทมเพลตมี `server.settings.port = port` และ `server.settings.host = "127.0.0.1"`ให้ลบสองบรรทัดนั้น แล้วเปลี่ยนการเรียกใช้ `server.run(...)` ในสาขาเดียวกัน เพื่อให้เซิร์ฟเวอร์ใช้การส่งข้อมูลผ่าน Streamable HTTP (ปลายทาง `/mcp`) แทนการส่งข้อมูลผ่าน SSE ที่เลิกใช้แล้ว:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. เปิด **.aitk/mcp.json**. หากรายการเซิร์ฟเวอร์ใช้ `"type": "sse"` โดยมี URL ที่ลงท้ายด้วย `/sse`ให้เปลี่ยนเพื่อให้ Agent Builder เชื่อมต่อกับปลายทาง Streamable HTTP (คงชื่อเซิร์ฟเวอร์และพอร์ตที่เทมเพลตสร้างไว้):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- เรียกใช้เอเจนต์กับเซิร์ฟเวอร์ MCP เครื่องคิดเลข

ตอนนี้เอเจนต์ของคุณมีเครื่องมือแล้ว ก็ถึงเวลาลองใช้! ในส่วนนี้ คุณจะส่งพรอมต์ให้เอเจนต์เพื่อทดสอบและตรวจสอบว่าเอเจนต์ใช้เครื่องมือที่เหมาะสมจากเซิร์ฟเวอร์ MCP เครื่องคิดเลขหรือไม่

![ภาพหน้าจอ Calculator Agent เรียกใช้เครื่องมือ MCP เครื่องคิดเลขใน Microsoft Foundry Toolkit](../../../../translated_images/th/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

คุณจะเรียกใช้เซิร์ฟเวอร์ MCP เครื่องคิดเลขบนเครื่องของคุณ โดย **Agent
Builder** จะโฮสต์ไคลเอ็นต์ MCP ที่เชื่อมต่อกับเซิร์ฟเวอร์

1. กด `F5` เพื่อเริ่มดีบักเซิร์ฟเวอร์ MCP โดย **Agent (Prompt) Builder** จะเปิดในแท็บตัวแก้ไขใหม่ สถานะของเซิร์ฟเวอร์จะแสดงในเทอร์มินัล
1. ในช่อง **User prompt** ของ **Agent (Prompt) Builder**, ป้อนพรอมต์ต่อไปนี้: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. คลิกปุ่ม **Run** เพื่อสร้างคำตอบของเอเจนต์
1. ตรวจสอบผลลัพธ์ของเอเจนต์ ผลการคำนวณที่ถูกต้องคือ **$55**.
1. ตรวจสอบรายละเอียดการเรียกใช้เครื่องมือ โมเดลอาจเลือกเครื่องมืออื่นหรือตอบ
   โดยไม่ใช้เครื่องมือ ขั้นตอนการทำงานที่ใช้เครื่องมืออาจเป็นดังนี้:
    - เอเจนต์เลือกเครื่องมือ **multiply** และ **subtract** ตามลำดับ
    - ค่า `a` และ `b` ที่เกี่ยวข้องจะถูกกำหนดให้กับเครื่องมือ **multiply** ค่า
    - และ `a` ที่เกี่ยวข้องจะถูกกำหนดให้กับเครื่องมือ `b` subtract **การตอบกลับจากเครื่องมือแต่ละรายการจะแสดงใน** ที่เกี่ยวข้อง
    - คำตอบจากเครื่องมือแต่ละรายการจะแสดงใน **Tool Response**.
    - ผลลัพธ์สุดท้ายจากโมเดลจะแสดงใน **Model Response**.
1. ส่งพรอมต์เพิ่มเติมเพื่อทดสอบเอเจนต์ต่อ คุณสามารถแก้ไขพรอมต์ที่มีอยู่ในช่อง **User prompt** โดยคลิกในช่องแล้วแทนที่พรอมต์เดิม
1. เมื่อทดสอบเอเจนต์เสร็จแล้ว คุณสามารถหยุดเซิร์ฟเวอร์ผ่าน **เทอร์มินัล** โดยป้อน **CTRL/CMD+C** เพื่อออก

## การแก้ไขปัญหา

หากติดตั้ง dependency ไม่สำเร็จ ให้ตรวจสอบเวอร์ชัน Python และผลลัพธ์
ของเทอร์มินัล จากนั้นลองอีกครั้งหลังเปิดใช้งานสภาพแวดล้อมเสมือน หากเอเจนต์
เชื่อมต่อไม่ได้ ให้ตรวจสอบพอร์ตที่สร้างขึ้นและผลลัพธ์ในเทอร์มินัลของเซิร์ฟเวอร์

## งานที่มอบหมาย

ลองเพิ่มรายการเครื่องมืออีกหนึ่งรายการลงในไฟล์ **server.py** ของคุณ (เช่น คืนค่ารากที่สองของตัวเลข)ส่งพรอมต์เพิ่มเติมที่กำหนดให้เอเจนต์ใช้เครื่องมือใหม่ของคุณ (หรือเครื่องมือเดิม)อย่าลืมเริ่มเซิร์ฟเวอร์ใหม่เพื่อโหลดเครื่องมือที่เพิ่มเข้ามา

## วิธีแก้ไข

[วิธีแก้ไข](./solution/README.md)

## ประเด็นสำคัญ

ประเด็นสำคัญจากบทนี้มีดังนี้:

- Microsoft Foundry Toolkit สามารถใช้เซิร์ฟเวอร์ MCP และเครื่องมือต่างๆ ได้
- คุณสามารถเพิ่มเครื่องมือใหม่ลงในเซิร์ฟเวอร์ MCP เพื่อขยายขีดความสามารถของเอเจนต์ให้รองรับข้อกำหนดที่เปลี่ยนแปลงได้
- Microsoft Foundry Toolkit มีเทมเพลตเซิร์ฟเวอร์ MCP สำหรับสร้างเครื่องมือแบบกำหนดเอง

## ทดสอบความเข้าใจ

หลังเพิ่มเครื่องมือไปยังเซิร์ฟเวอร์ที่กำลังทำงานอยู่แล้ว คุณควรทำอย่างไร รีสตาร์ต
เซิร์ฟเวอร์ จากนั้นตรวจสอบว่าโฮสต์ค้นพบและเรียกใช้เครื่องมือใหม่

## แหล่งข้อมูลเพิ่มเติม

- [เอกสารประกอบ Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## ขั้นตอนถัดไป

กลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path) เพื่อเรียนต่อ
บทเรียนหลักและขั้นตอนด้านความปลอดภัย.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
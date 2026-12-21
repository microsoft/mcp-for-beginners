# ตัวอย่าง Python: เอเจนต์ที่โฮสต์ด้วย Foundry Toolbox

**ไม่บังคับ – ต้องใช้บริการคลาวด์.** ตัวอย่างนี้เป็นส่วนหนึ่งของ
[บทเรียน 5.18](../README.md)ซึ่งอยู่นอกหลักสูตรเริ่มต้นฟรี

> [!WARNING]
> **ต้องใช้ Azure (และทรัพยากรแบบชำระเงิน).** คุณต้องมีการสมัครใช้งาน Azure,
> โปรเจกต์ Microsoft Foundry ที่มี toolbox และโมเดลที่ปรับใช้แล้ว ทรัพยากรเหล่านี้
> อาจมีค่าใช้จ่ายตราบเท่าที่ยังมีอยู่ โปรดทำตามขั้นตอน
> [ล้างข้อมูล](#clean-up) เมื่อทำเสร็จ

<!-- Separate callouts. -->

> บทเรียนนี้ใช้ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ข้อควรระวังเกี่ยวกับปลายทางที่โฮสต์:** เป้าหมายดังกล่าวใช้กับโค้ดในเครื่อง
และเครื่องมือของหลักสูตรนี้ ไม่ใช่ปลายทาง Foundry Toolbox ที่โฮสต์อยู่ ตัวอย่างนี้ไม่ได้
ยืนยันว่าปลายทางนั้นใช้ MCP รุ่นใด โปรดอ่านข้อควรระวังใน
[บทเรียน 5.18](../README.md) ก่อนที่จะเชื่อถือ `2026-07-28` พฤติกรรมใด ๆ และ
ติดตามความคืบหน้าใน [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## เนื้อหาในหน้านี้

| ไฟล์ | วัตถุประสงค์ |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | เอเจนต์ที่โฮสต์บน `http://localhost:8088`. รับเครื่องมือจาก toolbox ที่มี `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | ส่งคำถามไปยังเอเจนต์ และถามคุณก่อนเรียกใช้เครื่องมือใด ๆ ที่ต้องได้รับการอนุมัติ |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | การตรวจสอบการอนุมัติ: ใช้เฉพาะไลบรารีมาตรฐาน จึงทดสอบได้ง่าย |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | การทดสอบการตรวจสอบการอนุมัติแบบออฟไลน์ ไม่ต้องใช้ Azure |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | เทมเพลตสำหรับการตั้งค่าของคุณ คัดลอกไปยัง `.env`; อย่าคอมมิต `.env`. |

## ข้อกำหนดเบื้องต้น

- Python 3.13 ขึ้นไป
- การสมัครใช้งาน Azure, โปรเจกต์ Foundry, โมเดลแชตที่ปรับใช้แล้ว และ
  toolbox สำหรับการสาธิตการอนุมัติ ให้ตั้งค่าเครื่องมือหนึ่งรายการใน toolbox เป็น
  `require_approval=always`. ดู
  [รับปลายทางของ toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- ลงชื่อเข้าใช้ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  ด้วยบัญชีที่ลงชื่อเข้าใช้ `az login`และมีสิทธิ์เข้าถึงโปรเจกต์

## ตั้งค่า

เรียกใช้คำสั่งเหล่านี้จาก `python` โฟลเดอร์นี้:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

แก้ไข `.env` และกำหนดค่า:

- `FOUNDRY_PROJECT_ENDPOINT`: ปลายทางโปรเจกต์ของคุณ,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME`: ชื่อการปรับใช้โมเดลของคุณ
- `TOOLBOX_NAME`: ชื่อ toolbox ของคุณ เอเจนต์จะใช้ค่าเริ่มต้นของ toolbox
  เวอร์ชัน
- ไม่บังคับ `TOOLBOX_ENDPOINT`: กำหนดให้เป็นปลายทางที่ระบุเวอร์ชัน
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) เพื่อล็อกไว้ที่เวอร์ชันหนึ่ง
  เวอร์ชัน ซึ่งจะมีลำดับความสำคัญเหนือกว่า `TOOLBOX_NAME`.

## เรียกใช้การทดสอบแบบออฟไลน์

การทดสอบเหล่านี้ตรวจสอบกฎการอนุมัติโดยไม่ใช้ Azure:

```bash
python -m pytest -q
```

## เรียกใช้เอเจนต์และโปรแกรมเรียกใช้

1. เริ่มเอเจนต์ที่โฮสต์ในเทอร์มินัลหนึ่ง:

   ```bash
   python main.py
   ```

2. ในเทอร์มินัลที่สอง (โดยเปิดใช้งาน virtual environment เดียวกัน)ให้ถาม
   คำถามที่ต้องใช้เครื่องมืออนุมัติของคุณ:

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. เมื่อเอเจนต์ต้องการใช้เครื่องมือที่ต้องได้รับการอนุมัติ โปรแกรมเรียกใช้จะแสดงชื่อเครื่องมือ
   และอาร์กิวเมนต์ แล้วถาม `Approve this MCP tool call? (y/N):`อนุมัติ `n`
   (หรือกด Enter) และยืนยันว่าเครื่องมือไม่ทำงาน จากนั้นเรียกโปรแกรมเรียกใช้อีกครั้ง
   แล้วพิมพ์ `y` เพื่ออนุญาตให้เครื่องมือทำงาน

หากคุณส่งอินพุตผ่าน pipe ให้โปรแกรมเรียกใช้ หรือเรียกใช้โดยไม่มีเทอร์มินัล โปรแกรมจะปฏิเสธคำขออนุมัติทุกคำขอ
โดยไม่ถาม โปรแกรมเรียกใช้จะไม่ส่ง `"store": false`,
เนื่องจากโฮสต์ต้องใช้สถานะที่บันทึกไว้เพื่อจับคู่คำตอบของคุณกับคำขอ ดู
[การอนุมัติเป็นหน้าที่ของโค้ดคุณ](../README.md#approval-is-your-codes-job).

## ล้างข้อมูล

1. หยุดเอเจนต์ด้วย Ctrl+C ลบ `.env`และ
   ปิดใช้งานและลบ `.venv` หากไม่ต้องการใช้แล้ว
2. ลบ toolbox และทรัพยากรอื่น ๆ ที่คุณสร้างขึ้น ทำตามขั้นตอน
   [ล้างข้อมูลเมื่อทำเสร็จ](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
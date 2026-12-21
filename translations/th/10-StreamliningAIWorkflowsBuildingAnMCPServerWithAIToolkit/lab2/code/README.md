# ตัวอย่างเอเจนต์เบราว์เซอร์

ใช้ CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, และ debugpy ซึ่งเป็นตัวเลือกเสริม **1.8.22**.
บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
เซิร์ฟเวอร์เรียกใช้ Playwright โดยตรง แทนที่จะเริ่ม
เซิร์ฟเวอร์ MCP ภายนอกที่ไม่ได้ตรึงเวอร์ชัน

นี่คือชุดตัวอย่างที่รันได้ซึ่งใช้ประกอบ [Lab 2](../README.md)โดยจะเริ่ม
เซิร์ฟเวอร์ MCP สำหรับหน้าเว็บที่รวมมาให้ และไคลเอนต์ที่เรียกใช้เครื่องมือแบบอ่านอย่างเดียวเพียงรายการเดียว
ติดตั้ง Python 3.13.17 ก่อนเรียกใช้คำสั่งด้านล่าง

## ติดตั้งและเรียกใช้

เปิด PowerShell ในไดเรกทอรีนี้แล้วเรียกใช้:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

ค่าเริ่มต้นที่ไม่ต้องใช้ข้อมูลรับรองจะใช้ stdio โดยจะค้นหาเซิร์ฟเวอร์อย่างชัดเจน
พิมพ์ข้อมูลโปรโตคอล `2026-07-28`และส่งคืนสรุปหน้าเว็บที่มีชื่อเรื่อง
`MCP browser lesson` และหัวข้อสามรายการ Chromium จะนำทางไปยัง
`https://lesson.invalid/`แต่ Playwright จะจัดการคำขอนั้นโดยดึงข้อมูลจาก
`lesson.html`; ส่วนคำขอเครือข่ายอื่นทั้งหมดจะถูกยกเลิก

สำหรับ uv ให้กำหนด `UV_PROJECT_ENVIRONMENT` เป็นพาธเฉพาะแบบสั้น
`$env:TEMP\mcp10-browser-uv` ก่อนซิงก์แพ็กเกจ จากนั้นเรียกใช้คำสั่งเหล่านี้:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

ดู
[บันทึกการตั้งค่าและหมายเหตุเกี่ยวกับแพลตฟอร์มของโมดูล](../../README.md#install-and-test-the-complete-module).

## ใช้ Streamable HTTP

ในเทอร์มินัลหนึ่ง ให้กลับไปยังไดเรกทอรีตัวอย่างนี้ แล้วกำหนด `$python` เป็น
ตัวแปลภาษาสำหรับสภาพแวดล้อมที่คุณสร้างขึ้น สำหรับ pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

สำหรับ uv ให้กำหนดสภาพแวดล้อมของโปรเจกต์เป็นพาธเดียวกับที่ใช้สำหรับ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

เริ่มเซิร์ฟเวอร์:

```powershell
& $python .\browser_server.py http
```

ในเทอร์มินัลที่สอง ให้กลับไปยังไดเรกทอรีตัวอย่างนี้ แล้วกำหนด `$python` เป็น
ตัวแปลภาษาสำหรับสภาพแวดล้อมที่คุณสร้างขึ้น สำหรับ pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

สำหรับ uv ให้กำหนดสภาพแวดล้อมของโปรเจกต์เป็นพาธเดียวกับที่ใช้สำหรับ `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

จากนั้นเริ่มไคลเอนต์โดยใช้สภาพแวดล้อมใดสภาพแวดล้อมหนึ่ง:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` จะเปลี่ยนทั้งตัวรับการเชื่อมต่อและรายการอนุญาต Host/กับ Origin พร้อมกัน ให้อัปเดต
URL ของไคลเอนต์ด้วย เซิร์ฟเวอร์จะผูกกับ loopback เท่านั้น อย่าเปิดเผยเซิร์ฟเวอร์เพื่อการสอนที่ไม่มีการยืนยันตัวตนนี้ต่อสาธารณะ
เมื่อเสร็จแล้ว ให้หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## การอนุมานด้วย Microsoft Foundry (ไม่บังคับ)

ใช้ deployment ที่รองรับเครื่องมือที่มีอยู่แล้ว Endpoint ต้องเป็น URL ฐาน HTTPS ของ
ทรัพยากร ไม่ใช่ URL ของโปรเจกต์หรือ URL ที่ลงท้ายด้วย `/openai/v1/`.
กำหนดข้อมูลรับรองในเทอร์มินัลหรือตัวจัดการข้อมูลลับที่ได้รับอนุมัติเท่านั้น ห้ามใส่ไว้ในซอร์ส
โค้ด ตัวอย่างเช่น:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

การตั้งค่านี้จะเปิดใช้การอนุมานแบบมีค่าใช้จ่าย ไคลเอนต์จะเรียกใช้
[v1 chat-completions API](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
โดยใช้ชื่อ deployment ของคุณ การเรียกแบบอะซิงโครนัส ปิดการลองอนุมานซ้ำโดยอัตโนมัติ
และจำกัดจำนวนรอบการใช้เครื่องมือ โดยจะไม่ใช้ MCP Sampling หรือ endpoint ของ GitHub Models ที่เลิกใช้แล้ว
ให้รายงานข้อผิดพลาดจากผู้ให้บริการ แทนการใช้โมเดลที่กำหนดตายตัวเมื่อไม่มีข้อมูลรับรอง
หรือ deployment ที่ไม่พร้อมใช้งาน

## ตรวจสอบ แก้ไขข้อบกพร่อง และทดสอบ

ใช้ [คำแนะนำ Inspector ที่ใช้ร่วมกัน](../../inspector/README.md) กับ
`browser_server.py stdio` หรือ endpoint แบบ HTTP เรียกใช้ `inspect_lesson_page`
ด้วย `{}`หากไม่มี Chromium เครื่องมือจะแจ้งข้อผิดพลาด ให้เรียกใช้คำสั่งติดตั้งเบราว์เซอร์
แทนการคิดเอาเองว่าเบราว์เซอร์ในระบบจะใช้งานร่วมกันได้

หากต้องการตั้งจุดพักสำหรับ Python ให้เลือกสภาพแวดล้อมเสมือนนี้ใน VS Code แล้ว
เรียกใช้สคริปต์ผ่าน Python Debugger หรือเรียกใช้:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

เชื่อมต่อดีบักเกอร์กับพอร์ต 5678 แล้วเชื่อมต่อไคลเอนต์แยกต่างหาก
ไม่มีโปรไฟล์ดีบัก Toolkit ที่กำหนดค่าไว้ล่วงหน้า

สำหรับการทดสอบทั้งหมด ให้สร้าง [สภาพแวดล้อมตรวจสอบความถูกต้องที่รากของโมดูล](../../README.md#install-and-test-the-complete-module),
จากนั้นเรียกใช้จากไดเรกทอรีของโมดูล:

```powershell
& $python -m pytest -q tests
```

การทดสอบนี้ครอบคลุมการทำงานจริงของเบราว์เซอร์ การค้นหาผ่าน stdio สมัยใหม่/ข้อมูลเมตา HTTP และ wire
ข้อความเครื่องมือของผู้ให้บริการที่มีชนิดข้อมูล และการเรียกของผู้ให้บริการที่ไม่ถูกต้อง การทดสอบ
การอนุมาน Foundry แบบสดและโฮสต์แบบภาพต้องตรวจสอบแยกต่างหากโดยโต้ตอบกับระบบ

## การแก้ไขปัญหา

- หากเครื่องมือเบราว์เซอร์แจ้งว่าไม่มี Chromium ให้เรียกใช้
  `& $python -m playwright install chromium` ในสภาพแวดล้อมเดียวกัน
- หากเชื่อมต่อ HTTP ไม่ได้ ให้เริ่มเซิร์ฟเวอร์ก่อน ตรวจสอบ URL และพอร์ต
  และหยุดเซิร์ฟเวอร์อื่นที่ใช้พอร์ตนั้นอยู่
- หาก `server/discover` หมดเวลา ให้ตรวจสอบเวอร์ชัน Python และสภาพแวดล้อมที่เลือก
  รวมถึงตรวจดูข้อผิดพลาดจากเซิร์ฟเวอร์ การหมดเวลาหมายถึงการค้นหายังไม่
  เสร็จสมบูรณ์ อย่าถือว่าเป็นการเรียกใช้ที่สำเร็จ หรือเปลี่ยนไปใช้โปรโตคอลเก่า
  อย่างเงียบ ๆ หาก stdio ยังใช้งานไม่ได้ ให้ลองทำตามขั้นตอน
  [Streamable HTTP ในเครื่อง](#use-streamable-http) แทน
- หาก `--model` แจ้งว่าขาดตัวแปรสภาพแวดล้อม ให้กำหนดค่าทั้งสาม
  `AZURE_OPENAI_...` ค่าที่อธิบายไว้ข้างต้น ตรวจสอบสิทธิ์การเข้าถึง deployment และ
  รายละเอียดข้อผิดพลาดจากผู้ให้บริการ แทนการใส่ข้อมูลรับรองไว้ในไฟล์ซอร์ส

กลับไปที่ [Lab 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
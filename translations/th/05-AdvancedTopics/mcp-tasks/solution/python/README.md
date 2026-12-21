# งานใน Python

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เลือกใช้ `io.modelcontextprotocol/tasks` ส่วนขยาย บันทึกแฮนเดิลของงาน
เริ่มการทำงานใหม่ แล้วตรวจสอบแฮนเดิลเดิมจนได้ผลลัพธ์ อ่าน
[ภาพรวมบทเรียน](../../README.md) ก่อน

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Python 3.13.17 ในไดเรกทอรีนี้:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS/บน Linux ให้เปิดใช้งานด้วย `source .venv/bin/activate` แทน
มีการกำหนดเวอร์ชันไว้เพียงรายการเดียวคือ MCP SDK 2.3.0 โดย SQLite มาพร้อมกับ Python

## ไฟล์

| ไฟล์ | หน้าที่ |
| --- | --- |
| `server.py` | เซิร์ฟเวอร์รายงาน `TasksExtension` ให้บริการสัญญา Tasks wire และจัดเก็บงานใน SQLite |
| `client.py` | โมเดล Tasks `TaskClient`, `TasksClientExtension`, และเดโม stdio ที่เริ่มการทำงานใหม่ระหว่างทำงาน |
| `wire_trace.py` | เรียกใช้เซิร์ฟเวอร์ผ่าน Streamable HTTP ในหน่วยความจำ พร้อมผู้เรียกเดโมสองราย และบันทึก wire |
| `fixtures/wire-trace-2026-07-28.json` | บันทึก wire ที่คอมมิตไว้ |
| `test_tasks.py` | การทดสอบ 21 รายการ รายการละหนึ่งพฤติกรรมใน [บทเรียน](../../README.md#verify-the-behavior). |

## เรียกใช้

```powershell
python -W error client.py
```

ไคลเอ็นต์เริ่มทำงาน `server.py` สามครั้งผ่าน stdio แต่ละโปรเซสของเซิร์ฟเวอร์
ใช้ไฟล์ SQLite ร่วมกัน ดังนั้นโปรเซสที่สามจึงทำงานต่อจากงานที่โปรเซสที่สอง
สร้างไว้ได้ ไคลเอ็นต์จะแสดงรายงาน JSON เปรียบเทียบกับ
[เอาต์พุตที่คาดไว้](../../README.md#run-the-lab).

ไคลเอ็นต์จะลบไดเรกทอรีสถานะของตน (`.task-state`) เมื่อออกจากโปรแกรม หากต้องการเก็บ
`tasks.db` และ `handle.json` ไว้ตรวจสอบ ให้เรียกใช้
`python -W error client.py --keep-state`.

## ตรวจสอบบันทึก wire

```powershell
python -W error wire_trace.py --check
```

คาดว่าจะมีบรรทัดที่ขึ้นต้นด้วย `Checked 8 exchanges` และลงท้ายด้วย
`every request sent 2026-07-28.` การตรวจสอบยังยืนยันด้วยว่าทุก
`tasks/*` คำขอส่ง ID งานมาใน `Mcp-Name` ส่วนหัว

ไฟล์ fixture บันทึกชื่อและเวอร์ชันไคลเอ็นต์ของ SDK เอง หลังจากอัปเกรด
SDK แล้ว ให้สร้างไฟล์นี้ใหม่ด้วย `python -W error wire_trace.py` แล้วตรวจสอบ
diff ก่อนคอมมิต

## ตรวจสอบ

```powershell
python -W error -m unittest -v test_tasks
```

คาดว่าจะผ่านการทดสอบ 21 รายการ การทดสอบส่วนใหญ่ทำงานกับเซิร์ฟเวอร์ Streamable HTTP ในหน่วยความจำ
โดยใช้นาฬิกาจำลอง จึงไม่มีการหน่วงเวลาและไม่มีการเปิดพอร์ตรับการเชื่อมต่อ ส่วนการทดสอบ
การเริ่มระบบใหม่จะปิดเซิร์ฟเวอร์และไคลเอ็นต์หนึ่งชุด แล้วเปิดเซิร์ฟเวอร์และไคลเอ็นต์ชุดใหม่
โดยใช้ไฟล์ SQLite เดิม การทดสอบไคลเอ็นต์ที่มีการบันทึกเอกสารจะเรียกใช้ `client.py` เป็น
โปรเซสย่อย

คุณยังสามารถเรียกใช้การทดสอบชุดเดียวกันด้วย pytest ได้ด้วย:

```powershell
python -m pytest -q -p no:cacheprovider
```

คาดว่า `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
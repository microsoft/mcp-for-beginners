# อินพุตแบบหลายรอบไปกลับใน Python

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP ฉบับ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้การส่งกลับ `input_required`, ปกป้องสถานะ ขอให้ผู้ใช้ตัดสินใจ และ
ลองใหม่โดยส่งสถานะเดิมกลับมาอย่างตรงทุกประการ อ่าน
[ข้อมูลระบุอัตลักษณ์และขอบเขตการเล่นซ้ำของบทเรียน](../../README.md#protect-continuation-state).

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Python 3.13.17 ในไดเรกทอรีนี้:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS/Linux ให้เปิดใช้งานด้วย `source .venv/bin/activate` แทน
กำหนดเวอร์ชัน MCP SDK เป็น 2.3.0, Uvicorn เป็น 0.54.0 และ httpx2 เป็น 2.17.0
เวอร์ชันขั้นต่ำที่ SDK รองรับคือ 2.0.0; ตัวอย่างนี้ใช้เป้าหมายเวอร์ชันที่ใหม่กว่าของที่เก็บซอร์ส

## เรียกใช้

```powershell
python -W error client.py
```

คาดว่าจะเห็น `input_required: original request has ended`. พิมพ์ `brief` เมื่อ
ได้รับข้อความแจ้ง จากนั้นคาดว่าจะเห็น `complete: brief note about MCP`ทำซ้ำโดยใช้ `decline`
หรือ `cancel`; คาดว่าจะไม่มีบันทึก Client จะไม่ให้ความยินยอมโดยอัตโนมัติ

สำหรับ HTTP ให้เปิดเซิร์ฟเวอร์นี้ค้างไว้:

```powershell
python -W error server.py --http
```

เปิดเทอร์มินัลอีกหน้าต่างโดยใช้สภาพแวดล้อมเดียวกัน:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

การโต้ตอบเหมือนเดิม หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## เรียกใช้แล็บโหมด URL

`url_server.py` แสดง `demo_forecast`, ซึ่งรวบรวมคีย์ API ที่สมมติขึ้นบน
หน้าเว็บ loopback ของตัวเอง `url_client.py` แสดง URL ที่แน่นอนและถามก่อนที่จะ
เปิดเบราว์เซอร์ จะไม่ดึง URL เอง และจะลองเรียกใช้คำขอเดิมอีกครั้ง
เพื่อรับผลลัพธ์ อ่าน
[คำแนะนำการทำแบบฝึกหัดของบทเรียน](../../README.md#ask-in-the-browser-without-exposing-credentials)
ก่อน

```powershell
python -W error url_client.py
```

พิมพ์ `open`, ลงชื่อเข้าใช้หน้าเว็บในชื่อ `local-process`, ป้อนคีย์ เช่น
`demo-key-12345`, แล้วกด Enter ในเทอร์มินัล คาดว่าจะเห็น
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
พิมพ์ `decline` แทนเพื่อดู
`error: decline: the demo service isn't connected, so no forecast was fetched`.
เพิ่ม `--no-browser` เพื่อพิมพ์ URL แทนการเปิดเบราว์เซอร์

สำหรับ HTTP ให้เปิด `python -W error url_server.py --http` ค้างไว้ แล้วเรียกใช้:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

ลงชื่อเข้าใช้หน้าเว็บในชื่อ `local-alice`, ซึ่งเป็นข้อมูลระบุอัตลักษณ์ที่ไคลเอ็นต์นี้ส่งไป

ไคลเอ็นต์ทั้งสองจะปฏิเสธ `resultType` ที่ไม่รู้จัก แทนการถือว่าเป็น
รายการที่เสร็จสมบูรณ์ ดู
[ตรวจสอบ resultType ก่อนดำเนินการ](../../README.md#check-resulttype-before-you-act).

## ตรวจสอบ

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

คาดว่าจะผ่านการทดสอบโปรโตคอลห้ารายการ, `Ran 27 tests` โดยมี `OK` สำหรับโหมด URL
และ `resultType` การทดสอบ รวมถึง `preview_note` เครื่องมือ
การทดสอบจะเริ่มและหยุดเซิร์ฟเวอร์ของตัวเอง และรอให้เซิร์ฟเวอร์ HTTP แต่ละตัวตอบกลับก่อนเริ่มทำงาน
Inspector ตรวจสอบการค้นพบ ส่วนการทดสอบไคลเอ็นต์ SDK จะทดสอบการไปกลับทั้งหมด
ดู [ซอร์ส API และหลักฐาน](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
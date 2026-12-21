# คอร์หลักแบบไร้สถานะด้วย .NET

บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้การค้นพบจริง ข้อมูลเมตาต่อคำขอ แฮนเดิลที่ระบุชัดเจน และการอนุญาตข้ามเรพลิกา
การอนุญาต [บทเรียนและคำเตือนเกี่ยวกับข้อมูลระบุตัวตนที่ใช้ได้เฉพาะภายในเครื่อง](../../README.md)
ก่อนเรียกใช้โหมด HTTP

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ .NET SDK 10.0.404 และ Python 3.13.17 สำหรับตัวรันทดสอบที่ใช้ไลบรารีมาตรฐาน
ในไดเรกทอรีนี้:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` และ `ModelContextProtocol.AspNetCore` ถูกตรึงไว้ที่
2.4.1 โดยกำหนดเป้าหมายเป็น `net10.0`. เวอร์ชันขั้นต่ำของ SDK ที่รองรับคือ 2.0.0; ตัวอย่างนี้ใช้
เป้าหมายที่ใหม่กว่าของ repository การคอมไพล์ถือว่าคำเตือนเป็นข้อผิดพลาด

## เรียกใช้

```powershell
dotnet run --no-build -- --client
```

คาดว่าจะได้ `Discovered 2026-07-28`ทั้งชื่อเครื่องมือทั้งสอง และผลลัพธ์ที่มี `guide`.
ไคลเอนต์ตรึงรุ่นไว้และดำเนินการค้นพบจริงโดยไม่มีการย้อนกลับไปใช้วิธีเดิม

สำหรับ HTTP ให้เซิร์ฟเวอร์นี้ทำงานต่อไป:

```powershell
dotnet run --no-build -- --http
```

ในเทอร์มินัลอีกหน้าต่างหนึ่ง:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

คาดว่าจะได้ผลลัพธ์ JSON ที่มี `guide`. การทดสอบยืนยันว่าการสร้างและ
การดำเนินการต่อใช้เรพลิกาคนละตัว หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## ตรวจสอบ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

คาดว่าจะผ่านการทดสอบห้ารายการและมีเครื่องมือสองรายการแสดงอยู่ การทดสอบจะเริ่มและหยุดเซิร์ฟเวอร์ของ
ตนเอง ที่มา API และข้อจำกัดของหลักฐานอยู่ใน [บทเรียน](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
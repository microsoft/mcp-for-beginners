# อินพุตแบบไป-กลับหลายรอบด้วย .NET

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้ `InputRequiredException`, สถานะที่ได้รับการปกป้องและจำกัดเวลา และ SDK
ตัวจัดการ elicitation ที่ขอให้ผู้ใช้ตัดสินใจจริง อ่าน
[ขอบเขตของข้อมูลประจำตัวและการเล่นซ้ำ](../../README.md#protect-continuation-state).

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ .NET SDK 10.0.404 และ Python 3.13.17 สำหรับตัวรันทดสอบไลบรารีมาตรฐาน
ในไดเรกทอรีนี้:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` และ `ModelContextProtocol.AspNetCore` ถูกตรึงไว้ที่
2.4.1 โดยกำหนดเป้าหมายเป็น `net10.0`. เวอร์ชันขั้นต่ำที่ SDK รองรับคือ 2.0.0; ตัวอย่างนี้ใช้เป้าหมายที่ใหม่กว่าของ repository การคอมไพล์จะถือว่าคำเตือนเป็นข้อผิดพลาด
เป้าหมายที่ใหม่กว่าของ repository การคอมไพล์จะถือว่าคำเตือนเป็นข้อผิดพลาด

## เรียกใช้

```powershell
dotnet run --no-build -- --client
```

คาดว่าจะได้ `input_required: original request has ended`. พิมพ์ `brief` เมื่อ
ได้รับข้อความแจ้ง จากนั้นคาดว่าจะได้ `complete: brief note about MCP`ลองซ้ำโดยใช้ `decline`
หรือ `cancel`; ไม่ควรมีข้อความแจ้ง SDK จะส่งสถานะกลับและลองใหม่ก็ต่อเมื่อ
ตัวจัดการส่งคืนการตัดสินใจของผู้ใช้

สำหรับ HTTP ให้เซิร์ฟเวอร์ทำงานต่อไป:

```powershell
dotnet run --no-build -- --http
```

ในเทอร์มินัลอีกหน้าต่างหนึ่ง:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

การโต้ตอบเหมือนเดิม หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## ตรวจสอบ

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

คาดว่าจะมีการทดสอบผ่านห้ารายการและเครื่องมือ `preview_note` การทดสอบจะเริ่มและหยุดเซิร์ฟเวอร์ของตนเอง
Inspector ตรวจสอบการค้นพบ ส่วนการทดสอบไคลเอ็นต์ SDK จะทดสอบการไป-กลับทั้งหมด ดู
ดู [แหล่งที่มาของ API และหลักฐาน](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
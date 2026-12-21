# อินพุตหลายรอบไป-กลับใน TypeScript

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้ตัวช่วย elicitation แบบมีชนิด state ที่ลงนาม อินพุตจากผู้ใช้ที่ชัดเจน และการลองใหม่
ด้วย ID ใหม่ อ่าน [ขอบเขตของ identity และการเล่นซ้ำ](../../README.md#protect-continuation-state).

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Node.js 26.14.0 และ Python 3.13.17 สำหรับตัวรันทดสอบไลบรารีมาตรฐาน
ในไดเรกทอรีนี้:

```powershell
npm ci
npm run build
```

ไคลเอ็นต์แบบโมดูลาร์/เซิร์ฟเวอร์/แพ็กเกจ core ถูกตรึงไว้ที่เวอร์ชัน 2.4.0 ส่วน Node adapter ถูกตรึงไว้ที่
เวอร์ชัน 2.1.2, Zod เวอร์ชัน 4.6.7 และ TypeScript เวอร์ชัน 6.0.3 ระดับขั้นต่ำที่ SDK แบบโมดูลาร์รองรับ
คือ 2.0.0; ตัวอย่างนี้ใช้เป้าหมายที่ใหม่กว่าของ repository

ค่า `cross-spawn` override ตรึงไว้ที่ commit ของรุ่น upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`ตามแนวทางของ repository
สำหรับ dependency ที่แก้ไขแพตช์แล้วซึ่งใช้สร้างโปรเซสบน Windows npm จะตรวจสอบความถูกต้องของไฟล์ archive ใน lockfile โดยไม่จำเป็นต้องข้ามการตรวจสอบ TLS
เลย

## เรียกใช้

```powershell
npm run client
```

คาดว่าจะได้ผลลัพธ์ `input_required: original request has ended`พิมพ์ `brief` เมื่อ
ระบบแจ้งให้ป้อนข้อมูล อาร์เรย์ `complete:` content จะมี `brief note about MCP`.
ลองซ้ำโดยใช้ `decline` หรือ `cancel`; คาดว่าจะได้ผลลัพธ์เป็นข้อผิดพลาดโดยไม่มี note

สำหรับ HTTP ให้เปิดเซิร์ฟเวอร์นี้ค้างไว้:

```powershell
npm start -- --http
```

ในเทอร์มินัลอีกหน้าต่างหนึ่ง:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

การโต้ตอบเหมือนเดิม หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## ตรวจสอบ

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

คาดว่าจะมีการทดสอบผ่านห้ารายการ และมี `preview_note` tool การทดสอบจะเริ่มและหยุดเซิร์ฟเวอร์ของตนเอง
Inspector ใช้ตรวจสอบการค้นพบ ส่วนการทดสอบ SDK client จะครอบคลุมการทำงานไป-กลับทั้งหมด ดู
ได้ที่ [ซอร์ส API และหลักฐาน](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
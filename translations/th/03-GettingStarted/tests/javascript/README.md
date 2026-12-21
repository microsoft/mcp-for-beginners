# การตรวจสอบโปรโตคอล JavaScript และ TypeScript

บทเรียนนี้มุ่งเน้นที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## สิ่งที่คุณจะได้เรียนรู้

ใช้เอกสารอ้างอิงเสริมระดับกลางนี้ควบคู่กับ
[การทดสอบและการดีบัก](../../08-testing/README.md).
เนื้อหานี้เป็นส่วนหนึ่งของเวลาประมาณ 45–90 นาทีที่กำหนดไว้สำหรับบทเรียนนั้น โดยไม่รวมการตั้งค่า
คุณจะเรียกใช้การทดสอบตัวอย่าง แล้วตรวจสอบว่าเซิร์ฟเวอร์ตอบสนองได้ถูกต้องหรือไม่
กับ MCP client จริง

## ข้อกำหนดเบื้องต้น

ทำ [เซิร์ฟเวอร์ TypeScript ตัวแรก](../../01-first-server/solution/typescript/README.md).
หากต้องการทบทวนเรื่อง tools, resources และ prompts โปรดดู
[แนวคิดหลัก](../../../01-CoreConcepts/README.md).
ใช้ Node.js 26.14.0 LTS และ npm คำสั่งด้านล่างใช้ Bash (Git Bash บน
Windows) จากรูทของ repository อ่าน [โมดูล 02](../../../02-Security/README.md)
ก่อนทำงานกับตัวอย่างการยืนยันตัวตน การทดสอบไม่จำเป็นต้องใช้ข้อมูลรับรองจริง

## วิธีทำงานของการตรวจสอบ

ตัวอย่างแต่ละรายการมี dependencies ของตัวเอง runner ที่ใช้ร่วมกันจะนำเข้า SDK 2.4.0
จากตัวอย่าง first-server แทนการติดตั้งสำเนาอีกชุดหนึ่ง ส่วน Node
adapter คือ 2.1.2; ตัวอย่างที่ใช้ส่วนขยาย MCP Apps จะกำหนดเวอร์ชัน 2.0.4 ไว้ตายตัว

## ขั้นตอนที่ 1: ติดตั้งและ build

ติดตั้งแพ็กเกจตามที่ระบุใน lockfile แต่ละไฟล์ให้ตรงทุกประการก่อน build ส่วน
[MCP Apps](../../15-mcp-apps/README.md) launcher จะ build `my-app` ด้วย ดังนั้นทั้งสองส่วน
จึงต้องติดตั้งแพ็กเกจของตนก่อน เรียกใช้บล็อกนี้ใน Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## ขั้นตอนที่ 2: ทดสอบตัวอย่างแต่ละรายการ

เรียกใช้การทดสอบของตัวอย่างจากรูทของ repository:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## ขั้นตอนที่ 3: ทดสอบเซิร์ฟเวอร์ทั้งหมดร่วมกัน

เรียกใช้ชุดทดสอบโปรโตคอลที่ใช้ร่วมกันหนึ่งครั้งจากรูทของ repository:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

ตรวจดูสรุปผลการทดสอบท้ายสุดของ Node ว่าไม่มีการทดสอบที่ล้มเหลว หาก runner รายงานว่า
ไม่มีแพ็กเกจ SDK หรือ `build/index.js`ให้ตรวจสอบว่าข้อผิดพลาดระบุ
ชื่อของตัวอย่างใดไว้ ก่อนเรียกใช้ขั้นตอนที่ 3 อีกครั้ง ให้ทำทั้งสองลูปในขั้นตอนที่ 1 ให้เสร็จ

runner จะเปิดเซิร์ฟเวอร์เก้าตัวที่ใช้ standard input และ output (stdio),
เป้าหมาย HTTP สามรายการ และโฮสต์ทดสอบสำหรับ MCP Apps ไคลเอนต์ใช้
`2026-07-28` revision โดยไม่ย้อนกลับไปใช้เวอร์ชันเก่ากว่า ไคลเอนต์จะค้นพบ
ฟีเจอร์ต่าง ๆ แสดงรายการและเรียกใช้ tools รวมทั้งอ่าน resources, templates และ prompts
เมื่อมีให้ใช้งาน การตรวจสอบอื่น ๆ จะตรวจดูข้อความโดยตรงด้วย ตัวอย่างเช่น
เวอร์ชันที่ไม่รองรับจะส่งกลับ `-32022` และ resource ที่ไม่มีอยู่จะส่งกลับ `-32602`.

ชุดทดสอบเดียวกันนี้ยัง transpile และเรียกใช้
`02-client/client_example_typescript.ts`ตัวจริงแบบ standalone รวมถึงเรียกใช้
client พื้นฐานที่ build แล้วด้วย

การตรวจสอบ HTTP ครอบคลุม routing headers, การตรวจสอบ Host และ Origin ภายในเครื่อง
ข้อผิดพลาดในการยืนยันตัวตน และการตรวจสอบ token จาก
[การยืนยันตัวตนแบบง่าย](../../11-simple-auth/README.md):
scope, user, issuer, audience และวันหมดอายุ นอกจากนี้ยังตรวจสอบ
ว่าไม่มี protocol session headers และยืนยันว่าไม่มี
GET stream แบบ standalone
แบบฝึกหัด JWT ใช้ชื่อไฟล์ที่ระบุไว้อย่างชัดเจน ไม่ได้ใช้สถานะการเชื่อมต่อ
แล็บ JWT แบบ standalone เป็นแบบฝึกหัดการลงนาม token ไม่ใช่ MCP server

การทดสอบ model-client จำลองผู้ให้บริการขณะเรียกใช้ MCP server จริง
ไม่จำเป็นต้องใช้ข้อมูลรับรองระบบคลาวด์ การ deploy หรือบริการที่มีค่าใช้จ่าย
การแสดงผลในเบราว์เซอร์ การเรียกใช้ผู้ให้บริการจริง การผสานการทำงานกับ editor ภายนอก และ
การ deploy/คอนเทนเนอร์ขึ้นคลาวด์ต้องตรวจสอบแยกต่างหาก

## Inspector

ใช้ Inspector 2.18.0 กับ `--protocol-era modern`หาก registry ตอบกลับ 404
สำหรับเวอร์ชันนี้ ให้ build
[รุ่นเผยแพร่อย่างเป็นทางการ](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
แทนการใช้แพ็กเกจเวอร์ชันเก่ากว่า การทดสอบ SDK ไม่ใช่การเรียกใช้ Inspector

Inspector ทำให้ผลลัพธ์ที่แสดงเรียบง่ายขึ้น ส่วนการทดสอบที่ใช้ร่วมกันจะตรวจสอบ
ฟิลด์ต่าง ๆ ในข้อความโปรโตคอลต้นฉบับด้วย

## ตรวจสอบความเข้าใจ

การทดสอบ model-client ที่ผ่านหมายความว่าคุณตั้งค่าผู้ให้บริการจริงแล้วหรือไม่
ไม่ใช่ การตอบกลับจากโมเดลเป็นการจำลอง แต่ client ยังคงเรียกใช้
MCP server ภายในเครื่องจริง

## สรุปและขั้นตอนถัดไป

การทดสอบเฉพาะจุดตรวจสอบตัวอย่างแต่ละรายการ ส่วนชุดทดสอบที่ใช้ร่วมกันตรวจสอบ
ข้อความที่ client และ server แลกเปลี่ยนกัน กลับไปที่
[การทดสอบและการดีบัก](../../08-testing/README.md) เพื่อวางแผนการทดสอบของคุณเอง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
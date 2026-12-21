# หลักฐานการย้ายโมดูล 02

ตรวจสอบเมื่อวันที่ **3 ธันวาคม 2026 (UTC)**. รายงานนี้ครอบคลุมบทเรียนภาษาอังกฤษของ
บทเรียนโมดูล 02 และ `samples/cimd-dcr-auth`ไม่ใช่หลักสูตรทั้งหมด
การย้ายนี้ต่อยอดจากการอัปเดตการพึ่งพาแยกต่างหากใน
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
ไม่ได้รวมหรือแก้ไขหรือแทนที่ pull request นั้น

## เป้าหมายและที่มาของข้อมูล

- โปรโตคอล: [MCP `2026-07-28`][spec], revision stable ล่าสุดอย่างเป็นทางการ
  ที่ตรวจสอบ ณ วันที่ตรวจสอบ
- รันไทม์: Node.js **26.14.0**, npm **11.21.3**.
- SDK TypeScript อย่างเป็นทางการ: server/client/core **2.4.0**, Node adapter
  **2.1.2**, Express adapter **2.0.2**.
- Inspector: **2.17.0**, สร้างจากซอร์สรีลีสอย่างเป็นทางการที่ commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  CLI ที่ build แล้ว `--version` ส่งคืน `2.17.0`.

ตัวอย่างนี้อิงตาม declarations ของ SDK ที่ตรวจสอบแล้วและแหล่งข้อมูล upstream เหล่านี้:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([factory สำหรับ serving แบบสมัยใหม่][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([การลงทะเบียน primitive และการท้าทาย scope][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([การประสานงาน OAuth และการผูกกับ issuer][oauth]).

นี่คือการอ้างอิงแหล่งซอร์ส ไม่ใช่การกล่าวอ้างว่าตัวอย่างในหลักสูตรคัดลอกมา
จากตัวอย่าง upstream การทดสอบของหลักสูตรเป็นโค้ด integration ต้นฉบับ

## ผลลัพธ์คำสั่งแบบ native

เรียกใช้จาก `02-Security/samples/cimd-dcr-auth` ด้วย runtime ข้างต้น:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| การตรวจสอบ | ผลที่สังเกตได้ |
| --- | --- |
| ติดตั้งจาก lockfile ที่สะอาด | ผ่าน |
| build TypeScript แบบ strict | ผ่าน |
| การทดสอบแบบ native | ผ่าน 21 รายการ รวมการทดสอบต้นฉบับ 12 รายการ |
| การผสานรวม Inspector CLI จริง | ผ่าน 1 รายการ: แสดงรายการ tools และเรียกใช้ทั้งสอง tools |
| npm audit แบบ native ก่อนหน้า | Exit 0; ไม่พบรายการปัญหา |
| การรีเฟรช audit ครั้งสุดท้าย | ยังไม่ได้ยืนยัน: HTTP 429; การเชื่อมต่อ TLS โดยตรงกับ registry ล้มเหลว |

`test:inspector` ต้องใช้ `INSPECTOR_CLI` เพื่อระบุ entry point ของ CLI เวอร์ชัน 2.17.0 ที่ติดตั้งหรือ
สร้างจากซอร์ส โดยเรียกใช้ไฟล์นั้นด้วย Node
executable เดียวกับตัวรันทดสอบ ไม่ได้ติดตั้ง Inspector แบบ global หรือ
ใช้ข้อมูลรับรอง OAuth ที่บันทึกไว้ของบุคคลใด

ไม่ได้ตรวจสอบ artifact npm ของ Inspector: registry ที่กำหนดค่าไว้
ไม่ได้ให้ artifact เวอร์ชัน 2.17.0 ระหว่างเตรียม audit การ
ทำงานสำเร็จที่นี่เป็นหลักฐานของ **การ build จากซอร์ส**, ไม่ใช่ข้อพิสูจน์
ว่า `npx` แก้ไขไปยังรีลีสนั้นได้ในทุก registry

การรีเฟรชคำแนะนำด้านความปลอดภัยครั้งสุดท้ายกับ registry ที่กำหนดค่าไว้ตอบกลับ HTTP
`429 Too Many Requests`. คำขอแยกต่างหากไปยัง `registry.npmjs.org` ล้มเหลว
ในการจับมือ TLS; ไม่ได้ปิดการตรวจสอบ TLS ก่อนหน้านี้ audit ที่สำเร็จ
พบรายการปัญหาเป็นศูนย์ แต่การรีเฟรชที่ล้มเหลวทั้งสองครั้งไม่ใช่ audit ที่สะอาด

## สิ่งที่การทดสอบครอบคลุม

resource server ใช้ application factory และตัวตรวจสอบ JWT เดียวกันทั้งในการ
ทดสอบและการเริ่มทำงานตามปกติ ไม่มีการข้ามการยืนยันตัวตนใน production
issuer แบบแยกมีอยู่เฉพาะภายใต้ `test/` และสร้าง signing keys ใหม่
สำหรับ fixture แต่ละชุด

- HTTP จริง `server/discover`, `tools/list`และทั้งสอง `tools/call`
  operation; metadata ของ request แบบสมัยใหม่และ headers ที่ทำสำเนา
- `resultType: "complete"`, private discovery/คำใบ้แคชของรายการ, ไม่รองรับ
  version `-32022`, การปฏิเสธการ initialize แบบ legacy และ `405` สำหรับ
  GET แบบ session/และ DELETE
- การตรวจสอบ JWT, authorization ที่ขาดหายหรือผิดรูปแบบ, การหมดอายุ, issuer,
  audience, client identity, scopes, Host และพฤติกรรมของ Origin
- `403 insufficient_scope` พร้อมการท้าทาย scope ที่ค้นพบได้ก่อนที่
  `greet` จะทำงาน; `registration-info` ยังคงพร้อมใช้งานสำหรับผู้เรียกที่ผ่านการตรวจสอบ
- การแลกเปลี่ยน authorization-code แบบ S256 ของ SDK อย่างเป็นทางการพร้อม resource indicators
  issuer ทดสอบผูก code กับ challenge, client, redirect URI,
  และ resource จากนั้นออก JWT จริงที่ resource server ยอมรับ
- การตรวจสอบ issuer ตาม RFC 9207 ก่อนแลกเปลี่ยน การเปรียบเทียบ issuer แบบตรงกันทุกประการ และ
  การลงทะเบียนที่ผูกกับ issuer เมื่อเลือก authorization server อื่น
- คำขอ DCR/ความเข้ากันได้ของ response, ตัวระบุ CIMD/รูปแบบเอกสาร และ
  การคงความล้มเหลวของ service ไว้เป็นข้อผิดพลาด แทนที่จะถือเป็น
  ความสำเร็จในการยืนยันตัวตนหรือ fallback สำหรับ user token ที่ไม่ถูกต้อง

ตัวอย่างนี้ไม่ได้ประกาศ resources, prompts, subscriptions, application state handles หรือการ
โต้ตอบ MRTR ข้อกำหนดด้านความปลอดภัยของสิ่งเหล่านี้
อธิบายไว้ในบทเรียน ไม่ได้นำเสนอว่าเป็นความครอบคลุมของการทดสอบที่ทำแล้ว

## ข้อจำกัดด้านเอกสารและความครอบคลุม

บทเรียนความปลอดภัยภาษาอังกฤษทั้งหกบทและ README ตัวอย่างระบุ
revision เป้าหมายและแหล่งข้อมูล authorization/security ปัจจุบัน มีการรวมการแก้ไข
ลิงก์อ้างอิงที่ให้มาแล้ว ส่วนคำแปลและภาพที่แปลแล้วไม่มีการเปลี่ยนแปลง;
workflow การแปลต้องสร้างสิ่งเหล่านี้ใหม่จากแหล่งภาษาอังกฤษ

แหล่งที่มาสำหรับการแปล โดยสัมพันธ์กับ `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

lint Markdown แบบ scoped ตามมาตรฐานยังคง **ไม่ผ่าน** เนื่องจากรูปแบบที่มีอยู่เดิม:
พบ 659 รายการ เทียบกับ 666 รายการใน baseline ความปลอดภัยที่ไม่เปลี่ยนแปลง ครอบคลุม
เอกสารต้นฉบับเจ็ดฉบับ การเปรียบเทียบแยกต่างหากที่ไม่รวมความยาวบรรทัด
พบ 272 เทียบกับ 278 รายการ การย้ายนี้ไม่ได้อ้างว่าผล lint
สะอาด หรือปิดใช้กฎ lint ทั้ง repository

การตรวจสอบลิงก์ Markdown แบบ scoped แก้ไขลิงก์ไฟล์ภายในทั้ง 37 รายการได้ และตรวจสอบ
anchors ของ request-model ใหม่ จาก URL ภายนอกที่ไม่ซ้ำกัน 77 รายการ มี 75 รายการตอบกลับ
สำเร็จ หน้า ISO 27001 ตอบกลับ HTTP 403 และบทความ Microsoft
Tech Community API Management ที่เชื่อมโยงไว้ตอบกลับ HTTP 400; ทั้งคู่ยัง
**ไม่ได้รับการยืนยัน**, ว่าเสีย ไม่ได้ยืนยันว่าเสียหรือถูกนับเงียบ ๆ ว่าผ่าน
ลิงก์ HTML ดิบ, URL ภายใน code blocks และ anchors ที่ไม่เกี่ยวข้องไม่ได้
อยู่ในขอบเขตการตรวจสอบนี้

การทดสอบ OAuth จำลองการยินยอมและการเปลี่ยนเส้นทางด้วย issuer แบบ loopback
ไม่ใช่การทดสอบเบราว์เซอร์กับผู้ให้บริการข้อมูลประจำตัวจริง การโฮสต์ CIMD ผ่าน/HTTPS สาธารณะ
และการดึงข้อมูล, การยินยอมจริงของผู้ใช้, การตั้งค่าแดชบอร์ดของผู้ให้บริการ,
นโยบาย refresh-token, การปรับใช้บนคลาวด์ และการควบคุม SSRF สำหรับ/การเชื่อมต่อขาออก
ในระดับการบังคับใช้ยังคง **ไม่ได้รับการยืนยัน**. ใช้ผู้ให้บริการ authorization ที่ได้รับการดูแลอย่างต่อเนื่อง
และปฏิบัติตาม [authorization][auth] และ [คำแนะนำด้านความปลอดภัย][security]
ปัจจุบันก่อนนำไปใช้งานจริง

การตรวจสอบ dependency เป็นผลจาก package manager ณ ช่วงเวลาหนึ่ง ไม่ใช่
การรับรองความปลอดภัย การแก้ไข GitHub alerts หรือการตรวจสอบพฤติกรรมของ
เครื่องมือทุกชิ้น ไม่ได้รวมระเบียน alert ดิบและข้อมูล audit ส่วนตัวไว้
ในรายงานสาธารณะนี้

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
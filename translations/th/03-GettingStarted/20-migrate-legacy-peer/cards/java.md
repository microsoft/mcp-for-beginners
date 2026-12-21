# การ์ดการย้ายระบบ Java

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ใช้การ์ดนี้เพื่อย้ายเพียร์ MCP ของ Java จากรุ่นแก้ไข 2025-11-25 ไปยัง
2026-07-28 ครอบคลุมเฉพาะความเท่าเทียมของฟีเจอร์หลัก และไม่มีแบบฝึกหัดส่วนขยาย

## เลือกไลบรารี

- **SDK อย่างเป็นทางการ.** ใช้ MCP Java SDK 2.2.0 (`io.modelcontextprotocol.sdk:mcp`).
  API ของ 2026-07-28 อยู่ใน `io.modelcontextprotocol.modern.server` (รายการ
  ทางเข้า `McpServer`) และ `io.modelcontextprotocol.modern.client` (จุดเข้าใช้งาน
  `McpClient`)ส่วน `io.modelcontextprotocol.server` และ
  `io.modelcontextprotocol.client` แพ็กเกจยังคงเหมือนเดิมและยังรองรับ
  รุ่นเก่ากว่า คุณเลือกโปรโตคอลด้วยการเลือกแพ็กเกจ ดู
  [บันทึกประจำรุ่น 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  และ
  [คู่มือเซิร์ฟเวอร์สมัยใหม่](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** เลือกโปรโตคอลสมัยใหม่อย่างชัดเจน หากไม่มีการตั้งค่า
  เซิร์ฟเวอร์หรือการเชื่อมต่อจะยังใช้โปรโตคอลรุ่นเก่า:
  - เซิร์ฟเวอร์: `spring.ai.mcp.server.protocol=MODERN`ดู
    [MCP 2026-07-28 ("สมัยใหม่") เซิร์ฟเวอร์](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - ไคลเอ็นต์: ตั้งค่า `protocol: MODERN` ในแต่ละ
    `spring.ai.mcp.client.streamable-http.connections.<name>` รายการ ดู
    [MCP 2026-07-28 ("สมัยใหม่") การเชื่อมต่อ](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ไม่ใช่ SDK MCP อย่างเป็นทางการ รายการ
  [SDK](https://modelcontextprotocol.io/docs/sdk) ระบุชื่อ
  `modelcontextprotocol/java-sdk` สำหรับ Java ตัวอย่าง LangChain4j ไม่ได้แสดง
  ความสอดคล้องตามข้อกำหนด 2026-07-28

## Stateless รุ่นเก่าไม่ใช่ Stateless เดือนกรกฎาคม

เซิร์ฟเวอร์ Stateless รุ่นเก่าของ SDK (`McpStatelessSyncServer` ที่ใช้
`HttpServletStatelessServerTransport`) รองรับ 2025-11-25 และ
รุ่นก่อนหน้า การเรียกใช้งานโดยไม่มีเซสชันไม่ได้ทำให้กลายเป็นเซิร์ฟเวอร์ 2026-07-28
บันทึกประจำรุ่น 2.2.0 ระบุว่าโปรโตคอลใหม่อยู่ในแพ็กเกจของตัวเอง "เพื่อ
แยกโปรโตคอล 'สมัยใหม่แบบไร้สถานะ' นี้ออกจาก
การติดตั้งใช้งาน 'รุ่นเก่าแบบไร้สถานะ'"

## สิ่งที่เปลี่ยนแปลง

- ไม่มี `initialize` การจับมือเชื่อมต่อ เซิร์ฟเวอร์สมัยใหม่ปฏิเสธ `initialize`
  ด้วยข้อผิดพลาดเวอร์ชันที่ไม่รองรับ ไคลเอ็นต์เรียกใช้ `server/discover`หรือส่ง
  คำขอโดยตรง
- ทุกคำขอมีเวอร์ชันโปรโตคอล ความสามารถของไคลเอ็นต์ และข้อมูล
  ของไคลเอ็นต์อยู่ใน `_meta`หากไม่มีซองข้อมูลจะได้รับข้อผิดพลาด Invalid Params (`-32602`)และหาก
  เวอร์ชันไม่รองรับจะได้รับ `-32022`.
- ไม่มี `Mcp-Session-Id` ส่วนหัว สถานะจะอยู่ในตัวจัดการที่เซิร์ฟเวอร์ออกให้
  ซึ่งผูกไว้กับผู้เรียก
- ไคลเอ็นต์ HTTP ส่ง `Mcp-Method` และ `Mcp-Name`และเซิร์ฟเวอร์จะตรวจสอบค่าเหล่านี้
  กับเนื้อหาคำขอ (`-32020` เมื่อค่าไม่ตรงกัน).
- คำขอที่เริ่มต้นจากเซิร์ฟเวอร์ถูกแทนที่ด้วยคำขอแบบหลายรอบไป-กลับ โดย
  เซิร์ฟเวอร์ส่งผลลัพธ์กลับมาพร้อมกับ `resultType: "input_required"`Roots,
  sampling และ logging ถูก
  [เลิกใช้แล้ว](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  ดู
  [บันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## ระดับและส่วนขยาย

Java อยู่ในระดับ 2 บน [รายการ SDK](https://modelcontextprotocol.io/docs/sdk).
หน้า [ระดับ SDK](https://modelcontextprotocol.io/community/sdk-tiers) ระบุว่า
SDK ระดับ 2 "ได้รับการดูแลอย่างต่อเนื่องและกำลังพัฒนาไปสู่การรองรับข้อกำหนด
อย่างเต็มรูปแบบ" ระดับไม่ได้รับประกันการรองรับส่วนขยาย โดยหน้าเดียวกันระบุว่า
ส่วนขยายของโปรโตคอล เช่น Tasks "ไม่ใช่ข้อกำหนดของระดับใด ๆ" Java SDK
2.2.0 ระบุ Tasks ไว้ภายใต้หัวข้อ "ยังไม่รองรับ" สำหรับ
[เซิร์ฟเวอร์](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
และระบุ "ส่วนขยาย รวมถึง Tasks" สำหรับ
[ไคลเอ็นต์](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
อย่าอ้างว่าการ์ดนี้ยืนยันการรองรับส่วนขยายของ Java

## เรียกใช้การตรวจสอบความเท่าเทียม

พอร์ต Java ของ
[บทเรียนหลักแบบไร้สถานะ](../../17-stateless-core/solution/java/README.md) เรียกใช้
ชุดทดสอบที่ไม่ขึ้นกับภาษาเดียวกันกับโซลูชัน Python, TypeScript และ C# โซลูชัน
ใช้ Temurin JDK 25.0.5.1+2, Maven 3.9.x และ Python 3.13.17 จาก
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

ผลที่คาดหวัง:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **การทดสอบโปรโตคอล:** `Ran 5 tests` และ `OK`.
- **การทดสอบ Transcript:** `Ran 1 test` และ `OK`การทดสอบจะเล่นซ้ำทั้งเก้าขั้นตอน
  ของ Transcript บนสายที่ใช้ร่วมกัน

การตรวจสอบเหล่านี้ครอบคลุมการค้นหา ซองข้อมูลและข้อผิดพลาดด้านเวอร์ชันในแต่ละคำขอ
คำใบ้แคชที่มีลำดับเครื่องมือคงที่ และตัวจัดการที่ผูกกับผู้เรียกข้าม
เรพลิกาสองตัว โดยไม่ครอบคลุมคำขอแบบหลายรอบไป-กลับ
`subscriptions/listen`, ทรัพยากร หรือส่วนขยายใด ๆ

## เรียกใช้แบบฝึกหัดเพียร์รุ่นเก่า

แบบฝึกหัดเพียร์รุ่นเก่าของ [Java](../solution/java/README.md) เชื่อมต่อไคลเอ็นต์สมัยใหม่และรุ่นเก่าของ SDK 2.2.0 เข้ากับ
เพียร์ Python แบบตรึงเวอร์ชันชุดเดียวกับโซลูชัน Python และตรวจสอบข้อมูลบนสาย ใช้ JDK และ Maven ชุดเดิม รวมถึง Python 3.10 หรือ
ใหม่กว่า ตามที่
ระบุไว้ใน `python`จาก
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

ผลที่คาดหวัง `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`การทดสอบ
พบพฤติกรรมต่อไปนี้ของ SDK 2.2.0:

- **ไม่มีการสำรองไปใช้รุ่นเก่าโดยอัตโนมัติ.** ไคลเอ็นต์สมัยใหม่ไม่เคยส่ง
  `initialize`ส่วนไคลเอ็นต์รุ่นเก่าจะส่งเสมอ การเลือกแพ็กเกจคือการ
  เลือกยุคของโปรโตคอล ดังนั้นโซลูชันจะสำรองไปใช้รุ่นเก่าก็ต่อเมื่อคุณเลือกเปิดใช้
- **ไคลเอ็นต์สมัยใหม่ไม่ตรวจสอบด้วยตัวเอง.** เรียกใช้ `discover()` ก่อน
  หากไม่มีการเรียกใช้ ไคลเอ็นต์จะได้รับ `tools/call` จากเพียร์ 2025-11-25 โดยไม่มีข้อผิดพลาด
  เพราะไคลเอ็นต์ถือว่าการไม่มี `resultType` หมายถึงดำเนินการเสร็จสมบูรณ์ มีเพียงการติดตาม
  เท่านั้นที่ตรวจจับได้
- **ไคลเอ็นต์สมัยใหม่ไม่ตรวจสอบ `structuredContent`** กับ
  `outputSchema`โซลูชันตรวจสอบด้วย
  `JsonSchemaValidator`ส่วนไคลเอ็นต์รุ่นเก่าจะตรวจสอบก็ต่อเมื่อคุณเรียกใช้
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401 และ 403 จะมาถึงในรูปแบบ `McpHttpStatusException`** พร้อมรหัสสถานะ
  ส่วนหัว และเนื้อหา ดังนั้น `WWW-Authenticate` ข้อมูลท้าทายจึงยังคงอยู่ โซลูชัน
  จะไม่ส่ง `initialize` หลังจากนั้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
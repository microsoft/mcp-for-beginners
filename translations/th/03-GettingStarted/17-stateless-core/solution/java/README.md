# แกนหลักแบบไร้สถานะด้วย Java

> บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้การค้นหา เมทาดาทาต่อคำขอ แฮนเดิลที่ระบุชัดเจน และการ
ให้สิทธิ์ข้ามรีพลิกาด้วย MCP Java SDK อย่างเป็นทางการ อ่าน
[บทเรียนและคำเตือนเรื่องข้อมูลระบุตัวตนที่ใช้ได้เฉพาะในเครื่อง](../../README.md) ก่อนเรียกใช้โหมด HTTP
เท่านั้น

พอร์ตนี้ใช้เฉพาะ API สมัยใหม่ของ SDK `io.modelcontextprotocol.modern`เท่านั้น โดย
ไม่ได้ใช้แพ็กเกจ `io.modelcontextprotocol.server` แบบเก่าและ
`io.modelcontextprotocol.client` หรือ Spring โดยทำงานเหมือนโซลูชัน Python,
TypeScript และ C# และผ่านการทดสอบที่ไม่ขึ้นกับภาษาเดียวกัน

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Eclipse Temurin JDK 25.0.5.1+2, Apache Maven 3.9.x และ Python 3.13.17 สำหรับ
ตัวรันทดสอบไลบรารีมาตรฐาน ในไดเรกทอรีนี้:

```powershell
mvn -B -ntp clean verify
```

คำสั่งนี้คอมไพล์ด้วย `--release 25`เรียกใช้การทดสอบ JUnit สามรายการ และสร้างไฟล์ jar ที่เรียกใช้งานได้สองไฟล์:
และ `target\server.jar` รวมถึง `target\client.jar`การคอมไพล์ถือว่า
คำเตือนเป็นข้อผิดพลาด

เวอร์ชันที่กำหนดไว้คือ:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` พร้อมตัวแมป JSON ของ Jackson 3
  ตัว).
- `tomcat-embed-core` 11.0.29 ซึ่งเป็นคอนเทนเนอร์เซิร์ฟเล็ตที่ใช้เรียกใช้ SDK
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20 ซึ่งบันทึกลง stderr เพื่อให้ STDIO สะอาด
- JUnit 6.1.3

ตัว SDK เองดึง `reactor-core` 3.9.0-RC1 เข้ามา ซึ่งเป็นเวอร์ชันที่
`mcp-core` 2.2.0 ระบุไว้ ตัวอย่างนี้ไม่ได้แทนที่เวอร์ชันดังกล่าว

ไฟล์ซอร์สอยู่ใน `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` มีเครื่องมือสองรายการและที่เก็บตะกร้าที่ใช้ร่วมกัน:
  แฮนเดิลที่เซิร์ฟเวอร์ออกให้และผูกกับผู้เรียก อายุหมดอายุ 300 วินาที และจำกัด
  ไว้ที่ 100 ตะกร้า
- `StatelessServer.java` เรียกใช้ SDK หนึ่ง `McpServer` รายการผ่าน STDIO หรือใช้ `--http`
  เรียกใช้ Tomcat สองรีพลิกาหลังเกตเวย์
- `LocalBoundary.java` เป็น servlet filter ที่ตรวจสอบ Origin, Host และ
  โทเค็นสำหรับการสอน โดยส่งผู้เรียกไปยัง SDK ผ่านบริบทของ
  ทรานสปอร์ต
- `Gateway.java` เป็นเกตเวย์ HTTP แบบวนรอบที่เพิ่มส่วนหัว `X-Replica` ลงใน
  คำตอบแต่ละรายการ
- `StatelessClient.java` เป็นไคลเอ็นต์ SDK: การค้นหา การตรวจสอบเวอร์ชันที่ไม่รองรับ คำแนะนำแคช และแฮนเดิลที่ทำงานต่อบนอีกรีพลิกาได้
  อีกรีพลิกาหนึ่ง

## เรียกใช้

```powershell
java -jar target\client.jar
```

ไคลเอ็นต์เปิดใช้ `target\server.jar` ผ่าน STDIO และพิมพ์ผลลัพธ์:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

ไคลเอ็นต์กำหนด revision และทำการค้นหาจริง โดยไม่มีการย้อนกลับไปใช้
แบบเก่า

สำหรับ HTTP ให้เปิดเซิร์ฟเวอร์นี้ค้างไว้:

```powershell
java -jar target\server.jar --http
```

เซิร์ฟเวอร์จะแสดง `{"url":"http://127.0.0.1:8017/mcp"}`ใช้ `--port 0` เพื่อเลือก
พอร์ตว่าง ในเทอร์มินัลอีกหน้าต่างหนึ่ง:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

คาดว่าจะได้ `Created on A; continued on B` (หรือ `B` จากนั้น `A`) และ
`Documents: guide`หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## ตรวจสอบ

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

คาดว่าจะได้:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **การทดสอบโปรโตคอล:** ผ่านทั้งห้าการทดสอบ
- **การทดสอบทรานสคริปต์:** ผ่านการทดสอบหนึ่งรายการ ซึ่งเล่นซ้ำทั้งเก้าขั้นตอนของ
  ทรานสคริปต์การสื่อสารร่วมกัน
- **Inspector:** แสดงเครื่องมือสองรายการตามลำดับ: `create_basket` จากนั้น
  `add_document`.

การทดสอบจะเปิดและหยุดเซิร์ฟเวอร์ของตัวเอง ที่มาของ API และข้อจำกัดของหลักฐาน
ระบุไว้ใน [บทเรียน](../../README.md#inspector-and-source-provenance).

## สิ่งที่ Java SDK ทำและไม่ทำในที่นี้

SDK จัดการส่วนหลักของโปรโตคอล ตัวอย่างนี้อาศัย SDK สำหรับ:

- `server/discover` และซองข้อมูลต่อคำขอ `_meta` คำขอที่ไม่มี
  `_meta` จะได้รับข้อผิดพลาด Invalid Params (`-32602`)ส่วนเวอร์ชันที่ไม่รองรับจะได้รับ
  `-32022`โดยแสดงเวอร์ชันที่รองรับไว้ใน `data.supported`.
- คำแนะนำแคช `ToolsFeature.ofSync` มีค่าเริ่มต้นเป็น `tools/list` และ `ttlMs=0` ตามลำดับ
  `cacheScope=private`รีโพซิทอรีส่งคืนเครื่องมือตามลำดับที่กำหนดไว้ตายตัว
- ตรวจสอบว่า `Mcp-Method` และ `Mcp-Name` ส่วนหัวตรงกับเนื้อหา โดยมี
  `-32020` เมื่อไม่ตรงกัน
- ตรวจสอบอาร์กิวเมนต์ของเครื่องมือและผลลัพธ์แบบมีโครงสร้างกับสคีมาอินพุต
  และเอาต์พุตของเครื่องมือแต่ละรายการ
- ตรวจสอบส่วนหัว Host ผ่าน `DefaultServerTransportSecurityValidator`.
- เมื่อใช้ HTTP จะไม่มีส่วนหัวเซสชัน แต่ละคำขอได้รับการจัดการแยกกัน ดังนั้น
  เกตเวย์จึงส่งคำขอไปยังรีพลิกาใดก็ได้

ตัวอย่างนี้เพิ่มบางอย่างเอง และบางส่วนยังไม่ได้ติดตั้งใช้งาน:

- **การตรวจสอบ Origin.** บทเรียนนี้ยอมรับเฉพาะ `http` Origin สำหรับ
  `localhost` หรือ `127.0.0.1`ส่วน Origin ที่ว่างเปล่าและไม่ใช่ loopback จะได้รับ 403
- **ข้อมูลระบุตัวตนของผู้เรียก.** โค้ดตัวอย่างจับคู่ bearer token กับผู้เรียก และ
  ยอมรับเฉพาะโทเค็นสำหรับการสอนในเครื่องสองรายการที่ระบุไว้ SDK มี
  `contextExtractor` ฮุกที่ส่งผู้เรียกไปยังเครื่องมือ ส่วน STDIO ไม่มี
  ส่วนหัว ดังนั้นผู้เรียกจึงเป็น `local-process`.
- **การตรวจสอบเวอร์ชันที่ไม่รองรับ.** ไคลเอ็นต์ SDK จะส่งเวอร์ชันโปรโตคอลของตัวเองเสมอ
  ไคลเอ็นต์สร้างซองข้อมูลคำขอ `1900-01-01` ด้วยตนเอง แล้ว
  ส่งผ่านเมธอด `exchange` ของทรานสปอร์ต SDK
- **รีพลิกาและเกตเวย์.** รีพลิกาทั้งสองทำงานใน JVM เดียวกันและใช้ที่เก็บตะกร้า
  ร่วมกัน รวมถึงคีย์ที่ใช้ปิดผนึกสถานะคำขอแบบหลายรอบการสื่อสาร กลุ่มเซิร์ฟเวอร์ที่
  แยกเป็นคนละโปรเซสจะต้องใช้ฐานข้อมูลและคีย์ร่วมที่กำหนดค่าไว้ ส่วน
  เกตเวย์เป็นโค้ดตัวอย่าง ไม่ใช่ส่วนหนึ่งของ SDK
- **ไม่ได้ทดสอบ.** คำขอแบบหลายรอบการสื่อสาร (`input_required`),
  `subscriptions/listen`และรีซอร์สได้รับการรองรับโดย SDK แต่ไม่ได้ใช้
  ในบทเรียนนี้ ดังนั้นการทดสอบจึงไม่ได้ตรวจสอบส่วนเหล่านี้
- **ไม่รองรับ.** Java SDK 2.2.0 ไม่รองรับส่วนขยาย Tasks
  ([เซิร์ฟเวอร์](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [ไคลเอ็นต์](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  ตัวอย่างนี้ไม่ได้อ้างว่ารองรับส่วนขยายดังกล่าว
- **ความเสถียรของ API.** API สมัยใหม่อาจเปลี่ยนแปลงได้ในรุ่นย่อยจนกว่าจะถึง 3.0
- **ไดเรกทอรีชั่วคราว.** Tomcat สร้างไดเรกทอรีชั่วคราวว่างเปล่าไว้ใต้
  `%TEMP%\mcp-for-beginners-17-java`คุณลบไดเรกทอรีเหล่านี้ได้หลังเรียกใช้

## ความแตกต่างในการย้ายระบบ

รายการต่อไปนี้คือการเปลี่ยนแปลงจากเซิร์ฟเวอร์ Java ที่เขียนขึ้นสำหรับ revision 2025-11-25
แหล่งที่มา:
[บันทึกประจำรุ่นของ Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[CHANGELOG](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP Server (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP Client (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
และ [บันทึกการเปลี่ยนแปลงข้อกำหนด](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
ดูการเปลี่ยนแปลง API ในสายรุ่น 2.x ได้ที่
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **การเลือก API.** เซิร์ฟเวอร์ที่สร้างในยุค revision 2025-11-25 ใช้
  `io.modelcontextprotocol.server.McpServer`แบบเก่า ส่วนเซิร์ฟเวอร์นี้ใช้
  `io.modelcontextprotocol.modern.server.McpServer`คุณเลือกโปรโตคอลโดย
  เลือกแพ็กเกจ ไม่มีการสลับให้อัตโนมัติ
- **การจับมือ.** การ `initialize` และ `notifications/initialized` ถูกนำออกแล้ว เซิร์ฟเวอร์สมัยใหม่ปฏิเสธ
  พร้อมข้อผิดพลาดเวอร์ชันที่ไม่รองรับ `initialize` ไคลเอ็นต์เรียก
  หรือส่งคำขอโดยตรง `server/discover`ก็ได้
- **ความสามารถและเวอร์ชัน.** ข้อมูลเหล่านี้เคยเจรจากันครั้งเดียวต่อการเชื่อมต่อ แต่ตอนนี้
  ทุกคำขอจะมีข้อมูลเหล่านี้อยู่ใน `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`และ
  `clientInfo`).
- **เซสชัน.** ไม่มี `Mcp-Session-Id` ส่วนหัวและไม่มีสถานะต่อเซสชัน
  เซิร์ฟเวอร์ไม่ส่งส่วนหัวเซสชัน สถานะจะอยู่ในแฮนเดิลที่เซิร์ฟเวอร์ออกให้
  และผูกกับผู้เรียก
- **ส่วนหัว HTTP.** ไคลเอ็นต์ส่ง `Mcp-Method` และ `Mcp-Name`ส่วนเซิร์ฟเวอร์จะ
  ตรวจสอบข้อมูลเหล่านี้กับเนื้อหาคำขอ
- **แค็ตตาล็อก.** ข้อกำหนดที่ลงทะเบียนบนเซิร์ฟเวอร์ถูกแทนที่ด้วย
  รีโพซิทอรีที่คุณนำไปใช้งาน เช่น `McpSyncToolRepository`พร้อมคำแนะนำ
  แคช
- **คำขอจากเซิร์ฟเวอร์ไปยังไคลเอ็นต์.** การสุ่มตัวอย่าง การซักถาม ราก และ ping ถูก
  แทนที่ด้วย `input_required` ผลลัพธ์ ส่วนราก การสุ่มตัวอย่าง และการบันทึกถูก
  เลิกใช้แล้ว

ตัวเลือกแบบไร้สถานะของรุ่นเก่า (`McpStatelessSyncServer` ร่วมกับ
`HttpServletStatelessServerTransport`) ไม่ใช่โปรโตคอล 2026-07-28 แต่ยังคง
ใช้โปรโตคอล 2025-11-25 และ revision ก่อนหน้านั้น บันทึกประจำรุ่น 2.2.0 ระบุว่าแพ็กเกจสมัยใหม่มีขึ้น
"เพื่อแยกโปรโตคอล 'สมัยใหม่แบบไร้สถานะ' นี้ออกจากการติดตั้งใช้งานแบบ
'รุ่นเก่าแบบไร้สถานะ'" หากใช้ Spring AI 2.1.0 ให้เลือกโหมด
`MODERN` อย่างชัดเจน การตั้งค่าเริ่มต้นแบบเก่าไม่ได้ทำให้เซิร์ฟเวอร์เป็นไปตามข้อกำหนด
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
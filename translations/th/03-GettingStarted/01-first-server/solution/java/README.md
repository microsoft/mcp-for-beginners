# บริการ MCP เครื่องคิดเลขพื้นฐาน

> [!NOTE]
> บทเรียนนี้ใช้ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ใช้ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 และ Java 25 LTS
> ส่วน `MODERN` ให้บริการคำขอ POST แยกจากกันที่ `/mcp`.

บริการนี้มีการดำเนินการเครื่องคิดเลขพื้นฐานผ่าน Model Context Protocol (MCP) โดยใช้ Spring Boot ร่วมกับทรานสปอร์ต WebFlux Streamable HTTP ออกแบบมาเป็นตัวอย่างง่าย ๆ สำหรับผู้เริ่มต้นที่เรียนรู้การนำ MCP ไปใช้งาน

## สิ่งที่คุณจะได้เรียนรู้

สร้างเซิร์ฟเวอร์ HTTP ในเครื่อง และค้นหาหรือเรียกใช้เครื่องมือเครื่องคิดเลข

ดูข้อมูลเพิ่มเติมได้ที่เอกสารอ้างอิง [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) สำหรับข้อมูลอ้างอิง


## ใช้บริการ

บริการนี้เปิดให้ใช้เครื่องมือต่อไปนี้ผ่านโปรโตคอล MCP:

- `add(a, b)`: บวกตัวเลขสองจำนวนเข้าด้วยกัน
- `subtract(a, b)`: ลบจำนวนที่สองออกจากจำนวนแรก
- `multiply(a, b)`: คูณตัวเลขสองจำนวน
- `divide(a, b)`: หารจำนวนแรกด้วยจำนวนที่สอง (โดยตรวจสอบกรณีตัวหารเป็นศูนย์)
- `power(base, exponent)`: คำนวณเลขยกกำลัง
- `squareRoot(number)`: คำนวณรากที่สอง (โดยตรวจสอบกรณีเป็นจำนวนลบ)
- `modulus(a, b)`: คำนวณเศษจากการหาร
- `absolute(number)`: คำนวณค่าสัมบูรณ์
- `help()`: แสดงรายการการดำเนินการของเครื่องคิดเลขที่ใช้ได้

## ข้อกำหนดเบื้องต้น

- Java 25 LTS (JDK), ตัวอย่างเช่น [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Maven wrapper ที่ให้มาจะดาวน์โหลด Maven 3.9.16
- [Node.js 26.14.0 LTS](https://nodejs.org/) สำหรับ `npx`, เพื่อทดสอบเซิร์ฟเวอร์
  ด้วย MCP Inspector

เรียกใช้คำสั่งด้านล่างจากไดเรกทอรีนี้

## การพึ่งพา

โปรเจกต์นี้ต้องใช้การพึ่งพาหลักต่อไปนี้:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

กำหนดทรานสปอร์ตไว้ใน `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

เซิร์ฟเวอร์ผูกกับ `127.0.0.1`. ตัวตรวจสอบส่วนหัวของ SDK อนุญาตเฉพาะค่า loopback สำหรับ
ค่า Host และ Origin เท่านั้น โดยไม่ต้องใช้เซสชันหรือการจับมือเพื่อเริ่มต้น
เนื่องจากแต่ละคำขอจะมีเวอร์ชันและความสามารถของตนเอง
ตัวอย่างในเครื่องนี้ไม่มีการยืนยันตัวตนผู้เรียกใช้ อย่าเปิดให้เข้าถึงจากสาธารณะ

## สร้างโปรเจกต์

สร้างโปรเจกต์โดยใช้ Maven wrapper:

```bash
./mvnw clean verify
```

บน Windows ให้ใช้ `.\mvnw.cmd clean verify`. การทดสอบจะเริ่มทำงานบนพอร์ตในเครื่องแบบสุ่ม
ใช้ไคลเอ็นต์ SDK อย่างเป็นทางการเพื่อค้นหาและเรียกใช้เครื่องมือทั้งเก้า และตรวจสอบ
ชนิดผลลัพธ์ระดับ wire นโยบายแคช เวอร์ชันที่ไม่ตรงกัน และการปฏิเสธ Origin

## เรียกใช้เซิร์ฟเวอร์

### ใช้ Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

เซิร์ฟเวอร์รับฟังอยู่ที่ `127.0.0.1:8080`. ปล่อยให้เซิร์ฟเวอร์ทำงานต่อไประหว่างทดสอบ
เนื่องจาก Inspector เชื่อมต่อกับเซิร์ฟเวอร์ผ่าน HTTP ตรวจสอบด้วย
`curl http://127.0.0.1:8080/health`; การตอบกลับจะมี `"status":"UP"`.

### ใช้ MCP Inspector

MCP Inspector เป็นเครื่องมือที่มีประโยชน์สำหรับโต้ตอบกับบริการ MCP วิธีใช้กับบริการเครื่องคิดเลขนี้มีดังนี้:

1. **ติดตั้งและเรียกใช้ MCP Inspector** ในหน้าต่างเทอร์มินัลใหม่:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **เปิด UI บนเว็บ** โดยคลิก URL ที่แอปแสดง (โดยทั่วไปคือ http://localhost:6274)

3. **กำหนดค่าการเชื่อมต่อ**:
   - ตั้งค่าประเภททรานสปอร์ตเป็น "Streamable HTTP"
   - ตั้งค่า URL เป็น MCP endpoint ของเซิร์ฟเวอร์ที่กำลังทำงานอยู่:
     `http://127.0.0.1:8080/mcp`
   - คลิก "Connect"

4. **ใช้เครื่องมือ**:
   - คลิก "List Tools" เพื่อดูการดำเนินการเครื่องคิดเลขที่ใช้ได้
   - เลือกเครื่องมือแล้วคลิก "Run Tool" เพื่อดำเนินการ

ภาพ Inspector 0.10.2 รุ่นเก่านี้แสดงตัวอย่างการเรียกใช้เครื่องมือ โดยแสดง
ทรานสปอร์ต HTTP+SSE ที่เลิกใช้แล้ว ไม่ใช่การตั้งค่าการเชื่อมต่อปัจจุบันที่แสดงไว้ด้านบน

![Inspector รุ่นก่อนหน้าที่แสดงอินพุตการหารและผลลัพธ์ที่สำเร็จเป็น 0.50](../../../../../../translated_images/th/tool.40e180a7b0d0fe20.webp)

### ใช้ MCP Inspector ในโหมด CLI

เมื่อเซิร์ฟเวอร์ทำงานอยู่ คุณยังทดสอบได้จากบรรทัดคำสั่ง:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

ข้อความผลลัพธ์ `add` คือ `5.00 + 3.00 = 8.00`. ฟิลด์อื่น ๆ ใน
เอาต์พุตของ Inspector อาจแตกต่างกัน

ระบุ `--protocol-era modern` อย่างชัดเจน: เป้าหมาย Inspector แบบเฉพาะกิจมิฉะนั้นจะ
ใช้ยุคโปรโตคอลรุ่นเก่ากว่าเป็นค่าเริ่มต้น Inspector จะปรับรูปแบบเอาต์พุต CLI ให้เป็นมาตรฐาน ส่วน
การตอบกลับดิบจากเซิร์ฟเวอร์ยังมี `resultType: "complete"`ซึ่งครอบคลุมโดย
การทดสอบ wire อัตโนมัติ

## การแก้ไขปัญหา

หากไคลเอ็นต์เชื่อมต่อไม่ได้ ให้ตรวจสอบว่าเซิร์ฟเวอร์กำลังทำงานบนพอร์ต 8080
หากแพ็กเกจ Inspector ที่ระบุเวอร์ชันไว้ไม่มีในรีจิสทรี npm ของคุณ ให้ใช้
[คำแนะนำในการสร้างจากซอร์ส](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
เป็นทางเลือกที่ใช้ CLI เท่านั้น

## ตรวจสอบความเข้าใจ

เหตุใดจึงต้องปล่อยให้เซิร์ฟเวอร์ Java ทำงานอยู่เมื่อใช้ Inspector? Inspector เชื่อมต่อกับ
HTTP endpoint ที่มีอยู่ของเซิร์ฟเวอร์ แทนที่จะเริ่มเซิร์ฟเวอร์ขึ้นมาใหม่

## สรุป

เซิร์ฟเวอร์ในเครื่องเปิดให้ใช้เครื่องมือเครื่องคิดเลขผ่าน Streamable HTTP

## ขั้นตอนถัดไป

ต่อไปยัง [ไคลเอ็นต์ตัวแรกของคุณ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# บริการ MCP เครื่องคิดเลขพื้นฐาน

> [!NOTE]
> บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> ใช้ Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 และ LangChain4j 1.24.1
> ทรานสปอร์ตนี้ `MODERN` ให้บริการคำขอ POST ที่เป็นอิสระต่อกันที่ `/mcp`.

บริการนี้มีการดำเนินการเครื่องคิดเลขพื้นฐานผ่าน Model Context Protocol (MCP) โดยใช้ Spring Boot ร่วมกับทรานสปอร์ต WebFlux Streamable HTTP ออกแบบมาเป็นตัวอย่างอย่างง่ายสำหรับผู้เริ่มต้นที่เรียนรู้เกี่ยวกับการนำ MCP ไปใช้งาน

ดูข้อมูลเพิ่มเติมได้ในเอกสารอ้างอิงของ [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## สิ่งที่คุณจะได้เรียนรู้

สร้างเซิร์ฟเวอร์เครื่องคิดเลขในเครื่อง ค้นหาเครื่องมือ และแยกความแตกต่างระหว่างการทดสอบโปรโตคอลแบบ
ออฟไลน์กับไคลเอ็นต์ที่ใช้โมเดล

## ข้อกำหนดเบื้องต้น

ทบทวนบทเรียน [เซิร์ฟเวอร์แรก](../../../01-first-server/README.md) และ
ติดตั้ง Java 25 ตัวครอบ Maven ที่ให้มาจะดาวน์โหลด Maven เมื่อต้องใช้
Inspector ต้องใช้ Node.js 26.14.0 ส่วนไคลเอ็นต์โมเดลที่เป็นตัวเลือกยังต้องใช้
การปรับใช้ Microsoft Foundry และข้อมูลรับรอง

## ภาพรวม

บริการนี้สาธิตสิ่งต่อไปนี้:
- รองรับทรานสปอร์ต Streamable HTTP ที่ (`/mcp` ปลายทาง)
- การลงทะเบียนเครื่องมือโดยอัตโนมัติด้วย `@Tool` คำอธิบายประกอบของ Spring AI
- ฟังก์ชันเครื่องคิดเลขพื้นฐาน:
  - การบวก การลบ การคูณ และการหาร
  - การคำนวณเลขยกกำลังและรากที่สอง
  - มอดุลัส (เศษ) และค่าสัมบูรณ์
  - ฟังก์ชันช่วยเหลือสำหรับคำอธิบายการดำเนินการ

## ใช้บริการ

บริการเปิดเผยปลายทาง API ต่อไปนี้ผ่านโปรโตคอล MCP:

- `add(a, b)`: บวกตัวเลขสองจำนวนเข้าด้วยกัน
- `subtract(a, b)`: ลบจำนวนที่สองออกจากจำนวนแรก
- `multiply(a, b)`: คูณตัวเลขสองจำนวน
- `divide(a, b)`: หารจำนวนแรกด้วยจำนวนที่สอง (โดยตรวจสอบกรณีหารด้วยศูนย์)
- `power(base, exponent)`: คำนวณเลขยกกำลังของจำนวน
- `squareRoot(number)`: คำนวณรากที่สอง (โดยตรวจสอบกรณีจำนวนติดลบ)
- `modulus(a, b)`: คำนวณเศษจากการหาร
- `absolute(number)`: คำนวณค่าสัมบูรณ์
- `help()`: รับข้อมูลเกี่ยวกับการดำเนินการที่มีให้ใช้งาน

## ไคลเอ็นต์ทดสอบ

มีไคลเอ็นต์ทดสอบอย่างง่ายรวมอยู่ใน `com.microsoft.mcp.sample.client` แพ็กเกจ คลาส `SDKClient` นี้สาธิตการดำเนินการต่าง ๆ ที่มีในบริการเครื่องคิดเลข

## ใช้ไคลเอ็นต์ LangChain4j

โปรเจกต์นี้มีตัวอย่างไคลเอ็นต์ LangChain4j อยู่ใน
`com.microsoft.mcp.sample.client.LangChain4jClient` ซึ่งสาธิตวิธี
ผสานรวมบริการเครื่องคิดเลขกับโมเดล Microsoft Foundry

### ข้อกำหนดเบื้องต้น

1. สร้างทรัพยากร Microsoft Foundry และปรับใช้โมเดลที่พร้อมใช้งาน เช่น
   `gpt-5.1`.
2. กำหนดปลายทางโมเดล คีย์ API และชื่อการปรับใช้:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   ใน PowerShell ให้ใช้:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. ตรวจสอบ
   [กำหนดการเลิกใช้งานโมเดล Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ก่อนเลือกการปรับใช้
4. ตรวจสอบให้แน่ใจว่าเซิร์ฟเวอร์เครื่องคิดเลขกำลังทำงานอยู่ที่ `localhost:8080`.

### เรียกใช้ไคลเอ็นต์ LangChain4j

ตัวอย่างนี้สาธิตสิ่งต่อไปนี้:
- การเชื่อมต่อกับเซิร์ฟเวอร์ MCP เครื่องคิดเลขผ่านทรานสปอร์ต Streamable HTTP (`http://localhost:8080/mcp`)
- การใช้ LangChain4j เพื่อสร้างแชตบอตที่ใช้ประโยชน์จากการดำเนินการของเครื่องคิดเลข
- การผสานรวมกับโมเดล Microsoft Foundry ที่ปรับใช้แล้ว

ไคลเอ็นต์ส่งตัวอย่างคำถามต่อไปนี้เพื่อสาธิตการทำงาน:
1. คำนวณผลรวมของตัวเลขสองจำนวน
2. หารากที่สองของจำนวน
3. รับข้อมูลช่วยเหลือเกี่ยวกับการดำเนินการของเครื่องคิดเลขที่มีให้ใช้งาน

เมื่อเซิร์ฟเวอร์ทำงานแล้ว ให้เปิดเทอร์มินัลที่สองในไดเรกทอรีโปรเจกต์นี้ แล้ว
เรียกใช้ไคลเอ็นต์ ไคลเอ็นต์อยู่ในซอร์สทดสอบ จึงต้องใช้
คลาสพาธสำหรับการทดสอบ:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

ใน PowerShell ให้ใช้:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

ตรวจสอบเอาต์พุตในคอนโซลเพื่อดูว่าโมเดลใช้เครื่องมือเครื่องคิดเลขอย่างไร
การตอบกลับขึ้นอยู่กับโมเดลที่ปรับใช้ ไคลเอ็นต์บันทึกคำขอและ
การตอบกลับ ดังนั้นอย่าแชร์บันทึกที่มีข้อมูลละเอียดอ่อน

### การกำหนดค่าโมเดล Microsoft Foundry

ไคลเอ็นต์ LangChain4j ใช้ปลายทางที่เข้ากันได้กับ Azure OpenAI v1 ซึ่งเปิดเผยโดย
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` ต้องตรงกับชื่อที่กำหนดให้โมเดลตอน
ปรับใช้ ซึ่งอาจแตกต่างจากชื่อโมเดลพื้นฐาน

## การพึ่งพา

โปรเจกต์นี้ต้องใช้การพึ่งพาหลักต่อไปนี้:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

เซิร์ฟเวอร์เปลี่ยนไปใช้ทรานสปอร์ต Streamable HTTP ใน `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## สร้างโปรเจกต์

สร้างโปรเจกต์โดยใช้ Maven:
```bash
./mvnw clean verify
```

บน Windows ให้เรียกใช้ `.\mvnw.cmd clean verify`. การทดสอบจะเริ่มพอร์ตลูปแบ็กแบบสุ่ม
และใช้ MCP Java SDK 2.2.0 กับ LangChain4j 1.24.1 เพื่อค้นหาและเรียกใช้
เครื่องมือเครื่องคิดเลขทุกตัว
ไม่จำเป็นต้องใช้ข้อมูลรับรองระบบคลาวด์ การเรียกใช้ Microsoft Foundry จริงยังเป็น
ขั้นตอนแยกต่างหากที่ต้องใช้ข้อมูลรับรอง

เซิร์ฟเวอร์ผูกกับ `127.0.0.1` และตรวจสอบส่วนหัว Host และ Origin เทียบกับ
รายการอนุญาตลูปแบ็ก แต่ละคำขอมีเวอร์ชันและความสามารถของตัวเอง

## เรียกใช้เซิร์ฟเวอร์

### ใช้ Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### ใช้ MCP Inspector

MCP Inspector เป็นเครื่องมือที่มีประโยชน์สำหรับโต้ตอบกับบริการ MCP หากต้องการใช้กับบริการเครื่องคิดเลขนี้:

1. **ติดตั้งและเรียกใช้ MCP Inspector** ในหน้าต่างเทอร์มินัลใหม่:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **เปิด UI เว็บ** โดยคลิก URL ที่แอปแสดง (โดยทั่วไปคือ http://localhost:6274)

3. **กำหนดค่าการเชื่อมต่อ**:
   - ตั้งค่าประเภททรานสปอร์ตเป็น "Streamable HTTP"
   - ตั้งค่า URL เป็นปลายทาง MCP ของเซิร์ฟเวอร์ที่กำลังทำงาน: `http://127.0.0.1:8080/mcp`
   - คลิก "Connect"

4. **ใช้เครื่องมือ**:
   - คลิก "List Tools" เพื่อดูการดำเนินการเครื่องคิดเลขที่มีให้ใช้งาน
   - เลือกเครื่องมือแล้วคลิก "Run Tool" เพื่อดำเนินการ

ภาพหน้าจอ Inspector v0.10.2 ในอดีตต่อไปนี้แสดงเฉพาะ `divide`
ผลลัพธ์ โดยทรานสปอร์ต SSE และ `/sse` URL ในภาพไม่ใช่การตั้งค่าปัจจุบันด้านบน

![Inspector รุ่นเก่าที่แสดงการหาร 1 ด้วย 2 พร้อมผลลัพธ์สำเร็จเป็น 0.50](../../../../../../translated_images/th/tool.c75a0b2380efcf1a.webp)

หากต้องการตรวจสอบ CLI ของโปรโตคอลปัจจุบันอย่างแน่นอน ให้ระบุยุคของโปรโตคอลอย่างชัดเจน:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

เครื่องมือจะแสดงผลลัพธ์เป็น `5.00 + 3.00 = 8.00`. หากระบุเป้าหมาย Inspector เอง ระบบจะใช้
ยุคโปรโตคอลที่เก่ากว่าเป็นค่าเริ่มต้น

### ใช้ Docker

โปรเจกต์นี้มี Dockerfile สำหรับการปรับใช้ในคอนเทนเนอร์:

1. **สร้างอิมเมจ Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **เรียกใช้คอนเทนเนอร์ Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

ขั้นตอนนี้จะ:
- สร้างอิมเมจ Docker แบบหลายขั้นตอนด้วย Maven 3.9.16 และ Eclipse Temurin 25
- สร้างอิมเมจคอนเทนเนอร์ที่ปรับให้เหมาะสม
- เปิดบริการที่พอร์ต 8080
- เริ่มบริการ MCP เครื่องคิดเลขภายในคอนเทนเนอร์

คุณเข้าถึงบริการได้ที่ `http://localhost:8080` เมื่อคอนเทนเนอร์ทำงานแล้ว
`SERVER_ADDRESS` อนุญาตให้ส่งต่อพอร์ตของคอนเทนเนอร์ ส่วนพอร์ตโฮสต์ที่เผยแพร่
ยังคงจำกัดเฉพาะลูปแบ็ก ตรวจสอบรายการอนุญาตและการอนุญาตก่อนนำไป
ปรับใช้ที่ไม่ใช่ในเครื่อง การเรียกใช้คอนเทนเนอร์แยกจากการทดสอบ Maven

## การแก้ไขปัญหา

### ปัญหาการเชื่อมต่อโมเดลที่พบบ่อย

1. **ข้อผิดพลาดในการยืนยันตัวตน**: ตรวจสอบว่า `AZURE_OPENAI_API_KEY` เป็นของ
   ทรัพยากรที่ระบุโดย `AZURE_OPENAI_ENDPOINT`.
2. **ไม่พบการปรับใช้**: ตรวจสอบว่า `AZURE_OPENAI_DEPLOYMENT` ตรงกันทุกประการกับ
   ชื่อการปรับใช้ใน Microsoft Foundry
3. **การจำกัดอัตรา**: ตรวจสอบโควตาของการปรับใช้ แล้วลองอีกครั้งหลังช่วงเวลาที่
   บริการระบุไว้
4. **ปฏิเสธการเชื่อมต่อกับเครื่องคิดเลข**: ตรวจสอบว่าเซิร์ฟเวอร์กำลังทำงานอยู่ที่พอร์ต
   8080. ไคลเอ็นต์ LangChain4j ใช้ `localhost`, ส่วนเซิร์ฟเวอร์รับฟังที่
   ลูปแบ็ก IPv4 (`127.0.0.1`). หาก `localhost` ชี้ไปยัง IPv6 ใน
   เครื่องของคุณ ให้กำหนดค่า Java ให้เลือกใช้ IPv4 ก่อนเริ่มไคลเอ็นต์ Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   ในเชลล์ POSIX ให้ใช้
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` แทน

ดูความช่วยเหลือเพิ่มเติมได้ในเอกสาร
[LangChain4j](https://github.com/langchain4j/langchain4j) และ
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## ตรวจสอบความเข้าใจ

การทดสอบในเครื่องที่ผ่านจำเป็นต้องมีการปรับใช้โมเดลที่ทำงานอยู่หรือไม่ ไม่จำเป็น การทดสอบ Maven
ใช้ฟิกซ์เจอร์ในเครื่อง ส่วนการเรียกใช้โมเดลจริงต้องใช้ข้อมูลรับรองและการปรับใช้แยกต่างหาก

## สรุป

เครื่องคิดเลขเปิดให้ใช้เครื่องมือเลขคณิตผ่าน Streamable HTTP ในเครื่อง การทดสอบแบบออฟไลน์
ทดสอบบริการ MCP แยกจากไคลเอ็นต์โมเดลที่เป็นตัวเลือก

## ขั้นตอนถัดไป

เรียนรู้ต่อด้วย [ไคลเอ็นต์ตัวแรกของคุณ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
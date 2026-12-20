# เริ่มต้นใช้งาน MCP

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ระดับเริ่มต้น **เวลาที่คาดว่าจะใช้:** 45–90 นาที ไม่รวมการตั้งค่า
**ข้อกำหนดเบื้องต้น:** [แนวคิดพื้นฐาน](../../01-CoreConcepts/README.md) และพื้นฐานการ
เขียนโปรแกรมด้วยภาษาที่คุณเลือก

**เส้นทางการเรียนรู้:** [ก่อนหน้า: แนวคิดพื้นฐาน](../../01-CoreConcepts/README.md) |
[ถัดไป: สร้างไคลเอนต์](../02-client/README.md).

ยินดีต้อนรับสู่ก้าวแรกของคุณกับ Model Context Protocol (MCP)! ไม่ว่าคุณจะเพิ่งเริ่มใช้ MCP หรือต้องการเพิ่มพูนความเข้าใจ คู่มือนี้จะแนะนำขั้นตอนสำคัญในการตั้งค่าและพัฒนา คุณจะได้เรียนรู้ว่า MCP ช่วยให้โมเดล AI ผสานรวมกับแอปพลิเคชันได้อย่างราบรื่นอย่างไร และเรียนรู้วิธีเตรียมสภาพแวดล้อมให้พร้อมสำหรับสร้างและทดสอบโซลูชันที่ขับเคลื่อนด้วย MCP อย่างรวดเร็ว

> สรุปสั้น ๆ: หากคุณสร้างแอป AI คุณย่อมทราบว่าสามารถเพิ่มเครื่องมือและทรัพยากรอื่น ๆ ให้กับ LLM ของคุณได้ (โมเดลภาษาขนาดใหญ่)เพื่อให้ LLM มีความรู้มากขึ้น อย่างไรก็ตาม หากคุณวางเครื่องมือและทรัพยากรเหล่านั้นไว้บนเซิร์ฟเวอร์ แอปและความสามารถของเซิร์ฟเวอร์ก็จะพร้อมให้ไคลเอนต์ใด ๆ ใช้งานได้/โดยไม่ต้องมี LLM

## ภาพรวม

บทเรียนนี้จะแนะนำวิธีสร้างและทดสอบเซิร์ฟเวอร์ MCP พื้นฐาน
บทเรียนถัดไปจะแนะนำไคลเอนต์ที่เชื่อมต่อกับเซิร์ฟเวอร์ดังกล่าว

Model Context Protocol (MCP) เป็นโปรโตคอลแบบเปิดที่กำหนดมาตรฐานให้แอปพลิเคชันส่งบริบทไปยัง LLM ลองนึกภาพว่า MCP เป็นพอร์ต USB-C สำหรับแอปพลิเคชัน AI ซึ่งมอบวิธีมาตรฐานในการเชื่อมต่อโมเดล AI กับแหล่งข้อมูลและเครื่องมือต่าง ๆ

## วัตถุประสงค์การเรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- ตั้งค่าสภาพแวดล้อมการพัฒนา MCP ด้วยภาษา C#, Java, Python, TypeScript และ Rust
- สร้างเซิร์ฟเวอร์ MCP ภายในเครื่อง พร้อมเครื่องมือและทรัพยากรเฉพาะภาษา
- ทดสอบเซิร์ฟเวอร์และแก้ไขปัญหาการตั้งค่าที่พบบ่อย

## การตั้งค่าสภาพแวดล้อม MCP

ก่อนเริ่มทำงานกับ MCP สิ่งสำคัญคือการเตรียมสภาพแวดล้อมการพัฒนาและทำความเข้าใจกระบวนการทำงานพื้นฐาน ส่วนนี้จะแนะนำขั้นตอนการตั้งค่าเบื้องต้นเพื่อให้คุณเริ่มต้นใช้งาน MCP ได้อย่างราบรื่น

### ข้อกำหนดเบื้องต้น

ก่อนเริ่มพัฒนา MCP โปรดตรวจสอบว่าคุณมีสิ่งต่อไปนี้:

- **สภาพแวดล้อมการพัฒนา**: สำหรับภาษาที่คุณเลือก (C#, Java, Python, TypeScript หรือ Rust)
- **IDE/โปรแกรมแก้ไขโค้ด**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm หรือโปรแกรมแก้ไขโค้ดสมัยใหม่อื่น ๆ
- **ตัวจัดการแพ็กเกจ**: NuGet, Maven/Gradle, pip, npm/yarn หรือ Cargo
- **คีย์ API**: ไม่จำเป็นสำหรับเซิร์ฟเวอร์ภายในเครื่อง ตัวอย่างที่เรียกใช้บริการ AI
  อาจต้องใช้คีย์ โปรดอย่าคอมมิตคีย์ลงในระบบควบคุมซอร์สโค้ด

## โครงสร้างเซิร์ฟเวอร์ MCP พื้นฐาน

โดยทั่วไปเซิร์ฟเวอร์ MCP จะประกอบด้วย:

- **การกำหนดค่าเซิร์ฟเวอร์**: การตั้งค่าพอร์ต การตรวจสอบสิทธิ์ และการตั้งค่าอื่น ๆ
- **ทรัพยากร**: ข้อมูลและบริบทที่ LLM นำไปใช้ได้
- **เครื่องมือ**: ฟังก์ชันที่โมเดลสามารถเรียกใช้ได้
- **พรอมป์ต์**: แม่แบบสำหรับสร้างหรือจัดโครงสร้างข้อความ

ในแบบฝึกหัดนี้ คุณจะสร้างเซิร์ฟเวอร์ ลงทะเบียนเครื่องมือ และเริ่มเซิร์ฟเวอร์เพื่อ
จัดการคำขอ ตัวอย่าง TypeScript ยังลงทะเบียนทรัพยากรคำทักทาย
และพรอมป์ต์สำหรับตรวจทานโค้ดด้วย

### ตัวอย่างลักษณะของคำขอและคำตอบ

SDK จะสร้างซอง JSON-RPC ให้คุณ แต่การรู้จักรูปแบบนี้ก็มีประโยชน์
เมื่ออ่านบันทึกหรือร่องรอยจาก Inspector ต่อไปนี้คือตัวอย่าง `tools/call` คำขอสำหรับ
`add` เครื่องมือที่คุณจะสร้าง ตามด้วยผลลัพธ์ รูปแบบนี้ตรงกับ
บทถอดเสียงการสื่อสาร [ที่ใช้ร่วมกันของหลักสูตร](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json).

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| ฟิลด์ | ความหมาย |
| --- | --- |
| `jsonrpc`, `id` | กรอบข้อความ JSON-RPC 2.0 คำตอบจะส่งค่า `id` เดิมของคำขอกลับมา เพื่อให้ไคลเอนต์จับคู่ได้ การลองใหม่จะใช้ค่าใหม่ `id`. |
| `method`, `params.name`, `params.arguments` | สิ่งที่ต้องทำ: เรียกใช้เครื่องมือ `add` ด้วยอาร์กิวเมนต์เหล่านี้ |
| `_meta` › `protocolVersion` | จำเป็นสำหรับทุกคำขอ เซิร์ฟเวอร์จะตอบกลับด้วย `-32022` หากไม่รองรับเวอร์ชันดังกล่าว |
| `_meta` › `clientCapabilities` | จำเป็นสำหรับทุกคำขอ แม้จะไม่มีข้อมูลก็ตาม เซิร์ฟเวอร์ MUST NOT อนุมานความสามารถจากคำขอก่อนหน้า |
| `_meta` › `clientInfo` | ไม่บังคับ ไคลเอนต์ SHOULD ส่งค่านี้ โดยเป็นข้อมูลที่รายงานเองและไม่ได้รับการตรวจสอบ ดังนั้นเซิร์ฟเวอร์ SHOULD NOT ใช้ค่านี้ในการตัดสินใจด้านความปลอดภัย ข้อมูลรับรองจะส่งผ่านช่องทางการขนส่ง เช่น `Authorization` ส่วนหัว ไม่ใช่ที่นี่ |
| `result.resultType` | จำเป็นในผลลัพธ์ของ 2026-07-28 `complete` หมายความว่านี่คือคำตอบสุดท้าย |
| `result.content` | ผลลัพธ์จากเครื่องมือ การเรียกใช้เครื่องมือที่ล้มเหลวก็ยังถือเป็นผลลัพธ์ โดยมี `isError: true`. |
| `result._meta` › `serverInfo` | ไม่บังคับ เซิร์ฟเวอร์ SHOULD ส่งค่านี้ โดยเป็นข้อมูลที่รายงานเองเช่นเดียวกับ `clientInfo`. |

ไม่มี `initialize` การจับมือก่อนคำขอนี้ และไม่มี ID เซสชัน แต่ละ
คำขอจะมีเวอร์ชันและความสามารถของตัวเอง เมื่อใช้ HTTP ค่าเดียวกัน
จะถูกทำสำเนาไว้ในส่วนหัว `Mcp-Method`, `Mcp-Name`และ `MCP-Protocol-Version`
ซึ่งคุณจะได้เรียนรู้ใน [การสตรีม HTTP](../06-http-streaming/README.md).
ดูรายการฟิลด์ต่อคำขอทั้งหมดได้ที่
[ฟิลด์ทั่วไป: `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## การทดสอบและการแก้ไขข้อบกพร่อง

ก่อนเริ่มทดสอบเซิร์ฟเวอร์ MCP สิ่งสำคัญคือการทำความเข้าใจเครื่องมือที่มีให้ใช้และแนวทางปฏิบัติที่ดีที่สุดในการแก้ไขข้อบกพร่อง การทดสอบอย่างมีประสิทธิภาพช่วยให้มั่นใจว่าเซิร์ฟเวอร์ทำงานตามที่คาดไว้ และช่วยให้คุณค้นหาและแก้ไขปัญหาได้อย่างรวดเร็ว ส่วนต่อไปนี้จะแนะนำแนวทางที่แนะนำสำหรับตรวจสอบการติดตั้งใช้งาน MCP ของคุณ

MCP มีเครื่องมือที่ช่วยให้คุณทดสอบและแก้ไขข้อบกพร่องของเซิร์ฟเวอร์ได้:

- **เครื่องมือ Inspector**, อินเทอร์เฟซแบบกราฟิกนี้ช่วยให้คุณเชื่อมต่อกับเซิร์ฟเวอร์และทดสอบเครื่องมือ พรอมป์ต์ และทรัพยากรได้
- **curl**, คุณยังสามารถเชื่อมต่อกับเซิร์ฟเวอร์โดยใช้เครื่องมือบรรทัดคำสั่งอย่าง curl หรือไคลเอนต์อื่น ๆ ที่สร้างและเรียกใช้คำสั่ง HTTP ได้

### การใช้ MCP Inspector

เครื่องมือ [MCP Inspector](https://github.com/modelcontextprotocol/inspector) เป็นเครื่องมือทดสอบแบบภาพที่ช่วยให้คุณทำสิ่งต่อไปนี้ได้:

1. **ค้นหาความสามารถของเซิร์ฟเวอร์**: ตรวจหารีซอร์ส เครื่องมือ และพรอมป์ต์ที่พร้อมใช้งานโดยอัตโนมัติ
2. **ทดสอบการทำงานของเครื่องมือ**: ลองใช้พารามิเตอร์ต่าง ๆ และดูการตอบกลับแบบเรียลไทม์
3. **ดูข้อมูลเมตาของเซิร์ฟเวอร์**: ตรวจสอบข้อมูลเซิร์ฟเวอร์ สคีมา และการกำหนดค่า

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

เรียกใช้คำสั่งนี้จากโซลูชัน [TypeScript ที่สร้างไว้](./solution/typescript/README.md).
เลือกยุคโปรโตคอลสมัยใหม่ใน Inspector จากนั้นเชื่อมต่อกับเซิร์ฟเวอร์และ
แสดงรายการเครื่องมือ หากไม่มีเวอร์ชัน 2.18.0 ในรีจิสทรี npm ของคุณ โปรดดู
บทเรียน [Inspector](../13-mcp-inspector/README.md#installation) สำหรับ
ทางเลือกของรุ่นเผยแพร่อย่างเป็นทางการ

ภาพหน้าจอ Inspector 0.8.0 รุ่นเก่านี้แสดงเซิร์ฟเวอร์ stdio ที่เชื่อมต่ออยู่:
ตัวบ่งชี้ **เชื่อมต่อแล้ว** สีเขียวปรากฏให้เห็น รูปแบบและแท็บของหน้านี้ไม่ใช่
ข้อมูลอ้างอิงสำหรับ Inspector 2.18.0

![Inspector 0.8.0 แสดงเซิร์ฟเวอร์ stdio ที่เชื่อมต่ออยู่และตัวบ่งชี้เชื่อมต่อแล้วสีเขียว](../../../../translated_images/th/connected.73d1e042c24075d3.webp)

## ปัญหาการตั้งค่าที่พบบ่อยและวิธีแก้ไข

| ปัญหา | วิธีแก้ไขที่เป็นไปได้ |
|-------|-------------------|
| การเชื่อมต่อถูกปฏิเสธ | ตรวจสอบว่าเซิร์ฟเวอร์กำลังทำงานและพอร์ตถูกต้อง |
| ข้อผิดพลาดในการเรียกใช้เครื่องมือ | ตรวจสอบการตรวจสอบพารามิเตอร์และการจัดการข้อผิดพลาด |
| การตรวจสอบสิทธิ์ล้มเหลว | ตรวจสอบคีย์ API และสิทธิ์ |
| ข้อผิดพลาดในการตรวจสอบสคีมา | ตรวจสอบว่าพารามิเตอร์ตรงกับสคีมาที่กำหนดไว้ |
| เซิร์ฟเวอร์ไม่เริ่มทำงาน | ตรวจสอบว่าพอร์ตขัดแย้งกันหรือมีการพึ่งพาที่ขาดหายไปหรือไม่ |
| ข้อผิดพลาด CORS | กำหนดค่าส่วนหัว CORS ให้เหมาะสมสำหรับคำขอข้ามแหล่งที่มา |
| ปัญหาการตรวจสอบสิทธิ์ | ตรวจสอบความถูกต้องของโทเค็นและสิทธิ์ |

## การพัฒนาภายในเครื่อง

สำหรับการพัฒนาภายในเครื่อง ไคลเอนต์สามารถเริ่มเซิร์ฟเวอร์เป็นโพรเซสย่อยและ
แลกเปลี่ยนข้อความผ่านอินพุตและเอาต์พุตมาตรฐาน (stdio)ได้ โดย
[โซลูชัน TypeScript](./solution/typescript/README.md) อธิบายวิธีสร้าง
และเรียกใช้เซิร์ฟเวอร์ เซิร์ฟเวอร์จะรอรับข้อความ MCP บน stdin และไม่เปิดพอร์ต HTTP
อย่าพยายามเชื่อมต่อกับเซิร์ฟเวอร์นี้ด้วย URL ของเบราว์เซอร์

## สร้างเซิร์ฟเวอร์ MCP เครื่องแรกของคุณ

เราได้กล่าวถึง [แนวคิดพื้นฐาน](../../01-CoreConcepts/README.md) ในบทเรียนก่อนหน้าแล้ว ตอนนี้ถึงเวลานำความรู้นั้นมาใช้จริง

### เซิร์ฟเวอร์ทำอะไรได้บ้าง

ก่อนเริ่มเขียนโค้ด มาทบทวนกันสักนิดว่าเซิร์ฟเวอร์ทำอะไรได้บ้าง:

ตัวอย่างเช่น เซิร์ฟเวอร์ MCP สามารถทำสิ่งต่อไปนี้ได้:

- เข้าถึงไฟล์และฐานข้อมูลภายในเครื่อง
- เชื่อมต่อกับ API ระยะไกล
- ดำเนินการคำนวณ
- ผสานการทำงานกับเครื่องมือและบริการอื่น ๆ
- จัดเตรียมส่วนติดต่อผู้ใช้สำหรับการโต้ตอบ

ยอดเยี่ยม ตอนนี้เรารู้แล้วว่าเซิร์ฟเวอร์ทำอะไรได้บ้าง มาเริ่มเขียนโค้ดกัน

## แบบฝึกหัด: สร้างเซิร์ฟเวอร์

เลือกหนึ่งภาษาและทำตามหัวข้อของภาษานั้นในแต่ละขั้นตอน หากต้องการสร้างเซิร์ฟเวอร์:

- ติดตั้ง MCP SDK
- สร้างโปรเจ็กต์และจัดเตรียมโครงสร้างโปรเจ็กต์
- เขียนโค้ดเซิร์ฟเวอร์
- ทดสอบเซิร์ฟเวอร์

### -1- สร้างโปรเจ็กต์

#### TypeScript

ใช้ [โซลูชัน TypeScript](solution/typescript/README.md)ที่เช็กอินไว้ หรือสร้างโปรเจ็กต์ ES module ใหม่:

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

สำหรับ Java ให้สร้างโปรเจ็กต์ Spring Boot:

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

แตกไฟล์ zip:

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

เพิ่มการกำหนดค่าฉบับสมบูรณ์ต่อไปนี้ลงในไฟล์ *pom.xml* ของคุณ:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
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

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

ตัวอย่างที่เช็กอินไว้ใช้ Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 และ Java 25 ไม่จำเป็นต้องใช้รีโพซิทอรี snapshot หรือ milestone

เลือกโปรโตคอลสมัยใหม่แบบทำงานได้ในตัว ซึ่งให้บริการที่ `/mcp`และอยู่ใน
*src/main/resources/application.properties*. อย่าพึ่งพาค่าเริ่มต้นของทรานสปอร์ต
หรือใช้โหมด Streamable HTTP แบบเดิมที่อิงเซสชันแทน:

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

สำหรับเซิร์ฟเวอร์ HTTP ภายในเครื่อง ให้คัดลอกไฟล์ที่เช็กอินไว้
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
ไปยังเส้นทางแพ็กเกจเดียวกันในโปรเจ็กต์ของคุณ ไฟล์นี้จะตรวจสอบส่วนหัว Host และ Origin
เพื่ออนุญาตการเข้าถึงแบบ loopback เซิร์ฟเวอร์นี้เป็นตัวอย่างภายในเครื่อง ไม่ใช่การติดตั้งใช้งาน
สำหรับการใช้งานจากระยะไกลที่มีการรักษาความปลอดภัย

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- เพิ่มการพึ่งพา

เมื่อสร้างโปรเจ็กต์แล้ว ต่อไปให้เพิ่มการพึ่งพา:

#### TypeScript

ใช้ Node.js 26.14.0 LTS ติดตั้ง SDK แบบแยกแพ็กเกจ ไม่ใช่แพ็กเกจแบบรวมรุ่นเก่า:

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

บน macOS หรือ Linux ให้เปิดใช้งานสภาพแวดล้อมด้วยคำสั่ง `source venv/bin/activate`
แทน

#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- สร้างไฟล์โปรเจ็กต์

#### TypeScript

แพ็กเกจ [โซลูชัน](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) มีไฟล์ lock และสคริปต์สร้างบิลด์ที่ทำซ้ำได้ ให้ใช้สคริปต์ `tsconfig.json`สร้าง `src/index.ts`และสร้างบิลด์ด้วย `npm run build`.

#### Python

สร้างไฟล์ชื่อ *server.py* ในโปรแกรมแก้ไขโค้ดของคุณ

#### .NET

ติดตั้งแพ็กเกจ NuGet ที่จำเป็น (บทเรียนนี้ใช้ .NET 10 SDK):

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

สำหรับโปรเจ็กต์ Java Spring Boot โครงสร้างโปรเจ็กต์จะถูกสร้างขึ้นโดยอัตโนมัติ

#### Rust

สำหรับ Rust ไฟล์ *src/main.rs* จะถูกสร้างขึ้นโดยค่าเริ่มต้นเมื่อคุณเรียกใช้ `cargo init`เปิดไฟล์และลบโค้ดเริ่มต้นออก

### -4- สร้างโค้ดเซิร์ฟเวอร์

#### TypeScript

นำเข้าเซิร์ฟเวอร์สมัยใหม่และจุดเริ่มต้นสำหรับให้บริการ ลงทะเบียนส่วนต่าง ๆ ใน factory ส่วนจุดเริ่มต้นสำหรับให้บริการจะเพิ่มการค้นหา ข้อมูลเมตาต่อคำขอ และฟิลด์ผลลัพธ์บนสายสื่อสาร

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

สำหรับ Java ให้สร้างคอมโพเนนต์หลักของเซิร์ฟเวอร์ ก่อนอื่นให้แก้ไขคลาสแอปพลิเคชันหลัก:

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java*:

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

สร้างบริการเครื่องคิดเลข *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java*:

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>คอมโพเนนต์วินิจฉัยของ Java (ไม่บังคับ)</summary>

ส่วนเพิ่มเติมเหล่านี้ไม่ได้ทำให้เซิร์ฟเวอร์ปลอดภัย
สำหรับใช้งานจริง การติดตั้งใช้งานจากระยะไกลต้องมีมาตรการควบคุมเพิ่มเติม

สร้างการกำหนดค่าการเริ่มต้น *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java*:

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

สร้าง health controller *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java*:

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

สร้างตัวจัดการข้อยกเว้น *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java*:

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

สร้างแบนเนอร์ที่กำหนดเอง *src/main/resources/banner.txt*:

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

เพิ่มโค้ดต่อไปนี้ไว้ที่ด้านบนของ *src/main.rs* ไฟล์นี้ ซึ่งจะนำเข้าไลบรารีและโมดูลที่จำเป็นสำหรับเซิร์ฟเวอร์ MCP ของคุณ

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

เซิร์ฟเวอร์เครื่องคิดเลขจะเป็นแบบเรียบง่าย โดยสามารถบวกตัวเลขสองจำนวนเข้าด้วยกันได้ มาสร้าง struct เพื่อแทนคำขอเครื่องคิดเลขกัน

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

จากนั้นสร้าง struct เพื่อแทนเซิร์ฟเวอร์เครื่องคิดเลข struct นี้จะเก็บตัวกำหนดเส้นทางเครื่องมือ ซึ่งใช้ลงทะเบียนเครื่องมือต่าง ๆ

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

ตอนนี้เราสามารถนำ `Calculator` struct มาใช้สร้างอินสแตนซ์ใหม่ของเซิร์ฟเวอร์ และติดตั้งตัวจัดการเซิร์ฟเวอร์เพื่อแสดงข้อมูลเกี่ยวกับเซิร์ฟเวอร์ได้

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

สุดท้าย เราต้องติดตั้งฟังก์ชันหลักเพื่อเริ่มเซิร์ฟเวอร์ ฟังก์ชันนี้จะสร้างอินสแตนซ์ของ `Calculator` struct และให้บริการผ่านอินพุตมาตรฐาน/เอาต์พุต

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

ตอนนี้เซิร์ฟเวอร์พร้อมแสดงข้อมูลพื้นฐานเกี่ยวกับตัวเองแล้ว ต่อไปเราจะเพิ่มเครื่องมือสำหรับดำเนินการบวก

### -5- การเพิ่มเครื่องมือและทรัพยากร

เพิ่มเครื่องมือและทรัพยากรโดยเพิ่มโค้ดต่อไปนี้:

#### TypeScript

ภายใน factory ให้ลงทะเบียนเครื่องมือที่มีสคีมาครบถ้วนและเทมเพลตทรัพยากร:

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

ผลลัพธ์ของเครื่องมือมี `content`; ผลลัพธ์ของทรัพยากรมี `contents`. SDK จะเพิ่ม `resultType: "complete"` ที่ขอบเขตการรับส่งข้อมูล

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

ในโค้ดก่อนหน้านี้ เราได้ดำเนินการดังนี้:

- กำหนดเครื่องมือ `add` ที่รับพารามิเตอร์ `a` และ `b`ซึ่งเป็นจำนวนเต็มทั้งคู่
- สร้างทรัพยากรชื่อ `greeting` ที่รับพารามิเตอร์ `name`.

#### .NET

เพิ่มโค้ดนี้ลงในไฟล์ Program.cs ของคุณ:

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

เครื่องมือถูกสร้างไว้แล้วในขั้นตอนก่อนหน้า

#### Rust

เพิ่มเครื่องมือใหม่ภายในบล็อก `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- โค้ดฉบับสมบูรณ์

มาเพิ่มโค้ดส่วนสุดท้ายที่จำเป็นเพื่อเริ่มเซิร์ฟเวอร์กัน:

#### TypeScript

ให้บริการ factory แทนการเชื่อมต่อแบบเดิมที่ต่อสายด้วยตนเอง เติม `src/index.ts`:

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

สร้างไฟล์ Program.cs ที่มีเนื้อหาต่อไปนี้:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

คลาสแอปพลิเคชันฉบับสมบูรณ์ของคุณควรมีลักษณะดังนี้:

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

โค้ดฉบับสมบูรณ์ของเซิร์ฟเวอร์ Rust ควรมีลักษณะดังนี้:

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- ทดสอบเซิร์ฟเวอร์

เริ่มเซิร์ฟเวอร์ด้วยคำสั่งต่อไปนี้:

#### TypeScript

บิลด์ก่อนเชื่อมต่อไคลเอ็นต์:

```sh
npm run build
```

`npm start` รอรับ JSON-RPC ผ่าน stdin โดยปกติไคลเอ็นต์หรือ Inspector จะเริ่มกระบวนการนี้ให้เอง

#### Python

```sh
mcp run server.py
```

เซิร์ฟเวอร์รอรับไคลเอ็นต์ผ่าน stdio หยุดการทำงานด้วย Ctrl+C ก่อนเริ่ม
Inspector ซึ่งจะเริ่มกระบวนการเซิร์ฟเวอร์ของตัวเอง

#### .NET

จากไดเรกทอรีโปรเจกต์:

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

เรียกใช้คำสั่งต่อไปนี้เพื่อจัดรูปแบบและเรียกใช้เซิร์ฟเวอร์:

```sh
cargo fmt
cargo run
```

### -8- เรียกใช้ผ่าน Inspector

Inspector เป็นเครื่องมือที่ยอดเยี่ยม ซึ่งสามารถเริ่มเซิร์ฟเวอร์และให้คุณโต้ตอบกับเซิร์ฟเวอร์เพื่อทดสอบการทำงานได้ มาเริ่มใช้งานกัน:

> [!NOTE]
> ข้อความในช่อง "command" อาจแตกต่างออกไป เพราะช่องนี้มีคำสั่งสำหรับเรียกใช้เซิร์ฟเวอร์ด้วย runtime ที่คุณใช้โดยเฉพาะ/

#### TypeScript

เรียกใช้ Inspector 2.18.0 โดยเปิดใช้การค้นหาแบบสมัยใหม่:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

เลือกยุคของโปรโตคอล **สมัยใหม่** ใน UI ของ Inspector ด้วย ไคลเอ็นต์ต้องกำหนดค่า `2026-07-28`; ค่าเริ่มต้นของไคลเอ็นต์ SDK คือแบบเดิม

#### Python

จากไดเรกทอรีที่มี `server.py`ให้เริ่ม Inspector เวอร์ชันที่กำหนดไว้:

```sh
npx @modelcontextprotocol/inspector@2.18.0 mcp run server.py
```

หากคุณใช้เครื่องมือหรือ IDE ที่ให้กำหนดคำสั่งและอาร์กิวเมนต์สำหรับเรียกใช้สคริปต์ได้ 
อย่าลืมตั้งค่า `python` ในช่อง `Command` และกำหนด `server.py` เป็น `Arguments`เพื่อให้สคริปต์ทำงานได้อย่างถูกต้อง

#### .NET

จากไดเรกทอรีโปรเจกต์:

```sh
npx @modelcontextprotocol/inspector@2.18.0 dotnet run
```

#### Java

ตรวจสอบว่าเซิร์ฟเวอร์เครื่องคิดเลขกำลังทำงานอยู่ จากนั้นเริ่ม Inspector:

```cmd
npx @modelcontextprotocol/inspector@2.18.0
```

ในอินเทอร์เฟซเว็บของ Inspector:

1. เลือก "Streamable HTTP" เป็นประเภทการขนส่ง
2. ตั้งค่า URL เป็น: `http://127.0.0.1:8080/mcp`
3. คลิก "Connect"

ภาพหน้าจอ Inspector 0.10.2 รุ่นเก่าต่อไปนี้แสดงผลลัพธ์ของเครื่องมือ โดย
แสดงการขนส่ง HTTP+SSE ที่เลิกใช้แล้ว ไม่ใช่การตั้งค่า Java ปัจจุบันด้านบน

![Inspector 0.10.2 แสดงผลลัพธ์การหารผ่าน HTTP+SSE แบบเดิม](../../../../translated_images/th/tool.163d33e3ee307e20.webp)

จากนั้นโต้ตอบกับเซิร์ฟเวอร์

ภาพหน้าจอสองภาพถัดไปแสดง Inspector 0.8.0 กับเซิร์ฟเวอร์ stdio คนละตัว
ภาพเหล่านี้แสดงเฉพาะสถานะการเชื่อมต่อ ไม่ใช่การกำหนดค่า Java หรือ
เลย์เอาต์ Inspector ปัจจุบัน

![Inspector 0.8.0 แสดงเซิร์ฟเวอร์ stdio ที่ไม่ได้เชื่อมต่อและปุ่ม Connect](../../../../translated_images/th/connect.141db0b2bd05f096.webp)

1. เชื่อมต่อกับเซิร์ฟเวอร์ ภาพหน้าจอรุ่นเก่าด้านล่างแสดงสถานะสีเขียว
   **เชื่อมต่อแล้ว** ตัวบ่งชี้สถานะ

   ![Inspector 0.8.0 แสดงเซิร์ฟเวอร์ stdio ที่เชื่อมต่อแล้วและตัวบ่งชี้ Connected สีเขียว](../../../../translated_images/th/connected.73d1e042c24075d3.webp)

1. เลือก **เครื่องมือ**, เพื่อแสดงรายการเครื่องมือ ให้เลือก `add`และกรอกค่าพารามิเตอร์

   ภาพหน้าจอ stdio รุ่นเก่าด้านล่างแสดงผลลัพธ์ `add` :

   ![Inspector 0.8.0 แสดงอินพุตการบวก 7 และ 9 พร้อมผลลัพธ์ 16](../../../../translated_images/th/ran-tool.a5a6ee878c1369ec.webp)

ยินดีด้วย คุณสร้างและเรียกใช้เซิร์ฟเวอร์ตัวแรกได้สำเร็จแล้ว!

#### Rust

หากต้องการเรียกใช้เซิร์ฟเวอร์ Rust ด้วย MCP Inspector CLI ให้ใช้คำสั่งต่อไปนี้:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK อย่างเป็นทางการ

MCP มี SDK อย่างเป็นทางการสำหรับภาษาต่าง ๆ ดังนี้:

- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - ดูแลร่วมกับ Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - ดูแลร่วมกับ Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - การติดตั้งใช้งาน TypeScript อย่างเป็นทางการ
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - การติดตั้งใช้งาน Python อย่างเป็นทางการ
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - การติดตั้งใช้งาน Kotlin อย่างเป็นทางการ
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - ดูแลร่วมกับ Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - การติดตั้งใช้งาน Rust อย่างเป็นทางการ

## ประเด็นสำคัญ

- การตั้งค่าสภาพแวดล้อมสำหรับพัฒนา MCP ทำได้ง่ายด้วย SDK เฉพาะภาษา
- การสร้างเซิร์ฟเวอร์ MCP เกี่ยวข้องกับการสร้างและลงทะเบียนเครื่องมือที่มีสคีมาชัดเจน
- การทดสอบและการดีบักเป็นสิ่งจำเป็นเพื่อให้การติดตั้งใช้งาน MCP เชื่อถือได้

## ทดสอบความเข้าใจของคุณ

จะเกิดอะไรขึ้นเมื่อไคลเอ็นต์เรียกใช้เครื่องมือของเซิร์ฟเวอร์ เซิร์ฟเวอร์จะเรียกใช้ตัวจัดการ
เครื่องมือและส่งผลลัพธ์กลับไปยังไคลเอ็นต์ ตัวจัดการที่ปลอดภัยต้องตรวจสอบ
อินพุตของตน

## ตัวอย่าง

- [เครื่องคิดเลข Java](../samples/java/calculator/README.md)
- [เครื่องคิดเลข .NET](../../../../03-GettingStarted/samples/csharp)
- [เครื่องคิดเลข JavaScript](../samples/javascript/README.md)
- [เครื่องคิดเลข TypeScript](../samples/typescript/README.md)
- [เครื่องคิดเลข Python](../../../../03-GettingStarted/samples/python)
- [เครื่องคิดเลข Rust](../../../../03-GettingStarted/samples/rust)

## งานที่มอบหมาย

สร้างเซิร์ฟเวอร์ MCP อย่างง่ายที่มีเครื่องมือตามที่คุณเลือก:

1. ติดตั้งใช้งานเครื่องมือด้วยภาษาที่คุณต้องการ (.NET, Java, Python, TypeScript หรือ Rust).
2. กำหนดพารามิเตอร์อินพุตและค่าที่ส่งกลับ
3. เรียกใช้เครื่องมือ Inspector เพื่อตรวจสอบว่าเซิร์ฟเวอร์ทำงานตามที่ต้องการ
4. ทดสอบการติดตั้งใช้งานด้วยอินพุตหลายรูปแบบ

## วิธีแก้

[วิธีแก้](./solution/README.md)

## แหล่งข้อมูลเพิ่มเติม

- [สร้างเอเจนต์โดยใช้ Model Context Protocol บน Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## ขั้นตอนถัดไป

ถัดไป: [เริ่มต้นใช้งานไคลเอ็นต์ MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
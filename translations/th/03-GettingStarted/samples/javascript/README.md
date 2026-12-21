# ตัวอย่างเครื่องคิดเลข JavaScript

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เครื่องคิดเลขนี้ใช้ modular SDK 2.4.0 และ stdio แบบสมัยใหม่ต่อคำขอ ข้อความเริ่มต้น
จะส่งไปยัง stderr ส่วน stdout จะสงวนไว้สำหรับข้อความ MCP JSON-RPC ใช้
Node.js 26.14.0 LTS

ตัวอย่างเสริมนี้ประกอบบทเรียน [เซิร์ฟเวอร์แรกของคุณ](../../01-first-server/README.md).
ตัวอย่างนี้เปิดให้เครื่องมือไคลเอ็นต์ MCP ในเครื่องเรียกใช้เครื่องมือคำนวณเลขคณิตได้ โดยไม่ต้องใช้บริการ AI หรือคีย์ API

## สิ่งที่คุณจะได้เรียนรู้

เรียกใช้และทดสอบเครื่องคิดเลขในเครื่องที่เปิดให้เรียกใช้เครื่องมือคำนวณเลขคณิตผ่าน stdio

## ข้อกำหนดเบื้องต้น

ทบทวนบทเรียนเซิร์ฟเวอร์แรกด้านบน และใช้ Node.js 26.14.0 LTS
Stdio หมายถึงอินพุตและเอาต์พุตมาตรฐาน เซิร์ฟเวอร์รับคำขอจาก
ไคลเอ็นต์ในเครื่องผ่านสตรีมเหล่านั้น

นี่คือการติดตั้งใช้งานเครื่องคิดเลขใน [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## ติดตั้ง

จาก `03-GettingStarted/samples/javascript`ให้เรียกใช้:

```bash
npm install
```

## เรียกใช้

```bash
npm start
```

เซิร์ฟเวอร์รอรับข้อความ MCP ผ่านอินพุตมาตรฐาน ไม่ใช่เว็บเซิร์ฟเวอร์
กด Ctrl+C เพื่อหยุดการทำงาน โฮสต์ MCP ที่เข้ากันได้ต้องเรียกใช้เซิร์ฟเวอร์นี้เป็นโปรเซสย่อย

## ทดสอบ

เรียกใช้การทดสอบพื้นฐานของ stdio ในเครื่อง ซึ่งจะเริ่มเซิร์ฟเวอร์ แสดงรายการและเรียกใช้เครื่องมือเครื่องคิดเลขทุกตัว
และตรวจสอบการหารด้วยศูนย์:

```bash
npm test
```

การทดสอบนี้ตรวจสอบการค้นพบเครื่องมือ การดำเนินการคำนวณเลขคณิตทั้งสี่แบบ และข้อผิดพลาดจากการหารด้วยศูนย์
หากไม่มี dependencies ให้เรียกใช้ขั้นตอนการติดตั้งในไดเรกทอรีนี้
หากเซิร์ฟเวอร์เริ่มทำงานไม่ได้ ให้ตรวจสอบว่าเลือกใช้ Node.js 26.14.0 แล้ว

## ตรวจสอบความเข้าใจ

เหตุใด `npm start` จึงไม่เปิดหน้าเว็บ เซิร์ฟเวอร์นี้รอรับข้อความ MCP
ผ่าน stdio จากไคลเอ็นต์

## สรุป

เครื่องคิดเลขเปิดให้ไคลเอ็นต์ stdio ในเครื่องเรียกใช้เครื่องมือคำนวณเลขคณิตได้

## ขั้นตอนถัดไป

เรียนต่อด้วย [ไคลเอ็นต์ตัวแรกของคุณ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
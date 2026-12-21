# ตัวอย่างเครื่องคิดเลข TypeScript

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## สิ่งที่คุณจะได้เรียนรู้

เรียกใช้และทดสอบเครื่องคิดเลขในเครื่องที่เปิดให้ใช้เครื่องมือคำนวณเลขคณิตผ่าน stdio

## ข้อกำหนดเบื้องต้น

เครื่องคิดเลขนี้ใช้ SDK แบบโมดูลาร์เวอร์ชัน 2.4.0 และ stdio แบบสมัยใหม่ต่อคำขอ ข้อความเมื่อเริ่มทำงาน
จะส่งไปยัง stderr ส่วน stdout สงวนไว้สำหรับข้อความ MCP JSON-RPC ใช้
Node.js 26.14.0 LTS

ตัวอย่างเสริมนี้มาพร้อมกับ [เซิร์ฟเวอร์แรกของคุณ](../../01-first-server/README.md).
ตัวอย่างนี้เปิดให้ไคลเอ็นต์ MCP ในเครื่องใช้เครื่องมือคำนวณเลขคณิตได้โดยไม่ต้องใช้บริการ AI หรือคีย์ API
Stdio หมายถึงอินพุตและเอาต์พุตมาตรฐาน เซิร์ฟเวอร์รับคำขอจาก
ไคลเอ็นต์ในเครื่องผ่านสตรีมเหล่านั้น

นี่คือการนำเครื่องคิดเลขไปใช้ใน [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

จาก `03-GettingStarted/samples/typescript`ให้เรียกใช้:

```bash
npm install
```

## เรียกใช้

```bash
npm start
```

เซิร์ฟเวอร์จะรอข้อความ MCP บนอินพุตมาตรฐาน ไม่ใช่เว็บเซิร์ฟเวอร์
กด Ctrl+C เพื่อหยุด เซิร์ฟเวอร์โฮสต์ MCP ที่เข้ากันได้ต้องเปิดใช้เซิร์ฟเวอร์นี้เป็นโปรเซสย่อย

## สร้างและทดสอบ

สร้างโปรแกรมโดยไม่ต้องเริ่มเซิร์ฟเวอร์ที่ทำงานต่อเนื่อง:

```bash
npm run build
```

เรียกใช้การทดสอบ stdio ในเครื่อง ซึ่งจะสร้างตัวอย่าง แสดงรายการและเรียกใช้เครื่องมือเครื่องคิดเลขทุกตัว
และตรวจสอบกรณีหารด้วยศูนย์:

```bash
npm test
```

การทดสอบจะตรวจสอบการค้นพบเครื่องมือ การดำเนินการเลขคณิตทั้งสี่แบบ และข้อผิดพลาดจากการหารด้วยศูนย์
หากไม่มี dependencies ให้ทำขั้นตอนติดตั้งในไดเรกทอรีนี้
หากการสร้างโปรแกรมล้มเหลว ให้ตรวจสอบว่าเลือก Node.js 26.14.0 อยู่

## ตรวจสอบความเข้าใจของคุณ

เหตุใด `npm start` จึงไม่เปิดหน้าเว็บ? เซิร์ฟเวอร์นี้รอรับข้อความ MCP
ผ่าน stdio จากไคลเอ็นต์

## สรุป

เครื่องคิดเลขเสริมนี้เปิดให้ไคลเอ็นต์ stdio ในเครื่องใช้เครื่องมือคำนวณเลขคณิตได้

## ขั้นต่อไป

เรียนต่อกับ [ไคลเอ็นต์ตัวแรกของคุณ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# MCP Apps

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ขั้นสูง; เป็นทางเลือก **เวลาโดยประมาณ:** 60–120 นาที ไม่รวม
การตั้งค่า **ข้อกำหนดเบื้องต้น:** สร้างและทดสอบเซิร์ฟเวอร์ใน
[เส้นทางการเรียนรู้หลัก](../README.md#your-learning-path).

**เส้นทางเสริม:** ศึกษา
[การขอข้อมูลผ่าน MRTR](../../05-AdvancedTopics/mcp-protocol-features/README.md) หรือ
กลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path).

MCP Apps ช่วยให้เซิร์ฟเวอร์แสดงอินเทอร์เฟซแบบโต้ตอบควบคู่ไปกับผลลัพธ์ของเครื่องมือ
โฮสต์ที่เข้ากันได้จะแสดงอินเทอร์เฟซนั้นได้ ทำให้ผู้เรียนทำงาน
กับผลลัพธ์ได้โดยไม่ต้องสร้างส่วนหน้าแยกต่างหาก

## ภาพรวม

บทเรียนนี้แนะนำส่วนขยาย MCP Apps และแสดงวิธีสร้างและ
ทดลองใช้แอปอย่างง่ายในโฮสต์ที่เข้ากันได้

## วัตถุประสงค์การเรียนรู้

สำหรับตัวอย่าง TypeScript ฉบับสมบูรณ์ใน `code/typescript/my-app`ให้เรียกใช้
`npm ci` ตามด้วย `npm test` จากไดเรกทอรีนั้น การทดสอบจะสร้าง UI
และใช้ไคลเอ็นต์ SDK อย่างเป็นทางการผ่าน stdio เพื่อเรียกใช้เครื่องมือทุกตัวและอ่านทรัพยากรทุกชิ้น
ตัวอย่างใช้ SDK แบบโมดูลาร์ 2.4.0, ส่วนขยาย MCP Apps 2.0.4,
และโปรโตคอล `2026-07-28`.

เมื่อจบบทเรียนนี้ คุณจะสามารถ:

- อธิบายได้ว่า MCP Apps คืออะไร
- ระบุได้ว่าควรใช้ MCP Apps เมื่อใด
- สร้างและผสานรวม MCP Apps ของคุณเอง

## MCP Apps ทำงานอย่างไร

แนวคิดของ MCP Apps คือการส่งการตอบกลับที่โดยพื้นฐานแล้วเป็นคอมโพเนนต์สำหรับแสดงผล คอมโพเนนต์ดังกล่าวมีได้ทั้งภาพและการโต้ตอบ เช่น การคลิกปุ่ม การป้อนข้อมูลของผู้ใช้ และอื่น ๆ มาเริ่มจากฝั่งเซิร์ฟเวอร์และ MCP Server ของเรากัน ในการสร้างคอมโพเนนต์ MCP App คุณต้องสร้างเครื่องมือและทรัพยากรแอปด้วย ทั้งสองส่วนนี้เชื่อมต่อกันด้วย resourceUri 
ส่วนย่อยด้านล่างแสดงองค์ประกอบต่าง ๆ โดยดู
[ตัวอย่างฉบับสมบูรณ์](./code/typescript/README.md) สำหรับการนำเข้าทั้งหมด การลงทะเบียนทรัพยากร
และคำแนะนำในการเริ่มทำงาน

นี่คือตัวอย่าง ลองนึกภาพดูว่ามีองค์ประกอบใดบ้างและแต่ละส่วนทำหน้าที่อะไร:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

ภาพนี้อธิบายสถาปัตยกรรมสำหรับการสร้างคอมโพเนนต์และตรรกะการทำงาน

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

ต่อไปลองอธิบายหน้าที่ของส่วนแบ็กเอนด์และส่วนฟรอนต์เอนด์ตามลำดับ

### แบ็กเอนด์

มีสองสิ่งที่เราต้องทำให้สำเร็จในส่วนนี้:

- ลงทะเบียนเครื่องมือที่เราต้องการโต้ตอบด้วย
- กำหนดคอมโพเนนต์ 

**การลงทะเบียนเครื่องมือ**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

โค้ดก่อนหน้านี้อธิบายการทำงาน โดยเปิดเผยเครื่องมือชื่อ `get-time`โดยเครื่องมือนี้ไม่รับอินพุตใด ๆ แต่จะส่งคืนเวลาปัจจุบัน เราสามารถกำหนด `inputSchema` ให้กับเครื่องมือที่จำเป็นต้องรับอินพุตจากผู้ใช้ได้ 

**การลงทะเบียนคอมโพเนนต์**

ในไฟล์เดียวกัน เรายังต้องลงทะเบียนคอมโพเนนต์ด้วย:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

สังเกตว่าเราระบุ `resourceUri` เพื่อเชื่อมต่อคอมโพเนนต์กับเครื่องมือต่าง ๆ ของคอมโพเนนต์ อีกจุดที่น่าสนใจคือ callback ที่โหลดไฟล์ UI และส่งคืนคอมโพเนนต์

### ฟรอนต์เอนด์ของคอมโพเนนต์

เช่นเดียวกับแบ็กเอนด์ ส่วนนี้มีสององค์ประกอบ:

- ฟรอนต์เอนด์ที่เขียนด้วย HTML ล้วน
- โค้ดที่จัดการเหตุการณ์และกำหนดการทำงาน เช่น การเรียกใช้เครื่องมือหรือส่งข้อความไปยังหน้าต่างหลัก

**ส่วนติดต่อผู้ใช้**

มาดูส่วนติดต่อผู้ใช้กัน

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**การเชื่อมโยงเหตุการณ์**

ส่วนสุดท้ายคือการเชื่อมโยงเหตุการณ์ หมายถึงการระบุว่าส่วนใดใน UI ของเราต้องมีตัวจัดการเหตุการณ์ และจะทำอย่างไรเมื่อเกิดเหตุการณ์ขึ้น:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

ดังที่เห็นจากด้านบน นี่คือโค้ดปกติสำหรับเชื่อมโยงองค์ประกอบ DOM เข้ากับเหตุการณ์ สิ่งที่ควรกล่าวถึงคือการเรียกใช้ `callServerTool` ซึ่งจะเรียกใช้เครื่องมือบนแบ็กเอนด์

## โฮสต์ที่รองรับและไม่รองรับ MCP Apps

MCP Apps เป็นส่วนขยายที่เสถียรและเป็นทางเลือก มีชื่อว่า `io.modelcontextprotocol/ui`.
โฮสต์ที่รองรับส่วนขยายนี้จะประกาศส่วนขยายดังกล่าวใน
`io.modelcontextprotocol/clientCapabilities` ในทุกคำขอ ส่วน
[ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
ระบุว่าหากไม่มีการระบุส่วนขยาย ให้ถือว่าไม่รองรับ และเซิร์ฟเวอร์ที่ให้บริการเครื่องมือเสริม UI
ก็ควรส่งคืนเนื้อหาข้อความที่มีความหมายให้แก่ไคลเอ็นต์ที่
ไม่รองรับส่วนขยาย UI ด้วย

| ขั้นตอน | โฮสต์ที่ประกาศ `io.modelcontextprotocol/ui` | โฮสต์ที่ไม่มีส่วนขยาย |
| --- | --- | --- |
| การแสดงรายการเครื่องมือ | อ่าน `_meta.ui.resourceUri` และอาจโหลด `ui://` ทรัพยากรไว้ล่วงหน้า | เห็นเครื่องมือทั่วไปและไม่สามารถใช้ข้อมูลเมตาของ UI ได้ |
| การเรียกใช้เครื่องมือ | แสดงทรัพยากร UI ซึ่งโดยทั่วไปอยู่ใน iframe แบบแซนด์บ็อกซ์ที่ใช้ `_meta.ui.csp`และส่งผลลัพธ์ไปให้ | แสดงเฉพาะ `content`ของเครื่องมือ เช่น สตริงเวลาจาก `get-time`. |
| การดำเนินการต่อ | แอปเรียกใช้ `callServerTool()` ผ่านโฮสต์ | โมเดลหรือผู้ใช้เรียกใช้เครื่องมือโดยตรง |
| สิ่งที่เซิร์ฟเวอร์สามารถสมมติได้ | มีเพียงว่าส่วนขยายได้รับการประกาศแล้ว โฮสต์ยังคงเลือกได้ว่าจะไม่แสดงผล | ไม่มีข้อมูลใดเกี่ยวกับการแสดงผล ผลลัพธ์ข้อความต้องเข้าใจได้ด้วยตัวเอง |

เครื่องมือทุกตัวในตัวอย่างของบทเรียนนี้ส่งคืนผลลัพธ์เป็นข้อความ จึงยังใช้งานได้ใน
โฮสต์ที่แสดงอินเทอร์เฟซไม่ได้ การทดสอบ
[เซิร์ฟเวอร์](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) ใช้ไคลเอ็นต์ SDK ทั่วไป
ที่ไม่ประกาศส่วนขยาย UI เรียกใช้เครื่องมือทุกตัว และตรวจสอบข้อความ
ในผลลัพธ์แต่ละรายการ แนวปฏิบัติที่ดีคืออย่าใส่ข้อมูลไว้ในอินเทอร์เฟซเพียงอย่างเดียว และ
อย่าถือว่าการรองรับโปรโตคอล `2026-07-28` หมายถึงรองรับ MCP Apps ให้ตรวจสอบ
ส่วนขยายที่ประกาศไว้แทน

## การจัดการอินพุตจากผู้ใช้

จนถึงตอนนี้ เราได้เห็นคอมโพเนนต์ที่มีปุ่มซึ่งเมื่อคลิกแล้วจะเรียกใช้เครื่องมือ ลองเพิ่มองค์ประกอบ UI เช่น ช่องป้อนข้อมูล แล้วส่งอาร์กิวเมนต์ไปยังเครื่องมือกัน เราจะลองทำฟังก์ชันคำถามที่พบบ่อย (FAQ) โดยการทำงานควรเป็นดังนี้:

- ควรมีปุ่มและองค์ประกอบรับข้อมูลให้ผู้ใช้พิมพ์คำค้นหา เช่น “Shipping” ซึ่งจะเรียกใช้เครื่องมือบนแบ็กเอนด์เพื่อค้นหาข้อมูลใน FAQ
- เครื่องมือที่รองรับการค้นหา FAQ ตามที่กล่าวถึง

มาเพิ่มการรองรับที่จำเป็นในแบ็กเอนด์ก่อน:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

สิ่งที่เห็นตรงนี้คือวิธีเติมข้อมูลลงใน `inputSchema` และกำหนด `zod` สคีมาให้เป็นดังนี้:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

ในสคีมาด้านบน เราประกาศว่ามีพารามิเตอร์อินพุตชื่อ `query` และเป็นพารามิเตอร์ที่ไม่บังคับ โดยมีค่าเริ่มต้นเป็น “shipping” 

เอาละ มาต่อที่ *mcp-app.html* เพื่อดูว่าเราต้องสร้าง UI แบบใด:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

ป้ายกำกับที่แสดงจะระบุอินพุต จากนั้นเชื่อมโยงเหตุการณ์ใน
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

ในโค้ดด้านบน เราจะ:

- สร้างตัวอ้างอิงไปยังองค์ประกอบ UI แบบโต้ตอบ
- จัดการการคลิกปุ่มเพื่อดึงค่าจากองค์ประกอบรับข้อมูล และเรียกใช้ `app.callServerTool()` พร้อมกับ `name` และ `arguments` โดยค่าสุดท้ายจะส่ง `query` เป็นค่า 

สิ่งที่เกิดขึ้นจริงเมื่อเรียกใช้ `callServerTool` คือการส่งข้อความไปยังหน้าต่างหลัก และหน้าต่างนั้นจะเรียกใช้ MCP Server

### ทดลองใช้งาน

เมื่อทดลองใช้งานแล้ว เราควรเห็นสิ่งต่อไปนี้:
ภาพเหล่านี้แสดงตัวอย่าง อินเทอร์เฟซของโฮสต์อาจแตกต่างกันได้

![ช่องค้นหา FAQ ที่แสดงสถานะกำลังโหลดและปุ่ม Get FAQ Response](../../../../translated_images/th/faq.f78abe6b2cc68c83.webp)

และนี่คือตัวอย่างการทดลองใช้คำค้นหาอย่าง “warranty”

![การค้นหา warranty แสดงคำตอบเรื่องการรับประกันหนึ่งปีและเวลาของเซิร์ฟเวอร์](../../../../translated_images/th/faq-input.3e276f1c3d7e061e.webp)

หากต้องการเรียกใช้โค้ดนี้ ให้ไปที่ [ส่วนโค้ด](./code/README.md)

## การทดสอบใน Visual Studio Code

เมื่อเซิร์ฟเวอร์ตัวอย่างกำลังทำงาน ให้เลือก **Copilot** เป็นเซสชัน VS Code
เป้าหมาย จากนั้นเรียกใช้ **MCP: Add Server**, เลือก **HTTP**, แล้วป้อน
`http://127.0.0.1:3001/mcp`ตั้งชื่อเซิร์ฟเวอร์ จากนั้นเลือก **Global** >
**Copilot Global**. ตรวจสอบข้อความแจ้งเกี่ยวกับความเชื่อถือก่อนยอมรับ ดู
[เอกสารอ้างอิงการกำหนดค่า](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
สำหรับตำแหน่งการกำหนดค่าอื่น ๆ

ขอให้โฮสต์ใช้ `get-faq` และตรวจสอบรายละเอียดการเรียกใช้เครื่องมือ การเลือกของโมเดล
และอินเทอร์เฟซของโฮสต์อาจแตกต่างกันได้:

![VS Code ขออนุญาตเรียกใช้เครื่องมือ Search FAQ](../../../../translated_images/th/vscode-run.16cbab9436499f32.webp)

ตัวอย่างเช่น โฮสต์อาจแสดงอินเทอร์เฟซ FAQ:

![อินเทอร์เฟซ FAQ ใน VS Code ที่แสดงคำตอบเรื่อง warranty](../../../../translated_images/th/vscode-ui.f2771dcfce25ca0f.webp)

## แบบฝึกหัด

สร้างเกมเป่ายิ้งฉุบ โดยควรประกอบด้วยสิ่งต่อไปนี้:

UI:

- รายการแบบดรอปดาวน์ที่มีตัวเลือก
- ปุ่มสำหรับส่งตัวเลือก
- ป้ายกำกับที่แสดงว่าใครเลือกอะไรและใครชนะ

เซิร์ฟเวอร์:

- ควรมีเครื่องมือเป่ายิ้งฉุบที่รับ “choice” เป็นอินพุต และควรสุ่มตัวเลือกของคอมพิวเตอร์พร้อมตัดสินผู้ชนะ

## เฉลย

[เฉลย](./assignment/README.md)

## สรุป

MCP Apps ช่วยให้เซิร์ฟเวอร์นำเสนออินเทอร์เฟซควบคู่ไปกับข้อมูลได้ โฮสต์สามารถ
แสดงอินเทอร์เฟซใน iframe และส่งต่อข้อความจากอินเทอร์เฟซไปยังเซิร์ฟเวอร์
ไลบรารีสำหรับ JavaScript และ React ช่วยจัดการการสื่อสารดังกล่าว

## ประเด็นสำคัญที่ได้เรียนรู้

สิ่งที่คุณได้เรียนรู้มีดังนี้:

- MCP Apps เป็นมาตรฐานใหม่ที่มีประโยชน์เมื่อต้องการส่งมอบทั้งข้อมูลและฟีเจอร์ UI
- โฮสต์สามารถแยกอินเทอร์เฟซของแอปไว้ใน iframe ได้ แต่การแยกเพียงอย่างเดียวไม่ได้
  ทดแทนการตรวจสอบแอป สิทธิ์ที่แอปต้องใช้ และมาตรการรักษาความปลอดภัยของโฮสต์

## ตรวจสอบความเข้าใจ

การวางแอปไว้ใน iframe เพียงอย่างเดียวทำให้เชื่อถือได้หรือไม่? ไม่ใช่ ควรตรวจสอบ
แอป สิทธิ์ การจัดการข้อความ และมาตรการรักษาความปลอดภัยของโฮสต์ด้วย

## ขั้นต่อไป

กลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
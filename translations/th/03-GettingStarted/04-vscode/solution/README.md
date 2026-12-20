# ตัวอย่างการกำหนดค่า VS Code

บทเรียนนี้อิงตาม [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

กำหนดค่าเซิร์ฟเวอร์ภายในเครื่องสำหรับ Copilot ใน VS Code จากนั้นเปรียบเทียบรูปแบบการกำหนดค่าแบบเดิมที่
จัดการโดยตัวแก้ไข

## สิ่งที่คุณจะได้เรียนรู้

เพิ่มเซิร์ฟเวอร์ stdio และตรวจสอบผลลัพธ์ของการเรียกใช้เครื่องมือ

## ข้อกำหนดเบื้องต้น

ใช้ VS Code กับ Copilot และ [เซิร์ฟเวอร์แรกด้วย TypeScript](../../01-first-server/solution/typescript/README.md)
ซึ่งสร้างไว้ในสำเนาโคลน repository แบบเต็ม

## การตั้งค่า Copilot ปัจจุบัน

สร้าง [เซิร์ฟเวอร์แรกด้วย TypeScript](../../01-first-server/solution/typescript/README.md).
ในเซสชัน Copilot ให้เรียกใช้ **MCP: Add Server**, เลือก **Command (stdio)**,
และป้อน `node` ตามด้วยพาธแบบ absolute ไปยังไฟล์ที่ build แล้วของ `build/index.js`.
ตั้งชื่อเป็น `hello-mcp` และเลือก **Global** > **Copilot Global**. ถาม Copilot
ให้ใช้ `add` เครื่องมือของเซิร์ฟเวอร์และตรวจสอบผลลัพธ์ของเครื่องมือ ดู [บทเรียน](../README.md)
สำหรับขั้นตอนทั้งหมด

## ตัวอย่างการกำหนดค่าแบบเดิม

การกำหนดค่าด้านล่างเป็นตัวอย่างเก่าที่จัดการโดยตัวแก้ไขสำหรับ
Local harness ที่เลิกใช้งานแล้ว รายการที่เข้าเกณฑ์สามารถส่งต่อไปยัง Copilot ได้ แต่
พรอมต์อินพุตเฉพาะของ Local ในตัวอย่าง .NET ทำไม่ได้ ดู
[เอกสารอ้างอิงการกำหนดค่า](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
ก่อนนำไปใช้ซ้ำ

### mcp.json แบบเดิมที่จัดการโดยตัวแก้ไข

นี่คือไฟล์ที่ใช้เป็นข้อมูลอ้างอิง [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json)คัดลอกไฟล์นี้ไปยัง `.vscode` โฟลเดอร์ใน workspace ที่คุณเปิดใน VS Code

แก้ไขรายการเซิร์ฟเวอร์ตามต้องการเพื่อให้ชี้ไปยังเซิร์ฟเวอร์ของคุณ รวมถึงคำสั่งแบบเต็มสำหรับเรียกใช้ ใช้พาธแบบ absolute หรือ `${workspaceFolder}`: พาธแบบ relative เช่น `build/index.js` จะใช้ได้ก็ต่อเมื่อ workspace ที่คุณเปิดเป็นโฟลเดอร์ของเซิร์ฟเวอร์เอง

ในไฟล์ตัวอย่างที่กล่าวถึงข้างต้น รายการเซิร์ฟเวอร์มีลักษณะดังนี้ โดยสมมติว่าคุณเปิด repository นี้เป็น workspace และเริ่มเซิร์ฟเวอร์ TypeScript จาก [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), ดังนั้นให้ build เซิร์ฟเวอร์นั้นก่อน:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

คุณอาจต้องป้อนรากของ GitHub repository ซึ่งดึงข้อมูลได้จากคำสั่ง `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

รายการ node.js สอดคล้องกับการเรียกใช้ `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`ส่วนรายการ .NET ก็ใช้ได้กับ `${workspaceFolder}` แทนที่ `${input:repository-root}` เมื่อคุณเปิด repository เป็น workspace

- แก้ไขรายการเซิร์ฟเวอร์นี้ให้ตรงกับตำแหน่งไฟล์เซิร์ฟเวอร์ของคุณ หรือให้ตรงกับสิ่งที่จำเป็นสำหรับเริ่มต้นเซิร์ฟเวอร์ โดยขึ้นอยู่กับ runtime และตำแหน่งเซิร์ฟเวอร์ที่คุณเลือก

## ใช้ฟีเจอร์ในเซิร์ฟเวอร์แบบเดิม

- คลิกไอคอน `play` หลังจากเพิ่ม *mcp.json* ลงในโฟลเดอร์ *.vscode* แล้ว

    สังเกตว่าไอคอนเครื่องมือเปลี่ยนไปเพื่อแสดงจำนวนเครื่องมือที่พร้อมใช้งานที่เพิ่มขึ้น ไอคอนเครื่องมืออยู่เหนือช่องแชตใน GitHub Copilot

## เรียกใช้เครื่องมือในอินเทอร์เฟซแบบเดิม

- พิมพ์พรอมต์ในหน้าต่างแชตให้ตรงกับคำอธิบายของเครื่องมือ ตัวอย่างเช่น หากต้องการเรียกใช้เครื่องมือ `add` ให้พิมพ์ข้อความประมาณว่า "add 3 to 20"

    คุณควรเห็นเครื่องมือแสดงอยู่เหนือกล่องข้อความแชต เพื่อให้คุณเลือกเรียกใช้ได้ดังภาพนี้:

    ![อินเทอร์เฟซแชตแบบก่อนหน้าที่ขออนุมัติให้เรียกใช้เครื่องมือบวก](../../../../../translated_images/th/vscode-agent.d5a0e0b897331060.webp)

    การเลือกเครื่องมือควรให้ผลลัพธ์เป็นตัวเลข "23" หากพรอมต์ของคุณเป็นไปตามตัวอย่างก่อนหน้านี้

## การแก้ไขปัญหา

หาก Copilot เริ่มเซิร์ฟเวอร์ไม่ได้ ให้ตรวจสอบว่า build เซิร์ฟเวอร์แล้ว และ
พาธแบบ absolute ที่กำหนดค่าไว้ชี้ไปยัง `build/index.js`.

## ตรวจสอบความเข้าใจของคุณ

หมายถึงอะไร `${workspaceFolder}` ในตัวอย่างที่จัดการโดยตัวแก้ไข หมายถึง
โฟลเดอร์ที่คุณเปิดใน VS Code ดังนั้นพาธเซิร์ฟเวอร์จึงต้องเป็นพาธ relative จาก
โฟลเดอร์นั้น การกำหนดค่า Copilot แบบเนทีฟใช้รูปแบบอื่น

## สรุป

การตั้งค่า Copilot ปัจจุบันและการกำหนดค่าแบบเดิมที่จัดการโดยตัวแก้ไขใช้รูปแบบที่แตกต่างกัน
สำหรับการลงทะเบียนเซิร์ฟเวอร์

## ขั้นตอนถัดไป

ดำเนินการต่อด้วย [การขนส่งแบบ stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
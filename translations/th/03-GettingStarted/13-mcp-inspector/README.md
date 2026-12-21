# การดีบักด้วย MCP Inspector

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** เริ่มต้น **เวลาที่ประเมิน:** 30–45 นาที ไม่รวมเวลาตั้งค่า
**ข้อกำหนดเบื้องต้น:** [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md) และ
[Streamable HTTP](../06-http-streaming/README.md).

**เส้นทางการเรียนรู้:** [ก่อนหน้า: Streamable HTTP](../06-http-streaming/README.md) |
[ถัดไป: ความปลอดภัยของ MCP](../../02-Security/README.md).

> [!NOTE]
> ตัวอย่างเครือข่ายในคู่มือนี้ใช้การขนส่ง **Streamable HTTP** และ
> (`--transport http`) ของเซิร์ฟเวอร์ `/mcp` ปลายทาง ส่วน HTTP+SSE รุ่นเก่า
> การขนส่ง (`/sse` ปลายทาง) เลิกใช้แล้วในข้อกำหนด MCP `2025-03-26`; ใช้
> `--transport sse` เฉพาะเพื่อทดสอบเซิร์ฟเวอร์เก่าที่ยังไม่ได้ย้ายระบบเท่านั้น

เครื่องมือ **MCP Inspector** เป็นเครื่องมือดีบักที่ขาดไม่ได้ ซึ่งช่วยให้คุณทดสอบและแก้ไขปัญหาเซิร์ฟเวอร์ MCP แบบโต้ตอบได้ โดยไม่ต้องใช้แอปพลิเคชันโฮสต์ AI แบบเต็มรูปแบบ ลองนึกว่าเป็น “Postman สำหรับ MCP” ซึ่งมีอินเทอร์เฟซแบบภาพสำหรับส่งคำขอ ดูการตอบกลับ และทำความเข้าใจการทำงานของเซิร์ฟเวอร์

## สิ่งที่คุณจะได้เรียนรู้

เชื่อมต่อ Inspector กับเซิร์ฟเวอร์ ตรวจสอบเครื่องมือและการตอบกลับ และใช้รายละเอียดข้อผิดพลาด
เพื่อแก้ไขปัญหาคำขอ

## ทำไมจึงควรใช้ MCP Inspector

เมื่อสร้างเซิร์ฟเวอร์ MCP คุณมักจะพบปัญหาเหล่านี้:

- **"เซิร์ฟเวอร์ของฉันทำงานอยู่หรือเปล่า?"** - Inspector แสดงสถานะการเชื่อมต่อ
- **"ลงทะเบียนเครื่องมือของฉันถูกต้องหรือไม่?"** - Inspector แสดงรายการเครื่องมือที่ใช้ได้ทั้งหมด
- **"รูปแบบการตอบกลับเป็นอย่างไร?"** - Inspector แสดงการตอบกลับ JSON ทั้งหมด
- **"ทำไมเครื่องมือนี้จึงไม่ทำงาน?"** - Inspector แสดงข้อความแสดงข้อผิดพลาดโดยละเอียด

## ข้อกำหนดเบื้องต้น

- Node.js 26.14.0 LTS (ใช้สำหรับตรวจสอบผ่านบรรทัดคำสั่ง)
- npm (มาพร้อมกับ Node.js)
- เซิร์ฟเวอร์ MCP สำหรับทดสอบ (ดู [โมดูล 3.1 - เซิร์ฟเวอร์แรก](../01-first-server/README.md))

## การติดตั้ง

Inspector 2.17.0 ได้รับผลกระทบจากประกาศด้านความปลอดภัย [จากโครงการต้นทาง](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
ให้ใช้รุ่นที่แก้ไขแล้ว 2.18.0 แทน

คำสั่งเหล่านี้ต้องใช้ Inspector 2.18.0 ที่พร้อมใช้งานจากรีจิสทรี npm ของคุณ
หากรีจิสทรีไม่พบเวอร์ชันนี้ ให้ใช้
[คำแนะนำในการสร้างจากซอร์ส](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ซึ่งเป็นทางเลือกสำหรับ CLI เท่านั้น แทนการใช้เวอร์ชันที่เก่ากว่า

### ตัวเลือก 1: เรียกใช้ด้วย npx (แนะนำสำหรับการทดสอบอย่างรวดเร็ว)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### ตัวเลือก 2: ติดตั้งแบบโกลบอล

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### ตัวเลือก 3: เพิ่มลงในโปรเจกต์ของคุณ

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

เพิ่มลงใน `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## การเชื่อมต่อกับเซิร์ฟเวอร์ของคุณ

เลือกรุ่นของโปรโตคอล **สมัยใหม่** ใน UI คำสั่ง CLI ต้องระบุ
`--protocol-era modern`; ค่าเริ่มต้นสำหรับเป้าหมายเฉพาะกิจอาจเป็นแบบเก่า
ทางเลือกในการสร้างจากซอร์สข้างต้นครอบคลุม CLI แต่ไม่ครอบคลุมเว็บ UI

หากต้องการตัวอย่างในเครื่องแบบครบถ้วน ให้ทำตาม
[คู่มือ TypeScript สำหรับเซิร์ฟเวอร์แรก](../01-first-server/solution/typescript/README.md):
ติดตั้งและสร้างโปรเจกต์ จากนั้นใช้คำสั่ง Inspector CLI เพื่อแสดงรายการ `add`
เครื่องมือ คำสั่งด้านล่างใช้พาธเซิร์ฟเวอร์ตัวอย่าง ให้แทนที่ด้วยพาธ
ของเซิร์ฟเวอร์คุณเอง

### เซิร์ฟเวอร์ stdio (โปรเซสในเครื่อง)

สำหรับเซิร์ฟเวอร์ที่สื่อสารผ่านอินพุตมาตรฐาน/และเอาต์พุตมาตรฐาน:

Inspector เริ่มเซิร์ฟเวอร์ด้วยสภาพแวดล้อมขั้นต่ำ ดังนั้นตัวแปรของเชลล์
จะไม่ถูกส่งต่อโดยอัตโนมัติ ใช้ `-e` เฉพาะกับค่าที่ไม่ละเอียดอ่อนเท่านั้น
สำหรับเซิร์ฟเวอร์ที่ต้องใช้ข้อมูลรับรอง ให้ใช้กลไกข้อมูลรับรองที่ปลอดภัย
และเหมาะกับสภาพแวดล้อมของคุณ แทนการใส่ความลับไว้ในอาร์กิวเมนต์

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

อาร์กิวเมนต์ของคำสั่งอาจปรากฏในรายการโปรเซสและประวัติเชลล์ อย่าใส่
ข้อมูลรับรองจริงลงในบรรทัดคำสั่ง

### เซิร์ฟเวอร์ Streamable HTTP (เครือข่าย)

สำหรับเซิร์ฟเวอร์ที่ทำงานเป็นบริการ HTTP:

1. เริ่มเซิร์ฟเวอร์ก่อน:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. เปิด Inspector แล้วเชื่อมต่อ:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## ภาพรวมอินเทอร์เฟซของ Inspector

แผนภาพแนวคิดต่อไปนี้แสดงเซสชัน Inspector โดยไม่ใช่
ภาพหน้าจอที่ตรงกับ UI ปัจจุบันทุกประการ:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## การทดสอบเครื่องมือ

### การแสดงรายการเครื่องมือที่ใช้ได้

สคีมาอินพุตอธิบายพารามิเตอร์ที่เครื่องมือยอมรับ

1. คลิกแท็บ **เครื่องมือ** แท็บ
2. Inspector จะเรียกใช้โดยอัตโนมัติ `tools/list`
3. คุณจะเห็นเครื่องมือที่ลงทะเบียนทั้งหมด พร้อมข้อมูลต่อไปนี้:
   - ชื่อเครื่องมือ
   - คำอธิบาย
   - สคีมาอินพุต (พารามิเตอร์)

### การเรียกใช้เครื่องมือ

1. เลือกเครื่องมือจากรายการ
2. กรอกพารามิเตอร์ที่จำเป็นในแบบฟอร์ม
3. คลิก **เรียกใช้เครื่องมือ**
4. ดูการตอบกลับในแผงผลลัพธ์

**ตัวอย่าง: การทดสอบเครื่องคำนวณ**

นี่เป็นผลลัพธ์เพื่อประกอบตัวอย่าง ข้อความจริงขึ้นอยู่กับเซิร์ฟเวอร์

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### การดีบักข้อผิดพลาดของเครื่องมือ

เมื่อเครื่องมือทำงานล้มเหลว Inspector จะแสดง:

ต่อไปนี้เป็นข้อผิดพลาดของโปรโตคอลเพื่อประกอบตัวอย่าง แต่ข้อผิดพลาดของเครื่องมือบางกรณีจะ
ส่งคืนผลลัพธ์ของเครื่องมือที่มี `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

รหัสข้อผิดพลาดที่พบบ่อย:
| รหัส | ความหมาย |
|------|---------|
| -32700 | ข้อผิดพลาดในการแยกวิเคราะห์ (JSON ไม่ถูกต้อง) |
| -32600 | คำขอไม่ถูกต้อง |
| -32601 | ไม่พบเมธอด |
| -32602 | พารามิเตอร์ไม่ถูกต้อง |
| -32603 | ข้อผิดพลาดภายใน |

---

## การทดสอบรีซอร์ส

### การแสดงรายการรีซอร์ส

URI ใช้ระบุรีซอร์ส ส่วนชนิด MIME อธิบายประเภทเนื้อหาที่รีซอร์ส
ส่งคืน เช่น `application/json`.

1. คลิกแท็บ **รีซอร์ส** แท็บ
2. Inspector เรียกใช้ `resources/list`
3. คุณจะเห็น:
   - URI ของรีซอร์ส
   - ชื่อและคำอธิบาย
   - ชนิด MIME

### การอ่านรีซอร์ส

1. เลือกรีซอร์ส
2. คลิก **อ่านรีซอร์ส**
3. ดูเนื้อหาที่ส่งคืน

**ผลลัพธ์ตัวอย่าง:** รีซอร์สและเนื้อหาของเซิร์ฟเวอร์คุณจะแตกต่างกัน

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## การทดสอบพรอมป์ต์

### การแสดงรายการพรอมป์ต์

1. คลิกแท็บ **พรอมป์ต์** แท็บ
2. Inspector เรียกใช้ `prompts/list`
3. ดูเทมเพลตพรอมป์ต์ที่ใช้ได้

### การรับพรอมป์ต์

1. เลือกพรอมป์ต์
2. กรอกอาร์กิวเมนต์ที่จำเป็น (ถ้ามี)
3. คลิก **รับพรอมป์ต์**
4. ดูข้อความพรอมป์ต์ที่เรนเดอร์แล้ว

---

## การวิเคราะห์บันทึกข้อความ

บันทึกข้อความจะแสดงข้อความของโปรโตคอล MCP `2026-07-28` ไม่มี
`initialize` แฮนด์เชก และไม่จำเป็นต้องมีคำขอก่อน ทุกเซิร์ฟเวอร์ MUST
รองรับ `server/discover`; ไคลเอ็นต์ MAY เรียกใช้ หรืออาจส่ง
คำขอก่อนก็ได้ เพราะแต่ละคำขอมีเวอร์ชันและความสามารถของตัวเอง
ใน `_meta`.

ทรานสคริปต์สองรายการด้านล่างเป็น **ตัวอย่างลำดับที่ถูกต้องสองแบบ**, ไม่ใช่กฎ
ที่ Inspector หรือไคลเอ็นต์อื่นต้องปฏิบัติตาม โดยย่อเนื้อหาไว้ กล่าวคือ ละ
ข้อมูลเมตาของคำขอและเนื้อหาที่จำเป็นเพื่อให้อ่านง่าย ใช้
[ตัวอย่าง HTTP แบบเต็มในคู่มือ](../08-testing/README.md#manual-testing) สำหรับคำขอดิบ

**ตัวอย่าง A: ไคลเอ็นต์นี้ค้นหาข้อมูลก่อน.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**ตัวอย่าง B: ไคลเอ็นต์นี้ข้ามการค้นหาข้อมูล.** `tools/list` เป็นคำขอสมัยใหม่รายการแรก
และทำงานสำเร็จ:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

ขั้นตอน `first-request-without-discovery` ใน
[ทรานสคริปต์สายสัญญาณ 3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ตรวจสอบ
ตัวอย่าง B กับเซิร์ฟเวอร์จริง เรียกใช้ด้วย
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### สิ่งที่ควรสังเกต

- **คำขอ/คู่การตอบกลับ**: แต่ละ `→` ควรมีรายการที่ตรงกัน `←`
- **ข้อความแสดงข้อผิดพลาด**: มองหา `"error"` ในการตอบกลับ
- **ระยะเวลา**: ช่วงเวลาที่นานอาจบ่งชี้ถึงปัญหาด้านประสิทธิภาพ
- **เวอร์ชันโปรโตคอล**: ฟิลด์ `_meta` ของแต่ละคำขอจะระบุเวอร์ชันจาก `supportedVersions`ของเซิร์ฟเวอร์ หากไม่รองรับเวอร์ชันดังกล่าว ระบบจะส่งคืนข้อผิดพลาด `-32022`

---

## การผสานรวมกับ VS Code

คุณสามารถเรียกใช้ Inspector ได้โดยตรงจาก VS Code:

### การใช้ launch.json

เปิดตัวอย่าง [เซิร์ฟเวอร์แรก TypeScript ที่สร้างแล้ว](../01-first-server/solution/typescript/README.md)
เป็นเวิร์กสเปซของ VS Code การกำหนดค่าต่อไปนี้ใช้
`build/index.js`; สร้างตัวอย่างก่อน

ก่อนอื่น สร้าง `MCP_INSPECTOR_API_TOKEN` แบบสุ่มใหม่ในสภาพแวดล้อม
ที่ใช้เริ่ม VS Code ตัวอย่างเช่น ในเชลล์ที่มี Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

เริ่ม VS Code จากสภาพแวดล้อมนั้น เพื่อให้งานและการกำหนดค่าเปิดใช้งาน
รับค่าเดียวกัน อย่าแชร์โทเค็น

เพิ่มลงใน `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### การใช้ Tasks

เพิ่มลงใน `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Task และเบราว์เซอร์ใช้โทเค็นเดียวกันที่ได้รับจากสภาพแวดล้อม Task จะปิด
หน้าต่างเบราว์เซอร์ของ Inspector เอง ส่วน `endsPattern` จะรอข้อความพร้อมใช้งานจากเว็บ
เก็บโทเค็นและ URL ในเครื่องไว้เป็นส่วนตัว

---

## สถานการณ์การดีบักที่พบบ่อย

### สถานการณ์ 1: เซิร์ฟเวอร์เชื่อมต่อไม่ได้

**อาการ:** Inspector แสดง “ยกเลิกการเชื่อมต่อ” หรือค้างอยู่ที่ “กำลังเชื่อมต่อ...”

**รายการตรวจสอบ:**
1. ✅ คำสั่งเซิร์ฟเวอร์ถูกต้องหรือไม่
2. ✅ ติดตั้งการขึ้นต่อทั้งหมดแล้วหรือไม่
3. ✅ พาธเซิร์ฟเวอร์เป็นพาธสัมบูรณ์หรือสัมพันธ์กับไดเรกทอรีปัจจุบันหรือไม่
4. ✅ ตั้งค่าตัวแปรสภาพแวดล้อมที่จำเป็นแล้วหรือไม่

**ขั้นตอนการดีบัก:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### สถานการณ์ 2: ไม่ปรากฏเครื่องมือ

**อาการ:** แท็บเครื่องมือแสดงรายการว่าง

**สาเหตุที่เป็นไปได้:**
1. ไม่มีการลงทะเบียนเครื่องมือระหว่างเริ่มต้นเซิร์ฟเวอร์
2. เซิร์ฟเวอร์ขัดข้องหลังเริ่มทำงาน
3. `tools/list` ตัวจัดการส่งคืนอาร์เรย์ว่าง

**ขั้นตอนการดีบัก:**
1. ตรวจสอบบันทึกข้อความเพื่อดูการตอบกลับ `tools/list` การตอบกลับ
2. เพิ่มการบันทึกลงในโค้ดลงทะเบียนเครื่องมือ
3. ตรวจสอบว่า `@mcp.tool()` มี decorator อยู่ (Python)

### สถานการณ์ 3: เครื่องมือส่งคืนข้อผิดพลาด

**อาการ:** การเรียกใช้เครื่องมือส่งคืนการตอบกลับที่เป็นข้อผิดพลาด

**แนวทางการดีบัก:**
1. อ่านข้อความแสดงข้อผิดพลาดอย่างละเอียด
2. ตรวจสอบว่าชนิดพารามิเตอร์ตรงกับสคีมาหรือไม่
3. เพิ่ม try/catch พร้อมข้อความแสดงข้อผิดพลาดโดยละเอียด
4. ตรวจสอบบันทึกเซิร์ฟเวอร์เพื่อหารายละเอียด stack trace

**ตัวอย่างการจัดการข้อผิดพลาดที่ปรับปรุงแล้ว:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### สถานการณ์ 4: เนื้อหารีซอร์สว่างเปล่า

**อาการ:** รีซอร์สส่งคืนแล้ว แต่เนื้อหาว่างเปล่าหรือเป็น null

**รายการตรวจสอบ:**
1. ✅ พาธไฟล์หรือ URI ถูกต้อง
2. ✅ เซิร์ฟเวอร์มีสิทธิ์อ่านรีซอร์ส
3. ✅ มีการส่งคืนเนื้อหารีซอร์สอย่างถูกต้อง

---

## ฟีเจอร์ขั้นสูงของ Inspector

### ส่วนหัวแบบกำหนดเอง (HTTP และ SSE)

คำสั่งเหล่านี้ใช้โทเค็นตัวอย่าง หลีกเลี่ยงการส่งข้อมูลรับรองจริงผ่าน
บรรทัดคำสั่ง ซึ่งโปรเซสอื่นหรือประวัติเชลล์อาจเปิดเผยข้อมูลดังกล่าวได้

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Stack trace สำหรับข้อผิดพลาดของ Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (หรือ `DEBUG`) ทำให้ Inspector พิมพ์ stack trace แบบเต็มเมื่อเกิดข้อผิดพลาด หากต้องการดูว่าเซิร์ฟเวอร์กำลังทำอะไร ให้ดูเอาต์พุต stderr ซึ่ง Inspector แสดงในเว็บ UI และดูข้อความในแผงประวัติ

### การบันทึกเซสชัน

Inspector สามารถส่งออกบันทึกข้อความเพื่อวิเคราะห์ภายหลังได้:
1. คลิก **ส่งออกบันทึก** ในแผงข้อความ
2. บันทึกไฟล์ JSON
3. ก่อนแชร์ ให้ลบข้อมูลรับรอง โทเค็น ข้อมูลส่วนบุคคล และข้อมูลอื่น ๆ ที่
   ละเอียดอ่อนออกจากบันทึก

---

## แนวทางปฏิบัติที่ดี

1. **ทดสอบตั้งแต่เนิ่น ๆ และบ่อย ๆ** - ใช้ Inspector ระหว่างพัฒนา ไม่ใช่แค่เมื่อเกิดปัญหา
2. **เริ่มจากเรื่องง่าย** - ทดสอบการเชื่อมต่อพื้นฐานก่อนเรียกใช้เครื่องมือที่ซับซ้อน
3. **ตรวจสอบสคีมา** - ข้อผิดพลาดจำนวนมากเกิดจากชนิดพารามิเตอร์ไม่ตรงกัน
4. **อ่านข้อความแสดงข้อผิดพลาด** - โดยทั่วไปข้อผิดพลาด MCP จะอธิบายสาเหตุไว้ชัดเจน
5. **เปิด Inspector ไว้** - ช่วยตรวจพบปัญหาระหว่างพัฒนา

---

## สรุป

Inspector ช่วยให้คุณค้นหาและเรียกใช้ฟีเจอร์ของเซิร์ฟเวอร์ รวมถึงตรวจสอบ
การตอบกลับ ใช้โหมดโปรโตคอลสมัยใหม่สำหรับตัวอย่างในบทเรียนนี้

## ตรวจสอบความเข้าใจ

1. เมื่อแสดงรายการเครื่องมือ Inspector จะแสดงอะไร
2. การเรียกใช้เครื่องมือในเครื่องที่สำเร็จพิสูจน์ได้หรือไม่ว่าการติดตั้งใช้งานระยะไกลปลอดภัย

รายการเครื่องมืออธิบายเครื่องมือที่เซิร์ฟเวอร์มีให้ การเรียกใช้ที่สำเร็จช่วย
ตรวจสอบพฤติกรรมได้ แต่ไม่ได้ยืนยันความปลอดภัยของการติดตั้งใช้งานระยะไกล

## ขั้นตอนถัดไป

เรียนต่อเรื่อง [ความปลอดภัยของ MCP](../../02-Security/README.md). จากนั้นศึกษาต่อเรื่อง
[การยืนยันตัวตนแบบง่าย](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md)และ
[ความปลอดภัยของ Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
หลังจากนั้นกลับไปที่ [การทดสอบ](../08-testing/README.md) และ
[การติดตั้งใช้งาน](../09-deployment/README.md).

---

## แหล่งข้อมูลเพิ่มเติม

- [คลัง GitHub ของ MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [ข้อกำหนด MCP - ข้อความโปรโตคอล](https://modelcontextprotocol.io/specification/2026-07-28/)
- [ข้อกำหนด JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
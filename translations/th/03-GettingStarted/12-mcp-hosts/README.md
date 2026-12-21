# การตั้งค่าไคลเอ็นต์ MCP Host ยอดนิยม

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ระดับ:** ระดับเริ่มต้น; ไม่บังคับ **เวลาที่คาดว่าจะใช้:** 45–90 นาที ไม่รวม
เวลาในการตั้งค่า **ข้อกำหนดเบื้องต้น:** [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md).

**เส้นทางเสริม:** จาก [เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md);
จากนั้นกลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path).

> [!NOTE]
> ตัวอย่าง HTTP ในคู่มือนี้ใช้ **Streamable HTTP** การขนส่ง ซึ่งให้บริการที่
> ของเซิร์ฟเวอร์ `/mcp` ปลายทาง (ตัวอย่างเช่น `http://localhost:8080/mcp`). ส่วน
> การขนส่ง HTTP+SSE แบบเก่า (`/sse` ปลายทาง) เลิกใช้แล้วในข้อกำหนด MCP
> `2025-03-26`โปรดใช้เฉพาะกับเซิร์ฟเวอร์รุ่นเก่าที่ยังไม่ได้ย้ายระบบเท่านั้น
> ตัวอย่าง `localhost` ใช้ได้เฉพาะในเครื่องเท่านั้น เซิร์ฟเวอร์ระยะไกลต้องใช้ HTTPS และ
> การตรวจสอบสิทธิ์และการอนุญาตที่เหมาะสม

คู่มือนี้ครอบคลุมวิธีกำหนดค่าและใช้เซิร์ฟเวอร์ MCP กับแอปพลิเคชัน AI Host ยอดนิยม
Host แต่ละตัวมีแนวทางการกำหนดค่าของตนเอง โปรดตรวจสอบ
เอกสารประกอบเพื่อดูว่ารองรับโปรโตคอลและฟีเจอร์เวอร์ชันของเซิร์ฟเวอร์หรือไม่

## สิ่งที่คุณจะได้เรียนรู้

ระบุ Host และไคลเอ็นต์ MCP เลือกการเชื่อมต่อในเครื่องหรือ HTTP และ
ตรวจสอบสิทธิ์ที่เซิร์ฟเวอร์ต้องใช้ก่อนเชื่อมต่อ

## MCP Host คืออะไร

แอปพลิเคชัน **MCP Host** คือแอปพลิเคชัน AI ที่สร้างไคลเอ็นต์ MCP สำหรับแต่ละ
เซิร์ฟเวอร์ที่เชื่อมต่อด้วย คุณใช้งานผ่าน Host ส่วนไคลเอ็นต์จะ
แลกเปลี่ยนข้อความกับเซิร์ฟเวอร์ ซึ่งให้บริการเครื่องมือและข้อมูล

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## ข้อกำหนดเบื้องต้น

- เซิร์ฟเวอร์ MCP ที่จะเชื่อมต่อ (ดู [โมดูล 3.1 - เซิร์ฟเวอร์แรก](../01-first-server/README.md))
- ติดตั้งแอปพลิเคชัน Host ในระบบของคุณแล้ว
- คุ้นเคยกับไฟล์การกำหนดค่า JSON ขั้นพื้นฐาน

---

## 1. Claude Desktop

**Claude Desktop** คือแอปพลิเคชันเดสก์ท็อปอย่างเป็นทางการของ Anthropic ที่รองรับ MCP ในตัว

### ติดตั้ง Claude Desktop

1. ดาวน์โหลด Claude Desktop จาก [claude.ai/ดาวน์โหลด](https://claude.ai/download)
2. ติดตั้งและลงชื่อเข้าใช้ด้วยบัญชี Anthropic ของคุณ

### กำหนดค่า Claude Desktop

Claude Desktop ใช้ไฟล์การกำหนดค่า JSON เพื่อกำหนดเซิร์ฟเวอร์ MCP
พาธและชื่อเซิร์ฟเวอร์ตัวอย่างด้านล่างเป็นเพียงตัวแทน ให้แทนที่ด้วย
คำสั่งของเซิร์ฟเวอร์ที่คุณติดตั้งไว้ โปรดตรวจสอบแต่ละคำสั่งก่อนเรียกใช้

**ตำแหน่งไฟล์การกำหนดค่า:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**ตัวอย่างการกำหนดค่า:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### ตัวเลือกการกำหนดค่า

| ฟิลด์ | คำอธิบาย | ตัวอย่าง |
|-------|-------------|---------|
| `command` | โปรแกรมที่เรียกใช้ | `"python"`, `"node"`, `"npx"` |
| `args` | อาร์กิวเมนต์บรรทัดคำสั่ง | `["-m", "my_server"]` |
| `env` | ตัวแปรสภาพแวดล้อม | `{"API_KEY": "xxx"}` |
| `cwd` | ไดเรกทอรีทำงาน | `"/path/to/server"` |

> **เซิร์ฟเวอร์ระยะไกล:** `claude_desktop_config.json` เรียกใช้เซิร์ฟเวอร์ในเครื่องผ่าน (stdio)
> หากต้องการเชื่อมต่อ Claude Desktop กับเซิร์ฟเวอร์ Streamable HTTP ระยะไกล ให้เปิด
> **การตั้งค่า → ตัวเชื่อมต่อ → เพิ่มตัวเชื่อมต่อแบบกำหนดเอง** แล้วป้อน
> `https://.../mcp` URL ของเซิร์ฟเวอร์ ดู [เชื่อมต่อกับเซิร์ฟเวอร์ MCP ระยะไกล](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### ทดสอบการตั้งค่า

1. บันทึกไฟล์การกำหนดค่า
2. ปิดแล้วเปิด Claude Desktop ใหม่ทั้งหมด (ออกจากโปรแกรมแล้วเปิดใหม่)
3. เปิดการสนทนาใหม่
4. มองหาไอคอน 🔌 ที่แสดงว่าเชื่อมต่อเซิร์ฟเวอร์แล้ว
5. ลองขอให้ Claude ใช้เครื่องมือสักรายการ

### การแก้ไขปัญหา Claude Desktop

**เซิร์ฟเวอร์ไม่ปรากฏ:**
- ตรวจสอบไวยากรณ์ไฟล์การกำหนดค่าด้วยตัวตรวจสอบ JSON
- ตรวจสอบว่าเส้นทางคำสั่งถูกต้อง
- ตรวจสอบบันทึกของ Claude Desktop: Help → Show Logs

**เซิร์ฟเวอร์หยุดทำงานเมื่อเริ่มต้น:**
- ทดสอบเซิร์ฟเวอร์ด้วยตนเองในเทอร์มินัลก่อน
- ตรวจสอบว่าตั้งค่าตัวแปรสภาพแวดล้อมถูกต้อง
- ตรวจสอบว่าติดตั้งข้อกำหนดอื่น ๆ ครบแล้ว

---

## 2. VS Code กับ GitHub Copilot

VS Code รองรับ MCP ผ่านส่วนขยาย GitHub Copilot Chat

### ข้อกำหนดเบื้องต้นของ VS Code

1. ติดตั้ง VS Code 1.99 ขึ้นไปแล้ว
2. ติดตั้งส่วนขยาย GitHub Copilot แล้ว
3. ติดตั้งส่วนขยาย GitHub Copilot Chat แล้ว

### กำหนดค่า VS Code

สำหรับเซสชัน Copilot ใหม่ ให้ทำตาม [บทเรียน VS Code](../04-vscode/README.md)
และใช้การกำหนดค่า Copilot แบบเนทีฟ ตัวอย่างด้านล่างใช้รูปแบบเดิมที่
จัดการโดยตัวแก้ไขสำหรับ Local harness ที่เลิกใช้แล้ว รายการเดิมที่เข้าเกณฑ์
สามารถส่งต่อไปยัง Copilot ได้ ดู [เอกสารอ้างอิงการกำหนดค่า](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
สำหรับรูปแบบและข้อจำกัดแต่ละแบบ

**การกำหนดค่า Workspace แบบเดิม** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

ใช้ `"type": "http"` กับเซิร์ฟเวอร์ที่ใช้การขนส่ง Streamable HTTP และ `"type": "sse"` ใช้เฉพาะกับเซิร์ฟเวอร์ที่ยังใช้การขนส่ง HTTP+SSE แบบเก่าเท่านั้น

**การกำหนดค่าผู้ใช้แบบเดิม:** รายการผู้ใช้ที่จัดการโดยตัวแก้ไขใช้รูปแบบเดียวกัน
`servers` ตัวอย่างเช่น:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

ดู [ใช้เซิร์ฟเวอร์ MCP ใน VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) เพื่อดูตัวเลือกทั้งหมด

### การใช้ MCP ใน VS Code

1. เปิดเซสชันแชตแล้วเลือก **Copilot** เป็นเป้าหมายของเซสชัน
2. เลือก **กำหนดค่าเครื่องมือ** ในช่องป้อนข้อความแชต เพื่อดูเครื่องมือ MCP และเปิดหรือปิดใช้งาน
3. ใช้ภาษาธรรมชาติเพื่อเรียกใช้เครื่องมือ: "คำนวณ 25 * 48 โดยใช้เครื่องคิดเลข"

### การแก้ไขปัญหา VS Code

**เซิร์ฟเวอร์ MCP ไม่โหลด:**
- ตรวจสอบแผง Output → "MCP" เพื่อดูบันทึกข้อผิดพลาด
- โหลดหน้าต่างใหม่: Ctrl+Shift+P → "Developer: Reload Window"
- ตรวจสอบว่าเซิร์ฟเวอร์ทำงานได้ด้วยตัวเองก่อน

---

## 3. Cursor

**Cursor** คือโปรแกรมแก้ไขโค้ดที่เน้น AI และมีการรองรับ MCP ในตัว

### ติดตั้ง Cursor

1. ดาวน์โหลด Cursor จาก [cursor.com](https://cursor.com)
2. ติดตั้งและลงชื่อเข้าใช้

### กำหนดค่า Cursor

Cursor ใช้รูปแบบการกำหนดค่าคล้ายกับ Claude Desktop

**ตำแหน่งไฟล์การกำหนดค่า:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**ตัวอย่างการกำหนดค่า:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

รายการ `github` นี้ใช้เซิร์ฟเวอร์ MCP ระยะไกลอย่างเป็นทางการของ GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); ส่วน `@modelcontextprotocol/server-github` แพ็กเกจ npm รุ่นเก่าถูกเก็บถาวรและไม่มีการดูแลแล้ว `${env:GITHUB_PAT}` อ่านโทเค็นการเข้าถึงส่วนบุคคลของ GitHub จากสภาพแวดล้อมของคุณ จึงไม่มีการจัดเก็บโทเค็นไว้ในไฟล์

### การใช้ MCP ใน Cursor

1. เปิดแชต AI ของ Cursor (Ctrl+L / Cmd+L)
2. เครื่องมือ MCP จะปรากฏในคำแนะนำโดยอัตโนมัติ
3. ขอให้ AI ทำงานต่าง ๆ โดยใช้เซิร์ฟเวอร์ที่เชื่อมต่ออยู่

---

## 4. Cline

**Cline** เป็นเอเจนต์เขียนโค้ดแบบโอเพนซอร์สที่ทำงานเป็นส่วนขยายของ VS Code ปลั๊กอิน JetBrains และเครื่องมือบรรทัดคำสั่ง ทั้งหมดรองรับ MCP แบบเดียวกัน ส่วนด้านล่างนี้ใช้ CLI

### ติดตั้ง Cline

```bash
npm install -g cline
```

### กำหนดค่า Cline

ลงชื่อเข้าใช้หรือตั้งค่าผู้ให้บริการโมเดลก่อน:

```bash
cline auth
```

เพิ่มเซิร์ฟเวอร์ MCP ด้วยวิซาร์ดแบบโต้ตอบ สำหรับเซิร์ฟเวอร์ stdio ทุกอย่างหลัง `--` คือคำสั่งและอาร์กิวเมนต์ ส่วนเซิร์ฟเวอร์ระยะไกลต้องระบุการขนส่งและ URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

วิซาร์ดต้องใช้เทอร์มินัลแบบโต้ตอบ (TTY).

### การใช้ Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

ดู `cline --help` และ [cline.bot](https://cline.bot) เพื่อดูตัวเลือกทั้งหมด

---

## 5. Windsurf

**Windsurf** เป็นโปรแกรมแก้ไขโค้ดที่ขับเคลื่อนด้วย AI อีกตัวหนึ่งซึ่งรองรับ MCP

### กำหนดค่า Windsurf

ปัจจุบัน Windsurf เป็นส่วนหนึ่งของ Devin Desktop และการตั้งค่า MCP เปลี่ยนไปแล้ว โดยกำหนดค่าเซิร์ฟเวอร์ MCP ในไฟล์ `mcp_config.json` สำหรับโปรเจ็กต์ ซึ่งอาจ (เช็กอินไว้ในที่เก็บโค้ด) หรือเป็นไฟล์สำหรับผู้ใช้ ตำแหน่งและรูปแบบไฟล์อธิบายไว้ใน [เอกสาร MCP](https://docs.windsurf.com/windsurf/cascade/mcp)รองรับการขนส่งแบบ stdio, Streamable HTTP และ SSE

---

## เปรียบเทียบประเภทการขนส่ง

ตรวจสอบเอกสารปัจจุบันของ Host เพื่อดูการขนส่งและเวอร์ชันโปรโตคอลที่รองรับ
MCP กำหนดการขนส่งมาตรฐานไว้สองแบบ:

- **stdio** (อินพุตมาตรฐาน/เอาต์พุต) เชื่อมต่อ Host กับโปรเซสในเครื่องที่ Host เริ่มทำงาน
- **Streamable HTTP** เชื่อมต่อกับเซิร์ฟเวอร์ในเครื่องหรือระยะไกลได้ (โดยปกติปลายทาง
  `/mcp`).

HTTP+SSE แบบเก่า (`/sse`) เลิกใช้แล้ว Host บางตัวอาจยังรองรับเพื่อใช้กับ
เซิร์ฟเวอร์รุ่นเก่า แต่เซิร์ฟเวอร์ใหม่ควรใช้ Streamable HTTP

---

## การแก้ไขปัญหาทั่วไป

### เซิร์ฟเวอร์เริ่มทำงานไม่ได้

1. **ทดสอบเซิร์ฟเวอร์ด้วยตนเองก่อน:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **ตรวจสอบพาธของคำสั่ง:**
   - ใช้พาธแบบเต็มเมื่อทำได้
   - ตรวจสอบว่าไฟล์ปฏิบัติการอยู่ใน PATH

3. **ตรวจสอบข้อกำหนดอื่น ๆ:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### เชื่อมต่อเซิร์ฟเวอร์ได้แต่เครื่องมือไม่ทำงาน

1. **ตรวจสอบบันทึกของเซิร์ฟเวอร์** - Host ส่วนใหญ่มีตัวเลือกการบันทึกข้อมูล
2. **ตรวจสอบการลงทะเบียนเครื่องมือ** - ใช้ MCP Inspector เพื่อทดสอบ
3. **ตรวจสอบสิทธิ์** - เครื่องมือบางรายการต้องใช้สิทธิ์เข้าถึงไฟล์/และเครือข่าย

### ไม่ได้ส่งตัวแปรสภาพแวดล้อมไปให้

- Host บางตัวกรองตัวแปรสภาพแวดล้อม
- ใช้ฟิลด์ `env` ในไฟล์การกำหนดค่าโดยตรง
- หลีกเลี่ยงการใส่ข้อมูลสำคัญในไฟล์การกำหนดค่า (ให้ใช้การจัดการข้อมูลลับ)

---

## แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย

1. **อย่าคอมมิตคีย์ API** ลงในไฟล์การกำหนดค่า
2. **ใช้ตัวแปรสภาพแวดล้อม** สำหรับข้อมูลสำคัญ
3. **จำกัดสิทธิ์ของเซิร์ฟเวอร์** ให้มีเฉพาะที่จำเป็น
4. **ตรวจสอบโค้ดของเซิร์ฟเวอร์** ก่อนอนุญาตให้เข้าถึงระบบของคุณ
5. **ใช้รายการอนุญาต** สำหรับการเข้าถึงระบบไฟล์และเครือข่าย

## ตรวจสอบความเข้าใจ

เหตุใดจึงควรตรวจสอบเซิร์ฟเวอร์ก่อนเพิ่มเข้าใน Host เครื่องมือของเซิร์ฟเวอร์อาจเข้าถึง
ไฟล์หรือเครือข่ายโดยใช้สิทธิ์ที่ได้รับในเครื่องของคุณ

## สรุป

MCP Host เชื่อมต่อกับแต่ละเซิร์ฟเวอร์ผ่านไคลเอ็นต์ เลือกการขนส่งที่
ทั้งสองฝั่งรองรับ และตรวจสอบสิทธิ์ของเซิร์ฟเวอร์ก่อนเชื่อมต่อ

---

## ขั้นต่อไป

กลับไปยัง [เส้นทางการเรียนรู้](../README.md#your-learning-path). สำหรับ
เนื้อหาที่เกี่ยวข้อง โปรดดู [MCP Inspector](../13-mcp-inspector/README.md),
[เซิร์ฟเวอร์แรกของคุณ](../01-first-server/README.md)หรือ
[หัวข้อขั้นสูง](../../05-AdvancedTopics/README.md).

---

## แหล่งข้อมูลเพิ่มเติม

- [เอกสาร MCP ของ Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [ใช้เซิร์ฟเวอร์ MCP ใน VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [ข้อกำหนด MCP - การขนส่ง](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [เอกสาร MCP ของ Cursor](https://cursor.com/docs/context/mcp)
- [ทะเบียนเซิร์ฟเวอร์ MCP อย่างเป็นทางการ](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# เปรียบเทียบ Skills, Server Cards และ Events

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards และ Events เป็นส่วนขยาย MCP อย่างเป็นทางการ ทั้งสามรายการอยู่ใน
สถานะ **เบต้า**: "ยินดีให้ใช้งานจริง โดยจะบันทึกการเปลี่ยนแปลงที่ทำให้ใช้งานร่วมกันไม่ได้” แต่ละรายการ
เข้าใจผิดได้ง่ายว่าเป็นสิ่งที่ไม่ใช่ และไม่มีรายการใดอนุญาตให้ทำสิ่งใด
ได้ หน้านี้จะอธิบายว่าแต่ละรายการกำหนดมาตรฐานอะไร โฟลว์ทำงาน
อย่างไร และไม่ได้ยืนยันอะไรบ้าง

ลองนึกถึงโรงแรม Skill คือขั้นตอนที่พิมพ์ไว้ซึ่งพนักงานต้อนรับยื่นให้
คุณ พร้อมประทับตราเคาน์เตอร์ที่มอบให้คุณ Server Card คือป้ายที่อยู่
ด้านหน้า ส่วน Event คือพนักงานโทรศัพท์มาที่ห้องเมื่อมีพัสดุมาถึง คุณจะ
อ่านขั้นตอนก่อนทำตาม ตรวจสอบป้ายกับบุคคลที่อยู่
หน้าเคาน์เตอร์ และยังตัดสินใจด้วยตัวเองว่าจะลงไปรับพัสดุหรือไม่

ส่วนขยายจะปิดใช้งานไว้ตามค่าเริ่มต้น เซิร์ฟเวอร์ประกาศส่วนขยายใน
`server/discover`และไคลเอ็นต์จะใช้ส่วนขยายก็ต่อเมื่อเลือกเข้าร่วมและเห็น
SDK ของ Python ที่แล็บนี้ปักหมุดเวอร์ชันไว้ `mcp==2.3.0`ไม่มีการรองรับในตัว
สำหรับทั้งสามรายการเลย: เมื่อค้นหาในซอร์สจะไม่พบ `skills/list`,
`skills/get`, `events/list`, `events/poll`หรือ `server-card`นั่นจึงเป็นเหตุผลที่
ส่วนเดียวของหน้านี้ที่รันได้คือส่วนเสริมแบบเลือกใช้ Server Card ซึ่งแล็บนี้
สร้างขึ้นเอง

## สรุปโดยย่อ

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **ส่วนขยาย** | `io.modelcontextprotocol/skills` | MCP Server Card, ชนิดสื่อ `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **สถานะ** | เบต้า ยังไม่ได้ระบุปลายทาง | เบต้า ยังไม่ได้ระบุปลายทาง | เบต้า ยังไม่ได้ระบุปลายทาง |
| **ป้ายสถานะเบต้าบนหน้าภาพรวมส่วนขยายตั้งแต่** | 2026-10-29 (ข้อกำหนดก็ย้ายไปเป็น `specification/beta/` ในวันนั้น) | 2026-10-29 | 2026-11-20 (ข้อกำหนดถูกเพิ่มในสถานะเบต้าเมื่อ 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final เปิดเมื่อ 2026-04-23 ผสานเมื่อ 2026-09-13 | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final เปิดเมื่อ 2026-01-21 ผสานเมื่อ 2026-10-06 | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final เปิดเมื่อ 2026-10-05 ผสานเมื่อ 2026-11-19 |
| **สิ่งที่กำหนดเป็นมาตรฐาน** | การให้บริการ Agent Skills ผ่าน MCP: `skills/list`, `skills/get`, ไม่บังคับ `resources/directory/read`, และรายการ skill ที่มี frontmatter พร้อม manifest ของไดเจสต์ไฟล์ อ่านไฟล์ด้วย `resources/read`. | เอกสาร JSON ที่อธิบายข้อมูลระบุตัวตนและรายละเอียดการเชื่อมต่อของเซิร์ฟเวอร์หนึ่งรายการก่อนที่คุณจะเชื่อมต่อ โดยค้นหาได้ผ่าน AI Catalog ที่ `/.well-known/ai-catalog.json` | การสมัครรับ Events จากระบบต้นทางด้วยอาร์กิวเมนต์: `events/list`, จากนั้นสำรวจข้อมูล (`events/poll`), ส่งแบบ push (`events/stream`), หรือส่งผ่าน webhook (`events/subscribe`) พร้อมเคอร์เซอร์ที่กลับมาทำงานต่อได้ |
| **ใครเป็นผู้ให้บริการ** | เซิร์ฟเวอร์ MCP ที่เชื่อมต่ออยู่ ผ่านการเชื่อมต่อ MCP ของคุณ | ผู้ดำเนินการเซิร์ฟเวอร์ บน HTTP origin โดยแค็ตตาล็อกอาจชี้ไปยังการ์ดในโดเมนอื่นได้ | เซิร์ฟเวอร์ MCP ที่เชื่อมต่อและเชื่อมต่อกับระบบต้นทาง เช่น อีเมลหรือเหตุการณ์ขัดข้อง |
| **คุณอ่านเมื่อใด** | หลังจาก `server/discover` ประกาศส่วนขยาย เมื่อโฮสต์สร้างรายการ skill หรือเมื่อโมเดลหรือผู้ใช้เลือก skill | ก่อนที่คุณจะเชื่อมต่อกับเซิร์ฟเวอร์ HTTP ระยะไกล เช่น เพื่อกำหนดค่าการเชื่อมต่อ | หลังจาก `server/discover` ประกาศส่วนขยาย เมื่อคุณสมัครรับข้อมูลและทุกครั้งที่มี Event มาถึง |
| **สิ่งที่ไม่ได้ยืนยัน** | ไม่ได้ยืนยันว่า skill ปลอดภัยหรือเขียนโดยผู้ที่คุณคิดว่าเขียน ไดเจสต์ยืนยันว่าไฟล์ตรงกับรายการ ไม่ได้ยืนยันว่าทั้งสองอย่างเชื่อถือได้ ชื่อ skill ไม่ได้ระบุผู้เขียนหรือการรับรอง | ไม่ได้ยืนยันสิ่งใดอย่างเป็นทางการ ไคลเอ็นต์ MUST NOT ถือว่าเนื้อหาในการ์ดเป็นข้อมูลที่เชื่อถือได้สำหรับการตัดสินใจด้านความปลอดภัยหรือการควบคุมการเข้าถึง การรองรับส่วนขยายอาจแตกต่างกันไปในแต่ละผู้ใช้ การ์ดไม่มีรายการเครื่องมือ | ไม่ได้ยืนยันว่าเพย์โหลดเป็นความจริงหรือปลอดภัย เพย์โหลดเป็นข้อมูลที่ไม่น่าเชื่อถือ เช่นเดียวกับผลลัพธ์จากเครื่องมือ การได้รับ Event ไม่ได้อนุญาตให้เอเจนต์ดำเนินการ |
| **ไม่เหมือนกับ** | skill ของผู้ให้บริการ เช่น [skill ในเอเจนต์ Microsoft Foundry (เวอร์ชันตัวอย่าง)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), ซึ่งคุณเป็นผู้เขียนและกำหนดเวอร์ชันภายในผลิตภัณฑ์นั้น Skill ในระบบไฟล์ภายในเครื่อง ซึ่งโฮสต์ MUST NOT อนุญาตให้ skill ที่ให้บริการผ่าน MCP เลียนแบบได้ เครื่องมือซึ่งทำงานบนเซิร์ฟเวอร์ ไม่ใช่การสั่งโมเดล | รีจิสทรี `server.json`, ซึ่งผู้เผยแพร่ส่งไปยัง MCP Registry ภายใต้เนมสเปซที่ผ่านการยืนยันตัวตน `server/discover`, ซึ่งเป็นข้อมูลปัจจุบันและแยกตามการเชื่อมต่อ แค็ตตาล็อกเครื่องมือที่อนุญาตให้คุณเรียกใช้ได้สำหรับผู้ใช้แต่ละคน | `notifications/tools/list_changed` และส่วนอื่น ๆ ในตระกูล `list_changed` ซึ่งระบุเพียงว่ารายการมีการเปลี่ยนแปลง และไม่มีอาร์กิวเมนต์ เพย์โหลด หรือเคอร์เซอร์ `notifications/resources/updated`. Tasks ซึ่งติดตามการดำเนินการที่ไคลเอ็นต์เริ่มเอง |
| **การรองรับใน `mcp==2.3.0`** | ไม่มี | ไม่มี แล็บนี้ดึงข้อมูลและตรวจสอบการ์ดด้วยโค้ดของตัวเอง | ไม่มี |
| **ในแล็บนี้** | นำมาเปรียบเทียบ ไม่ได้รัน | ส่วนเสริม [เวอร์ชันเบต้า](README.md#elective-check-a-server-card-against-serverdiscover) | นำมาเปรียบเทียบ ไม่ได้รัน |

สำหรับรายการใน Registry, Server Card, `server/discover`, และ `tools/list`
ที่นำมาเปรียบเทียบเคียงกัน ดูที่
[สี่วิธีในการเรียนรู้เกี่ยวกับเซิร์ฟเวอร์](README.md#four-ways-to-learn-about-a-server).

## การค้นหา Skills ที่ผูกกับต้นทาง

อัตลักษณ์ของ skill คือคู่ของป้ายกำกับที่โฮสต์กำหนดให้เซิร์ฟเวอร์ที่ให้บริการ
skill นั้นและ URI ของ skill เซิร์ฟเวอร์สองแห่งอาจให้บริการ
`skill://refunds/SKILL.md`และเป็น skill คนละรายการที่ไม่เกี่ยวข้องกัน

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. เซิร์ฟเวอร์ประกาศ `resources` และ `io.modelcontextprotocol/skills` ใน
   `server/discover`ไคลเอ็นต์เรียกใช้ `skills/list` และ `skills/get` ก็ต่อเมื่อ
   เห็นการประกาศนั้น
2. `skills/list` ส่งคืน frontmatter ของแต่ละ skill และ manifest ที่ครบถ้วนของ
   ไฟล์ พร้อมไดเจสต์ SHA-256 และขนาดไฟล์ เมื่อโฮสต์มีเพียง URI
   `skills/get` จะส่งคืนรายการนั้นรายการเดียว URI ที่ไม่รู้จักจะส่งคืน `-32602`.
3. เมื่อโฮสต์อ่านไฟล์ที่อยู่ในรายการ MUST ตรวจสอบขนาดและไดเจสต์ และ
   MUST NOT ใช้เนื้อหาที่ไม่ตรงกัน อีกทั้ง MUST เปรียบเทียบ
   `SKILL.md` frontmatter กับรายการด้วย
4. โฮสต์ MUST ติดป้ายกำกับเนื้อหา skill ด้วยเซิร์ฟเวอร์ต้นทาง ณ จุดที่
   เนื้อหานั้นเข้าสู่บริบทของโมเดล และ MUST ระบุเซิร์ฟเวอร์ด้วยป้ายกำกับที่โฮสต์กำหนด
   ไม่ใช่ด้วย `serverInfo.name`.
5. หากโฮสต์บันทึกการอนุมัติไว้ MUST ผูกการอนุมัตินั้นกับทุก `uri` และ
   `digest` ในรายการ หากชุดข้อมูลเปลี่ยนไป การอนุมัติจะถูกเพิกถอน และ
   โฮสต์ MUST ขออนุมัติอีกครั้งก่อนโหลดหรือเรียกใช้

การค้นหาไม่ได้หมายถึงการอนุญาต โฮสต์ MUST ถือว่าเนื้อหา skill เป็นข้อมูลนำเข้าที่ไม่น่าเชื่อถือ
และ MUST NOT ถือว่าเนื้อหานั้นมีอำนาจสูงกว่าบริบทอื่น โค้ดฝั่งโฮสต์สำหรับ
การเรียกใช้ และฟิลด์ `allowed-tools` ต้องได้รับการอนุมัติโดยชัดแจ้งสำหรับแต่ละ skill ข้อกำหนด
อนุญาตให้โฮสต์กำหนดให้ต้องได้รับการอนุมัติก่อนโหลดได้ แนวทางของแล็บนี้คือ
ทำเช่นนั้น และขออนุมัติอีกครั้งทุกครั้งที่ manifest เปลี่ยนแปลง

ส่วนเสริม [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
จะทดสอบแต่ละขั้นตอนที่มีหมายเลขกับสแนปช็อตที่บันทึกไว้ใน
`SkillsElectiveTests` ภายใน
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
ไม่มี `skills/list` เซิร์ฟเวอร์ในแล็บนี้ที่ใช้งานจริง

## การดึงข้อมูล Server Card สาธารณะ

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ไคลเอ็นต์ที่ค้นหาระดับโดเมน SHOULD ลองใช้
   `/.well-known/ai-catalog.json`.
2. รายการ Server Card มี `identifier`, มี `type` ของ
   `application/mcp-server-card+json`, และมีอย่างใดอย่างหนึ่งจากสองรายการนี้เท่านั้น: `url` หรือ `data`.
3. ไคลเอ็นต์ SHOULD ส่ง `Accept: application/mcp-server-card+json` เมื่อ
   ได้รับการ์ด เซิร์ฟเวอร์ MAY โฮสต์การ์ดของตนที่
   `<streamable-http-url>/server-card`.
4. การ์ดที่โฮสต์ไว้ MUST ใช้ HTTPS ในสภาพแวดล้อมใช้งานจริง HTTP ใช้สำหรับการพัฒนาภายในเครื่อง
   เท่านั้น ซึ่งเป็นเหตุผลที่ส่วนเสริมนี้ใช้ `127.0.0.1`.
5. ไคลเอ็นต์ SHOULD ตรวจสอบคำกล่าวอ้างในการ์ดกับการเชื่อมต่อจริง และ
   เลือกใช้ค่าจากขณะทำงานเมื่อค่าไม่ตรงกัน ไคลเอ็นต์ MUST NOT ถือว่าเนื้อหาในการ์ด
   เป็นข้อมูลที่เชื่อถือได้สำหรับการตัดสินใจด้านความปลอดภัยหรือการควบคุมการเข้าถึง

การค้นหาไม่ได้หมายถึงการอนุญาต การ์ดเป็นคำอธิบายสาธารณะที่ให้ไว้ล่วงหน้า โดย
ไม่ได้แจกแจงเครื่องมือ ไม่ได้แยกตามผู้ใช้ และการรองรับส่วนขยายจะ
เจรจาตกลงกันใน `server/discover`.

## การส่ง Events จากระบบต้นทาง

ลำดับนี้แสดงการส่งข้อมูลแบบสำรวจ การส่งแบบ push และ webhook จะส่ง
รูปแบบ occurrence เดียวกัน

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. ไคลเอ็นต์ MUST NOT ส่งคำขอ `events/*` ไปยังเซิร์ฟเวอร์ที่ยังไม่ได้
   ประกาศส่วนขยาย
2. `events/list` อธิบายประเภท Event แต่ละประเภท ไคลเอ็นต์สมัครรับข้อมูลด้วยชื่อ
   และอาร์กิวเมนต์ โดย `null` เคอร์เซอร์หมายถึง “เริ่มตั้งแต่ตอนนี้”
3. occurrence แต่ละรายการคือ `{eventId, name, timestamp, data, cursor}`. ไคลเอ็นต์
   บันทึกเคอร์เซอร์และกลับมาทำงานต่อจากตำแหน่งนั้น
4. `truncated: true` หมายความว่าอาจมี Events ที่ข้ามไป ไคลเอ็นต์ SHOULD ถือว่า
   เป็นช่องว่างและบันทึกเคอร์เซอร์ใหม่
5. MUST ปฏิบัติต่อเพย์โหลดด้วยความระมัดระวังเช่นเดียวกับผลลัพธ์จากเครื่องมือ และ
   ไคลเอ็นต์ SHOULD ทำความสะอาดหรือแยกเพย์โหลดในแซนด์บ็อกซ์ก่อนส่งถึงโมเดล

การค้นหาไม่ได้หมายถึงการอนุญาต การได้รับ Event ไม่ได้อนุญาตให้เอเจนต์
ดำเนินการ การเรียกใช้เครื่องมือเพื่อติดตามผลต้องผ่านการอนุญาต MCP ตามปกติ และใน
โฮสต์อย่างแล็บนี้ ต้องผ่านขั้นตอนอนุมัติเครื่องมือเดียวกัน

> [!NOTE]
> โฟลว์ทั้งสามนี้เป็นเบต้าและเป็นทางเลือก คุณไม่จำเป็นต้องใช้เพื่อเรียน
> จบแล็บ ดู [ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview)
> เพื่อดูสถานะปัจจุบันก่อนนำรายการใดไปต่อยอด

## ที่มาของข้อมูล

สถานะและวันที่ของสถานะ:

- [ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview),
  เป็นแหล่งอ้างอิงของป้ายกำกับสถานะแต่ละรายการและคำอธิบายเบต้า ประวัติใน
  `modelcontextprotocol/modelcontextprotocol` แสดงวันที่ของป้ายกำกับ:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills และ Server
  Cards) และ `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “ย้ายข้อกำหนด Skills ไปเป็นข้อกำหนด/เบต้า/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “เพิ่มข้อกำหนดส่วนขยาย Events ในสถานะเบต้า”, 2026-11-19
- วันที่ของคำขอ pull ของ SEP มาจาก GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  และ [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

โฟลว์และกฎ:

- Skills:
  [ภาพรวม](https://modelcontextprotocol.io/extensions/skills/overview) และ
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (การเจรจาต่อรองความสามารถ L35-67, URI ของ skill L196-205, ความถูกต้องครบถ้วน L476-512,
  ข้อควรพิจารณาด้านความปลอดภัย L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) และ
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI ที่รู้จักกันดี L20-31, รายการแค็ตตาล็อก L33-43, โฟลว์ไคลเอ็นต์ L102-126,
  ความสอดคล้อง L146-179, ตำแหน่งที่โฮสต์ L181-200, ความปลอดภัยของการขนส่ง
  L287-290).
- Events:
  [ภาพรวม](https://modelcontextprotocol.io/extensions/events/overview) และ
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (บทนำ L11-17, ทางเลือกสำรอง L78, เคอร์เซอร์การสำรวจข้อมูล L281, ช่องว่าง L689,
  เพย์โหลดที่ไม่น่าเชื่อถือ L823-831, การอนุญาต L837-843).
- skill ของผู้ให้บริการ:
  [ใช้ skill กับเอเจนต์ Microsoft Foundry (เวอร์ชันตัวอย่าง)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  ยังไม่มีการยืนยันว่าฟีเจอร์ดังกล่าวใช้ skill ที่ให้บริการผ่าน MCP ได้หรือไม่
- การรองรับของ SDK: การค้นหาในแพ็กเกจ `mcp==2.3.0` ที่ติดตั้งสำหรับชื่อเมธอด
  และตัวระบุส่วนขยายข้างต้นไม่พบรายการที่ตรงกัน

กลับไปที่ [แล็บ](README.md) หรือไปที่ [การมีส่วนร่วมจากชุมชน](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
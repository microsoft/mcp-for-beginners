# ส่วนขยาย Tasks: ส่งคืน task ไม่ใช่ promise

บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

การเรียกใช้เครื่องมือบางอย่างใช้เวลานานเกินกว่าที่ไคลเอ็นต์ควรรอ ด้วย
ส่วนขยายนี้ เซิร์ฟเวอร์สามารถตอบกลับ `tools/call` ด้วยแฮนเดิล task แทนที่จะส่ง
ผลลัพธ์ ไคลเอ็นต์บันทึกแฮนเดิลนั้น ตัดการเชื่อมต่อ แล้วกลับมาถามอีกครั้งภายหลัง
แม้จะรีสตาร์ตแล้วก็ยังถามได้

ลองนึกถึง task เหมือนบัตรรับฝากเสื้อโค้ต คุณฝากเสื้อโค้ตแล้วได้รับ
บัตรแทนการรออยู่ที่เคาน์เตอร์ คุณออกไปได้ แล้วกลับมาพร้อมบัตรเพียงใบเดียว
เพื่อถามว่าเสื้อโค้ตพร้อมหรือยัง อย่างไรก็ตาม บัตรไม่ได้พิสูจน์ว่า
เสื้อโค้ตเป็นของคุณ พนักงานจึงยังต้องตรวจสอบว่าคุณเป็นใคร

> [!IMPORTANT]
> Tasks เป็น **ส่วนขยาย**, อย่างเป็นทางการของ MCP ไม่ใช่ส่วนหนึ่งของโปรโตคอลหลัก ภาพรวม
> [ส่วนขยาย](https://modelcontextprotocol.io/extensions/overview)
> ระบุว่าเป็น **เบตา**, ระหว่างทางไปสู่ Core (ตรวจสอบเมื่อ 2026-12-04; หน้านี้
> ไม่ได้ระบุวันที่ของขั้นตอนดังกล่าว)ไคลเอ็นต์และเซิร์ฟเวอร์จะใช้ส่วนขยายนี้ได้ก็ต่อเมื่อ
> ทั้งสองฝ่ายเจรจาตกลงกันแล้ว Python SDK 2.3.0 ไม่มีการใช้งาน Tasks ในตัว
> มีเฉพาะประเภท task แบบทดลองรุ่นเก่า 2025-11-25 เท่านั้น แล็บนี้
> จึงนำสัญญาการสื่อสารของส่วนขยายมาใช้งานเอง โดยใช้ฮุกส่วนขยายของ SDK:
> และ `Extension` บนเซิร์ฟเวอร์ และ `MethodBinding` และ `ClientExtension`
> บนไคลเอ็นต์ `ResultClaim` บนไคลเอ็นต์

## วัตถุประสงค์การเรียนรู้

- เลือกใช้ `io.modelcontextprotocol/tasks` สำหรับแต่ละคำขอ และแสดงให้เห็นว่า
  เซิร์ฟเวอร์จะไม่ใช้ Tasks กับไคลเอ็นต์ที่ไม่ได้เลือกใช้ส่วนขยายนี้
- จัดการผลลัพธ์ทั้งสองรูปแบบจากเครื่องมือเดียว: แบบทันที `CallToolResult` และ
  แบบ `CreateTaskResult` ที่มี `resultType: "task"`.
- บันทึกแฮนเดิล task รีสตาร์ตไคลเอ็นต์และเซิร์ฟเวอร์ แล้วตรวจสอบสถานะของ
  แฮนเดิลเดิมจนเสร็จสิ้นด้วย `tasks/get`.
- ปฏิบัติตามค่า `pollIntervalMs`ที่เซิร์ฟเวอร์แนะนำ และใช้การหน่วงเวลาแบบ backoff
  พร้อม jitter เมื่อเซิร์ฟเวอร์ไม่ได้แนะนำค่าไว้
- ตอบคำขอข้อมูลระหว่างดำเนินงานของ task ด้วย `tasks/update`.
- อ่านผลลัพธ์และข้อผิดพลาดเมื่อสิ้นสุด และถือว่า `tasks/cancel` เป็นคำขอ
  ไม่ใช่การรับประกัน
- ปฏิเสธไม่ให้ผู้เรียกใช้รายอื่นใช้แฮนเดิล task
- ใช้กฎทั่วไปของการเจรจาต่อรองส่วนขยายจาก SEP-2133 กับ
  ส่วนขยายใดๆ ไม่ใช่เฉพาะ Tasks

## ข้อกำหนดเบื้องต้น

ทำบทเรียน [คำขอแบบไร้สถานะ](../../03-GettingStarted/17-stateless-core/README.md),
[คำขอแบบไปกลับหลายรอบ](../../03-GettingStarted/18-multi-round-trip/README.md),
และ [คุณลักษณะโปรโตคอลขั้นสูง](../mcp-protocol-features/README.md)ให้เสร็จก่อน บทเรียน
คำขอแบบไปกลับหลายรอบอธิบาย `inputRequests` และ `inputResponses`ซึ่ง
Tasks นำมาใช้ซ้ำ

| ภาษา | รันไทม์ | SDK ที่ตรึงเวอร์ชันไว้ | คำแนะนำ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [โซลูชัน Python](solution/python/README.md) |

ไม่จำเป็นต้องใช้ทรัพยากรบนคลาวด์หรือข้อมูลรับรองโมเดล การสาธิตใช้
การส่งข้อมูลผ่าน stdio การทดสอบยังรันเซิร์ฟเวอร์ผ่าน Streamable HTTP ในหน่วยความจำ
โดยมีผู้เรียกใช้ตัวอย่างสองราย ควรเผื่อเวลาประมาณ 60 ถึง 75 นาที

## รู้ว่าเมื่อใดควรใช้ task

คุณลักษณะ MCP หลายอย่างเกี่ยวข้องกับเรื่อง “ใช้เวลาสักพัก” แต่ตอบคำถามที่แตกต่างกัน
คำถามที่แตกต่างกัน

| กลไก | คำถามที่ตอบ | ใช้งานได้นานเท่าใด |
| --- | --- | --- |
| การแจ้งความคืบหน้า | “คำขอนี้ดำเนินไปถึงไหนแล้ว?” | เฉพาะขณะที่สตรีมการตอบกลับของคำขอยังเปิดอยู่ ดู [คุณลักษณะโปรโตคอลขั้นสูง](../mcp-protocol-features/README.md#progress-and-cancellation). |
| การสมัครรับข้อมูล | “แจ้งฉันเมื่อแค็ตตาล็อกเปลี่ยนแปลง” | เฉพาะขณะที่ `subscriptions/listen` สตรีมยังเปิดอยู่ ดู [การสมัครรับข้อมูล](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | “ฉันจะกลับมาถามอีกทีภายหลัง” | เซิร์ฟเวอร์เก็บสถานะของ task ไว้ จึงยังคงอยู่แม้ตัดการเชื่อมต่อ จนกว่า TTL จะหมดอายุ |
| คีย์ idempotency หรือคีย์การดำเนินการ | “คุณดำเนินการนี้ไปแล้วหรือยัง?” | ตราบใดที่แอปพลิเคชันของคุณจัดเก็บคีย์นั้นไว้ นี่เป็นตัวเลือกในการออกแบบแอปพลิเคชัน ไม่ใช่คุณลักษณะของ MCP |

คีย์ idempotency ป้องกันไม่ให้การเรียกซ้ำทำให้เกิดผลข้างเคียงซ้ำ ID ของงาน
ที่เครื่องมือส่งกลับมาเป็นข้อความ เป็นเพียงเนื้อหาในผลลัพธ์ทั่วไป ในทั้งสอง
กรณี ไคลเอ็นต์ MCP ทั่วไปจะตรวจสอบผลลัพธ์ด้วยการ polling ไม่ได้ และเซิร์ฟเวอร์จะไม่
ส่งคืน `resultType: "task"`ด้วย Tasks โปรโตคอลจะกำหนด
แฮนเดิล วิธี polling การแลกเปลี่ยนข้อมูลนำเข้า และสถานะเมื่อสิ้นสุดไว้เอง ดังนั้น
ไคลเอ็นต์ใดก็ตามที่รองรับส่วนขยายนี้จึงติดตาม task ได้

## เจรจาต่อรองส่วนขยาย

ส่วนขยายทั้งหมดใช้กฎเดียวกัน ไม่ว่าคุณจะใช้ส่วนขยายใดก็ตาม หน้า
[การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ระบุว่า:

- ตัวระบุส่วนขยาย **ต้อง** เป็นไปตามกฎการตั้งชื่อ `_meta` คีย์ โดยมี
  คำนำหน้าที่ต้องมี ตัวระบุอย่าง `tasks` เพียงลำพังจึงไม่ถูกต้อง
- หากฝ่ายหนึ่งรองรับส่วนขยาย แต่อีกฝ่ายไม่รองรับ ฝ่ายที่รองรับ
  ส่วนขยายนั้น **ต้อง** เปลี่ยนกลับไปใช้พฤติกรรมของโปรโตคอลหลัก หรือปฏิเสธ
  คำขอพร้อมข้อผิดพลาดที่เหมาะสม
- ส่วนขยาย **ควร** ระบุพฤติกรรมสำรองที่คาดหวังไว้ในเอกสาร

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) เพิ่มเติมว่า
คำนำหน้าของผู้ผลิต **ควร** เป็นชื่อโดเมนแบบกลับลำดับ เช่น
`io.modelcontextprotocol` หรือ `com.example`ส่วนขยายอย่างเป็นทางการใช้คำนำหน้า
`io.modelcontextprotocol` นี้

ใน 2026-07-28 ไม่มีการจับมือเจรจา ดังนั้นจึงเจรจาต่อรองทุกคำขอ
ไคลเอ็นต์ประกาศส่วนขยายใน `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

เซิร์ฟเวอร์ประกาศตัวระบุเดียวกันภายใต้ `capabilities.extensions` ใน
ผลลัพธ์ `server/discover` ของเซิร์ฟเวอร์ ค่า `{}` หมายถึง “รองรับ โดยไม่มีการตั้งค่า”

แล็บนี้ระบุพฤติกรรมสำรองไว้ดังนี้:

| ไคลเอ็นต์ไม่ประกาศ Tasks และเรียกใช้... | เซิร์ฟเวอร์... | เหตุผล |
| --- | --- | --- |
| `generate_report` | เรียกใช้รายงานแบบซิงโครนัสและส่งคืนผลลัพธ์ทั่วไปที่เสร็จสมบูรณ์ | การเปลี่ยนกลับไปใช้พฤติกรรมหลักทำได้ เซิร์ฟเวอร์จึงทำงานต่อได้อย่างเหมาะสมเมื่อไม่มีส่วนขยาย |
| `generate_report` ด้วย `require_approval: true` | ส่งคืนข้อผิดพลาด `-32021` ด้วย `data.requiredCapabilities.extensions`. | การอนุมัติระหว่างดำเนินงานต้องใช้ task ดังนั้นเซิร์ฟเวอร์จึงต้องปฏิเสธคำขอ |
| `tasks/get`, `tasks/update`หรือ `tasks/cancel` | ส่งคืนข้อผิดพลาด `-32021`. | ข้อกำหนด Tasks กำหนดให้ทำเช่นนี้กับไคลเอ็นต์ที่ไม่ได้ประกาศส่วนขยาย |

SDK ยังบังคับใช้กฎคำนำหน้าด้วย การกำหนดคลาสย่อย `Extension` ของ
ที่มีตัวระบุไม่มีคำนำหน้า จะทำให้เกิด `TypeError` ทันทีที่ Python อ่าน
คลาสดังกล่าว

## การทำงานของ task

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

task จะอยู่ในหนึ่งในห้าสถานะเสมอ

| สถานะ | สถานะสุดท้าย | มีอะไรบ้าง `tasks/get` รวมอยู่ด้วย |
| --- | --- | --- |
| `working` | ไม่ | `pollIntervalMs` เมื่อเซิร์ฟเวอร์แนะนำค่าไว้ |
| `input_required` | ไม่ | `inputRequests`โดยเก็บคำขอที่ยังดำเนินการอยู่ทั้งหมดไว้ |
| `completed` | ใช่ | `result`ผลลัพธ์ของคำขอเดิม แม้ว่า `isError: true` |
| `failed` | ใช่ | `error`ข้อผิดพลาด JSON-RPC ที่ทำให้ task สิ้นสุด |
| `cancelled` | ใช่ | ไม่มีข้อมูลเพิ่มเติม |

## เรียกใช้แล็บ

ตั้งค่า [โซลูชัน Python](solution/python/README.md)แล้วเรียกใช้คำสั่งนี้จาก
`solution/python`:

```powershell
python -W error client.py
```

ไคลเอ็นต์เริ่มกระบวนการเซิร์ฟเวอร์แยกกันสามกระบวนการผ่าน stdio ทั้งสามใช้
ไฟล์ SQLite เดียวกัน คุณจะเห็นผลลัพธ์ลักษณะนี้:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| ผลลัพธ์ | สิ่งที่แสดงให้เห็น |
| --- | --- |
| `protocolVersion` | ไคลเอ็นต์และเซิร์ฟเวอร์ใช้ 2026-07-28 |
| `withoutExtension` | เมื่อไม่ได้เลือกใช้ส่วนขยาย เครื่องมือเดียวกันจะส่งคืนผลลัพธ์ทั่วไป และไม่มีการสร้าง task |
| `approvalWithoutExtension` | คำขอที่ไม่สามารถทำให้เสร็จได้หากไม่มี task ถูกปฏิเสธด้วย `-32021`. |
| `handle` | หลังเลือกใช้ส่วนขยาย เซิร์ฟเวอร์ส่งคืนแฮนเดิล task ไคลเอ็นต์บันทึกไว้แล้วตัดการเชื่อมต่อ |
| `input requested` | ไคลเอ็นต์ใหม่ที่สื่อสารกับกระบวนการเซิร์ฟเวอร์ใหม่ ตรวจสอบแฮนเดิลที่บันทึกไว้และพบว่า task ต้องได้รับการอนุมัติ |
| `resumed` | หลังได้รับการอนุมัติ task ก็เสร็จสมบูรณ์พร้อมข้อความรายงานเดิม |

### อ่านการติดตามการสื่อสาร

การเรียกใช้ผ่าน Streamable HTTP ถูกบันทึกไว้ใน
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
แสดงการแลกเปลี่ยนข้อมูลแปดครั้ง: `server/discover`การเรียก `tools/call` ที่ส่งคืน
task การตรวจสอบสถานะสี่ครั้ง การ `tasks/get` แจ้งข้อมูล `tasks/update`และผลลัพธ์สุดท้าย `tasks/get`.
ทุกคำขอมี `io.modelcontextprotocol/protocolVersion: 2026-07-28`
อยู่ใน `_meta`Task ID ถูกแทนที่ด้วย `<taskId>`นี่คือการตรวจสอบสถานะที่พบว่า
task กำลังรอข้อมูลนำเข้า:

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

ข้อความตัวอย่างนี้ละบางฟิลด์ไว้ เช่น `createdAt`, `ttlMs`ของคำขอ
elicitation `requestedSchema`และ `_meta`ของเซิร์ฟเวอร์ สังเกตว่า
`tasks/get` ผลลัพธ์ใช้ `resultType: "complete"`เฉพาะ `CreateTaskResult`
จาก `tools/call` ใช้ `"task"`.

หากต้องการตรวจสอบ trace ที่คอมมิตแล้ว ให้เรียกใช้ `python -W error wire_trace.py --check`
จาก `solution/python`.

## รู้กฎ

กฎเหล่านี้มาจาก
[ข้อกำหนด Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
เว้นแต่ตารางจะระบุไว้เป็นอย่างอื่น คำสำคัญตรงกับที่ใช้ในข้อกำหนดทุกประการ

| กฎ | คำสำคัญ | ตำแหน่งที่พบในแล็บ | แหล่งที่มา |
| --- | --- | --- | --- |
| เซิร์ฟเวอร์ส่งคืน `CreateTaskResult` ให้ไคลเอ็นต์ที่ไม่ได้ใส่ส่วนขยายไว้ในคำขอนั้น | **ห้ามเด็ดขาด** | `intercept_tool_call` ตรวจสอบส่วนขยายที่ประกาศในคำขอก่อน | [การเจรจาต่อรองความสามารถ][spec-negotiation] |
| เซิร์ฟเวอร์ส่งคืน `CreateTaskResult` ตามดุลยพินิจของตนเองในแต่ละคำขอ | **อาจ** | `word_count` ตอบกลับทันทีเสมอ `generate_report` ส่งคืน task | [การเจรจาต่อรองความสามารถ][spec-negotiation] |
| ไคลเอ็นต์ที่ประกาศส่วนขยายพร้อมจัดการได้ทั้ง `CallToolResult` หรือ `CreateTaskResult` | **ต้อง** | `TasksClientExtension` ระบุ `resultType: "task"`. | [การเจรจาต่อรองความสามารถ][spec-negotiation] |
| เซิร์ฟเวอร์ที่ไม่สามารถให้บริการไคลเอ็นต์ที่ไม่ประกาศส่วนขยายได้หากไม่มี task จะส่งคืน `-32021` และระบุชื่อส่วนขยาย | **ต้อง** | `require_approval` หากไม่ได้เลือกใช้ส่วนขยาย | [การเจรจาต่อรองความสามารถ][spec-negotiation] |
| `resultType` คือ `"task"` ใน `CreateTaskResult` และไม่อยู่ในผลลัพธ์อื่นใด | **ต้อง**, **ห้ามเด็ดขาด** | แฮนเดิลใช้ `"task"`. `tasks/*` ผลลัพธ์ใช้ `"complete"`. | [ผลลัพธ์หลายรูปแบบ][spec-polymorphic] |
| เซิร์ฟเวอร์ส่งคืน `CreateTaskResult` หลังจากสร้าง task อย่างถาวรแล้วเท่านั้น | **ห้ามเด็ดขาด** | การแทรกข้อมูลใน SQLite จะคอมมิตก่อนส่งคืนแฮนเดิล | [การสร้าง task][spec-creation] |
| ไคลเอ็นต์ปฏิบัติตาม `pollIntervalMs`ซึ่งอาจเปลี่ยนแปลงได้ระหว่างที่ task กำลังดำเนินการ | **ควร**, **อาจ** | `TaskClient.wait` ใช้ช่วงเวลาล่าสุด: 250 ms ขณะกำลังทำงาน และ 1000 ms ขณะรอข้อมูลนำเข้า | [การตรวจสอบสถานะ task][spec-polling] |
| ไคลเอ็นต์บันทึก task ID ไว้ เพื่อให้กลับมาตรวจสอบสถานะต่อได้หลังรีสตาร์ต | **ควร** | `save_handle` และ `load_handle` | [การตรวจสอบสถานะ task][spec-polling] |
| สำหรับ `input_required`, `inputRequests` มีคำขอที่ยังดำเนินการอยู่ทั้งหมด | **ต้อง** | `tasks/get` ส่งคืน `approval-1` จนกว่าจะได้รับคำตอบ | [การตรวจสอบสถานะ task][spec-polling] |
| ไคลเอ็นต์ถือว่าแต่ละรายการ `inputRequests` เหมือนคำขอเดี่ยวที่เทียบเท่ากัน | **ต้อง** | นโยบายคำตอบเริ่มต้น `decline_all`ปฏิเสธทุกอย่างที่บุคคลยังไม่ได้ตรวจสอบ | [คำขออัปเดต task][spec-update] |
| คีย์แต่ละ `inputRequests` รายการไม่ซ้ำกันตลอดอายุของ task | **ต้อง** | `approval-1` ส่งออกเพียงครั้งเดียว ไคลเอ็นต์ตอบแต่ละคีย์เพียงครั้งเดียว | [คำขออัปเดต task][spec-update] |
| เซิร์ฟเวอร์รับทราบ `tasks/update` โดยส่งผลลัพธ์ว่าง และละเว้นคีย์ที่ไม่อยู่ระหว่างดำเนินการ | **ต้อง**, **ควร** | คีย์ที่ไม่รู้จักและคีย์ที่ซ้ำกันจะได้รับการรับทราบ แต่ไม่มีผลใด ๆ | [คำขออัปเดตงาน][spec-update] |
| การยกเลิกใช้ `tasks/cancel`ไม่ใช้ `notifications/cancelled` | **ต้องไม่** | `TaskClient.cancel` | [การยกเลิกงาน][spec-cancel] |
| หลังจากรับทราบการยกเลิกแล้ว สถานะอาจยังคงเป็น `working` และอาจสิ้นสุดในสถานะอื่นที่ไม่ใช่ `cancelled` | **อาจ** | งานที่กำลังดำเนินการจะหยุดที่ขั้นตอนถัดไป งานที่เสร็จสมบูรณ์จะยังคง `completed`. | [การยกเลิกงาน][spec-cancel] |
| `failed` จะไม่ใช้กับผลลัพธ์ของเครื่องมือที่มี `isError: true`งานที่ล้มเหลวจะมี `error`และควรมี `statusMessage` | **ต้องไม่**, **ต้อง**, **ควร** | การอนุมัติที่ถูกปฏิเสธคือ `completed` โดยมี `isError`ข้อผิดพลาดของตัวแสดงผลคือ `failed` โดยมี `-32603`. | [ข้อผิดพลาดในการดำเนินงาน][spec-exec-errors] |
| บน Streamable HTTP ไคลเอ็นต์จะกำหนด `Mcp-Name` เป็น `params.taskId` สำหรับ `tasks/get`, `tasks/update`และ `tasks/cancel` | **ต้อง** | โมเดลคำขอจะกำหนด `name_param = "taskId"`ดังนั้น SDK จึงเติมส่วนหัวให้ | [ส่วนหัวสำหรับการกำหนดเส้นทาง][spec-routing] |
| ที่ไม่ถูกต้องหรือไม่รู้จัก `taskId` ส่งกลับ `-32602` | **ต้อง** สำหรับ `tasks/get`, **ควร** สำหรับการอัปเดตและการยกเลิก | ทั้งสามเมธอดส่งกลับ `-32602` "Failed to retrieve task: Task not found" | [ข้อผิดพลาดของโปรโตคอล][spec-protocol-errors] |
| ไคลเอ็นต์ที่ไม่ได้ประกาศแต่ส่ง `tasks/get`, `tasks/update`หรือ `tasks/cancel` จะได้รับ `-32021` | **ต้อง** | `_load` เรียกใช้ `require_client_extension`. | [ข้อผิดพลาดของโปรโตคอล][spec-protocol-errors] |
| ID งานมีเอนโทรปีมากพอที่บุคคลที่สามจะเดาไม่ได้ | **ต้อง** | `secrets.token_urlsafe(32)` | [ข้อควรพิจารณาด้านความปลอดภัย][spec-security] |
| เซิร์ฟเวอร์จะตรวจสอบสิทธิ์และอนุญาตคำขอของงานทุกคำขอ | **ต้อง** | งานแต่ละรายการจะจัดเก็บพร้อมเจ้าของ และโหลดได้เฉพาะสำหรับเจ้าของรายนั้น | [ข้อควรพิจารณาด้านความปลอดภัย][spec-security] |
| เมื่อพ้น TTL แล้ว เซิร์ฟเวอร์อาจกำหนดสถานะงานเป็น `failed` และลบงานนั้น | **อาจ** | แล็บจะลบงานที่หมดอายุและส่งกลับ `-32602` "Task has expired" | [การสำรวจสถานะงาน][spec-polling] |
| บน HTTP เซิร์ฟเวอร์จะปฏิเสธ `Mcp-Name` ส่วนหัวที่ไม่ตรงกับเนื้อหาคำขอด้วย HTTP 400 และ `-32020` | **ต้อง** (หลัก) | `check_routing_header` | [การตรวจสอบความถูกต้องของเซิร์ฟเวอร์ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### แนวทางปฏิบัติในแล็บนี้

ตัวเลือกเหล่านี้ไม่ใช่ข้อกำหนดของสเปก แต่เป็นแนวปฏิบัติทางวิศวกรรมที่
ทำให้แล็บปลอดภัยขึ้นหรือทำตามได้ง่ายขึ้น

- **ใช้ข้อผิดพลาดเดียวกันกับงานของผู้เรียกรายอื่น.** สเปกกำหนดให้มีการ
  ตรวจสอบการอนุญาตในทุกคำขอของงาน แต่ไม่ได้ระบุข้อผิดพลาดสำหรับ
  ผู้เรียกที่ไม่ถูกต้อง แล็บจะส่งกลับข้อผิดพลาด `-32602` "Task not found" แบบเดียวกับกรณีที่ไม่มีงาน
  เพื่อไม่ให้ผู้เรียกรู้ได้ว่างานของผู้อื่น
  มีอยู่หรือไม่
- **หน่วงเวลาแบบเพิ่มขึ้นพร้อมค่าผันแปรสุ่ม.** เมื่อเซิร์ฟเวอร์แนะนำช่วงเวลา ไคลเอ็นต์จะ
  รอตามช่วงเวลานั้นบวกค่าผันแปรสุ่มสูงสุด 10% ซึ่งช่วยกระจายคำขอจาก
  ไคลเอ็นต์จำนวนมาก หากไม่มีคำแนะนำ จะเพิ่มเวลาหน่วงจาก 1 วินาทีจนถึงสูงสุด 30
  วินาที
- **`Mcp-Name` การตรวจสอบความถูกต้องสำหรับ `tasks/*`.** ตารางส่วนหัวหลักระบุ
  `Mcp-Name` เฉพาะสำหรับ `tools/call`, `resources/read`และ `prompts/get`และ
  SDK จะตรวจสอบเฉพาะเมธอดเหล่านั้น เนื่องจากสเปก Tasks กำหนดให้ไคลเอ็นต์
  ส่ง `Mcp-Name` เพื่อกำหนดเส้นทาง แล็บจึงใช้กฎการตรวจสอบความถูกต้องของเซิร์ฟเวอร์หลัก
  กับ `tasks/*` ด้วย เพื่อให้เราเตอร์และเซิร์ฟเวอร์ไม่เห็นไม่ตรงกันว่า
  คำขอนั้นเป็นของงานใด
- **เวิร์กเกอร์แบบทำงานเมื่อถูกเรียก.** รายงานจำลองจะเลื่อนไปหนึ่งขั้นทุกครั้งที่
  โหลดงาน โดยอิงตามนาฬิกา วิธีนี้ทำให้การทดสอบมีผลลัพธ์ที่กำหนดได้แน่นอน
  เซิร์ฟเวอร์จริงจะทำงานเบื้องหลังหรือใช้คิว
- **การจัดเก็บด้วย SQLite.** SQLite ก็เพียงพอที่จะพิสูจน์ว่างานยังอยู่หลังจาก
  รีสตาร์ต การติดตั้งใช้งานที่มีเซิร์ฟเวอร์หลายอินสแตนซ์ต้องใช้พื้นที่จัดเก็บร่วม
  หรือกำหนดเส้นทางด้วย `Mcp-Name` ไปยังอินสแตนซ์ที่เก็บงานนั้น
- **ผู้ใช้ภายในเครื่องบน stdio.** stdio ไม่มีการตรวจสอบสิทธิ์ ดังนั้นงาน stdio ทุกงานจึงเป็นของ
  ผู้ใช้ในเครื่อง ส่วนงานผ่าน HTTP จะเป็นของผู้เรียกที่ผ่านการ
  ตรวจสอบสิทธิ์แล้ว
- **โทเค็นตัวอย่างแบบกำหนดตายตัว.** การทดสอบ HTTP ยอมรับ `alice-token` และ
  `bob-token`เซิร์ฟเวอร์จริงจะตรวจสอบโทเค็นที่เซิร์ฟเวอร์การอนุญาต
  ออกให้

> [!WARNING]
> ID งานไม่ได้เป็นหลักฐานว่าผู้เรียกได้รับอนุญาตให้ดูงานนั้น สเปกอนุญาตให้เซิร์ฟเวอร์
> ถือว่า ID งานเป็นโทเค็นผู้ถือสำหรับสถานะที่จัดเก็บไว้เองได้ แต่
> ยังคงกำหนดให้ตรวจสอบสิทธิ์และการอนุญาตในคำขอของงานทุกคำขอ
> ผูกงานแต่ละรายการกับผู้เรียกที่สร้างงานนั้น

## ทำความเข้าใจเซิร์ฟเวอร์

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) กำหนดส่วนขยายไว้หนึ่งคลาส
`intercept_tool_call` ทำงานก่อนการจัดการเครื่องมือตามปกติของ SDK จึงสามารถ
เลือกรูปแบบผลลัพธ์ได้:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` ลงทะเบียน `tasks/get`, `tasks/update`และ `tasks/cancel` เป็น
`MethodBinding` ออบเจ็กต์ที่ SDK ให้บริการเฉพาะที่โปรโตคอลเวอร์ชัน
2026-07-28 เมธอดของงานทุกเมธอดจะโหลดงานด้วยวิธีเดียวกันตามลำดับนี้:

1. ตรวจสอบว่า `Mcp-Name` ตรงกับ `params.taskId` บน HTTP
2. ตรวจสอบว่าคำขอนี้ประกาศส่วนขยายไว้
3. โหลดงานเฉพาะสำหรับผู้เรียกที่เป็นเจ้าของงาน
4. ลบงานและส่งกลับข้อผิดพลาดหาก TTL ของงานหมดอายุแล้ว
5. เลื่อนงานจำลองไปจนถึงเวลาปัจจุบัน

`tasks/cancel` บันทึกเพียงเจตนาที่จะยกเลิก งานที่กำลังดำเนินการจะหยุดเมื่อถึงขอบเขต
ขั้นตอนถัดไป งานที่รอข้อมูลป้อนไม่มีงานที่กำลังดำเนินการอยู่ จึงถูก
ยกเลิกทันที งานที่สิ้นสุดแล้วจะคงสถานะสิ้นสุดไว้

แล็บนี้ไม่ได้ติดตั้งใช้งาน `tasks/result` หรือ `tasks/list`สิ่งเหล่านี้เป็นส่วนหนึ่งของ API งานเชิงทดลอง
รุ่นเก่า และไม่มีอยู่ในส่วนขยายนี้

## ทำความเข้าใจไคลเอ็นต์

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) มีวิธีใช้ task ให้คุณเลือกสองแบบ

- **แบบโปร่งใส.** `TasksClientExtension` ประกาศส่วนขยายและอ้างว่า
  เป็นผลลัพธ์ด้วย `resultType: "task"`. `Client.call_tool` จากนั้นสำรวจสถานะงาน
  ให้คุณและส่งกลับ `CallToolResult`สุดท้าย ดังนั้นโค้ดของคุณจึงมีหน้าตาเหมือนเดิม
  กับการเรียกที่ไม่ได้ใช้ task
- **แบบชัดเจน.** `session.call_tool(..., allow_claimed=True)` ส่งกลับ
  แฮนเดิลดิบ ให้บันทึกไว้ แล้วส่งต่อในภายหลังให้ `TaskClient.wait`ซึ่งจะสำรวจสถานะ ตอบคำขอข้อมูลเข้า
  แต่ละรายการหนึ่งครั้ง และส่งกลับสถานะสุดท้าย

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` แปลง task ที่สิ้นสุดแล้วเป็นสิ่งที่ `tools/call` เมธอดจะ
ส่งกลับ โดยจะโยนข้อผิดพลาด `MCPError` สำหรับ `failed` และ `TaskCancelledError` สำหรับ
`cancelled`.

> [!NOTE]
> ตัวอย่างจะอนุมัติคำขอข้อมูลเข้าโดยอัตโนมัติเพื่อให้ทำงานได้โดยไม่ต้องมี
> คุณ ในโฮสต์จริง ให้แสดงการขอข้อมูลแก่บุคคล เช่นเดียวกับที่คุณจะทำกับ
> คำขอ `elicitation/create` โดยตรง task ไม่ใช่ช่องทางที่มีระดับความน่าเชื่อถือสูงกว่า

## ตรวจสอบพฤติกรรม

จาก [`solution/python`](solution/python/README.md)ให้เรียกใช้การทดสอบทั้ง 21 รายการใน
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

การทดสอบส่วนใหญ่ยังตรวจสอบกรณีเชิงลบด้วย จึงจะล้มเหลวด้วยสาเหตุที่ถูกต้องหาก
พฤติกรรมมีปัญหา

| การทดสอบ | สิ่งที่พิสูจน์ได้ |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | หากไม่เลือกเข้าร่วม การเรียกจะส่งกลับผลลัพธ์ที่สมบูรณ์และที่เก็บ task จะยังว่างอยู่ การเรียกแบบเดียวกันเมื่อเลือกเข้าร่วมจะสร้าง task หนึ่งรายการ |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`และ `tasks/cancel` จากไคลเอ็นต์ที่ไม่ได้ประกาศจะส่งกลับ `-32021` และระบุชื่อส่วนขยาย การยกเลิกที่ถูกปฏิเสธจะไม่มีผล |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | การเรียกที่ไม่สามารถทำงานได้หากไม่มี task จะถูกปฏิเสธ และไม่มีการสร้าง task |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` โฆษณาส่วนขยายที่ 2026-07-28 ส่วนตัวระบุที่ไม่มีคำนำหน้าจะถูกปฏิเสธ |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | ไคลเอ็นต์ที่เลือกเข้าร่วมจะได้รับผลลัพธ์ทันทีจาก `word_count` และได้รับ task จาก `generate_report`อาร์กิวเมนต์ที่ไม่ถูกต้องจะส่งกลับข้อผิดพลาดของเครื่องมือ ไม่ใช่ task |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` ส่งกลับผลลัพธ์สุดท้ายของ task |
| `test_task_survives_client_and_server_restart` | เซิร์ฟเวอร์ใหม่และไคลเอ็นต์ใหม่ที่ใช้ไฟล์ SQLite เดียวกันจะทำงานต่อจากแฮนเดิลที่บันทึกไว้จนเสร็จสมบูรณ์ แฮนเดิลที่บันทึกไว้ไม่มีข้อมูลเจ้าของ ที่เก็บข้อมูลว่างจะส่งกลับ "Task not found" |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | เมื่อปิดค่าผันแปรสุ่มและใช้นาฬิกาจำลอง ไคลเอ็นต์จะรอตามช่วงเวลาที่แนะนำอย่างแม่นยำ (250 ms แล้วตามด้วย 1000 ms ระหว่างรอข้อมูลเข้า)ทุก `tasks/*` คำขอจะมี ID งานอยู่ใน `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | แนวปฏิบัติ: ค่าผันแปรสุ่มจะเพิ่มเวลาเท่านั้นและไม่เกิน 10% หากไม่มีคำแนะนำ เวลาหน่วงจะเพิ่มเป็นสองเท่าจนถึง 30 วินาที |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | ที่ไม่ถูกต้องหรือไม่มี `Mcp-Name` จะส่งกลับ HTTP 400 และ `-32020`ส่วนค่าที่ถูกต้องจะส่งกลับงาน |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` ตอบกลับ `approval-1`และงานจะทำงานต่อจนเสร็จ คีย์ที่ไม่รู้จักและคีย์ที่ซ้ำกันจะถูกละเว้น |
| `test_declined_input_completes_with_tool_error_not_failed` | การอนุมัติที่ถูกปฏิเสธจะสิ้นสุดเป็น `completed` โดยมี `isError: true`ไม่ใช่ `failed`. |
| `test_completed_task_carries_the_tool_result` | งานที่เสร็จสมบูรณ์จะมีผลลัพธ์ของเครื่องมือ ส่วนงานที่กำลังดำเนินการยังไม่มีผลลัพธ์ |
| `test_failed_task_carries_the_json_rpc_error` | งานที่ล้มเหลวจะมี `-32603` และข้อความสถานะ `final_result` จะโยนข้อผิดพลาดนั้น |
| `test_cancel_is_intent_and_task_stops_at_next_step` | หลังจากรับทราบการยกเลิกแล้ว งานยังคงเป็น `working`และจะ `cancelled` สิ้นสุดหลังจากถึงขั้นตอนถัดไปเท่านั้น |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | การยกเลิกงานที่เสร็จสิ้นแล้วจะทำให้สถานะยังคงเป็น `completed`งานที่รอข้อมูลเข้าจะถูกยกเลิกทันที |
| `test_different_principal_is_denied_the_handle` | ผู้เรียกรายอื่นที่มี ID งานถูกต้องจะได้รับ "Task not found" จากเมธอดงานทั้งสาม ส่วนงานของเจ้าของยังคงทำงานจนเสร็จ |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID งานที่ไม่รู้จักหรือหมดอายุจะส่งกลับ `-32602`และงานที่หมดอายุจะถูกลบ |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | บันทึกร่องรอยที่ยืนยันแล้วส่ง 2026-07-28 ไปกับทุกคำขอ ตรวจพบเวอร์ชันที่ลดลงหรือกรณีที่ไม่มี `Mcp-Name` ได้ |
| `test_fresh_capture_matches_the_committed_trace` | การดักจับข้อมูลใหม่ตรงกับบันทึกร่องรอยที่ยืนยันแล้ว |
| `test_documented_client_resumes_in_new_processes` | `client.py` ทำงานในโปรเซสย่อยจริง พิมพ์รายงานที่แสดงไว้ก่อนหน้า และลบไดเรกทอรีสถานะของตน |

## การแก้ไขปัญหา

| อาการ | สาเหตุและวิธีแก้ |
| --- | --- |
| `-32021` "Client did not declare required extension" | คำขอไม่ได้ประกาศ `io.modelcontextprotocol/tasks`ให้ส่ง `extensions=[TasksClientExtension()]` ไปยัง `Client`การประกาศมีผลต่อคำขอแต่ละรายการ ดังนั้นคำขอของงานทุกคำขอต้องมีการประกาศนี้ |
| `-32602` "Failed to retrieve task: Task not found" | ID ไม่ถูกต้อง งานเป็นของผู้เรียกรายอื่น หรือเซิร์ฟเวอร์เริ่มทำงานโดยใช้ `--db` ไฟล์คนละไฟล์ |
| `-32602` "Failed to retrieve task: Task has expired" | TTL 15 นาทีของงานหมดอายุแล้ว ให้เริ่ม task ใหม่ |
| HTTP 400 พร้อม `-32020` | `Mcp-Name` ไม่ตรงกับ `params.taskId`ส่งโมเดลคำขอของงานจาก `client.py`ซึ่งจะกำหนดส่วนหัวให้คุณ |
| `UnexpectedClaimedResult` | คุณเรียกใช้ `session.call_tool` กับผลลัพธ์ของ task ที่ไม่มี `allow_claimed=True`ให้ใช้ `Client.call_tool`หรือส่ง `allow_claimed=True` แล้วจัดการแฮนเดิลด้วยตนเอง |
| `test_fresh_capture_matches_the_committed_trace` ล้มเหลวหลังอัปเกรด SDK | trace จะบันทึกชื่อและเวอร์ชันของไคลเอนต์ใน SDK สร้างใหม่ด้วย `python -W error wire_trace.py` แล้วตรวจสอบ diff |

## สิ่งที่ถูกแทนที่

ข้อกำหนดฉบับวันที่ 2025-11-25 มี
[ยูทิลิตี Tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ในโปรโตคอลหลัก โดยใช้ `task` เป็นพารามิเตอร์ในคำขอ และเป็นเมธอดแบบบล็อก
`tasks/result` และ `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) ย้าย
Tasks มาไว้ในส่วนขยายนี้และปรับเปลี่ยนการออกแบบ:

- เซิร์ฟเวอร์จะตัดสินใจในแต่ละคำขอว่าจะส่งคืน task หรือไม่ ส่วนไคลเอนต์เพียง
  ระบุว่ารองรับ task ได้
- `tasks/get` ส่งคืนผลลัพธ์สุดท้ายแบบ inline จึงไม่มี `tasks/result`.
- ไม่มี `tasks/list`, ดังนั้นผู้เรียกหนึ่งรายจึงไม่สามารถค้นพบ
  งานของผู้เรียกรายอื่นได้
- ข้อมูลป้อนเข้าระหว่างดำเนินงานใช้ `inputRequests` และ `tasks/update`, ซึ่งมีรูปแบบเดียวกัน
  กับคำขอแบบหลายรอบ

ส่วนขยายนี้ไม่รองรับการทำงานร่วมกันในระดับ wire กับรุ่นทดลอง อย่า
คัดลอกเวอร์ชันเก่า `tasks/result` หรือ `tasks/list` ตัวอย่างมาใช้กับการติดตั้งใช้งานปัจจุบัน
เซิร์ฟเวอร์ของแล็บนี้ตอบกลับเมธอดทั้งสองด้วย `-32601` Method
ไม่พบ

แล็บนี้เป็นบทฝึกปฏิบัติต่อยอดจากย่อหน้า Tasks ใน
[คุณลักษณะโปรโตคอลขั้นสูง](../mcp-protocol-features/README.md#logging-and-extensions),
ซึ่งตั้งใจไม่ประกาศรองรับ Tasks หากต้องการดูส่วนขยาย Beta อื่น ๆ โปรดดู
[ส่วนขยาย Beta](../mcp-beta-extensions/README.md).

## ข้อจำกัด

ส่วนเหล่านี้ไม่ได้ผ่านการทดสอบ ให้ถือว่า **ยังไม่ได้รับการยืนยัน**.

- ภาษาอื่น ๆ มีเฉพาะโซลูชัน Python ที่จัดทำเอกสารไว้ที่นี่
- OAuth จริง, TLS และตัวรับฟังเครือข่ายจริง การทดสอบ HTTP ใช้
  ทรานสปอร์ต ASGI ในหน่วยความจำและโทเค็นสาธิตที่กำหนดไว้ตายตัว
- `notifications/tasks` ผ่าน `subscriptions/listen`เซิร์ฟเวอร์ **MAY** ส่ง
  สถานะ task ด้วยวิธีนี้ได้ แต่แล็บนี้ใช้เพียงการ polling
- การจำกัดอัตราฝั่งเซิร์ฟเวอร์สำหรับไคลเอนต์ที่ polling ถี่กว่า
  `pollIntervalMs`.
- การกำหนดเส้นทางตาม `Mcp-Name` ระหว่างอินสแตนซ์เซิร์ฟเวอร์หลายตัว
- การ `-32601` ตอบกลับสำหรับ `tasks/result` และ `tasks/list` ได้รับการตรวจสอบ
  ด้วยคำขอที่ส่งด้วยตนเอง ไม่ใช่ด้วยการทดสอบ

## ที่มาของแหล่งข้อมูล

- [ภาพรวมส่วนขยาย Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  และ [ภาพรวมส่วนขยาย](https://modelcontextprotocol.io/extensions/overview),
  ซึ่งระบุขั้น Beta โดยกำหนดขั้นต่าง ๆ ไว้ใน
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ข้อกำหนดและสคีมาของ Tasks ซึ่งระบุ commit ไว้ที่ `modelcontextprotocol/ext-tasks`
  คอมมิต `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  และ
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: ส่วนขยาย Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  และ [SEP-2133: ส่วนขยาย](https://modelcontextprotocol.io/seps/2133-extensions).
- หน้า Core วันที่ 2026-07-28:
  [การเจรจาต่อรองส่วนขยาย](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [รหัสข้อผิดพลาด](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  และ [การตรวจสอบความถูกต้องของเซิร์ฟเวอร์ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (wheel ที่ติดตั้ง): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` การจัดการ),
  `mcp/server/request_state.py` (`authenticated_principal`)และ
  `mcp_types/_types.py` (ประเภท task ที่มีเฉพาะในรุ่น 2025-11-25).

กลับไปยัง [เส้นทางการเรียนรู้โมดูล](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
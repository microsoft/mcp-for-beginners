# สร้างเอเจนต์แบบโฮสต์ด้วย Foundry Toolbox

**ไม่บังคับ – ต้องใช้คลาวด์.** บทเรียนนี้อยู่นอกหลักสูตรเริ่มต้นฟรี

**ขั้นที่ 5 · ขั้นสูง · ไม่บังคับ.** **เวลาที่ประเมินไว้:** 60–90 นาที
ไม่รวมเวลาจัดเตรียมทรัพยากรบนคลาวด์ **ข้อกำหนดเบื้องต้น:**
[Foundry Toolbox คืออะไร?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(บทเรียน 3.16) และ
[ผสาน MCP เข้ากับเอเจนต์ Foundry](../mcp-foundry-agent-integration/README.md)
(บทเรียน 5.13).

> [!WARNING]
> **ต้องใช้ Azure (ทรัพยากรแบบมีค่าใช้จ่าย).** คุณต้องมีการสมัครใช้งาน Azure,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> โปรเจ็กต์ที่มี toolbox และโมเดลที่ปรับใช้แล้ว ทรัพยากรเหล่านี้อาจมีค่าใช้จ่ายตราบเท่าที่ยังมีอยู่
> หากคุณกำลังเรียนตามหลักสูตรเริ่มต้นฟรี ให้ข้ามบทเรียนนี้ไป
> เนื่องจากไม่มีบทเรียนถัดไปในหลักสูตรที่ต้องพึ่งพาบทเรียนนี้ เมื่อเรียนจบแล้ว ให้ทำตาม
> [ล้างทรัพยากรเมื่อเรียนจบ](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> บทเรียนนี้ใช้ [ข้อกำหนด MCP เวอร์ชัน 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**ข้อควรทราบเกี่ยวกับ endpoint แบบโฮสต์:** เป้าหมายดังกล่าวใช้กับโค้ดในเครื่องและ
เครื่องมือของหลักสูตรนี้ ไม่ใช่บริการโฮสต์ของ Microsoft บทเรียนนี้ไม่ได้ยืนยันว่า endpoint ของ Foundry Toolbox แบบโฮสต์ใช้ MCP
เวอร์ชันใด และหลักสูตรนี้ก็ไม่ได้
ทดสอบ endpoint ดังกล่าวกับ `2026-07-28`ตัวอย่างในที่นี้เรียกใช้ toolbox
ผ่านไลบรารีเอเจนต์ของ Microsoft จึงไม่ได้พิมพ์เวอร์ชันของโปรโตคอลออกมา
ก่อนที่จะอาศัย `2026-07-28` ลักษณะการทำงานใด ๆ โปรดตรวจสอบ
[เอกสารประกอบ Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
และเรียกใช้
[สคริปต์แสดงรายการในบทเรียน 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
ซึ่งจะแสดงเวอร์ชันที่ toolbox ของคุณเจรจาตกลงกันไว้ ติดตามความคืบหน้าได้ที่
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## สิ่งที่คุณจะได้เรียนรู้

เมื่อจบบทเรียนนี้ คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- เรียกใช้เอเจนต์แบบโฮสต์ใน Python หรือ .NET ซึ่งรับเครื่องมือจาก
  toolbox
- แสดงให้เห็นว่า `require_approval=always` ไม่ได้หยุดการเรียกใช้เครื่องมือด้วยตัวเอง และ
  เพิ่มการตรวจสอบการอนุมัติฝั่งผู้เรียกใช้เพื่อถามผู้ใช้ก่อน
- ตรึงเอเจนต์ไว้กับ toolbox เวอร์ชันเดียว และอธิบายวิธีเลื่อนเวอร์ชันได้
- อธิบายว่าเมื่อใดควรเปิดใช้การค้นหาเครื่องมือสำหรับ toolbox ขนาดใหญ่
- อธิบายว่า toolbox ใช้ข้อมูลประจำตัวของผู้ใช้เพื่อลงชื่อเข้าใช้เครื่องมือปลายทางอย่างไร

## Toolkit, Toolbox และ bridge เป็นคนละสิ่งกัน

**Foundry Toolkit** คือส่วนขยายของ VS Code ที่สร้างโค้ดเริ่มต้นสำหรับ
toolbox ได้ **Foundry Toolbox** คือ endpoint MCP ที่มีการจัดการ ซึ่งบทเรียนนี้ใช้ ส่วน
**MCP bridge** ใน [บทเรียน 5.13](../mcp-foundry-agent-integration/README.md) คือ
รูปแบบหนึ่งของหลักสูตรที่โค้ดของคุณเองส่งเครื่องมือ MCP ให้เอเจนต์ ดู
[ตารางเปรียบเทียบ](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
และรายการอภิธานศัพท์สำหรับ
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) และ
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## องค์ประกอบของตัวอย่าง

แต่ละตัวอย่างมีโปรแกรมสองส่วน:

- เอเจนต์ **แบบโฮสต์** ที่ให้บริการโปรโตคอล Responses บน
  `http://localhost:8088`โดยเชื่อมต่อกับ toolbox ของคุณผ่าน MCP ด้วยโทเค็น Microsoft Entra และให้โมเดลเลือกเครื่องมือ
  และให้โมเดลเลือกเครื่องมือ
- โปรแกรม **ผู้เรียกใช้** ขนาดเล็กที่ส่งคำถามไปยังเอเจนต์ เมื่อเอเจนต์ต้องการ
  เรียกใช้เครื่องมือที่ต้องได้รับอนุมัติ ผู้เรียกใช้จะแสดงชื่อเครื่องมือและ
  อาร์กิวเมนต์ แล้วถามคุณ `y/N` ก่อนที่จะเรียกใช้อะไรก็ตาม

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*คำอธิบายข้อความ:* คุณถามคำถามกับผู้เรียกใช้ แล้วผู้เรียกใช้ส่งคำถามนั้นไปยัง
เอเจนต์แบบโฮสต์ เอเจนต์จะแสดงรายการเครื่องมือของ toolbox เมื่อโมเดลเลือก
เครื่องมือที่ต้องได้รับอนุมัติ เอเจนต์จะส่งคำขออนุมัติกลับมาแทนที่จะ
เรียกใช้เครื่องมือนั้น ผู้เรียกใช้จะแสดงชื่อเครื่องมือและอาร์กิวเมนต์ให้คุณ แล้วถาม `y`.
จากนั้นจะส่งคำตอบของคุณกลับไปในการสนทนาเดิม เอเจนต์จะเรียกใช้เครื่องมือ
ก็ต่อเมื่อคุณอนุมัติ มิฉะนั้นจะตอบกลับโดยไม่ใช้เครื่องมือ

| ภาษา | เอเจนต์แบบโฮสต์ | ผู้เรียกใช้ | การตรวจสอบการอนุมัติ |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

ขั้นตอนการตั้งค่าและเรียกใช้มีอยู่ใน [README ของ Python](python/README.md) และ
[README ของ .NET](dotnet/README.md).

## การอนุมัติเป็นหน้าที่ของโค้ดคุณ

ใน toolbox คุณสามารถตั้งค่าเครื่องมือให้เป็น `require_approval=always`
([กำหนดค่า require_approval บนเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
การตั้งค่านั้นเป็น **ข้อมูลเมตา**. endpoint MCP ของ toolbox **ไม่ได้บล็อก**
`tools/call` การเรียกใช้เครื่องมือนั้น ดังนั้นเอเจนต์จึงยังเรียกใช้ได้โดยไม่ต้องมีใคร
ถูกถาม แม้แต่ประโยคในพรอมป์ต์ระบบอย่าง “ถามก่อนเสมอ” ก็ไม่ได้
บังคับใช้เช่นกัน โค้ดที่เรียกใช้เอเจนต์ต้องหยุดชั่วคราว ถาม
ผู้ใช้ และทำงานต่อเมื่อได้รับคำตอบว่าใช่แล้วเท่านั้น ดูที่
[บังคับใช้การอนุมัติเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

เฟรมเวิร์กเอเจนต์ช่วยได้ แต่ไม่ได้ทำหน้าที่ตรวจสอบ:

- ใน Python, `FoundryToolbox` จะอ่าน `require_approval` ข้อมูลเมตา
  ของเครื่องมือเมื่อคุณไม่ได้กำหนด `approval_mode`และแปลงการเรียกใช้เครื่องมือนั้นให้เป็น
  `mcp_approval_request`.
- ใน .NET, `AddFoundryToolboxes` จะครอบ `always` เครื่องมือไว้เพื่อให้สร้าง
  คำขออนุมัติแทนการเรียกใช้

ทั้งสองแบบเพียงแค่ **สร้าง** คำขอเท่านั้น ยังต้องมีบางอย่างแสดงคำขอนั้นให้คนเห็น
และส่งคำตอบกลับมา ในตัวอย่างเหล่านี้ ผู้เรียกใช้ทำหน้าที่ดังกล่าว และการตัดสินใจ
เกิดจากฟังก์ชันขนาดเล็กที่คุณทดสอบได้:

- ฟังก์ชันนี้อนุมัติเฉพาะเมื่อคุณพิมพ์ `y` หรือ `yes`.
- ฟังก์ชันนี้ **ปฏิเสธ** ทุกอย่างอื่น รวมถึงบรรทัดว่าง
- ฟังก์ชันนี้ **ปฏิเสธ** เมื่อไม่มีใครให้ถาม (เช่น มีการไพป์อินพุต หรือ
  โปรแกรมทำงานใน CI).
- ฟังก์ชันนี้ **ปฏิเสธ** คำขอที่ไม่ได้รับ หรือคำขอที่ไม่มีชื่อเครื่องมือ หรือมี
  อาร์กิวเมนต์ที่ไม่ใช่ออบเจ็กต์ JSON
- ฟังก์ชันนี้ส่งคำตอบเป็น `mcp_approval_response` พร้อมกับ
  `approval_request_id`ที่ตรงกัน ในการสนทนาเดิม (`previous_response_id`).

Python (`approval.py`, ฉบับย่อ; ฉบับเต็มจะแสดงเหตุผลที่ปฏิเสธด้วย):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) ใช้กฎเดียวกันใน `ApprovalGate.Decide`.

> [!IMPORTANT]
> **อย่าปิดการจัดเก็บการตอบกลับ.** เอเจนต์แบบโฮสต์จะเก็บคำขอ
> อนุมัติที่รอดำเนินการแต่ละรายการไว้ เพื่อจับคู่คำตอบของคุณกับคำขอ หากผู้เรียกใช้ส่ง
> `"store": false`เอเจนต์โฮสต์ Python จะไม่บันทึกสถานะนั้น และ
> `mcp_approval_response` ของคุณจะจับคู่ไม่ได้ ตัวอย่างจะไม่กำหนดค่า `store`.

Learn แนะนำให้ใช้ `require_approval: never` เว้นแต่รันไทม์ของคุณจะหยุดชั่วคราว
รวบรวมคำตอบ แล้วทำงานต่อได้ ตัวอย่างเหล่านี้ทำได้ จึงยังคงใช้
`always`เปรียบเทียบกับเนื้อหาอื่นของหลักสูตรเกี่ยวกับการอนุมัติ:

- คำแนะนำเรื่องการอนุมัติใน [เพิ่ม LLM ให้กับไคลเอนต์ของคุณ](../../03-GettingStarted/03-llm-client/README.md).
- การอนุมัติแบบมีชนิดข้อมูลใน`yes` บทเรียน 5.13 [บทเรียน 5.13](../mcp-foundry-agent-integration/README.md).
- [การอนุมัติเป็นหน้าที่ของเอเจนต์](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  ในบทเรียน 3.16
- โมดูล [ด้านความปลอดภัย](../../02-Security/README.md).

## ตรึงเวอร์ชันของ toolbox

การเปลี่ยนแปลง toolbox แต่ละครั้งจะสร้าง **เวอร์ชัน**
([จัดการเวอร์ชันของ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
เวอร์ชันแรกจะกลายเป็น `default_version`ของ toolbox เวอร์ชันถัดไปจะไม่
ไปถึงเอเจนต์จนกว่าคุณจะ
[เลื่อนเวอร์ชันหนึ่งให้เป็นค่าเริ่มต้น](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

toolbox มี endpoint สองแบบ
([รับ endpoint MCP ของ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| บทบาท | Endpoint | ลักษณะการทำงาน |
| --- | --- | --- |
| ผู้ใช้ | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ให้บริการเวอร์ชันปัจจุบันเสมอ `default_version` |
| นักพัฒนา | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | ให้บริการเฉพาะเวอร์ชันนั้น |

เลือกแบบที่เหมาะกับคุณ
([เลือก endpoint ของ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **ใช้ค่าเริ่มต้น** (endpoint สำหรับผู้ใช้)การเลื่อนเวอร์ชันใหม่จะเปลี่ยน
  เครื่องมือของเอเจนต์โดยไม่ต้องปรับใช้ใหม่ ตัวอย่างทั้งสองใช้วิธีนี้เป็นค่าเริ่มต้น
- **ตรึงเวอร์ชัน** (endpoint สำหรับนักพัฒนา)เอเจนต์ของคุณจะยังคงใช้เครื่องมือเดิม
  จนกว่าคุณจะเปลี่ยนการกำหนดค่า ใช้วิธีนี้เพื่อทดสอบเวอร์ชันก่อน
  เลื่อนเวอร์ชัน หรือทยอยเปิดตัวการเปลี่ยนแปลงให้เอเจนต์ทีละตัว

ในตัวอย่าง Python ให้ตรึงเวอร์ชันโดยตั้งค่า `TOOLBOX_ENDPOINT` เป็น
endpoint สำหรับนักพัฒนา ซึ่งมีลำดับความสำคัญเหนือกว่า `TOOLBOX_NAME`ตัวอย่าง .NET
ใช้ `AddFoundryToolboxes` กับชื่อ toolbox ซึ่งจะเชื่อมต่อกับ
endpoint สำหรับผู้ใช้และติดตามเวอร์ชันเริ่มต้น

## ค้นหาเครื่องมือใน toolbox ขนาดใหญ่

เมื่อ toolbox มีเครื่องมือจำนวนมาก การส่งคำอธิบายทั้งหมดไปให้โมเดล
จะสิ้นเปลืองบริบทและเพิ่มโอกาสที่โมเดลจะเลือกผิด
[การค้นหาเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ช่วยแก้ปัญหานี้ เพิ่ม `{"type": "toolbox_search"}` ลงใน toolbox หรือเลือก **การ
ค้นหาเครื่องมือ** ใน Foundry Toolkit จากนั้น `tools/list` จะซ่อนเครื่องมือของ toolbox และ
แสดงเครื่องมือช่วยสองรายการแทน
([วิธีทำงานของการค้นหาเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` รับ `query` ที่เป็นภาษาธรรมชาติและ `limit`
  (ค่าเริ่มต้น 5 รายการ สูงสุด 10 รายการ) แล้วส่งคืนคำจำกัดความของเครื่องมือที่ตรงกันมากที่สุด
  โดยจัดอันดับด้วย BM25
- `call_tool` ใช้เรียกใช้เครื่องมือที่ค้นพบโดยระบุชื่อ

Learn แนะนำให้ใช้การค้นหาเครื่องมือเมื่อ toolbox มีเครื่องมือมากกว่า 10–15 รายการ เพื่อให้
ค้นหาเครื่องมือสำคัญได้ง่าย ให้ตั้งค่า `pin` หรือ `additional_search_text` บนเครื่องมือ
([ปรับแต่งการค้นหาเครื่องมือ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

การอนุมัติยังคงมีผล: การตรวจสอบของผู้เรียกใช้จะแสดงชื่อ **จริงของ** เครื่องมือและ
อาร์กิวเมนต์ในคำขออนุมัติ โปรดอ่านอย่างระมัดระวังก่อนอนุมัติ
`call_tool` คำขอ ตัวอย่างสามารถใช้การค้นหาเครื่องมือได้โดยไม่ต้องแก้ไขโค้ด

## ลงชื่อเข้าใช้แทนผู้ใช้

เอเจนต์ของคุณจะลงชื่อเข้าใช้ toolbox ด้วยข้อมูลประจำตัว Entra ของตัวเองเสมอ (ข้อมูลประจำตัว
ของนักพัฒนาเมื่อคุณเรียกใช้ในเครื่อง)เครื่องมือปลายทางบางตัวต้อง
ทราบ **ว่าผู้ใช้คนใด** เป็นผู้ส่งคำขอ เช่น เพื่ออ่านเฉพาะอีเมลหรือ
ไฟล์ของผู้ใช้นั้น คุณตั้งค่านี้ในการ **เชื่อมต่อโปรเจ็กต์**, ของเครื่องมือ ไม่ใช่ใน
โค้ดเอเจนต์ ([กำหนดค่าการมอบสิทธิ์ผู้ใช้ Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

เลือกประเภทการรับรองความถูกต้องสำหรับการเชื่อมต่อ
([เลือกประเภทการรับรองความถูกต้อง](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| ประเภทการรับรองความถูกต้อง | ผู้ที่ดำเนินการ | หมายเหตุ |
| --- | --- | --- |
| `UserEntraToken` | Foundry หรือข้อมูลประจำตัวของเอเจนต์ ในนามของผู้ใช้ | ใช้บริบทของผู้ใช้จากคำขอเอเจนต์ขาเข้า |
| `AgentOnBehalfOfUser` (**รุ่นพรีวิว**) | ข้อมูลประจำตัวของเอเจนต์ ในนามของผู้ใช้ | ต้องใช้ `AgentBlueprint` รูปแบบ endpoint |
| `OAuth2` | ผู้ใช้ลงชื่อเข้าใช้เครื่องมือระหว่างการสนทนา | ผู้ใช้ดำเนินการให้ความยินยอม OAuth แยกต่างหาก |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*คำอธิบายข้อความ:* ผู้ใช้ลงชื่อเข้าใช้แอปไคลเอนต์ ซึ่งส่งคำขอ
ไปยังเอเจนต์แบบโฮสต์ เอเจนต์เรียกใช้ toolbox ด้วยโทเค็นของตัวเองและ
ID การเรียกใช้ของคำขอ toolbox ค้นหาการเชื่อมต่อของเครื่องมือ รับ
โทเค็นที่มอบสิทธิ์ให้ผู้ใช้นั้น แล้วเรียกใช้เครื่องมือปลายทาง เครื่องมือจะส่งกลับ
เฉพาะข้อมูลที่ผู้ใช้คนนั้นมีสิทธิ์ดูได้

โปรดคำนึงถึงกฎเหล่านี้:

- การผสานรวมเอเจนต์แบบโฮสต์จะส่ง ID การเรียกใช้ของคำขอไปยัง toolbox ให้
  คุณ (ใน `x-agent-foundry-call-id` ส่วนหัว)อย่าฮาร์ดโค้ดหรือใช้ซ้ำ
  จากคำขออื่น
- [เครื่องมือ OpenAPI ไม่รองรับการส่งผ่านข้อมูลประจำตัว OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  แม้จะอยู่ใน toolbox ก็ตาม ให้ใช้การรับรองความถูกต้องแบบไม่ระบุตัวตน ใช้คีย์ หรือใช้ข้อมูลประจำตัวที่มีการจัดการ
  สำหรับเครื่องมือเหล่านั้น
- ทดสอบด้วยผู้ใช้สองคนที่แตกต่างกัน และยืนยันว่าแต่ละคนเห็นเฉพาะข้อมูลของตนเอง
  อย่าบันทึกโทเค็นหรือลิงก์ให้ความยินยอม

สำหรับแนวคิดต่าง ๆ โปรดดูที่
[ตัวเลือกการมอบสิทธิ์ผู้ใช้](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
และ
[เชื่อมต่อเอเจนต์กับ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## ฟีเจอร์พรีวิว

ฟีเจอร์ toolbox เหล่านี้อยู่ในสถานะ **พรีวิว**. ฟีเจอร์เหล่านี้อาจเปลี่ยนแปลง และอาจ
ไม่มีให้บริการในบางภูมิภาค:

- **ทักษะ** (**พรีวิว**):
  [ทักษะ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **ตัวเชื่อมต่อที่มีการจัดการ** (**พรีวิว**): เซิร์ฟเวอร์ MCP ที่ขับเคลื่อนโดย
  [เนมสเปซของตัวเชื่อมต่อ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **งานที่ทำงานเป็นเวลานาน** (**พรีวิว**):
  [การดำเนินการที่ทำงานเป็นเวลานาน](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  เอกสาร Learn เชื่อมโยงฟีเจอร์นี้กับข้อกำหนด MCP `2025-11-25`. หลักสูตรนี้
  ยังไม่ได้ทดสอบกับ `2026-07-28`; ดู
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** การรับรองความถูกต้อง (**พรีวิว**): ดู
  [เข้าสู่ระบบในนามของผู้ใช้](#sign-in-on-the-users-behalf).

ตัวอย่างเหล่านี้ไม่ขึ้นอยู่กับฟีเจอร์พรีวิวใดๆ

## เรียกใช้ตัวอย่าง

1. สร้างหรือใช้ toolbox ที่มีเครื่องมืออย่างน้อยหนึ่งรายการ หากต้องการดูว่าการตรวจสอบการอนุมัติ
   ทำงานอย่างไร ให้ทำเครื่องหมายเครื่องมือหนึ่งรายการว่า `require_approval=always`. ทำตาม
   [ดูปลายทางของ toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   ในบทเรียน 3.16
2. ทำตาม [Python README](python/README.md) หรือ
   [.NET README](dotnet/README.md) เพื่อตั้งค่า `.env`, เริ่มเอเจนต์และเรียกใช้
   ตัวเรียก
3. ถามคำถามที่ต้องใช้เครื่องมืออนุมัติ ตอบ `n` ก่อน แล้วตรวจสอบว่า
   เครื่องมือไม่ทำงาน จากนั้นถามอีกครั้งแล้วตอบ `y`.
4. เรียกใช้การทดสอบแบบออฟไลน์ การทดสอบเหล่านี้ตรวจสอบกฎการอนุมัติโดยไม่ใช้ Azure

## ภาษาอื่นๆ

Microsoft ดูแลการผสานรวม toolbox สำหรับ **Python และ .NET** เท่านั้น ดังนั้น
บทเรียนนี้จึงไม่มีตัวอย่าง TypeScript, Java หรือ Rust หากใช้ภาษาอื่น
จะต้องมีไคลเอ็นต์ MCP Streamable HTTP แบบพื้นฐาน และการลงชื่อเข้าใช้ Entra ของตนเองสำหรับ
`https://ai.azure.com/.default`และการใช้งานสัญญารันไทม์ของ hosted agent ของตนเอง
สัญญารันไทม์
([ใช้ toolbox กับ hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
มีแผนจัดทำตัวอย่างสำหรับภาษาอื่นๆ โดยกำลังรอการทดสอบกับ
ข้อกำหนด MCP `2026-07-28`; ติดตามความคืบหน้าได้ที่
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## ล้างข้อมูลเมื่อทำเสร็จ

ลบสิ่งที่คุณสร้างขึ้นเพื่อหยุดค่าใช้จ่าย ใช้
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` เวอร์ชัน 1.25 ขึ้นไปกับ `microsoft.foundry` ส่วนขยาย):

1. หยุดเอเจนต์ในเครื่อง (Ctrl+C) แล้วลบ `.env`
   ไฟล์ หากคุณเรียกใช้โฮสต์ Python คุณยังสามารถลบโฟลเดอร์สถานะในเครื่องของโฮสต์นั้นได้ด้วย
   (`~/.agentserver/state_stores`หรือโฟลเดอร์ใน `AGENTSERVER_STATE_ROOT`).
2. ลบ toolbox หลังจากนั้นปลายทางจะหยุดทำงาน:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   หากมีการประกาศ toolbox ไว้ใน `azure.yaml`, `azd deploy --all`
   จะสร้างขึ้นอีกครั้ง ให้นำออกจาก `azure.yaml` ด้วย
3. ลบการเชื่อมต่อที่คุณสร้างขึ้นสำหรับบทเรียนนี้เท่านั้น:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. หาก `azd` สร้างโปรเจ็กต์ Foundry สำหรับบทเรียนนี้ ให้เรียกใช้ `azd down` จาก
   โฟลเดอร์นั้น การดำเนินการนี้จะลบกลุ่มทรัพยากรของโปรเจ็กต์และ
   ทุกอย่างในกลุ่มนั้นอย่างถาวร ดังนั้นอย่าเรียกใช้กับโปรเจ็กต์ที่ใช้ร่วมกัน หากคุณเลือก
   โปรเจ็กต์ **ที่มีอยู่** ไว้ `azd down` จะคงโปรเจ็กต์ กลุ่มทรัพยากรของโปรเจ็กต์
   และ hosted agent ที่คุณปรับใช้ไว้ให้ใช้งานต่อไป ให้ลบสิ่งที่ไม่ต้องการอีกต่อไป
   แยกต่างหาก (เช่น ในพอร์ทัล Foundry).
5. หากคุณสร้างกลุ่มทรัพยากรสำหรับบทเรียนนี้โดยเฉพาะ คุณสามารถลบกลุ่มดังกล่าวได้ใน
   พอร์ทัล Azure แทน

ดู [ล้างทรัพยากร](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## การแก้ไขปัญหา

| อาการ | สิ่งที่ควรตรวจสอบ |
| --- | --- |
| เอเจนต์ปิดลงพร้อมข้อผิดพลาดว่าการตั้งค่าขาดหายไป | คัดลอก `.env.example` ไปยัง `.env` แล้วกรอกค่าทุกค่าให้ครบ |
| ได้รับ HTTP 401 หรือ 403 จาก toolbox | ลงชื่อเข้าใช้อีกครั้งด้วย `az login`, และตรวจสอบบทบาทของคุณในโปรเจ็กต์ ดู [รับรองความถูกต้องของเอเจนต์เพื่อเชื่อมต่อกับ toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| เอเจนต์เริ่มทำงานแต่ไม่มีเครื่องมือ | ตรวจสอบ `TOOLBOX_NAME` และตรวจสอบว่าเวอร์ชันเริ่มต้นมีเครื่องมือ ดู [แก้ไขปัญหาการเชื่อมต่อ](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| ไม่มีข้อความแจ้งขออนุมัติปรากฏขึ้น | เครื่องมือไม่ได้ถูกทำเครื่องหมายว่า `require_approval=always` ในเวอร์ชันที่เอเจนต์ของคุณใช้ ตรวจสอบเวอร์ชันหรือล็อกเวอร์ชันไว้ |
| คำตอบอนุมัติถูกปฏิเสธ | ตัวเรียกส่งคำตอบในการสนทนาใหม่ หรือปิดการจัดเก็บข้อมูลไว้ ให้ส่งคำตอบพร้อมกับ `previous_response_id` และอย่าตั้งค่า `store` เป็น `false`. |
| ตัวเรียกปฏิเสธโดยไม่ถาม | อินพุตไม่ได้มาจากการโต้ตอบ (ถูกไพป์หรือทำงานใน CI). เรียกใช้ตัวเรียกในเทอร์มินัล |
| ปัญหาอื่นๆ | ดู [การแก้ไขปัญหาของบทเรียน 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) และ [แก้ไขปัญหา](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). อย่าใส่โทเค็นไว้ในคำขอรับการสนับสนุน |

## ตรวจสอบความเข้าใจของคุณ

1. เครื่องมือถูกทำเครื่องหมายว่า `require_approval=always`. อะไรจะหยุดการเรียกใช้ที่ยังไม่ได้รับอนุมัติ
   *โค้ดของคุณ: ตัวเรียกจะถามผู้ใช้ และจะอนุมัติก็ต่อเมื่อได้รับคำตอบว่าใช่อย่างชัดเจนเท่านั้น
   ปลายทางของ toolbox ไม่ได้บล็อกการเรียกใช้.*
2. ตัวเรียกของคุณทำงานใน CI โดยไม่มีเทอร์มินัล การตรวจสอบการอนุมัติควรทำอย่างไร
   *ปฏิเสธการเรียกใช้.*
3. คุณสร้าง toolbox เวอร์ชัน 3 แต่เอเจนต์ยังใช้เวอร์ชัน 2 เพราะเหตุใด
   *ยังไม่ได้เลื่อนเวอร์ชัน 3 ให้เป็นค่าเริ่มต้น ให้เลื่อนขึ้นเป็นค่าเริ่มต้น หรือล็อกเอเจนต์ไว้ที่
   ปลายทางสำหรับนักพัฒนาของเวอร์ชัน 3.*
4. ควรเปิดใช้การค้นหาเครื่องมือเมื่อใด *เมื่อ toolbox มีเครื่องมือจำนวนมาก (Learn
   แนะนำว่ามีมากกว่า 10–15 รายการ).*

## สรุปและขั้นตอนถัดไป

คุณเรียกใช้ hosted agent ที่รับเครื่องมือจาก toolbox ของ Foundry และ
เพิ่มการตรวจสอบการอนุมัติไว้ในโค้ดของคุณเอง เพราะ toolbox ไม่ได้บังคับใช้
`require_approval`. คุณยังได้เรียนรู้วิธีล็อกเวอร์ชัน ค้นหาใน toolbox ขนาดใหญ่
และลงชื่อเข้าใช้ในนามของผู้ใช้ อย่าลืม [ล้างข้อมูล](#clean-up-when-you-finish),
แล้วกลับไปที่ [ภาพรวม Advanced Topics](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
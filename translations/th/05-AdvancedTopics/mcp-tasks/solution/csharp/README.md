# Tasks ใน C# (.NET)

บทเรียนนี้กำหนดเป้าหมายเป็น [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ตัวอย่างรูปแบบนี้ใช้แพ็กเกจอย่างเป็นทางการ
[`ModelContextProtocol.Extensions.Tasks`](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1)
แทนการเขียนส่วนขยายด้วยตนเอง อ่าน
[ภาพรวมบทเรียน](../../README.md) ก่อน ส่วน [โซลูชัน Python](../python/README.md)
เป็นแล็บฉบับเต็ม ตัวอย่างนี้มีขนาดเล็กกว่า โดยแสดงการเลือกใช้ การจัดการทาสก์
การโพล การยกเลิก และวิธีผูกทาสก์แต่ละรายการกับผู้เรียกที่
สร้างทาสก์นั้นขึ้นมา

## ข้อกำหนดเบื้องต้น

| เครื่องมือหรือแพ็กเกจ | เวอร์ชัน |
| --- | --- |
| .NET SDK | 10.0.404 (เป้าหมาย `net10.0`) |
| `ModelContextProtocol` | 2.4.1 |
| `ModelContextProtocol.Extensions.Tasks` | 2.4.1 |
| `Microsoft.Extensions.Hosting` | 10.0.15 |

Tasks เป็นส่วนขยาย จึงจัดส่งในแพ็กเกจแยกต่างหาก ส่วนแพ็กเกจหลัก
`ModelContextProtocol` ไม่มีแพ็กเกจนี้รวมอยู่

## ไฟล์

| ไฟล์ | หน้าที่ |
| --- | --- |
| `TasksReport.csproj` | โปรเจ็กต์และเวอร์ชันแพ็กเกจที่กำหนดไว้ |
| `ReportTools.cs` | เครื่องมือที่ทำงานช้า `generate_report` ซึ่งไม่รู้จัก Tasks |
| `OwnedTaskStore.cs` | ตัว `IMcpTaskStore` ห่อหุ้มที่ผูกทาสก์แต่ละรายการกับผู้เรียกที่สร้างทาสก์นั้นขึ้นมา |
| `Program.cs` | เซิร์ฟเวอร์ stdio `AddReportServer` ลงทะเบียนเครื่องมือและเรียกใช้ `WithTasks(store)`. |
| `SelfTest.cs` | การตรวจสอบการยอมรับห้ารายการกับ SDK จริง โดยเรียกใช้ด้วย `--self-test`. |

## เรียกใช้การทดสอบตัวเอง

ในไดเรกทอรีนี้:

```powershell
dotnet run -- --self-test
```

รหัสออกเป็น `0` ก็ต่อเมื่อการตรวจสอบทุกข้อผ่านเท่านั้น คาดว่าจะได้ผลลัพธ์ดังนี้ รหัสทาสก์
จะแตกต่างกันในแต่ละครั้งที่เรียกใช้

```text
PASS opt-in required: server advertises the extension, but a request without it gets resultType 'complete' inline and no task
PASS task handle and polling: resultType 'task' handle 122b7836…; tasks/get saw Working -> Completed; result matches the inline report
PASS cancel intent: tasks/cancel acknowledged, status reached cancelled, the tool saw its token fire; a completed task stays completed
PASS different caller denied: Bob's tasks/get and tasks/cancel got -32602 'Request failed (remote): Unknown task: '9760939e3786400d922175c6712c0bce'', same as a missing ID; Alice's task still completed
PASS stdio server: a separate server process created, polled and completed a task; an unknown ID gave -32602
PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.
```

การตรวจสอบสี่ข้อแรกเชื่อมต่อผู้เรียกสองราย คือ Alice และ Bob ผ่านสตรีม
ในหน่วยความจำ ผู้เรียกแต่ละรายจะได้รับอินสแตนซ์เซิร์ฟเวอร์ของตนเอง แต่ใช้ที่เก็บทาสก์
ร่วมกัน เหมือนผู้ใช้สองรายที่ลงชื่อเข้าใช้การติดตั้งใช้งานเดียวกัน การตรวจสอบสุดท้ายจะเริ่ม
โปรแกรมนี้เป็นเซิร์ฟเวอร์ stdio ในโปรเซสลูก

ไคลเอ็นต์ทุกตัวกำหนด `McpClientOptions.ProtocolVersion` เป็น `2026-07-28`, ดังนั้น
เซิร์ฟเวอร์ที่รองรับเฉพาะรีวิชันเก่ากว่าจะทำให้การเรียกใช้ล้มเหลว โดยจะไม่
ย้อนกลับไปใช้เวอร์ชันเก่า

## เรียกใช้เซิร์ฟเวอร์

หากไม่มี `--self-test`โปรแกรมนี้จะเป็นเซิร์ฟเวอร์ MCP แบบ stdio ชี้โฮสต์ MCP
ไปที่เซิร์ฟเวอร์นี้:

```powershell
dotnet run --project 05-AdvancedTopics/mcp-tasks/solution/csharp
```

บันทึกจะส่งไปยัง stderr เนื่องจาก stdout ใช้ส่งข้อความ JSON-RPC

## หลักการทำงาน

เซิร์ฟเวอร์เลือกใช้ส่วนขยายเพียงครั้งเดียว:

```csharp
services.AddMcpServer()
    .WithTools<ReportTools>()
    .WithTasks(store);
```

`WithTasks` ประกาศ `io.modelcontextprotocol/tasks` ส่วนขยาย และ
ให้บริการ `tasks/get`, `tasks/update`และ `tasks/cancel`โดยค่าเริ่มต้น เครื่องมือทุกตัว
สามารถทำงานเป็นทาสก์ได้ การเรียกใช้จะกลายเป็นทาสก์ก็ต่อเมื่อคำขอเลือกใช้ส่วนขยาย:

- `CallToolAsync` ไม่ได้เลือกใช้ส่วนขยาย ผลลัพธ์จึงส่งกลับมาแบบอินไลน์พร้อมกับ
  `resultType: "complete"`.
- `CallToolAsTaskAsync` เพิ่มส่วนขยายลงในคำขอ เซิร์ฟเวอร์จะส่งกลับ
  ค่า `CreateTaskResult` พร้อมกับ `resultType: "task"`รหัสทาสก์ และช่วงเวลาสำหรับโพล จากนั้นจึงเรียกใช้เครื่องมือในเบื้องหลัง
  ช่วงเวลาสำหรับโพล จากนั้นจึงเรียกใช้เครื่องมือในเบื้องหลัง
- `GetTaskAsync(taskId)` ส่งกลับ `working` จนกว่าทาสก์จะเข้าสู่สถานะ
  `completed`, `failed`หรือ `cancelled`รอ `PollIntervalMs` ระหว่างการเรียกแต่ละครั้ง
- `CancelTaskAsync(taskId)` ระบุเพียงว่าคุณต้องการหยุดทาสก์ ให้
  โพลต่อไปเพื่อดูสถานะสุดท้าย ทาสก์ที่ทำงานเสร็จแล้วจะคงสถานะของตนไว้
  เช่นเดิม

## ผูกทาสก์กับผู้เรียก

`InMemoryMcpTaskStore` ไม่ได้ติดตามว่าใครเป็นผู้สร้างทาสก์ หากใช้เพียงลำพัง ไคลเอ็นต์ใดก็ตาม
ที่ทราบรหัสทาสก์ก็สามารถอ่านหรือยกเลิกทาสก์นั้นได้ `OwnedTaskStore`
ห่อหุ้มที่เก็บข้อมูลที่ใช้ร่วมกันหนึ่งครั้งต่อผู้เรียกแต่ละราย:

- `CreateTaskAsync` บันทึกผู้เรียกเป็นเจ้าของ
- `GetTaskAsync` ส่งกลับ `null` สำหรับทาสก์ของผู้เรียกรายอื่น จากนั้น SDK จะ
  ตอบกลับด้วย `-32602 Unknown task`ซึ่งเป็นข้อผิดพลาดเดียวกับกรณีไม่มี ID ดังนั้น
  จึงไม่มีใครสามารถคาดเดารหัสทาสก์ของผู้เรียกรายอื่นได้
- `SetCancelledAsync` และ `ResolveInputRequestsAsync` โยนข้อผิดพลาดเดียวกันนั้น
  สำหรับทาสก์ของผู้เรียกรายอื่น

การปฏิเสธการยกเลิกต้อง **โยนข้อผิดพลาด**. ใน SDK 2.4.1 ตัว `tasks/cancel` ตัวจัดการ
จะละเลย `bool` ที่ `SetCancelledAsync` ส่งกลับ จากนั้นจะยกเลิก
งานที่กำลังทำงานอยู่ หากงานนั้นอยู่บนอินสแตนซ์เซิร์ฟเวอร์เดียวกัน และจะ
ตอบรับเสมอ การ `different caller denied` ตรวจสอบจะล้มเหลวหากที่เก็บข้อมูลเพิกเฉยต่อ
ผู้เรียก หรือส่งกลับ `false` แทนที่จะโยนข้อผิดพลาด

## ข้อจำกัด

- **ที่เก็บข้อมูลในหน่วยความจำ.** Tasks จะไม่คงอยู่หลังการรีสตาร์ต
  [โซลูชัน Python](../python/README.md) แสดงตัวอย่างที่เก็บข้อมูล SQLite แบบถาวร ซึ่ง
  ทำงานต่อจากทาสก์ในโปรเซสใหม่ได้
- **ตัวตนของผู้เรียกเป็นสตริงค่าคงที่.** stdio มีผู้ใช้ในเครื่องเพียงรายเดียว ดังนั้น
  เซิร์ฟเวอร์จึงใช้ `local:stdio`สำหรับ HTTP ให้ระบุผู้เรียกจาก
  ตัวตนที่ผ่านการตรวจสอบสิทธิ์ การผูกข้อมูล HTTP นี้ยัง **ยังไม่ได้ตรวจสอบ**: ตัวอย่างนี้
  ไม่ได้พัฒนาหรือทดสอบเรื่องนี้
- **อัปเกรดแพ็กเกจทั้งสองพร้อมกัน.** `ModelContextProtocol.Extensions.Tasks`
  2.4.1 ขึ้นอยู่กับเวอร์ชัน `ModelContextProtocol` 2.4.1 (`[2.4.1]`)เท่านั้น ดังนั้นให้กำหนด
  ทั้งสองแพ็กเกจเป็นเวอร์ชันเดียวกัน อ่าน
  [บันทึกประจำรุ่น](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
  ก่อนอัปเกรด
- **อัปเกรดไคลเอ็นต์ก่อน.** ตั้งแต่เวอร์ชัน 2.4.1 เป็นต้นไป ผลลัพธ์ของ Tasks จะมี
  `ttlMs`รวมอยู่เสมอ และอายุการใช้งานแบบไม่จำกัดจะแสดงเป็น `"ttlMs": null`ไคลเอ็นต์ Tasks
  บนเวอร์ชัน 2.4.0 ไม่สามารถอ่านค่านั้นได้ `null`
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).
  เซิร์ฟเวอร์นี้กำหนด `DefaultTimeToLive` เป็น 15 นาที จึงส่งค่าเป็นตัวเลข

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# C# คู่มือย้ายระบบ

> บทเรียนนี้มุ่งเป้าไปที่ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ใช้คู่มือนี้เพื่อย้าย# เพียร์ MCP ของ C จากรุ่นแก้ไข 2025-11-25 ไปเป็น
2026-07-28 ด้วย C# SDK 2.4.1 อย่างเป็นทางการ ครอบคลุมแพตช์จาก 2.4.0 เป็น 2.4.1, HTTP แบบไร้สถานะ, ไคลเอ็นต์ที่ค้นหาก่อน, API ที่เลิกใช้แล้ว และตำแหน่งของ
ส่วนขยาย Tasks
อยู่ที่ใด

## เลือกไลบรารี

- **SDK อย่างเป็นทางการ.** ใช้ C# SDK 2.4.1 บน .NET SDK 10.0.404 (รันไทม์ 10.0.15),
  โดยกำหนดเป้าหมายเป็น `net10.0`C# อยู่ใน Tier 1 ใน
  [รายการ SDK](https://modelcontextprotocol.io/docs/sdk).
  - `ModelContextProtocol` 2.4.1: การโฮสต์ การแทรกทรัพยากร Dependency และ stdio
  - `ModelContextProtocol.AspNetCore` 2.4.1: เซิร์ฟเวอร์ Streamable HTTP
    (`WithHttpTransport` และ `MapMcp`).
  - `ModelContextProtocol.Core` 2.4.1 มีให้ใช้งานผ่านทั้งสองแพ็กเกจ
- **แพ็กเกจเดียว รองรับทั้งสองรุ่น.** ต่างจาก Java ตรงที่ไม่มีแพ็กเกจ "modern" แยกต่างหาก
  คุณเลือกรุ่นด้วย `ProtocolVersion` บนเซิร์ฟเวอร์ และ
  ตัวเลือกไคลเอ็นต์

## จาก 2.4.0 เป็น 2.4.1

[เวอร์ชัน 2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1)
เผยแพร่เมื่อ 2026-12-04 เป็นแพตช์การทำซีเรียลไลซ์ ไม่ใช่การเปลี่ยนแปลงโปรโตคอล ส่วน
[มุมมองเปรียบเทียบ](https://github.com/modelcontextprotocol/csharp-sdk/compare/v2.4.0...v2.4.1)
ไม่ได้แตะโค้ดการค้นหาหรือการเจรจาต่อรองของไคลเอ็นต์ การเปลี่ยนแปลงทั้งสามมีดังนี้:

- **เนื้อหาที่มีคำอธิบายประกอบ
  ([#2039](https://github.com/modelcontextprotocol/csharp-sdk/pull/2039)).**
  ใน 2.4.0 เนื้อหาที่มี `annotations` และลิงก์ทรัพยากรที่มี `icons`
  ทำให้การทำซีเรียลไลซ์ล้มเหลว ไคลเอ็นต์ได้รับข้อความ `-32603` "เกิดข้อผิดพลาด" ส่วน 2.4.1
  แก้ไขปัญหานี้แล้ว
- **คุณสมบัติ Null
  ([#2067](https://github.com/modelcontextprotocol/csharp-sdk/pull/2067)).**
  ตอนนี้ตัวเลือกซีเรียลไลเซอร์เริ่มต้นจะเขียน `null` คุณสมบัติที่ผู้ใช้กำหนด
  ใน `structuredContent` และในอาร์กิวเมนต์ของเครื่องมือที่ไคลเอ็นต์ส่ง ประเภท
  ของโปรโตคอลยังคงละสมาชิกที่เป็น null ไว้ เซิร์ฟเวอร์ Tasks จะเขียนค่า `ttlMs`
  (`null` หมายถึงไม่จำกัด)เสมอ และไคลเอ็นต์ Tasks 2.4.0 ไม่สามารถอ่าน
  `"ttlMs": null`ได้ ให้อัปเกรดไคลเอ็นต์ Tasks ก่อน หรือกำหนดขีดจำกัดที่มีค่าจำกัดให้กับที่เก็บ
  `DefaultTimeToLive`.
- **สื่อสำหรับ Sampling
  ([#2034](https://github.com/modelcontextprotocol/csharp-sdk/pull/2034)).**
  ข้อมูลภาพและเสียงของ Sampling จะไม่ถูกเข้ารหัส base64 ซ้ำสองครั้งอีกต่อไป

การเปลี่ยนแปลงเหล่านี้ไม่มีผลต่อการเรียกที่ตัวอย่างบทเรียนใช้ ตัวอย่าง C ทุกชุด# ตัวอย่าง
สร้างด้วย `0 Warning(s)` และ `0 Error(s)` และผ่านชุดทดสอบบนทั้งสอง
เวอร์ชัน การตรวจสอบสัญญาใน
[`SdkContractSmoke.cs`](../../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) ยืนยันการแก้ไขทั้งสองรายการ
บน 2.4.0 การตรวจสอบล้มเหลวด้วยเหตุผลที่ถูกต้อง:

```text
FAIL contract nullable structured output: ...$.note: required property missing in {"id":"a1"}
FAIL contract annotated content: McpProtocolException: Request failed (remote): An error occurred.
```

## เซิร์ฟเวอร์: HTTP แบบไร้สถานะเป็นค่าเริ่มต้น

`HttpServerTransportOptions.SessionMode` มีค่าเริ่มต้นเป็น
`HttpServerSessionMode.Stateless` ตั้งแต่ 2026-07-28 (SEP-2567). `Stateless` เป็น
พร็อพเพอร์ตีอำนวยความสะดวกที่ครอบอยู่เหนือ `SessionMode`: `Stateless = true` เลือก
`HttpServerSessionMode.Stateless`บทเรียนกำหนดค่านี้ไว้อย่างชัดเจน เพื่อให้
เห็นเจตนาได้ชัดเจน:

```csharp
builder.Services.AddMcpServer(o => o.ProtocolVersion = "2026-07-28")
    .WithHttpTransport(o => o.Stateless = true)
    .WithTools<BasketTools>();
// ...
app.MapMcp("/mcp");
```

| `SessionMode` | คำขอ 2026-07-28 | `initialize` ไคลเอ็นต์ |
| --- | --- | --- |
| `Stateless` (ค่าเริ่มต้น) | ให้บริการแยกตามคำขอ ไม่มี `Mcp-Session-Id`; GET, DELETE และ `/sse` ปิดใช้งาน | ไม่มีเซสชัน แต่ละคำขอทำงานแยกจากกัน |
| `Stateful` | ถูกปฏิเสธด้วย `-32022`ทำให้ไคลเอ็นต์ที่รองรับสองเส้นทางลดระดับลง | ได้รับเซสชัน |
| `StatefulForInitializeClients` | ให้บริการแยกตามคำขอที่ปลายทางเดียวกัน | ได้รับเซสชัน ใช้วิธีนี้เพื่อทยอยย้ายไคลเอ็นต์ |

โหมดไร้สถานะไม่สามารถส่งคำขอจากเซิร์ฟเวอร์ไปยังไคลเอ็นต์ได้ ให้ใช้คำขอแบบหลายรอบการสื่อสาร
แทน (`input_required`) โปรดดู
[บทเรียน 18](../../18-multi-round-trip/README.md)ตัวเลือกที่ใช้ได้เฉพาะกับเซสชัน เช่น
ตัวอย่างเช่น `IdleTimeout`, `MaxIdleSessionCount`และ
`EventStreamStore`เลิกใช้แล้วภายใต้ `MCP9006`.

`McpServerOptions.ProtocolVersion` กำหนดสิ่งที่เซิร์ฟเวอร์ยอมรับ:

- `null`: ทั้งห้ารุ่น `initialize` ไคลเอ็นต์จะได้รับเวอร์ชันที่ร้องขอ
  หรือ `2025-11-25`ไคลเอ็นต์ที่ค้นหาจะได้รับ `2026-07-28`.
- `"2026-07-28"`: เซิร์ฟเวอร์ปฏิเสธ `initialize`.
- ค่าเวอร์ชันก่อนหน้า: เซิร์ฟเวอร์ปฏิเสธข้อมูลเมตาต่อคำขอของ 2026-07-28

## ไคลเอ็นต์: ค้นหาก่อน แล้วค่อยสำรอง

`McpClientOptions.ProtocolVersion` ควบคุมการเจรจาต่อรอง:

- **`null` (ค่าเริ่มต้น).** ไคลเอ็นต์ให้ความสำคัญกับ 2026-07-28 และตรวจสอบด้วย
  `server/discover`หากการตรวจสอบเกิดข้อผิดพลาดหรือหมดเวลา ไคลเอ็นต์จะถอยกลับไปใช้
  `initialize` การจับมือและลดระดับเป็นเวอร์ชันที่เซิร์ฟเวอร์รองรับ
- **`"2026-07-28"`.** นี่คือทั้งเวอร์ชันที่ร้องขอและเวอร์ชันขั้นต่ำ
  ไคลเอ็นต์จะไม่ถอยกลับ แต่จะแสดงข้อผิดพลาด `McpException` แทน ทุก
  คำขอจะมี `io.modelcontextprotocol/protocolVersion` ใน `_meta`.
- **เวอร์ชันก่อนหน้า เช่น `"2025-11-25"`.** ไคลเอ็นต์จะข้ามการตรวจสอบ
  และใช้ `initialize`.

การตรวจสอบจะรอ `DiscoverProbeTimeout`โดยค่าเริ่มต้นคือ 5 วินาที โปรเซสลูก stdio ที่เริ่มทำงานช้า
เช่น `dotnet` การโหลด DLL บนเอเจนต์บิลด์ที่มีงานหนัก อาจใช้เวลานานกว่านั้น
ไคลเอ็นต์ที่ระบุเวอร์ชันไว้จะแสดงข้อผิดพลาด "เซิร์ฟเวอร์ไม่รองรับเวอร์ชันโปรโตคอลที่ร้องขอ
'2026-07-28'" ส่วนไคลเอ็นต์ที่ไม่ได้ระบุเวอร์ชันจะถอยกลับไปใช้
`initialize`อย่างเงียบ ๆ ให้เพิ่มเวลาหมดเวลาสำหรับเพียร์ที่เริ่มทำงานช้า:

```csharp
await using var client = await McpClient.CreateAsync(transport, new()
{
    ProtocolVersion = "2026-07-28",
    DiscoverProbeTimeout = TimeSpan.FromSeconds(30),
});
```

เหตุการณ์นี้เกิดขึ้นขณะตรวจสอบ 2.4.1 เมื่อรันชุดทดสอบหลายชุดพร้อมกัน
การทดสอบไคลเอ็นต์ SDK แบบ stdio ในบทเรียน 17 และ 18 ล้มเหลวด้วยข้อผิดพลาดดังกล่าว เมื่อรัน
แยกกัน ทั้งสองชุดผ่านการทดสอบสองครั้ง

## API ที่เลิกใช้แล้วจะแจ้งเตือนขณะคอมไพล์

Roots, Sampling และ Logging ใช้การวินิจฉัย `MCP9005`ร่วมกัน ข้อความแต่ละรายการระบุว่า
"ฟีเจอร์ *นี้* เลิกใช้แล้วตั้งแต่ specification version 2026-07-28
และอาจถูกนำออกในเวอร์ชันถัดไป ดูข้อมูลเพิ่มเติมได้ที่ SEP-2577"
สมาชิกที่ได้รับผลกระทบ:

- Roots: `McpClientHandlers.RootsHandler` และ `McpServer.RequestRootsAsync`.
- Sampling: `McpClientHandlers.SamplingHandler`, ทั้งสองรายการ `McpServer.SampleAsync`
  โอเวอร์โหลด `McpServer.AsSamplingChatClient`, และ
  `McpServerOptions.MaxSamplingOutputTokens`.
- Logging: `McpServer.AsClientLoggerProvider`.

ถือว่าคำเตือนแต่ละรายการเป็นงานย้ายระบบ ย้ายคำขอจากเซิร์ฟเวอร์ไปยังไคลเอ็นต์ไปใช้
คำขอแบบหลายรอบการสื่อสาร แทนที่จะปิดคำเตือน หากจำเป็นต้อง
คงการเรียกไว้เพื่อรองรับเพียร์รุ่นเก่า ให้ปิดคำเตือน `MCP9005` เฉพาะรอบการเรียกนั้นเท่านั้น ส่วน API อื่น ๆ ที่
เลิกใช้แล้วซึ่งควรตรวจหา ได้แก่: `MCP9004` (SSE แบบเดิม), `MCP9006` (เฉพาะเซสชัน
ตัวเลือก HTTP), และ `MCP9007` (`AuthorizationRedirectDelegate`; ให้ใช้
`AuthorizationCallbackHandler`)แทน ดู
[รายการการวินิจฉัย](https://github.com/modelcontextprotocol/csharp-sdk/blob/main/docs/list-of-diagnostics.md#obsolete-apis).
ตัวอย่าง C# ในที่เก็บนี้สร้างได้โดยไม่มีคำเตือน ดังนั้นจึงไม่มีตัวอย่างใด
เรียกใช้ API เหล่านี้

## Tasks เป็นแพ็กเกจแยกต่างหาก

ส่วนขยาย Tasks เผยแพร่เป็น
[`ModelContextProtocol.Extensions.Tasks` 2.4.1](https://www.nuget.org/packages/ModelContextProtocol.Extensions.Tasks/2.4.1).
แพ็กเกจนี้ขึ้นต่อกับ `ModelContextProtocol [2.4.1]`เท่านั้น ดังนั้นให้อัปเกรดทั้งสอง
พร้อมกัน โดยไม่ได้ทำเครื่องหมายว่าเป็นฟีเจอร์ทดลอง

- เซิร์ฟเวอร์: `WithTasks(store)` ประกาศ `io.modelcontextprotocol/tasks` และ
  ให้บริการ `tasks/get`, `tasks/update`, และ `tasks/cancel`.
- ไคลเอ็นต์: `CallToolAsTaskAsync`, `GetTaskAsync`, `CancelTaskAsync`, และ
  `CallToolWithPollingAsync`.

มีช่องว่างสองจุดที่คุณต้องจัดการเอง:

- `InMemoryMcpTaskStore` ไม่ได้ผูกงานกับผู้เรียก
- ตัว `tasks/cancel` จัดการจะยืนยันคำขอ แม้ที่เก็บจะ
  ปฏิเสธก็ตาม หากต้องการปฏิเสธการยกเลิก ที่เก็บต้องแสดงข้อผิดพลาด

ตัวอย่าง [C# Tasks](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/README.md)
แสดงการเลือกใช้ การตรวจสอบสถานะ การยกเลิก และที่เก็บซึ่งผูกแต่ละงานกับผู้เรียก

## เรียกใช้

ใช้ .NET SDK 10.0.404 และ Python 3.13.17 การทดสอบ Python ใช้เฉพาะ
ไลบรารีมาตรฐาน ทุกบล็อกเริ่มจากรูทของที่เก็บ

แกนหลักแบบไร้สถานะ
([บทเรียน 17](../../17-stateless-core/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\17-stateless-core\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll
```

หลายรอบการสื่อสาร
([บทเรียน 18](../../18-multi-round-trip/solution/dotnet/README.md)):

```powershell
cd 03-GettingStarted\18-multi-round-trip\solution\dotnet
dotnet restore
dotnet build --no-restore
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

การทดสอบควันของ Module 03 และการตรวจสอบสัญญาของ SDK: สร้างโปรเจกต์ทั้งเจ็ดที่ระบุไว้
ใน [คู่มือทดสอบ .NET](../../tests/dotnet/README.md), จากนั้นเรียกใช้:

```powershell
dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
```

Tasks:

```powershell
cd 05-AdvancedTopics\mcp-tasks\solution\csharp
dotnet run -- --self-test
```

ผลลัพธ์ที่คาดหวังบน 2.4.1:

- **สร้าง:** `0 Warning(s)` และ `0 Error(s)` สำหรับแต่ละโปรเจกต์
- **การทดสอบโปรโตคอลของบทเรียน 17:** `Ran 5 tests` และ `OK`.
- **การทดสอบทรานสคริปต์ของบทเรียน 17:** `Ran 1 test` และ `OK`. การทดสอบเล่นทรานสคริปต์บนสายร่วมกันซ้ำครบทั้ง
  เก้าขั้น ตั้งแต่
  `first-request-without-discovery` ถึง `missing-envelope`.
- **การทดสอบโปรโตคอลของบทเรียน 18:** `Ran 5 tests` และ `OK`.
- **การทดสอบควัน:** สาม `PASS contract` บรรทัด (การตรึงโปรโตคอล เอาต์พุตแบบมีโครงสร้างที่อนุญาตค่า null
  และเนื้อหาที่มีคำอธิบายประกอบ), จากนั้น
  `PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.`
- **Tasks:** การตรวจสอบห้ารายการ จากนั้น `PASS` การตรวจสอบ
  `PASS Tasks self-test: 5 checks, protocol 2026-07-28, ModelContextProtocol.Extensions.Tasks 2.4.1.`

การตรวจสอบเหล่านี้ครอบคลุมการค้นหา ซองข้อมูลต่อคำขอและข้อผิดพลาดของเวอร์ชัน
คำแนะนำแคช ตัวจัดการที่ผูกกับผู้เรียก คำขอแบบหลายรอบการสื่อสาร และ
ส่วนขยาย Tasks แต่ไม่ครอบคลุม `subscriptions/listen` หรือการอนุญาตสิทธิ์

## เรียกใช้การทดสอบกับเพียร์รุ่นเก่า

การ [C# ทดสอบย้ายระบบด้วยตนเอง](../solution/csharp/README.md) จะเรียกใช้เพียร์ Python ที่ตรึงไว้
ใน [`solution/python`](../solution/python/README.md) ด้วย SDK
2.4.1 โดยบันทึกข้อมูลบนสายและยืนยันว่ามีการใช้รุ่นใด คุณต้องมี Python
เวอร์ชัน 3.10 ขึ้นไปในเครื่อง `PATH`.

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

คาดว่าจะมีการตรวจสอบเจ็ดรายการ `PASS` จากนั้น
`PASS Migration lab self-test: 7 checks in ...s, protocol 2026-07-28, ModelContextProtocol 2.4.1.`

การทดสอบนี้ยืนยันลักษณะการทำงานของไคลเอ็นต์ที่อธิบายไว้ข้างต้น และแสดงรายละเอียดที่
คู่มือนี้ไม่ได้กล่าวถึงในส่วนอื่น:

- **ข้อผิดพลาด JSON-RPC ทุกกรณีที่เกิดระหว่างการตรวจสอบจะทำให้ถอยกลับ,** ซึ่งรวมถึง `-32601`,
  `-32602`, `-32000`, และข้อผิดพลาดด้านสิทธิ์ `-32010`. เมื่อใช้ stdio
  ไคลเอ็นต์ที่ไม่ได้ตรึงเวอร์ชันจะส่ง `initialize` หลังจาก `-32010`. ตัว
  `ConnectAsync` ห่อหุ้มของแล็บจะหยุดการทำงานนั้น `initialize` ก่อนที่ข้อมูลจะออกไปบนสาย
- **HTTP 401 และ 403 จะไม่ทำให้ถอยกลับ.** ข้อผิดพลาดเหล่านี้จะแสดงเป็น
  `HttpRequestException`และจะส่งออกไปเพียง `server/discover` ส่วน HTTP 400 ที่ไม่มีเนื้อหาจะทำให้ถอยกลับ
  ได้
- **การหมดเวลาของการตรวจสอบจะส่ง `notifications/cancelled`,** แล้วตามด้วย `initialize`.
- **ไคลเอ็นต์ที่ตรึงเวอร์ชันไว้จะยังคงตรวจสอบ,** แล้วแสดงข้อผิดพลาด `McpException` ก่อน
  `initialize`. หลังจาก `-32010`, ข้อความยังคงระบุว่าเซิร์ฟเวอร์ "ดูเหมือนจะ
  ต้องใช้การจับมือ initialize" ดังนั้นให้อ่าน trace เพื่อหาสาเหตุที่แท้จริง
- **ผลการค้นหา `{}` ที่ไม่มีรายการจะทำให้แสดงข้อผิดพลาด `JsonException`** แทนที่จะถอยกลับไปใช้เวอร์ชันอื่น
  ได้
- **ไคลเอ็นต์ไม่ตรวจสอบ `structuredContent` กับ `outputSchema`.**
  ให้ตรวจสอบด้วยตนเอง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
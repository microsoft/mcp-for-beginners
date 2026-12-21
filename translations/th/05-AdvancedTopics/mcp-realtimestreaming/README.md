# ประมวลผลข้อมูลเรียลไทม์ผ่าน MCP

> บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ตัวอย่างที่เรียกใช้งานได้ใช้ Python **3.13.17** และ `mcp` **2.3.0** จาก
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**ขั้นที่ 5 · ขั้นสูง · ใช้เวลาประมาณ 60–120 นาที**, ไม่รวมการตั้งค่า การดาวน์โหลด
และการจัดเตรียมระบบคลาวด์ โปรดทำ [โมดูล 09](../../09-CaseStudy/README.md)
ให้เสร็จ และเตรียม [สภาพแวดล้อมทดสอบในเครื่อง](../README.md#run-and-validate).
โบรกเกอร์คือบริการที่รับและกระจายเหตุการณ์ระหว่างแอปพลิเคชัน
การสมัครรับข้อมูลของ Pulsar กำหนดวิธีที่ผู้ใช้รับข้อมูลร่วมกันและยืนยันข้อความ
เหตุการณ์ที่ส่งจากเซิร์ฟเวอร์ (SSE) เป็นวิธีที่เซิร์ฟเวอร์ใช้ส่งเหตุการณ์ผ่าน HTTP

## วัตถุประสงค์การเรียนรู้

- แยกความแตกต่างระหว่างการสตรีมข้อมูลของโบรกเกอร์กับการสตรีมการตอบกลับของ MCP
- ประมวลผลชุดเหตุการณ์ที่มีขอบเขต พร้อมรายงานความคืบหน้าที่ผูกกับคำขอ
- ใช้นโยบายควบคุมแรงดัน การยกเลิก ลำดับ และการเล่นซ้ำ
- เลือกใช้แฮนเดิลของงาน การสมัครรับข้อมูล หรือความคืบหน้าของคำขอ และ
  กู้คืนจากความล้มเหลวของแต่ละแบบ
- ออกแบบการผสานรวม Kafka/หรือ Pulsar ไว้เบื้องหลังปลายทาง MCP ที่ทำงานร่วมกันได้

## เรียกใช้ตัวอย่าง

เริ่มต้นด้วย `stream_observations` ใน
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). ซึ่งประมวลผลการสังเกตการณ์จำลอง 1–10 รายการ
รายงานความคืบหน้าหลังจากแต่ละรายการ และส่งคืนผลลัพธ์
แบบมีโครงสร้างขั้นสุดท้าย ค่าจำลองเหล่านี้เป็นข้อมูลทดสอบที่ระบุไว้อย่างชัดเจน ไม่ใช่
ทางเลือกสำรองสำหรับระบบใช้งานจริงเมื่อโบรกเกอร์ขัดข้อง

จาก `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

การทดสอบเรียกใช้ผ่าน SDK อย่างเป็นทางการ ตรวจสอบลำดับการสังเกตการณ์และการ
อัปเดตความคืบหน้าสามครั้ง และตรวจสอบ `resultType: "complete"`.
ในเอาต์พุตของไคลเอนต์ ให้มองหาผลลัพธ์ที่มีการสังเกตการณ์สามรายการพร้อมค่า
ลำดับ `0`, `1`และ `2`หากการนำเข้า Python ล้มเหลว ให้เปิดใช้งาน
สภาพแวดล้อมจาก [การตั้งค่าโมดูล](../README.md#run-and-validate).
อะแดปเตอร์ [คิว](../../../../05-AdvancedTopics/samples/queue_transport.py) ที่มีขอบเขต
คิวหนึ่งข้อความและการล้างข้อมูลการส่งผ่านที่กำหนดแน่นอน

## สตรีมสามประเภทที่แตกต่างกัน

| สตรีม | วัตถุประสงค์ | อายุการใช้งาน |
| --- | --- | --- |
| หัวข้อโบรกเกอร์ | เหตุการณ์ถาวรและจุดตรวจสอบ | ไม่ขึ้นกับ MCP |
| การตอบกลับของเครื่องมือ/ความคืบหน้า | รายงานงานของการดำเนินการหนึ่งรายการ | คำขอนั้น |
| `subscriptions/listen` | การแจ้งเตือนการเปลี่ยนแปลงที่เลือกเปิดใช้ | สตรีม POST หนึ่งรายการ |

อย่าส่งข้อมูลเทเลเมทรีทั่วไปเป็นการแจ้งเตือนการเปลี่ยนแปลงทรัพยากรของ MCP หรือเปิด
คำขอเครื่องมือทิ้งไว้ตลอดไปเพื่อใช้เป็นการสมัครรับข้อมูลโบรกเกอร์ทั่วไป ให้เปิดเผย
การค้นหา สแนปช็อต หรือแฮนเดิลเคอร์เซอร์ที่เซิร์ฟเวอร์สร้างขึ้น ซึ่งเหมาะกับ
แอปพลิเคชัน แฮนเดิลต้องหมดอายุ เพิกถอนได้ และต้องตรวจสอบสิทธิ์ทุกครั้งที่ใช้

MCP ไม่มีการเริ่มต้นระบบหรือเซสชันโปรโตคอลที่ครอบคลุมทั้งการเชื่อมต่อ เมื่อ
สตรีมการตอบกลับขาด การตอบกลับของคำขอที่กำลังดำเนินอยู่จะสูญหาย ส่วน Streamable HTTP ปัจจุบันไม่
กลับมาทำงานต่อผ่านรหัสเหตุการณ์ SSE หรือ `Last-Event-ID`เคอร์เซอร์ของแอปพลิเคชันสามารถ
รองรับการเล่นซ้ำโดยตั้งใจ แต่ไม่ใช่การกลับมาทำงานต่อของการส่งผ่าน

## ถามอีกครั้งภายหลัง บอกฉันเมื่อมีการเปลี่ยนแปลง หรือบอกความคืบหน้าของงาน

เมื่อไคลเอนต์ไม่สามารถรอคำตอบได้เฉย ๆ ก็แสดงว่ากำลังถามหนึ่งในสาม
คำถาม MCP 2026-07-28 ตอบแต่ละคำถามด้วยกลไกที่แตกต่างกัน และแต่ละกลไก
ก็ล้มเหลวไม่เหมือนกัน เลือกตามคำถามที่คุณกำลังถาม ไม่ใช่ตามคำว่า
“สตรีมมิง”:

| รูปแบบ | กลไก MCP | สตรีมที่ใช้ | ผู้เริ่มต้น | สิ่งที่เกิดขึ้นเมื่อขัดข้อง | สิ่งที่ไคลเอนต์ทำต่อ | แบบฝึกหัด |
| --- | --- | --- | --- | --- | --- | --- |
| **ถามอีกครั้งภายหลัง** | ส่วนขยาย Tasks `io.modelcontextprotocol/tasks`เป็นส่วนขยายเบตาที่คุณเลือกเปิดใช้ ไม่ใช่ส่วนหลักของโปรโตคอล การเรียกใช้จะส่งคืนแฮนเดิลของงาน จากนั้นคุณใช้ `tasks/get`, `tasks/update`และ `tasks/cancel`. | ไม่มีสตรีมใดเปิดค้างไว้ การตรวจสอบแต่ละครั้งเป็นคำขอสั้น ๆ ที่มีการตอบกลับของตนเอง | ไคลเอนต์ประกาศส่วนขยายนี้ ส่วนเซิร์ฟเวอร์จะตัดสินใจเป็นรายคำขอว่าจะส่งคืนแฮนเดิลหรือไม่ | งานของผู้เรียกรายอื่น `tasks/get` จะได้รับ `-32602`การตอบกลับแบบ `tasks/cancel` ได้รับการยืนยันขณะที่งานยัง `working`. | เก็บรหัสงานไว้ในที่จัดเก็บถาวร และตรวจสอบทุก `pollIntervalMs` จนกว่างานจะถึงสถานะสิ้นสุด | [แบบฝึกหัด Tasks](../mcp-tasks/README.md#run-the-lab) |
| **บอกฉันเมื่อแค็ตตาล็อกเปลี่ยนแปลง** | ส่วนหลัก `subscriptions/listen`พร้อมตัวกรอง เช่น `toolsListChanged` หรือ `resourceSubscriptions`การตอบรับ และการแจ้งเตือนที่ติดป้ายด้วยรหัสการสมัครรับข้อมูล | สตรีมการตอบกลับที่เปิดค้างไว้ของคำขอฟังนั้น | ไคลเอนต์ โดยระบุประเภทการแจ้งเตือนที่ต้องการ | สตรีมสิ้นสุดลงโดยไม่มี `subscriptions/listen` ผลลัพธ์ การเปลี่ยนแปลงที่เกิดขึ้นระหว่างที่สตรีมขาดจะไม่ถูกเล่นซ้ำ | เริ่มฟังอีกครั้งด้วยรหัสคำขอใหม่ รอการตอบรับครั้งใหม่ แล้วอ่านข้อมูลที่ต้องใช้อีกครั้ง | [แบบฝึกหัดการสมัครรับข้อมูล](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **บอกความคืบหน้าของคำขอนี้ให้ฉันทราบ** | ส่วนหลัก `notifications/progress`ซึ่งจับคู่ด้วย `progressToken` ที่คำขอส่งไปใน `_meta`. | สตรีมการตอบกลับของคำขอนั้นเพียงรายการเดียว | ไคลเอนต์ โดยส่ง `progressToken`เซิร์ฟเวอร์เป็นผู้เลือกว่าจะรายงานหรือไม่ | การตอบกลับสูญหายหลังจากรายงานความคืบหน้า 2 จาก 2 ไม่มีสิ่งใดทำให้สตรีมทำงานต่อหรือส่งการตอบกลับซ้ำ | อ่านข้อมูลอีกครั้งเพื่อทราบผลลัพธ์ หรือส่งคำขอใหม่ด้วยรหัสคำขอใหม่ หากเป็นการเขียน ให้ส่งคีย์การดำเนินการไปด้วย | [แบบฝึกหัดการสมัครรับข้อมูล สตรีมการเรียกใช้](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

คุณสามารถใช้ทั้งสองอย่างร่วมกันได้ แบบฝึกหัดการสมัครรับข้อมูลจะเปิดสตรีมการฟังไว้
ขณะที่เรียกใช้เครื่องมือที่รายงานความคืบหน้า และไคลเอนต์แยกทั้งสองอย่างออกจากกัน
โดยใช้ `subscriptionId` และ `progressToken`.

### จับภาพและตรวจสอบทรেস

ทรेसความล้มเหลวแต่ละรายการด้านล่างมาจากการเรียกใช้โค้ดเซิร์ฟเวอร์ของแบบฝึกหัดจริง
ไม่ใช่ตัวอย่างที่เขียนขึ้นเอง [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) เรียกใช้
แต่ละสถานการณ์ในกระบวนการ Python แยกกัน บันทึกทุกข้อความ และจำลอง
ความล้มเหลวหนึ่งครั้ง จาก `05-AdvancedTopics/mcp-realtimestreaming/traces`ให้เรียกใช้:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` เรียกใช้แบบฝึกหัดทั้งสองอีกครั้ง แล้วเปรียบเทียบข้อมูลที่จับภาพใหม่กับ
ไฟล์ข้อมูลทดสอบที่บันทึกไว้ โดยจะแสดง `Checked 3 fixtures: a fresh capture of each lab matches.`
เรียกใช้สคริปต์โดยไม่ใช้ `--check` เพื่อเขียนทับไฟล์ข้อมูลทดสอบหลังจากแบบฝึกหัดมีการเปลี่ยนแปลง
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) อ่านเฉพาะไฟล์ข้อมูลทดสอบที่บันทึกไว้ ดังนั้นจึง
ไม่ต้องใช้เครือข่าย โดยจะแสดงท้ายสุดว่า `Ran 19 tests` และ `OK`และการทดสอบแต่ละรายการ
ตั้งชื่อตามข้อกล่าวอ้างที่ตรวจสอบ เช่น
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

ข้อความที่ตัดตอนมาแต่ละรายการย่อให้เหลือหนึ่งบรรทัดต่อข้อความ:

- `->` คือไคลเอนต์ส่งไปยังเซิร์ฟเวอร์ `<-` คือเซิร์ฟเวอร์ส่งไปยังไคลเอนต์ และ `XX` คือข้อความจากเซิร์ฟเวอร์
  ที่รีเลย์ทดสอบทิ้งไป
- `#` บรรทัดแสดงสิ่งที่แอปไคลเอนต์เห็น หรือขั้นตอนที่แบบฝึกหัดดำเนินการ
- ข้อความที่ตัดตอนมาจะไม่รวม `jsonrpc`ข้อมูลต่อคำขอ `_meta` (เวอร์ชันโปรโตคอล
  ข้อมูลไคลเอนต์และความสามารถ)คำใบ้แคช ค่า TTL เวลาประทับของงาน
  `isError: false`เนื้อหา `type`และ `uri` ของทรัพยากร `mimeType` ใน
  ผลการอ่าน นอกจากนี้ยังไม่รวมการ `server/discover` และ `tools/list`
  แลกเปลี่ยนข้อมูล โดยจะคง `progressToken` และรหัสการสมัครรับข้อมูลไว้ ไฟล์ข้อมูลทดสอบ
  มีข้อความครบทุกข้อความ และ `test_readme_excerpts_come_from_the_fixtures`
  จะตรวจสอบทุกบรรทัดที่ตัดตอนมากับข้อมูลเหล่านั้น

### ทรेसความล้มเหลว: ถามอีกครั้งภายหลัง

แหล่งที่มา: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
ซึ่งจับภาพมาจาก [แบบฝึกหัด Tasks ของ Python](../mcp-tasks/solution/python/README.md)
ผ่าน Streamable HTTP ในหน่วยความจำ แต่ละคู่ของ `->` และ `<-` คือ POST หนึ่งรายการและการตอบกลับ HTTP ของรายการนั้น อลิซและบ็อบเป็นไคลเอนต์
แยกกันและมีโทเค็น bearer ของตนเอง ดังนั้นแต่ละรายจึงเริ่มที่รหัสคำขอ 1 โดย
จะแทนรหัสงานแบบสุ่ม และไฟล์ข้อมูลทดสอบจะไม่บันทึกส่วนหัว `server/discover`. `<taskId>`
ไว้ `Authorization`
ส่วนหัว

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**สิ่งที่แสดงให้เห็น:** แฮนเดิลของงานไม่ใช่ข้อมูลรับรองสิทธิ์ และการตอบรับการยกเลิก
ก็ไม่ได้หมายความว่างานสิ้นสุดลง บ็อบถูกปฏิเสธ ส่วนงานของอลิซยังคง
อยู่ในสถานะ `working` จนกว่าการตรวจสอบครั้งถัดไปจะแสดง `cancelled`.

ในการตอบกลับแบบ `tasks/get` ค่า `resultType: "complete"` อธิบายตัวการตอบกลับเอง
และ `status` อธิบายงาน กฎเหล่านี้มาจาก
[ข้อกำหนด Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [การยกเลิกงาน](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  “เมื่อสำเร็จ เซิร์ฟเวอร์ **ต้อง** ตอบรับคำขอด้วย
  ว่างเปล่า” สถานะที่สังเกตได้ของงาน "**อาจ** ยังคงเป็น `working` (หรือเป็นสถานะอื่นที่
  ยังไม่สิ้นสุด) หลังการตอบรับ” “การยกเลิกเป็นแบบ
  **ร่วมมือกัน**: คำขอส่งสัญญาณความประสงค์ และเซิร์ฟเวอร์เป็นผู้ตัดสินใจว่าจะ
  ดำเนินการตามคำขอหรือไม่ และเมื่อใด”
- [ข้อควรพิจารณาด้านความปลอดภัย](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  “เซิร์ฟเวอร์ **ต้อง** ตรวจสอบการยืนยันตัวตนและการอนุญาตกับคำขอที่เกี่ยวข้องกับ
  งานทุกรายการ เพื่อให้แน่ใจว่าไคลเอนต์มีสิทธิ์เข้าถึง
  งานนั้น”
- [การตรวจสอบงาน](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  “ไคลเอนต์ **ควร** บันทึกรหัสงานไว้ในที่จัดเก็บถาวร เพื่อให้การตรวจสอบ
  ดำเนินต่อได้หลังระบบขัดข้องหรือเริ่มต้นใหม่”

สำหรับ “ `taskId`ที่ไม่ถูกต้องหรือไม่มีอยู่”
[ข้อผิดพลาดของโปรโตคอล](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ระบุว่า “เซิร์ฟเวอร์ **ต้อง** ส่งข้อผิดพลาดนี้สำหรับ `tasks/get`” ซึ่งหมายถึง `-32602`งานนั้นเอง ข้อกำหนด
ไม่ได้ระบุข้อผิดพลาดสำหรับงานของผู้เรียกรายอื่น การส่งข้อผิดพลาดเดียวกันนั้น
`-32602` เป็นแนวทาง
[ปฏิบัติ](../mcp-tasks/README.md#practice-in-this-lab)ของแบบฝึกหัด เพื่อไม่ให้ผู้เรียกรู้
ว่างานของผู้อื่นมีอยู่หรือไม่ นอกจากนี้ ข้อกำหนดยังอนุญาตให้ไคลเอนต์หยุด
ตรวจสอบเมื่อเรียกใช้ `tasks/cancel`แล้ว หากผลลัพธ์สำคัญสำหรับคุณ ให้ตรวจสอบ
ต่อไป เพราะงานอาจยังเสร็จสิ้นเป็น `completed`.

### ทรেসความล้มเหลว: บอกฉันเมื่อแค็ตตาล็อกเปลี่ยนแปลง

แหล่งที่มา:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
ซึ่งจับภาพมาจาก [แบบฝึกหัดการสมัครรับข้อมูล](../../03-GettingStarted/19-subscriptions/README.md)
ผ่านสตรีมในหน่วยความจำของ SDK อย่างเป็นทางการ ซึ่งส่งข้อความเดียวกันกับ
stdio `A`, `writer`และ `B` คือการเชื่อมต่อไคลเอนต์สามรายการไปยังเซิร์ฟเวอร์เดียวและ
บอร์ดเดียว รหัสคำขอเป็นของ SDK เอง และไม่มีการปกปิดข้อมูลใด ๆ

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**สิ่งที่แสดงให้เห็น:** สตรีมการฟังใหม่ได้รับรหัสใหม่และการตอบรับใหม่
แต่ไม่ได้รับการเปลี่ยนแปลงที่พลาดไป ไคลเอนต์ทราบเรื่อง
`Missed during disconnect` ได้จากการอ่านบอร์ดอีกครั้งเท่านั้น ซึ่งเปลี่ยนจาก
การแก้ไขครั้งที่ 0 เป็นครั้งที่ 1

กฎเหล่านี้มาจากหน้า
[การสมัครรับข้อมูล](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [การตอบรับ](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  “เซิร์ฟเวอร์ **ต้อง** ส่ง `notifications/subscriptions/acknowledged` เป็นข้อความ
  แรกที่มีรหัสการสมัครรับข้อมูลใน `_meta` ภายใต้
  `io.modelcontextprotocol/subscriptionId`".
- [การปิดอย่างเรียบร้อย](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  การปิดช่องทางส่งผ่านโดยไม่มีผลลัพธ์การเสร็จสิ้น “บ่งชี้ถึงการตัดการเชื่อมต่อ
  ที่ไม่คาดคิด ซึ่งไคลเอนต์ **อาจ** ถือเป็นสัญญาณให้
  เชื่อมต่อใหม่” สำหรับ stdio “ไคลเอนต์ **ต้อง** ส่งซ้ำ `subscriptions/listen` เพื่อ
  สร้างการสมัครรับข้อมูลใหม่ — เซิร์ฟเวอร์ไม่เก็บสถานะการสมัครรับข้อมูล
  ไว้ข้ามการเชื่อมต่อใหม่”

ไม่มีสิ่งใดในสตรีมใหม่ส่งการเปลี่ยนแปลงที่พลาดไปซ้ำ ดังนั้นการอ่านอีกครั้งหลัง
ได้รับการตอบรับใหม่จึงเป็นวิธีที่ไคลเอนต์ใช้ตามข้อมูลให้ทัน แบบฝึกหัดสมัครรับข้อมูลการอัปเดตของทรัพยากรหนึ่งรายการ
การ `toolsListChanged`, `promptsListChanged`และ
`resourcesListChanged` ใช้สตรีมการฟัง การตอบรับ และ
การกู้คืนแบบเดียวกัน แต่ทรेसนี้ไม่ได้ทดสอบสิ่งเหล่านั้น

### ทรेसความล้มเหลว: บอกความคืบหน้าของคำขอนี้ให้ฉันทราบ

แหล่งที่มา: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
ซึ่งจับภาพมาจากเครื่องมือ `import_tasks` และ `add_task` ของแบบฝึกหัดการสมัครรับข้อมูล ผ่าน
สตรีมในหน่วยความจำเดียวกัน การเชื่อมต่อ `C` มีสตรีมการฟังเปิดอยู่แล้ว รีเลย์ทิ้งการตอบกลับสองรายการ ได้แก่
`listen-1` ผลลัพธ์หลังจาก `import_tasks` การแจ้งเตือนความคืบหน้าทั้งสองรายการ และการตอบกลับของ
ที่ระบุคีย์ไว้ SDK ใช้ `add_task`การหมดเวลาหนึ่งวินาที
แล้วรายงาน `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**สิ่งที่แสดงให้เห็น:** ความคืบหน้าถึง 2 จาก 2 แต่การตอบกลับมาไม่ถึง
ความคืบหน้าบอกไคลเอนต์ว่างานกำลังดำเนินอยู่ แต่ไม่ได้บอกว่างานสิ้นสุดอย่างไร ไคลเอนต์
จะทราบผลลัพธ์ของการนำเข้าเมื่ออ่านผล และลองส่งคำขอเขียนใหม่โดยใช้
(ID 4 ไม่ใช่ 3) พร้อมคีย์การดำเนินการเดิม ซึ่งเซิร์ฟเวอร์จะไม่นำไปใช้
ซ้ำ

กฎเหล่านี้มาจากข้อกำหนด:

- [บันทึกการเปลี่ยนแปลง การเปลี่ยนแปลงหลัก 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "การแจ้งเตือนที่ผูกกับคำขอ เช่น `notifications/progress` และ
  `notifications/message` จะยังคงส่งผ่านสตรีมการตอบกลับของ
  คำขอที่เกี่ยวข้อง ไม่ใช่ `subscriptions/listen` สตรีม"
- [บันทึกการเปลี่ยนแปลง การเปลี่ยนแปลงหลัก 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "เมื่อสตรีมการตอบกลับขัดข้อง คำขอที่กำลังดำเนินการจะสูญหาย ไคลเอนต์ **ต้อง**
  ส่งคำขอนั้นใหม่เป็นคำขอใหม่โดยใช้ request ID ใหม่"
- [ความคืบหน้า](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "การแจ้งเตือนความคืบหน้า **ต้อง** หยุดหลังจากดำเนินการเสร็จสิ้น"
- [การยกเลิก](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  บน stdio "ไคลเอนต์ **ต้อง** ส่งการแจ้งเตือน `notifications/cancelled`
  ที่อ้างอิงถึง request ID" ส่วนบน Streamable HTTP "การปิด
  สตรีมการตอบกลับ SSE คือสัญญาณการยกเลิก"

สำหรับสตรีมในหน่วยความจำเหล่านี้ เช่นเดียวกับ stdio การอัปเดตรายการรับฟังและความคืบหน้า
ใช้ช่องทางเดียวกัน ส่วน `subscriptionId` และ `progressToken` ต้องแยกออกจากกัน บน
Streamable HTTP ความคืบหน้าจะเดินทางผ่านสตรีม `tools/call` SSE ของ POST นั้นเอง
การตอบกลับ `-32001` คือโค้ดหมดเวลาของ Python SDK ไม่ใช่ข้อผิดพลาดของข้อกำหนด:
บันทึกการเปลี่ยนแปลงระบุว่า `-32000` เป็นไปตาม `-32019` การกำหนดของการนำไปใช้งาน ส่วน
`operation_key` อาร์กิวเมนต์เป็นแนวปฏิบัติทางวิศวกรรมของแล็บ ไม่ใช่ฟีเจอร์ของโปรโตคอล
ดู [sidecar เพื่อความน่าเชื่อถือ](../../08-BestPractices/reliability-sidecars/README.md).

## เชื่อมต่อ Kafka หรือ Pulsar ไว้เบื้องหลังเครื่องมือ

คงเซิร์ฟเวอร์ MCP มาตรฐานไว้เป็นอินเทอร์เฟซสาธารณะ แล้วใช้ broker เป็น
consumer ภายใน สำหรับ Kafka ให้กำหนด topic/การอนุญาต partition,
การเป็นเจ้าของ consumer group, การ commit offset และการจัดการรายการซ้ำ สำหรับ Pulsar
ให้กำหนดประเภท subscription, การยืนยันรับทราบ, การปฏิเสธการรับทราบ และ
นโยบายการส่งซ้ำ อย่าใช้ topic หรือ subscription ที่โมเดลระบุเพื่อหลบเลี่ยง
รายการที่อนุญาต

จำกัดขนาดคิวภายใน และใช้ backpressure แทนการปล่อยให้ใช้หน่วยความจำไม่จำกัด
ส่งต่อกำหนดเวลาและการยกเลิก พร้อมปิด consumer ในขั้นตอน
ล้างทรัพยากรตามวงจรชีวิต แยกการยืนยันว่าได้รับข้อความออกจากการประมวลผลสำเร็จ
บันทึก checkpoint ที่ปลอดภัยหลังจากเงื่อนไขคงสภาพของแอปพลิเคชันเป็นจริงแล้วเท่านั้น
ทั้ง MCP และ broker ต่างก็ไม่ได้ทำให้ผลข้างเคียงเกิดขึ้นเพียงครั้งเดียวโดยอัตโนมัติ

สำหรับ IoT ให้ใช้เวลาของเหตุการณ์และรองรับข้อมูลที่มาถึงล่าช้า สำหรับการตัดสินใจด้านการเงินหรือการดำเนินงาน
อย่าเหมารวมว่าความหน่วงต่ำหมายถึงความถูกต้อง ให้กำหนดนโยบายสำหรับข้อมูลเก่าและ
ข้อมูลที่มาถึงไม่เรียงตามลำดับ สำหรับงานวิเคราะห์ ให้แยกเวิร์กโหลดการเล่นซ้ำ/และการเติมข้อมูลย้อนหลัง ออกจาก
คำขอแบบโต้ตอบ และปกป้องโควต้าที่ใช้ร่วมกัน

## ทดสอบและแสดงหลักฐานเกี่ยวกับขีดจำกัด

แทนที่ตัวสร้างข้อมูลสังเกตการณ์สังเคราะห์ด้วย broker ที่คุณควบคุม โดยคง
อินเทอร์เฟซเครื่องมือที่มีขอบเขตจำกัดไว้ ทดสอบเหตุการณ์ซ้ำและเหตุการณ์ที่มาถึงไม่เรียงลำดับ ความล้มเหลวของ consumer
cursor ที่หมดอายุ การยกเลิก และคิวภายในที่เต็ม วัด
อายุของเหตุการณ์ตั้งแต่ต้นจนจบควบคู่ไปกับความหน่วงของคำขอ

ตัวอย่างในเครื่องทดสอบขอบเขต MCP แต่ไม่ได้ยืนยันว่ามี
Kafka/หรือการเชื่อมต่อ Pulsar การเล่นซ้ำแบบถาวร การติดตั้งใช้งานบนคลาวด์ ปริมาณงาน หรือ
แพลตฟอร์มประมวลผลเหตุการณ์ที่สมบูรณ์ ให้ทดสอบสิ่งเหล่านั้นกับ broker ที่จัดเตรียมไว้

ร่องรอยความล้มเหลวใช้ทรานสปอร์ตในหน่วยความจำและนาฬิกาจำลอง ซึ่งไม่ได้แสดงให้เห็น
การหลุดของเครือข่ายจริง หรือสตรีมการตอบกลับ Streamable HTTP ที่ขาดกลางคัน
ระหว่างส่งความคืบหน้า หรือแล็บ C# Tasks

## ตรวจสอบและทบทวน

สตรีมความคืบหน้าจากการเรียกเครื่องมือหนึ่งครั้งเป็น subscription ของ broker แบบถาวรหรือไม่
ไม่ใช่ สตรีมนั้นเป็นของคำขอนั้น การเล่นซ้ำแบบถาวรและ checkpoint เป็นข้อกังวลแยกต่างหากของ
แอปพลิเคชันและ broker ตัวอย่างในเครื่องประมวลผลชุดข้อมูลสังเคราะห์ที่มีขอบเขตจำกัด
ไม่ใช่เหตุการณ์สด

เซิร์ฟเวอร์รับทราบ `tasks/cancel`แล้ว งานหยุดแล้วหรือยัง ไม่
จำเป็น การยกเลิกเป็นแบบร่วมมือกัน ดังนั้นให้ตรวจสอบต่อไปหากผลลัพธ์
มีความสำคัญ และหากสตรีม listen ของคุณขาดการเชื่อมต่อ ให้เริ่ม listen ใหม่แล้วอ่านซ้ำ สตรีมใหม่
จะไม่เล่นซ้ำสิ่งที่คุณพลาดไป

## ขั้นตอนถัดไป

**ก่อนหน้า:** [การค้นหาเว็บ](../web-search-mcp/README.md) ·
**ถัดไป:** [การค้นหาเว็บแบบเรียลไทม์](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
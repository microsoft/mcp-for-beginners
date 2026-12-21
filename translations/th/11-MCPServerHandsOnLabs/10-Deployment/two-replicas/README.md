# เรียกใช้แบบเดียวกันกับเรพลิกาจริงสองตัว

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

บทเรียนเสริมนี้ต่อยอดจาก [แล็บ 10 กลยุทธ์การปรับใช้](../README.md)คุณจะเริ่มด้วย
เซิร์ฟเวอร์ MCP สองตัวเป็นโปรเซสของระบบปฏิบัติการแยกกัน วางพร็อกซีแบบวนรอบไว้
ข้างหน้า และกำหนดให้ทั้งสองใช้ที่เก็บข้อมูลร่วมกัน จากนั้นจงทำให้ตัวหนึ่งล่มโดย
ตั้งใจ แล้วตรวจสอบว่าผู้เรียกใช้ของคุณไม่สังเกตเห็น

ลองนึกถึงที่รับฝากเสื้อโค้ตที่มีพนักงานสองคนและราวแขวนหนึ่งราว หมายเลขบัตรของคุณอยู่
บนราว ไม่ได้อยู่ในความทรงจำของพนักงาน ดังนั้นพนักงานคนใดก็หยิบเสื้อโค้ตให้คุณได้
พนักงานยังคงตรวจสอบว่าบัตรเป็นของคุณ หากพนักงานคนหนึ่ง
พัก อีกคนก็ทำงานต่อโดยใช้ราวเดียวกัน

เผื่อเวลา 45–60 นาทีสำหรับส่วนที่ทำในเครื่อง ส่วน Azure เป็นทางเลือก

## สิ่งที่คุณจะได้เรียนรู้

- เหตุใดเซิร์ฟเวอร์ 2026-07-28 จึงไม่ต้องยึดเซสชัน และใช้อะไรแทน
- วิธีที่แฮนเดิลที่เซิร์ฟเวอร์ออกให้ยังคงผูกกับผู้เรียกใช้ที่สร้างแฮนเดิลนั้นใน
  เรพลิกาทุกตัว
- วิธีลองใหม่อย่างปลอดภัยเมื่อเรพลิกาตายหลังจากบันทึกการเปลี่ยนแปลงแล้ว: ใช้ JSON-RPC
  `id`ใหม่ ใช้คีย์การดำเนินการของแอปพลิเคชันเดิม และไม่มีผลข้างเคียงซ้ำ
- วิธีที่ W3C `traceparent` ใน `_meta` ช่วยให้คุณรวมสแปนจาก
  เรพลิกาต่าง ๆ เข้าด้วยกันได้
- วิธีวัดเวลาแฝงแบบเย็นและแบบอุ่น จำนวนการเรียกต่อเรพลิกา และการดำเนินการกับที่เก็บ
  ข้อมูล แล้วนำจำนวนเหล่านั้นไปคำนวณประมาณการ *ค่าใช้จ่าย*.
- เหตุใด `subscriptions/listen` สตรีมที่ทำงานต่อเนื่องยาวนานและข้อจำกัดด้านเวลาของเซิร์ฟเวอร์เลสจึงขัดแย้ง
  กัน

## ข้อกำหนดเบื้องต้น

- ทำ [คำขอแบบไร้สถานะและแฮนเดิลที่ระบุอย่างชัดเจน](../../../03-GettingStarted/17-stateless-core/README.md).
  แล็บนี้จะย้ายเรพลิกาที่อยู่ในโปรเซสไปเป็นโปรเซสจริง
- อ่านเรื่อง [การสมัครรับข้อมูลและเหตุการณ์การเปลี่ยนแปลง](../../../03-GettingStarted/19-subscriptions/README.md)
  เพื่อดูตารางเปรียบเทียบในภายหลังของแล็บนี้
- CPython 3.13.17 (เป้าหมายของหลักสูตร) และ `mcp==2.3.0`ส่วนการบันทึกผลการรัน
  ด้านล่างใช้ CPython 3.13.14 บน Windows
- ส่วนที่ทำในเครื่องไม่ต้องใช้ Docker บัญชีคลาวด์ API ของโมเดล หรือข้อมูลรับรองใด ๆ

## องค์ประกอบทดสอบทำงานร่วมกันอย่างไร

```mermaid
flowchart LR
    alice["client.py<br/>alice and bob"] -->|"POST /mcp<br/>Bearer token"| lb["balancer.py<br/>round robin, no affinity"]
    lb --> a["server.py replica A<br/>OS process"]
    lb --> b["server.py replica B<br/>OS process"]
    a --> store[("baskets.sqlite3<br/>shared store")]
    b --> store
    fleet["fleet.py<br/>start, kill, restart"] -.-> a
    fleet -.-> b
```

| ไฟล์ | หน้าที่ |
| --- | --- |
| `server.py` | เรพลิกาหนึ่งตัว ใช้ Streamable HTTP แบบไร้สถานะ `MCPServer` พร้อมการตอบกลับแบบ JSON เครื่องมือ `create_basket`, `add_item`และ `view_basket`แมปโทเค็นผู้ถือกับตัวตน เพิ่ม `x-replica` และ `x-replica-pid` ส่วนหัวการตอบกลับ และเปิดเผย `/healthz`. |
| `balancer.py` | พร็อกซีย้อนกลับแบบวนรอบอย่างง่าย ไม่ผูกผู้เรียกใช้ไว้กับเรพลิกาใด หากเชื่อมต่อไม่ได้ก็จะลองเรพลิกาถัดไป หากเรพลิกาตายหลังจากส่งคำขอแล้ว จะส่งกลับ `502` พร้อมกับ `x-upstream-error: after-send`เพราะไม่อาจทราบได้ว่าเครื่องมือบันทึกการเปลี่ยนแปลงแล้วหรือยัง |
| `fleet.py` | เริ่มเรพลิกาทั้งสองตัวและตัวกระจายโหลดบนพอร์ตลูปแบ็กที่สุ่มมา รอให้ `/healthz` ถึงกำหนดเวลา แล้วปิดหรือเริ่มเรพลิกาใหม่ |
| `client.py` | เรียกใช้สถานการณ์ บันทึกว่าเรพลิกาใดให้บริการแต่ละคำขอ ลองใหม่อย่างปลอดภัย และพิมพ์ผลการวัด |
| `cost_estimate.py` | แปลงจำนวนที่วัดได้เป็นประมาณการค่าใช้จ่ายที่มีป้ายกำกับ |
| `test_two_replicas.py` | การทดสอบเจ็ดรายการที่พิสูจน์เงื่อนไขคงที่ |
| `Dockerfile`, `../infra/` | การปรับใช้ Azure Container Apps ซึ่งเป็นทางเลือก ผู้เขียนหลักสูตรไม่ได้ทดลองรัน |

ตัวกระจายโหลดเป็นโปรเซสแยกต่างหาก แทนที่จะวนรอบที่ฝั่งไคลเอ็นต์ ลูป
ที่ฝั่งไคลเอ็นต์อาจเลือกเรพลิกาเองได้ แต่เมื่อนั้นไคลเอ็นต์ของคุณก็จะรู้
เรื่องเรพลิกา ซึ่งเป็นสิ่งที่ตัวกระจายโหลดจริง ๆ ซ่อนไว้ เมื่อใช้พร็อกซี
ไคลเอ็นต์จะเห็น URL เดียว เหมือนกับที่เห็นใน Azure

## เรียกใช้

จากรูทของที่เก็บโค้ด:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python
python -m pip install -r requirements.txt "pytest>=9.2.0,<10"
python client.py --launch
```

บน macOS หรือ Linux ให้ใช้ `python3` หาก `python` ไม่มีอยู่ใน PATH ของคุณ

### ผลลัพธ์ที่คาดหวัง

รหัสโปรเซส พอร์ต trace ID และเวลาแตกต่างกันในแต่ละครั้งที่รัน ลำดับของเรพลิกา
อาจเริ่มต้นด้วย `B`นี่คือผลจากการบันทึกการรันครั้งหนึ่ง:

```text
Started replicas A (pid 26416) and B (pid 175632) sharing baskets.sqlite3; balancer at http://127.0.0.1:61606/mcp
alice create_basket                ok          [A#3:200] items=[]
alice add apple                    ok          [B#4:200] items=['apple']
bob view alice's basket            denied      [A#3:200] Error executing tool view_basket: Basket unavailable
bob view alice's basket            denied      [B#4:200] Error executing tool view_basket: Basket unavailable
Recycled A: killed pid 26416 (exit 1)
alice add bread while A is down    ok          [B#5:200] items=['apple', 'bread']
alice add milk while A is down     ok          [B#6:200] items=['apple', 'bread', 'milk']
Restarted A as pid 216096 on a new port
alice view after restart           ok          [A#7:200] items=['apple', 'bread', 'milk']
alice view after restart           ok          [B#8:200] items=['apple', 'bread', 'milk']
alice add cheese (crash, retry)    ok replayed [A#9:502 -> B#10:200] items=['apple', 'bread', 'milk', 'cheese']
Replica A exited with code 70 after committing; the retry was replayed by B
Trace ba68082fee58d280957fa593d06a6a0d in replica logs: [('A', '9', '9b1919ba2d5d9396', 'ok'), ('B', '10', 'bd3d586b22bc2e4e', 'replayed')]
Final items: ['apple', 'bread', 'milk', 'cheese']

Per replica process (local loopback measurement, not a cloud latency):
replica      pid requests startup ms  cold ms warm p50 ms  cold request
A          26416        4       5800     42.5        27.4  server/discover
B         175632       18       5232      5.8         6.9  tools/list
A         216096        1       3707      7.2           -  tools/call
A         211564       11       2864     93.0         6.5  tools/call
MCP requests per replica (both callers): {'A': 16, 'B': 18}
Store operations per replica: {'A': {'tool_calls': 15, 'read_tx': 13, 'write_tx': 2, 'statements': 40}, 'B': {'tool_calls': 16, 'read_tx': 12, 'write_tx': 4, 'statements': 52}}

COST ESTIMATE (x1 of the measured run; not a bill)
meter                                        quantity   unit price         cost
Container Apps vCPU-seconds                   9.15944      not set            -
Container Apps GiB-seconds                    18.3189      not set            -
Container Apps requests (millions)            3.5e-05      not set            -
Store transactions (SQL)                           31      not set            -
Log ingestion (GB)                          1.252e-05      not set            -
total: prices not supplied for Container Apps vCPU-seconds, ...
```

แต่ละ `[A#9:502 -> B#10:200]` รายการบันทึกจะแสดงเรพลิกา JSON-RPC `id`และ
สถานะ HTTP ของความพยายามแต่ละครั้ง รหัสออกของ Windows สำหรับโปรเซสที่ถูกปิดคือ
`1`ส่วนรหัสออก `70` มาจากฮุกทดสอบที่ทำให้เรพลิกาล่มหลังจากที่มัน
บันทึกการเปลี่ยนแปลงแล้ว

## เหตุใดจึงไม่ต้องยึดเซสชัน

ข้อกำหนดทำให้ MCP เป็นโปรโตคอลแบบไร้สถานะ ใน
[ความไร้สถานะ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness),
เซิร์ฟเวอร์ **ไม่ควร** กำหนดให้ไคลเอ็นต์ใช้การเชื่อมต่อหรือ
โปรเซสเดิมซ้ำ และระบุว่าสถานะที่คร่อมหลายคำขอ **ต้อง** อ้างอิงด้วย
ตัวระบุที่ไคลเอ็นต์ส่งมาพร้อมแต่ละคำขอ ส่วน
[การส่งผ่าน Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
นำเซสชันระดับโปรโตคอลออกไปแล้ว ดังนั้นจึงไม่มี `Mcp-Session-Id` ให้ใช้กำหนดเส้นทาง

จึงเหลือสองหน้าที่สำหรับโค้ดของคุณ:

1. **เก็บสถานะไว้นอกโปรเซส.** เรพลิกาทั้งสองเปิดไฟล์ SQLite เดียวกัน
   การเรียกใช้เครื่องมือแต่ละครั้งจะเปิดธุรกรรมสั้น ๆ ของตัวเอง และการเขียนใช้
   `BEGIN IMMEDIATE`ดังนั้นทั้งสองโปรเซสจึงไม่แทรกสลับการเขียนที่ยังไม่เสร็จครึ่งหนึ่ง
2. **ตรวจสอบสิทธิ์ทุกครั้งที่ใช้แฮนเดิล.** `create_basket` ส่งกลับค่า
   ที่คาดเดาไม่ได้ `basket_id`และที่เก็บข้อมูลจะบันทึกตัวตนของเจ้าของ
   แฮนเดิลนั้น `view_basket` และ `add_item` ค้นหาตะกร้า *และ* เจ้าของ bob
   จะได้รับ `Basket unavailable` คำตอบเดียวกันเมื่อเป็นตะกร้าของผู้อื่นและเมื่อเป็น
   ตะกร้าที่ไม่มีอยู่จริง ดังนั้นข้อผิดพลาดจึงไม่ยืนยันว่าแฮนเดิลนั้นมีอยู่
   จริง

เนื่องจากทั้งสองหน้าที่อยู่ในโค้ดและข้อมูล การตั้งค่า Azure Container Apps สำหรับ
[การยึดเซสชัน](https://learn.microsoft.com/azure/container-apps/sticky-sessions)
จึงคงค่าเริ่มต้นไว้ `none`.

## นำเรพลิกากลับมาใช้ใหม่และรักษาสถานะไว้

`fleet.kill("A")` จบการทำงานของโปรเซสเรพลิกา A ความพยายามเชื่อมต่อของตัวกระจายโหลด
ล้มเหลว จึงส่งคำขอไปยัง B ซึ่งอ่านตะกร้าจากที่เก็บข้อมูล
`fleet.restart("A")` เริ่มโปรเซสใหม่ด้วยรหัสโปรเซสใหม่และ
พอร์ตใหม่ แล้วแจ้งที่อยู่ใหม่ให้ตัวกระจายโหลดทราบ จากนั้น A ที่เริ่มใหม่ก็ให้บริการ
ตะกร้าที่ไม่เคยเห็นตอนถูกสร้าง นี่คือคุณสมบัติของการขยายระบบ: ไม่มีเรพลิกาใด
เป็นเจ้าของสิ่งใด

## ลองใหม่โดยไม่ทำให้เกิดผลข้างเคียงซ้ำ

ความล้มเหลวที่อันตรายคือเมื่อเรพลิกาบันทึกการเปลี่ยนแปลงแล้วตายก่อนที่จะ
ตอบกลับ ฮุกทดสอบทำเช่นนี้กับการเรียก `cheese` โดยเฉพาะ:

```mermaid
sequenceDiagram
    participant C as client.py
    participant L as balancer.py
    participant A as replica A
    participant B as replica B
    participant S as shared store
    C->>L: tools/call add_item (id 9, key K)
    L->>A: forward
    A->>S: insert item, remember key K
    A--xL: process exits before replying
    L-->>C: 502, x-upstream-error: after-send
    C->>L: tools/call add_item (id 10, same key K)
    L->>B: forward
    B->>S: key K already used for this request
    B-->>C: stored result, replayed: true
```

มีกฎสองข้อที่ทำให้การลองใหม่ปลอดภัย:

- **JSON-RPC ใหม่ `id` สำหรับการลองแต่ละครั้ง.** ค่า `id` จะจับคู่การตอบกลับ
  กับคำขอของมันเท่านั้น ข้อกำหนดระบุว่าค่านั้นต้องต่างจากคำขอใด ๆ ที่
  ผู้ส่งยังรอคำตอบอยู่ และไม่ได้บอกอะไรว่าได้ทำงานนั้น
  ไปแล้วหรือยัง SDK จะจัดสรรค่า `id` ใหม่สำหรับทุกความพยายาม ดังนั้นอย่า
  ใช้ `id` เพื่อตรวจหาคำขอซ้ำ
- **ใช้คีย์การดำเนินการเดิมสำหรับเจตนาเดิม.** `add_item` และ
  `create_basket` กำหนดให้มี `operation_key`ที่เก็บข้อมูลจะบันทึกแต่ละคีย์แยกตาม
  ตัวตน พร้อมลายนิ้วมือของอาร์กิวเมนต์และผลลัพธ์ ในธุรกรรมเดียวกัน
  กับการเปลี่ยนแปลง หากส่งซ้ำด้วยอาร์กิวเมนต์เดิม ก็จะส่งผลลัพธ์ที่
  บันทึกไว้กลับมาพร้อม `replayed: true`แต่หากส่งซ้ำด้วย *อาร์กิวเมนต์ที่* ต่างกัน ก็จะถูก
  ปฏิเสธด้วย `Operation key already used for a different request`.

`client.py` ลองใหม่เฉพาะเครื่องมืออ่านอย่างเดียว หรือการเรียกที่มีคีย์การดำเนินการ
คีย์และตะกร้ามีวันหมดอายุ ดังนั้นที่เก็บข้อมูลจึงมีขนาดจำกัด

## เชื่อมโยง trace ข้ามเรพลิกา

ข้อกำหนดสงวน `traceparent`, `tracestate`และ `baggage` คีย์ไว้สำหรับ
ใน [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
W3C Trace Context `client.py` ส่ง trace ID เดียวสำหรับ `cheese`
การดำเนินการทั้งหมด และ span ID ใหม่สำหรับแต่ละครั้งที่ลอง:

```python
meta = {"traceparent": f"00-{trace_id}-{span_id}-01"}
```

ตัวกระจายโหลดบันทึก trace ID ที่ส่งต่อ และแต่ละเรพลิกาเขียนบรรทัดบันทึก JSON
`tool_call` พร้อม `trace_id`, `parent_span_id`, `jsonrpc_id`และ
`operation_key`ในผลลัพธ์ที่คาดหวัง เรพลิกา A บันทึกความพยายามที่ทำการเปลี่ยนแปลงแล้ว
ส่วนเรพลิกา B บันทึกการเล่นซ้ำ ทั้งคู่ใช้ trace
`ba68082fee58d280957fa593d06a6a0d`เดียวกัน ค้นหา ID นั้นแล้วจะพบทั้งสองสแปน
ค่า `traceparent` ที่มีรูปแบบผิดจะถูกละเว้น และเรพลิกาจะเริ่ม trace ใหม่

แล็บนี้เขียนบรรทัดบันทึกแทนการส่งออกสแปน OpenTelemetry ดังนั้นคุณ
จึงอ่านได้โดยไม่ต้องใช้ตัวรวบรวม ชื่อฟิลด์สอดคล้องกับสิ่งที่
ตัวส่งออกจะส่งไป

## วัดเวลาแฝง จำนวนการเรียก และการดำเนินการกับที่เก็บข้อมูล

ตารางเวลาแฝงมีหนึ่งแถวต่อโปรเซส *ของเรพลิกา*, ดังนั้นเรพลิกาที่เริ่มใหม่
จะได้แถวใหม่:

- **เวลาเริ่มต้นเป็นมิลลิวินาที**: ตั้งแต่เริ่มโปรเซสจนพร้อมทำงาน `/healthz`.
- **เวลาแบบเย็นเป็นมิลลิวินาที**: คำขอ MCP แรกที่โปรเซสนั้นให้บริการ
- **เวลาแบบอุ่น p50 เป็นมิลลิวินาที**: ค่ามัธยฐานของรายการที่เหลือ
- **คำขอ** และ **การดำเนินการกับที่เก็บข้อมูล**: นับโดยไคลเอ็นต์ โดยแต่ละเรพลิกา
  นับตามเส้นทาง `/stats` และจากบรรทัดบันทึก การทดสอบตรวจสอบว่า
  ค่าทั้งสามตรงกัน

นี่คือการวัดผ่านลูปแบ็กบนเครื่องเดียว แสดงให้เห็นว่าใช้เวลาไปกับอะไร
เช่น การเริ่มอินเทอร์พรีเตอร์ แต่ไม่ใช่เวลาแฝงของคลาวด์ การทดสอบตรวจสอบ
เงื่อนไขคงที่ ไม่ใช่เกณฑ์ด้านเวลา: เรพลิกาทั้งสองให้บริการ และสถานะยังคงอยู่

## ประมาณการค่าใช้จ่ายจากสิ่งที่คุณวัดได้

`cost_estimate.py` เป็น **ประมาณการ**, ที่ระบุว่าเป็นแนวปฏิบัติทางวิศวกรรม ซึ่ง
ไม่ใช่ใบเรียกเก็บเงิน รายการราคา หรือข้อกำหนดของโปรโตคอล:

```text
quantity                = measured count x (target requests / measured requests)
vCPU-seconds            = replica seconds x vCPU per replica
GiB-seconds             = replica seconds x memory GiB per replica
million requests        = requests / 1,000,000
store transactions      = read transactions + write transactions
log GB                  = log bytes / 1,000,000,000
estimate                = sum of (quantity x unit price you supply)
```

หลักสูตรไม่ได้ให้ราคาไว้ เพราะราคาเปลี่ยนแปลงและขึ้นอยู่กับภูมิภาคและ
สกุลเงิน คัดลอก `prices.example.json` ไปยัง `prices.json`แล้วกรอกราคาต่อหน่วย
จากหน้าราคาของ Azure ที่ลิงก์ไว้ จากนั้นเรียกใช้:

```powershell
python client.py --launch --usage-out usage.json
python cost_estimate.py usage.json --prices prices.json --target-requests 1000000
```

การประมาณการใช้ขนาด vCPU และหน่วยความจำที่ตรงกับ `infra/main.bicep`โดย
ไม่หักโควตาฟรีรายเดือนออก เพราะโควตานั้นใช้ร่วมกันกับทุก
แอปในบัญชีสมัครใช้งานของคุณ การปรับขนาดเชิงเส้นจะประเมินทรัพยากรประมวลผลสูงเกินไปสำหรับแอปที่มีโหลดสูง และ
ประเมินต่ำเกินไปเมื่อ `minReplicas` ปล่อยให้เรพลิกาที่ไม่ได้ใช้งานทำงานอยู่ ดังนั้นให้เปรียบเทียบ
กับตัวเลขจริงหากคุณนำไปปรับใช้

## สตรีมที่ทำงานยาวนานกับข้อจำกัดของแพลตฟอร์มโฮสติ้ง

การเรียกใช้เครื่องมือระยะสั้นใช้ได้กับโฮสต์แทบทุกแบบ ส่วน `subscriptions/listen` สตรีม
แตกต่างออกไป: เป็นคำขอเดียวที่การตอบกลับยังเปิดค้างอยู่

| คำถาม | `subscriptions/listen` (โปรโตคอล) | Azure Container Apps | Azure Functions ทริกเกอร์ HTTP |
| --- | --- | --- | --- |
| คำขอหนึ่งรายการใช้เวลานานได้เท่าใด | ไม่มีเวลาสูงสุดตามโปรโตคอล สตรีมจะเปิดค้างจนกว่าไคลเอ็นต์จะยกเลิก เซิร์ฟเวอร์จะจบการทำงาน หรือการส่งผ่านจะปิดลง | ทางเข้า [หมดเวลาคำขอที่ 240 วินาที](https://learn.microsoft.com/azure/container-apps/ingress-overview)ทางเข้าแบบ Premium ซึ่งทำงานบนโปรไฟล์เวิร์กโหลดเฉพาะที่มีค่าใช้จ่าย เพิ่ม [เวลาหมดอายุเมื่อคำขอไม่มีการใช้งานเป็น 4–30 นาที](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration#advanced-ingress-settings) (ค่าเริ่มต้น 4). | ฟังก์ชันที่เรียกผ่าน HTTP ต้องตอบกลับภายใน [230 วินาที](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout) ในทุกแผน หลังจากนั้นผู้เรียกใช้จะได้รับ `502` ขณะที่ฟังก์ชันยังทำงานต่อไป |
| ขีดจำกัดเวลาการทำงานแยกต่างหาก | ไม่มี | ไม่มีต่อคำขอ นอกเหนือจากขีดจำกัดทางเข้า เรพลิกาจะทำงานต่อจนกว่าจะลดขนาดระบบ | เวลาหมดของฟังก์ชัน: Consumption ค่าเริ่มต้น 5 นาที สูงสุด 10 นาที ส่วน Flex Consumption, Premium และ Dedicated ค่าเริ่มต้น 30 นาที |
| จะเกิดอะไรขึ้นเมื่อสตรีมจบลงโดยไม่คาดคิด | การส่งผ่าน [ปิดลงโดยไม่มีผลลัพธ์การจบการทำงาน](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#cancellation)ไคลเอ็นต์อาจเชื่อมต่อใหม่ ต้องส่ง `subscriptions/listen` อีกครั้ง และควรดึงสถานะปัจจุบัน เพราะการแจ้งเตือนที่พลาดไปจะไม่มีการเล่นซ้ำ | กฎของโปรโตคอลเหมือนกัน การลดขนาดหรือรีวิชันใหม่ก็อาจทำให้สตรีมที่เปิดค้างจบลงได้ | กฎของโปรโตคอลเหมือนกัน แต่พบกรณีนี้บ่อยกว่ามาก |
| เหมาะกับแล็บนี้ | ไม่ได้ใช้ เครื่องมือของแล็บนี้เป็นการเรียกใช้ระยะสั้น | เหมาะกับการเรียกใช้ระยะสั้น สตรีมยาวต้องใช้ไคลเอ็นต์ที่เชื่อมต่อใหม่และดึงข้อมูลอีกครั้ง | เหมาะกับการเรียกใช้ระยะสั้น สตรีมรับฟังที่ทำงานยาวนานไม่เหมาะกับขีดจำกัด HTTP |

ข้อจำกัดของแพลตฟอร์มโฮสติ้งเป็นข้อเท็จจริงของแพลตฟอร์ม ส่วนการยอมรับการเชื่อมต่อใหม่ที่เกิดบ่อยเป็น
แนวปฏิบัติทางวิศวกรรม ไม่ใช่ข้อกำหนดของโปรโตคอล ยังไม่มีการตรวจสอบว่า
ขีดจำกัด 240 วินาทีของ Container Apps จะตัดสตรีมที่ส่งเหตุการณ์อย่างต่อเนื่องหรือไม่
ที่นี่ ทดสอบกับการปรับใช้ของคุณเองก่อนพึ่งพาพฤติกรรมนี้

## ทางเลือก: ปรับใช้กับ Azure Container Apps ในงบจำกัด

> [!IMPORTANT]
> **การปรับใช้ที่ยังไม่ได้ตรวจสอบยืนยัน.** ผู้เขียนหลักสูตรคอมไพล์และตรวจสอบไวยากรณ์
> `infra/main.bicep` ด้วย Bicep CLI 0.49.2 แต่ไม่ได้สร้างอิมเมจหรือ
> นำไปใช้งาน ขั้นตอนเหล่านี้จะสร้างทรัพยากรที่มีค่าใช้จ่าย ได้แก่
> container registry ระดับ Basic, บัญชีที่เก็บข้อมูล, Log Analytics workspace และ
> container app งบประมาณจะส่งการแจ้งเตือนแต่ไม่ได้หยุดการใช้จ่าย และข้อมูลค่าใช้จ่าย
> อาจล่าช้า 8–24 ชั่วโมง เมื่อลองเสร็จแล้ว ให้ลบทรัพยากรทั้งหมด

`infra/main.bicep` ช่วยให้การติดตั้งใช้งานมีขนาดเล็ก:

- `minReplicas: 0` ตามค่าเริ่มต้น ดังนั้นแอปจะ [ปรับขนาดเป็นศูนย์](https://learn.microsoft.com/azure/container-apps/scale-app)
  และไม่มีค่าใช้จ่ายจากการใช้งานเมื่อไม่ได้ทำงาน
- `maxReplicas: 2`, ซึ่งเป็นค่าสูงสุดที่เทมเพลตอนุญาต
- การยึดเซสชัน `none`, โหมด revision เดียว และ 0.25 vCPU พร้อม 0.5 GiB ต่อ
  replica
- จำกัดปริมาณข้อมูลที่นำเข้า Log Analytics ต่อวัน และเก็บรักษาข้อมูลไว้ 30 วัน
- งบประมาณรายเดือนพร้อมการแจ้งเตือนเมื่อค่าใช้จ่ายจริงถึง 50% และ 90% และเมื่อค่าใช้จ่าย
  ที่คาดการณ์ไว้ถึง 100%
- ดึงอิมเมจด้วย managed identity และส่ง bearer token แบบสุ่มเป็น
  secret เซิร์ฟเวอร์จะปฏิเสธการเริ่มทำงานนอก loopback หากใช้
  token ตัวอย่างสาธารณะ

> [!WARNING]
> เทมเพลตจะเมานต์ไฟล์ SQLite จาก Azure Files share วิธีนี้ทำให้
> แบบฝึกหัดนี้มีองค์ประกอบที่ต้องจัดการเพียงอย่างเดียว แต่การใช้ SQLite ผ่านระบบไฟล์เครือข่าย
> จะปลอดภัยเฉพาะเมื่อมีการทำงานพร้อมกันในระดับต่ำ ตามคำแนะนำของ
> [SQLite เอง](https://www.sqlite.org/useovernet.html)สำหรับ
> การใช้งานจริง ให้นำ store contract เดิมไปใช้กับฐานข้อมูลที่มีการจัดการ

ติดตั้งใช้งานด้วย PowerShell 7 และ Azure CLI `az acr build` สร้างอิมเมจใน
Azure คุณจึงไม่จำเป็นต้องใช้ Docker:

```powershell
cd 11-MCPServerHandsOnLabs/10-Deployment/two-replicas/infra
az login
./deploy.ps1 -ResourceGroup rg-two-replicas -Location <region> -BudgetAmount <amount> -BudgetEmail <you@example.com>
```

สคริปต์จะแสดง MCP URL และกำหนดค่า `TWO_REPLICAS_TOKEN` และ
`TWO_REPLICAS_BOB_TOKEN` ในเซสชัน PowerShell ของคุณโดยไม่แสดงค่าเหล่านั้น

หากต้องการวัดผลเมื่อมี replica ที่ทำงานอยู่สองตัว ให้เพิ่มค่าขั้นต่ำเฉพาะระหว่างการวัดผล:

```powershell
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 2
cd ../solution/python
python client.py --url <mcp-url>
az containerapp update --name two-replicas --resource-group rg-two-replicas --min-replicas 0
```

หากต้องการวัดเวลาเริ่มทำงานแบบ cold start ให้รอจนแอปปรับขนาดเป็นศูนย์ การลดขนาด
จะเกิดขึ้นหลังช่วง cooldown ดังนั้นให้ตรวจสอบด้วย
`az containerapp replica list --name two-replicas --resource-group rg-two-replicas`.
จากนั้นเรียกใช้ไคลเอนต์อีกครั้ง คำขอแรกจะรวมเวลาเริ่มต้น replica ด้วย

ชื่อ replica มาจาก `CONTAINER_APP_REPLICA_NAME` ตัวแปรสภาพแวดล้อม
การดำเนินการกับ store และการเชื่อมโยง trace มาจาก
[บันทึกคอนโซลใน Log Analytics](https://learn.microsoft.com/azure/container-apps/log-monitoring):

```kusto
ContainerAppConsoleLogs_CL
| where ContainerAppName_s == "two-replicas"
| extend e = parse_json(Log_s)
| where tostring(e.event) == "tool_call"
| summarize calls = count(), read_tx = sum(toint(e.store_read_tx)),
    write_tx = sum(toint(e.store_write_tx)) by replica = tostring(e.replica)
```

```kusto
ContainerAppConsoleLogs_CL
| extend e = parse_json(Log_s)
| where tostring(e.trace_id) == "<trace-id>"
| project TimeGenerated, replica = tostring(e.replica), jsonrpc_id = tostring(e.jsonrpc_id),
    parent_span_id = tostring(e.parent_span_id), outcome = tostring(e.outcome)
```

วัดค่าใช้จ่ายจริงในพอร์ทัล Azure: เปิด **Cost Management** > **Cost
analysis**, ตั้ง scope เป็น resource group ของคุณ จัดกลุ่มตาม **Meter**, และใช้
ความละเอียดรายวัน เปรียบเทียบกับผลลัพธ์จาก `cost_estimate.py` แล้วปรับ
สมมติฐานของคุณ รอหนึ่งวันเพื่อให้ข้อมูลมาถึง

ลบทรัพยากรทั้งหมด:

```powershell
./deploy.ps1 -ResourceGroup rg-two-replicas -Teardown
az group exists --name rg-two-replicas
```

คำสั่งที่สองจะแสดง `false` เมื่อการลบเสร็จสิ้น

## ตรวจสอบ

เรียกใช้การทดสอบจาก `solution/python`:

```powershell
python -m pytest -q test_two_replicas.py
```

ผลลัพธ์ที่คาดไว้: `7 passed`. การทดสอบแต่ละรายการจะเริ่ม replica ของตัวเองสองตัว ดังนั้น
ชุดทดสอบจะใช้เวลาหนึ่งหรือสองนาที เพิ่ม `-s` เพื่อดูตารางเวลาแฝง

| เกณฑ์ | การทดสอบ |
| --- | --- |
| คำเรียกจะสลับกันระหว่างสองโพรเซส และ handle จาก replica หนึ่งจะใช้ได้กับอีก replica โดยไม่ต้องมี session header | `test_calls_alternate_and_handle_works_on_both_replicas` |
| principal อื่นจะถูกปฏิเสธจากทั้งสอง replica และคำขอที่ไม่มี token จะได้รับการปฏิเสธ `401` | `test_other_principal_is_denied_on_either_replica` |
| ปิด replica ที่สร้าง handle แล้วทำงานต่อบนอีกตัว จากนั้นเริ่ม replica นั้นใหม่และอ่านสถานะเดียวกันจากทั้งสองตัว โดย bob ยังคงถูกปฏิเสธ | `test_recycling_a_replica_preserves_authorized_state` |
| เมื่อเกิดข้อขัดข้องหลัง commit ระบบจะลองใหม่ด้วย JSON-RPC `id` รายการใหม่และ operation key เดิม โดยไม่มีรายการซ้ำ หากนำ key เดิมมาใช้กับอาร์กิวเมนต์อื่น ระบบจะปฏิเสธ | `test_retry_after_crash_uses_new_jsonrpc_id_and_no_duplicate` |
| trace ID เดียวเชื่อมโยง balancer กับ replica ทั้งสอง ส่วนคำขอที่มีรูปแบบผิด `traceparent` จะเริ่ม trace ใหม่ | `test_traceparent_correlates_spans_across_replicas` |
| มีการวัดเวลาแฝงแบบ cold และ warm จำนวนคำขอต่อ replica และการดำเนินการกับ store โดยนับสามวิธีและนำไปคำนวณค่าประมาณที่ระบุป้ายกำกับไว้ | `test_measures_cold_warm_latency_call_counts_and_store_ops` |
| replica ที่ผูกกับที่อยู่นอก loopback จะปฏิเสธ token ตัวอย่างสาธารณะ | `PublicModeTest.test_public_mode_refuses_fixture_credentials` |

ทดสอบความเข้าใจ:

- เหตุใด balancer จึงสามารถ failover เมื่อเกิดข้อผิดพลาดในการเชื่อมต่อ แต่ทำไม่ได้หลังจากที่
  ส่งคำขอไปแล้ว?
- จะเกิดอะไรขึ้นหากการลองใหม่ใช้ operation key เดิม แต่เปลี่ยน
  รายการ?
- ตัวเลขใดในตารางที่จะเปลี่ยนเมื่อใช้ Azure และตัวเลขใดจะ
  ยังเหมือนเดิม?

## ที่มาของแหล่งข้อมูล

ข้อกำหนด (2026-07-28):

- [การทำงานแบบไร้สถานะ](https://modelcontextprotocol.io/specification/2026-07-28/basic#statelessness)
  และ [`_meta` บริบทของ trace](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta)
- [การส่งข้อมูลแบบ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [การสมัครรับข้อมูลและการยกเลิก](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)

Python SDK `mcp==2.3.0`
([รุ่น](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)):

- `MCPServer(...)`, `tool()`, และ `streamable_http_app()` พร้อมกับ
  `stateless_http=True` และ `json_response=True`:
  `src/mcp/server/mcpserver/server.py`.
- `Context.request_context.meta` ส่งต่อข้อมูลของไคลเอนต์ `_meta`ซึ่งรวมถึง
  `traceparent`: `src/mcp/server/mcpserver/context.py` และ
  `src/mcp/server/context.py`.
- JSON-RPC ใหม่ `id` สำหรับแต่ละคำขอ: `src/mcp/shared/jsonrpc_dispatcher.py`.
- ข้อผิดพลาด `502` จาก balancer จะแสดงเป็น `MCPError` พร้อมรหัส `-32603`:
  `src/mcp/client/streamable_http.py`.

ข้อมูลเกี่ยวกับ Azure จาก Microsoft Learn:

- [ภาพรวม Ingress](https://learn.microsoft.com/azure/container-apps/ingress-overview),
  [การยึดเซสชัน](https://learn.microsoft.com/azure/container-apps/sticky-sessions),
  และ [การตั้งค่า ingress ของสภาพแวดล้อม](https://learn.microsoft.com/azure/container-apps/ingress-environment-configuration)
- [กฎการปรับขนาดและขีดจำกัด replica](https://learn.microsoft.com/azure/container-apps/scale-app),
  [โพรบตรวจสุขภาพ](https://learn.microsoft.com/azure/container-apps/health-probes),
  และ [การเมานต์ที่เก็บข้อมูล Azure Files](https://learn.microsoft.com/azure/container-apps/storage-mounts)
- [การเรียกเก็บเงินและโควตาฟรี](https://learn.microsoft.com/azure/container-apps/billing)
  และ [ตัวแปรสภาพแวดล้อมที่มีมาให้](https://learn.microsoft.com/azure/container-apps/environment-variables)
- [ระยะหมดเวลาของ Azure Functions](https://learn.microsoft.com/azure/azure-functions/functions-scale#timeout)
  และ [ขีดจำกัดของ HTTP trigger](https://learn.microsoft.com/azure/azure-functions/functions-bindings-http-webhook-trigger)
- [สร้างงบประมาณ](https://learn.microsoft.com/azure/cost-management-billing/costs/tutorial-acm-create-budgets)
  และ [ขีดจำกัดรายวันของ Log Analytics](https://learn.microsoft.com/azure/azure-monitor/logs/daily-cap)
- ราคา: [Container Apps](https://azure.microsoft.com/pricing/details/container-apps/),
  [Azure Files](https://azure.microsoft.com/pricing/details/storage/files/), และ
  [Azure Monitor](https://azure.microsoft.com/pricing/details/monitor/)

ผู้เขียนหลักสูตรได้คอมไพล์และตรวจสอบรูปแบบโค้ดด้วย `infra/main.bicep` (Bicep CLI 0.49.2,
โดยไม่มีคำเตือน) และแยกวิเคราะห์ `infra/deploy.ps1` ได้โดยไม่มีข้อผิดพลาด สิ่งที่ยังไม่ได้ตรวจสอบ ได้แก่
การติดตั้งใช้งานเทมเพลต การสร้างอิมเมจ การเรียกใช้สคริปต์ติดตั้งใช้งาน
การล็อก SQLite บน Azure Files การลบงบประมาณ คิวรี KQL ค่าใช้จ่ายจริง
และการจัดการสตรีมที่ยาวโดย Container Apps หรือ Functions `subscriptions/listen`
สตรีม

## ขั้นต่อไป

กลับไปที่ [แล็บ 10 กลยุทธ์การติดตั้งใช้งาน](../README.md), หรืออ่าน
[การปรับขนาดแอปพลิเคชัน MCP แบบไร้สถานะ](../../../05-AdvancedTopics/mcp-scaling/README.md)
เพื่อดูรูปแบบสำหรับใช้งานจริง

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
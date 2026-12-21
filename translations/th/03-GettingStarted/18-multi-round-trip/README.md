# อินพุตผู้ใช้แบบไป-กลับหลายรอบ

บทเรียนนี้มุ่งเน้น [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ขอให้ผู้ใช้เลือกรูปแบบบันทึกโดยไม่เก็บคำขอเครื่องมือเดิมไว้
เปิดอยู่ เซิร์ฟเวอร์ส่งคืน `input_required`; ไคลเอ็นต์ขอคำตัดสินแล้ว
ลองใหม่ด้วย ID คำขอใหม่ เครื่องมือทำได้เพียงแสดงตัวอย่างข้อความ: ไม่เรียกใช้
โมเดล บันทึกไฟล์ หรือดำเนินการใด ๆ ในโลกจริง

## วัตถุประสงค์การเรียนรู้

- ประกาศความสามารถในการขอข้อมูลจากฟอร์มในความสามารถของไคลเอ็นต์สำหรับแต่ละคำขอ
- รู้จัก `input_required`, `inputRequests`และ `requestState`.
- ส่งสถานะกลับโดยไม่เปลี่ยนแปลงด้วย `inputResponses` และ ID JSON-RPC ใหม่
- จัดการการยอมรับ การปฏิเสธ การยกเลิก คำตอบที่ผิดรูปแบบ และสถานะหมดอายุ
- ผูกการดำเนินการต่อเข้ากับผู้เรียกและอาร์กิวเมนต์ โดยไม่กล่าวอ้างว่าเป็นการป้องกันการ
  เล่นซ้ำหรือถือว่าอินพุตของผู้ใช้เป็นการอนุญาต
- ปฏิเสธ `resultType` ที่ไคลเอ็นต์ของคุณไม่รู้จัก แทนที่จะถือว่า
  เสร็จสมบูรณ์
- เก็บข้อมูลลับด้วยการขอข้อมูลแบบ URL: แสดงปลายทางที่แน่นอน ขอความยินยอม
  ห้ามดึงข้อมูลล่วงหน้า และลองคำขอเดิมอีกครั้งเพื่อทราบผลลัพธ์

## ข้อกำหนดเบื้องต้น

ทำ [บทเรียนเกี่ยวกับไคลเอ็นต์](../02-client/README.md) และ
[คำขอแบบไร้สถานะ](../17-stateless-core/README.md)ให้เสร็จสมบูรณ์ เลือกการติดตั้งใช้งานแบบหนึ่ง:

| ภาษา | รันไทม์ | SDK ที่ตรึงเวอร์ชันไว้ | คำแนะนำ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [โซลูชัน Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | แพ็กเกจแบบโมดูล 2.4.0; อะแดปเตอร์ Node 2.1.2 | [โซลูชัน TypeScript](solution/typescript/README.md) |
| C# | SDK .NET 10.0.404, `net10.0` | `ModelContextProtocol` และการผสานรวม ASP.NET Core 2.4.1 | [โซลูชัน# C](solution/dotnet/README.md) |

ไม่จำเป็นต้องใช้ทรัพยากรคลาวด์หรือข้อมูลรับรองของโมเดล ค่าที่ระบุเป็น
เวอร์ชันเป้าหมายของที่เก็บ ไม่ใช่เวอร์ชันแรกสุดที่รองรับ โปรดดู
[ตารางเวอร์ชันขั้นต่ำที่รองรับ](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java มีเฉพาะไคลเอ็นต์โหมด URL โปรดดู
[แบบฝึกหัดความเท่าเทียม (Java)](#parity-exercise-java)ไม่ได้ติดตั้งใช้งาน Rust ที่นี่ การ
ไม่มี Rust ไม่ได้แสดงว่า SDK มีข้อจำกัดด้านฟีเจอร์

## เรียกใช้และสังเกตการแลกเปลี่ยนข้อมูล

ทำตาม README ของภาษาที่เลือก โดยค่าเริ่มต้นไคลเอ็นต์จะเริ่มเซิร์ฟเวอร์ STDIO จริง
สำหรับ HTTP ให้เริ่มเซิร์ฟเวอร์ด้วย `--http`แล้วส่ง
`--url http://127.0.0.1:8018/mcp` ให้ไคลเอ็นต์

| ขั้นตอน | พฤติกรรมจริง |
| --- | --- |
| ก่อนรับอินพุต | ไคลเอ็นต์เรียก `preview_note` ด้วย `topic: "MCP"` และข้อมูลเมตาความสามารถในการขอข้อมูลจากฟอร์ม |
| ต้องการอินพุต | เซิร์ฟเวอร์ดำเนินการคำขอนั้นให้เสร็จโดยส่งคืน `resultType: "input_required"`, ซึ่งเป็น `style` คำขออินพุตที่มีเมธอดเป็น `elicitation/create`และสถานะการดำเนินการต่อที่ได้รับการปกป้อง |
| การตัดสินใจของผู้ใช้ | ไคลเอ็นต์ถามผู้ใช้เพื่อขอ `brief`, `detailed`, `decline`หรือ `cancel`. อินพุตที่ไม่รู้จักไม่ถือเป็นการอนุมัติ ไม่มีการส่งคำขอจากเซิร์ฟเวอร์ไปยังไคลเอ็นต์ |
| ลองใหม่ | ไคลเอ็นต์เรียกเครื่องมือเดิมด้วยอาร์กิวเมนต์เดิม ใช้ ID JSON-RPC ใหม่ และส่ง `requestState`ที่ตรงกันทุกประการ พร้อมกับ `inputResponses.style`. ส่งข้อมูลเมตาที่จำเป็นทั้งหมดอีกครั้ง |
| เสร็จสมบูรณ์ | เซิร์ฟเวอร์ตรวจสอบสถานะและคำตอบ แล้วส่งคืน `resultType: "complete"`. การยอมรับ `brief` จะให้ผลเป็น `brief note about MCP`ส่วนการปฏิเสธ/และการยกเลิกจะให้ผลเป็นข้อผิดพลาดโดยไม่มีบันทึก |

ตัวอย่าง Python และ TypeScript แสดงการเรียกทั้งสองครั้งอย่างชัดเจน ส่วน C# ใช้ตัวจัดการการขอข้อมูลของ SDK และการลองใหม่โดยอัตโนมัติ การทดสอบบนสายข้อมูลตรวจสอบ ID ใหม่
สถานะที่ไม่เปลี่ยนแปลง อาร์กิวเมนต์ และคำตอบอินพุต แทนการอนุมานเอาเอง
โดยไม่มีการตรวจสอบ

การขออินพุตโดยไม่มีความสามารถดังกล่าวจะส่งคืน `-32021`. Python และ C#
ตรวจสอบความสามารถนี้อย่างชัดเจนในการเรียกเครื่องมือทุกครั้ง ตัวช่วยขอข้อมูลของ TypeScript ตรวจสอบ
เมื่อส่งคืนคำขออินพุต รวมถึงการถามซ้ำเมื่อไม่มีคำตอบ
แต่ไม่บังคับให้มีการขอข้อมูลเพื่อส่งคืนตัวอย่างที่เสร็จสมบูรณ์แล้ว ไคลเอ็นต์ SDK ทั้งสาม
ยังคงประกาศความสามารถในการขอข้อมูลจากฟอร์มเมื่อส่งคำขอลองใหม่

### ตรวจสอบ `resultType` ก่อนดำเนินการ

ข้อกำหนด [พื้นฐานของโปรโตคอล](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
กำหนดกฎไว้สามข้อสำหรับผลลัพธ์:

- ผลลัพธ์ **MUST** มี `resultType`. เซิร์ฟเวอร์ที่ใช้ revision 2026-07-28
  และละเว้นฟิลด์นี้ ถือว่าส่งผลลัพธ์ที่ไม่ถูกต้อง
- ค่า `resultType` ที่ไคลเอ็นต์ไม่รู้จัก **MUST** ถือว่า
  ไม่ถูกต้อง ชุดค่าที่รองรับประกอบด้วยค่าหลัก `complete` และ
  `input_required`, รวมถึงค่าจากส่วนขยายที่ประกาศผ่าน
  ความสามารถ ซึ่งไคลเอ็นต์นี้ไม่ได้ประกาศไว้
- ไคลเอ็นต์ **MUST** ถือว่าการไม่มี `resultType` เป็น `complete` ได้เฉพาะเพื่อ
  ความเข้ากันได้แบบย้อนหลังกับเซิร์ฟเวอร์ที่ใช้ revision ของโปรโตคอลก่อนหน้า ซึ่ง
  ไม่ได้ส่งฟิลด์นี้มา

Python SDK ปฏิเสธผลลัพธ์เครื่องมือที่ไม่มี `resultType` บนการเชื่อมต่อ
แต่ยอมรับสตริงที่ไม่รู้จัก เช่น `"mystery"`. ไคลเอ็นต์ Python
ปิดช่องโหว่นี้ด้วยการตรวจสอบ `known()` อย่างง่าย ซึ่งจะแจ้งข้อผิดพลาด
แทนการพิมพ์ผลลัพธ์ `test_result_type.py` ทดสอบทั้งสองกรณีกับ
เซิร์ฟเวอร์จริง

## ปกป้องสถานะการดำเนินการต่อ

> [!WARNING]
> โหมด HTTP ใช้ตัวตนตัวอย่างสาธารณะ `Bearer local-alice` และ
> `Bearer local-bob`. ไม่ใช่การยืนยันตัวตนสำหรับระบบใช้งานจริง: ผู้ใช้อื่นในเครื่องเดียวกัน
> สามารถปลอมตัวเป็นตัวตนใดตัวตนหนึ่งได้ ตัวรับฟังผูกกับ loopback จำกัด Host
> และปฏิเสธส่วนหัว Origin จากเบราว์เซอร์ ห้ามเปิดให้เข้าถึงหรือทำ tunnel

เซิร์ฟเวอร์กำหนดตัวตนที่ขอบเขตภายในเครื่องนี้ ไม่รับจาก `clientInfo`
หรืออาร์กิวเมนต์ของเครื่องมือ ส่วน STDIO ใช้ขอบเขตของโปรเซส และ `local-process`.
การติดตั้งใช้งานจริงต้องใช้ข้อมูลรับรองที่ตรวจสอบอย่างเป็นอิสระและการอนุญาตแยกตามการเรียก
การเรียก

| การติดตั้งใช้งาน | การปกป้องสถานะ |
| --- | --- |
| Python | `RequestStateSecurity` ใช้คีย์สุ่มเฉพาะโปรเซส อายุหมดอายุ การผูกคำขอของ SDK และ callback สำหรับผูกผู้เรียก |
| TypeScript | `createRequestStateCodec` ใช้คีย์สุ่มและกำหนดอายุ; ลายเซ็นผูกเมธอด/ผูกผู้เรียก พร้อมตรวจสอบค่าหัวข้อของเครื่องมือที่ได้รับการปกป้องเมื่อลองใหม่ โทเค็นมีลายเซ็น/แต่ไม่ได้เข้ารหัส **ไม่ได้เข้ารหัส**. |
| C# | ใช้การปกป้องข้อมูลแบบชั่วคราวและจำกัดเวลาของ ASP.NET Core; ตรวจสอบผู้เรียก เมธอด เครื่องมือ และหัวข้อที่ได้รับการปกป้องเมื่อลองใหม่ ไม่มีการเขียนคีย์ลงในโปรไฟล์ของผู้ใช้ |

สถานะหมดอายุหลังผ่านไปสิบนาที การทดสอบกำหนด `SAMPLE_STATE_TTL_SECONDS=1` เป็น
เพื่อทดสอบการหมดอายุโดยไม่ต้องรอนาน คีย์ของการติดตั้งใช้งานทั้งหมดจะหายไปเมื่อ
เริ่มระบบใหม่ การติดตั้งใช้งานหลายอินสแตนซ์จริงต้องใช้คีย์ที่แชร์กันอย่างปลอดภัยและ
ขอบเขตตัวตนที่สอดคล้องกัน

เก็บโทเค็นให้ไม่เปิดเผยความหมายต่อไคลเอ็นต์ และอย่าใส่ข้อมูลลับไว้ในนั้น ความถูกต้องครบถ้วนและ
การหมดอายุไม่ได้ทำให้โทเค็นใช้ได้เพียงครั้งเดียว การทดสอบจงใจเล่นซ้ำการดำเนินการต่อที่ถูกต้อง
และได้รับตัวอย่างที่ไม่เป็นอันตรายแบบเดิม เครื่องมือที่เปลี่ยนแปลงข้อมูลจะ
ต้องใช้ idempotency ที่ผูกกับผู้เรียกและเก็บไว้ถาวร หรือการใช้ nonce แบบธุรกรรม
การตรวจสอบอินพุตและความยินยอมของผู้ใช้ไม่ได้ใช้แทนการอนุญาต

## ตรวจสอบพฤติกรรม

แต่ละภาษารันการทดสอบเดียวกันห้ารายการกับเซิร์ฟเวอร์ SDK จริง โดยครอบคลุม
ทั้งสองทรานสปอร์ต ไคลเอ็นต์ SDK จริง ความสามารถที่ประกาศไว้ การยอมรับ/การปฏิเสธ/
การยกเลิก รูปแบบที่ไม่ถูกต้อง คำตอบที่ขาดหาย การดัดแปลง และการเปลี่ยนแปลงของผู้เรียก/และหัวข้อ
การหมดอายุ และการเล่นซ้ำอย่างปลอดภัย ตัวบันทึก HTTP แบบส่งต่อจะตรวจสอบ ID ใหม่ของคำขอลองใหม่จาก
ไคลเอ็นต์ SDK และการส่งสถานะกลับที่ตรงกันทุกประการ การทดสอบส่งคำตอบที่กำหนดแน่นอน
ให้เฉพาะไคลเอ็นต์ที่เริ่มโดยการทดสอบเท่านั้น ไคลเอ็นต์ปกติจะรอการเลือกของผู้ใช้

ใช้ Inspector 2.18.0 ในโหมดสมัยใหม่เพื่อค้นหาเซิร์ฟเวอร์แต่ละตัวและแสดงรายการ `preview_note`.
การตรวจสอบที่บันทึกไว้ด้วย Inspector 2.17.0 ครอบคลุม **การค้นหาเครื่องมือ**, ไม่ใช่การทำ MRTR แบบโต้ตอบให้เสร็จสมบูรณ์
ใช้ไคลเอ็นต์ SDK หรือการทดสอบเพื่อแลกเปลี่ยนอินพุตให้ครบถ้วน

การทดสอบ HTTP จะเริ่มหลังจากเซิร์ฟเวอร์ตอบ `server/discover`
คำขอจริงแล้ว ตัวช่วยที่ใช้ร่วมกันจะ `readiness.py` ลองใหม่โดยเพิ่มช่วงรอสูงสุด 20
วินาที จากนั้นจึงล้มเหลวพร้อมข้อผิดพลาดล่าสุด เพื่อไม่ให้เครื่องที่ช้าทำให้เกิด
ความล้มเหลวลวง เซิร์ฟเวอร์จะเริ่มรับฟังก่อนพิมพ์ URL ด้วย

## ขอข้อมูลผ่านเบราว์เซอร์โดยไม่เปิดเผยข้อมูลรับรอง

การขอข้อมูลจากฟอร์มก็เหมือนการตอบคำถามของพนักงานต้อนรับด้วยการพูดออกมา พนักงานต้อนรับ
ได้ยินคำตอบของคุณแล้วส่งต่อให้ ส่วนโหมด URL ก็เหมือนพนักงานต้อนรับชี้
ให้คุณไปยังห้องส่วนตัวของธนาคาร คุณพิมพ์ PIN ใน
ห้องนั้น และพนักงานต้อนรับจะไม่ได้ยิน เมื่อคุณกลับมา
พนักงานต้อนรับจะถามธนาคารอีกครั้ง แล้วธนาคารจะบอกว่าคุณดำเนินการเสร็จหรือยัง

ในห้องทดลองนี้ พนักงานต้อนรับคือไคลเอ็นต์ MCP ส่วนห้องส่วนตัวคือหน้าขนาดเล็กที่
เซิร์ฟเวอร์โฮสต์ไว้ที่ `127.0.0.1`และการถามอีกครั้งคือการลองเรียกเครื่องมือเดิม
อีกครั้ง เครื่องมือ `demo_forecast` ต้องใช้คีย์ API สมมติก่อนจึงจะส่งคืน
พยากรณ์อากาศสมมติ คีย์จะไม่ไปถึงไคลเอ็นต์ บันทึกของไคลเอ็นต์ หรือโมเดล
ส่วนนี้ติดตั้งใช้งานด้วย Python เท่านั้น

### เลือกรูปแบบฟอร์มหรือ URL

| | โหมดฟอร์ม (`preview_note`) | โหมด URL (`demo_forecast`) |
| --- | --- | --- |
| เซิร์ฟเวอร์ส่ง | `mode: "form"`, `message`และ `requestedSchema` | `mode: "url"`, `message`และ `url`; ไม่มีฟิลด์ |
| ผู้ใช้ตอบ | ใน UI ของไคลเอ็นต์เอง | บนหน้าเว็บของเซิร์ฟเวอร์ในเบราว์เซอร์ |
| ไคลเอ็นต์ส่งคืน | `accept` พร้อม `content`, `decline`, หรือ `cancel` | `accept` (เฉพาะความยินยอม), `decline`, หรือ `cancel`; ไม่มีเนื้อหา |
| ใครเห็นคำตอบ | ไคลเอ็นต์ แล้วจึงส่งให้เซิร์ฟเวอร์ | เฉพาะเซิร์ฟเวอร์ |
| ใช้สำหรับ | ตัวเลือกที่ไม่ละเอียดอ่อน เช่น รูปแบบบันทึก | รหัสผ่าน คีย์ API โทเค็นการเข้าถึง ข้อมูลการชำระเงิน |
| การเลือกเข้าร่วมของไคลเอ็นต์ | `elicitation.form` (ออบเจ็กต์ว่างเปล่า `elicitation` ก็หมายถึงโหมดฟอร์มเช่นกัน) | `elicitation.url` |

> [!IMPORTANT]
> เซิร์ฟเวอร์ **MUST NOT** ใช้โหมดฟอร์มเพื่อขอรหัสผ่าน คีย์ API ข้อมูล
> โทเค็นการเข้าถึง หรือข้อมูลการชำระเงิน และ **MUST** ใช้โหมด URL สำหรับข้อมูลเหล่านั้น
> ([การขอข้อมูล: รูปแบบการโต้ตอบกับผู้ใช้](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> ห้ามเพิ่มฟิลด์รหัสผ่านลงในฟอร์ม แม้แต่ในการสาธิต

### ทำตามลำดับการแลกเปลี่ยน

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **เลือกเข้าร่วม.** ไคลเอ็นต์ประกาศ
   `{"elicitation": {"form": {}, "url": {}}}` ในคำขอแต่ละครั้งใน
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. เซิร์ฟเวอร์ **MUST NOT**
   ส่งโหมดที่ไคลเอ็นต์ไม่รองรับ
   ([ความสามารถ](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   หากไม่มี `url`เซิร์ฟเวอร์จะส่งข้อผิดพลาด `-32021` พร้อม
   `data.requiredCapabilities` และไม่สร้างลิงก์ ไม่มีการเปลี่ยนไปใช้ฟอร์มแทน
   เพราะข้อมูลลับไม่สามารถใช้โหมดฟอร์มได้ Python SDK จะประกาศทั้งสองโหมด
   เมื่อใดก็ตามที่คุณส่ง `elicitation_callback`ใด ๆ ดังนั้น `url_client.py` จึงยกเลิก
   คำขอแบบฟอร์มที่ไม่ได้แสดงผล
2. **เชื่อมโยงโดยไม่เปิดเผยข้อมูล.** ลิงก์ลงท้ายด้วย ID แบบสุ่ม 32 อักขระ โดยไม่มี
   ชื่อผู้ใช้ เมือง หรือคีย์ เซิร์ฟเวอร์เก็บเจ้าของและวันหมดอายุไว้ในหน่วยความจำของตนเอง
   และใส่ ID เดียวกันไว้ใน `requestState`, ซึ่ง `MCPServer` ผนึกข้อมูลไว้เพื่อให้
   ไคลเอ็นต์อ่านหรือเปลี่ยนแปลงไม่ได้
3. **ขอความยินยอม.** ไคลเอ็นต์แสดงว่าเซิร์ฟเวอร์ใดเป็นผู้ขอ เหตุผล
   URL แบบเต็ม และโฮสต์ที่เน้นให้เห็น พร้อมคำเตือนสำหรับ Punycode ข้อความ
   ก่อน `@`มีเพียง `open` เท่านั้นที่เปิดเบราว์เซอร์ คำตอบอื่นทั้งหมดจะเป็นการยกเลิก ไคลเอ็นต์จะไม่ดึง URL หรือข้อมูลเมตาของ URL
   ล่วงหน้า
4. **ดำเนินการให้เสร็จนอกช่องทาง.** หน้ายอมรับคีย์จากบุคคลเดียวกันเท่านั้น
   กับผู้ที่เริ่มคำขอ จากต้นทางของหน้านั้นเอง และเพียงครั้งเดียว
5. **ลองใหม่เพื่อรับทราบผล.** `accept` หมายถึง “ฉันยินยอมแล้ว” ไม่ใช่ “ฉันดำเนินการเสร็จแล้ว”
   ไคลเอ็นต์ลอง `tools/call` เดิมอีกครั้งด้วย ID JSON-RPC ใหม่ และ
   อาร์กิวเมนต์เดิม พร้อม `requestState`ที่ตรงกันทุกประการ และ `inputResponses.connect`.
   เซิร์ฟเวอร์ตรวจสอบที่เก็บข้อมูลของตนเอง หากหน้ายังดำเนินการไม่เสร็จ
   เซิร์ฟเวอร์จะส่ง `input_required` อีกครั้งพร้อมลิงก์เดิม และไคลเอ็นต์จะไม่
   ขอความยินยอมอีกครั้ง
   ([คำขอโหมด URL](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

Revision 2026-07-28 นำ `notifications/elicitation/complete` และฟิลด์
`elicitationId` ออก ไคลเอ็นต์ทราบผลลัพธ์ได้โดยลองคำขอเดิม
อีกครั้ง ส่วนเซิร์ฟเวอร์ที่ต้องเชื่อมโยงคำขอลองใหม่จะใส่ตัวระบุของตนเองไว้ใน
`requestState` ([รายการ 11 ในบันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
อย่ารอการแจ้งเตือนเมื่อดำเนินการเสร็จ

### เรียกใช้แล็บโหมด URL

ใน `solution/python`, โดยใช้สภาพแวดล้อมจาก
[โซลูชัน Python](solution/python/README.md) ที่เปิดใช้งานอยู่:

```powershell
python -W error url_client.py
```

พิมพ์ `open`. เบราว์เซอร์เริ่มต้นของคุณจะเปิดหน้าเว็บ ลงชื่อเข้าใช้ในชื่อ `local-process`,
ป้อนคีย์สมมติ เช่น `demo-key-12345` (ตัวอักษร ตัวเลข ขีดกลาง หรือความยาว 8–64 ตัว
ขีดล่าง)แล้วเลือก **เชื่อมต่อ**. กลับไปที่เทอร์มินัลแล้วกด Enter
พอร์ตและ ID ลิงก์จะต่างกันในแต่ละครั้งที่เรียกใช้:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

หากกด Enter ก่อนดำเนินการเสร็จ คุณจะเห็น
`input_required` บรรทัดที่สองและ `The server says the browser step isn't finished yet.`
เรียกใช้อีกครั้งแล้วพิมพ์ `decline` เพื่อดูผลลัพธ์ที่ไม่สำเร็จอย่างชัดเจน:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

ใช้ `--no-browser` เพื่อแสดง URL แทนการเปิดเบราว์เซอร์ สำหรับ HTTP ให้
เรียกใช้ `python -W error url_server.py --http` ในเทอร์มินัลหนึ่ง แล้ว
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` ในอีกเทอร์มินัลหนึ่ง
ไคลเอ็นต์จะส่ง `Bearer local-alice`ดังนั้นให้ลงชื่อเข้าใช้หน้าเว็บในชื่อ `local-alice`.
การลงชื่อเข้าใช้เพื่อการสอนเหล่านี้เป็นแบบสาธารณะ ส่วนหน้าเว็บจริงจะใช้การลงชื่อเข้าใช้ของตนเอง เช่น
เซสชัน OpenID Connect

### วิธีที่แล็บนี้ปฏิบัติตามกฎด้านความปลอดภัย

กฎทั้งหมดมาจาก
[หน้า elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
เว้นแต่จะระบุไว้เป็นอย่างอื่น

| กฎ | ระดับข้อบังคับ | ในแล็บนี้ |
| --- | --- | --- |
| แสดงว่าเซิร์ฟเวอร์ใดกำลังขอข้อมูล | ไคลเอ็นต์ **MUST** | ข้อความแจ้งระบุชื่อเซิร์ฟเวอร์และทรานสปอร์ตที่ใช้ |
| มีตัวเลือกปฏิเสธและยกเลิกที่ชัดเจน | ไคลเอ็นต์ **MUST** | `decline` และ `cancel` ในข้อความแจ้ง; `cancel` ระหว่างรอ |
| อย่าดึง URL หรือข้อมูลเมตาของ URL ล่วงหน้า | ไคลเอ็นต์ **MUST NOT** | ไคลเอ็นต์ไม่เชื่อมต่อกับหน้าเว็บเลย การทดสอบนับทุกคำขอที่ส่งไปยังหน้าเว็บ |
| อย่าเปิด URL หากไม่ได้รับความยินยอมอย่างชัดเจน | ไคลเอ็นต์ **MUST NOT** | มีเพียง `open` เท่านั้นที่เปิดเบราว์เซอร์ |
| แสดง URL แบบเต็มก่อนขอความยินยอม | ไคลเอ็นต์ **MUST** | `Full URL:` บรรทัด พร้อมแปลงอักขระที่ไม่ใช่ ASCII ให้เป็นรูปแบบ escape |
| เน้นโดเมนและเตือนเกี่ยวกับ Punycode | ไคลเอ็นต์ **SHOULD** | `Destination: >>> host <<<` และคำเตือน |
| เปิด URL เพื่อไม่ให้ไคลเอ็นต์และโมเดลมองเห็นเนื้อหาหรือข้อมูลที่ป้อน | ไคลเอ็นต์ **MUST** | เปิดผ่านเบราว์เซอร์ของระบบ ไคลเอ็นต์ไม่อ่านหน้าเว็บเลย |
| ห้ามมีข้อมูลผู้ใช้ปลายทางหรือการเข้าถึงที่ยืนยันตัวตนไว้ล่วงหน้าใน URL | เซิร์ฟเวอร์ **MUST NOT** | ลิงก์มีเพียง ID แบบสุ่ม หน้าเว็บยังคงต้องลงชื่อเข้าใช้ |
| ผู้ใช้ที่ดำเนินขั้นตอนจนเสร็จต้องเป็นผู้ใช้คนเดียวกับที่เริ่มต้น | เซิร์ฟเวอร์ **MUST** | การลงชื่อเข้าใช้หน้าเว็บต้องตรงกับผู้เรียกที่สร้างลิงก์ |
| ผูก elicitation กับตัวตนของไคลเอ็นต์และผู้ใช้ | เซิร์ฟเวอร์ **MUST** | ลิงก์และ `requestState` ที่ปิดผนึกไว้จะผูกกับผู้เรียก |
| ข้อมูลรับรองจะไม่ส่งผ่านไคลเอ็นต์ และเซิร์ฟเวอร์จะไม่ส่งข้อมูลดังกล่าวให้ไคลเอ็นต์ | **MUST** ([ส่วนกระบวนการ OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | ผลลัพธ์ของเครื่องมือระบุเพียงว่าคีย์ยังคงอยู่บนเซิร์ฟเวอร์ |
| จัดการการปฏิเสธและการยกเลิก | เซิร์ฟเวอร์ **MUST** | เซิร์ฟเวอร์ทิ้งลิงก์และส่งผลลัพธ์ข้อผิดพลาดกลับ |
| ใช้ HTTPS นอกสภาพแวดล้อมการพัฒนา | เซิร์ฟเวอร์ **SHOULD** | HTTP บน loopback ใช้สำหรับแล็บนี้เท่านั้น |

ตัวเลือกเหล่านี้เป็นแนวทางฝึกปฏิบัติ ไม่ใช่กฎของโปรโตคอล: ลิงก์แต่ละรายการใช้ได้ครั้งเดียวและ
หมดอายุพร้อมสถานะคำขอหลังผ่านไปสิบนาที และหน้าเว็บจะตรวจสอบ `Host`
กับ `Origin` และส่ง `no-store` พร้อมนโยบายความปลอดภัยเนื้อหา (Content Security Policy) ที่เข้มงวด
โหมด URL เชื่อมต่อกับบริการของบุคคลที่สาม ไม่ใช่การลงชื่อเข้าใช้เซิร์ฟเวอร์ MCP
เซิร์ฟเวอร์ **MUST NOT** ใช้โหมด URL เพื่ออนุญาตผู้ใช้ให้เข้าถึงเซิร์ฟเวอร์ของตนเอง

### ตรวจสอบโหมด URL

ใน `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

คาดว่าจะพบ `Ran 27 tests` และ `OK`. การทดสอบตอบแทนผู้ใช้ผ่าน callback ที่แทรกเข้ามา
และทำหน้าที่เป็นเบราว์เซอร์ด้วยไคลเอ็นต์ HTTP ในเครื่อง จึงไม่มีเบราว์เซอร์จริง
เปิดขึ้น

| สิ่งที่พิสูจน์ได้ | การทดสอบใน `test_url_mode.py` เว้นแต่จะระบุไว้เป็นอย่างอื่น |
| --- | --- |
| การเลือกเข้าร่วมจากเครื่องในเครื่อง | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| ปลายทางและความยินยอมที่ตรงตามข้อกำหนด | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| ไม่มีการดึงข้อมูลล่วงหน้า | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| การเชื่อมโยงที่ไม่เปิดเผยข้อมูล | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| ความลับไม่ถูกส่งไปยังไคลเอ็นต์ | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| ลองซ้ำเพื่อรับผลลัพธ์ โดยไม่มี `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| ฟอร์มเทียบกับ URL | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| การปฏิเสธให้ผลลัพธ์ที่ไม่สำเร็จอย่างชัดเจน | `test_decline_discards_the_link_and_a_replay_starts_over` |
| ผู้ใช้คนเดียวกันเป็นผู้เริ่มต้นและดำเนินการจนเสร็จ | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| ค่าที่ไม่รู้จัก `resultType` ไม่ถูกต้อง | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### แบบฝึกหัดเพื่อให้การทำงานเทียบเท่ากัน (Java)

ย้ายไคลเอ็นต์โหมด URL ไปใช้ API สมัยใหม่ของ Java SDK
(`io.modelcontextprotocol.modern`). มีตัวอย่างคำตอบอยู่ใน
[ไคลเอ็นต์โหมด URL ของ Java](solution/java/README.md). เป็นเพียงไคลเอ็นต์เท่านั้น โดยสื่อสาร
กับ Python `url_server.py`.

1. ประกาศ `elicitation.url` ในความสามารถของไคลเอ็นต์สำหรับแต่ละคำขอ
2. เมื่อเครื่องมือส่งกลับ `input_required` พร้อมคำขอโหมด URL ให้พิมพ์
   ชื่อเซิร์ฟเวอร์ URL แบบเต็ม และโฮสต์ จากนั้นอ่าน `open`, `decline`, หรือ
   `cancel`.
3. เปิด URL หลังจาก `open`แล้วเท่านั้น โดย `java.awt.Desktop.browse` หรือ
   พิมพ์ URL อย่าส่งคำขอ HTTP ไปยัง URL นั้นจากไคลเอ็นต์
4. ลองส่งคำขอเดิมซ้ำ `tools/call` ด้วย ID คำขอใหม่และ
   อาร์กิวเมนต์เดิม พร้อม `requestState`และ `inputResponses.connect`.
5. ปฏิเสธทุกค่า `resultType` ที่ไม่ใช่ `complete` หรือ `input_required`.
6. กำหนดให้ชี้ไปที่ `url_server.py --http` แล้วตรวจสอบว่าพิมพ์
   `complete:` และ `error: decline:` บรรทัดเหมือนไคลเอ็นต์ Python หรือไม่

ตัวอย่างคำตอบมีการทดสอบ JUnit 4 รายการ และ `parity_check.py` เรียกใช้ 6 สถานการณ์
ที่เปรียบเทียบบันทึกการสื่อสารของ Java และ Python ทีละบรรทัด ยังมีช่องว่างหนึ่งจุด:
Java SDK 2.2.0 ยอมรับผลลัพธ์ที่ไม่มี `resultType` ในรูปแบบ `complete`แม้จะมาจากเซิร์ฟเวอร์
วันที่ 2026-07-28 และมีการทดสอบความเทียบเท่าที่บันทึกกรณีนี้ไว้ การเปิดเบราว์เซอร์จริงยัง
**ไม่ได้รับการตรวจสอบ**; การตรวจสอบอัตโนมัติใช้ `--no-browser`.

## สิ่งที่ใช้แทน

Elicitation ใช้รูปแบบปัจจุบันของ
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
โดยไม่ได้เปลี่ยน payload ของ Sampling หรือ Roots ที่เลิกใช้แล้วให้กลายเป็น API ที่แนะนำ
สำหรับการสร้างโมเดล ให้ใช้
[ไคลเอ็นต์ที่เชื่อมต่อกับผู้ให้บริการโดยตรง](../03-llm-client/README.md) หรือ
[เรียกใช้โมเดลโดยตรง (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
สำหรับบริบท ให้ใช้ [อาร์กิวเมนต์เอกสารที่อนุญาตไว้](../17-stateless-core/README.md).
ดู [ที่ย้ายเนื้อหาบทเรียน 3.14](../14-sampling/README.md) และ
[รีจิสทรีที่เลิกใช้แล้ว](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## ที่มาของแหล่งข้อมูล

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  และ `src/mcp/server/mcpserver/tools/base.py`;
  [คู่มือ MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  และ `packages/server/src/server/requestStateCodec.ts`
  ([แหล่งที่มา](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  และ `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([แหล่งที่มา](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- โหมด URL ใช้ `mcp==2.3.0` ชนิดที่ติดตั้งไว้ `ElicitRequestURLParams` และ
  `InputRequiredResult` (`mcp_types/_types.py`). ความสามารถของไคลเอ็นต์มาจาก
  ซึ่ง `ClientSession` (`mcp/client/session.py`), ที่ประกาศทั้งโหมดฟอร์มและโหมด URL พร้อมกันเมื่อมีการกำหนด
  ไว้ `elicitation_callback` .
- ข้อกำหนด: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [คำขอแบบไป-กลับหลายรอบ (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` กฎ](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  และ [บันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

บันทึกการเรียกใช้และข้อจำกัดอยู่ใน [รายงานการย้ายระบบ](../../working/mcp-2026-07-28-migration.md).
กลับไปยัง [เส้นทางการเรียนรู้ของโมดูล](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
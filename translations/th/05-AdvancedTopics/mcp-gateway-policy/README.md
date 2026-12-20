# นโยบายเกตเวย์: อนุญาตคำขอตามที่เกตเวย์ส่งต่อจริง

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

การติดตั้งใช้งาน MCP หลายแห่งวางเกตเวย์ไว้หน้าเซิร์ฟเวอร์ เกตเวย์ทำหน้าที่กำหนดเส้นทาง
จำกัดอัตรา และอนุญาตการรับส่งข้อมูล ซึ่งมักทำได้โดยไม่ต้องแยกวิเคราะห์ JSON ตั้งแต่
2026-07-28 เป็นต้นมา ไคลเอ็นต์ HTTP จะคัดลอกเมธอด JSON-RPC ชื่อเครื่องมือหรือทรัพยากร
และอาร์กิวเมนต์ของเครื่องมือที่เลือกไว้ลงในส่วนหัว HTTP เพื่อให้เกตเวย์ทำงานนี้ได้
อย่างประหยัด ส่วนหัวเหล่านั้นเป็นคำกล่าวอ้างจากไคลเอ็นต์ ไม่ใช่ข้อเท็จจริง ในแล็บนี้
คุณจะสร้างเกตเวย์ที่พิสูจน์ว่าส่วนหัวตรงกับเนื้อหาคำขอ ตรวจสอบสิทธิ์
โทเค็น แล้วจึงอนุญาตโดยอ้างอิงจากโทเค็นและเนื้อหาคำขอที่ส่งต่อเท่านั้น ไม่ใช่จาก
ส่วนหัวเพียงอย่างเดียว

ลองนึกถึงโต๊ะประชาสัมพันธ์ของอาคารสำนักงาน สติกเกอร์ผู้มาติดต่อของคุณเขียนว่า “ชั้น 3
เข้าพบแซม” เจ้าหน้าที่ตรวจว่าสติกเกอร์ตรงกับการจองใน
บันทึกผู้มาติดต่อ ตรวจบัตรประจำตัวของคุณ แล้วตัดสินใจจากการจองและบัตร
ประจำตัว หากสติกเกอร์ไม่ตรงกับการจอง คุณจะถูกส่งกลับไปที่แผนกต้อนรับ
และสติกเกอร์เพียงอย่างเดียวไม่สามารถเปิดประตูได้

## วัตถุประสงค์การเรียนรู้

- ตรวจสอบ `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`และ `Mcp-Param-*`
  กับเนื้อหา JSON-RPC และปฏิเสธเมื่อไม่ตรงกันด้วย HTTP 400 และ `-32020`.
- ใส่คำกำกับให้กับอาร์กิวเมนต์เครื่องมือที่ไม่เป็นความลับด้วย `x-mcp-header`และทำความเข้าใจ
  คำกำกับที่ข้อกำหนดห้ามใช้
- แยกการตรวจสอบสิทธิ์ (ลายเซ็น ผู้ออก โดเมนผู้รับ และวันหมดอายุ) ออกจากการ
  อนุญาตสิทธิ์ (ขอบเขตสิทธิ์)และพิสูจน์ว่าส่วนหัวที่ฉายค่ามาไม่เคยมอบสิทธิ์เข้าถึง
- ส่งคำท้า `403 insufficient_scope` แล้วดำเนินการยกระดับสิทธิ์แบบมีขอบเขต ซึ่ง
  ร้องขอขอบเขตสิทธิ์ทั้งหมดรวมกัน และจัดการกรณีที่ผู้ใช้ปฏิเสธ
- ส่งต่อ `traceparent`, `tracestate`และ `baggage` ผ่านฮอปของ MCP ไปยัง
  ผู้ให้บริการปลายทาง พร้อมทิ้งข้อมูลส่วนเกินที่ละเอียดอ่อนระหว่างทาง
- ลองส่งคำขอเขียนซ้ำเมื่อการตอบกลับสูญหาย โดยใช้ ID คำขอใหม่และคีย์การดำเนินการเดิม
  เพื่อให้การเขียนเกิดขึ้นเพียงครั้งเดียว

## ข้อกำหนดเบื้องต้น

ทำให้เสร็จ [การทักทาย MCP ที่ป้องกันด้วย OAuth](../mcp-oauth2-demo/README.md),
[กำหนดเส้นทางคำขอเครื่องมือ MCP](../mcp-routing/README.md)และ
[คำขอแบบไร้สถานะและแฮนเดิลที่ระบุชัดเจน](../../03-GettingStarted/17-stateless-core/README.md).
ตัวอย่าง [การอนุญาต CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
แนะนำส่วนหัวและการตรวจสอบ RFC 9207 ที่แล็บนี้นำมาต่อยอด

| ภาษา | รันไทม์ | SDK ที่ตรึงเวอร์ชันไว้ | คำแนะนำ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [โซลูชัน Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/server` และ `@modelcontextprotocol/client` 2.4.0 | [โซลูชัน TypeScript](solution/typescript/README.md) |

คุณไม่จำเป็นต้องมีการสมัครใช้บริการคลาวด์ ผู้ให้บริการยืนยันตัวตนจริง หรือ
ข้อมูลรับรองสำหรับระบบใช้งานจริง ทุกอย่างทำงานบน `127.0.0.1` โดยใช้ผู้ออกโทเค็นในเครื่องที่ตั้งใจเปิดเผย
คีย์สำหรับลงนามให้เป็นสาธารณะ ดังนั้นห้ามนำไปใช้ซ้ำ นโยบาย Azure API Management
ในตอนท้ายของบทเรียนนี้เป็นส่วนเสริมที่เลือกทำได้และยังไม่ได้ทดสอบ

## ลำดับการไหลของคำขอ

```mermaid
sequenceDiagram
    participant H as Host client
    participant A as Lab issuer
    participant G as Gateway
    participant S as MCP server
    participant P as Provider stub
    H->>G: tools/call get_forecast + Mcp-Method, Mcp-Name, Mcp-Param-Region, bearer token
    Note over G: 1. Authenticate the token<br/>2. Check headers against the body<br/>3. Authorize from token scopes and body
    G->>S: The same bytes, allowlisted headers only
    Note over S: Re-validate the token and re-check the scope
    S->>P: GET /forecast with the server's own credential, child traceparent, tracestate, allowlisted baggage
    P-->>S: Forecast
    S-->>H: Result (through the gateway)
    H->>G: tools/call book_slot with a forecast:read token
    G-->>H: 403 insufficient_scope, scope="slots:book"
    H->>A: Consent to forecast:read slots:book (the union)
    A-->>H: Code and iss, then a new token
    H->>G: Retry once with the new token and a new request ID
```

แต่ละโซลูชันมีสี่ส่วนเหมือนกัน:

| ส่วน | Python | TypeScript | หน้าที่ |
| --- | --- | --- | --- |
| เกตเวย์ | `gateway.py` | `src/gateway.ts` | ตรวจสอบความถูกต้อง ตรวจสอบสิทธิ์ อนุญาตสิทธิ์ บันทึกสแปน และส่งต่อไบต์ชุดเดียวกับที่ตรวจสอบ |
| เซิร์ฟเวอร์ MCP | `server.py` | `src/server.ts` | เปิดให้ใช้งาน `get_forecast(region)` และ `book_slot(operation_key, region, slot)`ตรวจสอบขอบเขตสิทธิ์อีกครั้ง แล้วเรียกผู้ให้บริการ |
| ไคลเอ็นต์โฮสต์ | `client.py` | `src/client.ts` | จับคู่ส่วนหัว ยกระดับขอบเขตสิทธิ์ ส่งต่อบริบทการติดตาม และลองส่งคำขอที่การตอบกลับสูญหายซ้ำอย่างปลอดภัย |
| ผู้ออกโทเค็นของแล็บ | `tokens.py` | `src/tokens.ts` | สร้างและตรวจสอบโทเค็น HS256 พร้อมจำลองการยินยอมและการแลกเปลี่ยนรหัส |

## เรียกใช้แล็บ

จาก [`solution/python`](solution/python/README.md)ติดตั้ง SDK ที่ตรึงเวอร์ชันไว้และ
เรียกใช้ไคลเอ็นต์โฮสต์ ซึ่งจะเริ่มผู้ให้บริการ เซิร์ฟเวอร์ MCP และเกตเวย์
บนพอร์ตลูปแบ็กที่ว่าง

```powershell
cd solution/python
python -m pip install -r requirements.txt
python -W error client.py
```

ผลลัพธ์ที่คาดหวัง:

```text
{"step": "tools/list", "tools": ["book_slot", "get_forecast"]}
{"step": "get_forecast", "summary": "Cold and clear", "same_trace": true}
{"step": "provider hop", "baggage": "tenant=contoso"}
{"step": "step-up consent", "scopes": ["forecast:read", "slots:book"]}
{"step": "book_slot", "replayed": true, "side_effects": 1}
```

| ผลลัพธ์ | สิ่งที่แสดง |
| --- | --- |
| `tools/list` | ไม่มีเครื่องมือใดถูกยกเว้น ดังนั้นคำกำกับของทั้งสอง `x-mcp-header` รายการจึงถูกต้อง |
| `same_trace` | สแปนของเซิร์ฟเวอร์ใช้ Trace ID เดียวกับโฮสต์ |
| `provider hop` | โฮสต์ส่ง `tenant=contoso,user.email=alice@example.com`แล้ว มีเพียง `tenant` สมาชิกที่อยู่ในรายการอนุญาตเท่านั้นที่ไปถึงผู้ให้บริการ |
| `step-up consent` | โทเค็นมี `forecast:read`ส่วน `book_slot` คำท้าขอ `slots:book`และไคลเอ็นต์ร้องขอขอบเขตสิทธิ์ทั้งสองรวมกัน |
| `book_slot` | เกตเวย์ทิ้งการตอบกลับแรกหลังจากการจองถูกบันทึกแล้ว การลองซ้ำใช้ ID คำขอใหม่และคีย์การดำเนินการเดิม ดังนั้นที่เก็บจึงส่งผลการจองเดิมกลับมาแทนการสร้างรายการที่สอง |

โซลูชัน TypeScript มีเฉพาะการทดสอบ จาก
[`solution/typescript`](solution/typescript/README.md):

```powershell
cd solution/typescript
npm ci
npm test
npm run build
```

## ตรวจสอบส่วนหัวกำหนดเส้นทางกับเนื้อหาคำขอ

ไคลเอ็นต์ Streamable HTTP ส่งส่วนหัวเหล่านี้ในทุก POST เกตเวย์สามารถ
อ่านส่วนหัวโดยไม่ต้องแยกวิเคราะห์ JSON จึงต้องพิสูจน์ก่อนว่าส่วนหัวเป็นความจริง

| ส่วนหัว | แหล่งที่มาในเนื้อหาคำขอ | จำเป็นสำหรับ |
| --- | --- | --- |
| `MCP-Protocol-Version` | `_meta["io.modelcontextprotocol/protocolVersion"]` | ทุกคำขอ |
| `Mcp-Method` | `method` | ทุกคำขอ |
| `Mcp-Name` | `params.name` | `tools/call` และ `prompts/get` |
| `Mcp-Name` | `params.uri` | `resources/read` |

เมธอดที่ไม่ระบุสิ่งใด เช่น `tools/list` หรือ `server/discover`จะไม่มี
`Mcp-Name`และเกตเวย์ยอมรับคำขอนั้น:

```http
POST /mcp HTTP/1.1
Content-Type: application/json
Authorization: Bearer <token>
MCP-Protocol-Version: 2026-07-28
Mcp-Method: tools/list

{"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {"_meta": {...}}}
```

เริ่มจากคำขอที่ถูกต้องแล้วเปลี่ยนอย่างใดอย่างหนึ่ง เกตเวย์จะปฏิเสธคำขอ
ก่อนส่งต่อสิ่งใด กรณีเชิงลบเหล่านี้เป็นกรณีเดียวกับที่
[ตัวอย่างด้านความปลอดภัยเวอร์ชัน 2.x](../../../../02-Security/samples/cimd-dcr-auth/test/server.test.ts)
ส่งไปยังเซิร์ฟเวอร์:

| การเปลี่ยนแปลงในคำขอที่ถูกต้อง | ผลลัพธ์ | การทดสอบ Python |
| --- | --- | --- |
| นำ `Mcp-Method` | 400, `-32020` | `test_missing_mcp_method_rejected_400_32020` |
| ส่ง `Mcp-Method: tools/list` โดยมี `tools/call` เนื้อหาคำขอ | 400, `-32020` | `test_mcp_method_that_disagrees_with_body_rejected` |
| ส่ง `tools/call` โดยไม่มี `Mcp-Name` | 400, `-32020` | `test_missing_mcp_name_on_tools_call_rejected` |
| ส่ง `resources/read` โดยมี `Mcp-Name: forecast://other` | 400, `-32020` | `test_resources_read_with_other_uri_in_mcp_name_rejected` |
| นำออก `MCP-Protocol-Version` | 400, `-32020` | `test_missing_protocol_version_rejected_400_32020` |
| ส่ง `MCP-Protocol-Version: 2025-06-18` | 400, `-32022` โดยมี `data.supported` | `test_older_protocol_version_rejected_400_32022` |

คำขอที่ถูกต้อง `tools/list` ด้านบน ซึ่งไม่มี `Mcp-Name`จะ
`test_tools_list_without_mcp_name_passes`.

สำหรับ `resources/read`, `Mcp-Name` จะมี URI เช่น
`Mcp-Name: forecast://regions`ค่าที่ไม่สามารถส่งเป็น ASCII ธรรมดาได้จะใช้
ตัวแทน `=?base64?...?=` และเกตเวย์จะถอดรหัสก่อนเปรียบเทียบ

เกตเวย์ดำเนินการตรวจสอบตามลำดับที่กำหนดไว้ และเมื่อเกิดข้อผิดพลาดแต่ละครั้ง
คำขอจะหยุดก่อนส่งต่อสิ่งใด:

1. ปฏิเสธคำขอจากเบราว์เซอร์ `Origin` (403)เนื้อหาที่ไม่ใช่ JSON (415)หรือเนื้อหาคำขอที่มีขนาดเกิน
   64 KB (413).
2. ตรวจสอบสิทธิ์โทเค็น bearer (401).
3. แยกวิเคราะห์คำขอ JSON-RPC หนึ่งรายการ (`-32700` หรือ `-32600`).
4. ปฏิเสธส่วนหัวกำหนดเส้นทางที่ซ้ำกัน การไม่มี `MCP-Protocol-Version`
   (`-32020`)หรือเวอร์ชันที่เกตเวย์ไม่รองรับ (`-32022`).
5. ตรวจสอบ `Mcp-Method` และ `Mcp-Name` กับเนื้อหาคำขอ (`-32020`).
6. ค้นหาเครื่องมือหรือเมธอดในนโยบายเกตเวย์ รายการใดที่ไม่ได้ระบุไว้จะถูก
   403 `access_denied`.
7. ตรวจสอบส่วนหัว `Mcp-Param-*` แต่ละรายการกับอาร์กิวเมนต์ของเครื่องมือ (`-32020`).
8. ตรวจสอบขอบเขตสิทธิ์ (403 `insufficient_scope`).
9. บันทึกสแปนของเกตเวย์และส่งต่อไบต์ที่ตรวจสอบแล้ว

ส่วนหัวที่ไม่ตรงกับเนื้อหาคำขอจะได้รับ HTTP 400 และข้อผิดพลาด JSON-RPC
ตัวอย่างเช่น:

```json
{"jsonrpc":"2.0","id":7,"error":{"code":-32020,"message":"Mcp-Param-Region header does not match the request body's 'region' argument"}}
```

## จับคู่อาร์กิวเมนต์ที่ไม่เป็นความลับด้วย `Mcp-Param-Region`

เซิร์ฟเวอร์อาจขอให้ไคลเอ็นต์คัดลอกอาร์กิวเมนต์เครื่องมือไปไว้ใน `Mcp-Param-{Name}`
ส่วนหัว ภูมิภาคของพยากรณ์อากาศไม่ใช่ความลับ ดังนั้นเซิร์ฟเวอร์ Python จึงใส่คำกำกับไว้:

```python
Region = Annotated[
    Literal["north", "south", "east", "west"],
    Field(description="Forecast region.", json_schema_extra={"x-mcp-header": "Region"}),
]
```

`tools/list` จากนั้นจะส่งคืนสคีมาพร็อพเพอร์ตีนี้ และไคลเอ็นต์จะส่ง
`Mcp-Param-Region: north` ไปกับทุกการเรียก:

```json
{"description": "Forecast region.", "enum": ["north", "south", "east", "west"], "title": "Region", "type": "string", "x-mcp-header": "Region"}
```

ข้อกำหนดระบุว่าคำกำกับไม่ถูกต้องเมื่อค่าว่าง ไม่ใช่
โทเค็นตาม RFC 9110 หรือซ้ำกับกรณีคำกำกับอื่นโดยไม่คำนึงถึงตัวพิมพ์เล็กใหญ่ และ
ยังไม่ถูกต้องเมื่อใช้กับ `number`, `object`หรือ `array` พารามิเตอร์ หรือพร็อพเพอร์ตีที่
เข้าถึงผ่าน `items`, `oneOf`, `anyOf`, `allOf`, `not`, `if`/`then`/`else`,
หรือ `$ref`ไคลเอ็นต์ต้องนำเครื่องมือที่มีคำกำกับไม่ถูกต้องออกจากรายการเครื่องมือของตน
SDK Python เข้มงวดกว่านั้นและปฏิเสธการลงทะเบียนเครื่องมือดังกล่าว

> [!IMPORTANT]
> พร็อกซี ตัวกระจายโหลด และบันทึกสามารถมองเห็นค่าส่วนหัวได้ ห้ามใส่คำกำกับให้
> รหัสผ่าน คีย์ API โทเค็น หรือข้อมูลส่วนบุคคล ข้อกำหนดระบุว่าเซิร์ฟเวอร์
> **ไม่ควร** ทำเช่นนี้

เกตเวย์ยังส่งต่อส่วนหัว `Mcp-Param-*` ที่ไม่รู้จักตามที่
ข้อกำหนดกำหนดไว้ แต่ส่วนหัวนั้นจะไม่มีผลต่อการตัดสินใจตามนโยบาย

## ตรวจสอบสิทธิ์ แล้วอนุญาตโดยอ้างอิงเนื้อหาคำขอ

เกตเวย์ดำเนินการตรวจสอบสองรายการแยกจากกัน และมีการทดสอบครอบคลุมความล้มเหลว
แต่ละรายการโดยลำพัง

**การตรวจสอบสิทธิ์** ตอบคำถามว่า “ใครเป็นผู้เรียกใช้” เกตเวย์ตรวจสอบ
ลายเซ็น `iss`, `aud`และ `exp`โทเค็นจากผู้ออกโทเค็นรายอื่นจะไม่ผ่าน แม้
จะมีขอบเขตสิทธิ์ครบทุกอย่าง และโทเค็นที่สร้างขึ้นสำหรับทรัพยากรอื่นจะไม่ผ่าน
เพราะโดเมนผู้รับต้องเป็น URL ของเกตเวย์นี้ ทั้งสองกรณีจะได้ 401 `invalid_token`.
คำขอที่ไม่มีโทเค็นจะได้ 401 โดยไม่มีรหัสข้อผิดพลาด พร้อมกับ `scope` และ
`resource_metadata` เพื่อให้ไคลเอ็นต์ทราบว่าควรเริ่มจากที่ใด:

```text
401 WWW-Authenticate: Bearer scope="forecast:read", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

**การอนุญาตสิทธิ์** ตอบคำถามว่า “ผู้เรียกใช้รายนี้ทำสิ่งที่เนื้อหาคำขอร้องขอได้หรือไม่” เกตเวย์จะ
อ่านชื่อเครื่องมือจากเนื้อหาคำขอ (หลังจากยืนยันแล้วว่าส่วนหัวตรงกัน) และ
ค้นหาขอบเขตสิทธิ์ที่จำเป็น `slots:admin` สื่อถึง `slots:book`เพราะ
เซิร์ฟเวอร์ต้องคำนึงถึงลำดับชั้นของขอบเขตสิทธิ์ หากไม่มีขอบเขตสิทธิ์ที่ต้องการ จะมีคำท้าเดียว
ซึ่งระบุขอบเขตสิทธิ์ทุกข้อที่การดำเนินการต้องใช้:

```text
403 WWW-Authenticate: Bearer error="insufficient_scope", error_description="The token lacks a scope this request needs", scope="slots:book", resource_metadata="http://127.0.0.1:<port>/.well-known/oauth-protected-resource/mcp"
```

ส่วนหัวที่ฉายค่ามาไม่เคยใช้อนุญาตสิทธิ์ได้ คำขอที่ส่วนหัวระบุว่า
`get_forecast` ขณะที่เนื้อหาคำขอเรียก `book_slot` จะไม่ผ่านการตรวจสอบส่วนหัวก่อนที่
จะเริ่มตรวจสอบขอบเขตสิทธิ์ใดๆ ตัวตนของผู้เรียกใช้มาจาก `sub`
เคลมในโทเค็นเท่านั้น เกตเวย์ไม่สนใจ `clientInfo` และส่งต่อเฉพาะส่วนหัวที่อยู่ในรายการอนุญาต
ดังนั้นส่วนหัวอย่าง `X-User: admin` จะไม่ไปถึงเซิร์ฟเวอร์

เซิร์ฟเวอร์ MCP ตรวจสอบโทเค็นเดิมซ้ำและตรวจสอบขอบเขตสิทธิ์อีกครั้ง ดังนั้นคำขอ
ที่ข้ามเกตเวย์ก็ยังทำสิ่งที่เกินกว่าที่โทเค็นอนุญาตไม่ได้ เมื่อ
เซิร์ฟเวอร์เรียกผู้ให้บริการ จะใช้ข้อมูลรับรองของตนเอง ไม่ใช้โทเค็นของผู้ใช้

## ยกระดับสิทธิ์เมื่อขอบเขตสิทธิ์ไม่เพียงพอ

เมื่อโฮสต์ได้รับ `403 insufficient_scope`จะดำเนินการดังนี้:

1. อ่าน `scope` จากคำท้า
2. ร้องขอขอบเขตสิทธิ์ที่รวมขอบเขตที่ร้องขอก่อนหน้านี้กับขอบเขตสิทธิ์ที่ถูกท้า
   ใน Python `union_scopes()` จาก `mcp.client.auth.utils` จะทำสิ่งนี้
3. ดำเนินการขอความยินยอม ผู้ออกโทเค็นของแล็บจะเรียกใช้คอลแบ็กขอความยินยอมที่การทดสอบตั้งค่า
   ให้อนุมัติ ปฏิเสธ หรือให้สิทธิ์เพียงบางขอบเขตได้
4. ตรวจสอบ `iss` ในการตอบกลับการอนุญาต เทียบกับผู้ออกโทเค็นที่บันทึกไว้
   ก่อนแลกรหัส (RFC 9207).
5. ลองส่งคำขอเดิมอีกครั้งหนึ่งครั้งด้วยโทเค็นใหม่และรหัสคำขอใหม่

ไคลเอนต์อนุญาตให้ยกระดับสิทธิ์ได้หนึ่งครั้งต่อเซิร์ฟเวอร์และการดำเนินการ หากผู้ใช้
ปฏิเสธ ไคลเอนต์จะแจ้งข้อผิดพลาด `StepUpDeclined`และเก็บโทเค็นเดิมไว้ อีกทั้ง
จะไม่แจ้งอีกสำหรับการดำเนินการนั้น การเรียกที่โทเค็นเดิมอนุญาตไว้แล้ว
ยังคงทำงานได้ หากผู้ออกโทเค็นให้สิทธิ์เพียงบางส่วนของขอบเขตสิทธิ์ การลองอีกครั้ง
จะล้มเหลวอีกครั้ง และไคลเอนต์จะหยุดแทนที่จะวนซ้ำ

> [!NOTE]
> ผู้ออกโทเค็นในแล็บไม่มีการเปลี่ยนเส้นทางผ่านเบราว์เซอร์, PKCE, discovery หรือการ
> ลงทะเบียนไคลเอนต์ มีเพียงการแสดงความยินยอม การรวม `iss`และตรรกะการลองใหม่ ใช้
> ตัวอย่างการอนุญาต [CIMD](../../02-Security/samples/cimd-dcr-auth/README.md)
> หรือผู้ให้บริการข้อมูลประจำตัวจริงสำหรับขั้นตอนการอนุญาตด้วยรหัสแบบเต็ม

## ส่งต่อ trace ผ่านฮอป MCP

โฮสต์ใส่บริบท trace ของ W3C ไว้ในคำขอ `_meta`:

```json
"_meta": {
  "traceparent": "00-4bf92f3577b34da6a3ce929d0e0e4736-<host span>-01",
  "tracestate": "lab=gateway",
  "baggage": "tenant=contoso,user.email=alice@example.com"
}
```

แต่ละฮอปเริ่ม span ลูกด้วย trace ID เดิมและ span ID ใหม่:

```text
root 00f067aa0ba902b7          (the host's caller)
└── host tools/call
    ├── gateway POST /mcp tools/call
    └── mcp-server tools/call get_forecast
        └── provider GET /forecast
```

span ของเกตเวย์และเซิร์ฟเวอร์เป็น span พี่น้องกัน เพราะเกตเวย์ส่งต่อ
เนื้อหาเดิมโดยไม่เปลี่ยนแปลง ดังนั้น `_meta.traceparent` จึงยังคงระบุ span ของโฮสต์ หากต้องการให้
เกตเวย์เป็น parent ของเซิร์ฟเวอร์ ก็จะต้องเขียนเนื้อหาที่เพิ่ง
ตรวจสอบไปใหม่

ในฮอปไปยังผู้ให้บริการ เซิร์ฟเวอร์ส่ง trace ผ่านส่วนหัว HTTP มาตรฐาน โดยจะ
ส่งต่อ `tracestate` เฉพาะเมื่อ `traceparent` แยกวิเคราะห์แล้วเท่านั้น และเก็บไว้เฉพาะ
คีย์ baggage ที่อยู่ในรายการอนุญาต โดยตัดคุณสมบัติสมาชิกที่คั่นด้วยอัฒภาคออก
เนื่องจากรายการอนุญาตคีย์ไม่ได้อนุญาตคุณสมบัติเหล่านั้น การดำเนินการนี้จะตัด
`user.email` ทั้งในฐานะสมาชิกแยกต่างหากและในฐานะคุณสมบัติของ `tenant`ออก ข้อมูล
`traceparent` ที่ผิดรูปแบบจะไม่ทำให้การเรียกล้มเหลว เซิร์ฟเวอร์จะเริ่ม trace ใหม่และตัด
`tracestate`ออกตามข้อกำหนดของ W3C Trace Context

## ลองส่งคำขอใหม่เมื่อการตอบกลับสูญหาย โดยไม่ให้เกิดผลข้างเคียงซ้ำ

เมื่อ 2026-07-28 สตรีมการตอบกลับที่เสียทำให้คำขอที่กำลังดำเนินการสูญหาย ไม่มี
การเล่นซ้ำ `Last-Event-ID` ไคลเอนต์จึงต้องส่งคำขออีกครั้งด้วย
รหัสคำขอใหม่ ดังนั้นแอปพลิเคชันของคุณต้องทำให้การลองใหม่นั้นปลอดภัย

เกตเวย์ทดสอบส่งต่อการเรียก `book_slot` ปล่อยให้การจองถูกบันทึก แล้ว
ส่งสตรีมเหตุการณ์ว่างเปล่ากลับมา ไคลเอนต์ไม่เห็นการตอบกลับและแจ้งข้อผิดพลาด
`ResponseLost`จากนั้นจึงส่งอาร์กิวเมนต์เดิมอีกครั้ง รวมถึง
`operation_key`เดิม แต่ใช้ JSON-RPC ID ใหม่ ที่เก็บการจองใช้ผู้เรียก
และคีย์การดำเนินการเป็นกุญแจ จึงส่งการจองครั้งแรกกลับมาพร้อม `replayed: true`
แทนที่จะจองอีกครั้ง การทดสอบที่สอดคล้องกันแสดงให้เห็นว่าคีย์ใหม่จะทำให้จอง
สองครั้ง และอีกการทดสอบแสดงให้เห็นว่าการใช้คีย์เดิมกับอาร์กิวเมนต์ต่างกันจะล้มเหลว

> [!TIP]
> สร้างคีย์การดำเนินการหนึ่งครั้งสำหรับเจตนาของผู้ใช้แต่ละรายการ ก่อนการลอง
> ครั้งแรก และใช้คีย์เดิมซ้ำในการลองใหม่ทุกครั้งสำหรับเจตนานั้น

## ข้อกำหนดเชิงบรรทัดฐานและแนวปฏิบัติในแล็บ

| กฎ | ระดับ | แหล่งที่มา | หลักฐานจากแล็บ |
| --- | --- | --- | --- |
| ส่ง `Mcp-Method` ในทุกคำขอ และ `Mcp-Name` ใน `tools/call`, `resources/read`และ `prompts/get` | จำเป็น | [ส่วนหัวคำขอมาตรฐาน](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#standard-request-headers) (SEP-2243) | การทดสอบการกำหนดเส้นทาง |
| ปฏิเสธส่วนหัวกำหนดเส้นทางที่ไม่มีหรือไม่ตรงกันด้วยสถานะ 400 และ `-32020` | ต้อง | [การตรวจสอบของเซิร์ฟเวอร์](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | การทดสอบการกำหนดเส้นทาง |
| ตัวกลางที่อาศัยส่วนหัวที่ทำสำเนาไว้จะปฏิเสธเมื่อไม่มีเวอร์ชันหรือเป็นเวอร์ชันเก่า | ควร | [การตรวจสอบของเซิร์ฟเวอร์](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) | การทดสอบเวอร์ชัน |
| เซิร์ฟเวอร์อาจใส่คำอธิบายประกอบให้พารามิเตอร์ ส่วนไคลเอนต์ทำสำเนาคำอธิบายประกอบและตัดเครื่องมือที่มีคำอธิบายประกอบไม่ถูกต้องออก | อาจ / ต้อง | [ส่วนหัวที่กำหนดเองจากพารามิเตอร์เครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#custom-headers-from-tool-parameters) (SEP-2243) | `Mcp-Param` การทดสอบ |
| อย่าใส่คำอธิบายประกอบให้พารามิเตอร์ที่ละเอียดอ่อน | ไม่ควร | [เครื่องมือ: `x-mcp-header`](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#x-mcp-header) | `region` เป็นค่าเดียวที่มีคำอธิบายประกอบ |
| ตรวจสอบค่าส่วนหัวเทียบกับเนื้อหา และส่งต่อส่วนหัวที่ไม่รู้จัก `Mcp-Param-*` ไปด้วย | ต้อง | [ลักษณะการทำงานของเซิร์ฟเวอร์สำหรับส่วนหัวที่กำหนดเอง](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-behavior-for-custom-headers) | `Mcp-Param` การทดสอบ |
| ตรวจสอบส่วนหัว `Origin` และปฏิเสธค่าที่ไม่ถูกต้องด้วยสถานะ 403 | ต้อง | [ข้อควรพิจารณาด้านความปลอดภัยและปลายทาง](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint) | การทดสอบ Origin |
| ตรวจสอบ audience ของโทเค็น และส่งสถานะ 401 สำหรับโทเค็นที่ไม่ถูกต้องหรือหมดอายุ | ต้อง | [การจัดการโทเค็น](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#token-handling) | การทดสอบการยืนยันตัวตน |
| อย่าส่งโทเค็นของไคลเอนต์ต่อไปยัง API ต้นทาง | ต้องไม่ | [ข้อควรพิจารณาด้านความปลอดภัย](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization/security-considerations) | การทดสอบข้อมูลรับรองของผู้ให้บริการ |
| ส่งสถานะ 403 พร้อม `insufficient_scope`, `scope`และ `resource_metadata`โดยระบุขอบเขตสิทธิ์ที่ต้องใช้ทั้งหมดไว้ใน challenge เดียว | ควร | [ข้อผิดพลาด insufficient scope ขณะทำงาน](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#runtime-insufficient-scope-errors) | การทดสอบขอบเขตสิทธิ์ |
| คำนึงถึงลำดับชั้นของขอบเขตสิทธิ์ | ต้อง | [ขั้นตอนการยกระดับสิทธิ์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | `slots:admin` การทดสอบ |
| ขอขอบเขตสิทธิ์ที่รวมกัน ลองใหม่ไม่เกินสองสามครั้ง และติดตามจำนวนครั้งที่ลอง | ควร | [ขั้นตอนการยกระดับสิทธิ์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#step-up-authorization-flow) | การทดสอบการยกระดับสิทธิ์ |
| ตรวจสอบค่า `iss` ที่มีอยู่ก่อนแลกรหัส | ต้อง | [การตรวจสอบการตอบกลับการอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization#authorization-response-validation) (SEP-2468) | การทดสอบ RFC 9207 |
| เมื่อมี `traceparent`, `tracestate`และ `baggage` ต้องเป็นไปตามรูปแบบ W3C | ต้อง | [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta) (SEP-414) | การทดสอบ trace |
| ออกคำขอใหม่จากสตรีมที่เสีย โดยใช้รหัสคำขอใหม่ | ต้อง | [รายการที่ 9 ในบันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog) (SEP-2575) | การทดสอบการตอบกลับที่สูญหาย |
| ปฏิเสธเครื่องมือที่ไม่รู้จัก อนุญาตเฉพาะส่วนหัวที่ส่งต่อ กรอง baggage และใช้คีย์การดำเนินการ | แนวปฏิบัติ | แล็บนี้ | กลุ่มการทดสอบทั้งหมด |

## จับคู่การตรวจสอบกับ Azure API Management (ไม่บังคับ)

[`apim-policy.xml`](../../../../05-AdvancedTopics/mcp-gateway-policy/apim-policy.xml) แสดงภาพร่างการตรวจสอบแบบเดียวกันในรูปแบบนโยบาย Azure API
Management โดยทำตาม
[กำหนดค่าขอบเขต APIM](../mcp-oauth2-demo/apimoauth.md#configure-the-apim-boundary).
โดยใช้ `validate-jwt` สำหรับการยืนยันตัวตน แยกวิเคราะห์เนื้อหาด้วย
`preserveContent: true`เปรียบเทียบ `Mcp-Method`, `Mcp-Name`และ
`Mcp-Param-Region` กับเนื้อหา ตรวจสอบขอบเขตสิทธิ์จากโทเค็นที่ผ่านการตรวจสอบแล้ว และ
ส่งต่อคำขอด้วย `buffer-response="false"`.

> [!WARNING]
> `apim-policy.xml` เป็นแบบฝึกเสริมที่ยังไม่ได้ทดสอบ ไม่ได้นำไปใช้งานหรือเรียกใช้ โปรดทดสอบ
> ในอินสแตนซ์ API Management ที่ไม่ใช้งานจริงก่อนนำไปใช้ การทดสอบ
> Python และ TypeScript เป็นพฤติกรรมอ้างอิง

## ความแตกต่างของ SDK ที่คุณจะสังเกตเห็น

- **คำอธิบายประกอบไม่ถูกต้อง:** Python จะแจ้งข้อผิดพลาด `InvalidSignature` เมื่อลงทะเบียน
  เครื่องมือ ส่วน TypeScript 2.4.0 จะบันทึกคำเตือนและลงทะเบียนเครื่องมือนั้นอยู่ดี ดังนั้น
  การทดสอบ TypeScript จึงตรวจสอบตัวสแกนคำอธิบายประกอบของเกตเวย์เอง
- **การตรวจสอบการกำหนดเส้นทาง:** ของ Python `classify_inbound_request()` ตรวจสอบ `Mcp-Name`.
  SDK ของ TypeScript เก็บการตรวจสอบการมีอยู่และชื่อไว้ภายใน ดังนั้น
  `src/gateway.ts` จึงดำเนินการตรวจสอบเหล่านี้เอง
- **challenge เมื่อไม่มีโทเค็น:** เกตเวย์ทั้งสองชุดในแล็บไม่ส่งรหัสข้อผิดพลาดเมื่อ
  ไม่มีโทเค็น ตามคำแนะนำใน RFC 6750 ส่วน 3.1 ส่วน
  ของ TypeScript SDK เอง `requireBearerAuth` จะเพิ่ม `invalid_token`.
- **โครงสร้างระบบ:** Python เรียกใช้เกตเวย์ เซิร์ฟเวอร์ และผู้ให้บริการเป็น listener บน loopback สามตัว
  ส่วน TypeScript เรียกใช้เฉพาะเกตเวย์บน loopback และเรียก
  เซิร์ฟเวอร์กับผู้ให้บริการภายในโปรเซส

## ตรวจสอบลักษณะการทำงาน

Python มีการทดสอบ 44 รายการใน `test_gateway.py`และ TypeScript มีการทดสอบ 27 รายการใน
`test/gateway.test.ts`การทดสอบทำงานแบบออฟไลน์และใช้พอร์ต loopback ชั่วคราว

| เกณฑ์ | การทดสอบ Python | การทดสอบ TypeScript |
| --- | --- | --- |
| คำขอที่ถูกต้องซึ่งไม่มี `Mcp-Name` ผ่าน | `test_tools_list_without_mcp_name_passes` | "รายการ tools/ผ่านได้โดยไม่มี Mcp-Name" |
| `Mcp-Name` คือ URI บน `resources/read` | `test_resources_read_mcp_name_is_the_uri`, `test_resources_read_with_other_uri_in_mcp_name_rejected` | ยังไม่ได้พอร์ต |
| ค่าที่ไม่มีหรือไม่ตรงกันของ `Mcp-Method` ทำให้ได้สถานะ 400 และ `-32020` | `test_missing_mcp_method_rejected_400_32020`, `test_mcp_method_that_disagrees_with_body_rejected` | "เมื่อไม่มี Mcp-Method จะถูกปฏิเสธด้วยสถานะ 400 และ -32020", "Mcp-Method ที่ไม่ตรงกับเนื้อหาจะถูกปฏิเสธ" |
| ค่าที่ไม่มีหรือไม่ตรงกันของ `Mcp-Name` จะถูกปฏิเสธและไม่ส่งต่อ | `test_missing_mcp_name_on_tools_call_rejected` | "Mcp-Name ที่ไม่ตรงกับเนื้อหาจะถูกปฏิเสธและไม่ส่งต่อ", "การเรียก tools/ที่ไม่มี Mcp-Name จะถูกปฏิเสธและไม่ส่งต่อ" |
| มีการตรวจสอบเวอร์ชันโปรโตคอล | `test_missing_protocol_version_rejected_400_32020`, `test_older_protocol_version_rejected_400_32022` | "เมื่อไม่มี protocol version จะได้ -32020 และเวอร์ชันเก่าจะได้ -32022" |
| ส่วนหัวซ้ำ `Origin`และ GET จะถูกปฏิเสธ | `test_duplicate_routing_header_rejected`, `test_browser_origin_rejected_403`, `test_get_on_mcp_endpoint_returns_405` | "ส่วนหัวกำหนดเส้นทางที่ซ้ำจะถูกปฏิเสธ" |
| คำอธิบายประกอบ `Mcp-Param-Region` ที่ถูกต้องจะถูกทำสำเนาและตรวจสอบ | `test_valid_region_annotation_is_mirrored_and_validated`, `test_base64_region_decoded_and_malformed_rejected` | "สคีมาที่ระบุมี x-mcp-header และไคลเอนต์ SDK ทำสำเนาค่านั้น" |
| คำอธิบายประกอบที่ไม่ถูกต้องจะถูกปฏิเสธ | `test_invalid_annotation_rejected_at_registration`, `test_client_excludes_tool_with_invalid_annotation` | "คำอธิบายประกอบ x-mcp-header ที่ถูกต้องและไม่ถูกต้อง" |
| ส่วนหัว/ที่เนื้อหาไม่ตรงกันหรือไม่มี `Mcp-Param` จะถูกปฏิเสธ | `test_region_header_body_mismatch_rejected_400_32020_not_forwarded`, `test_missing_region_header_rejected`, `test_duplicate_region_header_rejected` | "ส่วนหัว Region ที่ไม่ตรงกับเนื้อหาจะถูกปฏิเสธและไม่ส่งต่อ", "ส่วนหัว Region ที่ไม่มีจะถูกปฏิเสธ" |
| ส่วนหัวที่ไม่รู้จัก `Mcp-Param` จะถูกส่งต่อแต่ไม่ให้สิทธิ์ใดๆ | `test_unrecognized_mcp_param_forwarded_and_grants_nothing` | ยังไม่ได้พอร์ต |
| การยืนยันตัวตน: ไม่มีโทเค็น, issuer, audience, วันหมดอายุ หรือลายเซ็น | `test_missing_token_401_with_resource_metadata`, `test_wrong_issuer_401_even_with_every_scope`, `test_wrong_audience_401`, `test_expired_token_401`, `test_bad_signature_401` | "โทเค็นที่ไม่มีจะได้สถานะ 401 พร้อมข้อมูลเมตาของทรัพยากรและไม่มีรหัสข้อผิดพลาด", "โทเค็นจาก issuer ที่ไม่ถูกต้องจะได้สถานะ 401 แม้มีขอบเขตสิทธิ์ครบทุกข้อ", "โทเค็นสำหรับทรัพยากรอื่นจะได้สถานะ 401", "โทเค็นที่หมดอายุจะได้สถานะ 401" |
| การอนุญาต: ขอบเขตสิทธิ์ แยกจาก issuer | `test_insufficient_scope_403_with_scope_param`, `test_resource_read_needs_forecast_scope`, `test_scope_hierarchy_admin_implies_book` | "เมื่อไม่มีขอบเขตสิทธิ์จะได้สถานะ 403 insufficient_scope พร้อมขอบเขตสิทธิ์ที่ต้องขอ" |
| ส่วนหัวที่สร้างจากข้อมูลที่ฉายและ `clientInfo` ไม่ให้สิทธิ์ | `test_projected_headers_do_not_authorize`, `test_identity_comes_from_token_not_client_info_or_headers` | "ส่วนหัวที่สร้างจากข้อมูลที่ฉายไม่ให้สิทธิ์: ส่วนหัวระบุเครื่องมือที่อนุญาต แต่เนื้อหาระบุอีกเครื่องมือหนึ่ง", "ข้อมูลระบุตัวตนมาจากโทเค็น ไม่ใช่ clientInfo หรือส่วนหัว" |
| เซิร์ฟเวอร์ตรวจสอบขอบเขตสิทธิ์ซ้ำ | `test_server_rechecks_scope_when_gateway_bypassed` | "เซิร์ฟเวอร์ตรวจสอบขอบเขตสิทธิ์ซ้ำเมื่อมีการข้ามเกตเวย์" |
| การยกระดับสิทธิ์: challenge, ความยินยอม, การรวม และการลองใหม่หนึ่งครั้ง | `test_step_up_challenge_consent_union_and_single_retry` | "challenge, ความยินยอม, การรวมขอบเขตสิทธิ์ และการลองใหม่หนึ่งครั้ง" |
| การปฏิเสธการยกระดับสิทธิ์จะยังคงสิทธิ์เดิมและไม่วนซ้ำ | `test_step_up_refusal_keeps_existing_access_and_does_not_loop` | "การปฏิเสธจะยังคงสิทธิ์เดิมและไม่วนซ้ำ" |
| การลองใหม่เพื่อยกระดับสิทธิ์มีจำนวนจำกัด | `test_step_up_bounded_when_issuer_grants_subset` | "การลองใหม่มีจำนวนจำกัดเมื่อ issuer ให้สิทธิ์เพียงบางส่วน" |
| RFC 9207 `iss` ได้รับการตรวจสอบก่อนแลกรหัส | `test_step_up_rejects_mismatched_iss_before_token_exchange`, `test_step_up_rejects_missing_advertised_iss` | "RFC 9207: ค่า iss ที่ไม่ถูกต้องหรือไม่มีจะหยุดก่อนแลกเปลี่ยนโทเค็น" |
| trace ID เดียวกันและลิงก์ parent ที่ถูกต้องไปยังผู้ให้บริการ | `test_trace_reaches_provider_with_same_trace_id_and_parent_links`, `test_sdk_client_propagates_trace_and_mirrors_region` | "trace ID เดิม, span ID ใหม่, เก็บ tracestate ไว้, ตัด baggage ที่ละเอียดอ่อนออก" |
| `tracestate` เก็บไว้ ตัด baggage ที่ละเอียดอ่อนออก และไม่ส่งต่อโทเค็นของผู้ใช้ | `test_tracestate_forwarded_and_sensitive_baggage_dropped`, `test_user_token_never_reaches_provider` | "trace ID เดิม, span ID ใหม่, เก็บ tracestate ไว้, ตัด baggage ที่ละเอียดอ่อนออก" |
| ข้อมูล `traceparent` ที่ผิดรูปแบบจะเริ่ม trace ใหม่ | `test_malformed_traceparent_starts_new_trace_not_rejected` | "traceparent ที่ผิดรูปแบบจะเริ่ม trace ใหม่แทนที่จะทำให้การเรียกล้มเหลว" |
| การตอบกลับสูญหาย: ID ใหม่ คีย์เดิม ผลข้างเคียงครั้งเดียว ไม่มี `Last-Event-ID` | `test_dropped_response_retry_new_id_same_key_single_side_effect` | "รหัสคำขอใหม่ คีย์การดำเนินการเดิม การจองหนึ่งครั้ง" |
| เมื่อการตอบกลับสูญหายและไม่มีการลองใหม่เหลืออยู่ จะโยนข้อผิดพลาด `ResponseLost` | `test_fresh_key_retry_would_double_book` | "การตอบกลับที่สูญหายจะแสดงเป็น ResponseLost เมื่อการลองใหม่หมดลง" |
| คีย์ใหม่ทำให้จองได้สองครั้ง และการใช้คีย์เดิมกับอาร์กิวเมนต์ใหม่จะล้มเหลว | `test_fresh_key_retry_would_double_book`, `test_operation_key_reuse_with_different_args_rejected` | ยังไม่ได้พอร์ต |
| เอาต์พุตตัวอย่างที่บันทึกไว้ตรงกัน | `test_documented_demo_output` | ไม่เกี่ยวข้อง |

## สิ่งที่แล็บนี้ไม่ได้ครอบคลุม

- ผู้ให้บริการข้อมูลประจำตัวจริง การเปลี่ยนเส้นทางของเบราว์เซอร์ PKCE เซิร์ฟเวอร์การอนุญาต
  การค้นพบ การลงทะเบียนไคลเอนต์ และโทเค็นรีเฟรช
- SDK และตัวส่งออก OpenTelemetry แล็บบันทึกสแปนไว้ในหน่วยความจำ เพื่อให้การทดสอบ
  ตรวจสอบสแปนเหล่านั้นได้
- การแคชการตอบกลับที่เกตเวย์ ตรวจสอบผลลัพธ์แต่ละรายการ `cacheScope` ก่อนที่
  ตัวกลางที่ใช้ร่วมกันจะแคชไว้
- ส่วนขยาย Tasks การจำกัดอัตรา และการจัดการคีย์สำหรับระบบใช้งานจริง

## ที่มาของแหล่งข้อมูล

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/inbound.py`
  (`classify_inbound_request`, `find_duplicated_routing_header`,
  `unsupported_protocol_version_rejection`, `find_invalid_x_mcp_header`,
  `x_mcp_header_map`, `mcp_param_headers`, `validate_mcp_param_headers`และ
  `encode_header_value`).
- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/mcpserver/tools/base.py`
  (ปฏิเสธค่าที่ไม่ถูกต้อง `x-mcp-header` ขณะลงทะเบียน) และ
  `src/mcp/client/auth/utils.py` (`union_scopes` และ
  `validate_authorization_response_iss`).
- `modelcontextprotocol/typescript-sdk@v2.4.0`: `@modelcontextprotocol/server`
  (`createMcpHandler`, `requireBearerAuth`, `classifyInboundRequest`) และ
  `@modelcontextprotocol/client` (`StreamableHTTPClientTransport`).
- รูปแบบในแล็บนี้เป็นไปตาม `02-Security/samples/cimd-dcr-auth` ใน
  ที่เก็บนี้ โดยไม่เปลี่ยนแปลงเนื้อหา
- [การขนส่ง Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http),
  [การให้สิทธิ์](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
  [`_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta),
  และ [บันทึกการเปลี่ยนแปลงวันที่ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- [W3C Trace Context](https://www.w3.org/TR/trace-context/),
  [W3C Baggage](https://www.w3.org/TR/baggage/)และ
  [RFC 9207](https://datatracker.ietf.org/doc/html/rfc9207).

กลับไปยัง [บทเรียนหัวข้อขั้นสูง](../README.md#lessons-and-sample-projects).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
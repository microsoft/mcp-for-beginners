# การ์ดการย้ายระบบ Rust

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ใช้การ์ดนี้เพื่อย้ายเพียร์ MCP ของ Rust จากรุ่นแก้ไข 2025-11-25 ไปยัง
2026-07-28 ด้วย SDK อย่างเป็นทางการ `rmcp` 3.12.1 โดยครอบคลุมวิธีที่ไคลเอ็นต์
เลือกรุ่นแก้ไข ประเภทการตอบสนองที่รองรับ MRTR และตำแหน่งที่
เก็บสถานะฝั่งเซิร์ฟเวอร์ ไม่มีแบบฝึกหัดส่วนขยาย

ลิงก์แหล่งข้อมูลชี้ไปยัง
[`rmcp-v3.12.1` แท็ก](https://github.com/modelcontextprotocol/rust-sdk/tree/rmcp-v3.12.1/crates/rmcp/src).
พาธอ้างอิงจาก `crates/rmcp/src`.

## เลือกจุดเริ่มต้น

- **ไคลเอ็นต์.** `ServiceExt::serve` ยังคงใช้ `initialize`
  การจับมือ (`service/client.rs`บรรทัด 746)หากต้องการใช้ 2026-07-28 ให้เรียก
  `ClientServiceExt::serve_with_lifecycle` (บรรทัด 768) ด้วย
  `ClientLifecycleMode` (บรรทัด 749–762)หมายเหตุรุ่นเผยแพร่
  [บันทึกประจำรุ่น rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  ระบุว่าไคลเอ็นต์ “เลือกใช้วงจรการทำงานนี้โดยใช้ `serve_with_lifecycle` และ
  `ClientLifecycleMode::Discover` หรือ `Auto`".
- **เซิร์ฟเวอร์.** ส่งคืนรุ่นที่รองรับจาก
  `ServerHandler::supported_protocol_versions`หากรายการไม่มีรุ่น
  ที่ตรงกันระหว่างการจับมือ rmcp จะปฏิเสธ `initialize` ด้วย `-32022`
  (`service/server.rs`, `negotiate_protocol_version`บรรทัด 478–505)ผ่าน
  HTTP ให้ใช้ `StreamableHttpServerConfig::with_legacy_session_mode(false)`
  (เปลี่ยนชื่อจาก `with_stateful_mode` ใน
  [#999](https://github.com/modelcontextprotocol/rust-sdk/pull/999)).

## วิธีที่ Discover และ Auto เลือกรุ่นแก้ไข

ทั้งสองโหมดส่ง `server/discover` ก่อน ผ่าน `discover_startup`
(`service/client.rs`บรรทัด 1070–1190):

- ของคำขอ `_meta` ระบุชื่อแต่ละรายการของ `preferred_versions` ตามลำดับ
  รุ่นใน `ClientConfig::with_protocol_version` ไม่ได้ใช้ที่นี่
- เมื่อใช้ `DiscoverResult`rmcp จะเลือกรุ่นที่ต้องการอันดับแรกที่
  เซิร์ฟเวอร์ระบุไว้ (`select_protocol_version`บรรทัด 326)หากไม่มีรุ่นที่ตรงกัน ก็จะ
  ส่งคืน `NoCompatibleProtocolVersion` (บรรทัด 1126)ที่ว่างเปล่าจะ
  `preferred_versions` ส่งคืน `NoPreferredProtocolVersion` (บรรทัด 1083).
- เมื่อใช้ `-32022`rmcp จะลองใหม่ด้วยรุ่นที่ต้องการลำดับถัดไปซึ่งระบุไว้ใน
  `data.supported` ของข้อผิดพลาด หรือส่งคืน `NoCompatibleProtocolVersion`
  (บรรทัด 1169).
- การตอบกลับสำเร็จที่ไม่ใช่ `DiscoverResult`เช่น `{}`จะส่งคืน
  `ExpectedInitResult` (บรรทัด 1143)ทั้งสองโหมดจะไม่ย้อนกลับไปใช้รุ่นก่อนหน้า
- ข้อผิดพลาด JSON-RPC ที่สัมพันธ์กับคำขออื่นใดจะระบุว่าเพียร์เป็นแบบเลกาซี (บรรทัด 1187),
  ยกเว้น `-32021` และ `-32020`ซึ่งเป็นการปฏิเสธแบบสมัยใหม่
  (`is_modern_rejection_code`บรรทัด 973)ข้อผิดพลาดของทรานสปอร์ตจะถูกส่งคืน ไม่ได้
  ถือว่าเป็นเพียร์แบบเลกาซี
- เมื่อใช้ Streamable HTTP การตอบกลับ 4xx ต่อ `server/discover` จะกลายเป็นข้อผิดพลาด JSON-RPC ที่สัมพันธ์กับคำขอ
  rmcp จะคงข้อผิดพลาดของเซิร์ฟเวอร์ไว้ หรือสร้าง `-32600`
  ขึ้นมาหากเนื้อหาว่างเปล่าหรือเป็นข้อความธรรมดา ส่วน 401 และ 403 ยังคงเป็นข้อผิดพลาดของทรานสปอร์ต
  (`transport/streamable_http_client.rs`, `legacy_discover_response`,
  บรรทัด 412–454).

โหมดต่างกันเฉพาะสิ่งที่เกิดขึ้นถัดไป (`service/client.rs`,
บรรทัด 886–964):

- **`Initialize`** จะไม่ส่ง `server/discover`แต่จะดำเนินการ `initialize`
  จับมือด้วยรุ่น `ClientConfig` แทน
- **`Discover { preferred_versions }`** จะส่งคืนข้อผิดพลาดของเพียร์แบบเลกาซี:
  “โหมด Discover จะไม่ย้อนกลับไปใช้รุ่นก่อนหน้า” (บรรทัด 902)ไม่มีการหมดเวลาที่ติดตั้งมาให้
  จึงรอเพียร์ที่ไม่ตอบสนองต่อไป
- **`Auto { preferred_versions, legacy_version }`** จะดำเนินการ `initialize` หลังจากได้รับการตอบกลับแบบเลกาซี
  หากไม่สำเร็จ ก็จะส่งคืน `LegacyFallbackFailed` พร้อมข้อผิดพลาดทั้ง
  สองรายการ (บรรทัด 924–937)และจะย้อนกลับไปใช้รุ่นก่อนหน้าด้วย หากเพียร์ไม่ตอบกลับภายใน
  10 วินาที (`DEFAULT_AUTO_DISCOVER_TIMEOUT`บรรทัด 764)จากนั้นจะละเว้น
  การตอบกลับ Discover ที่มาช้า (บรรทัด 939–951)การย้อนกลับไปใช้รุ่นก่อนหน้า `initialize` ใช้
  `legacy_version` หากเป็น `Some`มิฉะนั้นจะใช้ `ClientConfig` รุ่น
  (บรรทัด 926–928 และ 941–943).

รุ่น `ClientConfig` จะตั้งค่าเริ่มต้นเป็น `ProtocolVersion::LATEST`ซึ่งคือ
2026-07-28 (`model.rs`บรรทัด 156–159 และ 176)รุ่นแก้ไขนี้ไม่มี
การจับมือ ดังนั้นการย้อนกลับไปใช้รุ่นก่อนหน้าที่ไม่ได้ปักหมุด `Auto` จะส่ง `initialize` พร้อม
`"protocolVersion": "2026-07-28"`ปักหมุดด้วย
`legacy_version: Some(ProtocolVersion::LATEST_WITH_INITIALIZE)` (2025-11-25,
`model.rs`บรรทัด 201)ไม่สามารถกำหนดเวลาหมดอายุ 10 วินาทีผ่าน
`serve_with_lifecycle` (บรรทัด 862).

### การเลือกที่วัดผลได้

เราเรียกใช้ทุกโหมดกับเพียร์ที่ตรึงไว้ของบทเรียน โดยใช้ `lifecycle`
ตัวอย่างใน
[โซลูชันคอร์แบบไร้สถานะของ Rust](../../17-stateless-core/solution/rust/README.md).
ห้าแถวแรกใช้ `legacy_peer.py --discover-error <reply>`ส่วนแถว HTTP
ใช้ `http_peer.py --discover-status <status>`วันที่คือรุ่นแก้ไขที่
รายงาน ส่วนค่าอื่นคือ `peer_info().protocol_version` ข้อผิดพลาดขณะเริ่มต้น
ให้ผลเหมือนกันทั้งแบบปักหมุดและไม่ปักหมุด `Auto` การตอบกลับจากเพียร์
`legacy_version`.

| ไม่มีผลลัพธ์หลัง 20 วินาที | `Initialize` | `Discover` | `Auto` |
| --- | --- | --- | --- |
| `method-not-found` | 2025-11-25 | `-32601` | 2025-11-25 |
| `invalid-params` | 2025-11-25 | `-32602` | 2025-11-25 |
| `implementation-defined` | 2025-11-25 | `-32000` | 2025-11-25 |
| `empty-result` | 2025-11-25 | `ExpectedInitResult` | `ExpectedInitResult` |
| `silent` | 2025-11-25 | 2025-11-25 หลัง 10 วินาที | HTTP 400 เนื้อหาว่างเปล่า |
| HTTP 401 | 2025-11-25 | `-32600` | 2025-11-25 |
| HTTP 403 | 2025-11-25 | `AuthRequired` | `AuthRequired` |
| เซิร์ฟเวอร์ Rust 17 | 2025-11-25 | `InsufficientScope` | `InsufficientScope` |
| `modern_peer.py` | 2025-11-25 | 2026-07-28 | 2026-07-28 |
| การปักหมุดมีผลต่อข้อมูลที่ส่งผ่านสาย ไม่ใช่ตารางนี้ เมื่อย้อนกลับไปใช้รุ่นก่อนหน้า แบบไม่ปักหมุด | `-32022` | 2026-07-28 | 2026-07-28 |

จะส่ง `Auto`
พร้อม `initialize` ส่วนแบบปักหมุด `"protocolVersion": "2026-07-28"`จะส่ง `Auto`
2025-11-25

ความหมายสำหรับไคลเอ็นต์ของคุณ:

- `Auto` จะดาวน์เกรดเมื่อพบข้อผิดพลาดที่ดูเหมือนเป็นแบบเลกาซี รวมถึง `-32602` และ
  `-32000`รวมถึงเมื่อเพียร์ตอบช้า หลังเริ่มต้นระบบแล้ว ให้ตรวจสอบ
  `peer_info().protocol_version` และบันทึกหรือปฏิเสธการดาวน์เกรด
- `Auto` จะไม่ดาวน์เกรดเมื่อได้รับ HTTP 401 หรือ 403 ดังนั้นระบบหน้าด่านตรวจสอบสิทธิ์จึงไม่สามารถบังคับให้ใช้
  การจับมือแบบเลกาซีได้
- `Discover` จะไม่ดาวน์เกรด แต่จะไม่หมดเวลาหากเพียร์ไม่ตอบสนอง
  ห่อ `serve_with_lifecycle` ไว้ใน `tokio::time::timeout`.
- ไคลเอ็นต์ `Initialize` ไม่สามารถเชื่อมต่อกับเซิร์ฟเวอร์ที่รองรับเฉพาะ 2026-07-28 ได้

## ไคลเอ็นต์ HTTP ของ Rust ที่มีอยู่ใช้ Discover

[`calculator-httpclient`](../../../../../03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient/src/main.rs)
ในบทเรียน 06 เรียก `serve_with_lifecycle` ด้วย
`ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`
ผ่าน `StreamableHttpClientTransport` (บรรทัด 20–27)โดยจะแสดงรุ่นแก้ไขที่เลือก
จาก `peer_info()` (บรรทัด 32 และ 40)ส่วนการเรียก
`with_protocol_version(V_2026_07_28)` ของไคลเอ็นต์ (บรรทัด 14–18) ไม่มีผลต่อการเลือกของ
Discover

เนื่องจากไม่มีการย้อนกลับไปใช้รุ่นก่อนหน้า จึงล้มเหลวกับเพียร์แบบเลกาซีทุกตัว เมื่อใช้กับ
`http_peer.py`จะออกจากโปรแกรมพร้อม `-32600` สำหรับ 400 ที่เนื้อหาว่างเปล่า `AuthRequired` สำหรับ
401 และ `InsufficientScope` สำหรับ 403 การทดสอบควันตรวจสอบว่า
คำขอเป็น `server/discover`, `tools/list`จากนั้น `tools/call`และ
`Mcp-Method`, `Mcp-Protocol-Version: 2026-07-28`สำหรับแต่ละคำขอเป็น `_meta`และไม่มี
`Mcp-Session-Id`.

## ประเภทการตอบสนองที่รองรับ MRTR

- **เซิร์ฟเวอร์.** `ServerHandler::call_tool` ส่งคืน `CallToolResponse`ไม่ใช่
  `CallToolResult` (`handler/server.rs`บรรทัด 639). `get_prompt` และ
  `read_resource` ส่งคืน `GetPromptResponse` และ `ReadResourceResponse`
  (บรรทัด 511 และ 553). `CallToolResponse` คือ `Complete`, `InputRequired`หรือ
  `Task` (`model/mrtr.rs`บรรทัด 105–113)และ `CallToolResult` แปลงด้วย
  `.into()` (บรรทัด 115)rmcp ส่ง `input_required` เฉพาะให้เพียร์ 2026-07-28
  (`handler/server.rs`บรรทัด 86–113).
- **ไคลเอ็นต์.** `RunningService::call_tool` ตอบกลับ `input_required` รอบ
  ผ่าน `ClientHandler`สูงสุด `DEFAULT_MRTR_MAX_ROUNDS` (10)รอบ และ
  ส่งคืน `CallToolResult` (`service/client.rs`สุดท้าย บรรทัด 2417;
  `model/mrtr.rs`บรรทัด 53). `Peer::call_tool` ส่งหนึ่งรอบและถือว่าการตอบกลับแบบ
  MRTR หรือ task เป็นสิ่งที่ไม่คาดคิด (บรรทัด 1832)หากต้องการตรวจสอบการตอบกลับดิบ ให้ใช้
  `call_tool_once` (บรรทัด 1583).

เซิร์ฟเวอร์บทเรียน 17 ส่งคืนเฉพาะ `Complete` ผลลัพธ์เท่านั้น ไม่ได้ทดสอบ
`InputRequired` หรือ `Task`.

## เก็บสถานะไว้นอกตัวจัดการคำขอแต่ละรายการ

บันทึกประจำรุ่น rmcp-v3.0.0 ระบุว่า “RMCP สร้างตัวจัดการใหม่สำหรับแต่ละ
คำขอ ดังนั้นสถานะถาวรจึงต้องอยู่ภายนอกตัวจัดการ” ส่วน
`StreamableHttpServerConfig` เอกสารเสริมระบุว่าคำขอ 2026-07-28 “จะถูก
ประมวลผลแบบไร้สถานะเสมอ” ไม่ว่าการตั้งค่าเซสชันเลกาซีจะเป็นอย่างไร
(`transport/streamable_http_server/tower.rs`บรรทัด 227–230).

เซิร์ฟเวอร์บทเรียน 17 เก็บตะกร้าสินค้าไว้ใน `Store` (ซึ่งเป็น
`Arc<Mutex<HashMap>>`) และทำสำเนาไปไว้ในตัวจัดการแต่ละรายการในโรงงานบริการ
(`replica_app` ใน
[`src/lib.rs`](../../../../../03-GettingStarted/17-stateless-core/solution/rust/src/lib.rs)):

```rust
let service = StreamableHttpService::new(
    move || Ok(BasketServer::new(store.clone(), replica)),
    LocalSessionManager::default().into(),
    config,
);
```

แฮนเดิลแต่ละตัวผูกกับผู้เรียกที่สร้างแฮนเดิลนั้น ดังนั้นไคลเอ็นต์ที่ย้าย
ระหว่างเรพลิกาจะยังคงใช้ตะกร้าของตนได้ และผู้เรียกรายอื่นก็ใช้ตะกร้านั้นไม่ได้

## ระดับและส่วนขยาย

Rust อยู่ในระดับ Tier 1 ตาม [รายการ SDK](https://modelcontextprotocol.io/docs/sdk).
หน้า [ระดับของ SDK](https://modelcontextprotocol.io/community/sdk-tiers)
ระบุว่า SDK ระดับ Tier 1 “ใช้คุณลักษณะที่ไม่ใช่คุณลักษณะทดลองได้ครบทุกอย่าง” และ
“ส่วนขยายของโพรโทคอล (เช่น Tasks และ MCP Apps) ไม่ใช่ข้อกำหนดสำหรับระดับ
ใด ๆ” rmcp 3.12.1 มีประเภทข้อมูลสำหรับ `io.modelcontextprotocol/tasks`
ส่วนขยายนี้ แต่บทเรียนนี้ไม่ได้ทดสอบ อย่าอ้างว่าการ์ดนี้ยืนยันการรองรับส่วนขยายของ Rust
จากการ์ดนี้

## ทำแบบฝึกหัดกับเพียร์รุ่นเก่า

แบบฝึกหัด [เพียร์รุ่นเก่าของ Rust](../solution/rust/README.md) ใช้การทดสอบ
เพียร์รุ่นเก่า/และเพียร์สมัยใหม่ของบทเรียนกับเพียร์ Python ที่ตรึงไว้ จาก
`03-GettingStarted\20-migrate-legacy-peer\solution\rust`ให้เรียกใช้
`cargo test --locked` แล้วคาดว่าจะผ่านการทดสอบ 13 รายการในไบนารี 4 ตัว

การทดสอบยืนยันตารางการเลือกที่วัดผลได้ และเพิ่มเติมว่า:

- **`Discover`** ส่งคืนข้อผิดพลาดของเพียร์แบบเลกาซีหลังจากส่งเพียง
  `server/discover`เท่านั้น จึงไม่มีการดาวน์เกรดอย่างเงียบ ๆ
- **`Auto`** ส่ง `initialize` และเลือก 2025-11-25 สำหรับ `-32601`,
  `-32602`, `-32000`, การตอบกลับ HTTP 400 ที่ไม่มีเนื้อหา และการเงียบไป 10 วินาที นอกจากนี้ยัง
  เปลี่ยนไปใช้ `-32010` จากโพรบ เมื่อต้องสื่อสารกับเพียร์สมัยใหม่ที่เข้มงวด การดำเนินการนั้น
  ลงเอย `LegacyFallbackFailed` ด้วยข้อผิดพลาดทั้งสองรายการ
- หลังจาก `Auto` เปลี่ยนไปใช้ `initialize` ไม่มีการกำหนดเวลาหมดอายุ ดังนั้นให้ครอบการเริ่มต้นด้วย
  `tokio::time::timeout` ในทั้งสองโหมด
- rmcp ไม่ตรวจสอบความถูกต้อง `structuredContent` เทียบกับ `outputSchema` บน
  ไคลเอนต์ ดังนั้น `try_tool` ของแบบฝึกหัดจึงตรวจสอบ

## เรียกใช้การตรวจสอบความสอดคล้อง

ใช้ Rust 1.100.1 และ Python 3.13.17 ร่วมกับ `mcp==2.3.0`. จาก
`03-GettingStarted\17-stateless-core\solution\rust`:

```powershell
cargo build --locked
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
```

คาดหวัง:

- **Cargo:** `4 passed` (การทดสอบยูนิต) และ `2 passed` (`tests/wire.rs`).
- **การทดสอบโปรโตคอล:** `Ran 5 tests` และ `OK`.
- **การทดสอบทรานสคริปต์:** `Ran 1 test` และ `OK`. การทดสอบจะเล่นซ้ำทั้งเก้าขั้นตอน
  ของทรานสคริปต์การสื่อสารที่ใช้ร่วมกัน

หากต้องการสร้างแถวหนึ่งในตารางการเลือกขึ้นมา ให้เรียกใช้ `lifecycle` ตัวอย่างโดยใช้
โหมด (`initialize`, `discover`, `auto`, หรือ `auto-pinned`) และเพียร์:

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  python ..\..\..\20-migrate-legacy-peer\solution\python\legacy_peer.py `
  --discover-error invalid-params
```

คาดหวัง `CONNECTED after 0.2s: protocol 2025-11-25; tools/list -> Ok(1)`. เมื่อใช้
`discover`, คาดหวัง `ERROR after 0.1s: JSON-RPC error: -32602: Invalid request
parameters` และรหัสออก 1 ระยะเวลาอาจแตกต่างกัน

สำหรับเพียร์ HTTP ให้เริ่ม `http_peer.py` ในเทอร์มินัลหนึ่ง โดยจะแสดง
`Serving http://127.0.0.1:<port>/mcp`. ในเทอร์มินัลที่สอง ให้ส่ง URL นั้น:

```powershell
python ..\..\..\20-migrate-legacy-peer\solution\python\http_peer.py `
  --discover-status 400
```

```powershell
cargo run --locked --quiet --example lifecycle -- auto `
  http http://127.0.0.1:<port>/mcp
```

หากต้องการเรียกใช้การทดสอบ smoke test ของไคลเอนต์ lesson 06 ให้เริ่มจาก
`03-GettingStarted\06-http-streaming\solution\rust\calculator-httpclient`:

```powershell
cargo test --locked
```

คาดหวัง `1 passed` จาก `tests/smoke.rs`.

การตรวจสอบเหล่านี้ครอบคลุมการค้นพบ ซองข้อมูลของแต่ละคำขอ และข้อผิดพลาดเกี่ยวกับเวอร์ชัน
คำใบ้แคชที่ใช้ลำดับเครื่องมือแบบตายตัว และแฮนเดิลที่ผูกกับผู้เรียกตลอดสอง
เรพลิกา รวมถึงการเลือกวงจรชีวิตเมื่อเทียบกับเพียร์ที่ถูกตรึงไว้ แต่ไม่ได้ครอบคลุม
MRTR `input_required` รอบ `subscriptions/listen`ทรัพยากร หรือ
ส่วนขยายใดๆ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
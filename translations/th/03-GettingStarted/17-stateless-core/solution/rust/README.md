# แกนหลักแบบไร้สถานะใน Rust

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียนรู้การค้นพบ เมทาดาทาต่อการเรียกใช้ แฮนเดิลแบบชัดเจน และการจำลอง
การอนุญาตด้วย Rust SDK อย่างเป็นทางการ (`rmcp`). อ่าน
[บทเรียนและคำเตือนเกี่ยวกับข้อมูลระบุตัวตนที่ใช้เฉพาะในเครื่อง](../../README.md) ก่อนเรียกใช้ HTTP
โหมด พอร์ตนี้มีเครื่องมือ ลักษณะการทำงานบนสายสัญญาณ และการทดสอบเหมือนกับพอร์ต Python,
TypeScript และ C# โซลูชัน

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Rust 1.100.1 (รุ่นปี 2024 `rust-version = "1.100"`). crate นี้กำหนดเวอร์ชัน
`rmcp = "=3.12.1"`; `Cargo.lock` ไว้ในระบบควบคุมเวอร์ชัน ดังนั้นให้ส่ง `--locked`ทุกครั้ง ใน
ไดเรกทอรีนี้:

```powershell
cargo build --locked
```

สร้างก่อนเรียกใช้ไคลเอ็นต์: โปรแกรมจะเริ่มไบนารีที่อยู่ในไดเรกทอรีระดับเดียวกัน `server` จาก
โฟลเดอร์เดียวกัน Python 3.13.17 พร้อม `target` จำเป็นสำหรับ `mcp==2.3.0` เท่านั้น
การทดสอบโปรโตคอลที่ใช้ร่วมกันใน [ยืนยัน](#verify).

## เรียกใช้

```powershell
cargo run --locked --quiet --bin client
```

ผลลัพธ์ที่คาดไว้:

```text
Selected 2026-07-28 with server/discover
Unsupported version rejected: -32022
Discovered 2026-07-28: complete
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

สำหรับ HTTP ให้เปิดเซิร์ฟเวอร์นี้ทิ้งไว้ โดยจะแสดง
`{"url":"http://127.0.0.1:8017/mcp"}`; ส่ง `--port 0` เพื่อใช้พอร์ตชั่วคราว

```powershell
cargo run --locked --quiet --bin server -- --http
```

ในเทอร์มินัลอีกหน้าต่างหนึ่ง:

```powershell
cargo run --locked --quiet --bin client -- --url http://127.0.0.1:8017/mcp
```

คาดว่าจะได้บรรทัดเดียวกัน ยกเว้นว่า `Created on A; continued on B` (ลำดับอาจ
สลับกัน)หยุดเซิร์ฟเวอร์ด้วย Ctrl+C

## ยืนยัน

เรียกใช้คำสั่งเหล่านี้จากโฟลเดอร์นี้หลังจาก `cargo build --locked`แล้ว บน macOS หรือ Linux
ให้ใช้ `target/debug/server`.

```powershell
cargo test --locked
python -W error ..\..\test_protocol.py -- target\debug\server
python -W error ..\..\test_transcript.py -- target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/list target\debug\server
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern `
  --transport stdio --method tools/call --tool-name create_basket `
  target\debug\server
```

คาดว่าจะได้ `4 passed` (การทดสอบหน่วย) และ `2 passed` (`tests/wire.rs`) จาก Cargo, การทดสอบโปรโตคอลที่ผ่านห้ารายการ
การทดสอบทรานสคริปต์ที่ผ่านหนึ่งรายการ (ขั้นตอนบนสายสัญญาณเก้าขั้น)และ
เครื่องมือที่แสดงรายการไว้ ผลลัพธ์ `tools/call` มี `basket_id` และ
`"replica": "stdio"`.

กำหนดให้ชุดทดสอบ Python ใช้ไบนารีที่สร้างแล้ว ไม่ใช่ `cargo run`. แต่ละชุดทดสอบ
รอการตอบกลับครั้งละ 15 วินาที และการคอมไพล์ครั้งแรกที่ช้า `cargo run` จะถูกนับรวมใน
เวลารอนั้นด้วย

## สิ่งที่ rmcp ทำและไม่ได้ทำในที่นี้

rmcp 3.12.1 มีความสามารถต่อไปนี้ให้โดยไม่ต้องเพิ่มโค้ดใด ๆ ในตัวอย่างนี้:

- `server/discover` และการตรวจสอบ `_meta` ต่อคำขอ เวอร์ชันที่ไม่รองรับ
  จะส่งกลับ `-32022`; หากไม่มีเมทาดาทา จะส่งกลับ `-32602`
  (`crates/rmcp/src/handler/server.rs`, `validate_request_meta`).
- `resultType: "complete"`ฟิลด์คำใบ้แคช และ `Mcp-Method`/`Mcp-Name`
  การตรวจสอบส่วนหัว (`-32020`).
- วงจรการทำงานของไคลเอ็นต์ เมทาดาทาต่อคำขอ รอบ MRTR ใน
  `RunningService::call_tool`และส่วนหัว HTTP มาตรฐาน
- Loopback `Host` และ `Origin` การตรวจสอบ; ยอมรับเฉพาะ `localhost` และ `127.0.0.1` ต้นทาง
  ที่ใช้ HTTP เท่านั้น

ตัวอย่างนี้ใช้งานสิ่งต่อไปนี้:

- **ลำดับเครื่องมือ.** `ToolRouter::list_all()` จัดเรียงเครื่องมือตามชื่อ
  (`handler/server/router/tool.rs`), ดังนั้น `list_tools` จึงเขียนขึ้นเองเพื่อให้
  `create_basket` มาก่อน `add_document`. โดยกำหนด `ttlMs: 0` และ
  `cacheScope: "private"`.
- **การ `1900-01-01` ตรวจสอบแบบเจาะจง.** เมื่อใช้ STDIO ไคลเอ็นต์จะแทนที่
  `_meta` สำหรับคำขอหนึ่งรายการด้วย `PeerRequestOptions::with_meta`. เมื่อใช้ HTTP จะ
  ส่ง POST ดิบ: ทรานสปอร์ตของ SDK จะเพิ่ม `Mcp-Method` เฉพาะสำหรับ
  2026-07-28 หรือใหม่กว่า (`transport/streamable_http_client.rs`,
  `build_request_headers`).
- **ข้อมูลระบุตัวตน เรพลิกา และเกตเวย์.** มิดเดิลแวร์ axum บังคับใช้
  โทเค็นสำหรับการสอนและยอมรับเฉพาะ Origins ที่เป็น loopback เท่านั้น rmcp จะคัดลอกคำขอ HTTP
  `Parts` ไปยังบริบทของคำขอ ซึ่งเป็นวิธีที่ตัวจัดการใช้อ่านผู้เรียก
  เรพลิกาทั้งสองตัวและเกตเวย์แบบวนรอบเป็น axum ไม่ใช่ rmcp
- **แฮนเดิล.** ที่เก็บข้อมูล แฮนเดิลสุ่มขนาด 24 ไบต์ การหมดอายุห้านาที และ
  ขีดจำกัด 100 ตะกร้า อยู่ใน `Store`และใช้ร่วมกันผ่าน `Arc`.

ตัวอย่างนี้ไม่เปิดเผยทรัพยากร จึงไม่ได้ตรวจสอบว่า `resources/read`
ส่งกลับ `-32602` เมื่อไม่พบทรัพยากรหรือไม่ และยังไม่ได้ทดสอบผลลัพธ์ MRTR
`input_required` ด้วย `subscriptions/listen`หรือส่วนขยาย Tasks โดย rmcp
มีชนิดข้อมูลสำหรับทั้งหมดนี้ แต่บทเรียนนี้ไม่ได้ตรวจสอบการทำงานเหล่านั้น

### หมายเหตุเกี่ยวกับทูลเชน Windows GNU

เราตรวจสอบความถูกต้องด้วย `x86_64-pc-windows-gnu`เนื่องจากทูลเชน MSVC ต้องใช้
Visual Studio Build Tools หากใช้ทูลเชน GNU:

- ดีเพนเดนซี `windows-link` ต้องใช้ `dlltool`, ซึ่งจำเป็นต้องใช้แอสเซมเบลอร์
  (`as.exe`) ที่ทูลเชน Rust GNU ไม่ได้มาพร้อมด้วย ส่วน
  `dlltool` ของทูลเชน `as` จะทำงานจากโฟลเดอร์ของตัวเอง ไม่ใช่จาก `PATH`ดังนั้นให้คัดลอก MinGW-w64
  binutils `as.exe` (และ DLL มาไว้ข้าง ๆ) ใน
  `<toolchain>\lib\rustlib\x86_64-pc-windows-gnu\bin\self-contained`. การเรียกใช้อีกครั้ง
  ซึ่งวาง `as.exe` ไว้บน `PATH` ล้มเหลวด้วยข้อผิดพลาด `CreateProcess`.
- MinGW `dlltool` ทำงานล้มเหลวเมื่อเส้นทางยาวเกิน 260 อักขระ หากการสร้าง
  แจ้งว่า `Can't open def file`ให้กำหนด `CARGO_TARGET_DIR`ที่สั้น เช่น
  `C:\t`. จากนั้นไบนารีจะอยู่ที่นั่นแทนที่จะอยู่ใน `target\debug`.

ขั้นตอนเหล่านี้ใช้กับทูลเชน Windows GNU เท่านั้น ไม่มีการเรียกใช้บิลด์บน Linux, macOS และ MSVC
สำหรับตัวอย่างนี้

## ความแตกต่างในการย้ายระบบ

รายการต่อไปนี้คือการเปลี่ยนแปลงจากเซิร์ฟเวอร์และไคลเอ็นต์ rmcp 2.x ในยุค 2025-11-25 มาเป็นตัวอย่าง
2026-07-28 นี้ rmcp 3.0.0 เป็นรุ่นแรกที่รองรับ 2026-07-28

- **การเริ่มต้นไคลเอ็นต์.** ใน rmcp 2.x, `client_config.serve(transport)` จะทำงาน
  `initialize`แล้วตามด้วย `notifications/initialized`. ไคลเอ็นต์นี้เรียก
  `serve_with_lifecycle` พร้อมกับ
  `ClientLifecycleMode::Discover { preferred_versions: vec![V_2026_07_28] }`.
  จากนั้นส่ง `server/discover` และเลือกเวอร์ชันที่ต้องการเป็นอันดับแรกจากรายการที่
  เซิร์ฟเวอร์ระบุไว้
- **การจับมือ.** เซสชัน 2025-11-25 จะเจรจาต่อรองเพียงครั้งเดียว ส่วน 2026-07-28 ไม่มี
  การจับมือ เซิร์ฟเวอร์นี้ระบุเฉพาะ 2026-07-28 ดังนั้น rmcp จะปฏิเสธ
  `initialize` แบบเก่าด้วย `-32022`.
- **เมทาดาทาคำขอ.** ใน 2025-11-25 เซสชันจะมีเวอร์ชันและ
  ความสามารถติดมาด้วย แต่ตอนนี้ทุกคำขอจะมี `_meta` พร้อมกับเวอร์ชันโปรโตคอล
  ข้อมูลไคลเอ็นต์ และความสามารถของไคลเอ็นต์ เซิร์ฟเวอร์จะปฏิเสธ
  เวอร์ชัน (`-32022`) ที่ไม่รองรับหรือไม่มีฟิลด์ที่จำเป็น (`-32602`).
- **HTTP.** เซิร์ฟเวอร์ 2025-11-25 ใช้ `Mcp-Session-Id`, สตรีม GET และ
  `with_stateful_mode`. เซิร์ฟเวอร์นี้ไม่ส่งส่วนหัวเซสชัน แต่ใช้
  `with_legacy_session_mode(false)` (ซึ่งเปลี่ยนชื่อมาจาก `with_stateful_mode`) และ
  `with_stateless_protocol_metadata_required(true)`.
- **สถานะเซิร์ฟเวอร์.** สถานะของตัวจัดการเคยคงอยู่ตลอดเซสชัน แต่เมื่อใช้ HTTP ตอนนี้ rmcp
  จะสร้างตัวจัดการใหม่ทุกคำขอ ดังนั้นที่เก็บตะกร้าจึงอยู่ภายนอก
  ตัวจัดการ
- **ผลลัพธ์เครื่องมือ.** `call_tool` เคยส่งกลับ `CallToolResult`. ตอนนี้จะ
  ส่งกลับผลลัพธ์ที่รองรับ MRTR `CallToolResponse`; `.into()` แปลง
  `CallToolResult`.
- **นโยบายเวอร์ชัน.** เวอร์ชันที่ใช้เคยเป็นค่าโดยปริยาย แต่ตอนนี้
  `supported_protocol_versions()` และ `get_info().with_protocol_version(...)`
  ระบุว่าเป็น 2026-07-28 ไคลเอ็นต์ใช้ `Discover`แทนที่จะใช้ `Auto`, ดังนั้นเพียร์รุ่นเก่า
  จะถือเป็นข้อผิดพลาด ไม่ใช่การลดระดับแบบเงียบ ๆ

สำหรับข้อมูลเกี่ยวกับวิธีที่ `Discover` และ `Auto` เลือกโปรโตคอล โปรดดู
[การ์ดการย้ายระบบ Rust](../../../20-migrate-legacy-peer/cards/rust.md). หากต้องการ
เปรียบเทียบโหมดต่าง ๆ ด้วยตนเอง ให้เรียกใช้ `lifecycle` ตัวอย่างกับเพียร์:

```powershell
cargo run --locked --quiet --example lifecycle -- discover target\debug\server
```

คาดว่าจะได้ `CONNECTED after ...: protocol 2026-07-28; tools/list -> Ok(2)`. ส่วน
โหมดต่าง ๆ คือ `initialize`, `discover`, `auto`และ `auto-pinned`. สำหรับเพียร์ HTTP
ให้ส่ง `http <url>` แทนคำสั่ง

แหล่งข้อมูล:

- [บันทึกประจำรุ่น rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0)
  และ [คู่มือการย้ายระบบ RMCP 3.0](https://github.com/modelcontextprotocol/rust-sdk/discussions/969)
- [รุ่น rmcp-v3.12.1](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1)
  และ [บันทึกการเปลี่ยนแปลง](https://github.com/modelcontextprotocol/rust-sdk/blob/rmcp-v3.12.1/crates/rmcp/CHANGELOG.md)
- บันทึกการเปลี่ยนแปลงข้อกำหนด [บันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog),
  [วงจรการทำงาน](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  และ [ทรานสปอร์ต Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# แบบฝึกหัดเพียร์รุ่นเก่าใน Rust

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

โปรเจกต์ Cargo นี้เรียกใช้แบบฝึกหัดเพียร์รุ่นเก่าของบทเรียน/และเพียร์รุ่นใหม่ โดยใช้
SDK ทางการของ Rust `rmcp` เวอร์ชัน 3.12.1 การทดสอบเริ่มเพียร์ Python ที่ตรึงเวอร์ชันไว้ใน
[`../python`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python)เชื่อมต่อด้วยโหมด lifecycle ของ rmcp แต่ละแบบ และบันทึก
ข้อความ JSON-RPC ทุกข้อความ ซึ่งพิสูจน์ได้ว่าใช้ revision ใด ป้องกันการ
ลดระดับแบบเงียบ ๆ และรายงานฟีเจอร์ที่ไม่รองรับแตกต่างจากกรณีที่ทำงานล้มเหลว
อ่าน [บทเรียน](../../README.md) และ
[การ์ดการย้ายระบบ Rust](../../cards/rust.md) ก่อน

## ข้อกำหนดเบื้องต้น

- Rust 1.100.1 (edition 2024 `rust-version = "1.100"`)โดย crate นี้กำหนดเวอร์ชัน
  `rmcp = "=3.12.1"`และมีการ commit ไว้ ดังนั้นให้ระบุ `Cargo.lock` ทุกครั้ง
  `--locked`.
- Python 3.13 บน `PATH` เป็น `python`เพียร์ใช้เฉพาะไลบรารีมาตรฐาน
  จึงไม่ต้องติดตั้งอะไร หากต้องการใช้ interpreter อื่น ให้ตั้งค่า `PYTHON`
  ตัวแปรสภาพแวดล้อมเป็นพาธของ interpreter นั้น

การทดสอบ HTTP ใช้ transport reqwest ของ rmcp โดยไม่มี TLS ดังนั้นการ build จึงไม่
จำเป็นต้องใช้คอมไพเลอร์ C สำหรับ toolchain Windows GNU ให้ทำตาม
[หมายเหตุเกี่ยวกับ toolchain Windows GNU](../../../17-stateless-core/solution/rust/README.md#windows-gnu-toolchain-notes)
จากบทเรียนที่ 17

## เรียกใช้การทดสอบ

จากโฟลเดอร์นี้:

```powershell
cargo test --locked
```

คาดว่าจะเห็นผลลัพธ์สี่บรรทัด หนึ่งบรรทัดต่อไบนารีทดสอบ:

```text
test result: ok. 2 passed; 0 failed; ... (src\lib.rs unit tests)
test result: ok. 2 passed; 0 failed; ... (tests\http.rs)
test result: ok. 4 passed; 0 failed; ... (tests\outcomes.rs)
test result: ok. 5 passed; 0 failed; ... (tests\selection.rs)
```

`tests\selection.rs` ใช้เวลาประมาณ 13 วินาที เพราะ `Auto` รอ 10 วินาที
สำหรับเพียร์ที่เงียบก่อนจะ fallback การเริ่มทำงานแต่ละครั้งมีการจำกัดเวลา
ดังนั้นเพียร์ที่มีปัญหาจะทำให้การทดสอบล้มเหลวแทนที่จะค้าง

## สิ่งที่อยู่ในโปรเจกต์

- [`src/lib.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/src/lib.rs) มี helper ต่าง ๆ ซึ่งจำลองรูปแบบของ
  [`probe_client.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/probe_client.py):
  - `Recording` ครอบ transport ของไคลเอ็นต์ rmcp ทุกชนิดและเขียนแต่ละข้อความลงใน
    `Trace`โดยมีรูปแบบเดียวกัน `{"dir", "message"}` กับ trace ของ Python
  - `connect` เรียกใช้ `serve_with_lifecycle` ภายใน `tokio::time::timeout`.
  - `refuse_downgrade` จะล้มเหลวเว้นแต่ rmcp จะเลือก 2026-07-28
  - `prove_revision` และ `require_modern` ระบุจาก trace เพียงอย่างเดียวได้ว่า
    ใช้ revision ใด
  - `try_tool` และ `try_resources` ส่งกลับ `ok`, `unsupported`หรือ `failed`.
  - `check_output` ตรวจสอบ `structuredContent` กับ
    `outputSchema`ของเครื่องมือ ครอบคลุม `type`, `properties`, `required`และ `items`,
    ซึ่งเพียงพอสำหรับเครื่องมือในบทเรียนนี้ ในระบบใช้งานจริง ให้ใช้ตัวตรวจสอบ JSON Schema แบบเต็ม
    แทน
- [`tests/selection.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/selection.rs) ครอบคลุมวิธีที่ `Discover` และ `Auto`
  เลือก revision
- [`tests/http.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/http.rs) ครอบคลุมการตอบกลับแบบ Streamable HTTP
- [`tests/outcomes.rs`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/rust/tests/outcomes.rs) ครอบคลุมผลลัพธ์ที่ไม่รองรับและล้มเหลว
  รวมถึง schema ของเอาต์พุต

เพียร์มีดังนี้:

| เพียร์ | ลักษณะการทำงาน |
| --- | --- |
| `auth_error_peer.py` ที่มี `WEATHER_TOKEN=let-me-in` | เซิร์ฟเวอร์ 2026-07-28 แบบเข้มงวด ปฏิเสธ `initialize` ที่ไม่มี `-32022`หากไม่มี token `get_forecast` จะส่งกลับ `-32010`. |
| `legacy_peer.py --discover-error <reply>` | เซิร์ฟเวอร์ 2025-11-25 ที่ตรึงเวอร์ชันไว้ โดยมีเพียงความสามารถ `tools` นี้ `<reply>` กำหนดวิธีตอบกลับ `server/discover`. |
| `broken_peer.py --mode silent` | อ่านคำขอแต่ไม่ตอบกลับ |
| `http_peer.py --discover-status <status>` | เซิร์ฟเวอร์ Streamable HTTP 2025-11-25 ที่ตรึงเวอร์ชันไว้ ซึ่งตอบกลับ `server/discover` ด้วย `<status>`. |

## การทดสอบแต่ละรายการพิสูจน์อะไร

| การทดสอบ | สิ่งที่พิสูจน์ | กฎของข้อกำหนด |
| --- | --- | --- |
| `discover_runs_2026_07_28_against_a_modern_peer` | `Discover` เลือก 2026-07-28 การสื่อสารบน wire เป็น `server/discover`, `tools/list`, `tools/call`โดยไม่มี `initialize`. `get_forecast` ส่งกลับ `structuredContent` ที่ตรงกับ `outputSchema`และ `require_modern` ยอมรับ trace | ไคลเอ็นต์ที่รองรับทั้งสองยุค "**ควร** ตรวจสอบด้วย `server/discover` ก่อนส่งคำขออื่นใด" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `auto_falls_back_where_discover_fails_loudly` | เมื่อใช้กับ `-32601`, `-32602`และ `-32000`, `Discover` ส่งกลับข้อผิดพลาดของเพียร์หลังจากส่งเพียง `server/discover`. `Auto` ส่ง `initialize` ที่ 2025-11-25 แล้วเลือก 2025-11-25 และ `refuse_downgrade` ตรวจจับได้ ผลลัพธ์จาก `{}` จะหยุดการทำงานทั้งสองโหมดด้วย `ExpectedInitResult`เมื่อใช้กับเพียร์รุ่นใหม่ `Auto` ก็เลือก 2026-07-28 ด้วย | "การ fallback **ต้องไม่** ผูกกับรหัสข้อผิดพลาดใดรหัสหนึ่งโดยเฉพาะ" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ไคลเอ็นต์ที่รองรับเฉพาะรุ่นใหม่เมื่อใช้กับเซิร์ฟเวอร์รุ่นเก่าจะล้มเหลว: "บน stdio ไคลเอ็นต์ **ควร** ส่ง `server/discover` ก่อนเพื่อให้ล้มเหลวอย่างคาดการณ์ได้ จากนั้นไคลเอ็นต์จะแสดงข้อผิดพลาดที่นำไปดำเนินการต่อได้แก่ผู้ใช้" ([การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| `unpinned_auto_asks_initialize_for_2026_07_28` | หากไม่มี `legacy_version`การ fallback จะ `initialize` ร้องขอ 2026-07-28 ซึ่งเป็น `ClientConfig` เวอร์ชัน เพียร์รุ่นเก่ายังคงตอบกลับเป็น 2025-11-25 | พฤติกรรมของ SDK ดู [การ์ด](../../cards/rust.md#how-discover-and-auto-select-a-revision). |
| `require_modern_rejects_a_legacy_trace` | ตัวตรวจสอบ trace ปฏิเสธ trace 2025-11-25 แม้ว่าการเรียกใช้เครื่องมือจะสำเร็จก็ตาม การเรียกที่ล้มเหลว `Discover` ทำให้ได้ trace ที่ยังไม่มีการพิสูจน์ ซึ่งตัวตรวจสอบก็จะปฏิเสธเช่นกัน | ใช้กฎการกำหนดเวอร์ชันเดียวกัน: แสดงข้อผิดพลาดที่นำไปดำเนินการต่อได้ อย่าทำงานต่อไปอย่างเงียบ ๆ |
| `silent_peers_are_bounded` | `Auto` จะ fallback หลังจากไม่มีการตอบกลับเป็นเวลา 10 วินาที `Discover` ไม่ส่งผลลัพธ์กลับเอง ดังนั้นขีดจำกัดเวลาของผู้เรียก (ซึ่งในที่นี้คือ 3 วินาที) จะหยุดการทำงาน หลังจาก `Auto` fallback แล้ว จะรอ `initialize` โดยไม่มีขีดจำกัดเวลาของตัวเอง ดังนั้นเพียร์ที่ไม่ตอบสนองจะถูกหยุดได้ก็ต่อเมื่อถึงขีดจำกัดเวลาของผู้เรียก (ซึ่งในที่นี้คือ 13 วินาที). | เพียร์ที่ "ไม่ตอบสนองภายในเวลาที่เหมาะสม" ถือเป็นเพียร์รุ่นเก่า ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| `http_401_and_403_stop_both_modes_without_a_fallback` | การตอบกลับ 401 หรือ 403 บน `server/discover` จะหยุดการทำงานทั้งสองโหมด พร้อมกับ `WWW-Authenticate` challenge จาก `auth_challenge()`ไม่มีการส่ง `initialize`. | 401 และ 403 มาจาก [การอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ไม่ใช่การกำหนดเวอร์ชัน จึงใช้ยืนยันยุคไม่ได้ (นโยบายของบทเรียน). |
| `http_empty_400_fails_discover_and_lets_auto_fall_back` | rmcp แปลง 400 ที่ไม่มีเนื้อหาเป็น `-32600`. `Discover` ส่งกลับค่านั้น ส่วน `Auto` fallback ไปเป็น 2025-11-25 | ไคลเอ็นต์ที่รองรับทั้งสองยุค "**อาจ** ตรวจหาว่าเซิร์ฟเวอร์ใช้ยุคใด โดยลองส่งคำขอแบบใหม่ก่อน บน `400 Bad Request`ไคลเอ็นต์ **ควร** ตรวจสอบเนื้อหาการตอบกลับก่อน fallback" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). |
| `missing_features_are_unsupported_and_never_sent` | เพียร์รุ่นเก่าไม่มีความสามารถ `resources` และไม่มีเครื่องมือ `get_alerts` ทั้งสองอย่างเป็น `unsupported`และบน wire ไม่มี `resources/list` และมีเพียงหนึ่ง `tools/call`สำหรับ `get_forecast`. | ทั้งสองฝ่าย **ต้อง** "ใช้เฉพาะความสามารถที่เจรจาตกลงกันสำเร็จแล้วเท่านั้น" ([lifecycle 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25/basic/lifecycle#operation)). |
| `a_call_error_is_a_failure_not_a_downgrade` | หากไม่มี token `get_forecast` จะส่งกลับ `-32010`ผลลัพธ์คือ `failed`ไคลเอ็นต์ยังคงใช้ 2026-07-28 และไม่มีการส่ง `initialize`ในทั้งสองโหมด | มีเพียง probe เท่านั้นที่ใช้ตัดสินยุค การเรียกที่ล้มเหลวคือความล้มเหลวในการตรวจสอบ (นโยบายของบทเรียน). |
| `a_guarded_discover_fails_both_modes` | เมื่อเพียร์ปฏิเสธ `server/discover` ด้วย `-32010`, `Discover` จะส่งกลับ `-32010`. `Auto` ถือว่าเป็นเพียร์รุ่นเก่า ส่ง `initialize`และส่งกลับ `LegacyFallbackFailed` ด้วย `-32010` และส่งกลับข้อผิดพลาดของเพียร์แบบเข้มงวด `-32022`. | สิ่งอื่นใดนอกเหนือจากข้อผิดพลาดรุ่นใหม่ที่รู้จัก "บ่งชี้ว่าเป็นเซิร์ฟเวอร์รุ่นเก่า" ([การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). นโยบายของบทเรียนจะไม่ fallback เมื่อเกิดข้อผิดพลาดด้านสิทธิ์ ใน Rust ให้ใช้ `Discover` สำหรับกรณีนั้น |
| `output_that_breaks_the_schema_is_a_failure` | เมื่อมี `--bad-output`ของ rmcp `call_tool` จะส่งกลับค่า `structuredContent` ที่ไม่ถูกต้องในฐานะผลลัพธ์สำเร็จ `try_tool` รายงาน `failed`ในทั้งสองยุค | "เซิร์ฟเวอร์ **ต้อง** แสดงผลลัพธ์แบบมีโครงสร้างที่สอดคล้องกับ schema นี้ ไคลเอ็นต์ **ควร** ตรวจสอบผลลัพธ์แบบมีโครงสร้างกับ schema นี้" ([tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

การทดสอบหน่วยสองรายการใน `src/lib.rs` ตรวจสอบ `check_output` และยืนยันว่า
`prove_revision` ตั้งค่าสถานะคำขอที่ไม่มีเวอร์ชัน 2026-07-28 `_meta` ได้

## สิ่งที่ rmcp ทำและไม่ได้ทำ

เราสังเกตพฤติกรรมเหล่านี้ใน rmcp 3.12.1 ดูบรรทัดต้นฉบับได้ใน
[การ์ดการย้ายระบบ Rust](../../cards/rust.md).

- `Discover` จะไม่ fallback โดยจะส่งกลับข้อผิดพลาดของเพียร์ และไม่มี
  ขีดจำกัดเวลาของตัวเอง
- `Auto` fallback เมื่อเกิดข้อผิดพลาด JSON-RPC ใด ๆ ที่ได้รับจาก probe ยกเว้นข้อผิดพลาดรุ่นใหม่
  เหล่านี้ `-32022`, `-32021`และ `-32020`การทดสอบแสดงพฤติกรรมนี้สำหรับ `-32601`,
  `-32602`, `-32000`, `-32600` (HTTP)และ `-32010`นอกจากนี้ยัง fallback หลังจากไม่มีการตอบกลับเป็นเวลา
  10 วินาที โดยกำหนดเวลานี้ไม่ได้
- หลังจาก `Auto` fallback แล้ว คำขอ `initialize` จะไม่มีขีดจำกัดเวลา ให้ครอบ
  การเริ่มต้นระบบด้วย `tokio::time::timeout` ในทั้งสองโหมด
- ผลลัพธ์สำเร็จที่ไม่ใช่ `DiscoverResult`เช่น `{}`จะหยุดการทำงานทั้งสองโหมด
  ด้วย `ExpectedInitResult`. ตาราง stdio ในบทเรียนจัดให้การตอบกลับนั้นเป็นเพียร์รุ่นเก่า ดังนั้น
  จึง `Auto` ไม่ fallback ในกรณีที่บทเรียนระบุว่าอาจทำได้
- เมื่อใช้ HTTP การตอบกลับ 401 หรือ 403 ยังคงเป็นข้อผิดพลาดของ transport ดังนั้น `Auto` จึงไม่
  ลดระดับ `auth_challenge()` ส่งกลับค่า `WWW-Authenticate` สำหรับทั้งสองกรณี แต่
  มี `is_authorization_required()` เฉพาะ `true` สำหรับ 401 เท่านั้น
- rmcp ไม่ตรวจสอบ `structuredContent` กับ `outputSchema` บน
  ไคลเอ็นต์ ให้ตรวจสอบด้วยตัวเองเช่นเดียวกับที่ `try_tool` ทำ

## ยังไม่ได้ตรวจสอบ

- **แพลตฟอร์มอื่น ๆ.** เรารันการทดสอบเฉพาะบน Windows ด้วย
  `x86_64-pc-windows-gnu` toolchain เท่านั้น ยังไม่ได้
  รันบน Linux, macOS และ MSVC
- **การจัดรูปแบบและ lint.** `rustfmt` และ `clippy` ไม่ได้ติดตั้งใน
  toolchain สำหรับตรวจสอบ ดังนั้น `cargo fmt --check` และ `cargo clippy` จึงไม่ได้
  รัน
- **สิ่งที่ไม่ได้ครอบคลุม.** การทดสอบไม่ได้ทดสอบการ `-32022` ลองใหม่
  `-32020` หรือ `-32021` รอบ MRTR ใน probe `input_required` หรือส่วนขยาย
  ไม่มีเพียร์ที่ตรึงเวอร์ชันไว้ในบทเรียนนี้ที่สร้างการตอบกลับเหล่านั้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
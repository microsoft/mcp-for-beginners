# ย้ายไปใช้ peer รุ่น November และพิสูจน์ว่าใช้โปรโตคอลใด

> บทเรียนนี้มุ่งเน้น [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

การอัปเกรด SDK ไม่ได้บอกว่าการเชื่อมต่อของคุณใช้โปรโตคอลใด
ไคลเอ็นต์ที่สร้างมาสำหรับ 2026-07-28 ก็ยังอาจสื่อสารกับ
เซิร์ฟเวอร์เก่าด้วย 2025-11-25 ได้ โดยไม่มีข้อผิดพลาดเกิดขึ้น ในแล็บนี้ คุณจะตรวจสอบ peer รุ่นเก่าและรุ่นใหม่ แล้วเลือกใช้รุ่นเดือนพฤศจิกายน
เป็นทางเลือกสำรองเฉพาะเมื่อคุณอนุญาต และบันทึก wire trace
เพื่อพิสูจน์ว่ามีการใช้รุ่นใด

ลองนึกภาพการโทรศัพท์ที่คุณเริ่มด้วยการถามว่า “คุณพูด
ภาษาถิ่นใหม่ได้ไหม?” ถ้าอีกฝ่ายตอบด้วยภาษานั้น คุณก็คุยต่อ ถ้าเขาบอกว่า “ได้ แต่มีเฉพาะ
เวอร์ชันเหล่านี้” คุณก็เลือกเวอร์ชันใดเวอร์ชันหนึ่ง แล้วใช้ภาษาถิ่นใหม่ต่อไป ถ้าเขา
งงหรือไม่ตอบ คุณก็เปลี่ยนไปใช้ภาษาถิ่นเก่า แต่ต้องได้รับอนุญาตก่อน
และถ้าเขาบอกว่า “คุณไม่ได้รับอนุญาตให้โทรไปยังหมายเลขนี้” คุณก็
จะไม่เปลี่ยนภาษาถิ่น แต่ไปขออนุญาตก่อน

## วัตถุประสงค์การเรียนรู้

- เปรียบเทียบการเชื่อมต่อ 2025-11-25 กับ 2026-07-28 บน wire
- ตรวจสอบด้วย `server/discover` และจัดการผลลัพธ์ทุกแบบที่ข้อกำหนดระบุไว้
- สร้างไคลเอ็นต์ที่ต้องใช้ 2026-07-28 ให้แสดงข้อผิดพลาดอย่างชัดเจน แทนที่จะลดระดับโปรโตคอล
- อย่าให้ข้อผิดพลาดด้านสิทธิ์อยู่ในตรรกะการเลือกทางเลือกสำรอง
- รายงานฟีเจอร์ที่ไม่รองรับให้แตกต่างจากฟีเจอร์ที่ล้มเหลว
- ค้นหาความแตกต่างในการย้ายระบบสำหรับ Python, TypeScript, C#, Java และ Rust แล้ว
  ตรวจสอบแต่ละภาษาเทียบกับ wire transcript กลางชุดเดียวกัน

## ข้อกำหนดเบื้องต้น

ทำ [คำขอแบบไร้สถานะและแฮนเดิลที่ระบุชัดเจน](../17-stateless-core/README.md)
ให้เสร็จก่อน บทเรียนนี้แนะนำ `server/discover`ต่อคำขอ `_meta`และ wire transcript กลางที่แล็บนี้นำกลับมาใช้
ซ้ำ

| ภาษา | รันไทม์ | SDK ที่ตรึงเวอร์ชัน | คำแนะนำ |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [โซลูชัน Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | `@modelcontextprotocol/client` 2.4.0 | [โซลูชัน TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404 | `ModelContextProtocol` 2.4.1 | [โซลูชัน# C](solution/csharp/README.md) |
| Rust | Rust 1.100.1 | `rmcp` 3.12.1 | [โซลูชัน Rust](solution/rust/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.11 | `io.modelcontextprotocol.sdk:mcp` 2.2.0 | [โซลูชัน Java](solution/java/README.md) |

แล็บนี้ทำงานแบบออฟไลน์ peer ทุกตัวเป็นโปรเซสภายในเครื่อง และไม่จำเป็นต้องใช้ทรัพยากรบนคลาวด์หรือ
ข้อมูลรับรองใด ๆ Python เป็นเส้นทางหลัก และ peer Python ที่ตรึงเวอร์ชันไว้
ใน [`solution/python`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python) รองรับทุกภาษา โซลูชัน TypeScript,
C#, Rust และ Java ใช้ peer ชุดเดียวกัน โดยใช้ SDK ของตนเองและ
บันทึก trace ของตนเอง Java SDK 2.2.0 ไม่มีการเลือกทางเลือกสำรองโดยอัตโนมัติ ดังนั้นโซลูชัน Java
จึงเลือกการลดระดับอย่างชัดเจน แต่ละภาษายังมี
[การ์ดการย้ายระบบ](#language-deltas)ของตนเองด้วย ส่วน Go มีไว้เป็นหมายเหตุอ้างอิงเท่านั้น

## สิ่งที่เปลี่ยนไประหว่างรุ่น

บันทึกการเปลี่ยนแปลง [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
นำ `initialize` การจับมือและเซสชัน (SEP-2575, SEP-2567)ออกไป การเปลี่ยนแปลงต่อไปนี้
คือสิ่งที่คุณสังเกตเห็นได้บน wire:

| | 2025-11-25 (ก่อน) | 2026-07-28 (หลัง) |
| --- | --- | --- |
| การเริ่มต้น | `initialize`, จากนั้น `notifications/initialized` | การตรวจสอบแบบไม่บังคับ `server/discover` probe |
| ตำแหน่งของเวอร์ชัน | อยู่ในการจับมือ หนึ่งครั้งต่อการเชื่อมต่อ | อยู่ใน `_meta` ทุกคำขอ |
| ข้อมูลระบุตัวตนของเซิร์ฟเวอร์ | `serverInfo` อยู่ใน `initialize` ผลลัพธ์ | `io.modelcontextprotocol/serverInfo` อยู่ในผลลัพธ์ `_meta` |
| สถานะ | หนึ่งเซสชันต่อการเชื่อมต่อ (`Mcp-Session-Id` บน HTTP) | ไม่มี แต่ละคำขอทำงานแยกจากกัน ([วงจรชีวิต](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)) |
| ผลลัพธ์ | ออบเจ็กต์ผลลัพธ์ธรรมดา | มี `resultType`เช่น `"complete"` (SEP-2322); ผลลัพธ์แบบรายการยังมี `ttlMs` และ `cacheScope` (SEP-2549) |
| เวอร์ชันไม่ตรงกัน | เซิร์ฟเวอร์เลือกเวอร์ชันในคำตอบ | `-32022` `UnsupportedProtocolVersionError` พร้อมกับ `data.supported` ([การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)) |

ใน Python การเปลี่ยนแปลงฝั่งเซิร์ฟเวอร์มีเพียงเล็กน้อย `MCPServer` แทนที่ `FastMCP`และ
โปรเซสเดียวกันยังคงรับการจับมือจากไคลเอ็นต์รุ่นเก่าได้ นั่นจึงเป็นเหตุผลที่เซิร์ฟเวอร์เดียวกัน
[`modern_peer.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/modern_peer.py)สร้าง trace ทั้งก่อนและหลัง
ที่แสดงด้านล่าง:

```python
from mcp.server import MCPServer

server = MCPServer("modern-weather", version="2.0.0")
```

จุดที่การลดระดับซ่อนอยู่คือการเปลี่ยนแปลงฝั่งไคลเอ็นต์ เลเยอร์ที่สร้างขึ้นเองยังคงใช้
2025-11-25 บน SDK 2.3.0 `Client` ทำ probe โดยปริยาย:

```python
# Before: always 2025-11-25, even on SDK 2.3.0
async with stdio_client(params) as (read, write):
    async with ClientSession(read, write) as session:
        await session.initialize()

# After: probes server/discover first (mode="auto")
async with Client(params) as client:
    print(client.protocol_version)  # 2026-07-28 against modern_peer.py
```

การ์ด [Python](cards/python.md) แสดงทั้งก่อนและหลังอย่างครบถ้วน พร้อมตารางโหมดและ trace ที่บันทึกไว้
เหล่านั้น

## อ่าน wire: ก่อน หลัง และการเลือกทางเลือกสำรอง

นี่คือ transcript ที่มีคำอธิบายประกอบของแล็บ ซึ่งสร้างจาก trace ที่คอมมิตไว้สามรายการ
ใน [`solution/python/traces`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/traces)แต่ละ `→` หรือ `←`
บรรทัดคือข้อความ JSON-RPC หนึ่งข้อความที่ย่อให้กระชับ โดยมี `…` ระบุฟิลด์ที่ถูกตัดออก
`→` หมายถึงไคลเอ็นต์ส่งไปยังเซิร์ฟเวอร์ และ `←` หมายถึงเซิร์ฟเวอร์ส่งไปยังไคลเอ็นต์

```text
# BEFORE: 2025-11-25 (before-2025-11-25.jsonl)
# [1] A handshake opens the connection. The version appears once, in params.
→ {"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"migration-lab","version":"1.0.0"}}}
# [2] The server fixes the version for the whole connection.
← {"jsonrpc":"2.0","id":1,"result":{"capabilities":{…},"protocolVersion":"2025-11-25","serverInfo":{"name":"modern-weather","version":"2.0.0"}}}
# [3] The client confirms. The connection is now the session.
→ {"jsonrpc":"2.0","method":"notifications/initialized"}
# [4] Later requests carry no version, so this line alone can't prove the era.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"}}}
# [5] No resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"}}}

# AFTER: 2026-07-28 (after-2026-07-28.jsonl), same server, Client(mode="auto")
# [6] No handshake. The probe carries its own _meta.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientInfo":{…},"io.modelcontextprotocol/clientCapabilities":{}}}}
# [7] A DiscoverResult: supportedVersions, cache hints, and serverInfo in _meta.
← {"jsonrpc":"2.0","id":1,"result":{"cacheScope":"private","capabilities":{…},"resultType":"complete","supportedVersions":["2026-07-28"],"ttlMs":0,"_meta":{"io.modelcontextprotocol/serverInfo":{…}}}}
# [8] Every request repeats the version, so every line is evidence.
→ {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get_forecast","arguments":{"city":"Seattle"},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [9] The same structuredContent, now with resultType.
← {"jsonrpc":"2.0","id":3,"result":{"content":[…],"isError":false,"resultType":"complete","structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"_meta":{…}}}

# FALLBACK: a frozen 2025-11-25 peer, legacy allowed (fallback-legacy-peer.jsonl)
# [10] The same probe goes out.
→ {"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",…}}}
# [11] The old server doesn't know the method.
← {"jsonrpc":"2.0","id":1,"error":{"code":-32601,"message":"Method not found"}}
# [12] The recorder writes why it fell back, then the handshake runs.
{"event":"fallback","reason":"server/discover failed with -32601 (Method not found)"}
→ {"jsonrpc":"2.0","id":2,"method":"initialize","params":{"protocolVersion":"2025-11-25",…}}
```

ไฟล์ trace ยังมี `event` เรคอร์ดต่าง ๆ เช่น `probe` และ `negotiated`.
สิ่งเหล่านั้นเป็นบันทึกของไคลเอ็นต์ ไม่ใช่ข้อความบน wire `prove_revision()` ไม่สนใจ
สิ่งเหล่านั้น และระบุยุคจากข้อความเพียงอย่างเดียว

> [!TIP]
> transcript นี้มีไว้ให้อ่าน ส่วนชุดที่ตรวจสอบด้วยเครื่องคือ
> [`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) ใน
> บทเรียนหลักเรื่องการทำงานแบบไร้สถานะ [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)
> เล่นซ้ำกับเซิร์ฟเวอร์ของภาษาใดก็ได้ ดังที่แสดงใน
> [ตรวจสอบทุกภาษากับ transcript เดียวกัน](#check-every-language-against-one-transcript).

## ตัดสินใจว่าจะเลือกทางเลือกสำรองเมื่อใด

กฎ [ความเข้ากันได้แบบย้อนหลังของ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
ระบุว่าไคลเอ็นต์ที่รองรับทั้งสองยุค **ควร** ทำ probe ด้วย `server/discover`
ก่อนส่งคำขออื่นใด ผลลัพธ์จะเป็นตัวกำหนดยุค:

```mermaid
flowchart TD
    P["Send server/discover with _meta version 2026-07-28"] --> Q{"What came back?"}
    Q -->|DiscoverResult with a mutual version| M["Modern: use 2026-07-28"]
    Q -->|"-32022 with a supported list"| R{"Mutual modern version?"}
    R -->|Yes, first attempt| P
    R -->|No| N["Fail: no mutual version"]
    Q -->|"-32020 or -32021"| E["Fail: the modern peer refused"]
    Q -->|Permission error, HTTP 401 or 403| A["Fail: fix credentials, never downgrade"]
    Q -->|Any other error, a non-discover result, or stdio silence| L{"Legacy allowed?"}
    L -->|Yes| I["initialize at 2025-11-25"]
    L -->|No| D["Fail loudly: DowngradeRefusedError"]
    M --> T["Trace proves the revision"]
    I --> T
```

การเลือกทางเลือกสำรอง **ต้องไม่** ผูกกับรหัสข้อผิดพลาดใดรหัสหนึ่งโดยเฉพาะ เพราะเซิร์ฟเวอร์รุ่นเก่าจะตอบคำขอ
ก่อน`initialize` ด้วยข้อผิดพลาดที่ “กำหนดตามการติดตั้ง
โดยทั่วไป (เช่น `-32601` หรือ `-32602`) หรือไม่ตอบกลับเลย”
([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)).

### ผลลัพธ์ของ stdio

| ผลลัพธ์จาก probe | ข้อกำหนดระบุว่า | SDK ของแล็บนี้ `negotiate()` | 2.3.0 `mode="auto"` | ทดสอบ |
| --- | --- | --- | --- | --- |
| (a) `DiscoverResult` | รุ่นใหม่ เลือกเวอร์ชันจาก `supportedVersions`. | รุ่นใหม่ | รุ่นใหม่ | `test_discover_success_runs_modern` |
| (b) `-32022` ที่ทั้งสองฝ่ายรองรับร่วมกัน | รุ่นใหม่ ใช้เวอร์ชันที่ระบุไว้ ห้ามเลือกทางเลือกสำรอง | ลองอีกครั้งหนึ่งด้วยเวอร์ชันนั้น | ลองอีกครั้งหนึ่ง | `test_unsupported_version_error_retries_without_fallback` |
| `-32022`, โดยไม่มีเวอร์ชันที่รองรับร่วมกัน | รุ่นใหม่ ห้ามเลือกทางเลือกสำรอง | `NoMutualVersionError` | เกิดข้อผิดพลาดหาก `supported` ระบุเฉพาะเวอร์ชันรุ่นใหม่เท่านั้น มิฉะนั้นจะเลือกทางเลือกสำรอง | `test_no_mutual_version_never_falls_back` |
| `-32020` หรือ `-32021` | ข้อผิดพลาดรุ่นใหม่ที่รู้จักบ่งชี้ว่าเป็นเซิร์ฟเวอร์รุ่นใหม่ | `ModernPeerError` | เลือกทางเลือกสำรอง | `test_other_modern_errors_never_fall_back` |
| (c) `-32601`, `-32602`, ข้อผิดพลาดอื่น หรือผลลัพธ์ที่ไม่ใช่ `DiscoverResult` | รุ่นเก่า เลือกทางเลือกสำรอง | เลือกทางเลือกสำรองเฉพาะเมื่อได้รับอนุญาต | เลือกทางเลือกสำรอง | `test_unrecognized_legacy_replies_fall_back_when_allowed` |
| (d) ไม่มีการตอบกลับภายในเวลาที่กำหนด | รุ่นเก่า เลือกทางเลือกสำรอง | เลือกทางเลือกสำรองเฉพาะเมื่อได้รับอนุญาต โดยกำหนด timeout ได้ | เลือกทางเลือกสำรองหลังจาก 10 วินาที | `test_silent_peer_times_out_then_falls_back_when_allowed` |
| ข้อผิดพลาดด้านสิทธิ์ (`-32010`, รหัสที่กำหนดตามการติดตั้งซึ่งแล็บนี้ใช้) | ตามตัวอักษรคือ “ข้อผิดพลาดอื่นใดก็ตาม” ดังนั้นจึงเป็นรุ่นเก่า | `PermissionDeniedError`; ไม่เลือกทางเลือกสำรองเด็ดขาด | เลือกทางเลือกสำรอง | `test_permission_error_on_the_probe_never_falls_back` |

คอลัมน์ SDK อ้างอิงจาก `negotiate_auto` ใน
`mcp/client/_probe.py` (L52-114). SDK จะลองอีกครั้งเมื่อมีเวอร์ชันที่รองรับร่วมกัน `-32022` (L72-77)
และส่ง `initialize` เมื่อเกิดข้อผิดพลาด JSON-RPC อื่น ๆ ทั้งหมด (L80-81)ส่วน probe
มี timeout เท่ากับ `DISCOVER_TIMEOUT_SECONDS = 10.0` (`mcp/client/session.py` L68).

แถวเรื่องสิทธิ์เป็นจุดเดียวที่แล็บนี้จงใจไม่ทำตามถ้อยคำใน
ข้อกำหนด หน้า
[การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)
ระบุว่าสิ่งอื่นนอกเหนือจากข้อผิดพลาดรุ่นใหม่ที่รู้จัก “บ่งชี้ว่าเป็นเซิร์ฟเวอร์
รุ่นเก่า” แต่แล็บนี้ถือว่าข้อผิดพลาดด้านสิทธิ์ไม่ได้เป็นหลักฐานไปในทางใดทางหนึ่ง และ
ให้หยุดไว้เท่านั้น ไคลเอ็นต์สามารถทำเช่นนี้ได้เสมอ เพราะไคลเอ็นต์ที่ใช้ได้เฉพาะรุ่นใหม่ก็จะล้มเหลวตรงนี้อยู่แล้ว
และการส่ง `initialize` โดยไม่ได้รับอนุญาตก็ไม่ได้แก้ปัญหา
ด้านสิทธิ์

### ผลลัพธ์ของ Streamable HTTP

บน HTTP ไคลเอ็นต์ที่รองรับทั้งสองยุค **อาจ** ลองส่งคำขอรุ่นใหม่ก่อน บน
`400 Bad Request`, ไคลเอ็นต์ **ควร** ตรวจสอบเนื้อหาใน body: ข้อผิดพลาดรุ่นใหม่ที่รู้จัก
หมายถึงให้ลองอีกครั้งหรือแก้ไขคำขอ ส่วน body ที่ว่างเปล่าหรือไม่รู้จักหมายถึง
ให้เลือกทางเลือกสำรอง
([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)).

| การตอบกลับ | แล็บนี้ | ทดสอบ |
| --- | --- | --- |
| 400 พร้อม body ว่างเปล่า | อาจเป็นรุ่นเก่า เลือกทางเลือกสำรองเฉพาะเมื่อได้รับอนุญาต | `test_http_empty_400_falls_back_only_when_allowed` |
| 401 หรือ 403 | `PermissionDeniedError`, แม้จะอนุญาตให้ใช้รุ่นเก่าก็ตาม | `test_http_401_and_403_never_trigger_downgrade` |
| 5xx, 405, 3xx หรือ timeout | `PeerUnavailableError`. ระบบขัดข้องไม่ได้เป็นหลักฐานบ่งชี้ยุค | ครอบคลุมด้วยโค้ดนโยบาย แต่ไม่มี peer ที่ตรึงเวอร์ชันไว้ |

กฎของ HTTP พิจารณา `400` body ส่วน `401` หรือ `403` มาจาก
[การอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
ไม่ใช่การกำหนดเวอร์ชัน ดังนั้นแล็บนี้จึงไม่อ่านค่านั้นเพื่อระบุยุค นโยบาย probe ของ
TypeScript SDK ให้ผลลัพธ์แบบเดียวกัน แต่ของ SDK 2.3.0 `mode="auto"` ไม่เป็นเช่นนั้น: เมื่อใช้ HTTP
401 เปล่า ๆ จะกลายเป็นข้อผิดพลาด JSON-RPC แล้วไคลเอ็นต์จะลดระดับโปรโตคอล
`test_sdk_auto_mode_downgrades_on_a_bare_401` บันทึกพฤติกรรมดังกล่าวไว้ เพื่อให้คุณ
เห็นเหตุผลที่แล็บนี้ครอบการทำงานดังกล่าว

> [!IMPORTANT]
> การลดระดับที่เกิดจากโทเค็นหายไปจะซ่อนปัญหาที่แท้จริง ไคลเอ็นต์
> เชื่อมต่อด้วย 2025-11-25 แล้วค่อยล้มเหลวในภายหลัง หรือทำงานได้โดยมีฟีเจอร์น้อยลง และ
> ไม่มีใครตรวจสอบข้อมูลรับรอง ให้แจ้งข้อผิดพลาดด้านสิทธิ์ก่อนพิจารณา
> เรื่องยุคของโปรโตคอล

## ทำให้การลดระดับแบบเงียบ ๆ ล้มเหลว

ตารางความเข้ากันได้ของข้อกำหนดระบุว่าไคลเอ็นต์ที่รองรับเฉพาะรุ่นใหม่เมื่อเชื่อมต่อกับเซิร์ฟเวอร์รุ่นเก่าจะล้มเหลว และไคลเอ็นต์
ควร **ทำ probe ก่อน เพื่อให้ล้มเหลว** อย่างคาดการณ์ได้ และ
“แสดงข้อผิดพลาดที่ผู้ใช้สามารถนำไปแก้ไขได้”
([การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)).
แล็บบังคับใช้ข้อกำหนดนี้สองจุด:

1. **ขณะเชื่อมต่อ.** `negotiate(allow_legacy=False)` จะแสดงข้อผิดพลาด
   `DowngradeRefusedError` เมื่อ probe ระบุว่าเป็นรุ่นเก่า
2. **จาก trace.** `require_modern(records)` จะแสดงข้อผิดพลาด `SilentDowngradeError`
   เว้นแต่ wire จะแสดงว่ามี `server/discover` ที่สำเร็จ และคำขอ
   ทุกคำขอหลังจากนั้นมี `2026-07-28` อยู่ใน `_meta`. ใช้เป็นตัวป้องกันใน CI

`test_client_requiring_modern_fails_loudly_on_old_peer` ครอบคลุมทั้งสองกรณี
`test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` แสดงให้เห็น
ว่าเหตุใดการตรวจสอบข้อที่สองจึงสำคัญ: `Client(mode="2026-07-28")` ไม่ได้ส่ง probe ดังนั้น
peer รุ่นเก่าจึงประมวลผล `tools/call` ก่อนที่ SDK จะปฏิเสธคำตอบ trace
แสดงว่ามีการเรียกใช้แล้ว และ `require_modern` ทำเครื่องหมายไว้

## ไม่รองรับ ไม่ได้แปลว่าล้มเหลว

เมื่อ peer ไม่ประกาศความสามารถ หรือไม่ได้แสดงรายการเครื่องมือใดเครื่องมือหนึ่ง แล็บนี้
รายงาน `unsupported` และไม่ส่งอะไรเลย ส่วน `failed` ผลลัพธ์หมายถึงคำขอ
ถูกส่งออกไปแล้วและเกิดข้อผิดพลาดบางอย่าง: ข้อผิดพลาด JSON-RPC, `isError`หรือผลลัพธ์ที่
ทำให้ `outputSchema`ของเครื่องมือใช้ไม่ได้ ทั้งสองกรณีต้องแก้ไขต่างกัน กรณีไม่รองรับ
หมายถึงให้เลือกวิธีอื่น ส่วนกรณีล้มเหลวหมายถึงต้องตรวจสอบ

ข้อกำหนด [ของเครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
ระบุว่าเซิร์ฟเวอร์ **MUST** ส่งคืนผลลัพธ์แบบมีโครงสร้างที่สอดคล้องกับ
และไคลเอ็นต์ **SHOULD** ตรวจสอบผลลัพธ์ SDK 2.3.0 ตรวจสอบที่
`call_tool` (`ClientSession.validate_tool_result`, `mcp/client/session.py`
L1118) และแสดงข้อผิดพลาด "Invalid structured content returned by tool" (L1154)ห้องทดลอง
รายงานกรณีดังกล่าวเป็น `failed`ในทั้งสองยุค

| กรณี | ผลลัพธ์ | การทดสอบ |
| --- | --- | --- |
| `structuredContent` ตรงกัน `outputSchema` | `ok` | `test_structured_content_matches_the_output_schema` |
| `structuredContent` ไม่ตรงกัน `outputSchema` | `failed` | `test_structured_content_that_breaks_the_schema_is_rejected` |
| เพียร์รุ่นเก่าที่ไม่มีความสามารถ resources | `unsupported` | `test_unsupported_feature_is_reported_not_failed` |

## ความแตกต่างระหว่างภาษา

SDK แต่ละตัวมีจุดที่ยังใช้ 2025-11-25 เป็นค่าเริ่มต้นอยู่ ดังนั้นการอัปเกรดเพียงอย่างเดียวอาจ
ทำให้คุณยังใช้ revision เก่า ตารางนี้แสดงสิ่งที่ต้องเปลี่ยน การ์ดแต่ละใบมี
รายละเอียดและบรรทัดต้นทาง

| ภาษา | ก่อน (รูปแบบ 2025-11-25) | หลัง (2026-07-28) | กับดักการดาวน์เกรด | แหล่งที่มา | การ์ด |
| --- | --- | --- | --- | --- | --- |
| Python | `FastMCP`; `stdio_client` + `ClientSession` + `initialize()` | `MCPServer`; `Client(target)` โดยใช้ `mode="auto"` หรือ `mode="2026-07-28"` | ผ่าน HTTP, `mode="auto"` ดาวน์เกรดเมื่อได้รับ 401 เปล่า ๆ; การ pin จะไม่ส่ง probe | [การย้ายไป v2](https://py.sdk.modelcontextprotocol.io/migration/) | [Python](cards/python.md) |
| TypeScript | `@modelcontextprotocol/sdk` 1.x; `server.connect(new StdioServerTransport())`; `client.connect(transport)` | ไคลเอ็นต์ เซิร์ฟเวอร์ และ core 2.4.0 พร้อม `@modelcontextprotocol/node` 2.1.2; `serveStdio()` หรือ `createMcpHandler()` พร้อม `toNodeHandler()`; `versionNegotiation: { mode: 'auto' }` | ค่าเริ่มต้น `connect()` ยังคงเป็น handshake ปี 2025 | [รองรับ 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md) | [TypeScript](cards/typescript.md) |
| C# | HTTP แบบมีสถานะ; `ProtocolVersion` ยังคงใช้ revision ก่อนหน้า | `ProtocolVersion = "2026-07-28"` สำหรับตัวเลือกเซิร์ฟเวอร์และไคลเอ็นต์; `WithHttpTransport(o => o.Stateless = true)` | ไคลเอ็นต์ที่ไม่ได้ pin จะย้อนกลับหลังจาก `DiscoverProbeTimeout`5 วินาที ซึ่งอาจไม่ทันเมื่อเริ่มทำงานแบบ cold start | [รุ่น v2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | [C#](cards/csharp.md) |
| Java | `io.modelcontextprotocol.server` และ `.client`, รวมถึงเซิร์ฟเวอร์ stateless แบบเก่า | `io.modelcontextprotocol.modern.server.McpServer` และ `.modern.client.McpClient`; ส่วน Spring AI `protocol=MODERN` | เซิร์ฟเวอร์ stateless แบบเก่าไม่ใช่ 2026-07-28; Spring AI ยังคงเป็นแบบเก่าหากไม่ได้ตั้งค่า | [รุ่น v2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | [Java](cards/java.md) |
| Rust | `ServiceExt::serve`; `with_stateful_mode` | `serve_with_lifecycle` พร้อม `ClientLifecycleMode::Discover` หรือ `Auto`; `with_legacy_session_mode(false)` | `serve()` ยังคงทำงาน `initialize` | [รุ่น rmcp-v3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | [Rust](cards/rust.md) |

Go และ Ruby ไม่ได้อยู่ในเส้นทางการเรียนนี้ ส่วน
[บันทึกอ้างอิง Go และ Ruby](cards/reference-go-ruby.md) กล่าวถึง
`StreamableHTTPOptions.Stateless` และ subscription bus ของ Ruby 1.13.0

> [!NOTE]
> แถวความแตกต่างมาจากบันทึกประจำรุ่นและซอร์สของ SDK แต่ละตัว ส่วน
> transcript ที่ใช้ร่วมกันด้านล่างรันทดสอบในทุกภาษาวันที่ 2026-12-04 การ์ดแต่ละใบ
> ระบุว่าผู้เขียนรันตัวอย่างอื่นใดบ้าง

### ตรวจสอบทุกภาษาด้วย transcript เดียวกัน

เซิร์ฟเวอร์ core แบบ stateless ของแต่ละภาษาจะเล่นซ้ำขั้นตอนทั้งเก้าของ
[`wire-transcript.json`](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) โดยใช้
[`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py)รันแต่ละรายการจาก
`03-GettingStarted/17-stateless-core/solution/<language>`:

| ภาษา | โฟลเดอร์ | สร้าง | การทดสอบ transcript | รันที่นี่ |
| --- | --- | --- | --- | --- |
| Python | `python` | `python -m pip install -r requirements.txt` | `python -W error ..\..\test_transcript.py -- python -W error server.py` | ใช่: `Ran 1 test`, `OK` |
| TypeScript | `typescript` | `npm ci` จากนั้น `npm run build` | `python -W error ..\..\test_transcript.py -- node build\server.js` | ใช่ โดยใช้วิธีแก้ปัญหาเฉพาะสำหรับ stdio (ดูด้านล่าง) |
| C# | `dotnet` | `dotnet restore` จากนั้น `dotnet build --no-restore` | `python -W error ..\..\test_transcript.py -- dotnet bin\Debug\net10.0\Stateless.dll` | ใช่: `Ran 1 test`, `OK` |
| Java | `java` | `mvn -B -ntp clean verify` | `python -W error ..\..\test_transcript.py -- java -jar target\server.jar` | ใช่: `Ran 1 test`, `OK` |
| Rust | `rust` | `cargo build --locked` | `python -W error ..\..\test_transcript.py -- target\debug\server` | ใช่: `Ran 1 test`, `OK` |

คำสั่งใช้พาธของ Windows บน macOS หรือ Linux ให้ใช้เครื่องหมายทับไปข้างหน้า
การรัน CI ตัวอย่างใช้ transcript เดียวกันสำหรับทั้งห้าภาษา

transcript พบความแตกต่างจาก SDK อยู่หนึ่งจุด โดย `serveStdio`
ของ TypeScript SDK 2.4.0
จะหยุดตรวจสอบเวอร์ชันโปรโตคอลหลังคำขอสมัยใหม่ครั้งแรก ทำให้เวอร์ชันที่ไม่รองรับไปถึงเซิร์ฟเวอร์แทนที่จะส่งคืน `-32022`ข้อผิดพลาดดังกล่าว วิธีแก้ของ
TypeScript เพิ่มการตรวจสอบที่ระบุต่อคำขอ ส่วน
[การ์ด TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
อธิบายเรื่องนี้ไว้

ตาราง [เมทริกซ์ความสามารถ](capability-matrix.md) จะแสดงสำหรับแต่ละฟีเจอร์และ
ภาษาว่าการทดสอบใดใช้พิสูจน์ฟีเจอร์นั้น กรณีใดที่คาดว่าจะ
ไม่รองรับ และเหตุผลที่เซลล์เป็น UNVERIFIED

การสังเกตการณ์ระยะไกลแบบไม่บังคับซึ่ง [ระบุวันที่](remote-observations/README.md) แสดงให้เห็น
ว่าเหตุใดความแตกต่างนี้จึงสำคัญ: เมื่อวันที่ 5 ธันวาคม Microsoft Learn ปฏิเสธการค้นพบแบบสมัยใหม่
ขณะที่การเชื่อมต่อแบบเก่าที่เลือกแยกต่างหากเจรจาได้ 2025-06-18
ข้อมูลที่บันทึกไว้ไม่ได้เปลี่ยนเป้าหมายเดือนกรกฎาคมของหลักสูตร ห้องทดลองปกติยังคงทำงานแบบออฟไลน์

## ระดับและเครื่องมือตอบคำถามคนละข้อ

- **ระดับของ SDK.** ใน [รายการ SDK](https://modelcontextprotocol.io/docs/sdk),
  Rust และ Ruby อยู่ระดับ 1 ส่วน Java อยู่ระดับ 2 ระดับไม่ได้รับประกันว่า
  จะรองรับส่วนขยาย: หน้า [ระดับของ SDK](https://modelcontextprotocol.io/community/sdk-tiers)
  ระบุว่าส่วนขยายอย่าง Tasks "ไม่จำเป็นสำหรับระดับใดเลย"
- **การตรวจสอบสามอย่าง คำถามสามข้อ.** การกู้คืนแพ็กเกจตอบคำถามว่า "เวอร์ชันที่ pin ไว้
  แก้ไขการพึ่งพากันได้หรือไม่?" การ [ทดสอบ Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
  ที่สำเร็จตอบคำถามว่า "เซิร์ฟเวอร์นี้ตอบไคลเอ็นต์นี้ได้หรือไม่?" ส่วน
  [สถานการณ์ทดสอบความสอดคล้องต้นทาง](https://github.com/modelcontextprotocol/conformance)
  ที่ผ่านตอบคำถามว่า "เซิร์ฟเวอร์ทำงานตามที่สถานการณ์นั้นคาดไว้หรือไม่?"
  Conformance v0.1.16 เผยแพร่เมื่อ 2026-03-27 ก่อน revision 2026-07-28
  ดังนั้นให้ตรวจสอบว่าสถานการณ์ครอบคลุม revision เป้าหมายของคุณหรือไม่ ทั้งสามอย่างไม่ได้บอกว่า
  การเชื่อมต่อใดเชื่อมต่อหนึ่งใช้ revision ใด มีเพียง trace
  ที่บอกได้

## รันห้องทดลอง

จาก [`solution/python`](solution/python/README.md)ให้ติดตั้ง SDK เวอร์ชันที่ pin ไว้
แล้วลองใช้เพียร์สมัยใหม่ ตามด้วยเพียร์รุ่นเก่า:

```powershell
python -m pip install -r requirements.txt
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
```

ผลลัพธ์ที่คาดหวัง:

```text
Negotiated: modern 2026-07-28 (server/discover returned a DiscoverResult)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: ok - 0 resources
Trace proves: modern 2026-07-28 (server/discover succeeded and every later request carried 2026-07-28)

DowngradeRefusedError: server/discover failed with -32601 (Method not found). The peer may be a 2025-11-25 server, but this client requires 2026-07-28 and won't fall back to initialize.
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (server/discover failed with -32601 (Method not found))
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

คำสั่งที่สองจะจบด้วยรหัส 1 ตามที่ตั้งใจไว้ ส่วน
[โซลูชัน Python](solution/python/README.md) แสดงเพียร์อื่น ๆ ได้แก่ เพียร์ที่ไม่ตอบสนอง
เพียร์ที่ส่งข้อมูลขยะ และเพียร์ที่ปฏิเสธพร้อมข้อผิดพลาดด้านสิทธิ์

## ตรวจสอบ

จาก `solution/python`ให้รัน:

```powershell
python -W error -m unittest -v test_migration
```

คาดว่าจะได้ `Ran 25 tests` และ `OK`. ชุดทดสอบไม่ต้องใช้เครือข่าย และการทดสอบ
ที่รอเพียร์เงียบจะผ่านเมื่อหมดเวลา 0.5 วินาที แทนที่จะรอโดยไม่ทำอะไร นอกจากนี้ยัง
ตรวจสอบด้วยว่า:

- trace ก่อนหน้า หลังจากนั้น และการย้อนกลับที่ commit ไว้พิสูจน์ 2025-11-25,
  2026-07-28 และการย้อนกลับโดยตั้งใจ อีกทั้ง capture ใหม่ตรงกับ trace เหล่านั้น
  (`test_committed_traces_prove_old_and_new`,
  `test_fresh_captures_match_the_committed_traces`).
- SDK 2.3.0 ปฏิเสธ `x-mcp-header` annotation บน `float` พารามิเตอร์เมื่อ
  คุณลงทะเบียนเครื่องมือ (`test_x_mcp_header_is_validated_at_registration`).
  ข้อกำหนด [ของเครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
  อนุญาตให้ใช้ annotation เฉพาะกับพารามิเตอร์จำนวนเต็ม สตริง และบูลีน

README ของ [โซลูชัน Python](solution/python/README.md#verify) เชื่อมโยงการทดสอบทั้ง 25 รายการ
กับสิ่งที่การทดสอบเหล่านั้นใช้พิสูจน์

## ที่มาของแหล่งข้อมูล

- ข้อกำหนด 2026-07-28:
  [ความเข้ากันได้ย้อนหลังของ stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility),
  [ความเข้ากันได้ย้อนหลังของ Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility),
  [การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning),
  [วงจรชีวิต](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle),
  [`server/discover`](https://modelcontextprotocol.io/specification/2026-07-28/server/discover),
  [เครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools),
  และ [บันทึกการเปลี่ยนแปลง](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
- `modelcontextprotocol/python-sdk@v2.3.0`: `src/mcp/client/client.py`,
  `src/mcp/client/_probe.py`, `src/mcp/client/session.py`, และ
  `src/mcp/server/mcpserver/tools/base.py`. บันทึกประจำรุ่น
  [v2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
  อธิบายการตรวจสอบขณะลงทะเบียน `x-mcp-header` ไว้ (#3620).
- ซอร์สของ TypeScript, C#, Java, Rust, Go และ Ruby ระบุไว้ในแต่ละ
  [การ์ด](#language-deltas).
- เพียร์จำลองที่ตรึงเวอร์ชันไว้ใน `solution/python` ใช้เฉพาะไลบรารีมาตรฐานสำหรับ
  ไบต์ที่ส่งผ่านสาย ดังนั้นการอัปเกรด SDK จึงเปลี่ยนสิ่งที่ส่งไม่ได้

กลับไปยัง [เส้นทางการเรียนของโมดูล](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
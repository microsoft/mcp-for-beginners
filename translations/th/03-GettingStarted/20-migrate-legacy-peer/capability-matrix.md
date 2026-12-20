# เมทริกซ์ความสามารถ: แต่ละภาษาพิสูจน์อะไร

บทเรียนนี้กำหนดเป้าหมายที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

หน้านี้แสดงว่าพฤติกรรมใดของ MCP `2026-07-28` ที่หลักสูตรนี้พิสูจน์ในแต่ละ
ภาษา และพิสูจน์อย่างไร แต่ละช่องมีสถานะดังนี้:

- **ทดสอบแล้ว**: การทดสอบใน CI ตัวอย่างตรวจสอบพฤติกรรมนี้และล้มเหลวด้วย
  สาเหตุที่ถูกต้อง ช่องนี้ระบุชื่อการทดสอบ
- **ไม่รองรับตามที่คาด**: SDK ที่ปักหมุดเวอร์ชันไว้ไม่มีฟีเจอร์นี้ ซึ่งเป็น
  ข้อจำกัดที่ทราบ ไม่ใช่ความล้มเหลว
- **ยังไม่ได้สร้าง**: หลักสูตรไม่มีตัวอย่างสำหรับคู่นี้ ช่องนี้ระบุ
  เหตุผล
- **ยังไม่ได้ยืนยัน**: มีตัวอย่างหรือ snippet แต่ไม่มีการทดสอบใน repository นี้
  ที่เรียกใช้พฤติกรรมนี้ ช่องนี้ระบุเหตุผล

Go เป็นคอลัมน์อ้างอิงเท่านั้น หลักสูตรไม่มีแทร็ก Go ดังนั้นจึงไม่มีช่องของ Go ที่
ได้รับการประเมิน ดู [บันทึกอ้างอิง Go และ Ruby](cards/reference-go-ruby.md).

ตรวจสอบครั้งล่าสุดเมื่อ 2026-12-05 เทียบกับเวอร์ชันที่ระบุไว้ใน [AGENTS.md](../../AGENTS.md):
Python `mcp` 2.3.0, TypeScript 2.4.0 พร้อม Node adapter 2.1.2, C# 2.4.1, Java
2.2.0 และ Rust `rmcp` 3.12.1 ช่องทั้งหมดที่ระบุว่า “ทดสอบแล้ว” ผ่านการทดสอบใน CI ตัวอย่างบนเครื่อง
เมื่อวันที่ 2026-12-04 และ 2026-12-05

> [!IMPORTANT]
> เมทริกซ์นี้ไม่ได้รับประกันว่าทุกช่องจะรองรับ Java 2.2.0 API สมัยใหม่ไม่มีการรองรับ Tasks
> ปลายทาง Foundry ที่โฮสต์ไว้สองแห่งไม่ยืนยันเวอร์ชัน wire และ
> หลักสูตรไม่มีโมดูล Go ให้ปรับฐานข้อมูลหน้านี้ใหม่โดยอ้างอิงเฉพาะ
> เวอร์ชัน MCP ที่ติดแท็กและเสถียร

## โปรโตคอลหลัก

| พฤติกรรม | Python | TypeScript | C# | Java | Rust | Go (อ้างอิง) |
| --- | --- | --- | --- | --- | --- | --- |
| บันทึกการสื่อสาร wire ร่วมกันเก้าขั้นตอน: การค้นหา `_meta`, `-32022`, `tools/list` เป็นคำขอสมัยใหม่รายการแรก โดยมีตัวตนเป็นตัวเลือก | ทดสอบแล้ว: [`test_transcript.py`](../../../../03-GettingStarted/17-stateless-core/test_transcript.py) กับ `solution/python` | ทดสอบแล้ว: `npm test` เรียกใช้ `test_transcript.py` กับ `solution/typescript` | ทดสอบแล้ว: `test_transcript.py` กับ `solution/dotnet` | ทดสอบแล้ว: `test_transcript.py` กับ `solution/java` | ทดสอบแล้ว: `test_transcript.py` กับ `solution/rust` | อ้างอิงเท่านั้น |
| แฮนเดิลแบบไร้สถานะที่ผูกกับผู้เรียกใช้ข้าม replica (M1) | ทดสอบแล้ว: [`17 test_protocol.py`](../../../../03-GettingStarted/17-stateless-core/test_protocol.py) `test_http_two_replicas_and_boundaries` | ทดสอบแล้ว: สคริปต์เดียวกันผ่าน `npm test` | ทดสอบแล้ว: สคริปต์เดียวกันกับ `solution/dotnet` | ทดสอบแล้ว: `StatelessServerTest.handleIsBoundToTheCallerAcrossReplicas` | ทดสอบแล้ว: `tests/wire.rs` `http_gateway_spreads_calls_and_binds_handles_to_callers` | อ้างอิงเท่านั้น |
| ตรวจสอบเวอร์ชันทุกคำขอผ่าน stdio (M2) | ทดสอบแล้ว: `17 test_protocol.py` | ทดสอบแล้ว โดยมีวิธีแก้ปัญหาที่ระบุไว้: SDK 2.4.0 `serveStdio` ตรวจสอบเฉพาะคำขอแรก ดู [การ์ด TypeScript](cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening). | ทดสอบแล้ว: `17 test_protocol.py` | ทดสอบแล้ว: `17 test_protocol.py` | ทดสอบแล้ว: `17 test_protocol.py` | อ้างอิงเท่านั้น |
| ไคลเอ็นต์ SDK ปักหมุดเวอร์ชันไว้ (`ProtocolVersion`เอาต์พุตแบบมีโครงสร้างที่เป็น null ได้ และเนื้อหาที่มีคำอธิบายประกอบ) | ทดสอบแล้ว: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | ทดสอบแล้ว: [`protocol.test.mjs`](../../../../03-GettingStarted/tests/javascript/protocol.test.mjs) | ทดสอบแล้ว: [`SdkContractSmoke.cs`](../../../../03-GettingStarted/tests/dotnet/SdkContractSmoke.cs) `ProtocolVersionPinAsync`, `NullableStructuredOutputAsync`, `AnnotatedContentAsync` | ยังไม่ได้ยืนยัน: การ์ด Java แสดงไคลเอ็นต์สมัยใหม่ แต่มีการทดสอบเฉพาะเซิร์ฟเวอร์และไคลเอ็นต์ URL เท่านั้น | ทดสอบแล้ว: `tests/wire.rs` `stdio_client_discovers_and_completes_the_flow` | อ้างอิงเท่านั้น |
| การย้อนกลับเมื่อเจอ peer รุ่นเก่า การป้องกันการลดระดับแบบเงียบ และการแยกกรณีไม่รองรับออกจากกรณีล้มเหลว (บทเรียน 3.20) | ทดสอบแล้ว: [`test_migration.py`](../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py)รวมการทดสอบ 25 รายการ รวมถึงการตรวจสอบหลักฐานจากระยะไกลที่ระบุวันที่ | ทดสอบแล้ว: [`solution/typescript`](solution/typescript/README.md), 30 `node --test` กรณีต่าง ๆ รวมถึงข้อผิดพลาดด้านสิทธิ์ที่ไม่ทำให้ลดระดับ และกรณีไม่ถูกต้อง `structuredContent` | ทดสอบแล้ว: [`solution/csharp`](solution/csharp/README.md) `SelfTest.cs`การตรวจสอบ 7 รายการ; SDK ย้อนกลับเมื่อเกิดข้อผิดพลาดในการตรวจสอบ `-32010` stdio ดังนั้น wrapper ของแล็บจึงปฏิเสธ | ทดสอบแล้ว: [`solution/java`](solution/java/README.md)การทดสอบ JUnit 19 รายการบน API สมัยใหม่ของ SDK 2.2.0; ไม่มีการย้อนกลับอัตโนมัติ ดังนั้นการลดระดับต้องเลือกใช้โดยชัดแจ้ง และไคลเอ็นต์แบบเข้มงวดจะแจ้งข้อผิดพลาดอย่างชัดเจน | ทดสอบแล้ว: [`solution/rust`](solution/rust/README.md), 13 `cargo test` กรณีต่าง ๆ; `Discover` ปฏิเสธ `-32010`, `Auto` ย้อนกลับ | อ้างอิงเท่านั้น |
| การทดสอบความสอดคล้องกับ upstream, `0.2.0-alpha.12` ที่ `c37eec8` | ทดสอบแล้ว: สถานการณ์ไคลเอ็นต์ SDK ที่กำหนด 32 รายการ และการควบคุมกรณีเชิงลบสำหรับทั้งสองบทบาทใน [`conformance.yml`](../../../../.github/workflows/conformance.yml). fixture อ้างอิงผ่าน 37/สถานการณ์เซิร์ฟเวอร์ที่กำหนด 37 รายการโดยไม่มี baseline; ไม่ได้รับรองเซิร์ฟเวอร์ basket มาตรฐาน ซึ่งยังคงมีการตรวจสอบ 29 รายการที่ระบุว่า `not implemented in lesson scope`. [ม็อกของ harness ไคลเอ็นต์หนึ่งรายการเป็นแบบ legacy อย่างชัดเจน](../../.github/conformance/README.md#sdk-client-and-negative-client) | ยังไม่ได้สร้าง: ตั้งใจให้มีภาษามาตรฐานเพียงภาษาเดียว | ยังไม่ได้สร้าง: ตั้งใจให้มีภาษามาตรฐานเพียงภาษาเดียว | ยังไม่ได้สร้าง: ตั้งใจให้มีภาษามาตรฐานเพียงภาษาเดียว | ยังไม่ได้สร้าง: ตั้งใจให้มีภาษามาตรฐานเพียงภาษาเดียว | อ้างอิงเท่านั้น |

## รูปแบบการโต้ตอบ

| พฤติกรรม | Python | TypeScript | C# | Java | Rust | Go (อ้างอิง) |
| --- | --- | --- | --- | --- | --- | --- |
| MRTR `input_required`รหัสคำขอใหม่ และสถานะทึบแสงที่ผูกไว้ (M7) | ทดสอบแล้ว: [`18 test_protocol.py`](../../../../03-GettingStarted/18-multi-round-trip/test_protocol.py) | ทดสอบแล้ว: `npm test` เรียกใช้ `18 test_protocol.py` | ทดสอบแล้ว: `18 test_protocol.py` กับ `solution/dotnet` | ยังไม่ได้สร้าง: ตัวอย่าง Java 3.18 เป็นไคลเอ็นต์โหมด URL เท่านั้น | ยังไม่ได้สร้าง: ไม่มีตัวอย่าง Rust 3.18; [การ์ด Rust](cards/rust.md) ระบุประเภทการตอบสนองที่รองรับ MRTR | อ้างอิงเท่านั้น |
| ไม่ทราบ `resultType` ถูกปฏิเสธ; หากไม่มี แสดงว่าสมบูรณ์เฉพาะสำหรับ peer รุ่นก่อนหน้า (M8) | ทดสอบแล้ว: [`test_result_type.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ทดสอบแล้ว: [`parity_check.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/java/parity_check.py) เขียนใหม่หนึ่งรายการ `resultType` | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| การขอข้อมูลแบบ elicitation ในโหมด URL: ปลายทางที่แน่นอน การขอความยินยอม ไม่มีการดึงข้อมูลล่วงหน้า และลองใหม่เพื่อให้ได้ผลลัพธ์ (m11) | ทดสอบแล้ว: [`test_url_mode.py`](../../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ทดสอบแล้ว (ความเท่าเทียมของไคลเอ็นต์): `UrlClientTest` และ `parity_check.py` | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| `subscriptions/listen`: ack, ตัวกรอง, สมัครรับฟังอีกครั้ง, ไม่เล่นซ้ำ; ความคืบหน้าบนสตรีมของการเรียก (M4, M9) | ทดสอบแล้ว: [`test_subscriptions.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ยังไม่ได้สร้าง: ข้อกำหนดระบุให้ใช้ TS หรือ Python | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| แคชส่วนตัวที่ใช้ข้ามบริบทการให้สิทธิ์; `listChanged` ทำให้ใช้ไม่ได้หนึ่งครั้ง (m5) | ทดสอบแล้ว: [`test_caching.py`](../../../../04-PracticalImplementation/samples/python/tests/test_caching.py) | ทดสอบแล้ว: [`cache.test.ts`](../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |

## ส่วนขยาย

| พฤติกรรม | Python | TypeScript | C# | Java | Rust | Go (อ้างอิง) |
| --- | --- | --- | --- | --- | --- | --- |
| MCP Apps (เสถียร) พร้อมข้อความสำรอง | ยังไม่ได้สร้าง | ทดสอบแล้ว: [`server.test.mjs`](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| Tasks (เบต้า): เลือกใช้ได้, ตรวจสอบสถานะ, `tasks/update`, ยกเลิก, ผูกกับผู้เรียกใช้, เริ่มต้นใหม่ (M6) | ทดสอบแล้ว: [`test_tasks.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) | ยังไม่ได้สร้าง | ทดสอบแล้ว: [`SelfTest.cs`](../../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) ด้วย `ModelContextProtocol.Extensions.Tasks` | ไม่รองรับตามที่คาด: API สมัยใหม่ของ Java SDK 2.2.0 ไม่มี Tasks | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| การเจรจาต่อรองส่วนขยายทั้งแบบมีและไม่มีส่วนขยาย (m1) | ทดสอบแล้ว: `test_tasks.py` `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task`; [`test_events.py`](../../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) `test_core_is_unchanged_when_the_extension_is_not_offered` | ยังไม่ได้สร้าง | ทดสอบแล้ว: `SelfTest.cs` | ไม่รองรับตามที่คาด: ไม่มีการทดสอบส่วนขยายของ Java | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| Events (เบต้า) เลือกใช้ได้ | ทดสอบแล้ว: `test_events.py` | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| การให้สิทธิ์ที่องค์กรจัดการ และข้อมูลรับรองของไคลเอ็นต์ (เสถียร) | ทดสอบแล้ว: [`test_enterprise_auth.py`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ทดสอบแล้ว: [`enterprise-auth.test.ts`](../../../../05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/test/enterprise-auth.test.ts), เฉพาะข้อตกลงหลัก | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |

## การขนส่ง เกตเวย์ และการให้สิทธิ์

| พฤติกรรม | Python | TypeScript | C# | Java | Rust | Go (อ้างอิง) |
| --- | --- | --- | --- | --- | --- | --- |
| `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*` ให้ตรงกับ body; `400` ด้วย `-32020` (m4) | ทดสอบแล้ว: [`test_gateway.py`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) | ทดสอบแล้ว: [`gateway.test.ts`](../../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| ส่วนหัวที่ถูกส่งต่อจะไม่ให้สิทธิ์; การปฏิเสธขอบเขตสิทธิ์และการยกระดับสิทธิ์ | ทดสอบแล้ว: `test_gateway.py` | ทดสอบแล้ว: `gateway.test.ts` | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| บริบทการติดตาม W3C ผ่านแต่ละช่วงการส่งต่อ (m2) | ทดสอบแล้ว: `test_gateway.py`; [`test_two_replicas.py`](../../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ทดสอบแล้ว: `gateway.test.ts` | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| RFC 9207 `iss` ตรวจสอบก่อนส่งคำขอโทเค็น (m7) | ทดสอบแล้ว: `test_gateway.py` การทดสอบยกระดับสิทธิ์; `test_enterprise_auth.py` | ทดสอบแล้ว: [`flow.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/flow.test.ts); `enterprise-auth.test.ts` `rejects an iss mismatch before any token request` | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |
| CIMD มาก่อน แล้วใช้ DCR เป็นทางเลือกสำรองเพื่อความเข้ากันได้ (D4, m8) | ทดสอบแล้ว: `test_enterprise_auth.py` การทดสอบการลงทะเบียน | ทดสอบแล้ว: [`registration.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/registration.test.ts), [`dcr.test.ts`](../../../../02-Security/samples/cimd-dcr-auth/test/dcr.test.ts) | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | ยังไม่ได้สร้าง | อ้างอิงเท่านั้น |

## ข้อสังเกตจากระยะไกล

เมื่อ **2026-12-05 เวลา 01:47 UTC**, Python `mcp==2.3.0` สังเกตพบปลายทาง Microsoft
Learn สาธารณะ โดย [ภาพบันทึกที่ระบุวันที่และขั้นตอนทำซ้ำ](remote-observations/README.md)
แยกการตรวจสอบสมัยใหม่ที่ล้มเหลวออกจากการเชื่อมต่อ legacy ที่เลือกใช้อย่างชัดแจ้ง

| พฤติกรรมจากระยะไกล | หลักฐานและสถานะ |
| --- | --- |
| กรกฎาคม `server/discover` | สังเกตพบว่าไม่รองรับ: HTTP 200 มี `-32601`. ไคลเอ็นต์แบบเข้มงวดปฏิเสธการลดระดับ; ยังไม่มีหลักฐานยืนยันการรองรับในเดือนกรกฎาคม |
| การเริ่มต้นระบบแบบ legacy และการแสดงรายการแค็ตตาล็อก | สังเกตพบว่า: การเชื่อมต่อแยกต่างหากเจรจาต่อรอง **2025-06-18** และแสดงเครื่องมือสาธารณะสามรายการ ไม่มีการเรียกใช้เครื่องมือ |
| การให้สิทธิ์ การสมัครรับข้อมูล ส่วนขยาย และการเรียกใช้เครื่องมือ | ยังไม่ได้ยืนยัน: มีเพียงข้อมูลเมตาเท่านั้น; ยังไม่ได้ทดสอบความสามารถที่ประกาศไว้ |
| ปลายทาง Foundry Toolbox ที่โฮสต์ไว้ | ยังไม่ได้ยืนยัน: ไม่ได้ใช้ปลายทางของโปรเจ็กต์หรือข้อมูลรับรอง [3.16](../16-foundry-toolbox/README.md) และ [Foundry toolbox 5.x](../../05-AdvancedTopics/mcp-foundry-toolbox/README.md) ยังคงมีข้อควรระวัง; ไคลเอ็นต์ใช้ fixture ในเครื่องใน CI |
| Inspector, VS Code และโฮสต์แบบอินเทอร์แอกทีฟอื่น ๆ | การสังเกตนี้ยังไม่ได้ยืนยัน: ใช้ไคลเอ็นต์ Python SDK ไม่ใช่โฮสต์เหล่านั้น |

การตรวจสอบในเครื่อง `RemoteObservationTests` ตรวจสอบภาพบันทึกเหล่านี้โดยไม่เชื่อมต่อไปยัง
Microsoft Learn รวมถึงการยืนยันเชิงลบที่ไม่ได้พิสูจน์การรองรับในเดือนกรกฎาคม
ปลายทางที่โฮสต์ไว้อาจเปลี่ยนแปลงได้อย่างเป็นอิสระจาก SDK หรือสแนปชอตเหล่านี้
อย่ายกระดับสิ่งที่สังเกตพบให้กลายเป็นการรับประกันของโปรโตคอล

## วิธีอัปเดตหน้านี้

1. เพิ่มหรือเปลี่ยนเซลล์ได้เฉพาะเมื่อมีการทดสอบที่ CI ของตัวอย่างเรียกใช้ หรือระบุ
   เหตุผลที่ยังไม่ได้ยืนยัน
2. บันทึกวันที่และเวอร์ชัน SDK ที่ตรึงไว้ซึ่งคุณตรวจสอบ
3. หาก SDK เพิ่มฟีเจอร์ที่ **คาดว่าไม่รองรับ**, ให้เปลี่ยนเซลล์
   หลังจากการทดสอบผ่านแล้วเท่านั้น

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
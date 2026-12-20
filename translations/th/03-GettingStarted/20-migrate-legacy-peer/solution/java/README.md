# แบบฝึกหัดเพียร์รุ่นเก่าใน Java

> บทเรียนนี้มุ่งเน้นที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

นี่คือแบบฝึกหัดเพียร์รุ่นเก่า/และเพียร์รุ่นใหม่ของบทเรียนฉบับ Java คุณ
เชื่อมต่อ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
เข้ากับเพียร์ที่ตรึงเวอร์ชันชุดเดียวกับที่ [โซลูชัน Python](../python/README.md) ใช้
จากนั้นพิสูจน์จากข้อมูลบนสายสื่อสารว่าใช้โปรโตคอลรีวิชันใด ครอบคลุมเฉพาะฟีเจอร์หลัก
ไม่มีแบบฝึกหัดส่วนขยายสำหรับ Java

Java SDK 2.2.0 ไม่มีการย้อนกลับอัตโนมัติ ไคลเอ็นต์รุ่นใหม่จะ
(`io.modelcontextprotocol.modern.client`) รองรับเฉพาะ 2026-07-28 และไม่เคย
ส่ง `initialize`ส่วนไคลเอ็นต์รุ่นเก่า (`io.modelcontextprotocol.client`)
รองรับรีวิชันปี 2025 และเริ่มต้นด้วย `initialize`เสมอ ไม่มีตัวใด
สลับไปใช้อีกตัว ดังนั้นโซลูชันนี้จึงกำหนดให้การดาวน์เกรดเป็นทางเลือกที่
ผู้ใช้ต้องเลือกเปิดเอง และการทดสอบแสดงให้เห็นว่าไคลเอ็นต์ที่กำหนดให้ใช้ 2026-07-28
จะแจ้งข้อผิดพลาดอย่างชัดเจนเมื่อพบเพียร์รุ่นเก่า แทนที่จะทำงานด้วย 2025-11-25 อย่างเงียบ ๆ

อ่าน [บทเรียน](../../README.md) และ
[คู่มือย้ายระบบ Java](../../cards/java.md) ก่อน เอกสารเหล่านี้อธิบายกฎที่ชุดทดสอบ
นี้ตรวจสอบ

## ข้อกำหนดเบื้องต้น

- Temurin JDK 25 (ตรวจสอบกับเวอร์ชัน 25.0.5.1+2) และ Maven 3.9.x (ตรวจสอบกับเวอร์ชัน
  3.9.11).
- Python 3.10 ขึ้นไปในเครื่องของคุณ `PATH` โดยใช้คำสั่ง `python`โปรแกรมเพียร์ใช้เฉพาะ
  ไลบรารีมาตรฐานของ Python ดังนั้นคุณไม่ต้องติดตั้งอะไรสำหรับโปรแกรมเหล่านั้น หาก
  ตัวแปลภาษาของคุณใช้ชื่ออื่น ให้กำหนด `PYTHON` ตัวแปรสภาพแวดล้อม เช่น
  ตัวอย่างเช่น `$env:PYTHON = "python3"`.

โปรเจ็กต์กำหนดเวอร์ชัน `io.modelcontextprotocol.sdk:mcp` 2.2.0, `slf4j-simple`
2.0.20 สำหรับบันทึก และ JUnit 6.1.3

## เรียกใช้การทดสอบ

จากโฟลเดอร์นี้:

```powershell
mvn -B -ntp verify
```

คาดว่าจะเห็น `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0` และ
`BUILD SUCCESS` ภายในประมาณ 20 วินาที การทดสอบแต่ละรายการจะเริ่มโปรเซสเพียร์ของตัวเอง
และหยุดโปรเซสนั้นเมื่อการทดสอบสิ้นสุด หากต้องการเรียกใช้คลาสเดียว ให้เพิ่ม
`-Dtest=SilentDowngradeTest`.

การเรียกใช้ยังพิมพ์บรรทัดบันทึกของ SDK บางส่วนโดยตั้งใจ ซึ่งเป็นสิ่งที่คาดไว้:

- `DiscoverResult: missing required fields during deserialization;
  substituting defaults`: เพียร์รุ่นเก่าตอบกลับการตรวจสอบด้วย `{}`.
- `Ignoring a malformed message from the server` และ
  `Error processing inbound message for line: <html>502 Bad Gateway</html>`:
  เพียร์ที่ส่งข้อมูลเสียหาย ดังที่เห็นจากทรานสปอร์ตรุ่นใหม่และรุ่นเก่าตามลำดับ
- `Tool call result validation failed`: ไคลเอ็นต์รุ่นเก่าปฏิเสธ
  `--bad-output`.
- `MCP server process failed with code 1`: Windows รายงานรหัสออกนี้
  เมื่อไคลเอ็นต์รุ่นเก่าหยุดเพียร์

## การทำงานของชุดทดสอบ

ชุดทดสอบนี้ไม่มีเซิร์ฟเวอร์ MCP การทดสอบจะเริ่มเพียร์ Python
จาก `../python` โดยใช้ `python -u <peer>.py`:

<!-- markdownlint-disable MD013 -->
| เพียร์ | รายละเอียด |
| --- | --- |
| `auth_error_peer.py` | เซิร์ฟเวอร์ stdio แบบเข้มงวดสำหรับ 2026-07-28 `get_forecast` ต้องมี `WEATHER_TOKEN=let-me-in`มิฉะนั้นจะส่งกลับ `-32010`ตอบกลับด้วย `initialize` เมื่อมีโทเค็น ก็จะเป็นเพียร์รุ่นใหม่ `-32022`เซิร์ฟเวอร์ stdio ที่ตรึงเวอร์ชันไว้ที่ 2025-11-25 |
| `legacy_peer.py` | กำหนดวิธีตอบกลับตาม `--discover-error` หรือไม่ตอบเลย `server/discover`: `-32601`, `-32602`, `-32000`, `{}`เพียร์ที่หยุดทำงานและไม่ตอบกลับหรือส่งข้อมูลที่เสียหาย |
| `broken_peer.py` | เซิร์ฟเวอร์ Streamable HTTP ที่ตรึงเวอร์ชันไว้ที่ 2025-11-25 และตอบกลับด้วย |
| `http_peer.py` | เป็น 400, 401 หรือ 403 `server/discover` คลาสใน |
<!-- markdownlint-enable MD013 -->

ทำหน้าที่ `src/main/java/com/microsoft/mcp/sample/migration` ของห้องทดลอง:
คือแนวทางการเชื่อมต่อ โดยตรวจสอบด้วย

- `Negotiator` ผ่านไคลเอ็นต์รุ่นใหม่ แล้วตัดสินยุคของโปรโตคอลจากคำตอบ จากนั้นจะ `server/discover`
  เปลี่ยนไปใช้ไคลเอ็นต์รุ่นเก่าเฉพาะเมื่อ
  เป็น true เท่านั้น `Options.allowLegacy()` จะไม่เปลี่ยนไปใช้รุ่นเก่า
  `Options.strict()` และ
- `RecordingTransport` ห่อหุ้ม `RecordingLegacyTransport` ทรานสปอร์ตของ SDK เองและบันทึกทุกข้อความ JSON-RPC ไว้ใน
  ตัดสินจาก trace เพียงอย่างเดียวว่าใช้รีวิชันใด `WireTrace`.
- `RevisionProof.prove()` ส่งข้อผิดพลาด
  `requireModern()` เว้นแต่ trace จะแสดงว่ามีการ `SilentDowngrade` ดำเนินการสำเร็จ
  และทุกคำขอหลังจากนั้นมี `server/discover` อยู่ใน `2026-07-28`
  ใช้เป็นตัวป้องกันใน CI `_meta`และ
- `Exercise.tryTool()` ส่งคืน `tryResources()` เมื่อเพียร์ไม่ได้ประกาศความสามารถหรือแสดงรายการเครื่องมือ `Outcome`:
  `unsupported` ไม่มีการส่งอะไรออกไป
  (เมื่อมีการส่งคำขอออกไปแล้วเกิดข้อผิดพลาด หรือ), `failed` มีคลาสย่อยหนึ่งคลาสสำหรับผลลัพธ์แต่ละแบบของนโยบาย: `ok`.
- `NegotiationException` , และ
  `DowngradeRefused`, `NoMutualVersion`, `ModernPeer`, `PermissionDenied`,
  `PeerUnavailable`การทดสอบตรวจสอบชนิด ไม่ใช่แค่ `SilentDowngrade`มีบางอย่างล้มเหลว
  วิธีบันทึกข้อมูลบนสายสื่อสาร

### ไคลเอ็นต์ SDK ทั้งสองตัวรับทรานสปอร์ตที่คุณสร้างและส่งเข้าไป ไคลเอ็นต์รุ่นใหม่

มีเมธอดเดียวคือ
`McpClientTransport` ดังนั้น `exchange()`จะบันทึกคำขอแต่ละรายการก่อนส่งคำขอไปยังทรานสปอร์ตจริง และ `RecordingTransport`
บันทึกข้อความแต่ละรายการที่ได้รับกลับมา
ทำ `RecordingLegacyTransport` เช่นเดียวกันกับไคลเอ็นต์รุ่นเก่า
และ `sendMessage()` เมธอด `connect()` ข้อความทุกข้อความที่ไคลเอ็นต์ส่งจะผ่านตัวห่อหุ้ม ดังนั้นรายการเมธอดที่ส่ง

จึงครบถ้วน เมื่อการทดสอบยืนยันว่าไคลเอ็นต์ส่งเฉพาะ
และ
`server/discover`, `tools/list`เท่านั้น ก็พิสูจน์ได้ว่าไม่มี `tools/call`ถูกส่งออกไป เพียร์ไม่จำเป็นต้องให้ความร่วมมือ
`initialize` สิ่งที่การทดสอบแต่ละรายการพิสูจน์

## ชื่อการทดสอบแสดงเป็น

แต่ละคลาสจำลองคลาส Python ที่มีชื่อ `Class.method`ลงท้ายด้วย
แทนที่จะเป็น [`test_migration.py`](../../../../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) ตัวอย่างเช่น
`Tests` จำลอง `Test`การทดสอบ `StdioCompatibilityTest` สิ่งที่พิสูจน์ได้
`StdioCompatibilityTests`.

<!-- markdownlint-disable MD013 -->
| กฎ | เมื่อเชื่อมต่อกับเพียร์รุ่นใหม่ ไคลเอ็นต์แบบเข้มงวดจะเจรจา | ไคลเอ็นต์ส่งเฉพาะ |
| --- | --- | --- |
| `StdioCompatibilityTest.discoverSuccessRunsModern` | ดังนั้นจึงไม่มี `2026-07-28`ตรงกับ `server/discover`, `tools/list`, `tools/call`และ `initialize`. `structuredContent` ผ่าน `outputSchema`ไคลเอ็นต์ที่รองรับสองยุค `requireModern()` ควร | ตรวจสอบด้วย "**ก่อนส่งคำขออื่นใด"** stdio `server/discover` การ ([ที่แสดงรายการ](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)) |
| `StdioCompatibilityTest.unsupportedVersionErrorRetriesWithoutFallback` | ทำให้ SDK ลองใหม่ `-32022` หนึ่งครั้ง ผลลัพธ์เป็นรุ่นใหม่ โดยไม่มีการเปลี่ยนไปใช้รุ่นเก่า แม้อนุญาตให้ใช้รุ่นเก่าก็ตาม ใช้ทรานสปอร์ตจำลอง `2026-07-28` "ไคลเอ็นต์ `server/discover` ควร | เลือกเวอร์ชันที่ทั้งสองฝ่ายรองรับร่วมกันจากรายการ **แล้วลองส่งคำขออีกครั้ง"** การกำหนดเวอร์ชัน `supported` การ ([ที่แสดงเฉพาะ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#protocol-version-negotiation)) |
| `StdioCompatibilityTest.noMutualVersionNeverFallsBack` | จะส่งข้อผิดพลาด `-32022` แม้อนุญาตให้ใช้รุ่นเก่าก็ตาม ใช้ทรานสปอร์ตจำลอง `2099-01-01` การกำหนดเวอร์ชัน: "หรือแสดงข้อผิดพลาดแก่ผู้ใช้ หากไม่มีเวอร์ชันที่เข้ากันได้"; stdio: "อย่า `NoMutualVersion`ย้อนกลับไปใช้ | และส่งข้อผิดพลาด **ใช้ทรานสปอร์ตจำลอง** "ข้อผิดพลาด JSON-RPC รุ่นใหม่ที่ระบบรู้จัก ... ระบุว่าเป็นเซิร์ฟเวอร์รุ่นใหม่" `initialize`" |
| `StdioCompatibilityTest.otherModernErrorsNeverFallBack` | `-32020` การกำหนดเวอร์ชัน `-32021` และ `ModernPeer`ทั้งหมดจะเปลี่ยนไปใช้ | เมื่ออนุญาตให้ใช้รุ่นเก่า trace จะเป็น ([, และ](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)) |
| `StdioCompatibilityTest.unrecognizedLegacyRepliesFallBackWhenAllowed` | `-32601`, `-32602`, `-32000`ปฏิเสธว่าเป็น `{}` "การย้อนกลับไปใช้รุ่นเก่า `initialize` ต้องไม่ `2025-11-25` ขึ้นอยู่กับรหัสข้อผิดพลาดเฉพาะเพียงรหัสเดียว" `server/discover`, `initialize`, `notifications/initialized`, `tools/list`stdio `requireModern()` หากไม่มีคำตอบภายในเวลาหมดกำหนด 1 วินาทีของการตรวจสอบ ระบบจะเปลี่ยนไปใช้รุ่นเก่าเมื่อได้รับอนุญาต มิฉะนั้นไคลเอ็นต์แบบเข้มงวดจะส่งข้อผิดพลาด `legacy`. | "ไม่มีคำตอบจากเซิร์ฟเวอร์ **ระหว่างการค้นหาภายใน 1 วินาที"** แทน ("ไม่ตอบสนองภายในเวลาที่เหมาะสม: เซิร์ฟเวอร์เป็นรุ่นเก่า") |
| `StdioCompatibilityTest.silentPeerTimesOutThenFallsBackWhenAllowed` | stdio `DowngradeRefused` (เพียร์ที่ไม่ตอบกลับหรือส่งข้อมูลเสียหายจะทำให้เกิดข้อผิดพลาด/ภายใน 7 วินาที แม้จะเปลี่ยนไปใช้รุ่นเก่าแล้วก็ตาม trace ยังคง) แนวปฏิบัติ: กำหนดขอบเขตเวลารอทุกครั้ง | ไคลเอ็นต์แบบเข้มงวดที่เชื่อมต่อกับ (และ) |
| `StdioCompatibilityTest.deadPeerFailsWithinTheBound` | ส่งข้อผิดพลาด `PeerUnavailable` พร้อมข้อความ "การค้นหาเซิร์ฟเวอร์ `unproven`. | ล้มเหลวด้วย -32601 |
| `SilentDowngradeTest.clientRequiringModernFailsLoudlyOnOldPeer` | ไม่พบเมธอด `legacy_peer` (`-32601` " เพียร์อาจเป็นเซิร์ฟเวอร์ 2025-11-25 แต่ไคลเอ็นต์นี้กำหนดให้ใช้ 2026-07-28 และจะไม่เปลี่ยนไปใช้ initialize" มีเพียง `-32000`) ที่ถูกส่งออกไป `DowngradeRefused` ไคลเอ็นต์รุ่นใหม่กับเซิร์ฟเวอร์รุ่นเก่า: "บน stdio ไคลเอ็นต์/ควร (ส่ง)ก่อนเพื่อให้ล้มเหลวอย่างแน่นอน จากนั้นไคลเอ็นต์จะแสดงข้อผิดพลาดที่ช่วยให้ผู้ใช้ดำเนินการต่อได้" `server/discover` การกำหนดเวอร์ชัน | ไคลเอ็นต์รุ่นใหม่แบบพื้นฐานที่ไม่มีการตรวจสอบ จะส่ง **ไปยัง** เพียร์จะประมวลผลตามกฎปี 2025 และ SDK จะส่งคืนพยากรณ์โดยไม่มีข้อผิดพลาด มีเพียง `server/discover` ที่สังเกตเห็นว่า: "trace แสดงสถานะ unproven: มีการตอบกลับคำขอ แต่ไม่มีการจับมือหรือการค้นพบใดสำเร็จ" (["การตรวจสอบยังคงเป็นสิ่งที่](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#compatibility-matrix)) |
| `SilentDowngradeTest.sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` | แนะนำ `tools/call` เซิร์ฟเวอร์รุ่นเก่าบางตัว ... จะประมวลผลเมธอดที่ระบุยุคไม่ชัดเจน `legacy_peer`เช่น `requireModern()` ตามความหมายของรุ่นเก่า" | stdio **ไคลเอ็นต์รุ่นเก่าของ SDK จะส่ง**: และ (และได้รับ `tools/call`) คุณจะได้ใช้เวอร์ชัน 2025 ก็ต่อเมื่อเลือกแพ็กเกจนั้น (ยังคงปฏิเสธ trace ว่าเป็น) |
| `SilentDowngradeTest.legacyClientIsADeliberateChoice` | แนวปฏิบัติ: ทำให้การดาวน์เกรดเป็นทางเลือกที่เห็นได้ชัด `initialize` trace ที่ทั้ง `notifications/initialized` และ `2025-11-25`สำเร็จพิสูจน์ว่า `requireModern()` , และ `legacy`. | ปฏิเสธ trace นั้น |
| `SilentDowngradeTest.traceGuardRejectsMixedEras` | แนวปฏิบัติ: ตัวตรวจสอบ trace ของห้องทดลอง `server/discover` เมื่อทำการตรวจสอบ `initialize` จะส่งข้อผิดพลาด `conflict`แม้อนุญาตให้ใช้รุ่นเก่าก็ตาม `requireModern()` การเบี่ยงเบนจากข้อความตามตัวอักษรของข้อกำหนดโดยเจตนาของห้องทดลอง ดูที่ | ตัดสินใจว่าจะเปลี่ยนไปใช้รุ่นเก่าเมื่อใด |
| `PermissionTest.permissionErrorOnTheProbeNeverFallsBack` | `-32010` หากไม่มีโทเค็น ยุคจะยังคงเป็นรุ่นใหม่ และ (`--guard-discover`) คือ `PermissionDenied`พร้อมข้อความ "ข้อผิดพลาด JSON-RPC -32010: ปฏิเสธการอนุญาต: กำหนด | ยังคงผ่าน [แนวปฏิบัติ: แก้ไขข้อมูลรับรอง อย่าดาวน์เกรด](../../README.md#decide-when-to-fall-back) |
| `PermissionTest.permissionErrorOnACallFailsWithoutDowngrading` | เมื่อทำการตรวจสอบ HTTP 401 และ 403 จะส่งข้อผิดพลาด `get_forecast` และมีเพียง `failed` ที่ถูกส่งออกไป WEATHER_TOKEN". `requireModern()` ของ SDK จะยังคงใช้การ | ท้าทาย |
| `PermissionTest.http401And403NeverTriggerDowngrade` | หรือ `PermissionDenied`แนวปฏิบัติ: 401 และ 403 เกิดจาก `server/discover` การอนุญาต `McpHttpStatusException` ไม่ใช่การกำหนดเวอร์ชัน `WWW-Authenticate` ท้ายที่สุด (`resource_metadata=` อย่างแท้จริง `insufficient_scope`). | ข้อความสุดท้าย [การ](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)ไม่ใช่การกำหนดเวอร์ชัน |
| `PermissionTest.httpEmpty400FallsBackOnlyWhenAllowed` | การตอบกลับ 400 ที่ไม่มีเนื้อหาทำให้ไคลเอ็นต์แบบเข้มงวดโยนข้อผิดพลาด `DowngradeRefused`. เมื่ออนุญาตให้ใช้ legacy ไคลเอ็นต์ HTTP แบบ legacy จะย้อนกลับไปใช้ที่ URL เดิม และ `get_forecast` ทำงานได้โดยไม่ต้องใช้ข้อมูลรับรองใดๆ นั่นจึงเป็นเหตุผลที่ต้องเลือกเปิดใช้การย้อนกลับนี้ | "บน `400 Bad Request`ไคลเอ็นต์จะ **SHOULD** ตรวจสอบเนื้อหาการตอบกลับก่อนย้อนกลับ"; "หากเนื้อหาว่างเปล่าหรือไม่ใช่ข้อผิดพลาด JSON-RPC สมัยใหม่ที่รู้จัก ให้ย้อนกลับไปใช้ `initialize`" ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)) |
| `OutputSchemaTest.structuredContentMatchesTheOutputSchema` | ถูกต้อง `structuredContent` อยู่ `ok` ในทั้งสองยุค | "เซิร์ฟเวอร์ **MUST** แสดงผลลัพธ์แบบมีโครงสร้างที่เป็นไปตามสคีมานี้" ([เครื่องมือ](https://modelcontextprotocol.io/specification/2026-07-28/server/tools#output-schema)) |
| `OutputSchemaTest.structuredContentThatBreaksTheSchemaIsRejected` | เมื่อใช้ `--bad-output`ไคลเอ็นต์สมัยใหม่จะแสดงเนื้อหาที่ไม่ถูกต้องกลับมาโดยไม่ตรวจสอบ ดังนั้น `Exercise` จึงตรวจสอบเนื้อหาและรายงาน `failed` ("เนื้อหาแบบมีโครงสร้างไม่ถูกต้อง: ..."). ไคลเอ็นต์ legacy ปฏิเสธเนื้อหานั้นเอง ("การตรวจสอบผลลัพธ์การเรียกใช้เครื่องมือล้มเหลว"). เนื้อหาที่ไม่ถูกต้องอยู่บนสายส่ง ดังนั้นเครื่องมือจึงทำงานแล้ว | "ไคลเอ็นต์ **SHOULD** ตรวจสอบผลลัพธ์แบบมีโครงสร้างกับสคีมานี้" (เครื่องมือ) |
| `UnsupportedFeatureTest.unsupportedFeatureIsReportedNotFailed` | ในทั้งสองยุค `resources` และ `get_alerts` เครื่องมือ `unsupported`หลังจากเชื่อมต่อแล้ว คำขอเดียวที่ส่งคือ `tools/list`ไม่มี `resources/list` และ `tools/call` ถูกส่งออกไป | แนวทางปฏิบัติ: กรณีไม่รองรับกับกรณีล้มเหลวต้องแก้ไขต่างกัน ดูที่ [ไม่รองรับไม่ใช่ล้มเหลว](../../README.md#unsupported-isnt-failed) |
| `TraceTest.committedTracesProveOldAndNew` | ตัวป้องกัน trace ของ Java เห็นพ้องกับของ Python ในชุดบทสนทนาที่ `../python/traces`: `before` คือ `legacy` ที่ `2025-11-25`, `after` ผ่าน `requireModern()` โดยไม่มี `initialize`และ `fallback` คือ `legacy` หลังจากได้รับการตอบกลับจาก `-32601` โพรบ | แนวทางปฏิบัติ: ตรวจสอบทุกภาษากับชุดบทสนทนาเดียวกัน |
<!-- markdownlint-enable MD013 -->

## พฤติกรรมของ SDK ที่สังเกตได้

ข้อมูลเหล่านี้มาจากการทดสอบเมื่อ 2026-12-05 ด้วย Java SDK 2.2.0, JDK
25.0.5.1+2, Maven 3.9.11 และ Python 3.13.14 บน Windows

- **ไม่มีการย้อนกลับโดยอัตโนมัติ.** ไคลเอ็นต์สมัยใหม่ไม่เคยส่ง `initialize`และ
  คุณไม่สามารถเปลี่ยนรายการเวอร์ชันของมันได้: เมธอด `protocolVersions()` ของตัวสร้าง
  มีระดับการเข้าถึง package-private (`McpClient.java` L165)และรายการนี้มีค่าเริ่มต้นเป็น
  `[2026-07-28]` (L91). ไคลเอ็นต์ legacy ส่ง `initialize`เสมอ เพื่อ
  รองรับทั้งสองยุค โค้ดของคุณจึงเลือกไคลเอ็นต์เอง ดังที่ `Negotiator` ทำเช่นกัน
- **ไม่มีการโพรบโดยอัตโนมัติ.** ไคลเอ็นต์สมัยใหม่เรียก `server/discover` ก็ต่อเมื่อ
  คุณเรียกใช้ `discover()`หากไม่เรียก การเรียกไปยังเพียร์รุ่นเก่าอาจสำเร็จ
  โดยไม่มีการแจ้งเตือน ดังที่ `sdkPinnedModeSkipsTheProbeSoTheTraceGuardCatchesIt` แสดงให้เห็น
- **การไม่มี `resultType` ถือเป็น `complete`.** การตอบกลับปี 2025 ไม่มี
  `resultType`และไคลเอ็นต์สมัยใหม่ยอมรับการตอบกลับนั้น
  [README ของบทเรียน Java 18](../../../18-multi-round-trip/solution/java/README.md#what-the-java-sdk-does-and-doesnt-do-here)
  อธิบายช่องว่างเดียวกันนี้
- **การตอบกลับ `{}` ถอดรหัสได้เป็น `DiscoverResult`.** SDK เติมค่าเริ่มต้นให้
  และบันทึกคำเตือน `Negotiator` ตรวจสอบการตอบกลับดิบเพื่อหา
  `supportedVersions`ดังนั้น `{}` จึงถือเป็น legacy
- **ไคลเอ็นต์สมัยใหม่ไม่ตรวจสอบ `outputSchema`.** `Exercise` ตรวจสอบ
  `structuredContent` โดยใช้ `JsonSchemaValidator`
  (`McpJsonDefaults.getSchemaValidator()`).
- **ของ SDK เอง `outputSchema`** ไคลเอ็นต์ legacy ตรวจสอบ
  `enableCallToolSchemaCaching(true)`เมื่อคุณเปิดใช้
  `IllegalArgumentException` ("การตรวจสอบผลลัพธ์การเรียกใช้เครื่องมือล้มเหลว"). เมื่อเปิดการแคช
  ไคลเอ็นต์ยังส่ง `tools/list` ภายใน `initialize()`ด้วย ซึ่งเป็นเหตุผลที่
  trace การย้อนกลับลงท้ายด้วย `tools/list`.
- **`-32022` จะถูกลองใหม่หนึ่งครั้ง** โดยใช้เวอร์ชันแรกในบรรดาเวอร์ชันของไคลเอ็นต์ที่
  รายการ `supported` ของข้อผิดพลาดมีอยู่ มิฉะนั้นไคลเอ็นต์จะโยนข้อผิดพลาด
  `McpException`. `-32021` มาถึงในรูปแบบ `McpMissingClientCapabilityException`,
  คลาสย่อยของ `McpException`.
- **ข้อผิดพลาด HTTP ยังคงเก็บรายละเอียดไว้.** `McpHttpStatusException` มี
  `statusCode()`, `headers()`และ `body()`ดังนั้นคุณจึงอ่าน
  `WWW-Authenticate` challenge และเริ่มขั้นตอนการยืนยันตัวตนได้
- **การขนส่ง stdio สมัยใหม่ทิ้งบรรทัดที่ไม่ใช่ JSON-RPC**, ดังนั้นเพียร์ที่ส่ง
  ข้อมูลขยะจึงดูเหมือนเพียร์ที่เงียบไป: โพรบจบลงด้วย
  `McpTimeoutException`.
- **การย้อนกลับของ stdio จะเริ่มเพียร์ใหม่.** ไคลเอ็นต์ทั้งสองไม่ได้ใช้
  การขนส่งร่วมกัน ดังนั้นไคลเอ็นต์ legacy จึงเริ่มโปรเซสใหม่ ส่วน HTTP นั้น
  จะใช้ URL เดิม

## สิ่งที่คาดว่าจะไม่รองรับ

สิ่งเหล่านี้เป็นความสามารถที่ Java SDK 2.2.0 ไม่มี การทดสอบถือว่าสิ่งเหล่านี้เป็น
สิ่งที่คาดหมาย ไม่ใช่ความล้มเหลว:

- **โหมดสองยุคแบบอัตโนมัติ.** ของ Python `mode="auto"` และของ TypeScript
  `versionNegotiation: { mode: 'auto' }` ไม่มีสิ่งที่เทียบเท่าใน Java;
  หลักฐานอยู่ใน [พฤติกรรมของ SDK ที่สังเกตได้](#observed-sdk-behavior). ดังนั้น
  ของ Python `test_sdk_auto_mode_downgrades_on_a_bare_401` จึงไม่มีสิ่งที่เทียบเท่าใน Java
  : ไม่มีโหมดอัตโนมัติที่จะปรับลดระดับ
- **การเลือกเวอร์ชันโปรโตคอลบนไคลเอ็นต์สมัยใหม่.**
- **การตรวจสอบสคีมาผลลัพธ์บนไคลเอ็นต์สมัยใหม่.** `Exercise` ทำเช่นนั้น
- **การปฏิเสธกรณีที่ไม่มี `resultType`.** ผลลัพธ์ที่ถอดรหัสแล้วไม่ได้ระบุ
  ว่าฟิลด์นั้นไม่มีอยู่หรือไม่ ดังนั้นตัวป้องกัน trace จึงเป็นการตรวจสอบเพียงอย่างเดียว
- **ส่วนขยาย รวมถึง Tasks.** ดู
  [การ์ด](../../cards/java.md#tier-and-extensions).

## SDK อย่างเป็นทางการ ไม่ใช่ LangChain4j

ชุดทดสอบนี้ใช้ `io.modelcontextprotocol.sdk:mcp`ซึ่งเป็น Java SDK อย่างเป็นทางการบน
รายการ [SDK](https://modelcontextprotocol.io/docs/sdk). LangChain4j ไม่ใช่
MCP SDK อย่างเป็นทางการ และตัวอย่าง LangChain4j ไม่ได้แสดงการเป็นไปตามข้อกำหนด ณ วันที่ 2026-07-28
Spring AI 2.1.0 สร้างขึ้นบน SDK อย่างเป็นทางการ แต่ยังคงใช้โปรโตคอล
legacy เว้นแต่คุณจะกำหนด `protocol: MODERN`; ดู
[การ์ด](../../cards/java.md#choose-the-library).

## ยังไม่ได้ตรวจสอบยืนยัน

- **CI ตัวอย่าง.** โฟลเดอร์นี้ลงทะเบียนไว้ใน `.github/samples.json`และ
  `python .github/scripts/samples_ci.py --run` ผ่านการทดสอบในเครื่องแล้ว (19 การทดสอบ).
  ยังไม่ได้รันใน GitHub Actions งาน Maven ต้องใช้ Python บน
  runner เพื่อเริ่มเพียร์
- **macOS และ Linux.** ทดสอบเฉพาะ Windows เท่านั้น เพียร์และระยะหมดเวลาไม่ได้
  ขึ้นอยู่กับระบบปฏิบัติการ แต่บรรทัดในบันทึกอาจแตกต่างกัน
- **Spring AI `protocol: MODERN`.** ชุดทดสอบนี้ใช้ SDK โดยตรง
- **`-32022`, `-32020`และ `-32021` จากเพียร์จริง.** ไม่มีเพียร์ที่ตรึงไว้ตัวใดส่ง
  สิ่งเหล่านี้ ดังนั้นการทดสอบเหล่านี้จึงใช้การขนส่งจำลอง
- **HTTP 5xx, 405, 3xx และการหมดเวลาของ HTTP.** `Negotiator` ถือว่าสิ่งเหล่านี้เป็น
  เหตุขัดข้อง (`PeerUnavailable`)แต่ไม่มีเพียร์ที่ตรึงไว้ตัวใดส่งสิ่งเหล่านี้ ดังนั้นจึงไม่มีการทดสอบใด
  ครอบคลุมกรณีเหล่านี้
- **บรรทัดข้อมูลขยะใน trace.** การขนส่ง stdio สมัยใหม่ทิ้งบรรทัดนี้
  ก่อนที่ `RecordingTransport` จะเห็น ดังนั้น trace จึงแสดงเรื่องนี้ไม่ได้
- **`modern_peer.py`.** ต้องใช้ Python SDK ชุดทดสอบนี้ใช้
  ไลบรารีมาตรฐาน `auth_error_peer.py` โดยใช้โทเค็นเป็นเพียร์สมัยใหม่ ดังนั้น
  คุณจึงไม่ต้องติดตั้งอะไรสำหรับ Python
- **การตรวจสอบอื่นๆ ของ Python.** `RegistrationTests` ตรวจสอบการลงทะเบียนของเซิร์ฟเวอร์ Python และ
  `x-mcp-header` บันทึกบทสนทนาใหม่
  `test_fresh_captures_match_the_committed_traces` ด้วย Python SDK ชุดทดสอบนี้ทดสอบเฉพาะฝั่งไคลเอ็นต์ จึงไม่มีทั้งสองอย่างนี้
  ด้วย Python SDK ชุดทดสอบนี้ทดสอบเฉพาะฝั่งไคลเอ็นต์ จึงไม่มีทั้งสองอย่างนี้

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
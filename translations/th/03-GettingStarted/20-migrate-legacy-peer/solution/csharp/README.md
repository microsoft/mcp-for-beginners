# ย้ายเพียร์เดือนพฤศจิกายนด้วย C# SDK

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ขับเคลื่อนเพียร์ MCP เก่าและใหม่ที่ตรึงเวอร์ชันเดียวกันด้วย
[โซลูชัน Python](../python/README.md) พร้อมกับ C# SDK,
`ModelContextProtocol` 2.4.1 และพิสูจน์จากข้อมูลบนสายว่าใช้รีวิชันใด อ่าน
ภาพรวม [บทเรียน](../../README.md) และ [การ์ด# C](../../cards/csharp.md)
ก่อน

การทดสอบตัวเองตอบคำถามเดียวกันสำหรับ C# กับที่การทดสอบ Python ตอบ
สำหรับ Python:

- ไคลเอ็นต์เข้าถึง 2026-07-28 ได้หรือไม่โดยไม่ต้องมี `initialize` การจับมือ?
- ไคลเอ็นต์จะย้อนกลับไปใช้ 2025-11-25 เฉพาะเมื่อคุณอนุญาตหรือไม่?
- การลดระดับแบบเงียบ ๆ ทำให้เกิดข้อผิดพลาดอย่างชัดเจนหรือไม่?
- แยกความแตกต่างระหว่าง "ไม่รองรับ" กับ "ล้มเหลว" หรือไม่?

## ข้อกำหนดเบื้องต้น

- **..NET SDK 10.0.404.** โปรเจ็กต์กำหนดเป้าหมายเป็น `net10.0`.
- **Python 3.10 ขึ้นไป** บน `PATH` ของคุณ `python`. CI ใช้ 3.13.17 เพียร์
  ใช้เฉพาะไลบรารีมาตรฐานของ Python จึงไม่ต้องติดตั้งอะไร
  ด้วย pip หากต้องการใช้อินเทอร์พรีเตอร์อื่น ให้ตั้งค่า `PYTHON` ตัวแปรสภาพแวดล้อม
  ตัวอย่างเช่น `$env:PYTHON = "py"`.

แพ็กเกจ NuGet เพียงแพ็กเกจเดียวคือ `ModelContextProtocol` 2.4.1 หลังจาก `dotnet restore`,
การทดสอบตัวเองไม่ต้องใช้เครือข่าย: เพียร์ทุกตัวทำงานบนเครื่องของคุณ และเพียร์ HTTP
รับฟังอยู่ที่ `127.0.0.1`.

## มีอะไรอยู่ในโฟลเดอร์นี้

| ไฟล์ | หน้าที่ |
| --- | --- |
| `MigrationLab.csproj` | แอปคอนโซล ถือว่าคำเตือนเป็นข้อผิดพลาด |
| `Program.cs` | จุดเริ่มต้น ทำการทดสอบตัวเอง `--trace-dir <folder>` ยังเขียน trace แบบ JSON Lines หนึ่งรายการต่อสถานการณ์ด้วย |
| `SelfTest.cs` | การตรวจสอบทั้งเจ็ดรายการ แสดงผล `PASS` หรือ `FAIL` สำหรับแต่ละรายการ และออกด้วยรหัส 1 หากมีรายการใดล้มเหลว |
| `LabPolicy.cs` | กฎของแล็บที่เพิ่มจาก SDK: `ProveRevision`, ส่วน `RequireModern` ตัวป้องกัน trace, `RefusePermissionDowngrade`, `ConnectAsync`, `TryToolAsync`, `TryResourcesAsync`, และ `outputSchema` ตัวตรวจสอบขนาดเล็ก |
| `Wire.cs` | ตัวบันทึกและตัวเปิดใช้งานเพียร์ |

ไม่มีการคัดลอกเพียร์มา การทดสอบตัวเองจะเริ่มเพียร์ที่ตรึงเวอร์ชันไว้ใน
[`../python`](../python/README.md) ด้วย `python`, ดังนั้นทุกภาษาจึงสื่อสารด้วย
ไบต์ชุดเดียวกัน:

| เพียร์ | ใช้เป็น |
| --- | --- |
| `auth_error_peer.py` | เพียร์สมัยใหม่: เซิร์ฟเวอร์ 2026-07-28 แบบเข้มงวด เมื่อมี `WEATHER_TOKEN=let-me-in`, `get_forecast` จะทำงานได้ หากไม่มี การเรียกจะล้มเหลวด้วย `-32010`. `--guard-discover` ปฏิเสธการทดสอบเช่นกัน |
| `legacy_peer.py` | เซิร์ฟเวอร์ 2025-11-25 ที่ตรึงเวอร์ชันไว้ `--discover-error` กำหนดวิธีตอบกลับ `server/discover`. |
| `broken_peer.py` | เพียร์ที่ตายแล้วซึ่งไม่เคยตอบกลับ (`--mode silent`) หรือเขียนข้อมูลที่ไม่ใช่ JSON (`--mode garbage`). |
| `http_peer.py` | เซิร์ฟเวอร์ Streamable HTTP 2025-11-25 ที่ตรึงเวอร์ชันไว้ ซึ่งตอบกลับ `server/discover` ด้วย 400, 401 หรือ 403 |

## เรียกใช้

จากรูทของรีโพซิทอรี:

```powershell
cd 03-GettingStarted\20-migrate-legacy-peer\solution\csharp
dotnet restore
dotnet build --no-restore
dotnet run --no-build
```

ผลลัพธ์ที่คาดไว้ บรรทัดแรกแสดงพาธแบบเต็มบนเครื่องของคุณ และ
เวลาอาจแตกต่างกัน:

```text
Peers: ...\03-GettingStarted\20-migrate-legacy-peer\solution\python (Python: python)
PASS 1 modern peer, no initialize: modern 2026-07-28; sent server/discover, tools/list, tools/call; structuredContent matches outputSchema
PASS 2 old peer falls back: method-not-found (-32601), invalid-params (-32602), implementation-defined (-32000) -> 2025-11-25, call works, trace guard flags it; empty-result fails loudly (JsonException, no initialize)
PASS 3 pinned client refuses downgrade: McpException before initialize; sent server/discover; proof unproven
PASS 4 silent and dead peers are bounded: silent discover -> cancelled, 2025-11-25 in 0.5s; pinned refuses in 0.5s (McpException); dead silent fails in 1.5s (TimeoutException, unproven); dead garbage fails in 1.5s (TimeoutException, unproven)
PASS 5 auth never selects an era: HTTP 401 -> HttpRequestException, no initialize; HTTP 403 -> HttpRequestException, no initialize; HTTP 400 -> 2025-11-25 (pinned refuses); stdio -32010 -> SDK sends initialize, peer answers -32022 (UnsupportedProtocolVersionException); lab wrapper stops it before initialize (PermissionDeniedException) but lets -32601 fall back; pinned SDK sends no initialize but reports a version mismatch, so the trace classifies -32010
PASS 6 unsupported is not failed: resources unsupported, get_alerts unsupported (no request sent); get_forecast without token failed (-32010), still 2026-07-28
PASS 7 output schema negative case: legacy_peer.py (2025-11-25): SDK accepted it, helper failed it; auth_error_peer.py (2026-07-28): SDK accepted it, helper failed it -> $.temperature_c: expected number; 'conditions' is missing
PASS Migration lab self-test: 7 checks in 9.6s, protocol 2026-07-28, ModelContextProtocol 2.4.1.
```

การรันใช้เวลาประมาณ 10 วินาที โดยส่วนใหญ่ใช้ไปกับการเริ่มโปรเซส Python เวลารอทุกครั้ง
มีการจำกัดไว้: เพียร์ที่เงียบจะหมดเวลาทดสอบหลัง 0.5 วินาที เพียร์ที่ตายแล้วจะล้มเหลว
ภายใน 6 วินาที และแต่ละสถานการณ์มีกรอบเวลา 30 วินาที

หากต้องการเก็บ trace บนสายไว้ ให้ส่งโฟลเดอร์:

```powershell
dotnet run --no-build -- --trace-dir traces
```

แต่ละไฟล์มีออบเจ็กต์ JSON หนึ่งรายการต่อข้อความ พร้อมด้วย `seq`, `dir`
(`client->server` หรือ `server->client`), สถานะ HTTP สำหรับสถานการณ์ HTTP,
และ JSON-RPC `message`. trace ของ C# จะไม่ถูกคอมมิต เพราะแต่ละครั้งที่รัน
จะตรวจสอบข้อเท็จจริงเดียวกัน ลบโฟลเดอร์เมื่อใช้งานเสร็จ

## วิธีบันทึกข้อมูลบนสาย

SDK ไม่บันทึกข้อมูลบนสายให้ ดังนั้นแล็บจึงบันทึกไว้ที่ด้านล่างของไคลเอ็นต์:

- **stdio.** `RecordingClientTransport` ครอบ `StdioClientTransport`. โดยจะ
  บันทึกทุก `JsonRpcMessage` รายการที่ไคลเอ็นต์ส่ง และทุกข้อความที่ SDK
  อ่านกลับมา
- **HTTP.** `RecordingHandler`, ใช้ `DelegatingHandler` กับ `HttpClient` ซึ่ง
  `HttpClientTransport` ใช้บันทึกเนื้อความของคำขอแต่ละรายการและสถานะ
  กับเนื้อความของการตอบกลับ

`ProveRevision` จากนั้นจึงตัดสินยุคจากข้อความเหล่านั้นเพียงอย่างเดียว การ
`initialize` ที่สำเร็จ `server/discover`, ตามด้วยคำขอ
ที่มี `io.modelcontextprotocol/protocolVersion` อยู่ใน `_meta`,
แสดงว่าเป็นรุ่นสมัยใหม่ สิ่งอื่นใดถือว่ายังพิสูจน์ไม่ได้

trace สมัยใหม่แบบย่อ ไม่มีการส่ง `initialize` ออกไป และแต่ละคำขอ
มีเวอร์ชันกำกับ:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"result":{"resultType":"complete","supportedVersions":["2026-07-28"],"capabilities":{"tools":{}},...},"id":1}
client->server {"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":2}
client->server {"method":"tools/call","params":{"name":"get_forecast",...,"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":3}
server->client {"result":{"resultType":"complete",...,"structuredContent":{"city":"Seattle","temperature_c":21.5,"conditions":"sunny"},"isError":false},"id":3}
```

trace การย้อนกลับที่ทดสอบกับ `legacy_peer.py --discover-error method-not-found`:

```text
client->server {"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28",...}},"id":1}
server->client {"error":{"code":-32601,"message":"Method not found"},"id":1}
client->server {"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{...}},"id":2}
server->client {"result":{"protocolVersion":"2025-11-25","capabilities":{"tools":{}},"serverInfo":{"name":"legacy-weather","version":"1.4.0"}},"id":2}
```

## สิ่งที่การตรวจสอบแต่ละรายการพิสูจน์

กฎใน **ตัวหนา** เป็นข้อความที่ยกมาจากข้อกำหนด ส่วนแถวที่ระบุว่า *แนวปฏิบัติ* เป็นทางเลือกด้านวิศวกรรมของ
แล็บนี้ ไม่ใช่ข้อกำหนดของสเปก

| การตรวจสอบ | สิ่งที่พิสูจน์ | กฎ |
| --- | --- | --- |
| 1. เพียร์สมัยใหม่ โดยไม่มี `initialize` | เมื่อมี `ProtocolVersion` คงอยู่ `null`, ไคลเอ็นต์จะเจรจา 2026-07-28 ด้วย `auth_error_peer.py`. ข้อมูลบนสายตรงตาม `server/discover`, `tools/list`, `tools/call`ทุกคำขอมีเวอร์ชันอยู่ใน `_meta`. `structuredContent` ตรงกับ `outputSchema`, และ `RequireModern` ผ่าน | ไคลเอ็นต์ที่รองรับทั้งสองยุค **ควร** ทดสอบด้วย `server/discover` ก่อนส่งคำขออื่นใด ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 2. เพียร์เก่าย้อนกลับไปใช้เวอร์ชันเดิม | `-32601`, `-32602`, และ `-32000` เมื่อทดสอบ จะนำไปสู่ `initialize`. `NegotiatedProtocolVersion` ยังคงทำงานได้ `2025-11-25`, `get_forecast` , ระบุว่าเป็นรุ่นเก่า และ `ProveRevision` ส่งข้อผิดพลาด `RequireModern` . ผลลัพธ์ discover ว่างเปล่าจะส่งข้อผิดพลาด `SilentDowngradeException`และไม่ส่ง `{}` ผลลัพธ์ discover ที่ว่างเปล่าจะส่งข้อผิดพลาด `JsonException` และไม่ส่ง `initialize`. | การย้อนกลับ **ต้องไม่** ขึ้นอยู่กับรหัสข้อผิดพลาดเฉพาะรหัสใดรหัสหนึ่ง ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). |
| 3. ไคลเอ็นต์ที่ตรึงเวอร์ชันไว้ปฏิเสธการลดระดับ | เมื่อมี `ProtocolVersion = "2026-07-28"`, ไคลเอ็นต์จะส่งข้อผิดพลาด `McpException` ("ไม่รองรับเวอร์ชันโปรโตคอลที่ร้องขอ '2026-07-28'") หลังการทดสอบและก่อน `initialize`. ข้อมูลบนสายมีเพียง `server/discover`, และยังพิสูจน์ไม่ได้ | ไคลเอ็นต์ที่รองรับเฉพาะรุ่นสมัยใหม่ **ควร** ทดสอบก่อน เพื่อให้ล้มเหลวอย่างแน่นอนและ "แสดงข้อผิดพลาดที่นำไปดำเนินการต่อได้แก่ผู้ใช้" ([การกำหนดเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#backward-compatibility-with-initialization-based-versions)). |
| 4. จำกัดเวลาสำหรับเพียร์ที่เงียบและเพียร์ที่ตายแล้ว | เพียร์ที่เพิกเฉยต่อการทดสอบจะได้รับ `notifications/cancelled` หลังจาก `DiscoverProbeTimeout`หมดเวลา 0.5 วินาที จากนั้น `initialize`, และสิ้นสุดที่ 2025-11-25 เมื่อปักหมุดเวอร์ชันไว้ เพียร์เดียวกันนี้จะล้มเหลวด้วย `McpException`. เพียร์ที่ตายแล้ว ไม่ว่าจะเงียบหรือเขียนข้อมูลมั่ว จะล้มเหลวด้วย `TimeoutException` ภายใน 6 วินาที และ trace ของเพียร์จะยังพิสูจน์ไม่ได้ | เซิร์ฟเวอร์รุ่นเก่าตอบกลับด้วย "ข้อผิดพลาดที่กำหนดโดยการนำไปใช้ (โดยทั่วไปคือ `-32601` หรือ `-32602`) หรือไม่ตอบกลับเลย" ([stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)). ขีดจำกัด 6 วินาทีเป็น *แนวปฏิบัติ*. |
| 5. การยืนยันตัวตนไม่เคยเป็นตัวเลือกยุค | ผ่าน HTTP การตอบกลับ 401 และ 403 จากการทดสอบจะส่งข้อผิดพลาด `HttpRequestException`, และมีเพียง `server/discover` ที่ถูกส่งออกไป ผลลัพธ์ 400 ว่างเปล่าจะย้อนกลับไปใช้ 2025-11-25 และไคลเอ็นต์ที่ปักหมุดเวอร์ชันไว้จะปฏิเสธ ส่วนผ่าน stdio SDK จะตอบกลับ `-32010` การทดสอบด้วยการส่ง `initialize`. `LabPolicy.ConnectAsync` ซึ่งจะบล็อก `initialize` ก่อนถึงสาย และยังทำให้ `-32601` เพียร์ย้อนกลับไปใช้รุ่นเก่าได้ | ไคลเอ็นต์ที่รองรับสองยุค **อาจ** ลองส่งคำขอสมัยใหม่ก่อน และเมื่อเกิด `400 Bad Request` ก็ **ควร** ตรวจสอบเนื้อความ ([Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)). 401 และ 403 มาจาก [การอนุญาต](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization), ไม่ใช่การกำหนดเวอร์ชัน การปฏิเสธไม่ย้อนกลับหลังจาก `-32010` ถือเป็น *แนวปฏิบัติ*: ซึ่งเป็นการเบี่ยงเบนจากตัวบทของสเปกโดยเจตนาของแล็บ |
| 6. ไม่รองรับไม่ใช่ล้มเหลว | เมื่อทดสอบกับเพียร์เก่า `resources` ไม่รองรับ เพราะ `ServerCapabilities.Resources` เป็น `null`, และไม่มีการส่ง `resources/list` ออกไป `get_alerts` ไม่รองรับ เพราะ `tools/list` ไม่มีรายการนี้ และไม่มีการส่ง `tools/call` ออกไป ส่วน `get_forecast` การเรียกที่ไม่มีโทเค็นจะล้มเหลวด้วย `-32010`, และไคลเอ็นต์ยังคงใช้ 2026-07-28 โดยไม่มี `initialize`. | *แนวปฏิบัติ.* ไม่รองรับหมายถึงเลือกเส้นทางอื่น ล้มเหลวหมายถึงตรวจสอบหาสาเหตุ |
| 7. กรณีผลลัพธ์ที่ไม่เป็นไปตามสคีมา | เมื่อมี `--bad-output`, เพียร์ทั้งสองจะส่งกลับ `"temperature_c": "warm"` และไม่มี `conditions`. `CallToolAsync` ทั้งสองยุคจะส่งผลลัพธ์นั้นกลับโดยไม่มีข้อผิดพลาด `TryToolAsync` ตรวจสอบผลลัพธ์กับ `outputSchema` และรายงาน `failed`. | เซิร์ฟเวอร์ **ต้อง** ส่งกลับผลลัพธ์แบบมีโครงสร้างที่สอดคล้องกับสคีมาผลลัพธ์ และไคลเอ็นต์ **ควร** ตรวจสอบความถูกต้อง ([ของ tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)). |

การตรวจสอบแต่ละรายการล้มเหลวด้วยเหตุผลที่ถูกต้อง เมื่อปิดการตรวจสอบสิทธิ์ใน
`RefusePermissionDowngrade` และการตรวจสอบสคีมา การตรวจสอบข้อ 5 และ 7
ล้มเหลว และการรันจบด้วยรหัส 1:

```text
FAIL 5 auth never selects an era: InvalidOperationException: 401: not classified as permission
FAIL 7 output schema negative case: InvalidOperationException: legacy_peer.py: Outcome { Status = ok, ... }
FAIL Migration lab self-test: 5 auth never selects an era, 7 output schema negative case
```

## สิ่งที่ SDK 2.4.1 ทำ

พฤติกรรมเหล่านี้มาจากการรันข้างต้นและจาก
[`McpClientImpl.cs` ที่ v2.4.1](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs).
การทดสอบตัวเองยืนยันแต่ละข้อไว้ ดังนั้นหาก SDK เปลี่ยนแปลงจนพฤติกรรมเหล่านี้เปลี่ยน การ
รันจะล้มเหลว

- **ข้อผิดพลาด JSON-RPC ใด ๆ ในการทดสอบจะทำให้ย้อนกลับ,** ยกเว้น `-32020`, `-32021`,
  และ `-32022`
  ([L380-L392](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L380-L392)).
  ซึ่งรวมถึง `-32010`. SDK ไม่ได้ถือว่าข้อผิดพลาดด้านสิทธิ์เป็นกรณีพิเศษ
  ซึ่งเป็นเหตุผลที่แล็บครอบ `ConnectAsync`.
- **HTTP 400 และ 404 จะย้อนกลับ สถานะอื่นจะไม่ย้อนกลับ**
  ([L393-L408](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L393-L408)).
  401 หรือ 403 จะแสดงเป็น `HttpRequestException`, ดังนั้นเมื่อใช้ HTTP SDK
  จะปฏิเสธการตีความข้อผิดพลาดด้านสิทธิ์ว่าเป็นยุคอยู่แล้ว
- **การหมดเวลาของการทดสอบจะทำให้ย้อนกลับ**
  ([L409-L414](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L409-L414)).
  ไคลเอ็นต์ยังส่ง `notifications/cancelled` สำหรับการทดสอบด้วย
- **ไคลเอ็นต์ที่ปักหมุดเวอร์ชันไว้ยังคงทดสอบ,** แล้วส่งข้อผิดพลาด `McpException` ก่อน
  `initialize`
  ([L437-L449](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L437-L449)).
  ข้อความระบุว่าเซิร์ฟเวอร์ "ดูเหมือนจะต้องการการจับมือ initialize"
  แม้การทดสอบจะถูกปฏิเสธด้วย `-32010`. อ่าน trace เพื่อค้นหา
  สาเหตุที่แท้จริง
- **ผลลัพธ์ discover ที่ว่างเปล่าไม่ใช่สัญญาณให้ย้อนกลับ.** `{}` ส่งข้อผิดพลาด
  `JsonException` เพราะไม่มีสมาชิก `DiscoverResult` ที่จำเป็น ตาราง stdio ของ
  บทเรียนถือว่า "ผลลัพธ์ที่ไม่ใช่ `DiscoverResult`" เป็นรุ่น
  เก่า และแล็บ Python จะย้อนกลับ ส่วนไคลเอ็นต์ C# กลับล้มเหลวอย่างชัดเจน
- **ไคลเอ็นต์ไม่ได้ตรวจสอบความถูกต้องของ `structuredContent`.** `CallToolAsync`
  ส่งคืนเนื้อหาที่ละเมิด `outputSchema` โดยไม่แสดงข้อผิดพลาด ตรวจสอบความถูกต้อง
  ด้วยตนเอง เช่นเดียวกับที่ `TryToolAsync` ทำ
- **ตัวอ่าน stdio ทิ้งบรรทัดที่ไม่ใช่ JSON**
  ([`StreamClientSessionTransport.cs` L166](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/StreamClientSessionTransport.cs#L166)).
  เพียร์ที่เขียนข้อมูลมั่วดูเหมือนเพียร์ที่เงียบ และตัวบันทึก
  มองไม่เห็นบรรทัดเหล่านั้น เพราะทำงานอยู่เหนือ parser

`SchemaCheck` ใน `LabPolicy.cs` ครอบคลุมเฉพาะคีย์เวิร์ดที่สคีมาของแล็บใช้:
`type`, `enum`, `required`, `properties`, `items`, และ `false` สคีมา ใน
การใช้งานจริง ให้ใช้ตัวตรวจสอบ JSON Schema 2020-12 แบบเต็มรูปแบบ

## ยังไม่ได้ตรวจสอบ

ไม่มีการทดสอบกรณีเหล่านี้ ดังนั้น README นี้จึงไม่กล่าวอ้างเกี่ยวกับกรณีเหล่านี้เกินไปกว่า
สิ่งที่ระบุไว้ในซอร์สโค้ดของ SDK:

- **`-32022` เมื่อมีเวอร์ชันที่ตรงกัน หรือไม่มีเวอร์ชันที่ตรงกัน.** เพียร์ที่กำหนดตายตัว
  รองรับเวอร์ชันสมัยใหม่เพียงเวอร์ชันเดียว จึงไม่สามารถเรียกใช้เส้นทาง
  ลองใหม่ของ SDK ได้
  ([L335-L365](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L335-L365)).
- **`-32020` และ `-32021` บนโพรบ.** ไม่มีเพียร์ที่กำหนดตายตัวส่งกรณีเหล่านี้ ซอร์สโค้ด
  ส่งข้อผิดพลาดทั้งสองกรณีกลับไปโดยไม่มีทางเลือกสำรอง
  ([L366-L379](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/src/ModelContextProtocol.Core/Client/McpClientImpl.cs#L366-L379)).
- **HTTP 404, 405, 5xx, การเปลี่ยนเส้นทาง และการหมดเวลาของ HTTP.** `http_peer.py` เท่านั้น
  ตอบกลับด้วย 400, 401 และ 403
- **Linux และ macOS.** การทดสอบตัวเองผ่านบน Windows เท่านั้น CI เรียกใช้การทดสอบนี้บน
  `ubuntu-24.04`ซึ่งยังไม่เคยมีการทดสอบกับโปรเจกต์นี้มาก่อน
- **การเริ่มทำงานแบบเย็น.** เพียร์ที่ตอบกลับจะได้รับระยะเวลา
  `DiscoverProbeTimeout`ตามที่ [C# การ์ด](../../cards/csharp.md) แนะนำ
  ยังไม่มีการวัดผลการทดสอบตัวเองบนเอเจนต์บิลด์ที่มีโหลด
- **OAuth และ `subscriptions/listen`.** แล็บไม่ได้ครอบคลุมทั้งสองอย่าง

กลับไปที่ [ภาพรวมบทเรียน](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# ย้ายเพียร์เดือนพฤศจิกายนใน Python

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ทดสอบโพรบกับเพียร์ MCP รุ่นเก่าและใหม่ที่ตรึงเวอร์ชันไว้ และย้อนกลับไปใช้ 2025-11-25 เฉพาะเมื่อคุณอนุญาต
ให้ทำเช่นนั้น และพิสูจน์จากข้อมูลบนสายสัญญาณว่ามีการใช้รีวิชันใด อ่าน
[ภาพรวมบทเรียน](../../README.md) ก่อน

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Python 3.13.17 ในไดเรกทอรีนี้:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS/และ Linux ให้เปิดใช้งานด้วย `source .venv/bin/activate` แทน มีเพียง
เวอร์ชันที่ตรึงไว้คือ MCP SDK 2.3.0 การทดสอบยังใช้ `jsonschema`ซึ่ง SDK มี
เป็นดีเพนเดนซีอยู่แล้ว หากต้องการเรียกใช้ด้วย pytest ให้ติดตั้ง `"pytest>=9.2.0,<10"` ด้วย

## ในโฟลเดอร์นี้มีอะไรบ้าง

| ไฟล์ | บทบาท |
| --- | --- |
| `modern_peer.py` | เซิร์ฟเวอร์ที่ย้ายระบบแล้ว `MCPServer` จาก SDK 2.3.0 ให้บริการ 2026-07-28 และยังยอมรับแฮนด์เชก `initialize` ด้วย |
| `legacy_peer.py` | เซิร์ฟเวอร์ 2025-11-25 ที่ตรึงเวอร์ชันไว้ `--discover-error` เลือกวิธีตอบกลับ `server/discover`: `method-not-found` (-32601), `invalid-params` (-32602), `implementation-defined` (-32000), `empty-result`หรือ `silent`. |
| `broken_peer.py` | เพียร์ที่ไม่เคยตอบกลับ (`--mode silent`) หรือเขียนข้อมูลที่ไม่ใช่ JSON (`--mode garbage`). |
| `auth_error_peer.py` | เพียร์ 2026-07-28 แบบเข้มงวดที่ปฏิเสธการเรียกใช้ด้วย -32010 เว้นแต่จะตั้งค่า `WEATHER_TOKEN=let-me-in` ไว้ `--guard-discover` และยังปฏิเสธโพรบด้วย |
| `http_peer.py` | เพียร์ Streamable HTTP ภายในเครื่องที่ตอบโพรบด้วย 401, 403 หรือ 400 ว่างเปล่า ใช้สำหรับการทดสอบเท่านั้น |
| `frozen_wire.py` | ตัวช่วย JSON-RPC จากไลบรารีมาตรฐานสำหรับเพียร์ที่ตรึงเวอร์ชันไว้ โดยไม่ได้นำเข้า SDK ดังนั้นการอัปเกรดจึงเปลี่ยนไบต์ที่ส่งไม่ได้ |
| `probe_client.py` | ไคลเอ็นต์: ทรานสปอร์ตที่บันทึกข้อมูล นโยบายการย้อนกลับ และ `prove_revision`. |
| `observe_learn.py` | การสังเกตการณ์ `--live` ปลายทาง Learn สาธารณะโดยสมัครใจและระบุชัดเจน: การค้นพบหรือการแสดงรายการแค็ตตาล็อกเก่าที่เลือกแยกต่างหาก ไม่ใช่การเรียกใช้เครื่องมือ |
| `traces/*.jsonl` | ทรেসก่อนหน้า หลังจากนั้น และการย้อนกลับที่คอมมิตไว้ |
| `test_migration.py` | การทดสอบออฟไลน์ 25 รายการ รวมถึงการตีความหลักฐานจากระยะไกลที่มีวันที่กำกับ |

## เรียกใช้

ลองใช้กับเพียร์แต่ละตัว ค่าเริ่มต้นของการหมดเวลาโพรบคือ 10 วินาที เพราะการเริ่มต้น
`MCPServer` อาจใช้เวลาสองสามวินาที

```powershell
python -W error probe_client.py --peer modern
python -W error probe_client.py --peer legacy
python -W error probe_client.py --peer legacy --allow-legacy
python -W error probe_client.py --peer guarded --allow-legacy
python -W error probe_client.py --peer legacy-silent --allow-legacy --probe-timeout 1
```

ผลลัพธ์ที่คาดไว้ตามลำดับ:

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

PermissionDeniedError: server/discover was refused with -32010: Permission denied: set WEATHER_TOKEN
Trace proves: unproven (requests were answered, but no handshake or discovery succeeded)

Negotiated: legacy 2025-11-25 (no reply to server/discover within 1s)
get_forecast: ok - structured content matched the output schema {'city': 'Seattle', 'temperature_c': 21.5, 'conditions': 'sunny'}
resources/list: unsupported - the peer doesn't advertise the resources capability
Trace proves: legacy 2025-11-25 (initialize negotiated 2025-11-25)
```

คำสั่งที่สองและสี่จะออกด้วยรหัส 1 เพิ่ม `--trace my-run.jsonl` ลงใน
คำสั่งใดก็ได้เพื่อเก็บทรेस JSON Lines ไว้

หากต้องการเขียนทรेसที่คอมมิตไว้ใหม่ ให้เรียกใช้ `python -W error probe_client.py --record-traces`.
ผลลัพธ์มีความเสถียรระดับไบต์ ดังนั้น `git diff traces` จะยังว่างเปล่า เว้นแต่ SDK หรือ
เพียร์จะเปลี่ยนข้อมูลที่ส่งผ่านสายสัญญาณ

ส่วน [การสังเกตการณ์จากระยะไกล](../../remote-observations/README.md) ใช้เปรียบเทียบ
เพียร์ที่ตรึงเวอร์ชันไว้กับปลายทางสาธารณะที่มีวันที่กำกับ คำสั่งเครือข่ายต้องใช้
`--live`; ไม่มีการทดสอบใดด้านล่างติดต่อบริการดังกล่าว

## ตรวจสอบ

```powershell
python -W error -m unittest -v test_migration
```

หรือหากติดตั้ง pytest ไว้แล้ว `python -m pytest -q`คาดว่าจะได้
`Ran 25 tests` และ `OK`ผลลัพธ์ การทดสอบ
ใช้เวลาประมาณ 20–60 วินาที โดยส่วนใหญ่ใช้ไปกับการเริ่มกระบวนการของเพียร์ เพียร์ทุกตัว
ทำงานภายในเครื่อง จึงไม่ต้องใช้เครือข่าย การทดสอบที่รอเพียร์เงียบจะใช้
การหมดเวลา 0.5 วินาทีที่ส่งให้การทดสอบ และไม่มีการหน่วงเวลาโดยเจตนา

| การทดสอบ | สิ่งที่พิสูจน์ได้ |
| --- | --- |
| `test_discover_success_runs_modern` | (a) เพียร์ `DiscoverResult` เลือก 2026-07-28 และคำขอเดียวก่อนใช้เครื่องมือคือ `server/discover`. |
| `test_unsupported_version_error_retries_without_fallback` | (b) ข้อผิดพลาดที่รู้จัก `-32022` ด้วย `data.supported` ลองซ้ำหนึ่งครั้งโดยใช้เวอร์ชันที่ทั้งสองฝ่ายรองรับ และไม่ส่ง `initialize`การทดสอบนี้ทำงานกับเพียร์ SDK และเพียร์แบบเข้มงวด |
| `test_no_mutual_version_never_falls_back` | (b) เพียร์ `-32022` ที่ไม่มีเวอร์ชันที่ทั้งสองฝ่ายรองรับจะทำให้เกิด `NoMutualVersionError`ไม่ใช่การย้อนกลับ |
| `test_other_modern_errors_never_fall_back` | `-32020` และ `-32021` พิสูจน์ว่าเพียร์เป็นรุ่นใหม่ จึงไม่ทำให้เกิดการย้อนกลับ |
| `test_unrecognized_legacy_replies_fall_back_when_allowed` | (c) -32601, -32602, -32000 และผลลัพธ์ที่ไม่ใช่การค้นพบ ล้วนทำให้ย้อนกลับ ดังนั้นการย้อนกลับจึงไม่ได้ผูกกับรหัสข้อผิดพลาดเพียงรหัสเดียว |
| `test_silent_peer_times_out_then_falls_back_when_allowed` | (d) หากไม่มีการตอบกลับภายในเวลาที่กำหนดไว้ การทำงานจะย้อนกลับเมื่ออนุญาต และถูกปฏิเสธหากไม่อนุญาต |
| `test_dead_peer_fails_within_the_bound` | เพียร์ที่ไม่ตอบกลับทั้งโพรบและ `initialize` จะทำงานล้มเหลวภายในเวลาที่กำหนด และทรेसยังคงไม่มีหลักฐานยืนยัน |
| `test_client_requiring_modern_fails_loudly_on_old_peer` | การลดระดับอย่างเงียบ ๆ จะล้มเหลว: ไคลเอ็นต์ที่กำหนดให้ต้องใช้ 2026-07-28 จะทำให้เกิด `DowngradeRefusedError`และ `require_modern` ทำให้เกิดข้อผิดพลาด `SilentDowngradeError`. |
| `test_sdk_pinned_mode_skips_the_probe_so_the_trace_guard_catches_it` | `Client(mode="2026-07-28")` จะไม่ส่งโพรบ เพียร์เก่าทำงานด้วย `tools/call`จากนั้น SDK ปฏิเสธคำตอบ และตัวป้องกันทรेसจะแจ้งข้อผิดพลาด |
| `test_permission_error_on_the_probe_never_falls_back` | ข้อผิดพลาดสิทธิ์ -32010 จากโพรบไม่ทำให้เกิด `initialize`. |
| `test_permission_error_on_a_call_fails_without_downgrading` | การเรียกใช้ที่ถูกปฏิเสธถือเป็นความล้มเหลวในยุคใหม่ ไม่ใช่เหตุผลให้ลดระดับ เมื่อใช้โทเค็น การเรียกใช้เดียวกันจะสำเร็จ |
| `test_http_401_and_403_never_trigger_downgrade` | HTTP 401 และ 403 จากโพรบทำให้เกิด `PermissionDeniedError` แม้จะอนุญาตให้ใช้เวอร์ชันเก่าก็ตาม |
| `test_http_empty_400_falls_back_only_when_allowed` | HTTP 400 ว่างเปล่าถือเป็นหลักฐานของเวอร์ชันเก่า จึงย้อนกลับเฉพาะเมื่อได้รับอนุญาต |
| `test_sdk_auto_mode_downgrades_on_a_bare_401` | อธิบายว่าเหตุใดนโยบายของแล็บจึงเข้มงวดกว่า: SDK 2.3.0 `mode="auto"` ลดระดับเมื่อพบ 401 เปล่า ๆ |
| `test_structured_content_matches_the_output_schema` | `structuredContent` ตรวจสอบความถูกต้องกับค่าที่ประกาศไว้ `outputSchema`. |
| `test_structured_content_that_breaks_the_schema_is_rejected` | กรณีเชิงลบ เนื้อหาที่ไม่ตรงตามสคีมาจะถูกปฏิเสธในทั้งสองยุค |
| `test_unsupported_feature_is_reported_not_failed` | หากไม่มีความสามารถหรือเครื่องมือ ระบบจะแจ้งว่า `unsupported` และจะไม่ส่งอะไรเลย |
| `test_committed_traces_prove_old_and_new` | ทรेसที่คอมมิตไว้พิสูจน์ว่า 2025-11-25 (ก่อน), 2026-07-28 (หลัง)และมีการย้อนกลับโดยเจตนา |
| `test_fresh_captures_match_the_committed_traces` | การบันทึกข้อมูลใหม่ตรงกับทรेसที่คอมมิตไว้ ดังนั้นการเปลี่ยนแปลงบนสายสัญญาณที่เกิดขึ้นอย่างเงียบ ๆ จะทำให้ CI ล้มเหลว |
| `test_x_mcp_header_is_validated_at_registration` | `x-mcp-header` กับ `float` พารามิเตอร์จะทำให้เกิดข้อผิดพลาด `InvalidSignature` เมื่อลงทะเบียนเครื่องมือ |
| `test_observer_refuses_legacy_without_sending_initialize` | การสังเกตการณ์รุ่นใหม่ที่ล้มเหลวจะไม่เริ่มแฮนด์เชกแบบเก่าอย่างเงียบ ๆ |
| `test_explicit_legacy_observer_lists_without_calling_tools` | การเลือกใช้เวอร์ชันเก่าแยกต่างหากจะบันทึกรีวิชันที่เจรจาตกลงกัน และแสดงหน้าหนึ่งของแค็ตตาล็อกโดยไม่เรียกใช้เครื่องมือ |
| `test_observer_does_not_report_auth_failure_as_legacy_support` | HTTP 401 และ 403 ยังคงเป็นข้อผิดพลาด ไม่ใช่การสังเกตการณ์ความเข้ากันได้ที่สำเร็จ |
| `test_cli_requires_live_opt_in_before_writing_or_connecting` | การละเว้น `--live` จะทำให้ล้มเหลวก่อนเชื่อมต่อเครือข่ายหรือสร้างไฟล์เอาต์พุตใด ๆ |
| `test_dated_remote_traces_never_certify_modern_support_from_a_legacy_catalog` | ข้อมูลที่บันทึกจาก Learn ซึ่งมีวันที่กำกับไม่อาจผ่านเกณฑ์หลักฐานบนสายสัญญาณเดือนกรกฎาคมได้ |

หากต้องการตรวจสอบการคอมไพล์ของโฟลเดอร์ ให้เรียกใช้ `python -m compileall -q .`.

กลับไปที่ [ภาพรวมบทเรียน](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
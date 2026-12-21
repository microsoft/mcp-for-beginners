# รายงานสรุปช่องว่างด้านการผลิต: รายงานการนำไปใช้จริง

บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**วันที่รายงาน:** 2026-12-05.
**บรีฟ:** "MCP สำหรับผู้เริ่มต้น: จุดที่หลักสูตรปัจจุบันยังไปไม่ถึงการใช้งานจริง",
ตรวจสอบ ณ `063e064` โดยเทียบกับฉบับเสถียร 2026-07-28
**ฐานสาขา:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**ขอบเขต:** แหล่งข้อมูลภาษาอังกฤษในโมดูล 00–12 เอกสารระดับราก และ CI ไม่มีการแก้ไขไฟล์ใดใน
`translations/` หรือ `translated_images/` ไม่ได้แก้ไข

> [!NOTE]
> รายงานนี้ใช้แทนข้อความเกี่ยวกับช่องว่างที่ยังเปิดอยู่ใน
> [บัญชีรายการการย้ายระบบ 2026-07-28](mcp-2026-07-28-migration.md) ในส่วนที่ทั้งสองฉบับ
> ไม่ตรงกัน โดยเก็บบัญชีรายการดังกล่าวไว้ตามเดิมเป็นประวัติการตรวจสอบที่ระบุวันที่

## วิธีอ่านผลลัพธ์

**เกตสำหรับไคลเอนต์/เซิร์ฟเวอร์ที่ขาดไปได้ถูกนำมาใช้แล้ว.** การปรับแผนให้ตรงกัน
เมื่อวันที่ 5 ธันวาคมพบว่าเดิมทีเกตทดสอบเฉพาะเซิร์ฟเวอร์ การติดตามผล
เพิ่มสถานการณ์ไคลเอนต์ต้นทางที่กำหนดทั้งหมด 32 สถานการณ์ และไคลเอนต์เชิงลบ พร้อมเก็บ
หลักฐานไว้ แถวเมทริกซ์ทั้ง 36 แถวผ่านตามเกณฑ์/ฟิกซ์เจอร์
สำหรับการสอนด้านล่าง ไม่ใช่การรับรองความพร้อมใช้งานจริง ความล้มเหลวของ
เซิร์ฟเวอร์มาตรฐาน 5 รายการได้รับการแก้ไขแล้ว ส่วนอีก **29 รายการยังคงระบุไว้อย่างชัดเจนว่า
ไม่ได้ดำเนินการในขอบเขตของบทเรียน**.

- **ทดสอบแล้ว** หมายถึงมีการทดสอบที่เช็กอินไว้ซึ่งทดสอบพฤติกรรมดังกล่าวและผ่านใน
  สภาพแวดล้อมด้านล่าง
- **สอนแล้ว** หมายถึงบทเรียนอธิบายกฎ แต่ตัวอย่างในหลักสูตรไม่มีส่วนที่
  เรียกใช้งานได้ โดยระบุเหตุผลไว้แล้ว
- **ยังไม่ได้ตรวจสอบ** หมายถึงการตรวจสอบที่ไม่ได้ดำเนินการ พร้อมระบุเหตุผล
- สถานะ OK ในเมทริกซ์ช่องว่างหมายถึงได้ดำเนินการตามที่บรีฟแนะนำแล้ว และฟิกซ์เจอร์หรือการทดสอบผ่าน
  ไม่ได้เป็นการรับรองการ
  นำไปใช้ทุกรูปแบบในหลักสูตร

## สภาพแวดล้อม

| เครื่องมือ | เวอร์ชันที่ใช้ | เป้าหมายของที่เก็บ |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (ไม่มีในเครื่องบิลด์; ยังไม่ได้ตรวจสอบบนแพตช์ที่แน่นอน) |
| `mcp` (Python SDK) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| .NET SDK | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| การตรวจสอบความสอดคล้องต้นทาง | `@modelcontextprotocol/conformance@0.2.0-alpha.12` ที่ `c37eec8` | ดู [การปักหมุดเวอร์ชันที่สอดคล้อง](#open-decisions-and-defaults) |

การรันในเครื่องทั้งหมดทำบน Windows 11 การกู้คืนแพ็กเกจใช้มิเรอร์ภายใน ดังนั้นการกู้คืนจาก
npm หรือ PyPI สาธารณะยังไม่ได้ตรวจสอบ

สภาพแวดล้อมในเครื่องด้านบนแตกต่างจาก
[การรัน GitHub Actions ที่สังเกตได้](#observed-github-actions)การสังเกตการณ์
[จากระบบระยะไกลตามวันที่](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ใช้ไคลเอนต์ Python ตัวเดียวกัน โดยไม่มีข้อมูลรับรองหรือการเรียกใช้เครื่องมือ

## การทำซ้ำส่วนที่ 10

| คำสั่ง | ผลลัพธ์ |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | การทดสอบผ่าน 5 รายการ รวมถึงการยอมรับ Origin localhost/127.0.0.1 และการปฏิเสธ Origin จากภายนอก |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | การทดสอบผ่าน 5 รายการ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | ผ่าน 8 รายการ |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | ผ่าน 18 รายการ |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | ผ่าน 6 รายการ |

รันคำสั่งทั้งห้าซ้ำเมื่อวันที่ 5 ธันวาคม หลังการเปลี่ยนแปลงการสังเกตการณ์จากระบบระยะไกล
หลังการเปลี่ยนแปลง Origin แบบ loopback ได้รันการทดสอบโปรโตคอล 3.17 และการทดสอบเซิร์ฟเวอร์ต้นทางทั้งสอง
ซ้ำ: เซิร์ฟเวอร์ของบทเรียนมีการตรวจสอบที่ทราบสาเหตุ 29 รายการ ไม่มีรายการที่ไม่คาดคิด และไม่มีรายการเก่าค้างอยู่
ส่วนฟิกซ์เจอร์อ้างอิงผ่านสถานการณ์ที่กำหนดทั้งหมด 37 สถานการณ์
โดยไม่มี baseline ชุดทดสอบการย้ายระบบแบบขยายผ่านแยกต่างหาก **การทดสอบ 25 รายการ
การทดสอบย่อย 21 รายการ**; การทดสอบการสังเกตการณ์ทั้งห้ารายการใช้เฉพาะ loopback หรือเฟรมที่ตรึงไว้เท่านั้น

โพรบตรวจสอบความพร้อม HTTP 3.18 ไม่หมดเวลาอีกต่อไปเมื่อรันครั้งแรกที่ยังไม่อุ่นระบบ วิธีแก้ไข
อยู่ใน [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
ไม่มีการลดความเข้มงวดของ assertion

### CI ตัวอย่างและชุดทดสอบภาษา

ตัวรันตัวอย่างคือ [`samples_ci.py`](../../../.github/scripts/samples_ci.py)ขับเคลื่อนโดย
โดยใช้ [`samples.json`](../../../.github/samples.json)การทดสอบยูนิตของตัวมันเองผ่าน (ผ่าน 55 รายการ
รวมถึงการเลือกชุดทดสอบการย้ายระบบแบบออฟไลน์เมื่อมีการเปลี่ยนแปลงการบันทึกจากระบบระยะไกล).
ผลลัพธ์เหล่านี้เป็นผลแยกตามชุดทดสอบ ไม่ใช่อัตราผ่านของทั้งหลักสูตร

| ระบบนิเวศ | ผลลัพธ์ | ไม่ได้รัน และเหตุผล |
| --- | --- | --- |
| npm (TypeScript) | ผ่าน | ไม่มี |
| pip (Python) | ผ่าน | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` ยังไม่ได้ตรวจสอบ (ต้องใช้โฮสต์ AI Toolkit)คำสั่งชุดทดสอบของโมดูล 05 ผ่าน (ผ่าน 33 รายการ)แต่ยังไม่ได้ตรวจสอบการติดตั้งใน CI เนื่องจากมิเรอร์ตามหลัง `openai==3.61.0`และการปักหมุด Dependabot ต้นทาง |
| NuGet (.NET) | ผ่าน | ไม่มี |
| Maven (Java) | ผ่าน | ไม่มี |
| Cargo (Rust) | ผ่าน | `03-llm-client` และ `06-http-streaming` เซิร์ฟเวอร์ HTTP ต้องใช้คอมไพเลอร์ C สำหรับ `ring`/`aws-lc-sys`; ยังไม่ได้ตรวจสอบบนเครื่องนี้ |
| การตรวจสอบความสอดคล้องต้นทาง | การรันติดตามผลในเครื่อง: สถานการณ์ไคลเอนต์ที่กำหนดทั้ง 32 รายการผ่าน (การตรวจสอบ 402 รายการ); สถานการณ์เซิร์ฟเวอร์ฟิกซ์เจอร์ที่กำหนด 37 รายการผ่าน; ตัวควบคุมเชิงลบทั้งสองล้มเหลวตรงตามที่คาดไว้; เซิร์ฟเวอร์มาตรฐานมีความล้มเหลวที่ทราบ 29 รายการ ไม่มีรายการที่ไม่คาดคิด และไม่มีรายการเก่าค้างอยู่ | GitHub Actions ก่อนหน้านี้ที่ `def2bac38` ครอบคลุมเฉพาะเซิร์ฟเวอร์และความล้มเหลวมาตรฐาน 34 รายการ; ไม่ได้ยืนยันผลการติดตามผล |

คำสั่ง `pytest` เปล่า ๆ ใน `05-AdvancedTopics` เคยรวบรวมโฟลเดอร์แล็บ
แบบเรียกซ้ำ ซึ่งชื่อ `client.py` และ `server.py` ซ้ำกัน
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ตอนนี้จำกัดขอบเขตแล้ว
ให้เหลือเฉพาะชุดทดสอบของโมดูล ซึ่งตรงกับคำสั่ง CI ส่วนแล็บยังคงมี
`unittest` คำสั่งของตัวเอง

### GitHub Actions ที่สังเกตได้

การรัน [การตรวจสอบความสอดคล้อง](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
เสร็จสมบูรณ์เมื่อ **2026-12-05 เวลา 01:58:02 UTC** สำหรับ
`def2bac38bfe60a1c4e59e6d28f708eaef134846`บันทึกแสดงว่า:

- เซิร์ฟเวอร์มาตรฐาน: ความล้มเหลวที่ทราบและกำหนดเป็น baseline 34 รายการ ไม่มีรายการที่ไม่คาดคิด และไม่มีรายการเก่าค้างอยู่
- เซิร์ฟเวอร์ฟิกซ์เจอร์: ไม่มีการตรวจสอบที่กำหนดไว้ซึ่งล้มเหลว
- ฟิกซ์เจอร์เชิงลบ: รหัสออก 1 เฉพาะกับการตรวจสอบเวอร์ชันสามรายการที่คาดไว้

การรัน [CI ตัวอย่าง](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
สำหรับรีวิชันเดียวกันนั้นเสร็จสมบูรณ์เมื่อ **2026-12-05 เวลา 02:08:12 UTC**:
งานทั้ง **58 งาน** สำเร็จ (การเลือกงานร่วมกับงานตัวอย่าง 57 งาน)ซึ่งรวมถึง
การทดสอบ auth ของ TypeScript, ตัวขับ wire, Python/สัญญา .NET และชุดทดสอบ Java/และ Rust
เวิร์กโฟลว์ทำงานบน `ubuntu-24.04`; งานภาษาทั้งห้ารายการของบทเรียน 3.20 ซึ่งรวมถึง
การทดสอบการสังเกตการณ์จากระบบระยะไกลแบบออฟไลน์ที่เพิ่มใหม่ ผ่านทั้งหมด ผลลัพธ์เหล่านี้เป็นผลของงานในเวิร์กโฟลว์
ไม่ใช่อัตราผ่านของกรณีทดสอบทั้งหลักสูตร

การรันเหล่านี้ใช้แทนหลักฐานก่อนหน้าที่ `da9ffd081`รวมถึงข้อสงวนเดิมของรายงานเกี่ยวกับ
การตรวจสอบบน Linux ที่ยังค้างอยู่ก่อนหน้า ทั้งนี้ยืนยันเฉพาะรีวิชันที่ระบุเท่านั้น
งานที่อยู่ในคิวหรือผลผ่านของรีวิชันก่อนหน้าไม่ได้รับรองคอมมิตที่ใหม่กว่า

### การติดตามผลความสอดคล้อง 5 ธันวาคม

เกตใหม่สำหรับ [ไคลเอนต์](../.github/conformance/README.md#sdk-client-and-negative-client)
ไม่มี baseline สำหรับความล้มเหลว สถานการณ์ที่กำหนดทั้ง 32 รายการผ่าน รวมถึงกรณี
issuer-negative, scope step-up, metadata, การสะท้อน header และ MRTR
สถานการณ์ให้ข้อมูลเพิ่มเติมอีกเจ็ดรายการระบุชัดเจนว่าไดรเวอร์นี้ไม่รองรับ
โดยเก็บความล้มเหลวจากต้นทางไว้แยกต่างหาก

ไคลเอนต์ที่ไม่มี metadata ล้มเหลวเฉพาะ
`request-metadata:sep-2575-client-populates-meta`เท่านั้น การทดสอบตัวรันเจ็ดรายการครอบคลุม
ผลลัพธ์ที่หายไป การผ่านโดยไม่คาดคิด และความล้มเหลวที่ไม่ถูกต้อง การทดสอบเกตเวย์จริงสองรายการ
ครอบคลุมสตรีม subscription และ identity metadata ที่ได้รับการแก้ไขแล้ว คำสั่งทั้งห้ารายการใน §10
ยังคงมีจำนวนการผ่านตามที่บันทึกไว้หลังการเปลี่ยนแปลง

baseline มาตรฐานลดจาก 34 เหลือ 29 หลังแก้ไขการตอบกลับ listen แบบ buffered
เพิ่ม metadata เวอร์ชันของ replica และอนุญาต Origin แบบ loopback เท่านั้น
ในพอร์ตภาษาสำหรับ HTTP 3.17
แต่ละรายการที่เหลือมีป้ายกำกับว่า `not implemented in lesson scope`; ส่วน
ตัวอย่างตะกร้าเครื่องมือสองรายการไม่มีความสามารถของฟิกซ์เจอร์ต้นทางเหล่านั้น
แยกต่างหาก ฟิกซ์เจอร์อ้างอิงฉบับเต็มผ่านสถานการณ์เซิร์ฟเวอร์ที่กำหนดทั้ง 37 รายการ
โดยไม่มี baseline ผลฟิกซ์เจอร์นี้ไม่ได้รับรองตัวอย่างในบทเรียน

ม็อกไคลเอนต์ที่ปักหมุด `json-schema-ref-no-deref` ต้องเลือกวงจรชีวิตเวอร์ชันเก่าอย่างชัดเจน การผ่านของมันพิสูจน์การ
จัดการอย่างปลอดภัย ไม่ใช่การ `$ref` รองรับ wire เดือนกรกฎาคม
ไดรเวอร์บันทึกข้อยกเว้นดังกล่าวไว้พร้อมหลักฐาน wire อื่น ๆ

## เมทริกซ์ช่องว่างที่อัปเดตแล้ว

แต่ละแถวคงถ้อยคำของบรีฟสำหรับพื้นที่นั้นไว้ หมายเลขบรรทัดในบรีฟอ้างอิง
ถึงคอมมิตที่ตรวจสอบแล้ว

| พื้นที่ของข้อกำหนด | ก่อนหน้า | ปัจจุบัน | หลักฐาน | สิ่งที่ยังเหลือหรือสิ่งกีดขวาง |
| --- | --- | --- | --- | --- |
| ซองคำขอสมัยใหม่และข้อผิดพลาดของเวอร์ชัน | OK | OK | ซองคำขอที่มีคำอธิบายประกอบใน [เซิร์ฟเวอร์ตัวแรก](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) การตรวจสอบ `-32022` ด้วย `supported`/`requested` | ไม่มี |
| ไคลเอนต์ต้องค้นหาก่อนหรือไม่? | ไม่ถูกต้อง | OK | [Inspector](../03-GettingStarted/13-mcp-inspector/README.md) ระบุแล้วว่า "ไคลเอนต์นี้ค้นหาก่อน" และแสดงคำขอแรกที่ถูกต้องสองรายการ [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) ส่ง `tools/list` เป็นคำขอสมัยใหม่รายการแรกในห้าภาษา | ไม่มี |
| ฟิลด์ตัวตนกับการยืนยันตัวตน | ไม่สอดคล้องกัน | OK | [Security](../02-Security/README.md) และ [Core Concepts](../01-CoreConcepts/README.md) เห็นตรงกันว่า identity เป็น SHOULD และเป็นธรรมเนียมของตัวอย่าง [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | ไม่มี |
| ความเข้ากันได้ของ Stdio และ fallback | ตื้นเขิน | OK | เพียร์ที่ตรึงไว้ใน [บทเรียน 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (การทดสอบ 25 รายการ รวมถึงมาตรการป้องกันการสังเกตการณ์จากระบบระยะไกล) พร้อมพอร์ต TypeScript, C#, Rust และ Java โดยแยกข้อผิดพลาดด้านสิทธิ์ออกจาก fallback | การสังเกตการณ์จากระบบระยะไกลไม่ได้รับรองการรองรับ July บนโฮสต์ |
| ไม่มี sessions; ใช้ handle ที่เซิร์ฟเวอร์ออกให้ | OK | OK | ถ้อยคำ "ตั๋วการอ้างสิทธิ์" ใน [3.17](../03-GettingStarted/17-stateless-core/README.md); ปฏิเสธ handle ของผู้เรียก A สำหรับผู้เรียก B ใน [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ไม่มี |
| HTTP headers ที่จำเป็นและ GET ที่เลิกใช้แล้ว | OK | OK | นำกรณี header เชิงลบกลับมาใช้ใน [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), รวมถึง `test_tools_list_without_mcp_name_passes` | ไม่มี |
| การสะท้อนพารามิเตอร์แบบกำหนดเองและนโยบายเกตเวย์ | ตื้นเขิน | OK | [แล็บเกตเวย์](../05-AdvancedTopics/mcp-gateway-policy/README.md): มีคำอธิบายประกอบที่ไม่ใช่ความลับ `region`, ถูกต้อง/คำอธิบายประกอบที่ไม่ถูกต้อง เนื้อหาไม่ตรงกัน; Python (การทดสอบ 44 รายการ) และ [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | ไม่ได้นำนโยบาย APIM แบบไม่บังคับไปใช้กับเกตเวย์จริง (ยังไม่ได้ตรวจสอบ; ไม่มีทรัพยากรแบบชำระเงิน) |
| การตอบกลับ SSE ที่ถูกทิ้ง การลองซ้ำ | ตื้นเขิน | OK | การทดสอบกรณีเกตเวย์ทิ้งการตอบกลับ (request ID ใหม่จะไม่ทำให้เขียนซ้ำ); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [trace แบบเรียลไทม์](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | trace แบบเรียลไทม์ใช้ transport ในหน่วยความจำ |
| Subscriptions กับการแจ้งเตือนคำขอ | ตื้นเขิน | OK | [บทเรียน 3.19](../03-GettingStarted/19-subscriptions/README.md): ack, filter, subscription ID, ยุติและ listen ใหม่, `test_graceful_close_then_relisten_and_refetch`; [ตัวบันทึก wire](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | เฉพาะ Python |
| ฟิลด์แคชและลำดับ tools ที่คงที่ | OK | OK | การตรวจสอบ 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | ไม่มี |
| แคชส่วนตัว การแบ่งหน้า เศรษฐศาสตร์ของ prompt-cache | ตื้นเขิน | OK | [แล็บ Caching](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: cold/warm/จำนวนครั้งที่หมดอายุ เคอร์เซอร์ที่แตกต่างกัน การสลับผู้เรียก หนึ่งครั้ง `listChanged` การทำให้ใช้ไม่ได้, MRTR ไม่ถูกแคชเลย, วัดความเสถียรของ prompt-prefix แยกต่างหาก); [พอร์ต TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | วัดความเสถียรของ prompt-prefix เป็นจำนวนไบต์ ไม่ใช่จำนวน cache hit ของผู้ให้บริการ |
| ข้อผิดพลาดด้านทรัพยากรและข้อผิดพลาดที่สงวนไว้ | OK | OK | เอกสารอ้างอิงข้อผิดพลาดฉบับย่อใน [คู่มือวันที่ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) ครอบคลุม `-32021`, เซิร์ฟเวอร์รุ่นเก่า `-32002` และช่วงที่สงวนไว้ | ไม่มี |
| เมธอดที่นำออกและ Logging ที่เลิกใช้แล้ว | OK | OK | หมายเหตุเกี่ยวกับระดับบันทึกในบัตรอ้างอิง; `ping` และ `logging/setLevel` ส่งกลับ `404` พร้อม `-32601` ใน [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | ไม่มี |
| การส่งต่อ trace บน MCP hop | SHALLOW | OK | การยืนยัน W3C `traceparent`/`tracestate`/`baggage` ในการทดสอบเกตเวย์; trace ที่เชื่อมโยงกันระหว่างสองโปรเซสใน [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ไม่มีการเรียกใช้แบ็กเอนด์สำหรับส่งออก |
| MRTR และ `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) ปฏิเสธค่าที่ไม่รู้จัก และจำกัดความหมายของ "ไม่มีหมายถึงครบถ้วน" ไว้กับเพียร์รุ่นก่อนหน้า | ไม่มี |
| การขอข้อมูลแบบ URL-mode | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): ปลายทางที่แน่นอน, ความยินยอม, ไม่มีการดึงข้อมูลล่วงหน้า, ไม่มีข้อมูลลับในเฟรม, ลองใหม่เพื่อทราบผล, ไม่มี `elicitation/complete`; ความเท่าเทียมกับ Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | ไม่มีการเปิดเบราว์เซอร์; ปลายทางเป็น fixture แบบ loopback |
| Roots/Sampling เป็นแนวคิดเพื่อความเข้ากันได้ | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) คง URL และการเปลี่ยนเส้นทางไว้; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) เริ่มด้วยอาร์กิวเมนต์ที่ระบุชัดเจน; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) คือ "เรียกโมเดลโดยตรง" | ไม่มี |
| การเจรจาต่อรองส่วนขยายทั่วไป | SHALLOW | OK | คำขอเดียวกันทั้งแบบมีและไม่มีส่วนขยายใน [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) และ [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); ทางเลือกสำรองเมื่อ EMA ไม่รองรับ | ไม่มี |
| นโยบายการเผยแพร่ส่วนขยาย | OUTDATED | OK | Experimental, Beta และ Stable รวมถึงการรองรับในแพ็กเกจ เทียบกับบน wire และบน host ใน [คู่มือวันที่ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ไม่มี |
| Async Tasks | SHALLOW | OK | [แล็บ Tasks](../05-AdvancedTopics/mcp-tasks/README.md): เลือกเข้าร่วม, ทำงานทันทีเทียบกับทำเป็น task, เริ่มใหม่, polling โดยใส่ jitter, `tasks/update`, ผลลัพธ์สุดท้าย, เจตนาการยกเลิก, ผู้เรียกไม่ถูกต้อง; Python (การทดสอบ 21 รายการ) และ C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | สเปก Tasks ที่ตรึงเวอร์ชันไว้ที่ `ext-tasks@cc9aaac`; ไม่มีแล็บ Tasks สำหรับ TypeScript หรือ Rust |
| MCP Apps | OK | OK | การเปรียบเทียบ Host ที่ไม่มี UI ใน [3.15](../03-GettingStarted/15-mcp-apps/README.md) | ไม่มี |
| ส่วนขยายการยืนยันตัวตนแบบจัดการโดยองค์กรและ M2M | MISSING | OK | [วิชาเลือกสำหรับองค์กร](../05-AdvancedTopics/mcp-enterprise-auth/README.md): ทรานสคริปต์ HTTP เจ็ดรายการ, Python (การทดสอบ 33 รายการ) และ TypeScript (13); ผู้รับสารสามกลุ่มที่แตกต่างกัน, การปฏิเสธผู้รับสารไม่ถูกต้อง และทางเลือกสำรองเมื่อไม่รองรับ | มีเฉพาะผู้ออกโทเค็นในเครื่อง: Entra และ Okta จริง, SAML assertions และของ fixture `server/discover` ยังไม่ได้รับการยืนยัน |
| Skills, Server Cards, Events | MISSING | OK | [หน้าเปรียบเทียบ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) พร้อมระยะและวันที่; วิชาเลือกที่มีขอบเขตหนึ่งรายการใน [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (การทดสอบ 17 รายการ); การตรวจสอบ card และ skill ใน [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | ทดสอบ Skills เฉพาะฝั่ง host เท่านั้น |
| OAuth, ข้อมูลเมตาของทรัพยากร, CIMD/DCR | OK | OK | ระบุลำดับการลงทะเบียนไว้ใน [ความปลอดภัย](../02-Security/README.md); คงการทดสอบทางเลือกสำรองของ DCR ไว้ | ไม่มี |
| การตรวจสอบป้องกัน mix-up ตาม RFC 9207 | OK | OK | บทเรียนเชื่อมโยงไปยังกรณี `flow.test.ts` และระบุผู้ออกโทเค็นทั้งสามราย | ไม่มี |
| Scopes และ step-up | SHALLOW | OK | การรวม scopes, การลองใหม่แบบมีขอบเขต, การปฏิเสธยังคงสิทธิ์เข้าถึงเดิม: การทดสอบ step-up ของเกตเวย์ | ไม่มีขั้นตอนเบราว์เซอร์ PKCE (ยังไม่ได้รับการยืนยัน) |
| โทเค็นการรีเฟรชและการค้นหาผู้ออกโทเค็นตาม path | SHALLOW | OK | ลำดับการค้นหาผู้ออกโทเค็นที่มี path และโทเค็นการรีเฟรชที่ถูกปฏิเสธในการทดสอบสำหรับองค์กร; ทั้งสองอย่างไม่ขยายสิทธิ์เข้าถึง | ไม่มี |
| การส่งผ่านโทเค็น, deputy, SSRF, การขโมย handle | OK | OK | "การยึดครอง state-handle" สำหรับ endpoint สมัยใหม่ใน [ความปลอดภัย](../02-Security/README.md) | ไม่มี |
| การวางยาพิษเครื่องมือ, ผลลัพธ์เครื่องมือที่ถูกแทรก, ห่วงโซ่อุปทาน | SHALLOW | OK | เกตออฟไลน์ใน [ค้นพบเทียบกับเชื่อถือ](../06-CommunityContributions/discover-vs-trust/README.md): คำอธิบายที่เปลี่ยนไปต้องได้รับการอนุมัติใหม่, ผลลัพธ์ยังคงเป็นข้อมูล; การตรวจสอบการออกแบบเครื่องมือ | ไม่มี |
| รีจิสทรี/การค้นพบ/การเผยแพร่ | SHALLOW | OK | ในเครื่อง `server.json` ตรวจสอบกับสคีมาที่ตรึงเวอร์ชันไว้; ตรวจสอบความสอดคล้องของตัวตนแพ็กเกจและ namespace; ไม่มีการส่งข้อมูลสาธารณะ | ไม่มี |
| Inspector, สัญญา และการถดถอย | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) ขณะนี้มีสถานการณ์ทดสอบ SDK client ที่กำหนด 32 รายการ และสถานการณ์ fixture-server ที่กำหนด 37 รายการ, บันทึก wire ที่เก็บรักษาไว้ และการควบคุมเชิงลบที่กำหนดความล้มเหลวไว้อย่างแน่นอนสำหรับทั้งสองบทบาท; [ผลการติดตาม](#conformance-follow-up-december-5) | เซิร์ฟเวอร์ Canonical ยังคงมีการตรวจสอบ 29 รายการที่ติดป้ายว่า `not implemented in lesson scope`; ผลลัพธ์ที่สะอาดของ fixture ไม่ได้รับรองเซิร์ฟเวอร์นี้ mock ของ client จาก upstream หนึ่งรายการระบุชัดเจนว่าเป็นแบบ legacy; สถานการณ์ให้ข้อมูลเจ็ดรายการไม่รองรับโดยไดรเวอร์นี้ Inspector 2.17.0 ยังไม่ได้รับการยืนยัน |
| การขยายระบบ, serverless และต้นทุน/เวลาแฝง | SHALLOW | OK | [แล็บสอง replica](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): โปรเซสแยกกัน, store ที่ใช้ร่วมกัน, replica ที่นำกลับมาใช้ใหม่, เวลาแฝงและ trace ที่เชื่อมโยงกัน (การทดสอบ 7 รายการ) | การดีพลอย ACA เป็นวิชาเลือกเสริมและไม่ได้เรียกใช้ (ยังไม่ได้รับการยืนยัน; มีค่าใช้จ่าย) |
| การออกแบบเครื่องมือและผลลัพธ์แบบมีโครงสร้าง | SHALLOW | OK | [การออกแบบเครื่องมือ](../08-BestPractices/tool-design/README.md) (การทดสอบ 37 รายการ): ผลลัพธ์แบบ array และ scalar, สคีมาล้มเหลว, การประกอบแบบมีขอบเขต, เฉพาะในเครื่อง `$ref` | การเลือกเครื่องมือของโมเดลใช้ stub ที่กำหนดผลแน่นอน ไม่ใช่โมเดลที่ใช้งานจริง |
| เคอร์เซอร์แบ่งหน้าว่าง | OK | OK | ทดสอบเคอร์เซอร์ว่างและเคอร์เซอร์ที่ละไว้แยกกันใน [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | ไม่มี |
| การย้ายข้ามภาษา | ไม่สอดคล้องกัน | OK | หนึ่ง [ทรานสคริปต์ wire ที่ใช้ร่วมกัน](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [บัตร](../../../03-GettingStarted/20-migrate-legacy-peer/cards) ต่อภาษา; [เมทริกซ์ความสามารถ](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) พร้อม [ภาพบันทึก Learn ที่ระบุวันที่](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) และ probe สมัยใหม่ที่คาดว่าจะไม่รองรับ | Go และ Ruby มีไว้เป็นเพียงบันทึกอ้างอิง; revision ที่โฮสต์บน Foundry ยังไม่ได้รับการยืนยัน |
| แนวทางสำหรับผู้ร่วมพัฒนาและความเป็นปัจจุบันของหลักฐาน | OUTDATED | OK | [AGENTS.md](../AGENTS.md) ใช้ 00–12, แถว C# 2.4.1 และกฎการแทนที่ที่ระบุไว้อย่างชัดเจน | ไม่มี |

## ความครอบคลุมของรายการตรวจสอบตามข้อกำหนด

| รายการตรวจสอบ | บทเรียน | การทดสอบ | ผลลัพธ์ |
| --- | --- | --- | --- |
| M1 ไม่มีเซสชัน; handle ไม่ใช่การอนุญาต | [3.17](../03-GettingStarted/17-stateless-core/README.md), [ความปลอดภัย](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (ปฏิเสธ handle ของผู้เรียก A สำหรับผู้เรียก B); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ทดสอบแล้ว |
| M2 ไม่มี initialize; ต่อคำขอ `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [เซิร์ฟเวอร์ตัวแรก](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | ทดสอบแล้ว |
| M3 `server/discover`; กฎ probe แบบ stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) และพอร์ต | ทดสอบแล้ว |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ทดสอบแล้ว (Python) |
| M5 ไม่มี `ping`/`logging/setLevel`; ต่อคำขอ `logLevel` | [คู่มือวันที่ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ทดสอบแล้ว |
| M6 Tasks เลือกเข้าร่วม; รับ/อัปเดต/ยกเลิก | [แล็บ Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | ทดสอบแล้ว |
| M7 MRTR `input_required`, ID ใหม่, สถานะผูกมัดแบบทึบแสง | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | ทดสอบแล้ว |
| M8 `resultType`; ปฏิเสธค่าที่ไม่รู้จัก; อนุญาตให้ไม่มีเฉพาะกับเพียร์รุ่นเก่า | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | ทดสอบแล้ว |
| M9 ไม่มีการกลับมาทำต่อของ SSE; ID ใหม่; ความปลอดภัยในการเล่นซ้ำระดับแอป | [แล็บเกตเวย์](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecar](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | ทดสอบแล้ว |
| m1 การเจรจาต่อรองส่วนขยาย | [แล็บ Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [วิชาเลือก Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | ทดสอบแล้ว |
| m2 คีย์ trace ของ W3C ใน `_meta` | [แล็บเกตเวย์](../05-AdvancedTopics/mcp-gateway-policy/README.md), [สอง replica](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | ทดสอบแล้ว |
| m3 กำหนดแน่นอน `tools/list` ลำดับ | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | ทดสอบแล้ว |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; ไม่ใช่ข้อมูลรับรอง | [แล็บเกตเวย์](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | ทดสอบแล้ว |
| m5 `ttlMs`/`cacheScope`; แคชส่วนตัว; TTL ไม่ใช่ polling | [แล็บ Caching](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | ทดสอบแล้ว |
| m6 ทรัพยากรที่ขาดหายไป `-32602`; ยอมรับของเก่า `-32002` | [คู่มือวันที่ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` ทดสอบแล้ว; การยอมรับ `-32002` มีสอนอยู่ (ไม่มี fixture เซิร์ฟเวอร์ทรัพยากรรุ่นเก่า) |
| m7 RFC 9207 `iss` | [ความปลอดภัย](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; การทดสอบสำหรับองค์กร | ทดสอบแล้ว |
| m8 DCR `application_type` | [ความปลอดภัย](../02-Security/README.md), [ทรานสคริปต์สำหรับองค์กร 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` การทดสอบ DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ทดสอบแล้ว |
| m9 ข้อมูลรับรองที่ผูกกับผู้ออกโทเค็น | [ความปลอดภัย](../02-Security/README.md) | `flow.test.ts`; การทดสอบ Python และ TypeScript สำหรับองค์กร | ทดสอบแล้ว |
| m10 JSON Schema 2020-12; ค่า JSON ใดก็ได้; ไม่มีเครือข่าย `$ref`; การประกอบที่มีขอบเขต | [การออกแบบเครื่องมือ](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); การทดสอบเอาต์พุตตามสคีมา 3.20 | ทดสอบแล้ว |
| m11 ไม่มี `elicitation/complete`; โหมด URL สำหรับข้อมูลป้อนเข้าที่ละเอียดอ่อน | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | ทดสอบแล้ว |
| m12 การจัดสรรข้อผิดพลาด | [คู่มือ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` เกตเวย์, `-32021` งาน, `-32022` 3.17 | ทดสอบแล้ว; สอนว่า "ห้ามส่งออก `-32002` หรือ `-32042`" |
| D1 ราก, การสุ่มตัวอย่าง, การบันทึกโพรโทคอล | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ทดสอบการแทนที่แล้ว: การปฏิเสธแฮนเดิลอย่างชัดเจนใน `test_advanced.py`; ต่อคำขอ `logLevel` ใน [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | ทดสอบการแทนที่แล้ว; สอนวันที่มีสิทธิ์ 2027-07-28 ไม่ใช่คำมั่นว่าจะนำออก |
| D2 HTTP+SSE แบบเก่า | [คู่มือ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | แบบเดิมที่ไม่มีการห่อหุ้ม `404` ใน `05-AdvancedTopics/tests/conftest.py` | ทดสอบแล้ว |
| D3 การสุ่มตัวอย่าง `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | ไม่มี | สอนว่าไม่มีตัวอย่างปัจจุบันที่ส่ง Sampling |
| D4 ความเข้ากันได้ของ DCR เท่านั้น | [ความปลอดภัย](../02-Security/README.md) | เก็บการทดสอบทางเลือกสำรองของ DCR ไว้ | ทดสอบแล้ว |
| ขอบเขตตัวเลข PR 2710 | [คู่มือ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ไม่มี | สอนว่าเป็นการแก้ตัวสร้างสคีมาโดยไม่มีส่วนที่ทำงานขณะรัน |
| วงจรชีวิต SEP-2596, กระบวนการ SEP-1850 | [คู่มือ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | ไม่มี | สอนในฐานะกระบวนการ ไม่ใช่ RPC |
| โทเค็นรีเฟรช SEP-2207 | [วิชาเลือกสำหรับองค์กร](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | ปฏิเสธการทดสอบโทเค็นรีเฟรช | ทดสอบแล้ว |
| การสะสมขอบเขตสิทธิ์ SEP-2350 | [แล็บเกตเวย์](../05-AdvancedTopics/mcp-gateway-policy/README.md) | การทดสอบการยกระดับสิทธิ์ | ทดสอบแล้ว |
| ลำดับข้อมูลเมตา AS ของ SEP-2351 | [วิชาเลือกสำหรับองค์กร](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | การทดสอบผู้ออกที่มีพาธ | ทดสอบแล้ว |
| รายการของ PR 2463 = ชุดที่ได้รับอนุญาต ซึ่งอาจว่างเปล่า | [คู่มือ 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [แล็บการแคช](../04-PracticalImplementation/caching/README.md) | การสลับผู้เรียกใน `test_caching.py` | สอนแล้ว; มีการฝึกใช้รายการแยกตามผู้เรียก แต่ไม่ได้ฝึกใช้รายการที่ได้รับอนุญาตว่างเปล่า |
| การแบ่งหน้า: เคอร์เซอร์ว่าง, ขอบเขตสิทธิ์หนึ่งรายการ,/การหน่วงถอยหลังแบบสุ่ม | [การแบ่งหน้า](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | ทดสอบแล้ว |
| การยกเลิกและการจัดกรอบ HTTP | [คุณลักษณะของโพรโทคอล](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` ว่างเปล่า) | ทดสอบแล้ว |
| การส่งสัญญาณคงการเชื่อมต่อ SSE, `X-Accel-Buffering: no` | [คุณลักษณะของโพรโทคอล](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | ทดสอบแล้ว |
| อายุการทำงานของ stdio, การปิดระบบ, ความไม่ซ้ำกันของรหัสคำขอ | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [เรียลไทม์](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | การทดสอบปิด stdin; การทดสอบรหัสคำขอใน [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | ทดสอบแล้ว |
| ไม่มีข้อมูลลับในฟอร์ม; Roots ไม่บังคับใช้; จำกัด completions ไว้ที่ 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | การทดสอบข้อมูลลับในเฟรมใน `test_url_mode.py` | ทดสอบฟอร์มแล้ว; สอนเรื่องขีดจำกัด 100 (ไม่มีตัวอย่างในหลักสูตรที่นำ completion ไปใช้) |
| SEP-2484 เป็นเกณฑ์ของ SEP | [README ความสอดคล้องตามข้อกำหนด](../.github/conformance/README.md) | ไม่มี | สอนแล้ว |
| ส่วนขยาย: Apps (เสถียร) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | โปรเจกต์โฮสต์ Apps ที่มีอยู่ | สอนโดยเปรียบเทียบกับโฮสต์ที่ไม่มี UI |
| ส่วนขยาย: EMA, Client Credentials (เสถียร) | [วิชาเลือกสำหรับองค์กร](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | ทดสอบแล้ว (ผู้ออกในเครื่อง) |
| ส่วนขยาย: Tasks (เบต้า) | [แล็บ Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` คือรหัสงาน; การยกเลิกไม่ใช่การเสร็จสิ้น | ทดสอบแล้ว |
| ส่วนขยาย: Skills, Server Cards, Events (เบต้า) | [หน้าเปรียบเทียบ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | ทดสอบแล้ว (วิชาเลือก) |
| ส่วนขยาย: Experimental | [หน้าเปรียบเทียบ](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | ไม่มี | สอนเรื่องการปักหมุด revision และวิชาเลือกเท่านั้น |

## สรุปการเปลี่ยนแปลง

| ส่วนสรุป | รายการ | สิ่งที่เปลี่ยนแปลง | ไฟล์ | การทดสอบ | ผลลัพธ์ |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | ช่องว่าง 1: การแคชส่วนตัว | ไคลเอ็นต์แคชที่มีผู้ใช้หลักสองราย; หนึ่ง `listChanged` การทำให้แคชใช้ไม่ได้; ไม่แคช MRTR | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | ผ่าน |
| §1, §6.2 | ช่องว่าง 2: การรอฟังและกู้คืน | บทเรียน 3.19 ที่มีสตรีมที่บันทึกไว้สองชุด การรอฟังใหม่ และคีย์การดำเนินการ | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | ผ่าน |
| §1, §6.3 | ช่องว่าง 3: Tasks แบบคงทน | แล็บ Tasks ใน Python และ C# (แพ็กเกจ Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | ผ่าน |
| §1, §6.5 | ช่องว่าง 4: เกตเวย์ | `x-mcp-header` การมิเรอร์, นโยบายที่ยืนยันตัวตนแล้ว, การยกระดับสิทธิ์ และ W3C trace | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | ผ่าน |
| §1, §6.7 | ช่องว่าง 5: เกณฑ์การย้ายระบบ | บทเรียน 3.20 ที่มีเพียร์เวอร์ชันตรึงไว้ในห้าภาษา | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | ผ่าน |
| §2 | การ์ดการย้าย SDK | การ์ด TypeScript, Python, C#, Rust และ Java; Go/บันทึกอ้างอิง Ruby; หมายเหตุระดับและเครื่องมือ | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | ชุดทดสอบบทเรียน 3.20 | ผ่าน |
| §2, §4 | C# 2.4.1 | เปลี่ยนการปักหมุดจาก 2.4.0 หลังการทดสอบถดถอย; เพิ่มแพ็กเกจ Tasks | `.csproj` ไฟล์ในโมดูล 03–05 | ชุดทดสอบ NuGet | ผ่าน |
| §3 | แถวในเมทริกซ์ช่องว่าง | ทั้ง 36 แถวเป็น OK แล้ว โดยมีหมายเหตุสิ่งที่ยังเหลือ | ดู [เมทริกซ์ช่องว่าง](#updated-gap-matrix) | ตามที่ระบุ | ผ่าน |
| §4 | การตรวจสอบความพร้อม 3.18 | การตรวจสอบรอการตอบกลับจริง; ไม่มีการลดความเข้มงวดของ assertion | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | การทดสอบรัน §10 | ผ่าน |
| §4 | ความเท่าเทียมของ Java และ Rust | Java 3.17 เฉพาะส่วนหลัก/ฟิกซ์เจอร์ 3.18 และพอร์ตเพียร์เก่าของ Java 3.20; Rust 3.17 พร้อมการเลือก Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | ชุดทดสอบ Maven และ Cargo | ผ่าน |
| §4 | ข้อควรระวังเกี่ยวกับบริการโฮสต์ | หน้า Foundry ระบุว่าไม่มีการรับรอง revision ของ endpoint ที่โฮสต์ | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ไม่มี (ข้อความ) | เสร็จแล้ว |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | เลิกใช้ป้ายการนำทางแบบเก่า แต่คง URL ไว้; เขียนประโยคเกี่ยวกับวงจรชีวิตใหม่ | README ของบทเรียน | ไม่มี (ข้อความ) | เสร็จแล้ว |
| §5 | เรียลไทม์และ sidecar | "ถามอีกครั้งภายหลัง", "บอกฉันเมื่อมีการเปลี่ยนแปลง", "บอกฉันว่ากำลังดำเนินการอย่างไร" วางไว้เทียบกัน พร้อม trace ข้อผิดพลาดอย่างละหนึ่งรายการ | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | ผ่าน |
| §6.4 | ความยินยอมในโหมด URL | โหมดฟอร์มเทียบกับโหมด URL, ปลายทางที่แน่นอน, ความยินยอม, ไม่มีการดึงข้อมูลล่วงหน้า, ลองใหม่เพื่อดูผลลัพธ์ | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | ผ่าน |
| §6.6 | Discover ไม่ใช่ความน่าเชื่อถือ | Registry, Server Cards, `server/discover` และ `tools/list` เปรียบเทียบแล้ว; ในเครื่อง `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | ผ่าน |
| §6.8 | วิชาเลือกสำหรับองค์กร | การมอบสิทธิ์โดยผู้ใช้, M2M, EMA ID-JAG, ผู้รับข้อมูลสามราย, ทางเลือกสำรอง | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | ผ่าน |
| §6.9 | เรพลิกาสองชุด | โปรเซสแยกกัน, store ที่ใช้ร่วมกัน, เรพลิกาที่สร้างใหม่, เวลาแฝงและ trace | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | ผ่าน; ACA ยังไม่ได้รับการยืนยัน |
| §3 | การออกแบบเครื่องมือ | ผลลัพธ์แบบมีโครงสร้างและความปลอดภัยของสคีมา | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | ผ่าน |
| §3 | ส่วนขยายเบต้า | การเปรียบเทียบที่ระบุขั้นตอน และวิชาเลือก Events หนึ่งรายการ | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | ผ่าน |
| §3, §7 | เกณฑ์ความสอดคล้องตามข้อกำหนด | ชุดทดสอบไคลเอ็นต์และเซิร์ฟเวอร์ที่ปักหมุดไว้; การควบคุมเชิงลบ; การสตรีม/อัตลักษณ์/การซ่อมแซมต้นทางในเซิร์ฟเวอร์มาตรฐาน | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [เกตเวย์](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | สถานการณ์ไคลเอ็นต์ 32 รายการ, สถานการณ์ fixture-server 37 รายการ, การควบคุมเชิงลบทั้งสองรายการ และการทดสอบถดถอยเกตเวย์ | Fixture ผ่านอย่างไม่มีปัญหา; ตัวอย่างบทเรียนยังคงมีการตรวจสอบพื้นฐาน 29 รายการที่ระบุขอบเขตไว้อย่างชัดเจน |
| §7 ภายหลัง | ข้อสังเกตระยะไกลที่ลงวันที่ | บันทึกการตรวจสอบ discovery ในเดือนกรกฎาคมที่ถูกปฏิเสธ และการเชื่อมต่อแบบเก่าที่เลือกอย่างอิสระซึ่งเจรจาได้ 2025-06-18; ไม่มีข้อมูลรับรองหรือการเรียกใช้เครื่องมือ | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | ห้า `RemoteObservationTests` รายการในชุดทดสอบการย้ายระบบ 25 รายการ; ใช้เฉพาะเพียร์ในเครื่องและเฟรมที่เก็บไว้ | ผ่าน; ไม่มีการยืนยันว่ารองรับระยะไกลในเดือนกรกฎาคม |
| §8 | ความครอบคลุม | จับคู่รายการตรวจสอบทุกรายการแล้ว | ดู [ความครอบคลุม](#coverage-of-the-normative-checklist) | ตามที่ระบุ | เสร็จแล้ว |
| §0.7 | แนวทางสำหรับผู้ร่วมพัฒนา | ขอบเขต 00–12, ตาราง SDK ที่ระบุวันที่, กฎการแทนที่ | [AGENTS.md](../AGENTS.md), [บันทึกการเปลี่ยนแปลง](../changelog.md) | ไม่มี (ข้อความ) | เสร็จแล้ว |
| §10 | การแก้ไขชุดรวม | แบบไม่มีการห่อหุ้ม `pytest` ในโมดูล 05 จะรันเฉพาะชุดทดสอบของโมดูล | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | ผ่าน 33 รายการ | ผ่าน |

## นิยามเกณฑ์เสร็จสิ้นของแผนงาน

| ระยะ | เกณฑ์เสร็จสิ้น | สถานะ |
| --- | --- | --- |
| ปัจจุบัน | ไม่มีการกล่าวอ้างทั่วไปเรื่อง handshake หรือการเรียกครั้งแรกในเส้นทางของผู้เรียน | เป็นไปตามเกณฑ์: ปรับบทเรียน Inspector และไคลเอ็นต์ใหม่; ทรานสคริปต์ร่วมส่ง `tools/list` ครั้งแรก |
| ปัจจุบัน | การทดสอบแคชล้มเหลวหากคีย์ข้ามผู้ใช้หลัก | เป็นไปตามเกณฑ์: `test_caching.py` การทดสอบแบ่งพาร์ทิชันและสลับผู้เรียก |
| ปัจจุบัน | CI ระบุเวอร์ชัน upstream, revision และสถานการณ์ที่แน่นอน; fixture เชิงลบทำให้ job ล้มเหลว | เป็นไปตามเกณฑ์: `conformance.yml` ปักหมุดเวอร์ชัน, revision และชุดข้อกำหนด; `broken_server.py` ล้มเหลว `sep-2575`. [หลักฐานจาก GitHub Actions](#observed-github-actions) ที่ revision ที่ระบุ |
| ตอนนี้ | ประเมินแพตช์ .NET แล้ว | ผ่าน: ตรวจสอบ 2.4.1 และอัปเดตเวอร์ชันที่ตรึงไว้แล้ว |
| ถัดไป | บันทึกสตรีมแยกกันสองรายการแล้ว | ผ่าน: ตัวบันทึกข้อมูล wire 3.19 |
| ถัดไป | งานยังคงอยู่หลังจากไคลเอ็นต์รีสตาร์ต; จะไม่มีการใช้ Tasks หากไม่เลือกเปิดใช้ | ผ่าน: `test_tasks.py` |
| ถัดไป | ส่วนหัว/ตรวจสอบความสอดคล้องของเนื้อหาและข้อมูลระบุตัวตนแล้ว | ผ่าน: การทดสอบเกตเวย์ |
| ถัดไป | ไม่มีการทดสอบใดต้องใช้ข้อมูลรับรองสำหรับระบบ production | ใช้เฉพาะผู้ออกใบรับรองในเครื่อง เพียร์แบบ loopback และข้อมูลที่ตรึงไว้เท่านั้น |
| ภายหลัง | เมทริกซ์ความสามารถพร้อมหลักฐานหรือเหตุผลที่ระบุว่า UNVERIFIED สำหรับทุกช่อง | ผ่าน: [เมทริกซ์ความสามารถ](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| ภายหลัง | ข้อสังเกตจากระยะไกลที่ระบุวันที่ | ผ่านสำหรับปลายทาง Learn สาธารณะ: [เฟรมที่ระบุวันที่และเวลา UTC พร้อมขั้นตอนทำซ้ำ](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) แยกการตรวจสอบในเดือนกรกฎาคมที่คาดว่าจะไม่รองรับออกจากแค็ตตาล็อกวันที่ 2025-06-18 ส่วน Foundry และโฮสต์แบบโต้ตอบยังคงเป็น UNVERIFIED |
| ภายหลัง | ตรวจสอบส่วนขยาย Beta และเป้าหมายเดือนมีนาคม 2027 อีกครั้งหลังเผยแพร่ | เลื่อนไปก่อนจนกว่าจะมีรีวิชัน stable ที่ติดแท็ก ตามที่บรีฟกำหนด |

### การปรับเกณฑ์การยอมรับการใช้งานให้สอดคล้องกัน

เกตตรวจสอบการทำงานของเซิร์ฟเวอร์ในระยะ Now ไม่ใช่คำแนะนำทั้งหมดใน §3 การ
ติดตามผลนี้เพิ่มไคลเอ็นต์ SDK ที่คำนึงถึงสถานการณ์จำลอง สถานการณ์จำลองไคลเอ็นต์ที่กำหนดไว้ทั้ง 32 รายการ
งาน CI ของไคลเอ็นต์แยกต่างหาก และผลลัพธ์ที่เก็บไว้ ส่วน
[ข้อจำกัดด้านความสอดคล้อง](../.github/conformance/README.md#read-the-results-with-care)
ยังคงแยกความครอบคลุมของฟิกซ์เจอร์ทั้งหมดออกจากเซิร์ฟเวอร์ชุดทดสอบมาตรฐาน และ
สถานการณ์จำลองเพื่อให้ข้อมูลที่ไม่รองรับออกจากความล้มเหลวที่จำเป็น

ได้ตรวจสอบรายการการใช้งานที่เคยค้างกับคอมมิตและหลักฐานการดำเนินการแล้ว
ไม่นับการติดตามงานแปลตามคำขอของผู้ใช้
เนื่องจากระบบสร้างคำแปลโดยอัตโนมัติ

## การตัดสินใจและค่าเริ่มต้นที่ยังเปิดอยู่

ผู้ดูแลควรยืนยันค่าเริ่มต้นเหล่านี้

1. **เกตความสามารถในการทำงานร่วมกันที่จำเป็น:** Python และ TypeScript โดย
   เป้าหมายความสอดคล้องมาตรฐานคือเซิร์ฟเวอร์ Python ของบทเรียน 3.17
2. **ส่วนขยายที่รับประกัน:** Apps (Stable) และ Tasks (Beta). ส่วนอื่นทั้งหมดเป็น
   ตัวเลือกเพิ่มเติม
3. **การปรับใช้บนคลาวด์แบบเสียค่าใช้จ่าย:** เป็นตัวเลือกเพิ่มเติมที่ไม่บังคับ ไม่ใช่ผลลัพธ์ที่ใช้ประเมิน
4. **ไม่มีการรับประกันสำหรับทุกช่อง:** ข้อจำกัดของส่วนขยายใน Java ข้อยกเว้นบนโฮสต์ทั้งสองกรณี
   และโมดูล Go ที่ขาดหายไปได้ระบุไว้ในเมทริกซ์ความสามารถ
5. **เวอร์ชันที่ตรึงไว้สำหรับความสอดคล้อง:** บรีฟระบุ v0.1.16 ซึ่งออกก่อนชุดข้อกำหนดเดือนกรกฎาคม
   เกตจะตรึงเวอร์ชันไว้ `0.2.0-alpha.12` ที่ `c37eec8` พร้อมกับ
   `--requirements 2026-07-28`. ให้แทนที่ด้วยรีลีส stable แรกที่
   มีชุดข้อกำหนดเดือนกรกฎาคม

### หมายเหตุสำหรับผู้ดูแล

- TypeScript, C# และ Rust `Auto` จะถอยกลับไปใช้ `initialize` หลังจาก stdio
  `-32010`. แล็บช่วยป้องกันการลดระดับดังกล่าว แต่การป้องกันนี้เป็นแนวปฏิบัติ ไม่ใช่กฎของข้อกำหนด
  ยังไม่มีการยื่น issue ไปยังโครงการต้นทาง
- พร็อกซี npm ภายในปรากฏใน URL ของไฟล์ lock บางไฟล์ `resolved` URL
- ตัวอย่าง Aspire และ Foundry ยังคงดึงแพ็กเกจ MCP รุ่นเก่ากว่าเข้ามาโดยอ้อม
- `openai==3.61.0` (การตรึงเวอร์ชัน Dependabot จากโครงการต้นทาง) ไม่มีอยู่ใน
  มิเรอร์ของเครื่อง build จึงทำซ้ำการติดตั้ง CI ของโมดูล 05 ในเครื่องไม่ได้
- markdownlint (กฎเริ่มต้น) ไม่พบการละเมิดกฎใหม่เมื่อเทียบกับคอมมิตฐาน
  ยกเว้นความยาวบรรทัด (MD013 ซึ่งเป็นเกณฑ์พื้นฐานเดิม) และ MD034 หนึ่งรายการใน
  `08-BestPractices/tool-design/README.md`. จงใจคงอีเมลเปล่านั้นไว้:
  `test_lesson_readme_lists_every_fixture_request` ตรวจสอบว่า README
  มีคำขอ fixture แต่ละรายการตรงตามต้นฉบับทุกประการ

## รายการที่ยังเป็น UNVERIFIED

| รายการ | เหตุผล |
| --- | --- |
| การรันในเครื่อง Windows ด้วย Python 3.13.17 | มี Python 3.13.14 ให้ใช้ในเครื่องเท่านั้น; เวิร์กโฟลว์ Linux ที่สังเกตพบตั้งค่าไว้เป็น 3.13.17 |
| การดึงแพ็กเกจจาก npm และ PyPI สาธารณะ | การดึงแพ็กเกจใช้มิเรอร์ภายใน |
| สถานการณ์จำลองเชิงข้อมูลของเกตไคลเอ็นต์ | ส่วนขยายที่ยังไม่ได้ใช้งานเจ็ดรายการ/กรณีหลังรีลีสยังคงระบุว่าไม่รองรับและไม่นำมาคิดคะแนนสำหรับเดือนกรกฎาคม ส่วนสถานการณ์จำลองที่จำเป็นได้ทดสอบแล้ว |
| Inspector 2.17.0 | ต้องใช้เซสชันเบราว์เซอร์แบบโต้ตอบ |
| นโยบาย APIM | ไม่ได้นำไปใช้ เพราะต้องใช้เกตเวย์แบบเสียค่าใช้จ่าย |
| การปรับใช้ ACA แบบสองเรพลิกา | ตัวเลือกเพิ่มเติมแบบเสียค่าใช้จ่าย |
| Entra หรือ Okta จริง, SAML, โฟลว์เบราว์เซอร์ PKCE | ออกแบบให้ใช้เฉพาะผู้ออกใบรับรองในเครื่อง |
| ตัวอย่าง Rust บน Windows ในเครื่องที่ต้องใช้คอมไพเลอร์ C | เครื่องในเครื่องไม่มีคอมไพเลอร์; งาน CI ตัวอย่างของรายการเหล่านี้ผ่านบน Linux ที่รีวิชันตามที่ระบุ |
| การผสานรวมโฮสต์ AI Toolkit ของโมดูล 10 | งาน CI ตัวอย่างแบบออฟไลน์ผ่านแล้ว แต่ไม่ได้ทดสอบกับโฮสต์ AI Toolkit จริง |
| รีวิชันที่โฮสต์บน Foundry และความสามารถในการทำงานร่วมกับโฮสต์แบบโต้ตอบ | ข้อสังเกตจากระยะไกลที่ระบุวันที่ครอบคลุมเฉพาะปลายทาง Learn สาธารณะและไคลเอ็นต์ Python SDK; ไม่มีการใช้ปลายทาง tenant ข้อมูลรับรองจริง Inspector หรือ VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` จากเพียร์จริง | ชุดทดสอบใช้ SDK โดยตรง; ไม่มีเพียร์ที่ตรึงไว้ส่งข้อผิดพลาดเหล่านั้น จึงใช้ทรานสปอร์ตจำลองเพื่อครอบคลุมกรณีดังกล่าว |
| ข้อกำหนด Tasks นอกเหนือจาก `ext-tasks@cc9aaac` | ส่วนขยาย Beta อาจเปลี่ยนแปลงได้ |
| Tasks ใน TypeScript หรือ Rust; Rust 3.18; การสมัครรับข้อมูลที่ไม่ใช่ Python | อยู่นอกเหนือภาษาที่บรีฟกำหนดให้รองรับ |

## การติดตามงานแปล

ไม่นับตามคำขอของผู้ใช้: ระบบสร้างคำแปลโดยอัตโนมัติ
ไม่มีการเปลี่ยนแปลงไฟล์แปลหรือการกำหนดค่าการแปล

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
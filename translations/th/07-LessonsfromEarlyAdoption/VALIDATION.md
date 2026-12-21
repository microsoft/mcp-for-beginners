# หลักฐานการตรวจสอบโมดูล 07

**ตรวจสอบแล้ว:** 2026-12-03. **ขอบเขต:** ซอร์สภาษาอังกฤษและ Python ภาษาท้องถิ่นใหม่
ตัวอย่างภายใต้ `07-LessonsfromEarlyAdoption` เท่านั้น บันทึกนี้ไม่ได้รับรอง
โมดูลอื่น สำเนาที่แปลแล้ว เซิร์ฟเวอร์ภายนอก หรือการติดตั้งใช้งานจริง

## ผลลัพธ์

เซิร์ฟเวอร์และไคลเอนต์ Python ที่ใช้แทนทำงานกับ
`mcp==2.3.0` แพ็กเกจอย่างเป็นทางการ **การทดสอบการผสานรวมทั้งเก้ารายการผ่าน** หลังจากกู้คืน
การขึ้นต่อกันโดยตรงที่ตรึงเวอร์ชันไว้ลงในสภาพแวดล้อมใหม่ การทดสอบครอบคลุม
กระบวนการย่อย stdio จริงและคำขอสมัยใหม่แบบดิบ ไม่ใช่ SDK จำลอง

สถานการณ์ทางธุรกิจทั้งสามเป็นตัวอย่างประกอบ ผลลัพธ์ของลูกค้าและ
การรับรองการปฏิบัติตามข้อกำหนดที่เคยระบุไว้ก่อนหน้านี้ไม่มีหลักฐานรองรับใน
บทความ และได้ลบออกแล้ว ผลลัพธ์จริงของลูกค้ายังคง **ยังไม่ได้รับการยืนยัน**.

## หลักฐานสำหรับข้อค้นพบและสิ่งที่ใช้แทน

ลิงก์ไปยังซอร์สต้นฉบับด้านล่างตรึงไว้กับรุ่นฐานที่ตรวจสอบแล้ว
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`ไม่ใช่สาขาที่มีการเปลี่ยนแปลงอยู่เสมอ

| ข้อค้นพบ | หลักฐานต้นฉบับ | การแก้ไขและหลักฐาน |
| --- | --- | --- |
| 07-01: ไม่มีแหล่งอ้างอิงสำหรับผู้ใช้งานและผลลัพธ์เชิงตัวเลข | [ผลลัพธ์ด้านการสนับสนุน](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) อ้างว่าลดต้นทุนได้ 30% และเพิ่มความสม่ำเสมอได้ 45%; [ผลลัพธ์ด้านการเงิน](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) อ้างว่าปรับใช้ได้เร็วขึ้น 40% ตัวเลขเหล่านี้ไม่มีงานศึกษา การระบุลูกค้า ชุดข้อมูล หรือวิธีการวัดประกอบ | **ยังไม่ได้รับการยืนยัน**, ไม่ใช่ผลลัพธ์ที่วัดได้ [README.md](README.md) ระบุสถานการณ์สมมติไว้ในขณะนี้ โดยยังคงบทเรียนเฉพาะด้านไว้ และระบุวิธีวัดผลลัพธ์ที่อาจใช้ได้ ไม่มีการกล่าวอ้างตัวเลขประสิทธิภาพอื่นมาทดแทน |
| 07-02: โค้ด Python ไม่ใช่ตัวอย่าง SDK อย่างเป็นทางการที่เรียกใช้งานได้ | [อิมพอร์ตและตัวจัดการเดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) ใช้ `modelcontextprotocol.create_server`, `ServerConfig`, และตัวจัดการแอปพลิเคชันที่ไม่ได้กำหนดไว้ ในสภาพแวดล้อม SDK อย่างเป็นทางการที่สะอาด `find_spec("modelcontextprotocol")` นำเข้าได้สำเร็จ `None`; `mcp.server.mcpserver.MCPServer` นำเข้าได้สำเร็จ | แทนที่ด้วย [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) และ [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py)โดยอิงจาก [ตัวอย่างการลงทะเบียนอย่างเป็นทางการ](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py)พร้อมการทดสอบ stdio จริง |
| 07-03: โค้ดส่วนย่อยด้านการดูแลสุขภาพและคำรับรองการปฏิบัติตามข้อกำหนดไม่มีพื้นฐานที่เรียกใช้งานได้ | [โค้ด C# ส่วนย่อย](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) ใช้ `MCPHostClient`, `EncryptionLevel.Medical`, และ `HIPAACompliantAuthProvider` โดยไม่มีแพ็กเกจ/หรือการใช้งานโปรเจกต์ แล้วอ้างว่าปฏิบัติตาม HIPAA อย่างครบถ้วน | แทนที่ด้วยเครื่องมืออ้างอิงด้านการดูแลสุขภาพสังเคราะห์ที่รันแล้ว ประโยชน์ทางคลินิกและการปฏิบัติตามข้อกำหนดยังคง **ยังไม่ได้รับการยืนยัน**; ไม่มีการประเมินทางคลินิกหรือกฎหมาย และไม่มีการกล่าวอ้างว่าได้คอมไพล์โค้ดส่วนย่อยที่นำออกแล้ว |
| 07-04: โค้ดส่วนย่อยด้านการเงินไม่มีการใช้งานที่เรียกใช้ได้ | [โค้ด Java ส่วนย่อยเดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) อ้างอิงถึง `org.mcp`, `SOCCompliantAccessControl`, และผู้ให้บริการเฉพาะของแอปพลิเคชัน โดยไม่มีซอร์สหรือไฟล์ manifest สำหรับการสร้าง | แทนที่ด้วยการคำนวณเลขทศนิยมแบบมีขอบเขตผ่าน MCP การทดสอบครอบคลุมผลลัพธ์ที่ทราบ ค่าเป็นศูนย์/ความน่าจะเป็นเต็มรูปแบบและการกู้คืน ความเสี่ยงสูงสุด การปัดเศษครึ่งเซนต์ และข้อมูลนำเข้าที่ไม่ถูกต้อง การคอมไพล์ Java ของโค้ดส่วนย่อยเดิม **ยังไม่ได้รับการยืนยัน**; ไม่มีโปรเจกต์ Java ที่สมบูรณ์ในโมดูลนี้ |
| 07-05: ตัวอย่าง Playwright และ Azure ที่สร้างขึ้นใหม่ไม่ใช่การใช้งานจากผู้เผยแพร่ที่เรียกใช้งานได้ | [โค้ดเบราว์เซอร์เดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) ใช้ `createServer` จาก `modelcontextprotocol`; [ส่วน Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) นำเสนอการโฮสต์แบบมีการจัดการและ `mcp.microsoft.com/v1` ทรัพยากรแบบกำหนดเองที่ไม่มีการใช้งานรองรับ | แทนที่ด้วยลิงก์ไปยังซอร์สของผู้เผยแพร่และขอบเขตการทดลองที่ชัดเจน [ซอร์ส Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) ระบุแพ็กเกจจริงของตน ส่วน [ซอร์ส Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) แยกเครื่องมือบริการออกจากการโฮสต์ระยะไกล ไม่มีการรันการใช้งานภายนอกทั้งสองรายการ |
| 07-06: คำแนะนำการตั้งค่ามีแพ็กเกจไม่ตรงกันและแนวทางโฮสต์ที่ล้าสมัย | [คู่มือผู้ขายเดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) ส่งการกำหนดค่า VS Code ไปที่ `settings.json`; บรรทัดที่ 278, 319 และ 338 ฝังชื่อแพ็กเกจ MarkItDown, Playwright และ Dev Box รุ่นเก่าไว้ | [คู่มือฉบับแก้ไข](microsoft-mcp-servers.md) ลิงก์ไปยังแนวทางโฮสต์ปัจจุบันและหลักฐานจากผู้เผยแพร่ที่ตรึงเวอร์ชันไว้ อัตลักษณ์ที่ระบุไว้อย่างถูกต้องคือ Python `markitdown-mcp`, npm `@playwright/mcp`และชื่อที่ระบุไว้ในไดเรกทอรี `@microsoft/devbox-mcp`การติดตั้งยังคง **ยังไม่ได้รับการยืนยัน**; นำคำสั่งคลิกเดียวที่ไม่ตรึงเวอร์ชันออก แทนการแทนที่โดยไม่แจ้งให้ทราบ |
| 07-07: คำสั่ง Foundry เก่าไม่ใช่แนวทางสำหรับบริการปัจจุบัน | [การตั้งค่า Foundry เดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) ติดตั้งการใช้งานแบบทดลองที่อิง Git | ประกาศจาก [ผู้เผยแพร่](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) ระบุชัดเจนว่าข้อมูลนั้นล้าสมัยและแนะนำให้ใช้ตัวอย่างระยะไกล คู่มือจึงคงความแตกต่างนี้ไว้ ความพร้อมใช้งานของตัวอย่างและการรองรับโปรโตคอลยังคง **ยังไม่ได้รับการยืนยัน**. |
| 07-08: คำอธิบายเซิร์ฟเวอร์ภายนอกกล่าวเกินจริงเรื่องความเข้ากันได้และผลลัพธ์ | [ภาพรวมเดิม](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) กล่าวอ้างผลกระทบในโลกจริงโดยไม่มีการวัดผล; [เกร็ดเล่าจากเบราว์เซอร์](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) อ้างว่าการทดสอบที่สร้างขึ้นผ่านตั้งแต่การรันครั้งแรก โดยไม่มีสิ่งประดิษฐ์ที่เรียกใช้งานได้ | การผสานรวมภายนอกทุกรายการมีขอบเขตการ **ดำเนินการที่ยังไม่ได้รับการยืนยัน** โปรโตคอล/คำอธิบายซอร์สไม่ใช่ผลการค้นพบ การรับรองความปลอดภัย หรือหลักฐานประสิทธิภาพการทำงานที่วัดได้ ลบการอ้างอิงบล็อก SQL ที่ไม่มีข้อมูลและเกร็ดเล่าที่ไม่มีหลักฐานรองรับออกแล้ว |

ข้อค้นพบเหล่านี้เกี่ยวกับเอกสารประกอบและการทำซ้ำตัวอย่าง บันทึกนี้
ไม่ได้เผยแพร่ข้อมูลช่องโหว่ส่วนตัว หรือกล่าวอ้างว่าได้ประเมิน
ความปลอดภัยอย่างครอบคลุม

## แหล่งข้อมูลและการตรวจสอบเวอร์ชัน

ค่า [URL ข้อกำหนดล่าสุด](https://modelcontextprotocol.io/specification/latest)
เปลี่ยนเส้นทางไปยัง `2026-07-28.md` ระหว่างการตรวจสอบนี้ ส่วน
[บันทึกการเปลี่ยนแปลงแบบระบุเวอร์ชัน](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ระบุคำขอแบบไร้สถานะ การค้นพบ เมทาดาทาผลลัพธ์ ฟิลด์แคช และ
การเปลี่ยนแปลงรหัสข้อผิดพลาดที่การทดสอบใช้

แท็ก SDK Python อย่างเป็นทางการ `v2.3.0` ได้รับการแก้ไขผ่าน Git reference API ของ GitHub
เป็นคอมมิต `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
แพ็กเกจที่ติดตั้งรายงานเวอร์ชัน `2.3.0`ลิงก์ซอร์สสำหรับการลงทะเบียน พรอมป์ต์
การค้นพบ และการนำไปใช้ อยู่ใน [README ของตัวอย่าง](samples/python/README.md).
ฟิกซ์เจอร์โดเมนและสูตรเป็นโค้ดตัวอย่างต้นฉบับ

ตรวจสอบคำอธิบายความสามารถภายนอกกับซอร์สของผู้เผยแพร่ต่อไปนี้:

| ที่เก็บของผู้เผยแพร่ | รุ่นที่ตรวจสอบ | ซอร์ส |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [ไดเรกทอรี](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) และ [README ของ Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README ของ MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [ประกาศการเลิกใช้งาน](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

คำอธิบาย Dev Box, SQL และ Microsoft 365 Agents Toolkit อ้างอิงจาก
ไดเรกทอรีของ Microsoft ไม่ใช่การตรวจสอบการใช้งานจริง
ไม่มีการกล่าวอ้างว่าได้รันการผสานรวมภายนอกทั้งสิบรายการ

## ทำซ้ำการตรวจสอบในเครื่อง

จากรากของที่เก็บใน PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

ในการรันที่บันทึกไว้ ได้วางสภาพแวดล้อมเสมือนไว้ในพื้นที่
จัดเก็บอาร์ติแฟกต์ของเซสชัน แทนการคอมมิตลงในที่เก็บ คำสั่งใช้
ไฟล์ปฏิบัติการ Python แบบพาธสัมบูรณ์ของสภาพแวดล้อมนั้น ส่วนเวอร์ชันพาธสัมพัทธ์ด้านบนคือ
เวิร์กโฟลว์สำหรับผู้ร่วมพัฒนาที่เทียบเท่ากัน

| การตรวจสอบ | ผลลัพธ์ที่สังเกตได้ |
| --- | --- |
| รันไทม์ | Windows x64, CPython `3.13.17` |
| การกู้คืนการขึ้นต่อกันในสภาพแวดล้อมใหม่ | ออกด้วยรหัส 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | ออกด้วยรหัส 0; `No broken requirements found.` |
| การคอมไพล์ Python | ออกด้วยรหัส 0 |
| Pytest | ออกด้วยรหัส 0; `9 passed` |
| ไคลเอนต์ที่ระบุไว้ในเอกสาร | ออกด้วยรหัส 0; ฟิลด์ที่สังเกตได้แสดงด้านล่าง |
| การตรวจสอบ Markdown | ออกด้วยรหัส 0; CLI `0.24.2`, เอนจิน `0.42.2` |

ฟิลด์ไคลเอนต์ที่สังเกตได้ (ข้อความตัดตอน ไม่ใช่ผลลัพธ์ทั้งหมด):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

การทดสอบ [การผสานรวม](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) ยืนยันว่า:

- ค้นพบจากเซิร์ฟเวอร์จริงโดยปิดแคช จากนั้นตรวจสอบความสามารถ
  แบบมีชนิด เครื่องมือ ทรัพยากร และพรอมป์ต์
- หัวข้อสนับสนุนทั้งสองรายการและเครื่องหมายให้มนุษย์ตรวจสอบ ฟิกซ์เจอร์ด้านการดูแลสุขภาพที่กำหนดไว้
  และ `"12.00"` ผลลัพธ์ expected-loss ที่คาดไว้
- กรณีขอบเขตทางการเงินห้ากรณี รวมถึงค่าเป็นศูนย์/ขอบเขตการขาดทุนเต็มจำนวน ความเสี่ยงสูงสุด
  และพฤติกรรมการปัดเศษแบบ half-up ที่ครึ่งเซนต์
- ข้อผิดพลาดที่ระบุชัดเจนสำหรับ/อาร์กิวเมนต์ฟิกซ์เจอร์ที่ขาดหายไปและค่า
  ทางการเงินที่ไม่ถูกต้องสิบสี่กรณี รวมถึงค่าที่ไม่จำกัด ค่าติดลบ ค่านอกช่วง
  ความละเอียดเกินกำหนด ชนิดข้อมูลผิด รูปแบบเลขยกกำลัง และอินพุตที่มีบรรทัดใหม่ต่อท้าย
- JSON-RPC สำหรับทรัพยากรที่ไม่มีอยู่ `-32602`.
- ไคลเอนต์ตามเอกสารฉบับสมบูรณ์ในฐานะกระบวนการแยกต่างหาก
- การค้นพบและการแสดงรายการผ่าน stdio แบบดิบ **โดยไม่ต้องเริ่มต้นระบบ**, ฟิลด์ผลลัพธ์ที่กำหนด
  และแคช เมทาดาทาอัตลักษณ์เซิร์ฟเวอร์ และเวอร์ชันที่ไม่รองรับ `-32022`.

คำขอดิบไม่ขึ้นกับการซีเรียลไลซ์ของไคลเอนต์ระดับสูง
นี่ไม่ใช่การทดสอบความสอดคล้องกับโปรโตคอลอย่างครอบคลุม

## การตรวจสอบด้วย Inspector CLI แบบอิสระ

เมื่อวันที่ 2026-12-03 Inspector CLI อย่างเป็นทางการรายงานเวอร์ชัน `2.17.0` และ
แสดงรายการและเรียกใช้เครื่องมือของเซิร์ฟเวอร์ใหม่ได้สำเร็จใน **โหมด** สมัยใหม่
ตรวจสอบซอร์สเช็กเอาต์แบบอ่านอย่างเดียวที่
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js รายงาน `v26.14.0`นี่เป็นหลักฐานสำหรับ **CLI ที่สร้างจากซอร์ส**,
ไม่ใช่แพ็กเกจ npm ที่เผยแพร่แล้ว UI ของเบราว์เซอร์ หรือการตรวจสอบทรี Inspector

การเรียกใช้ทั้งสองครั้งออกด้วยรหัสศูนย์ `tools/list` คืนค่าเครื่องมือสามรายการ ได้แก่
`lookup_support_article`, `get_training_case`, และ `estimate_demo_expected_loss`.
การเรียก `estimate_demo_expected_loss` คืนค่า `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, และ `formula_version="demo-el-v1"`.

คำสั่งด้านล่างใช้สภาพแวดล้อม Python เดียวกับด้านบน กำหนด `$node` เป็น
ไฟล์ปฏิบัติการ Node `$inspector` เป็น
`clients\cli\build\index.js`ของบิลด์จากซอร์ส และ `$artifacts` เป็นไดเรกทอรีชั่วคราวส่วนตัวที่มีอยู่
ซึ่งมี `inspector-client.json` ด้วย `{}`การกำหนดค่าและสถานะจะอยู่
ในไดเรกทอรีชั่วคราวนั้น ไม่ใช่ในค่ากำหนด Inspector ของผู้ใช้อื่น

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` เก็บอินพุตเลขทศนิยมเป็นสตริง แทนการอาศัยการแปลงชนิดของ
คีย์/ค่า แต่ละคำสั่งเปิดกระบวนการเซิร์ฟเวอร์ stdio ของตนเอง
การรันที่บันทึกไว้จัดเก็บไฟล์ JSON ผลลัพธ์ฉบับสมบูรณ์พร้อมไฟล์ที่เกี่ยวข้อง
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, และ
`module07-inspector-loss.stderr.log` ไว้ในพื้นที่จัดเก็บอาร์ติแฟกต์ของเซสชัน มีการตรวจสอบ
ผลลัพธ์ว่าได้เครื่องมือสามรายการพอดีและได้ผลลัพธ์ expected-loss สังเคราะห์ที่สำเร็จ
เป็นค่า `"12.00"`.

สิ่งนี้เพิ่มหลักฐานจากไคลเอนต์ข้ามระบบสำหรับเซิร์ฟเวอร์ในเครื่องเท่านั้น แต่ไม่ได้ตรวจสอบ
การผสานรวมภายนอก HTTP เวิร์กโฟลว์ UI หรือความสอดคล้องกับโปรโตคอลอย่างสมบูรณ์

## ข้อจำกัดและการตรวจสอบอย่างต่อเนื่อง

**ยังไม่ได้รับการยืนยัน:** การส่งผ่าน HTTP และส่วนหัว การ/อนุญาต OAuth ระยะไกล การ
ติดตั้งใช้งานบนคลาวด์ เวิร์กโฟลว์เบราว์เซอร์ การผสานรวม/ฐานข้อมูล EHR การเรียกผู้ให้บริการ
ประสิทธิผลทางคลินิก ความถูกต้องของแบบจำลองความเสี่ยง การปฏิบัติตามข้อกำหนด การ
แก้ไขเซิร์ฟเวอร์ภายนอก การทำงานที่ไม่ใช่ Windows และเวอร์ชันรันไทม์อื่นนอกเหนือจาก CPython
`3.13.17`ไม่มีรายการใดที่จำเป็นหรือได้รับการทดสอบในการทดสอบฟิกซ์เจอร์ในเครื่อง

การขึ้นต่อกันถูกตรึงเวอร์ชันโดยตรง ไม่ใช่ไฟล์ล็อกการขึ้นต่อกันแบบทรานซิทีฟที่สมบูรณ์
ความพร้อมใช้งานของแพ็กเกจในอนาคตและการกู้คืนสภาพแวดล้อมใหม่ในอนาคตต้องมีหลักฐานใหม่
การผ่านการตรวจสอบเหล่านี้ไม่ได้ยืนยันความเป็นปัจจุบันหรือความปลอดภัยในอนาคต

สัญญาการตรวจสอบประกอบด้วย `requirements-test.txt`, คำสั่ง pytest
ด้านบน และคำสั่งไคลเอนต์ที่ระบุไว้ในเอกสาร ได้ส่งให้
ผู้รับผิดชอบ root-CI ที่ประสานงานอยู่ การเปลี่ยนแปลงเฉพาะโมดูลนี้ไม่ได้แก้ไขเวิร์กโฟลว์ระดับราก
หรือกล่าวอ้างว่าได้รันเวิร์กโฟลว์เหล่านั้นแล้ว

การเปลี่ยนแปลงภาษาอังกฤษที่ต้องแปลซ้ำตามปกติด้วยระบบอัตโนมัติ:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, และ
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
ไม่มีการเปลี่ยนแปลงไฟล์ภายใต้ `translations/` หรือ `translated_images/` .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# การยืนยันตัวตนระดับองค์กรใน Python

> บทเรียนนี้อ้างอิง [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

เรียกใช้การมอบสิทธิ์ผู้ใช้ ส่วนขยาย client credentials และการ
อนุญาตแบบ Enterprise-Managed
เซิร์ฟเวอร์ MCP ภายในเครื่อง อ่าน [ภาพรวมบทเรียน](../../README.md) ก่อน

> [!CAUTION]
> สิ่งเหล่านี้เป็นชุดตัวอย่างสำหรับการสอน ไม่ใช่โค้ดสำหรับใช้งานจริง โดยลงลายเซ็นโทเค็นด้วย
> คีย์ ES256 ชั่วคราวที่สร้างในหน่วยความจำ ใช้นาฬิกาที่กำหนดตายตัว และส่งคำขอ
> "HTTP" ผ่านการเรียกฟังก์ชัน โดยไม่เผยแพร่ JWKS ไม่หมุนเวียน
> คีย์ ไม่จัดเก็บข้อมูลลับอย่างปลอดภัย หรือเปิดซ็อกเก็ต ใช้ผู้ให้บริการข้อมูลประจำตัวของคุณและ
> การรองรับ OAuth ของ MCP SDK ในการใช้งานจริง

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Python 3.13.17 ในไดเรกทอรีนี้:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

บน macOS/Linux ให้เปิดใช้งานด้วย `source .venv/bin/activate` แทน
มีการกำหนดเวอร์ชันไว้เพียง MCP SDK 2.3.0 ซึ่งติดตั้ง PyJWT และ `cryptography`ซึ่ง
ชุดตัวอย่างใช้เพื่อลงลายเซ็นโทเค็น หากต้องการรันทดสอบด้วย pytest ให้ติดตั้ง
`"pytest>=9.2.0,<10"`ด้วย ตัวรัน `unittest` ในไลบรารีมาตรฐานก็ใช้ได้เช่นกัน

## การรัน

```powershell
python -W error demo.py
```

เดโมจะเรียกใช้แปดสถานการณ์และพิมพ์รายงาน JSON หนึ่งฉบับ รายงานจะไม่มี
โทเค็น เปรียบเทียบกับ
[ผลลัพธ์ที่คาดหวัง](../../README.md#expected-output).

หากต้องการสร้างบันทึกการรับส่ง HTTP ใน `../../transcripts`ใหม่ ให้เรียกใช้:

```powershell
python -W error demo.py --write-transcripts
```

การทดสอบจะเปรียบเทียบบันทึกที่บันทึกไว้กับผลลัพธ์ที่สร้างใหม่ ดังนั้นให้สร้างใหม่
ทุกครั้งที่คุณเปลี่ยนชุดตัวอย่าง

## ตรวจสอบ

```powershell
python -W error -m pytest -q
```

หรือหากไม่ใช้ pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

คาดว่าจะมีการทดสอบผ่าน 33 รายการ ไม่ต้องใช้เครือข่าย: การทดสอบหนึ่งรายการปิดใช้ซ็อกเก็ตและ
เรียกใช้ทุกสถานการณ์ การทดสอบทุกรายการจะจบด้วยการตรวจสอบ audit ที่ตรวจสอบโทเค็นแต่ละรายการที่ออกหรือ
ยอมรับตามขีดจำกัดที่นำมาจากการกำหนดค่า ดังนั้นโฟลว์ที่ขยาย
การเข้าถึงจะทำให้การทดสอบที่เรียกใช้ไม่ผ่าน ดู
[ตรวจสอบพฤติกรรม](../../README.md#verify-the-behavior) สำหรับการทดสอบที่จับคู่ไว้
กับเกณฑ์แต่ละข้อ

## มีอะไรอยู่ในไดเรกทอรีนี้

| ไฟล์ | หน้าที่ |
| --- | --- |
| `idp.py` | IdP ระดับองค์กร ลงชื่อเข้าใช้ให้ผู้ใช้ จากนั้นแลกเปลี่ยนโทเค็น ID เป็น ID-JAG (ตาม RFC 8693) ภายใต้นโยบายกลุ่ม |
| `authorization_server.py` | เซิร์ฟเวอร์การอนุญาต MCP ที่มี issuer ซึ่งมีพาธ รองรับ `authorization_code` ด้วย PKCE, `refresh_token`, `client_credentials`และ grant แบบ JWT bearer สำหรับ ID-JAG ปฏิเสธ refresh token เว้นแต่กำหนดค่าไว้ |
| `resource_server.py` | เลเยอร์ HTTP ของเซิร์ฟเวอร์ MCP ตรวจสอบ `typ`, `iss`, `aud`ขอบเขตสิทธิ์ และ `Mcp-Method` และ `Mcp-Name` ส่วนหัว และให้บริการ metadata ของทรัพยากรที่ได้รับการปกป้อง |
| `discovery.py` | สร้าง URL ของ metadata ตามลำดับ SEP-2351 และตรวจสอบ metadata `issuer`. |
| `client.py` | ไคลเอ็นต์สามประเภท: การมอบสิทธิ์ผู้ใช้ บริการ และ EMA agent รวมถึงการตรวจสอบ RFC 9207 การเจรจาส่วนขยาย การใช้ทางเลือกสำรอง และข้อมูลรับรองที่ผูกกับ issuer |
| `world.py` | เชื่อมแต่ละฝ่ายเข้าด้วยกันเป็นโลกในหน่วยความจำ ส่งคำขอตามโฮสต์และพาธ และปฏิเสธโฮสต์ใดๆ ที่ไม่ได้เป็นเจ้าของ |
| `tokens.py` | ตัวช่วยลงลายเซ็นและตรวจสอบ JWT สำหรับการสอนเท่านั้น |
| `wire.py` | ประเภทคำขอและการตอบกลับขนาดเล็กที่มีรูปแบบเหมือน HTTP |
| `asgi.py` | อะแดปเตอร์ ASGI เพื่อให้ OAuth providers ของ MCP SDK เรียกใช้ชุดตัวอย่างภายในโปรเซสได้ |
| `demo.py` | เรียกใช้สถานการณ์ พิมพ์รายงาน และแสดงบันทึกการรับส่ง |
| `test_enterprise_auth.py` | การทดสอบ |

## ลองเปลี่ยนการตั้งค่าชุดตัวอย่าง

`world.build_world()` รับอาร์กิวเมนต์คีย์เวิร์ดที่เปลี่ยนทีละอย่าง
ตัวอย่างเช่น ปิดโปรไฟล์ ID-JAG ใน metadata ของ authorization server
และกำหนด fallback client ให้ EMA agent จากไดเรกทอรีนี้:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

ผลลัพธ์ที่คาดหวัง:

```text
200 ['fallback:authorization_code']
```

หากไม่มี `fallback=`agent จะยก `ExtensionUnavailable` ขึ้นก่อนที่จะส่ง
คำขอโทเค็นใดๆ อ่าน `build_world` ใน `world.py` สำหรับการตั้งค่าอื่นๆ เช่น
เช่น `metadata_location`, `issue_refresh_tokens`, `include_iss`และ
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
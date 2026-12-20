# ตัวอย่าง MCP ขั้นสูงที่เรียกใช้งานได้

ตัวอย่างเหล่านี้รองรับ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
ใช้ Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, และ
`azure-ai-ml` **1.35.2**, โดยตรึงเวอร์ชันทั้งหมดไว้ใน
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). `pytest` **9.2.0**.
คำขอแบบหลายรอบ (MRTR) อนุญาตให้เซิร์ฟเวอร์ร้องขอข้อมูลนำเข้าก่อนที่ไคลเอ็นต์จะ
ลองดำเนินการอีกครั้งพร้อมการตอบกลับ

ทำตาม [การตั้งค่าโมดูล](../README.md#run-and-validate) เพื่อสร้างและเปิดใช้งาน
สภาพแวดล้อมเสมือน จาก `05-AdvancedTopics`ให้เรียกใช้:

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| แหล่งที่มา | บทเรียน | บริการภายนอก |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) และ [ไคลเอ็นต์](../../../../05-AdvancedTopics/samples/advanced_client.py) | ตัวจัดการ Context, การกำหนดเส้นทาง, สื่อ, ความคืบหน้า, ทรัพยากร, พรอมป์ต์, MRTR | ไม่มี; ชุดข้อมูลทดสอบสังเคราะห์แบบสาธารณะ |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | Streamable HTTP แบบไร้สถานะ, Host/การตรวจสอบ Origin | ไม่มี; มีเพียงการคำนวณเลขคณิต ใช้งานในเครื่องและไม่ต้องยืนยันตัวตน |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | อะแดปเตอร์สตรีมที่มีขอบเขตและการล้างข้อมูล | ไม่มี; คิว SDK ภายในโปรเซส |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | การแทนที่ Sampling ด้วยผู้ให้บริการโดยตรง | การติดตั้งใช้งานโมเดล Foundry ที่กำหนดค่าไว้ |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | เครื่องมือสำหรับงาน Azure ML และโมเดลที่ลงทะเบียนซึ่งผ่านการตรวจสอบแล้ว | Workspace, งาน และโมเดลที่กำหนดค่าไว้ |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | เอเจนต์สองฝ่ายที่มีความเห็นตรงข้าม พร้อมผู้ตัดสิน โดยอ้างอิงหลักฐาน MCP ร่วมกัน | ไคลเอ็นต์ผู้ให้บริการที่ฉีดเข้ามา |
| [เซิร์ฟเวอร์ค้นหา](../../../../05-AdvancedTopics/web-search-mcp/server.py) | เครื่องมือ SerpAPI สี่รายการ | คีย์ SerpAPI สำหรับการเรียกใช้งานจริง |
| [บริดจ์ Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | การเรียกใช้ฟังก์ชันของเอเจนต์ที่ได้รับอนุมัติผ่าน MCP รุ่นใหม่ | โปรเจกต์ Foundry ที่กำหนดค่าไว้ |

การทดสอบจำลองผู้ให้บริการคลาวด์แบบเสียค่าใช้จ่าย/ที่ขอบเขตการเรียกใช้งาน ไม่ใช่การใช้เป็น
ทางเลือกสำรองในระบบใช้งานจริง การทดสอบในเครื่องไม่ได้ทดสอบ Azure ที่ใช้งานจริง/Foundry, SerpAPI หรือ
ตัวกลางแบบกระจาย ซึ่งต้องมีการจัดเตรียมทรัพยากรและข้อมูลรับรองก่อน ไม่มี
ผลการทดสอบในเครื่องที่ผ่านรายการใดเป็นการยืนยันสิทธิ์การใช้งานหรือความจุของคลาวด์

การผูกข้อมูลระบุตัวตนของเซิร์ฟเวอร์ Context ใช้ผู้ใช้ OS ที่เปิดใช้งาน จึงเหมาะ
สำหรับ stdio ในเครื่องเท่านั้น อย่าเปิดให้เป็นบริการ HTTP ที่ใช้ร่วมกัน ใช้
[ตัวอย่าง OAuth](../mcp-oauth2-demo/README.md) และ
[แนวทางด้านความปลอดภัย](../mcp-security/README.md) สำหรับทรัพยากรระยะไกลที่มีการป้องกัน

สำหรับ API ของ SDK ที่เป็นพื้นฐาน โปรดดู
[Python SDK](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[การเรียกใช้ฟังก์ชันของ Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
และ [Azure ML SDK](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

กลับไปที่ [ดัชนีโมดูล](../README.md) เพื่อเลือกบทเรียนและแบบฝึกหัด

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
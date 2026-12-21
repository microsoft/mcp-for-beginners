# มาตรการควบคุมความปลอดภัยของ MCP

บทเรียนนี้อ้างอิง [ข้อกำหนด MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**ระดับ:** เอกสารอ้างอิงขั้นสูง **เวลาที่ใช้โดยประมาณ:** 40 นาที ไม่รวมเวลาเตรียมระบบ

**ข้อกำหนดเบื้องต้น:** ทำ [บทเรียนด้านความปลอดภัย](./README.md) และ
[เอกสารอ้างอิงแนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัย](./mcp-security-best-practices.md) ให้เสร็จก่อน
ค่าโทเค็น **audience** ระบุบริการเป้าหมายที่โทเค็นมีไว้ให้ใช้ ส่วน **scope** ระบุ
การดำเนินการที่อนุญาต คำศัพท์ขั้นสูง [ที่ใช้อยู่](./README.md#terms-for-the-advanced-references)
กำหนดความหมายของคำศัพท์ OAuth และโมเดลคำขอที่ใช้ด้านล่าง ส่วนบล็อก YAML เป็น
นโยบายตัวอย่าง ไม่ใช่การกำหนดค่าที่นำไปใช้ได้จริง

## วัตถุประสงค์การเรียนรู้

หลังอ่านเอกสารอ้างอิงนี้แล้ว คุณจะสามารถทำสิ่งต่อไปนี้ได้:

- เชื่อมโยงการดำเนินการที่ร้องขอกับการควบคุมการอนุญาต สถานะ และการจัดการเนื้อหา
- ระบุได้ว่าการควบคุมหนึ่งทำอะไร และยังต้องตรวจสอบอะไรแยกต่างหาก

## การใช้มาตรการควบคุม

หากเป็นการทบทวนครั้งแรก ให้อ่านหัวข้อ 1–4 ได้แก่ การอนุญาตคำขอ โทเค็น สถานะ
และเนื้อหาที่ไม่น่าเชื่อถือ เลือกการดำเนินการจริงหนึ่งรายการ แล้วบันทึกผู้เรียกใช้
ทรัพยากร สิทธิ์ที่จำเป็น และสิ่งที่จะเกิดขึ้นเมื่อการตรวจสอบล้มเหลว
หัวข้อ 5–9 ครอบคลุมมาตรการควบคุมเพิ่มเติมด้านพร็อกซี การแยกสภาพแวดล้อม
ห่วงโซ่อุปทาน และการปฏิบัติงานสำหรับระบบที่ซับซ้อนยิ่งขึ้น

**ตรวจสอบ:** ผู้เรียกใช้มีโทเค็นที่ถูกต้อง และมี handle ที่เป็นของผู้ใช้อีกรายหนึ่ง
เซิร์ฟเวอร์สามารถส่งข้อมูลของผู้ใช้นั้นกลับไปได้หรือไม่? ไม่ได้ เซิร์ฟเวอร์ต้องตรวจสอบว่า
ผู้เรียกใช้ที่ผ่านการยืนยันตัวตนได้รับอนุญาตให้ใช้ handle นั้นหรือไม่ การคาดเดา handle ไม่ได้
เป็นหลักฐานยืนยันความเป็นเจ้าของ อย่าคัดลอก YAML ตัวอย่างไปใช้ในการกำหนดค่าระบบจริง

> **มาตรฐานปัจจุบัน:** เอกสารนี้อ้างอิง
> [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> และเอกสารทางการ
> [แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยของ MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

ใช้ [ข้อกำหนดการอนุญาตฉบับปัจจุบัน](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
และ [รายการตรวจสอบโมเดลคำขอและ OAuth ของโมดูล](./README.md#secure-the-current-request-model)
ควบคู่ไปกับมาตรการควบคุมเหล่านี้ ตัวอย่าง [การอนุญาตที่นำไปใช้ได้จริง](./samples/cimd-dcr-auth/README.md)
ใช้ SDK 2.4.0 กับการให้บริการ HTTP แบบ modern-only

## ขอบเขตของคำขอ

อนุญาตคำขอ POST แต่ละรายการแยกจากกัน กำหนดให้มีฟิลด์ที่สงวนไว้สำหรับคำขอแต่ละรายการ `_meta`
และค่าที่ตรงกันของ `MCP-Protocol-Version`, `Mcp-Method`รวมถึง
`Mcp-Name` ส่วนหัว ตรวจสอบ `Host` และให้มี `Origin`ด้วย รวมถึงกรณีที่อยู่หลัง
พร็อกซี โดยเชื่อถือส่วนหัวที่ส่งต่อมาเฉพาะจากพร็อกซีที่ระบุว่าเชื่อถือได้อย่างชัดเจนเท่านั้น
ใน MCP ไม่มีขั้นตอนจับมือเพื่อเริ่มต้น ไม่มี session ID ไม่มี endpoint ของเหตุการณ์ GET หรือ
การให้สิทธิ์ที่ครอบคลุมทั้งเซสชัน `2026-07-28`.

ใช้ `server/discover` สำหรับความสามารถ เก็บผลลัพธ์ที่ขึ้นอยู่กับผู้เรียกใช้เป็นข้อมูล
ส่วนตัว (`cacheScope: "private"`); `ttlMs` เป็นเพียงคำใบ้เรื่องความใหม่ของข้อมูล ไม่ใช่สิทธิ์
ในการข้ามการอนุญาต ผลลัพธ์ใช้ `resultType`ส่วนการลองซ้ำของ MRTR จะมี
`inputResponses` และค่า `requestState` แบบทึบแสง ซึ่งต้องผ่านการตรวจสอบการอนุญาตเช่นเดียวกับการเรียกใช้ครั้งแรก
ป้องกันสถานะที่ละเอียดอ่อนจากการถูกดัดแปลง
นำไปใช้ซ้ำข้ามผู้ใช้ หมดอายุ และถูกเล่นซ้ำ

Model Context Protocol (MCP) มีการพัฒนาอย่างมาก พร้อมมาตรการควบคุมความปลอดภัยที่ดียิ่งขึ้นเพื่อจัดการทั้งภัยคุกคามด้านความปลอดภัยของซอฟต์แวร์แบบดั้งเดิมและภัยคุกคามเฉพาะของ AI เอกสารนี้นำเสนอมาตรการควบคุมความปลอดภัยอย่างครอบคลุมสำหรับการนำ MCP ไปใช้อย่างปลอดภัย โดยสอดคล้องกับกรอบ OWASP MCP Top 10

## 🏔️ การฝึกอบรมด้านความปลอดภัยภาคปฏิบัติ

หากต้องการประสบการณ์จริงในการนำความปลอดภัยไปใช้งาน เราขอแนะนำ **[เวิร์กช็อป MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** —การเดินทางแบบมีผู้แนะนำอย่างครบถ้วนเพื่อรักษาความปลอดภัยให้เซิร์ฟเวอร์ MCP บน Azure ด้วยแนวทาง “มีช่องโหว่ → ใช้ประโยชน์ → แก้ไข → ตรวจสอบยืนยัน”

มาตรการควบคุมความปลอดภัยทั้งหมดในเอกสารนี้สอดคล้องกับ **[คู่มือความปลอดภัย OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, ซึ่งมีสถาปัตยกรรมอ้างอิงและคำแนะนำการนำไปใช้เฉพาะสำหรับ Azure เพื่อจัดการความเสี่ยง OWASP MCP Top 10

## **ข้อกำหนดด้านความปลอดภัยที่ต้องปฏิบัติตาม**

### **ข้อห้ามสำคัญจากข้อกำหนด MCP:**

> **ห้าม**: เซิร์ฟเวอร์ MCP **ต้องไม่** ยอมรับโทเค็นใด ๆ ที่ไม่ได้ออกให้เซิร์ฟเวอร์ MCP โดยเฉพาะอย่างชัดเจน
>
> **ห้าม**: เซิร์ฟเวอร์ MCP **ต้องไม่** ถือว่าการครอบครอง state handle เป็นการยืนยันตัวตน
>
> **ข้อกำหนด**: เซิร์ฟเวอร์ MCP ที่ใช้การอนุญาต **ต้อง** ตรวจสอบคำขอขาเข้าทั้งหมด
>
> **ข้อบังคับ**: เซิร์ฟเวอร์พร็อกซี MCP ที่ใช้ client ID ของบุคคลที่สามแบบคงที่
> **ต้อง** ขอความยินยอมจาก MCP client แต่ละรายก่อนส่งต่อการอนุญาต

---

## 1. **มาตรการควบคุมการยืนยันตัวตนและการอนุญาต**

### **การผสานรวมผู้ให้บริการข้อมูลประจำตัวภายนอก**

**ข้อกำหนด MCP `2026-07-28`** อนุญาตให้เซิร์ฟเวอร์ MCP มอบหมาย
การยืนยันตัวตนให้แก่ผู้ให้บริการข้อมูลประจำตัวภายนอก สำหรับ HTTP
จะประเมินการอนุญาตแยกเป็นรายคำขอ ส่วนเซิร์ฟเวอร์ stdio ในเครื่องจะรับข้อมูลประจำตัว
จากสภาพแวดล้อมของตนแทน

**ความเสี่ยง OWASP MCP ที่จัดการ**: [MCP07 - การยืนยันตัวตนและการอนุญาตไม่เพียงพอ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**ประโยชน์ด้านความปลอดภัย:**
1. **ลดความเสี่ยงจากการพัฒนาระบบยืนยันตัวตนเอง**: หลีกเลี่ยงการสร้างผู้ให้บริการข้อมูลประจำตัวขึ้นเอง แต่เซิร์ฟเวอร์ยังต้องตรวจสอบโทเค็นและบังคับใช้สิทธิ์
2. **ความปลอดภัยระดับองค์กร**: ใช้ประโยชน์จากผู้ให้บริการข้อมูลประจำตัวที่เชื่อถือได้ เช่น Microsoft Entra ID ซึ่งมีคุณลักษณะความปลอดภัยขั้นสูง
3. **การจัดการข้อมูลประจำตัวแบบรวมศูนย์**: ทำให้การจัดการวงจรชีวิตผู้ใช้ การควบคุมการเข้าถึง และการตรวจสอบการปฏิบัติตามข้อกำหนดง่ายขึ้น
4. **การยืนยันตัวตนหลายปัจจัย**: รับความสามารถ MFA จากผู้ให้บริการข้อมูลประจำตัวระดับองค์กร
5. **นโยบายการเข้าถึงแบบมีเงื่อนไข**: ได้รับประโยชน์จากการควบคุมการเข้าถึงตามระดับความเสี่ยงและการยืนยันตัวตนแบบปรับเปลี่ยนได้

**ข้อกำหนดในการนำไปใช้:**
- **การลงทะเบียนไคลเอ็นต์**: ควรเลือก Client ID Metadata Documents หรือ
  การลงทะเบียนล่วงหน้า ใช้ Dynamic Client Registration ที่เลิกใช้แล้วเฉพาะเพื่อ
  ความเข้ากันได้
- **การตรวจสอบกลุ่มเป้าหมายของโทเค็น**: ตรวจสอบว่าโทเค็นทั้งหมดออกให้เซิร์ฟเวอร์ MCP โดยเฉพาะอย่างชัดเจน
- **การตรวจสอบผู้ออกโทเค็น**: ตรวจสอบว่าผู้ออกโทเค็นตรงกับผู้ให้บริการข้อมูลประจำตัวที่คาดไว้
- **การตรวจสอบลายเซ็น**: ตรวจสอบความถูกต้องของโทเค็นด้วยวิธีเข้ารหัสลับ
- **การบังคับใช้วันหมดอายุ**: บังคับใช้ขีดจำกัดอายุการใช้งานของโทเค็นอย่างเข้มงวด
- **การตรวจสอบ Scope**: ตรวจสอบว่าโทเค็นมีสิทธิ์ที่เหมาะสมกับการดำเนินการที่ร้องขอ
- **การค้นหาข้อมูล**: เผยแพร่ Protected Resource Metadata ตาม RFC 9728 และประกาศ URL ของข้อมูลดังกล่าว
  ใน `WWW-Authenticate`; ค้นหาข้อมูลเมตาของเซิร์ฟเวอร์การอนุญาตจาก
  ทรัพยากร ไม่ใช่จากโทเค็นที่ยังไม่ได้ตรวจสอบ
- **โฟลว์รหัสการอนุญาต**: กำหนดให้ใช้ PKCE **S256**, URI สำหรับเปลี่ยนเส้นทางที่ตรงกันทุกประการ และ
  RFC 8707 `resource` ทั้งในคำขอการอนุญาตและคำขอโทเค็น
- **ผู้ออกการตอบกลับ**: เปรียบเทียบค่า RFC 9207 หากมี `iss` กับผู้ออกที่บันทึกไว้ โดยต้องตรงกันทุกประการ
  ก่อนเปลี่ยนเส้นทาง แม้จะไม่มีการประกาศก็ตาม และปฏิเสธหากไม่มีค่า
  เมื่อเซิร์ฟเวอร์ประกาศว่ารองรับ โดยต้องทำก่อนแลกรหัส
- **การผูกข้อมูลประจำตัว**: จัดเก็บการลงทะเบียนและโทเค็นโดยใช้ผู้ออกเป็นกุญแจ
  รับการลงทะเบียนใหม่เมื่อเปลี่ยนเซิร์ฟเวอร์การอนุญาต
- **การดึงข้อมูลเมตา**: บังคับใช้ CIMD/รายการอนุญาต OAuth egress และการตรวจสอบที่อยู่
  ที่แก้ไขแล้ว การตรวจสอบการเปลี่ยนเส้นทางซ้ำ และการจำกัดขนาด/และเวลา เพื่อป้องกัน SSRF

### **ความปลอดภัยของตรรกะการอนุญาต**

**มาตรการควบคุมสำคัญ:**
- **การตรวจสอบการอนุญาตอย่างครอบคลุม**: ทบทวนจุดตัดสินใจด้านการอนุญาตทั้งหมดเป็นประจำ
- **ค่าเริ่มต้นแบบปลอดภัยเมื่อเกิดข้อผิดพลาด**: ปฏิเสธการเข้าถึงเมื่อตรรกะการอนุญาตไม่สามารถตัดสินได้อย่างชัดเจน
- **ขอบเขตของสิทธิ์**: แบ่งแยกระดับสิทธิพิเศษและการเข้าถึงทรัพยากรต่าง ๆ อย่างชัดเจน
- **บันทึกการตรวจสอบ**: บันทึกการตัดสินใจด้านการอนุญาตทั้งหมดอย่างครบถ้วนเพื่อการเฝ้าระวังความปลอดภัย
- **ทบทวนการเข้าถึงเป็นประจำ**: ตรวจสอบสิทธิ์ของผู้ใช้และการกำหนดสิทธิพิเศษเป็นระยะ

## 2. **ความปลอดภัยของโทเค็นและมาตรการป้องกันการส่งผ่านโทเค็น**

**ความเสี่ยง OWASP MCP ที่จัดการ**: [MCP01 - การจัดการโทเค็นผิดพลาดและการเปิดเผยความลับ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **การป้องกันการส่งผ่านโทเค็น**

**ข้อกำหนดการอนุญาต MCP ห้ามการส่งผ่านโทเค็นอย่างชัดเจน** เนื่องจากมีความเสี่ยงด้านความปลอดภัยร้ายแรงดังนี้:

**ความเสี่ยงด้านความปลอดภัยที่จัดการ:**
- **การหลีกเลี่ยงมาตรการควบคุม**: หลีกเลี่ยงมาตรการควบคุมความปลอดภัยที่จำเป็น เช่น การจำกัดอัตรา การตรวจสอบคำขอ และการเฝ้าติดตามทราฟฟิก
- **ความเสี่ยงด้านความรับผิดชอบ**: อาจบดบังว่าไคลเอ็นต์และตัวกลางใดเป็นผู้ดำเนินการ ทำให้การตรวจสอบและสืบสวนเหตุการณ์ทำได้ยากขึ้น
- **การนำข้อมูลออกผ่านพร็อกซี**: เปิดทางให้ผู้ไม่หวังดีใช้เซิร์ฟเวอร์เป็นพร็อกซีเพื่อเข้าถึงข้อมูลโดยไม่ได้รับอนุญาต
- **การละเมิดขอบเขตความเชื่อถือ**: ทำลายสมมติฐานความเชื่อถือของบริการปลายทางเกี่ยวกับที่มาของโทเค็น
- **การเคลื่อนย้ายในแนวราบ**: โทเค็นที่ถูกเจาะระบบในหลายบริการทำให้ขยายการโจมตีได้กว้างขึ้น

**มาตรการควบคุมในการนำไปใช้:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **รูปแบบการจัดการโทเค็นอย่างปลอดภัย**

**แนวทางปฏิบัติที่ดีที่สุด:**
- **โทเค็นอายุสั้น**: ลดช่วงเวลาที่อาจถูกเปิดเผยด้วยการหมุนเวียนโทเค็นบ่อยครั้ง
- **การออกโทเค็นตามความจำเป็น**: ออกโทเค็นเฉพาะเมื่อจำเป็นสำหรับการดำเนินการนั้น ๆ
- **การจัดเก็บอย่างปลอดภัย**: ใช้โมดูลรักษาความปลอดภัยฮาร์ดแวร์ (HSM) หรือคลังเก็บกุญแจที่ปลอดภัย
- **การผูกโทเค็น**: ตรวจสอบ audience และ issuer ของโทเค็นให้ตรงกับ MCP
  ทรัพยากร ไคลเอ็นต์ และการดำเนินการเป้าหมาย
- **การเฝ้าระวังและการแจ้งเตือน**: ตรวจจับการใช้โทเค็นในทางที่ผิดหรือรูปแบบการเข้าถึงที่ไม่ได้รับอนุญาตแบบเรียลไทม์

## 3. **มาตรการควบคุมความปลอดภัยของสถานะแอปพลิเคชัน**

### **การป้องกันการจี้ State Handle**

**เวกเตอร์การโจมตีที่จัดการ:**
- **การคาดเดา Handle**: ตัวระบุที่คาดเดาได้เปิดเผยสถานะของผู้เรียกใช้รายอื่น
- **การนำกลับมาใช้ข้ามผู้ใช้**: มีการใช้ handle ที่ขโมยมาโดยใช้ข้อมูลระบุตัวตนอื่น
- **การอนุญาตโดยนัย**: มีการเข้าใจผิดว่าการครอบครอง handle เป็น
  หลักฐานยืนยันสิทธิ์เข้าถึง

**มาตรการควบคุม State Handle:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**ความปลอดภัยของการส่งข้อมูล:**
- **การบังคับใช้ HTTPS**: กำหนดให้ใช้ HTTPS สำหรับการส่งข้อมูล HTTP ระยะไกล
- **การจัดการข้อมูลรับรอง**: ส่งและตรวจสอบการอนุญาตในทุกคำขอ HTTP
- **การแยก stdio**: ปกป้องเซิร์ฟเวอร์ stdio ในเครื่องด้วยการแยกโพรเซสและ
  มาตรการควบคุมข้อมูลรับรองในสภาพแวดล้อม

### **ข้อพิจารณาเกี่ยวกับสถานะแบบมีสถานะและไร้สถานะ**

MCP `2026-07-28` เป็นแบบไร้สถานะในระดับโปรโตคอล อย่างไรก็ตาม แอปพลิเคชันยังอาจ
เก็บสถานะไว้ได้โดยส่ง handle ที่ระบุอย่างชัดเจนกลับมาจากการเรียกใช้เครื่องมือครั้งหนึ่ง แล้วรับ
handle นั้นเป็นอาร์กิวเมนต์ทั่วไปในการเรียกใช้ครั้งต่อ ๆ ไป

- จัดเก็บสถานะแยกจากการเชื่อมต่อขนส่งใดขนส่งหนึ่ง
- ผูก state handle กับ principal ที่ผ่านการยืนยันตัวตนไว้ทางฝั่งเซิร์ฟเวอร์
- ถือว่า handle เป็นชื่อเรียก ไม่ใช่ข้อมูลรับรองแบบ bearer
- กำหนดการหมดอายุและวิธีกู้คืนสำหรับ handle ที่หมดอายุการใช้งาน

## 4. **มาตรการควบคุมความปลอดภัยเฉพาะของ AI**

**ความเสี่ยง OWASP MCP ที่จัดการ**:
- [MCP06 - การบิดเบือนการไหลของเจตนา](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - การวางยาพิษเครื่องมือ](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - การแทรกคำสั่งและการเรียกใช้](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **การป้องกัน Prompt Injection**

**การผสานรวม Microsoft Prompt Shields:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**มาตรการควบคุมในการนำไปใช้:**

- **การตรวจสอบอินพุต**: บังคับใช้ Schema และข้อกำหนดทางธุรกิจกับอาร์กิวเมนต์
  ถือว่าผลลัพธ์จากเครื่องมือ เนื้อหาที่ดึงมา และข้อมูลเมตาเป็นข้อมูลที่ไม่น่าเชื่อถือ ห้ามถือ
  ว่าเป็นคำสั่งหรือแหล่งอำนาจ
- **การกำหนดขอบเขตเนื้อหา**: แยกคำสั่งของระบบออกจากเนื้อหาของผู้ใช้อย่างชัดเจน
- **ลำดับชั้นของคำสั่ง**: กำหนดกฎลำดับความสำคัญที่เหมาะสมเมื่อคำสั่งขัดแย้งกัน
- **การเฝ้าติดตามผลลัพธ์**: ตรวจจับผลลัพธ์ที่อาจเป็นอันตรายหรือถูกบิดเบือน

### **การป้องกันการวางยาพิษเครื่องมือ**

**กรอบการรักษาความปลอดภัยเครื่องมือ:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**การจัดการเครื่องมือแบบไดนามิก:**
- **เวิร์กโฟลว์การอนุมัติ**: ขอความยินยอมอย่างชัดเจนจากผู้ใช้เมื่อมีการแก้ไขเครื่องมือ
- **ความสามารถในการย้อนกลับ**: สามารถย้อนกลับไปใช้เครื่องมือเวอร์ชันก่อนหน้าได้
- **การตรวจสอบการเปลี่ยนแปลง**: บันทึกประวัติการแก้ไขคำจำกัดความของเครื่องมือทั้งหมดอย่างครบถ้วน
- **การประเมินความเสี่ยง**: ประเมินสถานะความปลอดภัยของเครื่องมือโดยอัตโนมัติ

## 5. **การป้องกันการโจมตี Confused Deputy**

### **ความปลอดภัยของ OAuth Proxy**

**มาตรการควบคุมการป้องกันการโจมตี:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**ข้อกำหนดในการนำไปใช้:**
- **การลงทะเบียนไคลเอ็นต์**: ควรเลือกการลงทะเบียนล่วงหน้าหรือ Client ID Metadata
  Documents; ให้ถือ Dynamic Client Registration เป็นทางเลือกสำรองเพื่อความเข้ากันได้
- **การตรวจสอบความยินยอมของผู้ใช้**: พร็อกซี MCP ที่ใช้ client
  ID ของบุคคลที่สามแบบคงที่ต้องได้รับความยินยอมจากไคลเอ็นต์แต่ละรายก่อนส่งต่อการอนุญาต
- **การตรวจสอบ URI สำหรับเปลี่ยนเส้นทาง**: ตรวจสอบปลายทางการเปลี่ยนเส้นทางอย่างเข้มงวดโดยใช้รายการอนุญาต
- **การป้องกันรหัสการอนุญาต**: ใช้รหัสอายุสั้นและบังคับให้ใช้ได้เพียงครั้งเดียว
- **การตรวจสอบข้อมูลประจำตัวไคลเอ็นต์**: ตรวจสอบข้อมูลรับรองและข้อมูลเมตาของไคลเอ็นต์อย่างรัดกุม

## 6. **ความปลอดภัยในการเรียกใช้เครื่องมือ**

### **แซนด์บ็อกซ์และการแยกสภาพแวดล้อม**

**การแยกสภาพแวดล้อมด้วยคอนเทนเนอร์:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**การแยกโพรเซส:**
- **แยกบริบทของแต่ละโพรเซส**: เรียกใช้เครื่องมือแต่ละรายการในพื้นที่โพรเซสที่แยกจากกัน
- **การสื่อสารระหว่างโพรเซส**: ใช้กลไก IPC ที่ปลอดภัยพร้อมการตรวจสอบความถูกต้อง
- **การเฝ้าติดตามโพรเซส**: วิเคราะห์พฤติกรรมขณะทำงานและตรวจจับความผิดปกติ
- **การบังคับใช้ทรัพยากร**: กำหนดขีดจำกัดสูงสุดสำหรับ CPU หน่วยความจำ และ/การดำเนินการ I/O

### **การนำหลักสิทธิ์น้อยที่สุดไปใช้**

**การจัดการสิทธิ์:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **มาตรการควบคุมความปลอดภัยของห่วงโซ่อุปทาน**

**ความเสี่ยง OWASP MCP ที่จัดการ**: [MCP04 - การโจมตีห่วงโซ่อุปทานซอฟต์แวร์และการดัดแปลงการพึ่งพา](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **การตรวจสอบการพึ่งพา**

**การรักษาความปลอดภัยองค์ประกอบอย่างครอบคลุม:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **การเฝ้าระวังอย่างต่อเนื่อง**

**การตรวจจับภัยคุกคามต่อห่วงโซ่อุปทาน:**
- **การเฝ้าติดตามสุขภาพของการพึ่งพา**: ประเมินปัญหาด้านความปลอดภัยของการพึ่งพาทั้งหมดอย่างต่อเนื่อง
- **การผสานรวมข้อมูลข่าวกรองภัยคุกคาม**: รับข้อมูลอัปเดตเกี่ยวกับภัยคุกคามห่วงโซ่อุปทานที่เกิดขึ้นใหม่แบบเรียลไทม์
- **การวิเคราะห์พฤติกรรม**: ตรวจจับพฤติกรรมที่ผิดปกติในองค์ประกอบภายนอก
- **การตอบสนองอัตโนมัติ**: ควบคุมองค์ประกอบที่ถูกเจาะระบบได้ทันที

## 8. **มาตรการควบคุมการเฝ้าระวังและการตรวจจับ**

**ความเสี่ยง OWASP MCP ที่จัดการ**: [MCP08 - การขาดการตรวจสอบและข้อมูลเทเลเมทรี](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **การจัดการข้อมูลและเหตุการณ์ด้านความปลอดภัย (SIEM)**

**กลยุทธ์การบันทึกข้อมูลอย่างครอบคลุม:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **การตรวจจับภัยคุกคามแบบเรียลไทม์**

**การวิเคราะห์พฤติกรรม:**
- **การวิเคราะห์พฤติกรรมผู้ใช้ (UBA)**: ตรวจจับรูปแบบการเข้าถึงที่ผิดปกติของผู้ใช้
- **การวิเคราะห์พฤติกรรมเอนทิตี (EBA)**: ตรวจสอบพฤติกรรมของเซิร์ฟเวอร์ MCP และเครื่องมือ
- **การตรวจจับความผิดปกติด้วยแมชชีนเลิร์นนิง**: ระบุภัยคุกคามด้านความปลอดภัยด้วย AI
- **การเชื่อมโยงข่าวกรองภัยคุกคาม**: จับคู่กิจกรรมที่สังเกตพบกับรูปแบบการโจมตีที่ทราบแล้ว

## 9. **การตอบสนองต่อเหตุการณ์และการกู้คืน**

### **ความสามารถในการตอบสนองอัตโนมัติ**

**การดำเนินการตอบสนองทันที:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **ความสามารถด้านนิติวิทยาศาสตร์**

**การสนับสนุนการสืบสวน:**
- **การเก็บรักษาบันทึกการตรวจสอบ**: การบันทึกข้อมูลที่แก้ไขไม่ได้ พร้อมความถูกต้องสมบูรณ์ที่ยืนยันด้วยการเข้ารหัส
- **การรวบรวมหลักฐาน**: รวบรวมข้อมูลประกอบด้านความปลอดภัยที่เกี่ยวข้องโดยอัตโนมัติ
- **การสร้างลำดับเหตุการณ์ขึ้นใหม่**: ลำดับเหตุการณ์โดยละเอียดที่นำไปสู่เหตุการณ์ด้านความปลอดภัย
- **การประเมินผลกระทบ**: การประเมินขอบเขตการถูกบุกรุกและการเปิดเผยข้อมูล

## **หลักการสำคัญของสถาปัตยกรรมความปลอดภัย**

### **การป้องกันเชิงลึก**
- **ชั้นความปลอดภัยหลายชั้น**: ไม่มีจุดล้มเหลวเพียงจุดเดียวในสถาปัตยกรรมความปลอดภัย
- **มาตรการควบคุมที่ซ้ำซ้อน**: มาตรการรักษาความปลอดภัยที่ทับซ้อนกันสำหรับฟังก์ชันสำคัญ
- **กลไกป้องกันความล้มเหลว**: ใช้การตั้งค่าเริ่มต้นที่ปลอดภัยเมื่อระบบพบข้อผิดพลาดหรือการโจมตี

### **การนำ Zero Trust มาใช้**
- **อย่าไว้วางใจ และตรวจสอบเสมอ**: ตรวจสอบเอนทิตีและคำขอทั้งหมดอย่างต่อเนื่อง
- **หลักการให้สิทธิ์เท่าที่จำเป็น**: กำหนดสิทธิ์การเข้าถึงขั้นต่ำให้กับทุกองค์ประกอบ
- **การแบ่งส่วนย่อย**: การควบคุมเครือข่ายและการเข้าถึงอย่างละเอียด

### **การพัฒนาความปลอดภัยอย่างต่อเนื่อง**
- **การปรับตัวตามภูมิทัศน์ภัยคุกคาม**: อัปเดตเป็นประจำเพื่อรับมือกับภัยคุกคามที่เกิดขึ้นใหม่
- **ประสิทธิผลของมาตรการควบคุมความปลอดภัย**: ประเมินและปรับปรุงมาตรการควบคุมอย่างต่อเนื่อง
- **การปฏิบัติตามข้อกำหนด**: ให้สอดคล้องกับมาตรฐานความปลอดภัย MCP ที่เปลี่ยนแปลงอยู่เสมอ

---

## **แหล่งข้อมูลสำหรับการนำไปใช้**

### **เอกสาร MCP อย่างเป็นทางการ**
- [ข้อกำหนด MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยของ MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [ข้อกำหนดการอนุญาต MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **แหล่งข้อมูลความปลอดภัย MCP จาก OWASP**
- [คู่มือความปลอดภัย OWASP MCP สำหรับ Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 ฉบับครอบคลุม พร้อมแนวทางนำไปใช้บน Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - ความเสี่ยงด้านความปลอดภัย MCP อย่างเป็นทางการจาก OWASP
- [เวิร์กช็อป MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - การฝึกอบรมด้านความปลอดภัย MCP บน Azure แบบลงมือปฏิบัติ

### **โซลูชันความปลอดภัยของ Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **มาตรฐานความปลอดภัย**
- [แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยของ OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 สำหรับโมเดลภาษาขนาดใหญ่](https://genai.owasp.org/)
- [กรอบงานความมั่นคงปลอดภัยทางไซเบอร์ของ NIST](https://www.nist.gov/cyberframework)

---

> **สำคัญ:** มาตรการควบคุมความปลอดภัยเหล่านี้อ้างอิงตามข้อกำหนด MCP
> `2026-07-28`. ตรวจสอบกับ
> [เอกสารอย่างเป็นทางการฉบับปัจจุบัน](https://modelcontextprotocol.io/specification/2026-07-28/)
> เสมอ เนื่องจากมาตรฐานยังคงเปลี่ยนแปลงอยู่

## สรุปประเด็นสำคัญ

เลือกมาตรการควบคุมสำหรับขอบเขตความเชื่อถือแต่ละจุด แล้วตรวจสอบการนำไปใช้
รายการนโยบายตัวอย่างไม่สามารถใช้แทนการบังคับใช้นโยบายได้

## ขั้นต่อไป

- ก่อนหน้า: [แนวทางปฏิบัติที่ดีที่สุดด้านความปลอดภัยของ MCP](./mcp-security-best-practices.md)
- กลับไปที่: [บทเรียนด้านความปลอดภัย](./README.md)
- ดำเนินเส้นทางหลักต่อ: [การยืนยันตัวตนแบบง่าย](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
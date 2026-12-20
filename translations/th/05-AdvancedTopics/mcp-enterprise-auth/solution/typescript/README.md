# แล็บการยืนยันตัวตนสำหรับองค์กร: โซลูชัน TypeScript

> บทเรียนนี้มีเป้าหมายที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

พอร์ตนี้เรียกใช้สัญญาหลักของแล็บภายในโปรเซส โดยใช้ผู้ออกใบรับรองในเครื่องชุดเดียวกัน
กลุ่มผู้รับและรหัสไคลเอ็นต์ชุดเดียวกับ [โซลูชัน Python](../python/README.md)โดย
ไม่ต้องใช้ MCP SDK เพราะครอบคลุมการออกโทเค็นและการตรวจสอบ แทนที่จะเป็น
การส่งข้อมูลผ่าน MCP ในแต่ละครั้งที่รันจะสร้างกุญแจสำหรับลงนามขึ้นมาใหม่ ดังนั้นในรีโพซิทอรีจึงไม่มี
กุญแจ

## ข้อกำหนดเบื้องต้น

- Node.js 26.14.0
- ไม่ต้องใช้ทรัพยากร บัญชี หรือการเข้าถึงเครือข่ายบนคลาวด์

## เรียกใช้

จากโฟลเดอร์นี้ ให้เรียกใช้:

```powershell
npm ci
npm run build
npm test
```

คาดว่าจะได้ `tests 13`, `pass 13`และ `fail 0`หากต้องการพิมพ์สรุปของแต่ละสถานการณ์ที่ไม่มีโทเค็น
ให้เรียกใช้ `npm start`.

## สิ่งที่การทดสอบพิสูจน์

การทดสอบทุกครั้งจะลงท้ายด้วยการตรวจสอบบันทึก ใน `src/audit.ts`ซึ่งจะยืนยันโทเค็นแต่ละรายการที่
ออกให้หรือยอมรับ และโยนข้อผิดพลาดหากโฟลว์ใดเปิดสิทธิ์การเข้าถึงกว้างขึ้น โฟลว์ที่ต้อง
หยุดจะไม่มีทั้งการตอบกลับที่มีโทเค็นและผลลัพธ์จากเครื่องมือ

| เกณฑ์ | การทดสอบ |
| --- | --- |
| กลุ่มผู้รับที่แตกต่างกันสามกลุ่มในการแลกเปลี่ยน ID-JAG และเซิร์ฟเวอร์ MCP ปฏิเสธ ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| โทเค็นข้อมูลประจำตัวไคลเอ็นต์ไม่มีหัวเรื่องผู้ใช้ และเรียกใช้เครื่องมือที่ต้องอาศัยการมอบสิทธิ์จากผู้ใช้ไม่ได้ | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| โทเค็นที่มีกลุ่มผู้รับไม่ถูกต้องจะถูกปฏิเสธ โดยมีกรณีควบคุมที่ระบุกลุ่มผู้รับถูกต้อง | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| เปลี่ยนไปใช้การมอบสิทธิ์จากผู้ใช้เมื่อไม่มีการประกาศ EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| ล้มเหลวอย่างชัดเจนเมื่อจำเป็นต้องใช้ EMA หรือไม่มีทางเลือกสำรอง | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| ความไม่ตรงกันของ `iss` RFC 9207 จะหยุดไคลเอ็นต์ก่อนมีการร้องขอโทเค็นใดๆ | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| โทเค็นรีเฟรชที่ถูกปฏิเสธจะนำไปสู่การอนุญาตใหม่ด้วยขอบเขตเดิม | `handles a declined refresh token by re-authorizing with the same scopes` |
| ไม่มี `offline_access` คำขอเมื่อ AS ไม่ได้ระบุไว้ | `doesn't ask for offline_access when the AS doesn't list it` |
| การรีเฟรชจะไม่เพิ่มขอบเขต | `never lets a refresh add scopes` |
| URL ข้อมูลเมตาที่มีพาธตามลำดับ SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| ข้อมูลรับรองจะผูกกับผู้ออกใบรับรอง | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| การมอบสิทธิ์จากผู้ใช้ด้วย PKCE `resource`และการยกระดับสิทธิ์ | `user delegation steps up to notes:write and acts for Alice` |

หากคุณลบ `iss` การเปรียบเทียบออกจาก `checkAuthorizationResponse` ใน
`src/client.ts`การทดสอบ RFC 9207 ทั้งสองรายการจะล้มเหลว

## สิ่งที่พอร์ตนี้ไม่ได้ทำซ้ำ

แล็บ Python ครอบคลุมสิ่งเหล่านี้ด้วย แต่พอร์ตนี้ไม่ได้ครอบคลุม:

- ผู้ให้บริการการยืนยันตัวตนของ MCP Python SDK ที่ใช้กับฟิกซ์เจอร์
- การลงทะเบียน CIMD และ DCR หลังจากย้ายเซิร์ฟเวอร์ และ DCR `application_type`
- ตารางการละเมิดข้อกำหนด ID-JAG และนโยบายกลุ่มของ IdP
- การทดสอบที่ส่ง `Mcp-Method` หรือ `Mcp-Name` ส่วนหัวที่ไม่ตรงกัน เซิร์ฟเวอร์ทรัพยากรตรวจสอบส่วนหัวเหล่านี้
  แต่ไม่มีการทดสอบในพอร์ตนี้ที่ส่งค่าที่ไม่ตรงกัน
- การตรวจสอบความสอดคล้องระหว่างทรานสคริปต์กับ README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# แคชแค็ตตาล็อกใน TypeScript

> บทเรียนนี้มุ่งเป้าไปที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

พอร์ตนี้ของ [บทเรียนเรื่องการแคช](../README.md) ให้บริการแค็ตตาล็อกเดียวกันด้วย
SDK ของ TypeScript การทดสอบนับคำขอที่ไปถึงเซิร์ฟเวอร์ในแต่ละ
สถานการณ์จาก
[ตารางจำนวนการดึงข้อมูล](../README.md#count-the-requests-that-reach-the-server),
ดังนั้นโปรดทำบทเรียน Python ให้เสร็จก่อน

## ข้อกำหนดเบื้องต้นและการตั้งค่า

ใช้ Node.js 26.14.0 ในไดเรกทอรีนี้:

```powershell
npm ci
npm run build
```

แพ็กเกจไคลเอ็นต์ เซิร์ฟเวอร์ และ core แบบโมดูลาร์กำหนดเวอร์ชันไว้ที่ 2.4.0 ส่วน Zod กำหนดไว้ที่
4.6.7, `@types/node` เป็น 26.0.0 และ TypeScript เป็น 6.0.3

ตัว `cross-spawn` กำหนด commit รุ่น upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, ตามแนวทางของรีโพซิทอรี
สำหรับ dependency ที่ปรับแก้แล้วซึ่งใช้เรียกโปรเซสบน Windows npm ตรวจสอบความถูกต้องของไฟล์เก็บถาวรใน
lockfile โดยไม่จำเป็นต้องปิดการตรวจสอบ TLS

## เรียกใช้

```powershell
npm run client
```

ไคลเอ็นต์เริ่มเซิร์ฟเวอร์ผ่าน stdio แล้วพิมพ์ผลลัพธ์ที่ได้จากการอ่านแต่ละครั้ง
เช่นเดียวกับบทเรียน Python หากหมายเลขการตอบกลับซ้ำกัน แสดงว่าไคลเอ็นต์ให้บริการ
การอ่านนั้นจากแคช:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

ผลลัพธ์จริงจะแสดงเยื้องบรรทัดเพิ่มเติม การอ่านรายงานแต่ละครั้งใช้คำขอสองรายการ:
หนึ่งรอบ `input_required` จากนั้นจึงลองซ้ำโดยมีคำตอบแนบมาด้วย
ทั้งสองรายการไม่ถูกแคช ดังนั้นหมายเลขจึงข้ามไป

`npm start` ให้บริการแค็ตตาล็อกเดียวกันผ่าน stdio สำหรับไคลเอ็นต์ MCP ทุกตัว

## ทำความเข้าใจไฟล์ต่าง ๆ

| ไฟล์ | หน้าที่ |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | เซิร์ฟเวอร์แค็ตตาล็อก ซึ่งมี `RequestLog` ของทุกคำขอที่ไปถึงเซิร์ฟเวอร์ และปลายทาง Streamable HTTP ภายในโปรเซสที่อยู่หลัง bearer token สำหรับ fixture |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` สำหรับบริบทการอนุญาต `createCatalogClient()`และ `readWithInput()` สำหรับรอบ MRTR |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) และ [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | เดโม stdio ด้านบน |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | มีการทดสอบหนึ่งรายการต่อสถานการณ์จำนวนการดึงข้อมูล |

เซิร์ฟเวอร์ใช้ `Server` ระดับต่ำ เพราะแค็ตตาล็อกควบคุม
เพจของตัวเอง โดยกำหนดคำใบ้สำหรับรายการไว้ทั้งเซิร์ฟเวอร์ด้วย `cacheHints` และส่งคืน
`ttlMs` และ `cacheScope` ในการอ่านแต่ละครั้ง เช่นเดียวกับเซิร์ฟเวอร์ Python

`createCatalogClient()` กำหนด `2026-07-28`ส่งผ่าน `cachePartition` และ
ที่ใช้ร่วมกันได้ (ไม่บังคับ) `responseCacheStore`และปิดการเติมข้อมูลอัตโนมัติของ MRTR
หัวข้อถัดไปจะอธิบายเหตุผล

## วิธีที่ไคลเอ็นต์ TypeScript แคชข้อมูล

ไคลเอ็นต์ TypeScript แคชข้อมูลตามค่าเริ่มต้น โดยมีที่เก็บข้อมูลในหน่วยความจำส่วนตัวแยกกันสำหรับ
ไคลเอ็นต์แต่ละตัว ซึ่งมีความแตกต่างจากไคลเอ็นต์ Python ที่การทดสอบแสดงให้เห็น:

| พฤติกรรม | Python `mcp` 2.3.0 | ไคลเอ็นต์ TypeScript 2.4.0 |
| --- | --- | --- |
| รายการโดยไม่มีเคอร์เซอร์ | แคชเฉพาะหน้าแรก | ไล่ดูทุกหน้าและแคชผลรวมทั้งหมดไว้รายการเดียวภายใต้คำใบ้ของหน้าแรก การเรียกรายการครั้งแรกจะส่งคำขอสองรายการในกรณีนี้ |
| รายการที่มีเคอร์เซอร์ รวมถึง `""` | ไปถึงเซิร์ฟเวอร์เสมอ หากเกิดข้อผิดพลาด `-32602` ระบบจะลบหน้าแรกที่แคชไว้ออก | ไปถึงเซิร์ฟเวอร์เสมอ หากเกิดข้อผิดพลาด `-32602` จะไม่ลบข้อมูลใด ๆ ออกจากแคช ดังนั้นห้องทดลองจึงส่งผ่าน `cacheMode: 'refresh'` เพื่อเริ่มใหม่ |
| พาร์ทิชันส่วนตัว | `CacheConfig(partition=...)` | ตัวเลือก `cachePartition` นี้ |
| นาฬิกา | `CacheConfig(clock=...)` | `Date.now`, ซึ่งอ่านค่าเมื่อสร้างไคลเอ็นต์ การทดสอบจำลอง `Date` ไว้ก่อน |
| การเปลี่ยนแปลงรายการหรือการอัปเดตทรัพยากรบน `subscriptions/listen` สตรีม | SDK ลบรายการออกจากแคชโดยอัตโนมัติ | SDK ลบรายการออกจากแคชโดยอัตโนมัติ |
| ผลลัพธ์ที่ได้ผ่าน `input_required`หรือการลองซ้ำที่มีการกำหนดค่าเริ่มต้นไว้ | จะไม่มีการแคช | `readResource()` แคชผลลัพธ์สุดท้ายของการแลกเปลี่ยนที่เติมข้อมูลอัตโนมัติ โดยใช้ URI เพียงอย่างเดียวเป็นคีย์ และส่งรายการดังกล่าวให้การลองซ้ำที่มีการกำหนดค่าเริ่มต้นไว้ในครั้งถัดไป |

ข้อกำหนดระบุว่าผลลัพธ์จากการลองซ้ำที่มี `inputResponses` หรือ
`requestState` **ห้าม** ถูกแคช และยังระบุด้วยว่าไคลเอ็นต์ **ห้าม** ให้บริการ
การตอบกลับที่แคชไว้สำหรับคำขอที่มีเมธอดหรือพารามิเตอร์แตกต่างจาก
คำขอที่ทำให้เกิดผลลัพธ์นั้น แถวสุดท้ายละเมิดกฎทั้งสองข้อ การทดสอบ canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` พิสูจน์เรื่องนี้: การลองซ้ำที่กำหนดค่าเริ่มต้นไว้ `json` ได้รับรายงานที่แคชไว้ `csv` กลับมา

ดังนั้นไคลเอ็นต์ในห้องทดลองจึงกำหนดค่า `inputRequired: { autoFulfill: false }`จากนั้น
`readResource()` ปฏิเสธผลลัพธ์ `input_required` ด้วย
`UNSUPPORTED_RESULT_TYPE`และ `readWithInput()` ดำเนินการทุกรอบผ่าน
`client.request()`ซึ่งจะไม่อ่านหรือเขียนแคชการตอบกลับ หาก
การทดสอบ canary เริ่มล้มเหลวหลังอัปเกรด SDK ให้ตรวจสอบบันทึกประจำรุ่นก่อน
นำตัวป้องกันนี้ออก

ข้อกำหนดอธิบายว่าแต่ละหน้าเป็นการตอบกลับที่แคชแยกกันได้
ผลรวมทั้งหมดเป็นทางเลือกในการออกแบบของ SDK ซึ่งยังปลอดภัยในกรณีนี้ เพราะ
เซิร์ฟเวอร์ใช้ `cacheScope` เดียวกันกับทุกหน้า ตามที่ข้อกำหนด
กำหนดไว้

## ตรวจสอบ

```powershell
npm test
```

คาดหวังให้ `pass 8` และ `fail 0`การทดสอบจะเรียกใช้เซิร์ฟเวอร์ภายในโปรเซสผ่าน
Streamable HTTP พร้อม `fetch`แบบกำหนดเอง จึงไม่มีการเปิดรับฟังที่พอร์ต ส่วน
โทเค็น fixture `Bearer local-alice` และ `Bearer local-bob` ใช้แทนข้อมูลรับรองที่
ผ่านการตรวจสอบแล้ว ไม่ใช่การยืนยันตัวตนจริง

เพื่อฝึกฝน ให้ทำให้ `cachePartition()` ส่งค่าคงที่ แล้วเรียกใช้การ
ทดสอบอีกครั้ง การทดสอบการสลับผู้เรียกจะล้มเหลว เพราะ Bob ได้รับโปรไฟล์ที่แคชไว้ของ Alice:
ข้อมูลที่แคชไว้

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

คืนค่าแฮชก่อนดำเนินการต่อ

## ที่มาของซอร์ส

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` และ
  `ClientResponseCache` ใน `dist` บันเดิลที่เผยแพร่
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` และ `acceptedContent()`.
- [ข้อกำหนดการแคช](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  และ [ข้อกำหนดการแบ่งหน้า](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
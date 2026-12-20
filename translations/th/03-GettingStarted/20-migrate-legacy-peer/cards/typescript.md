# คู่มือย้าย TypeScript

> บทเรียนนี้อ้างอิง [ข้อกำหนด MCP ฉบับ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ใช้คู่มือนี้เพื่อย้ายเซิร์ฟเวอร์และไคลเอนต์ MCP ของ TypeScript จาก
`@modelcontextprotocol/sdk` แพ็กเกจ (วันที่ 2025-11-25 และก่อนหน้านั้น) ไปยัง
แพ็กเกจแบบโมดูล (2026-07-28)ทุกชื่อ API ในที่นี้ตรวจสอบกับ
[แท็ก v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
ของซอร์สโค้ด SDK แล้ว

> [!IMPORTANT]
> ขั้นตอนที่ 5 รันด้วย Node.js 26.14.0 และ Python 3.13.14 (2026-12-04)ส่วน
> ตัวอย่างอื่นไม่ได้รันแยกต่างหาก ชื่อ API และพฤติกรรมที่อ้างในเครื่องหมายคำพูด
> มาจากซอร์สโค้ดและเอกสารของแท็กที่ลิงก์ไว้ในแต่ละส่วน

คู่มือทางการสองฉบับ ได้แก่

- [อัปเกรดจาก v1.x เป็น v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  การย้ายแพ็กเกจ
- [รองรับการแก้ไขฉบับ 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  การย้ายโปรโตคอล หมายเลขบรรทัดด้านล่างอ้างอิงไฟล์นี้ เว้นแต่จะระบุไว้เป็นอย่างอื่น

## ขั้นตอนที่ 1: ออกจาก monolith ของ v1

v1 รวมทุกอย่างไว้ใน `@modelcontextprotocol/sdk`ส่วน v2 แยกออกเป็นแพ็กเกจดังนี้:

| แพ็กเกจ | เวอร์ชัน | สิ่งที่นำเข้าจากแพ็กเกจนี้ |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`ส่วน Stdio อยู่ใน `./stdio` subpath: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`ส่วน Stdio อยู่ใน `./stdio` subpath: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` ค่าคงที่ |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`อะแดปเตอร์ Node มีลำดับเวอร์ชันแยกต่างหาก |

รัน codemod ที่รูทของแพ็กเกจ ไม่ใช่ `./src`เพราะยังเขียนทับ
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` บรรทัด 21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

codemod จัดการเปลี่ยนชื่อส่วนใหญ่ให้ สิ่งที่คุณจะสังเกตเห็นมีดังนี้:

- **การนำเข้า Stdio ย้ายไปอยู่ใน subpath**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  บรรทัด 14-30). `@modelcontextprotocol/sdk/client/stdio.js` เปลี่ยนเป็น
  `@modelcontextprotocol/client/stdio`.
- **ฟังก์ชัน `server.tool()` ที่รับอาร์กิวเมนต์แบบ variadic ถูกนำออกแล้ว**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  บรรทัด 3-17)ใช้ `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` ตอนนี้คือ `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  บรรทัด 5-9, 33-35)ความล้มเหลวในเครื่องคือ `SdkError`ส่วนความล้มเหลวผ่าน HTTP คือ
  `SdkHttpError` พร้อมชนิดที่กำหนดไว้ `.status`.

## ขั้นตอนที่ 2: การอัปเกรดเพียงอย่างเดียวยังคงใช้ 2025-11-25

การย้ายแพ็กเกจไม่ได้เปลี่ยนการสื่อสารผ่านสาย คู่มืออัปเกรดระบุไว้เช่นนั้นในขั้นตอนที่ 7
(`SKILL.md` บรรทัด 38-44)เซิร์ฟเวอร์ที่ยังเรียก
`server.connect(new StdioServerTransport())` ให้บริการเฉพาะไคลเอนต์ยุค 2025 และ
“ไคลเอนต์ที่ล็อกไว้กับ 2026-07-28 จะเชื่อมต่อกับเซิร์ฟเวอร์นี้ไม่ได้” ในฝั่งไคลเอนต์
“โดยค่าเริ่มต้น `Client.connect()` จะทำการ `initialize` จับมือแบบเดียวกับปี 2025
กับ v1.x แบบไบต์ต่อไบต์” (บรรทัด 43-44).

ดังนั้น ไคลเอนต์เริ่มต้นที่สร้างขึ้นเองก็ยังเป็นไคลเอนต์รุ่นเก่า:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## ขั้นตอนที่ 3: เปิดใช้ในไคลเอนต์

เพิ่ม `versionNegotiation` ลงในตัวเลือกของไคลเอนต์ (บรรทัด 47-58;
`packages/client/src/client/client.ts` บรรทัด 234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` อยู่ที่ `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` บรรทัด 90). `getProtocolEra()`
และ `getNegotiatedProtocolVersion()` อยู่ที่ `client.ts` บรรทัด 1397 และ 1386

| `mode` | ผลที่เกิดขึ้นเมื่อเชื่อมต่อกับเพียร์ที่รองรับเฉพาะปี 2025 |
| --- | --- |
| ไม่มี หรือ `'legacy'` (ค่าเริ่มต้น) | ไม่มีการตรวจสอบ `initialize`เหมือนกับ v1 |
| `'auto'` | ตรวจสอบ `server/discover`แล้วจึงย้อนกลับไปใช้ `initialize`. `getProtocolEra()` ส่งกลับ `'legacy'`. |
| `{ pin: '2026-07-28' }` | ไม่มีการย้อนกลับ `connect()` ปฏิเสธพร้อม `SdkError(EraNegotiationFailed)` (บรรทัด 57-58; “ไม่มีการย้อนกลับในโหมด pin” ที่ `versionNegotiation.ts` บรรทัด 528-530). |

แถว pin คือกฎ “การลดระดับแบบเงียบต้องล้มเหลว” ของการทดลองนี้ ซึ่งฝังอยู่ใน SDK

### สิ่งที่ `'auto'` ใช้เป็นหลักฐานบ่งชี้ยุค

นโยบายการตรวจสอบของคู่มือ (บรรทัด 68-89) สอดคล้องกับข้อกำหนดของ
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
และ
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
เกี่ยวกับความเข้ากันได้แบบย้อนหลัง และเข้มงวดกว่า SDK Python 2.3.0 ในเรื่องการยืนยันตัวตน:

- **การยืนยันตัวตนไม่เคยใช้เลือกยุค.** “HTTP `401` หรือ `403` การปฏิเสธการตรวจสอบไม่ใช่
  หลักฐานบ่งชี้ยุค” `connect()` ปฏิเสธพร้อม `SdkHttpError` ซึ่งมีรหัสเป็น
  `ClientHttpAuthentication` หรือ `ClientHttpForbidden`และไม่ย้อนกลับไปใช้โหมดอื่น
  (บรรทัด 75-82)ในซอร์สโค้ด การตรวจสอบจัดประเภทกรณีนี้เป็น `'auth-required'`
  (`versionNegotiation.ts` บรรทัด 410).
- **รหัส 5xx ก็ไม่ใช่หลักฐานบ่งชี้ยุคเช่นกัน.** ปฏิเสธพร้อม
  `SdkHttpError(EraNegotiationFailed)` (บรรทัด 82-83).
- **การหมดเวลาขึ้นอยู่กับ transport.** สำหรับ stdio หากไม่มีคำตอบภายใน `timeoutMs`
  จะถือว่าเป็นรุ่นเก่า ดังนั้นไคลเอนต์จึงย้อนกลับไปใช้โหมดเดิม ส่วน HTTP จะปฏิเสธพร้อม
  `SdkError(RequestTimeout)` (บรรทัด 83-87). `timeoutMs` อยู่ที่
  `versionNegotiation.ts` บรรทัด 53
- **การตรวจสอบ stdio ทำงานในโปรเซสพี่น้อง.** สำหรับ `StdioClientTransport`SDK จะ
  ตรวจสอบจากโปรเซสที่สองซึ่งมีอายุสั้น เซสชันของโปรเซสคุณเอง
  จะไม่เห็น `server/discover` (บรรทัด 91-98)เหตุผลที่คู่มือให้ไว้คือ เซิร์ฟเวอร์ rmcp จะออกจากการทำงาน
  เมื่อมีคำขอเข้ามาก่อน `initialize`ดังนั้น บันทึก
  การสื่อสารผ่านสายของ TypeScript สำหรับการย้อนกลับไปใช้โหมดเดิมจึงไม่แสดงการตรวจสอบเหมือน trace ของ Python ในการทดลองนี้
  ให้บันทึกโปรเซสพี่น้อง หรือตรวจสอบ `getProtocolEra()`.

คู่มือยังระบุด้วยว่าใครไม่ควรตั้งค่าเริ่มต้นเป็น `'auto'`: CLI ที่สร้างโปรเซสใหม่ทุกครั้งที่เรียกใช้
และเครื่องมือดีบัก เพราะการตรวจสอบจะเปลี่ยนบทถอดความที่บันทึกไว้ (บรรทัด 118-123).

## ขั้นตอนที่ 4: ให้บริการทั้งสองยุคบนเซิร์ฟเวอร์

เซิร์ฟเวอร์ที่สร้างบน `McpServer` ไม่เปลี่ยนแปลง แต่จุดเริ่มต้นเปลี่ยน

**Stdio.** แทนที่ `await server.connect(new StdioServerTransport())` ด้วย
`serveStdio(() => buildServer())` จาก `@modelcontextprotocol/server/stdio`
(บรรทัด 197-213)ส่ง `{ legacy: 'reject' }` เพื่อปฏิเสธการเปิดการเชื่อมต่อจากยุค 2025 โดยประกาศตัวเลือก
ไว้เป็น `legacy?: 'serve' | 'reject'` ที่
`packages/server/src/server/serveStdio.ts` บรรทัด 98 และ `serveStdio` อยู่ที่บรรทัด 375

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** ใช้ `createMcpHandler(factory)` จาก `@modelcontextprotocol/server`
(บรรทัด 138-155; `createMcpHandler.ts` บรรทัด 682)ค่าเริ่มต้นของมัน `legacy: 'stateless'`
ให้บริการคำขอยุค 2025 โดยไม่มีเซสชัน และ `'reject'` ปฏิเสธคำขอเหล่านั้น
(`createMcpHandler.ts` บรรทัด 168)บน Node ให้ครอบด้วยสิ่งนี้หนึ่งครั้งโดยใช้ `toNodeHandler(handler)`
จาก `@modelcontextprotocol/node` (บรรทัด 176; `packages/middleware/node/src/toNodeHandler.ts`
บรรทัด 129)หากคุณมีเซิร์ฟเวอร์ HTTP ของ v1 ที่ใช้เซสชัน ให้ส่งทราฟฟิกปี 2025 ไปยังเซิร์ฟเวอร์นั้นโดยวาง
`isLegacyRequest(request)` ไว้หน้าตัวจัดการ `{ legacy: 'reject' }` คำขอ
(บรรทัด 157-174).

ตัวอย่าง
[รองรับสองยุค](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
ของ SDK เอง `serveStdio(buildServer)` (`server.ts` แสดงทั้งสองแบบ:) และ
`createMcpHandler(buildServer)` (`server.ts` บรรทัด 50)โดยมีไคลเอนต์ที่เชื่อมต่อ
ครั้งหนึ่งด้วย `mode: 'legacy'` และอีกครั้งด้วย `mode: 'auto'` (`client.ts` บรรทัด 24-43).

## ขั้นตอนที่ 5: รันบทถอดความร่วม

บทเรียน [โซลูชัน TypeScript ของบทเรียนหลักแบบไร้สถานะ](../../17-stateless-core/solution/typescript/README.md)
ใช้ `serveStdio(..., { legacy: 'reject' })` และ
`createMcpHandler(..., { legacy: 'reject' })` อยู่แล้ว โดยตรึงแพ็กเกจไว้ที่ 2.4.0
และอะแดปเตอร์ Node ไว้ที่ 2.1.2 ใช้ Node.js 26.14.0 และ Python 3.13.17 จาก
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

คาดว่าจะได้ `Ran 1 test` และ `OK`. `npm test` รันบทถอดความนี้หลังจาก
บทเรียนมี `test_protocol.py`ของตัวเอง และการรัน CI ตัวอย่าง `npm test`ทำการเล่นซ้ำ
บทถอดความ
[ผ่านสาย](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)ซึ่งเป็นชุดเดียวกับที่
ภาษาอื่นทุกภาษานำมาเล่นซ้ำ

### ปัญหาที่ทราบ: stdio ของ SDK 2.4.0 ตรวจสอบเวอร์ชันเฉพาะตอนเปิดการเชื่อมต่อ

ข้อกำหนดระบุว่า หากเซิร์ฟเวอร์ไม่รองรับเวอร์ชันที่ร้องขอ เซิร์ฟเวอร์
**ต้อง** ตอบกลับด้วย `UnsupportedProtocolVersionError`และระบุว่า “เซิร์ฟเวอร์
ยอมรับหรือปฏิเสธแต่ละคำขอแยกจากกัน”
([การเจรจาเวอร์ชันโปรโตคอล](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

ใน SDK 2.4.0 `serveStdio` จะจัดประเภทเฉพาะข้อความตอนเปิดการเชื่อมต่อ หลังจาก
คำขอสมัยใหม่ครั้งแรกที่ไม่ใช่ `server/discover`การเชื่อมต่อจะถูกตรึงไว้
และคำขอถัดไปจะส่งตรงไปยังเซิร์ฟเวอร์โดยไม่ตรวจสอบเวอร์ชัน ส่วน
ขั้นตอนของบทถอดความ `unsupported-version` ตรวจพบปัญหานี้: หลังจาก `tools/list` ที่
`2026-07-28`คำกล่าวอ้างของ `tools/list` ที่ระบุว่า `1900-01-01` กลับส่งผลลัพธ์มาแทน
ของ `-32022`ตัวจัดการ HTTP ไม่ได้รับผลกระทบ เพราะตรวจสอบทุกคำขอ

เซิร์ฟเวอร์ในบทเรียนแก้ปัญหานี้ด้วย `VersionCheckedStdio`
transport ขนาดเล็กที่ส่งผ่าน `serveStdio`ของ `transport` ตัว transport
ตอบคำขอใดก็ตามที่ระบุเวอร์ชันที่ไม่รองรับด้วย `-32022` พร้อมค่า
`supported` และ `requested` แล้วส่งต่อคำขออื่นทั้งหมด ให้นำ
ออกเมื่อมี SDK รุ่นที่ตรวจสอบทุกคำขอ stdio **ยังไม่ได้ตรวจสอบ:** ว่า
SDK รุ่นหลังแก้ปัญหานี้หรือไม่ ยังไม่มีการยื่นรายงานปัญหาไปยังโครงการต้นทางจาก
หลักสูตรนี้

## ขั้นตอนที่ 6: ทำแบบฝึกหัดกับเพียร์รุ่นเก่า

โซลูชัน [แบบฝึกหัดเพียร์รุ่นเก่าของ TypeScript](../solution/typescript/README.md) รัน
`@modelcontextprotocol/client` เวอร์ชัน 2.4.0 กับเพียร์ Python ที่ตรึงเวอร์ชันเดียวกับ
โซลูชัน Python และบันทึกทุกข้อความที่ส่งผ่านสาย ใช้ Node.js
26.14.0 และ Python 3.10 ขึ้นไป จาก
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

คาดว่าจะได้ `tests 30` และ `pass 30`ผลทดสอบยืนยันตารางโหมดในขั้นตอนที่ 3:
`'auto'` ยังคงใช้โหมดสมัยใหม่เมื่อเชื่อมกับเพียร์ 2026-07-28 และย้อนกลับไปใช้ `initialize`
สำหรับคำตอบจากการตรวจสอบรุ่นเก่าทุกกรณี พร้อมทั้ง `{ pin: '2026-07-28' }` ปฏิเสธพร้อม
`EraNegotiationFailed` ก่อน `initialize`ผลทดสอบยังพบรายละเอียดเหล่านี้ด้วย
ซึ่งไม่ได้ระบุไว้ในหัวข้อย่อยของขั้นตอนที่ 3:

- **การตรวจสอบในโปรเซสพี่น้องทำให้ trace ของคุณเองไม่แสดงยุค.** เมื่อใช้
  `StdioClientTransport`trace ของเซสชันจะไม่มี `server/discover`ดังนั้นจึง
  พิสูจน์ไม่ได้ `2026-07-28` ด้วย การสืบทอดคลาสว่างจาก
  `StdioClientTransport` จะตรวจสอบในโปรเซสของเซสชันเอง ซึ่งคุณสามารถ
  บันทึกไว้ได้
- **ข้อผิดพลาด 403 อาจหลุดออกมาเป็น `InsufficientScopeError`.** 403 เปล่า ๆ จะให้ผลเป็น
  `SdkHttpError(ClientHttpForbidden)`แต่ 403 ที่มี
  `error="insufficient_scope"` และไม่มีผู้ให้บริการ OAuth จะให้ผลเป็น
  `InsufficientScopeError`ซึ่งไม่ใช่ `SdkError`ทั้งสองกรณีไม่ส่ง
  `initialize`.
- **บน stdio ข้อผิดพลาดด้านสิทธิ์ในการตรวจสอบจะเป็นตัวกำหนดยุค.** หาก
  การตรวจสอบได้รับ `-32010`, `'auto'` จะถือว่าสิ่งนั้นเป็นแบบ legacy และส่ง `initialize`.
  ใช้โหมด pin หรือปฏิเสธการย้อนกลับด้วยตนเองเหมือนที่โซลูชัน
  `refusePermissionFallback()` ทำ การป้องกันนี้เป็นแนวปฏิบัติของแล็บนี้ ไม่ใช่
  กฎของข้อกำหนด
- **การตรวจสอบเอาต์พุตต้องมี `listTools()` เป็นอันดับแรก.** `callTool()` จะปฏิเสธ
  เนื้อหาแบบมีโครงสร้างที่ละเมิด `outputSchema`ทั้งในสองยุค แต่
  เฉพาะเมื่อก่อนหน้านี้ `listTools()` แคชสคีมาไว้แล้ว

กลับไปที่ [ภาพรวมบทเรียน](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
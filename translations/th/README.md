# Model Context Protocol (MCP) สำหรับผู้เริ่มต้น

![MCP-for-beginners](../../translated_images/th/mcp-beginners.2ce2b317996369ff.webp) 

[![ผู้ร่วมพัฒนา GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![ปัญหา GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![คำขอดึง GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![ยินดีรับ PR](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![รายการ MCP ยอดนิยม](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![ผู้ติดตาม GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork ของ GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![ดาว GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord ของ Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

หลักสูตรโอเพนซอร์สนี้แนะนำพื้นฐานของ Model Context Protocol (MCP) ผ่านตัวอย่างข้ามภาษาในสถานการณ์จริงด้วย .NET (C#), Java, TypeScript, JavaScript, Rust และ Python หลักสูตรนี้ออกแบบมาสำหรับนักพัฒนา โดยเน้นเทคนิคที่ใช้ได้จริงในการสร้างเวิร์กโฟลว์ AI แบบโมดูลาร์ ปรับขนาดได้ และปลอดภัย ตั้งแต่เซิร์ฟเวอร์ที่รับคำขอตัวแรก ไปจนถึงการค้นหา การให้สิทธิ์ การทดสอบ การติดตั้งใช้งาน การกำหนดเส้นทาง และการปรับขนาด

## สิ่งที่คุณจะได้เรียนรู้

- อธิบายโฮสต์ ไคลเอ็นต์ เซิร์ฟเวอร์ MCP และความสามารถของแต่ละส่วนได้
- อธิบายการทำงานของโมเดล MCP แบบไร้สถานะที่อิงตามคำขอ: ไม่ต้องตั้งค่าเซสชัน เซิร์ฟเวอร์จะอธิบายตัวเองด้วย `server/discover`และแต่ละคำขอจะมีข้อมูลเมตาของตัวเอง
- สร้างและทดสอบเซิร์ฟเวอร์ MCP และเชื่อมต่อไคลเอ็นต์ได้
- นำแนวปฏิบัติด้านความปลอดภัยมาใช้กับแอปพลิเคชัน MCP
- ใช้ MCP ในโครงการที่ใช้งานได้จริงและสำรวจรูปแบบขั้นสูง

## เริ่มต้นอย่างรวดเร็ว

คุณจำเป็นต้องมีความรู้พื้นฐานด้านการเขียนโปรแกรม [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)และ [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)ซึ่งมาพร้อมกับ npm

1. โคลนที่เก็บและเปิดใน VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   หากต้องการดาวน์โหลดโดยไม่มีคำแปล ให้ใช้คำแนะนำ sparse-checkout ใน [รองรับหลายภาษา](#multi-language-support).
2. ติดตั้งและสร้าง [ตัวอย่างเซิร์ฟเวอร์แรกด้วย TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. เรียกใช้ `npm run inspector` ตามที่อธิบายไว้ในตัวอย่าง ใช้ Inspector รุ่นแก้ไข 2.18.0 เลือกโปรโตคอลสมัยใหม่ เชื่อมต่อ และเรียกใช้ `add` ด้วย `1` และ `2`ผลลัพธ์ควรเป็น `3`คู่มือ [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) อธิบายเครื่องมือและคำแนะนำด้านความปลอดภัยของรุ่น 2.17.0

   หากแพ็กเกจ Inspector ไม่มีให้ใช้จากรีจิสทรีของคุณ ให้ทำตาม [คำแนะนำการสร้างจากซอร์ส](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)จากนั้นเรียกใช้คำสั่งนี้จากไดเรกทอรีตัวอย่าง โดยแทนที่ `<inspector-cli-path>` ด้วยเส้นทาง CLI ที่สร้างแล้ว:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. เรียนต่อในบทเรียน [เซิร์ฟเวอร์แรก](./03-GettingStarted/01-first-server/README.md) และ [เส้นทางการเรียนรู้](#your-learning-journey)หากต้องการใช้ภาษาอื่น ให้เลือก [ตัวอย่างเครื่องคิดเลข](#basic-mcp-calculator-samples)เช่น [เครื่องคิดเลข Python](./03-GettingStarted/samples/python/README.md).

## เวอร์ชัน MCP

หลักสูตรนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)MCP ใช้เวอร์ชันโปรโตคอลตามวันที่ โปรดดู [การกำหนดเวอร์ชันข้อกำหนด](https://modelcontextprotocol.io/specification/versioning) และ [มีอะไรเปลี่ยนแปลงใน MCP](./01-CoreConcepts/mcp-2026-07-28.md) สำหรับรายละเอียด

เวอร์ชัน `2026-07-28` นำ `initialize` แฮนด์เชกและ `Mcp-Session-Id` เซสชันโปรโตคอลออก คุณไม่ต้องเปิดเซสชันก่อนเรียกใช้เครื่องมือ: แต่ละคำขอมีเวอร์ชันโปรโตคอลและความสามารถของไคลเอ็นต์ และไคลเอ็นต์สามารถเรียกใช้ `server/discover` ก่อนเพื่อเรียนรู้ว่าเซิร์ฟเวอร์รองรับอะไร แอปพลิเคชันยังคงเก็บสถานะของตัวเองได้ เพียงแต่ MCP ไม่กำหนดให้โปรโตคอลต้องส่งสถานะนั้น บทเรียนที่ตั้งใจคงพฤติกรรมแบบเก่าไว้จะระบุว่าเป็นแบบเดิม

## สถานะปัจจุบัน

ณ วันที่ 4 ธันวาคม 2026 บทเรียนและตัวอย่างจากโครงการในโมดูล 00-12 กำหนดเป้าหมาย MCP `2026-07-28`เซิร์ฟเวอร์ โฮสต์ และผู้ให้บริการภายนอกที่กล่าวถึงในบทเรียนอาจรองรับรุ่นอื่น

- **การตรวจสอบอัตโนมัติ:** เวิร์กโฟลว์ [การตรวจสอบตัวอย่าง](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ตามคำจำกัดความ](../../.github/workflows/samples-ci.yml)) ผ่านงานตรวจสอบ 60 งานบน `main` ที่คอมมิต `7977ad14`โดยมีงานแบบมีเงื่อนไขหนึ่งงานที่ถูกข้ามไป ครอบคลุม Rust, Java, JavaScript และ TypeScript, .NET และ Python งานบางส่วนเป็นชุดทดสอบร่วมที่ครอบคลุมตัวอย่างหลายรายการ การเปลี่ยนแปลงในภายหลังได้รับการตรวจสอบในคำขอดึงของตนเอง
- **สิ่งที่การตรวจสอบไม่ได้ยืนยัน:** การตรวจสอบเหล่านี้เรียกใช้การสร้างและทดสอบแบบออฟไลน์ แต่ไม่ได้เรียกใช้โค้ดทุกส่วนในบทเรียน และไม่ได้ทดสอบผู้ให้บริการโมเดลหรือคลาวด์จริง ขั้นตอนลงชื่อเข้าใช้ หรือเครื่องมือแบบกราฟิก โปรดตรวจสอบข้อกำหนดเบื้องต้นของแต่ละบทเรียนสำหรับขั้นตอนที่ต้องใช้บัญชีหรือทรัพยากรของคุณเอง
- **รายละเอียดและประวัติ:** บันทึกการเปลี่ยนแปลง [แสดงรายการการเปลี่ยนแปลงของหลักสูตรตามวันที่ ส่วน](./changelog.md) รายงานการแก้ไข [บันทึกขอบเขตการตรวจสอบและประเด็นที่ยังคงค้างอยู่ และ](./REMEDIATION_REPORT.md) รายงานการตรวจสอบ [เป็นข้อมูลฐานย้อนหลัง ณ วันที่ 2 ธันวาคม](./AUDIT_REPORT.md) การแปล
- **มีการแก้ไขไฟล์ภาษาอังกฤษด้วยตนเองเท่านั้น สำเนาที่แปลแล้วสร้างขึ้นโดยอัตโนมัติและอาจไม่ทันต่อการเปลี่ยนแปลงภาษาอังกฤษล่าสุด:** เส้นทางการเรียนรู้ของคุณ

## ทำตามขั้นตอนเหล่านี้ตามลำดับ หรือใช้ตารางหลักสูตรเพื่อเลือกหัวข้อ

ทำความเข้าใจ

1. **เริ่มจาก:** บทนำ [และ](./00-Introduction/README.md) แนวคิดหลัก [สร้าง](./01-CoreConcepts/README.md).
2. **สร้าง:** เซิร์ฟเวอร์แรก [ไคลเอ็นต์](./03-GettingStarted/01-first-server/README.md), [ไคลเอ็นต์ LLM](./03-GettingStarted/02-client/README.md)จากนั้นสำรวจ [VS Code](./03-GettingStarted/03-llm-client/README.md)stdio [Streamable HTTP](./03-GettingStarted/04-vscode/README.md), [และ](./03-GettingStarted/05-stdio-server/README.md), [Inspector](./03-GettingStarted/06-http-streaming/README.md)หากต้องการ ลองใช้ [Foundry Toolkit](./03-GettingStarted/13-mcp-inspector/README.md)และ [โฮสต์ MCP อื่นๆ](./03-GettingStarted/07-aitk/README.md) รักษาความปลอดภัย [ศึกษา](./03-GettingStarted/12-mcp-hosts/README.md).
3. **ความปลอดภัย:** การยืนยันตัวตนแบบง่าย [OAuth](./02-Security/README.md), [และ](./03-GettingStarted/11-simple-auth/README.md), [Microsoft Entra ID](./05-AdvancedTopics/mcp-oauth2-demo/README.md)นำไปใช้ [สำรวจ](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **การทดสอบ:** การติดตั้งใช้งาน [การนำไปใช้จริง](./03-GettingStarted/08-testing/README.md), [แนวทางปฏิบัติที่ดีที่สุด](./03-GettingStarted/09-deployment/README.md), [และ](./04-PracticalImplementation/README.md), [กรณีศึกษา](./08-BestPractices/README.md)ศึกษาเพิ่มเติม [เลือกจากหัวข้อขั้นสูงที่เหลือ](./09-CaseStudy/README.md).
5. **หัวข้อขั้นสูง:** การมีส่วนร่วมของชุมชน [บทเรียนการเริ่มนำไปใช้ในระยะแรก](./05-AdvancedTopics/README.md), [เวิร์กช็อป](./06-CommunityContributions/README.md), [ห้องปฏิบัติการฐานข้อมูล](./07-LessonsfromEarlyAdoption/README.md), [และ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [เครื่องมือ](./11-MCPServerHandsOnLabs/README.md)หากต้องการ สำรวจ [การใช้งานเซิร์ฟเวอร์ขั้นสูง](./12-tooling/README.md)การชักชวนให้ผู้ใช้ตอบ MRTR [และ](./03-GettingStarted/10-advanced/README.md), [MCP Apps](./05-AdvancedTopics/mcp-protocol-features/README.md)หลักสูตรฉบับสมบูรณ์ [เวลาเป็นเพียงการประมาณเพื่อวางแผน ไม่ใช่เวลาที่วัดจริง และไม่รวมการตั้งค่า การดาวน์โหลด และการจัดเตรียมทรัพยากรคลาวด์ หมายเลขดัชนีใช้สำหรับนำทาง ไม่ใช่บทเรียนที่ต้องจับเวลาเพิ่มเติม](./03-GettingStarted/15-mcp-apps/README.md).

## ระดับเริ่มต้น

ไม่จำเป็นต้องมีประสบการณ์ MCP; **ระดับกลาง** สมมติว่าคุณสร้างเครื่องมือในเครื่องได้; **ระดับสูง** สมมติว่าคุณสามารถรักษาความปลอดภัยและทดสอบเครื่องมือได้ แต่ละบทเรียนที่ลิงก์ไว้ระบุข้อกำหนดเบื้องต้นของตนเอง **โมดูล** หัวข้อ

| คำอธิบาย | ลิงก์ | ระดับ | เวลาโดยประมาณ | บทนำสู่ MCP | ภาพรวมของ Model Context Protocol และความสำคัญต่อไปป์ไลน์ AI |
|--------|-------|-------------|------|-------|----------------|
| 00 | อ่านเพิ่มเติม | ระดับเริ่มต้น | [20–40 นาที](./00-Introduction/README.md) | อภิธานศัพท์ MCP | คำอธิบายที่เข้าใจง่ายของโฮสต์ ไคลเอ็นต์ เซิร์ฟเวอร์ การค้นหา การให้สิทธิ์ และคำศัพท์หลักอื่นๆ |
| 0.1 | อภิธานศัพท์ | ระดับเริ่มต้น | [เอกสารอ้างอิง](./00-Introduction/glossary.md) | อธิบายแนวคิดหลัก | สำรวจแนวคิดหลักของ MCP อย่างละเอียด |
| 01 | อ่านเพิ่มเติม | ระดับเริ่มต้น | [20–40 นาที](./01-CoreConcepts/README.md) | มีอะไรเปลี่ยนแปลงใน MCP | โปรโตคอลไร้สถานะ เฟรมเวิร์ก Extensions และการเลิกใช้ฟีเจอร์ในข้อกำหนดปัจจุบัน |
| 1.1 | คู่มือ (2026-07-28) | ระดับเริ่มต้น | [20–40 นาที](./01-CoreConcepts/mcp-2026-07-28.md) | ความปลอดภัยใน MCP | ภัยคุกคามด้านความปลอดภัยและแนวทางปฏิบัติที่ดีที่สุด รายการตรวจสอบสำหรับองค์กรเป็นทางเลือก |
| 02 | อ่านเพิ่มเติม | ระดับเริ่มต้น | [20–40 นาที](./02-Security/README.md) | การให้สิทธิ์ CIMD และ DCR | เปรียบเทียบการลงทะเบียน CIMD ที่แนะนำกับวิธีสำรอง DCR ที่เลิกใช้แล้ว โดยใช้เซิร์ฟเวอร์ MCP ที่มีการป้องกัน |
| 2.1 | ตัวอย่าง | ระดับสูง | [60–120 นาที](./02-Security/samples/cimd-dcr-auth/README.md) | เริ่มต้นใช้งาน MCP | การตั้งค่าสภาพแวดล้อม เซิร์ฟเวอร์พื้นฐาน |
| 03 | ไคลเอ็นต์และการผสานรวม | อ่านเพิ่มเติม/ระดับเริ่มต้น | [การนำทาง](./03-GettingStarted/README.md) | เซิร์ฟเวอร์แรก | สร้างเซิร์ฟเวอร์ MCP ตัวแรกของคุณ |
| 3.1 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/01-first-server/README.md) | ไคลเอ็นต์แรก | พัฒนาไคลเอ็นต์ MCP พื้นฐาน |
| 3.2 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/02-client/README.md) | ไคลเอ็นต์ที่ใช้ LLM | ผสานรวมโมเดลภาษาขนาดใหญ่ |
| 3.3 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/03-llm-client/README.md) | การผสานรวม VS Code | ใช้เซิร์ฟเวอร์ MCP ใน VS Code |
| 3.4 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/04-vscode/README.md) | เซิร์ฟเวอร์ stdio | สร้างเซิร์ฟเวอร์โดยใช้การขนส่ง stdio |
| 3.5 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/05-stdio-server/README.md) | การสตรีม HTTP | นำการสตรีม HTTP มาใช้ใน MCP |
| 3.6 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/06-http-streaming/README.md) | Microsoft Foundry Toolkit | ใช้ Microsoft Foundry Toolkit ร่วมกับ MCP |
| 3.7 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/07-aitk/README.md) | การทดสอบ | ทดสอบการติดตั้งใช้งานเซิร์ฟเวอร์ MCP ของคุณ |
| 3.8 | คู่มือ | ระดับกลาง | [45–90 นาที](./03-GettingStarted/08-testing/README.md) | การติดตั้งใช้งาน | นำเซิร์ฟเวอร์ MCP ไปใช้งานจริง |
| 3.9 | คู่มือ | ระดับกลาง | [60–120 นาที](./03-GettingStarted/09-deployment/README.md) | การใช้งานเซิร์ฟเวอร์ขั้นสูง | ใช้เซิร์ฟเวอร์ขั้นสูงเพื่อใช้ฟีเจอร์ขั้นสูงและปรับปรุงสถาปัตยกรรม |
| 3.10 | คู่มือ | ระดับสูง | [60–120 นาที](./03-GettingStarted/10-advanced/README.md) | การยืนยันตัวตนแบบง่าย | บทที่แสดงวิธีใช้การยืนยันตัวตนตั้งแต่เริ่มต้นและ RBAC |
| 3.11 | คู่มือ | ระดับกลาง | [60–120 นาที](./03-GettingStarted/11-simple-auth/README.md) | โฮสต์ MCP | กำหนดค่า Claude Desktop, Cursor, Cline และโฮสต์ MCP อื่นๆ |
| 3.12 | คู่มือ | ระดับเริ่มต้น | [45–90 นาที](./03-GettingStarted/12-mcp-hosts/README.md) | MCP Inspector | ดีบักและทดสอบเซิร์ฟเวอร์ MCP ด้วยเครื่องมือ Inspector |
| 3.13 | คู่มือ | ระดับเริ่มต้น | [30–45 นาที](./03-GettingStarted/13-mcp-inspector/README.md) | ถามผู้ใช้หรือโมเดล | ย้ายแล้ว |
| 3.14 | เก็บไว้สำหรับบุ๊กมาร์กเก่า: ถามผู้ใช้ใน 3.18 และถามโมเดลใน 5.6 หรือ 3.3 (ไปต่อที่ไหน) | เอกสารอ้างอิง | [5 นาที](./03-GettingStarted/14-sampling/README.md) | MCP Apps | สร้าง MCP Apps |
| 3.15 | คู่มือ | ระดับสูง | [60–120 นาที](./03-GettingStarted/15-mcp-apps/README.md) | Foundry Toolbox คืออะไร | ไม่บังคับ – ต้องใช้คลาวด์ |
| 3.16 | แสดงรายการเครื่องมือใน Microsoft Foundry toolbox ด้วย MCP Inspector และ Python; ต้องใช้ Azure | **ทรัพยากรแบบชำระเงิน.** คู่มือ (ระดับกลาง) | [30–45 นาที](./03-GettingStarted/16-foundry-toolbox/README.md) | โมดูล | ระดับ |
| 3.17 | คำขอแบบไร้สถานะและแฮนเดิลที่ระบุชัดเจน | การค้นหา ข้อมูลเมตา ตะกร้าที่ผูกกับผู้เรียก และเรพลิกาสองชุดที่อยู่เบื้องหลังการกำหนดเส้นทางแบบวนรอบ; Python, TypeScript, C#, รวมถึงพอร์ต Java และ Rust สำหรับการแลกเปลี่ยนหลัก | [คู่มือ](./03-GettingStarted/17-stateless-core/README.md) | ระดับกลาง | 45–60 นาที |
| 3.18 | อินพุตจากผู้ใช้แบบหลายรอบการโต้ตอบ | การขอข้อมูลเพิ่มเติม ความยินยอมที่ระบุชัดเจน สถานะการดำเนินการต่อที่ได้รับการปกป้อง และการลองใหม่อย่างปลอดภัย; โหมด URL จะถามในเบราว์เซอร์โดยไม่เปิดเผยข้อมูลรับรอง; Python, TypeScript, C#, รวมถึงไคลเอ็นต์โหมด URL ที่ทำงานสอดคล้องกันใน Java | [คู่มือ](./03-GettingStarted/18-multi-round-trip/README.md) | ระดับกลาง | 45–60 นาที |
| 3.19 | การสมัครรับข้อมูลและเหตุการณ์การเปลี่ยนแปลง | ฟังการเปลี่ยนแปลง ตอบรับ กรอง สมัครฟังอีกครั้งหลังสตรีมหลุด และกำจัดการลองซ้ำโดยใช้คีย์การดำเนินการ; Python | [คู่มือ](./03-GettingStarted/19-subscriptions/README.md) | ระดับกลาง | 30–45 นาที |
| 3.20 | ย้ายเพียร์เวอร์ชันเดือนพฤศจิกายน | ตรวจสอบเพียร์เก่าและใหม่ ใช้ทางเลือกสำรองเฉพาะเมื่อได้รับอนุญาตและห้ามใช้เมื่อเกิดข้อผิดพลาดด้านการอนุญาต พร้อมพิสูจน์ว่าใช้รีวิชันใดด้วยการติดตามข้อมูลบนสายสื่อสาร; แล็บ Python พร้อมการ์ดการย้ายสำหรับ Python, TypeScript, C#, Java และ Rust | [คู่มือ](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ขั้นสูง | 60–75 นาที |
| 04 | การนำไปใช้จริง | SDK การดีบัก การทดสอบ เทมเพลตพรอมป์ต์ที่นำกลับมาใช้ได้ | [อ่านเพิ่มเติม](./04-PracticalImplementation/README.md) | ระดับกลาง | 60–120 นาที |
| 4.1 | การแบ่งหน้า | จัดการชุดผลลัพธ์ขนาดใหญ่ด้วยการแบ่งหน้าโดยใช้เคอร์เซอร์ | [คู่มือ](./04-PracticalImplementation/pagination/README.md) | ระดับกลาง | 45–90 นาที |
| 4.2 | การแคช | แค็ตตาล็อกแคชโดยไม่แบ่งปันข้อมูลของผู้เช่า: `ttlMs`, `cacheScope`, แคชส่วนตัวตามบริบทการอนุญาต และการทำให้แคชใช้ไม่ได้เมื่อมีการเปลี่ยนแปลง | [คู่มือ](./04-PracticalImplementation/caching/README.md) | ระดับกลาง | 30–45 นาที |
| 05 | หัวข้อขั้นสูงใน MCP | AI หลายรูปแบบ การปรับขนาด การใช้งานระดับองค์กร | [อ่านเพิ่มเติม](./05-AdvancedTopics/README.md) | ขั้นสูง | การนำทาง |
| 5.1 | การผสานรวม Azure | การผสานรวม MCP กับ Azure | [คู่มือ](./05-AdvancedTopics/mcp-integration/README.md) | ขั้นสูง | 60–120 นาที |
| 5.2 | ความสามารถหลายรูปแบบ | การทำงานกับข้อมูลหลายรูปแบบ | [คู่มือ](./05-AdvancedTopics/mcp-multi-modality/README.md) | ขั้นสูง | 60–120 นาที |
| 5.3 | สาธิต OAuth2 | นำการพิสูจน์ตัวตน OAuth2 ไปใช้ | [คู่มือ](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | ระดับกลาง | 60–120 นาที |
| 5.4 | บริบทที่ระบุชัดเจน | ใช้อาร์กิวเมนต์ URI ของทรัพยากร และแฮนเดิลที่เซิร์ฟเวอร์สร้างขึ้น; Roots แบบเดิมเลิกใช้แล้วใน MCP `2026-07-28` | [คู่มือ](./05-AdvancedTopics/mcp-root-contexts/README.md) | ขั้นสูง | 60–120 นาที |
| 5.5 | การกำหนดเส้นทาง | กลยุทธ์การกำหนดเส้นทาง MCP | [คู่มือ](./05-AdvancedTopics/mcp-routing/README.md) | ขั้นสูง | 60–120 นาที |
| 5.6 | เรียกใช้โมเดลโดยตรง | สร้างเนื้อหาด้วยผู้ให้บริการโมเดลโดยตรง พร้อมจำกัดค่าใช้จ่ายและแยกความยินยอม; Sampling แบบเดิมเลิกใช้แล้วใน MCP `2026-07-28` | [คู่มือ](./05-AdvancedTopics/mcp-sampling/README.md) | ขั้นสูง | 60–120 นาที |
| 5.7 | การปรับขนาด | ปรับขนาดการใช้งาน MCP | [คู่มือ](./05-AdvancedTopics/mcp-scaling/README.md) | ขั้นสูง | 60–120 นาที |
| 5.8 | ความปลอดภัย | ข้อควรพิจารณาด้านความปลอดภัยขั้นสูง | [คู่มือ](./05-AdvancedTopics/mcp-security/README.md) | ขั้นสูง | 60–120 นาที |
| 5.9 | การค้นหาเว็บ | นำความสามารถในการค้นหาเว็บไปใช้ | [คู่มือ](./05-AdvancedTopics/web-search-mcp/README.md) | ขั้นสูง | 60–120 นาที |
| 5.10 | การสตรีมแบบเรียลไทม์ | สร้างฟังก์ชันการสตรีมแบบเรียลไทม์ | [คู่มือ](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ขั้นสูง | 60–120 นาที |
| 5.11 | การค้นหาแบบเรียลไทม์ | นำการค้นหาแบบเรียลไทม์ไปใช้ | [คู่มือ](./05-AdvancedTopics/mcp-realtimesearch/README.md) | ขั้นสูง | 60–120 นาที |
| 5.12 | การพิสูจน์ตัวตน Entra ID | การพิสูจน์ตัวตนด้วย Microsoft Entra ID | [คู่มือ](./05-AdvancedTopics/mcp-security-entra/README.md) | ระดับกลาง | 60–120 นาที |
| 5.13 | การผสานรวม Foundry | ผสานรวมกับ Microsoft Foundry | [คู่มือ](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | ขั้นสูง | 60–120 นาที |
| 5.14 | วิศวกรรมบริบท | เทคนิคสำหรับวิศวกรรมบริบทอย่างมีประสิทธิภาพ | [คู่มือ](./05-AdvancedTopics/mcp-contextengineering/README.md) | ขั้นสูง | 60–120 นาที |
| 5.15 | ทรานสปอร์ตแบบกำหนดเองของ MCP | การใช้งานทรานสปอร์ตแบบกำหนดเอง | [คู่มือ](./05-AdvancedTopics/mcp-transport/README.md) | ขั้นสูง | 60–120 นาที |
| 5.16 | ฟีเจอร์ของโปรโตคอล | การแจ้งความคืบหน้า การยกเลิก เทมเพลตทรัพยากร | [คู่มือ](./05-AdvancedTopics/mcp-protocol-features/README.md) | ขั้นสูง | 60–120 นาที |
| 5.17 | การให้เหตุผลแบบหลายเอเจนต์เชิงปฏิปักษ์ | เอเจนต์สองตัวโต้แย้งคนละฝ่ายโดยใช้เครื่องมือ MCP ร่วมกัน และให้เอเจนต์ผู้ตัดสินประเมินผล | [คู่มือ](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | ขั้นสูง | 60–120 นาที |
| 5.18 | เอเจนต์ที่โฮสต์ด้วย Foundry Toolbox | **ไม่บังคับ – ต้องใช้คลาวด์.** เอเจนต์ที่โฮสต์ด้วย Python หรือ .NET ซึ่งใช้ Foundry toolbox พร้อมการตรวจสอบการอนุมัติฝั่งผู้เรียก การตรึงเวอร์ชัน และการค้นหาเครื่องมือ; ต้องใช้ Azure (ทรัพยากรแบบชำระเงิน) | [คู่มือ](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ขั้นสูง | 60–90 นาที |
| 5.19 | ส่วนขยายเบต้า | **วิชาเลือก.** เปรียบเทียบ Skills, Server Cards และ Events ตามช่วงวงจรชีวิต; เรียกใช้ฟิกซ์เจอร์ Events ในเครื่องด้วยโหมด polling | [คู่มือ](./05-AdvancedTopics/mcp-beta-extensions/README.md) | ขั้นสูง | 45–60 นาที |
| 5.20 | ส่วนขยาย Tasks | ส่งคืนงาน ไม่ใช่คำสัญญา: เลือกเข้าร่วม ดึงข้อมูล ส่งอินพุต ยกเลิก และดำเนินการต่อหลังรีสตาร์ต (ส่วนขยายเบต้า); Python, C# | [คู่มือ](./05-AdvancedTopics/mcp-tasks/README.md) | ขั้นสูง | 60–75 นาที |
| 5.21 | นโยบายเกตเวย์ | อนุญาตคำขอที่เกตเวย์ส่งต่อจริง: ตรวจสอบการกำหนดเส้นทางและ `Mcp-Param-*` ส่วนหัวให้สอดคล้องกับเนื้อหาคำขอ อนุญาตจากโทเค็น เพิ่มระดับขอบเขตสิทธิ์ ส่งต่อบริบทการติดตาม W3C และลองเขียนที่สูญหายอีกครั้งอย่างปลอดภัย; Python, TypeScript; นโยบาย APIM เป็นตัวเลือก | [คู่มือ](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ขั้นสูง | 75–90 นาที |
| 5.22 | การพิสูจน์ตัวตนระดับองค์กร (วิชาเลือก) | ใครเป็นผู้ออกโทเค็นนี้ และออกให้ใคร? เปรียบเทียบการมอบสิทธิ์ผู้ใช้ ข้อมูลรับรองไคลเอ็นต์ (M2M) และการแลกเปลี่ยน Enterprise-Managed Authorization ID-JAG ตามผู้ออกและกลุ่มผู้รับ โดยใช้เฉพาะผู้ออกในเครื่อง; Python, TypeScript | [คู่มือ](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | ขั้นสูง | 60–90 นาที |
| 06 | การมีส่วนร่วมของชุมชน | วิธีร่วมพัฒนาระบบนิเวศ MCP | [คู่มือ](./06-CommunityContributions/README.md) | ระดับกลาง | 20–40 นาที |
| 6.1 | การค้นพบไม่ใช่สิ่งเดียวกับความน่าเชื่อถือ | ตรวจสอบรายการในรีจิสทรี ตรึงข้อกำหนดเครื่องมือ และแยกการค้นพบออกจากสิทธิ์ | [คู่มือ](./06-CommunityContributions/discover-vs-trust/README.md) | ระดับกลาง | 45–60 นาที |
| 07 | ข้อคิดเห็นจากการเริ่มใช้งานระยะแรก | เรื่องราวการนำไปใช้จริง | [คู่มือ](./07-LessonsfromEarlyAdoption/README.md) | ระดับกลาง | 20–40 นาที |
| 7.1 | เซิร์ฟเวอร์ MCP ของ Microsoft | สำรวจตัวอย่างเซิร์ฟเวอร์ MCP ของ Microsoft | [คู่มือ](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | ระดับกลาง | 20–40 นาที |
| 08 | แนวทางปฏิบัติที่ดีที่สุดสำหรับ MCP | ประสิทธิภาพ ความทนทานต่อข้อผิดพลาด ความยืดหยุ่น | [คู่มือ](./08-BestPractices/README.md) | ระดับกลาง | 20–40 นาที |
| 8.1 | ไซด์คาร์เพื่อความน่าเชื่อถือ | สำรวจรูปแบบด้านความน่าเชื่อถือ | [คู่มือ](./08-BestPractices/reliability-sidecars/README.md) | ระดับกลาง | 60–120 นาที |
| 8.2 | การออกแบบเครื่องมือ | ออกแบบเครื่องมือที่โมเดลเลือกใช้ได้และไคลเอ็นต์ไว้วางใจได้: ผลลัพธ์แบบมีโครงสร้าง ข้อจำกัดของสคีมา ข้อกำหนดที่ตรึงไว้ | [คู่มือ](./08-BestPractices/tool-design/README.md) | ระดับกลาง | 60–90 นาที |
| 09 | กรณีศึกษาของ MCP | ตัวอย่างการนำไปใช้จริง | [คู่มือ](./09-CaseStudy/README.md) | ระดับกลาง | 20–40 นาที |
| 9.1 | กรณีศึกษา MCP ด้านเอกสาร | สำรวจสถานการณ์การใช้งานเซิร์ฟเวอร์เอกสาร | [คู่มือ](./09-CaseStudy/docs-mcp/README.md) | ระดับกลาง | 45–90 นาที |
| 10 | เวิร์กช็อปลงมือปฏิบัติ | การสร้างเซิร์ฟเวอร์ MCP ด้วย Microsoft Foundry Toolkit | [เวิร์กช็อป](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | ระดับกลาง | การนำทาง |
| 10.1 | โมเดลและเอเจนต์ | สำรวจโมเดลและเอเจนต์ | [แล็บ 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | ระดับกลาง | 45–90 นาที |
| 10.2 | เอเจนต์เบราว์เซอร์ | เชื่อมต่อเอเจนต์เบราว์เซอร์ | [แล็บ 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | ระดับกลาง | 45–90 นาที |
| 10.3 | เซิร์ฟเวอร์สภาพอากาศ | สร้างเซิร์ฟเวอร์สภาพอากาศ | [แล็บ 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | ระดับกลาง | 45–90 นาที |
| 10.4 | เวิร์กโฟลว์การพัฒนา | ทำเวิร์กโฟลว์ Git และเอดิเตอร์ให้เป็นอัตโนมัติ | [แล็บ 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | ระดับกลาง | 45–90 นาที |
| 11 | การผสานรวมฐานข้อมูลกับเซิร์ฟเวอร์ MCP | เส้นทางการเรียนรู้แบบลงมือปฏิบัติ 13 แล็บที่ครอบคลุมสำหรับการผสานรวม PostgreSQL | [แล็บ](./11-MCPServerHandsOnLabs/README.md) | ขั้นสูง | การนำทาง |
| 11.1 | บทนำ | ภาพรวมของ MCP ที่ผสานรวมกับฐานข้อมูลและกรณีการใช้งานด้านการวิเคราะห์ค้าปลีก | [แล็บ 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.2 | สถาปัตยกรรมหลัก | ทำความเข้าใจสถาปัตยกรรมเซิร์ฟเวอร์ MCP ชั้นฐานข้อมูล และรูปแบบความปลอดภัย | [แล็บ 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.3 | ความปลอดภัยและการรองรับผู้เช่าหลายราย | Row Level Security การพิสูจน์ตัวตน และการเข้าถึงข้อมูลแบบหลายผู้เช่า | [แล็บ 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.4 | การตั้งค่าสภาพแวดล้อม | การตั้งค่าสภาพแวดล้อมการพัฒนา Docker และทรัพยากร Azure | [แล็บ 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.5 | การออกแบบฐานข้อมูล | การตั้งค่า PostgreSQL การออกแบบสคีมาค้าปลีก และข้อมูลตัวอย่าง | [แล็บ 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.6 | การนำเซิร์ฟเวอร์ MCP ไปใช้ | สร้างเซิร์ฟเวอร์ที่ผสานรวมกับฐานข้อมูล | [แล็บ 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.7 | การพัฒนาเครื่องมือ | สร้างเครื่องมือสืบค้นฐานข้อมูลและการตรวจสอบสคีมา | [แล็บ 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.8 | การค้นหาเชิงความหมาย | นำเวกเตอร์เอ็มเบดดิงไปใช้ด้วย Azure OpenAI และ pgvector | [แล็บ 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.9 | การทดสอบและการดีบัก | กลยุทธ์การทดสอบ เครื่องมือดีบัก และแนวทางการตรวจสอบความถูกต้อง | [แล็บ 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.10 | การผสานรวม VS Code | กำหนดค่าการผสานรวม MCP ของ VS Code และการใช้งาน AI Chat | [แล็บ 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.11 | กลยุทธ์การปรับใช้ | การปรับใช้ Docker, Azure Container Apps และข้อควรพิจารณาในการปรับขนาด | [แล็บ 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.11a | เรพลิกาจริงสองชุด | **วิชาเลือก.** เรียกใช้คำขอเดียวกันบนกระบวนการเรพลิกาสองชุดโดยใช้ที่เก็บข้อมูลร่วมกัน ปิดและเริ่มชุดหนึ่งใหม่ ลองซ้ำอย่างปลอดภัย และเชื่อมโยงเทรซเข้าด้วยกัน; มีเทมเพลต Azure ที่จำกัดงบประมาณให้เลือก | [คู่มือ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | ขั้นสูง | 45–60 นาที |
| 11.12 | การตรวจสอบติดตาม | Application Insights การบันทึกข้อมูล การตรวจสอบประสิทธิภาพ | [แล็บ 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 11.13 | แนวทางปฏิบัติที่ดีที่สุด | การเพิ่มประสิทธิภาพ ความปลอดภัยที่รัดกุม และเคล็ดลับสำหรับระบบใช้งานจริง | [แล็บ 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | ขั้นสูง | แล็บละ 45–90 นาที |
| 12 | เครื่องมือ | เชื่อมต่อเซิร์ฟเวอร์ MCP กับแอปพลิเคชันโฮสต์ | [คู่มือ](./12-tooling/README.md) | ระดับกลาง | 20–40 นาที |
| 12.1 | แอป Copilot | ใช้เซิร์ฟเวอร์ MCP ในแอป Copilot | [คู่มือ](./12-tooling/01-copilot-app/README.md) | ระดับกลาง | 45–90 นาที |

## โปรเจกต์โค้ดตัวอย่าง

เลือกตัวอย่างเครื่องคิดเลขเพื่อเริ่มต้น จากนั้นสำรวจการนำไปใช้จริง

### ตัวอย่างเครื่องคิดเลข MCP ขั้นพื้นฐาน

| ภาษา | คำอธิบาย | ลิงก์ |
|----------|-------------|------|
| C# | ตัวอย่างเซิร์ฟเวอร์ MCP | [ดูโค้ด](./03-GettingStarted/samples/csharp/README.md) |
| Java | เครื่องคิดเลข MCP | [ดูโค้ด](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | ตัวอย่าง MCP | [ดูโค้ด](./03-GettingStarted/samples/javascript/README.md) |
| Python | เซิร์ฟเวอร์ MCP | [ดูโค้ด](./03-GettingStarted/samples/python/README.md) |
| TypeScript | ตัวอย่าง MCP | [ดูโค้ด](./03-GettingStarted/samples/typescript/README.md) |
| Rust | ตัวอย่าง MCP | [ดูโค้ด](./03-GettingStarted/samples/rust/README.md) |

### การใช้งาน MCP ขั้นสูง

| ภาษา | คำอธิบาย | ลิงก์ |
|----------|-------------|------|
| C# | ตัวอย่างขั้นสูง | [ดูโค้ด](./04-PracticalImplementation/samples/csharp/README.md) |
| Java กับ Spring | ตัวอย่างแอปคอนเทนเนอร์ | [ดูโค้ด](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | ตัวอย่างขั้นสูง | [ดูโค้ด](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | การใช้งานที่ซับซ้อน | [ดูโค้ด](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | ตัวอย่างคอนเทนเนอร์ | [ดูโค้ด](./04-PracticalImplementation/samples/typescript/README.md) |

## ความรู้พื้นฐานที่จำเป็น

MCP คือโปรโตคอล ซึ่งเป็นชุดกฎร่วมกันสำหรับแลกเปลี่ยนข้อมูล โดย MCP **โฮสต์** คือแอปพลิเคชันที่จัดการการโต้ตอบกับโมเดล และสร้าง MCP **ไคลเอ็นต์** สำหรับ MCP แต่ละ **เซิร์ฟเวอร์** ที่เชื่อมต่อด้วย ไคลเอ็นต์แต่ละตัวสื่อสารกับเซิร์ฟเวอร์เพียงหนึ่งตัว เซิร์ฟเวอร์เปิดให้ใช้ความสามารถต่าง ๆ เช่น เครื่องมือ ทรัพยากร และพรอมป์ต ตัวโมเดลเองไม่ใช่ไคลเอ็นต์ MCP

## ความช่วยเหลือและแหล่งข้อมูล

- ใช้ [คู่มือการเรียน](./study_guide.md) เพื่อดูแผนภาพภาพรวมและเส้นทางการเรียนรู้ที่แนะนำ ใช้ [อภิธานศัพท์](./00-Introduction/glossary.md) สำหรับคำศัพท์ที่ไม่คุ้นเคย และ [บันทึกการเปลี่ยนแปลง](./changelog.md) สำหรับการอัปเดตหลักสูตร
- เข้าร่วม [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) เพื่อพูดคุยเกี่ยวกับ MCP หรือไปที่ [ฟอรัมสำหรับนักพัฒนา Microsoft Foundry](https://aka.ms/foundry/forum) เพื่อแสดงความคิดเห็นเกี่ยวกับผลิตภัณฑ์และแจ้งข้อผิดพลาด
- สำรวจ [เอกสารประกอบ MCP](https://modelcontextprotocol.io/) และ [ชุมชน MCP](https://modelcontextprotocol.io/community/communication).

### รองรับหลายภาษา

#### คำแปลที่ดูแลโดย [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ภาษาอาหรับ](../ar/README.md) | [ภาษาเบงกาลี](../bn/README.md) | [ภาษาบัลแกเรีย](../bg/README.md) | [ภาษาพม่า (เมียนมา)](../my/README.md) | [ภาษาจีน (ตัวย่อ)](../zh-CN/README.md) | [ภาษาจีน (ตัวเต็ม ฮ่องกง)](../zh-HK/README.md) | [ภาษาจีน (ตัวเต็ม มาเก๊า)](../zh-MO/README.md) | [ภาษาจีน (ตัวเต็ม ไต้หวัน)](../zh-TW/README.md) | [ภาษาโครเอเชีย](../hr/README.md) | [ภาษาเช็ก](../cs/README.md) | [ภาษาเดนมาร์ก](../da/README.md) | [ภาษาดัตช์](../nl/README.md) | [ภาษาเอสโตเนีย](../et/README.md) | [ภาษาฟินแลนด์](../fi/README.md) | [ภาษาฝรั่งเศส](../fr/README.md) | [ภาษาเยอรมัน](../de/README.md) | [ภาษากรีก](../el/README.md) | [ภาษาฮีบรู](../he/README.md) | [ภาษาฮินดี](../hi/README.md) | [ภาษาฮังการี](../hu/README.md) | [ภาษาอินโดนีเซีย](../id/README.md) | [ภาษาอิตาลี](../it/README.md) | [ภาษาญี่ปุ่น](../ja/README.md) | [ภาษากันนาดา](../kn/README.md) | [ภาษาเขมร](../km/README.md) | [ภาษาเกาหลี](../ko/README.md) | [ภาษาลิทัวเนีย](../lt/README.md) | [ภาษามลายู](../ms/README.md) | [ภาษามาลายาลัม](../ml/README.md) | [ภาษามราฐี](../mr/README.md) | [ภาษาเนปาล](../ne/README.md) | [ภาษาไนจีเรียนพิดจิน](../pcm/README.md) | [ภาษานอร์เวย์](../no/README.md) | [ภาษาเปอร์เซีย (ฟาร์ซี)](../fa/README.md) | [ภาษาโปแลนด์](../pl/README.md) | [ภาษาโปรตุเกส (บราซิล)](../pt-BR/README.md) | [ภาษาโปรตุเกส (โปรตุเกส)](../pt-PT/README.md) | [ภาษาปัญจาบี (อักษรคุรมุขี)](../pa/README.md) | [ภาษาโรมาเนีย](../ro/README.md) | [ภาษารัสเซีย](../ru/README.md) | [ภาษาเซอร์เบีย (อักษรซีริลลิก)](../sr/README.md) | [ภาษาสโลวัก](../sk/README.md) | [ภาษาสโลวีเนีย](../sl/README.md) | [ภาษาสเปน](../es/README.md) | [ภาษาสวาฮีลี](../sw/README.md) | [ภาษาสวีเดน](../sv/README.md) | [ภาษาตากาล็อก (ภาษาฟิลิปิโน)](../tl/README.md) | [ภาษาทมิฬ](../ta/README.md) | [ภาษาเตลูกู](../te/README.md) | [ภาษาไทย](./README.md) | [ภาษาตุรกี](../tr/README.md) | [ภาษายูเครน](../uk/README.md) | [ภาษาอูรดู](../ur/README.md) | [ภาษาเวียดนาม](../vi/README.md)

> **ต้องการโคลนลงในเครื่อง?**
>
> ที่เก็บนี้มีคำแปลมากกว่า 50 ภาษา ซึ่งทำให้ขนาดดาวน์โหลดเพิ่มขึ้นอย่างมาก หากต้องการโคลนโดยไม่รวมคำแปล ให้ใช้ sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> วิธีนี้จะดาวน์โหลดทุกสิ่งที่จำเป็นสำหรับการเรียนหลักสูตรให้จบ โดยใช้เวลาดาวน์โหลดสั้นลงมาก
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 ร่วมสนับสนุนชุมชนการเรียนรู้

หลักสูตรนี้จะสมบูรณ์ยิ่งขึ้นได้ด้วยการมีส่วนร่วมจากผู้เรียนอย่างคุณ! ไม่ว่าคุณจะแก้คำผิด เสนอคำอธิบายที่ชัดเจนขึ้น หรือเพิ่มตัวอย่างใหม่ การมีส่วนร่วมของคุณจะช่วยให้ผู้เริ่มต้นคนอื่น ๆ ประสบความสำเร็จ

ขอขอบคุณ Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) ที่มีส่วนร่วมในการส่งตัวอย่างโค้ด

เราออกแบบขั้นตอนการมีส่วนร่วมให้เป็นมิตรและช่วยสนับสนุนผู้ร่วมงาน การมีส่วนร่วมส่วนใหญ่จำเป็นต้องมีข้อตกลงอนุญาตให้ใช้สิทธิ์ของผู้มีส่วนร่วม (CLA)แต่เครื่องมืออัตโนมัติจะช่วยแนะนำขั้นตอนต่าง ๆ ให้คุณดำเนินการได้อย่างราบรื่น

## 📜 การเรียนรู้แบบโอเพนซอร์ส

หลักสูตรทั้งหมดนี้เผยแพร่ภายใต้สัญญาอนุญาต MIT [LICENSE](../../LICENSE)ซึ่งหมายความว่าคุณสามารถนำไปใช้ แก้ไข และแบ่งปันได้อย่างอิสระ สิ่งนี้สนับสนุนพันธกิจของเราในการทำให้ความรู้เกี่ยวกับ MCP เข้าถึงนักพัฒนาได้ทุกที่
## 🤝 แนวทางการมีส่วนร่วม

โครงการนี้ยินดีรับการมีส่วนร่วมและข้อเสนอแนะ การมีส่วนร่วมส่วนใหญ่กำหนดให้คุณต้องยอมรับ
ข้อตกลงอนุญาตให้ใช้สิทธิ์ของผู้มีส่วนร่วม (CLA) โดยยืนยันว่าคุณมีสิทธิ์และได้มอบ
สิทธิ์ในการใช้ผลงานที่คุณมีส่วนร่วมแก่เราแล้ว ดูรายละเอียดได้ที่ <https://cla.opensource.microsoft.com>.

เมื่อคุณส่ง pull request บอต CLA จะตรวจสอบโดยอัตโนมัติว่าคุณจำเป็นต้องส่ง
CLA หรือไม่ และจะเพิ่มข้อมูลที่เหมาะสมลงใน PR (เช่น การตรวจสอบสถานะหรือความคิดเห็น)เพียงทำตามคำแนะนำ
ที่บอตให้ไว้ คุณต้องดำเนินการนี้เพียงครั้งเดียวสำหรับที่เก็บทั้งหมดที่ใช้ CLA ของเรา

โครงการนี้ได้นำ [หลักจรรยาบรรณสำหรับโอเพนซอร์สของ Microsoft](https://opensource.microsoft.com/codeofconduct/).
มาใช้ หากต้องการข้อมูลเพิ่มเติม โปรดดู [คำถามที่พบบ่อยเกี่ยวกับหลักจรรยาบรรณ](https://opensource.microsoft.com/codeofconduct/faq/) หรือ
ติดต่อ [opencode@microsoft.com](mailto:opencode@microsoft.com) หากมีคำถามหรือข้อคิดเห็นเพิ่มเติม

---

*พร้อมเริ่มต้นเส้นทาง MCP ของคุณหรือยัง เริ่มจาก [โมดูล 00 - แนะนำ MCP](./00-Introduction/README.md) แล้วก้าวแรกสู่โลกแห่งการพัฒนาด้วย Model Context Protocol!*



## 🎒 หลักสูตรอื่น ๆ
ทีมของเราจัดทำหลักสูตรอื่น ๆ ด้วย! ลองดู:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain สำหรับผู้เริ่มต้น](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / เอเจนต์
[![AZD สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP สำหรับผู้เริ่มต้น](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Agents สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ชุดหลักสูตร Generative AI
[![Generative AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generative AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generative AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generative AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### การเรียนรู้พื้นฐาน
[![แมชชีนเลิร์นนิงสำหรับผู้เริ่มต้น](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![วิทยาการข้อมูลสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI สำหรับผู้เริ่มต้น](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ความปลอดภัยทางไซเบอร์สำหรับผู้เริ่มต้น](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![การพัฒนาเว็บสำหรับผู้เริ่มต้น](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT สำหรับผู้เริ่มต้น](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![การพัฒนา XR สำหรับผู้เริ่มต้น](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ชุดหลักสูตร Copilot
[![Copilot สำหรับการเขียนโปรแกรมแบบคู่กับ AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot สำหรับ C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![การผจญภัยกับ Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
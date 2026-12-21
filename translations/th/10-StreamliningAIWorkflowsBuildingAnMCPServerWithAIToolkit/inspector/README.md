# ตรวจสอบเซิร์ฟเวอร์ของเวิร์กช็อป

บทเรียนนี้อิงตาม [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector เป็นไคลเอ็นต์เสริมสำหรับแสดงรายการและเรียกใช้
ความสามารถของเซิร์ฟเวอร์ ใช้งานร่วมกับ [Labs 2–4](../README.md#learning-path) หลังจาก
ติดตั้งสภาพแวดล้อม Python ของโมดูลแล้ว คุณต้องมี Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git และสิทธิ์เข้าถึงที่เก็บซอร์สโค้ดและ npm
แยก Inspector ออกจากไลบรารีรันไทม์ที่จำเป็นของเซิร์ฟเวอร์ Python
ขั้นตอนนี้ใช้ซอร์สอย่างเป็นทางการ ณ revision ที่ไม่เปลี่ยนแปลง
`20660ba5501e9a2637f46301782fdb4c595cad7e`ซึ่งติดแท็กเป็น `2.18.0`.

การสร้างจากซอร์สนี้ช่วยหลีกเลี่ยงการพึ่งพาความพร้อมใช้งานของแพ็กเกจ Inspector ที่ตรงกันในรีจิสทรี หากการตรวจสอบหรือการติดตั้งส่วนขึ้นต่อกันล้มเหลว ให้แก้ไขปัญหานั้น
ก่อนดำเนินการต่อ แทนที่จะใช้ Inspector รุ่นเก่ากว่า
ปัญหานั้นก่อนดำเนินการต่อ แทนที่จะใช้ Inspector รุ่นเก่ากว่า

## สร้าง CLI อย่างเป็นทางการ

เรียกใช้จากไดเรกทอรี Module 10 ใน PowerShell หาก checkout บน Windows ของคุณ
ใกล้ถึงขีดจำกัดความยาวพาธสูงสุด ให้ใช้พาธ checkout ที่สั้นกว่าแทน:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

คาดว่าจะได้ผลลัพธ์เป็น `2.18.0`การตรึง revision ของซอร์สยังคงเดิม การแทนที่ dependency ในเครื่องอย่างชัดเจน
ยังคงตรึงซอร์ส cross-spawn อย่างเป็นทางการที่ไม่เปลี่ยนแปลงของเวิร์กช็อปไว้ที่
7.1.1 และตรึง shell-quote พร้อมทั้งอัปเดต minimatch การอัปเดต lock ที่จำกัดขอบเขตนี้
จะบันทึกความถูกต้องของอาร์ติแฟกต์ก่อน `npm ci`; ให้เก็บ
ไฟล์ lock ในเครื่องที่ได้ไว้ การติดตั้งจะปิดสคริปต์ lifecycle ส่วนการ build เป็นขั้นตอนที่
ต้องตรวจสอบอย่างชัดเจน อย่าเรียกใช้ `npm audit fix` หรือผ่อนปรนการตรวจสอบความถูกต้อง
เพื่อให้การตั้งค่าผ่าน หากการตรวจสอบ audit ล้มเหลวหรือใช้งานไม่ได้ ต้องตรวจทาน ไม่ใช่อ้างว่าผ่านโดยไม่มีปัญหา
ใช้รีจิสทรี npm ที่ได้รับอนุมัติ หากไม่สามารถเข้าถึงรีจิสทรีอย่างเป็นทางการได้
เข้าถึงได้

## ทดสอบแล็บทั้งสามผ่าน stdio

กำหนดค่า `$python` เป็น [สภาพแวดล้อมตรวจสอบความถูกต้องของโมดูล](../README.md#install-and-test-the-complete-module).
ให้เรียกใช้จาก Module 10 ไม่ใช่จากไดเรกทอรีเอกสารนี้ `inspector` เอกสาร:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

ยุคสมัยใหม่ใช้ `server/discover`ไม่ใช่ `initialize`คาดว่าผลลัพธ์ในเบราว์เซอร์
จะมี `MCP browser lesson`และผลลัพธ์สภาพอากาศจะระบุว่าเป็น
สภาพอากาศสังเคราะห์สำหรับซีแอตเทิล Inspector ปรับรูปแบบผลลัพธ์จาก CLI ให้เป็นมาตรฐาน และอาจละส่วน envelope ในข้อมูลที่ส่งผ่านสายออก ส่วน
`resultType: "complete"`; การทดสอบด้วย SDK จริงจะตรวจสอบฟิลด์ดิบดังกล่าว ตัวอย่าง
Git/editor
ตั้งใจแสดงรายการเครื่องมือโดยไม่อนุญาตให้ดำเนินการที่มีผลข้างเคียง การทดสอบ
[แบบแยกอิสระ](../lab4/code/github_mcp_server/README.md#debug-and-test)
จะทดลองโคลน fixture ชั่วคราวจริง และบันทึกการเปิดตัว editor

## ทดสอบ Streamable HTTP

เริ่มเซิร์ฟเวอร์ทีละตัวโดยใช้คำสั่งที่ระบุไว้ในเอกสาร `http` เทอร์มินัลอีกหน้าต่างหนึ่ง
กลับไปที่ Module 10 แล้วกำหนดค่า `$inspector` และ `$modern` อีกครั้ง จากนั้น
เรียกใช้:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

ทำซ้ำกับเซิร์ฟเวอร์ browser, weather และ Git/editor หยุด listener แต่ละตัว
ก่อนนำพอร์ตกลับมาใช้ซ้ำ ตรวจสอบส่วนหัวการกำหนดเส้นทางและ metadata ใน
[การทดสอบ HTTP ด้วย SDK จริง](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); การตอบกลับ HTTP 200 เพียงอย่างเดียว
ไม่ได้ยืนยันว่าเป็นไปตามข้อกำหนดของโปรโตคอล

## UI เว็บและการดีบักด้วยภาพ (ไม่บังคับ)

การ build แบบ CLI เท่านั้นข้างต้นไม่มี UI เว็บหรือ launcher หากต้องการ build สิ่งเหล่านี้
จากซอร์สเดียวกันที่ตรวจสอบแล้ว ให้ติดตั้งโปรเจกต์ย่อยและเรียกใช้สคริปต์ build
ของต้นทาง:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

เปิด URL ในเครื่องแบบเต็มที่ Inspector แสดง รวมถึง token หากมี เก็บ
token และ proxy เป็นข้อมูลส่วนตัว เชื่อมต่อกับ endpoint แบบ loopback
แสดงรายการความสามารถ และเรียกใช้เครื่องมือ fixture อย่าปิด
การยืนยันตัวตนของ Inspector หรือเปิดเผย proxy ต่อสาธารณะ

การแทนที่สำหรับเว็บแยกจากการแทนที่ที่ root เพราะ npm ถือว่า
ไดเรกทอรีนั้นเป็นโปรเจกต์แยกต่างหาก หาก UI เสริมใช้งานไม่ได้
ให้ใช้คำสั่ง CLI ด้านบน เมื่อเสร็จแล้วให้หยุด launcher และเซิร์ฟเวอร์

## การแก้ไขปัญหา

- หาก revision ของซอร์สแตกต่างกัน ให้หยุดและตรวจสอบแท็กกับแหล่งที่มาของเครือข่าย
- หากการติดตั้งหรือ audit ล้มเหลว ให้ตรวจทาน dependency หรือข้อผิดพลาด
  ของรีจิสทรีที่รายงาน อย่าข้ามการตรวจสอบ
- หากไคลเอ็นต์เชื่อมต่อผ่าน HTTP ไม่ได้ ให้ตรวจสอบว่าเซิร์ฟเวอร์กำลังทำงานที่
  URL ที่แสดง และไม่มีโปรเซสอื่นใช้พอร์ตนั้นอยู่

กลับไปที่ [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md)หรือ
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
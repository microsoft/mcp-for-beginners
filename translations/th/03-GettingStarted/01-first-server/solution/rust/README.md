# เซิร์ฟเวอร์แรกด้วย Rust

บทเรียนนี้อิงตาม [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ตัวอย่างนี้ใช้ Rust SDK อย่างเป็นทางการ `rmcp` 3.12.1.

เรียกใช้เซิร์ฟเวอร์ Rust ในเครื่องที่เปิดให้ใช้เครื่องมือบวกเลข

## สิ่งที่คุณจะได้เรียนรู้

เริ่มเซิร์ฟเวอร์ผ่าน stdio และตรวจสอบเครื่องมือของเซิร์ฟเวอร์

## ข้อกำหนดเบื้องต้น

ใช้ Rust 1.100.1 (edition 2024); ดู [rustup](https://rustup.rs/). คำสั่ง Inspector
ยังต้องใช้ [Node.js](https://nodejs.org/).
เรียกใช้คำสั่งด้านล่างจากไดเรกทอรีนี้
ดูบทเรียน [เซิร์ฟเวอร์แรก](../../README.md).

## -1- ติดตั้ง dependencies และ build โปรเจกต์

```bash
cargo build --locked
```

## -2- เรียกใช้ตัวอย่าง

```bash
cargo run --locked
```

เซิร์ฟเวอร์ใช้การส่งผ่านแบบ stdio และรอรับไคลเอ็นต์จาก stdin ส่วน Cargo อาจ
พิมพ์ข้อมูลการ build กด `Ctrl+C` เพื่อหยุดการทำงาน

## -3- ทดสอบตัวอย่าง

เรียกใช้การทดสอบเลขคณิต ไคลเอ็นต์ SDK อย่างเป็นทางการ และโปรโตคอลดิบ:

```bash
cargo test --locked
```

ไคลเอ็นต์ใช้ `server/discover`จากนั้นส่งเวอร์ชันและความสามารถในแต่ละ
คำขอ `_meta`โดยไม่ต้องมีการจับมือเริ่มต้นระบบ การทดสอบยังตรวจสอบ
`resultType`คำใบ้แคชของรายการ และการปฏิเสธเวอร์ชันโปรโตคอลที่ไม่รองรับ

### เตรียม MCP Inspector 2.18.0

คำสั่งด้านล่างใช้ CLI ที่ build จาก
[ซอร์สโค้ดอย่างเป็นทางการของ Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
หากไม่มีแพ็กเกจ npm เวอร์ชันที่ตรงกันใน registry ของคุณ ให้ build จากซอร์สโค้ด
เรียกใช้คำสั่งต่อไปนี้ในไดเรกทอรี tools แยกต่างหาก:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

ใน PowerShell ให้ใช้ [คู่มือการ build จากซอร์สโค้ด](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
จากนั้นตั้งค่า `$env:INSPECTOR_CLI = $inspector`. ใช้ `$env:INSPECTOR_CLI` แทน
ด้านล่าง และแทนที่เครื่องหมายต่อท้ายแต่ละตัว `"$INSPECTOR_CLI"` ด้วยเครื่องหมายแบ็กทิก `\` กลับไปยังไดเรกทอรีตัวอย่าง Rust ก่อนเรียกใช้คำสั่ง Inspector
Inspector จะกรองสภาพแวดล้อมของเซิร์ฟเวอร์ หากติดตั้ง Rust ไว้เฉพาะเซสชัน ให้ส่งต่อ
การติดตั้ง Rust
ให้ส่งต่อ `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`และ
`CARGO_TARGET_DIR` อย่างชัดเจนด้วยการระบุ `-e KEY=VALUE` ซ้ำก่อน `--`.

Inspector จะเริ่มสำเนาเซิร์ฟเวอร์ของตัวเอง คุณจึงไม่จำเป็นต้องปล่อยให้เซิร์ฟเวอร์จากขั้นตอนที่ 2
ทำงานค้างไว้

เรียกใช้คำสั่งนี้เพื่อแสดงรายการเครื่องมือ:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

คุณควรเห็นเครื่องมือ `add` พร้อมกับ `a` และพารามิเตอร์ตัวเลข `b` เรียกใช้คำสั่งนี้เพื่อเรียกใช้เครื่องมือ:

เนื้อหาของเครื่องมือที่ส่งกลับมาควรมี

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

และระบุว่าไม่มีข้อผิดพลาดของเครื่องมือ `3` Inspector แสดงเนื้อหาของเครื่องมือ ไม่ใช่ซองข้อมูล wire ทั้งหมด ส่วนการทดสอบ

โปรโตคอลดิบจะตรวจสอบ
แยกต่างหาก ส่วน `resultType: "complete"`ตัวเลือกนี้ใช้เลือกโปรโตคอลที่อิงการค้นพบ
`--protocol-era modern` สิ่งที่คุณได้เรียนรู้

## เปิดให้ใช้เครื่องมือเครื่องคิดเลขที่มีชนิดข้อมูลกำหนดไว้ผ่าน stdio และค้นพบเครื่องมือนั้นด้วยคำขอ MCP แบบครบจบในตัว

การแก้ไขปัญหา
หาก Inspector ไม่สามารถเริ่มเซิร์ฟเวอร์ได้ ให้ตรวจสอบว่าติดตั้ง Rust และ Cargo แล้ว

## และตรวจสอบว่า

ทำงานสำเร็จในไดเรกทอรีนี้
ทดสอบความเข้าใจ `cargo build --locked` Inspector จำเป็นต้องให้เซิร์ฟเวอร์จากขั้นตอนที่ 2 ทำงานค้างไว้หรือไม่? ไม่ คำสั่ง

## Inspector ที่แสดงจะเริ่มเซิร์ฟเวอร์ของตัวเอง

สรุป
Inspector เริ่มเซิร์ฟเวอร์และเรียกใช้เครื่องมือบวกเลขผ่าน stdio

## ขั้นต่อไป

ต่อไปที่

## ไคลเอ็นต์ตัวแรกของคุณ

คุณควรเห็นเครื่องมือ [ไคลเอ็นต์ตัวแรกของคุณ](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
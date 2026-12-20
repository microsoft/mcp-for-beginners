# ตัวอย่างเครื่องคิดเลขด้วย Rust

บทเรียนนี้มุ่งเน้นที่ [ข้อกำหนด MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ตัวอย่างเสริมนี้ประกอบกับ [เซิร์ฟเวอร์แรกของคุณ](../../01-first-server/README.md)
และใช้ Rust SDK อย่างเป็นทางการ `rmcp` 3.12.1.

ใช้ Rust 1.100.1 (รุ่น 2024).

## สิ่งที่คุณจะได้เรียนรู้

เรียกใช้เครื่องคิดเลขในเครื่องและดูว่าเครื่องรายงานการหารที่ไม่ถูกต้องอย่างไร

## ข้อกำหนดเบื้องต้น

ทบทวนบทเรียนเซิร์ฟเวอร์แรกด้านบนและใช้ Rust 1.100.1 ส่วน Inspector ก็
ต้องใช้ Node.js ด้วย

นี่คือส่วนเครื่องคิดเลขของ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## ติดตั้ง

จาก `03-GettingStarted/samples/rust`, ให้เรียกใช้:

```bash
cargo build --locked
```

## เรียกใช้

```bash
cargo run --locked
```

เซิร์ฟเวอร์จะรอรับไคลเอ็นต์ผ่าน stdin และสงวน stdout ไว้สำหรับข้อความของโปรโตคอล
Stdio คือการเชื่อมต่อผ่านอินพุตมาตรฐานและเอาต์พุตมาตรฐานที่ไคลเอ็นต์ใช้
ไคลเอ็นต์จะระบุเวอร์ชันโปรโตคอลและความสามารถของไคลเอ็นต์ไว้ในแต่ละคำขอ
ดังนั้นจึงไม่จำเป็นต้องจับมือเพื่อเริ่มต้นใช้งาน ไคลเอ็นต์อาจเรียก `server/discover`
ก่อนเพื่อเรียนรู้ว่าเซิร์ฟเวอร์รองรับอะไรบ้าง หรือส่งคำขอทั่วไป เช่น
`tools/list` ก่อนก็ได้ ทั้งสองวิธีใช้ได้

## ทดสอบ

```bash
cargo test --locked
```

การทดสอบครอบคลุมการคำนวณ การหารด้วยศูนย์ และไคลเอ็นต์ที่ใช้ SDK อย่างเป็นทางการ ซึ่ง
ค้นพบเซิร์ฟเวอร์ แสดงรายการเครื่องมือตามลำดับที่กำหนดแน่นอน และเรียกใช้เครื่องมือทุกตัว
การหารด้วยศูนย์เป็นข้อผิดพลาดของเครื่องมือ (`isError: true`)ไม่ใช่ผลลัพธ์ข้อความที่สำเร็จ

เตรียม CLI ของ Inspector 2.18.0 ที่สร้างจากซอร์ส โดยทำตาม
[คำแนะนำสำหรับเซิร์ฟเวอร์แรก](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
หากต้องการตรวจสอบการเรียกใช้เครื่องมือ ให้เรียกใช้ในโหมดโปรโตคอลสมัยใหม่:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

ใน PowerShell ให้ใช้ `$env:INSPECTOR_CLI` แทน `"$INSPECTOR_CLI"` และ
แทนที่ส่วนท้าย `\` ด้วยเครื่องหมาย backtick
ผลลัพธ์ของการบวกควรมี `5`.

## สิ่งที่คุณได้เรียนรู้

เปิดเผยเครื่องมือที่มีชนิดข้อมูลหลายแบบผ่าน stdio และรายงานข้อผิดพลาดในการคำนวณอย่างชัดเจน

## ตรวจสอบความเข้าใจของคุณ

จะเกิดอะไรขึ้นเมื่อค่าตัวหารเป็นศูนย์ เครื่องมือจะแสดงผลลัพธ์เป็นข้อผิดพลาด

## การแก้ไขปัญหา

หากสร้างเซิร์ฟเวอร์ไม่สำเร็จ ให้ตรวจสอบว่าติดตั้ง Rust และ Cargo แล้ว และ
คุณเรียกใช้คำสั่ง build ในไดเรกทอรีนี้

## สรุป

เซิร์ฟเวอร์ในเครื่องเปิดให้ใช้เครื่องมือคำนวณและปฏิเสธการหารด้วยศูนย์

## ขั้นตอนถัดไป

ทำต่อด้วย [ไคลเอ็นต์แรกของคุณ](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
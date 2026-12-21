# Rust கணிப்பான் மாதிரி

இந்தப் பாடம் இலக்காகக் கொண்டது [MCP விவரக்குறிப்பு 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

இந்த விருப்ப மாதிரி துணையாக வருகிறது [உங்கள் முதல் சேவையகப் பாடத்திற்கு](../../01-first-server/README.md)
மேலும் அதிகாரப்பூர்வ Rust SDK-ஐப் பயன்படுத்துகிறது `rmcp` 3.12.1.

Rust 1.100.1-ஐப் பயன்படுத்தவும் (edition 2024).

## நீங்கள் கற்றுக்கொள்வது

உள்ளக கணிப்பானை இயக்கி, தவறான வகுத்தலை அது எவ்வாறு தெரிவிக்கிறது என்பதை அறியவும்.

## முன்தேவைகள்

மேலே உள்ள முதல் சேவையகப் பாடத்தைப் படித்து, Rust 1.100.1-ஐப் பயன்படுத்தவும். Inspector-க்கும்
Node.js தேவைப்படுகிறது.

இதோ, இதன் கணிப்பான் பகுதி [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## நிறுவல்

இலிருந்து `03-GettingStarted/samples/rust`, இயக்கவும்:

```bash
cargo build --locked
```

## இயக்கு

```bash
cargo run --locked
```

சேவையகம் stdin-இல் வாடிக்கையாளருக்காகக் காத்திருந்து, நெறிமுறைச் செய்திகளுக்காக stdout-ஐ ஒதுக்கி வைத்திருக்கும்.
Stdio என்பது வாடிக்கையாளர் பயன்படுத்தும் நிலையான உள்ளீடு மற்றும் நிலையான வெளியீட்டுத் தொடர்பாகும்.
ஒவ்வொரு கோரிக்கையிலும் வாடிக்கையாளர்கள் நெறிமுறைப் பதிப்பையும் வாடிக்கையாளர் திறன்களையும் சேர்க்கிறார்கள்,
எனவே துவக்கக் கைகுலுக்கல் தேவையில்லை. ஒரு வாடிக்கையாளர் முதலில் அழைக்கலாம் `server/discover`
சேவையகம் எவற்றை ஆதரிக்கிறது என்பதை அறிய, அல்லது இது போன்ற வழக்கமான கோரிக்கையை அனுப்பலாம்
`tools/list` முதலில்; இரண்டும் செல்லுபடியாகும்.

## சோதனை

```bash
cargo test --locked
```

சோதனைகள் கணிதச் செயல்பாடுகள், பூஜ்ஜியத்தால் வகுத்தல், மேலும் சேவையகத்தைக்
கண்டறிந்து, கருவிகளை நிர்ணயிக்கப்பட்ட வரிசையில் பட்டியலிட்டு, ஒவ்வொரு கருவியையும் அழைக்கும் அதிகாரப்பூர்வ SDK வாடிக்கையாளர் ஆகியவற்றைச் சோதிக்கின்றன.
பூஜ்ஜியத்தால் வகுப்பது கருவிப் பிழையாகும் (`isError: true`), வெற்றிகரமான உரை முடிவல்ல.

மூலக் குறியீட்டிலிருந்து உருவாக்கிய Inspector 2.18.0 CLI-ஐ,
[முதல் சேவையக வழிமுறைகளைப் பயன்படுத்தித் தயார் செய்யவும்](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
கருவி அழைப்பை ஆய்வு செய்ய, நவீன நெறிமுறைப் பயன்முறையில் இயக்கவும்:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell-இல், இதற்குப் பதிலாக `$env:INSPECTOR_CLI` பயன்படுத்தவும் `"$INSPECTOR_CLI"` மேலும்
இறுதியில் உள்ளதை மாற்றவும் `\` ஒரு backtick-ஆல்.
கூட்டல் முடிவில் இவை இருக்க வேண்டும் `5`.

## நீங்கள் கற்றுக்கொண்டவை

stdio வழியாகப் பல வகைப்பட்ட கருவிகளை வழங்கி, கணக்கீட்டுப் பிழைகளை வெளிப்படையாகத் தெரிவிக்கவும்.

## உங்கள் புரிதலைச் சரிபார்க்கவும்

வகுத்தல் எண் பூஜ்ஜியமாக இருந்தால் என்ன நடக்கும்? கருவி பிழை முடிவை வழங்கும்.

## சிக்கல் தீர்த்தல்

சேவையகம் உருவாக்கப்படவில்லை என்றால், Rust மற்றும் Cargo நிறுவப்பட்டுள்ளனவா என்றும்,
இந்த அடைவில் உருவாக்கக் கட்டளையை இயக்கினீர்களா என்றும் சரிபார்க்கவும்.

## சுருக்கம்

உள்ளகச் சேவையகம் கணிதக் கருவிகளை வழங்கி, பூஜ்ஜியத்தால் வகுப்பதை நிராகரிக்கிறது.

## அடுத்து என்ன

தொடரவும் [உங்கள் முதல் வாடிக்கையாளருடன்](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
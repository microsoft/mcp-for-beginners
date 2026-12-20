# Rust కాలిక్యులేటర్ నమూనా

ఈ పాఠం లక్ష్యంగా పెట్టుకున్నది [MCP స్పెసిఫికేషన్ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ఈ ఐచ్ఛిక నమూనా తోడుగా ఉంటుంది [మీ మొదటి సర్వర్](../../01-first-server/README.md)
మరియు అధికారిక Rust SDKను ఉపయోగిస్తుంది `rmcp` 3.12.1.

Rust 1.100.1 ఉపయోగించండి (edition 2024).

## మీరు ఏమి నేర్చుకుంటారు

స్థానిక కాలిక్యులేటర్‌ను అమలు చేసి, చెల్లని భాగహారాన్ని అది ఎలా నివేదిస్తుందో గుర్తించండి.

## ముందస్తు అవసరాలు

పైన ఉన్న మొదటి సర్వర్ పాఠాన్ని సమీక్షించి, Rust 1.100.1 ఉపయోగించండి. Inspectorకు కూడా
Node.js అవసరం.

కాలిక్యులేటర్‌లోని ఈ భాగం [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ఇన్‌స్టాల్ చేయండి

నుండి `03-GettingStarted/samples/rust`, అమలు చేయండి:

```bash
cargo build --locked
```

## అమలు చేయండి

```bash
cargo run --locked
```

సర్వర్ stdinలో క్లయింట్ కోసం వేచి ఉండి, ప్రోటోకాల్ సందేశాల కోసం stdoutను ఉపయోగిస్తుంది.
Stdio అనేది క్లయింట్ ఉపయోగించే ప్రామాణిక ఇన్‌పుట్, ప్రామాణిక అవుట్‌పుట్ కనెక్షన్.
ప్రతి అభ్యర్థనలో క్లయింట్లు ప్రోటోకాల్ వెర్షన్‌ను, క్లయింట్ సామర్థ్యాలను చేర్చుతాయి,
కాబట్టి ప్రారంభ హ్యాండ్‌షేక్ అవసరం లేదు. క్లయింట్ కాల్ చేయవచ్చు `server/discover`
సర్వర్ ఏవేవి మద్దతు ఇస్తుందో ముందుగా తెలుసుకోవడానికి, లేదా ఇలాంటి సాధారణ అభ్యర్థనను పంపవచ్చు
`tools/list` ముందుగా; రెండూ సరైనవే.

## పరీక్షించండి

```bash
cargo test --locked
```

పరీక్షల్లో అంకగణితం, సున్నాతో భాగహారం, అలాగే ఈ విషయాలను చేసే అధికారిక SDK క్లయింట్ ఉంటాయి:
సర్వర్‌ను కనుగొని, సాధనాలను నిర్ణీత క్రమంలో జాబితా చేసి, ప్రతి సాధనాన్ని పిలుస్తుంది.
సున్నాతో భాగహారం సాధన లోపం (`isError: true`), విజయవంతమైన టెక్స్ట్ ఫలితం కాదు.

సోర్స్ నుంచి నిర్మించిన Inspector 2.18.0 CLIని దీనిని ఉపయోగించి సిద్ధం చేయండి:
[మొదటి సర్వర్ సూచనలు](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
సాధనం కాల్‌ను పరిశీలించడానికి, ఆధునిక ప్రోటోకాల్ మోడ్‌లో అమలు చేయండి:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShellలో, దీనిని ఉపయోగించండి `$env:INSPECTOR_CLI` బదులుగా `"$INSPECTOR_CLI"` ను
చివర ఉన్న `\` తో భర్తీ చేయండి.
కూడిక ఫలితంలో ఇవి ఉండాలి `5`.

## మీరు నేర్చుకున్నది

stdio ద్వారా అనేక రకాల నిర్దిష్ట సాధనాలను అందించి, గణన లోపాలను స్పష్టంగా నివేదించండి.

## మీ అవగాహనను పరీక్షించుకోండి

హారం సున్నా అయితే ఏమవుతుంది? సాధనం లోప ఫలితాన్ని ఇస్తుంది.

## సమస్య పరిష్కారం

సర్వర్ నిర్మాణం కాకపోతే, Rust మరియు Cargo ఇన్‌స్టాల్ అయ్యాయో, అలాగే
మీరు ఈ డైరెక్టరీలో నిర్మాణ ఆదేశాన్ని అమలు చేశారో తనిఖీ చేయండి.

## సారాంశం

స్థానిక సర్వర్ అంకగణిత సాధనాలను అందించి, సున్నాతో భాగహారాన్ని తిరస్కరిస్తుంది.

## తర్వాత ఏమిటి

కొనసాగించండి [మీ మొదటి క్లయింట్‌తో](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
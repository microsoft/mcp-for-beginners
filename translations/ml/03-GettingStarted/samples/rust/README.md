# Rust കാൽക്കുലേറ്റർ മാതൃക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP സ്പെസിഫിക്കേഷൻ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ ഐച്ഛിക മാതൃക അനുബന്ധമായിരിക്കുന്നത് [നിങ്ങളുടെ ആദ്യ സെർവറിനൊപ്പമാണ്](../../01-first-server/README.md)
കൂടാതെ ഔദ്യോഗിക Rust SDK ഉപയോഗിക്കുന്നു `rmcp` 3.12.1.

Rust 1.100.1 ഉപയോഗിക്കുക (എഡിഷൻ 2024).

## നിങ്ങൾ എന്താണ് പഠിക്കുക

ഒരു പ്രാദേശിക കാൽക്കുലേറ്റർ പ്രവർത്തിപ്പിക്കുകയും അസാധുവായ ഹരിക്കലിനെ അത് എങ്ങനെ റിപ്പോർട്ട് ചെയ്യുന്നു എന്ന് തിരിച്ചറിയുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

മുകളിലെ ആദ്യ-സെർവർ പാഠം അവലോകനം ചെയ്യുക, കൂടാതെ Inspector-നും
Node.js ആവശ്യമാണ്.

കാൽക്കുലേറ്ററിന്റെ ഭാഗം ഇതാ [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## ഇൻസ്റ്റാൾ ചെയ്യുക

ഇതിൽ നിന്ന് `03-GettingStarted/samples/rust`ഇത് പ്രവർത്തിപ്പിക്കുക:

```bash
cargo build --locked
```

## പ്രവർത്തിപ്പിക്കുക

```bash
cargo run --locked
```

സെർവർ stdin-ൽ ഒരു ക്ലയന്റിനെ കാത്തിരിക്കുകയും പ്രോട്ടോക്കോൾ സന്ദേശങ്ങൾക്കായി stdout മാറ്റിവെക്കുകയും ചെയ്യുന്നു.
Stdio എന്നത് ക്ലയന്റ് ഉപയോഗിക്കുന്ന സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്, സ്റ്റാൻഡേർഡ് ഔട്ട്പുട്ട് കണക്ഷനാണ്.
ക്ലയന്റുകൾ ഓരോ അഭ്യർത്ഥനയിലും പ്രോട്ടോക്കോൾ പതിപ്പും ക്ലയന്റ് ശേഷികളും ഉൾപ്പെടുത്തുന്നു,
അതിനാൽ ആരംഭിക്കൽ ഹാൻഡ്‌ഷേക്ക് ആവശ്യമില്ല. ഒരു ക്ലയന്റിന് ആദ്യം `server/discover`
സെർവർ എന്തൊക്കെയാണ് പിന്തുണയ്ക്കുന്നതെന്ന് അറിയാൻ വിളിക്കാം, അല്ലെങ്കിൽ ഇതുപോലൊരു സാധാരണ അഭ്യർത്ഥന അയയ്ക്കാം
`tools/list` ആദ്യം; രണ്ടും സാധുവാണ്.

## പരിശോധിക്കുക

```bash
cargo test --locked
```

പരിശോധനകൾ ഗണിതക്രിയകൾ, പൂജ്യത്താൽ ഹരിക്കൽ, കൂടാതെ
സെർവറിനെ കണ്ടെത്തി, ടൂളുകൾ നിർണിതമായ ക്രമത്തിൽ പട്ടികപ്പെടുത്തുകയും എല്ലാ ടൂളുകളും വിളിക്കുകയും ചെയ്യുന്ന ഔദ്യോഗിക SDK ക്ലയന്റും ഉൾക്കൊള്ളുന്നു.
പൂജ്യത്താൽ ഹരിക്കൽ ഒരു ടൂൾ പിശകാണ് (`isError: true`)വിജയകരമായ ടെക്സ്റ്റ് ഫലമല്ല.

സോഴ്‌സിൽ നിന്ന് നിർമ്മിച്ച Inspector 2.18.0 CLI തയ്യാറാക്കാൻ
[ആദ്യ സെർവറിനുള്ള നിർദ്ദേശങ്ങൾ ഉപയോഗിക്കുക](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ഒരു ടൂൾ കോൾ പരിശോധിക്കാൻ, ആധുനിക പ്രോട്ടോക്കോൾ മോഡിൽ ഇത് പ്രവർത്തിപ്പിക്കുക:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell-ൽ, `$env:INSPECTOR_CLI` പകരം `"$INSPECTOR_CLI"` ഉപയോഗിക്കുക, തുടർന്ന്
അവസാനത്തെ `\` ഒരു ബാക്ക്‌റ്റിക്ക് ഉപയോഗിച്ച് മാറ്റിസ്ഥാപിക്കുക.
കൂട്ടലിന്റെ ഫലത്തിൽ ഉണ്ടായിരിക്കേണ്ടത് `5`.

## നിങ്ങൾ പഠിച്ചത്

stdio വഴി ഒന്നിലധികം ടൈപ്പ് ചെയ്ത ടൂളുകൾ ലഭ്യമാക്കുകയും കണക്കുകൂട്ടൽ പിശകുകൾ വ്യക്തമായി റിപ്പോർട്ട് ചെയ്യുകയും ചെയ്യുക.

## നിങ്ങളുടെ ധാരണ പരിശോധിക്കുക

ഹരിക്കേണ്ട സംഖ്യ പൂജ്യമാണെങ്കിൽ എന്ത് സംഭവിക്കും? ടൂൾ ഒരു പിശക് ഫലം നൽകുന്നു.

## പ്രശ്നപരിഹാരം

സെർവർ ബിൽഡ് ആകുന്നില്ലെങ്കിൽ, Rust-ഉം Cargo-യും ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്നും
ഈ ഡയറക്ടറിയിൽ ബിൽഡ് കമാൻഡ് പ്രവർത്തിപ്പിച്ചെന്നും ഉറപ്പാക്കുക.

## സംഗ്രഹം

പ്രാദേശിക സെർവർ ഗണിത ടൂളുകൾ ലഭ്യമാക്കുകയും പൂജ്യത്താൽ ഹരിക്കൽ നിരസിക്കുകയും ചെയ്യുന്നു.

## അടുത്തത്

തുടരുക [നിങ്ങളുടെ ആദ്യ ക്ലയന്റുമായി](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
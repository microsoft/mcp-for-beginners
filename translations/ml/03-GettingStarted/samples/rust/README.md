# റസ്റ്റ് കാൽക്കുലേറ്റർ മാതൃക

ഈ പാഠം ലക്ഷ്യമിടുന്നത് [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

ഈ ഐച്ഛിക മാതൃക അനുബന്ധമായി നൽകുന്നത് [നിങ്ങളുടെ ആദ്യ സെർവർ](../../01-first-server/README.md)
കൂടാതെ ഔദ്യോഗിക Rust SDK ഉപയോഗിക്കുന്നു `rmcp` 3.12.1.

Rust 1.100.1 ഉപയോഗിക്കുക (പതിപ്പ് 2024).

## നിങ്ങൾ പഠിക്കുന്ന കാര്യങ്ങൾ

ഒരു പ്രാദേശിക കാൽക്കുലേറ്റർ പ്രവർത്തിപ്പിക്കുകയും അത് അസാധുവായ ഹരണം എങ്ങനെ റിപ്പോർട്ട് ചെയ്യുന്നു എന്ന് തിരിച്ചറിയുകയും ചെയ്യുക.

## മുൻവ്യവസ്ഥകൾ

മുകളിലുള്ള ആദ്യ-സെർവർ പാഠം അവലോകനം ചെയ്ത് Rust 1.100.1 ഉപയോഗിക്കുക. Inspector-നും
Node.js ആവശ്യമാണ്.

ഇതാ ഇതിലെ കാൽക്കുലേറ്റർ ഭാഗം [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

ഇതിൽ നിന്ന് `03-GettingStarted/samples/rust`, പ്രവർത്തിപ്പിക്കുക:

```bash
cargo build --locked
```

## പ്രവർത്തിപ്പിക്കുക

```bash
cargo run --locked
```

സെർവർ stdin-ൽ ഒരു ക്ലയന്റിനായി കാത്തിരിക്കുകയും പ്രോട്ടോക്കോൾ സന്ദേശങ്ങൾക്കായി stdout നിലനിർത്തുകയും ചെയ്യുന്നു.
ക്ലയന്റ് ഉപയോഗിക്കുന്ന സ്റ്റാൻഡേർഡ് ഇൻപുട്ട്-ഔട്ട്പുട്ട് കണക്ഷനാണ് Stdio.
ഓരോ അഭ്യർത്ഥനയിലും ക്ലയന്റുകൾ പ്രോട്ടോക്കോൾ പതിപ്പും ക്ലയന്റ് ശേഷികളും ഉൾപ്പെടുത്തുന്നു,
അതിനാൽ ആരംഭ ഹാൻഡ്‌ഷേക്ക് ആവശ്യമില്ല. ഒരു ക്ലയന്റിന് `server/discover`
സെർവർ എന്തിനെ പിന്തുണയ്ക്കുന്നു എന്ന് ആദ്യം അറിയാൻ, അല്ലെങ്കിൽ ഉദാഹരണത്തിന് ഒരു സാധാരണ അഭ്യർത്ഥനയായ
`tools/list` ആദ്യം; രണ്ടും സാധുവാണ്.

## പരിശോധിക്കുക

```bash
cargo test --locked
```

ടെസ്റ്റുകൾ ഗണിതക്രിയകൾ, പൂജ്യത്താൽ ഹരണം, കൂടാതെ സെർവറിനെ കണ്ടെത്തുകയും
ടൂളുകൾ നിശ്ചിത ക്രമത്തിൽ പട്ടികപ്പെടുത്തുകയും എല്ലാ ടൂളുകളും വിളിക്കുകയും ചെയ്യുന്ന ഔദ്യോഗിക SDK ക്ലയന്റിനെയും പരിശോധിക്കുന്നു.
പൂജ്യത്താൽ ഹരണം ഒരു ടൂൾ പിശകാണ് (`isError: true`), വിജയകരമായ ടെക്സ്റ്റ് ഫലമല്ല.

സോഴ്‌സിൽ നിന്ന് നിർമ്മിച്ച Inspector 2.18.0 CLI തയ്യാറാക്കാൻ,
[ആദ്യ സെർവർ നിർദ്ദേശങ്ങൾ](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
ഒരു ടൂൾ കോൾ പരിശോധിക്കാൻ, ആധുനിക പ്രോട്ടോക്കോൾ മോഡിൽ പ്രവർത്തിപ്പിക്കുക:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

PowerShell-ൽ, ഉപയോഗിക്കുക `$env:INSPECTOR_CLI` പകരം `"$INSPECTOR_CLI"` കൂടാതെ
അവസാനം വരുന്ന `\` ഒരു ബാക്ക്‌ടിക്ക് ഉപയോഗിച്ച്.
കൂട്ടിച്ചേർക്കൽ ഫലത്തിൽ അടങ്ങിയിരിക്കേണ്ടത് `5`.

## നിങ്ങൾ പഠിച്ചത്

stdio വഴി ഒന്നിലധികം ടൈപ്പ് ചെയ്ത ടൂളുകൾ ലഭ്യമാക്കി കണക്കുകൂട്ടൽ പിശകുകൾ വ്യക്തമായി റിപ്പോർട്ട് ചെയ്യുക.

## നിങ്ങളുടെ അറിവ് പരിശോധിക്കുക

ഹരകം പൂജ്യമാകുമ്പോൾ എന്ത് സംഭവിക്കും? ടൂൾ ഒരു പിശക് ഫലം നൽകുന്നു.

## പ്രശ്നപരിഹാരം

സെർവർ നിർമ്മിക്കപ്പെടുന്നില്ലെങ്കിൽ, Rust, Cargo ഇൻസ്റ്റാൾ ചെയ്തിട്ടുണ്ടെന്നും
ഈ ഡയറക്ടറിയിൽ ബിൽഡ് കമാൻഡ് പ്രവർത്തിപ്പിച്ചെന്നും ഉറപ്പാക്കുക.

## സംഗ്രഹം

പ്രാദേശിക സെർവർ ഗണിത ടൂളുകൾ ലഭ്യമാക്കി പൂജ്യത്താൽ ഹരണം നിരസിക്കുന്നു.

## അടുത്തതായി

തുടരുക [നിങ്ങളുടെ ആദ്യ ക്ലയന്റ്](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
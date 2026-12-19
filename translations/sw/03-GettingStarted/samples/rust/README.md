# Mfano wa kikokotoo cha Rust

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mfano huu wa hiari unaambatana na [seva yako ya kwanza](../../01-first-server/README.md)
na hutumia SDK rasmi ya Rust `rmcp` 3.12.1.

Tumia Rust 1.100.1 (toleo la 2024).

## Utajifunza nini

Endesha kikokotoo cha ndani na utambue jinsi kinavyoripoti mgawanyo usio halali.

## Mahitaji ya awali

Pitia somo la seva ya kwanza lililo hapo juu na utumie Rust 1.100.1. Inspector pia
inahitaji Node.js.

Hii hapa sehemu ya kikokotoo kutoka kwenye [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Sakinisha

Kutoka `03-GettingStarted/samples/rust`, endesha:

```bash
cargo build --locked
```

## Endesha

```bash
cargo run --locked
```

Seva husubiri mteja kupitia stdin na huweka stdout kwa ajili ya ujumbe wa itifaki.
Stdio ni muunganisho wa ingizo sanifu na matokeo sanifu unaotumiwa na mteja.
Wateja hujumuisha toleo la itifaki na uwezo wa mteja katika kila ombi,
kwa hiyo hakuna mchakato wa kuanzisha muunganisho unaohitajika. Mteja anaweza kuita `server/discover`
kwanza ili kujifunza seva inachoauni, au kutuma ombi la kawaida kama vile
`tools/list` kwanza; zote zinakubalika.

## Jaribu

```bash
cargo test --locked
```

Majaribio yanahusu hesabu, mgawanyo kwa sifuri, na mteja rasmi wa SDK ambaye
hugundua seva, huorodhesha zana kwa mpangilio unaobainishwa, na kuita kila zana.
Mgawanyo kwa sifuri ni hitilafu ya zana (`isError: true`), si matokeo ya maandishi yaliyofanikiwa.

Andaa CLI ya Inspector 2.18.0 iliyojengwa kutoka kwenye msimbo chanzo kwa kutumia
[maelekezo ya seva ya kwanza](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Ili kukagua mwito wa zana, endesha katika hali ya itifaki ya kisasa:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Katika PowerShell, tumia `$env:INSPECTOR_CLI` badala ya `"$INSPECTOR_CLI"` na
badilisha kinachofuata `\` kwa alama ya backtick.
Matokeo ya kujumlisha yanapaswa kuwa na `5`.

## Ulichojifunza

Toa zana nyingi zenye aina kupitia stdio na uripoti hitilafu za hesabu waziwazi.

## Jikague

Nini hutokea kigawanyo kinapokuwa sifuri? Zana hurejesha matokeo ya hitilafu.

## Utatuzi wa matatizo

Ikiwa seva haitajengeka, hakikisha Rust na Cargo vimesakinishwa na kwamba
uliendesha amri ya kujenga katika saraka hii.

## Muhtasari

Seva ya ndani hutoa zana za hesabu na hukataa mgawanyo kwa sifuri.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
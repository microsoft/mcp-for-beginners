# Halimbawang calculator sa Rust

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kasama sa opsyonal na halimbawang ito ang [iyong unang server](../../01-first-server/README.md)
at ginagamit nito ang opisyal na Rust SDK `rmcp` 3.12.1.

Gumamit ng Rust 1.100.1 (edition 2024).

## Mga matututuhan mo

Magpatakbo ng lokal na calculator at tukuyin kung paano nito iniuulat ang di-wastong paghahati.

## Mga kailangan

Balikan ang aralin tungkol sa unang server sa itaas at gumamit ng Rust 1.100.1. Kailangan din ng Inspector ang
Node.js.

Narito ang bahagi ng calculator mula sa [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Mag-install

Mula sa `03-GettingStarted/samples/rust`, patakbuhin ang:

```bash
cargo build --locked
```

## Patakbuhin

```bash
cargo run --locked
```

Naghihintay ang server ng client sa stdin at inilalaan ang stdout para sa mga mensahe ng protocol.
Ang stdio ay ang koneksyon sa standard input at standard output na ginagamit ng client.
Isinasama ng mga client sa bawat kahilingan ang bersyon ng protocol at mga kakayahan ng client,
kaya hindi kailangan ng initialization handshake. Maaaring tawagin ng client ang `server/discover`
muna upang malaman kung ano ang sinusuportahan ng server, o magpadala ng karaniwang kahilingan gaya ng
`tools/list` muna; parehong wasto ang mga ito.

## Subukan

```bash
cargo test --locked
```

Saklaw ng mga test ang mga operasyong aritmetika, paghahati sa zero, at isang opisyal na SDK client na
tumuklas sa server, naglilista ng mga tool sa tiyak na pagkakasunod-sunod, at tumatawag sa bawat tool.
Error ng tool ang paghahati sa zero (`isError: true`), hindi matagumpay na resulta ng teksto.

Ihanda ang Inspector 2.18.0 CLI na binuo mula sa source gamit ang mga
[tagubilin para sa unang server](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Para siyasatin ang isang tawag sa tool, patakbuhin ito sa modernong protocol mode:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Sa PowerShell, gamitin ang `$env:INSPECTOR_CLI` kapalit ng `"$INSPECTOR_CLI"` at
palitan ang panghuling `\` ng backtick.
Dapat kasama sa resulta ng pagdaragdag ang `5`.

## Mga natutuhan mo

Magbigay ng maraming naka-type na tool sa pamamagitan ng stdio at tahasang iulat ang mga error sa pagkalkula.

## Suriin ang iyong pagkaunawa

Ano ang mangyayari kapag zero ang divisor? Nagbabalik ng resulta ng error ang tool.

## Pag-troubleshoot

Kung hindi mabuo ang server, tiyaking naka-install ang Rust at Cargo at
na pinatakbo mo ang build command sa direktoryong ito.

## Buod

Nagbibigay ang lokal na server ng mga tool para sa aritmetika at tinatanggihan ang paghahati sa zero.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
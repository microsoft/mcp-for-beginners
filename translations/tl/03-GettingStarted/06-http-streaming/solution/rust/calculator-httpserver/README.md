# Rust Streamable HTTP server

Nakaayon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na Rust calculator server gamit ang Streamable HTTP.

## Mga matututuhan mo

Maghatid at sumubok ng tool para sa pagdaragdag sa HTTP.

## Mga kailangan

Gamitin ang opisyal na Rust SDK `rmcp` 3.12.1 at Node.js para sa Inspector.
Gamitin ang Rust 1.100.1 (edisyon 2024).
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.
Suriin ang [aralin sa Streamable HTTP](../../../README.md).

## -1- I-install ang mga dependency at buuin ang proyekto

```bash
cargo build --locked
```

## -2- Patakbuhin ang halimbawa

```bash
cargo run --locked
```

Nakikinig ang server sa `http://127.0.0.1:8000` at naghahatid ito ng MCP gamit ang Streamable HTTP
sa `/mcp`. Ihanda ang CLI ng Inspector 2.18.0 na binuo mula sa source, gaya ng inilalarawan sa
[mga unang tagubilin para sa server](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
pagkatapos ay subukan ito sa modernong protocol mode:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Nagbabalik ng tekstong resulta ang pagtawag sa tool `6` na may `isError: false`. Sa PowerShell, gamitin ang
`$env:INSPECTOR_CLI` kapalit ng `"$INSPECTOR_CLI"` at palitan ang bawat panghuling
`\` ng backtick.

Isa itong lokal na halimbawang pang-aral na walang authentication, hindi isang deployment para sa produksyon.
Nagba-bind lamang ito sa loopback at sinusuri ang `Host` header. Tinatanggihan ang mga browser request na may
`Origin` header; pinapayagan naman ang mga command-line client na walang `Origin` .

Taglay ng bawat request ang sarili nitong protocol context sa `_meta` at sa karaniwang
`Mcp-Method` header (`Mcp-Name` para sa mga pagtawag sa tool). Gumagamit ang server ng mga stateless na
tugon, hindi ng initialization handshake, mga session ID, o GET event stream.

## -3- Subukan ang halimbawa

```bash
cargo test --locked
```

Nagba-bind ang mga test sa isang hindi ginagamit na loopback port at sinusubok ang discovery, listing, at pagdaragdag
gamit ang opisyal na Rust client at mga raw na HTTP request. Sinusuri ng mga ito ang mga uri ng resulta,
mga hint ng cache para sa list, mga hindi sinusuportahang bersyon, mga tinanggihang browser origin at host,
at ang kawalan ng session ID at GET endpoint.

## Mga natutuhan mo

Maghatid ng calculator tool gamit ang stateless Streamable HTTP at context sa bawat request.

## Pag-troubleshoot

Kung hindi makakonekta ang Inspector, tiyaking tumatakbo ang server sa port 8000 at
na walang ibang prosesong gumagamit sa port.

## Suriin ang iyong pagkaunawa

Deployment ba para sa produksyon ang loopback server? Hindi. Hindi nito ina-authenticate ang mga
tumatawag dito at nilayon ito para sa lokal na pag-aaral.

## Buod

Nagbibigay ang server ng lokal na addition tool sa HTTP na walang authentication.

## Ano ang susunod

Magpatuloy sa [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
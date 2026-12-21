# Rust Streamable HTTP client

Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng Rust client laban sa hiwalay na lokal na calculator server.

## Mga matututunan mo

Tumuklas at tumawag ng MCP tool sa pamamagitan ng Streamable HTTP.

## Mga kailangan

Gamitin ang opisyal na Rust SDK `rmcp` 3.12.1 at isang kumpletong clone ng repository na naglalaman ng
kapatid na server.
Gamitin ang Rust 1.100.1 (edition 2024).
Suriin ang [aralin sa Streamable HTTP](../../../README.md).

## -1- Patakbuhin ang Streamable HTTP server

Mula sa direktoryong ito ng client, magbukas ng terminal at patakbuhin:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Panatilihing bukas ang terminal ng server. Magbukas ng isa pang terminal sa direktoryong ito ng client
para sa mga susunod na hakbang.

## -2- I-install ang mga dependency at buuin ang proyekto

```bash
cargo build --locked
```

## -3- Patakbuhin ang halimbawa

```bash
cargo run --locked
```

Inililista ng client ang `add` tool at iniuulat ang `Result: 5`. Nakadepende sa server ang iba pang detalye
tungkol sa pagtuklas.

Ang default na endpoint ay `http://127.0.0.1:8000/mcp`. Para pumili ng ibang lokal na
server, ipasa ang URL nito: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Tahasan na pinipili ng client ang discovery mode. Ipinapadala ng SDK ang protocol
na bersyon at mga kakayahan ng client sa bawat kahilingan nito `_meta`, pati ang mga karaniwang
`Mcp-Method` at `Mcp-Name` header. Walang ginagamit na initialization handshake o session ID
.

## -4- Subukan ang halimbawa

```bash
cargo test --locked
```

Pinapatakbo ng pagsusuri ang client na ito laban sa isang loopback fixture at sinusuri ang aktuwal na
metadata at mga header ng kahilingan, pagtuklas, paglilista, at pagdaragdag.

## Mga natutunan mo

Tumuklas at tumawag ng mga tool sa pamamagitan ng stateless Streamable HTTP.

## Pag-troubleshoot

Kung hindi makakonekta ang client, tiyaking tumatakbo ang kapatid na server sa
URL na ibinigay sa client at hindi ginagamit ng ibang proseso ang port.

## Suriin ang iyong pagkaunawa

Sinisimulan ba ng HTTP client ang server? Hindi. Simulan ang server sa hiwalay na
terminal bago patakbuhin ang client.

## Buod

Tumuklas at tumatawag ang client ng calculator server sa pamamagitan ng HTTP.

## Ano ang susunod

Magpatuloy sa [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Kliyente ng Rust calculator

Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ginagamit ng halimbawang ito ang opisyal na Rust SDK `rmcp` 3.12.1.

Magpatakbo ng kliyenteng nagsisimula ng lokal na Rust calculator server.

## Matututuhan mo

Tuklasin ang server at tawagin ang tool nito para sa pagdaragdag sa pamamagitan ng stdio.

## Mga kailangan

Gumamit ng Rust 1.100.1 (edition 2024). Sinisimulan ng kliyenteng ito ang
[unang Rust server](../../../01-first-server/solution/rust/README.md) gamit ang
`cargo run --quiet --locked`; hindi kailangan ng .NET installation.
Gumamit ng buong clone ng repository at patakbuhin ang mga command mula sa direktoryong ito.
Suriin ang [unang aralin tungkol sa kliyente](../../README.md).

## -1- I-install ang mga dependency at buuin ang proyekto

```bash
cargo build --locked
```

## -2- Patakbuhin ang halimbawa

```bash
cargo run --locked
```

Hindi mo kailangang ikaw mismo ang magsimula ng server. Inililista ng kliyente ang `add` tool
at iniuulat ang `Result: 5`; lumalabas din sa stderr ang mga log ng server. Nakadepende sa server ang iba pang detalye ng pagtuklas.
mga detalye.

Tahasan na pinipili ng kliyente ang discovery mode sa halip na ang legacy na
initialization mode ng SDK. Taglay ng bawat kahilingan ang bersyon nito at mga kakayahan ng kliyente;
tinatanggihan ng server ang mga hindi sinusuportahang bersyon.

## -3- Subukan ang halimbawa

```bash
cargo test --locked
```

Sinisimulan ng smoke test ang kliyenteng ito, na tumutuklas sa totoong Rust server at naglilista ng
mga tool nito, at tumatawag sa `add`.

## Mga natutuhan mo

Magsimula ng server bilang child process at gamitin ang discovery, paglilista ng mga tool, at pagtawag sa mga tool
sa pamamagitan ng stdio.

## Pag-troubleshoot

Kung hindi masimulan ng kliyente ang server, tiyaking magagamit ang Rust at Cargo
at naroon sa clone ng repository mo ang naka-link na solusyon ng unang server.

## Subukan ang iyong pagkaunawa

Kailangan mo bang simulan nang hiwalay ang server? Hindi. Inilulunsad ito ng kliyente bilang child
process.

## Buod

Sinisimulan ng kliyente ang isang Rust server at tinatawag ang tool nito para sa pagdaragdag.

## Ano ang susunod

Magpatuloy sa [aralin tungkol sa LLM client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
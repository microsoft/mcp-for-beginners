# Unang server sa Rust

Tinutukan ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ginagamit ng halimbawang ito ang opisyal na Rust SDK `rmcp` 3.12.1.

Magpatakbo ng lokal na Rust server na naglalantad ng tool para sa pagdaragdag.

## Mga matututuhan mo

Simulan ang server gamit ang stdio at siyasatin ang tool nito.

## Mga kailangan

Gamitin ang Rust 1.100.1 (edisyon 2024); tingnan ang [rustup](https://rustup.rs/). Inspector
Nangangailangan din ng mga [Node.js](https://nodejs.org/).
Patakbuhin ang mga command sa ibaba mula sa direktoryong ito.
Suriin ang [aralin tungkol sa unang server](../../README.md).

## -1- I-install ang mga dependency at buuin ang proyekto

```bash
cargo build --locked
```

## -2- Patakbuhin ang sample

```bash
cargo run --locked
```

Gumagamit ang server ng stdio transport at naghihintay ng client sa stdin. Maaaring
mag-print ng impormasyon tungkol sa build. Pindutin ang `Ctrl+C` para ihinto ito.

## -3- Subukan ang sample

Patakbuhin ang mga arithmetic test, test ng opisyal na SDK client, at test ng raw protocol:

```bash
cargo test --locked
```

Ginagamit ng client ang `server/discover`, pagkatapos ay ipinapadala nito ang bersyon at mga kakayahan sa bawat
ng kahilingan `_meta`. Hindi kailangan ng initialization handshake. Sinusuri rin ng mga test ang
`resultType`, mga pahiwatig sa cache ng listahan, at pagtanggi sa hindi sinusuportahang bersyon ng protocol.

### Ihanda ang MCP Inspector 2.18.0

Ginagamit ng mga command sa ibaba ang CLI na binuo mula sa
[opisyal na source ng Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Kung hindi available sa registry mo ang katugmang npm package, buuin ito mula sa source.
Sa hiwalay na direktoryo ng tools, patakbuhin ang:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Sa PowerShell, gamitin ang [gabay sa pagbuo mula sa source](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
pagkatapos ay itakda ang `$env:INSPECTOR_CLI = $inspector`. Gamitin ang `$env:INSPECTOR_CLI` bilang kapalit
ng `"$INSPECTOR_CLI"` sa ibaba, at palitan ang bawat panghuling `\` ng backtick.
Bumalik sa direktoryo ng Rust sample bago patakbuhin ang mga command ng Inspector.
Sinasala ng Inspector ang environment ng server. Para sa pag-install ng Rust na lokal sa session,
ipasa ang `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, at
`CARGO_TARGET_DIR` nang tahasan gamit ang paulit-ulit na `-e KEY=VALUE` mga opsyon bago ang `--`.

Inilulunsad ng Inspector ang sarili nitong kopya ng server, kaya hindi mo kailangang panatilihing tumatakbo ang
mula sa hakbang 2.

Para ilista ang mga tool, patakbuhin ang:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Dapat mong makita ang tool na `add` na may mga parameter na `a` at `b` numero.

Para tawagin ang tool, patakbuhin ang:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Dapat kasama sa ibinalik na nilalaman ng tool ang `3` at ipahiwatig na walang error sa tool.

Ipinapakita ng Inspector ang nilalaman ng tool, hindi ang kumpletong wire envelope. Hiwalay na bineberipika ng mga raw
test ng protocol ang `resultType: "complete"`. Pinipili ng opsyong
`--protocol-era modern` ang protocol na nakabatay sa pagtuklas.

## Mga natutuhan mo

Maglantad ng calculator tool na may mga uri sa pamamagitan ng stdio at tuklasin ito gamit ang
sariling-sapat na kahilingan ng MCP.

## Pag-troubleshoot

Kung hindi masimulan ng Inspector ang server, tiyaking naka-install ang Rust at Cargo
at na `cargo build --locked` ay matagumpay na tumatakbo sa direktoryong ito.

## Subukin ang iyong pagkaunawa

Kailangan bang patuloy na tumatakbo ang server mula sa hakbang 2 para magamit ng Inspector? Hindi. Sinisimulan ng ipinakitang mga
command ng Inspector ang sarili nilang server.

## Buod

Sinisimulan ng Inspector ang server at tinatawag ang tool nito para sa pagdaragdag sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
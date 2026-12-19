# Rust-server først

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksemplet bruker den offisielle Rust-SDK-en `rmcp` 3.12.1.

Kjør en lokal Rust-server som tilbyr et addisjonsverktøy.

## Dette lærer du

Start serveren over stdio, og undersøk verktøyet den tilbyr.

## Forutsetninger

Bruk Rust 1.100.1 (utgave 2024); se [rustup](https://rustup.rs/). Inspector
kommandoene krever også [Node.js](https://nodejs.org/).
Kjør kommandoene nedenfor fra denne katalogen.
Se gjennom [leksjonen om den første serveren](../../README.md).

## -1- Installer avhengighetene og bygg prosjektet

```bash
cargo build --locked
```

## -2- Kjør eksemplet

```bash
cargo run --locked
```

Serveren bruker stdio-transporten og venter på en klient på stdin. Cargo kan
skrive ut informasjon om byggingen. Trykk på `Ctrl+C` for å stoppe den.

## -3- Test eksemplet

Kjør testene for aritmetikk, den offisielle SDK-klienten og råprotokollen:

```bash
cargo test --locked
```

Klienten bruker `server/discover`, og sender deretter versjon og funksjoner i hver
forespørsels `_meta`. Ingen initialiseringshåndtrykk er nødvendig. Testene kontrollerer også
`resultType`, hint om listebuffer, og avvisning av en protokollversjon som ikke støttes.

### Klargjør MCP Inspector 2.18.0

Kommandoene nedenfor bruker CLI-et som er bygget fra
[den offisielle Inspector 2.18.0-kildekoden](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Hvis den tilsvarende npm-pakken ikke er tilgjengelig i registeret ditt, bygger du fra kildekoden.
Kjør følgende i en separat verktøykatalog:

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

I PowerShell bruker du [veiledningen for bygging fra kildekode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
og setter deretter `$env:INSPECTOR_CLI = $inspector`. Bruk `$env:INSPECTOR_CLI` i stedet
for `"$INSPECTOR_CLI"` nedenfor, og erstatt hver avsluttende `\` med en backtick.
Gå tilbake til Rust-eksempelkatalogen før du kjører Inspector-kommandoene.
Inspector filtrerer serverens miljø. Hvis Rust er installert bare for denne økten, må du videresende
installasjonen `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, og
`CARGO_TARGET_DIR` uttrykkelig med gjentatte `-e KEY=VALUE` alternativer før `--`.

Inspector starter sin egen kopi av serveren, så du trenger ikke å la den fra
trinn 2 kjøre.

Kjør følgende for å vise verktøyene:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Du skal se `add` verktøyet med parameterne `a` og `b` for tall.

Kjør følgende for å kalle verktøyet:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Det returnerte verktøyinnholdet skal inneholde `3` og vise at det ikke oppstod noen verktøyfeil.

Inspector viser verktøyinnholdet, ikke hele ledningskonvolutten. De rå
protokolltestene bekrefter separat `resultType: "complete"`.
`--protocol-era modern` alternativet velger den oppdagelsesbaserte protokollen.

## Dette har du lært

Tilby et typet kalkulatorverktøy over stdio, og finn det med en
selvstendig MCP-forespørsel.

## Feilsøking

Hvis Inspector ikke kan starte serveren, kontrollerer du at Rust og Cargo er installert
og at `cargo build --locked` lykkes i denne katalogen.

## Test forståelsen din

Må serveren fra trinn 2 fortsatt kjøre for at Inspector skal fungere? Nei. De viste
Inspector-kommandoene starter sin egen server.

## Sammendrag

Inspector starter serveren og kaller addisjonsverktøyet over stdio.

## Hva nå?

Fortsett med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
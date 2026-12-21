# Første Rust-server

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksempel bruger det officielle Rust-SDK `rmcp` 3.12.1.

Kør en lokal Rust-server, der stiller et additionsværktøj til rådighed.

## Det lærer du

Start serveren via stdio, og undersøg dens værktøj.

## Forudsætninger

Brug Rust 1.100.1 (edition 2024); se [rustup](https://rustup.rs/). Inspector
kommandoerne kræver også [Node.js](https://nodejs.org/).
Kør kommandoerne nedenfor fra denne mappe.
Se [lektionen om den første server](../../README.md).

## -1- Installer afhængighederne, og byg projektet

```bash
cargo build --locked
```

## -2- Kør eksemplet

```bash
cargo run --locked
```

Serveren bruger stdio-transporten og venter på en klient via stdin. Cargo kan
udskrive byggeoplysninger. Tryk på `Ctrl+C` for at stoppe den.

## -3- Test eksemplet

Kør testene af regnefunktionerne, den officielle SDK-klient og den rå protokol:

```bash
cargo test --locked
```

Klienten bruger `server/discover`, og sender derefter version og funktioner i hver
anmodnings `_meta`. Ingen initialiseringshåndtryk er nødvendigt. Testene kontrollerer også
`resultType`, cachetip til listevisninger og afvisning af en protokolversion, der ikke understøttes.

### Klargør MCP Inspector 2.18.0

Kommandoerne nedenfor bruger CLI'en, der er bygget fra
[den officielle Inspector 2.18.0-kildekode](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Hvis den tilsvarende npm-pakke ikke er tilgængelig i dit pakkeregister, skal du bygge fra kildekoden.
Kør følgende i en separat værktøjsmappe:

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

Brug i PowerShell [vejledningen til at bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
og angiv derefter `$env:INSPECTOR_CLI = $inspector`. Brug `$env:INSPECTOR_CLI` i stedet
for `"$INSPECTOR_CLI"` nedenfor, og erstat hvert afsluttende `\` med en backtick.
Gå tilbage til mappen med Rust-eksemplet, før du kører Inspector-kommandoerne.
Inspector filtrerer serverens miljø. Hvis Rust er installeret lokalt for sessionen, skal du
videresende `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, og
`CARGO_TARGET_DIR` eksplicit med gentagne `-e KEY=VALUE` indstillinger før `--`.

Inspector starter sin egen kopi af serveren, så du behøver ikke lade den
fra trin 2 køre.

Kør følgende for at få vist værktøjerne:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Du bør se `add` værktøjet med dets `a` og `b` talparametre.

Kør følgende for at kalde værktøjet:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Det returnerede værktøjsindhold bør indeholde `3` og angive, at der ikke opstod en værktøjsfejl.

Inspector viser værktøjsindholdet, ikke den fulde wire-konvolut. De rå
protokoltests bekræfter separat `resultType: "complete"`. Indstillingen
`--protocol-era modern` vælger den protokol, der baseres på registrering.

## Det har du lært

Stil et typet regneværktøj til rådighed via stdio, og find det med en
selvstændig MCP-anmodning.

## Fejlfinding

Hvis Inspector ikke kan starte serveren, skal du kontrollere, at Rust og Cargo er installeret,
og at `cargo build --locked` fungerer i denne mappe.

## Kontrollér din forståelse

Skal serveren fra trin 2 fortsat køre, når Inspector bruges? Nej. De viste
Inspector-kommandoer starter deres egen server.

## Opsummering

Inspector starter serveren og kalder dens additionsværktøj via stdio.

## Hvad nu?

Fortsæt med [din første klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
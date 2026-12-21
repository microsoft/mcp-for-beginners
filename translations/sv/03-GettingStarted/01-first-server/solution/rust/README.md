# Rusts första server

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här exemplet använder det officiella Rust-SDK:t `rmcp` 3.12.1.

Kör en lokal Rust-server som tillhandahåller ett additionsverktyg.

## Det här får du lära dig

Starta servern via stdio och granska dess verktyg.

## Förkunskaper

Använd Rust 1.100.1 (utgåva 2024); se [rustup](https://rustup.rs/). Inspector
kommandon kräver också [Node.js](https://nodejs.org/).
Kör kommandona nedan från den här katalogen.
Gå igenom lektionen om [den första servern](../../README.md).

## -1- Installera beroendena och bygg projektet

```bash
cargo build --locked
```

## -2- Kör exemplet

```bash
cargo run --locked
```

Servern använder stdio-transporten och väntar på en klient på stdin. Cargo kan
skriva ut bygginformation. Tryck på `Ctrl+C` för att stoppa den.

## -3- Testa exemplet

Kör aritmetiktesterna, testerna för den officiella SDK-klienten och testerna för råprotokollet:

```bash
cargo test --locked
```

Klienten använder `server/discover`, och skickar sedan version och funktioner i varje
begärans `_meta`. Ingen initieringshandskakning behövs. Testerna kontrollerar också
`resultType`, cachetips för listor och avvisning av en protokollversion som inte stöds.

### Förbered MCP Inspector 2.18.0

Kommandona nedan använder CLI:t som byggts från
[den officiella källkoden för Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Om det matchande npm-paketet inte finns tillgängligt i ditt register kan du bygga från källkod.
Kör följande i en separat verktygskatalog:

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

I PowerShell använder du [guiden för att bygga från källkod](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
och anger sedan `$env:INSPECTOR_CLI = $inspector`. Använd `$env:INSPECTOR_CLI` i stället
för `"$INSPECTOR_CLI"` nedan, och ersätt varje avslutande `\` med en backtick.
Gå tillbaka till Rust-exempelkatalogen innan du kör Inspector-kommandona.
Inspector filtrerar serverns miljö. Om Rust är
installerat för den aktuella sessionen ska du vidarebefordra `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, och
`CARGO_TARGET_DIR` uttryckligen med upprepade `-e KEY=VALUE` alternativ före `--`.

Inspector startar sin egen kopia av servern, så du behöver inte låta den
från steg 2 fortsätta köras.

Kör följande för att lista verktygen:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Du bör se verktyget `add` med dess `a` och `b` numeriska parametrar.

Kör följande för att anropa verktyget:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Det returnerade verktygsinnehållet bör innehålla `3` och ange att inget verktygsfel uppstod.

Inspector visar verktygsinnehållet, inte hela meddelandeomslaget på tråden. De råa
protokolltesterna verifierar separat `resultType: "complete"`. Alternativet
`--protocol-era modern` väljer det upptäcktsbaserade protokollet.

## Det här har du lärt dig

Tillhandahåll ett typat kalkylatorverktyg via stdio och upptäck det med en
fristående MCP-begäran.

## Felsökning

Om Inspector inte kan starta servern kontrollerar du att Rust och Cargo är installerade
och att `cargo build --locked` fungerar i den här katalogen.

## Kontrollera vad du har förstått

Måste servern från steg 2 fortsätta köras för att Inspector ska fungera? Nej. De visade
Inspector-kommandona startar en egen server.

## Sammanfattning

Inspector startar servern och anropar dess additionsverktyg via stdio.

## Nästa steg

Fortsätt med [din första klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
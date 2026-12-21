# Eerste Rust-server

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit voorbeeld gebruikt de officiële Rust-SDK `rmcp` 3.12.1.

Voer een lokale Rust-server uit die een opteltool beschikbaar maakt.

## Wat je leert

Start de server via stdio en inspecteer de tool.

## Vereisten

Gebruik Rust 1.100.1 (editie 2024); zie [rustup](https://rustup.rs/). Inspector
voor de opdrachten is ook [Node.js](https://nodejs.org/).
Voer de onderstaande opdrachten uit vanuit deze map.
Bekijk de [les over de eerste server](../../README.md).

## -1- Installeer de afhankelijkheden en bouw het project

```bash
cargo build --locked
```

## -2- Voer het voorbeeld uit

```bash
cargo run --locked
```

De server gebruikt het stdio-transport en wacht op een client via stdin. Cargo kan
buildinformatie weergeven. Druk op `Ctrl+C` om het te stoppen.

## -3- Test het voorbeeld

Voer de tests voor de rekenkundige bewerkingen, de officiële SDK-client en het ruwe protocol uit:

```bash
cargo test --locked
```

De client gebruikt `server/discover`, en verstuurt vervolgens de versie en mogelijkheden in elk
verzoek `_meta`. Er is geen initialisatiehandshake nodig. De tests controleren ook
`resultType`, hints voor lijstcaches en de afwijzing van een niet-ondersteunde protocolversie.

### MCP Inspector 2.18.0 voorbereiden

De onderstaande opdrachten gebruiken de CLI die is gebouwd vanuit de
[officiële broncode van Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Als het bijbehorende npm-pakket niet beschikbaar is in je register, bouw het dan vanuit de broncode.
Voer in een aparte map voor tools het volgende uit:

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

Gebruik in PowerShell de [handleiding voor bouwen vanuit broncode](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
en stel vervolgens `$env:INSPECTOR_CLI = $inspector`in. Gebruik `$env:INSPECTOR_CLI` in plaats van
hieronder, en vervang elke afsluitende `"$INSPECTOR_CLI"` door een backtick. `\` Ga terug naar de map van het Rust-voorbeeld voordat je de Inspector-opdrachten uitvoert.
Inspector filtert de omgeving van de server. Geef voor een Rust-installatie die alleen voor deze sessie geldt
door, en
expliciet met herhaalde `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`opties vóór
`CARGO_TARGET_DIR` Inspector start zelf een kopie van de server, dus je hoeft de server uit stap 2 niet actief te houden. `-e KEY=VALUE` Voer het volgende uit om de tools weer te geven: `--`.

Je zou de
tool moeten zien, met de parameters

en

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

van het type getal. `add` Voer het volgende uit om de tool aan te roepen: `a` De geretourneerde toolinhoud moet `b` bevatten en aangeven dat er geen toolfout is opgetreden.

Inspector toont de toolinhoud, niet de volledige wire-envelop. De ruwe

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

protocoltests controleren afzonderlijk `3` . De

optie selecteert het op ontdekkingen gebaseerde protocol.
Wat je hebt geleerd `resultType: "complete"`Maak een getypeerde rekenmachinetool beschikbaar via stdio en ontdek deze met een
`--protocol-era modern` zelfstandig MCP-verzoek.

## Probleemoplossing

Als Inspector de server niet kan starten, controleer dan of Rust en Cargo zijn geïnstalleerd
en of

## in deze map slaagt.

Test je kennis
Moet de server uit stap 2 actief blijven voor Inspector? Nee. De getoonde `cargo build --locked` Inspector-opdrachten starten hun eigen server.

## Samenvatting

Inspector start de server en roept diens opteltool aan via stdio.
Wat nu?

## Ga verder met

je eerste client

## Rust eerste server

Deze les is gericht op [MCP-specificatie 2026-07-28](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Rust Streamable HTTP-server

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een lokale Rust-rekenmachine-server uit via Streamable HTTP.

## Wat je leert

Een opteltool aanbieden en testen via HTTP.

## Vereisten

Gebruik de officiële Rust-SDK `rmcp` 3.12.1 en Node.js voor Inspector.
Gebruik Rust 1.100.1 (editie 2024).
Voer de onderstaande opdrachten uit vanuit deze map.
Bekijk de [les over Streamable HTTP](../../../README.md).

## -1- Installeer de afhankelijkheden en bouw het project

```bash
cargo build --locked
```

## -2- Voer het voorbeeld uit

```bash
cargo run --locked
```

De server luistert op `http://127.0.0.1:8000` en biedt MCP aan via Streamable HTTP
op `/mcp`. Bereid de vanuit de broncode gebouwde Inspector 2.18.0 CLI voor zoals beschreven in de
[eerste serverinstructies](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
en test deze vervolgens in de moderne protocolmodus:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

De toolaanroep retourneert tekst `6` met `isError: false`. Gebruik in PowerShell
`$env:INSPECTOR_CLI` in plaats van `"$INSPECTOR_CLI"` en vervang elke afsluitende
`\` door een backtick.

Dit is een lokaal leervoorbeeld zonder authenticatie, geen productie-implementatie.
De server bindt alleen aan loopback en controleert de `Host` header. Browserverzoeken met een
`Origin` header worden afgewezen; opdrachtregelclients zonder `Origin` zijn toegestaan.

Elk verzoek bevat zijn eigen protocolcontext in `_meta` en de standaard
`Mcp-Method` header (`Mcp-Name` voor toolaanroepen). De server gebruikt staatloze
antwoorden, geen initialisatiehandshake, sessie-ID's of GET-eventstream.

## -3- Test het voorbeeld

```bash
cargo test --locked
```

De tests binden aan een ongebruikte loopback-poort en testen discovery, het opvragen van lijsten en optellen
met de officiële Rust-client en onbewerkte HTTP-verzoeken. Ze controleren de resultaattypen,
cachehints voor lijsten, niet-ondersteunde versies, afgewezen browseroorsprongen en hosts,
en het ontbreken van een sessie-ID en GET-eindpunt.

## Wat je hebt geleerd

Een rekenmachinetool aanbieden via staatloze Streamable HTTP met context per verzoek.

## Probleemoplossing

Als Inspector geen verbinding kan maken, controleer dan of de server op poort 8000 draait en
of er geen ander proces gebruikmaakt van de poort.

## Test je begrip

Is de loopback-server een productie-implementatie? Nee. De server authenticeert
bellers niet en is bedoeld om lokaal mee te leren.

## Samenvatting

De server biedt lokaal een opteltool aan via HTTP, zonder authenticatie.

## Wat nu

Ga verder met [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
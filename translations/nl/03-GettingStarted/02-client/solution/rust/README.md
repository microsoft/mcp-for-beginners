# Rust-rekenmachineclient

Deze les richt zich op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dit voorbeeld gebruikt de officiële Rust SDK `rmcp` 3.12.1.

Voer een client uit die een lokale Rust-rekenmachineserver start.

## Wat je leert

Ontdek de server en roep de opteltool aan via stdio.

## Vereisten

Gebruik Rust 1.100.1 (edition 2024). Deze client start de
[eerste Rust-server](../../../01-first-server/solution/rust/README.md) met
`cargo run --quiet --locked`; .NET hoeft niet geïnstalleerd te zijn.
Gebruik een volledige kloon van de repository en voer de opdrachten vanuit deze map uit.
Bekijk de [eerste clientles](../../README.md).

## -1- Installeer de afhankelijkheden en bouw het project

```bash
cargo build --locked
```

## -2- Voer het voorbeeld uit

```bash
cargo run --locked
```

Je hoeft de server niet zelf te starten. De client geeft de `add` tool
weer en rapporteert `Result: 5`; serverlogboeken verschijnen ook op stderr. Andere ontdekkings
details zijn afhankelijk van de server.

De client selecteert expliciet de ontdekkingsmodus in plaats van de verouderde
initialisatiemodus van de SDK. Elk verzoek bevat de versie en clientmogelijkheden;
de server weigert niet-ondersteunde versies.

## -3- Test het voorbeeld

```bash
cargo test --locked
```

De rooktest start deze client, die de echte Rust-server ontdekt en de tools
ervan opsomt en aanroept `add`.

## Wat je hebt geleerd

Start een server als child process en gebruik ontdekking, het weergeven van tools en het aanroepen van tools
via stdio.

## Probleemoplossing

Als de client de server niet kan starten, controleer dan of Rust en Cargo beschikbaar zijn
en of de gekoppelde oplossing van de eerste server in je kloon van de repository aanwezig is.

## Controleer wat je hebt begrepen

Start je de server afzonderlijk? Nee. De client start deze als een child
process.

## Samenvatting

De client start een Rust-server en roept de opteltool ervan aan.

## Wat nu

Ga verder met de [les over de LLM-client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
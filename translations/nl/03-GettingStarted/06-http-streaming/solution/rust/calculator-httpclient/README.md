# Rust-client voor Streamable HTTP

Deze les is bedoeld voor [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Voer een Rust-client uit tegen een afzonderlijke lokale rekenmachine-server.

## Wat je leert

Een MCP-tool ontdekken en aanroepen via Streamable HTTP.

## Vereisten

Gebruik de officiële Rust-SDK `rmcp` 3.12.1 en een volledige repository-kloon met
de zusterserver.
Gebruik Rust 1.100.1 (editie 2024).
Bekijk de [les over Streamable HTTP](../../../README.md).

## -1- De Streamable HTTP-server uitvoeren

Open vanuit deze clientmap een terminal en voer het volgende uit:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Laat de serverterminal open. Open een andere terminal in deze clientmap
voor de volgende stappen.

## -2- De afhankelijkheden installeren en het project bouwen

```bash
cargo build --locked
```

## -3- Het voorbeeld uitvoeren

```bash
cargo run --locked
```

De client geeft de `add` tool weer en meldt `Result: 5`. Andere ontdekkings-
details zijn afhankelijk van de server.

Het standaardendpoint is `http://127.0.0.1:8000/mcp`. Kies een andere lokale
server door de URL door te geven: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

De client selecteert expliciet de ontdekkingsmodus. De SDK stuurt de protocol-
versie en clientmogelijkheden mee in elk `_meta`, plus de standaard-
`Mcp-Method` en `Mcp-Name` headers. Er wordt geen initialisatiehandshake of sessie-ID
gebruikt.

## -4- Het voorbeeld testen

```bash
cargo test --locked
```

De test voert deze client uit tegen een loopback-fixture en controleert de daadwerkelijke
requestmetadata en headers, ontdekking, het weergeven van de lijst en de optelling.

## Wat je hebt geleerd

Tools ontdekken en aanroepen via stateless Streamable HTTP.

## Probleemoplossing

Controleer als de client geen verbinding kan maken of de zusterserver draait op de
URL die aan de client is doorgegeven en of de poort niet bezet is door een ander proces.

## Controleer wat je hebt begrepen

Start de HTTP-client de server? Nee. Start de server in een aparte
terminal voordat je de client uitvoert.

## Samenvatting

De client ontdekt een rekenmachine-server en roept deze aan via HTTP.

## Volgende stap

Ga verder met [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
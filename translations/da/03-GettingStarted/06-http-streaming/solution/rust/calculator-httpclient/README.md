# Rust-klient til Streamable HTTP

Denne lektion tager udgangspunkt i [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en Rust-klient mod en separat lokal lommeregnerserver.

## Det lærer du

Find og kald et MCP-værktøj via Streamable HTTP.

## Forudsætninger

Brug det officielle Rust-SDK `rmcp` 3.12.1 og en fuld kopi af arkivet, der indeholder
den tilhørende server.
Brug Rust 1.100.1 (edition 2024).
Gennemgå [lektionen om Streamable HTTP](../../../README.md).

## -1- Kør Streamable HTTP-serveren

Åbn en terminal i denne klientmappe, og kør:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Lad serverens terminal være åben. Åbn en anden terminal i denne klientmappe
til de næste trin.

## -2- Installér afhængighederne, og byg projektet

```bash
cargo build --locked
```

## -3- Kør eksemplet

```bash
cargo run --locked
```

Klienten viser `add` værktøjet og rapporterer `Result: 5`. Andre oplysninger om registrering
afhænger af serveren.

Standardendepunktet er `http://127.0.0.1:8000/mcp`. Hvis du vil vælge en anden lokal
server, skal du angive dens URL: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klienten vælger udtrykkeligt registreringstilstanden. SDK'et sender protokolversionen
og klientfunktionerne med i hver anmodning via `_meta`, samt de almindelige
`Mcp-Method` og `Mcp-Name` headere. Der bruges intet initialiseringshåndtryk eller sessions-id
.

## -4- Test eksemplet

```bash
cargo test --locked
```

Testen kører denne klient mod en lokal loopback-testopsætning og kontrollerer de faktiske
anmodningsmetadata og headere, registrering, listevisning og addition.

## Det har du lært

Find og kald værktøjer via tilstandsløs Streamable HTTP.

## Fejlfinding

Hvis klienten ikke kan oprette forbindelse, skal du kontrollere, at den tilhørende server kører på den
URL, der er angivet til klienten, og at porten ikke bruges af en anden proces.

## Test din forståelse

Starter HTTP-klienten serveren? Nej. Start serveren i en separat
terminal, før du kører klienten.

## Opsummering

Klienten finder og kalder en lommeregner-server via HTTP.

## Næste trin

Fortsæt med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
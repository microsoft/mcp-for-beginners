# Rust-klient for Streamable HTTP

Denne leksjonen følger [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en Rust-klient mot en separat lokal kalkulators server.

## Dette vil du lære

Oppdag og kall et MCP-verktøy over Streamable HTTP.

## Forutsetninger

Bruk det offisielle Rust-SDK-et `rmcp` 3.12.1 og en fullstendig klone av repositoriet som inneholder
den tilhørende serveren.
Bruk Rust 1.100.1 (utgave 2024).
Se gjennom [leksjonen om Streamable HTTP](../../../README.md).

## -1- Kjør Streamable HTTP-serveren

Åpne en terminal i klientkatalogen og kjør:

```bash
cd ../calculator-httpserver
cargo run --locked
```

La terminalen med serveren stå åpen. Åpne en annen terminal i denne klientkatalogen
for de neste trinnene.

## -2- Installer avhengighetene og bygg prosjektet

```bash
cargo build --locked
```

## -3- Kjør eksempelet

```bash
cargo run --locked
```

Klienten viser `add` verktøyet og rapporterer `Result: 5`. Andre oppdagelsesdetaljer
avhenger av serveren.

Standardendepunktet er `http://127.0.0.1:8000/mcp`. Hvis du vil velge en annen lokal
server, oppgir du URL-en: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klienten velger eksplisitt oppdagelsesmodus. SDK-et sender protokoll
versjonen og klientfunksjonene i hver forespørsels `_meta`, i tillegg til de vanlige
`Mcp-Method` og `Mcp-Name` -overskriftene. Ingen initialiseringshåndtrykk eller økt-ID
brukes.

## -4- Test eksempelet

```bash
cargo test --locked
```

Testen kjører denne klienten mot et lokalt testoppsett og kontrollerer de faktiske
forespørselsmetadataene og overskriftene, oppdagelsen, oppføringen og addisjonen.

## Dette har du lært

Oppdag og kall verktøy over tilstandsløs Streamable HTTP.

## Feilsøking

Hvis klienten ikke får koblet til, må du kontrollere at den tilhørende serveren kjører på
URL-en som er oppgitt til klienten, og at porten ikke brukes av en annen prosess.

## Test forståelsen din

Starter HTTP-klienten serveren? Nei. Start serveren i en separat
terminal før du kjører klienten.

## Sammendrag

Klienten oppdager og kaller en kalkulators server over HTTP.

## Hva nå?

Fortsett med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
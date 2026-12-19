# Rust-klient for kalkulator

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksemplet bruker den offisielle Rust-SDK-en `rmcp` 3.12.1.

Kjør en klient som starter en lokal Rust-kalkulatorserver.

## Dette lærer du

Finn serveren og kall addisjonsverktøyet via stdio.

## Forutsetninger

Bruk Rust 1.100.1 (utgave 2024). Denne klienten starter
[den første Rust-serveren](../../../01-first-server/solution/rust/README.md) med
`cargo run --quiet --locked`; ingen .NET-installasjon er nødvendig.
Bruk en fullstendig klone av repositoriet, og kjør kommandoene fra denne katalogen.
Se gjennom [den første klientleksjonen](../../README.md).

## -1- Installer avhengighetene og bygg prosjektet

```bash
cargo build --locked
```

## -2- Kjør eksemplet

```bash
cargo run --locked
```

Du trenger ikke å starte serveren selv. Klienten viser `add` verktøyet
og rapporterer `Result: 5`; serverlogger vises også på stderr. Andre detaljer om oppdagelse
avhenger av serveren.

Klienten velger uttrykkelig oppdagelsesmodus i stedet for SDK-ens eldre
initialiseringsmodus. Hver forespørsel inneholder versjonen og klientens funksjoner;
serveren avviser versjoner den ikke støtter.

## -3- Test eksemplet

```bash
cargo test --locked
```

Røyketesten starter denne klienten, som finner den faktiske Rust-serveren og viser
verktøyene og kaller `add`.

## Dette har du lært

Start en server som en underprosess, og bruk oppdagelse, verktøyoppføring og verktøykall
via stdio.

## Feilsøking

Hvis klienten ikke kan starte serveren, må du kontrollere at Rust og Cargo er tilgjengelige
og at løsningen for den første serveren som lenkes til, finnes i klonen av repositoriet.

## Sjekk hva du har forstått

Starter du serveren separat? Nei. Klienten starter den som en underordnet
prosess.

## Sammendrag

Klienten starter en Rust-server og kaller addisjonsverktøyet.

## Neste steg

Fortsett med [leksjonen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
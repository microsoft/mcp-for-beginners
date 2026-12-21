# Rust-klient för kalkylator

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det här exemplet använder det officiella Rust-SDK:t `rmcp` 3.12.1.

Kör en klient som startar en lokal Rust-kalkylatorserver.

## Det här får du lära dig

Hitta servern och anropa dess additionsverktyg via stdio.

## Förkunskaper

Använd Rust 1.100.1 ((utgåva 2024)). Den här klienten startar
[den första Rust-servern](../../../01-first-server/solution/rust/README.md) med
`cargo run --quiet --locked`; ingen .NET-installation behövs.
Använd en fullständig klon av databasen och kör kommandona från den här katalogen.
Läs igenom [den första klientlektionen](../../README.md).

## -1- Installera beroendena och bygg projektet

```bash
cargo build --locked
```

## -2- Kör exemplet

```bash
cargo run --locked
```

Du behöver inte starta servern själv. Klienten listar `add` verktyget
och rapporterar `Result: 5`; serverloggar visas också på stderr. Övriga uppgifter om upptäckten
beror på servern.

Klienten väljer uttryckligen upptäcktsläget i stället för SDK:ts äldre
initieringsläge. Varje begäran innehåller sin version och klientens funktioner;
servern avvisar versioner som inte stöds.

## -3- Testa exemplet

```bash
cargo test --locked
```

Röktestet startar den här klienten, som hittar den verkliga Rust-servern, listar
dess verktyg och anropar `add`.

## Det här har du lärt dig

Starta en server som underordnad process och använd upptäckt, verktygslistning och verktygsanrop
via stdio.

## Felsökning

Om klienten inte kan starta servern kontrollerar du att Rust och Cargo är tillgängliga
och att den länkade lösningen för den första servern finns i din klon av databasen.

## Kontrollera att du förstått

Startar du servern separat? Nej. Klienten startar den som en underordnad
process.

## Sammanfattning

Klienten startar en Rust-server och anropar dess additionsverktyg.

## Nästa steg

Fortsätt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
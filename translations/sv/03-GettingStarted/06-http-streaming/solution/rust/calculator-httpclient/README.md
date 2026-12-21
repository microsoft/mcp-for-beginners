# Rust-klient för Streamable HTTP

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en Rust-klient mot en separat lokal kalkylatorserver.

## Det här får du lära dig

Upptäcka och anropa ett MCP-verktyg via Streamable HTTP.

## Förkunskaper

Använd det officiella Rust SDK `rmcp` 3.12.1 och en fullständig klon av arkivet som innehåller
den närliggande servern.
Använd Rust 1.100.1 (utgåva 2024).
Läs igenom [lektionen om Streamable HTTP](../../../README.md).

## -1- Kör Streamable HTTP-servern

Öppna en terminal i den här klientkatalogen och kör:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Låt serverns terminal vara öppen. Öppna en annan terminal i den här klientkatalogen
för nästa steg.

## -2- Installera beroendena och bygg projektet

```bash
cargo build --locked
```

## -3- Kör exemplet

```bash
cargo run --locked
```

Klienten listar `add` och rapporterar `Result: 5`. Övriga identifieringsuppgifter beror på servern.
Den förvalda slutpunkten är

Om du vill välja en annan lokal `http://127.0.0.1:8000/mcp`server skickar du dess URL:
Klienten väljer uttryckligen identifieringsläge. SDK:t skickar protokollversionen och klientfunktionerna i varje begäran, samt de vanliga `cargo run --locked -- http://127.0.0.1:8001/mcp`.

-rubrikerna. Ingen initieringshandshake eller sessionsidentifierare
används. `_meta`Klienten väljer uttryckligen identifieringsläge. SDK:t skickar protokoll
`Mcp-Method` och klientfunktioner i varje begäran `Mcp-Name` samt standardrubrikerna. Ingen initieringshandshake eller sessionsidentifierare
används.

## -4- Testa exemplet

```bash
cargo test --locked
```

Testet kör den här klienten mot en loopback-fixtur och kontrollerar de faktiska
begärandemetadatan och rubrikerna, identifieringen, listningen och additionen.

## Det här har du lärt dig

Upptäcka och anropa verktyg via tillståndslös Streamable HTTP.

## Felsökning

Om klienten inte kan ansluta kontrollerar du att den närliggande servern körs på den
URL som angetts till klienten och att porten inte används av en annan process.

## Kontrollera att du förstått

Startar HTTP-klienten servern? Nej. Starta servern i en separat
terminal innan du kör klienten.

## Sammanfattning

Klienten upptäcker och anropar en kalkylatorserver via HTTP.

## Nästa steg

Fortsätt med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
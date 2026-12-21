# Rust-server för Streamable HTTP

Den här lektionen följer [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal Rust-kalkylatorserver via Streamable HTTP.

## Det här får du lära dig

Tillhandahåll och testa ett additionsverktyg via HTTP.

## Förkunskaper

Använd det officiella Rust SDK:t `rmcp` och Node.js för Inspector.
Använd Rust 1.100.1 (edition 2024).
Kör kommandona nedan från den här katalogen.
Läs igenom [lektionen om Streamable HTTP](../../../README.md).

## -1- Installera beroendena och bygg projektet

```bash
cargo build --locked
```

## -2- Kör exemplet

```bash
cargo run --locked
```

Servern lyssnar på `http://127.0.0.1:8000` och tillhandahåller MCP via Streamable HTTP
på `/mcp`. Förbered den källbyggda Inspector 2.18.0 CLI enligt beskrivningen i
[instruktionerna för den första servern](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
och testa den i modernt protokolläge:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Verktygsanropet returnerar text `6` med `isError: false`I PowerShell använder du
`$env:INSPECTOR_CLI` i stället för `"$INSPECTOR_CLI"` och ersätter varje avslutande
`\` med en bakaccent.

Det här är ett lokalt, oautentiserat inlärningsexempel, inte en produktionsdriftsättning.
Den binder endast till loopback och kontrollerar `Host` -headern. Webbläsarförfrågningar med en
`Origin` -header avvisas; kommandoradsklienter utan `Origin` tillåts.

Varje begäran innehåller sin egen protokollkontext i `_meta` och standard-
`Mcp-Method` -headern (`Mcp-Name` för verktygsanrop). Servern använder tillståndslösa
svar, inte en initieringshandshake, sessions-ID:n eller en GET-händelseström.

## -3- Testa exemplet

```bash
cargo test --locked
```

Tester binder till en oanvänd loopback-port och testar upptäckt, listning och addition
med den officiella Rust-klienten och råa HTTP-förfrågningar. De kontrollerar resultattyper,
cachehintar för listor, versioner som inte stöds, avvisade webbläsarursprung och värdar,
samt avsaknaden av ett sessions-ID och en GET-slutpunkt.

## Vad du har lärt dig

Tillhandahåll ett kalkylatorverktyg via tillståndslös Streamable HTTP med kontext per begäran.

## Felsökning

Om Inspector inte kan ansluta kontrollerar du att servern körs på port 8000 och
att ingen annan process använder porten.

## Kontrollera dina kunskaper

Är loopback-servern en produktionsdriftsättning? Nej. Den autentiserar inte
anropare och är avsedd för lokal inlärning.

## Sammanfattning

Servern exponerar ett lokalt, oautentiserat additionsverktyg via HTTP.

## Nästa steg

Fortsätt med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
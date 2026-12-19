# Rust-server for Streamable HTTP

Denne leksjonen tar utgangspunkt i [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal Rust-kalkulators server over Streamable HTTP.

## Dette lærer du

Tilby og test et addisjonsverktøy over HTTP.

## Forutsetninger

Bruk det offisielle Rust SDK-et `rmcp` og Node.js for Inspector.
Bruk Rust 1.100.1 (utgave 2024).
Kjør kommandoene nedenfor fra denne katalogen.
Se gjennom [leksjonen om Streamable HTTP](../../../README.md).

## -1- Installer avhengighetene og bygg prosjektet

```bash
cargo build --locked
```

## -2- Kjør eksempelet

```bash
cargo run --locked
```

Serveren lytter på `http://127.0.0.1:8000` og tilbyr MCP over Streamable HTTP
på `/mcp`. Klargjør den CLI-en for Inspector 2.18.0 som er bygget fra kildekoden, som beskrevet i
[den første serverveiledningen](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
og test den deretter i moderne protokollmodus:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Verktøykallet returnerer tekst `6` med `isError: false`. I PowerShell bruker du
`$env:INSPECTOR_CLI` i stedet for `"$INSPECTOR_CLI"` og erstatter hver avsluttende
`\` med en gravis.

Dette er et lokalt læringseksempel uten autentisering, ikke en produksjonsdistribusjon.
Den lytter bare på loopback og kontrollerer `Host` -headeren. Nettleserforespørsler med en
`Origin` -header avvises; kommandolinjeklienter uten `Origin` godtas.

Hver forespørsel har sin egen protokollkontekst i `_meta` og standard
`Mcp-Method` -headeren (`Mcp-Name` for verktøykall). Serveren bruker tilstandsløse
svar, ikke et initialiseringshåndtrykk, økt-ID-er eller en GET-hendelsesstrøm.

## -3- Test eksempelet

```bash
cargo test --locked
```

Testene binder til en ubrukt loopback-port og tester oppdagelse, oppføring og addisjon
med den offisielle Rust-klienten og rå HTTP-forespørsler. De kontrollerer resultattyper,
hurtigbufferhint for oppføringer, versjoner som ikke støttes, avviste nettleseropprinnelser og verter,
samt at det ikke finnes noen økt-ID eller GET-endepunkt.

## Dette har du lært

Tilby et kalkulatorverktøy over tilstandsløs Streamable HTTP med kontekst per forespørsel.

## Feilsøking

Hvis Inspector ikke kan koble til, må du kontrollere at serveren kjører på port 8000, og
at ingen andre prosesser bruker porten.

## Sjekk forståelsen din

Er loopback-serveren en produksjonsdistribusjon? Nei. Den autentiserer ikke
klienter og er ment for lokal læring.

## Sammendrag

Serveren tilbyr et lokalt addisjonsverktøy over HTTP uten autentisering.

## Hva nå?

Fortsett med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
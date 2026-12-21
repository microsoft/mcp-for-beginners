# Rust-server med Streamable HTTP

Denne lektion følger [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en lokal Rust-regneserver over Streamable HTTP.

## Det lærer du

Server og test et værktøj til addition over HTTP.

## Forudsætninger

Brug det officielle Rust-SDK `rmcp` og Node.js til Inspector.
Brug Rust 1.100.1 (edition 2024).
Kør kommandoerne nedenfor fra denne mappe.
Gennemgå [Lektionen om Streamable HTTP](../../../README.md).

## -1- Installer afhængighederne, og byg projektet

```bash
cargo build --locked
```

## -2- Kør eksemplet

```bash
cargo run --locked
```

Serveren lytter på `http://127.0.0.1:8000` og leverer MCP over Streamable HTTP
på `/mcp`. Klargør den kildebyggede Inspector 2.18.0 CLI som beskrevet i
[instruktionerne til den første server](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
og test det derefter i moderne protokoltilstand:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Værktøjskaldet returnerer tekst `6` med `isError: false`I PowerShell skal du bruge
`$env:INSPECTOR_CLI` i stedet for `"$INSPECTOR_CLI"` og erstatte hver afsluttende
`\` med en backtick.

Dette er et lokalt læringseksempel uden autentificering, ikke en produktionsinstallation.
Den bindes kun til loopback og kontrollerer `Host` Browseranmodninger med en
`Origin` header afvises; kommandolinjeklienter uden `Origin` tillades.

Hver anmodning indeholder sin egen protokolkontekst i `_meta` og standard-
`Mcp-Method` headeren (`Mcp-Name` ved værktøjskald). Serveren bruger tilstandsløse
svar, ikke et initialiseringshandshake, sessions-id'er eller en GET-hændelsesstrøm.

## -3- Test eksemplet

```bash
cargo test --locked
```

Testene binder en ubrugt loopback-port og afprøver discovery, listing og addition
med den officielle Rust-klient og rå HTTP-anmodninger. De kontrollerer resultattype,
cachehint for lister, ikke-understøttede versioner, afviste browseroprindelser og værter,
samt fraværet af et sessions-id og et GET-endpoint.

## Det har du lært

Server et regneværktøj over tilstandsløs Streamable HTTP med kontekst pr. anmodning.

## Fejlfinding

Hvis Inspector ikke kan oprette forbindelse, skal du kontrollere, at serveren kører på port 8000, og
at ingen anden proces bruger porten.

## Test din forståelse

Er loopback-serveren en produktionsinstallation? Nej. Den autentificerer ikke
kaldere og er beregnet til lokal læring.

## Opsummering

Serveren eksponerer et lokalt, ikke-autentificeret additionsværktøj over HTTP.

## Hvad nu?

Fortsæt med [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
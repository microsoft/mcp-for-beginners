# Håndterere for verktøy på lavt nivå

Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal server med et typet verktøyregister og forespørselshåndterere på lavt nivå.

## Dette lærer du

List opp verktøy og valider argumentene deres før du kaller en behandler.

## Forutsetninger

Bruk Node.js 26.14.0 LTS og modular SDK 2.4.0. Dette eksemplet bruker et typet
verktøyregister og installerer behandlere på lavt nivå for strengmetodene `tools/list`
og `tools/call` via `McpServer.server`. Zod validerer argumentene før
tilbakekallene kjøres; SDK-en legger til det moderne forespørsels- og svaromslaget.
Se gjennom [den avanserte serverleksjonen](../../README.md) først.

## Installer, bygg og kjør

Fra denne katalogen:

```sh
npm ci
npm run build
npm start
```

Serveren skriver oppstartsdiagnostikk til stderr og venter på JSON-RPC på
stdin. At det er stille på stdout betyr ikke at noe har gått galt. Stopp den med **Ctrl+C**.

## Test

```sh
npm test
```

Testen bygger eksemplet, kontrollerer aritmetiske tilbakekall og JSON-skjemaer,
og kaller begge verktøyene via den offisielle SDK-klienten som er låst til `2026-07-28`.

Med Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Listen inneholder `add` og `subtract`, som hver krever numeriske `a` og `b`.
Kallet returnerer et tekstresultat som inneholder svaret fra tilbakekallet `3`.
Verktøyresultatet inkluderer også de angitte argumentene; bruk ikke-sensitive
verdier når du prøver eksemplet.

Bruk `--tool-name add2` for å prøve et ukjent verktøy, eller `--tool-arg a=1 c=2`
for å utelate obligatoriske `b`. Inspector kan avvise ukjente navn før videresending;
et direkte kall når serverens `isError: true` resultat. Ugyldige
argumenter gir en verktøyfeil med Zod-diagnostikken, ikke et vellykket
aritmetisk resultat.

Se [den delte protokolltesten](../../../tests/javascript/README.md) for
råkontroller av ledningen og Inspectors reservealternativ fra den offisielle kilden når et register
ikke inneholder den låste utgaven.

## Feilsøking

Hvis en kommando ikke finner en bygget fil eller pakke, kjør `npm ci` og
`npm run build` i denne katalogen før du prøver på nytt.

## Sjekk hva du har forstått

Hva skjer når en anroper utelater et obligatorisk argument? Validatoren rapporterer
en verktøyfeil i stedet for å returnere et aritmetisk resultat.

## Oppsummering

Registeret beskriver verktøy og validerer argumentene deres før videresending.

## Hva nå?

Gå tilbake til [den avanserte serverleksjonen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
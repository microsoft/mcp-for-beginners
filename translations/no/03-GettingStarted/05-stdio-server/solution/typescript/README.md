# TypeScript-server for stdio

Denne leksjonen følger [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en lokal MCP-server som kommuniserer via standard inn- og utdata.
Vertssystemet starter serveren som en underprosess og utveksler strukturerte JSON-RPC
forespørsler og svar gjennom disse strømmene.

## Dette lærer du

Finn og kall verktøy ved hjelp av stdio-transporten.

## Forutsetninger

Bruk Node.js 26.14.0 LTS og den modulære SDK-en 2.4.0.
Dette eksemplet følger [stdio-leksjonen](../../README.md).

## Konfigurer og kjør

Fra denne katalogen:

```sh
npm ci
npm run build
npm run inspector
```

Velg den moderne protokollgenerasjonen i Inspector. For en kontroll som bare bruker CLI:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Verktøylisten inneholder `add`, `multiply`, `get_greeting`, og `get_server_info`.
For eksempel, `add` med `a` satt til `2` og `b` satt til `3` returnerer
`2 + 3 = 5`.

Hvis pakkeregisteret ditt ikke finner Inspector 2.18.0, kan du bruke
[instruksjonene for å bygge fra kildekoden](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
som et alternativ som bare bruker CLI.

Kall `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, og `get_server_info()`.
`serveStdio(createServer)` håndterer oppdagelse og moderne forespørselskonvolutter
(informasjonen som følger med hver forespørsel). SDK-en legger til felt for wire-protokollen `resultType`
og hurtigbufferfelter for å beskrive hvor fullstendige svarene er og om de kan gjenbrukes; kallere
initialiserer ikke en MCP-økt. Oppstartsdiagnostikk sendes til stderr, aldri stdout.

`npm start` venter på JSON-RPC-inndata og åpner ikke en HTTP-port. En vert
starter vanligvis denne prosessen selv. Bruk en vert som støtter `2026-07-28`
oppdagelse, og lås denne versjonen i stedet for å anta SDK-ens standardverdi.

## Feilsøking

Hvis Inspector ikke kan starte serveren, må du kontrollere at `npm ci` og `npm run build`
er fullført i denne katalogen før du prøver på nytt.

## Test forståelsen din

Åpner `npm start` en HTTP-port? Nei. Serveren venter på stdio-meldinger.

## Oppsummering

En MCP-vert starter serveren som en underprosess og utveksler meldinger via stdio.

## Neste steg

Fortsett med [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Praktisk TypeScript-server

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk Node.js `26.14.0`, `@modelcontextprotocol/server` `2.4.0`og Zod
`4.6.7`. Dette er ett alternativ i den
[praktiske implementeringsleksjonen](../../README.md), beregnet til 60–120
minutter, ekskludert oppsett og nedlastinger. Ha grunnleggende kjennskap til TypeScript og MCP-verktøy.
Du skal bygge og kjøre serveren, prøve det typede verktøyet og ressursen, og
finne ut hvilke svar som er simulert.
SDK-et er biblioteket som brukes til å bygge serveren. En ressursmal definerer
adresser med en variabel del, og validering kontrollerer typene til verktøyargumentene.
Overvåkingshendelser er meldinger programmet sender ut for å registrere hva som skjedde.

[src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts) viser registrering av typede verktøy, validering,
overvåkingshendelser og `test://{query}` ressursmalen. Fullføring og `demo-model`
søkeresultater er simulert; ingen leverandørlegitimasjon er
påkrevd. Alternativer for fullføring utgjør ikke en reell implementering av strømming eller
modellgenerering.

## Installer, bygg og kjør

Fra denne katalogen:

```powershell
npm ci
npm run build
npm start
```

Serveren venter på en klient via standard inn/utdata (stdio). Den bruker
`serveStdio` for å starte gjeldende protokoll og avvise eldre tilkoblings
håndtrykk. Logger sendes til standard feil (stderr), ikke standard utdata (stdout),
som overfører protokollmeldinger.
Trykk Ctrl+C for å stoppe den. Hvis du vil prøve den uten Inspector, stopper du den og kjører
de delte testene nedenfor; de starter sin egen server.

## Test begge Node-implementasjonene

Den delte testpakken ligger i
[../javascript/protocol.test.mjs](../../../../../04-PracticalImplementation/samples/javascript/protocol.test.mjs).
Installer også klientavhengigheten:

```powershell
Push-Location ..\javascript
npm ci
Pop-Location
npm ci
npm run build
npm test
```

Oppdagelse gjør det mulig for en klient å finne ut hva serveren støtter. De fire kontrollene starter
begge serverne og dekker oppdagelse, verktøy- og ressursoperasjoner, ugyldige modeller
og versjoner som ikke støttes. De undersøker også
resultat- og hurtigbuffermetadata: hurtigbuffermetadata beskriver om et resultat kan
lagres og brukes på nytt.
Forvent fire beståtte tester og ingen feil. Hvis en avhengighet mangler, kontroller at
den `npm ci` ble installert i begge katalogene. Hvis byggingen mangler, kjør
`npm run build` på nytt i denne katalogen.

## Undersøk den kompilerte serveren

Følg [oppsettet for Inspector CLI](../../README.md#inspector-cli-setup) først:

```powershell
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node build\index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Eksempelet har ingen HTTP-lytter eller OAuth-implementering. OAuth er et
rammeverk for å gi tilgang til tjenester. Ikke eksponer denne delprosesstransporten
som en ekstern tjeneste uten autentisering.

## Kontroller og fortsett

Finn den typede `completion` registreringen i [src/index.ts](../../../../../04-PracticalImplementation/samples/typescript/src/index.ts).
Hva returnerer den uten å kontakte en modell?

Serveren bruker registrering av typede verktøy og validerer inndata. Resultatene fra fullføring
og ressursen er simulert; ingen leverandør kontaktes. Gå tilbake til
[leksjonsøvelsen](../../README.md#exercise) eller prøv
[paginering.](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
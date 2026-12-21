# JavaScript-praktisk server

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk Node.js `26.14.0`, `@modelcontextprotocol/server` og testklient `2.4.0`,
og Zod `4.6.7`. Dette er ett alternativ i
[leksjonen om praktisk implementering](../../README.md), anslått til 60–120
minutter, utenom oppsett og nedlastinger. Ha grunnleggende kjennskap til JavaScript og MCP-verktøy.
Du kjører serveren, prøver et verktøy og en ressurs og finner ut hvilke
svar som er simulert.
SDK-en er biblioteket som brukes til å bygge serveren. En ressursmal definerer
adresser med en variabel del; skjemavalidering kontrollerer at argumentene til verktøyet
har forventet struktur. En overvåkingshendelse er en melding programmet sender ut
for å registrere hva som skjedde.

[index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js) viser et fullføringsverktøy, en malbasert
`search://{query}` ressurs, skjemavalidering og lokale overvåkingshendelser.
Modellidentifikatoren er `demo-model`: svar, tokenantall og forsinkelser er
simulert. Ingen AI- eller søkeleverandør kontaktes, og dette er ikke et eksempel på strømmende
generering. Token er tekstbiter som brukes av en modell; tokenantallet i dette eksemplet
er simulert, ikke målinger av modellbruk.

## Installer og kjør

Fra denne katalogen:

```powershell
npm ci
npm start
```

Serveren venter på en klient via standard inndata/utdata (stdio). Ikke skriv
skallkommandoer inn i den. Logger sendes til standardfeil (stderr); standardutdata
(stdout) er reservert for MCP-meldinger.
Trykk Ctrl+C for å stoppe serveren. Hvis du vil prøve den uten Inspector, stopper du den
og kjører den delte testpakken nedenfor; pakken starter sin egen server.

Implementasjonen bruker SDK-ens `registerTool` og `registerResource`
metoder. `serveStdio` starter kommunikasjonen med den gjeldende protokollen og
avviser eldre tilkoblingsåpninger. En liste over støttede versjoner alene
velger ikke hvordan meldinger sendes.

## Kjør de delte protokolltestene

Pakken starter både denne serveren og TypeScript-varianten som er bygget:

```powershell
npm ci
Push-Location ..\typescript
npm ci
npm run build
Pop-Location
npm test
```

Oppdagelse lar en klient finne ut hva serveren støtter. De fire testene
prøver faktisk oppdagelse, fullføringsverktøyet, ugyldig modell
inndata, ressursmaler og lesinger, konsistent verktøyoppføring, forespørsels- og
hurtigbufferens metadata, versjoner som ikke støttes, og fravær av eldre håndtrykk. Hurtigbufferens
metadata beskriver om et resultat kan lagres og brukes på nytt.
De bruker den ekte offisielle SDK-en og rå stdio-meldinger, ikke en simulert protokoll.
Forvent fire beståtte tester og ingen feil. Hvis `npm ci` mislykkes, kontroller Node-
versjonen og tilkoblingen til pakkeregisteret. Hvis pakken ikke finner
TypeScript-bygget, gjentar du installasjons- og byggeinstruksjonene før du kjører `npm test`.

## Undersøk serveren

Følg først [oppsettet av Inspector CLI](../../README.md#inspector-cli-setup) .
Fra denne katalogen:

```powershell
node $env:INSPECTOR_CLI node index.js `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI node index.js `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Inspector-kommandoer som kjøres ad hoc, bruker ellers som standard den eldre protokollperioden.
Dette eksemplet har ingen ekstern lytter eller OAuth-implementering. OAuth er et
rammeverk for å gi tilgang til tjenester; her er tillitsgrensen den
lokale prosessen som starter serveren.

## Kontroller og fortsett

Finn `completion` registreringen i [index.js](../../../../../04-PracticalImplementation/samples/javascript/index.js). Hva
returnerer den uten å kontakte en modell?

Serveren validerer verktøyinndata og tilbyr en ressursmal; både fullførings- og
søkeresultatene er simulert. Gå tilbake til
[leksjonsoppgaven](../../README.md#exercise) eller prøv
[paginering](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
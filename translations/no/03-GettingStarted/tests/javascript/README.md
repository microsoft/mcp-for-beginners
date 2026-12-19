# Protokollkontroller for JavaScript og TypeScript

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Dette lærer du

Bruk denne valgfrie referansen på mellomnivå sammen med
[Testing og feilsøking](../../08-testing/README.md).
Den inngår i leksjonens anslag på 45–90 minutter, oppsett ikke medregnet.
Kjør eksempeltestene, og kontroller deretter om serverne svarer riktig
til en ekte MCP-klient.

## Forkunnskaper

Fullfør [Den første TypeScript-serveren](../../01-first-server/solution/typescript/README.md).
Se
[Grunnleggende konsepter](../../../01-CoreConcepts/README.md).
Bruk Node.js 26.14.0 LTS og npm. Kommandoene nedenfor bruker Bash (Git Bash på
Windows) fra roten av repositoriet. Les [Modul 02](../../../02-Security/README.md)
før du arbeider med autentiseringseksemplene. Testene krever ikke ekte legitimasjon.

## Slik fungerer kontrollene

Hvert eksempel har sine egne avhengigheter. Den delte kjøreren importerer SDK 2.4.0
fra first-server-eksemplet i stedet for å installere en ekstra kopi. Node
adapteren er 2.1.2; eksempler som bruker MCP Apps-utvidelsen, låser versjonen til 2.0.4.

## Trinn 1: Installer og bygg

Installer de nøyaktige pakkene fra hver lockfile før du bygger. Foreldremappen
[MCP Apps](../../15-mcp-apps/README.md) starteren bygger `my-app` også, så begge
må ha pakkene sine først. Kjør denne blokken i Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Trinn 2: Test de enkelte eksemplene

Kjør eksemplenes egne tester fra roten av repositoriet:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Trinn 3: Test serverne sammen

Kjør den delte protokolltestpakken én gang fra roten av repositoriet:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Se etter null feil i Nodes endelige testsammendrag. Hvis kjøreren rapporterer
en manglende SDK-pakke eller `build/index.js`, kontroller hvilket eksempel feilen
navngir. Fullfør begge løkkene i trinn 1 før du kjører trinn 3 på nytt.

Kjøreren starter ni servere som bruker standard inndata og utdata (stdio),
tre HTTP-mål og en testvert for MCP Apps. Klientene bruker
`2026-07-28` revisjonen uten å falle tilbake til en eldre versjon. De finner
funksjoner, viser og kaller verktøy og leser ressurser, maler og ledetekster
der det er tilgjengelig. Andre kontroller inspiserer meldingene direkte: for eksempel
returnerer en versjon som ikke støttes `-32022` og returneres for en ressurs som mangler `-32602`.

Den samme testpakken transpilerer og kjører den faktiske frittstående
`02-client/client_example_typescript.ts`i tillegg til å kjøre den bygde grunnleggende
klienten.

HTTP-kontrollene dekker rutingsheadere, lokale Host- og Origin-kontroller,
autentiseringsfeil og tokenkontrollene fra
[Enkel autentisering](../../11-simple-auth/README.md):
omfang, bruker, utsteder, målgruppe og utløp. De kontrollerer også
at protokollens sesjonsheadere mangler, og bekrefter at det ikke finnes noen frittstående
GET-strøm.
JWT-øvelsen bruker filnavn som er angitt eksplisitt, ikke tilkoblingstilstand.
Det frittstående JWT-laboratoriet er en øvelse i tokensignering, ikke en MCP-server.

Modellklienttestene simulerer leverandøren mens den ekte MCP-serveren kjører.
Det kreves ingen skylegitimasjon, utrulling eller betalingstjenester.
Nettleservisning, direkte kall til leverandører, eksterne redigeringsintegrasjoner og
container/skyutrulling krever separat verifisering.

## Inspector

Bruk Inspector 2.18.0 med `--protocol-era modern`. Hvis et pakkeregister returnerer 404
for denne versjonen, bygg den
[offisielle utgaven](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
i stedet for å bytte den ut med en eldre pakke. SDK-tester er ikke Inspector-kjøringer.

Inspector forenkler utdataene som vises. De delte testene kontrollerer også
felter i de opprinnelige protokollmeldingene.

## Sjekk hva du har forstått

Betyr en bestått modellklienttest at den aktive leverandøren din er konfigurert?
Nei. Modellsvarene er simulert; klienten kaller fortsatt en ekte lokal
MCP-server.

## Oppsummering og neste steg

De fokuserte testene kontrollerer enkelte eksempler. Den delte testpakken kontrollerer
meldingene som klienter og servere utveksler. Gå tilbake til
[Testing og feilsøking](../../08-testing/README.md) for å planlegge din egen test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
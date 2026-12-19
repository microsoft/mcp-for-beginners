# Kjøre dette eksempelet

Denne leksjonen er rettet mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Denne klienten bruker en stor språkmodell (LLM) fra en leverandør: den lister opp
verktøyene til MCP-serveren, sender dem til modellen og kaller verktøyet modellen velger.

## Dette lærer du

Send MCP-verktøydefinisjoner til en modell, og kjør verktøyet den velger.

## Forutsetninger

Du trenger [Node.js](https://nodejs.org/) 26.14.0 LTS og en modelldistribusjon i
Microsoft Foundry (Azure OpenAI). Bruk en støttet LTS-versjon av Node.js.
Kjør kommandoene nedenfor fra denne katalogen. Forespørsler til leverandøren kan medføre kostnader.

## -1- Installer avhengighetene

```bash
npm ci
```

## -2- Konfigurer Microsoft Foundry

For en frakoblet test, kjør `npm test`. Den bygger eksempelet, etterligner modellens
endepunkt på localhost og tester godkjenning og avslag uten interaktiv inndata. Dette
bekrefter ikke at en aktiv Microsoft Foundry-distribusjon fungerer.

Distribuer en aktiv modell, for eksempel `gpt-5.1` i Microsoft Foundry, og angi deretter:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

I PowerShell angir du de samme verdiene med:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Erstatt plassholderne med dine egne verdier. `AZURE_OPENAI_DEPLOYMENT` er
distribusjonsnavnet, som kan være forskjellig fra modellnavnet. Ikke sjekk inn nøkler.
Leverandøren mottar ledeteksten og verktøybeskrivelsene. Bruk eksempler uten
sensitive opplysninger, og gå gjennom leverandørens retningslinjer for datahåndtering.

## -3- Bygg eksempelet

```bash
npm run build
```

## -4- Kjør klienten

```sh
npm run client
```

Klienten starter serveren (`build/index.js`) via standard inn
og ut (stdio) og avsluttes når den er ferdig. Du bør se et resultat som ligner på dette:
Hvis modellen velger et verktøy, bør du kontrollere navnet og argumentene og skrive inn `y` for å
godkjenne det. Et avslag eller ikke-interaktiv inndata fører til at handlingen avvises. Modellen kan
svare uten å velge et verktøy.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Dette eksempelet skriver ut verktøyresultatet, men sender ikke resultatet tilbake til
modellen for et endelig svar. Loggene inneholder verktøyargumenter og resultater, så bruk
inndata uten sensitive opplysninger, og gå gjennom loggene før du deler dem.

## Feilsøking

Hvis klienten melder at `AZURE_OPENAI_ENDPOINT` og
`AZURE_OPENAI_API_KEY` må angis, angir du begge i terminalen der du kjører
klienten. Hvis distribusjonen ikke blir funnet, kontroller endepunktet og
`AZURE_OPENAI_DEPLOYMENT` opp mot Foundry-distribusjonen din.

## Sjekk hva du har lært

Beviser den frakoblede testen at Foundry-distribusjonen din fungerer? Nei. Den etterligner
modellens endepunkt og kontrollerer ikke skyautorisasjon.

## Sammendrag

Modellen velger et verktøy, og MCP-klienten kjører det.

## Hva nå

Fortsett med [ved å bruke en server i VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
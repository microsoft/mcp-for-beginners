# Lab 2: Koble en nettleseragent til moderne MCP-verktøy

Bygg en nettleserautomatiseringsagent som oppdager verktøy og navigerer på en side med
Playwright, og som eventuelt sender verktøyresultater til en Microsoft Foundry-modell.
Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nivå:** Middels. **Tid:** 45–90 minutter, oppsett, nedlastinger
og klargjøring av skyressurser ikke medregnet.

## Læringsmål

- Skille mellom agentverten, MCP-klienten, serveren og API-et til modelltilbyderen.
- Oppdage serverfunksjoner uten den eldre initialiseringshåndtrykkvekslingen.
- Navigere på en side og hente ut synlig innhold med en ekte headless-nettleser.
- Konvertere typede MCP-verktøyskjemaer og resultater til meldinger for modelltilbyderen.
- Begrense tillatelser, kostnader og løkker for verktøykall.

## Forutsetninger

Fullfør [Lab 1](../lab1/README.md), og installer deretter CPython **3.13.17**.
Eksempelkoden låser versjonen av MCP SDK til **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
og eventuelt debugpy **1.8.22**. Installeringskommandoer, begge transportene og testene
finnes i det [kjørbare eksempelet](code/README.md).

## Slik fungerer nettleserverktøyet

En [nettleserserver](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) bruker Python SDK og pakker inn
Playwrights Chromium-API. Playwright styrer en nettleser fra Python. Serverens
eneste verktøy, `inspect_lesson_page`, laster inn en medfølgende side
gjennom Playwrights forespørselsavskjæring; alle andre nettleserforespørsler
avbrytes. Ingen konto, nettskraping, filopplasting eller endring av ekte nettsteder
er nødvendig. Dette er en bevisst avgrenset nettleseradapter, ikke en erstatning
for alle verktøyene i det eksterne Playwright MCP-prosjektet.

## Kjør og undersøk agenten

1. Følg [oppsettet for eksempelet](code/README.md#install-and-run) og kjør `agent.py`
   uten `--model`.
2. Finn `MCP 2026-07-28` og `"resultType": "complete"` i utdataene.
   Det strukturerte resultatet har tittelen `MCP browser lesson` og tre
   overskrifter: `Browser automation with MCP`, `Discover`, og `Inspect`.
3. Sammenlign den returnerte teksten med [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Endre
   teksten i din lokale kopi, kjør agenten på nytt, og se hvordan utdataene endres.
   Gjenopprett den opprinnelige teksten etterpå.

Åpne [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Tilkoblingen låser versjonen til
`mode="2026-07-28"` og sender `client.session.send_discover("2026-07-28")`
eksplisitt, validerer deretter svaret og tar det i bruk. Et bufret eller syntetisk
oppdagelsesresultat er ikke tilstrekkelig bevis på et svar fra serveren.
SDK-et stempler hver forespørsel med protokollversjonen og klientfunksjonene;
det finnes ikke noe initialiseringshåndtrykk eller noen implisitt protokolløkt.

Modellintegrasjonen lister opp verktøyene og sender hvert `input_schema` til leverandøren,
registrerer assistentens verktøykall-ID-er, kaller det valgte verktøyet og returnerer deretter det
fullstendige strukturerte resultatet i en tilhørende verktøymelding. Ukjente verktøy og
feilformaterte argumenter gir en eksplisitt feil. Åtte modellrunder begrenser løkken.

## Koble til en modell eller visuell vert

Den [valgfrie modellbanen](code/README.md#optional-microsoft-foundry-inference)
bruker API-et til Azure OpenAI i Microsoft Foundry Models. `/openai/v1/` Oppgi ditt
eget distribusjonsnavn via `AZURE_OPENAI_DEPLOYMENT`. Hvis du kjører med `--model`
, samtykker du til inferenskostnader; standardkjøringen gjør ikke det.

For en visuell skrivebordsvert starter du `browser_server.py http` og legger til en tilpasset
Streamable HTTP-server på `http://127.0.0.1:3001/mcp`. Bruk
[Inspector 2.18.0](../inspector/README.md) eller en Toolkit-versjon som støtter
den gjeldende protokollen. Ikke velg alle verktøyene fra en ekstern katalog bare
for å få tilkoblingen til å fungere. Bekreft at verktøyene oppdages, og aktiver bare verktøyet du trenger
til denne øvelsen.

Hvis verten fortsatt sender `initialize`, beviser den ikke at denne laben bruker den gjeldende
protokollbanen. Bruk den fastlåste Python-klienten i stedet for å nedgradere i det stille.
Eksternt driftede Foundry-agenter har ikke tilgang til dette loopback-endepunktet.

## Test og reflekter

Bruk den [fullstendige testkommandoen](../README.md#install-and-test-the-complete-module).
fra modulmappen. Nettlesertesten kjører ekte Chromium på den medfølgende testfilen; leverandørtestene
bruker den faktiske OpenAI SDK-en med typede HTTP-svar og ekte MCP-verktøyruting.
Ingen skylegitimasjon brukes.

Forklar hvilken grense som hindrer sideinnhold i å bli instruksjoner,
hvorfor dette verktøyet ikke har en vilkårlig URL-parameter, og hvordan
`resultType`/`structuredContent` feltene skiller seg fra leverandørens chatmeldinger.

**Kontroll:** Modellen mottar sidetekst som ikke-klarerte verktøydata, mens
serveren begrenser navigeringen til den medfølgende siden. MCP-resultatet beskriver
verktøykallet; leverandørmeldingene inneholder samtalen og verktøysvaret.
Modellinstruksjoner alene utgjør ikke en håndhevingsgrense.

Hvis Chromium mangler, kjører du nettleserens installeringskommando på nytt i eksempelets
miljø. Se
[feilsøking for eksempelet](code/README.md#troubleshooting).

Du oppdaget en server og undersøkte en avgrenset side. Gå tilbake til
den [forrige leksjonen: Lab 1](../lab1/README.md), eller fortsett til
[Lab 3: Bygg og feilsøk en værserver](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
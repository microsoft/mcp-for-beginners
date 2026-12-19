# Kasusstudie: Azure AI Travel Agents

## Oversikt

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
er en referanseapplikasjon med flere agenter. Orkestratoren tolker en reiseforespørsel
og kaller spesialiserte verktøy gjennom MCP-klienter. MCP standardiserer disse
verktøyinteraksjonene; det orkestrerer ikke agenter eller lagrer samtaler i seg selv.

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Tid:** 20–40 minutter, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [dokumentasjonskasuset](./docs-mcp/README.md)
først. Denne undersøkelsen krever en nettleser og den lenkede kildekoden; det er valgfritt
å kjøre applikasjonen.

En *orkestrator* er applikasjonskode som koordinerer trinn. En MCP-klient
kobler applikasjonen til en server som tilbyr operasjoner kalt verktøy.

Denne beskrivelsen følger den opprinnelige
[README-filen ved revisjon c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
gjennomgått 3. desember 2026. Kompatibiliteten til den eksterne applikasjonen med
MCP 2026-07-28 er ikke verifisert her. En arkitekturbeskrivelse er ikke bevis på
protokollstøtte eller produksjonsklarhet.

## Læringsmål

- Skill mellom applikasjonsorkestrering og tilgang til MCP-verktøy.
- Følg en brukerforespørsel gjennom spesialiserte tjenester og tilbake til brukergrensesnittet.
- Sammenlign orkestreringsrammeverk samtidig som grensen mot verktøyene holdes konsekvent.
- Identifiser hvor utrulling, identitet, modellinferens og observerbarhet hører hjemme.

## Arkitektur

![Brukergrensesnitt for reiseapplikasjonen, orkestratorer og uavhengig driftede MCP-verktøyservere](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Den opprinnelige applikasjonen dokumenterer tre frittstående alternativer for orkestrering:
**LangChain.js**, **LlamaIndex.TS**, og **Microsoft Agent Framework**. Hver
orkestrator koordinerer agenter og MCP-klienter. MCP-serverne er implementert
uavhengig av hverandre i Python, Node.js, Java og .NET.

Agentenes dokumenterte ansvarsområder er:

| Komponent | Ansvar |
|---|---|
| Forståelse av kundeforespørsler | Hent ut reisepreferanser fra brukerens forespørsel. |
| Anbefaling av reisemål | Foreslå reisemål basert på disse preferansene. |
| Reiseplanlegging | Sett sammen en reiserute og en reiseplan. |
| Echo Ping | Gi et lite MCP-servereksempel for tilkoblingstester. |

Containere støtter utrulling til Azure Container Apps. Den opprinnelige README-filen
beskriver også instrumentering med OpenTelemetry og Aspire Dashboard. Orkestratoren,
modelltilbyderen og MCP-serverne er separate ansvarsområder: Hvis du endrer et
modellendepunkt, trenger du ikke å endre inndataskjemaet til et verktøy.

Ikke anta at alle utrullinger inkluderer Azure AI Search, at en MCP-server
styrer samtalen, eller at identitetskontroller er aktivert bare
fordi applikasjonen kjører i Azure. Undersøk den valgte varianten
fra den opprinnelige applikasjonen og utrullingskonfigurasjonen for å avklare dette.

## Følg en reiseforespørsel

Se for deg forespørselen: «Planlegg et tredagers besøk i Paris med museer og kollektivtransport.»
»

1. Brukergrensesnittet sender forespørselen til den valgte applikasjonsorkestratoren.
2. Komponenten for forståelse av forespørsler henter ut reisemål, varighet og
   preferanser. Vertsapplikasjonen beholder eventuell samtaletilstand den trenger.
3. Orkestratoren bruker MCP-klienter til å kalle de aktuelle verktøyene for reisemål og
   reiseplan. Hver server validerer argumentene til verktøyene uavhengig av de andre.
4. Orkestratoren kombinerer resultatene fra verktøyene med modellresultatet og sender en plan
   til brukergrensesnittet.
5. Observerbarhet registrerer de enkelte kallene, slik at feil kan
   skilles fra ufullstendige eller ikke-støttede anbefalinger.

Dette er et konseptuelt spor gjennom de dokumenterte komponentene, ikke en registrert
kjøring. Reiseanbefalinger er ikke bekreftede bestillinger. Enhver utvidelse
som bestiller eller betaler, krever uttrykkelig godkjenning og autorisasjon på serversiden;
verktøyannotasjoner er hint, ikke håndheving av tillatelser.

## Praktisk undersøkelse

Bruk de opprinnelige
[instruksjonene for oppsett og arkitektur](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
for den valgte revisjonen i stedet for å kopiere et gammelt utrullingsskript.

1. Finn arkitekturdiagrammet i den lenkede README-filen, og velg én
   orkestrator. Identifiser brukergrensesnittet, orkestratoren og verktøyserverne i diagrammet.
2. Noter banen Paris-forespørselen tar fra brukeren til reiseplantjenesten
   og tilbake. Sammenlign den med [det konseptuelle sporet ovenfor](#follow-a-travel-request).
3. Valgfritt: Undersøk den valgte implementasjonen for å følge et verktøys skjema og
   implementasjon. Noter inndata, utdata, datakilder og feil.
4. Hvis du kjører den i ditt eget miljø, må du undersøke den faktiske protokollrevisjonen.
   For MCP 2026-07-28 sender du en forespørsel med `2026-07-28` versjonen i
   `_meta` (for eksempel `server/discover`, og kontroller deretter `supportedVersions`),
   før du lister opp og kaller et skrivebeskyttet verktøy. Et fungerende `initialize` håndtrykk beviser
   bare interoperabilitet med eldre versjoner, ikke støtte for den gjeldende protokollen.
5. Sammenlign den samme verktøygrensen i en annen orkestreringsvariant. Skill
   rammeverkspesifikk tilstand fra protokollmeldinger og forretningslogikk.

Den lokale forhåndsvisningen fra den opprinnelige applikasjonen bruker Docker Model Runner og en stor modell; den er
ikke del av denne modulens frakoblede Python-testpakke. Utrulling til Azure kan opprette
ressurser som koster penger. Gå gjennom forutsetninger, kostnadsestimater, identitetsinnstillinger
og instruksjoner for opprydding før du kjører den.

Hvis en kildebane er endret, bruker du den låste README-filen ovenfor i stedet for å anta
at den nyeste grenen er identisk. Hvis en lokal modell eller container ikke starter,
sjekker du forutsetningene og loggene fra den opprinnelige applikasjonen; diagramøvelsen
krever ikke en utrulling.

## Sjekk forståelsen din

Hvilken komponent koordinerer agenter? Det gjør orkestratoren; MCP formidler
verktøyforespørsler mellom klient og server. En anbefaling er ikke en bekreftet bestilling.
For et bestillingsverktøy må du kreve uttrykkelig godkjenning og håndheve autorisasjon på
serveren, ikke bare i ledeteksten.

## Mønstre som kan overføres

Behold orkestreringen i applikasjonen, tilby avgrensede verktøygrensesnitt, og
valider data ved servergrensen. Bruk identitet og autorisasjon for hver forespørsel
for beskyttede HTTP-verktøy i stedet for å basere deg på en tidligere tilkobling eller en
øktidentifikator. Foretrekk den
[gjeldende MCP-autorisasjonsflyten](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
for beskyttede eksterne servere; hent stdio-legitimasjon fra miljøet.

Dette er designanbefalinger for din implementasjon, ikke påstander om at
alle varianter fra den opprinnelige applikasjonen allerede implementerer dem.

## Referanser

- [Kildekode for Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versjonering av MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokal klientdokumentasjon for moderne MCP](./docs-mcp/solution/python/README.md)

## Hva nå?

- Forrige: [Henting av dokumentasjon](./docs-mcp/README.md)
- Valgfritt neste kasus: [Oppdatering av Azure DevOps-elementer fra YouTube](./UpdateADOItemsFromYT.md)
- Tilbake til: [Kasusstudieoversikt](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
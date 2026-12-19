# Casestudie: Azure AI Travel Agents

## Oversigt

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
er en referenceapplikation med flere agenter. Dens orkestrator fortolker en rejse
forespørgsel og kalder specialiserede værktøjer via MCP-klienter. MCP standardiserer disse
værktøjsinteraktioner; MCP orkestrerer ikke selv agenter eller gemmer samtaler.

Denne lektion retter sig mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Mellemniveau. **Varighed:** 20–40 minutter, eksklusive opsætning, downloads
og klargøring af cloudmiljøet. Gennemfør først [dokumentationscasen](./docs-mcp/README.md)
først. Denne undersøgelse kræver en browser og den linkede kildekode; det er valgfrit at køre
applikationen.

En *orkestrator* er programkode, der koordinerer trin. En MCP-klient
forbinder applikationen med en server, som eksponerer operationer kaldet værktøjer.

Denne beskrivelse følger det oprindelige
[README på revision c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
gennemgået den 3. december 2026. Den eksterne applikations kompatibilitet med
MCP 2026-07-28 er ikke blevet verificeret her. En arkitekturbeskrivelse er ikke dokumentation for
protokolunderstøttelse eller produktionsparathed.

## Læringsmål

- Skeln mellem applikationsorkestrering og adgang til MCP-værktøjer.
- Følg en brugerforespørgsel gennem specialiserede tjenester og tilbage til brugergrænsefladen.
- Sammenlign orkestreringsrammer, mens grænsen til værktøjerne holdes ensartet.
- Identificer, hvor udrulning, identitet, modelinferens og observerbarhed hører hjemme.

## Arkitektur

![Brugergrænseflade til rejseapplikation, orkestratorer og selvstændigt hostede MCP-værktøjsservere](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Den oprindelige applikation dokumenterer tre selvstændige orkestreringsmuligheder:
**LangChain.js**, **LlamaIndex.TS**, og **Microsoft Agent Framework**. Hver
orkestrator koordinerer agenter og MCP-klienter. MCP-serverne er implementeret
uafhængigt i Python, Node.js, Java og .NET.

De dokumenterede agentansvarsområder er:

| Komponent | Ansvarsområde |
|---|---|
| Forståelse af kundeforespørgsler | Udled rejsepræferencer fra brugerens forespørgsel. |
| Anbefaling af destination | Foreslå destinationer ud fra præferencerne. |
| Rejseplanlægning | Sammensæt en rejseplan og et rejseforløb. |
| Echo Ping | Giv et lille MCP-servereksempel til forbindelsestest. |

Containere understøtter udrulning til Azure Container Apps. Den oprindelige README
beskriver også OpenTelemetry-instrumentering og Aspire Dashboard. Orkestratoren,
modeludbyderen og MCP-serverne er separate forhold: Det er ikke nødvendigt at ændre
et værktøjs inputskema, når et modelendepunkt ændres.

Antag ikke, at alle udrulninger omfatter Azure AI Search, at en MCP
server styrer samtalen, eller at identitetskontroller er aktiveret, blot
fordi applikationen kører i Azure. Undersøg den valgte variant fra det oprindelige projekt
og udrulningskonfigurationen for at kontrollere disse egenskaber.

## Følg en rejseforespørgsel

Overvej forespørgslen: "Planlæg et tredages besøg i Paris med museer og offentlig
transport."

1. Brugergrænsefladen sender forespørgslen til den valgte applikationsorkestrator.
2. Komponenten til forståelse af forespørgsler udleder destination, varighed og
   præferencer. Værten bevarer den samtaletilstand, den har brug for.
3. Orkestratoren bruger MCP-klienter til at kalde de relevante destinations- og
   rejseplanlægningsværktøjer. Hver server validerer sine værktøjsargumenter uafhængigt.
4. Orkestratoren kombinerer værktøjsresultater med modeloutput og returnerer en plan
   til brugergrænsefladen.
5. Observerbarhed registrerer de enkelte kald, så fejl kan
   skelnes fra en ufuldstændig eller ikke-understøttet anbefaling.

Dette er et konceptuelt spor af de dokumenterede komponenter, ikke en registreret
kørsel. Rejseanbefalinger er ikke bekræftede bookinger. Enhver udvidelse
med booking eller betaling kræver udtrykkelig godkendelse og autorisation på serversiden;
værktøjsannoteringer er vejledende og håndhæver ikke tilladelser.

## Praktisk undersøgelse

Brug vejledningen til opsætning og arkitektur i det oprindelige projekt
[opsætnings- og arkitekturinstruktioner](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
for den valgte revision i stedet for at kopiere et gammelt udrulningsscript.

1. Find arkitekturdiagrammet i den linkede README, og vælg én
   orkestrator. Identificer brugergrænsefladen, orkestratoren og værktøjsserverne i diagrammet.
2. Notér forløbet for Paris-forespørgslen fra brugeren til rejseplanlægningstjenesten
   og tilbage. Sammenlign det med [det konceptuelle spor ovenfor](#follow-a-travel-request).
3. Valgfrit: Undersøg den valgte implementering for at følge et værktøjs skema og
   implementering. Notér input, output, datakilder og fejl.
4. Hvis du kører det i dit eget miljø, skal du undersøge den faktiske protokolrevision.
   For MCP 2026-07-28 skal du sende en forespørgsel med `2026-07-28` versionen i
   `_meta` (for eksempel `server/discover`, og derefter kontrollere `supportedVersions`),
   og derefter opliste og kalde et skrivebeskyttet værktøj. Et fungerende `initialize` håndtryk beviser
   kun interoperabilitet med ældre versioner, ikke understøttelse af den aktuelle protokol.
5. Sammenlign den samme værktøjsgrænse i en anden orkestreringsvariant. Adskil
   rammespecifik tilstand fra protokolmeddelelser og forretningslogik.

Den lokale forhåndsvisning fra det oprindelige projekt bruger Docker Model Runner og en stor model; den er
ikke en del af dette moduls offline-testpakke til Python. Udrulning til Azure kan oprette
ressourcer, der faktureres for. Gennemgå forudsætninger, omkostningsoverslag, identitetsindstillinger
og instruktioner til oprydning, før du kører den.

Hvis en kildeplacering er ændret, skal du bruge den fastlåste README ovenfor i stedet for at antage
at den seneste gren er identisk. Hvis en lokal model eller container ikke starter,
skal du kontrollere forudsætningerne og loggene fra det oprindelige projekt; diagramøvelsen
kræver ikke en udrulning.

## Tjek din forståelse

Hvilken komponent koordinerer agenter? Det gør orkestratoren; MCP formidler
værktøjsforespørgsler mellem klient og server. En anbefaling er ikke en bekræftet booking.
For et bookingværktøj skal der kræves udtrykkelig godkendelse, og autorisation skal håndhæves på
serveren, ikke kun i prompten.

## Mønstre, der kan genbruges

Behold orkestreringen i applikationen, eksponér snævre værktøjsgrænseflader, og
validér data ved servergrænsen. Brug identitet og autorisation for hver forespørgsel
til beskyttede HTTP-værktøjer i stedet for at stole på en tidligere forbindelse eller en
sessionsidentifikator. Foretræk det
[aktuelle MCP-autoriseringsflow](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
til beskyttede fjernservere; hent legitimationsoplysninger til stdio fra miljøet.

Dette er designanbefalinger til din implementering, ikke påstande om, at
alle varianter fra det oprindelige projekt allerede implementerer dem.

## Referencer

- [Kildekode til Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionsstyring for MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokal dokumentationsklient til moderne MCP](./docs-mcp/solution/python/README.md)

## Hvad er det næste?

- Forrige: [Dokumentationshentning](./docs-mcp/README.md)
- Valgfrit næste casestudie: [Opdatering af Azure DevOps-elementer fra YouTube](./UpdateADOItemsFromYT.md)
- Tilbage til: [Oversigt over casestudier](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Casestudy: Azure AI-reisagenten

## Overzicht

[Azure AI-reisagenten](https://github.com/Azure-Samples/azure-ai-travel-agents)
is een referentieapplicatie met meerdere agents. De orkestrator interpreteert een reis
verzoek en roept gespecialiseerde tools aan via MCP-clients. MCP standaardiseert die
toolinteracties; het orkestreert zelf geen agents en slaat geen gesprekken op.

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Gemiddeld. **Tijd:** 20–40 minuten, exclusief installatie, downloads,
en het inrichten van de cloud. Voltooi de [documentatiecase](./docs-mcp/README.md)
eerst. Voor dit onderzoek heb je een browser en de gekoppelde bron nodig; het uitvoeren van
de toepassing is optioneel.

Een *orchestrator* is applicatiecode die stappen coördineert. Een MCP-client
verbindt die applicatie met een server, die bewerkingen aanbiedt die tools worden genoemd.

Deze beschrijving volgt de upstream
[README op revisie c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
beoordeeld op 3 december 2026. De compatibiliteit van de externe applicatie met
MCP 2026-07-28 is hier niet geverifieerd. Een architectuurbeschrijving is geen bewijs van
protocolondersteuning of productiegeschiktheid.

## Leerdoelen

- Maak onderscheid tussen applicatieorkestratie en toegang tot MCP-tools.
- Volg een gebruikersverzoek door gespecialiseerde services heen en terug naar de UI.
- Vergelijk orkestratieframeworks en houd de toolgrens consistent.
- Bepaal waar implementatie, identiteit, modelinferentie en observability thuishoren.

## Architectuur

![Gebruikersinterface van reisapplicaties, orkestrators en onafhankelijk gehoste MCP-toolservers](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

De upstreamapplicatie documenteert drie zelfstandige orkestratieopties:
**LangChain.js**, **LlamaIndex.TS**, en **Microsoft Agent Framework**. Elke
orkestrator coördineert agents en MCP-clients. MCP-servers worden geïmplementeerd
onafhankelijk in Python, Node.js, Java en .NET.

De gedocumenteerde verantwoordelijkheden van de agent zijn:

| Component | Verantwoordelijkheid |
|---|---|
| Inzicht in klantvragen | Haal reisvoorkeuren uit het verzoek van de gebruiker. |
| Bestemmingsaanbeveling | Stel bestemmingen voor op basis van die voorkeuren. |
| Reisplanning | Stel een reisroute en reisplan samen. |
| Echo Ping | Geef een klein voorbeeld van een MCP-server voor verbindingscontroles. |

Containers ondersteunen implementatie naar Azure Container Apps. De README van het upstream-project
beschrijft ook de OpenTelemetry-instrumentatie en het Aspire Dashboard. De
orchestrator, modelprovider en MCP-servers zijn afzonderlijke zaken: het wijzigen van een
modeleindpunt hoeft het invoerschema van een tool niet te wijzigen.

Ga er niet van uit dat elke implementatie Azure AI Search omvat, dat een MCP
server het gesprek beheert, of dat identiteitscontroles uitsluitend zijn ingeschakeld
omdat de toepassing in Azure draait. Inspecteer de geselecteerde upstreamvariant
en de implementatieconfiguratie op die eigenschappen.

## Een reisverzoek opvolgen

Beschouw het verzoek: "Plan een driedaags bezoek aan Parijs met musea en het openbaar
vervoer."

1. De UI stuurt het verzoek naar de geselecteerde applicatie-orchestrator.
2. De component voor querybegrip haalt de bestemming, duur en
   voorkeuren eruit. De host behoudt alle gespreksstatus die hij nodig heeft.
3. De orchestrator gebruikt MCP-clients om de juiste bestemmings- en
   routeplanningstools aan te roepen. Elke server valideert de argumenten van zijn tools onafhankelijk.
4. De orchestrator combineert de resultaten van de tools met de modeluitvoer en retourneert een plan
   naar de UI.
5. De observability registreert de afzonderlijke aanroepen, zodat fouten kunnen worden
   onderscheiden van een onvolledige of niet-ondersteunde aanbeveling.

Dit is een conceptuele doorloop van de gedocumenteerde componenten, geen vastgelegde
uitvoering. Reisaanbevelingen zijn geen bevestigde boekingen. Voor elke extensie
die boekt of betaalt, is expliciete goedkeuring en autorisatie aan de serverzijde nodig;
toolannotaties zijn aanwijzingen, geen afdwinging van toestemming.

## Praktijkonderzoek

Gebruik de upstream
[installatie- en architectuurinstructies](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
voor de gekozen revisie in plaats van een oud implementatiescript te kopiëren.

1. Zoek in de gekoppelde README het architectuurdiagram en selecteer één
   orchestrator. Identificeer de UI, de orchestrator en de toolservers in het diagram.
2. Leg het pad van het Parijse verzoek vast, van de gebruiker naar de reisplanningsservice
   en terug. Vergelijk dit met [de bovenstaande conceptuele trace](#follow-a-travel-request).
3. Optioneel: inspecteer de gekozen implementatie om het schema en de
   implementatie van een tool te traceren. Noteer de invoer, uitvoer, gegevensbronnen en fouten.
4. Als je het in je eigen omgeving uitvoert, inspecteer dan de daadwerkelijke protocolversie.
   Verstuur voor MCP 2026-07-28 een verzoek met de `2026-07-28` versie in
   `_meta` (bijvoorbeeld `server/discover`controleer vervolgens `supportedVersions`),
   geef vervolgens een lijst van tools en roep een alleen-lezen-tool aan. Een werkende `initialize` handshake bewijst
   alleen interoperabiliteit met oudere versies, geen ondersteuning voor het huidige protocol.
5. Vergelijk dezelfde toolgrens in een andere orchestratievariant. Maak onderscheid tussen
   frameworkspecifieke toestand, protocolberichten en bedrijfslogica.

De lokale upstream-preview gebruikt Docker Model Runner en een groot model; deze is
geen onderdeel van de offline Python-testsuite van deze module. Een Azure-implementatie kan
factureerbare resources aanmaken. Bekijk de vereisten, kostenramingen, identiteitsinstellingen,
en instructies voor opschonen voordat u dit uitvoert.

Als het bronpad is gewijzigd, gebruik dan de vastgezette README hierboven in plaats van ervan uit te gaan
dat de nieuwste branch identiek is. Als een lokaal model of een lokale container niet start,
controleer dan de vereisten en logs upstream; voor de diagramoefening is geen
deployment vereist.

## Controleer je begrip

Welk onderdeel coördineert agents? Dat doet de orchestrator; MCP vervoert
client-serververzoeken voor tools. Een aanbeveling is geen bevestigde boeking.
Vraag voor een boekingstool om expliciete goedkeuring en dwing autorisatie af op de
server, niet alleen in de prompt.

## Overdraagbare patronen

Houd de orkestratie in de applicatie, stel smalle toolinterfaces beschikbaar, en
valideer gegevens aan de servergrens. Gebruik identiteit en autorisatie per verzoek
voor beschermde HTTP-tools in plaats van te vertrouwen op een eerdere verbinding of een
sessie-ID. Geef de voorkeur aan de
[huidige MCP-autorisatiestroom](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
voor beschermde externe servers; haal stdio-inloggegevens op uit de omgeving.

Dit zijn ontwerpaanbevelingen voor uw implementatie, geen beweringen dat
elke upstreamvariant deze al implementeert.

## Referenties

- [Broncode voor Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP-versiebeheer 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokale moderne MCP-documentatieclient](./docs-mcp/solution/python/README.md)

## Wat nu

- Vorige: [Documentatie ophalen](./docs-mcp/README.md)
- Optionele volgende casus: [Azure DevOps-items bijwerken vanuit YouTube](./UpdateADOItemsFromYT.md)
- Terug naar: [Overzicht van casestudy's](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
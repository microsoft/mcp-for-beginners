# Geavanceerde onderwerpen in MCP

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-voorbeelden gebruiken **3.13.17** en de officiële `mcp` SDK **2.3.0**.
Het OAuth-voorbeeld gebruikt Java **25.0.5.1+2**, Spring AI **2.1.0**, en MCP Java
SDK **2.2.0**. Zie [uitvoerbare voorbeelden](./samples/README.md) voor alle vastgepinde providerversies
en [OAuth-configuratie](./mcp-oauth2-demo/README.md) voor Maven- en Spring Boot-versies.

[![Geavanceerde MCP: Veilige, schaalbare en multimodale AI-agenten](../../../translated_images/nl/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selecteer de afbeelding om de lesvideo te bekijken.

Verken multimodale integratie, schaalbaarheid, beveiliging en zakelijke
integratie in Model Context Protocol (MCP) toepassingen.

## Waar deze module past

Modulenummers geven niet de volgorde aan waarin je elke les moet lezen. Keer op twee momenten in de begeleide leerroute terug naar deze
index:

1. **Fase 3: autorisatie.** Voltooi [Module 02-beveiliging](../02-Security/README.md)
   en [eenvoudige authenticatie](../03-GettingStarted/11-simple-auth/README.md).
   Doorloop vervolgens [OAuth](./mcp-oauth2-demo/README.md) en
   [Microsoft Entra ID](./mcp-security-entra/README.md), in die volgorde. Ga terug
   naar [testen](../03-GettingStarted/08-testing/README.md) en implementatie.
2. **Fase 5: geavanceerde onderwerpen.** Na [Module 09](../09-CaseStudy/README.md),
   ga hier terug en kies de andere lessen die bij je doelen passen. Begin met
   [integratie](./mcp-integration/README.md), of kies een onderwerp uit de tabel.

De lessen over OAuth en Entra zijn voor halfgevorderden; de overige lessen zijn gevorderd.
Reken op ongeveer **60–120 minuten per les**, exclusief installatie, downloads,
en het inrichten van de cloud. De index is bedoeld voor navigatie, niet als tijdsindeling voor een les.

## Overzicht

Gebruik de lokale voorbeelden om het protocolgedrag te leren kennen, en beoordeel identiteit,
beschikbaarheid van de service en capaciteit afzonderlijk voordat je implementeert.

De uitvoerbare lessen gebruiken moderne ontdekking en metadata per verzoek zonder een
initialisatiehandshake of protocolsessie. Verouderde Roots- en Sampling-
voorbeelden zijn vervangen door expliciete context en rechtstreekse aanroepen van providers.
Taken zijn een optionele uitbreiding, geen experimentele kernfunctie.
Een verzoek met meerdere rondes (MRTR) stelt een server in staat om aanvullende invoer op te vragen en
de client de bewerking opnieuw te laten proberen met het antwoord.

## Leerdoelen

Aan het einde van deze les kun je:

- Multimodale mogelijkheden binnen MCP-frameworks implementeren
- Schaalbare MCP-architecturen ontwerpen voor scenario's met hoge vraag
- Beveiligingsbest practices toepassen in lijn met de beveiligingsprincipes van MCP
- MCP integreren met AI-systemen en frameworks in ondernemingen
- Prestaties en betrouwbaarheid optimaliseren in productieomgevingen

## Lessen en voorbeeldprojecten

| Link | Titel | Beschrijving |
| ------ | ------- | ------------- |
| [5.1 Integratie met Azure](./mcp-integration/README.md) | Integreren met Azure | Lees hoe je je MCP-server integreert met Azure |
| [5.2 Multimodaal voorbeeld](./mcp-multi-modality/README.md) | MCP-multimodale voorbeelden | Voorbeelden van audio, afbeeldingen en multimodale antwoorden |
| [5.3 MCP OAuth2-voorbeeld](./mcp-oauth2-demo/README.md) | OAuth2-demo | Lokale, aan resources gebonden autorisatie en echte MCP-tools; voor implementatie op Azure zijn afzonderlijke configuratie en validatie vereist. |
| [5.4 Expliciete context](./mcp-root-contexts/README.md) | Expliciete context | Geef context door via argumenten, resource-URI's en door de server geautoriseerde handles |
| [5.5 Routering](./mcp-routing/README.md) | Routering | Lees meer over verschillende soorten routering |
| [5.6 Een model rechtstreeks aanroepen](./mcp-sampling/README.md) | Een model rechtstreeks aanroepen | Vervang de verouderde Sampling-functie door begrensde, expliciet geconfigureerde aanroepen van providers |
| [5.7 Schalen](./mcp-scaling/README.md) | Schalen | Lees meer over schalen |
| [5.8 Beveiliging](./mcp-security/README.md) | Beveiliging | Beveilig je MCP-server |
| [5.9 Voorbeeld van zoeken op het web](./web-search-mcp/README.md) | MCP voor zoeken op het web | Python-MCP-server en -client die met SerpAPI integreren voor realtime zoeken op het web, naar nieuws en producten, en voor vraag en antwoord. Demonstreert orkestratie van meerdere tools, integratie met externe API's en robuuste foutafhandeling. |
| [5.10 Realtime streaming](./mcp-realtimestreaming/README.md) | Streaming | Realtime datastreaming is essentieel geworden in de datagedreven wereld van vandaag, waarin bedrijven en toepassingen onmiddellijk toegang tot informatie nodig hebben om tijdig beslissingen te nemen. |
| [5.11 Realtime zoeken op het web](./mcp-realtimesearch/README.md) | Zoeken op het web | Realtime zoeken op het web: hoe MCP realtime zoeken op het web transformeert door een gestandaardiseerde aanpak te bieden voor contextbeheer tussen AI-modellen, zoekmachines en toepassingen. |
| [5.12 Entra ID-verificatie voor Model Context Protocol-servers](./mcp-security-entra/README.md) | Entra ID-verificatie | Microsoft Entra ID biedt een robuuste cloudoplossing voor identiteits- en toegangsbeheer, die ervoor helpt te zorgen dat alleen geautoriseerde gebruikers en toepassingen met je MCP-server kunnen communiceren. |
| [5.13 Integratie met Microsoft Foundry-agents](./mcp-foundry-agent-integration/README.md) | Integratie met Microsoft Foundry | Lees hoe je Model Context Protocol-servers integreert met Microsoft Foundry-agents, zodat krachtige toolorkestratie en AI-mogelijkheden voor ondernemingen mogelijk worden met gestandaardiseerde verbindingen met externe gegevensbronnen. |
| [5.14 Contextengineering](./mcp-contextengineering/README.md) | Contextengineering | De toekomstige mogelijkheden van contextengineeringtechnieken voor MCP-servers, waaronder contextoptimalisatie, dynamisch contextbeheer en strategieën voor effectieve promptengineering binnen MCP-frameworks. |
| [5.15 Aangepast MCP-transport](./mcp-transport/README.md) | Aangepast transport | Lees hoe je aangepaste transportmechanismen implementeert voor gespecialiseerde MCP-communicatiescenario's. |
| [5.16 Diepgaande verkenning van protocolfuncties](./mcp-protocol-features/README.md) | Protocolfuncties | Beheers geavanceerde protocolfuncties, waaronder voortgangsmeldingen, het annuleren van aanvragen, resourcesjablonen en patronen voor foutafhandeling. |
| [5.17 Adversariële redenering met meerdere agents](./mcp-adversarial-agents/README.md) | Adversariële agents | Gebruik twee agents met tegengestelde standpunten die één gedeelde MCP-toolset gebruiken om hallucinaties op te sporen, randgevallen aan het licht te brengen en via een gestructureerd debat beter gekalibreerde resultaten te produceren. |
| [5.18 Gehoste agent met Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Optioneel – cloud vereist.** Bouw een gehoste agent in Python of .NET die zijn tools uit een Microsoft Foundry-toolbox haalt, vraag de gebruiker om toestemming voordat je tools gebruikt die goedkeuring vereisen, zet toolboxversies vast en gebruik toolzoekfunctie. Azure is vereist (betaalde resources). |
| [5.19 Beta-extensies](./mcp-beta-extensions/README.md) | Extensies | **Keuzevak.** Vergelijk Skills, Server Cards en Events op levenscyclusfase en datum en voer vervolgens een lokale Events-fixture in poll-modus uit. Niets hiervan behoort tot de verplichte kern. |
| [5.20 Tasks-extensie: retourneer een taak, geen belofte](./mcp-tasks/README.md) | Extensies | Onderhandel over de Beta Tasks-extensie, retourneer een duurzaam taakhandvat voor een lange toolaanroep en peil vervolgens; geef invoer op met `tasks/update`, annuleer en hervat na een herstart. Tasks blijven ongebruikt tenzij je je ervoor aanmeldt. |
| [5.21 Gatewaybeleid: autoriseer het verzoek dat een gateway daadwerkelijk doorstuurt](./mcp-gateway-policy/README.md) | Gateways | Controleer de routering en `Mcp-Param-*` headers aan de hand van de body, autoriseer op basis van het token, verhoog de vereiste scopes, geef de W3C-tracecontext door en probeer mislukte schrijfbewerkingen veilig opnieuw. Python en TypeScript, met optioneel een APIM-beleid. |
| [5.22 Enterprise-verificatie: wie heeft dit token uitgegeven en voor wie?](./mcp-enterprise-auth/README.md) | Enterprise-autorisatie (keuzevak) | Vergelijk gebruikersdelegatie, clientreferenties en de Enterprise-Managed Authorization ID-JAG-uitwisseling op basis van uitgever en audience, uitsluitend met lokale uitgevers. Python, TypeScript. |
## Uitvoeren en valideren

Open voor de lokale Python-voorbeelden PowerShell in `05-AdvancedTopics` en
maak en activeer een virtuele omgeving:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

De client toont het geselecteerde protocol, de tools, een resource en een begrensd
observatieresultaat. De testopdracht meldt een geslaagd/mislukt overzicht. Als een
Als het PowerShell-beleid activering verhindert, gebruik dan `.\.venv\Scripts\python.exe`
in plaats van `python` bij elke opdracht. Als een afhankelijkheid niet kan worden geïnstalleerd,
controleer dan je Python-versie en de pakketfout voordat je het opnieuw uitvoert.

Op Windows met Python 3.13.14 liepen de stdio-client en het offline notebook tijdens de detectie
vast zonder `PYTHONUNBUFFERED=1`; door dit in te stellen zoals weergegeven konden
beide worden uitgevoerd. De onderliggende oorzaak is onbekend en de tijdelijke oplossing kan zich
anders gedragen met Python 3.13.17. Als de detectie nog steeds een time-out geeft, gebruik dan de
oefening met de in-process wachtrij en meld de fout in plaats van die als een
geslaagde uitvoering te beschouwen.

De [voorbeeldindex](./samples/README.md) koppelt elke les aan uitvoerbare broncode.
Tests gebruiken daadwerkelijke officiële MCP-clients met nagebootste cloud/providergrenzen.
De [offline notebook](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
vereist geen cloudreferenties. Gebruik voor agentintegratie de Python-bridge
en offline protocoloefening.

**NIET GEVERIFIEERD:** Live Azure/Foundry, externe identiteitsproviders, SerpAPI,
en de brokerimplementatie zijn hier niet getest, omdat de vereiste resources
en inloggegevens niet beschikbaar waren. De belastingseigenschappen zijn niet gemeten;
meet deze voor je implementatie.
Synthetische lokale gegevens worden expliciet als zodanig aangeduid en dienen
nooit als terugvaloptie voor productie. Lokale HTTP-voorbeelden voor rekenkundige bewerkingen zijn geen beveiligde implementaties;
gebruik het OAuth-voorbeeld voor een beveiligd transport en controleer de huidige
[autorisatie](./mcp-security/README.md) vereisten.

## Aanvullende referenties

Voor de meest actuele informatie over geavanceerde MCP-onderwerpen, raadpleeg:

- [MCP-documentatie](https://modelcontextprotocol.io/)
- [MCP-specificatie (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-repository](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risico's][owasp] -
  Beveiligingsrisico's en mitigaties
- [Sherpa-beveiligingsworkshop](https://azure-samples.github.io/sherpa/) -
  Praktische beveiligingstraining

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Belangrijkste inzichten

- Multimodale MCP-implementaties breiden AI-mogelijkheden uit tot meer dan tekstverwerking
- Schaal implementaties op ondernemingsniveau met doordachte horizontale en verticale schaalvergroting
- Uitgebreide beveiligingsmaatregelen beschermen gegevens en zorgen voor de juiste toegangscontrole
- Integreer Azure OpenAI en Microsoft Foundry via expliciete grenzen
- Optimaliseer de architectuur en beheer resources doelbewust

## Oefening

Ontwerp een MCP-implementatie van ondernemingskwaliteit voor een specifieke use case:

1. Identificeer multimodale vereisten voor je use case
2. Schets de beveiligingscontroles die nodig zijn om gevoelige data te beschermen
3. Ontwerp een schaalbare architectuur die verschillende belastingen aankan
4. Plan integratiepunten met AI-systemen in ondernemingen
5. Documenteer mogelijke prestatieknelpunten en mitigatiestrategieën

## Aanvullende bronnen

- [Azure OpenAI-documentatie](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry-documentatie](https://learn.microsoft.com/azure/foundry/)

---

## Wat nu?

Begin in fase 3 met [OAuth](./mcp-oauth2-demo/README.md). Begin in fase 5,
begin met [integratie](./mcp-integration/README.md) of gebruik de lessentabel
om een geavanceerd onderwerp te selecteren. Nadat je de gekozen onderwerpen hebt afgerond, ga je verder met
[bijdragen aan de community](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
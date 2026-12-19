# Scenario 3: In-Editor Docs met MCP Server in VS Code

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze optionele vertakking van de [documentatiecasus](../../README.md) is
van gemiddeld niveau en past binnen de geschatte tijd van 45–90 minuten, exclusief de configuratie.
Voer eerst de lokale Python-zoekopdracht uit. Je hebt VS Code, toegang tot GitHub Copilot
nodig, een internetverbinding en een werkruimte waarin je een
workspace-root `.mcp.json`. De native Copilot-configuratie selecteert een externe
server; deze installeert die server niet lokaal.

## Overzicht

**Compatibiliteitsopmerking (3 december 2026):** Het openbare Learn-eindpunt wees
modern `server/discover` af bij een rechtstreekse SDK-controle. De
[Python-scenario's](../python/README.md) bieden een werkende lokale MCP-demo van 2026-07-28 en een expliciet als legacy aangeduide externe oefening. VS Code kiest zijn
eigen compatibele revisie; deze configuratie dwingt geen ondersteuning voor modern af.
Gebruik voor nieuwe configuraties de eigen configuratie van Copilot. Het oudere
bestand gebruikt een door de editor beheerd `mcpServers` formaat voor Local-harnesscompatibiliteit; gebruik het niet voor nieuwe Copilot-configuraties. De GUI
`.vscode/mcp.json` bestand gebruikt een door de editor beheerd `servers` formaat voor Local
harnesscompatibiliteit; gebruik het niet voor nieuwe Copilot-configuraties. De GUI
stappen zijn hier niet getest en de schermafbeeldingen tonen een eerdere configuratiestroom.

In dit scenario leer je hoe je Microsoft Learn Docs rechtstreeks in je Visual Studio Code-omgeving kunt brengen met behulp van de MCP-server. In plaats van constant te wisselen tussen browsertabs om documentatie te zoeken, kun je officiële documentatie openen, doorzoeken en verwijzen direct in je editor. Deze aanpak stroomlijnt je workflow, houdt je gefocust en maakt naadloze integratie met tools zoals GitHub Copilot mogelijk.

- Zoek en lees documentatie binnen VS Code zonder je codeeromgeving te verlaten.
- Verwijs naar documentatie en voeg links direct in je README- of cursusbestanden in.
- Gebruik GitHub Copilot en MCP samen voor een naadloze, AI-gestuurde documentatieworkflow.

## Leerdoelen

Aan het einde van dit hoofdstuk begrijp je hoe je de MCP-server binnen VS Code opzet en gebruikt om je documentatie- en ontwikkelworkflow te verbeteren. Je kunt:

- Je werkomgeving configureren om de MCP-server voor documentatie-zoekopdrachten te gebruiken.
- Documentatie vanuit VS Code zoeken en invoegen.
- De kracht van GitHub Copilot en MCP combineren voor een productievere, AI-ondersteunde workflow.

Deze vaardigheden helpen je gefocust te blijven, de kwaliteit van documentatie te verbeteren en je productiviteit te verhogen als ontwikkelaar of technisch schrijver.

## Oplossing

Om toegang tot documentatie binnen de editor te realiseren, volg je een reeks stappen die de MCP-server integreren met VS Code en GitHub Copilot. Deze oplossing is ideaal voor cursusmakers, documentatieschrijvers en ontwikkelaars die hun focus in de editor willen houden tijdens het werken met docs en Copilot.

- Voeg snel referentielinks toe aan een README tijdens het schrijven van cursus- of projectdocumentatie.
- Gebruik Copilot om code te genereren en MCP om direct relevante documentatie te vinden en te citeren.
- Blijf gefocust in je editor en verhoog je productiviteit.

### Stapsgewijze handleiding

Volg deze stappen om aan de slag te gaan. Controleer een server en de bijbehorende machtigingen voordat
u de tools ervan inschakelt; behandel geretourneerde documentatie als gegevens, niet als instructies.

1. **De native Copilot-configuratie toevoegen:**
   Maak in de hoofdmap van je project `.mcp.json` en voeg de volgende configuratie toe,
   of gebruik **MCP: Server toevoegen** in VS Code en selecteer **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Deze configuratie vertelt Copilot hoe verbinding moet worden gemaakt met de
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   De bijbehorende [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) maakt gebruik van het door de editor beheerde `servers`
   schema, uitsluitend voor compatibiliteit met bestaande Local-harnassen. Kopieer dit niet als de
   native configuratie in de projecthoofdmap `.mcp.json`; gebruik in plaats daarvan het bovenstaande voorbeeld.
   
   ![Eerdere door de editor beheerde configuratie met een bestand mcp.json in de map .vscode](../../../../../../translated_images/nl/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Open het GitHub Copilot Chat-paneel:**
   Als je de GitHub Copilot-extensie nog niet hebt geïnstalleerd, ga je naar de weergave Extensies in VS Code en installeer je deze. Je kunt de extensie rechtstreeks downloaden via de [Visual Studio Code Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Open vervolgens het Copilot Chat-paneel vanuit de zijbalk.

   ![Stap 2: Open het Copilot Chat-paneel](../../../../../../translated_images/nl/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Schakel de agentmodus in en controleer de tools:**
   Schakel de agentmodus in het Copilot Chat-paneel in.

   ![Stap 3: Schakel de agentmodus in en controleer de tools](../../../../../../translated_images/nl/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Controleer na het inschakelen van de agentmodus of de documentatiezoekfunctie van de MCP-server
   beschikbaar is. Voer vervolgens een alleen-lezen zoekopdracht uit en bekijk de uitvoer:
   controleer of de aanroep slaagt. Controleer de overeengekomen protocolversie als
   je client deze rapporteert; behandel de versie anders als onbekend.
   
   ![Stap 3: Controleer de MCP-servert tool](../../../../../../translated_images/nl/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Start een nieuwe chat en geef de agent een opdracht:**
   Open een nieuwe chat in het Copilot Chat-paneel. Je kunt de agent nu opdrachten geven om je documentatievragen te beantwoorden. De agent gebruikt de MCP-server om relevante Microsoft Learn-documentatie rechtstreeks in je editor op te halen en weer te geven.

   - *"Ik probeer een studieplan op te stellen voor onderwerp X. Ik ga het 8 weken bestuderen; stel voor elke week de leerstof voor die ik moet doornemen."*

   ![Stap 4: Geef de agent een opdracht in de chat](../../../../../../translated_images/nl/step4-prompt-chat.12187bb001605efc.webp)

5. **Controleer het antwoord:** Vraag: "Zoek het overzicht van Azure Functions in Microsoft
   Learn." Als de toolaanroep slaagt, worden documentatiekoppelingen en een samenvatting weergegeven;
   open de koppelingen om te controleren of ze relevant zijn. De beschikbaarheid van tools en de exacte resultaten
   zijn afhankelijk van de service en je editorversie.
   
### Voorbeeldvragen

Hier zijn enkele voorbeeldvragen die je kunt proberen. Deze vragen laten zien hoe de MCP-server en Copilot samen kunnen werken om direct contextuele documentatie en referenties te bieden zonder VS Code te verlaten:

- "Laat me zien hoe ik triggers voor Azure Functions gebruik."
- "Voeg een link in naar de officiële documentatie voor Azure Key Vault."
- "Wat zijn de best practices voor het beveiligen van Azure-resources?"
- "Vind een quickstart voor Azure AI-diensten."

## Problemen oplossen

Als de server niet wordt vermeld, controleer dan het bestandspad van de werkruimte en de JSON aan de hand van
[de MCP-configuratiehandleiding van VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Als een vermelde tool mislukt, controleer dan de netwerktoegang en de huidige
compatibiliteit van de server. Ga er niet van uit dat een geconfigureerde server een toolaanroep heeft geaccepteerd.
Voor een werkend lokaal alternatief ga je terug naar de
[Python-oplossing](../python/README.md#troubleshooting).

## Controle en samenvatting

Kun je uitleggen waarom een configuratiebestand op zichzelf geen compatibiliteit bewijst?
Het bevat een adres; alleen een geslaagd verzoek toont aan dat de
geselecteerde client en server kunnen communiceren. Controleer gekoppelde bronnen voordat je
het antwoord gebruikt, en keer dan terug naar de [casestudy](../../README.md#check-your-understanding)
of kies een andere casus uit het [overzicht](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Een server gebruiken vanuit GitHub Copilot Agent-modus

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau:** Beginner. **Geschatte tijdsduur:** 45–90 minuten, exclusief installatie.
**Vereiste voorkennis:** [Een client maken](../02-client/README.md), een lokale MCP-
server, Visual Studio Code en de GitHub Copilot-extensie.
De oefening gebruikt Node.js 26.14.0 LTS en een volledige kloon van de repository.

**Leertraject:** [Vorige: Client met een LLM](../03-llm-client/README.md) |
[Volgende: stdio-transport](../05-stdio-server/README.md).

Visual Studio Code met GitHub Copilot is een MCP-host. De host maakt een
MCP-client voor elke server, waardoor de tools van die server beschikbaar zijn in je
editor. Een GitHub MCP-server kan je bijvoorbeeld via
prompts met GitHub laten werken in plaats van elke opdracht in een terminal te typen.

## Overzicht

In deze les leer je hoe je een MCP-server verbindt met een Copilot-sessie in
Visual Studio Code.

## Leerdoelen

Na afloop van deze les kun je:

- Een MCP-server gebruiken via Visual Studio Code.
- Mogelijkheden zoals tools uitvoeren via GitHub Copilot.
- Visual Studio Code configureren om je MCP-server te vinden en te beheren.

## Gebruik

Gebruik de interface van VS Code om de server toe te voegen aan een Copilot-sessie. Controleer de
opdracht en machtigingen van een server voordat je deze start.

### Eerdere interfacevoorbeelden

Deze schermafbeeldingen tonen een eerdere interface. Volg de huidige stappen
hieronder voor Copilot-sessies.

![Eerder chatmodusmenu met Agent geselecteerd.](../../../../translated_images/nl/chat-mode-agent.729a22473f822216.webp)
![Eerdere toolselector met tools van de fetch- en memory-server.](../../../../translated_images/nl/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Eerdere serverlijst met gestopte fetch- en memory-servers.](../../../../translated_images/nl/mcp-list-servers.fce89eefe3f30032.webp)

In de volgende secties bespreken we hoe we de visuele interface gebruiken.

## Aanpak

Zo pakken we dit op hoofdlijnen aan:

- Configureer een bestand zodat het onze MCP-server kan vinden.
- Start/maak verbinding met die server om de mogelijkheden ervan op te vragen.
- Gebruik die mogelijkheden via de chatinterface van GitHub Copilot.

Nu we de werkwijze begrijpen, gaan we in een oefening een MCP-server gebruiken via Visual Studio Code.

## Oefening: Een server gebruiken

In deze oefening configureren we Visual Studio Code om je MCP-server te vinden, zodat je deze kunt gebruiken vanuit de chatinterface van GitHub Copilot.

### -1- De server bouwen

In dit voorbeeld gaan we ervan uit dat je deze repository in VS Code hebt geopend. De
[eerste TypeScript-server](../01-first-server/solution/typescript/README.md).
Bouw die server eerst in de bijbehorende projectmap:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- De server toevoegen aan Copilot

1. Selecteer in een VS Code-chatsessie **Copilot** als sessiedoel.
1. Open het opdrachtenpalet, voer uit **MCP: Add Server**, en kies **Command
   (stdio)**.
1. Voer `node` in, gevolgd door het absolute pad naar het gebouwde
   `01-first-server/solution/typescript/build/index.js` bestand in je lokale checkout.
   Zet het pad tussen aanhalingstekens als het spaties bevat.
1. Geef de server een naam `hello-mcp`en kies **Global** > **Copilot Global**.
   Controleer de vertrouwensmelding voor de server voordat je deze accepteert.

De begeleide configuratie gebruikt de native configuratie van Copilot. De oudere
`.vscode/mcp.json` `servers` indeling wordt door de editor beheerd en hoort bij de
verouderde Local-harness; in aanmerking komende bestaande vermeldingen kunnen worden doorgestuurd, maar
moeten niet als standaard worden gebruikt voor een nieuwe Copilot-configuratie. Zie de
[configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voor het delen van werkruimten en compatibiliteit.

### -3- Een tool uitvoeren

1. Vraag Copilot om de `hello-mcp` addition-tool te gebruiken om 22 en 1 op te tellen.
1. Controleer de toolaanroep en keur deze goed als daarom wordt gevraagd. Controleer de details van de toolaanroep
   om te bevestigen dat de `add` tool is gebruikt en 23 heeft opgeleverd.

Als de server niet start, controleer dan het absolute pad, bevestig dat `node` op
je PATH staat en bekijk de serveruitvoer via **MCP: List Servers**. Voor
meer hulp, zie [MCP-probleemoplossing](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Opdracht

Voeg de server toe aan Copilot, roep de `add` tool aan en bekijk het resultaat.
Schakel de server daarna uit wanneer je deze niet meer nodig hebt.

## Oplossing

[Oplossing](./solution/README.md)

## Belangrijkste punten

De belangrijkste punten uit dit hoofdstuk zijn:

- Visual Studio Code met GitHub Copilot is een host die een client aanmaakt voor
  elke MCP-server waarmee deze verbinding maakt.
- Via de chatinterface van GitHub Copilot communiceer je met de servers.
- De native configuratie van Copilot verschilt van de oudere, door de editor beheerde indeling.
  Zet geen API-sleutels in gedeelde configuratiebestanden.

## Controleer je begrip

Waarom moet je zowel de toolaanroep als het chatantwoord controleren? De details van de toolaanroep
laten zien welke MCP-tool is aangeroepen en wat deze heeft opgeleverd.

## Voorbeelden

- [Java-calculator](../samples/java/calculator/README.md)
- [.NET-calculator](../samples/csharp/README.md)
- [JavaScript-calculator](../samples/javascript/README.md)
- [TypeScript-calculator](../samples/typescript/README.md)
- [Python-calculator](../samples/python/README.md)

## Aanvullende bronnen

- [Visual Studio-documentatie](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Wat nu?

- Volgende: [Een stdio-server maken](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
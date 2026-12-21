# Basisc rekenmachine-MCP-service

Deze les is gericht op de [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Deze service biedt basale rekenbewerkingen via het Model Context Protocol (MCP). Het is ontworpen als een eenvoudig voorbeeld voor beginners die meer willen leren over MCP-implementaties.

Zie voor meer informatie de [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Wat je leert

Verbind een host met een lokale rekenmachine en bekijk een toolresultaat.

## Vereisten en geautomatiseerde tests

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Volg vanuit een volledige kloon van de repository [de .NET-testinstructies](../../tests/dotnet/README.md) om het voorbeeld te bouwen en rekentests en een strikte `2026-07-28` stdio-smoketest uit te voeren.
Bekijk de [les over de eerste server](../../01-first-server/README.md).

De SDK verzorgt detectie, metadata per aanvraag en resultaat-enveloppen. De smoketest roept elke tool aan en controleert of delen door nul een toolfout oplevert.

## Functies

Deze rekenmachineservice biedt de volgende mogelijkheden:

1. **Basisrekenbewerkingen**:
   - Twee getallen optellen
   - Het ene getal van het andere aftrekken
   - Twee getallen vermenigvuldigen
   - Het ene getal door het andere delen (met controle op deling door nul)

## Configuratie

Volg voor een nieuwe Copilot-sessie de [VS Code-les](../../04-vscode/README.md)
om een **Command (stdio)** server toe te voegen. Gebruik `dotnet run --project` gevolgd door
het absolute pad naar `03-GettingStarted/samples/csharp/src/calculator.csproj`
in je checkout. Zet het pad tussen aanhalingstekens als het spaties bevat.

De volgende door de editor beheerde configuratie is bedoeld voor de verouderde Local
harnas. De invoerprompt kan niet naar Copilot worden doorgestuurd. Zie de
[configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voordat je deze opnieuw gebruikt.

1. **Een verouderde MCP-server configureren**:
   - Open je werkruimte in VS Code.
   - Maak een `.vscode/mcp.json` bestand in de map van je werkruimte om MCP-servers te configureren. Voorbeeldconfiguratie:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Je wordt gevraagd de hoofdmap van de GitHub-repository op te geven. Deze kun je ophalen met de opdracht `git rev-parse --show-toplevel`.

## De service gebruiken

De service stelt de volgende API-eindpunten beschikbaar via het MCP-protocol:

- `add(numberA, numberB)`: Twee getallen optellen
- `subtract(numberA, numberB)`: Het tweede getal van het eerste aftrekken
- `multiply(numberA, numberB)`: Twee getallen vermenigvuldigen
- `divide(numberA, numberB)`: Het eerste getal door het tweede delen (met controle op nul)
- `is_prime(number)`: Controleren of een getal een priemgetal is

## Testen met GitHub Copilot Chat in VS Code

1. Probeer een verzoek aan de service te doen via het MCP-protocol. Je kunt bijvoorbeeld vragen:
   - "Tel 5 en 3 op"
   - "Trek 10 af van 4"
   - "Vermenigvuldig 6 en 7"
   - "Deel 8 door 2"
   - "Is 37854 een priemgetal?"
2. Selecteer in Copilot de tools van de geconfigureerde rekenmachineserver. Bekijk de
   details van de toolaanroep en het resultaat om te controleren of de tool is uitgevoerd.


## Gecontaineriseerde versie

De vorige oplossing is ideaal als je de .NET SDK hebt geïnstalleerd en alle afhankelijkheden aanwezig zijn. Als je de oplossing echter wilt delen of in een andere omgeving wilt uitvoeren, kun je de gecontaineriseerde versie gebruiken.

1. Start Docker en controleer of het actief is.
1. Navigeer vanuit een terminal naar de map `03-GettingStarted\samples\csharp\src` 
1. Voer de volgende opdracht uit om een lokale Docker-image voor de rekenmachineservice te bouwen:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Een image publiceren is optioneel en vereist een register en de juiste toegangsrechten.
Voor het lokale voorbeeld is uploaden niet nodig.

## De Docker-versie gebruiken met verouderde configuratie

Het volgende `servers` en `envFile` voorbeeld wordt beheerd door de editor en is geen
native Copilot-configuratie. Voeg voor een nieuwe Copilot-sessie de opdracht
`docker run --rm -i mcp-calculator` toe met **MCP: Server toevoegen** in plaats daarvan.

1. Vervang in het `.vscode/mcp.json` bestand de serverconfiguratie door het volgende:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   De `--rm` vlag verwijdert de container nadat deze is gestopt, en `-i` houdt
   standaardinvoer open voor MCP-berichten. Het laatste argument is de lokale image.

## De Docker-versie testen

Start in de verouderde, door de editor beheerde configuratie de server met de
**Starten** actie. Gebruik in een Copilot-sessie in plaats daarvan de geconfigureerde opdracht.
Vraag de rekenmachine vervolgens een bewerking uit te voeren en bekijk het toolresultaat.

## Problemen oplossen

Controleer het projectpad en de geselecteerde .NET SDK als de server niet start.
Controleer bij de containeroptie of Docker actief is en of de lokale image
succesvol is gebouwd.

## Test je kennis

Waarom gebruikt de Docker-opdracht `-i`? Hiermee blijft de standaardinvoer open voor MCP-
berichten.

## Samenvatting

De lokale rekenmachine biedt reken- en priemgetalcontrolet tools via stdio.

## Wat nu

Ga verder met [je eerste client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
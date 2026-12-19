# Voorbeeld van VS Code-configuratie

Deze les richt zich op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Configureer een lokale server voor Copilot in VS Code en vergelijk vervolgens de verouderde
door de editor beheerde configuratie-indeling.

## Wat je leert

Voeg een stdio-server toe en controleer het resultaat van een toolaanroep.

## Vereisten

Gebruik VS Code met Copilot en de [TypeScript first server](../../01-first-server/solution/typescript/README.md)
gebouwd in een volledige kloon van de repository.

## Huidige Copilot-configuratie

Bouw de [TypeScript first server](../../01-first-server/solution/typescript/README.md).
Start in een Copilot-sessie **MCP: Add Server**, kies **Command (stdio)**,
en voer in `node` gevolgd door het absolute pad naar de gebouwde `build/index.js`.
Geef deze de naam `hello-mcp` en kies **Global** > **Copilot Global**. Vraag Copilot
om de `add` tool te gebruiken en controleer het resultaat van de tool. Zie de [les](../README.md)
voor de volledige stappen.

## Verouderd configuratievoorbeeld

De onderstaande configuratie is een ouder, door de editor beheerd voorbeeld voor de verouderde
Local-harness. Geschikte vermeldingen kunnen worden doorgestuurd naar Copilot, maar de
invoerprompt die specifiek is voor Local in het .NET-voorbeeld kan dat niet. Zie de
[configuratiereferentie](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
voordat je deze opnieuw gebruikt.

### Verouderd, door de editor beheerd mcp.json

Dit is een bestand dat je als referentie kunt gebruiken, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Kopieer het naar een `.vscode` map in de werkruimte die je opent in VS Code.

Wijzig indien nodig de serververmelding zodat deze naar je server verwijst, inclusief de volledige opdracht om deze uit te voeren. Gebruik een absoluut pad of `${workspaceFolder}`: een relatief pad zoals `build/index.js` werkt alleen wanneer de werkruimte die je hebt geopend de eigen map van de server is.

In het voorbeeldbestand waarnaar hierboven wordt verwezen, ziet de serververmelding er als volgt uit. Er wordt aangenomen dat je deze repository als werkruimte hebt geopend en de TypeScript-server start vanuit [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), dus bouw die server eerst:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Mogelijk moet je de hoofdmap van de GitHub-repository invoeren; die kun je ophalen met de opdracht, `git rev-parse --show-toplevel`.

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
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

De node.js-vermelding komt overeen met het uitvoeren van `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. De .NET-vermelding werkt ook met `${workspaceFolder}` in plaats van `${input:repository-root}` wanneer je de repository als werkruimte hebt geopend.

- Pas deze serververmelding aan aan de locatie van je serverbestand of aan wat nodig is om je server te starten, afhankelijk van de gekozen runtime en serverlocatie.

## De functies in de verouderde server gebruiken

- Klik op het `play` pictogram zodra je *mcp.json* aan de map *.vscode* hebt toegevoegd,

    Je ziet dat het toolpictogram verandert en het aantal beschikbare tools toeneemt. Het toolpictogram staat direct boven het chatveld in GitHub Copilot.

## Een tool uitvoeren in de verouderde interface

- Typ een prompt in je chatvenster die overeenkomt met de beschrijving van je tool. Om bijvoorbeeld de tool `add` te activeren, typ je iets als 'tel 3 op bij 20'.

    Je zou boven het chattekstvak een tool moeten zien verschijnen die je kunt selecteren om uit te voeren, zoals in deze afbeelding:

    ![Eerdere chatinterface waarin om toestemming wordt gevraagd om de add-tool uit te voeren.](../../../../../translated_images/nl/vscode-agent.d5a0e0b897331060.webp)

    Als je de tool selecteert, krijg je een numeriek resultaat '23' als je prompt overeenkwam met het eerder genoemde voorbeeld.

## Probleemoplossing

Als Copilot de server niet kan starten, controleer dan of de server is gebouwd en of het
geconfigureerde absolute pad verwijst naar `build/index.js`.

## Controleer je begrip

Waar verwijst `${workspaceFolder}` naar in het door de editor beheerde voorbeeld? Dit is de
map die je hebt geopend in VS Code, dus het serverpad moet relatief zijn ten opzichte van die
map. De native Copilot-configuratie gebruikt een andere indeling.

## Samenvatting

De huidige Copilot-configuratie en de verouderde, door de editor beheerde configuratie gebruiken verschillende
indelingen voor het registreren van een server.

## Volgende stap

Ga verder met het [stdio-transport](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
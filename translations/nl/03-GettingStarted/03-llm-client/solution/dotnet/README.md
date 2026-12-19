# Voer dit voorbeeld uit

Deze les is gericht op [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) met de officiële C# SDK 2.4.1.

Start een .NET-client die een model verbindt met een lokale calculatorserver.

## Wat je leert

Zet MCP-tools om in modeltooldefinities en voer een geselecteerde tool uit.

## Vereisten

> [!NOTE]
> Implementeer een actief model zoals `gpt-5.1` in Microsoft Foundry en configureer
> het eindpunt, de API-sleutel en de implementatienaam.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Gebruik de [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gebruik een volledige kloon van de repository en voer opdrachten uit vanuit deze map. Provider-
aanvragen kunnen kosten met zich meebrengen. De vaste rekenkundige prompt en tooldefinities
worden naar de modelprovider verzonden; gebruik niet-gevoelige voorbeelden als je ze wijzigt.
Argumenten van toolaanroepen worden afgedrukt, dus controleer de uitvoer voordat je die deelt.

De MCP-client legt de protocolversie vast op `2026-07-28` zodat ontdekking en metadata per aanvraag niet ongemerkt terugvallen op een verouderde handshake. De OpenAI-client roept het model rechtstreeks aan; dit voorbeeld gebruikt geen door de server geïnitieerde MCP-sampling.

## De server bouwen

De client start de gecompileerde .NET-server vanuit `02-client/solution/server`, dus bouw deze eerst:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Bibliotheken installeren

```sh
dotnet restore
```

Hiermee worden de OpenAI .NET-client en de Model Context Protocol-SDK geïnstalleerd.

## Uitvoeren

```sh
dotnet run
```

Met een model dat de `add` tool selecteert, controleer je de naam en argumenten en
voer `y` in om goed te keuren. Een afwijzing of niet-interactieve invoer leidt tot een veilige weigering. De uitvoer
kan lijken op het volgende; de keuze en reactie van het model kunnen variëren.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

De client geeft de servertools weer, levert de definities ervan aan het model
en drukt het resultaat af wanneer het model een tool selecteert. Dit voorbeeld stuurt
het toolresultaat niet terug naar het model voor een volgende reactie.

## Testen zonder cloudreferenties

Volg vanuit een volledige kloon van de repository [de .NET-testinstructies](../../../tests/dotnet/README.md). De suite start een lokaal mock-model-eindpunt, controleert de gegenereerde tooldefinitie en verifieert dat een niet-interactieve toolaanroep wordt geweigerd. Er worden geen cloudaanroepen gedaan en er zijn geen referenties nodig.

Voor live-uitvoering met Microsoft Foundry zijn referenties en een actieve implementatie vereist.
De mock valideert geen cloudautorisatie of modelbeschikbaarheid.

## Problemen oplossen

Als de client de server niet kan starten, controleer dan of `dotnet build` is voltooid in
de servermap. Controleer bij providerfouten het eindpunt, de implementatienaam
en de API-sleutel in dezelfde terminal; deel de sleutel niet.

## Controleer je begrip

Controleert de offline mock de toegang tot je cloudimplementatie? Nee. Hiermee worden de
client en MCP-server getest zonder een cloudaanvraag te doen.

## Samenvatting

De client levert MCP-tooldefinities aan het model en roept de server aan.

## Wat nu

Ga verder met [een server in VS Code gebruiken.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
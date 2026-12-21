# Dit voorbeeld uitvoeren

Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Deze client gebruikt een groot taalmodel (LLM) van een provider: het toont de
tools van de MCP-server, geeft ze door aan het model en roept de tool aan die het model kiest.

## Wat je leert

MCP-tooldefinities doorgeven aan een model en de geselecteerde tool uitvoeren.

## Vereisten

Je hebt [Node.js](https://nodejs.org/) 26.14.0 LTS en een modelimplementatie in
Microsoft Foundry (Azure OpenAI). Gebruik een ondersteunde LTS-versie van Node.js.
Voer de onderstaande opdrachten uit vanuit deze map. Voor verzoeken aan de provider kunnen kosten in rekening worden gebracht.

## -1- De afhankelijkheden installeren

```bash
npm ci
```

## -2- Microsoft Foundry configureren

Voer voor een offline controle uit `npm test`. Hiermee wordt het voorbeeld gebouwd, de model
endpoint op localhost nagebootst en worden goedkeuring en niet-interactieve weigering getest. Dit
controleert geen actieve Microsoft Foundry-implementatie.

Implementeer een actief model, zoals `gpt-5.1` in Microsoft Foundry en stel vervolgens het volgende in:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Stel in PowerShell dezelfde waarden in met:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Vervang de tijdelijke aanduidingen door je eigen waarden. `AZURE_OPENAI_DEPLOYMENT` is
de implementatienaam, die kan afwijken van de modelnaam. Commit geen sleutels.
De provider ontvangt de prompt en de beschrijvingen van de tools. Gebruik niet-gevoelige
voorbeelden en bekijk het beleid voor gegevensverwerking van je provider.

## -3- Het voorbeeld bouwen

```bash
npm run build
```

## -4- De client uitvoeren

```sh
npm run client
```

De client start de server (`build/index.js`) via standaardinvoer en
-uitvoer (stdio) en wordt afgesloten wanneer deze klaar is. Je zou een vergelijkbaar resultaat moeten zien:
Als het model een tool kiest, controleer dan de naam en argumenten en voer `y` in om
deze goed te keuren. Een weigering of niet-interactieve invoer leidt tot een veilige weigering. Het model kan
ook reageren zonder een tool te kiezen.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Dit voorbeeld toont het resultaat van de tool; het stuurt dat resultaat niet terug naar het
model voor een definitief antwoord. Logboeken bevatten toolargumenten en resultaten, dus gebruik
niet-gevoelige invoer en bekijk de logboeken voordat je ze deelt.

## Problemen oplossen

Als de client meldt dat `AZURE_OPENAI_ENDPOINT` en
`AZURE_OPENAI_API_KEY` vereist zijn, stel ze dan allebei in de terminal in waarin je
de client uitvoert. Als de implementatie niet kan worden gevonden, controleer dan het eindpunt en
`AZURE_OPENAI_DEPLOYMENT` met je Foundry-implementatie.

## Controleer je begrip

Bewijst de offline test dat je Foundry-implementatie werkt? Nee. De test bootst het
modelendpoint na en controleert de cloudautorisatie niet.

## Samenvatting

Het model kiest een tool en de MCP-client voert deze uit.

## Volgende stappen

Ga verder met [een server gebruiken in VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
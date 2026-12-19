# .NET-voorbeeld: gehoste agent met Foundry Toolbox

**Optioneel – cloud vereist.** Dit voorbeeld hoort bij
[les 5.18](../README.md), die buiten het gratis beginnersprogramma valt.

> [!WARNING]
> **Azure vereist (betaalde resources).** Je hebt een Azure-abonnement nodig, een
> Microsoft Foundry-project met een toolbox en een geïmplementeerd model. Deze
> resources kunnen geld kosten zolang ze bestaan. Volg
> [Opruimen](#clean-up) wanneer je klaar bent.

<!-- Separate callouts. -->

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Aandachtspunt voor gehost endpoint:** Dat doel is van toepassing op de lokale code
en tooling van deze cursus, niet op het gehoste Foundry Toolbox-endpoint. Dit voorbeeld
bevestigt niet welke MCP-revisie dat endpoint spreekt. Lees het aandachtspunt in
[les 5.18](../README.md) voordat je vertrouwt op enig `2026-07-28` gedrag, en
houd de voortgang bij in [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Inhoud

| Project | Doel |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Gehoste agent op `http://localhost:8088`. Haalt zijn tools op uit een toolbox met `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Stuurt een vraag naar de agent en vraagt je om goedkeuring voordat een tool waarvoor goedkeuring nodig is, wordt uitgevoerd. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | De goedkeuringscontrole. Geen pakketafhankelijkheden, dus eenvoudig te testen. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline rooktests van de goedkeuringscontrole. Azure is niet nodig. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Sjabloon voor je instellingen. Kopieer dit naar `.env`; commit het nooit `.env`. |

`HostedAgent` gebruikt `Microsoft.Agents.AI.Foundry` en
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, die
pre-releasepakketten zijn.

## Vereisten

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Een Azure-abonnement, een Foundry-project, een geïmplementeerd chatmodel en een
  toolbox. Markeer voor de goedkeuringsdemo één tool in de toolbox als
  `require_approval=always`. Zie
  [Het toolbox-eindpunt ophalen](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- De [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  die is aangemeld met `az login`, met toegang tot het project.

## Instellen

Voer deze opdrachten uit vanuit deze `dotnet` map:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Bewerk `.env` en stel het volgende in:

- `FOUNDRY_PROJECT_ENDPOINT`: het eindpunt van je project,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: de naam van je modelimplementatie.
- `TOOLBOX_NAME`: de naam van je toolbox.

De agent stopt met een foutmelding als een van deze ontbreekt. `AddFoundryToolboxes`
maakt verbinding met het consumenteneindpunt van de toolbox, dus dit voorbeeld volgt altijd de
standaardversie van de toolbox. Als je een nieuwe versie wilt gebruiken, promoveer je deze; zie
[Een toolboxversie vastzetten](../README.md#pin-a-toolbox-version).

## De offline tests uitvoeren

```bash
dotnet run --project tests
```

De uitvoering toont `PASS` voor elke controle en eindigt met een niet-nulcode als een
controle mislukt.

## De agent en de aanroeper uitvoeren

1. Start de gehoste agent in een terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Vraag in een tweede terminal iets waarvoor je goedkeuring van je tool nodig hebt:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Wanneer de agent een tool wil gebruiken waarvoor goedkeuring nodig is, toont de aanroeper de tool
   naam en argumenten en vraagt `Approve this MCP tool call? (y/N):`. Typ `n`
   (of druk op Enter) en bevestig dat de tool niet wordt uitgevoerd. Voer de aanroeper
   opnieuw uit en typ `y` om de tool uit te voeren.

Als je invoer omleidt naar de aanroeper, weigert deze elk goedkeuringsverzoek
zonder te vragen. De aanroeper verzendt nooit `"store": false`, omdat de host
opgeslagen status nodig heeft om je antwoord aan het verzoek te koppelen. Zie
[Goedkeuring is jouw taak in de code](../README.md#approval-is-your-codes-job).

## Opruimen

1. Stop de agent met Ctrl+C en verwijder `.env`.
2. Verwijder de toolbox en alle andere resources die je hebt gemaakt. Volg
   [Opruimen wanneer je klaar bent](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
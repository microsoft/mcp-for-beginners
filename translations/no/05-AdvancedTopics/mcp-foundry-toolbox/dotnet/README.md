# .NET-eksempel: vertsbasert agent med Foundry Toolbox

**Valgfritt – skyen kreves.** Dette eksemplet hører til
[leksjon 5.18](../README.md), som ligger utenfor det gratis nybegynnersporet.

> [!WARNING]
> **Krever Azure (betalte ressurser).** Du trenger et Azure-abonnement, et
> Microsoft Foundry-prosjekt med en toolbox og en distribuert modell. Disse
> ressursene kan koste penger så lenge de finnes. Følg
> [Rydd opp](#clean-up) når du er ferdig.

<!-- Separate callouts. -->

> Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold om vertsbasert endepunkt:** Dette målet gjelder kursets lokale kode
og verktøy, ikke det vertsbaserte Foundry Toolbox-endepunktet. Dette eksemplet
bekrefter ikke hvilken MCP-revisjon dette endepunktet bruker. Les forbeholdet i
[leksjon 5.18](../README.md) før du baserer deg på noen `2026-07-28` oppførsel, og
følg fremdriften i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Dette finner du her

| Prosjekt | Formål |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Vertsbasert agent på `http://localhost:8088`. Henter verktøyene sine fra en toolbox med `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Sender et spørsmål til agenten og spør deg før et verktøy som krever godkjenning, kjøres. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Godkjenningskontrollen. Ingen pakkeavhengigheter, så den er enkel å teste. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Frakoblede røyktester av godkjenningskontrollen. Azure er ikke nødvendig. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Mal for innstillingene dine. Kopier den til `.env`; sjekk den aldri inn i versjonskontrollen `.env`. |

`HostedAgent` bruker `Microsoft.Agents.AI.Foundry` og
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, som er
forhåndsutgivelsespakker.

## Forutsetninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Et Azure-abonnement, et Foundry-prosjekt, en distribuert chatmodell og en
  toolbox. For godkjenningsdemoen merker du ett toolbox-verktøy som
  `require_approval=always`. Se
  [Hent toolbox-endepunktet](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  logget inn med `az login`, med tilgang til prosjektet.

## Konfigurer

Kjør disse kommandoene fra denne `dotnet` mappen:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Rediger `.env` og angi:

- `FOUNDRY_PROJECT_ENDPOINT`: prosjektendepunktet ditt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: distribusjonsnavnet på modellen din.
- `TOOLBOX_NAME`: toolbox-navnet ditt.

Agenten stopper med en feil hvis noe av dette mangler. `AddFoundryToolboxes`
kobler til toolboxens konsumentendepunkt, så dette eksemplet bruker alltid
toolboxens standardversjon. For å bruke en ny versjon, promoter den; se
[Fest en toolbox-versjon](../README.md#pin-a-toolbox-version).

## Kjør offline-testene

```bash
dotnet run --project tests
```

Kjøringen skriver ut `PASS` for hver kontroll og avsluttes med en statuskode som ikke er null hvis en
kontroll mislykkes.

## Kjør agenten og klienten

1. Start den vertsbaserte agenten i én terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. I en annen terminal ber du om noe som krever godkjenningsverktøyet ditt:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Når agenten vil bruke et verktøy som krever godkjenning, viser klienten verktøyets
   navn og argumenter og spør `Approve this MCP tool call? (y/N):`. Skriv `n`
   (eller trykk Enter) og bekreft at verktøyet ikke kjøres. Kjør klienten
   på nytt og skriv `y` for å la det kjøre.

Hvis du omdirigerer inndata til klienten, avslår den alle godkjenningsforespørsler
uten å spørre. Klienten sender aldri `"store": false`, fordi verten trenger
lagret tilstand for å knytte svaret ditt til forespørselen. Se
[Godkjenning er din kodes ansvar](../README.md#approval-is-your-codes-job).

## Rydd opp

1. Stopp agenten med Ctrl+C og slett `.env`.
2. Slett toolboxen og eventuelle andre ressurser du opprettet. Følg
   [Rydd opp når du er ferdig](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
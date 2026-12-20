# .NET-exempel: värdbaserad agent med Foundry Toolbox

**Valfritt – molnet krävs.** Det här exemplet ingår i
[lektion 5.18](../README.md), som ligger utanför den kostnadsfria nybörjarspåret.

> [!WARNING]
> **Azure krävs (betalda resurser).** Du behöver en Azure-prenumeration, ett
> Microsoft Foundry-projekt med en verktygslåda och en distribuerad modell. Dessa
> resurser kan kosta pengar så länge de finns. Följ
> [Rensa upp](#clean-up) när du är klar.

<!-- Separate callouts. -->

> Den här lektionen använder [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Om värdbaserade slutpunkter:** Det målet gäller kursens lokala kod
och verktyg, inte den värdbaserade Foundry Toolbox-slutpunkten. Det här exemplet
bekräftar inte vilken MCP-version den slutpunkten använder. Läs informationen i
[lektion 5.18](../README.md) innan du förlitar dig på något `2026-07-28` beteende, och
följ dina framsteg i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Det här ingår

| Projekt | Syfte |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Värdbaserad agent på `http://localhost:8088`. Hämtar sina verktyg från en verktygslåda med `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Skickar en fråga till agenten och frågar dig innan ett verktyg som kräver godkännande körs. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Godkännandekontrollen. Inga paketberoenden, så den är enkel att testa. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline-röktester av godkännandekontrollen. Azure behövs inte. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Mall för dina inställningar. Kopiera den till `.env`; checka aldrig in `.env`. |

`HostedAgent` använder `Microsoft.Agents.AI.Foundry` och
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, som är
förhandsversioner av paket.

## Förutsättningar

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- En Azure-prenumeration, ett Foundry-projekt, en distribuerad chattmodell och en
  verktygslåda. För godkännandedemon markerar du ett verktyg i verktygslådan som
  `require_approval=always`. Se
  [Hämta verktygslådans slutpunkt](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- Azure [CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  inloggad med `az login`, med åtkomst till projektet.

## Konfigurera

Kör de här kommandona från den här `dotnet` mappen:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Redigera `.env` och ange:

- `FOUNDRY_PROJECT_ENDPOINT`: projektets slutpunkt,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: modellens distributionsnamn.
- `TOOLBOX_NAME`: verktygslådans namn.

Agenten avbryts med ett fel om något av dessa värden saknas. `AddFoundryToolboxes`
ansluter till verktygslådans konsumentslutpunkt, så det här exemplet använder alltid
verktygslådans standardversion. Om du vill använda en ny version befordrar du den; se
[Fäst en verktygslådeversion](../README.md#pin-a-toolbox-version).

## Kör offlinetesterna

```bash
dotnet run --project tests
```

Körningen skriver ut `PASS` för varje kontroll och avslutas med en kod som inte är noll om någon
kontroll misslyckas.

## Kör agenten och anroparen

1. Starta den värdbaserade agenten i en terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. Öppna en andra terminal och ställ en fråga som kräver ditt godkända verktyg:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. När agenten vill använda ett verktyg som kräver godkännande visar anroparen verktygets
   namn och argument och frågar `Approve this MCP tool call? (y/N):`. Skriv `n`
   ((eller tryck på Retur)) och bekräfta att verktyget inte körs. Kör anroparen
   igen och skriv `y` för att låta det köras.

Om du omdirigerar indata till anroparen avslår den alla godkännandeförfrågningar
utan att fråga. Anroparen skickar aldrig `"store": false`, eftersom värden behöver
lagrat tillstånd för att koppla ditt svar till sin förfrågan. Se
[Godkännandet är din kods ansvar](../README.md#approval-is-your-codes-job).

## Rensa upp

1. Stoppa agenten med Ctrl+C och ta bort `.env`.
2. Ta bort verktygslådan och alla andra resurser som du har skapat. Följ
   [Rensa upp när du är klar](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
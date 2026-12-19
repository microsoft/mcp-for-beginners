# .NET-eksempel: hostet agent med Foundry Toolbox

**Valgfrit – cloud påkrævet.** Dette eksempel hører til
[lektion 5.18](../README.md), som ligger uden for det gratis begynderforløb.

> [!WARNING]
> **Kræver Azure (betalingsressourcer).** Du skal bruge et Azure-abonnement, et
> Microsoft Foundry-projekt med en toolbox og en udrullet model. Disse
> ressourcer kan koste penge, så længe de findes. Følg
> [Ryd op](#clean-up) , når du er færdig.

<!-- Separate callouts. -->

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold ved hostet endpoint:** Dette mål gælder kursets lokale kode
og værktøjer, ikke det hostede Foundry Toolbox-endpoint. Dette eksempel
attesterer ikke, hvilken MCP-revision endpointet taler. Læs forbeholdet i
[lektion 5.18](../README.md) , før du stoler på en bestemt `2026-07-28` adfærd, og
følg fremskridtene i [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Indhold

| Projekt | Formål |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Hostet agent på `http://localhost:8088`. Henter sine værktøjer fra en toolbox med `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Sender et spørgsmål til agenten og spørger dig, før et værktøj, der kræver godkendelse, køres. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | Godkendelseskontrollen. Ingen pakkeafhængigheder, så den er nem at teste. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Offline-smoketests af godkendelseskontrollen. Azure er ikke nødvendigt. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Skabelon til dine indstillinger. Kopiér den til `.env`; commit aldrig `.env`. |

`HostedAgent` bruger `Microsoft.Agents.AI.Foundry` og
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, som er
prerelease-pakker.

## Forudsætninger

- [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0).
- Et Azure-abonnement, et Foundry-projekt, en udrullet chatmodel og en
  toolbox. Til godkendelsesdemoen skal du markere ét toolbox-værktøj som
  `require_approval=always`. Se
  [Hent toolbox-endpointet](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- En [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  med en aktiv session via `az login`, med adgang til projektet.

## Konfigurer

Kør disse kommandoer fra denne `dotnet` mappe:

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Rediger `.env` og angiv:

- `FOUNDRY_PROJECT_ENDPOINT`: projektets endpoint,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL`: navnet på din modeludrulning.
- `TOOLBOX_NAME`: navnet på din toolbox.

Agenten stopper med en fejl, hvis en af disse mangler. `AddFoundryToolboxes`
opretter forbindelse til toolboxens forbruger-endpoint, så dette eksempel altid følger
toolboxens standardversion. Hvis du vil bruge en ny version, skal du promovere den; se
[Fastlås en toolbox-version](../README.md#pin-a-toolbox-version).

## Kør offline-testene

```bash
dotnet run --project tests
```

Kørslen udskriver `PASS` for hver kontrol og afsluttes med en kode forskellig fra nul, hvis en
kontrol mislykkes.

## Kør agenten og kalderen

1. Start den hostede agent i én terminal:

   ```bash
   dotnet run --project HostedAgent
   ```

2. I en anden terminal skal du stille et spørgsmål, der kræver dit godkendelsesværktøj:

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Når agenten vil bruge et værktøj, der kræver godkendelse, viser kalderen værktøjets
   navn og argumenter og spørger `Approve this MCP tool call? (y/N):`. Skriv `n`
   (eller tryk på Enter) og bekræft, at værktøjet ikke køres. Kør kalderen
   igen, og skriv `y` for at lade det køre.

Hvis du omdirigerer input til kalderen, afviser den alle godkendelsesanmodninger
uden at spørge. Kalderen sender aldrig `"store": false`, fordi værten skal bruge
gemt tilstand for at matche dit svar med dens anmodning. Se
[Godkendelse er din kodes ansvar](../README.md#approval-is-your-codes-job).

## Ryd op

1. Stop agenten med Ctrl+C, og slet `.env`.
2. Slet toolboxen og alle andre ressourcer, du har oprettet. Følg
   [Ryd op, når du er færdig](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
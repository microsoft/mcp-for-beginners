# Hvad er Foundry Toolbox?

**Valgfrit – cloud påkrævet.** Denne lektion er ikke en del af det gratis begynderforløb.

**Niveau:** Mellemniveau; valgfrit. **Planlagt tidsforbrug:** 15 minutter til de
praktiske trin, hvis du allerede har en toolbox, 30–45 minutter inklusive
læsningen. **Forudsætning:** [Opret en klient](../02-client/README.md),
[Undersøg og fejlfind en server](../13-mcp-inspector/README.md), og
[Toolkit vs. Toolbox vs. bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Valgfrit forløb:** Efter [Undersøg og fejlfind en server](../13-mcp-inspector/README.md);
vender du tilbage til [læringsforløbet](../README.md#your-learning-path).

> [!WARNING]
> **Kræver Azure (betalte ressourcer).** Du skal bruge et Azure-abonnement, et
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekt med en toolbox og en udrullet model. Disse ressourcer kan koste penge,
> så længe de eksisterer. Spring denne lektion over, hvis du følger det gratis
> begynderforløb; intet senere i kurset afhænger af den.

<!-- Separate callouts. -->

> Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forbehold vedrørende hostet slutpunkt:** Dette mål gælder kursets lokale kode og
værktøjer, ikke Microsofts hostede tjeneste. Denne lektion fastslår ikke, hvilken MCP-
revision det hostede Foundry Toolbox-slutpunkt understøtter, og kurset har ikke
testet dette slutpunkt mod `2026-07-28`. Før du stoler på en bestemt `2026-07-28`
adfærd, skal du kontrollere
[Foundry Toolbox-dokumentationen](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
og den protokolversion, som din klient faktisk forhandler;
[scriptet fra trin 3](#step-3-list-tools-with-python) viser den. Følg dine fremskridt i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ryd op, når du er færdig

Denne lektion læser kun fra en toolbox, så den opretter ingen ressourcer. Hvis du
oprettede en toolbox eller et projekt kun til denne lektion, skal du slette det bagefter, så du
ikke længere betaler for det:

1. Ryd adgangstokenet fra din shell (se [trin 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` i PowerShell eller `unset TOKEN` i bash.
2. Slet toolboxen med
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 eller nyere med `microsoft.foundry` udvidelsen), eller slet den
   fra fanen Toolboxes i Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Når du har slettet en toolbox, holder dens slutpunkt op med at virke.
3. Hvis du oprettede en ressourcegruppe kun til denne lektion, skal du slette ressourcegruppen
   i Azure-portalen eller køre `azd down` fra projektmappen, der
   oprettede den. `azd down` sletter permanent alt i den ressourcegruppe,
   så kør den ikke mod et delt eller eksisterende projekt. Se
   [Ryd op i ressourcer](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Det lærer du

Når du er færdig med denne lektion, kan du:

- Forklare, hvad en Foundry-toolbox er, og hvilke værktøjstyper den kan samle.
- Beskrive, hvordan agenter opretter forbindelse til en toolbox.
- Logge på med Microsoft Entra ID og få vist en toolboxes værktøjer med MCP Inspector
  og med en Python MCP-klient.
- Forklare, hvorfor `require_approval=always` ikke i sig selv forhindrer et værktøjskald.

## Toolkit, Toolbox og bridge er forskellige ting

**Foundry Toolkit** er en VS Code-udvidelse. **Foundry Toolbox** er et administreret
MCP-slutpunkt i et Foundry-projekt; det er det, denne lektion handler om.
**MCP-bridge** i [lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
er et kursusmønster, hvor din egen kode overfører MCP-værktøjer til en agent. Se
den [sammenligningstabel](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) og
ordlisten [ordlisten](../../00-Introduction/glossary.md#foundry-toolbox).

## Hvad er en toolbox?

En [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
er et kurateret sæt værktøjer, som Foundry eksponerer via **ét MCP-kompatibelt
slutpunkt**. Du opretter den én gang i et Foundry-projekt, og enhver agent eller MCP-klient
med adgang kan finde og bruge dens værktøjer. Oplysningerne til godkendelse af hvert værktøj ligger
i projektforbindelserne, ikke i agentens kode.

Hver ændring af en toolbox opretter en uforanderlig **version**. Den første version
bliver standardversionen `default_version`; senere versioner skal promoveres, før agenter
kan se dem.

### Værktøjstyper, en toolbox kan samle

Ifølge listen over [understøttede værktøjer](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
kan én toolbox kombinere:

- [MCP-servere](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  herunder [administrerede MCP-servere, der drives af connector-navneområder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Forhåndsvisning**)
- [OpenAPI-værktøjer](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-til-agent- (A2A-) værktøjer](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Websøgning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kodefortolker, filsøgning, browser
  automatisering, Fabric IQ, Work IQ og påmindelsesværktøjet
- [Værktøjssøgning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  som tilføjer `tool_search` og `call_tool` hjælpefunktioner til store toolboxes
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Forhåndsvisning**)

Nogle agentværktøjer kan ikke indgå i en toolbox, herunder
[funktionskald](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Ikke alle værktøjstyper er tilgængelige i alle områder eller med alle modeller.

## Sådan opretter en toolbox forbindelse til agenter

Toolboxen er en MCP-server, der tilgås via Streamable HTTP. Kaldere sender et
Microsoft Entra-bearer-token for omfanget `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstalternativ:* en agent eller MCP-klient sender MCP-anmodninger med et Entra-
token til ét toolbox-slutpunkt. Toolboxen videresender hvert kald til den tilsvarende
MCP-server, OpenAPI-værktøj, A2A-agent eller det indbyggede værktøj ved hjælp af legitimationsoplysningerne
gemt i projektets forbindelser.

Almindelige måder at oprette forbindelse på:

- **Hostede agenter** med de Microsoft-vedligeholdte
  [Python- og .NET-integrationer](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (se [hostede agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** med [Brug Foundry Toolbox med LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Enhver MCP-klient**, såsom MCP Inspector eller Python-klienten i denne
  lektion, til at kontrollere, hvilke værktøjer en toolbox eksponerer.

En toolbox har to [slutpunktsmønstre](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rolle | Slutpunkt | Bruges til |
| --- | --- | --- |
| Forbruger | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Forbind agenter; viser altid den `default_version` |
| Udvikler | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test en bestemt version, før du promoverer den |

`{project_endpoint}` ser sådan ud
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Godkendelse er agentens ansvar

En toolbox kan markere et værktøj som `require_approval=always`. Slutpunktet **blokerer
ikke** `tools/call` for dette værktøj: En agent kan stadig kalde det, uden at nogen
bliver spurgt. Agentens egen kode skal vise brugeren værktøjets navn og
argumenter, vente på et ja og først derefter foretage kaldet. En systemprompt alene
håndhæver ikke dette. Se
[Håndhæv godkendelse af værktøjer](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
vejledningen om godkendelse i [Tilføj en LLM til din klient](../03-llm-client/README.md),
og den typede`yes` godkendelse i
[lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Værktøjslisten udfører dem ikke. Eksemplerne i denne lektion viser kun værktøjer.

## Før du begynder

Du skal bruge:

- Et eksisterende Foundry-projekt, som allerede har en toolbox. Følg vejledningen
  [Opret og administrer en toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  eller [hurtigstarten for toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rollen **Foundry User** på projektet
  ([forudsætninger](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  logget på `az login` den tenant, der ejer projektet.
- Node.js 26.14.0 LTS til MCP Inspector og Python 3.13 til Python-klienten.

### Find toolboxens slutpunkt

Brug **forbruger-** slutpunktet. Gør enten følgende:

- I VS Code skal du vælge **Foundry Toolkit** i aktivitetslinjen. Under
  **Mine ressourcer**, skal du udvide projektet og derefter **Værktøjer**. På fanen **Toolboxes**
  skal du kopiere værdien i kolonnen **Endpoint URL** .
- Eller kør `azd ai toolbox show <toolbox-name>` og opbyg URL'en ud fra
  forbrugermønstret ovenfor.

Gem den i en miljøvariabel. I PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

I bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Trin 1: Log på, og hent et token

Inspector skal bruge et bearer-token. Hent et kortlivet Entra-token til Foundry, og
gem det i en miljøvariabel. Indsæt aldrig et token i URL'en.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Behandl tokenet som en adgangskode. Udskriv det ikke, del det ikke, og læg det ikke ind i et commit.
> Tokens, der indtastes på kommandolinjen, kan ende i shellhistorikken eller i proceslister,
> så ryd variablen, når du er færdig (se
> [Ryd op](#clean-up-when-you-finish)).

## Trin 2: Vis værktøjer med MCP Inspector

Kør den fastlåste Inspector CLI mod toolboxen. Den sender `tools/list` og
udskriver resultatet.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Hvert værktøj i resultatet har et `name`, et `description`, en `inputSchema`og
for toolbox-værktøjer, en `_meta.tool_configuration.require_approval` værdi. Inspector
redigerer følsomme headere, når de udskrives. Se
flere Inspector-indstillinger i [Undersøg og fejlfind en server](../13-mcp-inspector/README.md).

## Trin 3: Vis værktøjer med Python

Scriptet [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) logger på med
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, som genbruger din `az login` session. Det opretter forbindelse til toolboxen, viser alle
værktøjer og udskriver hvert værktøjs navn, godkendelsesindstilling og beskrivelse. Det
kalder aldrig et værktøj og udskriver aldrig tokenet.

Fra `16-foundry-toolbox/python` mappen:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Scriptet læser `TOOLBOX_ENDPOINT` fra miljøet. Du kan i stedet kopiere
`.env.example` til `.env` og indsætte slutpunktet dér; `.env` ignoreres af
Git. Hvis variablen mangler, stopper scriptet, før det logger på.

Kernen i scriptet sender tokenet som en header og anmoder om værktøjerne:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` lader klienten falde tilbage til det ældre forbindelseshåndtryk, hvis
en server kræver det. Scriptet udskriver den protokolversion, som klienten faktisk
forhandlede, så du kan se, hvad din toolbox brugte.

Eksempel på output (kun vejledende; dine værktøjsnavne, version og beskrivelser
vil være anderledes):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Hvis `send_email` blev brugt af en agent, skulle agentens kode spørge
brugeren, før værktøjet blev kaldt.

## Andre sprog

Microsoft vedligeholder toolbox-integrationer til **kun Python og .NET** , så denne
lektion indeholder ikke eksempler i TypeScript, Java eller Rust. Hvis du vil kalde en toolbox fra
et andet sprog, skal du bruge en almindelig MCP Streamable HTTP-klient, hente dit eget
Entra-token til `https://ai.azure.com/.default`og selv implementere kontrakten for det hostede agent-
runtime
([Brug en toolbox med en hostet agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Eksempler på andre sprog er planlagt, når det kan vises uden
tilpasset logonkode.

## Fejlfinding

| Symptom | Hvad skal kontrolleres |
| --- | --- |
| HTTP 401 | Tokenet er udløbet eller brugte det forkerte omfang. Hent et nyt token til `https://ai.azure.com/.default`. |
| HTTP 403 | Der er to adgangskontroller: din identitet, når den kalder toolboxen, og toolboxen, når den kalder hvert nedstrømsværktøj. Kontrollér først projektet, versionen og din rolle; se [Godkendelse af Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Ingen værktøjer eller færre end forventet | Kontrollér toolboxens navn, og at standardversionen indeholder værktøjerne. For MCP-, A2A- eller OpenAPI-værktøjer skal du kontrollere deres forbindelser og tilladelser. Indbyggede værktøjer er muligvis stadig ved at blive klargjort; vent et par sekunder, og prøv igen. |
| Værktøjerne i en ny version vises ikke | Forbrugerslutpunktet leverer kun standardversionen. [Promovér versionen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), eller test den med udviklerslutpunktet. |
| Andet | Følg [Fejlfinding](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) og [Diagnosticér fejl i discovery](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Medtag aldrig tokens i supportanmodninger. |

## Kontrollér din forståelse

1. Hvilket er det administrerede MCP-slutpunkt: Foundry Toolkit eller Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit er VS Code-udvidelsen.*
2. Et værktøj er markeret `require_approval=always`. Vil toolboxen afvise et
   `tools/call` som ingen har godkendt? *Nej. Din agents kode skal bede brugeren
   først.*
3. Hvorfor bruge forbrugerslutpunktet i agenter? *Det leverer altid standard
   versionen, så du kan udgive en ny version uden at ændre agentkoden.*

## Opsummering og næste trin

En Foundry-værktøjskasse samler mange slags værktøjer bag ét MCP-slutpunkt, hvor du er logget på
med Microsoft Entra ID. Du oplistede dens værktøjer med Inspector og Python
uden at køre nogen af dem. Husk at [rydde op](#clean-up-when-you-finish),
og vend derefter tilbage til [læringsforløbet](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
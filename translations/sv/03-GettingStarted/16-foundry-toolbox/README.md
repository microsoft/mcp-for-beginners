# Vad är Foundry Toolbox?

**Valfritt – molnet krävs.** Den här lektionen ingår inte i den kostnadsfria nybörjarvägen.

**Nivå:** Medel; valfritt. **Uppskattad tid:** 15 minuter för de
praktiska stegen om du redan har en toolbox, 30–45 minuter inklusive
läsningen. **Förkunskaper:** [Skapa en klient](../02-client/README.md),
[Inspektera och felsöka en server](../13-mcp-inspector/README.md), och
[Toolkit kontra Toolbox kontra brygga](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Valfri väg:** Efter [Inspektera och felsöka en server](../13-mcp-inspector/README.md);
återgår du till [inlärningsvägen](../README.md#your-learning-path).

> [!WARNING]
> **Kräver Azure (betalda resurser).** Du behöver en Azure-prenumeration, ett
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekt med en toolbox och en distribuerad modell. Dessa resurser kan kosta pengar
> så länge de finns. Hoppa över den här lektionen om du följer den kostnadsfria
> nybörjarvägen; inget senare i kursen är beroende av den.

<!-- Separate callouts. -->

> Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Varning om värdbaserad slutpunkt:** Det målet gäller kursens lokala kod och
verktyg, inte Microsofts värdbaserade tjänst. Den här lektionen bekräftar inte vilken MCP-
version den värdbaserade Foundry Toolbox-slutpunkten använder, och kursen har inte
testat den slutpunkten mot `2026-07-28`. Innan du förlitar dig på något `2026-07-28`
beteende bör du kontrollera
[dokumentationen för Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
och den protokollversion som din klient faktiskt förhandlar fram;
[skriptet i steg 3](#step-3-list-tools-with-python) skriver ut den. Följ dina framsteg i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Rensa upp när du är klar

I den här lektionen läser vi bara från en toolbox, så inga resurser skapas. Om du
skapade en toolbox eller ett projekt enbart för den här lektionen tar du bort det efteråt så att du
slutar betala för det:

1. Rensa åtkomsttokenen från ditt skal (se [steg 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` i PowerShell eller `unset TOKEN` i bash.
2. Ta bort toolboxen med
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` version 1.25 eller senare med `microsoft.foundry` tillägget), eller ta bort den
   från fliken Toolboxes i Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   När du har tagit bort en toolbox slutar dess slutpunkt att fungera.
3. Om du skapade en resursgrupp enbart för den här lektionen tar du bort resursgruppen
   i Azure-portalen, eller kör `azd down` från projektmappen som
   skapade den. `azd down` tar permanent bort allt i den här resursgruppen,
   så kör det inte mot ett delat eller befintligt projekt. Se
   [Rensa upp resurser](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Det här får du lära dig

När du har gått igenom lektionen kan du:

- Förklara vad en Foundry-toolbox är och vilka typer av verktyg den kan gruppera.
- Beskriva hur agenter ansluter till en toolbox.
- Logga in med Microsoft Entra ID och visa en toolbox verktyg med MCP Inspector
  och med en Python MCP-klient.
- Förklara varför `require_approval=always` inte i sig stoppar ett verktygsanrop.

## Toolkit, Toolbox och brygga är olika saker

**Foundry Toolkit** är ett VS Code-tillägg. **Foundry Toolbox** är en hanterad
MCP-slutpunkt i ett Foundry-projekt; det är den som den här lektionen handlar om.
**MCP-bryggan** i [lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
är ett kursmönster där din egen kod skickar MCP-verktyg till en agent. Se
den [jämförande tabellen](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) och
ordlistan [i](../../00-Introduction/glossary.md#foundry-toolbox).

## Vad är en toolbox?

En [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
är en utvald uppsättning verktyg som Foundry exponerar via **en enda MCP-kompatibel
slutpunkt**. Du skapar den en gång i ett Foundry-projekt, och alla agenter eller MCP-klienter
med åtkomst kan hitta och använda dess verktyg. Autentiseringsuppgifterna för varje verktyg finns
i projektanslutningarna, inte i agentens kod.

Varje ändring av en toolbox skapar en oföränderlig **version**. Den första versionen
blir den `default_version`; senare versioner måste befordras innan agenter
kan se dem.

### Verktygstyper som en toolbox kan gruppera

Enligt listan över [verktyg som stöds](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
kan en toolbox kombinera:

- [MCP-servrar](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  inklusive [hanterade MCP-servrar som drivs av anslutningsnamnrymder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Förhandsversion**)
- [OpenAPI-verktyg](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [agent-till-agent- ((A2A)) verktyg](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [webbsökning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), kodtolk, filsökning, webbläsar-
  automatisering, Fabric IQ, Work IQ och påminnelseverktyget
- [Verktygssökning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  som lägger till `tool_search` och `call_tool` hjälpfunktioner för stora toolboxes
- [Färdigheter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Förhandsversion**)

Vissa agentverktyg kan inte ingå i en toolbox, däribland
[funktionsanrop](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Alla verktygstyper är inte tillgängliga i alla regioner eller med alla modeller.

## Så ansluter en toolbox till agenter

Toolboxen är en MCP-server som nås via Streamable HTTP. Anropare skickar en
Microsoft Entra-bärartoken för omfånget `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Textalternativ:* en agent eller MCP-klient skickar MCP-begäranden med en Entra-
token till en enda toolbox-slutpunkt. Toolboxen vidarebefordrar varje anrop till motsvarande
MCP-server, OpenAPI-verktyg, A2A-agent eller inbyggda verktyg med hjälp av autentiseringsuppgifterna
som lagras i projektets anslutningar.

Vanliga sätt att ansluta:

- **Värdbaserade agenter** med Microsofts underhållna
  [Python- och .NET-integreringar](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (se [värdbaserade agenter](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** med [Använd Foundry Toolbox med LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Valfri MCP-klient**, till exempel MCP Inspector eller Python-klienten i den här
  lektionen, för att kontrollera vilka verktyg en toolbox exponerar.

En toolbox har två [slutpunktsmönster](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Roll | Slutpunkt | Används för att |
| --- | --- | --- |
| Konsument | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Ansluta agenter; använder alltid `default_version` |
| Utvecklare | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testa en viss version innan den befordras |

`{project_endpoint}` ser ut så här
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Det är agentens ansvar att inhämta godkännande

En toolbox kan markera ett verktyg som `require_approval=always`. Slutpunkten **blockerar
inte** `tools/call` för det verktyget: en agent kan fortfarande anropa det utan att någon
tillfrågas. Agentens egen kod måste visa användaren verktygets namn och
argument, vänta på ett ja och först därefter göra anropet. En systemprompt ensam
tvingar inte fram detta. Se
[Tillämpa godkännande av verktyg](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
vägledningen om godkännande i [Lägg till en LLM i klienten](../03-llm-client/README.md),
och det typade`yes` godkännandet i
[lektion 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Att visa verktyg kör dem inte. Exemplen i den här lektionen visar bara verktyg.

## Innan du börjar

Du behöver:

- Ett befintligt Foundry-projekt som redan har en toolbox. Följ anvisningarna i
  [Skapa och hantera en toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  eller [snabbstarten för toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Rollen **Foundry User** för projektet
  ([förutsättningar](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Azure CLI [med](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  inloggning `az login` till den klientorganisation som äger projektet.
- Node.js 26.14.0 LTS för MCP Inspector och Python 3.13 för Python-klienten.

### Hämta toolboxens slutpunkt

Använd **konsument-** slutpunkten. Välj ett av följande:

- I VS Code väljer du **Foundry Toolkit** i aktivitetsfältet. Expandera projektet under
  **My Resources**, och expandera sedan **Tools**. På fliken **Toolboxes**
  kopierar du värdet i kolumnen **Endpoint URL** .
- Eller kör `azd ai toolbox show <toolbox-name>` och skapa URL:en utifrån
  konsumentmönstret ovan.

Spara den i en miljövariabel. I PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

I bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Steg 1: Logga in och hämta en token

Inspector behöver en bärartoken. Hämta en kortlivad Entra-token för Foundry och
spara den i en miljövariabel. Lägg aldrig en token i URL:en.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Behandla tokenen som ett lösenord. Skriv inte ut den, dela den inte och checka inte in den.
> Token som skrivs på en kommandorad kan hamna i skalhistoriken eller i
> processlistor, så rensa variabeln när du är klar (se
> [Rensa upp](#clean-up-when-you-finish)).

## Steg 2: Visa verktyg med MCP Inspector

Kör den låsta versionen av Inspector CLI mot toolboxen. Den skickar `tools/list` och
skriver ut resultatet.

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

Varje verktyg i resultatet har ett `name`, ett `description`, en `inputSchema`och dessutom
för toolbox-verktyg, ett värde för `_meta.tool_configuration.require_approval` .
Inspector döljer känsliga huvuden när de skrivs ut. Mer information om Inspector-
alternativ finns i [Inspektera och felsöka en server](../13-mcp-inspector/README.md).

## Steg 3: Visa verktyg med Python

Skriptet [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) loggar in med
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, som återanvänder din `az login` session. Det ansluter till toolboxen, listar alla
verktyg och skriver ut varje verktygs namn, inställning för godkännande och beskrivning. Det
anropar aldrig ett verktyg och skriver aldrig ut tokenen.

Från `16-foundry-toolbox/python` mappen:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Skriptet läser `TOOLBOX_ENDPOINT` från miljön. Du kan i stället kopiera
`.env.example` till `.env` och klistra in slutpunkten där; `.env` ignoreras av
Git. Om variabeln saknas avbryts skriptet innan inloggningen påbörjas.

Kärnan i skriptet skickar tokenen som ett huvud och begär verktygen:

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

`mode="auto"` låter klienten använda den äldre anslutningshandskakningen som reserv om
en server behöver den. Skriptet skriver ut den protokollversion som klienten faktiskt
förhandlade fram, så att du kan se vilken version toolboxen använde.

Exempel på utdata (endast i illustrativt syfte; dina verktygsnamn, versioner och beskrivningar
kommer att skilja sig):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Om `send_email` användes av en agent skulle agentens kod behöva fråga
användaren innan verktyget anropades.

## Andra språk

Microsoft underhåller toolbox-integreringar för **endast Python och .NET,** så den här
lektionen innehåller inga exempel i TypeScript, Java eller Rust. Om du vill anropa en toolbox från
ett annat språk använder du en vanlig MCP Streamable HTTP-klient, hämtar en egen
Entra-token för `https://ai.azure.com/.default`och implementerar kontraktet för värdbaserad agentkörning
själv
([Använda en toolbox med en värdbaserad agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Exempel för andra språk planeras när detta kan visas utan
anpassad inloggningskod.

## Felsökning

| Symptom | Vad du bör kontrollera |
| --- | --- |
| HTTP 401 | Tokenen har upphört att gälla eller använder fel omfång. Hämta en ny token för `https://ai.azure.com/.default`. |
| HTTP 403 | Det finns två åtkomstkontroller: din identitet när den anropar toolboxen och toolboxen när den anropar varje nedströmsverktyg. Kontrollera projektet, versionen och din roll först; se [Autentisering för Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Inga verktyg eller färre än väntat | Kontrollera toolboxens namn och att standardversionen innehåller verktygen. För MCP-, A2A- eller OpenAPI-verktyg kontrollerar du anslutningarna och behörigheterna. Inbyggda verktyg kanske fortfarande håller på att etableras; vänta några sekunder och försök igen. |
| Verktygen i en ny version visas inte | Konsumentslutpunkten visar endast standardversionen. [Befordra versionen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), eller testa den med utvecklarslutpunkten. |
| Något annat | Följ [Felsök](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) och [diagnostisera upptäcktsfel](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Ta aldrig med token i supportförfrågningar. |

## Kontrollera vad du har lärt dig

1. Vilken är den hanterade MCP-slutpunkten: Foundry Toolkit eller Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit är VS Code-tillägget.*
2. Ett verktyg är markerat `require_approval=always`. Kommer verktygslådan att vägra ett
   `tools/call` som ingen har godkänt? *Nej. Koden i din agent måste be användaren
   först.*
3. Varför använda konsumentslutpunkten i agenter? *Den visar alltid standard
   versionen, så att du kan befordra en ny version utan att ändra agentens kod.*

## Sammanfattning och nästa steg

En Foundry Toolbox samlar många olika slags verktyg bakom en MCP-slutpunkt, inloggad
med Microsoft Entra ID. Du listade dess verktyg med Inspector och Python
utan att köra något av dem. Kom ihåg att [städa upp](#clean-up-when-you-finish),
och återvänd sedan till [utbildningsvägen](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Wat is Foundry Toolbox?

**Optioneel – cloud vereist.** Deze les valt buiten het gratis beginnerstraject.

**Niveau:** Gemiddeld; optioneel. **Geschatte planning:** 15 minuten voor de
praktische stappen als je al een toolbox hebt, 30–45 minuten inclusief het
lezen. **Vereiste voorkennis:** [Een client maken](../02-client/README.md),
[Een server inspecteren en debuggen](../13-mcp-inspector/README.md), en
[Toolkit versus Toolbox versus bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Optioneel traject:** Na [Een server inspecteren en debuggen](../13-mcp-inspector/README.md);
keer je terug naar [het leertraject](../README.md#your-learning-path).

> [!WARNING]
> **Azure vereist (betaalde resources).** Je hebt een Azure-abonnement nodig, een
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> -project met een toolbox en een geïmplementeerd model. Deze resources kunnen geld kosten
> zolang ze bestaan. Sla deze les over als je het gratis beginnerstraject volgt;
> niets later in de cursus is ervan afhankelijk.

<!-- Separate callouts. -->

> Deze les is gericht op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Voorbehoud bij gehost eindpunt:** Dit doel geldt voor de lokale code en
tools van deze cursus, niet voor de gehoste service van Microsoft. Deze les bevestigt niet welke MCP-
revisie het gehoste Foundry Toolbox-eindpunt gebruikt, en de cursus heeft dat
eindpunt niet getest met `2026-07-28`. Controleer voordat je op bepaald `2026-07-28`
gedrag vertrouwt de
[documentatie van Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
en de protocolversie waarover je client daadwerkelijk onderhandelt; het
[script uit stap 3](#step-3-list-tools-with-python) geeft die weer. Houd je voortgang bij in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Opruimen wanneer je klaar bent

Deze les leest alleen uit een toolbox en maakt dus geen resources aan. Als je
speciaal voor deze les een toolbox of project hebt gemaakt, verwijder deze dan achteraf zodat je
er niet voor blijft betalen:

1. Wis het toegangstoken uit je shell (zie [stap 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` in PowerShell of `unset TOKEN` in bash.
2. Verwijder de toolbox met de
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 of hoger met de `microsoft.foundry` extensie), of verwijder deze
   via het tabblad Toolboxes in Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Nadat je een toolbox hebt verwijderd, werkt het eindpunt niet meer.
3. Als je alleen voor deze les een resourcegroep hebt gemaakt, verwijder de resourcegroep dan
   in Azure Portal, of voer `azd down` uit in de projectmap die
   deze heeft `azd down` gemaakt. Hiermee wordt alles in die resourcegroep definitief verwijderd,
   dus voer dit niet uit voor een gedeeld of bestaand project. Zie
   [Resources opruimen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Wat je leert

Na deze les kun je:

- uitleggen wat een Foundry-toolbox is en welke typen tools deze kan groeperen.
- beschrijven hoe agents verbinding maken met een toolbox.
- je aanmelden met Microsoft Entra ID en de tools van een toolbox weergeven met MCP Inspector
  en met een Python MCP-client.
- uitleggen waarom `require_approval=always` een toolaanroep niet vanzelf tegenhoudt.

## Toolkit, Toolbox en bridge zijn verschillende dingen

**Foundry Toolkit** is een VS Code-extensie. **Foundry Toolbox** is een beheerd
MCP-eindpunt in een Foundry-project; dat is waar deze les over gaat. De
**MCP-bridge** in [les 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
is een cursuspatroon waarbij je eigen code MCP-tools doorgeeft aan een agent. Zie
de [vergelijkingstabel](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) en
de [begrippenlijst](../../00-Introduction/glossary.md#foundry-toolbox).

## Wat is een toolbox?

Een [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
is een samengestelde set tools die Foundry beschikbaar stelt via **één MCP-compatibel
eindpunt**. Je bouwt deze eenmalig in een Foundry-project, waarna elke agent of MCP-client
met toegang de tools kan ontdekken en gebruiken. De referenties voor elke tool staan
in projectverbindingen, niet in de code van je agent.

Elke wijziging aan een toolbox maakt een onveranderlijke **versie aan**. De eerste versie
wordt de `default_version`; latere versies moeten worden gepromoveerd voordat agents
ze kunnen zien.

### Typen tools die een toolbox kan groeperen

Volgens de [lijst met ondersteunde tools](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
kan één toolbox het volgende combineren:

- [MCP-servers](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  waaronder [beheerde MCP-servers op basis van connectornaamruimten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Preview**)
- [OpenAPI-tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agent-naar-agent (A2A) tools](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Webzoekopdrachten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code-interpreter, bestand zoeken, browser
  automatisering, Fabric IQ, Work IQ en de herinneringstool
- [Tool zoeken](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  waarmee `tool_search` en `call_tool` hulpmiddelen voor grote toolboxes worden toegevoegd
- [Skills](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Preview**)

Sommige agenttools kunnen niet in een toolbox worden opgenomen, waaronder
[functieaanroepen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Niet elk tooltype is beschikbaar in elke regio of met elk model.

## Hoe een toolbox verbinding maakt met agents

De toolbox is een MCP-server die bereikbaar is via Streamable HTTP. Aanroepers sturen een
Microsoft Entra-bearertoken voor de scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Tekstalternatief:* een agent of MCP-client stuurt MCP-verzoeken met een Entra-
token naar één toolbox-eindpunt. De toolbox stuurt elke aanroep door naar de bijbehorende
MCP-server, OpenAPI-tool, A2A-agent of ingebouwde tool, met gebruik van de referenties
die zijn opgeslagen in de projectverbindingen.

Veelgebruikte manieren om verbinding te maken:

- **Gehoste agents** met de door Microsoft onderhouden
  [Python- en .NET-integraties](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (zie [gehoste agents](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** met [Foundry Toolbox gebruiken met LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Elke MCP-client**, zoals MCP Inspector of de Python-client in deze
  les, om te controleren welke tools een toolbox beschikbaar stelt.

Een toolbox heeft twee [eindpuntpatronen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rol | Eindpunt | Gebruik |
| --- | --- | --- |
| Consument | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Verbindt agents; levert altijd de `default_version` |
| Ontwikkelaar | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Test een specifieke versie voordat je deze promoot |

`{project_endpoint}` ziet eruit als
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Goedkeuring is de taak van je agent

Een toolbox kan een tool markeren als `require_approval=always`. Het eindpunt **houdt
de aanroep** `tools/call` van die tool niet tegen: een agent kan deze nog steeds aanroepen zonder dat iemand
om toestemming wordt gevraagd. De eigen code van je agent moet de gebruiker de toolnaam en
argumenten tonen, op toestemming wachten en de aanroep pas daarna uitvoeren. Alleen een systeemprompt
dwingt dit niet af. Zie
[Toolgoedkeuring afdwingen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
de richtlijnen voor goedkeuring in [Een LLM aan je client toevoegen](../03-llm-client/README.md),
en de getypeerde`yes` goedkeuring in
[les 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Tools weergeven voert ze niet uit. De voorbeelden in deze les geven alleen tools weer.

## Voordat je begint

Je hebt nodig:

- Een bestaand Foundry-project met een toolbox. Volg deze instructies om er een te maken:
  [Een toolbox maken en beheren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  of de [snelstartgids voor toolboxes](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- De **Foundry User-** rol voor het project
  ([vereisten](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- De [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  aangemeld bij `az login` de tenant waarvan het project deel uitmaakt.
- Node.js 26.14.0 LTS voor MCP Inspector en Python 3.13 voor de Python-client.

### Het toolbox-eindpunt ophalen

Gebruik het **consumenten-** eindpunt. Een van de opties:

- Selecteer in VS Code **Foundry Toolkit** in de activiteitenbalk. Vouw onder
  **Mijn resources**, je project uit en vervolgens **Tools**. Kopieer op het tabblad **Toolboxes**
  de waarde in de kolom **Eindpunt-URL** .
- Of voer `azd ai toolbox show <toolbox-name>` uit en stel de URL samen volgens het bovenstaande
  consumentenpatroon.

Sla deze op in een omgevingsvariabele. In PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

In bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Stap 1: Aanmelden en een token ophalen

Inspector heeft een bearertoken nodig. Haal een kortlopend Entra-token op voor Foundry en
sla dit op in een omgevingsvariabele. Zet nooit een token in de URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Behandel het token als een wachtwoord. Druk het niet af, deel het niet en commit het niet.
> Tokens die op een opdrachtregel worden getypt, kunnen in de shellgeschiedenis of proceslijst
> terechtkomen. Wis daarom de variabele wanneer je klaar bent (zie
> [Opruimen](#clean-up-when-you-finish)).

## Stap 2: Tools weergeven met MCP Inspector

Voer de vastgezette Inspector CLI uit voor de toolbox. Deze verstuurt `tools/list` en
drukt het resultaat af.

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

Elke tool in het resultaat heeft een `name`, een `description`, een `inputSchema`, en,
voor toolbox-tools, een waarde `_meta.tool_configuration.require_approval` . De
Inspector schermt gevoelige headers af wanneer deze worden afgedrukt. Zie voor meer Inspector-
opties [Een server inspecteren en debuggen](../13-mcp-inspector/README.md).

## Stap 3: Tools weergeven met Python

Het [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script meldt je aan met
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, dat je `az login` sessie opnieuw gebruikt. Het maakt verbinding met de toolbox, geeft alle
tools weer en drukt de naam, goedkeuringsinstelling en beschrijving van elke tool af. Het
roept nooit een tool aan en drukt het token nooit af.

Voer dit uit vanuit de `16-foundry-toolbox/python` map:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Het script leest `TOOLBOX_ENDPOINT` uit de omgeving. Je kunt ook
`.env.example` kopiëren naar `.env` en het eindpunt daar plakken; `.env` wordt genegeerd door
Git. Als de variabele ontbreekt, stopt het script voordat het aanmelden begint.

De kern van het script verstuurt het token als header en vraagt de tools op:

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

`mode="auto"` zorgt ervoor dat de client kan terugvallen op de oudere verbindingshandshake wanneer
een server die nodig heeft. Het script drukt de protocolversie af waarover de client daadwerkelijk
heeft onderhandeld, zodat je kunt zien welke versie je toolbox heeft gebruikt.

Voorbeelduitvoer (uitsluitend ter illustratie; je toolnamen, versie en beschrijvingen
zullen anders zijn):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Als `send_email` door een agent zou worden gebruikt, zou de code van de agent de
gebruiker om toestemming moeten vragen voordat de tool wordt aangeroepen.

## Andere talen

Microsoft onderhoudt toolbox-integraties voor **alleen Python en .NET** , dus deze
les bevat geen voorbeelden voor TypeScript, Java of Rust. Om vanuit
een andere taal een toolbox aan te roepen, gebruik je een gewone MCP Streamable HTTP-client, haal je zelf een
Entra-token op voor `https://ai.azure.com/.default`en implementeer je zelf het runtimecontract voor
gehoste agents
([Een toolbox gebruiken met een gehoste agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Voorbeelden in andere talen zijn gepland zodra dit kan worden getoond zonder
aangepaste aanmeldcode.

## Probleemoplossing

| Symptoom | Wat je moet controleren |
| --- | --- |
| HTTP 401 | Het token is verlopen of heeft de verkeerde scope. Haal een nieuw token op voor `https://ai.azure.com/.default`. |
| HTTP 403 | Er zijn twee toegangscontroles: je identiteit die de toolbox aanroept, en de toolbox die elke downstreamtool aanroept. Controleer eerst het project, de versie en je rol; zie [Verificatie van Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Geen tools of minder dan verwacht | Controleer de naam van de toolbox en of de standaardversie de tools bevat. Controleer bij MCP-, A2A- of OpenAPI-tools de verbindingen en machtigingen. Het kan zijn dat ingebouwde tools nog worden ingericht; wacht enkele seconden en probeer het opnieuw. |
| Hulpmiddelen van een nieuwe versie worden niet weergegeven | Het consumer-eindpunt biedt alleen de standaardversie. [Promoveer de versie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), of test deze met het ontwikkelaarseindpunt. |
| Nog iets | Volg [Problemen oplossen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) en [Diagnoseer fouten bij detectie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Neem nooit tokens op in ondersteuningsverzoeken. |

## Controleer je begrip

1. Wat is het beheerde MCP-eindpunt: Foundry Toolkit of Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit is de VS Code-extensie.*
2. Een tool is gemarkeerd `require_approval=always`. Weigert de toolbox een
   `tools/call` die niemand heeft goedgekeurd? *Nee. De code van je agent moet de gebruiker om toestemming vragen
   voordat er iets gebeurt.*
3. Waarom het consumer-eindpunt in agents gebruiken? *Het biedt altijd de standaard
   versie, zodat je een nieuwe versie kunt promoveren zonder de code van de agent te wijzigen.*

## Samenvatting en volgende stap

Een Foundry-toolbox brengt allerlei soorten tools samen achter één MCP-eindpunt, aangemeld
met Microsoft Entra ID. Je hebt de tools ervan weergegeven met Inspector en Python
zonder er een uit te voeren. Vergeet niet om [op te schonen](#clean-up-when-you-finish),
en ga daarna terug naar [het leertraject](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
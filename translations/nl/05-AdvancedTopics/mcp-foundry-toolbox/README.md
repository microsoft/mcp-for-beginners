# Een gehoste agent bouwen met Foundry Toolbox

**Optioneel – cloud vereist.** Deze les valt buiten het gratis beginnerstraject.

**Fase 5 · Gevorderd · Optioneel.** **Geschatte duur:** 60–90 minuten,
exclusief het beschikbaar maken van cloudresources. **Vereiste voorkennis:**
[Wat is Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(les 3.16) en
[MCP integreren met Foundry-agents](../mcp-foundry-agent-integration/README.md)
(les 5.13).

> [!WARNING]
> **Azure vereist (betaalde resources).** Je hebt een Azure-abonnement, een
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> -project met een toolbox en een geïmplementeerd model nodig. Deze resources kunnen geld kosten
> zolang ze bestaan. Sla deze les over als je het gratis beginnerstraject volgt;
> niets verderop in de cursus is ervan afhankelijk. Volg na afloop de instructies voor
> [Opruimen na afloop](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Deze les is gebaseerd op [MCP-specificatie 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kanttekening bij het gehoste eindpunt:** Dat doel geldt voor de lokale code en
tools van deze cursus, niet voor de gehoste service van Microsoft. In deze les wordt niet vastgesteld welke MCP
versie het gehoste Foundry Toolbox-eindpunt gebruikt, en de cursus heeft
dat eindpunt niet getest met versie `2026-07-28`. De voorbeelden hier gebruiken de toolbox
via de agentbibliotheken van Microsoft, dus ze tonen geen protocolversie.
Voordat je vertrouwt op enig `2026-07-28` gedrag, controleer je de
[documentatie van Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
en voer je het
[listscript van les 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
uit, dat de versie toont waarover je toolbox overeenstemming bereikt. Houd je voortgang bij in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Wat je leert

Na afloop van deze les kun je:

- Een gehoste agent uitvoeren in Python of .NET die zijn tools uit een Foundry-
  toolbox haalt.
- Aantonen dat `require_approval=always` op zichzelf een toolaanroep niet tegenhoudt, en
  een goedkeuringscontrole aan de kant van de aanroeper toevoegen die eerst de gebruiker om toestemming vraagt.
- Een agent vastzetten op één toolboxversie en uitleggen hoe promotie werkt.
- Uitleggen wanneer je tool search inschakelt voor een grote toolbox.
- Beschrijven hoe een toolbox zich namens een gebruiker aanmeldt bij een downstreamtool.

## Toolkit, Toolbox en bridge zijn verschillende dingen

**Foundry Toolkit** is een VS Code-extensie die startcode kan genereren voor een
toolbox. **Foundry Toolbox** is het beheerde MCP-eindpunt dat deze les gebruikt. De
**MCP-bridge** in [les 5.13](../mcp-foundry-agent-integration/README.md) is
een cursuspatroon waarbij je eigen code MCP-tools aan een agent doorgeeft. Bekijk de
[vergelijkingstabel](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
en de woordenlijstvermeldingen voor
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) en
[MCP-bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Zo werken de voorbeelden samen

Elk voorbeeld bestaat uit twee programma's:

- Een **gehoste agent** die het Responses-protocol beschikbaar stelt op
  `http://localhost:8088`. Deze maakt via MCP verbinding met je toolbox met een
  Microsoft Entra-token en laat het model tools kiezen.
- Een kleine **aanroeper** die een vraag naar de agent stuurt. Wanneer de agent een tool wil uitvoeren
  waarvoor goedkeuring nodig is, toont de aanroeper de toolnaam en
  argumenten en vraagt jou om toestemming `y/N` voordat er iets wordt uitgevoerd.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Tekstuele beschrijving:* je stelt de aanroeper een vraag en die stuurt deze naar
de gehoste agent. De agent haalt de tools van de toolbox op. Wanneer het model een
tool kiest waarvoor goedkeuring nodig is, geeft de agent een goedkeuringsverzoek terug in plaats van de tool aan te roepen.
De aanroeper toont je de toolnaam en argumenten en vraagt om `y`.
Je antwoord wordt teruggestuurd in hetzelfde gesprek. De agent voert de tool alleen uit
als je toestemming hebt gegeven; anders antwoordt hij zonder de tool.

| Taal | Gehoste agent | Aanroeper | Goedkeuringscontrole |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

De installatie- en uitvoerstappen staan in de [Python-README](python/README.md) en de
[.NET-README](dotnet/README.md).

## Goedkeuring is jouw verantwoordelijkheid

In een toolbox kun je een tool markeren als `require_approval=always`
([Configureren require_approval voor een tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Die instelling is **metadata**. Het MCP-eindpunt van de toolbox **blokkeert niet**
`tools/call` voor die tool, dus een agent kan deze nog steeds aanroepen zonder dat iemand
om toestemming wordt gevraagd. Een zin in de systeemprompt zoals "vraag altijd eerst"
dwingt dat ook niet af. De code die de agent uitvoert, moet pauzeren, de
gebruiker om toestemming vragen en pas na een ja verdergaan. Zie
[Goedkeuring voor tools afdwingen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

De agentframeworks helpen, maar voeren de controle niet uit:

- In Python `FoundryToolbox` leest `require_approval` de metadata
  van de tool uit wanneer je `approval_mode`niet instelt, en zet een aanroep van die tool om in een
  `mcp_approval_request`.
- In .NET `AddFoundryToolboxes` wikkelt `always` tools in zodat ze een
  goedkeuringsverzoek opleveren in plaats van de tool uit te voeren.

Beide **maken alleen** het verzoek aan. Er moet nog steeds iemand zijn die het aan een persoon toont
en een antwoord terugstuurt. In deze voorbeelden is dat de aanroeper en wordt de beslissing
genomen door één kleine functie die je kunt testen:

- De functie keurt alleen goed als je `y` of `yes`.
- De functie **weigert** al het andere, ook een lege regel.
- De functie **weigert** als er niemand is om het te vragen (bijvoorbeeld wanneer invoer via een pipe wordt doorgegeven of het
  programma in CI wordt uitgevoerd.).
- Het **weigert** een verzoek dat het niet heeft ontvangen, of een verzoek zonder toolnaam of
  argumenten die geen JSON-object zijn.
- Het verstuurt het antwoord als een `mcp_approval_response` met de bijbehorende
  `approval_request_id`, in hetzelfde gesprek (`previous_response_id`).

Python (`approval.py`, ingekort; de volledige versie vermeldt ook waarom het verzoek is geweigerd):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) volgt dezelfde regels in `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Schakel opslag van antwoorden niet uit.** De gehoste agent bewaart elk openstaand
> goedkeuringsverzoek zodat de agent je antwoord eraan kan koppelen. Als de aanroeper
> `"store": false`, slaat de Python-host die status niet op en kan je
> `mcp_approval_response` niet worden gekoppeld. De voorbeelden stellen nooit in `store`.

Learn raadt aan `require_approval: never` tenzij je runtime kan pauzeren,
een antwoord verzamelen en hervatten. Dat kunnen deze voorbeelden, en daarom bewaren ze
`always`dit.

- De goedkeuringsrichtlijnen in [Een LLM aan je client toevoegen](../../03-GettingStarted/03-llm-client/README.md).
- De getypeerde-`yes` goedkeuring in [les 5.13](../mcp-foundry-agent-integration/README.md).
- [Goedkeuring is de taak van je agent](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  in les 3.16.
- De [beveiligingsmodule](../../02-Security/README.md).

## Een toolboxversie vastzetten

Elke wijziging aan een toolbox maakt een nieuwe, onveranderlijke **versie**
([Toolboxversies beheren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
De eerste versie wordt de `default_version`van de toolbox. Latere versies
bereiken agents pas wanneer je er een
[promoveert tot standaardversie](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Een toolbox heeft twee eindpunten
([Het MCP-eindpunt van de toolbox ophalen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rol | Eindpunt | Gedrag |
| --- | --- | --- |
| Consument | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Levert altijd de huidige `default_version` |
| Ontwikkelaar | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Levert precies die versie |

Kies de optie die bij je past
([Het toolboxeindpunt kiezen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **De standaardversie volgen** (consumenteneindpunt). Als je een nieuwe versie promoveert, veranderen
  de tools van je agent zonder dat je deze opnieuw hoeft te implementeren. Beide voorbeelden doen dit standaard.
- **Een versie vastzetten** (ontwikkelaarseindpunt). Je agent behoudt dezelfde tools
  totdat je de configuratie wijzigt. Gebruik dit om een versie te testen voordat je deze
  promoveert, of om wijzigingen geleidelijk per agent uit te rollen.

In het Python-voorbeeld zet je een versie vast door `TOOLBOX_ENDPOINT` in te stellen op het
ontwikkelaarseindpunt; dit heeft voorrang op `TOOLBOX_NAME`. Het .NET-voorbeeld
gebruikt `AddFoundryToolboxes` met een toolboxnaam, waarmee verbinding wordt gemaakt met het consumenteneindpunt
en de standaardversie wordt gevolgd.

## Tools vinden in een grote toolbox

Als een toolbox veel tools bevat, verspilt het doorsturen van al hun beschrijvingen naar het model
context en wordt de kans op verkeerde keuzes groter.
[Tools zoeken](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
lost dit op. Voeg `{"type": "toolbox_search"}` toe aan de toolbox, of selecteer **Tool
zoeken** in Foundry Toolkit. Vervolgens `tools/list` verbergt
de tools in de toolbox en geeft in plaats daarvan twee hulptools terug
([Hoe het zoeken naar tools werkt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` accepteert een zoekopdracht in natuurlijke taal `query` en een optionele `limit`
  (standaard 5, maximum 10) en geeft de best passende tooldefinities terug,
  gerangschikt met BM25.
- `call_tool` voert een gevonden tool uit op basis van de naam.

Learn raadt aan om tools zoeken te gebruiken als een toolbox meer dan 10–15 tools bevat. Om
belangrijke tools gemakkelijk vindbaar te houden, stel je `pin` of `additional_search_text` in voor een tool
([De ontdekking van tools verfijnen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Goedkeuring blijft van toepassing: de controle van de aanroeper toont de **echte** toolnaam en
argumenten in het goedkeuringsverzoek. Lees deze dus zorgvuldig voordat je een
`call_tool` verzoek goedkeurt. De voorbeelden vereisen geen codewijzigingen om tools zoeken te gebruiken.

## Aanmelden namens de gebruiker

Je agent meldt zich altijd bij de toolbox aan met zijn eigen Entra-identiteit (je
ontwikkelaarsreferentie wanneer je lokaal uitvoert). Sommige downstreamtools moeten ook weten
weten **welke gebruiker** het verzoek doet, bijvoorbeeld om alleen de e-mail of
bestanden van die gebruiker te lezen. Je stelt dit in bij de **projectverbinding**, van de tool,
niet in de agentcode ([Microsoft Entra-gebruikersdelegatie configureren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Een verificatietype voor de verbinding kiezen
([Een verificatietype kiezen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Verificatietype | Wie handelt | Opmerkingen |
| --- | --- | --- |
| `UserEntraToken` | Foundry of de agentidentiteit, namens de gebruiker | Gebruikt de gebruikerscontext van het binnenkomende agentverzoek |
| `AgentOnBehalfOfUser` (**Preview**) | De agentidentiteit, namens de gebruiker | Vereist het `AgentBlueprint` eindpuntschema |
| `OAuth2` | De gebruiker meldt zich tijdens het gesprek aan bij de tool | De gebruiker geeft afzonderlijk toestemming via OAuth |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Tekstalternatief:* de gebruiker meldt zich aan bij de client-app, die het
verzoek naar de gehoste agent stuurt. De agent roept de toolbox aan met zijn eigen token en
de call-ID van het verzoek. De toolbox zoekt de verbinding van de tool op, haalt een
gedelegeerd token voor die gebruiker op en roept de downstreamtool aan. De tool retourneert
alleen gegevens die die gebruiker mag zien.

Houd rekening met deze regels:

- De integraties van de gehoste agent geven de call-ID van het verzoek door aan de toolbox
  voor jou (de `x-agent-foundry-call-id` header). Leg deze nooit hard-coded vast en hergebruik er nooit een
  uit een ander verzoek.
- [OpenAPI-tools ondersteunen geen doorgifte van OAuth-identiteit](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  zelfs niet in een toolbox. Gebruik hiervoor anonieme, sleutelgebaseerde of beheerde-identiteitsverificatie.
  voor deze tools.
- Test met twee verschillende gebruikers en controleer of ieder alleen de eigen gegevens ziet.
  Leg tokens of toestemmingslinks niet vast in logs.

Zie voor meer informatie over de concepten
[Opties voor gebruikersdelegatie](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
en
[De agent verbinden met de toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Previewfuncties

Deze toolboxfuncties zijn in **preview**. Ze kunnen veranderen en zijn mogelijk niet
beschikbaar in elke regio:

- **Vaardigheden** (**Preview**):
  [Vaardigheden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Beheerde connectors** (**Preview**): beheerde MCP-servers aangedreven door
  [connectornamespaces](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Langlopende taken** (**Preview**):
  [Langlopende bewerkingen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn koppelt deze functie aan de MCP-specificatie `2025-11-25`. Deze cursus
  heeft dit niet getest met `2026-07-28`; zie
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** authenticatie (**Preview**): zie
  [Aanmelden namens de gebruiker](#sign-in-on-the-users-behalf).

De voorbeelden zijn niet afhankelijk van Preview-functies.

## De voorbeelden uitvoeren

1. Maak een toolbox met ten minste één tool of hergebruik er een. Markeer een tool om te zien of de goedkeuringscontrole
   werkt `require_approval=always`. Volg
   [Het toolbox-eindpunt ophalen](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   in les 3.16.
2. Volg de [Python README](python/README.md) of de
   [.NET README](dotnet/README.md) om `.env`in te stellen, de agent te starten en
   de aanroeper uit te voeren.
3. Stel een vraag waarvoor de goedkeuringstool nodig is. Beantwoord `n` eerst en bevestig dat de
   tool niet wordt uitgevoerd. Stel de vraag daarna opnieuw en beantwoord `y`.
4. Voer de offlinetests uit. Ze controleren de goedkeuringsregels zonder Azure.

## Andere talen

Microsoft onderhoudt toolbox-integraties voor **Python en .NET** alleen, dus deze
les bevat geen voorbeelden voor TypeScript, Java of Rust. Voor een andere taal
is een gewone MCP Streamable HTTP-client nodig, plus een eigen Entra-aanmelding voor
`https://ai.azure.com/.default`en een eigen implementatie van het contract voor de gehoste-agent
runtime
([Een toolbox met een gehoste agent gebruiken](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Voorbeelden voor andere talen zijn gepland. Ze wachten op tests met de
MCP-specificatie `2026-07-28`; volg de voortgang in
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Opruimen wanneer u klaar bent

Verwijder wat u hebt gemaakt om verdere kosten te voorkomen. Gebruik de
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 of hoger met de `microsoft.foundry` extensie):

1. Stop de lokale agent (Ctrl+C) en verwijder uw `.env`
   bestand. Als u de Python-host hebt uitgevoerd, kunt u ook de lokale statusmap ervan verwijderen
   (`~/.agentserver/state_stores`, of de map in `AGENTSERVER_STATE_ROOT`).
2. Verwijder de toolbox. Het eindpunt werkt daarna niet meer:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Als de toolbox is gedeclareerd in uw `azure.yaml`, `azd deploy --all`
   maakt deze de toolbox opnieuw aan; verwijder deze ook uit `azure.yaml` ook.
3. Verwijder eventuele verbindingen die u alleen voor deze les hebt gemaakt:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Als `azd` het Foundry-project voor deze les hebt gemaakt, voert u `azd down` uit vanuit
   die map. Hiermee worden de resourcegroep van het project en
   alles daarin permanent verwijderd, dus voer dit niet uit voor een gedeeld project. Als u
   een **bestaand** project hebt geselecteerd, `azd down` laat
   het project, de resourcegroep en elke gehoste agent die u hebt geïmplementeerd staan; verwijder alles wat u niet meer nodig hebt
   afzonderlijk (bijvoorbeeld in de Foundry-portal).
5. Als u alleen voor deze les een resourcegroep hebt gemaakt, kunt u deze verwijderen in
   plaats daarvan via Azure Portal.

Zie [Resources opruimen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Probleemoplossing

| Symptoom | Wat u moet controleren |
| --- | --- |
| De agent wordt afgesloten met een fout over een ontbrekende instelling | Kopieer `.env.example` naar `.env` en vul alle waarden in. |
| HTTP 401- of 403-fout van de toolbox | Meld u opnieuw aan met `az login`en controleer uw rol in het project. Zie [De agent bij de toolbox verifiëren](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| De agent start, maar heeft geen tools | Controleer `TOOLBOX_NAME` en of de standaardversie tools bevat. Zie [De verbinding oplossen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Er verschijnt geen goedkeuringsprompt | De tool is niet gemarkeerd als `require_approval=always` in de versie die uw agent gebruikt. Controleer de versie of leg deze vast. |
| Het goedkeuringsantwoord wordt afgewezen | De aanroeper heeft het antwoord in een nieuw gesprek verzonden, of opslag was uitgeschakeld. Verzend het met `previous_response_id` en stel `store` niet in op `false`. |
| De aanroeper weigert zonder te vragen | De invoer is niet interactief (omgeleid of via CI). Voer de aanroeper uit in een terminal. |
| Iets anders | Zie [de probleemoplossing van les 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) en [Problemen oplossen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Vermeld nooit tokens in ondersteuningsverzoeken. |

## Controleer uw begrip

1. Een tool is gemarkeerd als `require_approval=always`. Wat voorkomt een niet-goedgekeurde aanroep?
   *Uw code: de aanroeper vraagt het aan de gebruiker en alleen een expliciet ja geeft toestemming.
   Het toolbox-eindpunt blokkeert de aanroep niet.*
2. Uw aanroeper wordt uitgevoerd in CI zonder terminal. Wat moet de goedkeuringscontrole doen?
   *De aanroep weigeren.*
3. U hebt versie 3 van een toolbox gemaakt, maar agents gebruiken nog steeds versie 2. Waarom?
   *Versie 3 is niet als standaardversie ingesteld. Stel deze in als standaard of leg de agents vast op het
   ontwikkelaarseindpunt van versie 3.*
4. Wanneer moet u tool search inschakelen? *Wanneer een toolbox veel tools bevat (In
   wordt aangeraden om dit te gebruiken bij meer dan 10–15).*

## Samenvatting en volgende stap

U hebt een gehoste agent uitgevoerd die zijn tools uit een Foundry-toolbox haalt, en u hebt
in uw eigen code een goedkeuringscontrole toegevoegd, omdat de toolbox
`require_approval`. U hebt ook gezien hoe u versies vastlegt, grote toolboxes doorzoekt
en u namens een gebruiker aanmeldt. Vergeet niet om [op te ruimen](#clean-up-when-you-finish),
en keer daarna terug naar het [overzicht van geavanceerde onderwerpen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
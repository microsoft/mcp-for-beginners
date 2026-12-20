# Skapa en värdbaserad agent med Foundry Toolbox

**Valfritt – molnet krävs.** Den här lektionen ingår inte i det kostnadsfria nybörjarspåret.

**Steg 5 · Avancerad · Valfri.** **Beräknad tid:** 60–90 minuter,
exklusive etablering av molnresurser. **Förkunskaper:**
[Vad är Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lektion 3.16) och
[Integrera MCP med Foundry-agenter](../mcp-foundry-agent-integration/README.md)
(lektion 5.13).

> [!WARNING]
> **Kräver Azure (betalda resurser).** Du behöver en Azure-prenumeration, ett
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekt med en toolbox och en distribuerad modell. Dessa resurser kan kosta pengar
> så länge de finns. Hoppa över den här lektionen om du följer det kostnadsfria nybörjarspåret;
> inget senare i kursen är beroende av den. När du är klar följer du anvisningarna i
> [Rensa upp när du är klar](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Förbehåll för värdbaserade slutpunkter:** Det målet gäller den lokala koden och
verktygen i den här kursen, inte Microsofts värdtjänst. Den här lektionen intygar inte vilken MCP-
version den värdbaserade Foundry Toolbox-slutpunkten använder, och kursen har inte
testat den slutpunkten mot `2026-07-28`. Exemplen här anropar toolboxen
via Microsofts agentbibliotek, så de skriver inte ut någon protokollversion.
Innan du förlitar dig på något `2026-07-28` beteende bör du kontrollera
[dokumentationen för Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
och köra
[listskriptet från lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
som skriver ut den version som toolboxen förhandlar fram. Följ dina framsteg i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Det här får du lära dig

När lektionen är slut kan du:

- Köra en värdbaserad agent i Python eller .NET som hämtar sina verktyg från en Foundry
  toolbox.
- Visa att `require_approval=always` inte i sig hindrar ett verktygsanrop och
  lägga till en godkännandekontroll på anroparens sida som frågar användaren först.
- Låsa en agent till en toolboxversion och förklara hur uppgradering fungerar.
- Förklara när verktygssökning bör aktiveras för en stor toolbox.
- Beskriva hur en toolbox autentiserar sig mot ett nedströmsverktyg på en användares vägnar.

## Toolkit, Toolbox och brygga är olika saker

**Foundry Toolkit** är ett VS Code-tillägg som kan generera startkod för en
toolbox. **Foundry Toolbox** är den hanterade MCP-slutpunkt som används i den här lektionen.
**MCP-bryggan** i [lektion 5.13](../mcp-foundry-agent-integration/README.md) är
ett kursmönster där din egen kod skickar MCP-verktyg till en agent. Se
[jämförelsetabellen](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
och ordlisteposterna för
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) och
[MCP-brygga](../../00-Introduction/glossary.md#mcp-bridge).

## Så hänger exemplet ihop

Varje exempel består av två program:

- En **värdbaserad agent** som tillhandahåller Responses-protokollet på
  `http://localhost:8088`. Den ansluter till din toolbox via MCP med en
  Microsoft Entra-token och låter modellen välja verktyg.
- En liten **anropare** som skickar en fråga till agenten. När agenten vill
  köra ett verktyg som kräver godkännande visar anroparen verktygsnamnet och
  argumenten och frågar dig `y/N` innan något körs.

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

*Textbeskrivning:* du ställer en fråga till anroparen, som skickar den till
den värdbaserade agenten. Agenten listar toolboxens verktyg. När modellen väljer ett
verktyg som kräver godkännande returnerar agenten en godkännandebegäran i stället för att
anropa det. Anroparen visar verktygsnamnet och argumenten och frågar `y`.
Den skickar ditt svar tillbaka i samma konversation. Agenten anropar verktyget
bara om du godkänner; annars svarar den utan verktyget.

| Språk | Värdbaserad agent | Anropare | Godkännandekontroll |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Anvisningar för installation och körning finns i [Python README](python/README.md) och
[.NET README](dotnet/README.md).

## Det är din kod som ansvarar för godkännandet

I en toolbox kan du markera ett verktyg med `require_approval=always`
([Konfigurera require_approval för ett verktyg](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Den inställningen är **metadata**. MCP-slutpunkten i toolboxen **blockerar inte**
`tools/call` för det verktyget, så en agent kan fortfarande anropa det utan att någon blir
tillfrågad. En mening i systemprompten, till exempel ”fråga alltid först”,
genomdriver inte heller något. Koden som kör agenten måste pausa, fråga
användaren och fortsätta först efter ett ja. Se
[Genomdriv godkännande av verktyg](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agentramverken hjälper till, men de utför inte kontrollen:

- I Python `FoundryToolbox` läser `require_approval` metadata
  för verktyget när du inte anger `approval_mode`, och gör ett anrop till det verktyget till en
  `mcp_approval_request`.
- I .NET `AddFoundryToolboxes` omsluter `always` verktyg så att de skapar en
  godkännandebegäran i stället för att köras.

Båda skapar bara **begäran** . Någon måste fortfarande visa den för en person
och skicka tillbaka ett svar. I de här exemplen är det anroparen, och beslutet
fattas av en liten funktion som du kan testa:

- Den godkänner bara om du skriver `y` eller `yes`.
- Den **avslår** allt annat, även en tom rad.
- Den **avslår** om det inte finns någon att fråga (till exempel om indata skickas via en pipe eller om
  programmet körs i CI).
- Den **avslår** en begäran som den inte har tagit emot, eller en där verktygsnamnet saknas eller
  argumenten inte är ett JSON-objekt.
- Den skickar svaret som en `mcp_approval_response` med matchande
  `approval_request_id`, i samma konversation (`previous_response_id`).

Python (`approval.py`, förkortad; den fullständiga versionen skriver även ut varför den avslog):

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

.NET (`ApprovalGate.cs`) följer samma regler i `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Stäng inte av lagring av svar.** Den värdbaserade agenten sparar varje väntande
> godkännandebegäran så att den kan koppla ditt svar till den. Om anroparen skickar
> `"store": false`, sparar Python-värden inte detta tillstånd, och ditt
> `mcp_approval_response` kan inte kopplas till begäran. Exemplen anger aldrig `store`.

Learn rekommenderar att använda `require_approval: never` om inte din körmiljö kan pausa,
samla in ett svar och fortsätta. Exemplen kan det, och därför behåller de
`always`. Jämför detta med kursens övriga material om godkännanden:

- Vägledningen om godkännande i [Lägg till en LLM i klienten](../../03-GettingStarted/03-llm-client/README.md).
- Det typade`yes` godkännandet i [lektion 5.13](../mcp-foundry-agent-integration/README.md).
- [Det är agenten som ansvarar för godkännandet](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  i lektion 3.16.
- Säkerhetsmodulen [säkerhetsmodulen](../../02-Security/README.md).

## Lås en toolboxversion

Varje ändring av en toolbox skapar en ny, oföränderlig **version**
([Hantera toolboxversioner](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Den första versionen blir toolboxens `default_version`. Senare versioner når inte
agenter förrän du
[befordrar en till standard](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

En toolbox har två slutpunkter
([Hämta toolboxens MCP-slutpunkt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Roll | Slutpunkt | Beteende |
| --- | --- | --- |
| Konsument | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Tillhandahåller alltid den aktuella `default_version` |
| Utvecklare | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Tillhandahåller exakt den versionen |

Välj den som passar
([Välj toolboxens slutpunkt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Följ standardversionen** (konsumentslutpunkt). När en ny version befordras ändras
  agentens verktyg utan omdistribution. Båda exemplen gör detta som standard.
- **Lås en version** (utvecklarslutpunkt). Agenten behåller samma verktyg
  tills du ändrar konfigurationen. Använd detta för att testa en version innan du
  befordrar den, eller för att rulla ut ändringar till en agent i taget.

I Python-exemplet låser du en version genom att ange `TOOLBOX_ENDPOINT` till
utvecklarslutpunkten; den har företräde framför `TOOLBOX_NAME`.NET-exemplet
använder `AddFoundryToolboxes` med ett toolboxnamn, vilket ansluter till konsumentens
slutpunkt och följer standardversionen.

## Hitta verktyg i en stor toolbox

När en toolbox innehåller många verktyg slösar det på kontext att skicka alla deras beskrivningar till modellen
och ökar risken för felaktiga val.
[Verktygssökning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
löser det här. Lägg till `{"type": "toolbox_search"}` i toolboxen eller välj **Verktyg
sökning** i Foundry Toolkit. Då `tools/list` döljs toolboxens verktyg och
två hjälparverktyg returneras i stället
([Så fungerar verktygssökning](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` tar en fråga på naturligt språk `query` och en valfri `limit`
  (standardvärde 5, högst 10) och returnerar de verktygsdefinitioner som matchar bäst,
  rangordnade med BM25.
- `call_tool` kör ett upptäckt verktyg efter namn.

Learn rekommenderar verktygssökning när en toolbox har fler än 10–15 verktyg. För att göra
viktiga verktyg enkla att hitta anger du `pin` eller `additional_search_text` på ett verktyg
([Finjustera verktygsupptäckt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Godkännandekontrollen gäller fortfarande: anroparens kontroll visar det **riktiga** verktygsnamnet och
argumenten i godkännandebegäran, så läs dem noga innan du godkänner en
`call_tool` begäran. Exemplen kräver inga kodändringar för att använda verktygssökning.

## Autentisera dig på användarens vägnar

Agenten autentiserar sig alltid till toolboxen med sin egen Entra-identitet (din
utvecklarautentiseringsuppgift när du kör lokalt). Vissa nedströmsverktyg behöver också
veta **vilken användare** som gör förfrågan, till exempel för att bara läsa den användarens e-post eller
filer. Du konfigurerar detta i verktygets **projektanslutning**, inte i agentens
kod ([Konfigurera användardelegering med Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Välj en autentiseringstyp för anslutningen
([Välj en autentiseringstyp](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Autentiseringstyp | Vem agerar | Kommentarer |
| --- | --- | --- |
| `UserEntraToken` | Foundry eller agentidentiteten på användarens vägnar | Använder användarkontexten från den inkommande agentbegäran |
| `AgentOnBehalfOfUser` (**Förhandsversion**) | Agentidentiteten på användarens vägnar | Kräver `AgentBlueprint` slutpunktsschemat |
| `OAuth2` | Användaren loggar in på verktyget under konversationen | Användaren ger sitt samtycke via ett separat OAuth-flöde |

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

*Textbeskrivning:* användaren loggar in i klientappen, som skickar
begäran till den värdbaserade agenten. Agenten anropar toolboxen med sin egen token och
begärans anrops-ID. Toolboxen slår upp verktygets anslutning, hämtar en
delegerad token för användaren och anropar nedströmsverktyget. Verktyget returnerar
bara data som användaren får se.

Tänk på följande regler:

- Integreringarna med den värdbaserade agenten skickar begärans anrops-ID till toolboxen åt
  dig (i `x-agent-foundry-call-id` huvudet). Hårdkoda det aldrig och återanvänd aldrig ett
  från en annan begäran.
- [OpenAPI-verktyg stöder inte OAuth-identitetsvidarebefordran](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  inte ens i en toolbox. Använd anonym autentisering, nyckelbaserad autentisering eller hanterad identitet
  för dem.
- Testa med två olika användare och bekräfta att var och en bara ser sina egna data.
  Logga inte token eller samtyckeslänkar.

Läs mer om begreppen i
[Alternativ för användardelegering](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
och
[Anslut agenten till toolboxen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Förhandsversionsfunktioner

Dessa toolboxfunktioner är i **förhandsversion**. De kan ändras, och de kanske inte
är tillgängliga i alla regioner:

- **Färdigheter** (**Förhandsversion**):
  [Färdigheter](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Hanterade anslutningsappar** (**Förhandsversion**): hanterade MCP-servrar som drivs av
  [namnrymder för anslutningsappar](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Långvariga uppgifter** (**Förhandsversion**):
  [Långvariga åtgärder](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn kopplar den här funktionen till MCP-specifikationen `2025-11-25`. Den här kursen
  har inte testat den mot `2026-07-28`; se
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentisering (**Förhandsversion**): se
  [Logga in som användaren](#sign-in-on-the-users-behalf).

Exemplen är inte beroende av någon funktion i förhandsversion.

## Kör exemplen

1. Skapa eller återanvänd en verktygslåda med minst ett verktyg. Om du vill se godkännandekontrollen
   fungera markerar du ett verktyg `require_approval=always`. Följ
   [Hämta verktygslådans slutpunkt](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   i lektion 3.16.
2. Följ [Python README](python/README.md) eller
   [.NET README](dotnet/README.md) för att konfigurera `.env`, starta agenten och köra
   anroparen.
3. Ställ en fråga som kräver godkännandeverktyget. Svara `n` först och bekräfta att
   verktyget inte körs. Fråga sedan igen och svara `y`.
4. Kör offline-testerna. De kontrollerar godkännandereglerna utan Azure.

## Andra språk

Microsoft underhåller integrationer för verktygslådor för **Python och .NET** endast, så den här
lektionen innehåller inte TypeScript-, Java- eller Rust-exempel. Ett annat språk
skulle behöva en vanlig MCP Streamable HTTP-klient, en egen Entra-inloggning för
`https://ai.azure.com/.default`, och en egen implementering av den värdbaserade agentens
körningsmiljökontrakt
([Använd en verktygslåda med en värdbaserad agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Exempel för andra språk planeras. De inväntar tester mot
MCP-specifikationen `2026-07-28`; följ förloppet i
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Rensa när du är klar

Ta bort det du skapade så att du slipper fortsätta betala för det. Använd
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 eller senare med `microsoft.foundry` tillägget):

1. Stoppa den lokala agenten (Ctrl+C) filen. Om du körde Python-värden kan du även ta bort dess lokala tillståndsmapp `.env`
   . Om du körde Python-värden kan du även ta bort dess lokala tillståndsmapp
   (`~/.agentserver/state_stores`, eller mappen i `AGENTSERVER_STATE_ROOT`).
2. Ta bort verktygslådan. Dess slutpunkt slutar fungera efteråt:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Om verktygslådan deklareras i din `azure.yaml`, `azd deploy --all`
   återskapar den den; ta bort den från `azure.yaml` också.
3. Ta bort eventuella anslutningar som du skapade enbart för den här lektionen:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Om `azd` skapade Foundry-projektet för den här lektionen kör du `azd down` från
   den mappen. Detta tar permanent bort projektets resursgrupp och
   allt i den, så kör inte kommandot mot ett delat projekt. Om du valde
   ett **befintligt** projekt, `azd down` lämnar projektet och dess resursgrupp
   och eventuella värdbaserade agenter som du distribuerat på plats; ta bort dem separat om du inte längre behöver dem
   separat (till exempel i Foundry-portalen).
5. Om du skapade en resursgrupp enbart för den här lektionen kan du ta bort den i
   Azure-portalen i stället.

Se [Rensa resurser](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Felsökning

| Symptom | Vad du ska kontrollera |
| --- | --- |
| Agenten avslutas med ett fel om en inställning saknas | Kopiera `.env.example` till `.env` och fyll i alla värden. |
| HTTP 401 eller 403 från verktygslådan | Logga in igen med `az login`, och kontrollera din roll i projektet. Se [Autentisera agenten mot verktygslådan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agenten startar men saknar verktyg | Kontrollera `TOOLBOX_NAME` och att standardversionen innehåller verktyg. Se [Felsök anslutningen](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Ingen godkännandebegäran visas | Verktyget är inte markerat som `require_approval=always` i den version som agenten använder. Kontrollera versionen eller lås den. |
| Svaret på godkännandebegäran avvisas | Anroparen skickade svaret i en ny konversation eller så var lagring inaktiverad. Skicka det med `previous_response_id` och ange inte `store` till `false`. |
| Anroparen nekar utan att fråga | Inmatningen är inte interaktiv (pipad eller CI). Kör anroparen i en terminal. |
| Något annat | Se [felsökningen i lektion 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) och [Felsök](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Ta aldrig med token i supportärenden. |

## Kontrollera att du förstått

1. Ett verktyg är markerat som `require_approval=always`. Vad förhindrar ett anrop utan godkännande?
   *Din kod: anroparen frågar användaren och endast ett uttryckligt ja godkänner anropet.
   Verktygslådans slutpunkt blockerar inte anropet.*
2. Anroparen körs i CI utan terminal. Vad ska godkännandekontrollen göra?
   *Neka anropet.*
3. Du skapade version 3 av en verktygslåda, men agenter använder fortfarande version 2. Varför?
   *Version 3 har inte angetts som standard. Ange den som standard eller lås agenter till
   utvecklingsslutpunkten för version 3.*
4. När ska du aktivera verktygssökning? *När en verktygslåda har många verktyg (Learn
   rekommenderar fler än 10–15).*

## Sammanfattning och nästa steg

Du körde en värdbaserad agent som hämtar sina verktyg från en Foundry-verktygslåda, och du
lade till en godkännandekontroll i din egen kod eftersom verktygslådan inte tillämpar
`require_approval`. Du såg också hur du låser versioner, söker i stora verktygslådor,
och loggar in som en användare. Kom ihåg att [rensa](#clean-up-when-you-finish),
och gå sedan tillbaka till [översikten Avancerade ämnen](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
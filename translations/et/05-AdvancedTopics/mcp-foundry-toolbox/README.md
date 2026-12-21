# Loo Foundry Toolboxiga majutatud agent

**Valikuline – vajab pilve.** See õppetund ei kuulu tasuta algajate kursuse hulka.

**Etapp 5 · Edasijõudnuile · Valikuline.** **Eeldatav ajakulu:** 60–90 minutit,
pilveressursside ettevalmistamise aeg välja arvatud. **Eeltingimus:**
[Mis on Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(õppetund 3.16) ja
[MCP integreerimine Foundry agentidega](../mcp-foundry-agent-integration/README.md)
(õppetund 5.13).

> [!WARNING]
> **Vajab Azure'i (tasulisi ressursse).** Vajad Azure'i tellimust,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> projekti, milles on toolbox, ja juurutatud mudelit. Nende ressursside kasutamine võib maksta
> nii kaua, kui need on olemas. Kui läbida tasuta algajate
> kursust, jäta see õppetund vahele; ükski kursuse hilisem osa ei sõltu sellest. Kui oled lõpetanud, järgi juhiseid:
> [Kustuta ressursid pärast lõpetamist](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> See õppetund käsitleb [MCP spetsifikatsiooni versiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Majutatud lõpp-punkti puudutav märkus:** See versioon kehtib selle kursuse kohaliku koodi ja
tööriistade, mitte Microsofti majutatud teenuse kohta. Selles õppetunnis ei kinnitata, millist MCP
versiooni majutatud Foundry Toolboxi lõpp-punkt kasutab, ning kursusel pole seda lõpp-punkti
selle versiooni suhtes testitud `2026-07-28`. Siinsed näited kutsuvad toolboxi välja
Microsofti agenditeekide kaudu, seega ei kuva need protokolli versiooni.
Enne kui toetute mingile `2026-07-28` käitumisele, vaadake
[Foundry Toolboxi dokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ja käivitage
[õppetunni 3.16 loendiskript,](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
mis kuvab teie toolboxi läbiräägitava versiooni. Jälgige edenemist jaotises
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Mida õpid

Selle õppetunni lõpuks oskad:

- käivitada Pythonis või .NET-is majutatud agendi, mis saab oma tööriistad Foundry
  toolboxist.
- Näidata, et `require_approval=always` ei takista iseenesest tööriistakutset, ning
  lisada kutsuja poolele kinnituskontrolli, mis küsib enne kasutajalt luba.
- Kinnitada agendi ühe toolboxi versiooni külge ja selgitada, kuidas uue versiooni kasutuselevõtt toimib.
- Selgitada, millal suure toolboxi puhul tööriistaotsing sisse lülitada.
- Kirjeldada, kuidas toolbox kasutaja nimel allavoolu tööriista sisse logib.

## Toolkit, Toolbox ja sild on eri asjad

**Foundry Toolkit** on VS Code'i laiendus, millega saab luua algkoodi
toolboxi jaoks. **Foundry Toolbox** on hallatav MCP lõpp-punkt, mida selles õppetunnis kasutatakse.
**MCP sild** õppetükis [5.13](../mcp-foundry-agent-integration/README.md) on
kursuse muster, mille puhul edastab sinu enda kood MCP tööriistad agendile. Vaata
[võrdlustabelit](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ja sõnastiku kirjeid:
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) ja
[MCP sild](../../00-Introduction/glossary.md#mcp-bridge).

## Kuidas näidis tervikuna toimib

Igas näidises on kaks programmi:

- A **majutatud agent,** mis pakub Responses-protokolli aadressil
  `http://localhost:8088`. See ühendub sinu toolboxiga MCP kaudu, kasutades
  Microsoft Entra luba, ja lubab mudelil tööriistu valida.
- Väike **kutsuja,** mis saadab agendile küsimuse. Kui agent soovib käivitada
  luba vajava tööriista, kuvab kutsuja tööriista nime ja
  argumendid ning küsib sinult enne käivitamist luba. `y/N` enne kui midagi käivitatakse.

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

*Tekstiline kirjeldus:* esitad kutsujale küsimuse ja kutsuja saadab selle
majutatud agendile. Agent loetleb toolboxi tööriistad. Kui mudel valib
luba vajava tööriista, tagastab agent selle käivitamise asemel
kinnitustaotluse. Kutsuja kuvab tööriista nime ja argumendid ning küsib sinult luba. `y`.
Sinu vastus saadetakse tagasi samas vestluses. Agent käivitab tööriista
ainult siis, kui andsid loa; vastasel juhul vastab ta tööriista kasutamata.

| Keel | Majutatud agent | Kutsuja | Kinnituskontroll |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Seadistamis- ja käivitamisjuhised leiad failidest [Python README](python/README.md) ja
[.NET README](dotnet/README.md).

## Kinnituse küsimine on sinu koodi ülesanne

Toolboxis saad tööriista märkida valikuga `require_approval=always`
([Configure require_approval tööriista jaoks](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
See säte on **metaandmed**. Toolboxi MCP lõpp-punkt **ei blokeeri**
`tools/call` selle tööriista käivitamist, seega saab agent seda ikkagi ilma kelleltki luba
küsimata kasutada. Ka süsteemiviiba lause „küsi alati enne luba” ei taga
selle järgimist. Agenti käivitav kood peab peatuma, kasutajalt luba küsima ja
jätkama alles pärast jaatavat vastust. Vt
[Tööriista kasutamise kinnituse jõustamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agendiraamistikud on abiks, kuid nemad ei tee kontrolli:

- Pythonis `FoundryToolbox` loeb `require_approval` tööriista metaandmeid
  kui sa ei määra `approval_mode`, ja muudab selle tööriista käivitamise kinnitustaotluseks.
  `mcp_approval_request`.
- .NET-is `AddFoundryToolboxes` mähistab `always` tööriistad nii, et need tagastavad käivitamise asemel
  kinnitustaotluse.

Mõlemad ainult **loovad** taotluse. Keegi peab selle inimesele kuvama
ja vastuse tagasi saatma. Nendes näidistes teeb seda kutsuja ning otsuse
langetab üks väike funktsioon, mida saab testida:

- See kiidab heaks ainult siis, kui sisestad `y` või `yes`.
- See **keeldub** kõigest muust, sealhulgas tühjast reast.
- See **keeldub** siis, kui pole kedagi, kellelt küsida, (näiteks kui sisend suunatakse programmi või
  programm käivitatakse CI-s).
- See **keeldub** taotlusest, mida see ei saanud, või taotlusest, milles puudub tööriista nimi või
  mille argumendid pole JSON-objekt.
- See saadab vastuse objektina `mcp_approval_response` koos sobiva
  `approval_request_id`ga samas vestluses (`previous_response_id`).

Python (`approval.py`, lühendatud versioon; täisversioon kuvab ka keeldumise põhjuse):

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

.NET (`ApprovalGate.cs`) järgib samu reegleid failis `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Ära lülita vastuste salvestamist välja.** Majutatud agent hoiab iga ootel
> kinnitustaotluse alles, et seostada sinu vastus sellega. Kui kutsuja saadab
> `"store": false`, ei salvesta Pythoni host seda olekut ja sinu
> `mcp_approval_response` ei saa taotlusega seostada. Näidised ei määra kunagi `store`.

Learn soovitab kasutada `require_approval: never` välja arvatud juhul, kui käituskeskkond võimaldab peatuda,
vastust koguda ja jätkata. Need näidised seda võimaldavad, seepärast jätavadki need alles
`always`. Võrdle seda kursuse muu kinnitusi käsitleva materjaliga:

- Kinnitamise juhised jaotises [LLM-i lisamine kliendile](../../03-GettingStarted/03-llm-client/README.md).
- Tüübitud`yes` kinnitus õppetükis [5.13](../mcp-foundry-agent-integration/README.md).
- [Kinnituse küsimine on agendi ülesanne](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  õppetükis 3.16.
- Moodul [turvalisuse kohta](../../02-Security/README.md).

## Kinnita toolboxi versioon

Iga toolboxi muudatus loob uue muutmatu **versiooni**
([Toolboxi versioonide haldamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Esimesest versioonist saab toolboxi `default_version`. Hilisemad versioonid ei
jõua agentideni enne, kui
[määrad ühe vaikeversiooniks](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Toolboxil on kaks lõpp-punkti
([Toolboxi MCP lõpp-punkti hankimine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Roll | Lõpp-punkt | Käitumine |
| --- | --- | --- |
| Tarbija | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Pakub alati praegust `default_version` |
| Arendaja | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Pakub täpselt seda versiooni |

Vali sobiv lõpp-punkt
([Vali toolboxi lõpp-punkt](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Kasuta vaikeversiooni** (tarbija lõpp-punkti). Uue versiooni kasutuselevõtt muudab
  agendi tööriistu ilma uut juurutust tegemata. Mõlemad näidised toimivad vaikimisi nii.
- **Kinnita versioon** (arendaja lõpp-punkti). Sinu agendil jäävad samad tööriistad
  kuni muudad selle konfiguratsiooni. Kasuta seda versiooni testimiseks enne
  selle kasutuselevõttu või muudatuste järkjärguliseks levitamiseks agentide kaupa.

Pythoni näidises kinnita versioon, määrates `TOOLBOX_ENDPOINT` väärtuseks
arendaja lõpp-punkti; see on ülimuslik valiku `TOOLBOX_NAME`suhtes. .NET-i näidis
kasutab `AddFoundryToolboxes` toolboxi nimega, mis loob ühenduse tarbija
lõpp-punktiga ja järgib vaikeversiooni.

## Tööriistade leidmine suures toolboxis

Kui toolboxis on palju tööriistu, raiskab kõigi nende kirjelduste mudelile saatmine
konteksti ja suurendab vale valiku tõenäosust.
[Tööriistaotsing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
lahendab selle probleemi. Lisa toolboxi `{"type": "toolbox_search"}` või vali Foundry Toolkitis **Tööriista
otsing** . Seejärel `tools/list` peidab toolboxi tööriistad ja
tagastab selle asemel kaks abitööriista
([Kuidas tööriistaotsing toimib](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` võtab loomulikus keeles päringu `query` ja valikulise parameetri `limit`
  (vaikimisi 5, maksimaalselt 10) ning tagastab kõige paremini sobivate tööriistade määratlused,
  järjestatuna BM25 alusel.
- `call_tool` käivitab leitud tööriista nime järgi.

Learn soovitab tööriistaotsingut, kui toolboxis on üle 10–15 tööriista. Et hoida
olulised tööriistad hõlpsasti leitavana, määra `pin` või `additional_search_text` tööriista jaoks
([Tööriistade leidmise häälestamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Kinnitamise nõue kehtib endiselt: kutsuja kontroll näeb **tegelikku** tööriista nime ja
kinnitustaotluse argumente, seega loe need enne loa andmist hoolikalt läbi.
`call_tool` Näidiste tööriistaotsingu kasutamiseks pole vaja koodi muuta.

## Logi kasutaja nimel sisse

Sinu agent logib toolboxi alati sisse oma Entra identiteediga (sinu
arendaja identimisteabega, kui käivitad seda kohapeal). Mõned allavoolu tööriistad peavad samuti
teadma, **milline kasutaja** päringu esitab, näiteks selleks, et lugeda ainult selle kasutaja e-kirju või
faile. Seadista see tööriista **projektipõhises ühenduses,**, mitte agendi
koodis ([Microsoft Entra kasutaja delegeerimise seadistamine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Vali ühenduse autentimistüüp
([Autentimistüübi valimine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Autentimistüüp | Kelle nimel tegutsetakse | Märkused |
| --- | --- | --- |
| `UserEntraToken` | Foundry või agendi identiteet kasutaja nimel | Kasutab saabuva agendipäringu kasutajakonteksti |
| `AgentOnBehalfOfUser` (**Eelversioon**) | Agendi identiteet kasutaja nimel | Vajab `AgentBlueprint` lõpp-punkti skeemi |
| `OAuth2` | Kasutaja logib vestluse käigus tööriista sisse | Kasutaja annab nõusoleku eraldi OAuth-voos |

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

*Tekstiline kirjeldus:* kasutaja logib kliendirakendusse sisse, mis saadab
päringu majutatud agendile. Agent kutsub toolboxi välja oma loa ja
päringu kutse ID-ga. Toolbox otsib üles tööriista ühenduse, hangib
selle kasutaja delegeeritud loa ja kutsub allavoolu tööriista. Tööriist tagastab
ainult andmed, mida see kasutaja näha tohib.

Pea meeles järgmisi reegleid:

- Majutatud agendi integratsioonid edastavad päringu kutse ID toolboxile
  sinu eest (päise `x-agent-foundry-call-id` päise)jaoks. Ära seda kunagi kõvakodeeri ega kasuta uuesti
  teisest päringust.
- [OpenAPI tööriistad ei toeta OAuthi identiteedi edastamist](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  isegi toolboxis. Kasuta nende autentimiseks anonüümset, võtmega või hallatava identiteediga meetodit.
  Katseta kahe eri kasutajaga ja veendu, et kumbki näeb ainult oma andmeid.
- Ära logi lube ega nõusolekulinke.
  Mõistete kohta vaata jaotist

Mõisted leiad jaotisest
[Kasutaja delegeerimise valikud](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
ja
[Agendi ühendamine toolboxiga](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Eelversiooni funktsioonid

Need toolboxi funktsioonid on **eelversioonis**. Need võivad muutuda ning ei pruugi
olla saadaval kõigis regioonides:

- **Oskused** (**Eelvaade**):
  [Oskused](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Hallatavad konnektorid** (**Eelvaade**): hallatavad MCP-serverid, mida toetavad
  [konnektorite nimeruumid](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Pikaajalised ülesanded** (**Eelvaade**):
  [Pikaajalised toimingud](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn seob selle funktsiooni MCP spetsifikatsiooniga `2025-11-25`. See kursus
  pole seda katsetanud järgmisega `2026-07-28`; vaata
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentimine (**Eelvaade**): vaata
  [Logi sisse kasutaja nimel](#sign-in-on-the-users-behalf).

Näidised ei sõltu ühestki eelvaatefunktsioonist.

## Näidiste käivitamine

1. Loo või kasuta uuesti tööriistakasti, milles on vähemalt üks tööriist. Et näha, kas heakskiidukontroll
   toimib, märgi üks tööriist `require_approval=always`. Järgi
   [Hangi tööriistakasti lõpp-punkt](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   õppetunnis 3.16.
2. Järgi [Python README-d](python/README.md) või
   [.NET README-d](dotnet/README.md) seadistamiseks `.env`, käivita agent ja käivita
   kutsuja.
3. Esita küsimus, mis vajab heakskiidutööriista. Vasta `n` esmalt ja kinnita, et
   tööriist ei käivitu. Seejärel küsi uuesti ja vasta `y`.
4. Käivita võrguühenduseta testid. Need kontrollivad heakskiidureegleid ilma Azure'ita.

## Muud keeled

Microsoft haldab tööriistakasti integratsioone ainult keeltega **Python ja .NET** jaoks, seega see
õppetund ei sisalda TypeScripti, Java ega Rusti näidiseid. Teine keel
vajaks lihtsat MCP Streamable HTTP klienti, enda Entra sisselogimist
`https://ai.azure.com/.default`ja enda juurutatud agendi
käitusaja lepingut
([Kasuta tööriistakasti koos hostitud agendiga](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Teiste keelte näidised on plaanis. Nende avaldamist oodatakse, kuni on katsetatud vastavust
MCP spetsifikatsioonile `2026-07-28`; jälgi edenemist
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Puhastamine pärast lõpetamist

Kustuta loodud ressursid, et nende eest enam mitte maksta. Kasuta
[Azure Developer CLI-d](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` versiooni 1.25 või uuemat koos `microsoft.foundry` laiendiga):

1. Peata kohalik agent (Ctrl+C) fail. Kui käivitasid `.env`
   faili. Kui käivitasid Pythoni hosti, võid kustutada ka selle kohaliku oleku kausta
   (`~/.agentserver/state_stores`või kausta `AGENTSERVER_STATE_ROOT`).
2. Kustuta tööriistakast. Selle lõpp-punkt lakkab seejärel töötamast:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Kui tööriistakast on deklareeritud sinu `azure.yaml`, `azd deploy --all`
   loob selle uuesti; eemalda see ka `azure.yaml` samuti.
3. Kustuta kõik ühendused, mille lõid ainult selle õppetunni jaoks:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Kui `azd` lõid selle õppetunni jaoks Foundry projekti, käivita `azd down` selles
   kaustas. See kustutab jäädavalt projekti ressursirühma ja
   kõik selles sisalduva, seega ära käivita seda jagatud projekti puhul. Kui valisid
   olemasoleva **olemasoleva** projekti, `azd down` jätab projekti ja selle ressursirühma alles
   ning kõik juurutatud hostitud agendid; kustuta eraldi need, mida sa enam ei vaja
   eraldi (näiteks Foundry portaalis).
5. Kui lõid ainult selle õppetunni jaoks ressursirühma, võid selle kustutada ka
   Azure'i portaalis.

Vaata [Ressursside koristamine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Tõrkeotsing

| Sümptom | Mida kontrollida |
| --- | --- |
| Agent sulgub puuduva sätte veaga | Kopeeri `.env.example` sellesse `.env` ja täida kõik väärtused. |
| Tööriistakastist saadakse HTTP 401 või 403 | Logi uuesti sisse `az login`ja kontrolli oma rolli projektis. Vaata [Agendi autentimine tööriistakasti jaoks](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent käivitub, kuid sellel pole tööriistu | Kontrolli `TOOLBOX_NAME` ja veendu, et vaikeversioonis on tööriistad. Vaata [Ühenduse tõrkeotsing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Heakskiidupäringut ei kuvata | Tööriist pole märgitud `require_approval=always` versioonis, mida agent kasutab. Kontrolli versiooni või kinnita see. |
| Heakskiidu vastus lükatakse tagasi | Kutsuja saatis vastuse uues vestluses või salvestusruum oli välja lülitatud. Saada see koos `previous_response_id` ja ära määra `store` väärtuseks `false`. |
| Kutsuja keeldub küsimata | Sisend pole interaktiivne (torujuhtmest või CI-st). Käivita kutsuja terminalis. |
| Kõik muu | Vaata [õppetunni 3.16 tõrkeotsingut](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) ja [Tõrkeotsing](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Ära kunagi lisa tugipäringutesse tokeneid. |

## Kontrolli oma arusaamist

1. Tööriist on märgitud `require_approval=always`. Mis takistab heakskiiduta kutset?
   *Sinu kood: kutsuja küsib kasutajalt ja heakskiiduks piisab ainult selgesõnalisest jah-vastusest.
   Tööriistakasti lõpp-punkt ei blokeeri kutset.*
2. Sinu kutsuja töötab CI-s ilma terminalita. Mida peaks heakskiidukontroll tegema?
   *Keelama kutse.*
3. Lõid tööriistakasti versiooni 3, kuid agendid kasutavad endiselt versiooni 2. Miks?
   *Versiooni 3 pole vaikeversiooniks ülendatud. Ülenda see või kinnita agendid
   versiooni 3 arendaja lõpp-punkti külge.*
4. Millal tuleks tööriistaotsing sisse lülitada? *Kui tööriistakastis on palju tööriistu (Õppematerjal
   soovitab seda, kui tööriistu on rohkem kui 10–15).*

## Kokkuvõte ja järgmine samm

Käivitasid hostitud agendi, mis hangib tööriistad Foundry tööriistakastist, ja
lisasid oma koodi heakskiidukontrolli, sest tööriistakast seda ei jõusta
`require_approval`. Samuti nägid, kuidas versioone fikseerida, suuri tööriistakaste otsida,
ja kasutaja nimel sisse logida. Pea meeles [ressursid koristada](#clean-up-when-you-finish),
seejärel naase [Täpsemate teemade ülevaatesse](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
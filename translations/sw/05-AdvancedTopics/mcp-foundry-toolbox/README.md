# Jenga wakala mwenyeji ukitumia Foundry Toolbox

**Hiari – huduma za wingu zinahitajika.** Somo hili halipo kwenye mkondo wa bure wa wanaoanza.

**Hatua ya 5 · Ya juu · Hiari.** **Makadirio ya muda:** dakika 60–90,
bila kujumuisha usanidi wa huduma za wingu. **Sharti la awali:**
[Foundry Toolbox ni nini?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(somo la 3.16) na
[Unganisha MCP na mawakala wa Foundry](../mcp-foundry-agent-integration/README.md)
(somo la 5.13).

> [!WARNING]
> **Azure inahitajika (rasilimali za kulipia).** Unahitaji usajili wa Azure,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> mradi wenye toolbox na modeli iliyowekwa. Rasilimali hizi zinaweza kugharimu pesa
> zinapokuwa bado zinatumika. Ruka somo hili ikiwa unafuata mkondo wa bure wa wanaoanza;
> hakuna somo la baadaye kwenye kozi linalolitegemea. Ukimaliza, fuata maelekezo ya
> [Kusafisha ukimaliza](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahadhari kuhusu endpoint mwenyeji:** Lengo hilo linatumika kwa msimbo wa ndani na
zana za kozi hii, si huduma mwenyeji ya Microsoft. Somo hili halithibitishi ni toleo gani la MCP
ambalo endpoint ya Foundry Toolbox mwenyeji hutumia, na kozi hii haija
jaribu endpoint hiyo dhidi ya `2026-07-28`. Sampuli zilizo hapa hupiga simu kwa toolbox
kupitia maktaba za mawakala za Microsoft, kwa hiyo hazichapishi toleo la itifaki.
Kabla ya kutegemea tabia yoyote ya `2026-07-28` tabia, angalia
[nyaraka za Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
na utekeleze
[script ya orodha ya somo la 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
inayochapisha toleo ambalo toolbox yako inakubaliana nalo. Fuatilia maendeleo katika
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Utajifunza nini

Mwisho wa somo hili, utaweza:

- Kuendesha wakala mwenyeji katika Python au .NET anayopata zana zake kutoka kwa
  toolbox.
- Kuonyesha kwamba `require_approval=always` haizuii simu ya zana yenyewe, na
  kuongeza ukaguzi wa idhini upande wa mwitaji unaomuuliza mtumiaji kwanza.
- Kufunga wakala kwenye toleo moja la toolbox, na kueleza jinsi uendelezaji wa toleo unavyofanya kazi.
- Kueleza wakati wa kuwasha utafutaji wa zana kwa toolbox kubwa.
- Kueleza jinsi toolbox inavyoingia kwenye zana ya nyuma kwa niaba ya mtumiaji.

## Toolkit, Toolbox na bridge ni vitu tofauti

**Foundry Toolkit** ni kiendelezi cha VS Code kinachoweza kutengeneza msimbo wa kuanzia kwa
toolbox. **Foundry Toolbox** ni endpoint ya MCP inayodhibitiwa ambayo somo hili linatumia. The
**MCP bridge** katika [somo la 5.13](../mcp-foundry-agent-integration/README.md) ni
muundo wa kozi ambapo msimbo wako hupitisha zana za MCP kwa wakala. Tazama
[jedwali la ulinganisho](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
na vipengee vya faharasa vya
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) na
[MCP bridge](../../00-Introduction/glossary.md#mcp-bridge).

## Jinsi sampuli inavyounganishwa

Kila sampuli ina programu mbili:

- A **wakala mwenyeji** anayetoa itifaki ya Responses kwenye
  `http://localhost:8088`. Huunganisha kwenye toolbox yako kupitia MCP kwa kutumia tokeni ya
  Microsoft Entra na kuruhusu modeli kuchagua zana.
- A **mwitaji** mdogo anayetuma swali kwa wakala. Wakati wakala anapotaka
  kutekeleza zana inayohitaji idhini, mwitaji huonyesha jina la zana na
  hoja zake na kukuuliza `y/N` kabla ya chochote kutekelezwa.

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

*Maelezo ya maandishi:* unamuuliza mwitaji swali, naye kulituma kwa
wakala mwenyeji. Wakala huorodhesha zana za toolbox. Modeli inapochagua zana
inayohitaji idhini, wakala hurudisha ombi la idhini badala ya
kuiita. Mwitaji hukuonyesha jina la zana na hoja zake na kukuomba `y`.
Jibu lako hutumwa tena katika mazungumzo yale yale. Wakala huita zana
ikiwa tu umeidhinisha; la sivyo hujibu bila kutumia zana hiyo.

| Lugha | Wakala mwenyeji | Mwitaji | Ukaguzi wa idhini |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Hatua za usanidi na uendeshaji ziko kwenye [README ya Python](python/README.md) na
[README ya .NET](dotnet/README.md).

## Idhini ni jukumu la msimbo wako

Katika toolbox, unaweza kuweka alama kwenye zana `require_approval=always`
([Sanidi require_approval kwenye zana](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Mpangilio huo ni **metadata**. Endpoint ya MCP ya toolbox **haizuii**
`tools/call` zana hiyo, kwa hiyo wakala bado anaweza kuiita bila mtu yeyote
kuulizwa. Sentensi katika prompti ya mfumo kama vile “uliza kwanza kila wakati”
hailazimishi hilo pia. Msimbo unaoendesha wakala lazima usimame, umuulize
mtumiaji, kisha uendelee tu baada ya jibu la ndiyo. Tazama
[Lazimisha idhini ya zana](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Mifumo ya mawakala husaidia, lakini siyo ukaguzi wenyewe:

- Katika Python, `FoundryToolbox` husoma `require_approval` metadata
  ya zana usipoweka `approval_mode`, na kubadilisha mwito wa zana hiyo kuwa
  `mcp_approval_request`.
- Katika .NET, `AddFoundryToolboxes` hufunga `always` zana ili zitoe
  ombi la idhini badala ya kutekelezwa.

Vyote viwili **huunda** ombi tu. Bado kuna haja ya kulionyesha kwa mtu
na kutuma jibu lake. Katika sampuli hizi, mwitaji ndiye hufanya hivyo, na uamuzi
hufanywa na chaguo-msingi moja dogo unaloweza kulijaribu:

- Huidhinisha tu unapochapa `y` au `yes`.
- Hukataa **chochote kingine** , ikiwemo mstari tupu.
- Hukataa **wakati hakuna mtu wa kuuliza** kwa mfano, ingizo limeelekezwa kutoka kwa bomba au (programu inaendeshwa katika CI
  .).
- Hukataa **ombi ambalo halikupokea, au ombi lisilo na jina la zana au** lenye hoja ambazo si kitu cha JSON.
  Hutuma jibu kama
- yenye `mcp_approval_response` inayolingana, katika mazungumzo yale yale
  `approval_request_id`Python (`previous_response_id`).

, toleo lililofupishwa; toleo kamili pia huchapisha sababu ya kukataa (`approval.py`.NET):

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

hufuata kanuni zilezile katika (`ApprovalGate.cs`) Usizime uhifadhi wa majibu `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Wakala mwenyeji huhifadhi kila ombi la idhini linalosubiri ili aweze kulinganisha jibu lako nalo. Ikiwa mwitaji atatuma.** , mwenyeji wa Python hauhifadhi hali hiyo, na
> haiwezi kulinganishwa. Sampuli haziweki kamwe
> `"store": false`Learn inapendekeza kutumia
> `mcp_approval_response` isipokuwa mazingira yako ya uendeshaji yanaweza kusimama, `store`.

kukusanya jibu na kuendelea. Sampuli hizi zinaweza kufanya hivyo, ndiyo maana huhifadhi `require_approval: never` . Linganisha hili na nyenzo nyingine za idhini za kozi:
Mwongozo wa idhini katika
`always`Ongeza LLM kwa mteja wako

- Idhini ya aina maalum katika [somo la 5.13](../../03-GettingStarted/03-llm-client/README.md).
- Idhini ni jukumu la wakala wako`yes` katika somo la 3.16. [Moduli ya](../mcp-foundry-agent-integration/README.md).
- [usalama](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Funga toleo la toolbox
- Kila mabadiliko kwenye toolbox huunda toleo jipya lisilobadilika la [Dhibiti matoleo ya toolbox](../../02-Security/README.md).

## Toleo la kwanza huwa

la toolbox. Matoleo ya baadaye hayawafikii mawakala hadi **utakapopandisha moja kuwa chaguo-msingi**
([Toolbox ina endpoint mbili](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Pata endpoint ya MCP ya toolbox `default_version`Jukumu
Endpoint
[Tabia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Mtumiaji
([Hutoa toleo la sasa kila wakati](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Msanidi programu | Hutoa toleo hilo pekee | Chagua ile inayokufaa |
| --- | --- | --- |
| Chagua endpoint ya toolbox | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Fuata chaguo-msingi `default_version` |
| endpoint ya mtumiaji | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | . Kupandisha toleo jipya hubadilisha |

zana za wakala wako bila kusambaza upya. Sampuli zote mbili hufanya hivi kwa chaguo-msingi.
([Funga toleo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **endpoint ya msanidi programu** (. Wakala wako huhifadhi zana zilezile)hadi ubadilishe usanidi wake. Tumia hili kujaribu toleo kabla ya
  kulipandisha, au kusambaza mabadiliko hatua kwa hatua kwa wakala mmoja kwa wakati.
- **Katika sampuli ya Python, funga toleo kwa kuweka** (kuwa)endpoint ya msanidi programu; ina kipaumbele kuliko
  . Sampuli ya .NET
  hutumia

pamoja na jina la toolbox, linalounganisha kwenye endpoint ya mtumiaji `TOOLBOX_ENDPOINT` na kufuata toleo chaguo-msingi.
Tafuta zana katika toolbox kubwa `TOOLBOX_NAME`Toolbox inapokuwa na zana nyingi, kutuma maelezo yake yote kwa modeli
hutumia muktadha bila faida na kufanya uchaguzi usio sahihi uwezekane zaidi. `AddFoundryToolboxes` Utafutaji wa zana
hutatua hili. Ongeza

## kwenye toolbox, au chagua

Utafutaji wa
zana
[katika Foundry Toolkit. Kisha](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
huficha zana za toolbox na `{"type": "toolbox_search"}` kurudisha zana mbili saidizi badala yake **Jinsi utafutaji wa zana unavyofanya kazi
hupokea lugha ya kawaida** na `tools/list` ya hiari
chaguo-msingi ni 5, kiwango cha juu ni 10
([na kurudisha ufafanuzi wa zana zinazolingana zaidi,](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` uliopangwa kwa kutumia BM25. `query` huendesha zana iliyogunduliwa kwa jina lake. `limit`
  (Learn inapendekeza utafutaji wa zana wakati toolbox ina zana zaidi ya 10–15. Ili kuweka) zana muhimu ziwe rahisi kupatikana, weka
  au
- `call_tool` kwenye zana

Boresha ugunduzi wa zana
Idhini bado inatumika: ukaguzi wa mwitaji huona jina la zana `pin` halisi `additional_search_text` na
([hoja katika ombi la idhini, kwa hiyo zisome kwa makini kabla ya kuidhinisha](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

ombi. Sampuli hazihitaji mabadiliko ya msimbo ili kutumia utafutaji wa zana. **Ingia kwa niaba ya mtumiaji** Wakala wako huingia kwenye toolbox kila mara kwa kutumia utambulisho wake wa Entra
kitambulisho chako cha
`call_tool` msanidi programu unapoendesha ndani ya kifaa

## . Baadhi ya zana za nyuma pia zinahitaji

kujua (ni mtumiaji gani
anayeuliza, kwa mfano ili kusoma barua pepe za mtumiaji huyo pekee au)faili zake. Unaweka hili kwenye
muunganisho wa mradi **wa zana,** si katika msimbo wa wakala
Sanidi ukabidhi wa mtumiaji wa Microsoft Entra **Chagua aina ya uthibitishaji wa muunganisho**, Chagua aina ya uthibitishaji
Aina ya uthibitishaji ([Nani hutenda](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Maelezo
([Foundry au utambulisho wa wakala, kwa niaba ya mtumiaji](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Hutumia muktadha wa mtumiaji kutoka kwenye ombi linaloingia kwa wakala | Onyesho la kuchungulia | Utambulisho wa wakala, kwa niaba ya mtumiaji |
| --- | --- | --- |
| `UserEntraToken` | Inahitaji | mpangilio wa endpoint |
| `AgentOnBehalfOfUser` (**Mtumiaji huingia kwenye zana wakati wa mazungumzo**) | Mtumiaji hukamilisha idhini tofauti ya OAuth | Maelezo ya maandishi `AgentBlueprint` mtumiaji huingia kwenye programu ya mteja, ambayo hutuma ombi la |
| `OAuth2` | kwa wakala mwenyeji. Wakala huita toolbox kwa tokeni yake na | kitambulisho cha mwito wa ombi. Toolbox hutafuta muunganisho wa zana, hupata |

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

*tokeni iliyokabidhiwa kwa mtumiaji huyo, na kuiita zana ya nyuma. Zana hurejesha:* data tu ambayo mtumiaji huyo anaruhusiwa kuona.
Kumbuka kanuni hizi:
Miunganisho ya wakala mwenyeji hupitisha kitambulisho cha mwito wa ombi kwa toolbox kwa
niaba yako
kichwa cha

ombi

- . Kamwe usikifunge moja kwa moja kwenye msimbo au kutumia tena
  kilichotoka kwenye ombi lingine. (Zana za OpenAPI hazitumii upitishaji wa utambulisho wa OAuth `x-agent-foundry-call-id` hata ndani ya toolbox. Tumia uthibitishaji usiojulikana, wa msingi wa ufunguo au wa utambulisho unaodhibitiwa)kwa zana hizo.
  Jaribu kwa watumiaji wawili tofauti na uthibitishe kwamba kila mmoja anaona data yake tu.
- [Usiweke tokeni au viungo vya idhini kwenye kumbukumbu.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Kwa maelezo ya dhana hizi, tazama
  Chaguo za ukabidhi wa mtumiaji
- na
  Unganisha wakala kwenye toolbox

Vipengele vya onyesho la kuchungulia
[Vipengele hivi vya toolbox viko katika hali ya](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Onyesho la kuchungulia
[. Vinaweza kubadilika, na huenda visiwe](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## vinapatikana katika kila eneo:

Vipengele vya toolbox hivi viko katika **Onyesho la kuchungulia**. Vinaweza kubadilika, na huenda visiwe
vinapatikana katika kila eneo:

- **Ujuzi** (**Onyesho la kuchungulia**):
  [Ujuzi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Viunganishi vinavyodhibitiwa** (**Onyesho la kuchungulia**): seva za MCP zinazoendeshwa na
  [nafasi za majina za viunganishi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Kazi zinazoendelea kwa muda mrefu** (**Onyesho la kuchungulia**):
  [Operesheni zinazoendelea kwa muda mrefu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Jifunze jinsi somo hili linavyounganisha kipengele hiki na ubainisho wa MCP `2025-11-25`. Kozi hii
  haijakijaribu dhidi ya `2026-07-28`; tazama
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** uthibitishaji (**Onyesho la kuchungulia**): tazama
  [Ingia kwa niaba ya mtumiaji](#sign-in-on-the-users-behalf).

Mifano hii haitegemei kipengele chochote cha Onyesho la kuchungulia.

## Tekeleza mifano

1. Unda au tumia tena kisanduku cha zana chenye angalau zana moja. Ili kuona ukaguzi wa idhini
   ukifanya kazi, weka alama kwenye zana moja `require_approval=always`. Fuata
   [Pata sehemu ya mwisho ya kisanduku cha zana](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   katika somo la 3.16.
2. Fuata [README ya Python](python/README.md) au
   [README ya .NET](dotnet/README.md) ili kusanidi `.env`, anzisha wakala na utekeleze
   mpigaji.
3. Uliza swali linalohitaji zana ya idhini. Jibu `n` kwanza na uthibitishe kuwa
   zana haitekelezwi. Kisha uliza tena na ujibu `y`.
4. Tekeleza majaribio ya nje ya mtandao. Hukagua sheria za idhini bila kutumia Azure.

## Lugha nyingine

Microsoft hudumisha miunganisho ya kisanduku cha zana kwa **Python na .NET** pekee, kwa hivyo
somo hili halijumuishi mifano ya TypeScript, Java au Rust. Lugha nyingine
ingehitaji kiteja cha kawaida cha MCP Streamable HTTP, utaratibu wake wa kuingia kwa Entra kwa
`https://ai.azure.com/.default`, na utekelezaji wake wa mkataba wa muda wa uendeshaji wa wakala unaopangishwa
Tumia kisanduku cha zana chenye wakala anayepangishwa
([Mifano ya lugha nyingine imepangwa. Inasubiri majaribio dhidi ya](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
ubainisho wa MCP
; fuatilia maendeleo katika `2026-07-28`Safisha baada ya kumaliza
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Futa ulichounda ili uache kulipia. Tumia

Azure Developer CLI
[toleo la 1.25 au jipya zaidi lenye](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` kiendelezi `microsoft.foundry` Simamisha wakala wa ndani):

1. Ctrl+C (na ufute) faili yako. Ikiwa uliendesha seva pangishi ya Python, unaweza pia kufuta folda yake ya hali ya ndani `.env`
   , au folda iliyo katika
   (`~/.agentserver/state_stores`Futa kisanduku cha zana. Sehemu yake ya mwisho itaacha kufanya kazi baadaye: `AGENTSERVER_STATE_ROOT`).
2. Ikiwa kisanduku cha zana kimetangazwa katika

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   kitaunda tena; kiondoe pia kwenye `azure.yaml`, `azd deploy --all`
   . `azure.yaml` Futa miunganisho yoyote uliyounda kwa ajili ya somo hili pekee:
3. Ikiwa

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. uliunda mradi wa Foundry kwa ajili ya somo hili, tekeleza `azd` kutoka `azd down` kwenye folda hiyo. Hufuta kabisa kikundi cha rasilimali cha mradi na
   kila kitu kilichomo, kwa hivyo usiendeshe dhidi ya mradi unaoshirikiwa. Ikiwa ulichagua
   mradi
   uliopo, **huuacha mradi, kikundi chake cha rasilimali** na wakala yeyote aliyepangishwa uliyosambaza vikiwa mahali pake; futa vile usivyohitaji tena `azd down` kando
   kwa mfano, katika tovuti ya Foundry
   Ikiwa uliunda kikundi cha rasilimali kwa ajili ya somo hili pekee, unaweza kukifuta katika (tovuti ya Azure badala yake.).
5. Tazama
   Safisha rasilimali

Utatuzi wa matatizo [Dalili](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Cha kukagua

| Wakala hufunga kwa hitilafu ya mpangilio unaokosekana | Nakili |
| --- | --- |
| kwenye | na ujaze kila thamani. `.env.example` Hitilafu ya HTTP 401 au 403 kutoka kwa kisanduku cha zana `.env` Ingia tena ukitumia |
| , na uhakikishe jukumu lako kwenye mradi. Tazama | Thibitisha wakala kwenye kisanduku cha zana `az login`Wakala huanza lakini hana zana [Angalia](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| na uhakikishe kuwa toleo chaguomsingi lina zana. Tazama | Tatua muunganisho `TOOLBOX_NAME` Hakuna kidokezo cha idhini kinachoonekana [Zana haijawekewa alama ya](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| katika toleo linalotumiwa na wakala wako. Angalia toleo, au ulibandike. | Jibu la idhini limekataliwa `require_approval=always` Mpigaji alituma jibu katika mazungumzo mapya, au hifadhi ilikuwa imezimwa. Tuma jibu pamoja na |
| na usiweke | kuwa `previous_response_id` Mpigaji anakataa bila kuuliza `store` Ingizo haliingiliani `false`. |
| limeelekezwa kupitia bomba au ni la CI | . Endesha mpigaji kwenye terminal. (Mengine yoyote)Tazama |
| utatuzi wa matatizo wa somo la 3.16 | na [Tatua](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) . Usijumuishe kamwe tokeni kwenye maombi ya usaidizi. [Jipime uelewa wako](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot)Zana imewekewa alama ya |

## . Ni nini kinachozuia simu isiyoidhinishwa?

1. Msimbo wako: mpigaji humuuliza mtumiaji na idhini hutolewa tu akijibu ndiyo waziwazi. `require_approval=always`Sehemu ya mwisho ya kisanduku cha zana haizuii simu hiyo
   *Mpigaji wako unaendeshwa kwenye CI bila terminal. Ukaguzi wa idhini unapaswa kufanya nini?
   Kataa simu hiyo.*
2. Uliunda toleo la 3 la kisanduku cha zana, lakini mawakala bado wanatumia toleo la 2. Kwa nini?
   *Toleo la 3 halijawekwa kuwa chaguomsingi. Liweke hivyo, au ubandike mawakala kwenye.*
3. sehemu ya mwisho ya msanidi wa toleo la 3
   *Unapaswa kuwasha utafutaji wa zana lini?
   Kisanduku cha zana kinapokuwa na zana nyingi.*
4. Jifunze *inapendekeza zaidi ya 10–15 (Muhtasari na hatua inayofuata
   Uliendesha wakala anayepangishwa ambaye hupata zana zake kutoka kwenye kisanduku cha zana cha Foundry, na).*

## ukaongeza ukaguzi wa idhini kwenye msimbo wako kwa sababu kisanduku cha zana hakitekelezi

. Pia uliona jinsi ya kubandika matoleo, kutafuta kwenye visanduku vikubwa vya zana,
na kuingia kwa niaba ya mtumiaji. Kumbuka
`require_approval`kusafisha
kisha urudi kwenye [muhtasari wa Mada za Juu](#clean-up-when-you-finish),
Tazama [Muhtasari wa Mada za Juu](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
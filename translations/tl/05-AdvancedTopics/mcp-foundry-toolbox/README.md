# Bumuo ng naka-host na agent gamit ang Foundry Toolbox

**Opsyonal – kailangan ng cloud.** Wala ang araling ito sa libreng track para sa mga nagsisimula.

**Yugto 5 · Advanced · Opsyonal.** **Tinatayang oras:** 60–90 minuto,
hindi kasama ang paglalaan ng mga cloud resource. **Kinakailangan:**
[Ano ang Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(aralin 3.16) at
[Isama ang MCP sa mga Foundry agent](../mcp-foundry-agent-integration/README.md)
(aralin 5.13).

> [!WARNING]
> **Nangangailangan ng Azure (mga bayad na resource).** Kailangan mo ng Azure subscription, isang
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project na may toolbox, at isang naka-deploy na modelo. Maaaring may bayad ang mga resource na ito
> habang umiiral ang mga ito. Laktawan ang araling ito kung sinusundan mo ang libreng track para sa mga nagsisimula;
> walang susunod na aralin sa kurso ang nakadepende rito. Kapag natapos ka na, sundin ang mga tagubilin sa
> [Maglinis kapag natapos ka na](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Paalala tungkol sa naka-host na endpoint:** Para sa lokal na code at
tooling ng kursong ito ang target na iyon, hindi para sa naka-host na serbisyo ng Microsoft. Hindi pinatutunayan ng araling ito kung aling bersyon ng MCP ang ginagamit ng naka-host na Foundry Toolbox endpoint, at hindi pa
sinusubukan ng kurso ang endpoint na iyon laban sa
. Tinatawagan ng mga sample dito ang toolbox `2026-07-28`gamit ang mga agent library ng Microsoft, kaya hindi nagpi-print ang mga ito ng bersyon ng protocol.
Bago ka umasa sa anumang
gawi, tingnan ang `2026-07-28` dokumentasyon ng Foundry Toolbox
[at patakbuhin ang](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
script na naglilista sa aralin 3.16
[na nagpi-print ng bersyong napagkakasunduan ng iyong toolbox. Subaybayan ang progreso sa](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
Mga matututuhan mo
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Sa pagtatapos ng araling ito, magagawa mong:

Magpatakbo ng naka-host na agent sa Python o .NET na kumukuha ng mga tool nito mula sa isang Foundry

- toolbox.
  Ipakita na
- hindi nito pinipigilan ang pagtawag sa isang tool nang mag-isa, at `require_approval=always` magdagdag ng pagsusuri ng pag-apruba sa panig ng tumatawag na magtatanong muna sa user.
  Itakda ang isang agent sa iisang bersyon ng toolbox at ipaliwanag kung paano gumagana ang pag-promote.
- Ipaliwanag kung kailan dapat paganahin ang paghahanap ng tool para sa malaking toolbox.
- Ilarawan kung paano nagpapatotoo ang toolbox sa isang kasunod na tool sa ngalan ng user.
- Magkaibang bagay ang Toolkit, Toolbox, at bridge

## Ang Foundry Toolkit

**ay isang extension ng VS Code na maaaring bumuo ng panimulang code para sa isang** toolbox.
Ang Foundry Toolbox **ay ang pinamamahalaang MCP endpoint na ginagamit sa araling ito. Ang** MCP bridge
**sa** aralin 5.13 [ay](../mcp-foundry-agent-integration/README.md) isang padron ng kurso kung saan ipinapasa ng sarili mong code ang mga MCP tool sa isang agent. Tingnan ang
talahanayan ng paghahambing
[at ang mga entry sa glossary para sa](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
Foundry Toolkit
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolkit),
[at](../../00-Introduction/glossary.md#foundry-toolbox) MCP bridge
[Paano pinagsasama-sama ang sample](../../00-Introduction/glossary.md#mcp-bridge).

## May dalawang programa ang bawat sample:

Isang

- naka-host na agent **na naghahatid ng Responses protocol sa** . Kumokonekta ito sa toolbox mo sa pamamagitan ng MCP gamit ang isang
  `http://localhost:8088`Microsoft Entra token at hinahayaang pumili ng mga tool ang modelo.
  Isang maliit na
- tumatawag **na nagpapadala ng tanong sa agent. Kapag gustong magpatakbo ng agent** ng tool na nangangailangan ng pag-apruba, ipinapakita ng tumatawag ang pangalan ng tool at
  mga argumento, at nagtatanong sa iyo
  bago tumakbo ang anuman. `y/N` Alternatibong paglalarawan sa teksto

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

*magtanong ka sa tumatawag, at ipapadala naman ng tumatawag ang tanong sa:* naka-host na agent. Inililista ng agent ang mga tool ng toolbox. Kapag pumili ang modelo ng
tool na nangangailangan ng pag-apruba, ibinabalik ng agent ang kahilingan sa pag-apruba sa halip na
tawagin ito. Ipinapakita sa iyo ng tumatawag ang pangalan ng tool at mga argumento at hinihingi ang
sagot mo. Ipinapadala nito ang sagot mo pabalik sa parehong pag-uusap. Tatawagin lang ng agent ang tool `y`.
kung inaprubahan mo ito; kung hindi, sasagot ito nang hindi ginagamit ang tool.
Wika

| Naka-host na agent | Tumatawag | Pagsusuri ng pag-apruba | Python |
| --- | --- | --- | --- |
| .NET | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| Nasa | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

README ng Python [at sa](python/README.md) README ng .NET
[ang mga hakbang sa pag-setup at pagpapatakbo](dotnet/README.md).

## Responsibilidad ng code mo ang pag-apruba

Sa isang toolbox, maaari mong markahan ang isang tool bilang `require_approval=always`
([I-configure require_approval sa isang tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ang setting na iyon ay **metadata**. Hindi hinaharangan ng MCP endpoint ng toolbox ang **para sa tool na iyon, kaya maaari pa rin itong tawagin ng isang agent nang walang sinumang**
`tools/call` tinanong. Wala ring naipatutupad ang isang pangungusap sa system prompt gaya ng “laging magtanong muna”. Kailangang huminto ang code na nagpapatakbo sa agent, magtanong sa
user, at magpatuloy lang kapag sumagot ito ng oo. Tingnan ang
Ipatupad ang pag-apruba sa tool
Nakakatulong ang mga agent framework, pero hindi sila ang nagsasagawa ng pagsusuri:
[Sa Python,](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

binabasa ang

- metadata `FoundryToolbox` ng tool kapag hindi mo itinakda ang `require_approval` , at ginagawang
  kahilingan sa pag-apruba ang pagtawag sa tool na iyon. `approval_mode`Sa .NET,
  `mcp_approval_request`.
- binabalot ang mga `AddFoundryToolboxes` tool para makabuo ang mga ito ng `always` kahilingan sa pag-apruba sa halip na tumakbo.
  Pareho lang silang

gumagawa **ng kahilingan. Kailangan pa rin itong ipakita sa isang tao** at ibalik ang sagot. Sa mga sample na ito, ang tumatawag ang gumagawa nito, at ang pasya
ay ginagawa ng isang maliit na function na maaari mong subukan:
Inaaprubahan lang nito kapag nag-type ka ng

- o `y` Tinatanggihan nito `yes`.
- ang anupaman, kabilang ang blangkong linya. **Tinatanggihan nito** kapag walang taong matatanong
- halimbawa, kapag ipinasa ang input sa pamamagitan ng pipe o **kapag tumatakbo ang programa sa CI.** Tinatanggihan nito (kapag walang taong matatanong
  halimbawa, ipinasa ang input sa pamamagitan ng pipe o tumatakbo ang programa sa CI).
- Tinatanggihan nito **ang** kahilingang hindi nito natanggap, o ang walang pangalan ng tool o
  mga argumentong hindi JSON object.
- Ipinapadala nito ang sagot bilang `mcp_approval_response` na may katugmang
  `approval_request_id`, sa parehong pag-uusap (`previous_response_id`).

Python (`approval.py`, pinaikli; ipinapakita rin ng buong bersyon kung bakit ito tumanggi):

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

.NET (`ApprovalGate.cs`) ang parehong mga tuntunin sa `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Huwag i-off ang pag-iimbak ng mga tugon.** Iniingatan ng naka-host na agent ang bawat nakabinbing
> kahilingan para sa pag-apruba upang maitugma nito rito ang sagot mo. Kung ipapadala ng tumatawag ang
> `"store": false`, hindi sine-save ng Python host ang estadong iyon, kaya hindi maitugma rito ang iyong
> `mcp_approval_response` . Hindi kailanman itinatakda ng mga halimbawang ito ang `store`.

Inirerekomenda ng Learn ang paggamit ng `require_approval: never` maliban kung kayang huminto ng iyong runtime,
mangolekta ng sagot at magpatuloy. Kaya ito ng mga halimbawang ito, kaya pinananatili nila ang
`always`. Ihambing ito sa iba pang materyal ng kurso tungkol sa pag-apruba:

- Ang gabay tungkol sa pag-apruba sa [Magdagdag ng LLM sa iyong client](../../03-GettingStarted/03-llm-client/README.md).
- Ang naka-type na`yes` pag-apruba sa [aralin 5.13](../mcp-foundry-agent-integration/README.md).
- [Trabaho ng iyong agent ang pag-apruba](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  sa aralin 3.16.
- Ang [modyul tungkol sa seguridad](../../02-Security/README.md).

## I-pin ang bersyon ng toolbox

Lumilikha ng bago at hindi nababagong **bersyon**
([Pamahalaan ang mga bersyon ng toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Nagiging `default_version`. Hindi
nakakarating sa mga agent ang mga susunod na bersyon hangga't hindi mo
[ginagawang default ang isa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

May dalawang endpoint ang isang toolbox
([Kunin ang MCP endpoint ng toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Tungkulin | Endpoint | Gawi |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Palaging inihahatid ang kasalukuyang `default_version` |
| Developer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Eksaktong bersyong iyon ang inihahatid |

Piliin ang naaangkop sa iyo
([Piliin ang endpoint ng toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Gamitin ang default** (consumer endpoint). Binabago ng pagtatakda ng bagong bersyon bilang default ang
  mga tool ng iyong agent nang hindi ito muling dine-deploy. Ginagawa ito ng dalawang sample bilang default.
- **Mag-pin ng bersyon** (developer endpoint). Nananatiling pareho ang mga tool ng iyong agent
  hanggang baguhin mo ang configuration nito. Gamitin ito para subukan ang isang bersyon bago mo ito
  gawing default, o para unti-unting ilunsad ang mga pagbabago sa bawat agent.

Sa Python sample, mag-pin ng bersyon sa pamamagitan ng pagtatakda ng `TOOLBOX_ENDPOINT` sa
developer endpoint; mas pinapahalagahan ito kaysa sa `TOOLBOX_NAME`. Ginagamit ng .NET sample ang
kasama ng pangalan ng toolbox, na kumokonekta sa consumer `AddFoundryToolboxes` endpoint at sumusunod sa default na bersyon.
endpoint at sumusunod sa default na bersyon.

## Maghanap ng mga tool sa malaking toolbox

Kapag maraming tool ang isang toolbox, ang pagpapadala ng lahat ng paglalarawan ng mga ito sa modelo
ay umuubos ng context at mas nagpapataas ng posibilidad ng maling pagpili.
[Paghahanap ng tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
ang solusyon dito. Idagdag ang `{"type": "toolbox_search"}` sa toolbox, o piliin ang **Paghahanap
ng tool** sa Foundry Toolkit. Pagkatapos, `tools/list` itinatago ang mga tool ng toolbox at
sa halip ay nagbabalik ng dalawang pantulong na tool
([Paano gumagana ang paghahanap ng tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` tumatanggap ng natural-language `query` at opsyonal na `limit`
  (default na 5, maximum na 10) at nagbabalik ng mga depinisyon ng tool na pinakamainam ang pagtutugma,
  na niraranggo gamit ang BM25.
- `call_tool` pinapatakbo ang natuklasang tool batay sa pangalan nito.

Iminumungkahi ng Learn ang paghahanap ng tool kapag mahigit 10–15 ang tool sa isang toolbox. Para madaling mahanap ang
mahahalagang tool, itakda ang `pin` o `additional_search_text` sa isang tool
([I-fine-tune ang pagtuklas ng tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Nalalapat pa rin ang pag-apruba: ipinapakita sa pagsusuri ng tumatawag ang **tunay na** pangalan ng tool at ang
mga argumento sa kahilingan para sa pag-apruba, kaya basahin nang mabuti ang mga ito bago mo aprubahan ang isang
`call_tool` kahilingan. Hindi kailangang baguhin ang code ng mga sample para magamit ang paghahanap ng tool.

## Mag-sign in sa ngalan ng user

Palaging nagsa-sign in ang iyong agent sa toolbox gamit ang sarili nitong Entra identity (iyong
developer credential kapag pinapatakbo mo ito nang lokal). Kailangan ding malaman ng ilang downstream tool
kung **sinong user** ang gumagawa ng kahilingan, halimbawa, para mabasa lamang nito ang mail o
mga file ng user na iyon. Ise-set up mo ito sa **project connection**, ng tool,
hindi sa code ng agent ([I-configure ang delegasyon ng user ng Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Pumili ng uri ng pagpapatotoo para sa connection
([Pumili ng uri ng pagpapatotoo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Uri ng pagpapatotoo | Sino ang kumikilos | Mga tala |
| --- | --- | --- |
| `UserEntraToken` | Foundry o ang identity ng agent, sa ngalan ng user | Gumagamit sa context ng user mula sa papasok na kahilingan ng agent |
| `AgentOnBehalfOfUser` (**Preview**) | Ang identity ng agent, sa ngalan ng user | Nangangailangan ng `AgentBlueprint` endpoint scheme |
| `OAuth2` | Nagsa-sign in ang user sa tool habang nag-uusap | Hiwalay na kinukumpleto ng user ang OAuth consent |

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

*Alternatibong paglalarawan ng teksto:* nagsa-sign in ang user sa client app, na nagpapadala ng
kahilingan sa naka-host na agent. Tinatawag ng agent ang toolbox gamit ang sarili nitong token at
ang call ID ng kahilingan. Hinahanap ng toolbox ang connection ng tool, kumukuha ng
delegated token para sa user, at tinatawag ang downstream tool. Ibinabalik ng tool
ang data lamang na pinapayagang makita ng user na iyon.

Tandaan ang mga tuntuning ito:

- Ipinapasa ng mga integration para sa naka-host na agent sa toolbox ang call ID ng kahilingan para sa
  iyo (ang `x-agent-foundry-call-id` header). Huwag itong i-hard-code o gamitin muli ang isa
  mula sa ibang kahilingan.
- [Hindi sinusuportahan ng mga OpenAPI tool ang OAuth identity passthrough](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  kahit nasa toolbox ang mga ito. Gumamit para sa mga ito ng anonymous, key-based o managed identity
  na pagpapatotoo.
- Subukan ito sa dalawang magkaibang user at tiyaking sariling data lamang ng bawat isa ang nakikita nila.
  Huwag mag-log ng mga token o consent link.

Para sa mga konsepto, tingnan ang
[Mga opsyon sa delegasyon ng user](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
at
[Ikonekta ang agent sa toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Mga feature na nasa preview

Ang mga feature na ito ng toolbox ay nasa **Preview**. Maaaring magbago ang mga ito, at maaaring hindi
magagamit sa bawat rehiyon:

- **Mga kasanayan** (**Preview**):
  [Mga kasanayan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Mga pinamamahalaang connector** (**Preview**): mga pinamamahalaang MCP server na pinapagana ng
  [mga namespace ng connector](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Mga pangmatagalang gawain** (**Preview**):
  [Mga pangmatagalang operasyon](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Iniuugnay ng Learn ang feature na ito sa detalye ng MCP `2025-11-25`Ang kursong ito
  ay hindi pa ito nasusubukan laban sa `2026-07-28`; tingnan ang
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** pagpapatotoo (**Preview**): tingnan ang
  [Mag-sign in sa ngalan ng user](#sign-in-on-the-users-behalf).

Hindi nakadepende ang mga halimbawa sa anumang feature na Preview.

## Patakbuhin ang mga halimbawa

1. Gumawa o gumamit muli ng toolbox na may kahit isang tool. Para makita kung
   gumagana ang pagsusuri ng pag-apruba, markahan ang isang tool `require_approval=always`. Sundin ang
   [Kunin ang endpoint ng toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   sa aralin 3.16.
2. Sundin ang [Python README](python/README.md) o ang
   [.NET README](dotnet/README.md) para mag-setup `.env`, simulan ang agent at patakbuhin
   ang caller.
3. Magtanong ng bagay na nangangailangan ng tool ng pag-apruba. Sagutin muna `n` at tiyaking hindi tatakbo ang
   tool. Pagkatapos, magtanong muli at sumagot `y`.
4. Patakbuhin ang mga offline na pagsubok. Sinusuri ng mga ito ang mga panuntunan sa pag-apruba nang hindi gumagamit ng Azure.

## Iba pang mga wika

Pinananatili ng Microsoft ang mga integrasyon ng toolbox para sa **Python at .NET** lang, kaya hindi kasama sa
araling ito ang mga halimbawa para sa TypeScript, Java o Rust. Mangangailangan ang ibang wika ng
payak na MCP Streamable HTTP client, sarili nitong pag-sign in sa Entra para sa
`https://ai.azure.com/.default`, at sarili nitong implementasyon ng kontrata sa runtime ng naka-host na agent
kontrata sa runtime
([Gumamit ng toolbox na may naka-host na agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Pinaplano ang mga halimbawa para sa iba pang wika. Naghihintay ang mga ito ng pagsubok laban sa
detalye ng MCP `2026-07-28`; subaybayan ang progreso sa
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Maglinis kapag tapos ka na

Burahin ang mga ginawa mo para hindi ka na magbayad para sa mga ito. Gamitin ang
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 o mas bago kasama ang `microsoft.foundry` extension):

1. Ihinto ang lokal na agent (Ctrl+C) at burahin ang iyong `.env`
   file. Kung pinatakbo mo ang Python host, maaari mo ring burahin ang lokal na folder ng estado nito
   (`~/.agentserver/state_stores`, o ang folder sa `AGENTSERVER_STATE_ROOT`).
2. Burahin ang toolbox. Hindi na gagana ang endpoint nito pagkatapos nito:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Kung idineklara ang toolbox sa iyong `azure.yaml`, `azd deploy --all`
   gagawin itong muli; alisin din ito sa `azure.yaml` .
3. Burahin ang anumang koneksiyong ginawa mo para lang sa araling ito:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Kung `azd` ikaw ang gumawa ng Foundry project para sa araling ito, patakbuhin `azd down` mula sa
   folder na iyon. Permanenteng buburahin nito ang resource group ng project at
   lahat ng laman nito, kaya huwag itong patakbuhin para sa project na pinagsasaluhan. Kung pumili ka ng
   isang **umiiral na** project, `azd down` iiwan ng command na ito ang project at ang resource group nito
   pati ang anumang naka-host na agent na na-deploy mo; burahin nang hiwalay ang mga hindi mo na kailangan
   nang hiwalay (halimbawa, sa Foundry portal).
5. Kung gumawa ka ng resource group para lang sa araling ito, maaari mo itong burahin sa halip sa
   Azure portal.

Tingnan ang [Paglilinis ng mga resource](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Pag-troubleshoot

| Sintomas | Mga dapat suriin |
| --- | --- |
| Nagsasara ang agent dahil may nawawalang setting | Kopyahin ang `.env.example` papunta sa `.env` at punan ang bawat value. |
| HTTP 401 o 403 mula sa toolbox | Mag-sign in muli gamit ang `az login`, at suriin ang iyong role sa project. Tingnan ang [Pag-authenticate ng agent sa toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Nagsisimula ang agent pero wala itong mga tool | Suriin ang `TOOLBOX_NAME` at tiyaking may mga tool ang default na bersyon. Tingnan ang [Pag-troubleshoot ng koneksyon](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Walang lumalabas na prompt ng pag-apruba | Hindi namarkahan ang tool bilang `require_approval=always` sa bersyong ginagamit ng agent mo. Suriin ang bersyon o i-pin ito. |
| Tinatanggihan ang sagot sa pag-apruba | Ipinadala ng caller ang sagot sa isang bagong usapan, o naka-off ang storage. Ipadala ito gamit ang `previous_response_id` at huwag itakda ang `store` sa `false`. |
| Tumatanggi ang caller nang hindi nagtatanong | Hindi interaktibo ang input (naka-pipe o CI). Patakbuhin ang caller sa terminal. |
| Anupamang iba | Tingnan ang [pag-troubleshoot sa aralin 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) at [Pag-troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Huwag kailanman magsama ng mga token sa mga kahilingan para sa suporta. |

## Suriin ang iyong pagkaunawa

1. Namarkahan ang isang tool bilang `require_approval=always`. Ano ang pumipigil sa hindi inaprubahang pagtawag?
   *Ang code mo: tinatanong ng caller ang user at tanging tahasang pagsang-ayon lang ang nag-aapruba rito.
   Hindi hinaharang ng endpoint ng toolbox ang pagtawag.*
2. Tumatakbo ang caller mo sa CI nang walang terminal. Ano ang dapat gawin ng pagsusuri ng pag-apruba?
   *Tanggihan ang pagtawag.*
3. Gumawa ka ng bersyon 3 ng toolbox, pero bersyon 2 pa rin ang ginagamit ng mga agent. Bakit?
   *Hindi pa naiaangat bilang default ang bersyon 3. Itaas ito bilang default o i-pin ang mga agent sa
   developer endpoint ng bersyon 3.*
4. Kailan mo dapat i-on ang paghahanap ng tool? *Kapag maraming tool ang toolbox (Ipinapahiwatig ng Learn
   na higit sa 10–15 ang iminumungkahi).*

## Buod at susunod na hakbang

Nagpatakbo ka ng naka-host na agent na kumukuha ng mga tool nito mula sa isang Foundry toolbox, at
nagdagdag ka ng pagsusuri ng pag-apruba sa sarili mong code dahil hindi ipinapatupad ng toolbox ang
`require_approval`. Nakita mo rin kung paano mag-pin ng mga bersyon, maghanap sa malalaking toolbox,
at mag-sign in sa ngalan ng user. Tandaan na [maglinis](#clean-up-when-you-finish),
at pagkatapos ay bumalik sa [pangkalahatang-ideya ng Advanced Topics](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
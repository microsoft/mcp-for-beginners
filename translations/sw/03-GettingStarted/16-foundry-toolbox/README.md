# Foundry Toolbox ni nini?

**Si lazima – inahitaji wingu.** Somo hili halimo kwenye mkondo wa bure wa wanaoanza.

**Kiwango:** Cha kati; si lazima. **Makadirio ya muda:** Dakika 15 kwa
hatua za vitendo ikiwa tayari una toolbox, dakika 30–45 ukijumuisha
usomaji. **Sharti la awali:** [Unda mteja](../02-client/README.md),
[Kagua na utatue hitilafu za seva](../13-mcp-inspector/README.md), na
[Toolkit dhidi ya Toolbox dhidi ya bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Njia ya hiari:** Baada ya [Kagua na utatue hitilafu za seva](../13-mcp-inspector/README.md);
kisha rudi kwenye [njia ya kujifunza](../README.md#your-learning-path).

> [!WARNING]
> **Inahitaji Azure (rasilimali zinazolipiwa).** Unahitaji usajili wa Azure,
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project yenye toolbox, na modeli iliyosambazwa. Rasilimali hizi zinaweza kugharimu pesa
> zikiwa bado zinatumika. Ruka somo hili ikiwa unafuata mkondo wa bure wa wanaoanza;
> hakuna somo lolote la baadaye katika kozi linalolitegemea.

<!-- Separate callouts. -->

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahadhari kuhusu endpoint inayopangishwa:** Lengo hilo linatumika kwa msimbo na
zana za ndani za kozi hii, si huduma inayopangishwa ya Microsoft. Somo hili halithibitishi ni toleo gani la MCP
ambalo endpoint ya Foundry Toolbox inayopangishwa inatumia, na kozi haijajaribu
endpoint hiyo dhidi ya `2026-07-28`. Kabla ya kutegemea `2026-07-28`
tabia yoyote, angalia
[nyaraka za Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
na toleo la itifaki ambalo mteja wako anakubaliana nalo;
[script ya Hatua ya 3](#step-3-list-tools-with-python) hulichapisha. Fuatilia maendeleo katika
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Futa baada ya kumaliza

Somo hili husoma tu kutoka kwenye toolbox, kwa hiyo haliundi rasilimali. Ikiwa
uliunda toolbox au project kwa ajili ya somo hili pekee, ifute baadaye ili
uache kuilipia:

1. Ondoa tokeni ya ufikiaji kwenye shell yako (tazama [Hatua ya 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` katika PowerShell, au `unset TOKEN` katika bash.
2. Futa toolbox kwa kutumia
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 au toleo jipya zaidi pamoja na `microsoft.foundry` extension), au ifute
   kutoka kwenye kichupo cha Toolboxes katika Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Baada ya kufuta toolbox, endpoint yake itaacha kufanya kazi.
3. Ikiwa uliunda kikundi cha rasilimali kwa ajili ya somo hili pekee, futa kikundi hicho cha rasilimali
   kwenye Azure portal, au endesha `azd down` kutoka kwenye folda ya project iliyo
   kiunda. `azd down` hufuta kabisa kila kitu katika kikundi hicho cha rasilimali,
   kwa hiyo usiendeshe amri hiyo kwenye project inayoshirikiwa au iliyopo. Tazama
   [Futa rasilimali](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Utajifunza nini

Mwisho wa somo hili, utaweza:

- Kueleza Foundry toolbox ni nini na ni aina zipi za zana inaweza kuunganisha.
- Kueleza jinsi mawakala wanavyounganishwa na toolbox.
- Kuingia kwa kutumia Microsoft Entra ID na kuorodhesha zana za toolbox kwa MCP Inspector
  na kwa mteja wa MCP wa Python.
- Kueleza kwa nini `require_approval=always` haizuii u 호출aji wa zana yenyewe.

## Toolkit, Toolbox na bridge ni vitu tofauti

**Foundry Toolkit** ni kiendelezi cha VS Code. **Foundry Toolbox** ni
endpoint ya MCP inayosimamiwa katika project ya Foundry; somo hili linahusu hiyo. The
**MCP bridge** katika [somo la 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ni muundo wa kozi ambapo msimbo wako mwenyewe hupitisha zana za MCP kwa wakala. Tazama
jedwali la [ulinganisho](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) na
kamusi ya [maneno](../../00-Introduction/glossary.md#foundry-toolbox).

## Toolbox ni nini?

A [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ni seti iliyochaguliwa ya zana ambazo Foundry hutoa kupitia **endpoint moja inayooana na
MCP**. Unaijenga mara moja katika project ya Foundry, na wakala au mteja yeyote wa MCP
wenye ufikiaji wanaweza kugundua na kutumia zana zake. Hati tambulishi za kila zana huhifadhiwa
kwenye miunganisho ya project, si kwenye msimbo wa wakala wako.

Kila mabadiliko kwenye toolbox huunda **toleo lisilobadilika**. Toleo la kwanza
linakuwa `default_version`; matoleo ya baadaye lazima yaidhinishwe kabla mawakala
hayawezi kuyaona.

### Aina za zana zinazoweza kuunganishwa kwenye toolbox

Kulingana na orodha ya [zana zinazotumika](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
toolbox moja inaweza kuchanganya:

- [Seva za MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  ikiwemo [seva za MCP zinazosimamiwa zinazotumia nafasi za majina za viunganishi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Onyesho la kukagua**)
- [Zana za OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Wakala-kwa-wakala (A2A) zana](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Utafutaji wa wavuti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), mkalimani wa msimbo, utafutaji wa faili, kivinjari
  otomatiki, Fabric IQ, Work IQ na zana ya vikumbusho
- [Utafutaji wa zana](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  ambayo huongeza `tool_search` na `call_tool` visaidizi kwa toolbox kubwa
- [Ujuzi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Onyesho la kukagua**)

Baadhi ya zana za mawakala haziwezi kuwekwa kwenye toolbox, zikiwemo
[u 호출aji wa function](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Si kila aina ya zana inapatikana katika kila eneo au kwa kila modeli.

## Jinsi toolbox inavyounganishwa na mawakala

Toolbox ni seva ya MCP inayofikiwa kupitia Streamable HTTP. Wapigaji hutuma
tokeni ya bearer ya Microsoft Entra ya scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Maelezo mbadala:* wakala au mteja wa MCP hutuma maombi ya MCP yenye tokeni ya Entra
kwenye endpoint moja ya toolbox. Toolbox hupitisha kila mwito kwa seva ya MCP, zana ya OpenAPI, wakala wa A2A au zana iliyojengewa ndani inayolingana, kwa kutumia hati tambulishi
zilizohifadhiwa kwenye miunganisho ya project.
Njia za kawaida za kuunganisha:

Njia za kawaida za kuunganisha:

- **Mawakala wanaopangishwa** pamoja na miunganisho inayodumishwa na Microsoft ya
  [Python na .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (tazama [mawakala wanaopangishwa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** kwa kutumia [Tumia Foundry Toolbox na LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Mteja yeyote wa MCP**, kama vile MCP Inspector au mteja wa Python katika
  somo hili, ili kuangalia zana ambazo toolbox hutoa.

Toolbox ina mifumo miwili ya [endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Jukumu | Endpoint | Itumie kwa |
| --- | --- | --- |
| Mtumiaji | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Unganisha mawakala; hutumia toleo la `default_version` |
| Msanidi | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Jaribu toleo maalum kabla ya kulidhinisha |

`{project_endpoint}` inaonekana kama
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Uidhinishaji ni jukumu la wakala wako

Toolbox inaweza kuweka alama kuwa zana `require_approval=always`. Endpoint **haizuii
mwito** `tools/call` wa zana hiyo: wakala bado anaweza kuiita bila mtu yeyote
kuulizwa. Msimbo wa wakala wako wenyewe lazima umwonyeshe mtumiaji jina la zana na
vigezo vyake, usubiri idhini, kisha tu ndio ufanye mwito. Maelekezo ya mfumo pekee
hayatekelezi sharti hili. Tazama
[Tekeleza uidhinishaji wa zana](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
mwongozo wa uidhinishaji katika [Ongeza LLM kwa mteja wako](../03-llm-client/README.md),
na uidhinishaji ulioainishwa wa`yes` katika
[somo la 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Kuorodhesha zana hakuzitekelezi. Mifano katika somo hili huorodhesha zana pekee.

## Kabla ya kuanza

Unahitaji:

- Project iliyopo ya Foundry ambayo tayari ina toolbox. Ili kuunda moja, fuata
  [Unda na udhibiti toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  au [mwongozo wa haraka wa toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Jukumu la **Foundry User** kwenye project
  ([masharti ya awali](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- ya [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  iliyoingia `az login` kwenye tenant inayomiliki project.
- Node.js 26.14.0 LTS kwa MCP Inspector, na Python 3.13 kwa mteja wa Python.

### Pata endpoint ya toolbox

Tumia endpoint ya **mtumiaji** . Chagua mojawapo:

- Katika VS Code, chagua **Foundry Toolkit** kwenye Activity Bar. Chini ya
  **My Resources**, panua project yako, kisha **Tools**. Kwenye kichupo cha **Toolboxes**
  , nakili thamani iliyo kwenye safu ya **Endpoint URL** .
- Au endesha `azd ai toolbox show <toolbox-name>` na utengeneze URL kwa kutumia
  muundo wa mtumiaji ulio hapo juu.

Ihifadhi katika kigezo cha mazingira. Katika PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Katika bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Hatua ya 1: Ingia na upate tokeni

Inspector inahitaji tokeni ya bearer. Pata tokeni ya Entra ya muda mfupi kwa Foundry na
uihifadhi katika kigezo cha mazingira. Usiweke kamwe tokeni kwenye URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Chukulia tokeni kama nenosiri. Usiichapishe, kuishiriki au kuiweka kwenye commit.
> Tokeni zinazoandikwa kwenye mstari wa amri zinaweza kuhifadhiwa kwenye historia ya shell au kwenye orodha za michakato,
> kwa hiyo futa kigezo hicho ukimaliza (tazama
> [Futa](#clean-up-when-you-finish)).

## Hatua ya 2: Orodhesha zana kwa MCP Inspector

Endesha CLI ya Inspector iliyowekwa toleo maalum dhidi ya toolbox. Inatuma `tools/list` na
huchapisha matokeo.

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

Kila zana kwenye matokeo ina `name`, `description`, `inputSchema`, na,
kwa zana za toolbox, `_meta.tool_configuration.require_approval` thamani. Inspector
huficha vichwa nyeti inapovichapisha. Kwa chaguo zaidi za Inspector, tazama
chaguo [Kagua na utatue hitilafu za seva](../13-mcp-inspector/README.md).

## Hatua ya 3: Orodhesha zana kwa Python

Hii [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script huingia kwa kutumia
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
ambayo hutumia tena `az login` kipindi cha kuingia. Huunganisha kwenye toolbox, kuorodhesha kila
zana, na kuchapisha jina la kila zana, mpangilio wa uidhinishaji na maelezo yake. Haiiti
zana yoyote wala kuchapisha tokeni.

Kutoka kwenye folda ya `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Script husoma `TOOLBOX_ENDPOINT` kutoka kwenye mazingira. Unaweza badala yake kunakili
`.env.example` kwenye `.env` na kubandika endpoint humo; `.env` hupuuzwa na
Git. Ikiwa kigezo hicho hakipo, script husimama kabla ya kuingia.

Kiini cha script hutuma tokeni kama kichwa na kuomba orodha ya zana:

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

`mode="auto"` huruhusu mteja kutumia utaratibu wa zamani wa kuanzisha muunganisho ikiwa
seva inauhitaji. Script huchapisha toleo la itifaki ambalo mteja alikubaliana nalo,
ili uweze kuona toleo lililotumiwa na toolbox yako.

Matokeo ya mfano (ni ya kuonyesha tu; majina ya zana zako, toleo na maelezo yake
yatakuwa tofauti):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Ikiwa `send_email` ingetumiwa na wakala, msimbo wa wakala ungelazimika kumuuliza
mtumiaji kabla ya kuiita.

## Lugha nyingine

Microsoft hudumisha miunganisho ya toolbox kwa **Python na .NET** pekee, kwa hiyo
somo hili halijumuishi mifano ya TypeScript, Java au Rust. Ili kuita toolbox kutoka
lugha nyingine, ungetumia mteja wa kawaida wa MCP Streamable HTTP, kupata tokeni yako mwenyewe ya
Entra kwa `https://ai.azure.com/.default`, na kutekeleza mkataba wa muda wa utekelezaji wa
wakala anayepangishwa wewe mwenyewe
([Tumia toolbox na wakala anayepangishwa](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Mifano ya lugha nyingine imepangwa pale itakapowezekana kuionyesha bila
msimbo maalum wa kuingia.

## Utatuzi wa matatizo

| Dalili | Cha kuangalia |
| --- | --- |
| HTTP 401 | Tokeni imeisha muda wake au ilitumia scope isiyo sahihi. Pata tokeni mpya ya `https://ai.azure.com/.default`. |
| HTTP 403 | Kuna ukaguzi wawili wa ufikiaji: utambulisho wako unaoita toolbox, na toolbox inayoita kila zana ya chini. Kwanza angalia project, toleo na jukumu lako; tazama [Uthibitishaji wa Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Hakuna zana, au zana ni chache kuliko ilivyotarajiwa | Angalia jina la toolbox na uhakikishe kuwa toleo chaguomsingi lina zana hizo. Kwa zana za MCP, A2A au OpenAPI, angalia miunganisho na ruhusa zake. Huenda zana zilizojengewa ndani bado zinatayarishwa; subiri sekunde chache kisha ujaribu tena. |
| Zana za toleo jipya hazionekani | Endpoint ya mtumiaji hutoa toleo chaguomsingi pekee. [Pandisha toleo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), au lijaribu kwa kutumia endpoint ya msanidi programu. |
| Kitu kingine chochote | Fuata [Tatua matatizo](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) na [Tambua hitilafu za ugunduzi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Usijumuishe kamwe tokeni katika maombi ya usaidizi. |

## Jipime uelewa wako

1. Ni endpoint ipi ya MCP inayodhibitiwa: Foundry Toolkit au Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit ni kiendelezi cha VS Code.*
2. Zana imewekewa alama ya `require_approval=always`. Je, toolbox itakataa
   `tools/call` ambayo hakuna mtu aliyeidhinisha? *Hapana. Msimbo wa wakala wako lazima umuulize mtumiaji
   kwanza.*
3. Kwa nini utumie endpoint ya mtumiaji katika mawakala? *Daima hutoa toleo la
   chaguomsingi, kwa hivyo unaweza kupandisha toleo jipya bila kubadilisha msimbo wa wakala.*

## Muhtasari na hatua inayofuata

Foundry toolbox huweka aina nyingi za zana nyuma ya endpoint moja ya MCP, ikiwa imeingia
kwa kutumia Microsoft Entra ID. Uliorodhesha zana zake kwa kutumia Inspector na Python
bila kuendesha hata moja. Kumbuka [kusafisha](#clean-up-when-you-finish),
kisha urudi kwenye [mkondo wa kujifunza](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
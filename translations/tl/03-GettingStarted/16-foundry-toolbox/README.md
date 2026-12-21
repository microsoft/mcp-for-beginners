# Ano ang Foundry Toolbox?

**Opsyonal – kailangan ng cloud.** Wala sa libreng pangbaguhang track ang araling ito.

**Antas:** Intermedyate; opsyonal. **Tinatayang oras:** 15 minuto para sa
mga praktikal na hakbang kung mayroon ka nang toolbox, 30–45 minuto kasama ang
pagbabasa. **Kinakailangan muna:** [Gumawa ng client](../02-client/README.md),
[Siyasatin at i-debug ang server](../13-mcp-inspector/README.md), at
[Toolkit kumpara sa Toolbox kumpara sa bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Opsyonal na landas:** Pagkatapos ng [Siyasatin at i-debug ang server](../13-mcp-inspector/README.md);
bumalik sa [landas ng pagkatuto](../README.md#your-learning-path).

> [!WARNING]
> **Nangangailangan ng Azure (mga bayad na resource).** Kailangan mo ng Azure subscription, isang
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> project na may toolbox, at naka-deploy na modelo. Maaaring may bayad ang mga resource na ito
> habang umiiral ang mga ito. Laktawan ang araling ito kung sinusundan mo ang libreng
> pangbaguhang track; walang susunod na bahagi ng kurso ang nakadepende rito.

<!-- Separate callouts. -->

> Itinatakda ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Babala tungkol sa naka-host na endpoint:** Para sa lokal na code at
tooling ng kursong ito ang target na iyon, hindi para sa naka-host na serbisyo ng Microsoft. Hindi pinatutunayan ng araling ito kung aling rebisyon ng MCP ang ginagamit ng naka-host na Foundry Toolbox endpoint, at hindi
sinubukan ng kurso ang endpoint na iyon laban sa
endpoint na iyon gamit ang `2026-07-28`. Bago ka umasa sa anumang `2026-07-28`
gawi nito, tingnan ang
[dokumentasyon ng Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
at ang bersiyon ng protocol na aktuwal na pinagkakasunduan ng iyong client; ipinapakita ito ng
[script ng Hakbang 3](#step-3-list-tools-with-python) . Subaybayan ang progreso sa
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Maglinis kapag tapos ka na

Nagbabasa lamang mula sa toolbox ang araling ito, kaya wala itong ginagawang resource. Kung
gumawa ka ng toolbox o project para lamang sa araling ito, tanggalin ito pagkatapos para
hindi ka na magbayad para rito:

1. Alisin ang access token sa iyong shell (tingnan ang [Hakbang 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` sa PowerShell, o `unset TOKEN` sa bash.
2. Tanggalin ang toolbox gamit ang
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 o mas bago kasama ang `microsoft.foundry` extension), o tanggalin ito
   mula sa tab na Toolboxes sa Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Pagkatapos mong magtanggal ng toolbox, hihinto nang gumana ang endpoint nito.
3. Kung gumawa ka ng resource group para lamang sa araling ito, tanggalin ang resource
   group sa Azure portal, o patakbuhin ang `azd down` mula sa folder ng project na
   gumawa nito. `azd down` permanenteng nagtatanggal ng lahat ng nasa resource
   group na iyon, kaya huwag itong patakbuhin sa nakabahagi o kasalukuyang project. Tingnan ang
   [Maglinis ng mga resource](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Ano ang matututunan mo

Sa pagtatapos ng araling ito, magagawa mong:

- Ipaliwanag kung ano ang Foundry toolbox at kung aling mga uri ng tool ang maaari nitong pagsama-samahin.
- Ilarawan kung paano kumokonekta ang mga agent sa isang toolbox.
- Mag-sign in gamit ang Microsoft Entra ID at ilista ang mga tool ng toolbox gamit ang MCP Inspector
  at Python MCP client.
- Ipaliwanag kung bakit hindi `require_approval=always` napipigilan ng sarili nito ang pagtawag sa isang tool.

## Magkakaiba ang Toolkit, Toolbox at bridge

**Ang Foundry Toolkit** ay extension ng VS Code. **Ang Foundry Toolbox** ay pinamamahalaang
MCP endpoint sa isang Foundry project; ito ang tinatalakay sa araling ito. Ang
**MCP bridge** sa [aralin 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
ay isang pattern ng kurso kung saan ipinapasa ng sarili mong code ang mga MCP tool sa isang agent. Tingnan ang
talahanayan ng [paghahambing](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) at
talasalitaan [na ito](../../00-Introduction/glossary.md#foundry-toolbox).

## Ano ang toolbox?

Ang [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
ay isang piniling hanay ng mga tool na inilalantad ng Foundry sa pamamagitan ng **iisang endpoint na tugma sa
MCP**. Gagawin mo ito nang isang beses sa isang Foundry project, at matutuklasan at magagamit ng sinumang agent o MCP client
na may access ang mga tool nito. Nasa mga koneksyon ng project ang mga kredensyal para sa bawat tool,
hindi sa code ng iyong agent.

Bawat pagbabago sa isang toolbox ay lumilikha ng hindi nababagong **bersiyon**. Nagiging default ang unang bersiyon
ng `default_version`; kailangang i-promote ang mga susunod na bersiyon bago makita ng mga agent
ang mga ito.

### Mga uri ng tool na maaaring pagsamahin ng toolbox

Ayon sa listahan ng [mga sinusuportahang tool](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
maaaring pagsamahin ng isang toolbox ang:

- [Mga MCP server](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  kabilang ang [mga pinamamahalaang MCP server na pinapagana ng mga connector namespace](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Preview**)
- [Mga OpenAPI tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Mga Agent-to-agent ((A2A)) tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Paghahanap sa web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), code interpreter, paghahanap ng file, browser
  automation, Fabric IQ, Work IQ at tool ng paalala
- [Paghahanap ng tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  na nagdaragdag ng `tool_search` at `call_tool` mga helper para sa malalaking toolbox
- [Mga skill](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Preview**)

Hindi maaaring ilagay sa toolbox ang ilang agent tool, kabilang ang
[pagtawag ng function](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Hindi available ang bawat uri ng tool sa lahat ng rehiyon o sa bawat modelo.

## Paano kumokonekta ang toolbox sa mga agent

Ang toolbox ay isang MCP server na naaabot gamit ang Streamable HTTP. Nagpapadala ang mga caller ng
Microsoft Entra bearer token para sa scope `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Alternatibong paglalarawan:* nagpapadala ang isang agent o MCP client ng mga MCP request gamit ang Entra
token sa iisang toolbox endpoint. Ipinapasa ng toolbox ang bawat tawag sa katugmang
MCP server, OpenAPI tool, A2A agent o built-in tool gamit ang mga kredensyal
na nakaimbak sa mga koneksyon ng project.

Mga karaniwang paraan ng pagkonekta:

- **Mga naka-host na agent** gamit ang pinamamahalaan ng Microsoft na
  [integrasyon para sa Python at .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (tingnan ang [mga naka-host na agent](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** gamit ang [Paggamit ng Foundry Toolbox sa LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Anumang MCP client**, gaya ng MCP Inspector o Python client sa
  araling ito, para masuri kung aling mga tool ang inilalantad ng toolbox.

May dalawang pattern ng [endpoint ang isang toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Tungkulin | Endpoint | Gamitin ito para sa |
| --- | --- | --- |
| Consumer | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Ikonekta ang mga agent; palaging naghahatid ng `default_version` |
| Developer | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Pagsubok ng partikular na bersiyon bago ito i-promote |

`{project_endpoint}` ganito ang hitsura
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### Trabaho ng iyong agent ang paghingi ng pag-apruba

Maaaring markahan ng toolbox ang isang tool bilang `require_approval=always`. Hindi **hinaharang ng endpoint
ang paggamit nito** `tools/call` para sa tool na iyon: maaari pa rin itong tawagin ng agent nang walang hinihingan
ng pahintulot. Dapat ipakita ng sariling code ng agent mo sa user ang pangalan at
mga argumento ng tool, maghintay ng pagsang-ayon, at saka lamang ito tawagin. Hindi
ito naipatutupad ng system prompt lamang. Tingnan ang
[Pagpapatupad ng pag-apruba sa tool](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
gabay sa pag-apruba sa [Pagdaragdag ng LLM sa iyong client](../03-llm-client/README.md),
at ang naka-type na`yes` pag-apruba sa
[aralin 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Hindi pinapatakbo ng paglilista ng mga tool ang mga ito. Mga tool lang ang inililista ng mga halimbawa sa araling ito.

## Bago ka magsimula

Kailangan mo ng:

- Umiiral na Foundry project na mayroon nang toolbox. Para gumawa nito, sundin ang
  [Paggawa at pamamahala ng toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  o ang [mabilisang pagsisimula sa toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Ang **Foundry User** role sa project
  ([mga kinakailangan](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- Ang [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  na naka-sign in gamit ang `az login` sa tenant na may-ari ng project.
- Node.js 26.14.0 LTS para sa MCP Inspector, at Python 3.13 para sa Python client.

### Kunin ang toolbox endpoint

Gamitin ang **consumer** endpoint. Pumili ng isa:

- Sa VS Code, piliin ang **Foundry Toolkit** sa Activity Bar. Sa ilalim ng
  **My Resources**, palawakin ang iyong project, pagkatapos ay **Tools**. Sa tab na **Toolboxes**
  kopyahin ang value sa column na **Endpoint URL** .
- O patakbuhin ang `azd ai toolbox show <toolbox-name>` at buuin ang URL mula sa
  consumer pattern sa itaas.

Itago ito sa isang environment variable. Sa PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Sa bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Hakbang 1: Mag-sign in at kumuha ng token

Kailangan ng Inspector ng bearer token. Kumuha ng panandaliang Entra token para sa Foundry at
ilagay ito sa isang environment variable. Huwag kailanman maglagay ng token sa URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Ituring na parang password ang token. Huwag itong i-print, ibahagi o i-commit.
> Maaaring mapunta sa shell history o sa mga listahan ng process ang mga token na inilagay sa command line,
> kaya alisin ang laman ng variable kapag tapos ka na (tingnan ang
> [Paglilinis](#clean-up-when-you-finish)).

## Hakbang 2: Maglista ng mga tool gamit ang MCP Inspector

Patakbuhin ang naka-pin na Inspector CLI laban sa toolbox. Nagpapadala ito ng `tools/list` at
nagpi-print ng resulta.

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

Mayroong `name`ang bawat tool sa resulta, isang `description`, isang `inputSchema`, at,
para sa mga toolbox tool, isang `_meta.tool_configuration.require_approval` value. Itinatago ng
Inspector ang mga sensitibong header kapag ini-print ang mga ito. Para sa iba pang opsyon ng Inspector,
tingnan ang [Siyasatin at i-debug ang server](../13-mcp-inspector/README.md).

## Hakbang 3: Maglista ng mga tool gamit ang Python

Ang [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script ay nagsa-sign in gamit ang
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
na muling gumagamit ng iyong `az login` session. Kumokonekta ito sa toolbox, inililista ang bawat
tool, at ini-print ang pangalan, setting ng pag-apruba at paglalarawan ng bawat tool. Hindi ito
tumatawag ng tool at hindi ini-print ang token.

Mula sa `16-foundry-toolbox/python` folder:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Binabasa ng script ang `TOOLBOX_ENDPOINT` mula sa environment. Maaari mo ring kopyahin ang
`.env.example` papunta sa `.env` at i-paste roon ang endpoint; hindi pinapansin ng `.env` ang
Git. Kung wala ang variable, hihinto ang script bago mag-sign in.

Ipinapadala ng pangunahing bahagi ng script ang token bilang header at humihingi ng mga tool:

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

`mode="auto"` nagbibigay-daan sa client na bumalik sa mas lumang handshake ng koneksyon kapag
kinakailangan ito ng server. Ini-print ng script ang bersiyon ng protocol na aktuwal na
napagkasunduan, para makita mo kung alin ang ginamit ng iyong toolbox.

Halimbawang output (halimbawa lamang; mag-iiba ang mga pangalan ng tool, bersiyon at paglalarawan
mo):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Kung ginamit ng agent ang `send_email` , kakailanganing humingi ng pahintulot ang code ng agent sa
user bago ito tawagin.

## Iba pang wika

Pinananatili ng Microsoft ang integrasyon ng toolbox para sa **Python at .NET** lamang, kaya hindi kasama sa
araling ito ang mga halimbawang TypeScript, Java o Rust. Para tumawag sa toolbox mula sa
ibang wika, gagamit ka ng karaniwang MCP Streamable HTTP client, kukuha ng sarili mong
Entra token para sa `https://ai.azure.com/.default`, at ikaw mismo ang magpapatupad ng
kontrata ng runtime ng naka-host na agent
([Paggamit ng toolbox sa naka-host na agent](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Nakaplano ang mga halimbawa para sa ibang wika kapag maipapakita na ito nang hindi
nangangailangan ng pasadyang code para sa pag-sign in.

## Pag-troubleshoot

| Sintomas | Ano ang susuriin |
| --- | --- |
| HTTP 401 | Nag-expire ang token o maling scope ang ginamit. Kumuha ng bagong token para sa `https://ai.azure.com/.default`. |
| HTTP 403 | May dalawang pagsusuri sa access: ang pagkakakilanlan mong tumatawag sa toolbox, at ang pagtawag ng toolbox sa bawat downstream tool. Suriin muna ang project, bersiyon at role mo; tingnan ang [Pagpapatotoo ng Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Walang tool, o mas kaunti kaysa inaasahan | Suriin ang pangalan ng toolbox at tiyaking nasa default na bersiyon ang mga tool. Para sa MCP, A2A o OpenAPI tool, suriin ang mga koneksyon at pahintulot ng mga ito. Maaaring nagse-set up pa ang mga built-in tool; maghintay nang ilang segundo at subukang muli. |
| Hindi lumalabas ang mga tool ng bagong bersyon | Ang consumer endpoint ay naghahatid lamang ng default na bersyon. [I-promote ang bersyon](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), o subukan ito gamit ang developer endpoint. |
| Iba pa | Sundin [Mag-troubleshoot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) at [Suriin ang mga pagkabigo sa pagtuklas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Huwag kailanman magsama ng mga token sa mga kahilingan sa suporta. |

## Suriin ang iyong pagkaunawa

1. Alin ang pinamamahalaang MCP endpoint: Foundry Toolkit o Foundry Toolbox?
   *Foundry Toolbox. Ang Foundry Toolkit ay extension para sa VS Code.*
2. May markang `require_approval=always`. Tatanggihan ba ng toolbox ang isang
   `tools/call` na hindi inaprubahan ninuman? *Hindi. Kailangang hingin ng code ng iyong agent sa user
   muna.*
3. Bakit gagamit ng consumer endpoint sa mga agent? *Palagi nitong inihahatid ang default na
   bersyon, kaya maaari kang mag-promote ng bagong bersyon nang hindi binabago ang code ng agent.*

## Buod at susunod na hakbang

Pinagsasama ng isang Foundry toolbox ang maraming uri ng tool sa likod ng iisang MCP endpoint, na naka-sign in
gamit ang Microsoft Entra ID. Inilista mo ang mga tool nito gamit ang Inspector at Python
nang hindi pinapatakbo ang alinman sa mga ito. Tandaan na [magsagawa ng paglilinis](#clean-up-when-you-finish),
pagkatapos ay bumalik sa [landas ng pagkatuto](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
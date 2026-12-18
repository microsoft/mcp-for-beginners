# Gabay sa pag-aaral ng MCP para sa mga nagsisimula

Sundin ang limang yugto mula sa pag-unawa sa MCP hanggang sa pagbuo, pag-secure, at paggamit ng
sarili mong integrasyon. Magsimula sa [pangunahing README](./README.md), gamitin ang
mapa ng mga aralin sa ibaba para planuhin ang pag-aaral mo, at panatilihing
[glosaryo](./00-Introduction/glossary.md) malapit para sa mga terminong hindi pamilyar.

Para sa araling ito ang target na [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Sinuri ang espesipikasyon at mga panimulang link sa kurikulum noong
Disyembre 3, 2026. Hindi garantiya ang target na rebisyon ng isang aralin na sinusuportahan ito ng bawat
panlabas na host o serbisyo; sundin ang mga tala ng araling iyon tungkol sa compatibility.

## Piliin ang landas mo

- **Bago ka sa MCP:** Magsimula sa [Pag-unawa](#stage-1-understand), pagkatapos ay tapusin ang
  [Pagbuo](#stage-2-build), [Pag-secure](#stage-3-secure), at
  [Paglalapat](#stage-4-apply) bago pumili ng paksang [Palalimin pa](#stage-5-go-further) .
- **Opsyonal na mabilisang landas:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Tinatayang 180–345 minuto (humigit-kumulang 3–6 na oras), hindi kasama ang pag-setup.** Nilalaktawan ng landas na ito ang mga aralin sa Pagbuo; balikan ang mga ito mula sa
  Yugto 2 [bago](#stage-2-build) umasa sa mga LLM client, integrasyon ng host, o remote transport.
  Nakapagbuo na ng lokal na server
- **Suriin ang mga milestone sa Pag-unawa at Pagbuo,:** pagkatapos ay magsimula sa Pag-secure. Pumili ng isang wika, hindi lahat ng implementasyon.
  Nag-aaral nang walang access sa cloud
- **Sundin ang Pag-unawa at ang mga pagsasanay sa lokal na:** server
  at client sa Pagbuo. May magkakahiwalay na prerequisite ang mga pagsasanay sa model provider, identity provider, at/deployment; huwag maglaan ng mga serbisyo
  para lang mabasa ang kurikulum.
  Bago ka magsimula

## Hindi kailangan ng karanasan sa MCP o account sa cloud para sa Pag-unawa. Para sa Pagbuo, dapat ay komportable kang

mag-edit ng file at magpatakbo ng command sa terminal gamit ang isang sinusuportahang wika.
Gamitin ang
Pagsisimula [para ihanda ang](./03-GettingStarted/README.md) runtime, package manager, at editor ng wikang iyon. May sariling
mga dependency at command ang README ng bawat halimbawa.
Ang

host [ang namamahala sa access at mga pahintulot sa modelo;](./00-Introduction/glossary.md#host) nakikipag-ugnayan dito ang mga
client [. Nakikipag-ugnayan ang mga ito sa](./00-Introduction/glossary.md#client) server
[. Maaaring magmungkahi ang modelo ng isang](./00-Introduction/glossary.md#server)tool
[na tawag, pero hindi ito ang MCP client.](./00-Introduction/glossary.md#tool) Magsimula sa lokal na calculator bago ikonekta ang totoong data o mga tool na may kakayahang magsulat.
Inilalarawan ng mga antas ang mga kasanayang kailangan sa pagsisimula

**Ang ibig sabihin ng nagsisimula ay wala pang dating gawain sa MCP;:** ang katamtaman ay kaya mong bumuo at magsuri ng lokal na tool; ang advanced ay nangangahulugang kaya mo rin itong
subukan at ipaliwanag ang mga hangganan ng awtorisasyon nito.
Mga pagtatantya lamang sa pagpaplano ang lahat ng oras, hindi aktuwal na oras ng pagkumpleto

**Maglaan ng.** 20–40 minuto para sa pagbasa ng konsepto o case study, 45–90 minuto para sa karaniwang
hands-on na aralin, at 60–120 minuto para sa advanced na integrasyon. Nakasaad sa ibaba ang
mga eksepsiyon. Hindi kasama sa oras ang pag-install ng runtime, mga download, paglalaan ng cloud,
at pag-troubleshoot. Hindi itinuturing na dagdag na mga araling may takdang oras ang mga indeks ng nabigasyon at
mga solusyon sa alternatibong wika.
Landas ng pagkatuto sa limang yugto

## Yugto

| Layunin | Handa ka nang magpatuloy kapag kaya mong... | 1. Pag-unawa |
| --- | --- | --- |
| [Ipaliwanag ang protocol at mga hangganan nito](#stage-1-understand) | Ihiwalay ang host, client, server, tool, resource, at prompt. | 2. Pagbuo |
| [Magpatakbo at magsuri ng lokal na server at client](#stage-2-build) | Tumawag ng tool, suriin ang mga argumento at resulta nito, at ipaliwanag ang transport. | 3. Pag-secure |
| [Protektahan ang access bago magbahagi ng integrasyon](#stage-3-secure) | Ihiwalay ang authentication sa authorization at tanggihan ang hindi awtorisadong operasyon. | 4. Paglalapat |
| [Subukan at gamitin ang integrasyon sa totoong sitwasyon](#stage-4-apply) | Magpakita ng pumasa na pagsubok, magpaliwanag ng pagkabigo, at mangatwiran sa mga kontrol sa deployment. | 5. Palalimin pa |
| [Pumili ng espesyalisasyon o mag-ambag](#stage-5-go-further) | Tapusin ang piniling sangay at idokumento ang mga palagay at limitasyon nito. | May iisang |

pangunahing yugto **ang bawat aralin sa ibaba. Nananatiling pareho ang mga numero ng folder:** hindi basta tumutugma sa pagkakasunod-sunod ng direktoryo ang pagkakasunod-sunod ng pag-aaral. Kabilang sa yugto ng kaukulang aralin ang mga README ng mga sumusuportang halimbawa at solusyon. Maaaring balikan ang mga sanggunian at
glosaryo
sa anumang yugto.
Yugto 1: Pag-unawa

## Panimulang antas

**Walang karanasan sa MCP.:** Antas **Nagsisimula.:** Basahin ayon sa pagkakasunod-sunod na ito; gamitin ang glosaryo bilang sanggunian, hindi bilang kailangang isaulo.
Pagkakasunod-sunod

| Aralin | Tinatayang oras | 00 Panimula |
| --- | --- | --- |
| 1 | [20–40 min](./00-Introduction/README.md) | 01 Mga pangunahing konsepto |
| 2 | [20–40 min](./01-CoreConcepts/README.md) | Ang espesipikasyon ng 2026-07-28 |
| 3 | [20–40 min](./01-CoreConcepts/mcp-2026-07-28.md) | Pagsusuri sa natutuhan |

**Ilarawan kung paano gumagamit ang host ng client para tumawag sa server, at magbigay ng tig-isang:** halimbawa ng
resource [prompt](./00-Introduction/glossary.md#resource),
[, at tool. Ipaliwanag kung bakit hindi nagbibigay ng pahintulot para isagawa ang tool ang](./00-Introduction/glossary.md#prompt)paglalarawan dito. Magpatuloy sa Pagbuo.
Yugto 2: Pagbuo

## Panimulang antas

**Pagsusuri sa natutuhan sa Pag-unawa at isang naka-configure na kapaligiran sa programming.:** Antas
**Nagsisimula. Magsimula sa:** pag-setup ng kapaligiran
[, pagkatapos ay sundin ang pangunahing pagkakasunod-sunod.](./03-GettingStarted/README.md)Nangangailangan ang LLM client ng configuration ng provider na inilalarawan sa araling iyon;
huwag maglagay ng mga kredensyal sa mga source file.
Pagkakasunod-sunod

| Aralin | Tinatayang oras | 03.01 Ang una mong server |
| --- | --- | --- |
| 1 | [45–90 min](./03-GettingStarted/01-first-server/README.md) | 03.02 Client |
| 2 | [45–90 min](./03-GettingStarted/02-client/README.md) | 03.03 Client na may LLM |
| 3 | [45–90 min](./03-GettingStarted/03-llm-client/README.md) | 03.04 Integrasyon sa VS Code |
| 4 | [45–90 min](./03-GettingStarted/04-vscode/README.md) | 03.05 stdio transport |
| 5 | [45–90 min](./03-GettingStarted/05-stdio-server/README.md) | 03.06 Streamable HTTP |
| 6 | [45–90 min](./03-GettingStarted/06-http-streaming/README.md) | 03.13 MCP Inspector |
| 7 | [30–45 min](./03-GettingStarted/13-mcp-inspector/README.md) | Opsyonal |
| 03.07 Microsoft Foundry Toolkit | [45–90 min](./03-GettingStarted/07-aitk/README.md) | Opsyonal |
| 03.12 I-configure ang mga MCP host | [45–90 min](./03-GettingStarted/12-mcp-hosts/README.md) | Opsyonal – kailangan ng cloud |
| 03.16 Ano ang Foundry Toolbox? | [Azure, may bayad na mga resource](./03-GettingStarted/16-foundry-toolbox/README.md) (30–45 min) | Para sa 03.02, opsyonal na sumusuportang materyal ang |

kumpletong mga halimbawa ng client [, hindi isa pang pangunahing hakbang na may takdang oras.](./03-GettingStarted/02-client/complete_examples.md)
Mga alternatibong pagsasanay sa tooling ng host ang mga opsyonal na aralin, hindi mga prerequisite

para sa bawat susunod na aralin. Gamitin ang mga nakalistang kinakailangan sa editor at account./Kung wala kang account sa model provider, tapusin muna ang gawain sa lokal na server
at client
at transport, at balikan na lang ang pagsasanay sa LLM sa ibang pagkakataon./Para sa Inspector, gamitin ang na-patch na 2.18.0 release at piliin ang modernong protocol.
Kung wala ang bersiyong iyon sa registry mo, may link ang

gabay ng Inspector
sa alternatibong CLI na binuo mula sa
[source code. Huwag ipalit ang apektadong 2.17.0 release.](./03-GettingStarted/13-mcp-inspector/README.md) Pagsusuri sa natutuhan
Tumawag ng calculator sa pamamagitan ng client mo, suriin ang resulta,

**at ipaliwanag ang pagkakaiba ng:** stdio
at [Streamable HTTP](./00-Introduction/glossary.md#stdio) Kung makatutulong, gawin na ngayon ang mga lokal na pagsusuri sa
[03.08 Pagsubok](./00-Introduction/glossary.md#streamable-http).
; nasa yugto ng Paglalapat ang pangunahing yugto nito. Panatilihing lokal ang mga halimbawang walang authentication, [pagkatapos ay magpatuloy sa Pag-secure bago gumamit ng sensitibong data o magbahagi ng server.](./03-GettingStarted/08-testing/README.md)
Yugto 3: Pag-secure
Panimulang antas

## Pagsusuri sa natutuhan sa Pagbuo.

**Antas:** Katamtaman para sa hands-on na gawain; **maaabot ng mga nagsisimula ang pangkalahatang-ideya sa seguridad. Nakasaad sa ibaba ang:** sariling mga antas ng mga sumusuportang babasahin.
Basahin ang pangkalahatang-ideya bago magdagdag ng mga kredensyal sa application mo.
Pagkakasunod-sunod
Aralin

| Tinatayang oras | 02 Pangkalahatang-ideya sa seguridad | 20–40 min |
| --- | --- | --- |
| 1 | [03.11 Simpleng authentication](./02-Security/README.md) | 60–120 min |
| 2 | [05 OAuth authorization](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [Kailangan ng pagsasanay sa Entra ang configuration ng application ng tenant na inilalarawan sa](./05-AdvancedTopics/mcp-security-entra/README.md) | README nito. Basahin ang disenyo nang hindi naglalaan ng mga resource kung wala kang access. |

Hindi kapalit ng daloy ng HTTP authorization ng MCP ang basic authentication o isang nakahiwalay na/JWT
na demonstrasyon.
Gamitin kung kinakailangan ang mga sumusuportang babasahing ito; kabilang lahat ang mga ito sa Pag-secure. Opsyonal na sanggunian ang mga checklist para sa enterprise, hindi mga prerequisite para sa unang lokal na server.
[Babasaing materyal o pagsasanay](./00-Introduction/glossary.md#json-web-token-jwt) Antas
Tinatayang oras

Pinakamahuhusay na kasanayan sa seguridad
Katamtaman hanggang advanced

| 30 min | Mga kontrol sa seguridad | Advanced |
| --- | --- | --- |
| [40 min](./02-Security/mcp-security-best-practices.md) | Mabilisang sanggunian sa pinakamahuhusay na kasanayan | Katamtaman |
| [Mga konsepto ng Azure Content Safety](./02-Security/mcp-security-controls.md) | Nagsisimula hanggang katamtaman | 20 min |
| [Implementasyon ng Azure Content Safety](./02-Security/mcp-best-practices.md) | sanggunian sa disenyo | Katamtaman |
| [20 min](./02-Security/azure-content-safety.md) | Paghahambing ng CIMD at legacy DCR | Advanced |
| [60–120 min](./02-Security/azure-content-safety-implementation.md) (Inilalarawan ng CIMD ang) | metadata ng client; | ang DCR |
| [ang hindi na ginagamit na alternatibo sa pagpaparehistro.](./02-Security/samples/cimd-dcr-auth/README.md) | Pagsusuri sa natutuhan | Ipaliwanag ang pagkakaiba ng |

[authentication](./00-Introduction/glossary.md#client-id-metadata-document-cimd) at
authorization [, tukuyin](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
kung para sa aling serbisyo ang isang access token, at ipakita ang pagtanggi sa isang

**hindi awtorisadong kahilingan sa lokal mong pagsasanay. Nasa yugtong ito ang mga aralin sa OAuth at Entra:** kahit nakaimbak ang mga ito sa module 05. Balikan ang mga ito bago ang [aralin sa deployment at anumang integrasyon sa Palalimin pa na umaasa sa identity.](./00-Introduction/glossary.md#authentication)
Yugto 4: Paglalapat [Panimulang antas](./00-Introduction/glossary.md#authorization)Pagsusuri sa natutuhan sa Pag-secure.
Antas
Katamtaman.
Bumalik sa module 03 para sa pagsubok at deployment, pagkatapos ay gamitin ang mga kasanayang iyon sa
module 04, suriin ang pagiging maaasahan sa 08, at pumili ng case study mula sa 09.

## Nangangailangan ang deployment ng mga prerequisite na partikular sa platform na nakasaad sa aralin nito at maaaring

**magkaroon ng bayad; hindi patunay na handa na ang kapaligiran ang isang disenyo ng deployment.:** Pagkakasunod-sunod **Aralin:** Tinatayang oras
03.08 Pagsubok
45–90 min
03.09 Deployment
60–120 min

| 04 Praktikal na implementasyon | 60–120 min | 04 Pagination |
| --- | --- | --- |
| 1 | [45–90 min](./03-GettingStarted/08-testing/README.md) | Opsyonal na pagsasanay |
| 2 | [04 Caching](./03-GettingStarted/09-deployment/README.md) | 30–45 min |
| 3 | [08 Pinakamahuhusay na kasanayan](./04-PracticalImplementation/README.md) | 20–40 min |
| 4 | [Opsyonal na pagsasanay](./04-PracticalImplementation/pagination/README.md) | 08 Reliability sidecar |
| 60–120 min | [Opsyonal na pagsasanay](./04-PracticalImplementation/caching/README.md) | 08 Disenyo ng tool |
| 5 | [60–90 min](./08-BestPractices/README.md) | 09 Pangkalahatang-ideya ng case study |
| 20–40 min | [Pumili ng case study matapos ang pangunahing pagsasanay. Mga alternatibo ang mga ito, hindi](./08-BestPractices/reliability-sidecars/README.md) | kinakailangang i-deploy ang bawat tinutukoy na serbisyo: |
| Case study | [Tinatayang oras](./08-BestPractices/tool-design/README.md) | Mga travel agent |
| 6 | [20–40 min](./09-CaseStudy/README.md) | Azure DevOps at YouTube |

20–40 min
Pagkuha ng dokumentasyon, mga plano sa pag-aaral, at integrasyon sa editor

| 45–90 min | Case study |
| --- | --- |
| [Tinatayang oras](./09-CaseStudy/travelagentsample.md) | Mga ahente sa paglalakbay |
| [20–40 min](./09-CaseStudy/UpdateADOItemsFromYT.md) | Azure DevOps at YouTube |
| [20–40 min](./09-CaseStudy/docs-mcp/README.md) | Pagkuha ng dokumentasyon, mga plano sa pag-aaral, at integrasyon sa editor |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Paglalathalang panlipunan](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Checkpoint:** Patakbuhin ang mga pagsusuri para sa napili mong halimbawa, ipaliwanag ang isang inaasahang
pagpalya, at tukuyin ang mga kinakailangan nito sa panlabas na serbisyo at pahintulot.
Bago ito ibahagi, bumalik sa Secure at ulitin ang Testing pagkatapos ng mga pagbabago
sa configuration. Magpatuloy sa isang sangay na Go further; hindi mo kailangang tapusin ang lahat ng sangay.

## Yugto 5: Magpatuloy pa

**Panimula:** Ilapat ang checkpoint at ang mga paunang kinakailangan sa ibaba para sa sangay.
Pumili ng mga paksang sumusuporta sa iyong layunin sa halip na basahin ang lahat ng advanced na aralin
ayon sa pagkakasunod-sunod sa direktoryo. Iniuugnay ng [indise ng mga advanced na paksa](./05-AdvancedTopics/README.md)
at ng [indise ng mga halimbawa](./05-AdvancedTopics/samples/README.md) ang mga babasahin sa
mga implementasyon ng mga ito. Nananatiling nakatalaga sa Secure ang OAuth at Entra.

### Palawakin ang iyong implementasyon

**Antas:** Advanced. Gamitin bilang panimulang punto ang lokal na server na nasubukan mo.
Nangangailangan ang mga paksang gumagamit ng provider ng mga kredensyal at resource na tinukoy sa bawat
aralin; hindi ang direktang pagbuo ng provider ang hindi na ginagamit na tampok na MCP Sampling.
Para sa pagsasanay sa direktang pagbuo, pumili ng suportadong deployment na tugma
sa Responses API at mga setting ng reasoning-effort. Suriin ang mga paunang kinakailangan at gastos ng aralin;
hindi kailangan ng cloud account para sa mga lokal na pagsusuri.

| Aralin | Karagdagang paunang kinakailangan o pokus | Tinatayang oras |
| --- | --- | --- |
| [03.10 Advanced na paggamit ng server](./03-GettingStarted/10-advanced/README.md) | Mga tool, resource, at prompt | 60–120 min |
| [03.14 Magtanong sa isang user o modelo (inilipat)](./03-GettingStarted/14-sampling/README.md) | Iniwan para sa mga lumang bookmark; tumuturo sa 3.18 (magtanong sa user) at 5.6 o 3.3 (magtanong sa modelo) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Host na tugma at sumusuporta sa Apps | 60–120 min |
| [03.16 Ano ang Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opsyonal – kailangan ng cloud) | Azure subscription at Foundry project na may toolbox (mga bayad na resource) | 30–45 min |
| [03.17 Mga stateless na kahilingan at tahasang handle](./03-GettingStarted/17-stateless-core/README.md) | Mga unang aralin sa server/at client; Python, TypeScript, o C# (Mga port para sa Java at Rust ay sumasaklaw lamang sa pangunahing palitan); walang dependency sa cloud | 45–60 min |
| [03.18 Input ng user sa maraming round-trip](./03-GettingStarted/18-multi-round-trip/README.md) | Mga stateless na kahilingan; Python, TypeScript, o C#; lokal na input na hindi sensitibo; URL mode sa Python, na may Java client na kapantay ng URL mode | 45–60 min |
| [03.19 Mga subscription at event ng pagbabago](./03-GettingStarted/19-subscriptions/README.md) | Mga stateless na kahilingan at caching lab; Python lamang; walang dependency sa cloud | 30–45 min |
| [03.20 I-migrate ang peer noong Nobyembre at patunayan kung aling protocol ang tumakbo](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Mga stateless na kahilingan; Python lab, na may mga migration card para sa Python, TypeScript, C#, Java, at Rust; walang dependency sa cloud | 60–75 min |
| [05 Integrasyon sa Azure](./05-AdvancedTopics/mcp-integration/README.md) | Configuration ng Azure para sa aktuwal na paggamit | 60–120 min |
| [05 Multimodality](./05-AdvancedTopics/mcp-multi-modality/README.md) | Suporta ng/model provider para sa napiling media | 60–120 min |
| [05 Apendiks sa disenyo ng OAuth deployment](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opsyonal) | [Lokal na aralin sa OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) at [mga case study](./09-CaseStudy/README.md) | 60–120 min |
| [05 Tahasang konteksto](./05-AdvancedTopics/mcp-root-contexts/README.md) | Mga URI ng resource at awtorisasyon | 60–120 min |
| [05 Pagruruta](./05-AdvancedTopics/mcp-routing/README.md) | Pangangasiwa sa kahilingan at mga schema ng tool | 60–120 min |
| [05 Direktang tumawag sa modelo](./05-AdvancedTopics/mcp-sampling/README.md) | Tahasang configuration ng model provider, mga limitasyon sa gastos, at pahintulot | 60–120 min |
| [05 Pag-scale](./05-AdvancedTopics/mcp-scaling/README.md) | Ilapat ang mga aralin sa reliability at deployment | 60–120 min |
| [05 Pagpapatibay ng seguridad](./05-AdvancedTopics/mcp-security/README.md) | Balikan muna ang Secure | 60–120 min |
| [05 Halimbawa ng tool sa paghahanap sa web](./05-AdvancedTopics/web-search-mcp/README.md) | Mga kredensyal ng SerpAPI para sa aktuwal na paghahanap | 60–120 min |
| [05 Real-time na streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP at pagkansela | 60–120 min |
| [05 Real-time na paghahanap](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Workflow ng paghahanap at pangangasiwa sa mga resulta | 60–120 min |
| [05 Integrasyon ng Foundry agent](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Configuration ng Foundry para sa aktuwal na integrasyon | 60–120 min |
| [05 Pag-engineer ng konteksto](./05-AdvancedTopics/mcp-contextengineering/README.md) | Tahasang konteksto at mga resulta ng tool | 60–120 min |
| [05 Mga custom na transport](./05-AdvancedTopics/mcp-transport/README.md) | Mga karaniwang transport at JSON-RPC | 60–120 min |
| [05 Mga tampok ng protocol](./05-AdvancedTopics/mcp-protocol-features/README.md) | Pagtuklas, metadata, at mga error | 60–120 min |
| [05 Adbersaryal na pangangatwiran ng maraming agent](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestrasyon ng agent at limitadong access sa tool | 60–120 min |
| [05.18 Naka-host na agent gamit ang Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opsyonal – kailangan ng cloud) | Aralin 03.16; Azure subscription, Foundry project na may toolbox, at naka-deploy na modelo (mga bayad na resource); Python o .NET lamang | 60–90 min |
| [05.19 Mga beta extension: Skills, Server Cards, at Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (elektibo) | Mga tampok ng protocol; Python lamang; lokal na fixture ng Events na poll mode | 45–60 min |
| [05.20 Tasks extension: magbalik ng task, hindi pangako](./05-AdvancedTopics/mcp-tasks/README.md) | Mga tampok ng protocol; Python o C#; lokal na task store | 60–75 min |
| [05.21 Patakaran ng gateway: pahintulutan ang kahilingang aktuwal na ipinapasa ng gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Mga stateless na kahilingan at mga pangunahing kaalaman sa OAuth; Python o TypeScript; lokal na issuer; hindi inilalapat ang opsyonal na patakaran ng APIM | 75–90 min |
| [05.22 Enterprise auth: sino ang nag-isyu ng token na ito, at para kanino?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Mga pangunahing kaalaman sa OAuth at ang [aralin sa seguridad](./02-Security/README.md); Python o TypeScript; mga lokal na issuer lamang, walang Entra o Okta tenant | 60–90 min |

### Matuto mula sa komunidad

**Antas:** Katamtaman. Magdala ng kongkretong tanong o maliit na pagbabagong mapag-uusapan.
Basahin ang 06, pagkatapos ay ang 07; gamitin ang gabay sa server bilang sanggunian, hindi bilang pag-endorso
sa bawat integrasyong nakalista.

| Aralin | Tinatayang oras |
| --- | --- |
| [06 Mga ambag sa komunidad](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Hindi katumbas ng tiwala ang pagtuklas](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Mga aral mula sa maagang paggamit](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Gabay ng Microsoft sa MCP server](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Bumuo ng kumpletong workflow

**Antas:** Katamtaman. Sundin ang
[mga paunang kinakailangan ng module 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
para sa Python, Git, editor, at mga napiling pagsasanay sa browser/at modelo.
Kumpletuhin ang mga lab na ito ayon sa pagkakasunod-sunod:

| Lab | Tinatayang oras |
| --- | --- |
| [10.1 Siyasatin ang mga modelo at agent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Ikonekta ang browser agent](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Bumuo ng weather server](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 I-automate ang workflow sa development](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Magdagdag ng pagkuha mula sa database

**Antas:** Advanced. Gamitin ang
[pangkalahatang-ideya ng database at RAG lab](./11-MCPServerHandsOnLabs/README.md)
upang pumili ng mga offline na pagsasanay o naka-configure na PostgreSQL/na gawain sa Azure.
Alamin ang [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
at [mga embedding](./00-Introduction/glossary.md#embedding) bilang mga konsepto ng application,
hindi bilang mga karagdagang primitive ng MCP. Sundin ang mga lab ayon sa pagkakasunod-sunod; iisang application ang binubuo ng mga ito.

| Lab | Tinatayang oras |
| --- | --- |
| [11.00 Panimula](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arkitektura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Seguridad](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Setup](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Database](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP server](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Mga tool](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantikong paghahanap](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Pagsusuri](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Deployment](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Elektibo: dalawang aktuwal na replica](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Pagsubaybay](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Mga pinakamahuhusay na kasanayan](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Sumubok ng ibang host

**Antas:** Katamtaman. Gamitin ang
[pangkalahatang-ideya ng tooling](./12-tooling/README.md) at tingnan ang suportadong
rebisyon ng protocol at modelo ng pahintulot ng host bago kumonekta ng server.

| Aralin | Tinatayang oras |
| --- | --- |
| [12.01 MCP sa GitHub Copilot app](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Checkpoint:** Ipaliwanag kung ano ang idinaragdag ng napili mong sangay, ulitin ang lokal na
pagsasanay nito kung mayroon, at ibukod ang mga lokal na fixture sa asal ng
aktuwal na provider. Bumalik sa Testing at Secure tuwing babaguhin mo ang mga transport,
kredensyal, access sa data, o mga side effect.

## Patuloy na matuto

Gamitin ang [glosaryo](./00-Introduction/glossary.md) para sa mga kahulugan, ang
[opisyal na dokumentasyon ng MCP](https://modelcontextprotocol.io/) para sa gabay sa protocol,
at ang [organisasyon ng MCP sa GitHub](https://github.com/modelcontextprotocol)
para sa pagbuo ng SDK at espesipikasyon.

Para mag-ambag ng maliit na pagpapahusay, sundin ang
[Mga ambag sa komunidad](./06-CommunityContributions/README.md).
May mga halimbawang partikular sa wika, mga ilustrasyon ng source, at
mga awtomatikong nabuong salin ang kurikulum; gamitin ang araling Ingles at ang sample
README nito bilang panimulang punto para sa pagbabago sa source.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
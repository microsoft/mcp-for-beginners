# MCP sa Aksyon: Mga Case Study sa Tunay na Mundo

[![MCP sa Aksyon: Mga Case Study sa Tunay na Mundo](../../../translated_images/tl/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(I-click ang larawan sa itaas upang panoorin ang video ng araling ito)_

Ang Model Context Protocol (MCP) ay nagbabago sa paraan ng pakikipag-ugnayan ng mga AI application sa data, mga tool, at serbisyo. Inilalahad ng seksyong ito ang mga case study sa tunay na mundo na nagpapakita ng mga praktikal na paggamit ng MCP sa iba't ibang sitwasyon sa negosyo.

## Pangkalahatang-ideya

Ipinapakita ng seksyong ito ang mga kongkretong halimbawa ng pagpapatupad ng MCP, na nagbibigay-diin sa kung paano ginagamit ng mga organisasyon ang protocol na ito upang lutasin ang mga kumplikadong hamon sa negosyo. Sa pagsusuri sa mga case study na ito, mauunawaan mo ang kakayahang umangkop, lumawak, at ang mga praktikal na benepisyo ng MCP sa mga sitwasyon sa tunay na mundo.

Ang araling ito ay nakatuon sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Maaaring ibang rebisyon ang suportado ng mga panlabas na server; suriin ang kanilang compatibility
bago kumonekta. Sinusuportahan ng lokal na halimbawa ng dokumentasyon ang target na rebisyon.

## Ang iyong ruta sa mga case

Pagkatapos ng [module 8](../08-BestPractices/README.md), magsimula sa
[case ng dokumentasyon](./docs-mcp/README.md): nangangailangan ng Python ang offline na pagsasanay nito
ngunit hindi ng cloud account. Pagkatapos, pumili ng case na interesado ka. Ang iba pang case
ay pangunahing mga pagsusuri sa disenyo; ang kanilang mga opsyonal na live na workflow ay nangangailangan ng
mga panlabas na serbisyo at maaaring may kaakibat na gastos.

| Case | Ang iyong isasanay | Antas at oras |
|---|---|---|
| [Pagkuha ng dokumentasyon](./docs-mcp/README.md) | Magpatakbo ng lokal na client at ihambing ang mga offline na resulta sa live na dokumentasyon. | Panggitna, 45–90 minuto |
| [Mga travel agent](./travelagentsample.md) | Sundan ang isang kahilingan sa pagitan ng isang application at mga MCP tool. | Panggitna, 20–40 minuto |
| [Azure DevOps at YouTube](./UpdateADOItemsFromYT.md) | Magdisenyo ng aprubadong update na nasuri ang rebisyon. | Panggitna, 20–40 minuto |
| [API Management](./apimsample.md) | Ilantad ang isang REST operation bilang tool at isaalang-alang ang mga kontrol sa access. | Panggitna, 20–40 minuto |
| [Paglalathala sa social media](./publora-social-publishing.md) | Magdisenyo ng mga pananggalang para sa tool na nagbabago ng panlabas na data. | Panggitna, 20–40 minuto |
| [GitHub MCP directory](#7-github-mcp-registry--accelerating-agentic-integration) | Suriin ang isang integrasyon bago ito pagkatiwalaan. | Panggitna, 20–40 minuto |

Hindi kasama sa mga tinatayang oras ang pag-install, pag-download, pag-setup ng account, at
paglalaan ng cloud resources. Para sa pag-navigate ang index, hindi ito karagdagang araling may takdang oras.
Bago magsimula, kumpletuhin ang mga pangunahing pagsasanay sa server at client sa
[module 3](../03-GettingStarted/README.md) at balikan ang
[seguridad](../02-Security/README.md). Ang MCP *host* ay ang application na
gumagamit ng MCP client upang makipag-ugnayan sa isang server; ang *tool* ay isang operation na
inilalantad ng server. Tingnan ang [mga pangunahing konsepto](../01-CoreConcepts/README.md) para sa pagbabalik-aral.

## Mga Pangunahing Layunin sa Pagkatuto

Sa pagtuklas sa mga case study na ito, magagawa mong:

- Maunawaan kung paano magagamit ang MCP upang lutasin ang mga partikular na problema sa negosyo
- Matutuhan ang iba't ibang pattern ng integrasyon at mga diskarte sa arkitektura
- Makilala ang pinakamahuhusay na kasanayan sa pagpapatupad ng MCP sa mga kapaligiran ng negosyo
- Maunawaan ang mga hamon at solusyong naranasan sa mga pagpapatupad sa tunay na mundo
- Matukoy ang mga pagkakataong magamit ang mga katulad na pattern sa sarili mong mga proyekto

## Mga Itinatampok na Case Study

### 1. [Azure AI Travel Agents – Reference Implementation](./travelagentsample.md)

Sundan ang isang kahilingan sa paglalakbay sa pamamagitan ng isang application orchestrator at mga
MCP tool na naka-host nang hiwalay. Ang orchestrator ang nag-uugnay sa mga agent; ang MCP ang nagbibigay ng
hangganan ng tool sa pagitan ng client at server.

### 2. [Pag-update ng mga Azure DevOps Item gamit ang YouTube Data](./UpdateADOItemsFromYT.md)

Magplano ng aprubadong update sa isang Azure DevOps work item gamit ang bilang ng
panonood sa YouTube. Suriin ang pinagmulan, bilang, timestamp, at rebisyon ng item bago magsulat ng anuman.

### 3. [Real-Time na Pagkuha ng Dokumentasyon gamit ang MCP](./docs-mcp/README.md)

Magpatakbo ng Python client laban sa isang lokal na server ng piling dokumentasyon. Opsyonal na
ihambing ang resulta sa live na paghahanap sa Microsoft Learn gamit ang tahasang
legacy compatibility.

### 4. [Interactive na generator ng plano sa pag-aaral gamit ang MCP](./docs-mcp/README.md)

Sa parehong case ng dokumentasyon, maglagay ng paksa at tagal upang bumuo ng mga lingguhang
seksyon mula sa mga resulta ng paghahanap. Ang output ay hindi sagot na binuo ng LLM o isang
beripikadong syllabus para sa sertipikasyon.

### 5. [Dokumentasyon sa Editor gamit ang MCP Server sa VS Code](./docs-mcp/README.md)

Ang parehong case ng dokumentasyon ay may opsyonal na walkthrough sa VS Code. I-configure
ang remote server, humiling ng read-only na paghahanap, at suriin ang mga pinagmulan nito.

### 6. [Paglikha ng APIM MCP Server](./apimsample.md)

Pumili ng API operation na ilalantad bilang tool at isaalang-alang ang mga kontrol sa access.
Gumagamit ang isang opsyonal na walkthrough ng Azure API Management (APIM), na maaaring may kaakibat na gastos.

### 7. [GitHub MCP Registry — Pagpapabilis ng Agentic Integration](https://github.com/mcp)

Tinutulungan ka ng GitHub MCP directory na makahanap ng mga integrasyon ng server.

#### Pangkalahatang-ideya
Ikinokonekta ng mga server ang mga application sa mga panlabas na tool at data. Makakatulong ang isang directory
sa paghahanap ng mga kandidato; hindi nito tinitiyak ang kanilang kaligtasan o compatibility.

#### Paglalahad ng Problema
Nagkakaiba ang mga server sa publisher, mga pahintulot, kalidad, at sinusuportahang bersyon ng protocol.
Kailangang suriin ang isang hindi pamilyar na integrasyon bago mo ito ikonekta.

#### Arkitektura ng Solusyon
Suriin ang listing at ang source at mga tagubilin sa pag-setup ng publisher. Suriin
ang mga hinihinging pahintulot at compatibility sa iyong client bago kumonekta.

#### Mga posibleng benepisyo
Maaaring gawing mas madaling mahanap ng mga listing ang mga detalye ng configuration. Mga panimulang
punto ang mga ito para sa pagsusuri, hindi mga pag-eendorso.

#### Estrhikong Halaga
Itala ang bersyon at mga pahintulot na iyong sinuri upang magawa ng ibang tao na
ulitin ang pagsusuri.

#### Subukan ito: Suriin ang isang listing

Buksan ang [GitHub MCP directory](https://github.com/mcp), pumili ng isang listing,
at itala ang publisher nito, source repository, mga hinihinging pahintulot, at
nakadokumentong bersyon ng protocol. Huwag itong i-install para sa pagsasanay na ito. Kung alinman sa
mga detalyeng iyon ay wala, markahan ang mga ito bilang hindi alam at suriin ang
dokumentasyon ng publisher bago kumonekta. Tulong sa paghahanap ang isang listing sa directory, hindi
patunay na ligtas ang isang server o na sinusuportahan nito ang isang partikular na rebisyon ng protocol.

### 8. [Paglalathala sa mga Social Network mula sa isang Agent](./publora-social-publishing.md)

Sinusuri ng case study na ito ang isang **remote MCP server na may kakayahang magsulat** — isa na ang mga tool
ay maaaring magsagawa ng mga panlabas na aksyon — gamit ang paglalathala sa social media bilang halimbawa. Dito
isinasaalang-alang ang isang draft, pag-apruba ng tao, at pag-iiskedyul nang hindi nangangailangan ng totoong post.

Isaalang-alang ang authorization, pag-apruba ng tao, ligtas na muling pagsubok, at nakahiwalay na pagsubok.
Ang mga annotation ng tool ay mga pahiwatig, hindi pagpapatupad ng pahintulot.

## Konklusyon

Ipinapakita ng mga case na ito ang iba't ibang gamit ng MCP: pagbabasa ng dokumentasyon, pagkonekta sa
mga umiiral na API, at pag-uugnay ng trabahong maaaring magbago ng panlabas na data. Gamitin ang
mga pattern bilang panimulang punto, hindi bilang mga sertipikasyon ng kahandaan para sa production.
Beripikahin ang napiling rebisyon ng protocol, SDK, pag-uugali ng provider, at authorization
sa kapaligiran kung saan mo balak patakbuhin ang bawat integrasyon.

## Mga Karagdagang Resource

- [Azure AI Travel Agents GitHub Repository](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Azure DevOps MCP Tool](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP Tool](https://github.com/microsoft/playwright-mcp)
- [Microsoft Docs MCP Server](https://github.com/MicrosoftDocs/mcp)
- [GitHub MCP Registry — Pagpapabilis ng Agentic Integration](https://github.com/mcp)
- [Mga Halimbawa mula sa MCP Community](https://github.com/microsoft/mcp)

## Suriin ang iyong pag-unawa

Pumili ng isang case at ipaliwanag kung aling application ang nag-uugnay sa trabaho, kung aling
operation ang isang MCP tool, at kung anong pahintulot ang kailangan ng tool. Halimbawa, sa
case ng dokumentasyon, tumatawag ang Python client ng read-only na tool sa paghahanap; ang
server ay hindi nag-uugnay ng plano sa pag-aaral.

## Ano ang susunod

- Nakaraan: [Module 8: Pinakamahuhusay na kasanayan](../08-BestPractices/README.md)
- Magsimula: [Pagkuha ng dokumentasyon](./docs-mcp/README.md)
- Pagkatapos ng mga case: [Module 5: Mga advanced na paksa](../05-AdvancedTopics/README.md)
- Opsyonal na lab sa susunod: [Module 10: Mga AI workflow](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Pag-aaral ng Kaso: Mga Ahente sa Paglalakbay ng Azure AI

## Overview

[Mga Ahente sa Paglalakbay ng Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
ay isang reference application na may maraming agent. Binibigyang-kahulugan ng orchestrator nito ang isang hinihinging paglalakbay
at tumatawag sa mga espesyalisadong tool sa pamamagitan ng mga MCP client. Isinasa-standardize ng MCP ang mga
interaksiyon ng tool na iyon; hindi nito mismo ino-orchestrate ang mga agent o iniimbak ang mga pag-uusap.

Nakatuon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Panggitna. **Oras:** 20–40 minuto, hindi kasama ang pagse-set up, mga pag-download,
at paglalaan ng mga serbisyo sa cloud. Kumpletuhin ang [kaso sa dokumentasyon](./docs-mcp/README.md)
muna. Nangangailangan ang pagsisiyasat na ito ng browser at ng naka-link na source; opsyonal ang pagpapatakbo ng
application.

Ang *orchestrator* ay application code na nag-uugnay sa mga hakbang. Isang MCP client
ang nag-uugnay sa application na iyon sa isang server, na naglalantad ng mga operasyong tinatawag na tool.

Ang paglalarawang ito ay sumusunod sa upstream
[README sa rebisyong c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
sinuri noong Disyembre 3, 2026. Ang pagiging tugma ng panlabas na application sa
MCP 2026-07-28 ay hindi napatunayan dito. Ang paglalarawan ng arkitektura ay hindi patunay ng
suporta sa protocol o kahandaan para sa produksyon.

## Mga layunin sa pagkatuto

- Ihiwalay ang orchestration ng application sa pag-access sa MCP tool.
- Sundan ang kahilingan ng user sa mga espesyalisadong serbisyo at pabalik sa UI.
- Ihambing ang mga framework ng orchestration habang pinananatiling pare-pareho ang hangganan ng tool.
- Tukuyin kung saan nabibilang ang deployment, identity, model inference, at observability.

## Architecture

![UI ng aplikasyon sa paglalakbay, mga orkestrador, at mga MCP tool server na hiwalay na naka-host](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Inililista sa dokumentasyon ng upstream application ang tatlong standalone na opsyon sa orchestration:
**LangChain.js**, **LlamaIndex.TS**, at **Microsoft Agent Framework**. Bawat
orchestrator ang nag-uugnay sa mga agent at MCP client. Ipinapatupad ang mga MCP server
nang magkakahiwalay sa Python, Node.js, Java, at .NET.

Ang mga nakadokumentong responsibilidad ng ahente ay:

| Bahagi | Responsibilidad |
|---|---|
| Pag-unawa sa mga tanong ng customer | Kunin ang mga kagustuhan sa paglalakbay mula sa kahilingan ng user. |
| Rekomendasyon ng destinasyon | Magmungkahi ng mga destinasyon batay sa mga kagustuhang iyon. |
| Pagpaplano ng itineraryo | Bumuo ng itineraryo at plano sa paglalakbay. |
| Echo Ping | Magbigay ng maliit na halimbawa ng MCP server para sa mga pagsusuri ng koneksyon. |

Sinusuportahan ng mga container ang deployment sa Azure Container Apps. Inilalarawan ng upstream README
din ang instrumentation ng OpenTelemetry at ang Aspire Dashboard. Magkakahiwalay na usapin ang
orchestrator, provider ng modelo, at mga MCP server: hindi kailangang baguhin ng pagpapalit ng
endpoint ng modelo ang input schema ng isang tool.

Huwag ipagpalagay na kasama sa bawat deployment ang Azure AI Search, na pinamamahalaan ng isang MCP
server ang pag-uusap, o na pinagana ang mga kontrol sa pagkakakilanlan dahil lamang
tumatakbo ang application sa Azure. Suriin ang napiling upstream variant
at configuration ng deployment para sa mga katangiang iyon.

## Sundin ang kahilingan sa paglalakbay

Isaalang-alang ang kahilingan: "Magplano ng tatlong-araw na pagbisita sa Paris na may mga museo at pampublikong
transportasyon."

1. Ipinapadala ng UI ang kahilingan sa napiling application orchestrator.
2. Kinukuha ng bahagi para sa pag-unawa sa query ang destinasyon, tagal, at
   mga kagustuhan. Pinananatili ng host ang anumang estado ng pag-uusap na kailangan nito.
3. Gumagamit ang orchestrator ng mga MCP client para tawagin ang naaangkop na mga tool para sa destinasyon at
   itineraryo. Malayang bine-validate ng bawat server ang mga argumento ng tool nito.
4. Pinagsasama ng orchestrator ang mga resulta ng tool at output ng modelo, at nagbabalik ng plano
   sa UI.
5. Itinatala ng observability ang mga indibidwal na tawag upang maiba ang mga pagkabigo
   sa isang hindi kumpleto o hindi suportadong rekomendasyon.

Isa itong konseptuwal na trace ng mga dokumentadong component, hindi isang aktuwal na naitalang
execution. Hindi kumpirmadong booking ang mga rekomendasyon sa paglalakbay. Anumang extension
na nagbu-book o nagbabayad ay nangangailangan ng tahasang pag-apruba at awtorisasyon sa server-side;
mga pahiwatig ang mga anotasyon ng tool, hindi pagpapatupad ng pahintulot.

## Praktikal na Pagsisiyasat

Sundin ang upstream na
[mga tagubilin sa setup at arkitektura](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
para sa napiling rebisyon sa halip na kopyahin ang lumang script ng deployment.

1. Sa naka-link na README, hanapin ang diagram ng arkitektura at pumili ng isang
   orchestrator. Tukuyin sa diagram ang UI, orchestrator, at mga tool server.
2. Itala ang landas ng kahilingan mula Paris mula sa user hanggang sa serbisyo ng itineraryo
   at pabalik. Ihambing ito sa [konseptuwal na trace sa itaas](#follow-a-travel-request).
3. Opsyonal: siyasatin ang napiling implementasyon upang subaybayan ang schema at
   implementasyon ng isang tool. Itala ang mga input, output, pinagmumulan ng datos, at pagkabigo nito.
4. Kung patatakbuhin ito sa sarili mong kapaligiran, siyasatin ang aktuwal na rebisyon ng protocol.
   Para sa MCP 2026-07-28, magpadala ng kahilingan na may `2026-07-28` bersyon sa
   `_meta` (halimbawa `server/discover`pagkatapos ay tingnan ang `supportedVersions`),
   pagkatapos ay ilista at tawagan ang isang read-only na tool. Ang gumaganang `initialize` handshake ay nagpapatunay
   lamang ng legacy interoperability, hindi ng suporta sa kasalukuyang protocol.
5. Ihambing ang parehong hangganan ng tool sa ibang baryante ng orchestration. Ihiwalay ang
   estado na partikular sa framework mula sa mga mensahe ng protocol at lohika ng negosyo.

Gumagamit ang upstream na lokal na preview ng Docker Model Runner at isang malaking modelo; ito ay
hindi bahagi ng offline na Python test suite ng module na ito. Maaaring lumikha ng mga mapagkukunang may bayad ang deployment sa Azure. Suriin ang mga paunang kinakailangan, pagtataya ng gastos, mga setting ng pagkakakilanlan,
at mga tagubilin sa paglilinis
bago ito patakbuhin.

Kung nagbago ang source path, gamitin ang naka-pin na README sa itaas sa halip na ipagpalagay
na kapareho ang pinakabagong branch. Kung hindi mag-start ang lokal na modelo o container,
suriin ang mga prerequisite at log ng upstream; hindi
nangangailangan ng deployment ang pagsasanay sa diagram.

## Suriin ang iyong pagkaunawa

Aling bahagi ang nag-uugnay sa mga agent? Ang orchestrator ang gumagawa nito; dinadala ng MCP ang
mga kahilingan sa tool ng client-server. Hindi kumpirmadong booking ang isang rekomendasyon.
Para sa isang tool sa booking, hingin ang tahasang pag-apruba at ipatupad ang awtorisasyon sa
server, hindi lamang sa prompt.

## Mga pattern na maaaring ilipat

Panatilihin ang orchestration sa application, maglantad ng makitid na interface ng tool, at
beripikahin ang datos sa hangganan ng server. Gumamit ng pagkakakilanlan at awtorisasyon para sa bawat kahilingan
para sa mga protektadong HTTP tool sa halip na umasa sa dating koneksyon o isang
identifier ng session. Piliin ang
[kasalukuyang daloy ng awtorisasyon ng MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
para sa mga protektadong remote server; kunin ang mga kredensyal ng stdio mula sa kapaligiran.

Mga rekomendasyon ito sa disenyo para sa iyong implementasyon, hindi mga pahayag na
ipinatutupad na ng bawat upstream na variant ang mga ito.

## References

- [Pinagmulan ng Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Pagbe-bersyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Lokal na makabagong client ng dokumentasyon ng MCP](./docs-mcp/solution/python/README.md)

## Ano ang susunod

- Nakaraan: [Pagkuha ng dokumentasyon](./docs-mcp/README.md)
- Opsyonal na susunod na kaso: [Pag-update ng mga item sa Azure DevOps mula sa YouTube](./UpdateADOItemsFromYT.md)
- Bumalik sa: [Pangkalahatang-ideya ng mga case study](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
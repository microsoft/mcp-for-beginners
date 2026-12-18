# Case Study: Pag-update ng Azure DevOps Items mula sa YouTube Data gamit ang MCP

> **Disclaimer:** May mga umiiral nang mga online tool at ulat na maaaring i-automate ang proseso ng pag-update ng Azure DevOps items gamit ang data mula sa mga platform tulad ng YouTube. Ang sumusunod na sitwasyon ay ibinibigay bilang isang halimbawa ng paggamit upang ipakita kung paano maaaring gamitin ang MCP tools para sa automation at integration tasks.

## Overview

Ipinapakita ng case study na ito ang isang halimbawa kung paano maaaring gamitin ang Model Context Protocol (MCP) at mga kasangkapang kaugnay nito upang i-automate ang proseso ng pag-update ng Azure DevOps (ADO) work items gamit ang impormasyon mula sa online platforms, gaya ng YouTube. Ang inilalarawang sitwasyon ay isa lamang ilustrasyon ng mas malawak na kakayahan ng mga tools na ito, na maaaring baguhin para sa marami pang katulad na pangangailangan ng automation.

Nakatuon ang araling ito sa [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Oras:** 20–40 minuto, hindi kasama ang pag-setup at
paglalaan ng mga kinakailangang resource. Kumpletuhin ang [kaso sa dokumentasyon](./docs-mcp/README.md) at
suriin ang [seguridad ng MCP](../02-Security/README.md). Ang sumusunod na pagsasanay ay isang
disenyong nakabatay sa papel: hindi kailangan ng mga account o pagbabago. Ang work item ay isang
tala sa Azure DevOps, at tinutukoy ng rebisyon nito ang bersyong binasa mo.

## Mga layunin sa pagkatuto

- Subaybayan ang data mula sa isang work item, sa pamamagitan ng browser tool, at pabalik sa isang iminungkahing pagbabago.
- Ipaliwanag kung bakit mahalaga ang mga pagsusuri sa pag-apruba at rebisyon para sa isang operasyong pagsulat.

Sa halimbawang ito, sinusubaybayan ng isang Advocate ang mga online session gamit ang mga ADO item, kung saan bawat item ay may URL ng YouTube video. Sa pamamagitan ng paggamit ng MCP tools, maaaring panatilihin ng Advocate na napapanahon ang mga ADO item gamit ang pinakabagong video metrics, gaya ng bilang ng views, sa isang paulit-ulit at automated na paraan. Ang pamamaraan na ito ay maaaring ilapat sa iba pang mga kaso kung saan kailangang pagsamahin ang impormasyon mula sa online sources papunta sa ADO o iba pang mga sistema.

## Scenario

Isang Advocate ang may responsibilidad na subaybayan ang epekto ng mga online session at community engagements. Bawat session ay nakalista bilang isang ADO work item sa proyektong 'DevRel', at ang work item ay may field para sa YouTube video URL. Upang tama ang pag-uulat ng abot ng session, kailangang i-update ng Advocate ang ADO item gamit ang kasalukuyang bilang ng video views at ang petsa kung kailan nakuha ang impormasyong ito.

## Tools Used

Isa itong konseptuwal na workflow para sa panlabas na serbisyo, hindi isang maisasagawang halimbawa.
Hindi pa nabeberipika rito ang suporta nila sa target na rebisyon ng protocol.
Sundin ang kanilang mga tagubilin sa pag-setup at tiyakin ang pagiging tugma bago kumonekta.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Nagbibigay ng programmatic access at update sa mga ADO work items gamit ang MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Nag-a-automate ng mga gawaing browser para kunin ang live na data mula sa mga web page, tulad ng mga istatistika ng YouTube video.

## Step-by-Step Workflow

1. **Tukuyin ang ADO Item**: Magsimula sa ID ng ADO work item (hal., 1234) sa proyektong 'DevRel'.
2. **Kunin ang URL ng YouTube**: Gamitin ang Azure DevOps MCP tool para kunin ang URL ng YouTube mula sa work item.
3. **Kunin ang Bilang ng mga Panonood ng Video**: Gamitin ang Playwright MCP tool para buksan ang URL ng YouTube at kunin ang kasalukuyang bilang ng mga panonood.
4. **Suriin at i-update ang ADO item**: Ipakita ang nakuhang bilang, URL ng pinagmulan,
   timestamp ng pagkuha, at iminungkahing pagbabago sa field para aprubahan bago isulat
   sa pamamagitan ng Azure DevOps tool. Panatilihin ang hindi kaugnay na nilalaman ng work item at
   gamitin ang revision check ng API upang maiwasang mapatungan ang mga kasabay na pag-edit. Kung ang
   bilang ng mga panonood ay hindi mabasa nang maaasahan, iulat na hindi ito available sa halip na
   mag-imbento ng halaga o magsulat ng zero.

## Example Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Technical Implementation

- **Orkestrasyon**: Ang host application o agent ang nag-uugnay sa magkakahiwalay na MCP
  client para sa Azure DevOps at Playwright. Nagbibigay ang MCP ng access sa mga tool ng bawat server;
  hindi nito mismo iniiskedyul ang mga workflow o ginagawang tagapag-orkestra ang isang server.
- **Hangganan ng tiwala**: Ituring ang mga pahina ng browser at teksto ng work item bilang hindi pinagkakatiwalaang data,
  hindi mga tagubilin. Limitahan ang pag-navigate sa browser sa inaasahang pampublikong
  pinagmulan ng video at ibigay lamang ang mga pahintulot sa work item na kailangan para sa inaprubahang pag-edit.
- **Awtomasyon**: Maaaring simulan nang manu-mano ang proseso o iiskedyul itong tumakbo nang regular upang mapanatiling napapanahon ang mga ADO item.
- **Pagpapalawak**: Maaaring palawakin ang parehong padron upang i-update ang mga ADO item gamit ang iba pang online na sukatan (hal., mga like, komento) o mula sa iba pang platform.

## Magsanay at suriin

Nang hindi kumokonekta sa alinmang serbisyo, sumulat ng iminungkahing update para sa item `1234`:
isama ang source URL, naobserbahang bilang, oras ng pagkuha nito, at rebisyon ng item
Gumamit ng mga inimbentong halaga at lagyan ang mga ito ng label na ganoon. Kung nawawala ang bilang,
dapat sabihin ng iyong panukala na "hindi available" at huwag gumawa ng update. Kung nagbago ang rebisyon
matapos itong basahin, basahin itong muli at kumuha ng pag-apruba para sa binagong panukala.
Para sa opsyonal na live na implementasyon, tiyaking sinusuportahan ng napiling tool ang
pagsusuri ng rebisyon bago payagan ang mga pagsusulat; kung hindi, huwag magpatuloy sa isang
update na walang proteksiyon.

## Buod

- **Kahusayan**: Binabawasan ang manu-manong pagsisikap ng mga Tagapagtaguyod sa pamamagitan ng pag-automate sa pagkuha at pag-update ng mga sukatan ng video.
- **Layunin sa katumpakan**: Itala ang naobserbahang bilang at oras ng pagkuha, sa halip na
  mag-angkin ng eksaktong live na sukatan. Maaaring makahadlang sa pagkuha ang mga pagbabago sa layout ng page, pinaikling bilang, at
  hindi available na content; mas piliin ang isang awtorisadong structured
  data API kapag available.
- **Pagiging nauulit**: Nagbibigay ng magagamit-muling workflow para sa mga katulad na sitwasyong may kinalaman sa iba pang pinagmumulan ng data o mga sukatan.

## References

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## What's Next

- Naunang opsyonal na kaso: [Mga ahente sa paglalakbay](./travelagentsample.md)
- Susunod na opsyonal na kaso: [API Management](./apimsample.md)
- Bumalik sa: [Pangkalahatang-ideya ng mga case study](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
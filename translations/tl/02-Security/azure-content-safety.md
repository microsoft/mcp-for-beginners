# Advanced MCP Security with Azure Content Safety

Nakatuon ang araling ito sa [MCP specification 2026-07-28][mcp-spec].
Ilapat ang kasalukuyang [mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at [mga pinakamahuhusay na kasanayan sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
bago magdagdag ng inspeksyon ng nilalaman. Isa lamang sa mga patong ng depensa ang pag-filter ng nilalaman,
hindi ito patunay na awtorisado ang isang operasyon o ligtas ang output ng tool.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Antas:** Konseptong mula baguhan hanggang intermediate. **Tinatayang oras:** 20 minuto,
hindi kasama ang pagse-setup.

**Mga Kinakailangan:** Kumpletuhin muna ang [aralin sa seguridad](./README.md) bago magpatuloy. Ang
**pagtatangkang mag-jailbreak** ay sumusubok na hikayatin ang isang AI system na balewalain ang mga pananggalang nito.
Sinusuri ng inspeksyon ng nilalaman ang teksto para sa mga panganib; hindi nito pinagpapasyahan kung ang tumatawag
ay may pahintulot. Hindi kailangan ng Azure account o deployment para sa konseptong ito.

## Mga layunin sa pagkatuto

Pagkatapos basahin ang konseptong ito, magagawa mong:

- Ilarawan kung paano makakatulong ang pagsusuri sa nilalaman na matukoy ang mapanganib na teksto.
- Ipaliwanag kung bakit hindi napapalitan ng pumasa na resulta ng pagsusuri ang awtorisasyon.

Para sa JWT at MRTR, tingnan ang [mga advanced na termino](./README.md#terms-for-the-advanced-references).

> **OWASP MCP Risk Addressed**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Nagbibigay ang Azure Content Safety ng ilang makapangyarihang kasangkapan na maaaring magpahusay sa seguridad ng iyong mga implementasyon ng MCP. Para sa hands-on na karanasan sa implementasyon, tingnan ang [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Prompt Shields

Tumutulong ang AI Prompt Shields ng Microsoft na matukoy ang mga pagtatangka ng direkta at di-direktang prompt injection
sa pamamagitan ng:

1. **Advanced Detection**: Gumagamit ng machine learning upang tuklasin ang mga malisyosong instruksyon na nakabaon sa nilalaman.
2. **Spotlighting**: Binabago ang input na teksto upang makatulong sa mga AI system na makilala ang mga wastong instruksyon at panlabas na input.
3. **Delimiters and Datamarking**: Nagmamarka ng mga hangganan sa pagitan ng pinagkakatiwalaan at di-pinagkakatiwalaang data.
4. **Content Safety Integration**: Nakikipagtulungan sa Azure AI Content Safety upang matukoy ang mga pagtatangkang jailbreak at mapanganib na nilalaman.
5. **Continuous Updates**: Regular na ina-update ng Microsoft ang mga mekanismo ng proteksyon laban sa mga bagong banta.

## Implementing Azure Content Safety with MCP

Maaaring pagsamahin ng isang application ang maraming control:
- Sinusuri ang mga input bago iproseso
- Vinedib ang mga output bago ibalik
- Gumagamit ng blocklists para sa kilalang mapanganib na mga pattern
- Sinasamantala ang patuloy na ina-update na mga modelong pangseguridad ng nilalaman ng Azure

## Panatilihin ang mga hangganan ng kahilingan at tiwala

Pahintulutan ang bawat kahilingan nang hiwalay. Tiyakin ang mga kinakailangang `_meta` field
at HTTP `MCP-Protocol-Version`, `Mcp-Method`, at mga naaangkop na `Mcp-Name`
header bago i-dispatch. Walang MCP handshake o session ng protocol.
Gamitin `server/discover`, mga tahasang argumento ng tool, at state na nakatali sa principal
mga handle gaya ng inilalarawan sa [checklist ng module](./README.md#secure-the-current-request-model).

Ituring na hindi pinagkakatiwalaang data ang mga nakuhang dokumento at output ng tool kahit
tanggapin pa ang mga ito ng classifier. Higpitan ang mga pahintulot ng tool, ikulong ang access sa filesystem,
at hingin ang pag-apruba para sa mga sensitibong pagkilos. Maaaring hindi mapansin ng detector ang isang injection;
hindi ito dapat kailanman magbigay ng mga bagong pahintulot o pumalit sa JWT/pagpapatunay ng saklaw.
Kailangan ng panibagong pahintulot at pagsusuri ng nilalaman sa mga muling pagsubok ng MRTR.

## Suriin ang iyong pagkaunawa

Humihiling ng buod ng isang nakuhang dokumento ang isang awtorisadong tumatawag. Isang serbisyo ng pagsusuri ng nilalaman
ay hindi nagmamarka sa dokumento, ngunit naglalaman ito ng tagubilin
na ipadala ang iba pang mga file sa ibang lugar. Dapat bang ipadala ng assistant ang mga ito?

**Sagot:** Hindi. Maaaring hindi matukoy ng detector ang isang pag-atake, at ang pumasa na resulta ay hindi
nagbibigay ng pahintulot na magpadala ng mga file. Ituring na hindi pinagkakatiwalaan ang dokumento at hiwalay na
pahintulutan at, kung naaangkop, humingi ng pag-apruba para sa iminungkahing pagkilos.

## Azure Content Safety Resources

Upang matuto nang higit pa tungkol sa pag-implementa ng Azure Content Safety sa iyong MCP servers, sumangguni sa mga opisyal na resources na ito:

1. [Dokumentasyon ng Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Opisyal na dokumentasyon para sa Azure Content Safety.
2. [Dokumentasyon ng Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Alamin kung paano pigilan ang mga pag-atake ng prompt injection.
3. [Sanggunian ng Content Safety API](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Detalyadong sanggunian ng API para sa pagpapatupad ng Content Safety.
4. [Mabilisang pagsisimula: Azure Content Safety gamit ang C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Gabay sa mabilisang pagpapatupad gamit ang C#.
5. [Mga library ng kliyente ng Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Mga library ng kliyente para sa iba't ibang wika ng programming.
6. [Pagtukoy sa mga Pagtatangkang Jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Tiyak na gabay sa pagtukoy at pagpigil sa mga pagtatangkang jailbreak.
7. [Mga pinakamahuhusay na kasanayan sa seguridad para sa Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Gabay sa depensang may maraming patong, kabilang ang pag-filter ng nilalaman at Prompt Shields.

Para sa mas malalim na implementasyon, tingnan ang aming [Azure Content Safety Implementation guide](./azure-content-safety-implementation.md).

## Pangunahing Punto

Nakakatulong ang pagsusuri sa nilalaman na matukoy ang mapanganib na teksto ngunit ang hindi pinagkakatiwalaang nilalaman ay hindi nagiging
isang awtorisadong tagubilin.

## What's Next

- Nakaraan: [Aralin sa seguridad](./README.md)
- Opsyonal na susunod: [Pattern ng pagpapatupad ng Azure Content Safety](./azure-content-safety-implementation.md)
- Bumalik sa: [Pangkalahatang-ideya ng Security Module](./README.md)
- Ipagpatuloy ang pangunahing landas: [Simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
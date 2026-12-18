# Pagpapatupad ng Azure Content Safety sa MCP

Nakatuon ang araling ito sa [Espesipikasyon ng MCP 2026-07-28][mcp-spec].
Ilapat ang kasalukuyang [mga kinakailangan sa awtorisasyon](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
at [opisyal na pinakamahuhusay na kasanayan sa seguridad](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Inilalarawan nito ang isang pattern ng integrasyon, hindi isang maipapatakbong implementasyon ng Azure SDK.
Walang Azure resource na idi-deploy ng kasamang lokal na halimbawa ng awtorisasyon.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Antas:** Sanggunian sa disenyo na panggitnang antas. **Tinatayang oras:** 20 minuto,
hindi kasama ang pagse-set up.

**Mga kinakailangan:** Basahin [mga konsepto ng Azure Content Safety](./azure-content-safety.md)
at kumpletuhin ang [aralin sa seguridad](./README.md). **Middleware** ay code na
tumatakbo bilang bahagi ng pagproseso ng kahilingan; ang isang **classifier** nagsusuri ng nilalaman para sa
mga posibleng panganib. Hindi nagbibigay ng awtorisasyon ang resulta ng classifier. Tingnan ang
[mga advanced na termino](./README.md#terms-for-the-advanced-references) para sa OAuth
mga termino ng kahilingan. Inilalarawan ng pahinang ito kung saan dapat ilagay ang mga pagsusuri; hindi ito isang maipapatakbong
implementasyon ng Azure SDK. Gamitin ang naka-link na Azure quickstart para sa pag-set up ng serbisyo.

## Mga layunin sa pagkatuto

Pagkatapos basahin ang sangguniang ito sa disenyo, magagawa mong:

- Ilagay ang inspeksyon ng nilalaman at awtorisasyon sa daloy ng kahilingan.
- Ilarawan kung ano ang gagawin kapag nag-time out ang kinakailangang pagsusuri sa inspeksyon.

> **Tinugunang Panganib ng OWASP MCP**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Para patibayin ang seguridad ng MCP laban sa prompt injection, tool poisoning, at iba pang partikular na kahinaan ng AI, lubos na inirerekomenda ang pagsasama ng Azure Content Safety. Ang gabay na ito sa pagpapatupad ay nakaayon sa [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Camp 3: I/O Security.

## Pagsasama sa MCP Server

Para isama ang Azure Content Safety sa iyong MCP server, idagdag ang content safety filter bilang middleware sa iyong request processing pipeline:

1. I-initialize ang filter sa pagsisimula ng server.
2. I-authenticate ang bawat kahilingan, patunayan ang mga saklaw at argumento, at suriin ang
   `Host`, `Origin`, nakalaan `_meta`, at mga naka-mirror na HTTP header.
3. Siyasatin ang hindi pinagkakatiwalaang nilalaman bago isagawa ang tool. Panatilihing hiwalay ang mga pahintulot sa operasyon
   sa pasya ng classifier ng nilalaman.
4. Siyasatin ang papalabas na nilalaman bago ito ibalik, kabilang ang nilalamang nakuha
   mula sa mga downstream tool. Panatilihin ang `resultType` envelope ng protocol.
5. Itala ang mga kaganapang pangkaligtasan na inalisan ng sensitibong detalye at magbigay ng alerto sa mga paglabag sa patakaran nang hindi
   nagtatala ng mga token, personal na data, o hilaw na sensitibong nilalaman.
6. Kapag nabigo ang inspeksyon, ihinto ang protektadong pagkilos at magbalik ng tahasang
   error. Huwag kailanman magpatuloy na para bang pumasa sa pagsusuring pangkaligtasan.

MCP `2026-07-28` ay walang handshake sa pagsisimula o sesyon ng protocol. Gamitin ang
`server/discover` at mga tahasang argumento o mga handle na nakatali sa principal. Para sa
MRTR, muling pahintulutan at siyasatin ang nilalaman sa bawat muling pagsubok; tiyakin na protektado ang
`requestState` bago ito gamitin. Tingnan ang
[checklist ng modelo ng kahilingan](./README.md#secure-the-current-request-model).

Makakatulong ang pagsusuri ng nilalaman na matukoy ang hindi ligtas o mapanlabang teksto, ngunit hindi nito
magagarantiya ang pagtuklas sa paglalason sa tool, pagkuha ng data, o mapaminsalang nilalaman.
Gamitin ang mga pagsusuri sa integridad ng tool, mga kontrol sa pag-access, at pangangasiwa sa output bilang magkakahiwalay na
panangga.

## Suriin ang landas ng pagkabigo

Ipagpalagay na nag-timeout ang serbisyo ng inspeksyon bago magsagawa ang isang tool ng aksyon
na inaatas ng iyong patakaran na siyasatin nito. Ihinto ang aksyong iyon at magbalik ng
tahasang error sa halip na ituring ang timeout bilang resultang pumasa. Subukang muli lamang
matapos pahintulutan ang isang bagong kahilingan at magtagumpay ang inspeksyon.

## Mga Pinakamahusay na Praktis para sa Pagsasama ng Azure Content Safety

1. **Mga Custom na Blocklist**: Gumawa ng mga custom na blocklist na partikular para sa mga pattern ng MCP injection
2. **Pag-aangkop ng Antas ng Kalubhaan**: Isaayos ang mga threshold ng kalubhaan batay sa partikular mong sitwasyon ng paggamit at antas ng pagtanggap sa panganib
3. **Komprehensibong Saklaw**: Ilapat ang mga pagsusuri sa kaligtasan ng content sa lahat ng input at output
4. **Pag-cache**: I-key ang mga resulta ng inspeksyon ayon sa content, policy/bersyon ng modelo, at
   hangganan ng tenant. Sundin `ttlMs`/`cacheScope` para sa mga resulta ng MCP; huwag muling gamitin
   ang naka-cache na content o mga desisyon sa awtorisasyon ng ibang principal.
5. **Gawi sa kaso ng pagkabigo**: Tiyaking mabibigo nang sarado ang mga operasyong nangangailangan ng inspeksyon
   kapag nag-time out o hindi available ang serbisyo; magbalik ng tahasang error
6. **Feedback ng User**: Magbigay ng malinaw na feedback sa mga user kapag na-block ang content dahil sa mga alalahanin sa kaligtasan
7. **Patuloy na Pagpapahusay**: Regular na i-update ang mga blocklist at pattern batay sa mga umuusbong na banta

Hindi maaasahang napipigilan ng mga classifier ang bawat prompt injection. Ituring ang tinanggap
na nilalaman bilang hindi pinagkakatiwalaan, ipatupad ang pinakamabababang pribilehiyo, at limitahan ang access sa filesystem matapos
malutas ang mga symlink, at panatilihin ang pag-apruba ng tao para sa mga sensitibong pagkilos.

## Karagdagang Mga Mapagkukunan

### Gabay sa Seguridad ng OWASP MCP
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/) - Komprehensibong OWASP MCP Top 10 na may Azure implementation  
- [MCP06 - Prompt Injection](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) - Detalyadong mga pattern ng prompt injection mitigation  
- [MCP Security Summit Workshop](https://azure-samples.github.io/sherpa/) - Hands-on Camp 3: I/O Security na sumasaklaw sa content safety  

### Dokumentasyon ng Azure
- [Azure Content Safety Overview](https://learn.microsoft.com/azure/ai-services/content-safety/)  
- [Prompt Shields Documentation](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)  
- [Azure AI Content Safety Quickstart](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)  

## Buod

Siyasatin ang nilalaman bilang hiwalay na layer at ihinto ang mga protektadong aksyon kapag nabigo ang kinakailangang
inspeksyon. Patuloy na pahintulutan ang mga kahilingan at paghigpitan ang access sa mga tool.

## Ano ang Susunod

- Nakaraan: [Mga konsepto ng Azure Content Safety](./azure-content-safety.md)
- Bumalik sa: [Aralin sa seguridad](./README.md)
- Ipagpatuloy ang pangunahing paglalakbay: [Simpleng pagpapatotoo](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
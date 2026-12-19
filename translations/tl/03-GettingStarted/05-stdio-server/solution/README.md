# Mga solusyon para sa MCP stdio server

Itinatarget ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pagkatapos ng [aralin tungkol sa stdio](../README.md), pumili ng solusyon. Ipinapaliwanag ng bawat gabay ang
mga kinakailangan ng runtime nito at kung paano ito patakbuhin. Ang stdio (standard input at output)
ay nagkokonekta ng client sa isang lokal na proseso. Gamitin ang Streamable HTTP para sa isang hiwalay na
naka-host na server; hindi na ginagamit ang legacy HTTP+SSE.

Pumili ng runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Ipinapakita ng mga solusyon ang mga tool gamit ang stdio. Iniiwasan ng stdio ang lokal na HTTP listener
ngunit hindi nito pinapalitan ang ligtas na pagpapatupad ng tool o awtorisasyon. Sundin ang bawat
tagubilin ng gabay para sa isang client na sumusuporta sa target na protocol.

## Ano ang susunod

Magpatuloy sa [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
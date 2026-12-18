# Kliyente ng Python MCP

Tinututukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng client na naglulunsad at nakikipag-ugnayan sa isang lokal na MCP server.

## Ang Matututuhan Mo

Tuklasin ang mga kakayahan ng server, magbasa ng resource, at tumawag ng tool.

## Mga Kinakailangan

Gamitin ang CPython **3.13.17** at **mcp==2.3.0**.

## I-set up at patakbuhin

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Sinisimulan ng client ang `server.py` sa pamamagitan ng stdio gamit ang `sys.executable`, at nadidiskubre ang
ang server, inililista ang mga tool at resource, binabasa ang `greeting://World`, at tinatawag ang
`add(1, 7)`. Ang resulta ng tool ay `{"result": 8}`.
Ang ibig sabihin ng Stdio ay nagpapalitan ng mga mensahe ang mga proseso sa pamamagitan ng standard input at output;
`sys.executable` tumutukoy sa Python interpreter na nagpapatakbo sa client.

## Ang Matututuhan Mo

`Client(..., mode="2026-07-28")` pinipigilan ang awtomatikong pagbalik sa isang legacy na
handshake (isang paunang pagpapalitan para sa negosasyon ng protocol). Nag-iimbak ang Pinned mode ng isang
sintetikong resulta ng pagtuklas: isang halagang binuo
nang lokal sa halip na natanggap mula sa server. Bilang resulta,
`session.discover()` ay maaaring magbalik nang hindi kumokontak sa server. Ang client
hayagang gumagamit ng `send_discover("2026-07-28")`, nagpapatunay sa `DiscoverResult`, at
ginagamit ang ibinalik na resulta para sa mga susunod na request.
Ipinapakita ng mga naka-type na object ng resulta ang `.tools`, `.resources`, at `.resource_templates`;
hindi mga payak na listahan ang mga ito.

Mula sa root directory ng repository, patakbuhin ang
[mga pinagsasaluhang Python test](../../../tests/python/README.md).
Pinapatakbo rin nila ang client mula sa ibang working directory.

Para sa opsyonal na lokal na pagsasanay sa paghahanap ng code, tingnan ang
[paghahanap ng code sa pamamagitan ng stdio](./code-lookup/README.md). Sinusuri nito ang pagkakaiba
sa pagitan ng pagpili ng folder, mga pahintulot ng proseso, at pagkakalantad ng data ng modelo.

Pattern ng pinagmulan: [mga transport ng opisyal na SDK client](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Pag-troubleshoot

Kung hindi ma-import ng client `mcp`, i-activate ang environment kung saan mo na-install
ang mga requirement. Kung mabigo ang discovery, tingnan ang output ng error at tiyaking naroroon ang
mga file ng client at server sa direktoryo ng solusyong ito.

## Suriin ang iyong pag-unawa

Bakit nagpapadala ang client na ito ng tahasang kahilingan sa pagtuklas? Ang pinned mode lamang ay maaaring
magbalik ng naka-cache na synthetic result sa halip na makipag-ugnayan sa server.

## Buod

Nagsisimula ng server ang kliyente, tinutuklas ang mga kakayahan nito, at tumatawag ng tool.

## Ano ang susunod?

Magpatuloy sa [aralin tungkol sa LLM client](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
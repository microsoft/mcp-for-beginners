# Magrehistro ng mga Python tool na may mga schema

Ang araling ito ay para sa [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng low-level na Python server na naglalarawan at nagbe-validate ng mga argumento ng tool.
Inilalarawan ng schema ang mga inaasahang pangalan at uri ng argumento.

## Mga matututuhan mo

Magrehistro ng tool na may schema at tawagin ito mula sa isang MCP client.

## Mga kailangan

Gumamit ng CPython **3.13.17** at **mcp==2.3.0**.

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Inilulunsad ng client ang low-level na stdio server at tinatawag ang `add(5, 3)`.
Inililista ng output ang `add` tool at naglalaman ang result content ng `8.0`.

## Ang matututuhan mo

`tools/schema.py` tumutukoy sa input model gamit ang Pydantic, isang Python data
library para sa validation;
`tools/add.py` ipinares ang schema sa handler nito. Inilalathala ng server ang
nang buo `model_json_schema()` sa halip na muling buuin nang mano-mano ang isang schema na may nawawalang detalye.
Nagrerehistro ito ng mga SDK `on_*` handler at nagbabalik ng mga error ng tool para sa mga invalid na input.

Patakbuhin ang [mga pinagsasaluhang Python test](../../../tests/python/README.md) mula sa
ugat ng repository. Vine-verify ng mga ito ang pagtuklas, mga valid at invalid na tawag, katatagan ng listahan
at pagpapatakbo ng client sa labas ng direktoryong ito.

Pattern ng source: [opisyal na gabay sa low-level na server](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Pag-troubleshoot

Kung hindi ma-import ng Python ang `mcp` o `pydantic`, i-activate ang virtual environment at
patakbuhin muli ang `python -m pip install -r requirements.txt` mula sa direktoryong ito.

## Suriin ang iyong pagkaunawa

Bakit magbibigay ng kumpletong input schema? Sinasabi nito sa mga client kung anong mga argumento ang
tinatanggap ng tool at sinusuportahan nito ang validation.

## Buod

Bine-validate ng server ang mga argumento ng tool batay sa isang schema at pinangangasiwaan ang bawat tawag.

## Ano ang susunod

Bumalik sa [aralin tungkol sa mga advanced na server](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
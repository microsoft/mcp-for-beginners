# Low-level na Python stdio server

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suriin ang isang server na humahawak sa mga kahilingan para sa MCP tool sa pamamagitan ng standard input at output.
Sinisimulan ng host ang server bilang subprocess at nagpapalitan ito ng mga mensaheng JSON-RPC
(mga nakaayos na kahilingan at tugon) sa pamamagitan ng mga stream na iyon.

## Mga matututuhan mo

Gumamit ng mga low-level handler upang ilista ang mga tool at patunayan ang mga tawag.

## Mga kailangan bago magsimula

Gumamit ng CPython **3.13.17** at **mcp==2.3.0**.

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Naghihintay ang server sa stdin. Ikonekta ang isang modernong MCP host gamit ang
Python executable ng kapaligirang ito at ang ganap na path papunta sa `server.py`.
Panatilihin sa stderr ang output ng diagnostic: JSON-RPC lamang ang laman ng stdout.
Itinatala ng server sa stderr ang mga ibinigay na pangalan at numero. Gumamit ng mga
halimbawang value na hindi sensitibo at suriin ang mga log bago ibahagi ang mga ito.

## Ang matututuhan mo

Ang low-level `Server` ay tumatanggap ng `on_list_tools` at `on_call_tool` mga handler,
hindi mga lumang decorator. Inilalantad nito ang `add`, `multiply`, `get_greeting`, at
`get_server_info`. Di-gaya ng `MCPServer`, kailangang patunayan ng low-level handler ang mga
argumento; pinatutunayan ng halimbawang ito ang bawat tawag ayon sa nakaanunsyong JSON Schema nito.
Inilalarawan ng schema ang mga inaasahang pangalan at uri ng argumento.
Nagdudulot ng tahasang resulta ng error ang mga di-wastong argumento at hindi kilalang tool.
Halimbawa, kapag tinawag ang `add` gamit ang `{"a": 5, "b": 3}` nagbabalik ito ng tekstong `8`.

Patakbuhin ang [mga Python test na pinagsasaluhan](../../../tests/python/README.md) mula sa
ugat ng repository. Hinahanap ng mga ito ang aktuwal na subprocess, tinatawag ang bawat tool, at
sinusuri ang metadata ng modernong resulta at mga error para sa mga hindi suportadong bersyon.

Pattern ng source: [opisyal na gabay para sa low-level server](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Subukan ang server

Pagkatapos i-install ang mga kinakailangan para sa mga test na pinagsasaluhan, patakbuhin ito mula sa
ugat ng repository sa parehong Python environment:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Dapat pumasa ang mga napiling test. Sila mismo ang nagsisimula ng subprocess ng server, kaya
ihinto ang server sa unang terminal kapag tapos ka na.

## Pag-troubleshoot

Kung pumalya ang mga import, i-activate ang environment na naglalaman ng sample at mga kinakailangan
para sa mga test. Kung mag-timeout ang pagtuklas sa Windows, subukang itakda ang
`PYTHONUNBUFFERED=1` sa terminal ng test bago patakbuhing muli ang command.
Sa PowerShell, itakda ito gamit ang `$env:PYTHONUNBUFFERED = "1"`.

## Suriin ang iyong pagkaunawa

Ano ang dapat gawin ng low-level handler sa mga argumento ng tool? Patunayan ang mga ito ayon sa
nakaanunsyong schema bago patakbuhin ang tool.

## Buod

Pinatutunayan ng server ang mga input ng tool at nagpapalitan ito ng mga mensahe ng MCP sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
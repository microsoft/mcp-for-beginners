# Halimbawang MCP calculator sa Python

Tinutukan ng araling ito ang [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumamit ng CPython **3.13.17** at **mcp==2.3.0**.

Kasama sa opsyonal na halimbawang ito ang [iyong unang server](../../01-first-server/README.md).
Nagbibigay ito ng apat na arithmetic tool sa pamamagitan ng lokal na koneksyon sa stdio; hindi nito
kailangan ng AI service o API key.

## Ang matututuhan mo

Magpatakbo ng lokal na calculator at tukuyin kung paano nito iniuulat ang di-wastong paghahati.

## Mga kinakailangan

Balikan ang aralin tungkol sa unang server sa itaas at gumamit ng CPython 3.13.17 kasama ang
MCP Python SDK.

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Naghihintay ang server ng JSON-RPC sa stdin. I-configure ang isang modernong MCP host gamit ang
executable na Python ng environment na ito at ang ganap na path ng script.
Normal lang na maghintay ang proseso ng client sa halip na magpakita ng web page.
Pindutin ang Ctrl+C para ihinto ito.

## Mga matututuhan at mabeberipika mo

Gumagawa ang SDK ng mga schema para sa `add`, `subtract`, `multiply`, at `divide`.
Inilalarawan ng bawat schema ang mga inaasahang input ng tool. Nangangahulugan ang Stdio na nag-uusap ang client at
server sa pamamagitan ng standard input at output.
Ang paghahati sa zero ay nagbubunga ng `isError: true`; hindi ito string na mukhang matagumpay na resulta.
Gumagamit ang sample ng discovery at metadata na likas sa SDK, hindi ng mga custom na stream
wrapper na nag-iinject ng mga bersyon o nagbabago ng mga tugon sa error.

Mula sa root directory ng repository:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Tingnan ang [pinagsasaluhang test matrix](../../tests/python/README.md) para sa saklaw ng wire
at mga limitasyon. `test_calculator.py` tumatakbo rin nang hiwalay gamit ang pytest.

## Pag-troubleshoot

Kung hindi ma-import ng Python ang `mcp`, i-activate ang virtual environment at i-install ang
`requirements.txt` mula sa direktoryo ng sample na ito. Kung nawawala ang `pytest` , i-install ang
mga kinakailangan sa test na ipinakita sa itaas. Dapat patakbuhin ng host ang server bilang stdio subprocess sa halip na kumonekta sa HTTP port.
sa halip na kumonekta sa isang HTTP port.

Pattern ng source: [mga opisyal na SDK tool](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Suriin ang iyong pagkaunawa

Ano ang mangyayari kapag zero ang divisor? Nagbabalik ng resulta ng error ang tool.

## Buod

Nagbibigay ang lokal na server ng apat na arithmetic tool at tumatanggi sa paghahati sa zero.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
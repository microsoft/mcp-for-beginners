# Disenyo ng tool sa Python

> Ang araling ito ay para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bumuo ng order desk na ang mga tool ay mapagpipilian ng modelo at maaaring
suriin ng kliyente bago pagkatiwalaan ang mga ito. Basahin ang [pangkalahatang-ideya ng aralin](../../README.md) muna.

## Mga paunang kailangan at pag-setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS//Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
`requirements.txt` nagtatakda ng mga nakapirming bersyon para sa MCP SDK 2.3.0, gayundin sa Pydantic at `jsonschema`
mga bersyong nalulutas nito, kaya nananatiling pare-pareho ang mga nabuong schema at ang mga hash sa
`tool_pins.json` ay nananatiling pare-pareho.

## Patakbuhin

```powershell
python -W error demo.py
python pin_tools.py --check
```

Kumokonekta ang demo sa `server.py` at `untrusted_server.py` sa loob ng proseso at nagpi-print ng
ulat na JSON. Ihambing ito sa [inaasahang output](../../README.md#run-the-lab).
Ipinapakita ng pagsusuri sa mga nakapirming bersyon ang `All 4 tool definitions match their pins.` at lumalabas nang may
exit code 0. Lalabas ito nang may exit code 1 kung may nagbago sa anumang depinisyon ng tool o sa pagkakasunod-sunod ng mga tool.

Upang patakbuhin ang order desk gamit ang stdio, halimbawa sa MCP Inspector, gamitin ang:

```powershell
python server.py
```

Kung sadya mong babaguhin ang pangalan, pamagat, paglalarawan, schema, o anotasyon ng isang tool, suriin ang bagong depinisyon, pagkatapos ay patakbuhin ang
upang muling isulat ang `python pin_tools.py` upang muling isulat ang
`tool_pins.json`.

## Beripikahin

```powershell
python -W error -m unittest -v test_tool_design
```

Asahan ang 37 pagsubok na papasa. Karamihan ay direktang kumokonekta sa server na nasa loob ng proseso. May isang pagsubok na
nagpapatakbo ng `server.py` nang dalawang beses bilang subprocess na gumagamit ng stdio upang matiyak na
pareho pa rin ang listahan ng mga tool pagkatapos mag-restart. Hinaharangan ng network test ang mga DNS lookup at mga koneksiyong socket na hindi loopback,
at mga pagkuha ng URL habang sinusuri nito ang mga remote `$ref` value.

Kung mayroon kang `pytest` na naka-install, pinapatakbo nito ang parehong hanay ng mga pagsubok:

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
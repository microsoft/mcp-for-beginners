# Unang MCP server sa Python

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bumuo ng lokal na server na nagbibigay ng mga arithmetic tool at resource ng pagbati.
Gumagamit ang server ng standard input at output (stdio) upang makipagpalitan ng mga structured
JSON-RPC na mensahe sa isang client.

## Mga matututuhan mo

Magpatakbo ng stdio server at ikonekta ang isang client sa mga tool at resource nito.

## Mga kinakailangan

Gumamit ng CPython **3.13.17** at opisyal na Python SDK **mcp==2.3.0**.

## Mag-set up at magpatakbo

Mula sa direktoryong ito, gumawa at mag-activate ng virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
Naghihintay ang server ng JSON-RPC sa stdin; normal lang na walang ginagawa ang terminal.
Pindutin ang Ctrl+C para ihinto ito. Para subukan ang halimbawang client, magbukas ng pangalawang terminal,
i-activate ang parehong virtual environment, at patakbuhin mula sa direktoryong ito:

```sh
python ../../../02-client/client_example_python.py
```

Sinisimulan ng client ang sarili nitong server, hinahanap ito, tinatawag ang `add` at `subtract`,
at binabasa ang `greeting://World`Kasama sa output nito ang mga resulta `8` at `6` at ang
pagbati `Hello, World!`. Tinutukoy nito ang path ng server nang hiwalay sa iyong
kasalukuyang direktoryo. Ihinto nang hiwalay ang unang server kapag tapos ka na.

## Ano ang matututuhan mo

`MCPServer` kumukuha ng mga tool schema mula sa mga type hint at nagrerehistro ng dynamic na
resource template. Inilalarawan ng schema ang mga inaasahang input ng isang tool; ang isang resource
template ay may kasamang variable, gaya ng `{name}` sa `greeting://{name}`. Ang type
hint, gaya ng `a: int`, ay nagdedeklara ng inaasahang uri ng value sa Python. Pinangangasiwaan ng SDK ang
pagtuklas, metadata ng kahilingan (impormasyong kasama sa isang kahilingan), at mga error.
Hindi kailangan ng custom na protocol stream adapter o initialization handshake.

Mula sa root ng repository, sundin ang
[mga tagubilin sa pagsubok ng shared Python](../../../tests/python/README.md).
Sinusubok ng mga ito ang aktuwal na stdio server, ang dalawang tool, ang resource template,
mga di-wastong argumento, mga deterministikong listahan, mga cache hint, at mga hindi suportadong bersyon.

Pattern ng source: [mga unang hakbang sa opisyal na SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Pag-troubleshoot

Kung hindi ma-import ng client ang `mcp`, i-activate ang environment kung saan mo ini-install
ang mga kinakailangan. Kung mukhang walang ginagawa ang server, normal lang iyon hanggang sa magpadala ang isang client ng
kahilingan sa pamamagitan ng stdio.

## Suriin ang iyong pagkaunawa

Kailangan ba ng halimbawang client ang server na sinimulan mo sa unang terminal?
Hindi. Sinisimulan nito ang sarili nitong proseso ng server.

## Buod

Nagbibigay ang server ng mga arithmetic tool at resource ng pagbati sa pamamagitan ng stdio.

## Ano ang susunod

Magpatuloy sa [iyong unang client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Weather MCP server

Matutuhan ang mga typed tool, resource, at prompt.
Para sa araling ito, kailangan ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang CPython **3.13.17**, MCP SDK **2.3.0**, opsyonal na debugpy **1.8.22**,
at opsyonal na Inspector **2.18.0**. Deterministikong fixture ang datos ng panahon,
hindi live na forecast; hindi kailangan ng panlabas na account para sa datos ng panahon.

Ito ang kasamang materyal na maaaring patakbuhin para sa [Lab 3](../../README.md). Isinasagawa ng isang tool ang
paghahanap ng lagay ng panahon, ipinapaliwanag ng resource ang fixture, at nagbibigay ang prompt ng
muling magagamit na kahilingan para sa isang modelo.

## Mag-install at magpatakbo

Mula sa direktoryong ito sa PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Panatilihing tumatakbo ang server. Ang endpoint nito ay `http://127.0.0.1:3001/mcp`.
Para sa stdio naman, patakbuhin `& $python .\src\__init__.py stdio` sa pamamagitan ng isang MCP
client; nakalaan ang stdout para sa mga mensahe ng protocol. Ihinto ang HTTP server gamit ang
Ctrl+C kapag tapos na.

Para sa uv, itakda ang `UV_PROJECT_ENVIRONMENT` sa maikli at nakalaang path gaya ng
`$env:TEMP\mcp10-weather-uv`. Para gamitin ang naka-commit na transitive resolution, patakbuhin
`uv sync --frozen --extra dev
--python 3.13.17`, pagkatapos ay `uv run --frozen python src/__init__.py http`.
Tingnan ang [mga tala ng module tungkol sa setup at platform](../../../README.md#install-and-test-the-complete-module).

## Subukan ang lahat ng kakayahan

Sundin ang [pinagsasaluhang setup ng Inspector](../../../inspector/README.md) sa halip na
i-install ang lumang Inspector 2.0 dependency bundle. Opsyonal ito at hindi
bahagi ng mga runtime dependency ng server.

| Operasyon | Input | Inaasahang resulta |
| --- | --- | --- |
| `server/discover` | Walang argumento | May kasamang `2026-07-28` at pagkakakilanlan ng server |
| `tools/list` | Walang argumento | `get_weather` na may mga schema ng input at output |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, at pinagmulan ng sintetikong datos |
| `resources/read` | `weather://guide` | Nagpapaliwanag sa fixture data |
| `prompts/get` | `weather_report`, Seattle | Babala tungkol sa sintetikong datos |

Ilista ang mga resource at prompt bago basahin ang mga ito. Nagbubunga ang mga walang laman na lokasyon ng
resulta ng tool na may `isError: true`; ang mga nawawalang resource ay nagbubunga ng error na JSON-RPC
`-32602`. Ibinibigay ng SDK ang kinakailangang `resultType`, metadata ng pagkakakilanlan, at
mga pahiwatig ng cache nang walang pasadyang serialization ng protocol.

Para sa Agent Builder, manu-manong idagdag ang lokal na Streamable HTTP endpoint at
piliin ang sarili mong available na deployment. Walang `.aitk` configuration o awtomatikong
koneksiyon na ibinibigay. Hindi maa-access ng agent na naka-host sa cloud ang iyong loopback server.

## Mag-debug at sumubok

Ihinto ang kasalukuyang listener, piliin ang environment na ito sa VS Code, at simulan:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Attach Python Debugger to `127.0.0.1:5678`, magtakda ng breakpoint sa `get_weather`,
at ikonekta nang hiwalay ang Inspector. Walang paunang naka-configure na compound launch
profile. Para sa awtomatikong validation, i-install ang
[test environment sa ugat ng module](../../../README.md#install-and-test-the-complete-module),
pagkatapos ay patakbuhin mula sa direktoryo ng module:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Sinusubukan ng mga test ang weather tool, resource, at prompt sa pamamagitan ng totoong SDK.
Nangangailangan ng interaktibong pagsusuri ang visual debugging at mga koneksyon sa Agent Builder.

## I-configure nang ligtas ang HTTP

Itakda ang `PORT` bago magsimula upang pumili ng ibang port, at i-update ang URL ng client.
Tumatanggap lamang ang server ng katumbas na loopback Host/at Origin. Wala itong
authentication: huwag itong ilantad sa pamamagitan ng tunnel o i-bind sa pampublikong interface.
Para sa authorization, TLS, isolation, at mga pahintulot bawat user sa production, tingnan
ang [hangganan ng deployment](../../../README.md#connect-and-deploy-safely).

## Pag-troubleshoot

- Kung hindi makapagsimula ang listener dahil ginagamit ang port 3001, ihinto ang ibang
  server o itakda ang `PORT` at i-update ang URL ng client.
- Kung hindi makakonekta ang Inspector, tiyaking tumatakbo ang server at
  pinili mo ang HTTP para sa loopback URL o stdio para sa Python command.
- Kung nag-uulat ang tool ng di-wastong lokasyon, magbigay ng string na hindi blangko at hindi hihigit sa
  120 character. Error sa protocol ang nawawalang resource, hindi datos ng panahon.

Bumalik sa [Lab 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
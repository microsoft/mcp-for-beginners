# Ikonekta ang isang modelo sa mga tool ng MCP

Saklaw ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ikonekta ang isang modelo sa isang lokal na MCP calculator gamit ang Python client.

## Ano ang matututuhan mo

Hayaang pumili ang modelo ng tool at ibalik ang resulta nito para sa pinal na sagot.

## Mga paunang kinakailangan

Gumamit ng CPython **3.13.17**, **mcp==2.3.0**, at **openai==3.44.0**.
Kailangan mo ng provider na tugma sa OpenAI at naka-configure na modelo.
Suriin ang [halimbawa ng Python client](../../../02-client/solution/python/README.md)
para sa pagtuklas at stdio ((karaniwang input at output)).

## I-set up at patakbuhin

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Sa macOS o Linux, gamitin ang `source .venv/bin/activate` at
`[ -e .env ] || cp .env.example .env`. Pinananatili ng hakbang sa pagkopya ang umiiral na
`.env` file.
Punan ang `OPENAI_BASE_URL`, `OPENAI_API_KEY`, at `OPENAI_MODEL` sa `.env`.
Gumamit ng endpoint na tugma sa OpenAI, gaya ng
`https://<resource>.openai.azure.com/openai/v1/`, at ang pangalan ng na-deploy mong modelo.
Huwag kailanman i-commit ang `.env` o ipadala ang kredensyal ng provider sa MCP server.
Panatilihing pribado ang file; maaaring may singil ang mga kahilingan sa provider.
Natanggap ng provider ang prompt, mga paglalarawan ng tool, at mga resulta ng tool. Gumamit ng
mga halimbawang walang sensitibong impormasyon at suriin ang mga patakaran ng provider mo sa pangangasiwa ng data.

```powershell
python client.py
```

Suriin ang iminungkahing pangalan at mga argumento ng tool, pagkatapos ay ilagay ang `y` upang aprubahan ang
tawag. Kapag tinanggihan ito o hindi interactive ang input, isasara ito nang ligtas nang hindi tinatawag ang
tool. Ipi-print ng client ang pinal na sagot ng modelo sa `Add 2 to 20`. Tama ang
resulta ng aritmetika na `22`, ngunit maaaring mag-iba ang pananalita at pagkilos ng modelo.

Sinisimulan ng client ang `server.py` sa pamamagitan ng stdio, tahasang tinutuklas ang makabagong
server, ipinapaalam sa modelo ang mga schema ng mga tool nito, nagtatanong bago isagawa ang napiling MCP
tool, at ibinabalik ang resulta ng tool sa provider para sa pinal na sagot.
Malinaw na nag-uulat ng error ang mga hindi kilalang pangalan ng tool at hindi wastong JSON argument.

## Pag-troubleshoot

Kung wala ang kinakailangang `OPENAI_` variable, tiyaking nasa `.env` direktoryong ito ang at naglalaman ito ng endpoint, API key, at pangalan ng na-deploy na modelo. Kung
tinanggihan ng provider ang kahilingan, tiyakin ang mga value na iyon at ang
pagiging available ng deployment nang hindi ibinabahagi ang iyong key.
availability nang hindi ibinabahagi ang iyong key.

## Mga matututuhan at mabe-verify mo

Ang modelo ang pumipili ng tool; ang MCP client ang nagpapatakbo nito. Inilalarawan ng schema ng tool ang
mga input parameter nito. Sa pagpapanatili ng orihinal na tawag ng assistant sa tool at ng
`tool_call_id` (identifier na nag-uugnay sa resulta at sa tawag) sa
usapan sa provider, magagamit ng modelo ang resulta sa halip na manghula.

Patakbuhin ang [mga shared na Python test](../../../tests/python/README.md) mula sa
ugat ng repository. Humihiling ang offline na mock ng provider ng `add(2, 20)` sa pamamagitan ng
tunay na SDK client at bine-verify na `22` naibabalik sa provider.
Para sa live na pagpapatakbo sa cloud, kailangan ang mga kredensyal ng provider at isang na-deploy na modelo.

Pattern ng source: [opisyal na SDK client](https://py.sdk.modelcontextprotocol.io/client/).

## Suriin ang iyong pagkaunawa

Sino ang nagpapatakbo ng tool na pinili ng modelo? Tinatawag ng MCP client ang MCP server,
at pagkatapos ay ibinabalik ang resulta sa modelo.

## Buod

Pinapatakbo ng client ang tool na pinili ng modelo at ibinabalik dito ang resulta nito.

## Ano ang susunod

Magpatuloy sa [gamit ang server sa VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# I-stream ang progreso ng MCP sa HTTP

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Magpatakbo ng lokal na HTTP server at client na nag-uulat ng progreso habang isinasagawa ang isang tool call.

## Mga matututuhan mo

Tumanggap ng mga abiso ng progreso na saklaw ng kahilingan sa pamamagitan ng Streamable HTTP.
Nauugnay ang mga abisong ito sa kahilingan sa tool na nagpasimula sa mga ito.

## Mga kailangan

Gamitin ang CPython **3.13.17** at **mcp==2.3.0**.

## Mag-set up at magpatakbo

Mula sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sa macOS o Linux, i-activate gamit ang `source .venv/bin/activate`.
Sa pangalawang terminal na gumagamit ng parehong environment, patakbuhin ang `python client.py`.
Ang endpoint ay `http://127.0.0.1:8000/mcp`.
Asahan ang mga ulat ng progreso na patuloy na tumataas `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, na susundan
ng mga pangalan ng naprosesong file at ng mensahe `hello`.

## Ang matututuhan mo

`process_files` gumagaya ng trabaho; hindi ito nagbabasa ng mga file mula sa disk.
`ctx.report_progress` nagpapadala ng mga abiso bilang Server-Sent Events (SSE) sa
tugon sa HTTP POST. Ang karaniwang FastAPI `/stream` route ay hindi isang MCP
implementasyon at hindi ito ginagamit dito. Hindi inihahain ang lumang `welcome.html` ng
sample na ito.

Stateless ang server: dala ng bawat kahilingan ang sarili nitong konteksto ng protocol. Ito
ay nagbibigkis lamang sa loopback (ang lokal na makina) at nagbe-validate ng mga header na Host at Origin
upang limitahan kung aling mga address at origin ng browser ang tinatanggap nito.
Gumagamit ang client ng makabagong discovery at metadata para sa bawat kahilingan. Hindi ito nagpapadala ng
`initialize`, gumagamit ng session header, o nagbubukas ng hiwalay na GET stream.
Huwag paganahin ang `json_response=True` kapag kailangan mo ng naka-stream na progreso.
Hindi para sa deployment sa internet ang araling ito na walang authentication at tumatakbo nang lokal; magpatuloy sa
aralin tungkol sa authorization bago maglantad ng endpoint sa ibang user.

Patakbuhin ang [mga pinagsasaluhang Python test](../../../tests/python/README.md) mula sa
ugat ng repository. Bineberipika ng mga ito ang totoong progreso sa HTTP, mga routing header, mga error sa bersyon
at mga tinanggihang Host/at Origin value.

Mga pattern sa source: [progreso ng SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
at [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Pag-troubleshoot

Kung hindi makakonekta ang client, tiyaking tumatakbo pa rin ang server sa
unang terminal at hindi ginagamit na ng ibang proseso ang port 8000. Kung pumalya ang mga import,
i-activate ang environment kung saan mo inilagay ang mga requirement.

## Suriin ang iyong pagkaunawa

Nagbabasa ba ang `process_files` ng mga file mula sa disk? Hindi. Gumagaya ito ng trabaho at nag-uulat ng
progreso para sa mga ibinigay na pangalan.

## Buod

Tumatanggap ang client ng progreso na saklaw ng kahilingan habang tumatakbo ang lokal na HTTP server.

## Ano ang susunod

Magpatuloy sa [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Mga Task sa Python

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mag-opt in sa `io.modelcontextprotocol/tasks` extension, mag-save ng task handle,
mag-restart, at i-poll ang parehong handle hanggang sa makuha ang resulta. Basahin muna ang
[pangkalahatang-ideya ng aralin](../../README.md) bago magpatuloy.

## Mga paunang kailangan at setup

Gumamit ng Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
Ang MCP SDK 2.3.0 lang ang naka-pin. Kasama na sa Python ang SQLite.

## Mga file

| File | Ano ang ginagawa nito |
| --- | --- |
| `server.py` | Ang server ng ulat `TasksExtension` ay naghahatid ng wire contract ng Tasks at nag-iimbak ng mga task sa SQLite. |
| `client.py` | Ang mga modelo ng Tasks, `TaskClient`, `TasksClientExtension`at isang demo na gumagamit ng stdio at nagre-restart sa kalagitnaan ng task. |
| `wire_trace.py` | Pinapatakbo ang server sa in-memory na Streamable HTTP kasama ang dalawang demo caller at itinatala ang wire. |
| `fixtures/wire-trace-2026-07-28.json` | Ang naka-commit na wire trace. |
| `test_tasks.py` | 21 test, tig-isa para sa bawat gawi sa [aralin](../../README.md#verify-the-behavior). |

## Patakbuhin

```powershell
python -W error client.py
```

Sinisimulan ng client ang `server.py` nang tatlong beses sa stdio. Bawat proseso ng server
ay gumagamit ng iisang SQLite file, kaya maipagpapatuloy ng ikatlong proseso ang task na ginawa ng ikalawang
proseso. Nagpi-print ang client ng JSON report. Ihambing ito sa
[inaasahang output](../../README.md#run-the-lab).

Inaalis ng client ang direktoryo ng estado nito (`.task-state`) kapag lumabas ito. Para mapanatili ang
`tasks.db` at `handle.json` upang masuri mo ang mga ito, patakbuhin ang
`python -W error client.py --keep-state`.

## Suriin ang wire trace

```powershell
python -W error wire_trace.py --check
```

Asahan ang isang linyang nagsisimula sa `Checked 8 exchanges` at nagtatapos sa
`every request sent 2026-07-28.` Kinukumpirma rin ng pagsusuri na isinama ng bawat
`tasks/*` kahilingan ang task ID nito sa `Mcp-Name` header.

Itinatala ng fixture ang pangalan at bersyon ng client ng SDK mismo. Pagkatapos mong mag-upgrade
ng SDK, buuin itong muli gamit ang `python -W error wire_trace.py` at suriin ang
diff bago mo ito i-commit.

## Beripikahin

```powershell
python -W error -m unittest -v test_tasks
```

Asahan ang 21 test na papasa. Karamihan ay tumatakbo laban sa isang in-memory na Streamable HTTP server
na may pekeng orasan, kaya walang naghihintay at walang nakikinig sa isang port. Isinasara ng
test sa pag-restart ang isang server at client, saka nagbubukas ng bagong server at client
sa parehong SQLite file. Pinapatakbo ng test para sa documented client ang `client.py` bilang isang
subprocess.

Maaari mo ring patakbuhin ang parehong mga test gamit ang pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Asahan `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
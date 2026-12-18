# Mga Subscription sa Python

Nakaayon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Makinig sa mga pagbabago sa board, muling kunin ang datos sa bawat event, at bumawi kapag
isinara ng server ang stream. Basahin muna ang [pangkalahatang-ideya ng aralin](../../README.md) bago magsimula.

## Mga kinakailangan at pag-setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
MCP SDK 2.3.0 lang ang naka-pin na bersyon.

## Patakbuhin

```powershell
python -W error client.py
```

Sinisimulan ng client `server.py` sa pamamagitan ng stdio, at sinusundan ang isang lifecycle ng subscription
at nagpi-print ng JSON report. Ihambing ito sa
[inaasahang output](../../README.md#run-the-lab).

## Beripikahin

```powershell
python -W error -m unittest -v test_subscriptions
```

Asahan ang 14 na pumapasang test. Karamihan ay direktang kumokonekta sa isang server na nasa proseso rin.
Sa halip, pinapatakbo ng test para sa pagkawala ng transport ang JSON-RPC dispatcher ng SDK sa mga memory stream,
isinara ang output ng server nang walang completion result, at nagbubukas ng
bagong koneksyon. Sinusuri nito ang `SubscriptionLost`, muling pakikinig, isang bagong snapshot
matapos may mapalampas na pagbabago, walang muling pagpapadala ng mga event, at paghahatid ng mga bagong event.
Ipinapadaan ng mga test para sa retry ang server sa `recording_relay` mula sa
`wire_recorder.py`, ibinabagsak ang unang `add_task` reply, at muling sinusubukan ito mayroon man o walang
isang `operation_key`. Pinapatakbo ng test para sa dokumentadong client ang stdio client bilang
subprocess na may `--record`, saka sinusuri ang naitalang trace.

## Magtala ng wire trace

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Para magtala ng anumang stdio server, anuman ang wika nito, ilagay ang recorder sa unahan ng
command nito: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Tingnan ang [Ihiwalay ang listen stream sa call stream](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
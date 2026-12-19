# Multi-round-trip na input sa Python

Nakatuon ang araling ito sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Matutong magbalik `input_required`, protektahan ang estado, kumuha ng pasya mula sa user, at
muling subukan gamit ang eksaktong pag-echo ng estado. Basahin ang
[mga hangganan ng identity at replay ng aralin](../../README.md#protect-continuation-state).

## Mga paunang kinakailangan at setup

Gumamit ng Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, i-activate gamit ang `source .venv/bin/activate` sa halip.
Naka-pin ang MCP SDK 2.3.0, Uvicorn 0.54.0, at httpx2 2.17.0.
2.0.0 ang minimum na sinusuportahang bersyon ng SDK; ginagamit ng halimbawang ito ang mas bagong target ng repository.

## Patakbuhin

```powershell
python -W error client.py
```

Asahan ang `input_required: original request has ended`. I-type ang `brief` kapag
na-prompt, pagkatapos ay asahan ang `complete: brief note about MCP`. Ulitin gamit ang `decline`
o `cancel`; asahang walang tala. Hindi kailanman awtomatikong nagbibigay ng pahintulot ang client.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
python -W error server.py --http
```

Sa ibang terminal na may kaparehong environment:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

Pareho ang interaksiyon. Ihinto ang server gamit ang Ctrl+C.

## Patakbuhin ang URL-mode lab

`url_server.py` naglalantad ng `demo_forecast`, na kumukuha ng gawa-gawang API key sa
sarili nitong loopback page. `url_client.py` ay nagpapakita ng eksaktong URL at nagtatanong bago ito
magbukas ng browser, hindi kailanman kinukuha ang URL mismo, at muling sinusubukan ang orihinal na tawag
para sa resulta. Basahin muna ang
[walkthrough ng aralin](../../README.md#ask-in-the-browser-without-exposing-credentials)
muna.

```powershell
python -W error url_client.py
```

I-type ang `open`, mag-sign in sa page bilang `local-process`, maglagay ng key gaya ng
`demo-key-12345`, pagkatapos ay pindutin ang Enter sa terminal. Asahan ang
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
I-type ang `decline` sa halip para makita ang
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Idagdag ang `--no-browser` para ipakita ang URL sa halip na magbukas ng browser.

Para sa HTTP, panatilihing `python -W error url_server.py --http` tumatakbo, pagkatapos ay patakbuhin:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Mag-sign in sa page bilang `local-alice`, ang identity na ipinapadala ng client na ito.

Tinatanggihan ng parehong client ang isang `resultType` na hindi nila nakikilala sa halip na ituring itong
kumpleto; tingnan ang
[Suriin ang resultType bago kumilos](../../README.md#check-resulttype-before-you-act).

## Beripikahin

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Asahang pumasa ang limang protocol test, `Ran 27 tests` kasama ang `OK` para sa URL-mode
at `resultType` mga test, at ang `preview_note` tool. Sinisimulan at itinitigil ng mga test ang
sarili nilang mga server at hinihintay nilang tumugon ang bawat HTTP server bago magsimula.
Sinusuri ng Inspector ang pagtuklas; sinusubok ng mga SDK client test ang buong round trip.
Tingnan ang [mga source ng API at ebidensiya](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
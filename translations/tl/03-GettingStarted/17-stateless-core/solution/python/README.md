# Walang-state na core sa Python

Para ito sa mga sumusunod na layunin ng araling ito: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Alamin ang pagtuklas, metadata sa bawat tawag, tahasang mga handle, at awtorisasyon sa pagitan ng mga replica
Basahin ang [aralin at babala tungkol sa pagkakakilanlang para lamang sa lokal na paggamit](../../README.md)
bago patakbuhin sa HTTP mode.

## Mga kailangan at pagse-set up

Gamitin ang Python 3.13.17. Sa direktoryong ito, gumawa at mag-activate ng virtual environment,
pagkatapos ay i-install ang mga eksaktong naka-pin na bersyon:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Sa Linux, mag-activate gamit ang `source .venv/bin/activate` sa halip.
Ang mga naka-pin na bersyon ay MCP SDK 2.3.0, Uvicorn 0.54.0, at httpx2 2.17.0.
Ang pinakamababang bersyong sinusuportahan ng SDK ay 2.0.0; 2.3.0 ang target ng repository.

## Patakbuhin

```powershell
python -W error client.py
```

Asahan ang pagtuklas sa `2026-07-28`pagtanggi sa sadyang hindi sinusuportahang
bersyon (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`at
`Documents: guide`Ipinapakita ng parehong STDIO na tawag ang replica `stdio`.

Para sa HTTP, panatilihing tumatakbo ang server na ito:

```powershell
python -W error server.py --http
```

Sa ibang terminal na gumagamit ng parehong environment:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Asahan ang magkaibang replica para sa paggawa at pagpapatuloy, pati na rin ang `Documents: guide`.
Ihinto ang server gamit ang Ctrl+C.

Agad na ipinapasa ng gateway ang mga bahagi ng tugon, pati ang mga
pagkilala. Tanging `subscriptions/listen` ang walang read timeout; ang mga karaniwang
tawag ay nananatili sa limang segundong timeout para sa upstream. Isinasara nito ang upstream response
kapag natapos ang downstream stream. Tingnan ang [aralin 3.19](../../../19-subscriptions/README.md)
para sa mga event ng pagbabago at muling pakikinig; hindi nagbabago ang katalogo ng basket na ito.
Ibinibigay ng tahasang bersyon ng server ang inirerekomendang metadata ng pagkakakilanlan ng tugon.
Hindi kailanman pinapalitan ng pagkakakilanlang iyon ang kredensyal na ginagamit sa pagtuturo.

## I-verify

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Asahan ang limang pumasa na pagsubok at dalawang nakalistang tool. Sinisimulan at ihihinto ng mga pagsubok ang sarili nilang
mga server. Nasa [aralin ang pinagmulan ng API at mga limitasyon ng ebidensiya.](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
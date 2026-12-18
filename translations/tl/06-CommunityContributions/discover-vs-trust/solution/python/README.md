# Hindi katumbas ng pagtitiwala sa Python ang pagtuklas

> Para sa araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

I-validate ang lokal na listahan ng registry, i-pin ang mga depinisyon ng tool na inaprubahan ng isang tao,
at panatilihin ang output ng tool bilang naka-quote na data. Basahin muna ang [pangkalahatang-ideya ng lab](../../README.md)
bago magsimula.

## Mga kinakailangan at setup

Gamitin ang Python 3.13.17. Sa direktoryong ito:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS/Linux, i-activate gamit ang `source .venv/bin/activate` sa halip. Ang tanging
pin ay MCP SDK 2.3.0. Ginagamit ng pagsusuri ng schema ang `jsonschema`, na
ay naka-install na rin ng SDK.

## Patakbuhin

```powershell
python -W error client.py
```

Ina-validate ng client ang tatlong listing sa `fixtures`, sinisimulan ang `server.py` sa
stdio nang tatlong beses, at nagpi-print ng JSON report. Ihambing ito sa
[inaasahang output](../../README.md#run-the-lab).

Elective ang Beta at opsyonal. Sa bawat pagtakbo, sinisimulan ang fixture sa isang bakanteng
`127.0.0.1` port, pagkatapos ay ihihinto ito:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Mga file

| File | Layunin |
| --- | --- |
| `trust_gate.py` | Pag-validate ng listing, pagtutugma ng package, allow-list na naka-key sa origin, pagha-hash ng depinisyon, tool gate, at naka-quote na output |
| `server.py` | Ang `MCPServer` fixture. Patakbuhin ito gamit ang `--variant trusted` o `--variant changed` sa stdio. Para sa elective, `loopback_http` inihahatid ito sa `127.0.0.1` gamit ang AI Catalog at Server Card. |
| `client.py` | Walkthrough ng tatlong pagtakbo |
| `server_card.py` | Pagkuha ng card para sa Beta elective, pag-validate nito, at paghahambing sa `server/discover` |
| `server_card_elective.py` | Pinapatakbo ang elective para sa isang variant ng card |
| `skill_gate.py` | Host-side gate ng Skills elective: mga pagsusuri sa manifest, mga pag-apruba na nakatali sa origin, mga lazy na beripikadong pagbasa, at `allowed-tools` mga pahintulot |
| `fixtures/skills.json` | Tatlong naitalang `skills/list` snapshot: pinagkakatiwalaan, may idinagdag na file, at may binagong paglalarawan |
| `test_discover_vs_trust.py` | Ang 37 offline na test |
| `fixtures/` | Isang wastong listing, isang di-wastong listing, isang listing na may maling namespace, at lokal na metadata ng package kasama ang `mcp-name` marker |
| `schema/` | Ang mga naka-pin na schema ng registry at Server Card, mga lisensya ng mga ito, at [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) na may mga URL, commit, at SHA-256 hash |

## I-verify

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Asahan na papasa ang 37 test. Maaari mo ring patakbuhin ang mga ito gamit ang
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Hindi gumagamit ng network ang mga test maliban sa `127.0.0.1` at walang credential, at ang fixture
ay hindi kailanman sumusulat saanman. Karamihan ay kumokonekta sa server na nasa proseso. Sinisimulan ng mga elective
test ang HTTP fixture sa isang bakanteng loopback port, at pinapatakbo ng mga test para sa nakadokumentong script ang
mga test gamit ang `client.py` at `server_card_elective.py` bilang mga subprocess, na may
mga babalang itinuturing na error.

| Klase ng test | Ano ang pinatutunayan nito |
| --- | --- |
| `ListingTests` | Pumapasa ang wastong listing. Hindi pumapasa sa naka-pin na schema ang di-wastong listing, at bumabagsak ang listing na may maling namespace dahil sa namespace at pagmamay-ari. Tinatanggihan ang mga kahawig na namespace, hindi tugmang package, maling npm o OCI marker, saklaw ng bersyon, at binagong byte ng schema. |
| `DiscoveryIsNotPermissionTests` | Hindi matatawag ang natuklasang tool hangga't wala ito sa allow-list. `readOnlyHint` ay hindi nagbibigay ng pag-apruba. Nakabatay ang pag-apruba sa naka-configure na origin, hindi sa `serverInfo`. |
| `ToolPoisoningTests` | Pumapasa ang di-nagbagong depinisyon. Hinaharang ang binagong paglalarawan, bagong tool, o pagbabagong annotation lamang hangga't hindi ito inaaprubahan ng isang tao. Nananatiling naka-quote na data ang binagong output at ipinasok na teksto, kasama ang pinagmulan ng mga ito. |
| `ServerCardElectiveTests` | Beta elective: tumutugma ang tumpak na card sa `server/discover` at walang ibinibigay na pahintulot; hindi tinatanggap ang card na may mga pagbabago kumpara sa `server/discover`, bumabagsak sa schema ang di-wastong card, tinatanggihan ang plain HTTP sa labas ng loopback, at kailangan na eksaktong isa sa mga ito ang catalog entry: `url` o `data`. |
| `DocumentedScriptsTests` | Pinapatakbo ang parehong script gamit ang `-W error`, walang isinusulat sa stderr, at ipinapakita ang mahahalagang resulta. |

Bumalik sa [pangkalahatang-ideya ng lab](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
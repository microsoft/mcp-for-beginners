# Obserbahan ang naka-host na endpoint nang hindi ipinapalagay ang rebisyon nito

Tinututukan ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pinatutunayan ng lokal na migration lab ang asal ng kurso noong Hulyo. Ang naka-host na serbisyo ay
hiwalay na obserbasyon, hindi garantiya. Ipinakikita ng mga capture na may petsa ang pampublikong
[Microsoft Learn MCP endpoint](https://github.com/MicrosoftDocs/mcp) na sumasagot sa
isang SDK client. Walang tool na tinawag, walang kredensyal na ibinigay, at walang binayarang
resource na ginamit.

## Naobserbahan noong Disyembre 5, 2026

Client: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Simula sa UTC | Mode at ebidensiya | Resulta | Ano ang pinatutunayan nito |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Kinakailangan sa modernong mode](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), isang `server/discover` kahilingan gamit ang Hulyo `_meta` | HTTP 200 na may dalang JSON-RPC `-32601`: `Method 'server/discover' is not available.` Lumalabas ang client na may exit code 1 at walang ipinadadalang `initialize`. | Hindi pinatunayan ng probe na ito ang suporta sa Hulyo. Ang tagumpay ng HTTP lamang ay hindi nangangahulugan ng tagumpay ng RPC. Hindi tinutukoy ng error lamang kung mas luma ang rebisyon. |
| 01:47:56.823829 | [Tahasan na legacy](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), isang hiwalay na koneksiyong may `initialize`, `notifications/initialized`, at `tools/list` | Hiniling ng handshake ang 2025-11-25 at pinili ng server ang **2025-06-18**. Nakalista sa iisang pahina ng catalog ang `microsoft_docs_search`, `microsoft_code_sample_search`, at `microsoft_docs_fetch`, nang walang susunod na cursor. | Ginamit ng nakuhang koneksiyon ang 2025-06-18. Hindi pinatutunayan ng paglilista ng mga tool ang pagpapatakbo ng mga ito, ang asal noong Hulyo, ang paghahatid ng subscription, o ang suporta sa mga extension. |

Inaasahan ang modernong pagkabigo para sa may-petsang obserbasyong ito,
hindi ito pahintulot na tahimik na mag-downgrade. Ang ikalawang command sa ibaba ay hiwalay at tahasang pagpili ng compatibility. Ang HTTP 401 o 403 ay pagkabigo sa awtorisasyon,
hindi ebidensiya ng mas lumang protocol; sa halip na magtala ng matagumpay na legacy na obserbasyon, naglalabas ng error ang observer.
Ang mga ito ay mga na-decode na JSON-RPC frame at obserbasyon ng HTTP status, hindi isang packet
capture.

mga tala ng recorder ang mga record. Tinangka rin ng legacy SDK ang
pag-aasikaso sa transport nito; walang RPC method ang dalawang HTTP 405 status record at `event` hindi tinutukoy ng mga ito ang rebisyon ng protocol. Walang HTTP credential,
cookie, o session handle na naitala sa alinmang trace.
Hindi mapagkakatiwalaang data ang mga tagubilin ng server at paglalarawan ng mga tool sa capture;
hindi ito mga tagubilin sa mambabasa o pahintulot na tumawag ng mga tool.
Isagawa nang sinasadya
Nananatiling offline ang karaniwang lab at CI. Pagkatapos ng

## pag-setup ng Python

, patakbuhin mula sa
[Para sa obserbasyon sa itaas, asahan ang exit code](../solution/python/README.md#prerequisites-and-setup)at ang error sa pagtuklas. Huwag awtomatikong subukang muli sa legacy mode. Para sadyang magsagawa ng
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

hiwalay na legacy na obserbasyon: **1**, `Wire evidence: unproven`,
Asahan ang exit code
at

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

para sa nakuhang **0** bersiyon ng serbisyo. Maaaring mag-iba ang mga tugon sa hinaharap. May kabuuang takdang 45 segundo ang dalawang command
`Wire evidence: legacy (initialize negotiated 2025-06-18)` at sine-save ng mga ito ang mga timestamp sa UTC, bersiyon ng client at mga frame. May nakapirming pampublikong endpoint ang observer, walang opsiyon para sa kredensyal at walang
path.
Kung wala ang
, mabibigo ito bago kumonekta o magsulat ng obserbasyon. `tools/call` Magtabi ng bagong file na may petsa sa tuwing muling magsusuri; huwag patungan ang mga makasaysayang capture para lang pumasa ang isang pagsubok.
Uriin ang nagbagong resulta batay sa ebidensiya sa wire. `--live`Mag-verify offline

gumagamit ng mga loopback peer para tingnan ang pagtanggi, tahasang paglilista sa legacy mode,
mga pagkabigo sa awtorisasyon at ang live opt-in. Binabasa rin nito ang mga naka-commit na

## capture at pinatutunayang

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` wala sa dalawa
ang tumutupad sa
. Tumatakbo ang mga pagsusuring ito **sa sample CI nang walang kahilingan sa Microsoft Learn. Pinangangalagaan ng mga ito ang wastong pagpapakahulugan** sa may-petsang ebidensiya, hindi ang patuloy na pagiging available ng live na serbisyo. `require_modern`Mga limitasyon
Nananatiling
HINDI NAPATUNAYAN

## ang dalawang naka-host na halimbawa ng Foundry Toolbox: walang ginamit na project

- endpoint o tunay na kredensyal. Tingnan ang **aralin 3.16**: at ang
  advanced na aralin sa Foundry [Python client ito na kumokonekta sa iisang pampublikong remote server, hindi sa Inspector,](../../16-foundry-toolbox/README.md)
  VS Code, browser, tenant na may awtentikasyon o sertipikasyong cross-host. [Ang pag-aanunsiyo ng](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- ay hindi ebidensiyang naihatid ang isang notification.
  Hindi sinubukan nang remote ang Tasks, Apps, awtorisasyon at pagpapatakbo ng tool.
- Nananatili bilang kasaysayan ang `listChanged` obserbasyon noong Disyembre 3; nagdaragdag ng mauulit na ebidensiya ang mga capture na ito nang
  hindi binabago ang target ng kurso sa Hulyo.
- Ang [obserbasyon noong Disyembre 3](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  ay pinananatili bilang kasaysayan; nagdaragdag ang mga capture na ito ng ebidensiyang maaaring ulitin nang
  hindi binabago ang target ng kurso sa Hulyo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
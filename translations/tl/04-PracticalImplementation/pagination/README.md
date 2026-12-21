# Paginate at malalaking set ng resulta

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Katamtaman. **Tinatayang oras:** 45–90 minuto, hindi kasama ang pagse-set up
at mga download. Gamitin ang CPython `3.13.17` at ang opisyal na `mcp` SDK `2.3.0`.

Bago magsimula, kumpletuhin ang [praktikal na implementasyon](../README.md) o
komportable ka nang magpatakbo ng Python client at server gamit ang standard input/output
(`stdio`). Ang cursor ay bookmark na ibinibigay ng server para sa susunod na page; ang
opaque cursor ay halagang itinuturing ng client bilang hindi kailangang bigyang-kahulugan.

Matututuhan mong magbalik ng mga page na may limitasyon, magpasa ng opaque cursor, panatilihin ang pare-parehong pagkakasunod-sunod,
at tanggihan ang mga di-wastong cursor. Ginagamit ng executable na
[server](../../../../04-PracticalImplementation/pagination/server.py) at [client](../../../../04-PracticalImplementation/pagination/client.py) ang opisyal na SDK.

## Bakit magpa-paginate?

Maaaring maubos ang memory kapag ibinalik ang buong database o direktoryo, maantala ang unang
kapaki-pakinabang na tugon, at lumampas sa limitasyon ng konteksto o kahilingan ng client. Kumuha at
magproseso ng isang page na may limitasyon sa bawat pagkakataon.

Sinusuportahan ng MCP ang cursor pagination sa `tools/list`, `resources/list`,
`prompts/list`, at `resources/templates/list`. Naglalaman ang isang page ng mga entry at,
kapag may kasunod pang page, `nextCursor`. Ipinapadala ng client ang eksaktong halagang iyon bilang
`cursor` sa susunod na kahilingan. Ang wala o null na `nextCursor` ang nagtatapos sa pagdaan sa mga page.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Patakbuhin ang kumpletong halimbawa

Mula sa direktoryong ito, gamitin ang Python `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Sisimulan ng client ang sarili nitong subprocess at ipi-print ang pangalan ng lahat ng labindalawang item sa JSON.
Saklaw ng test suite ang katalogong ito, isang fixture na may walang-lamang cursor, ang caching lab
at ang praktikal na Python sample.
Hanapin ang `"items": ["Item 001", ... "Item 012"]` at
`"supported_versions"` na naglalaman ng `2026-07-28`. Naka-print sa iisang linya ang eksaktong JSON.
Para huminto nang mas maaga, pindutin ang Ctrl+C.

Kung hinaharangan ng PowerShell ang pag-activate, direktang gamitin ang interpreter sa halip:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
pagkatapos ay `.\.venv\Scripts\python.exe client.py` at
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` pagkatapos ng
pag-install. Kung pumalya ang isang import, tiyaking nagtagumpay ang utos sa pag-install
sa aktibong environment.

**Pag-troubleshoot sa Windows:** Maaaring mag-time out ang discovery kahit may
`PYTHONUNBUFFERED=1`. Kung mag-time out ang client o mga test habang naghihintay sa
`server/discover`, tingnan ang mga bersyon ng Python at `mcp` , itala ang error,
at huwag ipagpalagay na nadaanan ang buong katalogo.

Pampubliko at hindi nababago ang katalogo, at sadyang maliit ito: labindalawang resource
na inihahatid sa mga page na tig-aapat. Hindi nito ipinapakita ang performance ng database o
awtorisasyon. Mga lokal na prosesong stdio ang dalawang endpoint, hindi mga remote service.

## Unawain ang implementasyon

### Mga callback ng server

[server.py](../../../../04-PracticalImplementation/pagination/server.py) ay gumagamit ng low-level SDK na `on_list_resources` callback
dahil kailangan nitong tahasang kontrolin ang pagination. Ang callback ay function na tinatawag ng
SDK kapag may dumarating na kahilingan. Tinatanggap ng callback na ito ang mga parameter ng pagination
at nagbabalik ito ng `ListResourcesResult`. Idinaragdag ng SDK ang mga detalye ng
server at mga pahiwatig sa cache: nangangahulugan ang private na hindi para sa shared cache ang resulta,
at nangangahulugan ang zero lifetime na hindi ito dapat muling gamitin bilang bagong resulta.

Tanging mga bookmark na kaya nitong ilabas para sa bersyon ng katalogo ang kinikilala ng server
na `v1`. Hindi nito ginagawang offset ng listahan ang arbitraryong input nang walang pagsusuri.
Nagbabalik ng `-32602`
(`Invalid Params`)ang walang-laman, malformed, lampas-sa-saklaw, o lipas na cursor, sa halip na tahimik na magsimula muli sa unang page. Hindi kailanman naglalabas ng
ang server na ito `""`, kaya dito, ang walang-lamang cursor ay isang cursor na hindi nito
inilabas. Maaaring maglabas ang ibang server ng `""` bilang totoong cursor; tingnan ang
[Ihiwalay ang walang-lamang cursor sa hindi isinama](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` ang mga URI lang na nasa parehong katalogo; nagbabalik din ng
ang hindi kilalang item `-32602`.

Hindi bahagi ng client API ang representasyon bilang string ng mga bookmark na ito. Hindi dapat i-parse, dagdagan, o gumawa ng sarili nilang bookmark ang mga client.
Hindi dapat i-parse, dagdagan, o gumawa ng sarili nilang bookmark ang mga client.

### Pagdaan ng client sa mga page

[client.py](../../../../04-PracticalImplementation/pagination/client.py) pinipili ang kasalukuyang protocol at ipinadadala ang
`server/discover` para itanong kung ano ang sinusuportahan ng server. May hawak ding
paunang-resulta ng discovery ang SDK kapag pumili ng bersyon. Hindi sapat ang lokal na resultang iyon
para mapatunayang nakatanggap ng kahilingan ang server, kaya sinusuri at
ginagamit ng client ang aktuwal na tugon.

Pagkatapos, ganito ang pagdaan sa mga page:

1. Hingin ang unang page nang walang cursor.
2. Iproseso ang mga entry na ibinalik at basahin ang mga resource ng mga ito.
3. Ipasa ang `next_cursor` nang hindi binabago.
4. Huminto lamang kapag wala nang susunod na cursor. Ang pagsusuri ay `cursor is None`, kaya
   nagpapatuloy ang pagdaan sa mga page kapag walang laman na string ang cursor.
5. Tanggihan ang naulit na cursor sa halip na umikot nang walang katapusan.

Ipinapatupad ng helper na `iter_pages(client)` nasa [client.py](../../../../04-PracticalImplementation/pagination/client.py) ang mga hakbang 1,
3, 4, at 5 at nagbibigay ito ng tig-iisang page sa bawat pagkakataon.

Nag-iipon ang munting demonstrasyong ito ng pangalan ng labindalawang item para madaling basahin ang output.
Para sa malalaking dataset, iproseso o ibigay ang bawat page sa loob ng loop sa halip na
itago ang lahat ng entry. Magtakda rin ng limitasyon sa kabuuang bilang ng page, lumipas na oras, at mga pagbabasa ng downstream
resource ayon sa limitasyong inilaan ng iyong application.

## Ihiwalay ang walang-lamang cursor sa hindi isinama

Ang kahilingang walang `cursor` ay humihingi ng unang page. Ang kahilingang may
`cursor: ""` ay humihingi ng page na tinukoy ng server gamit ang walang-lamang string.
Magkaibang kahilingan ang mga ito, kaya magkaiba rin ang dapat na pagtrato sa mga ito.

Sinasabi ng [espesipikasyon ng pagination](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
:

- Dapat **GAWIN** ng mga client na ituring na opaque token ang mga cursor.
- Balidong cursor ang walang-lamang string, kaya **HINDI DAPAT** itong ituring na
  katapusan ng mga resulta.
- Dapat **GAWIN** ng mga client na ituring ang nawawalang `nextCursor` bilang katapusan ng mga resulta.
- Mga di-wastong cursor **DAPAT** magresulta sa error na may code `-32602`.
- Dapat **HINDI GAWIN** ng mga client na magpalagay ng nakapirming laki ng page.

Idinaragdag ng [espesipikasyon ng caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
na dapat **GAWIN** ng mga server na ilapat ang parehong `cacheScope` sa lahat ng pahina ng tugon
para sa isang partikular na kahilingan sa listahan.

Pagsasanay: sa Python, ihambing ang cursor sa `None`. `if not cursor` at
`if cursor:` ituring ang `""` bilang “wala nang susunod na page”; dahil dito, maagang humihinto ang pagdaan sa mga page
at tahimik na nawawala ang natitirang listahan. Sa TypeScript, ihambing sa
`undefined` sa halip na suriin kung truthy ito.

Gumagamit ang [mga test ng pagination](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ng maliit na
fixture server na ang unang `nextCursor` ay `""`. Hiwalay nilang sinusuri ang bawat sitwasyon
:

| Pagsubok | Kahilingan | Pinatutunayan nito |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Walang cursor | Ibinabalik ng server ang unang page, at ang `nextCursor` nito ay `""`, na nangangahulugang may kasunod pang resulta. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Ibinabalik ng server ang ikalawang page, hindi ang una. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Walang cursor na ipinapadala sa unang pagkakataon, pagkatapos ay `""`, kasunod ay `page-3`, ibinabalik ang lahat ng limang item, at pare-pareho ang `ttlMs` at `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Naka-cache na unang page, pagkatapos ay `cursor: ""` | ang walang-cursor na page lamang ang na-cache ng SDK client. Umabot pa rin sa server ang `""` kahilingan. |

Para ikaw mismo ang sumubok sa mga test, palitan ang `if cursor is None` sa `iter_pages` ng
`if not cursor` at patakbuhin ang mga ito. Babagsak ang test ng pagdaan sa mga page dahil unang
page lang ang kinukuha. Ibalik sa dati ang pagbabago pagkatapos.

## Pumili ng estratehiya sa cursor

| Data | Angkop na paraan | Mahalagang limitasyon |
| --- | --- | --- |
| Hindi nababagong katalogo | Mga bookmark na may eksaktong bersyon | Tanggihan ang mga lumang bersyon |
| Nagbabagong talahanayan | Matatag na key kasama ang pangalawang pamantayan sa pagkakasunod-sunod | Tukuyin ang asal sa pagpasok/at pagbura |
| Ulat ng snapshot, nakapirmi sa isang takdang oras | ID ng snapshot at huling key | Itakda ang pag-expire ng mga pinanatiling snapshot |
| Pribadong query | Protektahan ang state at itali ito sa tumatawag | Muling pahintulutan sa bawat page |

Kapag magkapareho ang halaga ng pag-uuri ng mga row, karagdagang natatanging halaga ang pangalawang pamantayan sa pagkakasunod-sunod,
gaya ng ID ng item, na nagbibigay sa mga ito ng pare-parehong pagkakasunod-sunod.

Hindi ibig sabihin ng opaque ay naka-encrypt o imposibleng hulaan. Hindi pagpapatunay ng pagkakakilanlan ang cursor
ni pahintulot na magbasa ng item. Kinakatawan ng Base64 ang data bilang text at madali itong
i-decode; hindi ito encryption. Hindi nagbibigay ng integridad o
pagiging kumpidensiyal ang Base64 lamang. Para sa sensitibong data, itali ang anumang state ng cursor sa beripikadong
tumatawag, query, pagkakasunod-sunod ng pag-uuri, bersyon ng dataset, at oras ng pag-expire. Tanggihan ang state na binago o
nag-expire at iwasang maglagay ng mga lihim sa mga cursor.

Para sa mga database, ilapat ang pag-uuri, pag-filter, at limitasyon ng page sa pinagmumulan ng data.
Hindi nalulutas ang kakulangan sa memory sa pag-load ng lahat ng row at saka pagkuha ng bahagi nito.
Huwag ipagpalagay na mananatiling pareho ang pagkakasunod-sunod ng pag-iterate sa direktoryo sa magkakaibang kahilingan sa page.

## Patunayan ang asal

Gumagamit ang [mga test ng protocol](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) ng mga aktuwal na SDK
client at subprocess. Tinitiyak ng mga ito ang sumusunod:

- May limitasyon, maayos ang pagkakasunod-sunod, kumpleto, at hindi nagsasapawan ang tatlong page.
- Walang cursor ng pagpapatuloy ang huling page.
- Deterministiko ang paulit-ulit na kahilingan sa unang page.
- Nabibigo ang mga di-wasto at lipas na cursor sa halip na magbalik ng page na mukhang matagumpay.
- Mababasa ang mga nakalistang resource; nabibigo ang mga hindi kilalang resource.
- Naroon ang mga kasalukuyang uri ng resulta at field ng cache.

Sinusuri ng [mga test ng pagination](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) ang
mga hindi isinama at walang-lamang string na cursor nang magkahiwalay, gaya ng inilarawan sa
[Ihiwalay ang walang-lamang cursor sa hindi isinama](#tell-an-empty-cursor-from-an-omitted-one).
Mula sa direktoryong ito, patakbuhin ang dalawang file:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Kapag na-set up na ang [Inspector CLI](../README.md#inspector-cli-setup), patakbuhin ang:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Awtomatikong masusundan ng utos na list ng Inspector ang mga cursor at maipapakita ang lahat ng
labindalawang entry. Gamitin ang mga SDK test para suriin ang magkakahiwalay na page na tig-aapat na entry.

## Magpatuloy sa pag-aaral

**Suriin:** Bakit dapat ipasa ng client ang `nextCursor` nang hindi binabago? Server ang
nagbibigay-kahulugan sa bookmark; kapag ginawa o binago mo ito, maaaring mapili ang
maling page o magresulta sa error na di-wasto ang cursor.

Nadaan mo na ang tatlong page na may limitasyon at natutuhan mong hindi pahintulot sa
pag-access ang cursor. Balikan ang [praktikal na implementasyon](../README.md), o
magpatuloy sa [mga pinakamahuhusay na gawain](../../08-BestPractices/README.md) at
[mga case study](../../09-CaseStudy/README.md). Para sa mas malalim na konteksto sa pamamahala ng konteksto,
tingnan ang opsyonal na araling [context engineering](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
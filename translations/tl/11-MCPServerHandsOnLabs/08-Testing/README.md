# Pagsubok at pag-debug

Nakaayon ang araling ito sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at ang opsyonal na Inspector **2.18.0**.
Ang [direktoryo ng test](../../../../11-MCPServerHandsOnLabs/solution/tests) ay executable na source, hindi pseudocode.
Maglaan ng 45–90 minuto, bukod pa sa oras ng pagse-set up. Kumpletuhin ang
[pagbuo ng tool](../06-Tools/README.md) at ang
[offline na setup](../solution/README.md#run-without-external-services).
Nangangailangan ng mga opsyonal na serbisyong ginagamit sa lab 04 ang mga pagsusuri sa live na database at provider
at 07; makukumpleto mo pa rin ang offline na bahagi nang wala ang mga ito.

## Mga layunin sa pagkatuto

- Magpatupad ng mga suite ng unit test at integration test.
- Pumili ng naaangkop na mga hangganan ng pagsubok para sa tool/database
- Mag-debug ng mga pagkabigo sa protocol, application, database, at provider.
- Patunayan ang performance sa ilalim ng makatotohanang load.
- Subaybayan ang mga resulta gamit ang telemetry na may mga kapaki-pakinabang na detalye.
- I-automate ang mga deterministikong pagsusuri sa CI.

## Patakbuhin ang offline na suite

Mula sa `solution`, pagkatapos i-install ang `requirements-test.txt`:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

| File ng test | Katibayan | Hindi nito pinatutunayan |
| --- | --- | --- |
| `test_protocol.py` | Tunay na opisyal na client/routing ng server, lahat ng tool, deterministikong pagkakasunod-sunod ng listahan, MRTR, validation, mga tinanggihang store, mga error sa dependency | Pagpapatupad ng patakaran sa database |
| `test_stdio.py` | Tunay na transportasyon ng subprocess gamit ang JSON-RPC, discovery, `resultType`, error sa bersyon, error na nawawalang resource, MRTR, pag-log sa stderr nang walang mga notification ng log sa protocol | Pagpapahintulot sa HTTP o interoperability ng host |
| `test_database.py` | Mga setting na para lamang sa transaksyon, pag-bind ng parameter, rollback/kontrata ng release | Pagpapatupad ng RLS ng PostgreSQL |
| `test_embeddings.py` | Tunay na HTTP client na may ini-inject na transportasyon, pag-deploy/body/kontrata ng audience, mga error ng provider | Isang live na kahilingan sa Foundry |
| `test_documents.py` | Mga kasalukuyang target na statement, Python/syntax ng SQL, mga hugis ng JSON, mga sipi mula sa source, mga lokal na link | Cloud/gawi ng runtime ng configuration |
| `test_live_database.py` | Tunay na RLS para sa restricted role at muling paggamit ng pool kapag na-configure | HA sa cloud o laki ng production |

Ipinapatupad ng mga pekeng test ang mga interface ng panlabas na repository/at provider. Hindi
naglalaman ang app ng mock mode o flag para laktawan ang pagsusuri. Nagpapatakbo ang wire harness ng isang test-only
composition root na may parehong pagpaparehistro ng tool at tunay na SDK.

## Suriin ang gawi sa maraming round-trip

Sinusuri ng manu-manong MRTR test ang intermediate `InputRequiredResult`, kinukumpirma ang
hugis ng schema ng method/at inuulit ang pagsubok gamit ang `ElicitResult`. Sinusubukan din nito ang tugon ng
hindi awtorisadong store at mga resulta ng pagtanggi/at pagkansela. Sinusubaybayan ng JSON-RPC test
ang parehong daloy sa tunay na stdio pipe.

Gumagamit ang test client ng kasalukuyang mode at tahasang ipinadadala ang `server/discover`,
bine-validate at ginagamit ang tugon, at sinusuri ang napiling bersyon ng protocol.
Pinapatakbo ng regression test ang entry point ng sample client sa pamamagitan ng tunay na routing ng SDK
at hinihingi ang isang discovery request kahit may synthetic discovery cache ang fixed mode.
Hindi ito nagsisimula ng legacy session o naghihinuha ng suporta sa protocol mula lamang sa
bersyon ng package.
`input_required` ay isang intermediate na resulta, hindi isang matagumpay at kumpletong ulat.

## Hiwalay na beripikahin ang tunay na PostgreSQL

Maghanda at mag-seed ng dedikadong database gaya ng inilalarawan sa
[lab 04](../04-Database/README.md). Itakda ang `TEST_DATABASE_URL` sa restricted na
runtime login, saka patakbuhin ang:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_live_database.py
```

Hindi kailanman gumagawa o nagtatanggal ng database ang test. Hindi nito tinatanggap ang superuser o
`BYPASSRLS` mga kredensyal bilang wastong katibayan. Gumagamit ito ng pool na may isang koneksyon upang
subukan ang muling paggamit ng context, beripikahin ang mga kilalang kabuuan para sa Seattle/at Redmond, suriin ang pagtanggi kapag walang context,
pilitin ang rollback, at subukan ang ipinagbabawal na pagsulat.

Kung wala ang DSN na iyon, nilalaktawan ng pytest ang live na pagsusuri. Hindi
pinatutunayan ng natitirang bahagi ng suite na ipinapatupad ng PostgreSQL ang RLS. Gumamit ng disposable na database na may seed, hindi ng
mga kredensyal sa production.

## Mag-debug ayon sa hangganan

Magsimula sa `test_protocol.py` para sa gawi ng negosyo, saka `test_stdio.py` para sa
serialization/at framing. Kung may mga live na pagkabigo, suriin ang koneksiyon sa database gamit ang
restricted na login bago maglunsad ng MCP host. Hiwalay na beripikahin ang configuration ng provider
gamit ang mga aprubadong tool at nilinis na log.

Gumamit ng mga breakpoint sa `operation`, sa transaksyon ng repository, at sa adapter ng provider
. I-log ang pangalan ng tool, resulta, at tagal, hindi ang mga value ng input o access token.
Panatilihing nakikita ng operator ang stderr; huwag magdagdag ng mga diagnostic `print` na tawag sa stdout ng
stdio server.

Nagla-log ang server sa pamamagitan ng Python `logging` module papunta sa stderr. Hindi na ginagamit ang MCP protocol
logging sa 2026-07-28, kaya hindi tinatawag ng sample ang helper ng SDK para sa
mga notification ng log. Sinusuri ng wire test na ang isang request na nagbibigay ng
susi ng metadata `io.modelcontextprotocol/logLevel` ay wala pa ring natatanggap na
`notifications/message`, na lumilitaw sa stderr ang linya ng log para sa operator, at
nananatiling purong JSON-RPC ang stdout. Hindi nito tinatawag ang inalis na persistent
na paraan ng log-level. Patakbuhin ang suite nang ituring na mga error ang mga babala upang patunayang walang ginagamit ang app na
deprecated na helper ng SDK:

```powershell
.\.venv\Scripts\python.exe -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning
```

## Magdisenyo ng makabuluhang mga load test

Ang latency ay tagal ng isang request. Ang p95 latency ay ang halagang katumbas o mas mababa rito
ang 95% ng mga naobserbahang latency ng request. Awtomatikong nagpapatakbo ng mga pagsusuri ang isang trabaho ng continuous integration (CI)
kapag may mga pagbabago.

Gumamit ng synthetic na data at magkakahiwalay na identity para sa load. Dagdagan nang paisa-isang hakbang ang concurrency,
habang pinananatiling nakapirmi ang corpus ng query para sa/kaugnayan. Sukatin ang p50/p95/p99 na latency, rate ng timeout
rate, paghihintay sa pool, CPU ng database/I/O, paglilimita ng provider, at
pagiging tama sa iba't ibang store. Isama ang pagkansela, 429 ng provider/at 5xx, mga cold cache, at isang mabagal na
query habang aktibo ang isa pang store.

Ilarawan ang laki ng dataset, mga limitasyon ng pool, configuration ng index, hardware/antas ng serbisyo,
halo ng mga request, at naobserbahang tagal. Ang mabilis na mock na pag-ikot ng tool ay isang routing
microbenchmark, hindi resulta ng throughput sa production o paghihiwalay ng mga tenant.

## Kontrata ng CI

Dapat gumamit ang CI ng CPython 3.13.17, mag-install ng `solution/requirements-test.txt`, at magpatakbo ng
`python -m pytest -q` mula sa `solution`. Ituring na pagkabigo ng trabaho ang exit code na hindi sero.
Hindi kailangan ng live na kredensyal para sa mga default na pagsusuri. Limitahan ang mga kredensyal para sa integration
sa isang protektadong trabahong kusang pinapagana; huwag ilantad ang mga ito sa hindi pinagkakatiwalaang code.

Magkakahiwalay na pagsusuri ang pagbuo ng container, pag-deploy sa cloud, at paggamit ng UI
at hindi mga bagay na dapat ipagpalagay dahil lang pumasa ang unit test.

## Subukan

ang paglalagay ng maling store sa isang test-only request at ng maling ayos na tugon ng provider
sa mock transport. Tiyaking nabibigo ang bawat isa sa inaasahang hangganan.
Pagkatapos, alisin ang mga pagbabago at patakbuhin muli ang mga test. Itala kung anong katibayan ang kakailanganin
upang masuri ang bawat panlabas na dependency sa isang tunay na kapaligiran.

Suriin ang iyong pagkaunawa: ang pagpasa sa `test_database.py` ay nagpapakita ng minock na
kontrata ng transaksyon, hindi ng aktuwal na pagpapatupad ng RLS. Ang naka-configure na pagsubok sa live na database
ay kailangan upang suriin mismo ang patakaran.

## Mga natutuhan mo

Mga katangian lamang ang naitatatag ng mga pagsubok sa mga hangganang aktuwal nilang sinusubukan.
[Nakaraan: paghahanap semantiko](../07-Semantic-Search/README.md) |
[Susunod: integrasyon sa VS Code](../09-VS-Code/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
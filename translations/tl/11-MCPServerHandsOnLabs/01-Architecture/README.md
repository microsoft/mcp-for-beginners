# Mga pangunahing konsepto sa arkitektura

Itinakda ang araling ito para sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Isa itong aralin sa arkitektura para sa [pinagsasaluhang app](../solution/README.md),
hindi pangalawang standalone na server.
Maglaan ng 45–90 minuto, hindi kasama ang setup at mga download. Basahin muna ang
[panimula](../00-Introduction/README.md) bago ang iba; ang offline na ehersisyo
nangangailangan din ng [pag-setup ng solusyon](../solution/README.md#run-without-external-services).

## Mga layunin sa pagkatuto

- Suriin ang mga layer ng protocol, negosyo, data, at imprastraktura.
- Ipaliwanag ang responsibilidad ng bawat component.
- Magdisenyo ng relational schema na multi-tenant.
- Ipatupad ang pooling at pamamahala sa tagal ng buhay ng mga resource.
- Ilapat ang mga pattern sa pangangasiwa ng error at pag-log.
- Suriin ang mga kompromiso sa arkitektura.

## Sundan ang dependency graph

| File | Responsibilidad | Basahin ito para sa |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, mga tool, pagsusuri sa principal, MRTR | Mga hangganan ng request |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Mga setting, protocol ng repository at embedder, mga totoong adapter | Tagal ng buhay ng mga resource at SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Mga retail table, key, RLS, at index | Integridad ng data |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Opisyal na client, tahasang pagtuklas at mga tawag | Daloy ng protocol sa panig ng host |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Pag-ingest ng embedding na para lamang sa operator | Paghihiwalay ng awtoridad sa pagbasa at pagsulat |

`create_server(repository, embedder, principal)` pinagsasama ang opisyal na SDK at
mga ipinapasok na external dependency. Sa production, binubuo ang mga totoong adapter sa
`dependencies`; sa mga test, bumubuo ng mga pekeng adapter sa test package. Walang
environment variable sa production na nagdi-disable ng seguridad o nagpapalit sa database ng pekeng data.

Binubuksan ng production lifespan ang pool at HTTP client nang isang beses at isinasara ang mga ito sa
shutdown. Kumuha ng sarili nitong koneksiyon at transaksyon ang bawat operasyon sa database.
Huwag magpanatili ng naka-check-out na koneksiyon, napiling store, o bearer token sa isang
process-global na object na "current user".

## Ihiwalay ang tagal ng buhay ng transport sa awtoridad

Self-contained ang mga request ng MCP 2026-07-28. Hindi nagpapatunay sa bagong operasyon ang muling paggamit ng HTTP connection o stdio pipe.
Nakatakda ang principal ng lokal na proseso batay sa pinagkakatiwalaang operator nito, habang ang bawat pagtawag sa tool ay nagbibigay ng store at
mga parameter ng query.
mga parameter ng query.

Para sa remote na operasyon na maraming user, kumuha ng principal mula sa token na bina-validate sa
**bawat HTTP request**, pagkatapos ay gamitin ang principal na iyon na saklaw ng request sa parehong
hangganan ng serbisyo. Huwag itong gawing `ALLOWED_STORES` kontrolado ng client o gumamit ng forwarded header
bilang pagkakakilanlan nang walang protektado at authenticated na kontrata ng gateway.

Hindi kailangan ng application handle na tumatawid sa mga tawag para sa mga limitadong query na ito. Kung
magdagdag ka ng pagination o report job, gawing tahasan, opaque, panandalian,
maaaring bawiin, at nakatali sa tumatawag na na-authenticate, tenant, operasyon, at
mga normalized na argumento ang handle. Muling pahintulutan sa bawat lookup. Hindi bearer
credential o pahintulot ang handle para magpalit ng store.

## Idisenyo ang layer ng database

Kasama sa bawat talahanayang pag-aari ng tenant ang `store_id`. Pinipigilan ng mga composite foreign key ang
isang line item sa isang store na tumuro sa produkto o bentang kabilang sa ibang store.
May tahasang predicate para sa store ang mga query **at** gumagamit ng RLS bilang dagdag na patong ng depensa.

`PostgresRepository.connection` nagbubukas `transaction(readonly=True)` at tinatawag ang
`set_config('app.store_id', $1, true)`. Ang huling `true` ay ginagawang lokal sa transaksyon ang konteksto
Dapat palayain ng commit, rollback, at pagkansela ang
koneksyon nang hindi iniiwang nakakabit ang store ng susunod na tumatawag.

Ang runtime role ay hindi may-ari ng talahanayan, superuser, o `BYPASSRLS` role. Mayroon itong
mga pribilehiyo lang na SELECT. Nililimitahan ng pool sa lima ang sabay-sabay na koneksyon at
nagpapatupad ng sampung segundong/timeout sa statement. Mga halimbawang limitasyong ito ang
hindi pangkalahatang payo sa pagtatakda ng laki.

## Pumili ng mga kapaki-pakinabang na error at telemetry

Ang mga inaasahang pagkabigo sa input, pahintulot, at dependency ay nagiging mga error ng tool,
hindi mga walang-lamang ulat na matagumpay. Mga detalye ng database/provider ay nananatili lamang sa
Mga pangalan ng tool at lumipas na oras ay
mga ligtas na label sa operasyon; ang mga raw prompt, value ng SQL, token, at row ng customer
ay hindi.

Isinusulat ng report tool sa stderr ang bilang ng mga row na nilinis gamit ang Python
`logging` module. Hindi ito nagpapadala ng mga notification ng log ng MCP: hindi na ginagamit ang pag-log ng protocol
(`logging/setLevel`, `notifications/message`) mula 2026-07-28, kaya
hindi umaasa ang halimbawang ito sa hindi na ginagamit na log helper ng SDK. Ang isang kahilingang
nagbibigay ng `io.modelcontextprotocol/logLevel` metadata key ay hindi pa rin nakatatanggap ng
notification ng log ng protocol. Nananatili sa stderr ang mga log ng operator upang manatiling MCP ang stdout
JSON-RPC.

## Pagsasanay

Patakbuhin [ang offline na test suite](../solution/README.md#run-without-external-services).
Sundan sa source code at
mga test ang isang matagumpay na ulat at isang pagkabigo sa database. Pagkatapos, iguhit ang sarili mong hangganan ng layer para sa isang remote na
principal na napatotohanan gamit ang token, nang hindi binabago ang interface ng repository.

Ihambing ang disenyo ng RLS na may iisang shared schema sa magkakahiwalay na database para sa bawat tenant. Talakayin ang
bilang ng koneksyon, mga migration, pagpapanumbalik mula sa backup, mga pagkakamali ng operator, at lawak ng
epekto. Ipaliwanag kung bakit maaaring magpalala sa performance ang pagpwersa sa mga index scan o pagpapalaki sa pool nang walang pagsukat
ay maaaring magpalala sa performance.

Suriin ang sagot mo: nagtatapos kasabay ng transaksyon ang setting ng store na lokal sa transaksyon,
samantalang maaaring muling gamitin ng pool ang koneksyon. Nagbibigay ang hiwalay na database para sa bawat tenant ng
ibang hangganan ng isolation, ngunit nagdaragdag ito ng gawaing provisioning at migration.

## Mga natutuhan mo

Ibahagi ang imprastraktura, hindi ang ipinahiwatig na awtoridad ng user.
[Nakaraan: panimula](../00-Introduction/README.md) |
[Susunod: seguridad at multi-tenancy](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
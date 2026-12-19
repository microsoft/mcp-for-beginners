# Pinakamahuhusay na gawi at pag-optimize

Nakatuon ang araling ito sa [Espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gumamit ng CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Kumpletuhin ang [ibinahaging solusyon](../solution/README.md) bago ang capstone.
Maglaan ng 45–90 minuto, hindi kasama ang setup at provisioning. Suriin muna ang naunang
mga lab. Nangangailangan ang mga live na gawain sa retrieval, database, packaging, at cloud ng
kani-kanilang opsyonal na dependency.

## Mga layunin sa pagkatuto

- Magpatupad ng mga pag-optimize ng performance batay sa mga sukat.
- Patibayin ang mga hangganan ng application, pagkakakilanlan, network, at database.
- Magdisenyo ng mga pattern ng deployment na nasusukat.
- Magtatag ng mga pamamaraan para sa pagsubaybay, pagpapanatili, at pagbawi.
- Kontrolin ang mga gastos nang hindi ikinukubli ang mga pagkabigo.
- Mag-ambag ng mga pagpapahusay na maaaring muling likhain sa komunidad ng MCP.

## Mag-optimize batay sa ebidensya

Panatilihing buo ang mga hangganan ng named-query at tenant habang nagtu-tune. Magsimula sa
mga query plan, paghihintay sa pool, at latency ng provider sa isang kilalang dataset. Panatilihin ang eksaktong
mga resulta at paghihiwalay ng tenant kapag naghahambing ng pagbabago sa index, cache, o ranking.

Huwag i-disable ang sequential scans sa buong sistema, magtakda ng privileged server settings sa
mga ordinaryong pool checkout, o palawakin ang mga limitasyon ng pool batay lamang sa bilang ng CPU. Isaalang-alang
ang bawat replica, proseso ng ingestion, gawaing pang-maintenance, at quota sa downstream.
Dapat mag-rollback at mag-release ng mga koneksyon ang mga timeout at pagkansela.

Nagdaragdag ang pag-cache ng bagong hangganan ng datos. I-key ang mga resulta ayon sa tenant at impormasyong mahalaga sa awtorisasyon
pagkakakilanlan/bersyon ng patakaran, mga argumento ng query, at modelo/bersyon ng corpus kung naaangkop.
Limitahan ang laki at tagal ng cache. Kailangang mag-invalidate kapag binabawi ang pahintulot o ina-update ang datos.
Sadyang iniiwasan ng app na panturo ang isang process-global na result/embedding cache,
kaya walang nakatagong cache na maaaring maglantad ng mga resulta ng isang store sa iba.

## Panatilihing buo ang modelo ng seguridad

Suriin ang [laboratoryo ng seguridad](../02-Security/README.md) bago ilantad ang anumang network
endpoint. Kasama sa checklist para sa produksyon ang kasalukuyang metadata ng OAuth/PKCE/resource
mga indicator, eksaktong pagpapatunay ng tugon ng issuer, mga pagsusuri sa audience, walang token
passthrough, Host/Origin/proteksyon sa DNS, pinakamababang pribilehiyo, naka-parameter na SQL,
mga key na ligtas para sa tenant, at mga tunay na negatibong pagsubok sa RLS.

Walang modelo/argumento ng tool ang nagbibigay ng access sa store. Ang continuation handle ay dapat
hayagan, nakatali sa caller, may saklaw, may takdang pag-expire, at maaaring bawiin, at dapat muling suriin ang awtorisasyon
sa bawat paggamit. Huwag kailanman gawing kredensyal ng pagkakakilanlan ang requestState, discovery, isang setting ng database,
o isang persistent na koneksyon.

Panatilihing magkakahiwalay ang mga pagkakakilanlan para sa runtime, ingestion, migration, backup, at deployment.
I-rotate ang mga kredensyal gamit ang inaprubahang workflow ng operator at tiyaking hindi na gumagana ang mga lumang
kredensyal/handle. Huwag i-rotate ang mga totoong kredensyal o pahinain ang mga setting ng seguridad
bilang bahagi ng default na test command ng tutorial.

## Magplano ng maaasahang operasyon

I-promote ang mga artifact na hindi nababago kasama ang rebisyon ng source ng mga ito, paglutas ng dependency,
ebidensiya ng mga isinagawang pagsubok, at mga kilalang kakulangan. Muling suriin ang gawi ng protocol pagkatapos ng SDK
upgrade: pagtuklas, mga kinakailangang uri ng resulta, mga error sa bersyon, MRTR, at metadata ng kahilingan
ay naoobserbahang gawi, hindi isang checkbox para sa bersyon ng package.

Panatilihin ang nasubok na backup/runbook sa pagpapanumbalik, plano sa failover, artifact para sa rollback,
responsableng naka-duty, patakaran sa pagpapanatili, at patakaran sa retry na may hangganan. Maglaan ng badyet para sa mga log,
imbakan ng database/mga index, embeddings, networking, at idle capacity. Ang error ng provider
ay hindi pahintulot para magbalik ng inimbentong embeddings o mag-angking walang laman ang
matagumpay na resulta.

Ang deployment sa cloud, interoperability ng host, at mga layunin sa antas ng serbisyo ay nangangailangan ng
mga pagsusuri sa kaukulang kapaligiran.

## Panghuling Pagtatasa

| Gawain | Katibayan ng pagtanggap |
| --- | --- |
| Ilunsad ang opisyal na kliyente | Kasalukuyang pagtuklas kasama ang nakaayos na ulat at inaasahang kabuuan ng seed data |
| Ipakita ang MRTR | Palitan ng mga tanong nang walang gawaing DB; mga resulta ng pagtanggap at pagkansela |
| Tanggihan ang hindi awtorisadong store | Walang repository/tawag sa provider at tahasang error |
| Tiyakin ang SQL binding/konteksto | Mga offline na contract test kasama ang RLS test sa totoong pool na may iisang koneksyon |
| Ihambing ang retrieval | Awtorisadong semantiko/hybrid na mga resulta at sinukat na hanay ng relevance gamit ang totoong embeddings |
| I-tune ang isang query | Bago/mga plano pagkatapos, pareho ang kawastuhan, makatotohanang datos ng latency |
| I-package ang app | Nasuring nilalaman ng image, runtime na hindi root, walang naka-embed na kredensyal |
| Idisenyo ang remote deployment | Nasubok na token/Origin/hangganan ng tenant bago ilantad sa ingress |
| Magsanay sa mga operasyon | Resulta ng restore, pamantayan sa rollback, may-ari ng alerto at telemetry na inalisan ng sensitibong impormasyon |

Kumpletuhin ang bawat naaangkop na pagsusuri bago ituring na kumpleto ang proyektong capstone.
Ang pagpasa lamang sa offline suite ay hindi nagpapatunay ng live na database/gawi sa cloud
o kahandaan para sa produksyon.

## Mag-ambag nang responsable

Buksan ang mga pagbabago gamit ang minimal na reproduction at kasalukuyang SDK/rebisyon ng espesipikasyon, at tahasang
mga command para sa pagsubok at pinagmulan ng bawat halimbawa. Gamitin ang
[gabay sa kontribusyon](../../CONTRIBUTING.md) at
[patakaran sa seguridad](../../SECURITY.md) para sa naaangkop na channel ng pag-uulat.

Para sa karagdagang gawain, magdagdag ng isang ulat-pangnegosyo na may limitadong saklaw o suriin ang ibang
estratehiya sa pagkuha ng datos. Huwag palawakin ang server upang tumanggap ng di-limitadong SQL para lamang gawing
mas madaling iangkop ang demo.

## Ang Natutuhan Mo

Pinagsasama ng buong landas ang kasalukuyang mekanika ng MCP, tahasang awtoridad, isang magkakaugnay na
modelo ng database, mga tunay na adapter sa pagkuha ng datos, at mga operasyong nakabatay sa ebidensya.
[Nakaraan: pagsubaybay](../11-Monitoring/README.md) |
[Susunod: module 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
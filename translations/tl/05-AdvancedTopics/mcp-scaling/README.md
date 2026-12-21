# I-scale ang isang stateless na MCP application

Nilalayon ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gumagamit ang mga mapapatakbong halimbawa ng Python **3.13.17**, `mcp` **2.3.0**, at ng
[mga naka-pin na dependency ng module](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at paglalaan ng cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran sa pagsubok](../README.md#run-and-validate).
Pinapataas ng pag-scale ang kapasidad sa pamamagitan ng pagdaragdag ng mga resource o kopya ng serbisyo (mga replica).
Halimbawa, ang p95 latency ay ang oras ng pagtugon kung kailan o bago nito natapos ang 95% ng mga
sinukat na request.
Oras ng bisa (TTL) ang tagal kung kailan maaaring gamitin muli ang naka-cache na resulta.
Maaaring ulitin ang isang idempotent na operasyon nang hindi nagdudulot ng karagdagang epekto.
Mga event na ipinadala ng server (SSE) nagdadala ng mga event ng server sa HTTP. Ang JSON-RPC ang
format ng mensaheng ginagamit para sa mga request at tugon.

## Mga layunin sa pagkatuto

- I-scale ang mga replica nang hindi umaasa sa estado ng koneksyon ng MCP.
- Limitahan ang CPU, I/O, concurrency, at gastos sa provider.
- Gumamit ng mga pahiwatig sa cache nang hindi lumalampas sa mga hangganan ng awtorisasyon.
- Magdisenyo ng pangangasiwa sa mga pagkabigo at sukatin ang throughput at tail latency.

## Magsimula sa aktuwal na protocol

Gamitin ang [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py)na file. Naglalantad ito ng arithmetic
tool, gumagamit ng Streamable HTTP, at
nagbibigkis lamang sa loopback at nagsasagawa ng mga pagsusuri sa Host at Origin.

Mula sa `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Nakikinig ang server sa `http://127.0.0.1:8000` at patuloy na tumatakbo hanggang
pindutin mo ang Ctrl+C. Hindi sapat na patunay ng pag-scale ang basta tumatakbo lang ang proseso. Kung ginagamit na ang
port, ihinto ang ibang lokal na serbisyo o pumili ng bakanteng port sa
kopya ng halimbawa bago subukang muli.

Isa itong lokal na fixture para sa **pampublikong datos**, hindi isang deployment na may pagpapatotoo.
Para sa mga protektadong workload, magsimula sa
[halimbawa ng OAuth](../mcp-oauth2-demo/README.md) at
[mga kinakailangan sa seguridad](../mcp-security/README.md) bago maglantad ng serbisyo.

## Pahalang at patayong pag-scale

Dala ng bawat kasalukuyang request ang bersyon ng protocol at mga kakayahan ng client;
walang initialization handshake o `Mcp-Session-Id`. Maaaring maghatid ng magkakahiwalay na request ang mga stateless na
replica. Hindi nangangahulugan ang discovery ng paglikha ng sticky session,
at hindi nag-iiba ang mga listahan ng catalog batay sa koneksyon.

Panatilihin ang estado ng application sa isang awtorisadong shared service, na tinutukoy gamit ang
mga handle na tahasang nilikha ng server. Sadyang iniimbak ng
[context fixture](../../../../05-AdvancedTopics/samples/advanced_server.py) ang maiikling-buhay nitong
handle sa iisang proseso: ipinapakita nito ang pagmamay-ari at pag-expire,
**hindi** isang distributed store. Kung ililipat ito sa likod ng load balancer nang
hindi pinapalitan ang imbakan, hindi magiging available ang mga handle sa ibang replica.

Para sa vertical scaling, muling gamitin ang mga koneksyon ng provider, gawing cancellation-aware ang I/O,
iwasang harangan ang event loop, at limitahan ang trabahong ginagawa sa bawat tawag. Muling ginagamit ng search server
ang iisang HTTP client; `stream_observations` tumatanggap lamang ito ng 1–10 record.
Gumamit ng limitadong worker pool para sa trabahong mabigat sa CPU sa halip na lumikha ng walang limitasyong
mga task.

## Pag-cache

Kasama sa discovery, mga listahan, at pagbabasa ng resource ang `ttlMs` at `cacheScope`.
Sundin ang zero TTL at ang pagkakaiba ng pampubliko at pribadong datos sa cache.
Dapat isama ng mga cache key para sa protektadong content ang konteksto ng awtorisasyon at
ang mga nauugnay na parameter; hindi sapat ang iisang shared URI.

Ibalik ang mga tool sa pare-parehong pagkakasunod-sunod at sadyang pawalang-bisa ang naka-cache na datos.
Huwag kailanman i-cache bilang walang laman na matagumpay na resulta ang timeout mula sa upstream o pagkabigo sa awtorisasyon.
Sundin ang pagiging bago ng datos at mga limitasyon sa paglilisensya ng provider.

## Pagiging maaasahan at observability

Magtakda ng mga end-to-end na deadline at timeout para sa bawat provider. Limitahan ang mga retry, magdagdag ng jitter
kung naaangkop, at hingin ang idempotency ng application para sa mga inuulit na side
effect. Hindi patunay ang naputol na tugon na hindi naisagawa ang isang operasyon.
Hindi bahagi ng kasalukuyang transport ang mga SSE event ID at `Last-Event-ID` muling paghahatid;
muling ipadala ang angkop na request gamit ang bagong JSON-RPC ID.

Sukatin ang rate ng request, rate ng error, lalim ng pila, paggamit ng resource, at p50/p95/p99
latency. Huwag isama sa telemetry ang mga token at pribadong datos ng tool. Ihiwalay ang
mga pagkabigo sa pagtanggap, pagkabigo ng provider, at mga error sa protocol.

## Pagsubok at ebidensya

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Mga pagsusuring pang-andar ang mga ito, hindi benchmark ng kapasidad. Magdisenyo ng load test
na may nakapirming workload, limitasyon sa concurrency, target na latency, at badyet para sa mga pagkabigo.
Patakbuhin ito sa dalawang protektadong replica at isang shared context store. Hindi naitatatag ng mga lokal na
pagsusuri ang distributed load, autoscaling, o cloud failover; kailangan ng mga iyon ng
na-provision na deployment at mga sukat.

## Suriin at balikan

Ligtas bang magbahagi ang dalawang replica ng mga context handle ng fixture na ito ayon sa pagkakasulat? Hindi.
Nasa iisang proseso ang mga handle. Kailangan ng deployment na may maraming replica ng isang
awtorisadong shared store, mga pagsusuri sa bawat paggamit, at pagsukat ng kapasidad sa halip na
ipagpalagay na naitatakda ng mga functional test ang target na throughput.

## Ano ang susunod

**Nakaraan:** [direktang tumawag sa isang modelo](../mcp-sampling/README.md) ·
**Susunod:** [seguridad](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
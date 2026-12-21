# Iangkop ang isang transport nang hindi binabago ang MCP

Tinututukan ng araling ito ang [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gamitin ang Python **3.13.17** at ang opisyal na `mcp` SDK **2.3.0**, na naka-pin sa
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at paglalaan ng cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md)
at ihanda ang [lokal na kapaligiran ng pagsubok](../README.md#run-and-validate).
Naghahatid ang transport ng mga mensahe ng MCP sa pagitan ng client at server.
Ang poison message ay paulit-ulit na nabibigo sa pagproseso at nangangailangan ng sadyang
patakaran sa paghawak sa halip na walang katapusang muling pagsubok.
Maaaring ulitin ang isang idempotent na operasyon nang hindi nagdudulot ng karagdagang epekto.
Ang mga server-sent event (SSE) ay isang paraan para magpadala ang server ng mga event sa HTTP.
Ang JSON-RPC ang format ng mensaheng ginagamit para sa mga kahilingan at tugon.
Ang isang kahilingan na may maraming round-trip (MRTR) ay nagbibigay-daan sa server na humingi ng input bago
muling subukan ng client ang operasyon gamit ang isang tugon.

## Mga layunin sa pagkatuto

- Ihiwalay ang JSON-RPC/semantika ng MCP mula sa mekanismo ng paghahatid ng isang transport.
- Magpatupad ng mga queue na may hangganan, ugnayan ng tugon, at paglilinis ng pagkansela.
- Panatilihin ang metadata para sa bawat kahilingan at ang kasalukuyang gawi ng discovery.
- Suriin ang mga disenyo ng Event Grid/at Event Hubs nang hindi nag-iimbento ng mga interface ng SDK.
- Piliin ang mga karaniwang transport kapag kailangang kumonekta ng isang interoperable na client.

## Patakbuhin ang halimbawa

Ipinapakita ng [transport na queue](../../../../05-AdvancedTopics/samples/queue_transport.py) ang
hangganan ng adapter. Gumagamit ito ng mga pampublikong low-level `Server` callback,
mga memory stream ng opisyal na SDK, at `ClientSession`.

Mula sa `05-AdvancedTopics`:

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

Ipinapakita ng halimbawa ng queue ang isang `echo` tool at nagpi-print `Bounded queue transport`.
Iniuulat ng mga pagsubok ang buod ng mga pumasa/at bumagsak. Kung `mcp` ay hindi ma-import, i-activate
ang kapaligiran mula sa [pag-setup ng module](../README.md#run-and-validate).

Nagdadala ang dalawang limitadong queue na may tig-isang mensahe ng `SessionMessage` mga object sa pagitan ng
client at server. Pinangangasiwaan ng SDK ang mga request ID, discovery, metadata ng bersyon,
mga schema, at mga envelope ng tugon. Sinisimulan ng adapter ang server sa isang task
group at kinakansela at/hinihintay itong matapos kapag nagsara ang koneksyon. Nililimitahan ng pagpapatunay ng payload
ang input ng echo sa 1,000 character.

Isa itong **transport na nasa iisang proseso para sa pagtuturo**, hindi format ng wire ng broker,
matibay na queue, o mekanismo ng awtorisasyon sa distributed system. Hindi nito ipinapahayag na may
koneksyon sa Event Grid, Event Hubs, Kafka, o Pulsar. Dapat i-serialize at patunayan ng totoong network adapter ang mga frame at patotohanan nang hiwalay ang mga peer nito.
nang hiwalay.

## Panatilihin ang kasalukuyang kontrata

Bawat kahilingan ay kumpleto sa sarili nito; hindi lumilikha ng session ang discovery.
Gamitin ang `server/discover`, bersyon at mga kakayahan ng client para sa bawat kahilingan, at
`resultType` sa mga resulta. Kabilang sa mga matatag na listahan ang kasalukuyang mga pahiwatig ng cache. Panatilihing
hiwalay ang pagkakakilanlan ng mensahe ng transport sa request ID ng JSON-RPC.

Ihatid ang mga notification ng progreso at diagnostic na saklaw ng kahilingan kasama ng
nagpasimulang operasyon. Ibalik ang mga resulta ng MRTR `input_required` at iproseso ang
muling pagsubok ng client sa halip na gumawa ng mga hindi hinihinging reverse RPC. Patunayan ang anumang
estado ng pagpapatuloy at huwag ipagpalagay ang awtorisasyon batay sa isang partition ng queue.

Hindi nangangahulugan ang at-least-once delivery ng isang matibay na broker na ang isang tool na may side effect
pagpapatupad nang eksaktong isang beses. Itakda ang idempotency ng application, pagsugpo sa mga duplicate, limitadong
panahon ng pagpapanatili, mga deadline, pagkansela, at paghawak sa mga mensaheng lason. Ang muling paghahatid
pagkatapos ng hindi tiyak na resulta ay hindi dapat tahimik na magsagawa nang dalawang beses ng operasyong may bayad.

## Karaniwang alternatibong HTTP

Ang [halimbawa ng HTTP](../../../../05-AdvancedTopics/samples/http_server.py) ay gumagamit ng opisyal na Streamable HTTP
transport at mga pagsusuri sa loopback Host at/Origin. Patakbuhin ito mula sa direktoryo ng module:

```powershell
python samples\http_server.py
```

Dala ng mga kasalukuyang kahilingan sa POST ang `Mcp-Method` at `Mcp-Name` kung kinakailangan.
`MCP-Protocol-Version` at kailangang magtugma ang metadata ng body. Hindi kabilang sa kasalukuyang transport ang mga stream ng GET at mga event ng SSE na may
ID, `Last-Event-ID` muling paghahatid, at mga header ng session ng protocol.
transport. Gumagamit ang mga pangmatagalang notification ng pagbabago ng stream ng POST na tahasang pinagana.
`subscriptions/listen` stream ng POST.

Sadyang walang authentication ang lokal na arithmetic server at wala itong
protektadong data. Gamitin ang [halimbawa ng OAuth](../mcp-oauth2-demo/README.md) bago
magdisenyo ng protektadong remote deployment.

## Ehersisyo sa pagdidisenyo gamit ang Event Grid at Event Hubs

Panatilihin ang karaniwang MCP endpoint sa gilid at gamitin ang broker sa likod ng isang tool,
maliban kung parehong sadyang nagpapatupad ang client at server ng iisang custom na
transport. Pinananatili nito ang interoperability ng client at inihihiwalay ang mga kahulugan ng paghahatid ng broker
sa gawi ng protocol.

Para sa Event Grid, pagpasyahan kung paano kinikilala ng webhook ang pagtanggap nang hiwalay sa
pagkumpleto ng tool, kung paano natutukoy ang mga duplicate na event, at kung saan maaaring
kunin ang tugon. Para sa Event Hubs, itakda ang mga partition key, checkpoint ng consumer,
pagkakasunod-sunod, at pagpapanatili. Sa parehong disenyo, gumamit ng mga pinamamahalaang kredensyal, pinakamababang
pribilehiyo, pag-encrypt, ligtas na telemetry, at awtorisasyon sa bawat operasyon.

Subukan ang paghahatid nang wala sa ayos, paghahatid ng mga duplicate, mga mensaheng lampas sa laki,
pagkansela, mga nag-expire na kahilingan, at mga nawalang tugon. Sukatin ang latency at lalim ng pila
sa ilalim ng workload na may itinakdang limitasyon. Hindi pinatutunayan ng mga pagsubok ng sample ng pila ang aktuwal na paghahatid ng Azure
broker, deployment, o performance; kailangan ng mga ito ng naka-provision na
resource at magkakahiwalay na pagsubok.

## Suriin at balikan

Nagbibigay ba ng matibay na paghahatid ang halimbawa ng in-process na pila? Hindi. Ipinakikita ng mga pila nito na may limitasyon
ang pagpapalitan ng mensahe at paglilinis sa loob ng iisang proseso. Nangangailangan ang isang distributed
adapter ng hiwalay na napatunayang authentication, paghahatid, at gawi sa muling pag-play
habang pinananatili ang kontrata ng kahilingan at tugon ng MCP.

## Mga sanggunian

- [Mga kinakailangan sa transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ano ang susunod

**Nakaraan:** [pag-iinhinyero ng konteksto](../mcp-contextengineering/README.md) ·
**Susunod:** [mga feature ng protocol](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
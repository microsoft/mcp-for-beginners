# Mga feature ng protocol sa isang stateless na MCP application

Tinutukoy ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ginagamit ng lahat ng naipapatupad na halimbawa sa Python ang **3.13.17** at ang opisyal na `mcp` SDK
**2.3.0**. I-install ang [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) para sa
`pytest` **9.2.0** at ang naka-pin na hanay ng mga dependency.

**Yugto 5 · Advanced · Tinatayang 60–120 minuto**, hindi kasama ang pag-setup, mga download,
at provisioning sa cloud. Kumpletuhin ang [Module 09](../../09-CaseStudy/README.md),
at pagkatapos ay ihanda ang [lokal na kapaligiran para sa pagsubok](../README.md#run-and-validate).
Time to live (TTL) nagsasaad kung gaano katagal maaaring gamitin muli ang isang naka-cache na resulta.
Ang JSON-RPC ang format ng mensahe para sa mga kahilingan, tugon, at error.
Mga event na ipinapadala ng server (SSE) ang nagdadala ng mga event ng server sa HTTP.

## Mga layunin sa pagkatuto

- Tuklasin ang mga kakayahan ng server nang walang initialization handshake.
- Subukan ang mga tool, resource, template ng resource, at prompt.
- Mag-ulat ng progreso na saklaw ng kahilingan at linisin ang kinanselang gawain.
- Kumpletuhin ang isang kahilingan na may maraming round-trip (MRTR).
- Ihiwalay ang mga error sa protocol sa mga pagkabigo sa pagpapatupad ng tool.
- Ilapat ang kasalukuyang mga cache hint, tuntunin sa pag-log, at hangganan ng mga extension.

## Patakbuhin ang mga totoong halimbawa

Mula sa `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Ang [server](../../../../05-AdvancedTopics/samples/advanced_server.py) at ang
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) ang naipapatupad na source para sa araling ito. Naglulunsad ang client ng totoong stdio subprocess gamit ang
Ang aralin. Naglulunsad ang client ng totoong stdio subprocess gamit ang `sys.executable`,
gumagamit ng `Client(..., mode="2026-07-28")`, at tumatawag sa discovery, paglilista ng tool,
pagbasa ng resource, pagkuha ng prompt, at isang tool na humihiling ng input. Hindi nito tinatawag ang
`initialize()` o inaanunsyo ang Roots, Sampling, o Logging.

Ipinapakita ng client ang `Protocol: 2026-07-28 complete`, isang listahan ng tool, ang resource,
at mga resulta mula sa brief at observation tool. Nag-uulat ang test command ng buod ng
tagumpay/pagkabigo. Kung mabigo ang `mcp` pag-import, i-activate ang kapaligiran mula sa
module [setup](../README.md#run-and-validate) at patakbuhin muli ang mga command.

## Discovery at metadata ng kahilingan

`server/discover` nag-aanunsyo ng mga sinusuportahang bersyon, kakayahan, at pagkakakilanlan ng server
. Dala ng bawat kahilingan ang sarili nitong bersyon at kakayahan ng client
sa `_meta`; inirerekomendang tukuyin ang client. Itinatakda ng SDK ang mga field na ito.
Ang discovery ay hindi isang napatotohanang session o pahintulot. Huwag pagkatiwalaan ang metadata ng pagkakakilanlan ng client bilang patunay kung sino ang tumatawag.
Huwag pagkatiwalaan ang metadata ng pagkakakilanlan ng client bilang patunay kung sino ang tumatawag.

Tahasan na tinatawag ng client ang `client.session.send_discover("2026-07-28")`,
at bineberipika ang ibinalik na `DiscoverResult`, at ginagamit ito. Sa SDK 2.3.0, maaaring paunang ilagay ng pagpilit sa
modernong mode ang artipisyal na discovery; hindi pinatutunayan ng simpleng pagtawag sa
`session.discover()` pagkatapos nito na nagkaroon ng wire probe.
Ina-update ng paggamit sa totoong resulta ang lokal na metadata nang hindi lumilikha ng protocol
session.

May dala ang mga matagumpay na ordinaryong resulta na `resultType: "complete"`. May dala rin ang discovery,
mga listahan, pagbasa ng resource, at mga listahan ng template ng resource na `ttlMs`
at `cacheScope`. Ang TTL na zero ay nangangahulugang hindi muling gagamitin ang datos batay sa pagiging bago nito. Dapat manatiling saklaw ng awtorisadong tumatawag ang pribadong naka-cache na datos, kahit tumugma ang URI ng resource.
Dapat manatiling saklaw ng awtorisadong tumatawag ang pribadong naka-cache na datos, kahit tumugma ang URI ng resource.
Magbalik ng deterministikong pagkakasunod-sunod ng mga tool; hindi kailangang alpabetiko ito.

## MRTR

Kailangan ng `prepare_brief` tool ng hindi sensitibong pagpili ng audience:

1. Tinatawag ng client ang tool kasama ang isang paksa.
2. Sinusuri ng server ang kakayahan ng client na humiling ng input at nagbabalik ng
   `InputRequiredResult` na may `elicitation/create` kahilingan at schema ng object.
3. Kinukuha ng client ang audience at muling sinusubukan ang parehong tool gamit ang
   `inputResponses`, sa pamamagitan ng bagong JSON-RPC request ID.
4. Binabasa ng server ang `ctx.input_responses`, bineberipika ang sagot, at ibinabalik ang
   nakumpletong brief.

Ang mataas na antas na `Client` ang namamahala sa mga muling pagsubok sa pamamagitan ng callback nito. Gumagamit din ang test ng
upang `client.session.call_tool(..., allow_input_required=True)` siyasatin ang
pansamantalang resulta at tahasang ibigay ang tugon. Sadyang hindi
`ctx.elicit()` ginagamit ang legacy na **hindi** ng modernong
server. Walang gawaing may side effect na isinasagawa bago maberipika ang sagot.

Ang opaque na `requestState`, kung mayroon, ay dapat ibalik nang walang pagbabago. Protektahan ang
estado ng server na nakaaapekto sa access o lohika ng negosyo sa pamamagitan ng pagbibigkis sa integridad, principal, parameter ng kahilingan, at pag-expire. Kailangan din ng proteksiyon laban sa replay sa panig ng server ang mga minsanang pagkilos. Hindi nangangailangan ng continuation state ang halimbawang ito na read-only na audience, at hindi nito itinuturing na pagpapatunay o pag-apruba sa pagkilos ang paghingi ng input.
proteksiyon laban sa replay sa panig ng server. Hindi nangangailangan ng continuation
state at hindi nito itinuturing na pagpapatunay o pag-apruba sa pagkilos ang paghingi ng input.
state at hindi nito itinuturing na pagpapatunay o pag-apruba sa pagkilos ang paghingi ng input.

## Progreso at pagkansela

`stream_observations` nagpoproseso ng sintetikong batch na may hangganan. Bawat nakumpletong
talaan ay nagbubunga ng `ctx.report_progress(...)`; ibinabalik lamang ang resulta kapag kumpleto na ang
batch. Nagbibigay ang client ng callback sa progreso upang matanggap ang mga notification na saklaw ng kahilingang ito.
batch. Nagbibigay ang client ng callback sa progreso upang matanggap ang mga notification na saklaw ng kahilingang ito.

Gumamit ng mga await na tumutugon sa pagkansela, mga batch na may hangganan, deadline, at `finally`
paglilinis. Huwag saluhin ang `BaseException` o pigilan ang pagkansela. Hindi binabawi ng pagkansela sa isang
kahilingan ng MCP ang downstream na pagsulat. Bago muling subukan ang sirang
kahilingan, magpasya kung kailangan ng application ng idempotency key.

Nararapat sa `subscriptions/listen`ang mga pangmatagalang notification ng pagbabago; isa itong
stream ng tugon sa POST na kailangang piliin, hindi isang hiwalay na GET o channel ng SSE na sumasaklaw sa buong session.
Nananatili ang progreso para sa isang operasyon sa stream ng tugon ng operasyong iyon.

## Mga resource, prompt, at error

Nagbibigay ang server ng `lesson://catalog`, ng template na
`lesson://documents/{document}`, at ng `review_evidence`. Nasa allowlist ang parameter ng dokumento sa halip na bigyang-kahulugan bilang path ng filesystem. Lumilikha ang prompt ng mungkahing input ng modelo; hindi ito patakaran ng awtorisasyon na naipapatupad.
nasa allowlist ito sa halip na bigyang-kahulugan bilang path ng filesystem. Lumilikha ang prompt ng mungkahing input ng modelo; hindi ito patakaran ng awtorisasyon na naipapatupad.
Lumilikha ang prompt ng mungkahing input ng modelo; hindi ito patakaran ng awtorisasyon na naipapatupad.

| Pagkabigo | Kasalukuyang pangangasiwa |
| --- | --- |
| Hindi sinusuportahang bersyon | JSON-RPC `-32022`, kasama ang mga sinusuportahang bersyon |
| Hindi magkatugma ang HTTP routing/header | JSON-RPC `-32020` |
| Kulang ang kinakailangang kakayahan | JSON-RPC `-32021` |
| Walang resource o di-wastong mga parameter | JSON-RPC `-32602` |
| Hindi kilalang method | JSON-RPC `-32601` |
| Pagpapatunay ng tool/pagkabigo ng provider | Resulta ng tool na may `isError: true` |

Sa Streamable HTTP, bahagi ng sagot ang status code:

- Ang hindi sinusuportahang method, gaya ng inalis nang `ping`, ay nagbabalik ng HTTP `404` kasama ang
  `-32601`. Naiiba ito sa payak na `404` mula sa endpoint na hindi talaga nagsasalita ng
  MCP.
- Ang tinanggap na notification POST ay nagbabalik ng `202 Accepted` nang walang katawan. Walang tinutukoy ang core noong Hulyo na client notification na kailangang ipadala ng HTTP client; upang kanselahin ang isang
  HTTP request, isara ang tugon nito.
  HTTP request, isara ang tugon nito.
- Kapag naglalabas ng progreso ang isang tawag bago ito matapos, nagko-commit ang server ng
  `text/event-stream` tugon. DAPAT magpadala ang mga server ng `X-Accel-Buffering: no` upang
  hindi mag-buffer ang mga proxy, at panatilihin itong buhay ng mga pana-panahong SSE comment. Nagbabalik ng payak na JSON ang tawag na walang inilalabas na anuman.
  naglalabas ng anuman ay nagbabalik ng payak na JSON.

`test_http_request_contract_and_boundary` at
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
sa [mga test/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) ang sumusuri sa bawat kaso.

Itaas ang `ToolError` ng SDK para sa mga inaasahang pagkabigo ng tool; huwag magbalik ng string na waring matagumpay ngunit nagsisimula sa "Error". Huwag ilantad ang mga URL ng provider
na may mga key, token, o hilaw na payload ng exception.
na may mga key, token, o hilaw na payload ng exception.

## Pag-log at mga extension

Isulat ang mga operational log sa stderr para sa stdio, hindi kailanman sa stdout. Mas piliin ang
OpenTelemetry para sa telemetry sa deployment. Hindi na ginagamit ang Protocol Logging; kung
pinananatili ito, itakda ang `io.modelcontextprotocol/logLevel` sa **bawat** kahilingang
tumatawag dito at huwag maglabas ng protocol message para sa mga tawag na hindi humihiling nito. `logging/setLevel`
at `ping` ay inalis na.

Inilipat ang mga pangmatagalang Task mula sa core at inilagay sa
[extension ng Tasks](https://modelcontextprotocol.io/extensions/tasks).
Tahasan na pag-usapan ang suporta sa extension. Huwag kopyahin ang mga dating eksperimental na
`tasks/result` o `tasks/list` halimbawa sa kasalukuyang implementasyon. Hindi inaanunsyo ng
limitadong halimbawang core na ito ang Tasks.

## Magsanay

Siyasatin ang hilaw na resulta ng MRTR sa test. Tanggihan ang paghiling ng input at tiyaking walang ibinalik na brief. Magdagdag ng test sa pagkansela sa paligid ng isang operasyon ng provider na kontrolado mo, kasama ang paglilinis ng resource nito, sa halip na ipagpalagay na binabawi ng pagkansela ang isang panlabas na pagkilos.
Magdagdag ng test sa pagkansela sa paligid ng isang operasyon ng provider na kontrolado mo, kasama ang paglilinis ng resource nito, sa halip na ipagpalagay na binabawi ng pagkansela ang isang panlabas na pagkilos.
kasama ang paglilinis ng resource nito, sa halip na ipagpalagay na binabawi ng pagkansela ang isang panlabas na pagkilos.
binabawi ng pagkansela ang isang panlabas na pagkilos.

## Suriin at ibuod

Nagbibigay ba ng pahintulot sa side effect ang resultang `input_required` ? Hindi. Humihingi ito ng
karagdagang input; hiwalay pa rin ang awtorisasyon at anumang kinakailangang pag-apruba.
Inilalarawan ng discovery ang mga kakayahan, at dala ng bawat kasalukuyang kahilingan ang sarili nitong
metadata sa halip na umasa sa isang protocol session.

## Mga sanggunian

- [Talaan ng mga pagbabago sa rebisyon](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Source ng Python SDK sa v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Ano ang susunod

**Nakaraan:** [pasadyang transport](../mcp-transport/README.md) ·
**Susunod:** [mapanlabang pangangatwiran ng maraming ahente](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
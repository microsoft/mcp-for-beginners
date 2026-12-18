# Mga aral mula sa maagang paggamit

[![Video na nagpapakilala sa mga aral mula sa mga unang gumamit ng MCP](../../../translated_images/tl/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Gamitin ang source na may bersyon sa ibaba kapag mas lumang syntax ng SDK ang ipinapakita sa video.

Ginagawang pamantayan ng MCP ang access sa mga tool, resource, at prompt. Hindi ito pumipili ng
model, nagpapatupad ng pagsunod sa mga regulasyon ng industriya, o kusang ginagawang ligtas ang mga aksyon ng tool.
Inihihiwalay ng module na ito ang **mga halimbawang sitwasyon para sa pag-aaral** sa **mga dokumentadong
panlabas na proyekto**, at pagkatapos ay ginagawang isang lokal na application na maaaring patakbuhin ang mga sitwasyon.

Ang araling ito ay nakabatay sa [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Antas:** Intermediate, na may gabay para sa mga baguhan. **Oras:** 20–40 minuto
para sa pangunahing aralin at lokal na pagsasanay, hindi kasama ang setup at mga download. Mas matagal
ang mga opsyonal na proyekto.

## Bago ka magsimula

Magpatuloy mula sa [Module 06: Komunidad at mga kontribusyon](../06-CommunityContributions/README.md).
Balikan ang mga konsepto nito, at alamin kung paano magkakaugnay ang host, client, server, tool, resource, at
prompt.
Kung hindi pamilyar ang mga ito, balikan ang [Mga pangunahing konsepto](../01-CoreConcepts/README.md).
Kailangan ng Python at terminal para sa lokal na pagsasanay; nakalista sa
[mga tagubilin sa setup](samples/python/README.md) ang mga bersyon. Hindi kailangan ng cloud
account o tunay na data ng customer.

Sa araling ito, ang **fixture** ay nakapirming test data, ang **model routing** ay nangangahulugang
pagpili kung aling model provider ang hahawak sa isang request, at ang **authorization** ay nangangahulugang
pagsuri kung pinapayagan ang isang identidad na magsagawa ng aksyon.
Ang **SDK** ay software development kit, inilalarawan ng **schema** ang istruktura ng
data, at ang **transport** ay nagdadala ng mga mensahe sa pagitan ng client at server.
**JSON-RPC** ang format ng mensaheng ginagamit ng MCP para sa mga request, response, at
notification; ang **metadata** ay karagdagang impormasyong nakalakip sa isang mensahe.
Ang **cache** ay pansamantalang nag-iimbak ng mga resulta para magamit muli; ang **tenant** ay isang
organisasyon o iba pang nakahiwalay na customer.

Sundin ang landas na ito: patakbuhin ang lokal na client, basahin ang tatlong sitwasyon, suriin ang iyong
pag-unawa, at pagkatapos ay piliin kung susuriin ang
[gabay sa Microsoft server](microsoft-mcp-servers.md). Opsyonal na sangay ang gabay
bago magpatuloy sa [Module 10: Bumuo ng mga MCP workflow](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Mga layunin sa pag-aaral

Sa pagtatapos ng module na ito, magagawa mong:

- Suriin ang mga kinakailangan sa integrasyon para sa suporta sa customer, pangangalagang pangkalusugan, at pananalapi.
- Bumuo at subukan ang isang MCP application na may mga tool, resource, at prompt.
- Ihiwalay ang mga kakayahan ng protocol sa mga patakaran ng host, provider, at authorization.
- Suriin ang isang panlabas na implementasyon gamit ang mga source at ebidensyang maaaring patakbuhin.
- Magdisenyo ng mga eksperimento para sa routing, pamamahala ng prompt, at generation na sinusuri.

## Patakbuhin ang application sa pag-aaral

Magsimula sa [halimbawa sa Python](samples/python/README.md). Ginagamit nito ang opisyal na
`mcp==2.3.0` SDK at sintetikong data lamang. Hindi kailangan ng account, API key, model download,
tala ng pasyente, database, o bayad na resource.

Ang [server](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) ay nagbibigay ng tatlong read-only na tool, isang resource,
at isang prompt. Sinisimulan ng [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) ang server na iyon sa pamamagitan ng
karaniwang input at output (stdio), tinutuklas ang mga kakayahan nito, at tinatawag ang bawat
feature. Sundin ang README ng halimbawa upang patakbuhin ito nang isang beses, saka panatilihing bukas ang JSON output
habang binabasa ang mga sitwasyon sa ibaba. Kung mag-time out ang discovery, tingnan ang
seksyon ng troubleshooting ng halimbawa at gamitin ang mga nakalistang inaasahang value upang masundan
ang mga konsepto habang iniimbestigahan ang error.

Isang wikang maaaring patakbuhin ang nagpapanatiling maihahambing ang mga aralin sa bawat larangan. Para sa ibang wika,
pag-aralan ang gumaganang mga implementasyon sa may-bersyong
[C# na halimbawa](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
at [halimbawa sa Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Magkakahiwalay na artifact ng Module 04 ang mga iyon, hindi mga implementasyon sa C#/Java ng
mga sitwasyong ito sa Module 07.

### Ano ang nagbago sa protocol

Ang [changelog ng 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ay naglalarawan ng mga pagbabagong mahalaga sa mga halimbawang ito. Ang SDK ang humahawak sa mga mensahe ng protocol
upang makapagtuon ang application code sa mga tool at data nito.

- Kumpleto sa sarili ang mga makabagong request; hindi nangangailangan ang mga ito ng
  `initialize`/`notifications/initialized` na handshake o session sa antas ng protocol.
- `server/discover` ay naghahayag ng mga sinusuportahang bersyon at kakayahan.
- Dinadala ng bawat request ang bersyon ng protocol at mga kakayahan ng client sa `_meta`.
  Ang mga resulta ay naglalaman ng `resultType` upang tukuyin ang uri ng mga ito. Para sa mga resultang maaaring i-cache,
  `ttlMs` ay nagbibigay ng tagal ng pagiging napapanahon sa millisecond at ang `cacheScope` ay nagpapahiwatig
  kung nilalayong maging pampubliko o pribado ang isang response.
- Ang mga nawawalang resource ay gumagamit ng JSON-RPC `-32602`; ang mga hindi sinusuportahang rebisyon ay gumagamit ng `-32022`.
- Ang mga Streamable HTTP request ay nangangailangan ng `Mcp-Method` at, kung naaangkop, `Mcp-Name`.
  Gumagamit ang halimbawang ito ng stdio at **hindi sinusubukan ang mga HTTP header o remote authorization**.
- Hindi dapat gamitin ng mga bagong application ang mga hindi na inirerekomendang Roots, Sampling, o Logging.
  Panatilihin sa application ang mga tawag sa model provider at sa stderr ang mga diagnostic ng stdio.

Ang SDK ang humahawak sa mga envelope. Ang Python `Client(mode="2026-07-28")` lamang ay hindi
ebidensya ng discovery: nagpupuno ang mode na iyon ng lokal na resulta ng discovery. Ang halimbawa
ay tahasang nagpapadala ng discovery sa subprocess at ginagamit ang na-validate na sagot.
Maaari ring suportahan ng SDK ang mga mas lumang client; hindi ito halimbawa ng pagtanggi sa mga lumang client.

## Tatlong halimbawang sitwasyon

Ang mga ito ay **mga inimbentong sitwasyon para sa pagsasanay**, hindi mga ulat tungkol sa pinangalanan o hindi pinangalanang
mga customer. Walang nasukat na pagbaba ng gastos, klinikal na pagpapabuti,
pagbibilis ng deployment, o sertipikasyon ng pagsunod na sumusuporta sa mga ito.

### Sitwasyon 1: Suporta sa customer ng enterprise

**Problema:** Nais ng iba't ibang support team ng magkakatugmang sagot habang nag-eeksperimento
sa iba't ibang model provider. Hindi dapat umasa ang ibinabahaging kaalaman sa training data ng model
o bigyan ang model ng pahintulot na mag-update ng mga account ng customer.

**Disenyo ng application:** Ilagay ang mga aprubadong support article sa likod ng read-only na tool,
gawing nakikita ang mga rebisyon ng mga ito, at magbigay ng review prompt na magagamit muli. Ang host
ang pumipili ng model at nagpapakita ng iminungkahing tugon sa isang reviewer. Ang hiwalay
na tool sa pagsulat ng ticket, kung idaragdag sa kalaunan, ay nangangailangan ng sarili nitong patakaran sa authorization at
confirmation; ang prompt na humihingi ng pag-apruba ay hindi mekanismo ng pagpapatupad.

**Subukan ito:** Sa output ng client, hanapin ang `support`. Tinatawag ng client ang
`lookup_support_article` gamit ang `topic="billing"`.
Ang resulta ay naglalaman ng artikulong `KB-DEMO-001`, ang rebisyon nito, nakapirming gabay, at
`requires_human_review=true`. Ang `account_access` na paksa ay nagbabala laban sa paghingi
ng mga password o access token. Ang mga hindi kilalang paksa ay nagdudulot ng tahasang tool error.

Ang `review_support_response` na prompt ay naglalaman ng napiling artikulo at rebisyon.
Ang pagkuha ng prompt ay hindi nagpapatakbo ng model o nagpapadala ng tugon sa customer. Ang
`training://scenarios` na resource ay naglalarawan sa nakapirming dataset at hangganan ng data.

**Aral:** Ginagawang pamantayan ng MCP ang interface sa aprubadong konteksto. Ang model routing,
pag-iimbak ng credential, paghihiwalay ng cache, pagpapatupad ng pagsusuri, at mga pahintulot sa ticket system
ay nananatiling responsibilidad ng application. Ang mga tool annotation ay mga pahiwatig,
hindi mga kontrol sa access.

**Pagsasanay sa disenyo:** Magmungkahi ng cache key na naglalaman ng tenant, rebisyon ng artikulo,
konteksto ng authorization, at configuration ng model. Ipaliwanag kung paano pinawawalang-bisa ng pagbawi ng access
ang mga naka-cache na sagot. Huwag i-cache ang text ng customer dahil lamang
magkahawig ang dalawang request.

**Sukatin bago mag-angkin ng pagpapabuti:** Gamitin ang parehong sintetikong mga tanong at
rubric sa pagsusuri para sa bawat provider. Itala nang hiwalay ang kawastuhan ng sagot, pagtukoy sa source,
latency, mga token, at aktuwal na input ng presyo. Ang halimbawa ay hindi gumagawa ng mga tawag sa model,
kaya wala itong ibinibigay na ebidensya tungkol sa gastos ng model o kalidad ng tugon.

### Sitwasyon 2: Sanggunian sa pangangalagang pangkalusugan at pagsusuri ng tao

**Problema:** Nais ng isang clinical team na magsanay sa pagsusuri ng mga buod na ginawa ng AI
nang hindi inilalantad ang data ng pasyente o napagkakamalan ang pagkuha ng sanggunian bilang diagnosis.

**Disenyo ng application:** Magsimula sa isang nakapirming kathang-isip na kaso at tahasang pinagmulan.
Ang tunay na deployment ay mangangailangan ng pag-verify ng identidad, authorization sa antas ng record,
minimum na kinakailangang access, mga tuntunin sa pagpapanatili, at angkop na protektadong mga audit
event. Dapat independiyenteng suriin ng isang organisasyon sa pangangalagang pangkalusugan ang mga naaangkop na legal,
klinikal, at kontraktuwal na kinakailangan; hindi maaaring magpatunay ang isang setting ng SDK ng pagsunod
sa HIPAA.

**Subukan ito:** Hanapin ang `healthcare` sa output ng client. Tinatawag ng client ang
`get_training_case` gamit ang `case_id="DEMO-001"` at nagbabalik ng
kathang-isip na workflow at tatlong hakbang sa pagsusuri: kumpirmahin ang fixture, ihambing sa
isang aprubadong source, at humingi ng pagsusuri ng kwalipikadong clinician para sa interpretasyon.
Hindi ito tumatanggap ng mga sintomas, kasaysayan, identifier ng pasyente, o arbitraryong query.
Nabibigo ang ibang case ID at mga nawawalang kinakailangang argumento.

**Aral:** Tukuyin ang hangganan ng data bago magdagdag ng connector sa electronic health record
(EHR) . Kumukuha ang halimbawang ito ng sanggunian sa pagsasanay; hindi ito
nagdi-diagnose, nagrerekomenda ng paggamot, sumasama sa isang EHR, o nagpapakita ng klinikal
na pagiging epektibo.

**Pagsasanay sa disenyo:** Iguhit ang hangganan ng authorization sa pagitan ng host, MCP
server, at EHR store. Magpasya kung saan ive-verify ang access ng humihiling na propesyonal
sa **bawat request**. Ilarawan ang mga kapaki-pakinabang na audit event nang hindi inilalagay
ang text ng pasyente sa mga diagnostic log.

**Sukatin bago mag-angkin ng pagpapabuti:** Gamit ang mga sintetikong
fixture na aprubado ng clinician, suriin ang katapatan sa source at mga impormasyong naiwan. Hindi
pinatutunayan ng halimbawa ang klinikal na kaligtasan, pagiging epektibo sa totoong mundo, o legal na pagsunod: walang
isinagawang klinikal na pag-aaral, tunay na deployment, o pagtatasa ng pagsunod.

### Sitwasyon 3: Aritmetika ng panganib sa pananalapi

**Problema:** Nangangailangan ang maraming departamento ng kalkulasyong maaaring ulitin na may tahasang
mga input at nasusubaybayang formula, sa halip na mga numerong ginawa ng model na hindi nasuri.

**Disenyo ng application:** Panatilihin sa application code ang mga deterministikong kalkulasyon.
Magbigay ng mga input na may limitasyon at structured na output sa pamamagitan ng MCP. Lagyan ng bersyon ang formula
nang hiwalay sa protocol at panatilihin ang sapat na impormasyon sa pinagmulan para sa pagsusuri.

**Subukan ito:** Hanapin ang `finance` sa output ng client. Tinatawag ng client ang
`estimate_demo_expected_loss` gamit ang mga string argument na ito:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Ang formula ng demonstrasyon ay exposure na minumultiply sa probability of default,
at minumultiply sa isa na binawasan ng recovery rate. Ang inaasahang pagkalugi ay `"12.00"` USD.
Kasama sa output ang mga input string, `formula_version="demo-el-v1"`,
`synthetic=true`, at isang limitasyong nagsasaad na hindi ito calibrated na risk
model o payo sa pananalapi.

Ang mga halaga ay mga decimal string mula zero hanggang `999999999.99`, na may hindi hihigit sa dalawang
decimal place. Ang mga probability at recovery rate ay mula zero hanggang isa, na may
hindi hihigit sa apat na decimal place. Ang scientific notation, mga hindi finite na value, at
mga input na lampas sa saklaw ay tinatanggihan. Ang `Decimal` na aritmetika ay umiiwas sa paglihis ng binary
floating-point; ginagamit ng huling halaga ang round-half-up hanggang sentimo.

**Aral:** Hindi pinatutunayan ng isang formula na maaaring ulitin ang calibration ng model,
pagiging patas, pag-apruba ng regulator, o pagiging angkop para sa pagpapautang o pamumuhunan.
Nangangailangan ang mga iyon ng independiyenteng ebidensya at pamamahala.

**Pagsasanay sa disenyo:** Magdagdag ng ikalawang bersyon ng formula gamit ang mga sintetikong fixture.
Atasan ang tahasang pagpili ng bersyon at mga regression case sa mga hangganan ng rounding.
Ipaliwanag kung paano makikilala ng auditor ang binagong formula mula sa mga binagong input.

**Sukatin bago mag-angkin ng pagpapabuti:** Suriin ang mga kilalang output, boundary case,
at gawi ng pagtanggi. Vine-verify ng mga test ang aritmetika at gawi ng transport,
hindi ang katumpakan ng paghula ng panganib, pagtuklas ng pandaraya, o pagsunod sa regulasyon.

## Matuto mula sa mga dokumentadong panlabas na proyekto

Basahin ang [gabay sa mga Microsoft MCP server](microsoft-mcp-servers.md) para sa mga source,
hangganan ng setup, at katayuan ng compatibility ng bawat server. Ang pampublikong repository
o accessible na web page ay hindi nagpapatunay ng `2026-07-28` wire compatibility.

### Browser automation gamit ang Playwright MCP

Ang [source ng Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
ay naglalarawan ng mga browser tool na gumagamit ng structured accessibility snapshot.
Ang accessibility snapshot ay kumakatawan sa mga accessible na elemento ng page at
sa mga ugnayan ng mga ito bilang structured data.
Gamitin ang implementasyon ng publisher sa halip na buuin itong muli gamit ang
inimbentong `createServer` API.

Para sa eksperimento sa pag-aaral, gumamit ng nakahiwalay na browser profile at pansamantalang
lokal na page. Humiling muna ng navigation at inspection, saka ihambing ang anumang nabuong
test sa mga tahasang assertion. Ituring ang nilalaman ng page bilang hindi pinagkakatiwalaang input.
Maaaring maglantad ng mga credential at magsagawa ng mga write ang browser access; hindi mismo
ini-sandbox ng MCP ang browser o ginagawang auditable ang bawat interaksyon.

Bago umasa sa Playwright MCP, suriin ang mga sinusuportahan nitong rebisyon ng protocol at
gawi ng browser para sa bersyong ginagamit mo; sukatin nang hiwalay
ang mga epekto sa produktibidad.

### Magkaibang usapin ang Azure MCP at hosting

Ang [README ng Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
ay naglalarawan ng mga tool para sa mga serbisyo ng Azure at magkakahiwalay na opsyon sa remote hosting.
Ang Azure MCP Server ay hindi katumbas ng managed hosting para sa anumang MCP
application. Gumamit ng mga dokumentadong deployment template kung pipiliin mong mag-deploy;
walang maaaring patakbuhing `mcp.microsoft.com/v1` na custom resource sa araling ito.

Para sa isang eksperimento, tukuyin ang isang read-only na operasyon at ang role na may pinakamababang pribilehiyong
kailangan nito bago magkonekta ng account. Huwag paganahin ang mga write operation
para lamang tuklasin ang catalog.

Suriin ang access sa serbisyo ng Azure, deployment, configuration ng identidad, mga hangganan ng cloud
permission, at mga rebisyon ng protocol para sa sarili mong kapaligiran.

### NLWeb at Foundry

Ang [README ng NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
ay naglalarawan ng mga conversational website interface na gumagamit ng structured web content at
isang MCP-facing na `ask` kakayahan. Nagpapakita ito ng mga proof-of-concept na implementasyon,
hindi ng pangkalahatang garantiya para sa bawat deployment.

Ang [lumang eksperimental na repository ng Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
ay nagtuturo na ngayon sa mga user sa isang remote na preview ng Foundry MCP Server. Huwag sundin ang
lumang eksperimental na mga tagubilin sa paglunsad na para bang iyon ang kasalukuyang serbisyo.

Suriin ang suporta sa protocol at pagiging handa para sa production ng isang partikular na deployment;
huwag ipagpalagay na may nasukat na resulta sa customer ang alinman sa dalawang proyekto.

## Mga praktikal na proyekto

Ang mga ito ay karagdagang takdang-aralin, hindi mga karagdagang natapos o nasubukang halimbawa.
Magsimula nang lokal gamit ang mga sintetikong fixture at mock provider.

### Proyekto 1: Bumuo ng multi-provider routing

**Layunin:** Panatilihin ang iisang interface ng MCP habang inihahambing ang tatlong adapter ng modelo.

Magpatupad ng patakaran sa pagruruta sa panig ng host na may tahasang mga ID ng provider at modelo.
Magsimula sa tatlong deterministikong lokal na stub, pagkatapos ay subukan ang mga hindi available na provider,
mga timeout, at magkakaibang format ng tugon. Panatilihin sa labas ng
mga prompt at source control ang mga kredensyal ng provider. Magdagdag lamang ng cache na may kamalayan sa tenant matapos tukuyin ang mga tuntunin nito sa
pagpapawalang-bisa. Iulat ang mga desisyon sa pagruruta, latency, at mga error nang hindi
nagtatala ng mga sensitibong katawan ng kahilingan.

**Ebidensiya ng pagtanggap:** Patakbuhin ang parehong hanay ng fixture sa bawat adapter; ipakita
kung aling provider ang humawak sa bawat kahilingan, subukan ang pagpapasa ng timeout, at ipakita
na hindi makakatawid ang isang entry sa cache sa hangganan ng tenant o awtorisasyon. Kapaki-pakinabang lamang ang dashboard
kung ipinapakita nito ang mga sukat na ito sa halip na mga inimbentong matitipid.

### Proyekto 2: Pamahalaan ang mga aprubadong bersyon ng prompt

**Layunin:** Magtakda ng bersyon, magsuri, at kumuha ng mga prompt sa pamamagitan ng pare-parehong API.

Palawakin ang senaryo ng suporta gamit ang imbakan ng prompt na may bersyon. Ihiwalay ang mga draft at
aprubadong bersyon, ipatupad ang pag-apruba sa code ng application, at magkahiwalay na pahintulutan ang pagbabasa
at mga pagbabago. Isama ang bersyon ng prompt sa mga talaan ng pagsusuri.
Para sa modernong MCP, huwag gawing nakadepende ang katalogo ng tool sa mga naunang
kahilingan ng koneksyon; ipatupad ang pag-access sa protektadong data sa oras ng pagpapatupad.

**Ebidensiya ng pagtanggap:** Ipakita na nabibigo ang hindi awtorisadong pagbabago, na hindi maihahatid bilang aprubado ang hindi aprubadong
bersyon, at na maaaring ulitin ang pagsusuri
gamit ang tinukoy na bersyon. Gumamit lamang ng lokal na imbakan para sa pagsubok.

### Proyekto 3: Bumuo ng nilalaman na may pagsusuri

**Layunin:** Bumuo ng daloy ng paglikha na may pagsusuri, feedback, at pinagmulan.

Gamitin ang tool ng suporta at prompt upang ihanda ang konteksto para sa lokal na stub ng modelo.
Panatilihing hiwalay ang nakuhang nilalaman sa mga pinagkakatiwalaang tagubilin. Itabi ang rebisyon ng pinagmulan,
konpigurasyon ng modelo, at pasya ng tagasuri kasama ng bawat draft.
Gawing hiwalay at tahasang pinahintulutang operasyon ang paglalathala; huwag magdagdag ng aktuwal na
pagsulat sa email, ticket, o social media para sa pagsasanay na ito.

**Ebidensiya ng pagtanggap:** Ipakita ang pagbuo ng draft, ang mga tinanggihan at inaprubahang
landas ng pagsusuri, at isang input na may mapanlinlang na naka-embed na mga tagubilin.
Sukatin ang pagkakatugma sa katotohanan batay sa mga nakapirming artikulo, hindi lamang sa kahusayan ng pagkakasulat ng output.

## Mga direksiyon sa hinaharap at pananaliksik

Ituring ang mga ito bilang mga tanong na dapat siyasatin, hindi bilang mga garantiyang ipinapatupad ng protocol:

- Paano dapat magkaugnay ang awtorisasyon at pagiging napapanahon ng cache sa iba't ibang organisasyon?
- Aling mga multimodal na daloy ng trabaho ang nakikinabang sa mga resource ng MCP sa halip na input ng tool?
- Paano maihahambing ng host ang mga pagbabago sa schema, pahintulot, at bersyon bago paganahin
  ang na-upgrade na server?
- Anong ebidensiya ang dapat hingin ng isang registry bukod sa paglalarawan ng publisher?
- Paano dapat timbangin ng isang edge deployment ang mga limitasyon sa resource laban sa latency ng tugon?

Ihambing ang mga panukala sa
[kasalukuyang espesipikasyon](https://modelcontextprotocol.io/specification/2026-07-28/)
at sa [mga extension](https://modelcontextprotocol.io/extensions/overview).
Huwag ilarawan ang iminungkahing compliance extension o proseso ng sertipikasyon bilang
feature na umiiral na.

## Suriin ang iyong pagkaunawa

1. Sa output ng client, aling field ang nagpapakitang
   kathang-isip ang kaso sa pangangalagang pangkalusugan? Bakit hindi pinatutunayan ng resultang iyon ang pagiging epektibo sa klinika?
2. Tiyaking `finance.expected_loss_usd` ay `"12.00"`.
   1,000 × 0.02 × (1 − 0.40) Kalkulahin
3. Kung humihingi ang isang prompt ng pag-apruba ng tao, ano pa ang dapat gawin ng application
   bago maglathala ng tugon?

**Suriin:** Ang `synthetic` field ng object sa pangangalagang pangkalusugan ay `true`; hindi klinikal na pag-aaral ang kathang-isip na
fixture. 12 USD ang resulta ng pagkalkula. Dapat mismong ipatupad ng application
ang pagsusuri at awtorisasyon: hindi sapat ang teksto ng prompt lamang upang
pigilan ang pagsusulat.

## Mga karagdagang pagsasanay

1. Palitan ang patakaran ng application sa isang senaryo habang pinananatili ang interface nito sa MCP.
   Tukuyin kung aling mga pagsubok ang dapat magbago at kung alin ang dapat manatiling pareho.
2. Sumulat ng teknikal na espesipikasyon para sa isang praktikal na proyekto, kabilang ang mga hangganan ng data,
   gawi sa mga pagkabigo, at mga pamantayan ng pagtanggap na maaaring isagawa.
3. Pumili ng panlabas na server mula sa kasamang gabay. Itala ang eksaktong release nito,
   bersyon ng host, transport, tugon sa pagtuklas, at resulta ng isang tool na read-only.
   Itala ang anumang hakbang na hindi mo maisagawa at ipaliwanag kung bakit.
4. Magmungkahi ng eksperimento sa ibang industriya. Ihiwalay ang mga layuning naglalarawan lamang sa
   mga nasukat na resulta, at sabihin kung anong ebidensiya ang magpapabulaan sa iyong palagay.

## Mga karagdagang mapagkukunan

- [Opisyal na Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Siklo ng buhay noong 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Awtorisasyon noong 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Direktoryo ng mga proyekto ng MCP ng Microsoft](https://github.com/microsoft/mcp)

## Buod at mga susunod na hakbang

Ginagamit ng halimbawa ang MCP upang ilantad ang mga sintetikong sanggunian at deterministikong
aritmetika. Ang application pa rin ang namamahala sa mga pahintulot, pagsusuri, at anumang tawag sa modelo.
Hindi pinatutunayan ng mga paglalarawan ng mga panlabas na server sa mga pinagmulan ang pagiging tugma
o kaligtasan.

Maaari mo ring tuklasin ang [gabay ng server ng Microsoft](microsoft-mcp-servers.md), o
ipagpatuloy ang ginabayang paglalakbay tungo sa [Modyul 10: Bumuo ng mga daloy ng trabaho sa MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Talaan ng mga pagbabago: Kurikulum ng MCP para sa mga nagsisimula

Nagsisilbi ang dokumentong ito bilang talaan ng lahat ng mahahalagang pagbabagong ginawa sa kurikulum ng Model Context Protocol (MCP) para sa mga nagsisimula. Inilalahad ang mga pagbabago nang pabalik-sunod ayon sa petsa (pinakabago muna).

## Disyembre 10, 2026

### I-refresh ang mga tool, halimbawa ng modelo, at dependency

- Nagdagdag ng opsyonal na [ehersisyo sa lokal na paghahanap ng code](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  gamit ang pansamantalang repository at Python stdio client at server. Ipinapaliwanag nito
  ang mga pahintulot sa proseso, lokal na cache, at pagkakalantad ng datos ng modelo.
- In-update ang kasalukuyang gabay sa Inspector at mga command na maaaring patakbuhin para umayon sa na-patch na
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Apektado ang mas naunang release na 2.17.0 ng isang
  [abiso mula sa upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Nananatili sa mga makasaysayang tala ng pagpapatunay ang mga bersyong sinubukan ng mga ito.
- Pinalitan ang mga halimbawa ng hindi na ginagamit na modelo sa configuration ng Foundry Toolbox
  at sa [aralin tungkol sa direktang pagbuo](./05-AdvancedTopics/mcp-sampling/README.md)
  ng `gpt-5.6-sol`. Gumagamit ang halimbawa ng pagbuo ng Responses API reasoning
  effort sa halip na temperature at ipinapaliwanag ang mga limitasyon sa output token.
- In-update ang mga dependency ng OpenAI, httpx2, at Azure Identity sa mga apektadong halimbawa.
  Sinusuri na ngayon ng Module 10 ang pagkakapare-pareho ng lockfile at pinapatunayan ang mga pag-install na naka-freeze `uv` at
  sinuri ang hash `pip` sa CI.
- Itinakda ang bersyon ng `httpx2` ng Module 11 sa `2.17.1`, tugma sa nakadokumentong
  runtime ng Python 3.13, at idinagdag ang `aiohttp`, na kailangan ng async Azure Identity.
- Inayos ang mga [C# link ng aralin tungkol sa client sa](./03-GettingStarted/02-client/README.md)
  mga opisyal na halimbawa ng prompt at resource.

## Disyembre 5, 2026

### Tugunan ang mga natuklasan para sa kahandaan sa publiko

- In-update ang hindi nagbabagong `cross-spawn` override upang gamitin ang upstream release na 7.1.1
  commit at ni-refresh ang mga apektadong npm lockfile para sa
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Pinapalitan nito ang naunang mitigasyon para sa 7.1.0 kaugnay ng bagong inilathalang abiso;
  hindi nagbabago ang tala ng migrasyon na may petsa.
- Inalis ang mga hindi inaprubahang baggage property bago ipasa ang mga kahilingan sa provider,
  at tinanggihan ang maraming paraan ng pagpapatotoo ng client sa dalawang lokal na token
  endpoint. Saklaw ng mga regression case sa Python at TypeScript ang mga pag-aayos.
- Ni-refresh ang template ng Microsoft para sa pag-uulat ng seguridad at hindi na isinama ang mga lokal na
  variant ng kapaligiran, nested build output, at cache ng pytest, habang pinanatili ang mga
  template ng kapaligiran.
- Inalis sa source control ang tatlong nabuong file ng MCP Apps. Inaatasan na ngayon ng mga
  tagubilin sa halimbawa ang pagbuo ng UI bundle nito bago magsimula; muling nililikha ng malinis na build at
  ng resource test na gumagamit ng SDK ang kinakailangang output.
- Itinama ang mga kasalukuyang buod ng conformance, ni-refresh ang ebidensiya ng sample-CI sa README
  sa pinakabagong 37/37 na run sa main branch, at pinalitan ang dalawang sirang destinasyon ng badge na Watch
  at Star. Hindi binago ang mga naunang resulta ng audit na may petsa.

### Kumpletuhin ang conformance gate para sa client/at server

- Nagdagdag ng Python SDK driver na para lamang sa loopback para sa lahat ng 32 kinakailangang upstream client
  scenario, nang walang baseline ng pagkabigo, at pinanatili ang mga wire record para sa bawat scenario.
- Nagdagdag ng negatibong client na dapat mabigo sa eksaktong pagsusuri ng nawawalang metadata.
  Tinatanggihan ng mga runner test ang nawawalang ebidensiya, mga hindi inaasahang tagumpay, at mga walang kaugnayang pagkabigo.
- Inayos ang pag-buffer ng mga tugon sa subscription ng canonical Python gateway at nagdagdag
  ng metadata ng pagkakakilanlan ng replica. Apat na pagsusuri na ngayon ang pumapasa, kaya bumaba ang baseline nito mula
  34 tungo sa 30; tahasang inilalahad ang mga natitirang kakulangan sa halip na mag-angking ganap na pumapasa sa conformance.
- Sa kasunod na pag-aayos sa loopback-Origin, bumaba ang baseline sa 29 na pagsusuri,
  at bawat isa ay may label na `not implemented in lesson scope`. Pumapasa ang hiwalay na reference
  fixture sa 37/37 kinakailangang server scenario nang walang baseline; hindi
  pinatutunayan ng resultang iyon na pumapasa sa conformance ang halimbawa ng aralin tungkol sa basket.
- In-update ang [dokumentasyon ng gate](./.github/conformance/README.md), pati ang mga pagsusuri sa
  aralin, capability matrix, at ulat ng implementasyon. Pinapalitan nito ang
  naunang pahayag na server lang ang gate; nananatili sa kasaysayan ng Git ang mga lumang resulta.

### Panatilihin ang may-petsang ebidensiya ng interoperability sa remote

- Nagdagdag ng [mga obserbasyon sa wire mula sa Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  isang tinanggihang discovery probe noong Hulyo at hiwalay at tahasang legacy na koneksyon
  na nakipagnegosasyon sa 2025-06-18 at naglista ng mga tool. Walang pagtawag sa tool o kredensyal.
- Nagdagdag ng observer na boluntaryong i-on at limang offline na pagsusuri na tumatanggi sa tahimik na downgrade,
  naghihiwalay sa mga pagkabigo ng awtorisasyon, at pumipigil na ilarawan ang legacy catalog bilang
  ebidensiya para sa Hulyo. Muling pinapatakbo rin ng sample CI ang mga ito kapag nagbago ang capture.
- In-update ang capability matrix at ulat ng implementasyon, habang pinananatili ang mga
  paalala tungkol sa naka-host na endpoint ng Foundry at ang obserbasyon noong Disyembre 3.

## Disyembre 4, 2026

### Isara ang mga kakulangan sa produksyon sa buod ng desisyon

- Nagdagdag ng mga praktikal na lab, na bawat isa ay may lokal na fixture at negatibong pagsusuri:
  - [Mga Durable Task](./05-AdvancedTopics/mcp-tasks/README.md): opsyonal,
    mga nakaimbak na handle, `tasks/update` input, layuning magkansela, at isang
    ibang caller na hindi pinayagan.
  - [Patakaran ng gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    pag-route at `Mcp-Param-*` sinusuri ang mga header batay sa body, step-up ng scope,
    at W3C trace context.
  - [Opsyonal na aralin sa enterprise authentication](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    pag-delegate sa user, kredensyal ng client, at palitan ng EMA ID-JAG, na may
    tatlong magkakaibang audience.
  - [Ang discovery ay hindi nangangahulugang pinagkakatiwalaan](./06-CommunityContributions/discover-vs-trust/README.md):
    lokal na `server.json` pagpapatunay, may label na yugto ang mga Beta extension, at may
    opsyonal na aralin sa Skills na naghahambing ng pinagkakatiwalaang skill at binagong skill.
  - [Mag-migrate mula sa peer noong Nobyembre](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    lumang at bagong trace, pagkabigo kapag tahimik ang downgrade, at migration card
    para sa bawat wika. Pinapatakbo ng mga solusyon sa Python, TypeScript, C#, Rust, at Java ang
    parehong naka-freeze na peer gamit ang sarili nilang SDK, at pinatutunayan ng bawat isa na hindi kailanman pinipili ng error sa pahintulot
    ang mas lumang rebisyon.
  - [Dalawang totoong replica](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    at [disenyo ng tool](./08-BestPractices/tool-design/README.md).
- Pinalawak ang mga dati nang aralin:
  - Nagkaroon ang 3.18 ng daloy ng pahintulot para sa URL mode.
  - Nagkaroon ang 3.19 ng deduplication sa antas ng application at wire recorder.
  - Nagsisimula na ngayon ang 5.4 sa mga tahasang argument, resource URI, at awtorisasyon.
  - Pinalitan ang pamagat ng 5.6 ng "Tumawag nang direkta sa isang modelo".
  - Hindi na sinasabi ng mga pangungusap tungkol sa lifecycle sa 3.2 at 3.13 na palaging ang unang
    kahilingan ang ganito.
- Inilipat ang aralin sa stateless core sa Java at Rust, at ang aralin sa maraming round-trip
  sa Java. Pinapatakbo na ngayon ng limang wika ang iisang nakabahaging wire transcript sa
  sample CI.
- Natuklasan na hindi na sinusuri ng `serveStdio` ng TypeScript SDK 2.4.0 ang bersyon ng protocol
  pagkatapos ng unang modernong kahilingan. Nagdaragdag ang TypeScript stateless core sample
  ng may-label na pagsusuri sa bawat kahilingan na nagbabalik ng `-32022`, at ipinapaliwanag ng
  [TypeScript migration card](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  kung bakit.
- In-update ang mga halimbawa at pagsusuri sa C# mula sa `ModelContextProtocol` 2.4.0 tungo sa 2.4.1.
- Nagdagdag ng upstream conformance workflow na naka-pin sa
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Pinapatakbo nito ang server ng aralin 3.17
  batay sa naitalang baseline ng mga kilalang pagkabigo, inaatasan ang fixture
  server na pumasa sa bawat kinakailangang scenario, at inaatasan ang sadyang sirang
  server na mabigo sa mga pagsusuri ng bersyon.
- In-update ang `AGENTS.md`: saklaw na 00–12, may-petsang SDK matrix, at
  pagkakaiba ng mga resulta ng Inspector, package restore, at conformance.
- Nagdagdag ng mga TypeScript port ng
  [lab sa caching](./04-PracticalImplementation/caching/typescript/README.md),
  ng [lab sa patakaran ng gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  at pangunahing kontrata ng
  [opsyonal na aralin sa enterprise authentication](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Pinapatakbo ang bawat isa sa sample CI.
- Nagdagdag ng mga nakuhang trace sa [real-time streaming](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  at [mga sidecar para sa reliability](./08-BestPractices/reliability-sidecars/README.md):
  "magtanong ulit mamaya", "sabihan ako kapag nagbago ang catalog", at "sabihan ako kung kumusta na ang
  kahilingang ito", nang magkatabi at may tig-isang trace ng pagkabigo.
- Nagdagdag ng [capability matrix](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  na tumutukoy sa ebidensiya o sa dahilan ng UNVERIFIED para sa bawat cell ng wika.

### Magdagdag ng mga lab para sa subscription at caching

- Nagdagdag ng [aralin 3.19](./03-GettingStarted/19-subscriptions/README.md) sa
  Python: isang `subscriptions/listen` stream na may resource filter, ang
  kinilalang filter at subscription ID, pag-aalis sa cache kapag `ResourceUpdated`,
  maayos na nagsara ang server, at muling pakikinig na may muling pagkuha dahil hindi muling ipinapadala ang
  mga napalampas na event. Tumatakbo sa CI ang walong SDK test, kabilang ang biglaang transport
  EOF, bagong koneksyon, pagsasaayos ng hindi napapanahong cache, at mga update pagkatapos ng pagbawi.
- Nagdagdag ng [lab sa caching](./04-PracticalImplementation/caching/README.md) sa
  module 4: `ttlMs` at `cacheScope` mga pahiwatig, `use`/`refresh`/`bypass` mga mode ng cache
  at pag-aalis ng stale cursor, pati mga shared store na hinati sa mga partition. Kasama sa mga pribadong cache
  partition ang napatunayang kredensyal at epektibong konteksto ng awtorisasyon,
  hindi lang ang user ID. Saklaw ng mga regression ang pinababang scope, pag-ikot ng token,
  mga pagbabago sa patakaran at pagbabago ng tenant para sa iisang subject.
- Itinama ang message log ng Inspector (halimbawa itong nagsisimula sa discovery, hindi isang
  sapilitang handshake), ang `ping` aralin tungkol sa client at mga tala sa discovery, ang
  mga kinakailangan ng aralin sa seguridad `_meta` at mga item para sa pagpapatibay ng OAuth, pati ang
  pananalita tungkol sa pagbawi ng subscription at mga yugto ng extension sa gabay na 2026-07-28.
  Inililista na ngayon ng mga pinakamahusay na kasanayan ang `task` uri ng resulta mula sa extension na Tasks.

### Ipasa ang mga chunked na kahilingan sa bagong gateway

- Inayos ang TypeScript gateway ng aralin 3.17 na nagbabalik ng HTTP 500 para sa mga wastong chunked
  kahilingan sa pamamagitan ng pag-aalis sa papasok na transfer-encoding header bago ipasa
  ang naka-buffer na body nito. Direktang nagpapadala na ngayon ang mga cross-replica test ng chunked na kahilingan
  sa gateway ng bawat wika, nang walang test recorder.

### Ayusin ang dependency na lumilikha ng proseso sa mga bagong sample

- Itinakda ang bersyon ng transitive dependency ng dalawang bagong TypeScript sample `cross-spawn` sa
  na-verify na upstream release commit na 7.1.0, alinsunod sa mga dati nang sample.
  Inaayos nito ang [command injection sa Windows batch file](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  at [argument injection sa Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  nang hindi binabago ang mga pin na bersyon ng MCP SDK.

### Magdagdag ng mga sample para sa elicitation na maraming round-trip

- Nagdagdag ng [aralin 3.18](./03-GettingStarted/18-multi-round-trip/README.md) sa
  Python, TypeScript, at C#: pagpili ng hindi sensitibong estilo na may tahasang mga pasya ng user
  , protektadong state, mga bagong retry ID, at eksaktong pag-echo ng state.
- Nagdagdag ng mga pagsusuri para sa capability, pagtanggap/pagtanggi/pagkansela, maling input, pakikialam, pag-expire,
  pag-uugnay ng argument sa/caller, at replay gamit ang mga aktuwal na SDK server at
  client. Read-only ang preview; hindi nito ipinapatupad na minsanan lang magamit ang proteksiyon ng state.
- Iniugnay ang mga bagong aralin sa elicitation at tahasang konteksto mula sa
  [tala tungkol sa pagpapalit ng Sampling](./03-GettingStarted/14-sampling/README.md).
  Nananatiling inirerekomendang pamalit sa pagbuo ang mga halimbawa ng direktang provider.

### Magdagdag ng mga modernong stateless na sample

- Nagdagdag ng [aralin 3.17](./03-GettingStarted/17-stateless-core/README.md) sa Python,
  TypeScript, at C#: aktuwal na discovery, hiwalay na metadata ng kahilingan, tahasang
  mga handle ng basket na nakatali sa caller, mga dokumentong nasa allowlist, at dalawang SDK listener
  sa likod ng gateway na gumagamit ng round-robin.
- Nagdagdag ng mga wire at SDK client test para sa pagpapatuloy sa iba’t ibang replica, pagmamay-ari,
  pagkakapare-pareho ng header, mga error sa bersyon, at mga pahiwatig para sa pribadong cache. Gumagamit ang halimbawa ng
  mga loopback na pagkakakilanlan para sa pagtuturo at shared storage na nasa proseso, hindi ng pagpapatotoo
  para sa produksyon o distributed persistence.

### Ayusin ang mga bulnerableng dependency ng dotenv

- In-update ang mga solusyon sa Python model-client at scoped-auth mula sa
  `python-dotenv==1.2.1` patungo sa `1.2.2`, ang unang na-patch na release para sa
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Tungkol ang abiso sa pagsunod sa symlink habang `.env` muling isinusulat ang file; ang mga
  sample na ito ay naglo-load ng mga environment file sa halip na tumawag sa mga apektadong write API.
- Tumutukoy ang dalawa pang alerto tungkol sa dotenv sa mga manifest ng aralin 3.14 na tinanggal sa
  removal layer. Iniulat na ngayon ng GitHub na naayos na ang mga alerto 1602/at 1603 matapos umabot sa default branch ang mga pagtanggal
  hindi manu-manong ni-dismiss ang mga ito.

### Alisin ang mga di-wastong standalone MCP sample

- Inalis ang naiwang Rust client listing: pinalitan ang luma nitong lifecycle at hindi umiiral na
  katabing path ng napapatakbong
  [modernong Rust client](./03-GettingStarted/02-client/solution/rust/README.md).
- Inalis ang standalone na Sampling code ng aralin 3.14, takdang-aralin sa produkto, at
  paulit-ulit na paghahambing sa direktang provider. Hindi na ginagamit ang Sampling kahit
  sa loob ng MRTR; [ang pumalit dito](./03-GettingStarted/14-sampling/README.md)
  ay nagli-link sa mga direktang provider client, direktang pagbuo, at kasalukuyang elicitation.
- Na-update ang navigation at pagiging kasapi ng sample suite. Nananatili sa
  pag-expire, kahilingan/pag-uugnay sa tumawag, at mga pagsusuri sa replay ang isang
  test fixture na para lamang sa elicitation; hindi kailangan ang deprecated na Sampling payload.
- Pinanatili ang [aral na “ano ang nagbago”](./01-CoreConcepts/mcp-2026-07-28.md),
  mga aral sa tahasang konteksto at direktang pagbuo sa Module 05, at ang mga makasaysayang
  entry sa ibaba. Walang binagong bersyon ng SDK at walang idinagdag na bagong sample sa kurikulum.
- Hindi binago ang mga file ng pagsasalin. Nakadokumento sa
  ledger ng migration
  [ang mga eksaktong inalis, pinalitang link, limitasyon sa validation, at mga pinagmulan ng regeneration.](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit ng migration ng mga sample ng MCP 2026-07-28

Sa pag-audit sa bawat sample ayon sa [espesipikasyon ng MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
napag-alamang gumagamit na ang repository ng mga target na SDK, kaya maliit lamang ang migration. Nasa
kumpletong imbentaryo at mga resulta sa
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Server ng mga database lab (`11-MCPServerHandsOnLabs/solution`)** ay hindi na tumatawag sa
  deprecated na helper ng protocol log ng SDK. Nagla-log ang tool ng ulat ng na-sanitize na
  bilang ng row sa stderr sa pamamagitan ng Python `logging` module, dahil deprecated na ang kakayahang Logging
  sa 2026-07-28. In-update ang mga wire test at ang tekstong Ingles ng lab para tumugma rito, at pumapasa na ngayon ang suite kapag itinuturing na mga error ang mga babala ng deprecation.
  at pumapasa na ngayon ang suite kapag itinuturing na mga error ang mga babala ng deprecation.
  at itinuturing na error ang mga babala ng deprecation.
- **TypeScript stdio server (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  inilalarawan na ngayon ng package description ang espesipikasyon ng 2026-07-28 sa halip na 2025-11-25.
  Ginagamit na ng code ang makabagong `serveStdio` entry point.
- Walang binagong bersyon ng SDK; tugma na sa kasalukuyang mga target ang mga dati nang pin na bersyon.

## Disyembre 3, 2026

Nakalista rito ang mga entry para sa petsang ito mula sa pinakabago.

### Saklaw ng Microsoft Foundry Toolbox (mga yugto 1–3)

Pinagsama noong Disyembre 3, 2026 bilang tatlong magkakasunod na PR:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (yugto 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (yugto 2) at
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (yugto 3),
na bawat isa ay nakabatay sa nauna.

- **Ipinaliwanag ang pagkakaiba ng Foundry Toolkit, Toolbox, at MCP bridge** sa aralin 3.7 at
  aralin 5.13. Nagdagdag ng magkakaugnay na entry sa glossary para sa Foundry Toolkit, Foundry
  Toolbox at MCP bridge, kaya umabot sa
  [glossary](./00-Introduction/glossary.md) ang 45 termino (#1335).
- **Nagdagdag ng opsyonal na aralin 3.16,
  [Ano ang Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  na nilagyan ng markang *Opsyonal – kailangan ng cloud*. Inililista nito ang mga tool ng toolbox gamit ang MCP
  Inspector at isang Python client, ipinapaliwanag na `require_approval=always`
  hindi nito hinaharangan ang isang tawag sa endpoint, at may kasamang mga hakbang sa paglilinis. Nasa
  ang mga offline na test `03-GettingStarted/tests/python/test_toolbox.py`; hindi isinagawa ang mga live na run
  laban sa totoong toolbox (#1336).
- **Nagdagdag ng opsyonal na aralin 5.18,
  [Hosted agent na may Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  na nilagyan ng markang *Opsyonal – kailangan ng cloud*, na Python at .NET sample lamang. Bago ang
  anumang tool na nangangailangan ng pag-apruba, nagtatanong ang tumatawag sa user at tinatanggihan ang tawag kapag walang
  makasasagot. Tinatalakay rin ng aralin ang pag-pin ng bersyon, paghahanap ng tool at
  pag-sign in sa ngalan ng user, tinatandaan ang mga feature na Preview, at may kasamang
  mga hakbang sa paglilinis. Tumatakbo sa CI ang mga offline na test ng pag-apruba (pytest para sa Python at isang
  .NET smoke runner); hindi isinagawa ang mga live na run laban sa totoong toolbox
  (#1337).
- **Inilista ang dalawang aralin bilang *Opsyonal – kailangan ng cloud*** sa root README,
  gabay sa pag-aaral, at mga listahan ng aralin sa Module 03 at Module 05. Sinasabi sa bawat listahan na kailangan ng aralin ang
  mga Azure (bayad na resource). Kasama na ngayon sa registry ng validation ng sample
  (`.github/samples.json`) ang Python sample ng aralin 3.16 at ang
  .NET project ng aralin 5.18, at sinusuri ng Dependabot ang mga NuGet package sa ilalim ng
  `05-AdvancedTopics`.
- **Validation ng main branch:** Sa `main` commit `8c13e61`, ang
  [pagpapatakbo ng validation ng sample](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  ay pumasa sa lahat ng 31 trabaho (— isang trabaho sa pagpili at 30 trabaho sa mga sample project). Kasama rito ang
  mga Python test ng Module 03, na sumasaklaw sa aralin 3.16, at ang mga trabaho para sa Python at .NET ng 5.18. Ang
  pagpapatakbo ng
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  ay pumasa sa pagsusuri ng lahat ng anim na wika. Kinansela ang mga pagpapatakbo ng validation ng sample para sa dalawang naunang merge commit dahil kinakansela ng workflow ang kasalukuyang tumatakbong proseso kapag may mas bagong push. Offline na tumatakbo ang mga test ng sample; walang gumamit ng live na
  toolbox, Azure resource, o naka-deploy na modelo.
  Hindi pa nasusubukan sa
  kursong ito ang pagiging tugma sa Toolbox ng MCP. Isinara ang tracking issue,
- kaugnayan ng Toolbox sa MCP `2026-07-28` sa
  isyu sa pagsubaybay
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), na
  may tala na isinasagawa ang karagdagang validation kasama ang koponan ng Toolbox. Walang nakatalang resulta ng pagsusuri sa pagiging tugma rito.
  Walang nakatalang resulta ng pagsusuri sa pagiging tugma rito.
- Kailangang awtomatikong muling isalin ang mga pagbabago sa pinagmulang tekstong Ingles, kasama ang mga bagong
  README ng aralin at sample. Hindi binago ang mga nabuong salin at isinaling larawan.
  at isinaling larawan.

### Paglalakbay sa pag-aaral para sa baguhan at kasalukuyang katayuan

Pinagsama sa mga PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
hanggang [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), tig-isang
PR para sa bawat bahagi. Kadalasan ay pagbabago ito sa dokumentasyon, ngunit binago rin ng apat na PR ang
code, notebook, o test na nakalista sa ibaba (na nakalista sa ibaba).

- **Muling itinakda ang pokus ng root README** sa mabilisang pagsisimula, mga layunin sa pag-aaral, limang-yugtong
  paglalakbay sa pag-aaral, mga pagtatantiya sa antas at oras, at mahahalagang paunang kaalaman.
  Inilipat ang materyal tungkol sa katayuan ng mga maintainer mula sa teksto para sa mag-aaral papunta sa changelog na ito at sa
  ulat ng remediation [ulat ng remediation](./REMEDIATION_REPORT.md).
- **Nagdagdag ng glossary** na may 42 pangunahing termino sa
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) at in-update ang
  ang [gabay sa pag-aaral](./study_guide.md) na may mga landas sa pag-aaral, kabilang ang
  mabilisang landas (00, 01, 03.01, 03.02, 03.13, saka 02) kasama ang mga pagtatantiya sa oras.
- **Binago ang lahat ng 13 module (00-12)** para sa mga baguhan, na may mas malinaw na mga layunin,
  paunang kinakailangan, at susunod na hakbang. Inililista sa PR ng bawat module ang mga binagong pinagmulan sa Ingles.
  pinagmulan.
- **Binago ang code at mga test kasabay ng mga aralin:**
  - Kailangan na ngayon ng pag-apruba ang mga tawag sa tool na iminungkahi ng modelo sa mga solusyon ng LLM client para sa lahat ng limang wika, at nilalagyan ng label ng aralin sa MCP Apps ang mga kontrol nito
    at nilalagyan ng label ng aralin sa MCP Apps ang mga kontrol nito
    (#1332).
  - Hinahawakan ng solusyon sa simple-auth na TypeScript ang mga token file sa isang nakalaang
    module at may mga test para sa token (#1332).
  - Nagdagdag ng Python test para sa calculator
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) at isang
    test ng dokumento sa database lab
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Binago ang dalawang notebook ng Module 05 (#1323) at in-update ang registry ng validation ng sample
    registry (`.github/samples.json`) at ang mga test nito (#1332).
- **Validation ng main branch:** Sa `main` commit `5fea3b7`, ang
  [pagpapatakbo ng validation ng sample](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  ay pumasa sa lahat ng 29 trabaho (— isang trabaho sa pagpili at 28 trabaho sa mga sample project), at ang
  [pagpapatakbo ng CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  ay pumasa sa pagsusuri ng lahat ng anim na wika. Para lamang sa mga workflow na iyon ang mga bilang na ito.
  Hindi patunay ang mga ito na gumagana ang bawat snippet ng aralin, at hindi saklaw ng mga ito ang mga live provider, graphical tool, o pantulong na teknolohiya,
  privacy ng token file sa Windows,
  o pagsasara ng anumang alerto sa seguridad.
- Kailangang awtomatikong muling isalin ang mga pagbabago sa pinagmulang tekstong Ingles. Wala pang naisamang pagbabago sa pagsasalin mula Disyembre 2, kaya maaaring hindi pa napapanahon ang mga isinaling kopya kumpara sa mga update na ito. Hindi binago ang mga nabuong salin at isinaling larawan.
  mula Disyembre 2, kaya maaaring hindi pa napapanahon ang mga isinaling kopya kumpara sa mga update na ito.
  Hindi binago ang mga nabuong salin at isinaling larawan.

### Migration sa MCP 2026-07-28, saklaw ng CI, at mga update sa dependency

Pinagsama noong Disyembre 3, 2026 sa mga PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) hanggang
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Inilipat sa bagong bersyon ang mga aralin at sample ng unang partido sa mga module 00-12** sa MCP
  `2026-07-28`: mga stateless request, `server/discover`metadata ng request,
  `resultType`at binagong gabay sa awtorisasyon at seguridad. Mga PR ng module:
  Mga PR ng module: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11), at
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Pinalitan ang mga lumang halimbawa o yaong hindi suportado** (mga inimbentong API, lumang
  backchannel, at mga estadistika at pahayag sa pagsunod na hindi suportado) ng
  mga kasalukuyang halimbawang maaaring patakbuhin.
- **Pinagsama ang mga update sa dependency na para sa partikular na module** para sa mga module 02, 03, 04, at
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282), at
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). Pinapalitan ng
  kumpletong migration ng Module 04 sa #1301 ang pinakamaliit na update sa #1282.
- **Nagdagdag ng validation ng sample at saklaw ng update** sa
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): isang
  registry ng sample, native validation na sinasala ayon sa path, pagtuklas ng manifest, at
  saklaw ng Dependabot. Idinagdag din nito ang [ulat ng remediation](./REMEDIATION_REPORT.md).
  Itinuturing na bagsak ang nawawalang command, exit code na hindi zero, at walang natuklasang test sa halip na laktawan ang mga ito.
  sa halip na laktawan ang mga ito.
- **Pinagsama ang mga update sa mga makasaysayang dokumento** sa
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Pinagsama ang mga regular na update sa dependency:** `@modelcontextprotocol/node` 2.1.0 sa
  CIMD/sample ng DCR auth (#1304), Spring Boot starter parent 4.2.0 (#1313),
  at pydantic, httpx, at python-dotenv (#1314 hanggang #1317).
- Hindi nagpapatunay ang mga pinagsamang patch na naisara na ang mga alerto sa seguridad ng GitHub.
  Dapat kumpirmahin ng mga maintainer ang mga katayuan ng alerto, pag-scan ng lihim, at mga epektibong setting ng CodeQL gamit ang awtorisadong access sa tab na Security. Hindi isinama ang mga detalye sa pampublikong
  file na ito.
  pampublikong file na ito.

### Makasaysayang baseline at navigation sa remediation

- Nilagyan ng markang [ulat ng audit](./AUDIT_REPORT.md) bilang makasaysayang baseline noong Disyembre 2
  nang hindi binabago ang orihinal nitong mga bilang o resulta ng sample.
- Nagdagdag ng link sa [ulat ng remediation](./REMEDIATION_REPORT.md) para sa mga sumunod na
  pagbabago, kasalukuyang saklaw ng beripikasyon, at natitirang hadlang. Pinagsama ang kasamang dokumentong ito sa
  kasamang ito sa
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Nilinaw ang mga responsibilidad ng host, client, server, at modelo sa root README at gabay sa pag-aaral. Hindi sapat ang mga bersyon ng SDK lamang upang patunayan ang pagsunod.
  Hindi sapat ang mga bersyon ng SDK lamang upang patunayan ang pagsunod.
- Itinala bilang makasaysayan ang snapshot ng mga alerto ng Dependabot na may pagination noong unang bahagi ng Disyembre 3 (185
  — mga ibinalik na tala, na ang isa ay naayos na) at hindi bilang kasalukuyang
  katayuan ng alerto. Hindi nangangahulugang aktuwal nang naisara ang mga bukas na patch; hindi pa rin nabeberipika ang mga setting ng pag-scan ng lihim at seguridad na hindi ma-access.
  at seguridad na hindi ma-access ay nananatiling hindi nabeberipika.

## Disyembre 2, 2026

### Audit ng validation at mga paglilinaw sa protocol

- Nagdagdag ng may petsang [ulat ng audit](./AUDIT_REPORT.md) na may baseline mula sa opisyal na sanggunian,
  imbentaryo ng sample, naobserbahang resulta ng command, mga puwang sa saklaw, at
  mga susunod na gawaing inayos ayon sa prayoridad. Bahagyang audit ito, hindi sertipikasyon ng seguridad
  o pahayag na gumagana ang bawat sample.
- Itinama ang `2026-07-28` halimbawa ng MRTR, mga kinakailangang field ng resulta at cache,
  pag-aalis ng transport, mga kinakailangan sa pagtuklas, at pagsusuri sa issuer ng tugon sa awtorisasyon. Nilinaw ang proteksiyon sa integridad at pag-uugnay sa tumawag para sa ibinalik na state.
  Nilinaw ang proteksiyon sa integridad at pag-uugnay sa tumawag para sa ibinalik na state.
- Ipinagkaiba ang mga halimbawang SDK na sadyang pinanatili mula sa legacy at ang availability ng kasalukuyang SDK, at itinama ang mga label ng Tasks at SSE sa gabay sa pag-aaral.
  at itinama ang mga label ng Tasks at SSE sa gabay sa pag-aaral.
- Inihanda ang magkakahiwalay na pag-aayos para sa mga dependency at calculator na saklaw ng module; ang kanilang
  pag-verify at katayuan ng pagsasama ay nakatala sa ulat ng audit at, para sa
  mas huling migration, sa [ulat ng remediation](./REMEDIATION_REPORT.md).
- Naisama rin noong Disyembre 2: sinusunod na ngayon ng Python client ang pagination ng katalogo ng tool
  pagination ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  naayos ang mga sirang link ng resource para sa advanced security
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), iniayon ang mga halimbawa sa Python
  sa mga sinusuportahang bersyon ng MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), at
  naisama ang mga regular na update ng dependency (#1257 hanggang #1269 at #1273 hanggang
  #1276).
- Kailangang awtomatikong isalin muli ang mga pagbabago sa pinagmulang English. Hindi binago ang mga nabuong salin
  at ang mga isinaling larawan.

## Setyembre 9, 2026

### Panghuling Pag-ayon sa Espesipikasyon ng MCP 2026-07-28

In-update ang kurikulum sa English mula sa gabay ng release candidate at `2025-11-25`
baseline tungo sa pinal na `2026-07-28` espesipikasyon.

- **In-update**: ang mga sanggunian sa kasalukuyang bersyon, mga link sa espesipikasyon, gabay sa mga stateless
  request, `server/discover`mga header ng Streamable HTTP, at lifecycle ng extension na Tasks sa 38 English na dokumentasyon.
  sa 38 English na file ng dokumentasyon.
- **Itinama**: Gumagamit na ngayon ang Elicitation ng `elicitation/create`, at gumagamit ang Sampling ng
  `sampling/createMessage`, habang `InputRequiredResult.resultType` ay gumagamit ng
  `"input_required"`.
- **Pinalitan**: ang hindi tumpak na aralin tungkol sa estado ng pag-uusap ng Root Context ng
  aralin sa Roots na tumpak sa protocol, na tumatalakay sa mga pahiwatig ng filesystem para sa impormasyon, sa
  kasalukuyang daloy na may maraming round trip, mga hangganan ng seguridad, at mga opsyon sa migration.
- **Nilinaw**: na laos na ang Roots, Sampling, Logging, at Dynamic Client Registration
  sa `2026-07-28`, kasama ang mga inirerekomendang pamalit at pinakamaagang
  petsa ng pag-aalis na nakadokumento.
- **Nilagyan ng label**: ang mga sample na umaasa pa rin sa MCP `2025-11-25`, HTTP+SSE,
  mga handshake sa initialization, o mga protocol session; pinanatili ang mga ito bilang mga halimbawang legacy
  para sa compatibility sa halip na ipakita bilang mga kasalukuyang implementasyon.
- **Gabay sa seguridad**: In-update ang mga hiwalay na gabay sa seguridad upang gumamit ng
  awtorisasyon sa bawat request at tahasang mga handle ng estado ng application sa halip na
  mga tinanggal na protocol session ID. Mas pinipili na ngayon ang Client ID Metadata Documents bilang
  paraan ng pagrerehistro; nakadokumento ang DCR bilang para lamang sa compatibility.
- **Mga pantulong na materyal**: In-update ang gabay sa pag-aaral, checklist para sa mga contributor,
  pag-aaral ng kaso ng Publora, at pag-aaral ng kaso ng APIM. Inirerekomenda na ngayon ng walkthrough ng APIM ang
  kasalukuyang endpoint na Streamable HTTP nito `/mcp` sa halip na ang laos na `/sse`.
- **Mga kanonikong link**: Pinalitan ang mga hindi na ginagamit at draft na URL ng espesipikasyon sa English
  source Markdown ng mga link na may bersyon, habang pinananatili ang tahasang `2026-07-28` mga link
  sa mga legacy na bersyon kung nakatali pa rin ang isang sample sa mas lumang tooling.
- **Matatag na mga filename**: Pinalitan ang pangalan ng gabay sa pinal na espesipikasyon at ng dalawang gabay sa seguridad upang alisin ang mga suffix na release-candidate at taon, saka in-update ang lahat ng English
  hyperlink upang ituro sa kanilang matatag na path.
  New authorization sample
- **Bagong sample ng awtorisasyon**: Nagdagdag ng nasubok na
  [MCP resource server na nakasulat sa TypeScript `2026-07-28` resource server](./02-Security/samples/cimd-dcr-auth/README.md)
  na naghahambing sa mas pinipiling Client ID Metadata Documents at sa laos na fallback na Dynamic Client Registration. Kasama sa sample ang RFC 9728 discovery, pagpapatunay ng JWKS, saklaw para sa bawat tool, labindalawang pagsubok, at walkthrough ng pag-setup ng Auth0.
  pagpapatunay ng JWKS, saklaw para sa bawat tool, labindalawang pagsubok, at walkthrough ng pag-setup ng Auth0.
  at walkthrough ng pag-setup ng Auth0.
- **Saklaw ng pagsasalin**: Mga source file lang sa English ang binago; nanatiling hindi nagalaw ang mga nabuong
  salin at isinaling larawan dahil awtomatiko ang pagsasalin sa mga ito.

## Hulyo 29, 2026

### Bagong Kasamang Aralin sa Module 08: Mga Reliability Sidecar at Ligtas na Muling Pagsubok

Nagdagdag ng kasamang aralin na walang itinatangi na vendor para sa mga MCP tool na lumilikha ng mga epekto sa totoong mundo, na iniayon sa pinal na
at iniayon sa pinal na `2026-07-28` espesipikasyon.

- **Bago**: Ang [kasamang aralin tungkol sa reliability sidecar][reliability-sidecar]
  ay gumagamit ng isang kuwento tungkol sa support ticket, dalawang Mermaid diagram, at daloy ng pagpapasya sa muling pagsubok
  upang ipaliwanag ang mga matatag na operation key, atomic na pagtanggap sa mga duplicate,
  reconciliation, ebidensiya, at hangganan ng extension na Tasks.
- **Bago**: Gumagamit ang pagsasanay sa pag-inject ng failure gamit ang karaniwang library ng Python at SQLite
  ng magkahiwalay na store ng operasyon at ticket upang ipakita ang pagkawala ng tugon
  pagkatapos maitala ang panlabas na epekto. Sinasaklaw ng anim na deterministikong pagsubok ang walang proteksiyong pagdoble,
  may bantay na pagbawi sa pag-restart, mga salungatan sa payload, naka-cache na resulta,
  mga aktibong claim, at sabayang pagtanggap sa duplicate.
- **In-update**: Iniuugnay na ngayon ng Module 08 ang kasamang aralin, tinutukoy ang
  pinal na `2026-07-28` stateless na modelo ng request, ipinag-iiba ang observability ng OpenTelemetry
  mula sa laos na feature ng MCP na logging, at nililimitahan ang
  pangkalahatang halimbawa ng muling pagsubok sa mga operasyong read-only.
- **Opsyonal**: Itinatapat ng aralin ang mga konseptong magagamit sa iba't ibang sistema sa isang naka-tag na implementasyon ng komunidad
  nang hindi isinasama sa pagsasanay ang naka-host na serbisyo o isang network call
  bilang bahagi nito.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## Hulyo 2, 2026

### Bagong Aralin: Release Candidate ng Espesipikasyon ng MCP 2026-07-28

Nagdagdag ng saklaw tungkol sa nalalapit na `2026-07-28` release candidate ng espesipikasyon ng MCP (na inanunsyo noong Mayo 21, 2026; nakatakda ang pinal na release sa Hulyo 28, 2026), na binuod mula sa [opisyal na post ng anunsiyo](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Nananatili ang **Espesipikasyon ng MCP 2025-11-25** bilang baseline ng kurikulum hanggang mailabas ang bagong bersyon, kaya inilalahad ito bilang gabay para sa hinaharap at hindi bilang muling pagsulat ng mga kasalukuyang aralin.

- **Bago**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — isang buong aralin tungkol sa stateless na ubod ng protocol (pag-aalis sa `initialize` handshake at `Mcp-Session-Id`), sa bagong `Mcp-Method`/`Mcp-Name` mga header ng routing, `ttlMs`/`cacheScope` metadata ng caching, W3C Trace Context sa `_meta`, pormal na framework ng Extensions (MCP Apps at sa bagong extension na Tasks), anim na SEP para sa pagpapahigpit ng awtorisasyon, pagde-deprecate sa Roots/Sampling/Logging, at paglipat sa buong JSON Schema 2020-12 para sa mga schema ng tool.
- **In-update** kasama ang mga paunang pagtukoy sa hinaharap na nagli-link sa bagong aralin:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): tala tungkol sa bersyon ng protocol, mga seksyon para sa Sampling/Roots/Logging/Tasks, at seksyong "Ano ang susunod"
  - [02-Security/README.md](./02-Security/README.md): paunang pagtukoy sa pagpapahigpit ng awtorisasyon
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): paunang pagtukoy sa stateless na transport
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): paunang pagtukoy sa pag-deprecate sa Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): paunang pagtukoy sa pag-deprecate sa Logging at sa extension na Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): paunang pagtukoy sa stateless na/session routing
  - [README.md](./README.md): tala na "Pagsilip sa hinaharap" sa seksyon ng espesipikasyon at bagong `1.1` entry sa talahanayan ng mga module ng kurikulum
  - [study_guide.md](./study_guide.md): paunang bullet tungkol sa hinaharap sa pangkalahatang-ideya ng Core Concepts at may petsang tala sa addendum
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): paunang pagtukoy tungkol sa `mcp-session-id` transport map bago ang stateless na modelo ng request
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): paunang pagtukoy sa pangkalahatang-ideya ng module tungkol sa Root Contexts/pag-deprecate sa Sampling at sa extension na Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): paunang pagtukoy sa pagpapahigpit ng awtorisasyon

## Hunyo 24, 2026

### Bagong Aralin: Paggamit ng MCP sa Copilot app

- [Seksyon ng Tooling](./12-tooling/README.md) Nagdagdag ng seksyon ng tooling.
- [MCP sa Copilot app](./12-tooling/01-copilot-app/README.md)

## Hunyo 16, 2026

### Pag-ayon sa Espesipikasyon ng MCP at Pagpapatunay ng mga Sample

Sinuri ang kurikulum batay sa kasalukuyang **Espesipikasyon ng MCP 2025-11-25** at sa pinakabagong opisyal na SDK, saka itinama ang natitirang mga lumang sanggunian sa espesipikasyon at kinumpirmang nagbu-build at tumatakbo pa rin ang mga pangunahing sample.

#### Mga Pagwawasto sa Bersyon ng Espesipikasyon (2025-06-18 / 2025-03-26 → 2025-11-25)

In-update ang nilalamang English kung saan sinasabi pa rin na mas lumang rebisyon ng espesipikasyon ang *kasalukuyang/pinakabagong* pamantayan, at itinuro muli ang mga link sa kanonikong `modelcontextprotocol.io` path ng espesipikasyon:
- **05-AdvancedTopics/mcp-security/README.md**: In-update ang banner na "Kasalukuyang Pamantayan", pambungad, pamagat ng mga pangunahing prinsipyo ng seguridad, pamagat ng mga kinakailangang mandatoryo, seksyon ng Microsoft Entra ID, mga link sa Mga Sanggunian at Resource, at panghuling paunawa sa seguridad (8 sanggunian) sa 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: In-update ang link ng espesipikasyon sa Karagdagang Resource at ang banner na "Kasalukuyang Pamantayan" sa 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Pinalitan ang laos na `2025-03-26` link ng security-and-trust ng kasalukuyang pahina ng pinakamahuhusay na gawi sa seguridad na 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: In-update ang link sa opisyal na dokumentasyon ng sampling sa 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: In-update ang sanggunian sa kasalukuyang espesipikasyon ng MCP na nasa pangkasalukuyang panahunan at ang link sa espesipikasyon sa Karagdagang Resource sa 2025-11-25 (Pinanatili ang mga makasaysayang tala tungkol sa pag-deprecate sa SSE para sa katumpakan)

#### Pagpapatunay ng mga Sample Gamit ang Kasalukuyang SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` nalutas `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` pumasa nang walang error sa type — nananatiling wasto ang mga umiiral na `McpServer`/`StdioServerTransport` API
- **Python (03-GettingStarted/01-first-server/solution/python)**: Napatunayan sa isang hiwalay na kapaligiran `.venv` gamit ang `mcp[cli]` (1.27.2); `py_compile` pumasa at `FastMCP.list_tools()` tamang ibinalik ang `add` at `subtract` mga tool
- Kinumpirmang lahat ng sample `@modelcontextprotocol/sdk` na saklaw ng bersyon (`>=1.26.0` / `^1.26.0` / `^1.27.0`) ay maayos na nalulutas sa kasalukuyang `1.29.0` nang walang mga pagbabagong sumisira sa API

#### Pag-ayon ng mga Nakatakdang Bersyon ng Dependency (pagsasara sa mga agwat ng bersyon)

Itinaas ang mga lumang SDK pin upang masubaybayan ng bawat sample ang kasalukuyang release ng MCP, alinsunod sa kumbensiyon sa buong repo:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Itinaas `@modelcontextprotocol/sdk` mula sa `^1.8.0` → `>=1.26.0` at in-update ang lumang `"updated for MCP 2025-06-18"` paglalarawan ng package sa `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** at **lab4/code/github_mcp_server/pyproject.toml**: Itinaas ang eksaktong pin `mcp==1.23.0` → `mcp>=1.26.0`; muling binuo ang parehong `uv.lock` file (`uv lock`) upang malutas ng mga lockfile ang kasalukuyang `mcp 1.27.2` at manatiling nakaayon sa mga manifest

#### Pagsusuri sa mga Kak gaps ng Kurikulum — Saklaw ng mga Pinakabagong Feature ng Espesipikasyon

Napatunayang saklaw na ng kurikulum ang lahat ng primitive na ipinakilala/at pinalawak sa MCP 2025-11-25, kaya wala nang kakulangan sa nilalaman:
- **Sampling**: Aralin 03-GettingStarted/14-sampling at 05-AdvancedTopics/mcp-sampling
- **Elicitation (kasama ang URL mode)**: Nakadokumento sa 01-CoreConcepts at 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Nakadokumento sa 00-Introduction, 01-CoreConcepts, at 05-AdvancedTopics/mcp-root-contexts
- **Tasks (mga operasyong eksperimental at matagal tumakbo)**: Nakadokumento sa 01-CoreConcepts at 05-AdvancedTopics/mcp-protocol-features
- **Mga Anotasyon ng Tool** (`readOnlyHint` / `destructiveHint`): Nakadokumento sa 01-CoreConcepts at 05-AdvancedTopics/mcp-protocol-features

### Pagpapahigpit ng Seguridad at Pag-aayos sa mga Kahinaan ng Dependency

Nagsagawa ng buong pagsusuri sa seguridad sa bawat manifest ng dependency at source code ng mga sample, saka inayos ang lahat ng naiulat na payo sa seguridad ng npm at isang isyu sa antas ng code. Pagkatapos ng pag-aayos, `npm audit` iniulat ng mga **0 kahinaan** sa bawat direktoryong na-audit.

#### Mga Kahinaan sa Dependency ng npm (transitibo) — Inayos

In-audit ang lahat ng 15 na-commit na `package-lock.json` file. Limitado sa mga transitibong dependency na hinihila ng MCP Inspector dev tool, OpenAI client, at MCP SDK ang mga kahinaan; nalutas na ang lahat nang hindi sinisira ang mga sample:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** at **lab3/code/weather_mcp/inspector**: Itinaas `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), na nag-alis sa naka-bundle na `ajv`, `brace-expansion`, `diff`, `path-to-regexp` at `ws` entry sa npm `overrides` na nagpipilit gamitin ang na-patch na `shell-quote@1.8.4` upang alisin ang natitirang kritikal na advisory na dala ng `concurrently`; muling ginawa ang parehong lockfile (0 na kahinaan na ngayon)
- **03-GettingStarted/samples/typescript**: `npm audit fix` na-update ang transitive dependency `qs` (katamtaman) sa isang patched na release
- **03-GettingStarted/samples/javascript**: `npm audit fix` na-update ang transitive dependency `hono` (katamtaman) sa isang patched na release
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` na-update ang transitive dependency `form-data` (mataas) sa isang patched na release
- **03-GettingStarted/11-simple-auth/solution/typescript**: Ginawa ang nawawalang `package-lock.json` upang maging reproducible at auditable ang proyekto (0 na kahinaan)

#### Pag-aayos sa Seguridad sa Antas ng Code (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Inalis ang `shell=True` mula sa `open_in_vscode` tool. Pinahintulutan ng dating `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` na mabigyang-kahulugan ng `cmd.exe` (ang mga shell metacharacter sa path ng folder, na lumikha ng panganib ng command injection). Inilulunsad na nito ngayon ang nalutas na `Code.exe` nang direkta, kasama ang folder bilang argumento — walang shell — na kapantay ang paggana at ligtas

#### Pag-audit sa mga Dependency ng Python

- Inaudit ang lahat ng hanay ng Python requirements gamit ang `pip-audit`. `05-AdvancedTopics` at `03-GettingStarted/samples/python` iniulat na **walang kilalang kahinaan** (ang kanilang `mcp` / `httpx` / `pydantic` / `python-dotenv` mga range ay tumutukoy sa mga kasalukuyang patched na release)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` natukoy ang transitive dependency na **`werkzeug` 3.1.1** may tatlong advisory tungkol sa DoS gamit ang mga pangalan ng Windows device — `safe_join` kaugnay ng DoS gamit ang mga pangalan ng Windows device — `CVE-2025-66221`, `CVE-2026-21860`, at `CVE-2026-27199` (naayos ang lahat sa 3.1.6). Nagdagdag ng tahasang security pin `werkzeug>=3.1.6` upang matukoy ang patched na release; tiniyak na maayos na nireresolba ang constraint gamit ang `chainlit` / `mcp` / `semantic-kernel` stack

### Pagpapalit ng Pangalan ng Produkto

In-update ang lahat ng nilalaman ng kurikulum upang ipakita ang pagpapalit ng pangalan ng produkto ng Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: In-update ang link sa komunidad ng Discord
- **AGENTS.md**: In-update ang pagtukoy sa Discord server
- **README.md**: In-update ang mga pagtukoy sa ecosystem ng teknolohiya
- **study_guide.md**: In-update ang mga pagtukoy sa case study
- **05-AdvancedTopics/README.md**: In-update ang pamagat at paglalarawan ng Module 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: In-update ang heading ng seksyon at paglalarawan
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: In-update ang buong pamagat at nilalaman ng module
- **05-AdvancedTopics/mcp-security-entra/README.md**: In-update ang link na cross-reference
- **07-LessonsfromEarlyAdoption/README.md**: In-update ang mga pagtukoy sa case study
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: In-update ang heading, mga badge, at kakayahan ng Seksyon 9
- **08-BestPractices/README.md**: In-update ang link sa komunidad ng Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: In-update ang pagtukoy sa channel ng Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: In-update ang pagtukoy sa deployment ng modelo
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: In-update ang talahanayan ng mga AI Service
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: In-update ang mga pagtukoy sa resource

#### AI Toolkit / AITK → Microsoft Foundry Toolkit Extension for VS Code
- **README.md**: In-update ang mga pangunahing pagtukoy sa kurikulum
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: In-update ang pamagat ng module, pangkalahatang-ideya, at lahat ng heading ng module
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: In-update ang pamagat, mga layunin sa pagkatuto, mga tagubilin sa pag-setup, at mga resource
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: In-update ang pamagat, mga layunin sa pagkatuto, talahanayan ng mga MCP host, at mga cross-reference
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: In-update ang pamagat, mga badge, mga paunang kailangan, at mga resource
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: In-update ang mga pagtukoy sa Agent Builder at link ng feedback
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: In-update ang mga paunang kailangan at pagtukoy sa extension

---

## Abril 11, 2026

### Bagong Aralin, Mga Pag-aayos sa Dokumentasyon, at Mga Update sa Dependency

#### Nagdagdag ng Bagong Nilalaman sa Kurikulum

**Module 05 - Mga Advanced na Paksa**
- **Aralin 5.17: Adversarial na Pangangatwiran ng Maramihang Agent gamit ang MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Bagong komprehensibong gabay na tumatalakay sa adversarial debate pattern para sa mga multi-agent system
  - Diagram ng arkitektura sa Mermaid: dalawang agent → pinagsasaluhang MCP server → transcript ng debate → hukom → hatol
  - Pinagsasaluhang MCP tool server (`web_search` + `run_python`) na ipinatupad sa Python at TypeScript
  - Magkasalungat na system prompt (PANIG SA / PANIG LABAN / Hukom) na may tahasang mga kinakailangan sa paggamit ng tool
  - Orkestrador ng debate sa Python, TypeScript, at C# na namamahala ng mga round at nagdidirekta ng mga argumento
  - MCP `ClientSession` pagkakabit para sa orkestrador sa mga aktuwal na tawag sa tool
  - Talahanayan ng mga use case (pagtukoy ng hallucination, pagmomodelo ng banta, pagsusuri ng disenyo ng API, pagpapatunay ng katotohanan, pagpili ng teknolohiya)
  - Mga konsiderasyon sa seguridad: sandbox na pagpapatupad, pagpapatunay ng mga tawag sa tool, paglilimita sa rate, pag-log ng audit
  - Nakabalangkas na pagsasanay na may tatlong praktikal na sitwasyon (pagsusuri ng code, pagpapasya sa arkitektura, pagmo-moderate ng nilalaman)

#### Mga Pag-aayos sa Dokumentasyon

**Module 03 - Pagsisimula**
- **05-stdio-server/README.md**: Inayos ang hindi kumpletong halimbawa ng TypeScript stdio server — idinagdag ang nawawalang paglikha ng transport (`new StdioServerTransport()`) at `server.connect(transport)` tawag upang tumugma sa mga halimbawa sa Python at .NET sa parehong seksyon
- **14-sampling/README.md**: Inayos ang typo — itinama ang `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Mga Update sa Kurikulum

**Pangunahing README.md**
- Idinagdag ang entry na 5.17 (Adversarial na Pangangatwiran ng Maramihang Agent gamit ang MCP) sa talahanayan ng kurikulum, kasama ang direktang link sa bagong aralin

**05-AdvancedTopics/README.md**
- Idinagdag ang hilera ng Aralin 5.17 sa talahanayan ng mga aralin

**study_guide.md**
- Idinagdag ang paksa ng Adversarial na Pangangatwiran ng Maramihang Agent sa mind map at paglalarawang teksto ng Advanced Topics

#### Mga Pag-aayos sa Code at Seguridad

**Module 05 - Mga Adversarial Agent (`mcp-adversarial-agents`)**
- **Pag-aayos sa seguridad — command injection**: Pinalitan ang `execSync` interpolation ng shell ng `execFile` + `promisify` sa TypeScript `run_python` tool, upang maalis ang panganib ng command injection (Ipinapasa na ngayon ang code na kontrolado ng LLM bilang literal na elemento ng argv nang hindi gumagamit ng shell)
- **Pagkakabit ng MCP tool loop**: In-update ang Python debate orchestrator upang gumamit ng `AsyncAnthropic` client (sa halip na blocking na synchronous na `Anthropic`), magpasa ng aktibong `ClientSession` nang direkta sa bawat turn ng agent, kumuha ng mga depinisyon ng tool sa pamamagitan ng `session.list_tools()` sa bawat turn, at magpadala ng mga `tool_use` block sa pamamagitan ng `session.call_tool()` sa isang loop hanggang maglabas ang modelo ng pinal na tugon na teksto

#### Mga Update sa Dependency

- Itinaas ang `hono` sa 4.12.12 sa maraming package (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Itinaas ang `@hono/node-server` mula 1.19.11 tungo sa 1.19.13 sa mga TypeScript package
- Itinaas ang `cryptography` mula 46.0.5 tungo sa 46.0.7 sa mga Python package (mga lab 3 at 4 ng 10-StreamliningAIWorkflows)
- Itinaas ang `lodash` mula 4.17.23 tungo sa 4.18.1 sa inspector ng 10-StreamliningAIWorkflows

#### Mga Pagsasalin

- Isinabay ang mga pagsasalin para sa mahigit 48 wika sa pinakabagong mga pagbabago sa source (update sa i18n)

---

## Pebrero 5, 2026

### Pagpapatunay sa Buong Repository at Mga Pagpapahusay sa Nabigasyon

#### Nagdagdag ng Bagong Nilalaman sa Kurikulum

**Module 03 - Pagsisimula**
- **12-mcp-hosts/README.md**: Bagong komprehensibong gabay sa pag-set up ng mga MCP host
  - Mga halimbawa ng configuration para sa Claude Desktop, VS Code, Cursor, Cline, Windsurf
  - Mga template ng JSON configuration para sa lahat ng pangunahing host
  - Talahanayan ng paghahambing ng mga uri ng transport (stdio, SSE/HTTP, WebSocket)
  - Pag-troubleshoot ng mga karaniwang isyu sa koneksyon
  - Mga pinakamahuhusay na kasanayan sa seguridad para sa configuration ng host

- **13-mcp-inspector/README.md**: Bagong gabay sa pag-debug para sa MCP Inspector
  - Mga paraan ng pag-install (npx, npm global, mula sa source)
  - Pagkonekta sa mga server gamit ang stdio at HTTP/SSE
  - Pagsubok sa mga workflow ng tool, resource, at prompt
  - Integrasyon ng VS Code sa MCP Inspector
  - Mga karaniwang sitwasyon sa pag-debug at mga solusyon

**Module 04 - Praktikal na Pagpapatupad**
- **pagination/README.md**: Bagong gabay sa pagpapatupad ng pagination
  - Mga pattern ng pagination na batay sa cursor sa Python, TypeScript, Java
  - Pangangasiwa ng pagination sa panig ng client
  - Mga estratehiya sa pagdidisenyo ng cursor (opaque kumpara sa structured)
  - Mga rekomendasyon sa pag-optimize ng performance

**Module 05 - Mga Advanced na Paksa**
- **mcp-protocol-features/README.md**: Bagong malalimang pagtalakay sa mga feature ng protocol
  - Pagpapatupad ng mga notification ng progreso
  - Mga pattern sa pagkansela ng request
  - Mga resource template na may mga pattern ng URI
  - Pamamahala sa lifecycle ng server
  - Pagkontrol sa antas ng pag-log
  - Mga pattern sa paghawak ng error gamit ang mga JSON-RPC code

#### Mga Pag-aayos sa Nabigasyon (mahigit 24 na file ang na-update)

**Mga Pangunahing README ng Module**
 May mga link na ngayon kapwa sa unang aralin AT sa susunod na module

**Mga Pangalawang File ng 02-Security**
- May nabigasyon na ngayong "Ano ang Susunod" ang lahat ng 5 karagdagang dokumento sa seguridad:

**Mga File ng 09-CaseStudy**
- May sunod-sunod na nabigasyon na ngayon ang lahat ng file ng case study:

**Mga Lab ng 10-StreamliningAI**
Idinagdag ang seksyong Ano ang Susunod sa pangkalahatang-ideya ng Module 10 at sa Module 11

#### Mga Pag-aayos sa Code at Nilalaman

**Mga Update sa SDK at Dependency**
Inayos ang walang laman na bersyon ng openai; ginawa itong `^4.95.0`
In-update ang SDK mula `^1.8.0` tungo sa `>=1.26.0`
In-update ang mga mcp version pin upang maging `>=1.26.0`

**Mga Pag-aayos sa Code**
Inayos ang di-wastong modelo na `gpt-4o-mini` naging `gpt-4.1-mini`

**Mga Pag-aayos sa Nilalaman**
Inayos ang sirang link `READMEmd` → `README.md`, inayos ang heading ng kurikulum `Module 1-3` → `Module 0-3`, inayos ang case-sensitive na path
Inalis ang sirang dobleng nilalaman ng Case Study 5

**Mga Pagpapahusay sa Gabay para sa mga Baguhan**
Nagdagdag ng wastong panimula, mga layunin sa pagkatuto, at mga paunang kailangan para sa mga baguhan

#### Mga Update sa Kurikulum

**Pangunahing README.md**
- Idinagdag ang mga entry na 3.12 (Mga MCP Host), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Mga Feature ng Protocol) sa talahanayan ng kurikulum

**Mga README ng Module**
Idinagdag ang mga aralin 12 at 13 sa listahan ng mga aralin
Idinagdag ang seksyong Mga Praktikal na Gabay kasama ang link sa pagination
Idinagdag ang mga aralin 5.15 (Custom na Transport) at 5.16 (Mga Feature ng Protocol)

**study_guide.md**
- In-update ang mind map at isinama ang lahat ng bagong paksa: Pag-setup ng MCP Hosts, MCP Inspector, Mga Estratehiya sa Pagination, Malalimang Pagtalakay sa Mga Feature ng Protocol

## Enero 28, 2026

### Pagsusuri sa Pagsunod sa Espesipikasyon ng MCP 2025-11-25

#### Pagpapahusay sa mga Pangunahing Konsepto (01-CoreConcepts/)
- **Bagong Primitive ng Client - Roots**: Nagdagdag ng komprehensibong dokumentasyon tungkol sa Roots client primitive, na nagbibigay-daan sa mga server na maunawaan ang mga hangganan ng filesystem at mga pahintulot sa pag-access
- **Mga Anotasyon ng Tool**: Nagdagdag ng dokumentasyon tungkol sa mga anotasyon sa gawi ng tool (`readOnlyHint`, `destructiveHint`) para sa mas mahusay na pagpapasya sa pagpapatupad ng tool
- **Pagtawag ng Tool sa Sampling**: In-update ang dokumentasyon ng Sampling upang maisama ang `tools` at `toolChoice` mga parameter para sa pagtawag ng tool na ginagabayan ng modelo habang nagsasagawa ng mga sampling request
- **Paghingi ng Elicitation sa URL Mode**: Nagdagdag ng dokumentasyon tungkol sa URL-based na elicitation para sa mga panlabas na interaksiyon sa web na sinisimulan ng server
- **Mga Gawain (Eksperimental)**: Nagdagdag ng bagong seksyong nagdodokumento sa eksperimental na feature na Tasks para sa mga wrapper ng matibay na execution at ipinagpalibang pagkuha ng resulta
- **Suporta sa mga Icon**: Itinala na maaari nang magsama ang mga tool, resource, template ng resource, at prompt ng mga icon bilang karagdagang metadata

#### Mga Update sa Dokumentasyon
- **README.md**: Idinagdag ang pagtukoy sa bersyon ng MCP Specification 2025-11-25 at paliwanag tungkol sa paglalagay ng bersyon batay sa petsa
- **study_guide.md**: In-update ang mapa ng kurikulum upang isama ang Tasks at Tool Annotations sa seksyong Core Concepts; in-update ang timestamp ng dokumento

#### Pag-verify sa Pagsunod sa Specification
- **Bersyon ng Protocol**: In-verify na ang lahat ng sanggunian sa dokumentasyon ay tumutukoy sa kasalukuyang MCP Specification 2025-11-25
- **Pagkakatugma ng Arkitektura**: Kinumpirma ang arkitekturang may dalawang layer (Data Layer + Transport Layer) katumpakan ng dokumentasyon
- **Dokumentasyon ng mga Primitive**: Pinatunayan ang mga primitive ng server (Resources, Prompts, Tools) at mga primitive ng client (Sampling, Elicitation, Logging, Roots)
- **Mga Mekanismo ng Transport**: In-verify ang katumpakan ng dokumentasyon ng STDIO at Streamable HTTP transport
- **Gabay sa Seguridad**: Kinumpirma ang pagkakatugma sa kasalukuyang dokumentasyon ng MCP Security Best Practices

#### Mahahalagang Feature ng MCP 2025-11-25 na Naitala
- **Pagtuklas sa OpenID Connect**: Pagtuklas sa auth server sa pamamagitan ng OIDC
- **Mga Dokumento ng Metadata ng OAuth Client ID**: Inirerekomendang mekanismo ng pagpaparehistro ng client
- **JSON Schema 2020-12**: Default na dialect para sa mga depinisyon ng MCP schema
- **Sistema ng Pagtatalaga ng Tier sa SDK**: Pormalisasyon ng mga kinakailangan para sa suporta at pagpapanatili ng mga feature ng SDK
- **Istruktura ng Pamamahala**: Pormalisasyon ng Working Groups at Interest Groups sa pamamahala ng MCP

### Malaking Update sa Dokumentasyon ng Seguridad (02-Security/)

#### Workshop ng MCP Security Summit (Sherpa) Pagsasama
- **Bagong Mapagkukunan para sa Praktikal na Pagsasanay**: Nagdagdag ng komprehensibong pagsasama sa [Workshop ng MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) sa lahat ng dokumentasyon tungkol sa seguridad
- **Saklaw ng Ruta ng Ekspedisyon**: Dokumentado ang kumpletong pag-usad mula kampo hanggang kampo, mula Base Camp hanggang Summit
- **Pagkakatugma sa OWASP**: Iniuugnay na ngayon ang lahat ng gabay sa seguridad sa mga panganib sa OWASP MCP Azure Security Guide

#### Pagsasama sa OWASP MCP Top 10
- **Bagong Seksyon**: Idinagdag sa pangunahing Security README ang talahanayan ng OWASP MCP Top 10 Security Risks kasama ang mga mitigasyon sa Azure
- **Dokumentasyong Batay sa Panganib**: In-update ang mcp-security-controls-2025.md gamit ang mga sanggunian sa panganib ng OWASP MCP para sa bawat domain ng seguridad
- **Arkitekturang Sanggunian**: Naglagay ng mga link sa arkitekturang sanggunian at mga pattern ng implementasyon sa OWASP MCP Azure Security Guide

#### Mga Na-update na File ng Seguridad
- **README.md**: Idinagdag ang pangkalahatang-ideya ng Sherpa Workshop, talahanayan ng ruta ng ekspedisyon, buod ng mga panganib sa OWASP MCP Top 10, at seksyon ng praktikal na pagsasanay
- **mcp-security-controls-2025.md**: In-update ang header sa Pebrero 2026 at nagdagdag ng mga sanggunian sa panganib ng OWASP (MCP01-MCP08), inayos ang hindi pagkakatugma ng bersyon ng spec
- **mcp-security-best-practices-2025.md**: Idinagdag ang seksyon ng mga mapagkukunan ng Sherpa at OWASP at in-update ang timestamp
- **mcp-best-practices.md**: Idinagdag ang seksyon ng praktikal na pagsasanay na may mga link sa Sherpa at OWASP
- **azure-content-safety-implementation.md**: Idinagdag ang sanggunian sa OWASP MCP06, pagkakatugma sa Sherpa Camp 3, at seksyon ng mga karagdagang mapagkukunan

#### Mga Idinagdag na Link ng Mapagkukunan
- [Workshop ng MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Mga indibidwal na pahina ng panganib sa OWASP MCP (MCP01-MCP10)

### Pagkakatugma ng Buong Kurikulum sa MCP Specification 2025-11-25

#### Module 03 - Pagsisimula
- **Dokumentasyon ng SDK**: Idinagdag ang Go SDK sa opisyal na listahan ng SDK; in-update ang lahat ng sanggunian sa SDK upang umayon sa MCP Specification 2025-11-25
- **Paglilinaw sa Transport**: In-update ang mga paglalarawan sa STDIO at HTTP Streaming transport kasama ang mga tahasang sanggunian sa spec

#### Module 04 - Praktikal na Implementasyon
- **Mga Update sa SDK**: Idinagdag ang Go SDK; in-update ang listahan ng SDK kasama ang sanggunian sa bersyon ng specification
- **Spec ng Awtorisasyon**: In-update ang link ng MCP Authorization specification sa kasalukuyang bersyong 2025-11-25

#### Module 05 - Mga Advanced na Paksa
- **Mga Bagong Feature**: Idinagdag ang tala tungkol sa mga bagong feature ng MCP Specification 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Mga Mapagkukunan ng Seguridad**: Idinagdag ang mga link sa OWASP MCP Top 10 at Sherpa workshop sa mga karagdagang sanggunian

#### Module 06 - Mga Ambag ng Komunidad
- **Listahan ng SDK**: Idinagdag ang mga Swift at Rust SDK; in-update ang link ng specification sa 2025-11-25
- **Sanggunian sa Spec**: In-update ang link ng MCP Specification upang direktang tumuro sa URL ng specification

#### Module 07 - Mga Aral mula sa Maagang Pag-aampon
- **Mga Update sa Mapagkukunan**: Idinagdag ang link sa MCP Specification 2025-11-25 at OWASP MCP Top 10 sa mga karagdagang mapagkukunan

#### Module 08 - Mga Pinakamainam na Kasanayan
- **Bersyon ng Spec**: In-update ang sanggunian sa MCP Specification sa 2025-11-25
- **Mga Mapagkukunan ng Seguridad**: Idinagdag ang OWASP MCP Top 10 at Sherpa workshop sa mga karagdagang sanggunian

#### Module 10 - Pagpapasimple ng mga AI Workflow
- **Pag-update ng Badge**: Pinalitan ang badge ng bersyon ng MCP mula sa bersyon ng SDK (1.9.3) patungo sa bersyon ng specification (2025-11-25)
- **Mga Link ng Mapagkukunan**: In-update ang link ng MCP Specification; idinagdag ang OWASP MCP Top 10

#### Module 11 - Mga Praktikal na Lab ng MCP Server
- **Sanggunian sa Spec**: In-update ang link ng MCP Specification sa bersyong 2025-11-25
- **Mga Mapagkukunan ng Seguridad**: Idinagdag ang OWASP MCP Top 10 sa mga opisyal na mapagkukunan

## Disyembre 18, 2025

### Update sa Dokumentasyon ng Seguridad - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - Update sa Bersyon ng Specification
- **Update sa Bersyon ng Protocol**: In-update upang sumangguni sa pinakabagong MCP Specification 2025-11-25 (inilabas noong Nobyembre 25, 2025)
  - In-update ang lahat ng sanggunian sa bersyon ng specification mula 2025-06-18 tungo sa 2025-11-25
  - In-update ang mga petsa sa dokumento mula Agosto 18, 2025 tungo sa Disyembre 18, 2025
  - In-verify na tumuturo ang lahat ng URL ng specification sa kasalukuyang dokumentasyon
- **Pagpapatunay ng Nilalaman**: Komprehensibong pagpapatunay ng mga pinakamainam na kasanayan sa seguridad batay sa pinakabagong pamantayan
  - **Mga Solusyon sa Seguridad ng Microsoft**: In-verify ang kasalukuyang terminolohiya at mga link para sa Prompt Shields (dating tinatawag na "Jailbreak risk detection"), Azure Content Safety, Microsoft Entra ID, at Azure Key Vault
  - **Seguridad ng OAuth 2.1**: Kinumpirma ang pagkakatugma sa pinakabagong pinakamainam na kasanayan sa seguridad ng OAuth
  - **Mga Pamantayan ng OWASP**: Pinatunayan na napapanahon pa rin ang mga sanggunian sa OWASP Top 10 for LLMs
  - **Mga Serbisyo ng Azure**: In-verify ang lahat ng link sa dokumentasyon ng Microsoft Azure at mga pinakamainam na kasanayan
- **Pagkakatugma sa mga Pamantayan**: Kinumpirmang napapanahon ang lahat ng binanggit na pamantayan sa seguridad
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Mga Pinakamainam na Kasanayan sa Seguridad ng OAuth 2.1
  - Mga framework ng seguridad at pagsunod ng Azure
- **Mga Mapagkukunan sa Implementasyon**: Pinatunayan ang lahat ng link at mapagkukunan ng gabay sa implementasyon
  - Mga pattern ng pagpapatotoo sa Azure API Management
  - Mga gabay sa pagsasama ng Microsoft Entra ID
  - Pamamahala ng mga lihim sa Azure Key Vault
  - Mga pipeline ng DevSecOps at mga solusyon sa pagsubaybay

### Pagtitiyak sa Kalidad ng Dokumentasyon
- **Pagsunod sa Specification**: Tiniyak na umaayon sa pinakabagong specification ang lahat ng mandatoryong kinakailangan sa seguridad ng MCP (DAPAT/HINDI DAPAT) umayon sa pinakabagong specification
- **Pagiging Napapanahon ng mga Mapagkukunan**: In-verify ang lahat ng panlabas na link sa dokumentasyon ng Microsoft, mga pamantayan sa seguridad, at mga gabay sa implementasyon
- **Saklaw ng mga Pinakamainam na Kasanayan**: Kinumpirma ang komprehensibong saklaw ng pagpapatotoo, awtorisasyon, mga banta na partikular sa AI, seguridad ng supply chain, at mga pattern ng enterprise

## Oktubre 6, 2025

### Pagpapalawak sa Seksyon ng Pagsisimula – Advanced na Paggamit ng Server at Simpleng Pagpapatotoo

#### Advanced na Paggamit ng Server (03-GettingStarted/10-advanced)
- **Idinagdag ang Bagong Kabanata**: Ipinakilala ang komprehensibong gabay sa advanced na paggamit ng MCP server, na sumasaklaw sa mga regular at low-level na arkitektura ng server.
  - **Regular kumpara sa Low-Level na Server**: Detalyadong paghahambing at mga halimbawa ng code sa Python at TypeScript para sa parehong pamamaraan.
  - **Disenyong Batay sa Handler**: Paliwanag sa pamamahala ng tool/resource/at prompt na nakabatay sa handler para sa mga scalable at flexible na implementasyon ng server.
  - **Mga Praktikal na Pattern**: Mga totoong sitwasyon kung kailan kapaki-pakinabang ang mga low-level na pattern ng server para sa mga advanced na feature at arkitektura.

#### Simpleng Pagpapatotoo (03-GettingStarted/11-simple-auth)
- **Idinagdag ang Bagong Kabanata**: Gabay na sunod-sunod sa pagpapatupad ng simpleng pagpapatotoo sa mga MCP server.
  - **Mga Konsepto ng Auth**: Malinaw na paliwanag sa pagkakaiba ng pagpapatotoo at awtorisasyon, at sa pangangasiwa ng mga kredensyal.
  - **Pangunahing Implementasyon ng Auth**: Mga pattern ng pagpapatotoo na nakabatay sa middleware sa Python (Starlette) at TypeScript (Express), na may mga halimbawa ng code.
  - **Pag-usad tungo sa Advanced na Seguridad**: Gabay sa pagsisimula sa simpleng auth at pag-usad tungo sa OAuth 2.1 at RBAC, kasama ang mga sanggunian sa mga advanced na module ng seguridad.

Nagbibigay ang mga karagdagan ng praktikal at aktuwal na gabay sa pagbuo ng mas matatag, ligtas, at flexible na mga implementasyon ng MCP server, at pinag-uugnay ang mga pangunahing konsepto sa mga advanced na pattern para sa produksyon.

## Setyembre 29, 2025

### Mga Lab sa Pagsasama ng Database sa MCP Server - Komprehensibong Landas ng Praktikal na Pagkatuto

#### 11-MCPServerHandsOnLabs - Bagong Kumpletong Kurikulum sa Pagsasama ng Database
- **Kumpletong Landas ng Pagkatuto na may 13 Lab**: Idinagdag ang komprehensibong praktikal na kurikulum para sa pagbuo ng mga MCP server na handa sa produksyon at may pagsasama ng PostgreSQL database
  - **Implementasyon sa Tunay na Mundo**: Gumagamit ang halimbawa ng Zava Retail analytics ng mga pattern na pang-enterprise
  - **Sunod-sunod na Istruktura ng Pagkatuto**:
    - **Mga Lab 00-03: Mga Pundasyon** - Panimula, Pangunahing Arkitektura, Seguridad at Multi-Tenancy, Pag-setup ng Kapaligiran
    - **Mga Lab 04-06: Pagbuo ng MCP Server** - Disenyo ng Database at Schema, Implementasyon ng MCP Server, Pagbuo ng Tool  
    - **Mga Lab 07-09: Mga Advanced na Feature** - Pagsasama ng Semantic Search, Pagsubok at Pag-debug, Pagsasama sa VS Code
    - **Mga Lab 10-12: Produksyon at mga Pinakamainam na Kasanayan** - Mga Estratehiya sa Deployment, Pagsubaybay at Observability, Mga Pinakamainam na Kasanayan at Pag-optimize
  - **Mga Teknolohiyang Pang-enterprise**: FastMCP framework, PostgreSQL na may pgvector, Azure OpenAI embeddings, Azure Container Apps, Application Insights
  - **Mga Advanced na Feature**: Seguridad sa Antas ng Hanay (RLS), semantic search, pag-access ng data para sa maraming tenant, mga vector embedding, real-time na pagsubaybay

#### Pag-standardize ng Terminolohiya - Pagpapalit ng Module tungo sa Lab
- **Komprehensibong Update sa Dokumentasyon**: Sistematikong in-update ang lahat ng README file sa 11-MCPServerHandsOnLabs upang gamitin ang terminong "Lab" sa halip na "Module"
  - **Mga Header ng Seksyon**: Pinalitan ang "What This Module Covers" ng "What This Lab Covers" sa lahat ng 13 lab
  - **Paglalarawan ng Nilalaman**: Pinalitan ang "This module provides..." ng "This lab provides..." sa buong dokumentasyon
  - **Mga Layunin sa Pagkatuto**: Pinalitan ang "By the end of this module..." ng "By the end of this lab..." 
  - **Mga Link sa Pag-navigate**: Pinalitan ang lahat ng pagtukoy sa "Module XX:" ng "Lab XX:" sa mga cross-reference at nabigasyon
  - **Pagsubaybay sa Pagkumpleto**: Pinalitan ang "After completing this module..." ng "After completing this lab..."
  - **Pinanatili ang mga Teknikal na Sanggunian**: Pinanatili ang mga sanggunian sa Python module sa mga configuration file (hal. `"module": "mcp_server.main"`)

#### Pagpapahusay sa Gabay sa Pag-aaral (study_guide.md)
- **Biswal na Mapa ng Kurikulum**: Idinagdag ang bagong seksyong "11. Database Integration Labs" na may komprehensibong biswal na paglalarawan ng istruktura ng lab
- **Istruktura ng Repository**: Binago mula sampu tungo sa labing-isang pangunahing seksyon, na may detalyadong paglalarawan ng 11-MCPServerHandsOnLabs
- **Gabay sa Landas ng Pagkatuto**: Pinahusay ang mga tagubilin sa nabigasyon upang masaklaw ang mga seksyong 00-11
- **Saklaw ng Teknolohiya**: Idinagdag ang mga detalye tungkol sa FastMCP, PostgreSQL, at pagsasama ng mga serbisyo ng Azure
- **Mga Kinalabasan ng Pagkatuto**: Binigyang-diin ang pagbuo ng server na handa sa produksyon, mga pattern ng pagsasama ng database, at seguridad na pang-enterprise

#### Pagpapahusay sa Istruktura ng Pangunahing README
- **Terminolohiyang Batay sa Lab**: In-update ang pangunahing README.md sa 11-MCPServerHandsOnLabs upang palagiang gamitin ang istruktura ng "Lab"
- **Pag-aayos ng Landas ng Pagkatuto**: Malinaw na pag-usad mula sa mga pangunahing konsepto, tungo sa advanced na implementasyon, hanggang sa deployment sa produksyon
- **Pagtuon sa Tunay na Mundo**: Pagbibigay-diin sa praktikal at aktuwal na pagkatuto gamit ang mga pattern at teknolohiyang pang-enterprise

### Mga Pagpapahusay sa Kalidad at Pagkakapare-pareho ng Dokumentasyon
- **Pagbibigay-diin sa Praktikal na Pagkatuto**: Pinagtibay sa buong dokumentasyon ang praktikal na pamamaraang nakabatay sa mga lab
- **Pagtuon sa mga Pattern ng Enterprise**: Binigyang-diin ang mga implementasyong handa sa produksyon at mga konsiderasyon sa seguridad ng enterprise
- **Pagsasama ng Teknolohiya**: Komprehensibong saklaw ng mga makabagong serbisyo ng Azure at mga pattern ng pagsasama ng AI
- **Pag-usad ng Pagkatuto**: Malinaw at organisadong landas mula sa mga pangunahing konsepto hanggang sa deployment sa produksyon

## Setyembre 26, 2025

### Pagpapahusay sa mga Case Study - Pagsasama sa GitHub MCP Registry

#### Mga Case Study (09-CaseStudy/) - Pagtuon sa Pagpapaunlad ng Ekosistema
- **README.md**: Malaking pagpapalawak na may komprehensibong case study sa GitHub MCP Registry
  - **Case Study ng GitHub MCP Registry**: Bagong komprehensibong case study na sumusuri sa paglulunsad ng GitHub MCP Registry noong Setyembre 2025
    - **Pagsusuri sa Problema**: Detalyadong pagsusuri sa mga hamon ng watak-watak na pagtuklas at deployment ng MCP server
    - **Arkitektura ng Solusyon**: Sentralisadong pamamaraan ng registry ng GitHub na may pag-install sa VS Code sa isang click
    - **Epekto sa Negosyo**: Nasusukat na mga pagpapabuti sa onboarding at pagiging produktibo ng mga developer
    - **Halagang Estratehiko**: Pagtuon sa modular na deployment ng agent at interoperability sa iba’t ibang tool
    - **Pagpapaunlad ng Ekosistema**: Pagpoposisyon bilang pundasyong platform para sa agentic integration
  - **Pinahusay na Istruktura ng Case Study**: In-update ang lahat ng pitong case study upang magkaroon ng pare-parehong pag-format at komprehensibong paglalarawan
    - Mga Ahente sa Paglalakbay ng Azure AI: Pagbibigay-diin sa orkestra ng maraming agent
    - Pagsasama sa Azure DevOps: Pagtuon sa awtomasyon ng workflow
    - Pagkuha ng Dokumentasyon nang Real-Time: Implementasyon ng Python console client
    - Interactive na Generator ng Plano sa Pag-aaral: Conversational web app na Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Komprehensibong Pangwakas na Bahagi**: Muling isinulat na seksyon ng pangwakas na bahagi na nagtatampok ng pitong case study sa iba't ibang dimensyon ng implementasyon ng MCP
    - Integrasyon sa Enterprise, Orkestrasyon ng Multi-Agent, Produktibidad ng Developer
    - Pag-unlad ng Ecosystem, Pag-uuri ng mga Pang-edukasyong Application
    - Pinahusay na mga pananaw sa mga pattern ng arkitektura, estratehiya sa implementasyon, at pinakamahuhusay na kasanayan
    - Pagbibigay-diin sa MCP bilang isang ganap na hinog at handa na para sa produksiyong protocol

#### Mga Update sa Gabay sa Pag-aaral (study_guide.md)
- **Biswal na Mapa ng Kurikulum**: Na-update ang mindmap upang maisama ang GitHub MCP Registry sa seksyong Mga Case Study
- **Paglalarawan sa mga Case Study**: Pinahusay mula sa mga pangkalahatang paglalarawan tungo sa detalyadong paghahati-hati ng pitong komprehensibong case study
- **Istruktura ng Repository**: Na-update ang seksyon 10 upang ipakita ang komprehensibong saklaw ng mga case study kasama ang mga partikular na detalye ng implementasyon
- **Integrasyon ng Talaan ng mga Pagbabago**: Idinagdag ang entry para sa Setyembre 26, 2025, na nagdodokumento sa pagdaragdag ng GitHub MCP Registry at mga pagpapahusay sa case study
- **Mga Update sa Petsa**: Na-update ang timestamp sa footer upang ipakita ang pinakabagong rebisyon (Setyembre 26, 2025)

### Mga Pagpapahusay sa Kalidad ng Dokumentasyon
- **Pagpapahusay ng Pagkakapare-pareho**: Istandardisa ang pag-format at istruktura ng mga case study sa lahat ng pitong halimbawa
- **Komprehensibong Saklaw**: Saklaw na ngayon ng mga case study ang mga sitwasyon sa enterprise, produktibidad ng developer, at pag-unlad ng ecosystem
- **Estratehikong Pagpoposisyon**: Pinahusay na pagtuon sa MCP bilang pundamental na plataporma para sa pag-deploy ng mga agentic system
- **Integrasyon ng mga Mapagkukunan**: Na-update ang mga karagdagang mapagkukunan upang maisama ang link sa GitHub MCP Registry

## Setyembre 15, 2025

### Pagpapalawak ng mga Advanced na Paksa - Mga Custom Transport at Context Engineering

#### Mga Custom Transport ng MCP (05-AdvancedTopics/mcp-transport/) - Bagong Gabay sa Advanced na Implementasyon
- **README.md**: Kumpletong gabay sa implementasyon para sa mga custom na mekanismo ng transport ng MCP
  - **Transport ng Azure Event Grid**: Komprehensibong implementasyon ng serverless na transport na pinapagana ng mga event
    - C#, mga halimbawa sa TypeScript at Python na may integrasyon sa Azure Functions
    - Mga pattern ng arkitekturang pinapagana ng mga event para sa mga nasusukat na solusyon sa MCP
    - Mga tumatanggap ng webhook at paghawak ng mga mensaheng ipinapadala sa pamamagitan ng push
  - **Transport ng Azure Event Hubs**: Implementasyon ng transport para sa streaming na may mataas na throughput
    - Mga kakayahan sa real-time streaming para sa mga sitwasyong nangangailangan ng mababang latency
    - Mga estratehiya sa paghahati-hati at pamamahala ng checkpoint
    - Pagpapangkat ng mga mensahe at pag-optimize ng performance
  - **Mga Pattern ng Integrasyon sa Enterprise**: Mga halimbawa ng arkitekturang handa na para sa produksiyon
    - Ipinamahaging pagproseso ng MCP sa maraming Azure Functions
    - Mga hybrid na arkitektura ng transport na pinagsasama ang maraming uri ng transport
    - Mga estratehiya para sa pagpapanatili ng mga mensahe, pagiging maaasahan, at paghawak ng error
  - **Seguridad at Pagsubaybay**: Integrasyon ng Azure Key Vault at mga pattern para sa observability
    - Pagpapatotoo gamit ang managed identity at pag-access na may pinakamababang pribilehiyo
    - Telemetry ng Application Insights at pagsubaybay sa performance
    - Mga pattern para sa circuit breaker at fault tolerance
  - **Mga Framework sa Pagsubok**: Komprehensibong mga estratehiya sa pagsubok para sa mga custom na transport
    - Unit testing gamit ang mga test double at framework para sa mocking
    - Integration testing gamit ang Azure Test Containers
    - Mga pagsasaalang-alang sa pagsubok ng performance at load

#### Context Engineering (05-AdvancedTopics/mcp-contextengineering/) - Umuusbong na Disiplina sa AI
- **README.md**: Komprehensibong pagtalakay sa context engineering bilang umuusbong na larangan
  - **Mga Pangunahing Prinsipyo**: Ganap na pagbabahagi ng context, kamalayan sa pagpapasya ng aksyon, at pamamahala sa context window
  - **Pagkakatugma sa MCP Protocol**: Kung paano tinutugunan ng disenyo ng MCP ang mga hamon sa context engineering
    - Mga limitasyon ng context window at mga estratehiya sa progresibong pag-load
    - Pagtukoy sa kaugnayan at dinamikong pagkuha ng context
    - Pangangasiwa sa multimodal na context at mga pagsasaalang-alang sa seguridad
  - **Mga Paraan ng Implementasyon**: Mga arkitekturang single-threaded kumpara sa multi-agent
    - Mga pamamaraan sa paghahati-hati at pag-uuna ng context
    - Progresibong pag-load at pag-compress ng context
    - Mga layered na pamamaraan sa context at pag-optimize ng retrieval
  - **Framework sa Pagsukat**: Mga umuusbong na sukatan para sa pagsusuri ng pagiging epektibo ng context
    - Mga pagsasaalang-alang sa kahusayan ng input, performance, kalidad, at karanasan ng user
    - Mga eksperimental na paraan sa pag-optimize ng context
    - Mga pamamaraan sa pagsusuri ng pagkabigo at pagpapahusay

#### Mga Update sa Pag-navigate sa Kurikulum (README.md)
- **Pinahusay na Istruktura ng Module**: Na-update ang talahanayan ng kurikulum upang maisama ang mga bagong advanced na paksa
  - Idinagdag ang Context Engineering (5.14) at Custom Transport (5.15) na mga entry
  - Pare-parehong pag-format at mga link sa pag-navigate sa lahat ng module
  - Na-update ang mga paglalarawan upang maipakita ang kasalukuyang saklaw ng nilalaman

### Mga Pagpapahusay sa Istruktura ng Direktoryo
- **Pag-iisa ng Pagpapangalan**: Pinalitan ang pangalan ng "mcp transport" bilang "mcp-transport" upang maging pare-pareho sa iba pang folder ng advanced na paksa
- **Pag-aayos ng Nilalaman**: Pare-pareho na ngayon ang pattern ng pagpapangalan sa lahat ng folder sa 05-AdvancedTopics (mcp-[topic])

### Mga Pagpapahusay sa Kalidad ng Dokumentasyon
- **Pagkakatugma sa MCP Specification**: Tumutukoy ang lahat ng bagong nilalaman sa kasalukuyang MCP Specification 2025-06-18
- **Mga Halimbawa sa Maraming Wika**: Komprehensibong mga halimbawa ng code sa C#, TypeScript, at Python
- **Pagtuon sa Enterprise**: Mga pattern na handa na para sa produksiyon at integrasyon sa Azure cloud sa kabuuan ng nilalaman
- **Biswal na Dokumentasyon**: Mga diagram ng Mermaid para sa biswalisasyon ng arkitektura at daloy

## Agosto 18, 2025

### Komprehensibong Update sa Dokumentasyon - Mga Pamantayan ng MCP 2025-06-18

#### Pinakamahuhusay na Kasanayan sa Seguridad ng MCP (02-Security/) - Ganap na Pagpapanibago
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Ganap na muling isinulat alinsunod sa MCP Specification 2025-06-18
  - **Mga Kinakailangang Sapilitan**: Idinagdag ang mga tahasang kinakailangang MUST/at MUST NOT mula sa opisyal na specification na may malinaw na biswal na mga palatandaan
  - **12 Pangunahing Kasanayan sa Seguridad**: Inayos muli mula sa listahang may 15 aytem tungo sa komprehensibong mga domain ng seguridad
    - Seguridad ng Token at Pagpapatotoo na may integrasyon sa panlabas na identity provider
    - Pamamahala ng Session at Seguridad ng Transport na may mga kinakailangang cryptographic
    - Proteksiyon laban sa mga Banta na Partikular sa AI na may integrasyon ng Microsoft Prompt Shields
    - Pagkontrol sa Access at mga Pahintulot gamit ang prinsipyo ng pinakamababang pribilehiyo
    - Kaligtasan at Pagsubaybay sa Nilalaman na may integrasyon ng Azure Content Safety
    - Seguridad ng Supply Chain na may komprehensibong beripikasyon ng mga bahagi
    - Seguridad ng OAuth at Pag-iwas sa Confused Deputy gamit ang implementasyon ng PKCE
    - Pagtugon sa Insidente at Pagbawi na may mga awtomatikong kakayahan
    - Pagsunod at Pamamahala na nakaayon sa mga regulasyon
    - Mga Advanced na Kontrol sa Seguridad na may zero trust na arkitektura
    - Integrasyon sa Microsoft Security Ecosystem na may komprehensibong mga solusyon
    - Patuloy na Pag-unlad ng Seguridad sa pamamagitan ng mga umaangkop na kasanayan
  - **Mga Solusyon sa Seguridad ng Microsoft**: Pinahusay na gabay sa integrasyon para sa Prompt Shields, Azure Content Safety, Entra ID, at GitHub Advanced Security
  - **Mga Mapagkukunan sa Implementasyon**: Komprehensibong mga link sa mapagkukunan na ikinategorya bilang Opisyal na Dokumentasyon ng MCP, Mga Solusyon sa Seguridad ng Microsoft, Mga Pamantayan sa Seguridad, at Mga Gabay sa Implementasyon

#### Mga Advanced na Kontrol sa Seguridad (02-Security/) - Implementasyon sa Enterprise
- **MCP-SECURITY-CONTROLS-2025.md**: Ganap na binago gamit ang framework sa seguridad na antas-enterprise
  - **9 Komprehensibong Domain ng Seguridad**: Pinalawak mula sa mga pangunahing kontrol tungo sa detalyadong framework para sa enterprise
    - Advanced na Pagpapatotoo at Awtorisasyon na may integrasyon sa Microsoft Entra ID
    - Seguridad ng Token at mga Kontrol Laban sa Passthrough na may komprehensibong pagpapatunay
    - Mga Kontrol sa Seguridad ng Session na pumipigil sa pag-hijack
    - Mga Kontrol sa Seguridad na Partikular sa AI na pumipigil sa prompt injection at paglalason ng tool
    - Pag-iwas sa Confused Deputy Attack sa pamamagitan ng seguridad ng OAuth proxy
    - Seguridad sa Pagpapatupad ng Tool sa pamamagitan ng sandboxing at isolation
    - Mga Kontrol sa Seguridad ng Supply Chain na may beripikasyon ng dependency
    - Mga Kontrol sa Pagsubaybay at Pagtukoy na may integrasyon sa SIEM
    - Pagtugon sa Insidente at Pagbawi na may mga awtomatikong kakayahan
  - **Mga Halimbawa ng Implementasyon**: Nagdagdag ng mga detalyadong YAML configuration block at halimbawa ng code
  - **Integrasyon sa mga Solusyon ng Microsoft**: Komprehensibong saklaw ng mga serbisyo sa seguridad ng Azure, GitHub Advanced Security, at pamamahala ng pagkakakilanlan sa enterprise

#### Seguridad ng mga Advanced na Paksa (05-AdvancedTopics/mcp-security/) - Implementasyong Handa na para sa Produksiyon
- **README.md**: Ganap na muling isinulat para sa implementasyon ng seguridad sa enterprise
  - **Pagkakatugma sa Kasalukuyang Specification**: Na-update sa MCP Specification 2025-06-18 kasama ang mga kinakailangang panseguridad na sapilitan
  - **Pinahusay na Pagpapatotoo**: Integrasyon sa Microsoft Entra ID kasama ang komprehensibong mga halimbawa sa .NET at Java Spring Security
  - **Integrasyon sa Seguridad ng AI**: Implementasyon ng Microsoft Prompt Shields at Azure Content Safety kasama ang mga detalyadong halimbawa sa Python
  - **Pagsugpo sa mga Advanced na Banta**: Komprehensibong mga halimbawa ng implementasyon para sa
    - Pag-iwas sa Confused Deputy Attack gamit ang PKCE at pagpapatunay ng pahintulot ng user
    - Pag-iwas sa Token Passthrough gamit ang pagpapatunay ng audience at ligtas na pamamahala ng token
    - Pag-iwas sa Pag-hijack ng Session gamit ang cryptographic binding at pagsusuri ng asal
  - **Integrasyon ng Seguridad sa Enterprise**: Pagsubaybay ng Azure Application Insights, mga pipeline sa pagtukoy ng banta, at seguridad ng supply chain
  - **Checklist ng Implementasyon**: Malinaw na paghihiwalay ng mga kontrol sa seguridad na sapilitan at inirerekomenda, kasama ang mga pakinabang ng Microsoft security ecosystem

### Kalidad ng Dokumentasyon at Pagkakatugma sa mga Pamantayan
- **Mga Sanggunian sa Specification**: Na-update ang lahat ng sanggunian upang tumukoy sa kasalukuyang MCP Specification 2025-06-18
- **Microsoft Security Ecosystem**: Pinahusay na gabay sa integrasyon sa kabuuan ng lahat ng dokumentasyon sa seguridad
- **Praktikal na Implementasyon**: Nagdagdag ng mga detalyadong halimbawa ng code sa .NET, Java, at Python gamit ang mga pattern para sa enterprise
- **Pag-aayos ng mga Mapagkukunan**: Komprehensibong pag-uuri ng opisyal na dokumentasyon, mga pamantayan sa seguridad, at mga gabay sa implementasyon
- **Mga Biswal na Palatandaan**: Malinaw na pagtukoy sa mga kinakailangang sapilitan at mga inirerekomendang kasanayan


#### Mga Pangunahing Konsepto (01-CoreConcepts/) - Ganap na Pagpapanibago
- **Pag-update sa Bersyon ng Protocol**: Na-update upang tukuyin ang kasalukuyang MCP Specification 2025-06-18 gamit ang paglalagay ng bersyong batay sa petsa (format na YYYY-MM-DD)
- **Pagpino sa Arkitektura**: Pinahusay na mga paglalarawan sa Hosts, Clients, at Servers upang maipakita ang kasalukuyang mga pattern ng arkitektura ng MCP
  - Malinaw na tinukoy na ngayon ang Hosts bilang mga AI application na nag-uugnay ng maraming koneksyon ng MCP client
  - Inilarawan ang Clients bilang mga connector ng protocol na nagpapanatili ng tig-isang ugnayan sa bawat server
  - Pinalawak ang paglalarawan sa Servers upang maisama ang mga sitwasyon ng lokal at remote na deployment
- **Muling Pagsasaayos ng mga Primitive**: Ganap na binago ang mga primitive ng server at client
  - Mga Primitive ng Server: Resources (mga pinagmumulan ng data), Prompts (mga template), Tools (mga maipapatupad na function) na may mga detalyadong paliwanag at halimbawa
  - Mga Primitive ng Client: Sampling (mga pagkumpleto ng LLM), Elicitation (input ng user), Logging (pagde-debug/pagsubaybay)
  - Na-update gamit ang kasalukuyang mga pattern ng pagtuklas (`*/list`), pagkuha (`*/get`), at pagpapatupad (`*/call`) ng pamamaraan
- **Arkitektura ng Protocol**: Ipinakilala ang modelo ng arkitekturang may dalawang layer
  - Data Layer: Pundasyong JSON-RPC 2.0 na may pamamahala sa lifecycle at mga primitive
  - Transport Layer: STDIO (lokal) at Streamable HTTP na may SSE (remote) na mga mekanismo ng transport
- **Framework sa Seguridad**: Komprehensibong mga prinsipyo sa seguridad, kabilang ang tahasang pahintulot ng user, proteksiyon sa privacy ng data, kaligtasan sa pagpapatupad ng tool, at seguridad ng transport layer
- **Mga Pattern ng Komunikasyon**: Na-update ang mga mensahe ng protocol upang ipakita ang mga daloy ng pagsisimula, pagtuklas, pagpapatupad, at notification
- **Mga Halimbawa ng Code**: Pinahusay na mga halimbawa sa maraming wika (.NET, Java, Python, JavaScript) upang ipakita ang kasalukuyang mga pattern ng MCP SDK

#### Seguridad (02-Security/) - Komprehensibong Pagbabago sa Seguridad  
- **Pagkakatugma sa mga Pamantayan**: Ganap na nakaayon sa mga kinakailangan sa seguridad ng MCP Specification 2025-06-18
- **Pag-unlad ng Pagpapatotoo**: Idinokumento ang paglipat mula sa mga custom na OAuth server tungo sa delegasyon sa panlabas na identity provider (Microsoft Entra ID)
- **Pagsusuri sa mga Banta na Partikular sa AI**: Pinalawak na saklaw ng mga makabagong vector ng pag-atake sa AI
  - Mga detalyadong sitwasyon ng prompt injection attack na may mga halimbawa sa totoong mundo
  - Mga mekanismo ng paglalason ng tool at mga pattern ng pag-atakeng "rug pull"
  - Mga pag-atake ng paglalason sa context window at pagkalito ng modelo
- **Mga Solusyon sa Seguridad ng Microsoft AI**: Komprehensibong saklaw ng Microsoft security ecosystem
  - AI Prompt Shields na may mga advanced na pamamaraan sa pagtukoy, spotlighting, at delimiter
  - Mga pattern ng integrasyon ng Azure Content Safety
  - GitHub Advanced Security para sa proteksiyon ng supply chain
- **Pagsugpo sa mga Advanced na Banta**: Mga detalyadong kontrol sa seguridad para sa
  - Pag-hijack ng session na may mga sitwasyon ng pag-atakeng partikular sa MCP at mga kinakailangan sa cryptographic session ID
  - Mga problema sa confused deputy sa mga sitwasyon ng MCP proxy na may tahasang mga kinakailangan sa pahintulot
  - Mga kahinaan ng token passthrough na may mga kontrol sa pagpapatunay na sapilitan
- **Seguridad ng Supply Chain**: Pinalawak na saklaw ng AI supply chain, kabilang ang mga foundation model, serbisyo ng embedding, provider ng context, at mga third-party API
- **Seguridad ng Pundasyon**: Pinahusay na integrasyon sa mga pattern ng seguridad sa enterprise, kabilang ang zero trust na arkitektura at Microsoft security ecosystem
- **Pag-aayos ng mga Mapagkukunan**: Komprehensibong mga link sa mapagkukunan na ikinategorya ayon sa uri (Opisyal na Dokumentasyon, Mga Pamantayan, Pananaliksik, Mga Solusyon ng Microsoft, Mga Gabay sa Implementasyon)

### Mga Pagpapahusay sa Kalidad ng Dokumentasyon
- **Mga Layunin sa Pagkatutong May Istruktura**: Pinahusay na mga layunin sa pagkatuto na may mga tiyak at maisasagawang resulta 
- **Mga Sangguniang Krus**: Nagdagdag ng mga link sa pagitan ng magkakaugnay na paksa tungkol sa seguridad at mga pangunahing konsepto
- **Kasalukuyang Impormasyon**: Na-update ang lahat ng sanggunian sa petsa at link sa specification upang umayon sa kasalukuyang mga pamantayan
- **Gabay sa Implementasyon**: Nagdagdag ng mga tiyak at maisasagawang gabay sa implementasyon sa dalawang seksyon

## Hulyo 16, 2025

### Mga Pagpapahusay sa README at Pag-navigate
- Ganap na muling idinisenyo ang pag-navigate sa kurikulum sa README.md
- Pinalitan ang `<details>` mga tag ng mas madaling ma-access na format na batay sa talahanayan
- Gumawa ng mga alternatibong opsyon sa layout sa bagong folder na "alternative_layouts"
- Nagdagdag ng mga halimbawa ng nabigasyong parang card, may mga tab, at parang accordion
- Na-update ang seksyon ng istruktura ng repository upang maisama ang lahat ng pinakabagong file
- Pinahusay ang seksyong "Paano Gamitin ang Kurikulum na Ito" gamit ang malinaw na mga rekomendasyon
- Na-update ang mga link sa MCP specification upang tumuro sa mga tamang URL
- Idinagdag ang seksyong Context Engineering (5.14) sa istruktura ng kurikulum

### Mga Update sa Gabay sa Pag-aaral
- Ganap na binago ang gabay sa pag-aaral upang iayon sa kasalukuyang istruktura ng repository
- Nagdagdag ng mga bagong seksyon para sa MCP Clients and Tools at Popular MCP Servers
- Na-update ang Biswal na Mapa ng Kurikulum upang tumpak na maipakita ang lahat ng paksa
- Pinahusay ang mga paglalarawan sa Advanced na Paksa upang masaklaw ang lahat ng espesyalisadong larangan
- Na-update ang seksyong Mga Case Study upang maipakita ang mga aktuwal na halimbawa
- Idinagdag ang komprehensibong talaan ng mga pagbabagong ito

### Mga Kontribusyon ng Komunidad (06-CommunityContributions/)
- Nagdagdag ng detalyadong impormasyon tungkol sa mga MCP server para sa paglikha ng larawan
- Nagdagdag ng komprehensibong seksyon tungkol sa paggamit ng Claude sa VSCode
- Nagdagdag ng mga tagubilin sa pag-setup at paggamit ng Cline terminal client
- Na-update ang seksyon ng MCP client upang maisama ang lahat ng popular na opsyon ng client
- Pinahusay ang mga halimbawa ng kontribusyon gamit ang mas tumpak na mga sample ng code

### Mga Advanced na Paksa (05-AdvancedTopics/)
- Inayos ang lahat ng folder ng espesyalisadong paksa gamit ang pare-parehong pagpapangalan
- Nagdagdag ng mga materyal at halimbawa tungkol sa context engineering
- Nagdagdag ng dokumentasyon sa integrasyon ng Foundry agent
- Pinahusay ang dokumentasyon sa integrasyon ng seguridad ng Entra ID

## Hunyo 11, 2025

### Paunang Paglikha
- Inilabas ang unang bersyon ng kurikulum ng MCP para sa mga nagsisimula
- Binuo ang pangunahing istruktura para sa lahat ng 10 pangunahing seksyon
- Ipinatupad ang Biswal na Mapa ng Kurikulum para sa nabigasyon
- Nagdagdag ng mga paunang halimbawang proyekto sa maraming programming language

### Pagsisimula (03-GettingStarted/)
- Gumawa ng mga halimbawa ng unang implementasyon ng server
- Nagdagdag ng gabay sa pagbuo ng client
- Nagsama ng mga tagubilin para sa integrasyon ng LLM client
- Nagdagdag ng dokumentasyon para sa integrasyon ng VS Code
- Ipinatupad ang mga event na ipinapadala ng server (SSE) mga halimbawa ng server

### Mga Pangunahing Konsepto (01-CoreConcepts/)
- Nagdagdag ng detalyadong paliwanag tungkol sa arkitekturang client-server
- Gumawa ng dokumentasyon tungkol sa mahahalagang bahagi ng protocol
- Idinokumento ang mga pattern ng pagpapalitan ng mensahe sa MCP

## Mayo 23, 2025

### Istruktura ng Repository
- Pinasimulan ang repository gamit ang pangunahing istruktura ng folder
- Gumawa ng mga README file para sa bawat pangunahing seksyon
- Nagtatag ng imprastraktura para sa pagsasalin
- Nagdagdag ng mga asset ng larawan at diagram

### Dokumentasyon
- Gumawa ng paunang README.md na may pangkalahatang-ideya ng kurikulum
- Idinagdag ang CODE_OF_CONDUCT.md at SECURITY.md
- Nagtatag ng SUPPORT.md na may gabay kung paano humingi ng tulong
- Gumawa ng paunang istruktura ng gabay sa pag-aaral

## Abril 15, 2025

### Pagpaplano at Balangkas
- Paunang pagpaplano para sa kurikulum ng MCP para sa mga nagsisimula
- Tinukoy ang mga layunin sa pagkatuto at target na audience
- Binalangkas ang 10-seksiyong istruktura ng kurikulum
- Binuo ang konseptuwal na balangkas para sa mga halimbawa at case study
- Gumawa ng mga paunang prototype na halimbawa para sa mahahalagang konsepto

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
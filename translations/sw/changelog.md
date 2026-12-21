# Rekodi ya Mabadiliko: Mtaala wa MCP kwa Wanaoanza

Hati hii ni rekodi ya mabadiliko yote muhimu yaliyofanywa kwenye Itifaki ya Muktadha wa Modeli (MCP) kwa mtaala wa Wanaoanza. Mabadiliko yameorodheshwa kuanzia ya hivi karibuni hadi ya zamani (mabadiliko mapya zaidi kwanza).

## Desemba 10, 2026

### Sasisha zana, mifano ya modeli na vitegemezi

- Imeongezwa [zoezi la hiari la kutafuta msimbo wa ndani](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  kwa kutumia hazina ya muda ya majaribio na mteja na seva ya Python stdio. Lina
  eleza ruhusa za michakato, akiba za ndani na ufichuaji wa data ya modeli.
- Imesasisha mwongozo wa sasa wa Inspector na amri zinazoweza kutekelezwa kuwa za
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Toleo la awali la 2.17.0 limeathiriwa na
  [ushauri wa usalama wa upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Rekodi za uthibitishaji wa kihistoria zinahifadhi matoleo yaliyofanyiwa majaribio.
- Imesasisha mifano ya modeli zilizopitwa na wakati katika usanidi wa Foundry Toolbox
  na [somo la uundaji wa moja kwa moja](./05-AdvancedTopics/mcp-sampling/README.md)
  kwa kutumia `gpt-5.6-sol`. Sampuli ya uundaji hutumia juhudi za kufikiri za Responses API
  badala ya temperature, na inaeleza vikomo vya tokeni za matokeo.
- Imesasisha vitegemezi vya OpenAI, httpx2 na Azure Identity katika sampuli zilizoathiriwa.
  Moduli ya 10 sasa hukagua ulinganifu wa lockfile na kuthibitisha usakinishaji wa `uv` na
  uliokaguliwa kwa hash `pip` katika CI.
- Imeweka toleo mahususi la `httpx2` la Moduli ya 11 kuwa `2.17.1`, linalooana na mazingira yake ya Python 3.13 yaliyoandikwa
  na kuongeza `aiohttp`, kinachohitajika na Azure Identity ya async.
- Imerekebisha [C# viungo vya somo la mteja vya](./03-GettingStarted/02-client/README.md)
  mifano rasmi ya prompt na rasilimali.

## Desemba 5, 2026

### Kushughulikia matokeo ya utayari wa umma

- Imesasisha `cross-spawn` override isiyobadilika iwe toleo la upstream 7.1.1
  la commit na kuonyesha upya npm lockfiles zilizoathiriwa kwa
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Hii inachukua nafasi ya hatua ya awali ya kupunguza hatari ya 7.1.0 kwa ushauri mpya uliochapishwa;
  rekodi ya uhamishaji yenye tarehe haijabadilishwa.
- Imeondoa sifa zisizoidhinishwa za baggage kabla ya kutuma maombi ya mtoa huduma mbele,
  na kukataa mbinu nyingi za uthibitishaji wa mteja kwenye ncha zote mbili za tokeni za ndani.
  Majaribio ya urejeshaji wa Python na TypeScript yanashughulikia marekebisho hayo.
- Imesasisha kiolezo cha kuripoti usalama cha Microsoft na kupuuza vibadala vya
  mazingira ya ndani, matokeo ya ujenzi yaliyowekwa ndani na akiba za pytest huku ikihifadhi
  violezo vya mazingira.
- Imeondoa faili tatu za MCP Apps zilizozalishwa kwenye udhibiti wa msimbo. Maelekezo ya sampuli
  sasa hujenga kifurushi cha UI kabla ya kuanza; ujenzi safi na
  jaribio la rasilimali linalotumia SDK huzalisha tena matokeo yanayohitajika.
- Imerekebisha muhtasari wa sasa wa ulinganifu, imesasisha ushahidi wa sample-CI wa README
  kuwa ushahidi wa hivi punde wa 37/37 wa uendeshaji wa tawi kuu, na kubadilisha sehemu mbili za Watch
  na Star zilizovunjika. Matokeo ya ukaguzi wa awali yenye tarehe hayajabadilishwa.

### Kukamilisha lango la ulinganifu wa mteja/na seva

- Imeongeza kiendeshi cha Python SDK kinachotumia loopback pekee kwa hali zote 32 zinazohitajika za mteja wa upstream
  bila msingi wa kushindwa, na kuhifadhi rekodi za mawasiliano za kila hali.
- Imeongeza mteja hasi anayepaswa kushindwa kwenye ukaguzi mahususi wa metadata inayokosekana.
  Majaribio ya kiendeshi hukataa ushahidi unaokosekana, mafanikio yasiyotarajiwa na kushindwa kusikohusiana.
- Imerekebisha gateway ya kawaida ya Python kuhifadhi majibu ya usajili kwenye bafa na kuongeza
  metadata ya utambulisho wa replica. Ukaguzi minne sasa inafaulu, ikipunguza msingi wake kutoka
  34 hadi 30; mapengo yaliyosalia yameelezwa wazi, si dai la ulinganifu kamili.
- Marekebisho yaliyofuata ya loopback-Origin hupunguza msingi huo hadi ukaguzi 29,
  kila mmoja ukiwa na lebo `not implemented in lesson scope`. Fixture tofauti ya marejeleo
  hufaulu hali 37/37 za seva zinazohitajika bila msingi wa kushindwa; matokeo yake
  hayathibitishi sampuli ya somo la basket.
- Imesasisha [nyaraka za lango](./.github/conformance/README.md), jaribio la
  somo, jedwali la uwezo na ripoti ya utekelezaji. Hii inachukua nafasi ya
  dai la awali la lango la seva pekee; matokeo ya kihistoria yanasalia kwenye historia ya Git.

### Kuhifadhi ushahidi wa tarehe wa ushirikiano wa mifumo ya mbali

- Imeongeza [uchunguzi wa mawasiliano wa Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  jaribio la ugunduzi la Julai lililokataliwa na muunganisho tofauti wa wazi wa urithi
  uliojadiliana 2025-06-18 na kuorodhesha zana. Hakuna miito ya zana wala vitambulisho vya kuingia.
- Imeongeza kichunguzi cha hiari na majaribio matano ya nje ya mtandao yanayokataa kushushwa kwa toleo kimyakimya,
  kutofautisha kushindwa kwa uidhinishaji, na kuzuia katalogi ya urithi
  kuelezwa kama ushahidi wa Julai. CI ya sampuli pia huendesha tena majaribio hayo capture inapobadilika.
- Imesasisha jedwali la uwezo na ripoti ya utekelezaji huku ikihifadhi
  maelezo ya tahadhari kuhusu endpoint ya Foundry iliyopangishwa na uchunguzi wa Desemba 3.

## Desemba 4, 2026

### Kuziba mapengo ya uzalishaji katika muhtasari wa maamuzi

- Imeongeza maabara za vitendo, kila moja ikiwa na fixture za ndani na majaribio hasi:
  - [Durable Tasks](./05-AdvancedTopics/mcp-tasks/README.md): ya hiari,
    vishikio vilivyohifadhiwa, `tasks/update` ingizo, nia ya kughairi, na
    mpigaji mwingine aliyekataliwa.
  - [Sera ya gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    uelekezaji na `Mcp-Param-*` vichwa vilivyokaguliwa dhidi ya mwili, kupandisha kiwango cha scope,
    na muktadha wa ufuatiliaji wa W3C.
  - [Chaguo la auth ya biashara](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    uwakilishi wa mtumiaji, vitambulisho vya mteja na ubadilishanaji wa EMA ID-JAG, wenye
    hadhira tatu tofauti.
  - [Discover si uaminifu](./06-CommunityContributions/discover-vs-trust/README.md):
    uthibitishaji wa ndani, viendelezi vya Beta vilivyopewa lebo kulingana na hatua, na `server.json` na chaguo la Skills linalolinganisha skill inayoaminika na iliyobadilishwa.
    na skill iliyobadilishwa.
  - [Hamisha peer ya Novemba](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    trace za zamani na mpya, kushindwa kunakotokea toleo linaposhushwa kimyakimya, na kadi ya uhamishaji
    kwa kila lugha. Suluhisho za Python, TypeScript, C#, Rust na Java huendesha peer zilezile zilizogandishwa kwa SDK zao wenyewe, na kila moja huthibitisha kwamba kosa la
    ruhusa halichagui toleo la zamani.
    nakala.
  - [Replica mbili halisi](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    na [muundo wa zana](./08-BestPractices/tool-design/README.md).
- Imepanua masomo yaliyopo:
  - 3.18 imeongeza mtiririko wa ridhaa wa hali ya URL.
  - 3.19 imeongeza uondoaji marudio wa kiwango cha programu na kinasa mawasiliano.
  - 5.4 sasa huanza na hoja zilizo wazi, URI za rasilimali na uidhinishaji.
  - 5.6 imepewa jina jipya "Piga modeli moja kwa moja".
  - Sentensi za mzunguko wa maisha za 3.2 na 3.13 hazidai tena kuwa ombi la kwanza ni
    la jumla.
- Imehamisha somo kuu lisilo na hali kwenda Java na Rust, na somo la mizunguko mingi ya mawasiliano
  kwenda Java. Lugha zote tano sasa hucheza upya nakala moja ya mawasiliano iliyoshirikiwa katika
  sample CI.
- Imegundua kwamba `serveStdio` ya TypeScript SDK 2.4.0 huacha kukagua toleo la itifaki
  baada ya ombi la kwanza la kisasa. Sampuli kuu isiyo na hali ya TypeScript
  huongeza ukaguzi wenye lebo kwa kila ombi unaorejesha `-32022`, na
  [kadi ya uhamishaji ya TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  hueleza sababu.
- Imesasisha sampuli na majaribio ya C# kutoka `ModelContextProtocol` 2.4.0 hadi 2.4.1.
- Imeongeza mtiririko wa kazi wa ulinganifu wa upstream uliowekwa kwenye toleo mahususi la
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Huendesha seva ya somo la 3.17
  dhidi ya msingi uliorekodiwa wa hitilafu zinazojulikana, huhitaji seva ya fixture
  ifaulu kila hali inayohitajika, na huhitaji seva iliyoharibiwa kimakusudi
  ishindwe ukaguzi wa matoleo.
- Imesasisha `AGENTS.md`: upeo wa 00–12, jedwali la SDK lenye tarehe, na
  tofauti kati ya Inspector, urejeshaji wa vifurushi na matokeo ya ulinganifu.
- Imeongeza matoleo ya TypeScript ya
  [maabara ya caching](./04-PracticalImplementation/caching/typescript/README.md),
  ya [maabara ya sera ya gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  na kiini cha mkataba wa
  [chaguo la auth ya biashara](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Kila moja huendeshwa katika sample CI.
- Imeongeza trace zilizonaswa kwenye [utiririshaji wa wakati halisi](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  na [vijenzi saidizi vya kutegemewa](./08-BestPractices/reliability-sidecars/README.md):
  "uliza tena baadaye", "niambie katalogi ikibadilika", na "niambie ombi hili linaendeleaje",
  kando kando, kila moja ikiwa na trace moja ya hitilafu.
- Imeongeza [jedwali la uwezo](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  linalotaja ushahidi, au sababu ya UNVERIFIED, kwa kila kisanduku cha lugha.

### Kuongeza maabara za usajili na caching

- Imeongeza [somo la 3.19](./03-GettingStarted/19-subscriptions/README.md) katika
  Python: mtiririko `subscriptions/listen` wenye kichujio cha rasilimali, kichujio kilichothibitishwa
  na kitambulisho cha usajili, kuondoa akiba seva inapozimwa vizuri, `ResourceUpdated`,
  na kusikiliza tena huku ikichukua data upya kwa sababu matukio yaliyokosekana
  hayachezwi tena. Majaribio manane ya SDK huendeshwa katika CI, yakiwemo EOF ya usafirishaji wa ghafla, muunganisho mpya,
  kusawazisha akiba iliyopitwa na wakati na masasisho baada ya urejeshaji.
- Imeongeza [maabara ya caching](./04-PracticalImplementation/caching/README.md) kwenye
  moduli ya 4: `ttlMs` na `cacheScope` vidokezo, `use`/`refresh`/`bypass` hali za akiba
  kuondoa kishale kilichopitwa na wakati na hifadhi za pamoja zilizogawanywa. Vigawanyo vya akiba ya faragha
  vinajumuisha kitambulisho kilichothibitishwa na muktadha wa uidhinishaji unaotumika,
  si kitambulisho cha mtumiaji pekee. Marekebisho ya hitilafu yanahusu scope zilizopunguzwa, mzunguko wa tokeni,
  mabadiliko ya sera na mabadiliko ya mpangaji kwa mhusika yuleyule.
- Imerekebisha rekodi ya ujumbe ya Inspector (mfano unaoanza kwa ugunduzi, si
  salamu ya lazima), somo la mteja la `ping` na maelezo ya ugunduzi,
  mahitaji ya somo la usalama `_meta` na vipengee vya kuimarisha OAuth, na
  maneno ya mwongozo wa 2026-07-28 kuhusu urejeshaji wa usajili na hatua za viendelezi.
  Mbinu bora sasa zinaorodhesha aina ya matokeo `task` kutoka kwa kiendelezi cha Tasks.

### Kupitisha maombi yaliyogawanywa vipande kupitia gateway mpya

- Imerekebisha gateway ya TypeScript ya somo la 3.17 iliyorejesha HTTP 500 kwa maombi halali yaliyogawanywa vipande
  kwa kuondoa kichwa cha incoming transfer-encoding kabla ya kupitisha mwili wake uliowekwa kwenye bafa
  mbele. Majaribio ya replica mbalimbali sasa hutuma maombi yaliyogawanywa vipande moja kwa moja
  kupitia gateway ya kila lugha, bila kinasa majaribio.

### Kuweka kiraka kwenye tegemezi la sampuli mpya linaloanzisha michakato

- Imeweka toleo mahususi la tegemezi la mpito la `cross-spawn` sampuli zote mbili mpya za TypeScript kuwa
  commit ya toleo la upstream 7.1.0 lililothibitishwa, sawa na sampuli zilizopo.
  Hii hurekebisha [uingizaji wa amri kupitia faili za batch za Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  na [uingizaji wa hoja za Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  bila kubadilisha matoleo mahususi ya MCP SDK.

### Kuongeza sampuli za ombi la kuchagua zinazohusisha mizunguko mingi ya mawasiliano

- Imeongeza [somo la 3.18](./03-GettingStarted/18-multi-round-trip/README.md) katika
  Python, TypeScript na C#: kuchagua mtindo usio nyeti kwa taarifa binafsi huku maamuzi ya mtumiaji yakiwa wazi,
  hali iliyolindwa, vitambulisho vipya vya majaribio tena na mwangwi halisi wa hali.
- Imeongeza ukaguzi wa uwezo, kukubali/kukataa/kughairi, ingizo lisilo sahihi, kuchezea data, kuisha kwa muda,
  mpigaji/kuhusisha hoja na ukaguzi wa kucheza tena dhidi ya seva na
  wateja halisi wa SDK. Onyesho la awali ni la kusoma pekee; ulinzi wa hali si utekelezaji wa matumizi mara moja tu.
- Imeunganisha masomo mapya ya elicitation na muktadha ulio wazi kutoka kwenye
  [dokezo la uingizwaji wa Sampling](./03-GettingStarted/14-sampling/README.md).
  Mifano ya mtoa huduma wa moja kwa moja inasalia kuwa mbadala unaopendekezwa wa uundaji.

### Kuongeza sampuli za kisasa zisizo na hali

- Imeongeza [somo la 3.17](./03-GettingStarted/17-stateless-core/README.md) katika Python,
  TypeScript na C#: ugunduzi halisi, metadata huru kwa kila ombi, vishikio vya basket vilivyofungamanishwa wazi na mpigaji,
  nyaraka zinazoruhusiwa na visikilizaji viwili vya SDK
  nyuma ya gateway inayozungusha maombi.
- Imeongeza majaribio ya mawasiliano na ya mteja wa SDK kwa mwendelezo kati ya replica, umiliki,
  ulinganifu wa vichwa, makosa ya matoleo na vidokezo vya akiba ya faragha. Mfano hutumia
  utambulisho wa mafunzo wa loopback na hifadhi ya pamoja iliyo ndani ya mchakato, si
  uthibitishaji wa uzalishaji au uhifadhi endelevu uliosambazwa.

### Kuweka kiraka kwa vitegemezi vya dotenv vilivyo hatarini

- Imesasisha suluhisho za mteja wa modeli wa Python na auth yenye scope kutoka
  `python-dotenv==1.2.1` hadi `1.2.2`, toleo la kwanza lililowekewa kiraka la
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Ushauri huo unahusu ufuatiliaji wa symlink wakati wa `.env` kuandika upya; sampuli hizi
  hupakia faili za mazingira badala ya kuita API za uandishi zilizoathiriwa.
- Tahadhari nyingine mbili za dotenv zilirejelea manifesti za somo la 3.14 zilizofutwa kwenye
  tabaka la uondoaji. GitHub sasa huripoti tahadhari 1602/na 1603 kuwa zimerekebishwa baada ya uondoaji
  kufika kwenye tawi chaguomsingi; hazikufutwa mwenyewe.

### Kuondoa sampuli za MCP za pekee zisizo halali

- Imeondoa orodha ya mteja wa Rust iliyotelekezwa: mzunguko wake wa maisha wa urithi na njia ya ndugu isiyokuwepo
  zimebadilishwa na mteja wa Rust wa kisasa
  [unaoweza kuendeshwa](./03-GettingStarted/02-client/solution/rust/README.md).
- Imeondoa msimbo wa Sampling wa pekee wa somo la 3.14, kazi ya bidhaa na
  ulinganisho wa moja kwa moja wa mtoa huduma uliojirudia. Sampling bado imepitwa na wakati hata
  ndani ya MRTR; [kilichochukua nafasi yake](./03-GettingStarted/14-sampling/README.md)
  kinaunganisha na wateja wa mtoa huduma wa moja kwa moja, uundaji wa moja kwa moja na elicitation ya sasa.
- Usogezaji uliosasishwa na uanachama wa seti ya mifano. Uadilifu wa mwendelezo,
  muda wa kuisha, uunganishaji wa mwito/na ukaguzi wa marudio bado viko katika
  kifaa cha majaribio kinachohusu uhamasishaji pekee; hakuna payload ya Sampling iliyoondolewa inayohitajika.
- Imehifadhiwa [somo la mabadiliko](./01-CoreConcepts/mcp-2026-07-28.md),
  masomo ya Module 05 kuhusu muktadha dhahiri na uundaji wa moja kwa moja, pamoja na maingizo
  ya kihistoria hapa chini. Hakuna matoleo ya SDK yaliyobadilika wala sampuli mpya ya mtaala iliyoongezwa.
- Faili za tafsiri hazikuhaririwa. Uondoaji kamili, viungo mbadala,
  mipaka ya uthibitishaji na vyanzo vya utengenezaji vimeandikwa katika
  [daftari la uhamishaji](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Ukaguzi wa uhamishaji wa sampuli za MCP 2026-07-28

Ukaguzi wa kila sampuli kwa kuzingatia [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
uligundua kuwa hazina tayari inatumia SDK lengwa, kwa hiyo uhamishaji ni mdogo. Orodha
kamili na matokeo yamo katika
[rasimu ya/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Seva ya maabara ya hifadhidata (`11-MCPServerHandsOnLabs/solution`)** haitumii tena
  kitendaji saidizi cha kumbukumbu ya itifaki kilichoondolewa kwenye SDK. Zana ya ripoti huandika idadi ya safu mlalo iliyosafishwa kwenye stderr kupitia
  moduli ya Python, kwa sababu uwezo wa Logging `logging` umefutwa katika toleo la 2026-07-28. Majaribio ya wire na maandishi ya maabara ya Kiingereza
  yalisasishwa ili yaendane na hilo, na sasa seti hupita huku maonyo ya kuacha kutumia yakichukuliwa
  kama hitilafu.
  Seva ya TypeScript stdio
- **maelezo ya kifurushi sasa yanataja vipimo vya 2026-07-28 badala ya 2025-11-25. (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  Msimbo tayari ulitumia
  sehemu ya kuingilia ya kisasa. `serveStdio` Hakuna matoleo ya SDK yaliyobadilika; pini zilizopo tayari zinalingana na malengo ya sasa.
- Tarehe 3 Desemba 2026

## Maingizo ya tarehe hii yameorodheshwa kuanzia mapya zaidi.

Ushughulikiaji wa Microsoft Foundry Toolbox

### awamu za 1–3 (Ziliunganishwa tarehe 3 Desemba 2026 kama PR tatu zilizopangwa kwa mfuatano:)

awamu ya 1
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (awamu ya 2),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (na) awamu ya 3
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (kila moja ikiwa imejengwa juu ya iliyotangulia.),
Ilieleza tofauti kati ya Foundry Toolkit, Toolbox na daraja la MCP

- **katika somo la 3.7 na** somo la 5.13. Iliongeza maingizo ya faharasa yaliyounganishwa kwa Foundry Toolkit, Foundry
  Toolbox na daraja la MCP, na kufikisha
  faharasa
  [kwenye istilahi 45](./00-Introduction/glossary.md) Iliongeza somo la hiari la 3.16, (#1335).
- **Foundry Toolbox ni nini?
  [lililowekwa alama kuwa](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  Hiari – huduma za wingu zinahitajika *Linaorodhesha zana za toolbox kwa kutumia MCP*. Inspector na kiteja cha Python, linaeleza kuwa
  haizuii mwito kwenye sehemu ya mwisho, na linajumuisha hatua za usafishaji. Majaribio ya nje ya mtandao `require_approval=always`
  yamo katika
  ; majaribio ya moja kwa moja `03-GettingStarted/tests/python/test_toolbox.py`dhidi ya toolbox halisi hayakufanywa
  Iliongeza somo la hiari la 5.18, (#1336).
- **Wakala mwenyeji na Foundry Toolbox
  [lililowekwa alama kuwa](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  Hiari – huduma za wingu zinahitajika *likiwa na sampuli za Python na .NET pekee. Mwito*, humwomba mtumiaji aidhinishe kabla ya kutumia zana yoyote inayohitaji idhini, na hukataa ikiwa hakuna
  mtu wa kujibu. Somo pia linashughulikia kufunga matoleo, kutafuta zana na
  kuingia kwa niaba ya mtumiaji, linaweka lebo kwa vipengele vya Preview, na linajumuisha
  hatua za usafishaji. Majaribio ya idhini nje ya mtandao huendeshwa katika CI
  pytest ya Python na (kiendeshaji cha majaribio ya .NET
  ; majaribio ya moja kwa moja dhidi ya toolbox halisi hayakufanywa)Yaliorodhesha masomo yote mawili kama
  (#1337).
- **Hiari – huduma za wingu zinahitajika *katika README ya msingi,*** mwongozo wa masomo na orodha za masomo za Module 03 na Module 05. Kila orodha
  inasema kuwa somo linahitaji rasilimali za Azure
  zinazolipiwa (. Sajili ya uthibitishaji wa sampuli)sasa inajumuisha sampuli ya Python ya somo la 3.16 na miradi ya .NET ya somo la
  (`.github/samples.json`) 5.18, na Dependabot hukagua vifurushi vya NuGet chini ya
  Uthibitishaji wa tawi kuu
  `05-AdvancedTopics`.
- **Katika:** commit `main` , `8c13e61`jaribio la uthibitishaji wa sampuli
  [lilipita kazi zote 31](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  kazi moja ya uteuzi na kazi 30 za miradi ya sampuli (. Hizi)zinajumuisha majaribio ya Python ya Module 03, yanayojumuisha somo la 3.16, na kazi za Python na .NET za 5.18.
  Utekelezaji wa
  CodeQL
  [ulipita uchanganuzi wote sita wa lugha. Utekelezaji wa uthibitishaji wa sampuli kwa commit mbili za awali za kuunganisha ulighairiwa kwa sababu mtiririko wa kazi hughairi utekelezaji unaoendelea](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  wakati push mpya inapowasili. Majaribio ya sampuli huendeshwa nje ya mtandao; hakuna yaliyotumia toolbox hai,
  rasilimali za Azure au modeli iliyosambazwa.
  Ulinganifu wa Toolbox na MCP
  hujajaribiwa katika
- kozi hii. Suala la ufuatiliaji, `2026-07-28` ,
  lilifungwa kwa maelezo kwamba uthibitishaji unafuatiliwa pamoja na timu ya Toolbox. Hakuna matokeo ya jaribio la ulinganifu yaliyoandikwa hapa.
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)Mabadiliko ya chanzo cha Kiingereza yanahitaji tafsiri upya ya kiotomatiki, ikijumuisha README mpya za somo na sampuli. Tafsiri zilizozalishwa na picha zilizotafsiriwa
  hazikuhaririwa.
  Safari ya kujifunza ya wanaoanza na hali ya sasa
- Ziliunganishwa katika PR
  hadi
  , PR moja kwa kila eneo. Haya yalikuwa hasa mabadiliko ya nyaraka, lakini PR nne pia

### zilibadilisha msimbo, daftari za maelekezo au majaribio

Iliweka upya lengo la README ya msingi [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
liwe mwongozo wa kuanza haraka, malengo ya kujifunza, safari ya kujifunza ya hatua tano, [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)makadirio ya kiwango na muda, pamoja na maarifa ya msingi yanayohitajika.
Nyenzo za hali ya msimamizi ziliondolewa kwenye maandishi ya mwanafunzi na kuwekwa katika
rekodi hii ya mabadiliko na (ripoti ya marekebisho).

- **Iliongeza faharasa** yenye istilahi 42 za msingi katika
  na kusasisha
  mwongozo wa masomo
  kwa njia za kujifunza, ikijumuisha njia [ya kasi](./REMEDIATION_REPORT.md).
- **00, 01, 03.01, 03.02, 03.13, kisha 02** pamoja na makadirio ya muda.
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) Ilirekebisha moduli zote 13
  kwa wanaoanza, kwa malengo yaliyo wazi zaidi, [mahitaji ya awali na hatua zinazofuata. PR ya kila moduli inaorodhesha vyanzo vya Kiingereza vilivyobadilishwa.](./study_guide.md) Ilibadilisha msimbo na majaribio sambamba na masomo
  Miito ya zana iliyopendekezwa na modeli sasa inahitaji idhini katika suluhisho za kiteja cha LLM (kwa lugha zote tano, na somo la MCP Apps linaweka lebo kwa vidhibiti vyake) Suluhisho la TypeScript la simple-auth hushughulikia faili za tokeni katika moduli maalumu
- **na lina majaribio ya tokeni (00-12)** Iliongeza jaribio la kikokotoo cha Python
  na jaribio la hati ya maabara ya hifadhidata
  Ilirekebisha daftari mbili za maelekezo za Module 05
- **na kusasisha sajili ya uthibitishaji wa sampuli:**
  - na majaribio yake
    Uthibitishaji wa tawi kuu
    (#1332).
  - Katika
    commit (#1332).
  - ,
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) jaribio la uthibitishaji wa sampuli
    lilipita kazi zote 29
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - kazi moja ya uteuzi na kazi 28 za miradi ya sampuli (#1323) , na
    utekelezaji wa CodeQL (`.github/samples.json`) ulipita uchanganuzi wote sita wa lugha. Hesabu hizi zinahusu mitiririko hiyo ya kazi pekee. (#1332).
- **Hazithibitishi kuwa kila kipande cha somo kinafanya kazi, wala hazijumuishi watoa huduma hai, zana za michoro au teknolojia saidizi, faragha ya faili za tokeni za Windows,:** au kufungwa kwa tahadhari zozote za usalama. `main` Mabadiliko ya chanzo cha Kiingereza yanahitaji tafsiri upya ya kiotomatiki. Hakuna mabadiliko ya tafsiri `5fea3b7`yaliyokubaliwa tangu tarehe 2 Desemba, kwa hiyo nakala zilizotafsiriwa huenda zikawa nyuma ya masasisho haya. Tafsiri zilizozalishwa na picha zilizotafsiriwa hazikuhaririwa.
  [Uhamishaji wa MCP 2026-07-28, ushughulikiaji wa CI na masasisho ya vitegemezi](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  Yaliunganishwa tarehe 3 Desemba 2026 katika PR (hadi)Yalihamisha masomo na sampuli za wahusika wa kwanza katika moduli 00-12
  [kwenda kwenye MCP](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  : maombi yasiyo na hali,
  metadata ya ombi,
  na mwongozo uliorekebishwa wa uidhinishaji na usalama. PR za moduli:
  , na
- Yalibadilisha mifano iliyopitwa na wakati au isiyoungwa mkono
  API zilizobuniwa, njia za nyuma za urithi, na madai yasiyoungwa mkono kuhusu takwimu na uzingatiaji
  kwa mifano ya sasa inayoweza kutekelezwa.

### Yaliunganisha masasisho ya vitegemezi yaliyowekewa wigo wa moduli

kwa moduli 02, 03, 04, na
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) , pamoja na
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **. Uhamishaji kamili wa Module 04 katika** 1301 unachukua nafasi ya sasisho dogo la
  `2026-07-28`1282. `server/discover`Yaliongeza uthibitishaji wa sampuli na ushughulikiaji wa masasisho
  `resultType`katika
  PR [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11): sajili ya sampuli, uthibitishaji wa asili unaochujwa kwa njia, ugunduzi wa manifesti na
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **ushughulikiaji wa Dependabot. Pia iliongeza** (ripoti ya marekebisho
  Amri zinazokosekana, misimbo ya kutoka isiyo sifuri na kutopatikana kwa majaribio husababisha hitilafu badala ya) kurukwa.
  Yaliunganisha masasisho ya nyaraka za kihistoria
- **katika** PR
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)Yaliunganisha masasisho ya kawaida ya vitegemezi
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))2.1.0 katika
  sampuli ya uthibitishaji wa CIMD #ya DCR #, Spring Boot starter parent 4.2.0
- **na pydantic, httpx, na python-dotenv** 1314 hadi
  [PR zilizounganishwa hazithibitishi kuwa tahadhari za usalama za GitHub zimefungwa. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)Wasimamizi wanapaswa kuthibitisha hali za tahadhari, uchanganuzi wa siri na mipangilio inayotumika ya
  CodeQL kwa ufikiaji ulioidhinishwa wa kichupo cha Security. Maelezo hayawekwi katika faili hii ya umma.
  Msingi wa kihistoria na urambazaji wa marekebisho [Iliweka alama kwa](./REMEDIATION_REPORT.md).
  ripoti ya ukaguzi
  kuwa msingi wa kihistoria wa tarehe 2 Desemba
- **bila kuandika upya hesabu au matokeo ya sampuli ya awali.** Iliunganisha
  [ripoti ya marekebisho #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **kwa mabadiliko yaliyofuata, ushughulikiaji wa sasa wa uthibitishaji na vizuizi vilivyosalia. Hati hii:** `@modelcontextprotocol/node` inayoandamana iliunganishwa katika
  PR/Ilifafanua majukumu ya mwenyeji, kiteja, seva na modeli katika README ya msingi (#1304)na mwongozo wa masomo. Matoleo ya SDK pekee hayathibitishi uzingatiaji wa vipimo. (#1313),
  Iliandika picha ya kihistoria ya tahadhari za Dependabot zilizopaginetiwa za mapema tarehe 3 Desemba (#rekodi zilizorejeshwa, mojawapo ikiwa tayari imerekebishwa #1317).
- kama taarifa ya kihistoria, si hali ya sasa ya
  tahadhari. Viraka vilivyo wazi si kufungwa kunakotumika; mipangilio ya uchanganuzi wa siri na usalama isiyofikika bado haijathibitishwa.
  Tarehe 2 Desemba 2026
  Ukaguzi wa uthibitishaji na ufafanuzi wa itifaki

### Iliongeza

- ripoti ya ukaguzi [yenye msingi wa vyanzo rasmi](./AUDIT_REPORT.md) ulio na tarehe, orodha ya sampuli, matokeo ya amri yaliyoonekana, mapengo ya ushughulikiaji na
  kazi za ufuatiliaji zilizopewa kipaumbele. Huu ni ukaguzi wa sehemu, si kibali cha usalama
- wala dai kwamba kila sampuli inafanya kazi. [Ilisahihisha](./REMEDIATION_REPORT.md) mfano wa MRTR, sehemu za matokeo na akiba zinazohitajika,
  uondoaji wa usafirishaji, mahitaji ya ugunduzi na ukaguzi wa mtoaji katika majibu ya uidhinishaji.
  Ilifafanua ulinzi wa uadilifu na uunganishaji wa mwito kwa hali iliyorudishwa.
  [Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
  Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
- Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo. (185
  Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.) Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
  Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
  Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.

## Tarehe 2 Desemba 2026

### Ukaguzi wa uthibitishaji na ufafanuzi wa itifaki

- Iliongeza ripoti ya ukaguzi yenye tarehe [ya ukaguzi](./AUDIT_REPORT.md) yenye msingi wa vyanzo rasmi
  ulio na tarehe, orodha ya sampuli, matokeo ya amri yaliyoonekana, mapengo ya ushughulikiaji na
  kazi za ufuatiliaji zilizopewa kipaumbele. Huu ni ukaguzi wa sehemu, si kibali cha usalama
  wala dai kwamba kila sampuli inafanya kazi.
- Ilisahihisha `2026-07-28` mfano wa MRTR, sehemu za matokeo na akiba zinazohitajika,
  uondoaji wa usafirishaji, mahitaji ya ugunduzi na ukaguzi wa mtoaji katika majibu ya uidhinishaji.
  Ilifafanua ulinzi wa uadilifu na uunganishaji wa mwito kwa hali iliyorudishwa.
- Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
  Ilitofautisha mifano ya makusudi ya SDK ya urithi iliyohifadhiwa na upatikanaji wa sasa wa SDK, na kusahihisha lebo za Tasks na SSE katika mwongozo wa masomo.
- Marekebisho tofauti ya utegemezi na kikokotoo yaliyoandaliwa kwa kila moduli;
  hali ya uthibitishaji na uunganishaji wake imeandikwa katika ripoti ya ukaguzi na, kwa
  uhamishaji wa baadaye, katika [ripoti ya marekebisho](./REMEDIATION_REPORT.md).
- Pia yaliunganishwa Desemba 2: mteja wa Python sasa anafuata
  ukurasa kwa ukurasa orodha ya zana ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  viungo vilivyoharibika vya nyenzo za usalama wa hali ya juu vilirekebishwa
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), mifano ya Python
  ililinganishwa na matoleo yanayotumika ya MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), na
  masasisho ya kawaida ya utegemezi yaliingizwa (#1257 hadi #1269 na #1273 hadi
  #1276).
- Mabadiliko ya chanzo cha Kiingereza yanahitaji kutafsiriwa upya kiotomatiki. Tafsiri zilizozalishwa
  na picha zilizotafsiriwa hazikuhaririwa.

## Septemba 9, 2026

### Ulinganishaji na Vipimo vya Mwisho vya MCP 2026-07-28

Mtaala wa Kiingereza ulisasishwa kutoka mwongozo wa toleo tarajiwa na `2025-11-25`
wa msingi hadi vipimo vya mwisho vya MCP `2026-07-28` .

- **Vilivyosasishwa**: Marejeleo ya toleo la sasa, viungo vya vipimo, mwongozo wa
  maombi yasiyohifadhi hali, `server/discover`, vichwa vya Streamable HTTP, na mzunguko wa maisha wa
  kiendelezi cha Tasks katika faili 38 za nyaraka za Kiingereza.
- **Vilivyorekebishwa**: Elicitation sasa hutumia `elicitation/create`, Sampling hutumia
  `sampling/createMessage`, na `InputRequiredResult.resultType` hutumia
  `"input_required"`.
- **Vilivyobadilishwa**: Somo lisilo sahihi la hali ya mazungumzo ya Root Context lilibadilishwa na
  somo la Roots linalolingana na itifaki, linalohusu vidokezo vya taarifa vya mfumo wa faili,
  mtiririko wa sasa wa mizunguko mingi ya mawasiliano, mipaka ya usalama, na chaguo za uhamishaji.
- **Vilivyofafanuliwa**: Roots, Sampling, Logging, na Dynamic Client Registration
  vimepitwa na wakati katika `2026-07-28`, na mbadala zinazopendekezwa pamoja na tarehe ya mapema zaidi
  ya kuviondoa zimeandikwa.
- **Vilivyowekewa lebo**: Sampuli ambazo bado zinategemea MCP `2025-11-25`, HTTP+SSE,
  mabadilishano ya kuanzisha muunganisho, au vipindi vya itifaki zimehifadhiwa kama mifano ya
  uoanifu wa zamani badala ya kuwasilishwa kama utekelezaji wa sasa.
- **Mwongozo wa usalama**: Miongozo huru ya usalama ilisasishwa ili kutumia
  uidhinishaji kwa kila ombi na vihisishi wazi vya hali ya programu badala ya
  vitambulisho vya vipindi vya itifaki vilivyoondolewa. Client ID Metadata Documents sasa ndiyo
  njia inayopendelewa ya usajili, huku DCR ikiwa imeandikwa kwa ajili ya uoanifu pekee.
- **Nyenzo za ziada**: Mwongozo wa kujifunzia, orodha ya ukaguzi ya wachangiaji,
  kifani cha Publora, na kifani cha APIM vilisasishwa. Mwongozo wa hatua kwa hatua wa APIM sasa unapendekeza
  endpoint yake ya sasa ya Streamable HTTP `/mcp` badala ya ile iliyopitwa na wakati ya `/sse`.
- **Viungo rasmi**: URL za vipimo zilizostaafu na za rasimu katika
  chanzo cha Markdown cha Kiingereza zilibadilishwa na viungo vya `2026-07-28` vyenye matoleo maalumu, huku viungo wazi
  vya matoleo ya zamani vikihifadhiwa pale sampuli inapobaki imefungwa kwa zana za zamani.
- **Majina thabiti ya faili**: Majina ya mwongozo wa vipimo vya mwisho na miongozo miwili ya usalama
  yalibadilishwa ili kuondoa viambishi vya toleo tarajiwa na mwaka, kisha viungo vyote vya Kiingereza
  vikasasishwa kwa njia zake thabiti.
- **Sampuli mpya ya uidhinishaji**: Imeongezwa
  [seva ya rasilimali ya TypeScript MCP `2026-07-28` iliyopimwa](./02-Security/samples/cimd-dcr-auth/README.md)
  inayolinganisha Client ID Metadata Documents zinazopendelewa na mbadala wa Dynamic
  Client Registration uliopitwa na wakati. Sampuli inajumuisha ugunduzi wa RFC 9728, uthibitishaji wa JWKS,
  mawanda kwa kila zana, majaribio kumi na mawili, na mwongozo wa usanidi wa Auth0.
- **Wigo wa tafsiri**: Faili za chanzo cha Kiingereza pekee ndizo zilizohaririwa;
  tafsiri zilizozalishwa na picha zilizotafsiriwa hazijabadilishwa kwa kuwa hutafsiriwa kiotomatiki.

## Julai 29, 2026

### Somo Jipya la Ziada la Moduli 08: Sidecar za Uaminifu na Majaribio Salama ya Kurudia

Somo la ziada lisilopendelea mtoa huduma limeongezwa kwa zana za MCP zinazosababisha
athari katika ulimwengu halisi, likiwa limelinganishwa na vipimo vya mwisho vya `2026-07-28` .

- **Kipya**: Somo la [ziada kuhusu sidecar za uaminifu][reliability-sidecar]
  linatumia simulizi moja ya tiketi ya usaidizi, michoro miwili ya Mermaid, na mtiririko wa
  maamuzi ya kurudia kueleza funguo thabiti za operesheni, ukubalizi atomiki wa nakala,
  ulinganishaji, ushahidi, na mpaka wa kiendelezi cha Tasks.
- **Kipya**: Zoezi la kuingiza hitilafu kwa kutumia maktaba ya kawaida ya Python na SQLite
  linatumia hifadhi tofauti za operesheni na tiketi kuonyesha jibu lililopotea
  baada ya athari ya nje kuthibitishwa. Majaribio sita yenye matokeo yanayotabirika yanahusu
  urudufu usiodhibitiwa, urejeshaji unaolindwa baada ya kuwasha upya, migongano ya data, matokeo yaliyohifadhiwa,
  madai yanayoendelea, na ukubalizi wa nakala kwa wakati mmoja.
- **Imesasishwa**: Moduli 08 sasa inaunganisha somo la ziada, inatambua
  muundo wa mwisho wa `2026-07-28` maombi yasiyohifadhi hali, inatofautisha ufuatiliaji wa OpenTelemetry
  na kipengele cha Logging cha MCP kilichopitwa na wakati, na inawekea
  mfano wake wa jumla wa kurudia mipaka kwa operesheni za kusoma pekee.
- **Si lazima**: Somo linahusisha dhana zake zinazohamishika na utekelezaji mmoja wa jumuiya
  uliowekewa lebo bila kufanya huduma iliyopangishwa au mwito wa mtandao kuwa sehemu ya
  zoezi.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## Julai 2, 2026

### Somo Jipya: Toleo Tarajiwa la Vipimo vya MCP vya 2026-07-28

Maelezo yameongezwa kuhusu toleo tarajiwa lijalo la vipimo vya MCP vya `2026-07-28` , (lililotangazwa Mei 21, 2026; toleo la mwisho limepangwa Julai 28, 2026), yaliyofupishwa kutoka [chapisho rasmi la tangazo kwenye blogu](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Msingi wa mtaala unabaki kuwa **Vipimo vya MCP vya 2025-11-25** hadi toleo jipya litakapotolewa, hivyo haya yanawasilishwa kama mwongozo wa baadaye badala ya kuandika upya masomo yaliyopo.

- **Kipya**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — somo kamili linalohusu msingi wa itifaki isiyohifadhi hali (kuondolewa kwa handshake ya `initialize` na `Mcp-Session-Id`), vichwa vipya vya `Mcp-Method`/`Mcp-Name` uelekezaji vya `ttlMs`/`cacheScope` metadata ya akiba ya `_meta`, W3C Trace Context katika mfumo rasmi wa Extensions (MCP Apps na kiendelezi kipya cha Tasks), SEP sita za kuimarisha uidhinishaji, kupitwa na wakati kwa Roots/Sampling/Logging, na kuhamia JSON Schema 2020-12 kamili kwa skima za zana.
- **Imesasishwa** kwa vidokezo vya baadaye vinavyounganisha na somo jipya:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): dokezo la toleo la itifaki, sehemu za Sampling/Roots/Logging/Tasks, na "Kinachofuata"
  - [02-Security/README.md](./02-Security/README.md): kidokezo cha kuimarisha uidhinishaji
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): kidokezo cha usafirishaji usiohifadhi hali
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): kidokezo cha kupitwa na wakati kwa Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): kidokezo cha kupitwa na wakati kwa Logging na kiendelezi cha Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): kidokezo cha uelekezaji wa/vipindi visivyohifadhi hali
  - [README.md](./README.md): dokezo la "Kuangalia mbele" katika sehemu ya vipimo na ingizo jipya la `1.1` katika jedwali la moduli za mtaala
  - [study_guide.md](./study_guide.md): hoja kuhusu yajayo chini ya muhtasari wa Dhana za Msingi na dokezo la nyongeza lenye tarehe
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): kidokezo kwenye ramani ya usafirishaji ya `mcp-session-id` kuhusu muundo ujao wa maombi yasiyohifadhi hali
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): kidokezo cha muhtasari wa moduli kuhusu kupitwa na wakati kwa Root Contexts/Sampling na kiendelezi cha Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): kidokezo cha kuimarisha uidhinishaji

## Juni 24, 2026

### Somo Jipya: Kutumia MCP katika programu ya Copilot

- [Sehemu ya zana](./12-tooling/README.md) Sehemu ya zana imeongezwa.
- [MCP katika programu ya Copilot](./12-tooling/01-copilot-app/README.md)

## Juni 16, 2026

### Ulinganishaji na Vipimo vya MCP na Uthibitishaji wa Sampuli

Mtaala ulithibitishwa dhidi ya **Vipimo vya sasa vya MCP vya 2025-11-25** na SDK rasmi za hivi karibuni, kisha marejeleo yaliyosalia ya vipimo yaliyopitwa na wakati yakarekebishwa na kuthibitishwa kuwa sampuli za msingi bado zinajengwa na kufanya kazi.

#### Marekebisho ya Matoleo ya Vipimo (2025-06-18 / 2025-03-26 → 2025-11-25)

Maudhui ya Kiingereza yalisasishwa pale yalipokuwa bado yakidai kuwa toleo la zamani la vipimo lilikuwa *kiwango cha sasa/cha hivi karibuni* , na viungo vikaelekezwa upya kwenye njia rasmi za vipimo za `modelcontextprotocol.io` :
- **05-AdvancedTopics/mcp-security/README.md**: Bango la "Kiwango cha Sasa", utangulizi, kichwa cha kanuni kuu za usalama, kichwa cha mahitaji ya lazima, sehemu ya Microsoft Entra ID, viungo vya Marejeleo na Rasilimali, na notisi ya mwisho ya usalama vilisasishwa (marejeleo 8) hadi 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Kiungo cha vipimo katika Rasilimali za Ziada na bango la "Kiwango cha Sasa" vilisasishwa hadi 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Kiungo kilichopitwa na wakati cha `2025-03-26` security-and-trust kilibadilishwa na ukurasa wa sasa wa mbinu bora za usalama wa 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Kiungo rasmi cha nyaraka za Sampling kilisasishwa hadi 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Rejeleo la wakati uliopo la "vipimo vya sasa vya MCP" na kiungo cha vipimo katika Rasilimali za Ziada vilisasishwa hadi 2025-11-25 (madokezo ya kihistoria kuhusu kupitwa na wakati kwa SSE yaliachwa bila kubadilishwa ili kudumisha usahihi)

#### Uthibitishaji wa Sampuli dhidi ya SDK za Sasa

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` ilitatuliwa `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` ilipita bila makosa ya aina — API zilizopo za `McpServer`/`StdioServerTransport` bado ni halali
- **Python (03-GettingStarted/01-first-server/solution/python)**: Ilithibitishwa katika mazingira yaliyotengwa ya `.venv` yenye `mcp[cli]` (1.27.2); `py_compile` ilipita na `FastMCP.list_tools()` ilirudisha kwa usahihi zana za `add` na `subtract` .
- Ilithibitishwa kuwa masafa yote ya matoleo ya `@modelcontextprotocol/sdk` ya sampuli (`>=1.26.0` / `^1.26.0` / `^1.27.0`) yanatatuliwa bila matatizo hadi `1.29.0` ya sasa bila mabadiliko ya API yanayovunja uoanifu

#### Ulinganishaji wa Matoleo Yaliyobainishwa ya Utegemezi (kuziba mapengo ya matoleo)

Matoleo yaliyobainishwa ya SDK yaliyopitwa na wakati yalisasishwa ili kila sampuli ifuate toleo la sasa la MCP, kulingana na utaratibu wa hifadhi nzima:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Ilisasishwa `@modelcontextprotocol/sdk` kutoka `^1.8.0` → `>=1.26.0` na maelezo ya kifurushi yaliyopitwa na wakati ya `"updated for MCP 2025-06-18"` yakasasishwa kuwa `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** na **lab4/code/github_mcp_server/pyproject.toml**: Toleo lililobainishwa hasa lilisasishwa kutoka `mcp==1.23.0` → `mcp>=1.26.0`; faili zote mbili za `uv.lock` zilizalishwa upya (`uv lock`) ili faili za kufunga matoleo zitatuliwe hadi `mcp 1.27.2` ya sasa na zibaki zinalingana na faili za manifest

#### Uchambuzi wa Mapengo ya Mtaala — Ujumuishaji wa Vipengele vya Vipimo vya Hivi Karibuni

Ilithibitishwa kuwa mtaala tayari unajumuisha vipengele vyote vya msingi vilivyoanzishwa/kupanuliwa katika MCP 2025-11-25, hivyo hakuna mapengo ya maudhui yaliyosalia:
- **Sampling**: Somo 03-GettingStarted/14-sampling pamoja na 05-AdvancedTopics/mcp-sampling
- **Elicitation (ikiwemo hali ya URL)**: Imeandikwa katika 01-CoreConcepts na 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Imeandikwa katika 00-Introduction, 01-CoreConcepts, na 05-AdvancedTopics/mcp-root-contexts
- **Tasks (majaribio, operesheni za muda mrefu)**: Imeandikwa katika 01-CoreConcepts na 05-AdvancedTopics/mcp-protocol-features
- **Maelezo ya Zana** (`readOnlyHint` / `destructiveHint`): Yameandikwa katika 01-CoreConcepts na 05-AdvancedTopics/mcp-protocol-features

### Kuimarisha Usalama na Kurekebisha Athari za Usalama za Utegemezi

Ukaguzi kamili wa usalama ulifanywa katika kila manifest ya utegemezi na msimbo wa chanzo wa sampuli, kisha maonyo yote ya npm yaliyoripotiwa na tatizo moja la msimbo yakarekebishwa. Baada ya marekebisho, `npm audit` inaripoti **athari 0 za usalama** katika kila saraka iliyokaguliwa.

#### Athari za Usalama za Utegemezi wa npm (za utegemezi wa kupitia utegemezi mwingine) — Zimerekebishwa

Faili zote 15 za `package-lock.json` zilizowekwa kwenye hifadhi zilikaguliwa. Athari za usalama zilikuwa katika utegemezi wa kupitia utegemezi mwingine ulioingizwa na zana ya usanidi ya MCP Inspector, mteja wa OpenAI, na MCP SDK; zote sasa zimetatuliwa bila kuvunja sampuli:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** na **lab3/code/weather_mcp/inspector**: Ilipandishwa `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), jambo lililoondoa kifurushi kilichojumuishwa `ajv`, `brace-expansion`, `diff`, `path-to-regexp` na `ws` ingizo la npm `overrides` linalolazimisha toleo lililorekebishwa la `shell-quote@1.8.4` ili kuondoa onyo muhimu lililobaki lililosababishwa na `concurrently`; faili zote mbili za kufunga vifurushi zilitengenezwa upya (sasa hakuna udhaifu wowote)
- **03-GettingStarted/samples/typescript**: `npm audit fix` ulitegemezi wa moja kwa moja `qs` (wa wastani) hadi toleo lililorekebishwa
- **03-GettingStarted/samples/javascript**: `npm audit fix` ulitegemezi wa moja kwa moja `hono` (wa wastani) hadi toleo lililorekebishwa
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` ulitegemezi wa moja kwa moja `form-data` (wa juu) hadi toleo lililorekebishwa
- **03-GettingStarted/11-simple-auth/solution/typescript**: Faili iliyokosekana ya `package-lock.json` ilitengenezwa ili mradi uweze kujengwa upya na kukaguliwa (hakuna udhaifu wowote)

#### Marekebisho ya Usalama katika Kiwango cha Msimbo (OWASP A03: Sindano)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Iliondoa `shell=True` kwenye `open_in_vscode` zana. Hapo awali `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` iliruhusu herufi maalum za shell katika njia ya folda zitafsiriwe na `cmd.exe` (hatari ya kuingiza amri). Sasa huanzisha `Code.exe` moja kwa moja na folda kama hoja — bila shell — jambo ambalo linafanya kazi sawasawa na ni salama

#### Ukaguzi wa Vitegemezi vya Python

- Kila seti ya mahitaji ya Python ilikaguliwa kwa kutumia `pip-audit`. `05-AdvancedTopics` na `03-GettingStarted/samples/python` iliripoti **hakuna udhaifu unaojulikana** (masafa yake `mcp` / `httpx` / `pydantic` / `python-dotenv` yanatatuliwa kuwa matoleo ya sasa yaliyorekebishwa)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` ilibaini utegemezi wa moja kwa moja **`werkzeug` 3.1.1** wenye maonyo matatu ya `safe_join` DoS yanayotokana na majina ya vifaa vya Windows — `CVE-2025-66221`, `CVE-2026-21860`, na `CVE-2026-27199` (yote yamerekebishwa katika toleo la 3.1.6). Kizuizi cha usalama cha wazi kiliongezwa `werkzeug>=3.1.6` ili toleo lililorekebishwa lipatikane; ilithibitishwa kuwa kizuizi hicho kinafanya kazi vizuri na `chainlit` / `mcp` / `semantic-kernel` mkusanyiko wa teknolojia

### Kubadilisha Jina la Bidhaa

Maudhui yote ya mtaala yalisasishwa ili kuakisi mabadiliko ya jina la bidhaa ya Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Kiungo cha jumuiya ya Discord kilisasishwa
- **AGENTS.md**: Rejeleo la seva ya Discord lilisasishwa
- **README.md**: Marejeleo ya mfumo ikolojia wa teknolojia yalisasishwa
- **study_guide.md**: Marejeleo ya mifano ya matumizi yalisasishwa
- **05-AdvancedTopics/README.md**: Kichwa na maelezo ya Moduli 5.13 vilisasishwa
- **05-AdvancedTopics/mcp-integration/README.md**: Kichwa cha sehemu na maelezo vilisasishwa
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Kichwa kamili cha moduli na maudhui vilisasishwa
- **05-AdvancedTopics/mcp-security-entra/README.md**: Kiungo cha marejeleo mtambuka kilisasishwa
- **07-LessonsfromEarlyAdoption/README.md**: Marejeleo ya mifano ya matumizi yalisasishwa
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Kichwa cha Sehemu ya 9, beji na uwezo vilisasishwa
- **08-BestPractices/README.md**: Kiungo cha jumuiya ya Discord kilisasishwa
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Rejeleo la chaneli ya Discord lilisasishwa
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Rejeleo la utekelezaji wa modeli lilisasishwa
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Jedwali la Huduma za AI lilisasishwa
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Marejeleo ya rasilimali yalisasishwa

#### AI Toolkit / AITK → Kiendelezi cha Microsoft Foundry Toolkit cha VS Code
- **README.md**: Marejeleo makuu ya mtaala yalisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Jina la moduli, muhtasari na vichwa vyote vya moduli vilisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Kichwa, malengo ya kujifunza, maelekezo ya usanidi na rasilimali vilisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Kichwa, malengo ya kujifunza, jedwali la seva pangishi za MCP na marejeleo mtambuka vilisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Kichwa, beji, masharti ya awali na rasilimali vilisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Marejeleo ya Agent Builder na kiungo cha maoni vilisasishwa
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Masharti ya awali na marejeleo ya viendelezi vilisasishwa

---

## 11 Aprili 2026

### Somo Jipya, Marekebisho ya Hati na Masasisho ya Vitegemezi

#### Maudhui Mapya ya Mtaala Yameongezwa

**Moduli ya 05 - Mada za Kina**
- **Somo la 5.17: Hoja za Kinzani kati ya Mawakala Wengi kwa kutumia MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Mwongozo mpana mpya unaofafanua mtindo wa mjadala wa kinzani kwa mifumo ya mawakala wengi
  - Mchoro wa usanifu wa Mermaid: mawakala wawili → seva ya MCP ya pamoja → nakala ya mjadala → mwamuzi → uamuzi
  - Seva ya zana za MCP ya pamoja (`web_search` + `run_python`) iliyotekelezwa kwa Python na TypeScript
  - Maelekezo ya mfumo yanayokinzana (KUTETEA / KUPINGA / Mwamuzi) yenye masharti wazi ya kutumia zana
  - Kiratibu mjadala kwa Python, TypeScript na C# kinachosimamia raundi na kuelekeza hoja
  - Muunganisho wa `ClientSession` wa kiratibu na miito halisi ya zana
  - Jedwali la hali za matumizi (utambuzi wa taarifa za kubuniwa, uundaji wa modeli ya vitisho, ukaguzi wa muundo wa API, uthibitishaji wa ukweli, uteuzi wa teknolojia)
  - Mazingatio ya usalama: utekelezaji uliotengwa, uthibitishaji wa miito ya zana, udhibiti wa kiwango cha maombi, uwekaji wa kumbukumbu za ukaguzi
  - Zoezi lenye muundo na hali tatu za vitendo (ukaguzi wa msimbo, uamuzi wa usanifu, udhibiti wa maudhui)

#### Marekebisho ya Hati

**Moduli ya 03 - Kuanza**
- **05-stdio-server/README.md**: Mfano wa seva ya TypeScript stdio usiokamilika ulirekebishwa — uanzishaji wa usafirishaji uliokosekana uliongezwa (`new StdioServerTransport()`) na `server.connect(transport)` mwito uliongezwa ili ulingane na mifano ya Python na .NET katika sehemu hiyo hiyo
- **14-sampling/README.md**: Kosa la uchapaji lilirekebishwa — ilisahihishwa `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Masasisho ya Mtaala

**README.md kuu**
- Ingizo la 5.17 liliongezwa (Hoja za Kinzani kati ya Mawakala Wengi kwa kutumia MCP) kwenye jedwali la mtaala, pamoja na kiungo cha moja kwa moja cha somo jipya

**05-AdvancedTopics/README.md**
- Safu ya Somo la 5.17 iliongezwa kwenye jedwali la masomo

**study_guide.md**
- Mada ya Hoja za Kinzani kati ya Mawakala Wengi iliongezwa kwenye ramani ya mawazo na maelezo ya maandishi ya Mada za Kina

#### Marekebisho ya Msimbo na Usalama

**Moduli ya 05 - Mawakala Wakinzani (`mcp-adversarial-agents`)**
- **Marekebisho ya usalama — uingizaji wa amri**: Ilibadilisha `execSync` uingizaji wa shell kwa kutumia `execFile` + `promisify` katika zana ya TypeScript `run_python` na kuondoa hatari ya kuingiza amri (Msimbo unaodhibitiwa na LLM sasa hupitishwa kama kipengele halisi cha argv bila kutumia shell)
- **Muunganisho wa mzunguko wa zana za MCP**: Kiratibu mjadala cha Python kilisasishwa ili kitumie `AsyncAnthropic` mteja (badala ya miito ya kisawazishaji inayozuia `Anthropic`), kupitisha `ClientSession` moja kwa moja kwa kila zamu ya wakala, kupata ufafanuzi wa zana kupitia `session.list_tools()` kila zamu, na kutekeleza `tool_use` vizuizi kupitia `session.call_tool()` katika mzunguko hadi modeli itoe jibu la mwisho la maandishi

#### Masasisho ya Vitegemezi

- Ilipandishwa `hono` hadi 4.12.12 katika vifurushi kadhaa (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Ilipandishwa `@hono/node-server` kutoka 1.19.11 hadi 1.19.13 katika vifurushi vya TypeScript
- Ilipandishwa `cryptography` kutoka 46.0.5 hadi 46.0.7 katika vifurushi vya Python (maabara ya 3 na 4 ya 10-StreamliningAIWorkflows)
- Ilipandishwa `lodash` kutoka 4.17.23 hadi 4.18.1 katika inspector ya 10-StreamliningAIWorkflows

#### Tafsiri

- Tafsiri za zaidi ya lugha 48 zilisawazishwa kulingana na mabadiliko ya hivi karibuni ya chanzo (sasisho la i18n)

---

## 5 Februari 2026

### Uthibitishaji wa Kote kwenye Hifadhi na Maboresho ya Urambazaji

#### Maudhui Mapya ya Mtaala Yameongezwa

**Moduli ya 03 - Kuanza**
- **12-mcp-hosts/README.md**: Mwongozo mpana mpya wa kusanidi seva pangishi za MCP
  - Mifano ya usanidi wa Claude Desktop, VS Code, Cursor, Cline na Windsurf
  - Violezo vya usanidi wa JSON kwa seva pangishi zote kuu
  - Jedwali la kulinganisha aina za usafirishaji (stdio, SSE/HTTP, WebSocket)
  - Utatuzi wa matatizo ya kawaida ya muunganisho
  - Mbinu bora za usalama za usanidi wa seva pangishi

- **13-mcp-inspector/README.md**: Mwongozo mpya wa utatuzi wa hitilafu wa MCP Inspector
  - Mbinu za usakinishaji (npx, npm ya kimataifa, kutoka kwenye msimbo chanzo)
  - Kuunganisha kwenye seva kupitia stdio na HTTP/SSE
  - Mtiririko wa kazi wa kujaribu zana, rasilimali na vidokezo
  - Muunganisho wa VS Code na MCP Inspector
  - Hali za kawaida za utatuzi wa hitilafu pamoja na suluhisho

**Moduli ya 04 - Utekelezaji wa Vitendo**
- **pagination/README.md**: Mwongozo mpya wa utekelezaji wa pagination
  - Miundo ya pagination inayotumia kishale katika Python, TypeScript na Java
  - Ushughulikiaji wa pagination upande wa mteja
  - Mikakati ya kubuni vishale (visivyo wazi dhidi ya vyenye muundo)
  - Mapendekezo ya kuboresha utendaji

**Moduli ya 05 - Mada za Kina**
- **mcp-protocol-features/README.md**: Uchambuzi wa kina wa vipengele vipya vya itifaki
  - Utekelezaji wa arifa za maendeleo
  - Miundo ya kughairi maombi
  - Violezo vya rasilimali vyenye miundo ya URI
  - Usimamizi wa mzunguko wa maisha wa seva
  - Udhibiti wa kiwango cha uwekaji kumbukumbu
  - Miundo ya kushughulikia hitilafu kwa misimbo ya JSON-RPC

#### Marekebisho ya Urambazaji (faili zaidi ya 24 zimesasishwa)

**README za Moduli Kuu**
 Sasa kuna viungo vya somo la kwanza NA moduli inayofuata

**Faili Ndogo za 02-Security**
- Hati zote 5 za ziada za usalama sasa zina urambazaji wa "Kinachofuata":

**Faili za 09-CaseStudy**
- Faili zote za mifano ya matumizi sasa zina urambazaji wa mfuatano:

**Maabara za 10-StreamliningAI**
Sehemu ya Kinachofuata imeongezwa kwenye muhtasari wa Moduli ya 10 na Moduli ya 11

#### Marekebisho ya Msimbo na Maudhui

**Masasisho ya SDK na Vitegemezi**
Toleo tupu la openai lilirekebishwa na kuwekwa kuwa `^4.95.0`
SDK ilisasishwa kutoka `^1.8.0` hadi `>=1.26.0`
Matoleo ya mcp yaliyobandikwa yalisasishwa kuwa `>=1.26.0`

**Marekebisho ya Msimbo**
modeli batili ilirekebishwa na kuwekwa kuwa `gpt-4o-mini` hadi `gpt-4.1-mini`

**Marekebisho ya Maudhui**
Kiungo kilichovunjika kilirekebishwa `READMEmd` → `README.md`, kichwa cha mtaala kilirekebishwa `Module 1-3` → `Module 0-3`, njia yenye herufi kubwa na ndogo zisizolingana ilirekebishwa
Maudhui rudufu yaliyoharibika ya Mfano wa Matumizi 5 yaliondolewa

**Maboresho ya Mwongozo kwa Wanaoanza**
Utangulizi unaofaa, malengo ya kujifunza na masharti ya awali kwa wanaoanza viliongezwa

#### Masasisho ya Mtaala

**README.md kuu**
- Maingizo ya 3.12 yaliongezwa (Seva Pangishi za MCP), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Vipengele vya Itifaki) kwenye jedwali la mtaala

**README za Moduli**
Masomo ya 12 na 13 yaliongezwa kwenye orodha ya masomo
Sehemu ya Miongozo ya Vitendo iliongezwa ikiwa na kiungo cha pagination
Masomo ya 5.15 (Usafirishaji Maalum) na 5.16 (Vipengele vya Itifaki)

**study_guide.md**
- Ramani ya mawazo ilisasishwa kwa mada zote mpya: Usanidi wa Seva Pangishi za MCP, MCP Inspector, Mikakati ya Pagination, Uchambuzi wa Kina wa Vipengele vya Itifaki

## 28 Januari 2026

### Mapitio ya Uzingatiaji wa Uainisho wa MCP wa 2025-11-25

#### Uboreshaji wa Dhana Kuu (01-CoreConcepts/)
- **Kipengele Kipya cha Msingi cha Mteja - Roots**: Hati pana kuhusu kipengele cha msingi cha mteja cha Roots ziliongezwa, ili kuwezesha seva kuelewa mipaka ya mfumo wa faili na ruhusa za ufikiaji
- **Vidokezo vya Zana**: Hati kuhusu vidokezo vya tabia ya zana ziliongezwa (`readOnlyHint`, `destructiveHint`) ili kufanya maamuzi bora zaidi kuhusu utekelezaji wa zana
- **Kuita Zana katika Sampling**: Hati za Sampling zilisasishwa ili zijumuishe `tools` na `toolChoice` vigezo vya kuita zana kunakoongozwa na modeli wakati wa maombi ya sampling
- **Uchochezi wa URL Mode**: Hati kuhusu uchochezi unaotegemea URL kwa mawasiliano ya nje ya wavuti yaliyoanzishwa na seva ziliongezwa
- **Kazi (Ya majaribio)**: Imeongezwa sehemu mpya inayoeleza kipengele cha majaribio cha Tasks kwa vifungashio vya utekelezaji endelevu na urejeshaji wa matokeo ulioahirishwa
- **Usaidizi wa Ikoni**: Imebainishwa kuwa zana, rasilimali, violezo vya rasilimali na vidokezo sasa vinaweza kujumuisha ikoni kama metadata ya ziada

#### Masasisho ya Hati
- **README.md**: Imeongezwa rejeleo la toleo la MCP Specification 2025-11-25 na maelezo kuhusu utoaji wa matoleo kulingana na tarehe
- **study_guide.md**: Ramani ya mtaala imesasishwa ili kujumuisha Tasks na Tool Annotations katika sehemu ya Dhana Kuu; muhuri wa muda wa hati umesasishwa

#### Uthibitishaji wa Uzingatiaji wa Vipimo
- **Toleo la Itifaki**: Imethibitishwa kuwa marejeleo yote ya hati yanahusu MCP Specification 2025-11-25 ya sasa
- **Ulinganifu wa Usanifu**: Imethibitishwa usanifu wa tabaka mbili (Tabaka la Data + Tabaka la Usafirishaji) usahihi wa hati
- **Nyaraka za Vipengele vya Msingi**: Imethibitishwa vipengele vya msingi vya seva (Resources, Prompts, Tools) na vipengele vya msingi vya mteja (Sampling, Elicitation, Logging, Roots)
- **Mbinu za Usafirishaji**: Imethibitishwa usahihi wa hati za usafirishaji za STDIO na Streamable HTTP
- **Mwongozo wa Usalama**: Imethibitishwa kuwa mwongozo unaendana na hati ya sasa ya MCP Security Best Practices

#### Vipengele Muhimu vya MCP 2025-11-25 Vilivyoandikwa
- **Ugunduzi wa OpenID Connect**: Ugunduzi wa seva ya uthibitishaji kupitia OIDC
- **Nyaraka za Metadata za Kitambulisho cha Mteja cha OAuth**: Mbinu ya usajili wa mteja inayopendekezwa
- **JSON Schema 2020-12**: Lahaja chaguomsingi ya MCP schema definitions
- **Mfumo wa Viwango vya SDK**: Mahitaji rasmi ya usaidizi na matengenezo ya vipengele vya SDK
- **Muundo wa Utawala**: Vikundi vya Kazi na Vikundi vya Maslahi vimewekwa rasmi katika utawala wa MCP

### Sasisho Kubwa la Nyaraka za Usalama (02-Security/)

#### Warsha ya MCP Security Summit (Sherpa) Ujumuishaji
- **Nyenzo Mpya ya Mafunzo ya Vitendo**: Imeongezwa ujumuishaji wa kina na [Warsha ya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) katika nyaraka zote za usalama
- **Wigo wa Njia ya Safari**: Imeandikwa maendeleo kamili ya kutoka kambi moja hadi nyingine, kutoka Base Camp hadi Summit
- **Ulinganifu na OWASP**: Mwongozo wote wa usalama sasa unahusishwa na hatari zilizo katika OWASP MCP Azure Security Guide

#### Ujumuishaji wa OWASP MCP Top 10
- **Sehemu Mpya**: Jedwali la hatari za usalama za OWASP MCP Top 10 pamoja na hatua za kukabiliana nazo za Azure limeongezwa kwenye Security README kuu
- **Nyaraka Zinazotegemea Hatari**: mcp-security-controls-2025.md imesasishwa na marejeleo ya hatari za OWASP MCP kwa kila eneo la usalama
- **Usanifu wa Marejeleo**: Imeunganishwa na usanifu wa marejeleo na mifumo ya utekelezaji ya OWASP MCP Azure Security Guide

#### Faili za Usalama Zilizosasishwa
- **README.md**: Muhtasari wa Sherpa Workshop, jedwali la njia ya safari, muhtasari wa hatari za OWASP MCP Top 10, na sehemu ya mafunzo ya vitendo vimeongezwa
- **mcp-security-controls-2025.md**: Kichwa kimesasishwa hadi Februari 2026, na marejeleo ya hatari za OWASP yameongezwa (MCP01-MCP08), na kutolingana kwa toleo la vipimo kumerekebishwa
- **mcp-security-best-practices-2025.md**: Sehemu ya nyenzo za Sherpa na OWASP imeongezwa, na muhuri wa muda umesasishwa
- **mcp-best-practices.md**: Sehemu ya mafunzo ya vitendo yenye viungo vya Sherpa na OWASP imeongezwa
- **azure-content-safety-implementation.md**: Rejeleo la OWASP MCP06, ulinganifu na Sherpa Camp 3, na sehemu ya nyenzo za ziada vimeongezwa

#### Viungo Vipya vya Nyenzo Vilivyoongezwa
- [Warsha ya MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Kurasa mahususi za hatari za OWASP MCP (MCP01-MCP10)

### Ulinganifu wa MCP Specification 2025-11-25 Katika Mtaala Wote

#### Moduli 03 - Kuanza
- **Nyaraka za SDK**: Go SDK imeongezwa kwenye orodha rasmi ya SDK; marejeleo yote ya SDK yamesasishwa ili yaendane na MCP Specification 2025-11-25
- **Ufafanuzi wa Usafirishaji**: Maelezo ya usafirishaji wa STDIO na HTTP Streaming yamesasishwa kwa marejeleo wazi ya vipimo

#### Moduli 04 - Utekelezaji wa Vitendo
- **Masasisho ya SDK**: Go SDK imeongezwa; orodha ya SDK imesasishwa na rejeleo la toleo la vipimo
- **Vipimo vya Uidhinishaji**: Kiungo cha MCP Authorization specification kimesasishwa hadi toleo la sasa la 2025-11-25

#### Moduli 05 - Mada za Kina
- **Vipengele Vipya**: Dokezo kuhusu vipengele vipya vya MCP Specification 2025-11-25 limeongezwa (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Nyenzo za Usalama**: Viungo vya OWASP MCP Top 10 na Sherpa workshop vimeongezwa kwenye marejeleo ya ziada

#### Moduli 06 - Michango ya Jamii
- **Orodha ya SDK**: Swift na Rust SDKs zimeongezwa; kiungo cha vipimo kimesasishwa hadi 2025-11-25
- **Rejeleo la Vipimo**: Kiungo cha MCP Specification kimesasishwa kuwa URL ya moja kwa moja ya vipimo

#### Moduli 07 - Mafunzo Kutokana na Matumizi ya Awali
- **Masasisho ya Nyenzo**: Kiungo cha MCP Specification 2025-11-25 na OWASP MCP Top 10 vimeongezwa kwenye nyenzo za ziada

#### Moduli 08 - Mbinu Bora
- **Toleo la Vipimo**: Rejeleo la MCP Specification limesasishwa hadi 2025-11-25
- **Nyenzo za Usalama**: OWASP MCP Top 10 na Sherpa workshop zimeongezwa kwenye marejeleo ya ziada

#### Moduli 10 - Kurahisisha Mitiririko ya Kazi ya AI
- **Sasisho la Beji**: Beji ya toleo la MCP imebadilishwa kutoka toleo la SDK (1.9.3) hadi toleo la vipimo (2025-11-25)
- **Viungo vya Nyenzo**: Kiungo cha MCP Specification kimesasishwa; OWASP MCP Top 10 imeongezwa

#### Moduli 11 - Maabara ya Vitendo ya Seva ya MCP
- **Rejeleo la Vipimo**: Kiungo cha MCP Specification kimesasishwa hadi toleo la 2025-11-25
- **Nyenzo za Usalama**: OWASP MCP Top 10 imeongezwa kwenye nyenzo rasmi

## Desemba 18, 2025

### Sasisho la Nyaraka za Usalama - MCP Specification 2025-11-25

#### MCP Security Best Practices (02-Security/mcp-best-practices.md) - Sasisho la Toleo la Vipimo
- **Sasisho la Toleo la Itifaki**: Imesasishwa ili kurejelea MCP Specification 2025-11-25 ya hivi karibuni (iliyotolewa Novemba 25, 2025)
  - Marejeleo yote ya toleo la vipimo yamesasishwa kutoka 2025-06-18 hadi 2025-11-25
  - Marejeleo ya tarehe ya hati yamesasishwa kutoka Agosti 18, 2025 hadi Desemba 18, 2025
  - Imethibitishwa kuwa URL zote za vipimo zinaelekeza kwenye nyaraka za sasa
- **Uthibitishaji wa Maudhui**: Uthibitishaji wa kina wa mbinu bora za usalama dhidi ya viwango vya hivi karibuni
  - **Suluhisho za Usalama za Microsoft**: Istilahi na viungo vya sasa vya Prompt Shields vimethibitishwa (zamani ziliitwa "Jailbreak risk detection"), Azure Content Safety, Microsoft Entra ID, na Azure Key Vault
  - **Usalama wa OAuth 2.1**: Imethibitishwa kuwa unalingana na mbinu bora za hivi karibuni za usalama wa OAuth
  - **Viwango vya OWASP**: Imethibitishwa kuwa marejeleo ya OWASP Top 10 for LLMs bado ni ya sasa
  - **Huduma za Azure**: Viungo vyote vya nyaraka za Microsoft Azure na mbinu bora vimethibitishwa
- **Ulinganifu wa Viwango**: Viwango vyote vya usalama vilivyorejelewa vimethibitishwa kuwa vya sasa
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - OAuth 2.1 Security Best Practices
  - Mifumo ya usalama na uzingatiaji wa Azure
- **Nyenzo za Utekelezaji**: Viungo na nyenzo zote za miongozo ya utekelezaji vimethibitishwa
  - Miundo ya uthibitishaji ya Azure API Management
  - Miongozo ya ujumuishaji wa Microsoft Entra ID
  - Usimamizi wa siri wa Azure Key Vault
  - Mifumo ya DevSecOps na suluhisho za ufuatiliaji

### Uhakikisho wa Ubora wa Nyaraka
- **Uzingatiaji wa Vipimo**: Imehakikisha kuwa mahitaji yote ya lazima ya usalama ya MCP (LAZIMA/HAIRUHUSIWI) yanaendana na vipimo vya hivi karibuni
- **Usasa wa Nyenzo**: Viungo vyote vya nje vya nyaraka za Microsoft, viwango vya usalama na miongozo ya utekelezaji vimethibitishwa
- **Ujumuishaji wa Mbinu Bora**: Imethibitishwa kuwa kuna ufafanuzi wa kina wa uthibitishaji, uidhinishaji, vitisho mahususi vya AI, usalama wa mnyororo wa ugavi na mifumo ya biashara

## Oktoba 6, 2025

### Upanuzi wa Sehemu ya Kuanza – Matumizi ya Kina ya Seva na Uthibitishaji Rahisi

#### Matumizi ya Kina ya Seva (03-GettingStarted/10-advanced)
- **Sura Mpya Imeongezwa**: Mwongozo wa kina wa matumizi ya hali ya juu ya seva ya MCP umeanzishwa, ukijumuisha usanifu wa seva za kawaida na za kiwango cha chini.
  - **Seva za Kawaida dhidi ya za Kiwango cha Chini**: Ulinganisho wa kina na mifano ya msimbo katika Python na TypeScript kwa mbinu zote mbili.
  - **Muundo Unaotegemea Vishughulikiaji**: Maelezo ya usimamizi wa zana unaotegemea vishughulikiaji/rasilimali/na vidokezo kwa ajili ya utekelezaji wa seva unaoweza kupanuka na kunyumbulika.
  - **Miundo ya Vitendo**: Mifano ya hali halisi inayoonyesha mahali ambapo miundo ya seva ya kiwango cha chini hufaa kwa vipengele na usanifu wa hali ya juu.

#### Uthibitishaji Rahisi (03-GettingStarted/11-simple-auth)
- **Sura Mpya Imeongezwa**: Mwongozo wa hatua kwa hatua wa kutekeleza uthibitishaji rahisi katika seva za MCP.
  - **Dhana za Uthibitishaji**: Maelezo yaliyo wazi ya tofauti kati ya uthibitishaji na uidhinishaji, pamoja na ushughulikiaji wa vitambulisho.
  - **Utekelezaji wa Uthibitishaji Rahisi**: Miundo ya uthibitishaji inayotegemea middleware katika Python (Starlette) na TypeScript (Express), pamoja na sampuli za msimbo.
  - **Kuelekea Usalama wa Hali ya Juu**: Mwongozo wa kuanza na uthibitishaji rahisi na kuendelea hadi OAuth 2.1 na RBAC, ukiwa na marejeleo ya moduli za usalama wa hali ya juu.

Nyongeza hizi zinatoa mwongozo wa vitendo wa kujenga utekelezaji thabiti zaidi, salama zaidi na unaonyumbulika wa seva za MCP, na kuunganisha dhana za msingi na miundo ya hali ya juu ya matumizi ya uzalishaji.

## Septemba 29, 2025

### Maabara za Ujumuishaji wa Hifadhidata za Seva ya MCP - Njia Kamili ya Kujifunza kwa Vitendo

#### 11-MCPServerHandsOnLabs - Mtaala Mpya Kamili wa Ujumuishaji wa Hifadhidata
- **Njia Kamili ya Kujifunza yenye Maabara 13**: Mtaala wa kina wa vitendo umeongezwa kwa ajili ya kujenga seva za MCP zilizo tayari kwa uzalishaji zenye ujumuishaji wa hifadhidata ya PostgreSQL
  - **Utekelezaji wa Ulimwengu Halisi**: Matumizi ya uchanganuzi wa Zava Retail yanayoonyesha miundo ya kiwango cha biashara
  - **Mfuatano wa Kujifunza Uliopangwa**:
    - **Maabara 00-03: Misingi** - Utangulizi, Usanifu Mkuu, Usalama na Wapangaji Wengi, Usanidi wa Mazingira
    - **Maabara 04-06: Kujenga Seva ya MCP** - Muundo na Skima ya Hifadhidata, Utekelezaji wa Seva ya MCP, Utengenezaji wa Zana  
    - **Maabara 07-09: Vipengele vya Hali ya Juu** - Ujumuishaji wa Utafutaji wa Kisemantiki, Majaribio na Utatuzi wa Hitilafu, Ujumuishaji wa VS Code
    - **Maabara 10-12: Uzalishaji na Mbinu Bora** - Mikakati ya Uwekaji, Ufuatiliaji na Uangalizi, Mbinu Bora na Uboreshaji
  - **Teknolojia za Biashara**: Mfumo wa FastMCP, PostgreSQL yenye pgvector, Azure OpenAI embeddings, Azure Container Apps, Application Insights
  - **Vipengele vya Hali ya Juu**: Usalama wa Kiwango cha Safu (RLS), utafutaji wa kisemantiki, ufikiaji wa data wa wapangaji wengi, vekta za embeddings, ufuatiliaji wa wakati halisi

#### Usanifishaji wa Istilahi - Kubadilisha Moduli kuwa Maabara
- **Sasisho Kamili la Nyaraka**: Faili zote za README katika 11-MCPServerHandsOnLabs zimesasishwa kwa utaratibu ili kutumia istilahi ya "Maabara" badala ya "Moduli"
  - **Vichwa vya Sehemu**: "What This Module Covers" imesasishwa kuwa "What This Lab Covers" katika maabara zote 13
  - **Maelezo ya Maudhui**: "This module provides..." imebadilishwa kuwa "This lab provides..." katika nyaraka zote
  - **Malengo ya Kujifunza**: "By the end of this module..." imesasishwa kuwa "By the end of this lab..." 
  - **Viungo vya Urambazaji**: Marejeleo yote ya "Module XX:" yamebadilishwa kuwa "Lab XX:" katika marejeleo mtambuka na urambazaji
  - **Ufuatiliaji wa Kukamilisha**: "After completing this module..." imesasishwa kuwa "After completing this lab..."
  - **Marejeleo ya Kiufundi Yaliyohifadhiwa**: Marejeleo ya moduli za Python katika faili za usanidi yamehifadhiwa (kwa mfano, `"module": "mcp_server.main"`)

#### Uboreshaji wa Mwongozo wa Masomo (study_guide.md)
- **Ramani ya Mtaala Inayoonekana**: Sehemu mpya ya "11. Maabara za Ujumuishaji wa Hifadhidata" yenye taswira ya kina ya muundo wa maabara imeongezwa
- **Muundo wa Hifadhi**: Imesasishwa kutoka sehemu kuu kumi hadi kumi na moja, ikiwa na maelezo ya kina ya 11-MCPServerHandsOnLabs
- **Mwongozo wa Njia ya Kujifunza**: Maelekezo ya urambazaji yameboreshwa ili kujumuisha sehemu 00-11
- **Ujumuishaji wa Teknolojia**: Maelezo ya FastMCP, PostgreSQL na ujumuishaji wa huduma za Azure yameongezwa
- **Matokeo ya Kujifunza**: Msisitizo umewekwa kwenye utengenezaji wa seva zilizo tayari kwa uzalishaji, miundo ya ujumuishaji wa hifadhidata na usalama wa kiwango cha biashara

#### Uboreshaji wa Muundo wa README Kuu
- **Istilahi Inayotegemea Maabara**: README.md kuu katika 11-MCPServerHandsOnLabs imesasishwa ili kutumia muundo wa "Maabara" kwa uthabiti
- **Mpangilio wa Njia ya Kujifunza**: Maendeleo yaliyo wazi kutoka dhana za msingi, kupitia utekelezaji wa hali ya juu, hadi uwekaji wa uzalishaji
- **Mkazo wa Ulimwengu Halisi**: Msisitizo kwenye ujifunzaji wa vitendo kwa kutumia miundo na teknolojia za kiwango cha biashara

### Maboresho ya Ubora na Uthabiti wa Nyaraka
- **Msisitizo wa Kujifunza kwa Vitendo**: Mbinu ya vitendo inayotegemea maabara imesisitizwa zaidi katika nyaraka zote
- **Msisitizo wa Miundo ya Biashara**: Utekelezaji ulio tayari kwa uzalishaji na masuala ya usalama wa biashara yameangaziwa
- **Ujumuishaji wa Teknolojia**: Ufafanuzi wa kina wa huduma za kisasa za Azure na miundo ya ujumuishaji wa AI
- **Mfuatano wa Kujifunza**: Njia iliyo wazi na iliyopangwa kutoka dhana za msingi hadi uwekaji wa uzalishaji

## Septemba 26, 2025

### Uboreshaji wa Uchunguzi Kifani - Ujumuishaji wa GitHub MCP Registry

#### Uchunguzi Kifani (09-CaseStudy/) - Msisitizo wa Ukuzaji wa Mfumo Ikolojia
- **README.md**: Uchunguzi kifani wa GitHub MCP Registry umepanuliwa kwa kiasi kikubwa na maelezo ya kina
  - **Uchunguzi Kifani wa GitHub MCP Registry**: Uchunguzi kifani mpya wa kina unaochunguza uzinduzi wa GitHub MCP Registry mnamo Septemba 2025
    - **Uchambuzi wa Tatizo**: Uchunguzi wa kina wa changamoto za ugunduzi na uwekaji wa seva za MCP zilizotawanyika
    - **Usanifu wa Suluhisho**: Mbinu ya GitHub ya sajili kuu inayowezesha usakinishaji wa VS Code kwa kubofya mara moja
    - **Athari kwa Biashara**: Maboresho yanayoweza kupimwa katika uanzishaji wa wasanidi programu na tija
    - **Thamani ya Kimkakati**: Msisitizo kwenye uwekaji wa mawakala wa moduli na ushirikiano kati ya zana mbalimbali
    - **Ukuzaji wa Mfumo Ikolojia**: Kuwekwa kama jukwaa la msingi la ujumuishaji wa kiwakala
  - **Muundo wa Uchunguzi Kifani Ulioboreshwa**: Uchunguzi kifani wote saba wamesasishwa kwa mpangilio unaolingana na maelezo ya kina
    - Azure AI Travel Agents: Msisitizo kwenye uratibu wa mawakala wengi
    - Azure DevOps Integration: Msisitizo kwenye uwekaji otomatiki wa mtiririko wa kazi
    - Real-Time Documentation Retrieval: Utekelezaji wa mteja wa koni ya Python
    - Interactive Study Plan Generator: Programu ya wavuti ya mazungumzo ya Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Hitimisho la Kina**: Sehemu ya hitimisho iliyoandikwa upya, ikionyesha tafiti saba za matukio zinazohusu vipengele mbalimbali vya utekelezaji wa MCP
    - Ujumuishaji wa Biashara, Uratibu wa Mawakala Wengi, Tija ya Wasanidi Programu
    - Uendelezaji wa Mfumo-Ikolojia, Uainishaji wa Programu za Kielimu
    - Maarifa yaliyoboreshwa kuhusu mifumo ya usanifu, mikakati ya utekelezaji na mbinu bora
    - Mkazo kwa MCP kama itifaki iliyokomaa na iliyo tayari kwa uzalishaji

#### Masasisho ya Mwongozo wa Masomo (study_guide.md)
- **Ramani ya Mtaala Inayoonekana**: Ramani ya mawazo imesasishwa ili kujumuisha GitHub MCP Registry katika sehemu ya Tafiti za Kesi
- **Maelezo ya Tafiti za Kesi**: Maelezo ya jumla yameboreshwa na kuwa uchanganuzi wa kina wa tafiti saba za kesi
- **Muundo wa Hifadhi**: Sehemu ya 10 imesasishwa ili kuonyesha wigo mpana wa tafiti za kesi pamoja na maelezo mahususi ya utekelezaji
- **Ujumuishaji wa Kumbukumbu ya Mabadiliko**: Ingizo la tarehe 26 Septemba 2025 limeongezwa, likirekodi kuongezwa kwa GitHub MCP Registry na maboresho ya tafiti za kesi
- **Masasisho ya Tarehe**: Muhuri wa muda wa sehemu ya chini ya ukurasa umesasishwa ili kuonyesha marekebisho ya hivi karibuni (26 Septemba 2025)

### Maboresho ya Ubora wa Nyaraka
- **Uboreshaji wa Ulinganifu**: Muundo na upangaji wa tafiti za kesi vimesawazishwa katika mifano yote saba
- **Ujumuishaji wa Kina**: Sasa tafiti za kesi zinajumuisha hali za biashara, tija ya wasanidi programu na uendelezaji wa mfumo-ikolojia
- **Mwelekeo wa Kimkakati**: Mkazo umeongezwa kwa MCP kama jukwaa la msingi la kupeleka mifumo ya mawakala
- **Ujumuishaji wa Nyenzo**: Nyenzo za ziada zimesasishwa ili kujumuisha kiungo cha GitHub MCP Registry

## 15 Septemba 2025

### Upanuzi wa Mada za Kina - Usafirishaji Maalum na Uhandisi wa Muktadha

#### Usafirishaji Maalum wa MCP (05-AdvancedTopics/mcp-transport/) - Mwongozo Mpya wa Utekelezaji wa Kina
- **README.md**: Mwongozo kamili wa utekelezaji wa mbinu maalum za usafirishaji wa MCP
  - **Usafirishaji wa Azure Event Grid**: Utekelezaji wa kina wa usafirishaji usiohitaji seva, unaoendeshwa na matukio
    - Mifano ya C#, TypeScript na Python pamoja na ujumuishaji wa Azure Functions
    - Miundo ya usanifu inayoendeshwa na matukio kwa suluhisho za MCP zinazoweza kupanuliwa
    - Vipokezi vya Webhook na ushughulikiaji wa ujumbe unaosukumwa
  - **Usafirishaji wa Azure Event Hubs**: Utekelezaji wa usafirishaji wa utiririshaji wenye uwezo wa juu
    - Uwezo wa utiririshaji wa wakati halisi kwa hali zinazohitaji ucheleweshaji mdogo
    - Mikakati ya ugawaji na usimamizi wa vituo vya ukaguzi
    - Uwekaji wa ujumbe katika makundi na uboreshaji wa utendaji
  - **Miundo ya Ujumuishaji wa Biashara**: Mifano ya usanifu iliyo tayari kwa uzalishaji
    - Uchakataji wa MCP uliosambazwa katika Azure Functions nyingi
    - Miundo mseto ya usafirishaji inayochanganya aina nyingi za usafirishaji
    - Uimara wa ujumbe, kutegemewa na mikakati ya kushughulikia hitilafu
  - **Usalama na Ufuatiliaji**: Ujumuishaji wa Azure Key Vault na miundo ya ufuatiliaji
    - Uthibitishaji wa utambulisho unaosimamiwa na ufikiaji wenye ruhusa za chini kabisa
    - Data za Application Insights na ufuatiliaji wa utendaji
    - Vivunja-mzunguko na miundo ya kustahimili hitilafu
  - **Mifumo ya Upimaji**: Mikakati ya kina ya kupima usafirishaji maalum
    - Upimaji wa vipande kwa kutumia vitu mbadala vya majaribio na mifumo ya uigaji
    - Upimaji wa ujumuishaji kwa Azure Test Containers
    - Mazingatio ya upimaji wa utendaji na mzigo

#### Uhandisi wa Muktadha (05-AdvancedTopics/mcp-contextengineering/) - Nidhamu Inayoibukia ya AI
- **README.md**: Uchunguzi wa kina wa uhandisi wa muktadha kama eneo linaloibukia
  - **Kanuni za Msingi**: Kushiriki muktadha kikamilifu, kufahamu maamuzi ya hatua na kusimamia dirisha la muktadha
  - **Ulinganifu na Itifaki ya MCP**: Jinsi usanifu wa MCP unavyoshughulikia changamoto za uhandisi wa muktadha
    - Vikomo vya dirisha la muktadha na mikakati ya upakiaji wa hatua kwa hatua
    - Kubaini umuhimu na kupata muktadha kwa nguvu
    - Ushughulikiaji wa muktadha wa aina nyingi na masuala ya usalama
  - **Mbinu za Utekelezaji**: Miundo ya uzi mmoja dhidi ya miundo ya mawakala wengi
    - Mbinu za kugawa na kuweka kipaumbele kwa muktadha
    - Mikakati ya upakiaji wa muktadha hatua kwa hatua na ufinyazo
    - Mbinu za muktadha zenye tabaka na uboreshaji wa urejeshaji
  - **Mfumo wa Upimaji**: Vipimo vinavyoibukia vya kutathmini ufanisi wa muktadha
    - Ufanisi wa ingizo, utendaji, ubora na masuala ya uzoefu wa mtumiaji
    - Mbinu za majaribio za kuboresha muktadha
    - Uchambuzi wa hitilafu na mbinu za uboreshaji

#### Masasisho ya Urambazaji wa Mtaala (README.md)
- **Muundo wa Moduli Ulioboreshwa**: Jedwali la mtaala limesasishwa ili kujumuisha mada mpya za kina
  - Uhandisi wa Muktadha umeongezwa (5.14) na Usafirishaji Maalum (5.15) maingizo
  - Uumbizaji na viungo vya urambazaji vimewianishwa katika moduli zote
  - Maelezo yamesasishwa ili kuonyesha wigo wa sasa wa maudhui

### Maboresho ya Muundo wa Saraka
- **Usawazishaji wa Majina**: "mcp transport" limepewa jina "mcp-transport" ili kuendana na folda nyingine za mada za kina
- **Upangaji wa Maudhui**: Folda zote za 05-AdvancedTopics sasa zinafuata muundo thabiti wa majina (mcp-[topic])

### Maboresho ya Ubora wa Nyaraka
- **Ulinganifu na Vipimo vya MCP**: Maudhui yote mapya yanarejelea MCP Specification 2025-06-18 ya sasa
- **Mifano ya Lugha Nyingi**: Mifano kamili ya msimbo katika C#, TypeScript na Python
- **Mkazo wa Biashara**: Miundo iliyo tayari kwa uzalishaji na ujumuishaji wa wingu la Azure kote
- **Nyaraka Zinazoonekana**: Michoro ya Mermaid kwa taswira ya usanifu na mtiririko

## 18 Agosti 2025

### Sasisho Kamili la Nyaraka - Viwango vya MCP 2025-06-18

#### Mbinu Bora za Usalama wa MCP (02-Security/) - Usasishaji Kamili
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Imeandikwa upya kabisa ili kuendana na MCP Specification 2025-06-18
  - **Mahitaji ya Lazima**: Mahitaji ya lazima ya MUST/MUST NOT kutoka kwenye vipimo rasmi yameongezwa yakiwa na viashiria vinavyoonekana wazi
  - **Mbinu 12 za Msingi za Usalama**: Orodha ya vipengee 15 imepangwa upya kuwa nyanja za kina za usalama
    - Usalama wa Tokeni na Uthibitishaji pamoja na ujumuishaji wa mtoa huduma wa utambulisho wa nje
    - Usimamizi wa Kikao na Usalama wa Usafirishaji pamoja na mahitaji ya kriptografia
    - Ulinzi Dhidi ya Vitisho Mahususi vya AI pamoja na ujumuishaji wa Microsoft Prompt Shields
    - Udhibiti wa Ufikiaji na Ruhusa kwa kufuata kanuni ya ruhusa za chini kabisa
    - Usalama wa Maudhui na Ufuatiliaji pamoja na ujumuishaji wa Azure Content Safety
    - Usalama wa Msururu wa Ugavi pamoja na uthibitishaji wa kina wa vipengele
    - Usalama wa OAuth na Kuzuia Shambulio la Naibu Aliyechanganyikiwa kwa utekelezaji wa PKCE
    - Mwitikio kwa Matukio na Urejeshaji pamoja na uwezo wa kiotomatiki
    - Uzingatiaji na Utawala unaolingana na kanuni
    - Vidhibiti vya Kina vya Usalama pamoja na usanifu wa zero trust
    - Ujumuishaji wa Mfumo-Ikolojia wa Usalama wa Microsoft pamoja na suluhisho za kina
    - Mabadiliko Endelevu ya Usalama pamoja na mbinu zinazobadilika
  - **Suluhisho za Usalama za Microsoft**: Mwongozo wa ujumuishaji umeboreshwa kwa Prompt Shields, Azure Content Safety, Entra ID na GitHub Advanced Security
  - **Nyenzo za Utekelezaji**: Viungo vya kina vya nyenzo vimeainishwa chini ya Nyaraka Rasmi za MCP, Suluhisho za Usalama za Microsoft, Viwango vya Usalama na Miongozo ya Utekelezaji

#### Vidhibiti vya Kina vya Usalama (02-Security/) - Utekelezaji wa Biashara
- **MCP-SECURITY-CONTROLS-2025.md**: Imefanyiwa marekebisho kamili kwa mfumo wa usalama wa kiwango cha biashara
  - **Nyanja 9 za Kina za Usalama**: Imepanuliwa kutoka vidhibiti vya msingi hadi mfumo wa kina wa biashara
    - Uthibitishaji na Uidhinishaji wa Kina pamoja na ujumuishaji wa Microsoft Entra ID
    - Vidhibiti vya Usalama wa Tokeni na Kuzuia Upitishaji wa Tokeni pamoja na uthibitishaji wa kina
    - Vidhibiti vya Usalama wa Kikao pamoja na uzuiaji wa utekaji
    - Vidhibiti vya Usalama Mahususi kwa AI pamoja na uzuiaji wa uingizaji wa maagizo hasidi na sumu ya zana
    - Uzuiaji wa Shambulio la Naibu Aliyechanganyikiwa pamoja na usalama wa proksi ya OAuth
    - Usalama wa Utekelezaji wa Zana pamoja na uendeshaji kwenye sanduku la mchanga na utengaji
    - Vidhibiti vya Usalama wa Msururu wa Ugavi pamoja na uthibitishaji wa vitegemezi
    - Vidhibiti vya Ufuatiliaji na Ugunduzi pamoja na ujumuishaji wa SIEM
    - Mwitikio kwa Matukio na Urejeshaji pamoja na uwezo wa kiotomatiki
  - **Mifano ya Utekelezaji**: Vitalu vya kina vya usanidi wa YAML na mifano ya msimbo vimeongezwa
  - **Ujumuishaji wa Suluhisho za Microsoft**: Ujumuishaji wa kina wa huduma za usalama za Azure, GitHub Advanced Security na usimamizi wa utambulisho wa biashara

#### Usalama wa Mada za Kina (05-AdvancedTopics/mcp-security/) - Utekelezaji Ulio Tayari kwa Uzalishaji
- **README.md**: Imeandikwa upya kabisa kwa ajili ya utekelezaji wa usalama wa biashara
  - **Ulinganifu na Vipimo vya Sasa**: Imesasishwa ili kuendana na MCP Specification 2025-06-18 pamoja na mahitaji ya lazima ya usalama
  - **Uthibitishaji Ulioboreshwa**: Ujumuishaji wa Microsoft Entra ID pamoja na mifano ya kina ya .NET na Java Spring Security
  - **Ujumuishaji wa Usalama wa AI**: Utekelezaji wa Microsoft Prompt Shields na Azure Content Safety pamoja na mifano ya kina ya Python
  - **Kupunguza Vitisho vya Kina**: Mifano ya kina ya utekelezaji kwa ajili ya
    - Kuzuia Shambulio la Naibu Aliyechanganyikiwa kwa PKCE na uthibitishaji wa idhini ya mtumiaji
    - Kuzuia Upitishaji wa Tokeni kwa uthibitishaji wa hadhira na usimamizi salama wa tokeni
    - Kuzuia Utekaji wa Kikao kwa uunganishaji wa kriptografia na uchanganuzi wa kitabia
  - **Ujumuishaji wa Usalama wa Biashara**: Ufuatiliaji wa Azure Application Insights, mifumo ya ugunduzi wa vitisho na usalama wa msururu wa ugavi
  - **Orodha Hakiki ya Utekelezaji**: Tofauti zilizo wazi kati ya vidhibiti vya usalama vya lazima na vinavyopendekezwa, pamoja na manufaa ya mfumo-ikolojia wa usalama wa Microsoft

### Ubora wa Nyaraka na Ulinganifu wa Viwango
- **Marejeleo ya Vipimo**: Marejeleo yote yamesasishwa ili yaelekeze kwenye MCP Specification 2025-06-18 ya sasa
- **Mfumo-Ikolojia wa Usalama wa Microsoft**: Mwongozo wa ujumuishaji umeboreshwa katika nyaraka zote za usalama
- **Utekelezaji wa Kivitendo**: Mifano ya kina ya msimbo wa .NET, Java na Python pamoja na miundo ya biashara imeongezwa
- **Upangaji wa Nyenzo**: Uainishaji wa kina wa nyaraka rasmi, viwango vya usalama na miongozo ya utekelezaji
- **Viashiria Vinavyoonekana**: Uwekaji alama ulio wazi wa mahitaji ya lazima dhidi ya mbinu zinazopendekezwa


#### Dhana za Msingi (01-CoreConcepts/) - Usasishaji Kamili
- **Sasisho la Toleo la Itifaki**: Imesasishwa ili kurejelea MCP Specification 2025-06-18 ya sasa kwa kutumia uwekaji matoleo unaotegemea tarehe (umbizo la YYYY-MM-DD)
- **Uboreshaji wa Usanifu**: Maelezo ya Hosts, Clients na Servers yameboreshwa ili kuonyesha miundo ya sasa ya usanifu wa MCP
  - Hosts sasa zimefafanuliwa wazi kuwa programu za AI zinazoratibu miunganisho mingi ya wateja wa MCP
  - Clients zimeelezwa kama viunganishi vya itifaki vinavyodumisha uhusiano wa seva moja kwa moja
  - Servers zimeboreshwa kwa hali za uwekaji za ndani dhidi ya za mbali
- **Upangaji Upya wa Primitives**: Marekebisho kamili ya primitives za seva na mteja
  - Primitives za Seva: Rasilimali (vyanzo vya data), Vidokezo (violezo), Zana (vitendaji vinavyoweza kutekelezwa) pamoja na maelezo na mifano ya kina
  - Primitives za Mteja: Sampling (ukamilishaji wa LLM), Elicitation (ingizo la mtumiaji), Logging (utatuzi wa hitilafu/ufuatiliaji)
  - Imesasishwa kwa ugunduzi wa sasa (`*/list`), urejeshaji (`*/get`), na utekelezaji (`*/call`) wa mifumo ya mbinu
- **Usanifu wa Itifaki**: Muundo wa usanifu wa tabaka mbili umeanzishwa
  - Tabaka la Data: Msingi wa JSON-RPC 2.0 wenye usimamizi wa mzunguko wa maisha na primitives
  - Tabaka la Usafirishaji: STDIO (la ndani) na Streamable HTTP pamoja na SSE (la mbali) mbinu za usafirishaji
- **Mfumo wa Usalama**: Kanuni za kina za usalama zinazojumuisha idhini wazi ya mtumiaji, ulinzi wa faragha ya data, usalama wa utekelezaji wa zana na usalama wa tabaka la usafirishaji
- **Miundo ya Mawasiliano**: Ujumbe wa itifaki umesasishwa ili kuonyesha mtiririko wa uanzishaji, ugunduzi, utekelezaji na arifa
- **Mifano ya Msimbo**: Mifano ya lugha nyingi imesasishwa (.NET, Java, Python, JavaScript) ili kuonyesha miundo ya sasa ya MCP SDK

#### Usalama (02-Security/) - Marekebisho ya Kina ya Usalama  
- **Ulinganifu wa Viwango**: Ulinganifu kamili na mahitaji ya usalama ya MCP Specification 2025-06-18
- **Mageuzi ya Uthibitishaji**: Mageuzi kutoka seva maalum za OAuth hadi ugawaji wa uthibitishaji kwa watoa huduma wa utambulisho wa nje yameandikwa (Microsoft Entra ID)
- **Uchambuzi wa Vitisho Mahususi kwa AI**: Wigo wa vekta za kisasa za mashambulio ya AI umeimarishwa
  - Hali za kina za mashambulio ya prompt injection pamoja na mifano halisi
  - Mbinu za kutia sumu zana na mifumo ya mashambulio ya "rug pull"
  - Mashambulio ya kutia sumu kwenye dirisha la muktadha na ya kuchanganya modeli
- **Suluhisho za Usalama wa AI za Microsoft**: Ujumuishaji wa kina wa mfumo-ikolojia wa usalama wa Microsoft
  - AI Prompt Shields pamoja na mbinu za kina za ugunduzi, kuangazia na vitenganishi
  - Miundo ya ujumuishaji wa Azure Content Safety
  - GitHub Advanced Security kwa ajili ya ulinzi wa msururu wa ugavi
- **Kupunguza Vitisho vya Kina**: Vidhibiti vya kina vya usalama kwa ajili ya
  - Utekaji wa kikao wenye hali za mashambulio mahususi kwa MCP na mahitaji ya kriptografia ya vitambulisho vya kikao
  - Matatizo ya naibu aliyechanganyikiwa katika hali za proksi za MCP pamoja na mahitaji ya idhini wazi
  - Udhaifu wa upitishaji wa tokeni pamoja na vidhibiti vya lazima vya uthibitishaji
- **Usalama wa Msururu wa Ugavi**: Wigo wa msururu wa ugavi wa AI umepanuliwa ili kujumuisha modeli za msingi, huduma za embeddings, watoa huduma wa muktadha na API za wahusika wengine
- **Usalama wa Msingi**: Ujumuishaji umeimarishwa kwa miundo ya usalama wa biashara, ikijumuisha usanifu wa zero trust na mfumo-ikolojia wa usalama wa Microsoft
- **Upangaji wa Nyenzo**: Viungo vya kina vya nyenzo vimeainishwa kulingana na aina (Nyaraka Rasmi, Viwango, Utafiti, Suluhisho za Microsoft, Miongozo ya Utekelezaji)

### Maboresho ya Ubora wa Nyaraka
- **Malengo ya Kujifunza Yaliyopangwa**: Malengo ya kujifunza yameboreshwa kwa matokeo mahususi yanayoweza kutekelezeka 
- **Marejeleo Mtambuka**: Viungo kati ya mada zinazohusiana za usalama na dhana za msingi vimeongezwa
- **Taarifa za Sasa**: Marejeleo yote ya tarehe na viungo vya vipimo vimesasishwa kulingana na viwango vya sasa
- **Mwongozo wa Utekelezaji**: Miongozo mahususi na inayoweza kutekelezeka ya utekelezaji imeongezwa katika sehemu zote mbili

## 16 Julai 2025

### Maboresho ya README na Urambazaji
- Urambazaji wa mtaala katika README.md umeundwa upya kabisa
- Vibadala vya `<details>` tagi vimebadilishwa na umbizo la jedwali linalofikika kwa urahisi zaidi
- Mipangilio mbadala imeundwa katika folda mpya ya "alternative_layouts"
- Mifano ya urambazaji ya kadi, vichupo na akodiani imeongezwa
- Sehemu ya muundo wa hifadhi imesasishwa ili kujumuisha faili zote za hivi karibuni
- Sehemu ya "Jinsi ya Kutumia Mtaala Huu" imeboreshwa kwa mapendekezo yaliyo wazi
- Viungo vya vipimo vya MCP vimesasishwa ili kuelekeza kwenye URL sahihi
- Sehemu ya Uhandisi wa Muktadha imeongezwa (5.14) kwenye muundo wa mtaala

### Masasisho ya Mwongozo wa Masomo
- Mwongozo wa masomo umerekebishwa kabisa ili ulingane na muundo wa sasa wa hifadhi
- Sehemu mpya za Wateja na Zana za MCP, na Seva Maarufu za MCP zimeongezwa
- Ramani ya Mtaala Inayoonekana imesasishwa ili kuonyesha mada zote kwa usahihi
- Maelezo ya Mada za Kina yameboreshwa ili kujumuisha maeneo yote maalum
- Sehemu ya Tafiti za Kesi imesasishwa ili kuonyesha mifano halisi
- Kumbukumbu hii ya kina ya mabadiliko imeongezwa

### Michango ya Jamii (06-CommunityContributions/)
- Maelezo ya kina kuhusu seva za MCP za kutengeneza picha yameongezwa
- Sehemu ya kina kuhusu kutumia Claude katika VSCode imeongezwa
- Maelekezo ya kusanidi na kutumia kiteja cha terminal cha Cline yameongezwa
- Sehemu ya wateja wa MCP imesasishwa ili kujumuisha chaguo zote maarufu za wateja
- Mifano ya michango imeboreshwa kwa sampuli sahihi zaidi za msimbo

### Mada za Kina (05-AdvancedTopics/)
- Folda zote za mada maalum zimepangwa kwa majina yanayolingana
- Nyenzo na mifano ya uhandisi wa muktadha imeongezwa
- Nyaraka za ujumuishaji wa wakala wa Foundry zimeongezwa
- Nyaraka za ujumuishaji wa usalama wa Entra ID zimeboreshwa

## 11 Juni 2025

### Uundaji wa Awali
- Ilikuwa toleo la kwanza la mtaala wa MCP kwa Wanaoanza
- Iliunda muundo msingi wa sehemu kuu zote 10
- Ilitekeleza Ramani ya Mtaala ya Kuonekana kwa ajili ya urambazaji
- Iliongeza miradi ya awali ya mfano katika lugha nyingi za programu

### Kuanza (03-GettingStarted/)
- Iliunda mifano ya kwanza ya utekelezaji wa seva
- Iliongeza mwongozo wa uundaji wa mteja
- Ilijumuisha maagizo ya kuunganisha mteja wa LLM
- Iliongeza nyaraka za muunganisho wa VS Code
- Ilitekeleza Matukio Yanayotumwa na Seva (SSE) mifano ya seva

### Dhana za Msingi (01-CoreConcepts/)
- Iliongeza maelezo ya kina kuhusu usanifu wa mteja na seva
- Iliunda nyaraka kuhusu vipengele muhimu vya itifaki
- Iliandika mifumo ya ujumbe katika MCP

## Mei 23, 2025

### Muundo wa Hifadhi
- Ilianzisha hifadhi yenye muundo msingi wa folda
- Iliunda faili za README kwa kila sehemu kuu
- Iliweka miundombinu ya tafsiri
- Iliongeza vipengee vya picha na michoro

### Nyaraka
- Iliunda README.md ya awali yenye muhtasari wa mtaala
- Iliongeza CODE_OF_CONDUCT.md na SECURITY.md
- Iliweka SUPPORT.md yenye mwongozo wa kupata usaidizi
- Iliunda muundo wa awali wa mwongozo wa masomo

## Aprili 15, 2025

### Upangaji na Mfumo
- Mipango ya awali ya mtaala wa MCP kwa Wanaoanza
- Ilibainisha malengo ya kujifunza na hadhira lengwa
- Ilibainisha muundo wa sehemu 10 wa mtaala
- Iliunda mfumo wa dhana kwa mifano na tafiti za matukio
- Iliunda mifano ya awali ya majaribio kwa dhana muhimu

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
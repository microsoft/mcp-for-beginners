# Muhtasari wa pengo la uzalishaji: ripoti ya utekelezaji

Somo hili linalenga [Maalum ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tarehe ya ripoti:** 2026-12-05.
**Muhtasari:** "MCP kwa Wanaoanza: pale kozi ya sasa inapoishia kabla ya uzalishaji",
imekaguliwa `063e064` kwa kuzingatia marekebisho thabiti ya 2026-07-28.
**Msingi wa tawi:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Wigo:** Vyanzo vya Kiingereza katika moduli 00–12, hati za mzizi na CI. Hakuna faili ndani ya
`translations/` au `translated_images/` iliyohaririwa.

> [!NOTE]
> Ripoti hii inachukua nafasi ya kauli za mapengo yaliyo wazi katika
> [orodha ya uhamishaji ya 2026-07-28](mcp-2026-07-28-migration.md) ambapo nyaraka hizo mbili
> zinatofautiana. Orodha hiyo imeachwa bila kubadilishwa kama historia ya ukaguzi yenye tarehe.

## Jinsi ya kusoma matokeo

**Kizuizi cha mteja/na seva sasa kimetekelezwa.** Upatanisho wa mpango
tarehe 5 Desemba ulibaini kuwa kizuizi cha awali kilijaribu seva pekee. Ufuatiliaji
unaongeza hali zote 32 zinazohitajika za mteja kutoka upstream na mteja hasi, huku
ushahidi ukihifadhiwa. Safu zote 36 za matriksi ni OK kwa kuzingatia vigezo vya/fixture ya kufundishia
hapa chini; si uthibitisho wa utayari wa uzalishaji. Hitilafu tano za kawaida za
seva zilirekebishwa; **29 bado zimewekwa wazi kuwa hazijatekelezwa
katika wigo wa somo**.

- **Imejaribiwa** humaanisha kuwa jaribio lililowekwa kwenye hazina hukagua tabia hiyo na lilifaulu katika
  mazingira yaliyo hapa chini.
- **Imefundishwa** humaanisha kuwa somo linaeleza kanuni hiyo, lakini hakuna mfano wa kozi wenye
  kiolesura kinachoweza kutekelezwa. Sababu imeelezwa.
- **HAIJATHIBITISHWA** humaanisha ukaguzi ambao haukuendeshwa, pamoja na sababu.
- Hali ya OK katika matriksi ya mapengo inamaanisha hatua iliyopendekezwa katika muhtasari
  imetekelezwa na fixture au jaribio lake limefaulu. Haimaanishi kuwa kila
  utekelezaji katika kozi umethibitishwa.

## Mazingira

| Zana | Toleo lililotumika | Lengo la hazina |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (haikupatikana kwenye mashine ya ujenzi; HAIJATHIBITISHWA kwenye kiraka halisi) |
| `mcp` (SDK ya Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK ya .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Ulinganifu wa upstream | `@modelcontextprotocol/conformance@0.2.0-alpha.12` katika `c37eec8` | Tazama [nambari ya ulinganifu](#open-decisions-and-defaults) |

Uendeshaji wote wa ndani ulifanyika kwenye Windows 11. Urejeshaji wa vifurushi ulitumia kioo cha ndani, kwa hiyo urejeshaji kutoka
npm au PyPI ya umma HAUJATHIBITISHWA.

Mazingira ya ndani yaliyo hapo juu ni tofauti na
[uendeshaji ulioonekana wa GitHub Actions](#observed-github-actions).
[Uchunguzi wa mbali wenye tarehe](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
ulitumia mteja huyo huyo wa Python, bila vitambulisho wala miito ya zana.

## Urudiaji wa sehemu ya 10

| Amri | Matokeo |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | Majaribio 5 yamefaulu, yakiwemo kukubali Origin ya localhost/127.0.0.1 na kukataa Origin ya nje |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | Majaribio 5 yamefaulu |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 yamefaulu |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 yamefaulu |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 yamefaulu |

Amri zote tano ziliendeshwa tena tarehe 5 Desemba baada ya mabadiliko ya uchunguzi wa mbali.
Baada ya mabadiliko ya Origin ya loopback, majaribio ya itifaki ya 3.17 na majaribio yote mawili ya
seva za upstream yaliendeshwa tena: seva ya somo ina ukaguzi 29 wa msingi unaojulikana, 0 usiotarajiwa na 0 uliopitwa na wakati;
na fixture ya marejeo inafaulu hali zote 37 zinazohitajika
bila msingi. Suite ya uhamishaji iliyopanuliwa ilifaulu kando **majaribio 25,
majaribio madogo 21**; majaribio yake matano ya uchunguzi hutumia loopback pekee au fremu zilizogandishwa.

Kichunguzi cha utayari wa HTTP cha 3.18 hakifikiwi tena na muda wake kuisha wakati wa uendeshaji wa kwanza wenye ubaridi. Marekebisho
yamo katika [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
hakuna dai lolote lililodhoofishwa.

### CI ya mfano na suites za lugha

Kitekelezaji cha mfano ni [`samples_ci.py`](../../../.github/scripts/samples_ci.py), kinachoendeshwa
na [`samples.json`](../../../.github/samples.json). Majaribio yake ya vitengo yanafaulu (55 yamefaulu,
ikiwemo kuchagua suite ya uhamishaji ya nje ya mtandao wakati kunapobadilika nakala ya mbali).
Haya ni matokeo ya kila suite, si kiwango cha ufaulu cha kozi nzima.

| Mfumo | Matokeo | Haikuendeshwa, na sababu |
| --- | --- | --- |
| npm (TypeScript) | Faulu | Hakuna |
| pip (Python) | Faulu | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` HAIJATHIBITISHWA (inahitajika host ya AI Toolkit). Amri ya suite ya Moduli 05 inafaulu (33 yamefaulu), lakini usakinishaji wa CI HAUJATHIBITISHWA kwa sababu kioo kiko nyuma `openai==3.61.0`, pini ya upstream ya Dependabot |
| NuGet (.NET) | Faulu | Hakuna |
| Maven (Java) | Faulu | Hakuna |
| Cargo (Rust) | Faulu | `03-llm-client` na `06-http-streaming` seva ya HTTP inahitaji kikusanyaji cha C kwa ajili ya `ring`/`aws-lc-sys`; HAIJATHIBITISHWA kwenye mashine hii |
| Ulinganifu wa upstream | Uendeshaji wa ufuatiliaji wa ndani: hali zote 32 zinazohitajika za mteja zinafaulu (ukaguzi 402); hali zote 37 zinazohitajika za seva ya fixture zinafaulu; vidhibiti hasi vyote viwili hushindwa kama ilivyotarajiwa; seva ya kawaida ina hitilafu 29 zinazojulikana, 0 zisizotarajiwa na 0 zilizopitwa na wakati | GitHub Actions za awali za `def2bac38` zilihusu seva pekee na hitilafu 34 za kawaida; hazithibitishi ufuatiliaji wa baadaye |

Amri ya kawaida ya `pytest` katika `05-AdvancedTopics` ilitumika kukusanya folda za maabara
kwa kujirudia, ambapo majina ya `client.py` na `server.py` hugongana.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) sasa inawekea kikomo
kwa suite ya moduli, ikilingana na amri ya CI. Maabara huhifadhi
`unittest` amri zake.

### GitHub Actions zilizoonekana

Uendeshaji wa [ulinganifu](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
ulikamilika kwa mafanikio tarehe **2026-12-05 saa 01:58:02 UTC** kwa
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. Kumbukumbu zake zinaonyesha:

- Seva ya kawaida: hitilafu 34 zinazojulikana ziliwekwa kama msingi, 0 zisizotarajiwa, 0 zilizopitwa na wakati.
- Seva ya fixture: hakuna ukaguzi unaohitajika uliofeli.
- Fixture hasi: exit 1 kwa ukaguzi wa matoleo matatu yaliyotarajiwa pekee.

Uendeshaji wa [CI ya mfano](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
kwa marekebisho hayo hayo ulikamilika kwa mafanikio tarehe **2026-12-05 saa 02:08:12 UTC**:
kazi zote **58** zilifaulu (uteuzi pamoja na kazi 57 za mfano). Hii inajumuisha
majaribio ya uthibitishaji wa TypeScript, viendeshi vya wire,/mikataba ya .NET na suites za Java./Rust.
Mtiririko wa kazi uliendeshwa kwenye `ubuntu-24.04`; kazi tano za lugha za somo la 3.20, zikiwemo
majaribio mapya ya uchunguzi wa mbali ya nje ya mtandao, zilifaulu. Haya ni matokeo ya kazi za
mtiririko wa kazi, si kiwango cha ufaulu wa kesi za majaribio ya kozi nzima.

Uendeshaji huu unachukua nafasi ya ushahidi wa awali kwenye `da9ffd081`, ikiwemo tahadhari ya ripoti kuhusu
uthibitishaji wa Linux uliokuwa ukisubiriwa hapo awali. Unathibitisha marekebisho yaliyotajwa pekee;
kazi iliyo kwenye foleni wala ufaulu wa marekebisho ya awali hauthibitishi commit mpya zaidi.

### Ufuatiliaji wa ulinganifu, tarehe 5 Desemba

Kizuizi kipya cha [mteja](../.github/conformance/README.md#sdk-client-and-negative-client)
hakina msingi wa hitilafu. Hali zote 32 zinazohitajika zinafaulu, zikiwemo
hali hasi za mtoaji, upandishaji wa scope, metadata, uakisi wa vichwa na MRTR.
Hali saba za ziada za taarifa hazitumiki waziwazi na
kiendeshi hiki; hitilafu zake za upstream zimehifadhiwa kando.

Mteja wa metadata inayokosekana hufeli tu kwenye
`request-metadata:sep-2575-client-populates-meta`. Majaribio saba ya kitekelezaji hukagua
matokeo yanayokosekana, ufaulu usiotarajiwa na hitilafu zisizo sahihi. Majaribio mawili ya
lango halisi hukagua mtiririko wa usajili uliorekebishwa na metadata ya utambulisho. Amri zote tano za §10
zinahifadhi idadi yao ya ufaulu iliyonakiliwa baada ya mabadiliko.

Msingi wa kawaida ulipungua kutoka 34 hadi 29 baada ya kurekebisha majibu ya listen yaliyohifadhiwa kwenye bafa,
kuongeza metadata ya toleo la replica, na kuruhusu Origins za loopback pekee
katika bandari za lugha za HTTP za 3.17.
Kila kipengee kilichosalia kimewekewa lebo ya `not implemented in lesson scope`;
mfano wa kikapu cha zana mbili hauonyeshi uwezo huo wa fixture ya upstream.
Kando na hilo, fixture kamili ya marejeo inafaulu hali zote 37 zinazohitajika za seva
bila msingi. Matokeo hayo ya fixture hayathibitishi mfano wa somo.

Mock ya `json-schema-ref-no-deref` mteja iliyowekwa pini inahitaji mzunguko wa maisha wa zamani uchaguliwe
waziwazi. Ufaulu wake unathibitisha utunzaji salama, `$ref` si usaidizi wa wire wa Julai
. Kiendeshi hurekodi hali hiyo ya kipekee pamoja na ushahidi wake mwingine wa wire.

## Matriksi ya mapengo iliyosasishwa

Kila safu huhifadhi maneno ya muhtasari kwa eneo husika. Nambari za mistari katika muhtasari
zinarejelea commit iliyokaguliwa.

| Eneo la maalum | Hapo awali | Sasa | Ushahidi | Kilichobaki au kizuizi |
| --- | --- | --- | --- | --- |
| Bahasha ya kisasa ya ombi na hitilafu za toleo | OK | OK | Bahasha yenye maelezo katika [seva ya kwanza](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) ukaguzi `-32022` kwa kutumia `supported`/`requested` | Hakuna |
| Je, lazima mteja agundue kwanza? | SI SAHIHI | OK | [Kikaguzi](../03-GettingStarted/13-mcp-inspector/README.md) sasa kinasema "mteja huyu hugundua kwanza" na kinaonyesha maombi mawili halali ya kwanza; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) hutuma `tools/list` kama ombi la kwanza la kisasa katika lugha tano | Hakuna |
| Sehemu za utambulisho dhidi ya uthibitishaji | HAIENDANI | OK | [Usalama](../02-Security/README.md) na [Dhana za Msingi](../01-CoreConcepts/README.md) zinakubaliana: utambulisho ni SHOULD na ni desturi ya mfano. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Hakuna |
| Ulinganifu wa Stdio na hifadhi ya kurudi nyuma | DUNI | OK | Mawasiliano rika yaliyogandishwa katika [somo la 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (majaribio 25, yakiwemo kinga za uchunguzi wa mbali) pamoja na matoleo ya TypeScript, C#, Rust na Java. Makosa ya ruhusa hutenganishwa na hifadhi ya kurudi nyuma | Uchunguzi wa mbali hauthibitishi usaidizi wa Julai kwenye huduma iliyoandaliwa |
| Hakuna vipindi; vidhibiti hutolewa na seva | OK | OK | Maneno ya "tiketi ya dai" katika [3.17](../03-GettingStarted/17-stateless-core/README.md); kidhibiti cha A kinakatalika kwa B [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Hakuna |
| Vichwa vya HTTP vinavyohitajika na GET iliyopitwa na wakati | OK | OK | Hali hasi za vichwa zimetumika tena katika [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), zikiwemo `test_tools_list_without_mcp_name_passes` | Hakuna |
| Uakisi wa vigezo maalum na sera ya lango | DUNI | OK | [Maabara ya lango](../05-AdvancedTopics/mcp-gateway-policy/README.md): maelezo yasiyo ya siri `region`, halali/maelezo batili, kutolingana kwa mwili; Python (majaribio 44) na [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Sera ya hiari ya APIM haijatumika kwenye lango halisi (HAIJATHIBITISHWA; hakuna rasilimali za kulipia) |
| Jibu la SSE lililopotea, majaribio ya kurudia | DUNI | OK | Majaribio ya majibu yaliyopotea ya lango (ID mpya ya ombi hairudii uandishi); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ufuatiliaji wa wakati halisi](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Ufuatiliaji wa wakati halisi hutumia usafirishaji wa ndani ya kumbukumbu |
| Usajili dhidi ya arifa za ombi | DUNI | OK | [Somo la 3.19](../03-GettingStarted/19-subscriptions/README.md): uthibitisho, kichujio, kitambulisho cha usajili, kusitisha na kusikiliza tena, `test_graceful_close_then_relisten_and_refetch`; [kinasa waya](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | Python pekee |
| Sehemu za akiba na mpangilio thabiti wa zana | OK | OK | ukaguzi wa 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Hakuna |
| Akiba ya faragha, uwekaji kurasa, uchumi wa akiba ya prompt | DUNI | OK | [Maabara ya akiba](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: baridi/joto/idadi zilizokwisha muda, vielekezi tofauti, kubadilisha mpigaji, moja `listChanged` ubatilishaji, MRTR haiwekwi kamwe kwenye akiba, uthabiti wa kiambishi awali cha prompt hupimwa kando); [Toleo la TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Uthabiti wa kiambishi awali cha prompt hupimwa kwa baiti, si kwa mapigo ya akiba ya mtoa huduma |
| Makosa ya rasilimali na zilizohifadhiwa | Sawa | Sawa | Marejeleo ya haraka ya makosa katika [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) yanahusu `-32021`, seva za zamani `-32002` na safu iliyohifadhiwa | Hakuna |
| Mbinu zilizoondolewa na Logging iliyopitwa na wakati | Sawa | Sawa | Dokezo kuhusu kiwango cha kumbukumbu kwenye kadi ya marejeleo; `ping` na `logging/setLevel` return `404` pamoja na `-32601` katika [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Hakuna |
| Uenezaji wa ufuatiliaji kwenye hatua ya MCP | JUUJU | Sawa | W3C `traceparent`/`tracestate`/`baggage` madai katika majaribio ya lango; ufuatiliaji uliounganishwa katika michakato miwili katika [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Hakuna mfumo wa nyuma wa kisafirishaji unaoendeshwa |
| MRTR na `resultType` | Sawa | Sawa | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) hukataa thamani isiyojulikana na huweka wigo wa “kutokuwepo kunamaanisha kamili” kwa wenzao wa awali | Hakuna |
| Uelicitation katika hali ya URL | JUJUU | Sawa | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): lengwa kamili, idhini, hakuna uletaji mapema, hakuna siri kwenye fremu, jaribu tena ili kupata matokeo, hakuna `elicitation/complete`; ulinganifu wa Java [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Hakuna kivinjari kinachozinduliwa; lengwa ni kifaa cha majaribio cha loopback |
| Mizizi/Uchukuaji sampuli kama dhana za ulinganifu | Sawa | Sawa | [3.14](../03-GettingStarted/14-sampling/README.md) huhifadhi URL na uelekezaji upya; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) huanza na hoja zilizo wazi; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) ni “Piga simu kwa modeli moja kwa moja” | Hakuna |
| Majadiliano ya jumla ya viendelezi | JUJUU | Sawa | Ombi lilelile pamoja na bila kiendelezi katika [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) na [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); njia mbadala ya kutotumika kwa EMA | Hakuna |
| Sera ya utoaji wa viendelezi | IMEPITWA NA WAKATI | Sawa | Experimental, Beta na Stable, pamoja na usaidizi wa kifurushi dhidi ya wa waya dhidi ya wa seva pangishi, katika [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Hakuna |
| Async Tasks | JUJUU | Sawa | [maabara ya Tasks](../05-AdvancedTopics/mcp-tasks/README.md): hiari ya kujisajili, kazi ya papo hapo dhidi ya ya Task, kuwasha upya, kupiga kura kwa muda unaobadilika nasibu, `tasks/update`, matokeo ya mwisho, nia ya kughairi, mpigaji simu asiye sahihi; Python (majaribio 21) na C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | vipimo vya Tasks vilivyowekwa `ext-tasks@cc9aaac`; hakuna maabara ya Tasks ya TypeScript au Rust |
| MCP Apps | Sawa | Sawa | Ulinganisho wa seva pangishi bila UI katika [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Hakuna |
| Uthibitishaji unaosimamiwa na biashara na kiendelezi cha M2M | HAIPO | Sawa | [Chaguo la biashara](../05-AdvancedTopics/mcp-enterprise-auth/README.md): nakala saba za HTTP, Python (majaribio 33) na TypeScript (13); hadhira tatu tofauti, kukataa hadhira isiyo sahihi na njia mbadala ya kutotumika | Vitoaji vya ndani pekee: Entra na Okta halisi, madai ya SAML na `server/discover` za kifaa cha majaribio HAZIJATHIBITISHWA |
| Skills, Server Cards, Events | HAIPO | Sawa | [Ukurasa wa ulinganisho](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) wenye hatua na tarehe; chaguo moja lenye wigo mdogo katika [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (majaribio 17); ukaguzi wa kadi na skill katika [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Skills hujaribiwa upande wa seva pangishi pekee |
| OAuth, metadata ya rasilimali, CIMD/DCR | Sawa | Sawa | Mpangilio wa usajili umeelezwa katika [Usalama](../02-Security/README.md); jaribio la njia mbadala ya DCR limehifadhiwa | Hakuna |
| Ukaguzi wa mchanganyiko wa RFC 9207 | Sawa | Sawa | Somo linaunganisha `flow.test.ts` kesi na kutaja watoaji watatu | Hakuna |
| Wigo na uthibitishaji wa hatua ya ziada | JUJUU | Sawa | Muungano wa wigo, majaribio machache ya kurudia, kukataa huhifadhi ufikiaji uliopo: majaribio ya hatua ya ziada ya lango | Hakuna mtiririko wa kivinjari wa PKCE (HAIJATHIBITISHWA) |
| Tokeni za kuonyesha upya na ugunduzi wa mtoaji kulingana na njia | JUJUU | Sawa | Mpangilio wa ugunduzi wa mtoaji wenye njia na tokeni ya kuonyesha upya iliyokataliwa katika majaribio ya biashara; hakuna kati ya hayo yanayopanua ufikiaji | Hakuna |
| Kupitisha tokeni, naibu, SSRF, wizi wa handle | Sawa | Sawa | “Utekaji wa handle ya hali” kwa vituo vya kisasa katika [Usalama](../02-Security/README.md) | Hakuna |
| Kuweka sumu kwenye zana, matokeo ya zana yaliyoingiziwa, mnyororo wa ugavi | JUJUU | Sawa | Kizuizi cha nje ya mtandao katika [gundua-dhidi-ya-aminiana](../06-CommunityContributions/discover-vs-trust/README.md): maelezo yaliyobadilishwa yanahitaji idhini mpya, matokeo hubaki kuwa data; ukaguzi wa usanifu wa zana | Hakuna |
| Usajili/ugunduzi/uchapishaji | JUJUU | Sawa | Ya ndani `server.json` imethibitishwa dhidi ya taratibu zilizowekwa za schema; utambulisho wa kifurushi na nafasi ya majina vimepatanishwa; hakuna uwasilishaji wa umma | Hakuna |
| Inspector, mikataba na urejeshaji wa majaribio | JUJUU | Sawa | [`conformance.yml`](../../../.github/workflows/conformance.yml) sasa inajumuisha hali 32 za mteja wa SDK zinazohitajika na hali 37 za seva ya kifaa cha majaribio zinazohitajika, rekodi za waya zilizohifadhiwa, na vidhibiti hasi vya hitilafu kamili kwa majukumu yote mawili; [matokeo ya ufuatiliaji](#conformance-follow-up-december-5) | Seva ya kikanoni huhifadhi ukaguzi 29 ulioitwa `not implemented in lesson scope`; matokeo safi ya kifaa cha majaribio hayathibitishi hilo. Mock moja ya mteja wa upstream imetajwa wazi kuwa ya zamani; hali saba za taarifa hazitumiki na kiendeshi hiki. Inspector 2.17.0 bado HAIJATHIBITISHWA |
| Upanuzi, serverless na gharama/ucheleweshaji | JUJUU | Sawa | [Maabara ya nakala mbili](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): michakato tofauti, hifadhi ya pamoja, nakala iliyowashwa upya, ucheleweshaji na ufuatiliaji uliounganishwa (majaribio 7) | Uwekaji wa ACA ni chaguo la ziada, haujaendeshwa (HAIJATHIBITISHWA; ya kulipia) |
| Usanifu wa zana na matokeo yaliyopangwa | JUJUU | Sawa | [Usanifu wa zana](../08-BestPractices/tool-design/README.md) (majaribio 37): matokeo ya safu na thamani moja, hitilafu ya schema, utungaji wenye mipaka, ya ndani pekee `$ref` | Uteuzi wa zana wa modeli hutumia kiigaji cha matokeo bainifu, si modeli inayotumika moja kwa moja |
| Kielekezi cha ukurasa kilicho tupu | Sawa | Sawa | Vielekezi vilivyo tupu na vilivyoachwa havipo vimejaribiwa kando katika [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Hakuna |
| Uhamishaji kati ya lugha | HAIVIENDANI | Sawa | Moja [nakala ya waya ya pamoja](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kadi](../../../03-GettingStarted/20-migrate-legacy-peer/cards) kwa kila lugha; [matriki ya uwezo](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) yenye [rekodi za Learn zenye tarehe](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) na uchunguzi wa kisasa unaotarajiwa kutoungwa mkono | Go na Ruby ni maelezo ya marejeleo pekee; marekebisho yaliyopangishwa ya Foundry bado HAYAJATHIBITISHWA |
| Mwongozo wa wachangiaji na usasishaji wa ushahidi | IMEPITWA NA WAKATI | Sawa | [AGENTS.md](../AGENTS.md) hutumia 00–12, safu ya C# 2.4.1 na kanuni wazi ya kubatilisha | Hakuna |

## Ufunikaji wa orodha hakiki ya kanuni za lazima

| Kipengee cha orodha hakiki | Somo | Jaribio | Matokeo |
| --- | --- | --- | --- |
| M1 Hakuna vipindi; handle si ruhusa | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Usalama](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (mpigaji simu B amenyimwa handle ya mpigaji simu A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Imejaribiwa |
| M2 Hakuna initialize; kwa kila ombi `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [seva ya kwanza](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Imejaribiwa |
| M3 `server/discover`; kanuni za uchunguzi wa stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) na milango | Imejaribiwa |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Imejaribiwa (Python) |
| M5 Hakuna `ping`/`logging/setLevel`; kwa kila ombi `logLevel` | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Imejaribiwa |
| M6 Tasks ni ya hiari; pata/sasisha/ghairi | [maabara ya Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Imejaribiwa |
| M7 MRTR `input_required`, kitambulisho kipya, hali isiyo wazi yenye mipaka | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Imejaribiwa |
| M8 `resultType`; kisichojulikana hukataliwa; kutokuwepo kunaruhusiwa kwa wenzao wa zamani pekee | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Imejaribiwa |
| M9 Hakuna kurejesha SSE; kitambulisho kipya; usalama wa kurudia katika kiwango cha programu | [maabara ya lango](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecars](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Imejaribiwa |
| m1 Majadiliano ya viendelezi | [maabara ya Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [chaguo la Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Imejaribiwa |
| m2 Vifunguo vya ufuatiliaji vya W3C katika `_meta` | [maabara ya lango](../05-AdvancedTopics/mcp-gateway-policy/README.md), [nakala mbili](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Imejaribiwa |
| m3 Bainifu `tools/list` mpangilio | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Imejaribiwa |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; si vitambulisho | [maabara ya lango](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Imejaribiwa |
| m5 `ttlMs`/`cacheScope`; akiba za faragha; TTL si kupiga kura | [maabara ya akiba](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Imejaribiwa |
| m6 Rasilimali inayokosekana `-32602`; kubali ya zamani `-32002` | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` imejaribiwa; kukubali `-32002` kunafundishwa (hakuna kifaa cha majaribio cha seva ya rasilimali ya zamani) |
| m7 RFC 9207 `iss` | [Usalama](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; majaribio ya biashara | Imejaribiwa |
| m8 DCR `application_type` | [Usalama](../02-Security/README.md), [nakala ya biashara 07](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` jaribio la DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Imejaribiwa |
| m9 Vitambulisho vya kuingia vinavyohusishwa na mtoaji | [Usalama](../02-Security/README.md) | `flow.test.ts`; majaribio ya biashara ya Python na TypeScript | Imejaribiwa |
| m10 JSON Schema 2020-12; thamani yoyote ya JSON; hakuna mtandao `$ref`; muundo mchanganyiko wenye mipaka | [Muundo wa zana](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); majaribio ya schema ya matokeo ya 3.20 | Imejaribiwa |
| m11 Hapana `elicitation/complete`; hali ya URL kwa ingizo nyeti | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Imejaribiwa |
| m12 Ugawaji wa hitilafu | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` gateway, `-32021` Tasks, `-32022` 3.17 | Imejaribiwa; “usiwahi kutoa `-32002` au `-32042`” hufundishwa |
| D1 Roots, Sampuli, Kuweka kumbukumbu za itifaki | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Ubadilishaji umejaribiwa: kukataa kwa uwazi kishikio katika `test_advanced.py`; kwa kila ombi `logLevel` ndani ya [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Ubadilishaji umejaribiwa; tarehe ya kustahiki ya 2027-07-28 hufundishwa, si ahadi ya kuondoa |
| D2 HTTP+SSE ya zamani | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Ya zamani isiyo na kifuniko `404` ndani ya `05-AdvancedTopics/tests/conftest.py` | Imejaribiwa |
| D3 Sampuli `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Hakuna | Hufundishwa: hakuna sampuli ya sasa inayotuma Sampling |
| D4 Uoanifu wa DCR pekee | [Usalama](../02-Security/README.md) | Jaribio la urejeshi la DCR limehifadhiwa | Imejaribiwa |
| Mipaka ya nambari ya PR 2710 | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Hakuna | Hufundishwa: marekebisho ya jenereta ya schema yasiyo na athari za wakati wa utekelezaji |
| Mzunguko wa maisha wa SEP-2596, mchakato wa SEP-1850 | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Hakuna | Hufundishwa kama mchakato, si RPC |
| Tokeni za kuonyesha upya za SEP-2207 | [Chaguo la Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Jaribio la tokeni ya kuonyesha upya limekataliwa | Imejaribiwa |
| Ukusanyaji wa scope wa SEP-2350 | [Mazoezi ya gateway](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Majaribio ya uthibitishaji wa hatua ya ziada | Imejaribiwa |
| Mpangilio wa metadata ya AS ya SEP-2351 | [Chaguo la Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Jaribio la mtoaji lenye njia | Imejaribiwa |
| PR 2463: orodha = seti iliyoidhinishwa, inaweza kuwa tupu | [mwongozo wa 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [mazoezi ya kuweka akiba](../04-PracticalImplementation/caching/README.md) | Mabadiliko ya mpigaji katika `test_caching.py` | Hufundishwa; orodha za kila mpigaji zinajaribiwa, lakini orodha tupu iliyoidhinishwa haijaribiwi |
| Ukurasa: kishale tupu, scope moja, mchecheto/kuchelewesha kwa kurudia | [Ukurasa](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Imejaribiwa |
| Kughairi na uundaji wa fremu za HTTP | [Vipengele vya itifaki](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` tupu) | Imejaribiwa |
| Ujumbe wa kudumisha muunganisho wa SSE, `X-Accel-Buffering: no` | [Vipengele vya itifaki](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Imejaribiwa |
| Muda wa maisha wa stdio, kuzima, upekee wa kitambulisho cha ombi | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [muda halisi](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | Majaribio ya kufungwa kwa stdin; jaribio la kitambulisho cha ombi katika [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Imejaribiwa |
| Hakuna siri kwenye fomu; Roots hazilazimishi; ukamilishaji una kikomo cha 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Majaribio ya siri kwenye fremu katika `test_url_mode.py` | Fomu zimejaribiwa; kikomo cha 100 hufundishwa (hakuna sampuli ya kozi inayotekeleza ukamilishaji) |
| SEP-2484 ni kigezo cha SEP | [README ya Ulinganifu](../.github/conformance/README.md) | Hakuna | Hufundishwa |
| Kiendelezi: Apps (Imara) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Mradi uliopo wa seva pangishi ya Apps | Hufundishwa kwa kulinganisha na seva pangishi isiyo na UI |
| Kiendelezi: EMA, Client Credentials (Imara) | [Chaguo la Enterprise](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Imejaribiwa (watoa wa ndani) |
| Kiendelezi: Tasks (Beta) | [Mazoezi ya Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` ndicho kitambulisho cha task; kughairi si kukamilisha | Imejaribiwa |
| Kiendelezi: Skills, Server Cards, Events (Beta) | [Ukurasa wa ulinganisho](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Imejaribiwa (chaguo) |
| Kiendelezi: Majaribio | [Ukurasa wa ulinganisho](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Hakuna | Hufundishwa: weka marekebisho mahususi, chaguo pekee |

## Muhtasari wa mabadiliko

| Sehemu fupi | Kipengee | Kilichobadilika | Faili | Majaribio | Matokeo |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Pengo la 1: kuweka akiba kwa faragha | Mteja wa akiba wa wakuu wawili; moja `listChanged` ubatilishaji; MRTR haiwekwi kamwe kwenye akiba | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Imepita |
| §1, §6.2 | Pengo la 2: kusikiliza na kurejesha | Somo la 3.19 lenye mitiririko miwili iliyorekodiwa, kusikiliza tena na ufunguo wa operesheni | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Imepita |
| §1, §6.3 | Pengo la 3: Tasks za kudumu | Mazoezi ya Tasks katika Python na C# (Kifurushi cha Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Imepita |
| §1, §6.5 | Pengo la 4: gateway | `x-mcp-header` uakisishaji, sera iliyothibitishwa, uthibitishaji wa hatua ya ziada na ufuatiliaji wa W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Imepita |
| §1, §6.7 | Pengo la 5: kigezo cha uhamishaji | Somo la 3.20 lenye programu rika zilizogandishwa katika lugha tano | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Imepita |
| §2 | Kadi za uhamishaji za SDK | Kadi za TypeScript, Python, C#, Rust na Java; Go/dokezo la marejeo la Ruby; madokezo ya viwango na zana | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Majaribio ya somo la 3.20 | Imepita |
| §2, §4 | C# 2.4.1 | Matoleo yaliyowekwa mahususi yalihamishwa kutoka 2.4.0 baada ya majaribio ya urejeshi; kifurushi cha Tasks kimeongezwa | `.csproj` faili chini ya moduli 03–05 | Majaribio ya NuGet | Imepita |
| §3 | Safu za matriki ya mapengo | Safu zote 36 sasa ziko SAWA zikiwa na madokezo ya masuala yaliyobaki | Tazama [matriki ya mapengo](#updated-gap-matrix) | Kama ilivyoorodheshwa | Imepita |
| §4 | Uchunguzi wa utayari wa 3.18 | Uchunguzi unasubiri jibu halisi; hakuna dai lililolegezwa | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Uendeshaji wa §10 | Imepita |
| §4 | Ulinganifu wa Java na Rust | Java 3.17 ya msingi pekee/fixtures za 3.18 na uhamishaji wa Java 3.20 wa rika la zamani; Rust 3.17 pamoja na uteuzi wa Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Majaribio ya Maven na Cargo | Imepita |
| §4 | Tahadhari za huduma za mwenyeji | Kurasa za Foundry zinasema kuwa marekebisho ya endpoint ya huduma ya mwenyeji hayajathibitishwa | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Hakuna (maandishi) | Imekamilika |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Lebo za zamani za urambazaji zimeondolewa, URL zimehifadhiwa; sentensi za mzunguko wa maisha zimeandikwa upya | README za masomo | Hakuna (maandishi) | Imekamilika |
| §5 | Muda halisi na sidecars | “Uliza tena baadaye”, “nijulishe ikibadilika”, “niambie maendeleo yake” zikiwa sambamba, kila moja na ufuatiliaji mmoja wa hitilafu | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Imepita |
| §6.4 | Idhini ya hali ya URL | Hali ya fomu dhidi ya URL, lengwa halisi, idhini, hakuna utafutaji wa mapema, jaribu tena ili kupata matokeo | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Imepita |
| §6.6 | Discover si uaminifu | Registry, Server Cards, `server/discover` na `tools/list` zimelinganishwa; za ndani `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Imepita |
| §6.8 | Chaguo la Enterprise | Uwakilishaji wa mtumiaji, M2M, EMA ID-JAG, hadhira tatu, urejeshi | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Imepita |
| §6.9 | Nakili mbili | Michakato tofauti, hifadhi ya pamoja, nakala iliyorejelewa, ucheleweshaji na ufuatiliaji | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Imepita; ACA HAIJATHIBITISHWA |
| §3 | Muundo wa zana | Matokeo yaliyoundwa na usalama wa schema | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Imepita |
| §3 | Viendelezi vya Beta | Ulinganisho wenye lebo za hatua na chaguo moja la Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Imepita |
| §3, §7 | Kigezo cha ulinganifu | Majaribio yaliyowekwa matoleo mahususi ya mteja na seva; vidhibiti hasi; utiririshaji/utambulisho/urekebishaji wa chanzo katika seva sanifu | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [gateway](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | Matukio 32 ya mteja, matukio 37 ya seva ya fixture, vidhibiti vyote viwili hasi na majaribio ya urejeshi ya gateway | Fixture inafaulu bila matatizo; sampuli ya somo inahifadhi ukaguzi 29 wa msingi wenye upeo uliobainishwa wazi |
| §7 Baadaye | Uchunguzi wa mbali wenye tarehe | Imerekodi uchunguzi wa Discover wa Julai uliokataliwa na muunganisho wa zamani uliochaguliwa kwa kujitegemea uliokubaliana kuhusu 2025-06-18; hakuna vitambulisho vya kuingia wala miito ya zana | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Tano `RemoteObservationTests` katika mfululizo wa majaribio 25 ya uhamishaji; programu rika za ndani na fremu zilizohifadhiwa pekee | Imepita; hakuna dai la usaidizi wa mbali wa Julai |
| §8 | Ufunikaji | Kila kipengee cha orodha ya ukaguzi kimehusishwa | Tazama [ufunikaji](#coverage-of-the-normative-checklist) | Kama ilivyoorodheshwa | Imekamilika |
| §0.7 | Mwongozo wa wachangiaji | Upeo wa 00–12, jedwali la SDK lenye tarehe, kanuni ya kubadilisha yaliyotangulia | [AGENTS.md](../AGENTS.md), [rekodi ya mabadiliko](../changelog.md) | Hakuna (maandishi) | Imekamilika |
| §10 | Marekebisho ya mkusanyiko | Isiyo na kifuniko `pytest` katika moduli 05 huendesha tu mfululizo wa majaribio ya moduli | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 zimefaulu | Imepita |

## Ufafanuzi wa kukamilika kwa ramani ya barabara

| Awamu | Ufafanuzi wa kukamilika | Hali |
| --- | --- | --- |
| Sasa | Hakuna dai la makubaliano ya jumla ya kuanzisha muunganisho au dai la simu ya kwanza kwenye njia ya mwanafunzi | Imetimizwa: masomo ya Inspector na mteja yameandikwa upya; nakala ya pamoja hutuma `tools/list` ya kwanza |
| Sasa | Jaribio la akiba hushindwa ikiwa funguo zitavuka mipaka ya wakuu | Imetimizwa: `test_caching.py` majaribio ya kugawa na kubadilisha mpigaji |
| Sasa | CI hutaja toleo halisi la upstream, marekebisho na tukio; fixture hasi husababisha kazi kushindwa | Imetimizwa: `conformance.yml` huweka matoleo, marekebisho na seti ya mahitaji mahususi; `broken_server.py` hushindwa `sep-2575`. [Ushahidi wa GitHub Actions](#observed-github-actions) katika marekebisho yaliyotajwa |
| Sasa | kiraka cha .NET kimetathminiwa | Imekidhi: 2.4.1 imekaguliwa na matoleo yaliyofungwa yamesasishwa |
| Inayofuata | Mitiririko miwili tofauti imenaswa | Imekidhi: kinasa waya cha 3.19 |
| Inayofuata | Kazi hubaki baada ya mteja kuwasha upya; Tasks hazitumiki bila idhini ya wazi | Imekidhi: `test_tasks.py` |
| Inayofuata | Kichwa/uthabiti wa mwili na utambulisho vimethibitishwa | Imekidhi: majaribio ya gateway |
| Inayofuata | Hakuna jaribio linalohitaji vitambulisho vya uzalishaji | Watoa huduma wa ndani, wenzao wa loopback na data iliyogandishwa pekee |
| Baadaye | Matriki ya uwezo yenye ushahidi au sababu ya UNVERIFIED kwa kila kisanduku | Imekidhi: [matriki ya uwezo](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Baadaye | Uchunguzi wa mbali wenye tarehe | Imekidhi kwa endpoint ya umma ya Learn: [vipimo vya UTC na hatua za kuzalisha upya](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) tofautisha uchunguzi wa Julai uliotarajiwa kutotumika na katalogi ya 2025-06-18. Foundry na seva pangishi shirikishi zinasalia UNVERIFIED |
| Baadaye | Kagua upya viendelezi vya Beta na lengo la Machi 2027 baada ya kuchapishwa | Imeahirishwa hadi kuwe na toleo thabiti lenye lebo, kama muhtasari unavyotaka |

### Ulinganishaji upya wa vigezo vya kukubali utekelezaji

Kizingiti cha majaribio ya haraka ya seva katika awamu ya Sasa hakikuwa pendekezo lote la §3. Ufuatiliaji
unatoa mteja wa SDK unaozingatia matukio, hali zote 32 zinazohitajika za mteja,
kazi tofauti ya CI ya mteja na matokeo yaliyohifadhiwa. Vizuizi vya
[uzingatiaji](../.github/conformance/README.md#read-the-results-with-care)
bado vinatofautisha ufunikaji kamili wa seti ya majaribio na seva ya kapu sanifu, na
hali za taarifa zisizotumika na hitilafu zinazohitajika.

Vipengee vya utekelezaji vilivyokuwa wazi awali vililinganishwa upya na komiti zake
na ushahidi wa utekelezaji. Ufuatiliaji wa tafsiri haujajumuishwa kwa ombi la mtumiaji
kwa sababu tafsiri huzalishwa kiotomatiki.

## Maamuzi na chaguo-msingi zilizo wazi

Wasimamizi wanapaswa kuthibitisha chaguo-msingi hizi.

1. **Kigezo cha lazima cha ushirikiano:** Python pamoja na TypeScript. Lengo sanifu la
   uzingatiaji ni seva ya Python ya somo la 3.17.
2. **Viendelezi vilivyohakikishwa:** Apps (Imara) na Tasks (Beta). Kila kitu kingine ni
   cha hiari.
3. **Uwekaji kwenye wingu unaolipiwa:** ni chaguo la hiari, si matokeo yanayotathminiwa.
4. **Hakuna ahadi kwa kila kisanduku:** Vikomo vya viendelezi vya Java, tahadhari mbili za huduma pangishi
   na moduli ya Go inayokosekana vimeelezwa kwenye matriki ya uwezo.
5. **Toleo lililofungwa kwa uzingatiaji:** muhtasari ulitaja v0.1.16, ambalo lilitangulia mahitaji ya Julai
   kigezo kinafunga toleo `0.2.0-alpha.12` katika `c37eec8` kwa kutumia
   `--requirements 2026-07-28`. Badilisha toleo hilo na toleo thabiti la kwanza ambalo
   linajumuisha mahitaji ya Julai.

### Dokezo kwa wasimamizi

- TypeScript, C# na Rust `Auto` hurudi nyuma na kutumia `initialize` baada ya
  `-32010`. Maabara huzuia kushushwa huko; kizuizi hiki ni mazoezi, si kanuni ya
  vipimo. Bado hakuna suala lililoripotiwa kwenye mradi wa chanzo.
- Wakala wa ndani wa npm huonekana kwenye baadhi ya faili za lock za `resolved` URL.
- Sampuli za Aspire na Foundry bado huvuta vifurushi vya zamani vya MCP kama vitegemezi vya mpito.
- `openai==3.61.0` (kifungo cha Dependabot kutoka mradi wa chanzo) hakikuwepo kwenye
  kioo cha mashine ya ujenzi; usakinishaji wa CI wa moduli ya 05 haukuweza kuzalishwa upya hapa.
- markdownlint (kanuni chaguo-msingi) haionyeshi hitilafu mpya za kanuni ikilinganishwa na
  komiti ya msingi, isipokuwa urefu wa mstari (MD013, uliokuwepo tayari katika msingi) na MD034 moja katika
  `08-BestPractices/tool-design/README.md`. Barua pepe hiyo isiyo na alama imeachwa kimakusudi:
  `test_lesson_readme_lists_every_fixture_request` hukagua kuwa README
  ina kila ombi la fixture kama lilivyoandikwa.

## Vipengee vya UNVERIFIED

| Kipengee | Sababu |
| --- | --- |
| Uendeshaji wa ndani wa Windows kwa Python 3.13.17 | Ni 3.13.14 pekee iliyopatikana ndani; mtiririko wa kazi wa Linux ulioangaliwa umesanidiwa kwa 3.13.17 |
| Urejeshaji wa vifurushi kutoka npm na PyPI za umma | Urejeshaji ulitumia kioo cha ndani |
| Hali za taarifa katika kigezo cha mteja | Viendelezi saba ambavyo havijatekelezwa/vilivyotolewa baada ya toleo vimehifadhiwa kama visivyotumika, havijapewa alama kwa Julai. Hali zinazohitajika zinafanyiwa majaribio |
| Inspector 2.17.0 | Inahitaji kipindi cha kivinjari shirikishi |
| Sera ya APIM | Haikutumika; ingehitaji gateway inayolipiwa |
| Uwekaji wa ACA wenye nakala mbili | Chaguo la hiari linalolipiwa |
| Entra au Okta halisi, SAML, mtiririko wa kivinjari wa PKCE | Watoa huduma wa ndani pekee, kwa makusudi |
| Sampuli za Rust za Windows za ndani zinazohitaji kikusanyaji cha C | Hakuna kikusanyaji kwenye mashine ya ndani; kazi zake za sampuli za CI zilifaulu kwenye Linux katika toleo lililotajwa |
| Muunganisho wa seva pangishi ya AI Toolkit katika Moduli ya 10 | Kazi yake ya sampuli ya CI isiyotumia mtandao ilifaulu; hilo halijaribu seva pangishi halisi ya AI Toolkit |
| Matoleo ya Foundry yaliyopangishwa na ushirikiano na seva pangishi shirikishi | Uchunguzi wa mbali wenye tarehe unahusu endpoint ya umma ya Learn na mteja wa Python SDK pekee; hakuna endpoint ya mpangaji, kitambulisho halisi, Inspector au VS Code iliyotumika |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` kutoka kwa rika halisi | Seti ya majaribio hutumia SDK moja kwa moja; hakuna rika lililogandishwa linalotuma hitilafu hizo, kwa hiyo usafirishaji bandia hushughulikia hitilafu hizo |
| Vipimo vya Tasks zaidi ya `ext-tasks@cc9aaac` | Kiendelezi cha Beta kinaweza kubadilika |
| Tasks za TypeScript au Rust; Rust 3.18; usajili usio wa Python | Nje ya lugha zinazohitajika na muhtasari |

## Ufuatiliaji wa tafsiri

Umeondolewa kwa ombi la mtumiaji: tafsiri huzalishwa kiotomatiki.
Hakuna faili zilizotafsiriwa au usanidi wa tafsiri uliobadilishwa.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Ripoti ya urekebishaji wa mtaala wa MCP

## Hukumu na wigo

**Hali ilisasishwa tarehe 3 Desemba 2026, kwa kuzingatia `main` katika
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** PR za uhamishaji zilizoelezwa hapa chini
(#1277 hadi #1302) na PR za safari ya wanaoanza (#1318 hadi #1332) zimeunganishwa
katika `main`; hakuna PR nyingine zilizokuwa wazi wakati hali hii ilikaguliwa. Mifano ya wahusika wa kwanza inalenga MCP
Mifano `2026-07-28`, pamoja na ushahidi asilia wa utekelezaji wa nje ya mtandao kwa
wigo ulio hapa chini. Hii **si kibali cha usalama wala uthibitishaji wa kila
SDK, uwekaji, muunganisho wa nje, au kipande cha nyaraka**.

Ukaguzi wa awali ulianza katika `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`.
Marekebisho ya pamoja ya uthibitishaji wa chanzo ni
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Ushahidi kwa kila moduli ulio hapa chini
uliandikwa kwa kuzingatia marekebisho hayo kabla ya kuunganishwa na ni **wa kihistoria**; ushahidi wa sasa uliowekwa
unapatikana katika [CI, ufunikaji wa masasisho na
uzalishaji upya](#ci-update-coverage-and-reproduction). Ripoti hii inachukua nafasi ya madai ya
hali ya uhamishaji katika [ukaguzi wa kihistoria wenye tarehe](AUDIT_REPORT.md);
haibadilishi matokeo ya awali ya ukaguzi huo.

Moduli **00 hadi 12** zimejumuishwa. Zilizozalishwa `translations/` na
`translated_images/` hazikuhaririwa wala kuhesabiwa kuwa programu za wahusika wa kwanza.
Uhamishaji ghafi wa usalama ulioidhinishwa, rejista kamili ya tahadhari, ushahidi wa usalama wa chanzo
na kumbukumbu za kina za amri bado ziko katika vizalia vya kikao vilivyozuiwa, si katika
hifadhi hii ya umma.

## Msingi rasmi

Toleo rasmi/vyanzo vya vipimo vilikaguliwa tarehe 2–3 Desemba 2026. Historia kamili ya matoleo ya vipimo haikuwa na marekebisho thabiti mapya au
RC mpya zaidi. Ya zamani zaidi
si marekebisho ya mwisho. `2026-07-28-RC` si toleo la mwisho.

| Kipengele                            | Lengo lililobainika                                          | Ushahidi rasmi                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, ya mwisho                                      | [Vipimo][spec], [toleo][spec-release], [kumbukumbu ya mabadiliko][spec-changelog]                |
| SDK ya Python                           | `mcp==2.3.0`                                             | [Toleo][python-release]                                                                  |
| SDK ya TypeScript                       | Mteja wa moduli/seva/msingi `2.4.0`; adapta ya Node `2.1.2` | [Toleo][typescript-release]                                                              |
| Kifurushi cha zamani cha TypeScript kilichounganishwa | `@modelcontextprotocol/sdk` toleo `1.32.2`             | [Toleo][legacy-typescript-release]; si SDK iliyounganishwa `2.4.0`                         |
| SDK ya# C                               | `ModelContextProtocol` `2.4.0`                           | [Toleo][csharp-release]                                                                  |
| SDK ya Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK ya Rust                             | `rmcp` `3.12.1`                                          | [Toleo][rust-release]                                                                    |
| Go                                   | Haitumiki                                           | Hakuna chanzo cha Go kinachofuatiliwa wala `go.mod` katika wigo                                                  |
| MCP Inspector                        | Toleo rasmi la chanzo `2.17.0`                         | [Toleo][inspector-release]; utekelezaji wa chanzo, si usakinishaji uliofaulu wa kisanaa cha npm |
| Usalama / idhini             | Marekebisho `2026-07-28`                                    | [Mwongozo wa usalama][security-spec], [idhini][authorization-spec]                    |

Minyororo ya zana iliyojaribiwa ilikuwa Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`, na Rust `1.100.1`.
Hizi ni **matoleo yaliyojaribiwa**, si ushahidi kwamba kila runtime ya chini iliyotangazwa
inafanya kazi. Zana na mazingira yalitenganishwa; hakuna runtime za kimataifa, vitambulisho,
mipangilio ya usalama, au uthibitishaji wa cheti iliyobadilishwa.

## Picha ya kihistoria ya tahadhari za usalama na uhusikaji wa ndani

> **Picha ya kihistoria, si hali ya sasa ya tahadhari.** Kila kitu katika sehemu hii
> kilinakiliwa tarehe 3 Desemba 2026, takriban 02:00 hadi 02:32 UTC, kabla ya
> PR za uhamishaji kuunganishwa. Hali ya sasa ya tahadhari haijaangaliwa tena kwa ajili ya
> ripoti hii na haidaiwi hapa. Mabadiliko yaliyounganishwa hayathibitishi kwamba tahadhari yoyote ya
> GitHub imefungwa. Msimamizi aliyeidhinishwa anapaswa kukagua kichupo cha Security
> na kuendesha upya maswali yaliyopaginetiwa (tazama [kazi zilizobaki za
> mwendeshaji](#documentation-and-remaining-operator-work)).

Ukusanyaji wa mwisho wa API uliopaginetiwa tarehe **3 Desemba 2026, takriban 02:00
UTC**, mwanzoni ulirudisha vitambulisho vilevile vya rekodi **185** kama ukusanyaji wa awali
. Kurasa zote zilikusanywa. Muhimu zaidi, sehemu ya mwisho iliulizwa kwa
`state=open` ikiwa ni pamoja na **rekodi moja ambayo tayari ilikuwa imewekewa alama ya kurekebishwa tarehe 23 Oktoba**. U
ulizaji huru uliofanywa tena ulithibitisha tofauti hii. Kuhesabu hali halisi za rekodi kulitoa
idadi ya **tahadhari 184 zilizo wazi**, si 185. Uhamishaji wa kihistoria umehifadhiwa
bila kufuta kimyakimya rekodi iliyorekebishwa. Ulizaji wa mwisho saa **02:32 UTC**
ulirudisha **rekodi 182 zilizo wazi pamoja na rekodi hiyo ambayo tayari ilikuwa imerekebishwa**. Usomaji wa moja kwa moja wa API kwa kila rekodi
ulithibitisha kuwa rekodi nyingine mbili muhimu zilizokuwa zimepitwa na wakati kwenye msingi zilirekebishwa
saa 02:28 UTC. Hakuna kufungwa kunakohusishwa na PR za uhamishaji, ambazo bado zilikuwa
hazijaunganishwa wakati huo.

| Ukali  | Zilizo wazi awali | Zilizo wazi mwisho | Mpya zilizokuwa nje ya masafa ya awali hapa | Zilizopitwa na wakati kwenye msingi na kurekebishwa wakati wa ukaguzi | Bado ziko ndani ya masafa ya awali hapa |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Muhimu  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Juu      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Wastani    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Chini       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Jumla** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Hizi ni **hesabu za matukio ya tahadhari**, si matangazo ya kipekee au njia zilizothibitishwa za unyonyaji
Upatanisho ulilinganisha masafa yaliyotolewa ya kila tangazo na lockfile za muunganisho wa awali
na zilizowekwa kwenye hifadhi:

- **75** matukio yalikuwa na vifurushi vilivyobaki nje ya masafa yake ya awali.
- **98** matukio yalikuwa na vifurushi ambavyo havikuwapo katika miti tegemezi iliyozalishwa upya.
- **9** matukio yalihusu faili za maelezo za utegemezi zilizopitwa na wakati na kuondolewa.
- **rekodi 2 zilizokuwa wazi mwanzoni** tayari zilikuwa safi kwenye msingi na
  zikawekewa alama ya kurekebishwa na GitHub wakati wa picha hii.
- **rekodi 1 nyingine iliyorekebishwa** pia ilikuwa tayari safi kwenye msingi.

Kutokuwepo si matokeo ya jaribio: ushahidi wa programu mbadala umeandikwa
kando. Ulinganisho wa masafa ya ndani si uchanganuzi mpya wa matangazo yote, kufuta tahadhari,
au kufungwa na GitHub. Hesabu za mabango ya kusukuma zilikubaliana na hali halisi
wazi, wala si hesabu za safu zilizorudishwa bila kuchujwa.

| Chanzo au mpangilio                  | Matokeo yaliyoonekana (picha)                   | Hatua iliyobaki                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot zilizo wazi / zilizopuuzwa        | `182` / `0`; rekodi moja ya ziada iliyorekebishwa ilirudishwa | Endesha tena swali lililopaginetiwa na ukague hali sasa kwa kuwa PR zimeunganishwa                  |
| Tahadhari za Code-scanning zilizo wazi          | `0`                                          | Usihitimishe kuwa usanidi kamili wa kichanganuzi upo kutokana na orodha tupu                            |
| Mapendekezo ya hifadhi              | `0`                                          | Si uthibitisho wa kutokuwepo kwa kasoro ambazo hazijafichuliwa                                               |
| Tahadhari za Secret-scanning             | **HAIJATHIBITISHWA**, HTTP `404`                   | Msimamizi lazima atofautishe kati ya ufikiaji usiopatikana na uchanganuzi uliozimwa                  |
| PR zilizo wazi zilizoandikwa na Dependabot       | `0`                                          | PR za urekebishaji ziliandaliwa kwa mikono, si PR za roboti                                   |
| Usanidi wa CodeQL default-setup | **HAIJATHIBITISHWA**, HTTP `403`                   | Msimamizi lazima akague mipangilio inayotumika                                             |
| Masasisho ya usalama / mipangilio ya tahadhari | **HAIJATHIBITISHWA**, HTTP `404`                   | Hakuna mipangilio iliyobadilishwa                                                                  |
| Utoaji taarifa wa faragha                  | API ilirudisha `enabled: false`                | Fuata [SECURITY.md](SECURITY.md) na MSRC; usiwasha njia mbadala bila idhini |

Ya faragha **Rejista ya Tahadhari ya safu 185** inahifadhi rekodi zote 182 zilizokuwa wazi wakati wa
picha pamoja na rekodi tatu zilizorekebishwa na zilizopitwa na wakati kwenye msingi. Ina chanzo/ID,
GHSA/CVE, CVSS, kifurushi/mfumo ikolojia, faili ya maelezo na mistari ya msingi, sampuli,
masafa yaliyoathiriwa, toleo la kwanza lililowekewa kiraka, uhusiano wa utegemezi, hali ya PR ya roboti, umri wa UTC,
matoleo ya/msingi na ya sasa, hali ya GitHub, kikundi cha marekebisho, na uamuzi. Data ya API inayokosekana
imewekewa alama wazi kuwa **HAIJATHIBITISHWA**. Maingizo matatu yaliyopitwa na wakati kwenye msingi
hayahusishwi na mabadiliko haya na hayakupuuzwa. Hakuna kufungwa kwa sasa kunakohusishwa na
kazi hii.

### Vikundi vya urekebishaji wa utegemezi

PR zote nane zilizo hapa chini ziliunganishwa katika `main` tarehe 3 Desemba 2026.

| Wigo                     | Matukio ya awali yaliyoshughulikiwa upya | PR ya usalama     | Uhamishaji wa sasa |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Moduli 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Moduli 03, pamoja na Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Moduli 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Moduli 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Uhamishaji kamili wa Moduli 04 (#1301) unachukua nafasi ya utegemezi wa zamani wa kiwango cha chini
sasisho (#1282); zote mbili ziliunganishwa. Hesabu za matukio ni upatanisho wa masafa ya awali
ulioandikwa katika picha hapo juu na si hesabu ya sasa ya tahadhari.

## Kifuatiliaji cha uhamishaji na utekelezaji asilia

PR zote katika jedwali hili zimeunganishwa katika `main` (3 Desemba 2026). Ushahidi wa ndani
uliandikwa kwenye chanzo cha kila PR kabla ya kuunganishwa, si kwenye `main`; baadaye
utekelezaji uliowekwa `main` umeelezwa chini ya [CI, ufunikaji wa masasisho na
uzalishaji upya](#ci-update-coverage-and-reproduction). **PASS** inamaanisha ukaguzi uliotajwa wa
ndani ulifaulu kwenye chanzo chake kilichorekodiwa. Mocks za watoa huduma hujaribu muunganisho wa SDK
bila kuthibitisha ufikiaji halisi wa mtoa huduma. Majaribio ya pamoja na yanayopishana ya
Inspector/ya asili hayapaswi kujumlishwa kama hesabu huru za programu
.

| Moduli | Hatua na ushahidi                                                                                                                                                                                                                   | PR iliyounganishwa       | Kikomo kilichoelezwa wazi                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Mwenyeji uliosahihishwa/mteja/majukumu ya modeli, ugunduzi, MRTR, muungano na madai ya udhibiti wa data; marejeo manne ya ndani na ukaguzi wa Markdown wenye upeo maalumu ulifaulu                                                                                           | [#1293][pr1293] | Michoro mitatu ilikaguliwa kwenye chanzo, lakini haikuchorwa                                                                                  |
| 01     | Imebadilisha/API bandia na zilizopitwa na wakati za lugha nne; C#/ukusanyaji wa Java, Python/upakiaji wa JS/ukaguzi wa sintaksia ulifaulu; mabadilishano 36 yenye waya halisi na yenye mipaka; ukaguzi wa mwisho wa schema ya JSON                                                                                | [#1302][pr1302] | Mifano ya ndani ilijaribiwa kando; ulinganifu kamili wa juu haujathibitishwa                                                    |
| 02     | OAuth ya sasa/masomo ya usalama na sampuli ya SDK rasmi iliyolindwa; usakinishaji safi wa npm/ujenzi, majaribio 21, orodha tofauti ya Inspector iliyolindwa/miito miwili                                                                                      | [#1284][pr1284] | Kivinjari/mtoa huduma/CIMD/muunganisho wa wingu na usasishaji wa mwisho wa ushauri wa usalama bado havijathibitishwa                                          |
| 03     | Mizizi yote 14 ya npm inarejeshwa; miundo 13 pamoja na ukaguzi wa sintaksia ya JS, seti sita za majaribio lengwa na ukaguzi 14 wa itifaki kuu; miundo saba ya .NET/jaribio la pamoja; mizizi sita ya Java/majaribio 19; vikundi sita vya asili vya Rust; ukaguzi 46 wa Python                              | [#1289][pr1289] | Muda wa kuisha kwa kuanzisha mchakato wa mtoto wa Python ulitokea mara moja; uendeshaji kamili uliojirudia bila mabadiliko ulifaulu; modeli halisi/utambulisho/mhariri/uwekaji haujathibitishwa |
| 04     | JS/majaribio manne halisi ya itifaki ya TS; Python/majaribio matano ya upangaji wa kurasa na wateja wote wawili walioandikwa; majaribio ya HTTP ya .NET ya kujitegemea na yanayosimamiwa na Aspire; majaribio matatu ya Java na verify safi; shughuli nane za Inspector                                | [#1301][pr1301] | Data ya ukamilishaji imeigwa waziwazi; uwekaji wa wingu na usasishaji wa mwisho wa ukaguzi wa npm haujathibitishwa                              |
| 05     | Imebadilisha njia za zamani za nyuma kwa mtiririko wa sasa ulio wazi, miito inayomilikiwa na mtoa huduma na mifano inayoweza kutekelezwa; ukaguzi 31 wa Python, majaribio manne ya Java, ukaguzi wa daftari nje ya mtandao na shughuli tano za Inspector                                      | [#1285][pr1285] | Azure halisi/Foundry/utafutaji/madalali/ubora na uchanganuzi wa NVD havijathibitishwa                                                             |
| 06     | Imebadilisha/API za michango za kawaida zilizobuniwa kwa seva halisi ya CSV yenye mipaka; majaribio sita, mteja aliyeandikwa na orodha ya Inspector/wito wa kichujio ulifaulu                                                                                   | [#1296][pr1296] | Hakuna ufikiaji wa URL/au faili; uchapishaji na mifumo mingine haijathibitishwa                                                                 |
| 07     | Zilibadilishwa API zisizotumika/takwimu/madai ya uzingatiaji kwa hali tatu za kubuni zilizotegemea vyanzo; majaribio tisa, mteja na orodha ya Inspector/mwito wa decimal-loss umefaulu                                                                  | [#1298][pr1298] | Hakuna dai la uhalali wa kitabibu au EHR ya moja kwa moja/fedha/au mtoa huduma; msaada wa marekebisho ya seva ya nje haujathibitishwa                          |
| 08     | Pseudocode isiyokamilika ilibadilishwa kwa utafutaji wa sasa wa hati na mtiririko wa kazi wa mteja; majaribio saba mapya, majaribio sita ya SQLite-sidecar yaliyohifadhiwa na orodha ya Inspector/mwito wa utafutaji umefaulu                                                               | [#1297][pr1297] | Sidecar ni kisaidizi cha kawaida cha Python, si endpoint ya MCP                                                                     |
| 09     | Kizuizi cha Chainlit/Semantic Kernel `mcp<2` kiliondolewa; stdio ya sasa ya ndani/HTTP chaguomsingi na CLI ya mpango wa masomo yenye mipaka; ukaguzi 11 wa unittest, ukusanyaji na amri zilizorekodiwa zimefaulu                                                           | [#1286][pr1286] | Endpoint ya umma ya Learn ilikataa ugunduzi wa kisasa; utangamano wa hiari uliobainishwa na mifumo ya zamani ni tofauti                        |
| 10     | Maabara za sasa za SDK ziliunganishwa na miti ya zamani ya Inspector iliyokuwa imejumuishwa ikaondolewa; majaribio 17 katika mazingira ya pip yaliyofungwa kwa hash na uv yaliyogandishwa; wasikilizaji halisi, Chromium, Git ya muda na uzinduzi uliorekodiwa wa kihariri; uthibitisho wa CLI na GUI halisi ya Inspector | [#1290][pr1290] | Uchanganuzi wa moja kwa moja, Toolkit iliyothibitishwa/UI ya Copilot, clone ya nje na GUI halisi ya kihariri havijathibitishwa                             |
| 11     | Hifadhidata moja ya kikanuni/na programu ya RAG viliongezwa kwa masomo 13; majaribio 39 yamefaulu, jaribio moja la hifadhidata ya moja kwa moja limerukwa; jaribio la urejeshi la ugunduzi halisi na ukaguzi wa zana za Inspector                                                                                 | [#1283][pr1283] | PostgreSQL ya moja kwa moja/RLS, utambulisho, embeddings, usambazaji na mzigo havijathibitishwa                                                     |
| 12     | Usanidi wa zana na utangamano vilirekebishwa/pamoja na mipaka ya usalama; maeneo lengwa ya ndani na nje yamefaulu; ukaguzi uliopo wa kikokotoo na wa kisasa wa moja kwa moja umefaulu                                                                                   | [#1288][pr1288] | UI ya sasa ya programu/OAuth/na hatua za wingu hazikutekelezwa                                                                                 |

Orodha ya sasa yenye ufikiaji uliodhibitiwa inaongezea mizizi 77 ya awali iliyokuwa wagombea
kwa seti za majaribio za pamoja zilizoanzishwa hivi karibuni na mifano mbadala. Inarekodi
vitegemezi vilivyotangazwa kando na mazingira ya utekelezaji yaliyojaribiwa na tabia
iliyoonekana kwenye mawasiliano. Masomo ya nyaraka, mizizi ya jumla, daftari, visaidizi, wateja na
vifurushi vya uzinduzi vilivyoondolewa haviripotiwi kama seva zinazoendeshwa kwa kujitegemea.
Matangazo ya sasa ya SDK na faili za kufunga matoleo zimehifadhiwa ili kuruhusu kurudiwa kwa matokeo dhidi ya
ushahidi wa asili uliorekodiwa, si kama dhamana za kudumu za utangamano. Kizuizi
cha zamani cha chaguomsingi cha Module 09 cha `mcp<2` kiliondolewa. Hakuna tangazo lililohifadhiwa
linalozuia urekebishaji wa masafa ya arifa za awali; hitimisho hilo halichukui nafasi
ya uchanganuzi mpya wa ushauri wa usalama uliozuiwa. Orodha ya faragha ya maamuzi ya kufunga matoleo
inatofautisha matangazo halisi ya SDK na matokeo ya utafutaji mpana wa majina ya miradi au
sifa zake.

## Mabadiliko ya itifaki na mwongozo wa usalama

| Sharti             | Kilichotekelezwa au kujaribiwa                                                                                                             | Kikomo                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Msingi usiohifadhi hali          | Ugunduzi halisi; ombi la `_meta`, utambulisho wa seva, matokeo kamili; hakuna handshake ya zamani/kichwa cha kikao katika njia za kisasa zilizojaribiwa        | Si seti kamili ya majaribio ya ulinganifu wa SDK ya chanzo                                                            |
| Usafirishaji               | Wateja wa asili wa stdio na Streamable HTTP/seva; uelekezaji wa kisasa wa HTTP/ukaguzi wa matokeo                                                  | Sera za proksi ya uzalishaji, kivinjari, usambazaji na chanzo zinahitaji uthibitishaji unaolingana na mazingira              |
| MRTR                    | Utatuzaji halisi wa ingizo unaomilikiwa na mteja/ujumuishaji wa mtoa huduma, majibu yenye aina na hali iliyolindwa katika mifano inayohusika                 | Uadilifu si matumizi ya mara moja wala idempotensi ya athari; kurudia ombi lilelile lililoidhinishwa kunaweza kurudia athari |
| Ushahidi wa ugunduzi      | Wateja wa Python hutuma ugunduzi kwa uwazi, huthibitisha `DiscoverResult`, kisha huitumia                                                   | Hali ya kulazimishwa `discover()` peke yake inaweza kurudisha data ya kubuni iliyohifadhiwa kwenye kashe na si uthibitisho wa mawasiliano                       |
| Matokeo/tabia ya kashe   | Ukaguzi wa moja kwa moja unahusu `resultType`, sehemu za kashe, utambulisho wa seva, uorodheshaji wenye matokeo yale yale na ingizo batili/au linalokosekana katika seti zilizotajwa       | Usanifishaji wa Inspector si ushahidi kwa kila sehemu ghafi                                                 |
| Ugawaji wa kurasa              | Katalogi isiyobadilika ya rasilimali 12, kurasa za vipengee vinne, uthibitishaji wa kishale, maingizo yanayosomeka na makosa ya vishale vilivyopitwa na wakati/au batili                  | Hakuna dai la semantiki za picha ya wakati mmoja za waandishi wengi katika uzalishaji                                                      |
| Vipengele vilivyoondolewa kwenye matumizi     | Sampling/Roots/Tofauti za Logging, mbadala za sasa, usajili wa hiari/uwekaji lebo wa maendeleo na kiendelezi cha Tasks                | Hakuna dai kwamba kila kiendelezi cha hiari kilisambazwa au kujaribiwa                                            |
| OAuth na uidhinishaji | Majukumu ya seva ya rasilimali dhidi ya mteja/mtoa huduma, hadhira/mtoaji/ukaguzi wa upeo, hakuna kupitisha tokeni bila kubadilishwa, CIMD/PKCE/mwongozo wa SSRF | Ujumuishaji wa mtoaji shirikishi na vidhibiti vya uzalishaji vya wapangaji wengi havijathibitishwa                              |
| Uaminifu na athari zisizokusudiwa  | Uidhinishaji unaofungamana na mwombaji, ingizo lenye mipaka, upendeleo wa kiwango cha chini, maudhui ya zana yasiyoaminika na mwongozo wa ulinganishaji                      | Hakuna dai la jumla kwamba vishikizo, maelezo au vichujio vya maudhui vinatekeleza uidhinishaji                         |

Utafutaji wa ruwaza zilizopitwa na wakati katika chanzo kinachofuatiliwa ulipata **19** matokeo, yaliyoainishwa badala
ya kuondolewa bila kuchambuliwa: miito minne halali ya C# ya stdio-builder, madai sita kwamba
vichwa vya kikao havipo, dai moja lililopachikwa la mbinu ya sampling ya MRTR, uanzishaji mmoja wa
kitengeneza funguo cha RSA, na matumizi saba/majaribio ya darasa la SDK `ClientSession`
. Haya hayathibitishi tabia ya zamani ya mawasiliano. Ulinganisho wa kihistoria,
hali zilizobainishwa za utangamano wa nje, majina mbadala ya CLI na maelezo ya vipengele
vilivyoondolewa kwenye matumizi yameendelea kuwekewa lebo kwa makusudi.

Mapitio huru ya tuli yaliyolenga mipaka ya uaminifu iliyobadilishwa katika uzalishaji
yaliripoti **hakuna udhaifu mpya wa chanzo wenye uhakika wa juu katika
wigo uliopitiwa**. Hayakuwa tathmini ya usalama ya msingi mzima, wakati wa utekelezaji, vitegemezi, usambazaji au tathmini rasmi.
Ushahidi wenye ufikiaji uliodhibitiwa unahifadhi vikwazo vya hali maalumu za SDK; hakuna
ugunduzi nyeti uliochapishwa kama ushauri wa umma wa usalama.

## Ushahidi na mapengo ya vichanganuzi

| Ukaguzi                           | Ushahidi wa sasa                                                                                                              | Ufafanuzi wa kikomo                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Masafa ya arifa za awali za GitHub    | ID zote 185 za awali zililinganishwa katika picha ya Desemba 3: 182 zilikuwa wazi na tatu zilizorekebishwa zilikuwa zimepitwa na wakati katika msingi; 182 zilitambuliwa upya kuwa wazi ndani ya mazingira ya ndani       | Ni hali ya kihistoria, si ya sasa ya arifa; haiwakilishi uchanganuzi wa ushauri mpya wala kufungwa kwa moja kwa moja kunakotokana na kazi hii         |
| Ukaguzi wa npm                      | Ukaguzi kadhaa wenye upeo maalumu ulifaulu; majaribio mengi ya mwisho ya kusasisha yalirudisha HTTP `429`; hitilafu za TLS za endpoint ya moja kwa moja zimehifadhiwa            | **HAIJATHIBITISHWA** pale uliposhindwa; grafu za awali za usalama pekee si matokeo ya ukaguzi wa uhamiaji wa kisasa             |
| NuGet                           | Uchanganuzi wa miradi kumi na miwili haukuripoti udhaifu unaojulikana katika ukaguzi wa wamiliki waliokusanywa                                           | Si uthibitisho wa usalama wote wa programu                                                                        |
| Cargo                           | Ukaguzi sita wa asili ulifaulu baada ya urekebishaji; maonyo ya taarifa kuhusu matengenezo yamehifadhiwa                                       | Ulinganifu wa ushauri na idadi ya matukio ya arifa za GitHub ni vipimo tofauti                                     |
| dependency-check ya Java           | Hifadhidata ya NVD/ufikiaji wa API haukukamilika                                                                                            | **HAIJATHIBITISHWA**, si uchanganuzi safi                                                                             |
| Python                          | Ushahidi wa awali wa ukaguzi wa asili umehifadhiwa; mazingira mapya yaliyofungwa kwa matoleo yanarejeshwa na kufaulu `pip check`                                  | Uthabiti wa vitegemezi si uchanganuzi wa udhaifu; matokeo ya awali hayathibitishi kila mazingira ya mwisho |
| Uundaji wa hiari wa chanzo cha Inspector | Mabatilisho yaliyobainishwa ya Module 10: ukaguzi wa root, web na launcher ulirudisha sifuri; usasishaji tofauti wa mradi mdogo wa CLI ulishindwa kwa sababu ya `429`/TLS | Toleo la chanzo, uchapishaji wa npm, CLI, GUI na ukaguzi wa mti mzima ni madai tofauti                           |
| CodeQL                          | Ukaguzi wa PR ya Module 03 ulifaulu uchanganuzi wa lugha tano; [`main` utekelezaji katika `5fea3b7`][main-codeql] ulifaulu zote sita (unaongeza Actions)   | Utekelezaji ulioonekana si uthibitisho wa usanidi wa hifadhi nzima; mipangilio ya usanidi chaguomsingi **HAIJATHIBITISHWA**       |
| Siri                         | Uchanganuzi wa mwisho wa mti wa kazi uliositiri taarifa ulipata JWT moja ya maabara iliyokwisha muda na isiyobadilishwa; hakuna kitambulisho hai kilichothibitishwa; API haikufikika         | Si uchanganuzi wa uhalali wa moja kwa moja wa vitambulisho au wa historia kamili; hakuna ubadilishaji wa vitambulisho wala uandikaji upya wa historia                      |

Ukaguzi wa Inspector CLI ulitumia commit rasmi ya chanzo
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Utekelezaji wa toleo `2.17.0` ulithibitishwa
kutoka kwenye chanzo hicho. Ulinganifu wa uchapishaji wa npm uliendelea kutopatikana.
Module 10 inaeleza mabatilisho finyu na yanayoweza kurudiwa ya zana za hiari na uthibitisho tofauti
wa GUI; matokeo hayo hayathibitishi mti wa CLI usiobadilishwa uliotumiwa kwingine.

## CI, wigo wa masasisho na kurudia matokeo

[PR #1281][pr1281] iliongeza uthibitishaji wa asili unaochujwa kwa njia, ugunduzi wa manifest,
miunganisho ya utegemezi ya seti za pamoja na wigo wa Dependabot. Imeunganishwa katika
`main`.

### Ushahidi wa sasa uliopangishwa kwenye `main`

Katika `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, inayojumuisha
PR zote za uhamiaji na safari ya wanaoanza:

- Utekelezaji wa [uthibitishaji wa sampuli][main-ci] (tukio la push; [ufafanuzi wa
  workflow](.github/workflows/samples-ci.yml)) **ulifaulu: kazi 29 kati ya 29
  zilifaulu**. Hizi zinajumuisha kazi ya uteuzi pamoja na **vitengo 28 vya utekelezaji wa asili**
  (6 vya Cargo, 8 vya Maven, 3 vya npm, 2 vya NuGet na 9 vya pip). Hakuna kilichorukwa.
- Utekelezaji wa [CodeQL][main-codeql] ulifaulu kazi zote **sita** za uchanganuzi: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin na C#. GitHub iliripoti
  tukio lake kama `dynamic`; usanidi halisi wa usanidi chaguomsingi unaendelea kuwa
  **HAUJATHIBITISHWA** (tazama [jedwali la mipangilio](#historical-security-alert-snapshot-and-local-applicability)).
- Utekelezaji wa ndani uliorudiwa katika commit hiyo hiyo ulifaulu majaribio **50** ya urejeshi ya miundombinu
  (picha ya awali hapa chini ilirekodi 49). Ripoti kamili ya uteuzi iligundua tena
  maingizo **71** ya mfumo ikolojia/saraka yanayohusisha faili **99** za manifest
  na za kufunga matoleo zinazofuatiliwa, vitengo **28** vinavyotekelezeka na wanachama **43** wanaohusishwa
  na seti ya pamoja.

PR za baadaye za safari ya wanaoanza zinahusu hasa nyaraka, lakini nne kati yake
(#1323, #1325, #1329 na #1332) pia zilibadilisha daftari, msimbo au majaribio, na
PR #1332 ilibadilisha sajili ya sampuli. Mabadiliko hayo yalifanyika baada ya ushahidi
wa kifuatiliaji cha moduli kabla ya kuunganishwa; utekelezaji uliofaulu uliopangishwa kwenye `main` unayahusisha.
Utekelezaji huo hauthibitishi ufikiaji wa moja kwa moja wa mtoa huduma, tabia ya zana za kielelezo au
teknolojia saidizi, faragha ya faili ya tokeni ya Windows, wala kila mfano
wa ndani ya nyaraka.
Module 00, 01 na 12 hazina kitengo cha utekelezaji kilichopangishwa; ushahidi wake ni
ukaguzi wa awali wa ndani na wa ndani ya maandishi uliorekodiwa hapo juu, si matriki iliyopangishwa.

### Ushahidi wa kihistoria kabla ya kuunganishwa

Katika picha ya awali ya chanzo kilichounganishwa (`a76d99d1…`):

- **77** wagombea wa awali wa ukaguzi wanahifadhi uainishaji uliobainishwa.
- **71** maingizo yaliyogunduliwa ya mfumo ikolojia/saraka yanahusisha faili **99** za manifest zinazofuatiliwa
  na za kufunga matoleo.
- **28** vitengo vya utekelezaji wa asili vinajihusisha vyenyewe na wanachama **43** wa seti
  ya pamoja; hakuna kati ya maingizo hayo 71 linaloachwa kimyakimya.
- **49** majaribio ya urejeshi ya miundombinu yalifaulu, yakiwemo wigo halisi wa Dependabot-YAML
  , uelekezaji wa mteja huru/ugawaji wa kurasa/kisaidizi na njia za solution
  zinazofuatiliwa.
- Orodha ya tuli iliyotengenezwa upya ilipata **72** matangazo ya vitegemezi na
  kuchanganua faili **96** za Python. Uchanganuzi wa sintaksia si utekelezaji wa programu.

Hesabu zinatumia vigawanyo tofauti vilivyobainishwa. Seti ya pamoja hairudiwi
kwa kila mradi wa uzalishaji. Si mifano yote ya Markdown iliyo ndani ya maandishi inayotekelezwa na
workflow; ushahidi tofauti wa Module 01 wa lugha nne haupaswi
kuwakilishwa kama wigo wa matriki iliyopangishwa.

Orodha kamili za hoja za install/build/test kwa kila kitengo zinatunzwa katika
[sajili ya sampuli](../../.github/samples.json) na zinaelezwa katika
[nyaraka za runner](.github/scripts/README.md). Amri zinazokosekana,
misimbo ya kutoka isiyo sifuri na ugunduzi usio na majaribio husababisha kushindwa badala ya kurukwa.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Amri iliyo hapo juu inaunda ripoti ya uteuzi ya ndani; usiweke kwenye commit kumbukumbu zilizozalishwa
au data iliyohamishwa kwa uthibitishaji. Ukusanyaji wa sintaksia ya Python si uundaji wa kifurushi,
na kiteuzi kilichofaulu si matriki ya programu iliyofaulu.

Utekelezaji wa [kwanza wa ujumuishaji][initial-ci] ulishindwa kwa sababu ya njia isiyo sahihi ya solution ya Module 04
na manifest za awali zilizokosekana za Module 08/10. Hizo za mwisho zilitolewa na
uhamiaji wake. Utekelezaji wa pili ulithibitisha hitilafu ya njia ya solution. Ilikuwa
imerekebishwa katika PR #1281, pamoja na jaribio la urejeshi linaloshindwa kabla ya marekebisho. Utekelezaji
wa pili ulifaulu kazi zake nyingine 28, zikiwemo mbadala za Module 08/10.
Utekelezaji wa [chanzo kilichounganishwa na kurekebishwa][final-ci] ulithibitisha marekebisho ya kabla ya kuunganishwa
`a76d99d1…`: **MAFANIKIO, kazi 29 kati ya 29 zilifaulu**. Hizi zilijumuisha kazi ya ugunduzi
na miundombinu pamoja na **vitengo vyote 28 vya utekelezaji wa asili**. Hakuna kazi iliyokuwa
inasubiri, imeghairiwa, imeshindwa au imerukwa wakati matokeo ya mwisho yalisomwa. Kurukwa kwa kesi
za majaribio kulikorekodiwa, kama kesi ya hifadhidata ya moja kwa moja, bado kunatumika; kazi zilizofaulu
hazithibitishi wigo wa ujumuishaji wa moja kwa moja au kila mfano wa ndani ya nyaraka.

### Historia ya ujumuishaji

PR za moduli ziliandaliwa kama stack za asili na PR huru, kisha zikaunganishwa
katika `main` tarehe 3 Desemba 2026. Mpangilio wa awali wa mapitio umehifadhiwa kwa
marejeo:

- Stack ya asili **1287**: [#1278][pr1278] kisha [#1284][pr1284].
- Stack ya asili **1299**: [#1279][pr1279], [#1289][pr1289], kisha [#1301][pr1301];
  Seti ya .NET ya Module 04 inatumia kisaidizi cha Module 03.
- Stack ya asili **1300**: [#1277][pr1277] kisha [#1290][pr1290].
- PR zilizobaki za moduli zilikuwa huru. Masasisho ya hati za kihistoria za root
  yako katika [#1280][pr1280]; ripoti hii na miundombinu ya CI viko katika
  [#1281][pr1281].

Msingi wa stack/mpangilio/kichwa/na vidhibiti vya foleni vilikaguliwa kabla ya usajili na masharti kamili
ya baada ya utekelezaji yakathibitishwa baadaye. Usajili wa stack **haukuunganisha** wenyewe
PR, haukuwezesha auto-merge, haukuondoa arifa, haukufanya rebase ya matawi ya wamiliki wengine, wala haukubadilisha
mipangilio. Muunganisho uliofuata umewekwa kwenye historia ya PR.

## Nyaraka na kazi zilizobaki za waendeshaji

Marejeleo ya ndani yaliyothibitishwa kuwa hayapo na maeneo lengwa yaliyoondolewa
yalirekebishwa au kuondolewa kupitia PR za moduli husika. Viungo mbadala
vilikaguliwa, havikubashiriwa. Maeneo lengwa yenye ufikiaji uliozuiwa/na yenye masharti bado
hayajathibitishwa waziwazi. Ushahidi wa ukaguzi wenye upeo maalum si dai kwamba hazina matatizo kwenye hazina nzima: matokeo ya uumbizaji yaliyobaki, hasa mistari mirefu katika Moduli 01
—/02/04 na
baadhi ya nyenzo za kina, yametajwa katika PR husika. Ukaguzi kamili wa viungo vya Markdown kabla ya kuunganisha ulithibitisha
marejeleo ya ndani **818** katika **174
nyaraka**. Kati ya **malengo ya nje**, **441** 449 yalifanikiwa; manane bado
hayajathibitishwa kutokana na majibu yaliyokataliwa/yenye masharti, kuisha kwa muda wa maombi ya mtandao, au kurasa mbili za urambazaji wa kijamii za GitHub zilizorejesha HTTP 404 kwa watumiaji wasioingia. Nanga, HTML ghafi,
URL za wakati wa utekelezaji na tabia ya UI kwa watumiaji walioingia hazikuthibitishwa. Ukaguzi tofauti wa ndani pekee
wa nyaraka za Kiingereza katika uonyeshaji upya huu
nje ya (na `translations/` ulipata
`translated_images/`) marejeleo 1,520 ya faili za ndani **katika** nyaraka 175 **na hakuna lengwa lililokosekana kweli; kipengee pekee kilichoripotiwa kimakosa ni chanya ya uongo ya uzio wa msimbo**
katika
. Ulitumia `03-GettingStarted/10-advanced/README.md`mbinu tofauti ya kuhesabu na takwimu za kihistoria zilizo hapo juu, kwa hiyo seti hizo mbili haziwezi kulinganishwa, na haukukagua tena viungo vya nje, ambavyo bado
HAVIJATHIBITISHWA
katika hali iliyounganishwa. **Kila chanzo cha Markdown cha Kiingereza kilichobadilishwa kinahitaji kutafsiriwa upya baada ya kukaguliwa. Kila**
PR ya moduli na safari ya wanaoanza inaorodhesha njia zake halisi za chanzo;

ya mwisho yenye ufikiaji uliozuiwa
inatoa muungano wa PR za uhamishaji. Uonyeshaji upya huu
pia unabadilisha `retranslation-paths.json` na
Usihariri mwenyewe tafsiri zilizozalishwa. Katika `README.md`, `changelog.md` commit `REMEDIATION_REPORT.md`.
, hakuna commit `main` iliyogusa `5fea3b7`tangu Desemba 2, 2026, kwa hiyo nakala zilizotafsiriwa ziko nyuma ya mabadiliko yaliyounganishwa ya Kiingereza. Ni
pekee `translations/` inayofuatiliwa chini ya
; mtiririko wa kazi wa tafsiri unaorejelea `samples-ci.yml` haupo katika checkout hii. Wasimamizi lazima wathibitishe
`.github/workflows/`mchakato unaodumishwa wa Co-op Translator badala ya kudhani kuwa uzalishaji upya ulifanyika. `AGENTS.md` Hatua zilizosalia zinahitaji msimamizi aliyeidhinishwa au mazingira yaliyoidhinishwa:
Sasa kwa kuwa PR zimeunganishwa, endesha tena uhamishaji wote wa tahadhari wenye kurasa nyingi na uchanganuzi mpya wa ushauri wa usalama wa ndani, kisha uzilinganishe na picha ya kihistoria iliyo hapo juu.
Usichukulie viraka vilivyounganishwa kuwa tahadhari zilizofungwa. Linganisha rekodi tatu

zilizopitwa na wakati katika msingi kabla ya kuziondoa.

1. Thibitisha uchanganuzi wa siri, ulinzi wa kusukuma mabadiliko, mipangilio ya masasisho ya usalama na
   ueneo halisi wa CodeQL. Fuata MSRC kwa utoaji wa taarifa nyeti.
   Kamilisha ukaguzi wa moja kwa moja wa mtoaji
   PKCE
2. CIMD, hifadhidata
   RLS, modeli, wingu
3. wakala wa kati, UI na/ukaguzi wa uwekaji kwa kutumia rasilimali na vitambulisho vilivyoidhinishwa. Usichukulie mock au vifaa vya majaribio vya loopback/kuwa miunganisho hiyo./Kagua mapungufu ya SDK za upstream na ushahidi wa vichanganuzi vilivyozuiwa, na uthibitishe/seti nzima ya majaribio ya ulinganifu kabla ya kudai ulinganifu kamili.
   Tengeneza upya tafsiri kwa kutumia mchakato unaodumishwa na uthibitishe kuwa uliendeshwa,
   kwa kuwa mabadiliko ya Kiingereza yaliyounganishwa bado hayajaakisiwa.
4. Kwa kifupi
   mabadiliko ya uhamishaji na safari ya wanaoanza yameunganishwa kwenye
5. . Katika
   , uthibitishaji wa Sample uliopangishwa

**kazi 29 kati ya 29:** na CodeQL
`main`uchanganuzi sita kati ya sita `5fea3b7`ulifanikiwa, mifano ya ufundishaji ya wahusika wa kwanza sasa ina vibadala vya sasa vinavyofanya kazi bila mtandao, na mapengo yaliyosalia yamerekodiwa. Hali ya sasa ya kichupo cha Usalama haijaulizwa tena kwa ripoti hii: tahadhari 182 zilizo wazi (katika picha ya kihistoria ni za kabla ya miunganisho na si idadi ya sasa.) Uthibitishaji kamili wa uwekaji, vichanganuzi na itifaki
(haujathibitishwa.) Mipangilio
Mipangilio
Mipangilio
Mipangilio
Mipangilio **Mipangilio**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
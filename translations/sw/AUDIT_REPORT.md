# Ukaguzi wa uthibitishaji wa mtaala wa MCP

> **Msingi wa kihistoria, Desemba 2, 2026:** Ripoti hii ya sehemu inahifadhi
> picha za ukaguzi wa awali na matokeo ya sampuli; si ripoti ya hali ya sasa ya uhamishaji
> wala idhini ya usalama. Tazama
> [ripoti ya marekebisho](./REMEDIATION_REPORT.md) kwa mabadiliko yaliyofuata, ufunikaji wa uthibitishaji wa sasa,
> na vizuizi vilivyosalia. Ripoti hiyo inayoambatana inawasilishwa
> kando katika [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> kiungo chake cha jamaa kinahitaji PR hiyo kuunganishwa.
>
> **Marekebisho, Desemba 3, 2026:** Ukaguzi wa rekodi za
> ukaguzi unaoratibu ulibaini hali halisi ya kila rekodi na kugundua kuwa mauzo ya nje yote mawili yenye rekodi 185 yalikuwa na
> **arifa 184 zilizo wazi** (21 muhimu, 45 za juu, 96 za kati, 22 za chini) na arifa moja ya kati
> ambayo tayari ilikuwa imerekebishwa Oktoba 23, kabla ya ukaguzi huu. Hoja huru
> iliyopagineti ilithibitisha hali hizi. Bango la push la idadi 184 lilikuwa
> sahihi; rekodi 185 zilizorejeshwa hazikumaanisha arifa 185 zilizo wazi. Hakuna kufungwa kwa moja kwa moja
> kunakohesabiwa kwa marekebisho yaliyopendekezwa. Idadi ya awali hapa chini imehifadhiwa
> kama ripoti ya kihistoria, si jumla iliyorekebishwa ya hali ya sasa; tazama
> [ripoti ya marekebisho](./REMEDIATION_REPORT.md) kwa upatanisho wa mwisho.
> Arifa za Dependabot zilizotupiliwa mbali
> arifa zilizo wazi za uchanganuzi wa msimbo, na ushauri wa hazina kila moja ulirudisha
> sifuri; idadi hizi hazithibitishi ufunikaji wa kichanganuzi. Uchanganuzi wa siri
> ulirudisha HTTP 404, na mipangilio ya usalama ilirudisha HTTP 403/404, kwa hiyo hizo
> zinabaki **HAIJATHIBITISHWA**. Marekebisho katika PR zilizo wazi si kufungwa kwa arifa moja kwa moja.

## Muhtasari wa kiutendaji

**Hali: sehemu; si idhini ya usalama.** Ukaguzi huu ulianza kwa
`main` katika `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` tarehe 2 Desemba,
2026. Tafsiri zilizozalishwa na picha zilizotafsiriwa hazikujumuishwa.
Maelezo ya marekebisho yanarejelea maombi ya kuvuta yaliyoandaliwa, si mabadiliko ambayo tayari
yameunganishwa kwenye `main`.

Vipimo vya sasa bado viko **2026-07-28**. Mifano kadhaa iliyojaribiwa
inatumia toleo hilo; seva nane za JavaScript/na TypeScript zilizojaribiwa bado zinakubaliana na
2025-11-25. Hii ni mifano ya uoanifu wa urithi, si utekelezaji wa itifaki ya sasa.
.

Picha zote mbili za GitHub zilizopagineti zina **arifa 185 zilizo wazi za Dependabot**.
Hakuna arifa iliyotupiliwa mbali, hakuna ombi la kuvuta lililounganishwa, na hakuna siri
iliyobadilishwa. Uchanganuzi wa siri haukuweza kufikiwa; jibu tupu la arifa za uchanganuzi wa msimbo
halithibitishi kuwa CodeQL inafunika hazina.

| Ukali | Zinazotumika kabla | Zinazotumika baada | Mpya nje ya masafa ya awali ndani ya eneo husika | Tayari hazipo katika main iliyokaguliwa | Bado zimeathiriwa au hazijasasishwa ndani ya eneo husika |
|---|---:|---:|---:|---:|---:|
| Muhimu | 21 | 21 | 4 | 2 | 15 |
| Juu | 45 | 45 | 36 | 0 | 9 |
| Wastani | 97 | 97 | 89 | 1 | 7 |
| Chini | 22 | 22 | 20 | 0 | 2 |
| Jumla | 185 | 185 | 149 | 3 | 33 |

Hizi ni **idadi za matukio ya arifa**, si udhaifu wa kipekee. Ulinganisho wa masafa ya ndani
si utatuzi wa GitHub, uchanganuzi mpya na wa kina wa ushauri,
au uthibitisho wa uwezekano wa kutumiwa vibaya. Idadi za GitHub hazitabadilika hadi
wasimamizi waunganishe mabadiliko yanayotumika na GitHub ihesabu upya arifa.

Ripoti inayoambatana yenye ufikiaji uliozuiliwa ina Rejista ya Arifa yenye safu 185, matoleo ya awali
na ya mwisho yaliyolinganishwa, vitambulishi vya ushauri, makundi ya marekebisho, vizuizi vya kila moja, na
orodha kamili. Utoaji ghafi wa arifa ulioidhinishwa na
siri zilizofichwa zilizopatikana kwa uchanganuzi hazijawekwa kimakusudi kwenye **hazina hii ya umma
kulingana na**, SECURITY.md [na](./SECURITY.md).
Ripoti inayoambatana na ushahidi wa amri zimehifadhiwa pamoja na kipindi cha ukaguzi.

## Msingi

Vyanzo rasmi vilikaguliwa tarehe **2026-12-02 UTC**. Toleo la kifurushi si toleo la
itifaki, na tangazo la toleo halithibitishi kuwa sampuli inajengwa.

| Kipengele | Toleo thabiti la hivi karibuni lililoonekana | Chanzo na sifa |
|---|---|---|
| Vipimo vya MCP | 2026-07-28 | [Vipimo](https://modelcontextprotocol.io/specification), [toleo](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [orodha ya mabadiliko](https://modelcontextprotocol.io/specification/2026-07-28/changelog). Historia kamili ya matoleo iliyopagineti haikuwa na toleo au RC jipya zaidi; 2026-07-28-RC ilitangulia toleo la mwisho. |
| Python `mcp` | 2.3.0 | [Toleo rasmi](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 au la baadaye. |
| SDK ya TypeScript iliyogawanywa | 2.4.0 | [Toleo rasmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core, na server-legacy ni vifurushi tofauti. Toleo la Node adapter ni 2.1.2. |
| SDK ya TypeScript ya kifurushi kimoja `@modelcontextprotocol/sdk` | 1.32.2 | [Toleo rasmi](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Usisakinishe SDK ya kifurushi kimoja 2.4.0 ambayo haipo. |
| C# `ModelContextProtocol` | 2.4.0 | [Toleo rasmi](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). Utekelezaji wa wakati wa kuendesha bado haujathibitishwa hapa. |
| SDK ya Java | 2.2.0 | [Toleo rasmi](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Toleo rasmi](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI na SDK ya msingi ya Java zina nambari tofauti za matoleo. |
| Rust `rmcp` | 3.12.1 | [Toleo rasmi](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Haipo | Hakuna faili za udhihirisho wa utegemezi za Go zilizofuatiliwa zilizopatikana katika moduli za Kiingereza zilizokaguliwa. |
| MCP Inspector | Toleo la 2.17.0 | [Toleo rasmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Kioo cha npm kilichosanidiwa kiliripoti 2.16.0; ulinganifu wa uchapishaji na utekelezaji wa Inspector 2.17.0 **HAIJATHIBITISHWA**. |
| Uidhinishaji | 2026-07-28 | [Mahitaji rasmi ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Mbinu bora za usalama | 2026-07-28 | [Mwongozo rasmi wa usalama](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Rejista ya Arifa

Rejista yenye ufikiaji uliozuiliwa ina safu moja kwa kila arifa inayotumika, ikijumuisha chanzo,
nambari, GHSA/CVE, ukali na alama ya CVSS iliyotolewa, kifurushi, mfumo-ikolojia, faili ya udhihirisho,
moduli, masafa yaliyoathiriwa, toleo lenye marekebisho, uhusiano na upeo wa utegemezi,
PR ya Dependabot, umri kwa siku za UTC, matoleo ya msingi, matoleo ya mwisho, na uamuzi.
Sehemu zinazokosekana zimewekewa lebo **HAIJATHIBITISHWA**, hazijakisiwa.

Utoaji unajumuisha kurasa zote za arifa za Dependabot zilizo wazi na zilizotupiliwa mbali, arifa zilizo wazi za
uchanganuzi wa msimbo, na ushauri wa hazina. Picha zote mbili zilirejesha:

| Chanzo | Matokeo yaliyoonekana |
|---|---|
| Arifa za Dependabot zilizo wazi | 185: 179 npm, 2 pip, 4 Rust |
| Arifa za Dependabot zilizotupiliwa mbali | 0 |
| Arifa za uchanganuzi wa msimbo zilizo wazi | 0; kuwezeshwa kwa kichanganuzi na ufunikaji wa lugha havijathibitishwa |
| Arifa za uchanganuzi wa siri zilizo wazi | **HAIJATHIBITISHWA: HTTP 404**, imezimwa au haipatikani |
| Ushauri wa usalama wa hazina | 0 |
| PR za Dependabot zilizo wazi | 0; hakuna PR za Dependabot za kukagua au kuunganisha |

Arifa tatu zinazotumika zimepitwa na wakati ikilinganishwa na `main` lockfile zilizokaguliwa. Kiambatisho
kilichozuiliwa kinaweka ushahidi halisi na kupendekeza kuhesabu upya kabla ya
kufikiria `inaccurate` kuzitupilia mbali. Hazihesabiwi kuwa zimerekebishwa na marekebisho haya.
Makundi mengine ambayo hayajatatuliwa yana jukumu la mmiliki lililotajwa, kizuizi wazi, na
hatua ya muda ya kupunguza athari; hazina haijamteua mmiliki yeyote binafsi.

### Maombi ya kuvuta yaliyoandaliwa

| Upeo | Ombi la kuvuta | Matukio ya arifa za awali yaliyoshughulikiwa hivi karibuni | Vizuizi |
|---|---|---:|---|
| Moduli 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Majaribio yote 12 ya auth yamefaulu; hili si dai kuwa npm-audit haina matatizo. |
| Moduli 03 npm na vikokotozi | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Amri mbili za majaribio za kishikilia nafasi zinafeli; usakinishaji safi wa basic-host umezuiwa; uhamishaji wa SDK ya urithi haujakamilika. |
| Lock za maabara za Moduli 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Maingizo mawili ya lock yatima ambayo tayari yalikuwa yamewekewa marekebisho pia yaliondolewa; Git ya nje/vitendo vya kompyuta ya mezani havikutekelezwa. |

Utatuzi wa asili wa msimamizi wa vifurushi ulitumika. Thamani za uadilifu za SHA512 zilizopo
zilihifadhiwa kwa vipengee vya npm ambavyo havikubadilishwa. Lock za Python zinahifadhi URL na heshi za
vipengee vya umma vya awali; grafu zao za utegemezi zinalingana na uzalishaji upya wa asili. `uv`
URL za sajili mahususi za kioo hazikuanzishwa kimakusudi.
Moduli 04 haina mabadiliko halisi ya utegemezi: jaribio la kusasisha halikutatua
arifa zake zilizosalia.

## Orodha ya vipengee

Orodha tuli ina **mizizi 77 ya sampuli inayoweza kuwa/maabara** na **46
faili za udhihirisho wa utegemezi** katika moduli 00 hadi 12. Baadhi ya mizizi ni masomo mwavuli
au maabara za msimbo uliopachikwa; hii si dai kwamba kuna programu 77 zinazoweza kuendeshwa kivyake
au kwamba kila kipande cha msimbo kilichozungushiwa alama kimeorodheshwa kikamilifu.

<!-- audit:inventory-summary -->

| Aina iliyogunduliwa | Mizizi inayoweza kuwa |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/vipande vilivyopachikwa | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

Orodha yenye ufikiaji uliozuiliwa inatoa sehemu zilizoombwa kwa kila mzizi: moduli, njia,
lugha, mazingira ya utekelezaji yaliyotangazwa, tamko la MCP SDK na toleo lililotatuliwa inapopatikana,
matoleo ya itifaki yaliyotajwa na kuonekana, viashiria vya usafirishaji, hali ya ukaguzi wa auth,
ugunduzi wa majaribio, hali ya ukaguzi wa hatua za kuendesha za README,/na idadi za arifa kwa ukali. Ulinganifu wa maneno muhimu si uthibitisho wa uidhinishaji sahihi
au tabia ya usafirishaji.
Uamuzi kuhusu matoleo yaliyofungwa na uoanifu

### Matoleo ya sasa ya vifurushi vya TypeScript vya moduli katika sampuli ya auth yanatatuliwa kuwa SDK 2.4.0;

- masafa ya faili yake ya udhihirisho yanaoana na mstari huo thabiti.
  Mifano iliyojaribiwa ya SDK 1.x ya kifurushi kimoja ni ya urithi. Hifadhi lebo zake hadi
- imports, API, faili za udhihirisho, clients, na ukaguzi wa itifaki vihamishwe kwa pamoja;
  kujengwa kwa TypeScript kunakofaulu peke yake hakutoshi.
  Kizuizi cha mfano wa utafiti wa Python
- hulinda uoanifu wa Chainlit `<2` na Semantic Kernel./Utatuzi mpya wenye vikwazo ulifaulu
  . Kuondoa `pip-audit`kizuizi bila kujaribu muunganisho ni
  HAIJATHIBITISHWA **Matamko ya Rust**.
- 2.1.0 yako nyuma ya toleo thabiti 3.12.1. Mifano ya Java inayotumia Spring `rmcp` AI 2.0.2 iko nyuma ya 2.1.0. Uoanifu na marekebisho chini ya vikwazo hivyo
  yanahitaji misururu ya zana inayokosekana; hakuna uboreshaji mkuu ambao haujajaribiwa uliofanywa.
  Matamko ya C
- ya 2.4.0 yanaendana na msingi wa SDK ulioonekana, lakini urejeshaji wa vifurushi,# ujenzi, majaribio, na utekelezaji wa itifaki bado
  HAIJATHIBITISHWA **Mategemezi ya Inspector yanajumuisha vipengee vya SDK vya zamani na vya kabla ya toleo. Tofauti ya**.
- kioo inazuia kuthibitisha kuwa Inspector ya hivi karibuni ilisakinishwa.
  Kiambatisho chenye ufikiaji uliozuiliwa kinajumuisha faharasa ya kufunga matoleo kwa mstari wa chanzo na maamuzi.

Maelezo ya maandishi hayachukuliwi moja kwa moja kuwa vizuizi vya utegemezi vilivyotekelezwa.
Ulinganifu na vipimo

## Hali zilizo hapa chini zinahusu

ushahidi uliotajwa **si kila tukio katika**, hazina. Nyaraka sahihi ni tofauti na ulinganifu wa wakati wa utekelezaji.
Sharti

<!-- audit:conformance -->

| Tathmini | Ushahidi wa faili | na mstari/Sifa | Kiini kisicho na hali na metadata ya ombi |
|---|---|---|---|
| Sahihi katika mwongozo; msimbo wa urithi bado upo | Ukaguzi saba wa kisasa wa ugunduzi wa Python ulifaulu; malengo nane ya JS/TS | `01-CoreConcepts/mcp-2026-07-28.md:73` | yaliyojaribiwa bado yanatumia mazungumzo ya awali./Makosa ya ugunduzi na toleo |
| Sahihi katika mwongozo na sehemu ya kisasa iliyojaribiwa | Malengo saba yalilikataa toleo lisilotumika kwa -32022. | `01-CoreConcepts/mcp-2026-07-28.md:73` | Vichwa vya uelekezaji na GET iliyotolewa |
| uwezo wa kuendelea tena/Sahihi katika mwongozo; sampuli nyingine za HTTP HAZIJATHIBITISHWA | Majaribio ya Auth HTTP yamefaulu; hakuna dai la ulinganifu wa HTTP katika hazina nzima. | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Ombi na majibu ya ingizo la MRTR |
| Mfano usio sahihi umerekebishwa | Mfano sasa unatumia method | `01-CoreConcepts/mcp-2026-07-28.md:106` | params na schema ya object; InputRequiredResult imethibitishwa dhidi ya aina za MCP 2.3.0./resultType inayohitajika |
| Maelezo yaliyokosekana yameongezwa; sehemu iliyojaribiwa ni sahihi | Majibu yote ya kisasa ya smoke yaliyoonekana yana complete. | `01-CoreConcepts/mcp-2026-07-28.md:135` | Ping na setLevel ya ukataji kumbukumbu vilivyoondolewa |
| Maelezo yaliyokosekana yameongezwa/Kiwango cha kumbukumbu kwa kila ombi kimeandikwa; kutokuwepo kwa mbinu hizi hakukujaribiwa kikamilifu. | Tasks na viendelezi | `01-CoreConcepts/mcp-2026-07-28.md:151` | Sahihi katika mwongozo; lebo za study-guide zimerekebishwa |
| Muunganisho wa Tasks ya majaribio haukujaribiwa kikamilifu. | Sehemu za akiba na orodha bainifu | `01-CoreConcepts/mcp-2026-07-28.md:170` | Maelezo yasiyokamilika yamesahihishwa; sehemu iliyojaribiwa ilionekana |
| Majibu ya kisasa ya smoke yanayoweza kuwekwa akiba yalikaguliwa; orodha za zana zilizorudiwa zilihifadhi mpangilio ndani ya kila mchakato. | Hitilafu ya rasilimali inayokosekana -32602 | `01-CoreConcepts/mcp-2026-07-28.md:144` | Sahihi katika mwongozo; ufunikaji wa hitilafu wakati wa utekelezaji HAUJATHIBITISHWA |
| Hakuna dai kwamba tawi la rasilimali inayokosekana la kila seva lilijaribiwa. | Sahihi katika mwongozo; ufunikaji wa hitilafu wakati wa utekelezaji HAUJATHIBITISHWA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Hakuna dai kwamba kila seva ilijaribiwa katika tawi la rasilimali inayokosekana. |
| 3.14 Sampuli | Ilani sahihi ya kuacha kutumika na mbadala wake | `03-GettingStarted/14-sampling/README.md:4` | Mibadilishano ya mbadala inayotegemea mtoa huduma HAIJATHIBITISHWA bila vitambulisho. |
| 5.4 Roots | Ilani sahihi ya kuacha kutumika na mbadala wake | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Roots hazijakusudiwa waziwazi kuwa njia ya kudhibiti ufikiaji. |
| 5.6 Sampuli | Ilani sahihi ya kuacha kutumika na mbadala wake | `05-AdvancedTopics/mcp-sampling/README.md:4` | Urekebishaji/mifano ya watoa huduma haikutekelezwa kikamilifu. |
| Vitambulisho vya wazi vya miito mbalimbali | Sahihi kwenye mwongozo; ufafanuzi wa uidhinishaji umeongezwa | `01-CoreConcepts/mcp-2026-07-28.md:93` | Uhusishaji kwa mpigaji, uidhinishaji kwa kila operesheni, muda wa kuisha na ubatilishaji vimeandikwa. |
| Mwenyeji/mteja/seva/istilahi za modeli | Sahihi katika ufafanuzi mkuu uliofanyiwa sampuli; ukaguzi wa jumla HAIJATHIBITISHWA | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Mwenyeji huunda vipengele vya mteja; nia ya modeli yenyewe haimaanishi utekelezaji wa usafirishaji wa MCP. |

<!-- /audit:conformance -->

Malengo saba ya Python yalikubali ugunduzi wa 2026-07-28 na yakakataa
toleo lisilotumika kwa kutumia `-32022`; malengo manane ya JavaScript/TypeScript yalijadiliana kuhusu
mbadala sawa badala yake. Maombi yaliyorudiwa `tools/list` yalikuwa na mpangilio thabiti ndani ya
kila mchakato uliojaribiwa. Hili halithibitishi mpangilio kati ya matukio mbalimbali wala hali zote za
seti ya majaribio ya ulinganifu.

## Matokeo ya sampuli

**IMEPITA** hapa inamaanisha ukaguzi uliotajwa ulifaulu, si kwamba kila hali iliyoombwa ya
mwisho hadi mwisho ilifaulu. **IMESAHIHISHWA** inaonyesha kasoro iliyorudiwa na kurekebishwa
. **IMESHINDWA** inamaanisha ukaguzi uliotekelezwa ulishindwa. **IMEZUIWA** inamaanisha kwamba
ufunikaji unaohitajika haujakamilika. Jedwali kamili la kila mzizi linafuata.

<!-- audit:sample-results -->

| Mzizi | Ukaguzi uliotekelezwa | Hali | Sifa |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa/ujenzi na usakinishaji umepita; majaribio kamili ya/muunganisho wa sampuli hayajakamilika |
| `03-GettingStarted/01-first-server/solution/dotnet` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/01-first-server/solution/java` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/01-first-server/solution/python` | stdio imepita (2026-07-28) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/01-first-server/solution/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/02-client` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/dotnet` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/java` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/rust` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/server` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/02-client/solution/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/03-llm-client/solution/java` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/03-llm-client/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/03-llm-client/solution/rust` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/03-llm-client/solution/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio imepita (2026-07-28) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/06-http-streaming/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/10-advanced/code/python` | stdio imepita (2026-07-28) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | Mkusanyiko wa npm umeshindwa | IMESHINDWA | Ujenzi ulipita; jaribio lililotangazwa ni mfano wa jaribio unaoshindwa |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa ujenzi na/usakinishaji umepita; majaribio kamili ya sampuli/hayajakamilika |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa ujenzi na/usakinishaji umepita; majaribio kamili ya sampuli/hayajakamilika |
| `03-GettingStarted/11-simple-auth/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/11-simple-auth/solution/typescript` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa ujenzi na/usakinishaji umepita; majaribio kamili ya sampuli/hayajakamilika |
| `03-GettingStarted/14-sampling/code/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/14-sampling/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | Mkusanyiko wa npm umeshindwa | IMESHINDWA | Ujenzi ulipita; jaribio lililotangazwa ni mfano wa jaribio unaoshindwa |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | Mkusanyiko wa npm umeshindwa | IMEZUIWA | Usakinishaji safi umezuiwa kwa sababu faili inayohitajika ya kioo haipatikani |
| `03-GettingStarted/samples/csharp/src` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/samples/java/calculator` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/samples/javascript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMESAHIHISHWA | Hitilafu ya itifaki ya stdout ilizalishwa tena na kurekebishwa; jaribio la kurudi nyuma la hesabu na kugawa kwa sifuri limepita |
| `03-GettingStarted/samples/python` | stdio imepita (2026-07-28); majaribio 2 ya pytest na ukaguzi wa moja kwa moja wa/vitendaji vya itifaki vimepita | IMEPITA | Ukaguzi wa stdio wa Calculator ulipita; si uthibitisho wa jumla wa ulinganifu |
| `03-GettingStarted/samples/rust` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `03-GettingStarted/samples/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMESAHIHISHWA | Hitilafu ya itifaki ya stdout ilizalishwa tena na kurekebishwa; jaribio la kurudi nyuma la hesabu na kugawa kwa sifuri limepita |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `04-PracticalImplementation/samples/java/containerapp` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `04-PracticalImplementation/samples/javascript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `04-PracticalImplementation/samples/python` | stdio imepita (2026-07-28) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `04-PracticalImplementation/samples/typescript` | Mkusanyiko wa npm umepita; stdio imepita (2025-11-25) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `05-AdvancedTopics` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `05-AdvancedTopics/mcp-oauth2-demo` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `05-AdvancedTopics/web-search-mcp` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `08-BestPractices/reliability-sidecars/python` | Majaribio 6 ya unittest yamepita | IMEPITA | Zoezi la kutegemewa la ndani lililoandikwa lilijaribiwa; hakuna dai la muunganisho wa huduma iliyopangishwa |
| `09-CaseStudy/docs-mcp/solution/python` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio imepita (2026-07-28) | IMEZUIWA | Jaribio fupi la stdio limepita; si uthibitishaji kamili wa README/ya wingu/wa HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa ujenzi na/usakinishaji umepita; majaribio kamili ya sampuli/hayajakamilika |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio imezuiwa (2026-07-28) | IMEZUIWA | Ugunduzi na/hali ya hewa ya majaribio ilipita; zana za Git za nje na VS Code hazikuitwa kimakusudi |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | Mkusanyiko wa npm umepita | IMEZUIWA | Ukaguzi wa ujenzi na/usakinishaji umepita; majaribio kamili ya sampuli/hayajakamilika |
| `11-MCPServerHandsOnLabs/00-Introduction` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/01-Architecture` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/02-Security` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/03-Setup` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/04-Database` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Utekelezaji haujathibitishwa; orodha tuli pekee | IMEZUIWA | Usanidi safi unaotumia README pekee, utekelezaji,/miito ya zana au miunganisho inayohitajika haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/06-Tools` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/08-Testing` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/10-Deployment` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Muda wa utekelezaji HAUJATHIBITISHWA; orodha tuli pekee | IMEZUIWA | Usanidi safi unaohitajika kwa README pekee, muda wa utekelezaji/miito ya zana, au miunganisho haikujaribiwa kikamilifu |

<!-- /audit:sample-results -->

### Amri na matokeo yaliyoonekana

| Ukaguzi | Amri | Ushahidi ulioonekana |
|---|---|---|
| Ukaguzi wa miradi ya npm | Katika kila moja ya miradi 17: `npm ci --ignore-scripts --no-audit --no-fund`, build iliyotangazwa, majaribio yaliyotangazwa pale yalipokuwepo | Vikundi 14 vya amri vilifaulu, 3 vilishindwa. Miradi mingi haina majaribio. Hati za mzunguko wa maisha zililemazwa kimakusudi, kwa hivyo huu si utekelezaji halisi wa kila utaratibu wa usanidi wa README. |
| Majaribio ya urejeshaji wa Calculator | JavaScript `npm test`; TypeScript `npm test` huunda kisha huendesha jaribio la pamoja | Zote zilifaulu. Kabla ya marekebisho, maandishi ya kuanzisha katika stdout yalisababisha uchanganuzi wa JSON kushindwa. Zana zote nne za hesabu na kugawa kwa sifuri vilikaguliwa. |
| Uthibitishaji wa TypeScript | `npm run build` na `npm test` | Build na majaribio 12 yalifaulu. Kuingia kwa kutumia mtoa huduma wa uidhinishaji wa nje hakukujaribiwa. |
| Calculator ya Python | `python -m pytest -q`; iliyopo `test_calculator.py` | Majaribio mawili ya pytest na ukaguzi wa moja kwa moja wa itifaki/ya utendaji yalifaulu. |
| Kipengele saidizi cha kutegemewa | `python -m unittest discover` katika saraka yake ya mfano | Majaribio sita yalifaulu, yakiwemo ya kushindwa/kuanzisha upya/na hali za wakati mmoja. |
| Jaribio la haraka la itifaki ya Stdio | Ya ndani ya kipindi `smoke-stdio.py` huanzisha kila seva na kutuma JSON-RPC | PASS 14, IMEZUIWA 1. Ugunduzi au uanzishaji wa awali wa zamani, uorodheshaji wa zana unaorudiwa, miito salama ya zana iliyokaguliwa, rasilimali zilizoonyeshwa/violezo na vidokezo vilijaribiwa. Sehemu za kisasa zinazohitajika za `resultType` na akiba zilikaguliwa. |
| Sintaksia ya Python | Changanua faili zote za Python za Kiingereza zinazofuatiliwa kwa `ast.parse` | Faili 39 zilichanganuliwa. Hii haithibitishi usahihi wa muda wa utekelezaji. |
| Kurejesha kufuli za maabara | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Faili zote mbili za mwisho za kufuli za kikanoni zilirejeshwa; vifurushi 38 kila moja. Ukaguzi wa haraka ulitumia mazingira haya haya ya maabara. |

Miradi ya hali ya juu ya TypeScript na MCP Apps my-app hujengwa, lakini hati zake za majaribio zilizotangazwa ni
vihifadhi nafasi vinavyoshindwa. Basic-host haiwezi kukamilisha usakinishaji safi
kwa sababu kioo kilichosanidiwa hurejesha 404 kwa kifaa kinachohitajika.
Usiondoe kimyakimya hitilafu hizi wala kusema kwamba mifano imejaribiwa kikamilifu.

Node 24.23.0 na Python 3.13.14 zilitumika katika zana za ukaguzi zilizotengwa. Mfumo mwenyeji
ulikuwa na muda wa utekelezaji wa .NET lakini haukuwa na SDK ya .NET, wala/Maven ya Java au Rust/toolchain ya Cargo.
Build, majaribio, vichanganuzi asilia, na ukaguzi wa itifaki ya moja kwa moja havijathibitishwa **HAIJATHIBITISHWA**.
Hakuna mabadiliko ya jumla ya muda wa utekelezaji yaliyofanywa kwenye mashine ya pamoja.

Msimbo unaotegemea wingu, kuondolewa kwa modeli/upatikanaji wa deployment, Azure
usanidi, mtiririko wa moja kwa moja wa OAuth-provider, utengaji wa RLS wa hifadhidata, mwingiliano wa VS Code
na tabia ya HTTP nje ya majaribio ya auth bado **HAIJATHIBITISHWA**.
Hakuna vitambulisho vilivyotolewa. Majina mbadala ya deployment hayapaswi kudhaniwa kuwa
vitambulisho kikanoni vya modeli. Si kila kipande cha README kilikusanywa au kulinganishwa na
utekelezaji wake, na majaribio ya haraka yaliyokosekana hayakuongezwa kwenye maabara zote.

## Matokeo ya usalama

### Ukaguzi wa maudhui

Mwongozo wa usalama wa [chanzo](./02-Security/mcp-security-best-practices.md)
tayari unashughulikia uthibitishaji wa audience ya tokeni, kutopitisha maombi, vipini vinavyofungamanishwa na mpigaji,
ruhusa za kiwango cha chini, mipaka ya ingizo, mabadiliko ya ufafanuzi wa zana, na idhini ya proksi.
Mfano wa [auth](./02-Security/samples/cimd-dcr-auth/README.md) unatofautisha
uthibitishaji wa seva ya rasilimali na majukumu ya seva ya/idhinishaji ya mteja,
unapendelea CIMD, unaandika PKCE na vidhibiti vya SSRF, na una majaribio ya JWT na
wigo. Uchunguzi huu si ukaguzi kamili wa kila kipande cha usalama.

<!-- audit:security-coverage -->

| Mada | Tathmini | Faili/ushahidi wa mstari |
|---|---|---|
| OAuth 2.1 / PKCE | Ipo katika usanidi wa auth; mtiririko wa mtoa huduma wa moja kwa moja HAUJATHIBITISHWA | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadata ya rasilimali zilizolindwa na viashiria vya rasilimali | Ipo katika mwongozo wa auth; mwingiliano kati ya watoa huduma HAUJATHIBITISHWA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Uthibitishaji wa audience / kutopitisha maombi | Ipo; JWT/majaribio ya wigo yamefaulu katika mfano wa auth | `02-Security/mcp-security-best-practices.md:42` |
| Uthibitishaji wa mtoaji wa RFC 9207 | Kanuni ya mtoaji anayekosekana kwa masharti imerekebishwa; mtiririko wa kivinjari cha mteja HAUJATHIBITISHWA | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD inapendelewa / DCR imepitwa na wakati | Ipo; uainishaji wa utaratibu ulijaribiwa | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Mwakilishi aliyepotoshwa | Ipo; utekelezaji kamili wa proksi HAUJATHIBITISHWA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Imeandikwa kama jukumu la seva ya uidhinishaji; upana wa utekelezaji HAUJATHIBITISHWA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Utekaji nyara wa kipindi na kipini | Ipo kwa vipini; vipindi vyote vya zamani vilivyohifadhiwa HAVIJATHIBITISHWA | `02-Security/mcp-security-best-practices.md:56` |
| Kuingiza maagizo kwenye vidokezo, kuchafua na kuvuta zulia | Mipaka/vidhibiti vya mabadiliko ya metadata vipo; ufanisi HAJATHIBITISHWA | `02-Security/mcp-security-best-practices.md:76` |
| Ruhusa za kiwango cha chini na uthibitishaji wa ingizo | Ipo; si uthibitisho kwamba kila mfano uliopachikwa unatekeleza haya | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / Kubadilisha DNS tena | HAIJATHIBITISHWA katika mifano yote ya HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Utunzaji wa siri na tokeni/Uwekaji wa PII kwenye kumbukumbu | Ufunikaji wa kichanganuzi ni wa sehemu; historia na njia zote za uwekaji kwenye kumbukumbu HAVIJATHIBITISHWA | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID na RLS ya hifadhidata | Maandishi yaliyochaguliwa yalikaguliwa; utengaji wa wapangaji na mtiririko wa utambulisho wa moja kwa moja HAVIJATHIBITISHWA | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Maandishi ya mafundisho yaliyorekebishwa yanaeleza kukosekana kwa`iss` kukataa kwa masharti,
hali ya MRTR iliyolindwa dhidi ya kuchezewa, na uidhinishaji katika kila operesheni ya kipini.
Mifano mikubwa iliyopachikwa ya hifadhidata, OAuth ya hali ya juu, Entra ID, na mingine
bado inahitaji ukaguzi wa muda wa utekelezaji na wa maana wa mstari kwa mstari. Hakuna dai linalotolewa kwamba
idhinishaji, shell, SQL, njia za faili, Origin, uwekaji wa tokeni kwenye kumbukumbu, au utunzaji wa PII
vyote ni salama.

### Ufunikaji wa ukaguzi wa msimbo

Msaidizi wa ukaguzi wa usalama uliopatikana katika mazingira haya ulikubali faili zilizobadilishwa pekee
na ukakataa ukaguzi wa hali ya awali wakati tofauti ya awali ilikuwa tupu. Kwa hiyo
jibu lake la tofauti tupu **si** tathmini ya udhaifu wa msingi.
Hapa hakuna dai la udhaifu mpya wa msingi katika chanzo lililothibitishwa kwa kujitegemea.

| # | Ukali | Faili | Mistari | Udhaifu | Uhakika |
|---|----------|------|-------|---------------|------------|

Jedwali tupu linaonyesha **ukaguzi wa msingi usiokamilika**, si hatari sifuri ya hazina.
Tahadhari za utegemezi zinazojulikana zimeorodheshwa kikamilifu katika Rejista ya Tahadhari yenye ufikiaji uliozuiliwa.
Matokeo ya chanzo yanayoweza kuwa nyeti lazima yashughulikiwe kwa kufuata MSRC, si masuala ya umma.

### Vichanganuzi vya utegemezi na siri

| Kichanganuzi | Matokeo | Vikomo vya ufunikaji |
|---|---|---|
| `npm audit --package-lock-only --json` | Ilijaribiwa kwa manifesti zote 17 za npm; ilizuiwa kwa kiasi kikubwa na HTTP 429 kwenye huduma ya ukaguzi iliyosanidiwa | Ukaguzi uliofaulu baadaye wa mradi wa auth bado unaonyesha tahadhari inayojulikana ambayo haijatatuliwa. Ufikiaji wa moja kwa moja wa rejista ulishindwa kwa TLS. Kushindwa si matokeo ya udhaifu sifuri; ufunikaji wa tahadhari mpya bado haujathibitishwa. |
| `pip-audit` | Hakuna udhaifu unaojulikana katika faili zote tano za manifesti za Python/malengo ya utatuzi yaliyokaguliwa | Mazingira ya Calculator, mahitaji ya hali ya juu, mahitaji yaliyozuiliwa ya kifani, na mazingira yote mawili halisi ya maabara yaliyogandishwa. pip ya zana iliyokuwa imepitwa na wakati mwanzoni ilisasishwa ndani ya mazingira yaliyotengwa na kukaguliwa tena. Hizi ni utatuzi mpya au ukaguzi wa mazingira halisi kama ilivyobainishwa, si uchanganuzi wa faili zote za kufuli za kihistoria. |
| Uchanganuzi asilia wa NuGet | **HAIJATHIBITISHWA** | `dotnet list package --vulnerable --include-transitive` unahitaji SDK ambayo haipo. |
| OWASP dependency-check | **HAIJATHIBITISHWA** | Java/Zana za Maven hazipo. |
| `cargo audit` | **HAIJATHIBITISHWA** | Rust/Zana za Cargo hazipo. Tahadhari nne za Rust bado zimeandikwa. |
| `govulncheck` | Haitumiki | Hakuna manifesti za Go zilizogunduliwa. |
| Gitleaks 8.30.1 | Vitu vitatu vya working tree vilivyoondolewa taarifa nyeti | Uchunguzi wa faragha ulibaini ubadilishaji mmoja wa shell usio wa siri na JWT mbili za nyaraka zilizokwisha muda wake. Uhalali wa sahihi na kukubalika kwa sasa kwa tokeni hizo bado hakujathibitishwa; hakuna iliyothibitishwa kuwa kitambulisho hai. Tafsiri zilizozalishwa, utegemezi, na build hazikujumuishwa. Historia ya Git haikuchanganuliwa. |

Hakuna ushauri mpya wa programu uliothibitishwa zaidi ya rejista hai
na uchanganuzi wa ziada uliokamilika. Uchanganuzi asilia usiokamilika unamaanisha kuwa hili si
uthibitisho kwamba GitHub ilipata kila suala. Ikiwa kitu kinachoshukiwa ni kitambulisho halisi, kichukulie
kuwa kimeathirika: mmiliki lazima akibadilishe mara moja na aamue kuhusu kuandika upya
historia. Usinakili thamani za tokeni kwenye masuala, PR, au ripoti hii.

### Mipangilio ya usalama ya hazina

Mipangilio ilikaguliwa tu; hakuna iliyobadilishwa.

| Mpangilio | Uchunguzi | Hatua inayopendekezwa |
|---|---|---|
| Tahadhari za Dependabot | Ufikiaji wa kusoma unaofanya kazi kwa tahadhari 185 zilizo hai; endpoint ya mipangilio ilirejesha HTTP 404 | Msimamizi athibitishe mipangilio na kuruhusu hesabu upya baada ya kuunganisha mabadiliko. |
| Masasisho ya usalama | **HAIJATHIBITISHWA: HTTP 404** | Uthibitishaji wa msimamizi unahitajika; kutokuwepo kwa PR za Dependabot zilizo wazi si ushahidi kwamba masasisho yamezimwa. |
| Masasisho ya matoleo | Hakuna iliyofuatiliwa `.github/dependabot.yml` au `.yaml` iliyopatikana | Ongeza ufunikaji kwa kila saraka ya manifesti na mfumo ikolojia baada ya ukaguzi wa wasimamizi. |
| Usanidi chaguomsingi wa CodeQL/lugha | **HAIJATHIBITISHWA: HTTP 403**, idhini ya msimamizi inahitajika; hakuna mtiririko wa kazi wa CodeQL unaofuatiliwa uliopatikana | Thibitisha usanidi halisi na ufunikaji wa lugha zilizopo. |
| Uchanganuzi wa siri/ulinzi wa push | **HAIJATHIBITISHWA**: endpoint ya tahadhari 404, mipangilio ya usalama ya hazina haipo kwenye jibu | Msimamizi lazima atofautishe vipengele vilivyozimwa na ukosefu wa ufikiaji wa kutosha. |
| Kuripoti udhaifu kwa faragha | API ilirudisha wazi `enabled: false` | Thibitisha sera na wasimamizi; MSRC ndiyo njia ya kuripoti iliyoandikwa. Usiwashe njia nyingine ya kuripoti inayoshindana bila idhini. |

## Masuala ya nyaraka

Kikagua viungo kilichanganua **faili 158 za Markdown za Kiingereza**, kikipata **viungo vya ndani 599
vinavyotokea** na **malengo 601 ya kipekee ya nje** kabla ya ripoti mpya.
Kilipata njia 583 za ndani zilizopo na matukio 16 ya njia zinazokosekana. Matokeo ya nje
yalikuwa 530 zinazofikika, HTTP 404 34/na wagombea 410 waliothibitishwa kwa GET,
majibu 27 ya HTTP ambayo hayajathibitishwa, hitilafu 9 za mtandao, na mfano 1 uliorukwa/wa URL ya ndani.
404 inayohitaji uthibitishaji au kutegemea muktadha huenda isionyeshe kuwa rasilimali imeondolewa.

<!-- audit:links -->

| Chanzo | Lengo | Matokeo |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Njia haipo (matukio 4) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Njia haipo (matukio 2) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Njia haipo (matukio 2) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Njia haipo (matukio 4) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Njia haipo (matukio 2) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Njia haipo (matukio 2) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404; mbadala HAUJATHIBITISHWA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404; mbadala HAUJATHIBITISHWA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404; mbadala HAUJATHIBITISHWA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404; mbadala HAUJATHIBITISHWA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404; mbadala HAUJATHIBITISHWA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404; mbadala HAUJATHIBITISHWA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404; mbadala HAUJATHIBITISHWA |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; mbadala HAIJATHIBITISHWA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; mbadala HAIJATHIBITISHWA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; mbadala HAIJATHIBITISHWA |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; mbadala HAIJATHIBITISHWA |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; mbadala HAIJATHIBISHWA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; mbadala HAIJATHIBISHWA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; mbadala HAIJATHIBISHWA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; mbadala HAIJATHIBISHWA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; mbadala HAIJATHIBISHWA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; mbadala HAIJATHIBISHWA |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; mbadala HAIJATHIBISHWA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; mbadala HAIJATHIBISHWA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; mbadala HAIJATHIBISHWA |

<!-- /audit:links -->

Viungo vya HTML ghafi, viashiria vya vichwa, URL zinazozalishwa kwa nguvu na URL zilizo ndani ya
mifano iliyozingirwa kwa alama za msimbo hazikukaguliwa kikamilifu. Ushahidi wenye ufikiaji uliowekewa vikwazo unahifadhi
ramani zote za chanzo za URL/. Hakuna URL mbadala iliyobuniwa kwa lengo la kunyamazisha
ukaguzi.

README ya mzizi na mwongozo wa masomo sasa vinaunganisha ukaguzi huu na kutofautisha sampuli za zamani
na upatikanaji wa sasa wa SDK. Rekodi ya mabadiliko inaorodhesha marekebisho haya.
README za vikokotoo viwili zinaeleza itifaki, majaribio na mahitaji ya stderr ya zamani jinsi yalivyo.
Vipande vingine vya msimbo na jedwali zima la mtaala havijalinganishwa kikamilifu
na kila utegemezi uliobadilika.

PR #1279 inaongeza mahitaji ya chini ya TypeScript katika README za seva ya kwanza, mteja na mteja wa LLM
kuwa Node.js 20, kulingana na adapta ya Hono iliyofungwa badala ya kuahidi uoanifu na
Node.js 18. Masafa yote yaliyofungwa ya matoleo ya Node katika miradi hiyo
yanakubali 20.0.0; huu ni ukaguzi wa metadata, si utekelezaji kwenye Node.js 20.

## Marekebisho yaliyopewa kipaumbele

| Kipaumbele | Hatua | Moduli inayowajibika/jukumu | Juhudi |
|---|---|---|---|
| Muhimu | Kagua na uunganishe PR tatu zenye wigo maalumu, kisha uliza tena kuhusu arifa; usidhani zimefungwa kiotomatiki | Wasimamizi wa moduli 02, 03, 10 | M |
| Muhimu | Tatua makundi yaliyobaki ya ushauri na uthibitishe kila njia iliyoathiriwa; vizuizi viko kwenye rejista yenye ufikiaji uliowekewa vikwazo | Wasimamizi wa moduli 03, 04, 10 na sampuli ya Rust | L |
| Juu | Panga kwa faragha wagombea wa siri na arifa za uchanganuzi wa siri zisizofikika; badilisha siri tu ikiwa kitambulisho halisi kimetambuliwa | Mmiliki wa usalama wa hazina, wamiliki wa vitambulisho | M |
| Juu | Kamilisha ukaguzi wa msingi wa usalama wa chanzo, uchanganuzi wa mifumo asilia, ukaguzi wa HTTP, ukaguzi wa wingu/na hifadhidata, pamoja na usakinishaji safi unaotegemea README pekee | Wamiliki wote wa sampuli | L |
| Juu | Hamisha sampuli za SDK za zamani kwa majaribio ya urejeshaji wa itifaki; hifadhi lebo zilizo wazi za zamani hadi zithibitishwe | Moduli 03, 04, 09, 10 | L |
| Wastani | Badilisha majaribio ya violezo yanayoshindwa na uongeze majaribio ya smoke yanayokosekana; kamilisha ushahidi wa utekelezaji kwa kila sampuli | Moduli 03 na maabara zilizobaki | L |
| Wastani | Linganisha arifa tatu zilizopitwa na wakati na grafu za utegemezi za tawi-msingi kabla ya kuziondoa kwa sababu zinazofaa | Msimamizi wa usalama wa hazina | S |
| Wastani | Thibitisha mipangilio ya usalama na uongeze ufuatiliaji wa masasisho ya matoleo chini ya ukaguzi wa wasimamizi | Wasimamizi wa hazina | M |
| Chini | Rekebisha viungo vya ndani vilivyothibitishwa na hakiki mbadala za URL za nje zinazoshukiwa kurejesha 404 | Moduli 02 hadi 12 na urambazaji wa mzizi | M |
| Chini | Tengeneza upya tafsiri baada ya mabadiliko yaliyoidhinishwa ya chanzo cha Kiingereza kuunganishwa | Wamiliki wa uwekaji otomatiki wa tafsiri | S |

## Maamuzi ya kibinadamu

- Wape wamiliki wanaowajibika makundi ya arifa ambayo hayajatatuliwa na sampuli ambazo utekelezaji wake haujakamilika
  ; majukumu ya wamiliki katika ripoti hii si mgawo kwa watu waliotajwa kwa majina.
- Amua kama kuhifadhi masomo ya zamani au kufadhili uhamishaji wa SDK uliothibitishwa kikamilifu.
- Rejesha ufikiaji wa vifurushi vilivyorekebishwa visivyopatikana, au chagua mbadala zinazotumika
  baada ya ukaguzi wa uoanifu. Usipuuze ukaguzi wa cheti.
- Amua kuhusu kuondoa arifa tu baada ya kukagua ushahidi wa utumikeji uliowekewa vikwazo
  ; hakuna kilichoondolewa hapa.
- Ikiwa mgombea yeyote wa siri ni halisi, ibadilishe na uamue kama historia inahitaji
  kuandikwa upya. Hakuna ubadilishaji wa kitambulisho wala operesheni haribifu ya historia iliyojaribiwa.
- Mwambie msimamizi athibitishe mipangilio ya kichanganuzi isiyofikika na aamue kama
  kuripoti kwa faragha kumezimwa kimakusudi chini ya sera ya MSRC.
- Toa mazingira yaliyoidhinishwa ya majaribio ya wingu/na hifadhidata, pamoja na vitambulisho, kupitia
  njia salama kwa uthibitishaji wa moja kwa moja uliosalia.

## Ushahidi na hitimisho

Kikao cha ukaguzi kinahifadhi nakala za arifa za kabla/na baada zenye mihuri ya muda, hitilafu za API,
metadata rasmi ya matoleo, orodha na JSON ya matoleo yaliyofungwa, kumbukumbu za amri za npm,
`pip-audit` matokeo, matokeo halisi ya ukaguzi wa maombi ya stdio, matokeo ya viungo na
ripoti iliyofichwa taarifa nyeti ya Gitleaks. Hati saidizi yenye ufikiaji uliowekewa vikwazo inarejelea vipengee hivi
bila kuweka vitambulisho au rekodi ghafi za usalama zilizothibitishwa kwenye hazina.

**Ya sasa kulingana na vipimo vya hivi karibuni vya MCP: kwa kiasi. Sampuli zote zinafanya kazi:
haijathibitishwa. Salama: haijathibitishwa.** Msingi ni wa sasa na
kasoro mahususi za mafunzo na vikokotoo zimerekebishwa, lakini seva nane zilizochunguzwa
bado zinatumia itifaki ya zamani na ufunikaji mkubwa wa utekelezaji na/usalama
bado haujathibitishwa. Hoja ya mwisho ya moja kwa moja bado inaonyesha **arifa 185 za Dependabot zilizo wazi:
21 muhimu, 45 za juu, 97 za wastani na 22 za chini**. PR tatu mpya zinahamisha matukio 149 ya awali
ya arifa kutoka nje ya masafa yaliyoripotiwa katika mazingira ya ndani; arifa nyingine tatu za moja kwa moja
tayari zilikuwa zimetatuliwa kwenye main iliyokaguliwa, na 33 bado zimeathiriwa au hazijarekebishwa
katika mazingira ya ndani. Idadi ya uchanganuzi wa siri haijulikani, si sifuri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
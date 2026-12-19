# Mwongozo wa kujifunza MCP kwa wanaoanza

Fuata hatua tano kuanzia kuelewa MCP hadi kujenga, kulinda na kutumia
muunganisho wako mwenyewe. Anza kwa [README kuu](./README.md), tumia ramani ya masomo
hapa chini kupanga masomo yako, na weka
[kamusi ya istilahi](./00-Introduction/glossary.md) karibu kwa istilahi usizozifahamu.

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Vipimo na sehemu za kuanzia za mtaala zilizounganishwa vilikaguliwa tarehe
3 Desemba 2026. Toleo lengwa la somo halihakikishi kwamba kila
mwenyeji au huduma ya nje inaliunga mkono; fuata maelezo ya uoanifu ya somo hilo.

## Chagua njia yako

- **Mgeni katika MCP:** Anza na [Kuelewa](#stage-1-understand), kisha kamilisha
  [Kujenga](#stage-2-build), [Kulinda](#stage-3-secure), na
  [Kutumia](#stage-4-apply) kabla ya kuchagua mada ya [Kusonga mbele zaidi](#stage-5-go-further) .
- **Njia ya haraka ya hiari:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Inakadiriwa dakika 180-345 (takriban saa 3-6), bila kujumuisha usanidi.** Njia hii
  inaruka masomo ya Kujenga; yarudie kupitia [Hatua ya 2](#stage-2-build) kabla ya
  kutegemea wateja wa LLM, miunganisho ya mwenyeji au usafirishaji wa mbali.
- **Tayari umeunda seva ya ndani:** Kagua hatua muhimu za Kuelewa na Kujenga,
  kisha anza kwenye Kulinda. Chagua lugha moja, si kila utekelezaji.
- **Kuchunguza bila ufikiaji wa wingu:** Fuata Kuelewa na mazoezi ya ndani ya
  seva/na mteja katika Kujenga. Mazoezi ya watoa modeli, watoa utambulisho na
  utekelezaji yana masharti yake ya awali; usisanidi huduma
  kwa sababu tu ya kusoma mtaala.

## Kabla ya kuanza

Kuelewa hakuhitaji uzoefu wa MCP wala akaunti ya wingu. Kwa Kujenga, uweze
kuhariri faili na kutekeleza amri ya terminal katika lugha moja inayoungwa mkono.
Tumia [Kuanza](./03-GettingStarted/README.md) kuandaa
mazingira ya utekelezaji, kidhibiti vifurushi na kihariri cha lugha hiyo. README ya kila mfano ina
vitegemezi na amri zake.

Mwenyeji [mwenyeji](./00-Introduction/glossary.md#host) hudhibiti ufikiaji wa modeli na ruhusa;
wateja wake [wateja](./00-Introduction/glossary.md#client) huwasiliana na
[seva](./00-Introduction/glossary.md#server). Modeli inaweza kupendekeza
[mwito wa zana](./00-Introduction/glossary.md#tool) , lakini si mteja wa MCP.
Anza na kikokotoo cha ndani kabla ya kuunganisha data halisi au zana zinazoweza kuandika.

**Viwango vinaeleza ujuzi wa kuanzia:** Mwanzo humaanisha kutokuwa na uzoefu wa awali wa MCP;
kati humaanisha unaweza kujenga na kukagua zana ya ndani; wa juu humaanisha unaweza
pia kuijaribu na kueleza mipaka ya uidhinishaji wake.

**Muda wote ni makadirio ya kupanga, si muda uliopimwa wa kukamilisha.** Tenga
dakika 20-40 kwa kusoma dhana au kisa, dakika 45-90 kwa somo la kawaida la
vitendo, na dakika 60-120 kwa muunganisho wa kiwango cha juu. Vighairi
vimeonyeshwa hapa chini. Muda haujumuishi usakinishaji wa mazingira ya utekelezaji, upakuaji, usanidi wa wingu
na utatuzi wa matatizo. Faharasa za urambazaji na suluhisho za lugha mbadala
si masomo ya ziada yenye muda uliokadiriwa.

## Njia ya kujifunza ya hatua tano

| Hatua | Lengo | Uko tayari kuendelea unapoweza... |
| --- | --- | --- |
| [1. Kuelewa](#stage-1-understand) | Eleza itifaki na mipaka yake | Tofautisha mwenyeji, mteja, seva, zana, rasilimali na kidokezo. |
| [2. Kujenga](#stage-2-build) | Endesha na ukague seva na mteja wa ndani | Tekeleza zana, kagua hoja na matokeo yake, na ueleze usafirishaji. |
| [3. Kulinda](#stage-3-secure) | Linda ufikiaji kabla ya kushiriki muunganisho | Tofautisha uthibitishaji na uidhinishaji, na ukatae operesheni isiyoidhinishwa. |
| [4. Kutumia](#stage-4-apply) | Jaribu na utumie muunganisho katika hali halisi | Onyesha jaribio lililofaulu, eleza hitilafu, na toa sababu za vidhibiti vya usambazaji. |
| [5. Kusonga mbele zaidi](#stage-5-go-further) | Chagua utaalamu au changia | Kamilisha tawi ulilochagua na uandike dhana na vikwazo vyake. |

Kila somo lina **hatua yake kuu** hapa chini. Nambari za folda hazibadiliki:
mpangilio wa kujifunza haufuati tu mpangilio wa saraka. README za sampuli na suluhisho
zinazosaidia ni za hatua sawa na somo lake kuu. Marejeo na
kamusi vinaweza kutumiwa tena katika hatua yoyote.

## Hatua ya 1: Kuelewa

**Masharti ya kuanza:** Hakuna uzoefu wa MCP unaohitajika. **Kiwango:** Mwanzo.
Soma kwa mpangilio huu; tumia kamusi kama rejeleo badala ya kujaribu kukariri.

| Mpangilio | Somo | Muda unaokadiriwa |
| --- | --- | --- |
| 1 | [00 Utangulizi](./00-Introduction/README.md) | dakika 20-40 |
| 2 | [01 Dhana kuu](./01-CoreConcepts/README.md) | dakika 20-40 |
| 3 | [Vipimo vya 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | dakika 20-40 |

**Kipimo cha uelewa:** Eleza jinsi mwenyeji anavyotumia mteja kuita seva, na utoe
mfano mmoja wa kila moja kati ya [rasilimali](./00-Introduction/glossary.md#resource),
[kidokezo](./00-Introduction/glossary.md#prompt), na zana. Eleza kwa nini
maelezo ya zana hayatoi ruhusa ya kuitekeleza. Endelea na Kujenga.

## Hatua ya 2: Kujenga

**Masharti ya kuanza:** Kipimo cha Kuelewa na mazingira moja ya programu yaliyosanidiwa.
**Kiwango:** Mwanzo. Anza kwa
[usanidi wa mazingira](./03-GettingStarted/README.md), kisha fuata mpangilio mkuu.
Mteja wa LLM anahitaji usanidi wa mtoa huduma ulioelezwa katika somo hilo;
usiweke vitambulisho vya siri kwenye faili za msimbo.

| Mpangilio | Somo | Muda unaokadiriwa |
| --- | --- | --- |
| 1 | [03.01 Seva yako ya kwanza](./03-GettingStarted/01-first-server/README.md) | dakika 45-90 |
| 2 | [03.02 Mteja](./03-GettingStarted/02-client/README.md) | dakika 45-90 |
| 3 | [03.03 Mteja mwenye LLM](./03-GettingStarted/03-llm-client/README.md) | dakika 45-90 |
| 4 | [03.04 Muunganisho wa VS Code](./03-GettingStarted/04-vscode/README.md) | dakika 45-90 |
| 5 | [03.05 Usafirishaji wa stdio](./03-GettingStarted/05-stdio-server/README.md) | dakika 45-90 |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | dakika 45-90 |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | dakika 30-45 |
| Hiari | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | dakika 45-90 |
| Hiari | [03.12 Sanidi wenyeji wa MCP](./03-GettingStarted/12-mcp-hosts/README.md) | dakika 45-90 |
| Hiari – wingu linahitajika | [03.16 Foundry Toolbox ni nini?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, rasilimali zinazolipiwa) | dakika 30-45 |

Kwa 03.02, [mifano kamili ya wateja](./03-GettingStarted/02-client/complete_examples.md)
ni nyenzo saidizi za hiari, si hatua nyingine ya msingi yenye muda uliokadiriwa.

Masomo ya hiari ni mazoezi mbadala ya zana za/mwenyeji, si masharti ya awali
kwa kila somo linalofuata. Tumia mahitaji ya kihariri na akaunti yaliyoorodheshwa.
Ikiwa huna akaunti ya mtoa modeli, kamilisha kazi ya seva ya ndani/na mteja
pamoja na usafirishaji kwanza, kisha urudi kwenye zoezi la LLM baadaye.

Kwa Inspector, tumia toleo lililorekebishwa la 2.18.0 na uchague itifaki ya kisasa.
Ikiwa hazina yako haina toleo hilo,
[mwongozo wa Inspector](./03-GettingStarted/13-mcp-inspector/README.md) una kiungo cha
mbadala wa CLI uliojengwa kutoka chanzo. Usitumie badala yake toleo lililoathiriwa la 2.17.0.

**Kipimo cha uelewa:** Tuma mwito wa kikokotoo kupitia mteja wako, kagua matokeo,
na ueleze tofauti kati ya [stdio](./00-Introduction/glossary.md#stdio) na
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Fanya ukaguzi wa ndani kutoka [03.08 Majaribio](./03-GettingStarted/08-testing/README.md)
sasa ikiwa itakusaidia; hatua yake kuu ni Kutumia. Tumia mifano isiyo na uthibitishaji ndani tu,
kisha endelea na Kulinda kabla ya kutumia data nyeti au kushiriki seva.

## Hatua ya 3: Kulinda

**Masharti ya kuanza:** Kipimo cha Kujenga. **Kiwango:** Kati kwa kazi za vitendo;
muhtasari wa usalama unafaa pia kwa wanaoanza. Usomaji saidizi una
viwango vyake hapa chini.
Soma muhtasari kabla ya kuongeza vitambulisho vya siri kwenye programu yako.

| Mpangilio | Somo | Muda unaokadiriwa |
| --- | --- | --- |
| 1 | [02 Muhtasari wa usalama](./02-Security/README.md) | dakika 20-40 |
| 2 | [03.11 Uthibitishaji rahisi](./03-GettingStarted/11-simple-auth/README.md) | dakika 60-120 |
| 3 | [05 Uidhinishaji wa OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | dakika 60-120 |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | dakika 60-120 |

Zoezi la Entra linahitaji usanidi wa programu ya/tenant ulioelezwa katika
README yake. Soma muundo bila kusanidi rasilimali ikiwa huna ufikiaji huo.
Onyesho la uthibitishaji msingi au la
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) halichukui nafasi ya
mtiririko wa uidhinishaji wa HTTP wa MCP.

Tumia usomaji huu saidizi inapohitajika; yote ni ya Kulinda. Orodha za ukaguzi
za biashara ni marejeo ya hiari, si masharti ya awali kwa seva ya kwanza ya ndani.

| Usomaji au zoezi | Kiwango | Muda unaokadiriwa |
| --- | --- | --- |
| [Mbinu bora za usalama](./02-Security/mcp-security-best-practices.md) | Kati hadi wa juu | dakika 30 |
| [Vidhibiti vya usalama](./02-Security/mcp-security-controls.md) | Juu | dakika 40 |
| [Rejeleo fupi la mbinu bora](./02-Security/mcp-best-practices.md) | Kati | dakika 30 |
| [Dhana za Azure Content Safety](./02-Security/azure-content-safety.md) | Mwanzo hadi kati | dakika 20 |
| [Utekelezaji wa Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (rejeleo la usanifu) | Kati | dakika 20 |
| [Ulinganisho wa CIMD na DCR ya zamani](./02-Security/samples/cimd-dcr-auth/README.md) | Juu | dakika 60-120 |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) inaeleza
metadata ya mteja; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
ni mbadala wa usajili uliopitwa na wakati.

**Kipimo cha uelewa:** Eleza [uthibitishaji](./00-Introduction/glossary.md#authentication)
na [uidhinishaji](./00-Introduction/glossary.md#authorization), bainisha
huduma ambayo tokeni ya ufikiaji imekusudiwa, na uonyeshe kukataliwa kwa
ombi lisiloidhinishwa katika zoezi lako la ndani. Masomo ya OAuth na Entra yako
hapa ingawa yamehifadhiwa katika moduli ya 05. Yarudie kabla ya somo la
usambazaji na muunganisho wowote wa Kusonga mbele zaidi unaotegemea utambulisho.

## Hatua ya 4: Kutumia

**Masharti ya kuanza:** Kipimo cha Kulinda. **Kiwango:** Kati.
Rudi kwenye moduli ya 03 kwa majaribio na usambazaji, kisha tumia ujuzi huo katika
moduli ya 04, kagua utegemezi katika 08, na uchague kisa kutoka 09.
Usambazaji unahitaji masharti ya awali yanayohusu jukwaa yaliyo katika somo lake, na unaweza
kusababisha gharama; muundo wa usambazaji si uthibitisho kwamba mazingira yako yako tayari.

| Mpangilio | Somo | Muda unaokadiriwa |
| --- | --- | --- |
| 1 | [03.08 Majaribio](./03-GettingStarted/08-testing/README.md) | dakika 45-90 |
| 2 | [03.09 Usambazaji](./03-GettingStarted/09-deployment/README.md) | dakika 60-120 |
| 3 | [04 Utekelezaji wa vitendo](./04-PracticalImplementation/README.md) | dakika 60-120 |
| 4 | [04 Uwekaji katika kurasa](./04-PracticalImplementation/pagination/README.md) | dakika 45-90 |
| Mazoezi ya hiari | [04 Uhifadhi wa akiba](./04-PracticalImplementation/caching/README.md) | dakika 30-45 |
| 5 | [08 Mbinu bora](./08-BestPractices/README.md) | dakika 20-40 |
| Mazoezi ya hiari | [08 Sidecar za uthabiti](./08-BestPractices/reliability-sidecars/README.md) | dakika 60-120 |
| Mazoezi ya hiari | [08 Muundo wa zana](./08-BestPractices/tool-design/README.md) | dakika 60-90 |
| 6 | [09 Muhtasari wa visa](./09-CaseStudy/README.md) | dakika 20-40 |

Chagua kisa baada ya mazoezi ya msingi. Hivi ni chaguo mbadala, si
sharti la kusambaza kila huduma iliyorejelewa:

| Kisa | Muda unaokadiriwa |
| --- | --- |
| [Mawakala wa usafiri](./09-CaseStudy/travelagentsample.md) | dakika 20-40 |
| [Azure DevOps na YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | dakika 20-40 |
| [Urejeshaji wa nyaraka, mipango ya masomo na muunganisho wa kihariri](./09-CaseStudy/docs-mcp/README.md) | dakika 45-90 |
| [Azure API Management](./09-CaseStudy/apimsample.md) | dakika 20-40 |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | dakika 20-40 |
| [Uchapishaji wa kijamii](./09-CaseStudy/publora-social-publishing.md) | dakika 20-40 |

**Hatua ya ukaguzi:** Tekeleza ukaguzi wa sampuli uliyochagua, eleza hitilafu moja inayotarajiwa
na ubaini mahitaji yake ya huduma za nje na ruhusa.
Kabla ya kuishiriki, rudi kwenye Secure na urudie Testing baada ya mabadiliko
ya usanidi. Endelea na tawi la Go further; huhitaji kukamilisha kila tawi.

## Hatua ya 5: Endelea zaidi

**Mwanzo:** Tumia hatua ya ukaguzi pamoja na masharti ya awali ya tawi yaliyo hapa chini.
Chagua mada zinazounga mkono lengo lako badala ya kusoma masomo yote ya kina
kwa mpangilio wa saraka. Faharasa ya [mada za kina](./05-AdvancedTopics/README.md)
na [faharasa ya sampuli](./05-AdvancedTopics/samples/README.md) huunganisha masomo na
utekelezaji wake. OAuth na Entra bado vimepangiwa Secure.

### Panua utekelezaji wako

**Kiwango:** Cha kina. Anza na seva yako ya ndani uliyoijaribu.
Mada zinazotegemea watoa huduma zinahitaji vitambulisho na rasilimali zilizotajwa katika kila
somo; uundaji wa moja kwa moja kupitia mtoa huduma si kipengele cha MCP Sampling kilichoondolewa.
Kwa zoezi la uundaji wa moja kwa moja, chagua deployment inayotumika na inayooana
na Responses API na mipangilio ya juhudi za kufikiri. Kagua masharti ya awali ya somo na
gharama; majaribio ya ndani hayahitaji akaunti ya wingu.

| Somo | Sharti la ziada la awali au lengo | Muda unaokadiriwa |
| --- | --- | --- |
| [03.10 Matumizi ya kina ya seva](./03-GettingStarted/10-advanced/README.md) | Zana, rasilimali na vidokezo | dakika 60-120 |
| [03.14 Uliza mtumiaji au modeli (limehamishwa)](./03-GettingStarted/14-sampling/README.md) | Limehifadhiwa kwa viungo vya zamani; linaelekeza kwenye 3.18 (uliza mtumiaji) na 5.6 au 3.3 (uliza modeli) | dakika 5 |
| [03.15 Programu za MCP](./03-GettingStarted/15-mcp-apps/README.md) | Mwenyeji anayeoana na unaotumia Apps | dakika 60-120 |
| [03.16 Foundry Toolbox ni nini?](./03-GettingStarted/16-foundry-toolbox/README.md) (si lazima – wingu linahitajika) | Usajili wa Azure na mradi wa Foundry wenye toolbox (rasilimali za kulipia) | dakika 30-45 |
| [03.17 Maombi yasiyo na hali na vishikio dhahiri](./03-GettingStarted/17-stateless-core/README.md) | Masomo ya kwanza ya seva/na mteja; Python, TypeScript au C# (Matoleo ya Java na Rust yanajumuisha tu ubadilishanaji wa msingi); hakuna utegemezi wa wingu | dakika 45-60 |
| [03.18 Ingizo la mtumiaji la safari nyingi](./03-GettingStarted/18-multi-round-trip/README.md) | Maombi yasiyo na hali; Python, TypeScript au C#; ingizo la ndani lisilo nyeti; hali ya URL katika Python, pamoja na mteja wa Java unaolingana na hali ya URL | dakika 45-60 |
| [03.19 Usajili na matukio ya mabadiliko](./03-GettingStarted/19-subscriptions/README.md) | Maombi yasiyo na hali na maabara ya akiba; Python pekee; hakuna utegemezi wa wingu | dakika 30-45 |
| [03.20 Hamisha mshirika wa Novemba na thibitisha itifaki iliyotumika](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Maombi yasiyo na hali; maabara ya Python, pamoja na kadi za uhamishaji za Python, TypeScript, C#, Java na Rust; hakuna utegemezi wa wingu | dakika 60-75 |
| [05 Muunganisho wa Azure](./05-AdvancedTopics/mcp-integration/README.md) | Usanidi wa Azure kwa kazi ya moja kwa moja | dakika 60-120 |
| [05 Utumiaji wa aina nyingi za data](./05-AdvancedTopics/mcp-multi-modality/README.md) | Msaada wa mtoa huduma wa modeli/kwa midia iliyochaguliwa | dakika 60-120 |
| [05 Kiambatisho cha usanifu wa deployment ya OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (si lazima) | [Somo la OAuth la ndani](./05-AdvancedTopics/mcp-oauth2-demo/README.md) na [masomo ya mifano](./09-CaseStudy/README.md) | dakika 60-120 |
| [05 Muktadha dhahiri](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI za rasilimali na uidhinishaji | dakika 60-120 |
| [05 Uelekezaji](./05-AdvancedTopics/mcp-routing/README.md) | Ushughulikiaji wa maombi na miundo ya zana | dakika 60-120 |
| [05 Piga modeli moja kwa moja](./05-AdvancedTopics/mcp-sampling/README.md) | Usanidi dhahiri wa mtoa huduma wa modeli, vikomo vya gharama na idhini | dakika 60-120 |
| [05 Upanuzi](./05-AdvancedTopics/mcp-scaling/README.md) | Tumia masomo ya kutegemewa na deployment | dakika 60-120 |
| [05 Uimarishaji wa usalama](./05-AdvancedTopics/mcp-security/README.md) | Pitia Secure kwanza | dakika 60-120 |
| [05 Sampuli ya zana ya utafutaji wa wavuti](./05-AdvancedTopics/web-search-mcp/README.md) | Vitambulisho vya SerpAPI kwa utafutaji wa moja kwa moja | dakika 60-120 |
| [05 Utiririshaji wa wakati halisi](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | HTTP inayoweza kutiririshwa na ughairi | dakika 60-120 |
| [05 Utafutaji wa wakati halisi](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Mtiririko wa kazi wa utafutaji na ushughulikiaji wa matokeo | dakika 60-120 |
| [05 Muunganisho wa wakala wa Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Usanidi wa Foundry kwa muunganisho wa moja kwa moja | dakika 60-120 |
| [05 Uhandisi wa muktadha](./05-AdvancedTopics/mcp-contextengineering/README.md) | Muktadha dhahiri na matokeo ya zana | dakika 60-120 |
| [05 Usafirishaji maalum](./05-AdvancedTopics/mcp-transport/README.md) | Usafirishaji wa kawaida na JSON-RPC | dakika 60-120 |
| [05 Vipengele vya itifaki](./05-AdvancedTopics/mcp-protocol-features/README.md) | Ugunduzi, metadata na hitilafu | dakika 60-120 |
| [05 Hoja za mawakala wengi za kiadui](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Upangaji wa mawakala na ufikiaji wa zana wenye mipaka | dakika 60-120 |
| [05.18 Wakala mwenyeji na Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (si lazima – wingu linahitajika) | Somo la 03.16; usajili wa Azure, mradi wa Foundry wenye toolbox na modeli iliyodeployiwa (rasilimali za kulipia); Python au .NET pekee | dakika 60-90 |
| [05.19 Viendelezi vya Beta: Skills, Server Cards na Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (hiari) | Vipengele vya itifaki; Python pekee; fixture ya Events ya ndani katika hali ya kupiga kura | dakika 45-60 |
| [05.20 Kiendelezi cha Tasks: rudisha kazi, si ahadi](./05-AdvancedTopics/mcp-tasks/README.md) | Vipengele vya itifaki; Python au C#; hifadhi ya kazi ya ndani | dakika 60-75 |
| [05.21 Sera ya lango: idhinisha ombi ambalo lango husambaza kwa hakika](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Maombi yasiyo na hali na misingi ya OAuth; Python au TypeScript; issuer ya ndani; sera ya APIM ya hiari haitumiki | dakika 75-90 |
| [05.22 Uthibitishaji wa biashara: nani alitoa tokeni hii, na kwa ajili ya nani?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Misingi ya OAuth na [somo la usalama](./02-Security/README.md); Python au TypeScript; issuers za ndani pekee, hakuna tenant ya Entra au Okta | dakika 60-90 |

### Jifunze kutoka kwa jumuiya

**Kiwango:** Cha kati. Njoo na swali mahususi au mabadiliko madogo ya kujadili.
Soma 06, kisha 07; tumia mwongozo wa seva kama rejeleo badala ya kuidhinisha
kila muunganisho ulioorodheshwa.

| Somo | Muda unaokadiriwa |
| --- | --- |
| [06 Michango ya jumuiya](./06-CommunityContributions/README.md) | dakika 20-40 |
| [06 Kugundua si sawa na kuamini](./06-CommunityContributions/discover-vs-trust/README.md) | dakika 45-60 |
| [07 Masomo kutoka kwa matumizi ya awali](./07-LessonsfromEarlyAdoption/README.md) | dakika 20-40 |
| [07 Mwongozo wa seva za MCP wa Microsoft](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | dakika 20-40 |

### Jenga mtiririko kamili wa kazi

**Kiwango:** Cha kati. Fuata masharti ya awali ya
[moduli ya 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
kwa Python, Git, kihariri na mazoezi ya modeli ya kivinjari iliyochaguliwa/.
Kamilisha maabara hizi kwa mpangilio:

| Maabara | Muda unaokadiriwa |
| --- | --- |
| [10.1 Chunguza modeli na mawakala](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | dakika 45-90 |
| [10.2 Unganisha wakala wa kivinjari](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | dakika 45-90 |
| [10.3 Jenga seva ya hali ya hewa](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | dakika 45-90 |
| [10.4 Otomatisha mtiririko wa kazi wa uendelezaji](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | dakika 45-90 |

### Ongeza urejeshaji wa data kutoka hifadhidata

**Kiwango:** Cha kina. Tumia muhtasari wa maabara ya
[hifadhidata na RAG](./11-MCPServerHandsOnLabs/README.md)
kuchagua mazoezi ya nje ya mtandao au kazi za PostgreSQL iliyosanidiwa kwenye/Azure.
Jifunze [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
na [embeddings](./00-Introduction/glossary.md#embedding) kama dhana za programu,
si kama misingi ya ziada ya MCP. Fuata maabara kwa mpangilio; zinajenga programu moja.

| Maabara | Muda unaokadiriwa |
| --- | --- |
| [11.00 Utangulizi](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | dakika 45-90 |
| [11.01 Usanifu](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | dakika 45-90 |
| [11.02 Usalama](./11-MCPServerHandsOnLabs/02-Security/README.md) | dakika 45-90 |
| [11.03 Usanidi](./11-MCPServerHandsOnLabs/03-Setup/README.md) | dakika 45-90 |
| [11.04 Hifadhidata](./11-MCPServerHandsOnLabs/04-Database/README.md) | dakika 45-90 |
| [11.05 Seva ya MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | dakika 45-90 |
| [11.06 Zana](./11-MCPServerHandsOnLabs/06-Tools/README.md) | dakika 45-90 |
| [11.07 Utafutaji wa kisemantiki](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | dakika 45-90 |
| [11.08 Majaribio](./11-MCPServerHandsOnLabs/08-Testing/README.md) | dakika 45-90 |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | dakika 45-90 |
| [11.10 Deployment](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | dakika 45-90 |
| [11.10 Hiari: nakala mbili halisi](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | dakika 45-60 |
| [11.11 Ufuatiliaji](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | dakika 45-90 |
| [11.12 Mbinu bora](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | dakika 45-90 |

### Chunguza mwenyeji mwingine

**Kiwango:** Cha kati. Tumia muhtasari wa
[zana](./12-tooling/README.md) na ukague toleo la itifaki na modeli ya ruhusa zinazotumika za mwenyeji
kabla ya kuunganisha seva.

| Somo | Muda unaokadiriwa |
| --- | --- |
| [12.01 MCP katika programu ya GitHub Copilot](./12-tooling/01-copilot-app/README.md) | dakika 45-90 |

**Hatua ya ukaguzi:** Eleza kile ambacho tawi ulilochagua linaongeza, rudia zoezi lake la ndani
panapowezekana, na tofautisha fixtures za ndani na tabia za watoa huduma wa moja kwa moja.
Rudi kwenye Testing na Secure kila unapobadilisha usafirishaji,
vitambulisho, ufikiaji wa data au athari za pembeni.

## Endelea kujifunza

Tumia [kamusi](./00-Introduction/glossary.md) kwa ufafanuzi,
[hati rasmi za MCP](https://modelcontextprotocol.io/) kwa mwongozo wa itifaki,
na shirika la [MCP GitHub](https://github.com/modelcontextprotocol)
kwa uendelezaji wa SDK na vipimo.

Ili kuchangia uboreshaji mdogo, fuata
[Michango ya jumuiya](./06-CommunityContributions/README.md).
Mtaala unajumuisha sampuli mahususi za lugha, vielelezo vya chanzo na
tafsiri zinazozalishwa kiotomatiki; tumia somo la Kiingereza na README ya sampuli yake
kama mwanzo wa kufanya mabadiliko kwenye chanzo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
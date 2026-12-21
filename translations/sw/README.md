# Itifaki ya Muktadha wa Modeli (MCP) kwa wanaoanza

![MCP-kwa-wanaoanza](../../translated_images/sw/mcp-beginners.2ce2b317996369ff.webp) 

[![Wachangiaji wa GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Masuala ya GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Maombi ya kuvuta ya GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Michango ya PR inakaribishwa](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Orodha Bora ya MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Wanaofuatilia GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Fork za GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Nyota za GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord ya Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Mtaala huu wa chanzo huria unafundisha misingi ya Itifaki ya Muktadha wa Modeli (MCP) kupitia mifano ya vitendo ya lugha mbalimbali katika .NET (C#), Java, TypeScript, JavaScript, Rust na Python. Umeundwa kwa ajili ya wasanidi programu na unalenga mbinu za vitendo za kuunda mtiririko wa kazi wa AI ulio wa moduli, unaoweza kupanuliwa na salama, kuanzia seva yako ya kwanza inayotegemea maombi hadi ugunduzi, uidhinishaji, majaribio, utumaji, uelekezaji na upanuzi.

## Utajifunza nini

- Eleza MCP hosts, clients, servers na uwezo wao.
- Eleza jinsi modeli ya MCP isiyo na hali, inayotegemea maombi inavyofanya kazi: hakuna kipindi cha kuanzisha, seva hujieleza kwa kutumia `server/discover`, na kila ombi hubeba metadata yake.
- Unda na ujaribu seva ya MCP na uunganishe client.
- Tumia mbinu za usalama kwenye programu za MCP.
- Tumia MCP katika miradi ya vitendo na uchunguze mifumo ya kina.

## Anza haraka

Utahitaji ujuzi wa msingi wa upangaji programu, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), na [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), inayojumuisha npm.

1. Nakili hazina na uifungue katika VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Ili kupakua bila tafsiri, tumia maelekezo ya sparse-checkout katika [Usaidizi wa lugha nyingi](#multi-language-support).
2. Sakinisha na ujenge sampuli ya [seva ya kwanza ya TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Endesha `npm run inspector` kama ilivyoelezwa kwenye sampuli. Tumia toleo lililorekebishwa la Inspector 2.18.0, chagua itifaki ya kisasa, unganisha, na uite `add` kwa kutumia `1` na `2`; matokeo yanapaswa kuwa `3`. [Mwongozo wa Inspector](./03-GettingStarted/13-mcp-inspector/README.md) unaeleza zana hiyo na ushauri wa usalama wa toleo la 2.17.0.

   Ikiwa kifurushi cha Inspector hakipatikani kwenye sajili yako, fuata [maelekezo ya kujenga kutoka chanzo](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), kisha endesha amri hii kutoka kwenye saraka ya sampuli, ukibadilisha `<inspector-cli-path>` na njia ya CLI iliyojengwa:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Endelea na [somo la seva ya kwanza](./03-GettingStarted/01-first-server/README.md) na [safari ya kujifunza](#your-learning-journey). Ili kutumia lugha nyingine, chagua sampuli ya [kikokotoo](#basic-mcp-calculator-samples), kama vile [kikokotoo cha Python](./03-GettingStarted/samples/python/README.md).

## Toleo la MCP

Mtaala huu unalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP hutumia matoleo ya itifaki yanayotegemea tarehe; tazama [utoaji matoleo ya vipimo](https://modelcontextprotocol.io/specification/versioning) na [Mabadiliko katika MCP](./01-CoreConcepts/mcp-2026-07-28.md) kwa maelezo.

Toleo `2026-07-28` huondoa `initialize` mabadilishano ya awali ya kupeana mkono na `Mcp-Session-Id` kipindi cha itifaki. Hufungui kipindi kabla ya kuita zana: kila ombi linajumuisha toleo la itifaki na uwezo wa client, na client inaweza kwanza kuita `server/discover` ili kujua uwezo unaoungwa mkono na seva. Programu bado zinaweza kuhifadhi hali zao wenyewe; MCP haihitaji itifaki ihifadhi hali hiyo. Masomo yanayodumisha kwa makusudi tabia za zamani huweka lebo ya urithi.

## Hali ya sasa

Kuanzia Desemba 4, 2026, masomo na sampuli za wahusika wa kwanza katika moduli 00-12 zinalenga MCP `2026-07-28`. Seva, hosts na watoa huduma wa nje wanaotajwa kwenye masomo huenda wakaunga mkono matoleo mengine.

- **Ukaguzi wa kiotomatiki:** Ufafanuzi wa [mtiririko wa kazi wa uthibitishaji wa sampuli](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([umefaulu kazi 60 katika](../../.github/workflows/samples-ci.yml)) kwenye commit `main` ; kazi moja ya masharti ilirukwa. Unajumuisha Rust, Java, JavaScript na TypeScript, .NET na Python. Baadhi ya kazi ni makundi ya majaribio yanayoshughulikia sampuli kadhaa. Mabadiliko ya baadaye huthibitishwa katika maombi yake ya kuvuta. `7977ad14`Kile ambacho ukaguzi hauhakikishi
- **Ukaguzi huendesha miundo na majaribio bila mtandao. Hauendeshi kila kijisehemu cha msimbo katika masomo, wala haujaribu watoa huduma wa modeli au wingu wa moja kwa moja, mtiririko wa kuingia au zana za picha. Angalia mahitaji ya kila somo ili kuona hatua zinazohitaji akaunti au rasilimali zako mwenyewe.:** Maelezo na historia
- **Rekodi ya mabadiliko:** huorodhesha mabadiliko ya mtaala kulingana na tarehe. Ripoti ya [marekebisho](./changelog.md) hurekodi upeo wa uthibitishaji na mapengo yaliyosalia, na ripoti ya [ukaguzi](./REMEDIATION_REPORT.md) ndiyo msingi wa kihistoria wa Desemba 2. [Tafsiri](./AUDIT_REPORT.md) Ni faili za Kiingereza pekee zinazosasishwa kwa mkono. Nakala zilizotafsiriwa hutengenezwa kiotomatiki na huenda zisijumuishe mabadiliko ya hivi karibuni ya Kiingereza.
- **Safari yako ya kujifunza:** Fuata hatua hizi kwa mpangilio, au tumia jedwali la mtaala kuchagua mada.

## Elewa

Anza na

1. **utangulizi:** na [dhana za msingi](./00-Introduction/README.md) Jenga [Unda](./01-CoreConcepts/README.md).
2. **seva ya kwanza:** client [, na](./03-GettingStarted/01-first-server/README.md), [client ya LLM](./03-GettingStarted/02-client/README.md). Kisha chunguza [VS Code](./03-GettingStarted/03-llm-client/README.md)stdio [HTTP inayotiririshwa](./03-GettingStarted/04-vscode/README.md), [, na](./03-GettingStarted/05-stdio-server/README.md), [Inspector](./03-GettingStarted/06-http-streaming/README.md). Hiari, jaribu [Foundry Toolkit](./03-GettingStarted/13-mcp-inspector/README.md)na [hosts wengine wa MCP](./03-GettingStarted/07-aitk/README.md) Linda [Jifunze](./03-GettingStarted/12-mcp-hosts/README.md).
3. **usalama:** uthibitishaji rahisi [OAuth](./02-Security/README.md), [, na](./03-GettingStarted/11-simple-auth/README.md), [Microsoft Entra ID](./05-AdvancedTopics/mcp-oauth2-demo/README.md)Tekeleza [Chunguza](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **majaribio:** utumaji [utekelezaji wa vitendo](./03-GettingStarted/08-testing/README.md), [mbinu bora](./03-GettingStarted/09-deployment/README.md), [, na](./04-PracticalImplementation/README.md), [uchunguzi kifani](./08-BestPractices/README.md)Endelea zaidi [Chagua kutoka kwenye mada zilizosalia za](./09-CaseStudy/README.md).
5. **mada za kina:** michango ya jumuiya [masomo ya matumizi ya mapema](./05-AdvancedTopics/README.md), [warsha](./06-CommunityContributions/README.md), [maabara za hifadhidata](./07-LessonsfromEarlyAdoption/README.md), [, na](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [zana](./11-MCPServerHandsOnLabs/README.md). Hiari, chunguza [matumizi ya kina ya seva](./12-tooling/README.md)uchochezi wa MRTR [, na](./03-GettingStarted/10-advanced/README.md), [MCP Apps](./05-AdvancedTopics/mcp-protocol-features/README.md)Mtaala kamili [Muda ni makadirio ya kupanga, si vipimo vilivyopimwa, na haujumuishi usanidi, upakuaji na utoaji wa rasilimali za wingu. Nambari za faharasa ni za urambazaji, si masomo ya ziada yenye muda.](./03-GettingStarted/15-mcp-apps/README.md).

## Mwanzo

hudhani huna uzoefu wa MCP; **kiwango cha kati** hudhani unaweza kuunda zana ya ndani; **kina** hudhani unaweza kuilinda na kuijaribu. Kila somo lililounganishwa lina mahitaji yake ya awali. **Moduli** Mada

| Maelezo | Kiungo | Kiwango | Muda unaokadiriwa | Utangulizi wa MCP | Muhtasari wa Itifaki ya Muktadha wa Modeli na umuhimu wake katika mabomba ya AI |
|--------|-------|-------------|------|-------|----------------|
| 00 | Soma zaidi | Mwanzo | [Dakika 20–40](./00-Introduction/README.md) | Kamusi ya MCP | Ufafanuzi rahisi wa hosts, clients, servers, ugunduzi, uidhinishaji na istilahi nyingine za msingi |
| 0.1 | Kamusi | Mwanzo | [Rejeleo](./00-Introduction/glossary.md) | Dhana za Msingi Zimefafanuliwa | Uchunguzi wa kina wa dhana za msingi za MCP |
| 01 | Soma zaidi | Mwanzo | [Dakika 20–40](./01-CoreConcepts/README.md) | Mabadiliko katika MCP | Itifaki isiyo na hali, mfumo wa Extensions na kuacha kutumia vipengele katika vipimo vya sasa |
| 1.1 | Mwongozo (2026-07-28) | Mwanzo | [Dakika 20–40](./01-CoreConcepts/mcp-2026-07-28.md) | Usalama katika MCP | Vitisho vya usalama na mbinu bora; orodha za ukaguzi za biashara ni hiari |
| 02 | Soma zaidi | Mwanzo | [Dakika 20–40](./02-Security/README.md) | Uidhinishaji wa CIMD na DCR | Linganisha usajili unaopendelewa wa CIMD na njia mbadala ya DCR iliyoacha kutumika, ukitumia seva ya MCP iliyolindwa |
| 2.1 | Sampuli | Kina | [Dakika 60–120](./02-Security/samples/cimd-dcr-auth/README.md) | Kuanza kutumia MCP | Usanidi wa mazingira, seva za msingi |
| 03 | clients, muunganisho | Soma zaidi/Mwanzo | [Urambazaji](./03-GettingStarted/README.md) | Seva ya Kwanza | Unda seva yako ya kwanza ya MCP |
| 3.1 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/01-first-server/README.md) | Client ya Kwanza | Tengeneza client ya msingi ya MCP |
| 3.2 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/02-client/README.md) | Client yenye LLM | Unganisha modeli kubwa za lugha |
| 3.3 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/03-llm-client/README.md) | Muunganisho wa VS Code | Tumia seva za MCP katika VS Code |
| 3.4 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/04-vscode/README.md) | Seva ya stdio | Unda seva zinazotumia usafirishaji wa stdio |
| 3.5 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/05-stdio-server/README.md) | Utiririshaji wa HTTP | Tekeleza utiririshaji wa HTTP katika MCP |
| 3.6 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/06-http-streaming/README.md) | Microsoft Foundry Toolkit | Tumia Microsoft Foundry Toolkit na MCP |
| 3.7 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/07-aitk/README.md) | Majaribio | Jaribu utekelezaji wako wa seva ya MCP |
| 3.8 | Mwongozo | Kati | [Dakika 45–90](./03-GettingStarted/08-testing/README.md) | Utumaji | Tuma seva za MCP kwenye mazingira ya uzalishaji |
| 3.9 | Mwongozo | Kati | [Dakika 60–120](./03-GettingStarted/09-deployment/README.md) | Matumizi ya kina ya seva | Tumia seva za kina kwa vipengele vya hali ya juu na usanifu ulioboreshwa |
| 3.10 | Mwongozo | Kina | [Dakika 60–120](./03-GettingStarted/10-advanced/README.md) | Uthibitishaji rahisi | Sura inayofundisha uthibitishaji kuanzia mwanzo na RBAC |
| 3.11 | Mwongozo | Kati | [Dakika 60–120](./03-GettingStarted/11-simple-auth/README.md) | MCP Hosts | Sanidi Claude Desktop, Cursor, Cline na hosts wengine wa MCP |
| 3.12 | Mwongozo | Mwanzo | [Dakika 45–90](./03-GettingStarted/12-mcp-hosts/README.md) | MCP Inspector | Tatua hitilafu na ujaribu seva za MCP kwa zana ya Inspector |
| 3.13 | Mwongozo | Mwanzo | [Dakika 30–45](./03-GettingStarted/13-mcp-inspector/README.md) | Muulize mtumiaji au modeli | imehamishwa |
| 3.14 | Imehifadhiwa kwa ajili ya vialamisho vya zamani: muulize mtumiaji katika 3.18, muulize modeli katika 5.6 au 3.3 (Uende wapi sasa) | Rejeleo | [Dakika 5](./03-GettingStarted/14-sampling/README.md) | MCP Apps | Jenga MCP Apps |
| 3.15 | Mwongozo | Kina | [Dakika 60–120](./03-GettingStarted/15-mcp-apps/README.md) | Foundry Toolbox ni nini? | Hiari – inahitaji wingu |
| 3.16 | Orodhesha zana katika kisanduku cha zana cha Microsoft Foundry kwa kutumia MCP Inspector na Python; inahitaji Azure | **rasilimali za kulipia.** Mwongozo (Kati) | [Dakika 30–45](./03-GettingStarted/16-foundry-toolbox/README.md) | Kamilisha mtaala | Dakika 30–45 |
| 3.17 | Maombi yasiyohifadhi hali na vishikio vya wazi | Ugunduzi, metadata, vikapu vinavyofungwa kwa mpigaji, na nakala mbili nyuma ya uelekezaji wa mzunguko; Python, TypeScript, C#, pamoja na matoleo ya Java na Rust ya ubadilishanaji mkuu | [Mwongozo](./03-GettingStarted/17-stateless-core/README.md) | Kiwango cha kati | Dakika 45–60 |
| 3.18 | Ingizo la mtumiaji la safari nyingi za mawasiliano | Ufafanuzi wa mahitaji, idhini ya wazi, hali ya mwendelezo iliyolindwa na majaribio salama tena; hali ya URL huuliza kwenye kivinjari bila kufichua vitambulisho vya ufikiaji; Python, TypeScript, C#, pamoja na mteja wa Java unaolingana na hali ya URL | [Mwongozo](./03-GettingStarted/18-multi-round-trip/README.md) | Kiwango cha kati | Dakika 45–60 |
| 3.19 | Usajili na matukio ya mabadiliko | Sikiliza mabadiliko, thibitisha kupokea, chuja, sikiliza tena baada ya mtiririko kukatika, na ondoa nakala za majaribio tena kwa kutumia ufunguo wa operesheni; Python | [Mwongozo](./03-GettingStarted/19-subscriptions/README.md) | Kiwango cha kati | Dakika 30–45 |
| 3.20 | Hamisha mshirika wa Novemba | Chunguza washirika wa zamani na wapya, tumia mbadala tu inaporuhusiwa na kamwe usifanye hivyo kukitokea hitilafu ya idhini, na thibitisha ni toleo gani lililotumika kwa ufuatiliaji wa waya; maabara ya Python yenye kadi za uhamishaji za Python, TypeScript, C#, Java na Rust | [Mwongozo](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Mahiri | Dakika 60–75 |
| 04 | Utekelezaji wa Vitendo | SDK, utatuzi wa hitilafu, majaribio, violezo vya vidokezo vinavyoweza kutumika tena | [Soma zaidi](./04-PracticalImplementation/README.md) | Kiwango cha kati | Dakika 60–120 |
| 4.1 | Uwekaji kurasa | Shughulikia seti kubwa za matokeo kwa kutumia uwekaji kurasa unaotegemea kishale | [Mwongozo](./04-PracticalImplementation/pagination/README.md) | Kiwango cha kati | Dakika 45–90 |
| 4.2 | Uakibishaji | Weka katalogi kwenye akiba bila kushiriki data ya mpangaji: `ttlMs`, `cacheScope`, akiba za faragha kwa kila muktadha wa idhini, na ubatilishaji mabadiliko yanapotokea | [Mwongozo](./04-PracticalImplementation/caching/README.md) | Kiwango cha kati | Dakika 30–45 |
| 05 | Mada Mahiri za MCP | AI ya aina nyingi, upanuzi, matumizi ya biashara | [Soma zaidi](./05-AdvancedTopics/README.md) | Mahiri | Urambazaji |
| 5.1 | Muunganisho wa Azure | Muunganisho wa MCP na Azure | [Mwongozo](./05-AdvancedTopics/mcp-integration/README.md) | Mahiri | Dakika 60–120 |
| 5.2 | Uwezo wa aina nyingi | Kufanya kazi na aina nyingi za data | [Mwongozo](./05-AdvancedTopics/mcp-multi-modality/README.md) | Mahiri | Dakika 60–120 |
| 5.3 | Onyesho la OAuth2 | Tekeleza uthibitishaji wa OAuth2 | [Mwongozo](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Kiwango cha kati | Dakika 60–120 |
| 5.4 | Muktadha wa wazi | Tumia hoja, URI za rasilimali na vishikio vinavyotolewa na seva; Roots za zamani zimeacha kutumika katika MCP `2026-07-28` | [Mwongozo](./05-AdvancedTopics/mcp-root-contexts/README.md) | Mahiri | Dakika 60–120 |
| 5.5 | Uelekezaji | Mikakati ya uelekezaji ya MCP | [Mwongozo](./05-AdvancedTopics/mcp-routing/README.md) | Mahiri | Dakika 60–120 |
| 5.6 | Iite modeli moja kwa moja | Tengeneza matokeo moja kwa moja kupitia mtoa huduma wa modeli, ukiweka vikomo vya gharama na kupata idhini tofauti; Sampling ya zamani imeacha kutumika katika MCP `2026-07-28` | [Mwongozo](./05-AdvancedTopics/mcp-sampling/README.md) | Mahiri | Dakika 60–120 |
| 5.7 | Upanuzi | Panua utekelezaji wa MCP | [Mwongozo](./05-AdvancedTopics/mcp-scaling/README.md) | Mahiri | Dakika 60–120 |
| 5.8 | Usalama | Mazingatio ya usalama wa hali ya juu | [Mwongozo](./05-AdvancedTopics/mcp-security/README.md) | Mahiri | Dakika 60–120 |
| 5.9 | Utafutaji wa wavuti | Tekeleza uwezo wa kutafuta kwenye wavuti | [Mwongozo](./05-AdvancedTopics/web-search-mcp/README.md) | Mahiri | Dakika 60–120 |
| 5.10 | Utiririshaji wa wakati halisi | Jenga utendakazi wa utiririshaji wa wakati halisi | [Mwongozo](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Mahiri | Dakika 60–120 |
| 5.11 | Utafutaji wa wakati halisi | Tekeleza utafutaji wa wakati halisi | [Mwongozo](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Mahiri | Dakika 60–120 |
| 5.12 | Uthibitishaji wa Entra ID | Uthibitishaji kwa kutumia Microsoft Entra ID | [Mwongozo](./05-AdvancedTopics/mcp-security-entra/README.md) | Kiwango cha kati | Dakika 60–120 |
| 5.13 | Muunganisho wa Foundry | Unganisha na Microsoft Foundry | [Mwongozo](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Mahiri | Dakika 60–120 |
| 5.14 | Uhandisi wa muktadha | Mbinu za uhandisi bora wa muktadha | [Mwongozo](./05-AdvancedTopics/mcp-contextengineering/README.md) | Mahiri | Dakika 60–120 |
| 5.15 | Usafirishaji maalum wa MCP | Utekelezaji wa usafirishaji maalum | [Mwongozo](./05-AdvancedTopics/mcp-transport/README.md) | Mahiri | Dakika 60–120 |
| 5.16 | Vipengele vya itifaki | Arifa za maendeleo, kughairi, violezo vya rasilimali | [Mwongozo](./05-AdvancedTopics/mcp-protocol-features/README.md) | Mahiri | Dakika 60–120 |
| 5.17 | Hoja za mawakala wengi za kimkakati | Mawakala wawili hujadili pande zinazopingana kwa kutumia zana za MCP zinazoshirikiwa, huku wakitathminiwa na wakala mwamuzi | [Mwongozo](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Mahiri | Dakika 60–120 |
| 5.18 | Wakala mwenyeji anayetumia Foundry Toolbox | **Hiari – huduma ya wingu inahitajika.** Wakala mwenyeji wa Python au .NET anayetumia Foundry toolbox, pamoja na ukaguzi wa idhini upande wa mpigaji, kubana toleo na utafutaji wa zana; Azure inahitajika (rasilimali za kulipia) | [Mwongozo](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Mahiri | Dakika 60–90 |
| 5.19 | Viendelezi vya beta | **Hiari.** Linganisha Skills, Server Cards na Events kulingana na hatua ya mzunguko wa maisha; endesha kielelezo cha Events cha ndani katika hali ya upigaji kura | [Mwongozo](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Mahiri | Dakika 45–60 |
| 5.20 | Kiendelezi cha Tasks | Rejesha task, si ahadi: jiunge kwa hiari, piga kura, toa ingizo, ghairi na endelea baada ya kuwasha upya (Kiendelezi cha beta); Python, C# | [Mwongozo](./05-AdvancedTopics/mcp-tasks/README.md) | Mahiri | Dakika 60–75 |
| 5.21 | Sera ya lango | Idhinisha ombi ambalo lango linapeleka kwa hakika: kagua uelekezaji na `Mcp-Param-*` vichwa dhidi ya mwili wa ombi, idhinisha kwa kutumia tokeni, panua viwango vya ruhusa inapohitajika, sambaza muktadha wa ufuatiliaji wa W3C na jaribu tena maandishi yaliyopotea kwa usalama; Python, TypeScript; sera ya APIM ni ya hiari | [Mwongozo](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Mahiri | Dakika 75–90 |
| 5.22 | Uthibitishaji wa biashara (hiari) | Nani ametoa tokeni hii, na imetolewa kwa ajili ya nani? Linganisha uwakilishaji wa mtumiaji, vitambulisho vya mteja (M2M) na ubadilishanaji wa Enterprise-Managed Authorization ID-JAG kwa mtoaji na hadhira, kwa kutumia watoa tokeni wa ndani pekee; Python, TypeScript | [Mwongozo](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Mahiri | Dakika 60–90 |
| 06 | Michango ya jumuiya | Jinsi ya kuchangia katika mfumo ikolojia wa MCP | [Mwongozo](./06-CommunityContributions/README.md) | Kiwango cha kati | Dakika 20–40 |
| 6.1 | Ugunduzi si sawa na uaminifu | Thibitisha ingizo la sajili, bana ufafanuzi wa zana, na tenga ugunduzi na ruhusa | [Mwongozo](./06-CommunityContributions/discover-vs-trust/README.md) | Kiwango cha kati | Dakika 45–60 |
| 07 | Mambo tuliyojifunza kutokana na matumizi ya awali | Hadithi za utekelezaji halisi | [Mwongozo](./07-LessonsfromEarlyAdoption/README.md) | Kiwango cha kati | Dakika 20–40 |
| 7.1 | Seva za MCP za Microsoft | Chunguza mifano ya seva za MCP za Microsoft | [Mwongozo](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Kiwango cha kati | Dakika 20–40 |
| 08 | Mbinu bora za MCP | Utendaji, ustahimilivu dhidi ya hitilafu, uimara | [Mwongozo](./08-BestPractices/README.md) | Kiwango cha kati | Dakika 20–40 |
| 8.1 | Vijenzi saidizi vya kutegemewa | Chunguza mifumo ya kutegemewa | [Mwongozo](./08-BestPractices/reliability-sidecars/README.md) | Kiwango cha kati | Dakika 60–120 |
| 8.2 | Muundo wa zana | Buni zana ambazo modeli inaweza kuchagua na mteja anaweza kuziamini: matokeo yaliyopangwa, vikomo vya schema, ufafanuzi uliobanwa | [Mwongozo](./08-BestPractices/tool-design/README.md) | Kiwango cha kati | Dakika 60–90 |
| 09 | Uchunguzi kifani wa MCP | Mifano ya utekelezaji wa vitendo | [Mwongozo](./09-CaseStudy/README.md) | Kiwango cha kati | Dakika 20–40 |
| 9.1 | Uchunguzi kifani wa MCP wa nyaraka | Chunguza hali ya matumizi ya seva ya nyaraka | [Mwongozo](./09-CaseStudy/docs-mcp/README.md) | Kiwango cha kati | Dakika 45–90 |
| 10 | Warsha ya vitendo | Kujenga Seva ya MCP kwa Microsoft Foundry Toolkit | [Warsha](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Kiwango cha kati | Urambazaji |
| 10.1 | Modeli na mawakala | Chunguza modeli na mawakala | [Maabara ya 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Kiwango cha kati | Dakika 45–90 |
| 10.2 | Wakala wa kivinjari | Unganisha wakala wa kivinjari | [Maabara ya 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Kiwango cha kati | Dakika 45–90 |
| 10.3 | Seva ya hali ya hewa | Jenga seva ya hali ya hewa | [Maabara ya 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Kiwango cha kati | Dakika 45–90 |
| 10.4 | Mtiririko wa kazi wa uendelezaji | Otomatisha mtiririko wa kazi wa Git na kihariri | [Maabara ya 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Kiwango cha kati | Dakika 45–90 |
| 11 | Muunganisho wa hifadhidata ya seva ya MCP | Mfululizo wa kina wa mafunzo ya vitendo wenye maabara 13 kuhusu muunganisho wa PostgreSQL | [Maabara](./11-MCPServerHandsOnLabs/README.md) | Mahiri | Urambazaji |
| 11.1 | Utangulizi | Muhtasari wa MCP yenye muunganisho wa hifadhidata na hali ya matumizi ya uchanganuzi wa rejareja | [Maabara ya 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.2 | Usanifu mkuu | Kuelewa usanifu wa seva ya MCP, tabaka za hifadhidata na mifumo ya usalama | [Maabara ya 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.3 | Usalama na upangaji wa wapangaji wengi | Usalama wa kiwango cha safu, uthibitishaji na ufikiaji wa data wa wapangaji wengi | [Maabara ya 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.4 | Usanidi wa mazingira | Kusanidi mazingira ya uendelezaji, Docker na rasilimali za Azure | [Maabara ya 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.5 | Muundo wa hifadhidata | Usanidi wa PostgreSQL, muundo wa schema ya rejareja na data za mfano | [Maabara ya 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.6 | Utekelezaji wa seva ya MCP | Kujenga seva yenye muunganisho wa hifadhidata | [Maabara ya 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.7 | Uendelezaji wa zana | Kuunda zana za kuuliza hifadhidata na ukaguzi wa schema | [Maabara ya 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.8 | Utafutaji wa kisemantiki | Utekelezaji wa upachikaji wa vekta kwa Azure OpenAI na pgvector | [Maabara ya 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.9 | Majaribio na utatuzi wa hitilafu | Mikakati ya majaribio, zana za utatuzi wa hitilafu na mbinu za uthibitishaji | [Maabara ya 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.10 | Muunganisho wa VS Code | Kusanidi muunganisho wa MCP wa VS Code na matumizi ya AI Chat | [Maabara ya 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.11 | Mikakati ya upelekaji | Upelekaji wa Docker, Azure Container Apps na mambo ya kuzingatia kuhusu upanuzi | [Maabara ya 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.11a | Nakala mbili halisi | **Hiari.** Endesha mwito uleule kwenye michakato miwili ya nakala yenye hifadhi inayoshirikiwa, anzisha upya mmoja, jaribu tena kwa usalama na husisha vifuatiliaji; kiolezo cha Azure chenye kikomo cha bajeti ni cha hiari | [Mwongozo](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Mahiri | Dakika 45–60 |
| 11.12 | Ufuatiliaji | Application Insights, uwekaji kumbukumbu, ufuatiliaji wa utendaji | [Maabara ya 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Mahiri | Dakika 45–90 kila moja |
| 11.13 | Mbinu bora | Uboreshaji wa utendaji, kuimarisha usalama na vidokezo vya uzalishaji | [Maabara ya 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Mahiri | Dakika 45–90 kila moja |
| 12 | Zana | Unganisha seva za MCP na programu mwenyeji | [Mwongozo](./12-tooling/README.md) | Kiwango cha kati | Dakika 20–40 |
| 12.1 | Programu ya Copilot | Tumia seva za MCP katika programu ya Copilot | [Mwongozo](./12-tooling/01-copilot-app/README.md) | Kiwango cha kati | Dakika 45–90 |

## Miradi ya msimbo wa mfano

Chagua mfano wa kikokotoo ili uanze, kisha chunguza utekelezaji wa vitendo.

### Mifano ya msingi ya kikokotoo cha MCP

| Lugha | Maelezo | Kiungo |
|----------|-------------|------|
| C# | Mfano wa Seva ya MCP | [Tazama msimbo](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kikokotoo cha MCP | [Tazama msimbo](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Onyesho la MCP | [Tazama Msimbo](./03-GettingStarted/samples/javascript/README.md) |
| Python | Seva ya MCP | [Tazama Msimbo](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Mfano wa MCP | [Tazama Msimbo](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Mfano wa MCP | [Tazama Msimbo](./03-GettingStarted/samples/rust/README.md) |

### Utekelezaji wa Kina wa MCP

| Lugha | Maelezo | Kiungo |
|----------|-------------|------|
| C# | Mfano wa Kina | [Tazama Msimbo](./04-PracticalImplementation/samples/csharp/README.md) |
| Java yenye Spring | Mfano wa Programu ya Kontena | [Tazama Msimbo](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Mfano wa Kina | [Tazama Msimbo](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Utekelezaji Changamano | [Tazama Msimbo](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Mfano wa Kontena | [Tazama Msimbo](./04-PracticalImplementation/samples/typescript/README.md) |

## Maarifa Muhimu ya Awali

MCP ni itifaki: seti ya pamoja ya kanuni za kubadilishana taarifa. MCP **mwenyeji** ni programu inayosimamia mwingiliano na modeli na kuunda MCP **mteja** kwa kila MCP **seva** inayounganisha nayo. Kila mteja huwasiliana na seva moja pekee. Seva hutoa uwezo kama vile zana, rasilimali na vidokezo. Modeli yenyewe si mteja wa MCP.

## Usaidizi na Rasilimali

- Tumia [mwongozo wa kujifunzia](./study_guide.md) kwa ramani inayoonekana na njia zinazopendekezwa za kujifunza, [orodha ya istilahi](./00-Introduction/glossary.md) kwa maneno usiyoyafahamu, na [rekodi ya mabadiliko](./changelog.md) kwa masasisho ya mtaala.
- Jiunge na [Discord ya Microsoft Foundry](https://discord.gg/nTYy5BXMWG) ili kujadili MCP, au tembelea [Jukwaa la Wasanidi Programu la Microsoft Foundry](https://aka.ms/foundry/forum) kwa maoni kuhusu bidhaa na kuripoti hitilafu.
- Chunguza [nyaraka za MCP](https://modelcontextprotocol.io/) na [jumuiya ya MCP](https://modelcontextprotocol.io/community/communication).

### Usaidizi wa Lugha Nyingi

#### Tafsiri zinazosimamiwa kwa ushirikiano na [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Kiarabu](../ar/README.md) | [Kibengali](../bn/README.md) | [Kibulgaria](../bg/README.md) | [Kiburma (Myanmar)](../my/README.md) | [Kichina (Kilichorahisishwa)](../zh-CN/README.md) | [Kichina (Cha Jadi, Hong Kong)](../zh-HK/README.md) | [Kichina (Cha Jadi, Macau)](../zh-MO/README.md) | [Kichina (Cha Jadi, Taiwan)](../zh-TW/README.md) | [Kikroeshia](../hr/README.md) | [Kicheki](../cs/README.md) | [Kidenmaki](../da/README.md) | [Kiholanzi](../nl/README.md) | [Kiestonia](../et/README.md) | [Kifini](../fi/README.md) | [Kifaransa](../fr/README.md) | [Kijerumani](../de/README.md) | [Kigiriki](../el/README.md) | [Kiebrania](../he/README.md) | [Kihindi](../hi/README.md) | [Kihungaria](../hu/README.md) | [Kiindonesia](../id/README.md) | [Kiitaliano](../it/README.md) | [Kijapani](../ja/README.md) | [Kikannada](../kn/README.md) | [Kikambodia](../km/README.md) | [Kikorea](../ko/README.md) | [Kilithuania](../lt/README.md) | [Kimalei](../ms/README.md) | [Kimalayalam](../ml/README.md) | [Kimarathi](../mr/README.md) | [Kinepali](../ne/README.md) | [Kiingereza cha Pidgin cha Nigeria](../pcm/README.md) | [Kinorwe](../no/README.md) | [Kiajemi (Kiajemi)](../fa/README.md) | [Kipolandi](../pl/README.md) | [Kireno (Brazili)](../pt-BR/README.md) | [Kireno (Ureno)](../pt-PT/README.md) | [Kipunjabi (Gurmukhi)](../pa/README.md) | [Kiromania](../ro/README.md) | [Kirusi](../ru/README.md) | [Kiserbia (Kiriliki)](../sr/README.md) | [Kislovakia](../sk/README.md) | [Kislovenia](../sl/README.md) | [Kihispania](../es/README.md) | [Kiswahili](./README.md) | [Kiswidi](../sv/README.md) | [Kitagalogi (Kifilipino)](../tl/README.md) | [Kitamil](../ta/README.md) | [Kitelugu](../te/README.md) | [Kithai](../th/README.md) | [Kituruki](../tr/README.md) | [Kiukreni](../uk/README.md) | [Kiurdu](../ur/README.md) | [Kivietinamu](../vi/README.md)

> **Unapendelea Kuiga Nakala Kwenye Kompyuta Yako?**
>
> Hifadhi hii ina tafsiri za lugha zaidi ya 50, jambo linaloongeza kwa kiasi kikubwa ukubwa wa upakuaji. Ili kuiga nakala bila tafsiri, tumia uchukuaji wa sehemu:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Hii inakupa kila kitu unachohitaji ili kukamilisha kozi kwa upakuaji wa haraka zaidi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Kuchangia Jumuiya ya Kujifunza

Mtaala huu unaboreshwa na michango kutoka kwa wanafunzi kama wewe! Iwe unasahihisha kosa la chapa, unapendekeza maelezo yaliyo wazi zaidi, au unaongeza mfano mpya, michango yako huwasaidia wanaoanza wengine kufanikiwa.

Shukrani kwa Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) kwa kuchangia sampuli za msimbo.

Mchakato wa kuchangia umeundwa ili uwe rafiki na wenye usaidizi. Michango mingi inahitaji Mkataba wa Leseni ya Mchangiaji (CLA), lakini zana za kiotomatiki zitakuongoza vizuri katika mchakato huo.

## 📜 Kujifunza kwa Chanzo Huria

Mtaala huu wote unapatikana chini ya leseni ya MIT [LESENI](../../LICENSE), kumaanisha kuwa unaweza kuutumia, kuurekebisha na kuushiriki bila vikwazo. Hii inaunga mkono dhamira yetu ya kufanya maarifa ya MCP yapatikane kwa wasanidi programu kila mahali.
## 🤝 Miongozo ya Kuchangia

Mradi huu unakaribisha michango na mapendekezo. Michango mingi inahitaji ukubali
Mkataba wa Leseni ya Mchangiaji (CLA) ukitangaza kuwa una haki ya kutupa, na kwa hakika unatupa,
haki za kutumia mchango wako. Kwa maelezo, tembelea <https://cla.opensource.microsoft.com>.

Unapowasilisha ombi la kuvuta mabadiliko, roboti ya CLA itaamua kiotomatiki ikiwa unahitaji kutoa
CLA na kuweka alama zinazofaa kwenye PR (k.m., ukaguzi wa hali, maoni). Fuata tu maagizo
yaliyotolewa na roboti. Utahitaji kufanya hivi mara moja tu katika hazina zote zinazotumia CLA yetu.

Mradi huu umepitisha [Kanuni za Maadili za Chanzo Huria za Microsoft](https://opensource.microsoft.com/codeofconduct/).
Kwa maelezo zaidi, angalia [Maswali Yanayoulizwa Mara kwa Mara kuhusu Kanuni za Maadili](https://opensource.microsoft.com/codeofconduct/faq/) au
wasiliana na [opencode@microsoft.com](mailto:opencode@microsoft.com) ukiwa na maswali au maoni mengine yoyote.

---

*Uko tayari kuanza safari yako ya MCP? Anza na [Moduli ya 00 - Utangulizi wa MCP](./00-Introduction/README.md) na uchukue hatua zako za kwanza katika ulimwengu wa uundaji wa Model Context Protocol!*



## 🎒 Kozi Nyingine
Timu yetu hutengeneza kozi nyingine! Angalia:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j kwa Wanaoanza](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js kwa Wanaoanza](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain kwa Wanaoanza](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Mawakala
[![AZD kwa Wanaoanza](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI kwa Wanaoanza](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP kwa Wanaoanza](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Mawakala wa AI kwa Wanaoanza](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa AI Zalishi
[![AI Zalishi kwa Wanaoanza](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![AI Zalishi (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Mafunzo ya Msingi
[![Kujifunza kwa Mashine kwa Wanaoanza](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Sayansi ya Data kwa Wanaoanza](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI kwa Wanaoanza](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Usalama wa Mtandao kwa Wanaoanza](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Uendelezaji wa Wavuti kwa Wanaoanza](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT kwa Wanaoanza](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Uendelezaji wa XR kwa Wanaoanza](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Mfululizo wa Copilot
[![Copilot kwa Upangaji Programu Shirikishi na AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot kwa C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Matukio ya Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
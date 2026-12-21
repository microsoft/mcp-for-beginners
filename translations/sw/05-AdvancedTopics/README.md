# Mada za kina katika MCP

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mifano ya Python hutumia **3.13.17** na rasmi `mcp` SDK **2.3.0**.
Sampuli ya OAuth hutumia Java **25.0.5.1+2**, Spring AI **2.1.0**, na MCP Java
SDK **2.2.0**. Tazama [mifano inayoweza kuendeshwa](./samples/README.md) kwa matoleo yote yaliyowekwa ya watoa huduma
na [usanidi wa OAuth](./mcp-oauth2-demo/README.md) kwa matoleo ya Maven na Spring Boot.

[![MCP ya Juu: Wakala salama, wa Upanuzi, na Wakala wa AI wa Modal nyingi](../../../translated_images/sw/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Chagua picha ili kutazama video ya somo.

Chunguza ujumuishaji wa multimodali, uwezo wa kupanuka, usalama, na biashara
ujumuishaji katika Itifaki ya Muktadha wa Modeli (MCP) matumizi.

## Mahali moduli hii inapoingia

Nambari za moduli hazionyeshi mpangilio wa kusoma kila somo. Rudi kwenye hii
faharasa katika sehemu mbili za safari inayoongozwa:

1. **Hatua ya 3: uidhinishaji.** Kamilisha [Moduli 02 ya usalama](../02-Security/README.md)
   na [uthibitishaji rahisi](../03-GettingStarted/11-simple-auth/README.md).
   Kisha pitia [OAuth](./mcp-oauth2-demo/README.md) na
   [Microsoft Entra ID](./mcp-security-entra/README.md), kwa mpangilio huo. Rudi
   kwenye [majaribio](../03-GettingStarted/08-testing/README.md) na upelekaji.
2. **Hatua ya 5: mada za kina.** Baada ya [Moduli 09](../09-CaseStudy/README.md),
   rudi hapa na uchague masomo mengine kulingana na malengo yako. Anza na
   [muunganisho](./mcp-integration/README.md), au chagua mada kutoka kwenye jedwali.

Masomo ya OAuth na Entra ni ya kiwango cha kati; masomo mengine ni ya kiwango cha juu.
Panga takriban **dakika 60–120 kwa kila somo**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Faharasa ni kwa ajili ya urambazaji, si somo lenye muda uliopangwa.

## Muhtasari

Tumia mifano ya ndani kujifunza tabia ya itifaki, kisha tathmini utambulisho,
upatikanaji wa huduma, na uwezo kando kabla ya kupeleka.

Masomo yanayoweza kuendeshwa hutumia ugunduzi wa kisasa na metadata za kila ombi bila
salamu ya kuanzisha au kipindi cha itifaki. Mifano ya Roots na Sampling iliyopitwa na wakati
imebadilishwa na muktadha wazi na miito ya moja kwa moja kwa watoa huduma.
Tasks ni kiendelezi cha hiari, si kipengele cha msingi cha majaribio.
Ombi la mizunguko mingi ya kwenda na kurudi (MRTR) huruhusu seva kuomba ingizo la ziada na
mteja kujaribu tena operesheni kwa kutumia jibu.

## Malengo ya kujifunza

Mwisho wa somo hili, utaweza:

- Kutekeleza uwezo wa modal nyingi ndani ya mifumo ya MCP
- Kubuni usanifu wa MCP unaoweza kupanuka kwa hali za mahitaji makubwa
- Kutumia mbinu bora za usalama zinazolingana na kanuni za usalama za MCP
- Kuunganisha MCP na mifumo ya AI ya biashara na mifumo mingine
- Kuboresha utendaji na kuaminika katika mazingira ya uzalishaji

## Masomo na miradi ya mfano

| Kiungo | Kichwa | Maelezo |
| ------ | ------- | ------------- |
| [5.1 Muunganisho na Azure](./mcp-integration/README.md) | Unganisha na Azure | Jifunze jinsi ya kuunganisha Seva yako ya MCP kwenye Azure |
| [5.2 Mfano wa multimodali](./mcp-multi-modality/README.md) | Sampuli za MCP za multimodali | Sampuli za majibu ya sauti, picha na multimodali |
| [5.3 Mfano wa OAuth2 wa MCP](./mcp-oauth2-demo/README.md) | Onyesho la OAuth2 | Uidhinishaji wa ndani unaohusishwa na rasilimali na zana halisi za MCP; kupeleka kwenye Azure kunahitaji usanidi na uthibitishaji tofauti. |
| [5.4 Muktadha dhahiri](./mcp-root-contexts/README.md) | Muktadha dhahiri | Pitisha muktadha kupitia hoja, URI za rasilimali na vipokezi vilivyoidhinishwa vilivyoundwa na seva |
| [5.5 Uelekezaji](./mcp-routing/README.md) | Uelekezaji | Jifunze kuhusu aina tofauti za uelekezaji |
| [5.6 Ita modeli moja kwa moja](./mcp-sampling/README.md) | Ita modeli moja kwa moja | Badilisha Sampling iliyoacha kutumika kwa miito ya watoa huduma iliyo na mipaka na kusanidiwa waziwazi |
| [5.7 Upanuzi](./mcp-scaling/README.md) | Upanuzi | Jifunze kuhusu upanuzi |
| [5.8 Usalama](./mcp-security/README.md) | Usalama | Linda Seva yako ya MCP |
| [5.9 Sampuli ya utafutaji wa wavuti](./web-search-mcp/README.md) | MCP ya Utafutaji wa Wavuti | Seva na mteja wa MCP wa Python unaounganishwa na SerpAPI kwa utafutaji wa wavuti, habari, bidhaa na majibu kwa maswali kwa wakati halisi. Unaonyesha uratibu wa zana nyingi, muunganisho wa API za nje na ushughulikiaji thabiti wa hitilafu. |
| [5.10 Utiririshaji wa data kwa wakati halisi](./mcp-realtimestreaming/README.md) | Utiririshaji | Utiririshaji wa data kwa wakati halisi umekuwa muhimu katika ulimwengu wa leo unaoendeshwa na data, ambapo biashara na programu zinahitaji ufikiaji wa haraka wa taarifa ili kufanya maamuzi kwa wakati. |
| [5.11 Utafutaji wa wavuti kwa wakati halisi](./mcp-realtimesearch/README.md) | Utafutaji wa Wavuti | Utafutaji wa wavuti kwa wakati halisi: jinsi MCP inavyobadilisha utafutaji wa wavuti wa wakati halisi kwa kutoa mbinu sanifu ya kudhibiti muktadha katika modeli za AI, injini za utafutaji na programu. |
| [5.12 Uthibitishaji wa Entra ID kwa Seva za Model Context Protocol](./mcp-security-entra/README.md) | Uthibitishaji wa Entra ID | Microsoft Entra ID hutoa suluhisho thabiti la usimamizi wa utambulisho na ufikiaji linalotegemea wingu, na kusaidia kuhakikisha kuwa watumiaji na programu zilizoidhinishwa pekee ndizo zinazoweza kuwasiliana na seva yako ya MCP. |
| [5.13 Muunganisho wa Wakala wa Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Muunganisho wa Microsoft Foundry | Jifunze jinsi ya kuunganisha seva za Model Context Protocol na mawakala wa Microsoft Foundry, ili kuwezesha uratibu madhubuti wa zana na uwezo wa AI wa biashara kupitia miunganisho sanifu ya vyanzo vya data vya nje. |
| [5.14 Uhandisi wa muktadha](./mcp-contextengineering/README.md) | Uhandisi wa muktadha | Fursa za baadaye za mbinu za uhandisi wa muktadha kwa seva za MCP, ikijumuisha uboreshaji wa muktadha, usimamizi thabiti wa muktadha na mikakati ya uhandisi bora wa vidokezo ndani ya mifumo ya MCP. |
| [5.15 Usafirishaji maalum wa MCP](./mcp-transport/README.md) | Usafirishaji maalum | Jifunze jinsi ya kutekeleza mbinu maalum za usafirishaji kwa hali mahususi za mawasiliano ya MCP. |
| [5.16 Uchunguzi wa kina wa vipengele vya itifaki](./mcp-protocol-features/README.md) | Vipengele vya itifaki | Bobea katika vipengele vya kina vya itifaki, vikiwemo arifa za maendeleo, kughairi maombi, violezo vya rasilimali na mifumo ya kushughulikia hitilafu. |
| [5.17 Hoja pinzani za mawakala wengi](./mcp-adversarial-agents/README.md) | Mawakala pinzani | Tumia mawakala wawili wenye misimamo inayopingana na wanaoshiriki seti moja ya zana za MCP, ili kugundua uzushi, kufichua hali za kipekee na kutoa matokeo yaliyopimwa vizuri zaidi kupitia mjadala uliopangwa. |
| [5.18 Wakala mwenyeji aliye na Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Hiari – inahitaji wingu.** Unda wakala mwenyeji wa Python au .NET anayepata zana zake kutoka kwa Microsoft Foundry toolbox, muulize mtumiaji kabla ya kutumia zana zinazohitaji idhini, weka matoleo ya toolbox na utumie utafutaji wa zana. Inahitaji rasilimali za Azure (zinazolipiwa). |
| [5.19 Viendelezi vya beta](./mcp-beta-extensions/README.md) | Viendelezi | **Hiari.** Linganisha Skills, Server Cards na Events kulingana na hatua ya mzunguko wa maisha na tarehe, kisha endesha kifaa cha majaribio cha Events cha ndani katika hali ya upigaji kura. Hakuna kati ya hivi kinachohitajika katika msingi. |
| [5.20 Kiendelezi cha Tasks: rudisha kazi, si ahadi](./mcp-tasks/README.md) | Viendelezi | Jadiliana kuhusu kiendelezi cha Beta Tasks, rudisha kishikio thabiti cha kazi kwa mwito mrefu wa zana, kisha piga kura, toa ingizo kwa kutumia `tasks/update`, ghairi na uendelee baada ya kuwasha upya. Tasks hubaki bila kutumika isipokuwa uichague waziwazi. |
| [5.21 Sera ya lango: idhinisha ombi ambalo lango husambaza kwa kweli](./mcp-gateway-policy/README.md) | Milango | Kagua uelekezaji na `Mcp-Param-*` vichwa dhidi ya mwili wa ombi, idhinisha kwa kutumia tokeni, ongeza viwango vya ruhusa, sambaza muktadha wa ufuatiliaji wa W3C na ujaribu tena maandishi yaliyopotea kwa usalama. Python na TypeScript, pamoja na sera ya hiari ya APIM. |
| [5.22 Uthibitishaji wa biashara: ni nani aliyetoa tokeni hii, na imetolewa kwa ajili ya nani?](./mcp-enterprise-auth/README.md) | Uidhinishaji wa biashara (hiari) | Linganisha uwakilishi wa mtumiaji, stakabadhi za mteja na ubadilishanaji wa Enterprise-Managed Authorization ID-JAG kulingana na mtoaji na hadhira, ukitumia watoa tokeni wa ndani pekee. Python, TypeScript. |
## Tekeleza na uthibitishe

Kwa mifano ya Python ya ndani, fungua PowerShell katika `05-AdvancedTopics` na
uunde na uwashe mazingira pepe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Mteja huchapisha itifaki iliyochaguliwa, zana, rasilimali na matokeo ya uchunguzi yaliyowekewa kikomo
matokeo ya uchunguzi. Amri ya jaribio huripoti muhtasari wa kufaulu/muhtasari wa kushindwa. Ikiwa
Ikiwa sera ya PowerShell inazuia uanzishaji, tumia `.\.venv\Scripts\python.exe`
badala ya `python` katika kila amri. Ikiwa utegemezi hauwezi kusakinishwa,
kagua toleo lako la Python na hitilafu ya kifurushi kabla ya kuendesha tena.

Kwenye Windows yenye Python 3.13.14, mteja wa stdio na daftari la nje ya mtandao waliishiwa na muda
wakati wa ugunduzi bila `PYTHONUNBUFFERED=1`; kuiweka kama ilivyoonyeshwa kuliruhusu
vyote viwili kufanya kazi. Sababu ya msingi haijulikani, na suluhisho la muda linaweza kufanya kazi
tofauti na Python 3.13.17. Ikiwa ugunduzi bado unazidi muda uliowekwa, tumia
zoezi la foleni ya ndani ya mchakato na uripoti hitilafu badala ya kulichukulia kama
utekelezaji uliofanikiwa.

Ile [faharasa ya mfano](./samples/README.md) huunganisha kila somo na msimbo chanzo unaoweza kutekelezwa.
Majaribio hutumia wateja rasmi halisi wa MCP wenye mipaka ya wingu/watoa huduma iliyoigwa.
Ile [daftari la nje ya mtandao](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
halihitaji vitambulisho vya wingu. Kwa ujumuishaji wa wakala, tumia daraja la Python
na zoezi la itifaki ya nje ya mtandao.

**HAIJATHIBITISHWA:** Live Azure/Foundry, watoa huduma za utambulisho wa nje, SerpAPI,
na uwekaji wa broker haujajaribiwa hapa kwa sababu rasilimali zinazohitajika
na vitambulisho havikupatikana. Sifa za mzigo hazijapimwa;
zipime dhidi ya uwekaji wako.
Data ya ndani ya sintetiki imewekewa lebo waziwazi na
haitumiki kamwe kama mbadala wa uzalishaji. Mifano ya ndani ya HTTP ya hesabu si uwekaji salama;
tumia sampuli ya OAuth kwa usafirishaji uliolindwa na ukague mahitaji ya sasa ya
[idhini](./mcp-security/README.md) yanayohitajika.

## Marejeleo ya ziada

Kwa taarifa zilizosasishwa juu ya mada za juu za MCP, rejea:

- [Nyaraka za MCP](https://modelcontextprotocol.io/)
- [Uainisho wa MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Hazina ya GitHub](https://github.com/modelcontextprotocol)
- [Mradi wa Kimataifa wa Usalama wa Programu (OWASP) hatari][owasp] -
  Hatari za usalama na njia za kuzidhibiti
- [Warsha ya usalama ya Sherpa](https://azure-samples.github.io/sherpa/) -
  Mafunzo ya usalama kwa vitendo

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Mambo muhimu ya kuzingatia

- Utekelezaji wa MCP wa hali nyingi huongeza uwezo wa AI zaidi ya uchakataji wa maandishi
- Panua uwekaji wa kiwango cha biashara kwa kuongeza uwezo kwa mlalo na wima kwa uangalifu
- Hatua za usalama za kina hulinda data na kuhakikisha udhibiti sahihi wa ufikiaji
- Unganisha Azure OpenAI na Microsoft Foundry kupitia mipaka iliyoainishwa wazi
- Boresha usanifu na udhibiti rasilimali kwa makusudi

## Mazoezi

Tengeneza utekelezaji wa MCP wa daraja la biashara kwa matumizi maalum:

1. Tambua mahitaji ya hali mbalimbali kwa matumizi yako
2. Eleza udhibiti wa usalama unaohitajika kulinda data nyeti
3. Tumia muundo unaoweza kupanuka unaoweza kushughulikia mzigo tofauti
4. Panga maeneo ya kuingiliana na mifumo ya AI ya biashara
5. Andika matatizo yanayoweza kutokea ya utendaji na mikakati ya kuyatatua

## Rasilimali za ziada

- [Nyaraka za Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Nyaraka za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Nini kinachofuata

Katika Hatua ya 3, anza na [OAuth](./mcp-oauth2-demo/README.md). Katika Hatua ya 5,
anza na [muunganisho](./mcp-integration/README.md) au tumia jedwali la masomo
ili kuchagua mada ya kiwango cha juu. Baada ya kumaliza mada ulizochagua, endelea kwenye
[michango ya jumuiya](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
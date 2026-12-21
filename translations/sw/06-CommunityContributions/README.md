# Jumuiya na michango

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Wastani. **Muda unaokadiriwa:** Dakika 20–40, bila kujumuisha usanidi.
Kwa hiari, [zoezi la vitendo la CSV](samples/python/README.md) huchukua makadirio ya
dakika 45–90, bila kujumuisha usanidi.

**Kabla hujaanza:** Kamilisha [Mada za kina za Module 05](../05-AdvancedTopics/README.md),
au pitia upya masomo yake inapohitajika. Unapaswa kujua jinsi mteja wa MCP anavyoita
zana ya seva na uwe na ujuzi wa kusoma vitendaji vya Python na JSON. Kwa
zoezi la hiari, unahitaji pia terminal na Python; README ya sampuli
ina maelekezo ya usanidi.

[![Jinsi ya kuchangia MCP: zana, nyaraka, msimbo na mengineyo](../../../translated_images/sw/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Chagua picha ili kutazama somo. Tumia chanzo chenye toleo kilicho hapa chini wakati
video inaonyesha sintaksia ya zamani ya SDK au taratibu za kuchangia.

## Muhtasari

Changia katika Itifaki ya Muktadha wa Modeli (MCP) kupitia nyaraka, masuala ya
ripoti, seti ya zana za ukuzaji programu (SDK) marekebisho, na seva zinazodumishwa kwa kujitegemea
Somo hili linaoanisha mwongozo wa jamii na zana inayoweza kuendeshwa ya
thamani zilizotenganishwa kwa koma (CSV), umbizo la maandishi la data ya jedwali.

SDK ni maktaba inayokusaidia kutekeleza itifaki. Mfano huu unatumia
Python SDK `mcp==2.3.0` na CPython `3.13.17`. Toleo la kifurushi chake na
marekebisho ya itifaki ni vitambulishi tofauti.

## Malengo ya kujifunza

Kufikia mwisho wa somo hili, utaweza:

- Tafuta jumuiya ya MCP inayofaa na njia ya kuchangia.
- Tofautisha mabadiliko ya vipimo na michango ya SDK na seva.
- Endesha na uchunguze zana maalum ya MCP.
- Andaa mchango unaolenga jambo mahsusi, ukiwa na ushahidi unaoweza kuthibitishwa tena.
- Eleza jinsi ya kushiriki seva bila kubuni API ya kifurushi katika kiwango cha itifaki.

## Mfumo wa ikolojia wa jumuiya ya MCP

Wasimamizi wa itifaki, wasimamizi wa SDK, waandishi wa seva, watoa huduma za ujumuishaji,
na watumiaji huchangia katika hazina tofauti. Anza na mwongozo wa
uchangiaji wa mradi badala ya kudhani kuwa mchakato mmoja unatumika kila mahali.
Kila **tatizo** hueleza tatizo au pendekezo; **ombi la mabadiliko (PR)** hupendekeza
mabadiliko mahususi ili wengine wayapitie. Seva hutoa shughuli zinazoitwa
**zana**, na mteja huomba shughuli hizo kwa niaba ya mwenyeji wake.

### Njia na nyenzo rasmi

- [Shirika la MCP GitHub](https://github.com/modelcontextprotocol)
- [Nyaraka za MCP](https://modelcontextprotocol.io/)
- [Vipimo vya MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Njia za mawasiliano za MCP](https://modelcontextprotocol.io/community/communication)
- [Vikundi vya kazi na maslahi](https://modelcontextprotocol.io/community/working-interest-groups)
- [Seva za marejeleo](https://github.com/modelcontextprotocol/servers)
- [Muhtasari rasmi wa SDK](https://modelcontextprotocol.io/docs/sdk)
- [Sajili ya MCP](https://modelcontextprotocol.io/registry/about)

### Rasilimali za jamii

Saraka zinazodumishwa na jumuiya kama vile
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) na
[PulseMCP](https://www.pulsemcp.com/) hukusaidia kugundua miradi. Sio
ushahidi kwamba seva ni salama, inadumishwa, au inaoana na seva pangishi yako.
Kagua msimbo wake wa chanzo, historia ya matoleo, ruhusa inazoomba, na ushahidi wa majaribio.
Tumia ukurasa rasmi wa mawasiliano kupata vituo vya majadiliano vya sasa
badala ya kutegemea mwaliko au lebo isiyothibitishwa.

## Kuchangia MCP

### Chagua mchango unaofaa

Kuna **skima** inayoeleza muundo wa data. Kuna **jaribio la regresheni** hugundua tatizo
lililoonekana hapo awali linapotokea tena.

| Mchango | Ushahidi wa kuambatisha |
| --- | --- |
| Vipimo au skima | Tatizo, marekebisho, majadiliano ya kikundi, mfano wa awali |
| Marekebisho ya hitilafu ya SDK | Toleo halisi, hatua za kuzalisha hitilafu, jaribio la urejeshaji linaloshindwa |
| Nyaraka | Marekebisho yanayoungwa mkono na chanzo, viungo, mifano inayoweza kuendeshwa |
| Zana au seva mpya | Matoleo, skima, mipaka, majaribio, usakinishaji |
| Usaidizi wa jumuiya | Maelezo ya kuzalisha hitilafu bila data ya faragha |

Tumia mwongozo wa kuchangia vipimo kwa mabadiliko ya itifaki, na SDK iliyoathiriwa
kifuatiliaji chake cha masuala kwa hitilafu za SDK, na mwongozo wa hazina ya nyaraka
kwa marekebisho ya nyaraka. Seva mpya zinaweza kuwekwa katika hazina zao wenyewe.

Nyaraka, uchambuzi na upangaji wa masuala, majaribio, ushauri elekezi, na maboresho ya ufikivu
pia ni michango yenye thamani. Fuata kanuni za maadili za kila hazina ya msimbo,
leseni, mahitaji ya uchangiaji, na sera ya kuweka wazi matumizi ya msaada wa AI.

### Mchakato wa kuchangia katika vipimo vya kiufundi

Mwongozo [rasmi wa michango](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
unahitaji ushahidi thabiti wa utekelezaji na kuelekeza mapendekezo kupitia
[Pendekezo la Uboreshaji wa Vipimo (SEP) mchakato](https://modelcontextprotocol.io/community/sep-guidelines).
Jadili pendekezo na kikundi kazi husika kabla ya kuliandika, na
pata udhamini kabla ya kuweka ombi la kuvuta la SEP kuwa tayari kwa ukaguzi.

Katika tarehe iliyokaguliwa, ni wanachama pekee wa `modelcontextprotocol` GitHub
shirika wanaoweza kuwasilisha maombi ya kuunganisha kwenye hazina ya vipimo.
Wasio wanachama wanapaswa kutumia violezo vya masuala au vikundi kazi vya shirika hilo ili mabadiliko
yazingatiwe. Kizuizi hiki si kanuni ya jumla kwa SDK au hazina huru za
seva; soma miongozo yao wenyewe.

### Sanidi hazina lengwa

Kwa kazi ya kuandika vipimo, fuata toleo la sasa la
[maelekezo ya usanidi](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Tumia `.nvmrc` (Toleo la Node) na faili ya lockfile (matoleo ya vitegemezi), badala ya
mahitaji ya wakati wa utekelezaji ya SDK isiyohusiana. Majina ya script hapa chini yalilinganishwa na
[`package.json` katika `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Kazi | Skripti ya awali |
| --- | --- |
| Thibitisha chanzo cha schema ya TypeScript | `npm run check:schema:ts` |
| Tengeneza upya vizalia vya schema | `npm run generate:schema` |
| Kagua nyaraka | `npm run check:docs` |
| Panga muundo wa msimbo wa chanzo na nyaraka | `npm run format` |
| Hakiki nyaraka | `npm run serve:docs` |

Zoezi la ndani la CSV haliendeshi amri hizi za upstream. Baadhi zinahitaji
shell inayoendana na POSIX, kama Bash; rejelea mwongozo wa upstream kwa
mazingira yako. Usihariri wewe mwenyewe vizalia vya schema vilivyoundwa.

## Zoezi la uchangiaji: seva ya CSV ya ndani

Zana ya MCP ni operesheni inayotolewa na seva, si darasa dogo kutoka kwenye
“maktaba ya kawaida” iliyofafanuliwa na itifaki. Sampuli hii iliyoandikwa kwa ajili ya mtaala hutumia
SDK rasmi ya Python hutumia `MCPServer` na `@mcp.tool()` API.

Fungua [mfano unaoweza kuendeshwa na maelekezo ya usanidi](samples/python/README.md).
Zoezi hili ni la hiari: unaweza kusoma mwongozo wa uchangiaji na kuendelea
hadi Moduli 07 bila kusakinisha chochote. Huwasiliana kupitia ingizo na towe la kawaida
ingizo na towe (stdio), chaneli ya ndani ya mawasiliano kati ya michakato.
Misimbo yote ya chanzo ni:

- [Seva](../../../06-CommunityContributions/samples/python/csv_server.py): fupisha CSV, chuja safu kwa kutumia
  mfuatano halisi wa herufi, au geuza safu kuwa rekodi zinazooana na JSON.
- [Mteja](../../../06-CommunityContributions/samples/python/client.py): anzisha seva kupitia stdio, tuma
  maombi ya ugunduzi, orodhesha zana yake, na ujaribu kila operesheni.
- [Majaribio](../../../06-CommunityContributions/samples/python/test_csv_server.py): thibitisha tabia ya CSV, ingizo zenye mipaka
  hitilafu zinazoonekana, na maombi halisi ya itifaki.

Zoezi linakubali maandishi ya CSV pekee. Halichukui URL, halisomi faili za ndani,
halipakii modeli wala kuhitaji pandas. Ingizo limewekewa kikomo cha baiti 16,384 za UTF-8
(usimbaji wa herufi), safu mlalo 100 za data, na safu wima 32. Hukataa
vichwa rudufu au tupu na upana wa safu mlalo usiolingana. Thamani za CSV hubaki
maandishi: ubadilishaji hauainishi
aina za nambari, hautekelezi fomula, wala kurekebisha faili.

### Changia marekebisho ya hitilafu

Tuseme kichujio cha CSV kinachukulia kimakosa thamani ya utafutaji ya mtumiaji kama aina ya
usemi wa kawaida. Herufi halisi `.` basi lingelingana na karibu kila safu badala ya
kipindi. Sampuli
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) inaonyesha tabia iliyokusudiwa
kwa kutumia wito halisi wa zana. Hili ni zoezi la mtaala, si dai
kwamba SDK rasmi ina hitilafu hiyo.

Kwa mchango katika mradi uliopo:

1. Rudia tabia iliyoripotiwa katika toleo mahususi.
2. Ongeza jaribio lengwa la kuzuia hitilafu hii isijirudie, ambalo hushindwa kabla ya marekebisho.
3. Fanya marekebisho madogo zaidi na utekeleze ukaguzi uliowekwa na mradi.
4. Eleza chanzo, tabia inayotarajiwa na matokeo yaliyoonekana katika PR yako.

### Panua zana

Chagua uboreshaji mmoja, kama vile kuchagua sehemu ya safu wima. Bainisha
mkataba wa ingizo/matokeo, hifadhi mipaka iliyopo, kataa safu wima zisizojulikana,
na ongeza jaribio halisi la mteja kabla ya kubadilisha utekelezaji. Usirudishe
ujumbe wa mafanikio kwa operesheni ambayo haijatekelezwa.

Seva tayari inatekeleza muhtasari, uchujaji, na ubadilishaji. Ubadilishaji
kama operesheni hautangazwi kimakusudi; kuiongeza ni kazi ya upanuzi,
wala si njia isiyokamilika iliyofichwa nyuma ya jibu lililofanikiwa.

### Elewa tabia ya sasa ya itifaki

MCP `2026-07-28` hubeba toleo, utambulisho na uwezo katika kila ombi;
haitumii utaratibu wa kupeana salamu wakati wa uanzishaji wala kitambulisho cha kipindi cha MCP. Tazama
[uwekaji matoleo na uoanifu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Mteja wa mfano huomba `server/discover` ili kuuliza seva kuhusu matoleo ya itifaki
na uwezo inazounga mkono. Huthibitisha jibu na kuchagua
toleo lengwa. Mteja wa Python aliyewekewa toleo maalum anaweza vinginevyo kutumia matokeo ya ugunduzi yaliyoundwa
ndani, kwa hiyo ombi la wazi hukagua seva halisi. Kisha
huorodhesha zana na kufanya miito halisi ya stdio.

SDK huzalisha na kuthibitisha skima ya ingizo la zana (maelezo ya
hoja zinazokubaliwa) kutokana na saini ya chaguo za kukokotoa iliyo na vidokezo vya aina. Uthibitishaji wa programu
bado huhakikisha vikomo vya baiti za UTF-8 na safu mlalo vinafuatwa.
CSV batili hurudisha matokeo ya zana yenye hitilafu, si data iliyobuniwa wala jibu lililofaulu lililo
tupu. Majaribio pia hukagua kukataliwa kwa toleo la itifaki lisilotumika.

## Kuunda na kushiriki seva za MCP

### Tumia SDK rasmi

Huu [Muhtasari wa SDK](https://modelcontextprotocol.io/docs/sdk) huunganisha lugha
na utekelezaji wake na viwango vyake vya usaidizi. Kwa lugha nyingine, anza na
mifano yake ya sasa na faili za maelezo ya vifurushi badala ya kutafsiri Python
majina ya madarasa kuwa API zilizokisiwa.

Mfano unaoweza kuendeshwa wa moduli hii umeandikwa kwa Python. Kwa lugha nyingine, fuata
mwongozo wa michango ya SDK na uthibitishe toleo lililochaguliwa kabla ya kuchapisha.

### Shiriki msimbo na maagizo ya usakinishaji

Shiriki hazina ya seva yenye leseni, vitegemezi vilivyofungwa kwa matoleo maalum, na uwezo wa kutekeleza
msimbo wa chanzo, majaribio, na faili la README. Andika nyaraka kuhusu njia yake ya mawasiliano na itifaki inayoungwa mkono
katika marekebisho, miundo ya ingizo/miundo ya matokeo, hali za hitilafu, ruhusa, na mipaka ya rasilimali.
Tofautisha mchakato wa stdio wa ndani na huduma ya mbali.

Ikiwa unasambaza kifurushi cha Python, fuata
[Mwongozo wa Mtumiaji wa Ufungashaji wa Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Tumia `pyproject.toml` kama mtiririko wake wa sasa na ujaribu usakinishaji wa kifurushi kilichojengwa
kifurushi hicho katika mazingira safi. Usidhani kwamba kuingiza kifurushi cha kubuniwa
`mcp_tools` au `mcp_server` kifurushi kinatekeleza SDK ya MCP. SDK rasmi
tegemezi linalotumika hapa ni `mcp`.

Zoezi hili halichapishi kifurushi, haliwasilishi tangazo kwenye sajili, wala kupeleka
huduma ya mbali. Kuchapisha kunahitaji utambulisho wako wa kifurushi, vitambulisho vya kuingia,
na mapitio ya toleo. Usiweke kamwe vitambulisho vya kuingia kwenye msimbo chanzo au kumbukumbu za mfumo.

### Tumia Sajili iliyopo ya MCP

Hii [Sajili rasmi ya MCP](https://modelcontextprotocol.io/registry/about)
tayari hutoa ugunduzi wa metadata ya seva. Inaelekeza kwenye vifurushi au seva za mbali
; si seva pangishi ya vifurushi wala sajili ya miito ya zana mahususi.
Kwa sasa imeandikwa kama toleo la onyesho la kukagua, kwa hivyo angalia schema ya sasa na
[mwongozo wa uchapishaji](https://modelcontextprotocol.io/registry/quickstart)
kabla ya kuwasilisha metadata.

Kwa mradi wa jumuiya, zingatia kuboresha nyaraka au kujenga
saraka ya kusoma pekee inayotumia API yake iliyoandikwa. Usichanganye demo ya CRUD inayotumia kumbukumbu ya ndani
na sajili ya uzalishaji. Uchapishaji na ufutaji vinahitaji uthibitishaji wa utambulisho
idhini, hifadhi ya kudumu, udhibiti wa matumizi mabaya, na
mhusika wa uendeshaji. Orodha ya sajili haichukui nafasi ya ukaguzi wa seva.

### Maabara: kugundua si sawa na kuamini

[Kugundua si sawa na kuamini](discover-vs-trust/README.md) (dakika 45–60,
pamoja na somo-teule la hiari la dakika 15) inalinganisha ingizo la Registry, la Server
Card, `server/discover`, na `tools/list`. Thibitisha kipengee cha ndani `server.json`
dhidi ya schema iliyowekwa kama rejeleo na metadata ya kifurushi chake, funga ufafanuzi wa zana ili
maelezo yaliyobadilika yahitaji idhini mpya, na utenganishe ugunduzi na
ruhusa. Ulinganisho wa [viendelezi](discover-vs-trust/extensions-comparison.md)
huweka Skills, Server Cards, na Events lebo ya hatua yao iliyochapishwa ya mzunguko wa maisha.
Hakuna kinachochapishwa kwenye Registry halisi.

## Mbinu bora za ushirikiano na kushiriki

Weka pull requests zikilenga mada husika na ujibu maoni ya ukaguzi kwa njia yenye kujenga. Yenye manufaa
mapitio hukagua:

- **Uwazi:** Je, mchangiaji mwingine anaweza kusakinisha na kuelewa mfano?
- **Usahihi:** Je, majaribio yanashughulikia tabia halisi ya itifaki na njia za hitilafu?
- **Utangamano:** Je, SDK, runtime, na toleo la itifaki vimebainishwa wazi?
- **Ruhusa:** Je, ufikiaji wa data, miito ya nje, na athari zisizo za moja kwa moja ziko wazi?
- **Ukamilifu:** Je, utegemezi, vikwazo, na amri zimeandikwa?

Ripoti masuala ya usalama kwa faragha kupitia usalama wa mradi lengwa
sera. Usiweke maelezo ambayo hayajafichuliwa, tokeni, data ya CSV ya faragha, au nyeti
kumbukumbu za hatua za kurudia tatizo katika issue au PR ya umma.

## Mambo muhimu

- Chagua hazina sahihi na ufuate mchakato wake wa sasa wa uchangiaji.
- Tumia API rasmi za SDK na utambue mifano ya mtaala kwa uaminifu.
- Jaribu shughuli zilizofaulu na zilizoshindwa kupitia njia halisi ya mawasiliano.
- Shiriki ushahidi unaoweza kuthibitishwa tena, si madai kwamba mifano ambayo haijaendeshwa inafanya kazi.
- Tenganisha usambazaji wa vifurushi, ugunduzi wa seva na uanzishaji wa zana.

## Angalia uelewa wako

1. Seva inarejesha safu zisizo sahihi kwa kichujio cha maandishi halisi. Ungeripoti wapi
   tatizo, na ni ushahidi gani ungemsaidia msimamizi kulizalisha tena?
2. Kwa nini orodha ya sajili si uthibitisho kwamba seva ni salama kuendesha?
3. Kwa nini mfano unaomba waziwazi `server/discover`?

<details>
<summary>Majibu yaliyopendekezwa</summary>

1. Tumia kifuatiliaji cha masuala cha seva hiyo na ujumuishe toleo lake, pamoja na ingizo dogo lisilo nyeti
   matokeo yanayotarajiwa, matokeo halisi, na hatua za kuzalisha tena.
2. Orodha inaelezea seva; haithibitishi kwa kujitegemea msimbo wake,
   ruhusa, matengenezo, au uoanifu.
3. Ombi hukagua matoleo na uwezo uliotangazwa na seva halisi,
   badala ya kutegemea matokeo ya ugunduzi yaliyoundwa ndani ya mteja.

</details>

Kwa mazoezi, endesha [zoezi la hiari la CSV](samples/python/README.md), kisha
jaribu uboreshaji katika [Panua zana](#extend-the-tool). Ukishiriki
mabadiliko, fuata sera ya uchangiaji ya mradi lengwa.

## Rasilimali za ziada

- [Python SDK `v2.3.0` chanzo](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Mwongozo wa kuchangia kwenye Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Miradi ya jumuiya ya MCP](https://github.com/topics/model-context-protocol)

## Nini kinafuata

Iliyotangulia: [Mada za kina](../05-AdvancedTopics/README.md) |
Mazoezi ya hiari: [Mfano wa CSV ya ndani](samples/python/README.md) |
Inayofuata: [Mafunzo kutokana na matumizi ya awali](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Mafunzo kutoka kwa watumiaji wa awali

[![Video inayoeleza mafunzo kutoka kwa watumiaji wa awali wa MCP](../../../translated_images/sw/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Tumia chanzo chenye matoleo hapa chini ikiwa video inaonyesha sintaksia ya zamani ya SDK.

MCP husawazisha ufikiaji wa zana, rasilimali na vidokezo. Haichagui
modeli, hailazimishi utiifu wa sekta, wala haihakikishi yenyewe usalama wa vitendo vya zana.
Moduli hii hutenganisha **hali za mafunzo za mfano** na **miradi ya nje iliyorekodiwa
kisha hubadilisha hali hizo kuwa programu ya ndani inayoweza kuendeshwa.**, na kisha hubadilisha hali hizo kuwa programu ya ndani inayoweza kuendeshwa.

Somo hili linalenga [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati, pamoja na mwongozo unaowafaa wanaoanza. **Muda:** dakika 20–40
kwa somo kuu na zoezi la ndani, bila kujumuisha usanidi na upakuaji. Miradi
ya hiari huchukua muda zaidi.

## Kabla ya kuanza

Endelea kutoka [Moduli ya 06: Jumuiya na michango](../06-CommunityContributions/README.md).
Pitia dhana zake, na ujue jinsi mwenyeji, mteja, seva, zana, rasilimali na
kidokezo vinavyohusiana.
Ikiwa dhana hizi ni mpya kwako, pitia tena [Dhana kuu](../01-CoreConcepts/README.md).
Zoezi la ndani linahitaji Python na terminal; maelekezo yake ya
[usanidi](samples/python/README.md) yanaorodhesha matoleo. Hakuna akaunti ya wingu
au data halisi ya wateja inayohitajika.

Katika somo hili, **data ya majaribio** ni data ya majaribio isiyobadilika, **uelekezaji wa modeli** unamaanisha
kuchagua mtoa huduma wa modeli atakayeshughulikia ombi, na **uidhinishaji** unamaanisha
kuangalia ikiwa utambulisho unaruhusiwa kutekeleza kitendo.
SDK **SDK** ni kifurushi cha kutengeneza programu, **skima** hueleza muundo wa
data, na **usafirishaji** husafirisha ujumbe kati ya mteja na seva.
**JSON-RPC** ni fomati ya ujumbe ambayo MCP hutumia kwa maombi, majibu na
arifa; **metadata** ni maelezo ya ziada yanayoambatishwa kwenye ujumbe.
Akiba **akiba** huhifadhi matokeo kwa muda ili yatumiwe tena; **mpangaji** ni
shirika au mteja mwingine aliyetenganishwa.

Fuata njia hii: endesha mteja wa ndani, soma hali tatu, jaribu uelewa wako, kisha uchague kama ungependa kuchunguza
mwongozo wa seva ya
[Microsoft](microsoft-mcp-servers.md). Mwongozo huo ni tawi la hiari
kabla ya kuendelea na [Moduli ya 10: Tengeneza mtiririko wa kazi wa MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Malengo ya kujifunza

Mwisho wa moduli hii, utaweza:

- Kuchanganua mahitaji ya usaidizi kwa wateja, huduma za afya na miunganisho ya kifedha.
- Kutengeneza na kujaribu programu ya MCP yenye zana, rasilimali na vidokezo.
- Kutenganisha uwezo wa itifaki na sera za mwenyeji, mtoa huduma na uidhinishaji.
- Kutathmini utekelezaji wa nje kwa kutumia vyanzo na ushahidi unaoweza kutekelezwa.
- Kubuni majaribio ya uelekezaji, usimamizi wa vidokezo na utengenezaji uliokaguliwa.

## Endesha programu ya kujifunzia

Anza na [sampuli ya Python](samples/python/README.md). Inatumia rasmi
`mcp==2.3.0` SDK na data sanisi pekee. Hakuna akaunti, ufunguo wa API, upakuaji wa modeli,
rekodi ya mgonjwa, hifadhidata au rasilimali ya kulipia inayohitajika.

Seva [seva](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) hutoa zana tatu za kusoma pekee, rasilimali,
na kidokezo. Mteja [mteja](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) huanzisha seva hiyo kupitia
ingizo na matokeo ya kawaida (stdio), hugundua uwezo wake na kuita kila
kipengele. Fuata README ya sampuli ili kuiendesha mara moja, kisha acha matokeo ya JSON wazi unaposoma hali zilizo hapa chini. Ugunduzi ukizidi muda wa kusubiri, angalia
sehemu ya utatuzi wa matatizo ya sampuli na utumie thamani zinazotarajiwa zilizoorodheshwa kufuatilia
dhana huku ukichunguza hitilafu.
dhana huku ukichunguza hitilafu.

Lugha moja inayoweza kuendeshwa hurahisisha kulinganisha mafunzo ya kikoa. Kwa lugha nyingine,
chunguza utekelezaji unaofanya kazi katika
[sampuli ya# C](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
na [sampuli ya Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Hizo ni bidhaa tofauti za Moduli ya 04, si utekelezaji wa C#/na Java wa
hali hizi za Moduli ya 07.

### Mabadiliko katika itifaki

Rekodi ya mabadiliko ya [2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
inaeleza mabadiliko muhimu kwa mifano hii. SDK hushughulikia ujumbe wa itifaki
ili msimbo wa programu uweze kuzingatia zana na data zake.

- Maombi ya sasa yanajitosheleza; hayahitaji
  `initialize`/`notifications/initialized` salamu ya kuanzisha muunganisho au kipindi katika kiwango cha itifaki.
- `server/discover` hutangaza matoleo na uwezo unaotumika.
- Kila ombi hubeba toleo la itifaki na uwezo wa mteja katika `_meta`.
  Matokeo hubeba `resultType` ili kutambua aina yake. Kwa matokeo yanayoweza kuwekwa akibani,
  `ttlMs` hutoa muda wa uhalali kwa milisekunde na `cacheScope` huonyesha
  ikiwa jibu limekusudiwa kuwa la umma au la faragha.
- Rasilimali zisizopatikana hutumia JSON-RPC `-32602`; marekebisho yasiyotumika hutumia `-32022`.
- Maombi ya Streamable HTTP yanahitaji `Mcp-Method` na, inapohusika, `Mcp-Name`.
  Sampuli hii hutumia stdio na **haijaribu vichwa vya HTTP au uidhinishaji wa mbali**.
- Programu mpya hazipaswi kutumia Roots, Sampling au Logging zilizopitwa na wakati.
  Weka miito ya watoa huduma wa modeli ndani ya programu na uchunguzi wa stdio kwenye stderr.

SDK hushughulikia bahasha. Python `Client(mode="2026-07-28")` pekee si
ushahidi wa ugunduzi: hali hiyo huanzisha matokeo ya ugunduzi wa ndani. Sampuli
hutuma ugunduzi kwa uwazi kwa mchakato mdogo na kutumia jibu lililothibitishwa.
SDK pia inaweza kutumia wateja wa zamani; huu si mfano wa kukataa matoleo ya zamani.

## Hali tatu za mfano

Hizi ni **hali za mafunzo zilizobuniwa**, si ripoti kuhusu wateja waliotajwa au wasiotajwa
kwa majina. Hakuna upunguzaji wa gharama uliopimwa, uboreshaji wa tiba,
uboreshaji wa kasi ya utumaji au cheti cha utiifu kinachohusiana nazo.

### Hali ya 1: Usaidizi kwa wateja wa biashara

**Tatizo:** Timu tofauti za usaidizi zinataka majibu yanayolingana huku zikijaribu
watoa huduma mbalimbali wa modeli. Maarifa ya pamoja hayapaswi kutegemea data ya mafunzo ya modeli au kuipa modeli ruhusa ya kusasisha akaunti za wateja.
watoa huduma mbalimbali wa modeli. Maarifa ya pamoja hayapaswi kutegemea data ya mafunzo ya modeli au kuipa modeli ruhusa ya kusasisha akaunti za wateja.

**Muundo wa programu:** Weka makala za usaidizi zilizoidhinishwa nyuma ya zana ya kusoma pekee,
onyesha marekebisho yake na toa kidokezo cha ukaguzi kinachoweza kutumiwa tena. Mwenyeji
huchagua modeli na kuwasilisha jibu linalopendekezwa kwa mkaguzi. Zana tofauti ya
kuandika tiketi, ikiongezwa baadaye, itahitaji sera yake ya uidhinishaji na uthibitishaji;
kidokezo kinachoomba idhini si utaratibu wa utekelezaji.

**Jaribu:** Katika matokeo ya mteja, tafuta `support`. Mteja huita
`lookup_support_article` kwa kutumia `topic="billing"`.
Matokeo yana makala `KB-DEMO-001`, marekebisho yake, mwongozo usiobadilika na
`requires_human_review=true`. `account_access` Mada hiyo inaonya dhidi ya kuomba
manenosiri au tokeni za ufikiaji. Mada zisizojulikana hutoa hitilafu za zana zilizo wazi.

Kidokezo `review_support_response` kinajumuisha makala na marekebisho yaliyochaguliwa.
Kupata kidokezo hakutendeshi modeli wala kutuma jibu kwa mteja. Rasilimali
`training://scenarios` inaeleza mkusanyiko wa data usiobadilika na mpaka wa data.

**Somo:** MCP husawazisha kiolesura cha muktadha ulioidhinishwa. Uelekezaji wa modeli,
uhifadhi wa vitambulisho, utenganishaji wa akiba, utekelezaji wa ukaguzi na ruhusa za mfumo wa tiketi
hubaki kuwa majukumu ya programu. Maelezo ya zana ni vidokezo,
si vidhibiti vya ufikiaji.

**Zoezi la usanifu:** Pendekeza ufunguo wa akiba unaojumuisha mpangaji, marekebisho ya makala,
muktadha wa uidhinishaji na usanidi wa modeli. Eleza jinsi kubatilisha ufikiaji
kunavyobatilisha majibu yaliyowekwa akibani. Usiweke maandishi ya wateja akibani kwa sababu tu maombi mawili yanafanana.
Usiweke maandishi ya wateja akibani kwa sababu tu maombi mawili yanafanana.

**Pima kabla ya kudai uboreshaji:** Tumia maswali yale yale sanisi na
rubriki ya ukaguzi kwa kila mtoa huduma. Rekodi usahihi wa majibu, uhusishaji wa vyanzo,
muda wa kusubiri, tokeni na vigezo halisi vya bei kando. Sampuli haitoi miito ya modeli,
hivyo haitoi ushahidi wa gharama ya modeli au ubora wa majibu.

### Hali ya 2: Rejea za huduma za afya na ukaguzi wa binadamu

**Tatizo:** Timu ya kliniki inataka kufanya mazoezi ya kukagua muhtasari uliotengenezwa na AI
bila kufichua data ya wagonjwa au kuchanganya upatikanaji wa marejeo na utambuzi.

**Muundo wa programu:** Anza na kisa cha kubuniwa kisichobadilika na chanzo kilichoelezwa wazi.
Utumaji halisi ungehitaji uthibitishaji wa utambulisho, uidhinishaji wa kiwango cha rekodi,
ufikiaji unaohitajika tu, kanuni za kuhifadhi na matukio ya ukaguzi yaliyolindwa ipasavyo.
Shirika la huduma za afya lazima litathmini kivyake mahitaji husika ya kisheria,
kliniki na kimkataba; mpangilio wa SDK hauwezi kuthibitisha utiifu wa HIPAA.
kliniki na kimkataba; mpangilio wa SDK hauwezi kuthibitisha utiifu wa HIPAA.

**Jaribu:** Tafuta `healthcare` kwenye matokeo ya mteja. Mteja huita
`get_training_case` kwa kutumia `case_id="DEMO-001"` na kurudisha
mtiririko wa kazi wa kubuniwa na hatua tatu za ukaguzi: thibitisha data ya majaribio, linganisha na
chanzo kilichoidhinishwa na utafute ukaguzi wa mtaalamu wa kliniki aliyehitimu kwa tafsiri.
Haikubali dalili, historia, kitambulisho cha mgonjwa au hoja yoyote isiyowekewa mipaka.
Vitambulisho vingine vya visa na hoja zinazohitajika zikikosekana husababisha hitilafu.

**Somo:** Fafanua mpaka wa data kabla ya kuongeza kiunganishi cha rekodi ya afya ya kielektroniki
(EHR) . Mfano huu hupata rejea ya mafunzo; hautambui
ugonjwa, kupendekeza matibabu, kuunganishwa na EHR au kuonyesha ufanisi wa kliniki.
ugonjwa, kupendekeza matibabu, kuunganishwa na EHR au kuonyesha ufanisi wa kliniki.

**Zoezi la usanifu:** Chora mpaka wa uidhinishaji kati ya mwenyeji, seva ya
MCP na hifadhi ya EHR. Amua mahali pa kuthibitisha
ufikiaji wa mtaalamu anayeomba kwenye **kila ombi**. Eleza matukio muhimu ya ukaguzi bila kuweka
maandishi ya mgonjwa kwenye kumbukumbu za uchunguzi.

**Pima kabla ya kudai uboreshaji:** Kwa kutumia data sanisi ya majaribio iliyoidhinishwa na
madaktari, tathmini uaminifu wa vyanzo na taarifa zilizoachwa. Mfano huu
hauthibitishi usalama wa kliniki, ufanisi wa ulimwengu halisi au utiifu wa sheria:
hakukuwa na utafiti wa kliniki, utumaji halisi au tathmini ya utiifu iliyofanywa.

### Hali ya 3: Hesabu za hatari ya kifedha

**Tatizo:** Idara nyingi zinahitaji hesabu inayoweza kurudiwa yenye
ingizo wazi na fomula inayoweza kufuatiliwa, badala ya nambari zisizokaguliwa zilizotengenezwa na modeli.

**Muundo wa programu:** Weka hesabu bainifu kwenye msimbo wa programu.
Toa ingizo lenye mipaka na matokeo yenye muundo kupitia MCP. Tolea la fomula
liwe kwa kujitegemea na itifaki na uhifadhi chanzo cha kutosha kwa ukaguzi.

**Jaribu:** Tafuta `finance` kwenye matokeo ya mteja. Mteja huita
`estimate_demo_expected_loss` kwa kutumia hoja hizi za maandishi:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

Fomula ya onyesho ni kiasi kilicho hatarini kikizidishwa kwa uwezekano wa kushindwa kulipa,
kisha kikazidishwa kwa moja ukiondoa kiwango cha urejeshaji. Hasara inayotarajiwa ni `"12.00"` USD.
Matokeo yanajumuisha maandishi ya ingizo, `formula_version="demo-el-v1"`,
`synthetic=true`na kikomo kinachosema kuwa huu si modeli ya hatari iliyosanifishwa
wala ushauri wa kifedha.

Kiasi ni mifuatano ya desimali kuanzia sifuri hadi `999999999.99`, yenye hadi nafasi mbili za
desimali. Uwezekano na viwango vya urejeshaji ni kati ya sifuri na moja, zikiwa na
hadi nafasi nne za desimali. Uandishi wa kisayansi, thamani zisizo na ukomo na
ingizo zilizo nje ya masafa hukataliwa. `Decimal` hesabu huepuka hitilafu ya
nukta zinazoelea za mfumo wa jozi; kiasi cha mwisho huzungushwa hadi senti kwa kanuni ya nusu kwenda juu.

**Somo:** Fomula inayoweza kurudiwa haithibitishi usanifishaji wa modeli,
usawa, idhini ya udhibiti au kufaa kwa ukopeshaji au uwekezaji.
Hayo yanahitaji ushahidi na usimamizi huru.

**Zoezi la usanifu:** Ongeza toleo la pili la fomula ukitumia data sanisi ya majaribio.
Hitaji uteuzi wazi wa toleo na visa vya majaribio ya kurudi nyuma kwenye mipaka ya kuzungusha.
Eleza jinsi mkaguzi anavyoweza kutofautisha fomula iliyobadilika na ingizo zilizobadilika.

**Pima kabla ya kudai uboreshaji:** Kagua matokeo yanayojulikana, visa vya mipaka,
na tabia ya kukataa. Majaribio huthibitisha hesabu na tabia ya usafirishaji,
si usahihi wa utabiri wa hatari, ugunduzi wa ulaghai au utiifu wa udhibiti.

## Jifunze kutokana na miradi ya nje iliyorekodiwa

Soma [mwongozo wa seva za MCP wa Microsoft](microsoft-mcp-servers.md) kwa vyanzo,
mipaka ya usanidi na hali ya uoanifu kwa kila seva. Hifadhi ya umma
au ukurasa wa wavuti unaofikika hauonyeshi `2026-07-28` uoanifu wa waya.

### Uendeshaji wa kivinjari kwa Playwright MCP

Chanzo cha [Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
kinaeleza zana za kivinjari zinazotumia muhtasari wa ufikivu wenye muundo.
Muhtasari wa ufikivu huwakilisha vipengele vya ukurasa vinavyofikika na
uhusiano wake kama data yenye muundo.
Tumia utekelezaji wa mchapishaji badala ya kuunda upya kwa kutumia
API iliyobuniwa. `createServer` API.

Kwa jaribio la kujifunzia, tumia wasifu wa kivinjari uliotengwa na ukurasa wa ndani unaoweza kutupwa.
Omba kwanza urambazaji na ukaguzi, kisha linganisha jaribio lolote lililotengenezwa
na madai wazi. Chukulia maudhui ya ukurasa kama ingizo lisiloaminika.
Ufikiaji wa kivinjari unaweza kufichua vitambulisho na kutekeleza maandishi; MCP yenyewe haiweki kivinjari kwenye sandbox wala kuhakikisha kila mwingiliano unakaguliwa.
Ufikiaji wa kivinjari unaweza kufichua vitambulisho na kutekeleza maandishi; MCP yenyewe haiweki kivinjari kwenye sandbox wala kuhakikisha kila mwingiliano unakaguliwa.

Kabla ya kutegemea Playwright MCP, angalia marekebisho ya itifaki na tabia ya kivinjari inayotumika kwa toleo unalotumia; pima athari za uzalishaji
kando.
kando.

### Azure MCP na upangishaji ni mambo tofauti

README ya [Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
inaeleza zana za huduma za Azure na chaguo tofauti za upangishaji wa mbali.
Azure MCP Server si sawa na upangishaji unaosimamiwa wa programu zozote za MCP.
Tumia violezo vya utumaji vilivyoandikwa ikiwa utachagua kutuma;
hakuna rasilimali maalum inayoweza kuendeshwa `mcp.microsoft.com/v1` katika somo hili.

Kwa jaribio, bainisha operesheni moja ya kusoma pekee na jukumu lenye ruhusa chache zaidi
linalohitajika kabla ya kuunganisha akaunti. Usiwashe operesheni za kuandika
kwa sababu tu unataka kuchunguza orodha.

Kagua ufikiaji wa huduma za Azure, utumaji, usanidi wa utambulisho, mipaka ya ruhusa za wingu
na marekebisho ya itifaki kwa mazingira yako.

### NLWeb na Foundry

README ya [NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
inaeleza violesura vya tovuti vya mazungumzo vinavyotumia maudhui ya wavuti yenye muundo na
uwezo unaowasiliana na MCP. `ask` Inaonyesha utekelezaji wa uthibitisho wa dhana,
si dhamana ya jumla kwa kila utumaji.

Hifadhi ya zamani ya [Foundry ya majaribio](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
sasa huwaelekeza watumiaji kwenye toleo la majaribio la Foundry MCP Server ya mbali. Usifuate
maelekezo ya zamani ya uzinduzi wa majaribio kana kwamba ndiyo huduma ya sasa.

Kagua usaidizi wa itifaki na utayari wa uzalishaji kwa utumaji maalum;
usidhani kuwa mradi wowote kati ya hii umepima matokeo kwa wateja.

## Miradi ya vitendo

Haya ni mazoezi ya upanuzi, si sampuli za ziada zilizokamilishwa au kujaribiwa.
Anza ndani kwa data sanisi ya majaribio na watoa huduma wa majaribio bandia.

### Mradi wa 1: Tengeneza uelekezaji wa watoa huduma wengi

**Lengo:** Dumisha kiolesura kimoja cha MCP huku ukilinganisha adapta tatu za modeli.

Tekeleza sera ya uelekezaji upande wa host yenye vitambulisho bayana vya watoa huduma na modeli.
Anza na stubu tatu za ndani zinazotoa matokeo yanayojirudia, kisha jaribu watoa huduma wasipopatikana,
muda kuisha na miundo tofauti ya majibu. Weka vitambulisho vya ufikiaji vya watoa huduma nje ya
vidokezo na udhibiti wa matoleo ya chanzo. Ongeza akiba inayotambua tenant tu baada ya kubainisha
sheria zake za kubatilisha. Ripoti maamuzi ya uelekezaji, muda wa kusubiri na hitilafu bila
kurekodi miili nyeti ya maombi.

**Ushahidi wa kukubaliwa:** Endesha seti ileile ya vielelezo kupitia kila adapta; onyesha
ni mtoa huduma gani aliyeshughulikia kila ombi, jaribu jinsi muda kuisha kunavyosambazwa, na uonyeshe
kuwa ingizo la akiba haliwezi kuvuka mipaka ya tenant au idhini. Dashibodi
ni muhimu tu ikiwa inaakisi vipimo hivi badala ya akiba za kubuni.

### Mradi wa 2: Dhibiti matoleo ya vidokezo yaliyoidhinishwa

**Lengo:** Weka matoleo, kagua na upate vidokezo kupitia API thabiti.

Panua hali ya usaidizi kwa hifadhi ya vidokezo yenye matoleo. Tenganisha matoleo ya rasimu na
yaliyoidhinishwa, tekeleza idhini katika msimbo wa programu, na udhibiti usomaji
na mabadiliko kando. Jumuisha toleo la kidokezo kwenye rekodi za tathmini.
Kwa MCP ya kisasa, usifanye katalogi ya zana itegemee maombi yaliyotangulia ya
muunganisho; tekeleza udhibiti wa ufikiaji wa data iliyolindwa wakati wa utekelezaji.

**Ushahidi wa kukubaliwa:** Onyesha kuwa mabadiliko yasiyoidhinishwa yanakataliwa, toleo ambalo halijaidhinishwa
haliwezi kutolewa kana kwamba limeidhinishwa, na tathmini inaweza kurudiwa
kwa kutumia toleo maalum. Tumia hifadhi ya majaribio ya ndani pekee.

### Mradi wa 3: Tengeneza maudhui kwa ukaguzi

**Lengo:** Jenga mtiririko wa kazi wa uzalishaji wenye ukaguzi, mrejesho na ufuatiliaji wa asili ya maudhui.

Tumia zana na kidokezo cha usaidizi kuandaa muktadha kwa stubu ya modeli ya ndani.
Weka maudhui yaliyopatikana tofauti na maagizo yanayoaminika. Hifadhi toleo la
chanzo, usanidi wa modeli na uamuzi wa mkaguzi pamoja na kila rasimu.
Fanya uchapishaji kuwa operesheni tofauti iliyoidhinishwa waziwazi; usiongeze uandishi halisi kwenye
barua pepe, tiketi au mitandao ya kijamii kwa zoezi hili.

**Ushahidi wa kukubaliwa:** Onyesha utengenezaji wa rasimu, njia za ukaguzi zilizokataliwa na zilizoidhinishwa
na ingizo lenye maagizo ya kupotosha yaliyopachikwa.
Pima ulinganifu wa ukweli na makala zisizobadilika, si ufasaha wa matokeo pekee.

## Maelekezo na utafiti wa baadaye

Chukulia haya kama maswali ya kuchunguza, si dhamana za itifaki zilizotekelezwa:

- Uidhinishaji na usasa wa akiba vinapaswa kuhusianaje katika mashirika mbalimbali?
- Ni mitiririko ipi ya kazi ya aina nyingi inanufaika na rasilimali za MCP badala ya ingizo la zana?
- Host inaweza kulinganisha mabadiliko ya skima, ruhusa na matoleo v
  ya seva iliyosasishwa?
- Sajili inapaswa kuhitaji ushahidi gani zaidi ya maelezo ya mchapishaji?
- Uwekaji kwenye edge unapaswa kusawazishaje vikomo vya rasilimali na muda wa kusubiri wa majibu?

Linganisha mapendekezo na
[vipimo vya sasa](https://modelcontextprotocol.io/specification/2026-07-28/)
na [viendelezi](https://modelcontextprotocol.io/extensions/overview).
Usieleze kiendelezi cha utiifu kinachopendekezwa au mchakato wa uthibitishaji kama
kipengele ambacho tayari kipo.

## Kagua uelewa wako

1. Katika matokeo ya mteja, ni sehemu ipi inayoonyesha kuwa kisa cha huduma ya afya ni
   cha kubuni? Kwa nini matokeo hayo hayathibitishi ufanisi wa kliniki?
2. Thibitisha kuwa `finance.expected_loss_usd` ni `"12.00"`. Kokotoa
   1,000 × 0.02 × (1 − 0.40) na ulinganishe na matokeo.
3. Ikiwa kidokezo kinaomba idhini ya binadamu, programu inapaswa kufanya nini kingine
   kabla ya kuchapisha jibu?

**Kagua:** Sehemu ya kitu cha huduma ya afya `synthetic` ina thamani ya `true`; kielelezo cha majaribio cha kubuni
si utafiti wa kliniki. Hesabu ni 12 USD. Programu
lazima itekeleze ukaguzi na uidhinishaji yenyewe: maandishi ya kidokezo pekee hayawezi
kuzuia uandishi.

## Mazoezi zaidi

1. Badilisha sera ya programu ya hali moja huku ukidumisha kiolesura chake cha MCP.
   Tambua ni majaribio yapi yanapaswa kubadilika na yapi yanapaswa kubaki vilevile.
2. Andika vipimo vya kiufundi vya mradi mmoja wa vitendo, vikijumuisha mipaka ya
   data, tabia wakati wa hitilafu na vigezo vya kukubaliwa vinavyoweza kutekelezwa.
3. Chagua seva ya nje kutoka kwenye mwongozo wa ziada. Rekodi toleo lake kamili,
   toleo la host, usafirishaji, jibu la ugunduzi na matokeo ya zana moja ya kusoma pekee.
   Rekodi hatua yoyote ambayo huwezi kutekeleza na ueleze sababu.
4. Pendekeza jaribio katika sekta nyingine. Tofautisha malengo ya mfano na
   matokeo yaliyopimwa, na eleza ni nini kingekanusha dhana yako.

## Nyenzo za ziada

- [SDK rasmi ya Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Mzunguko wa maisha wa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Uidhinishaji wa 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Saraka ya miradi ya MCP ya Microsoft](https://github.com/microsoft/mcp)

## Muhtasari na hatua zinazofuata

Mfano huu hutumia MCP kufichua marejeleo ya kubuni na hesabu zinazotoa
matokeo yasiyobadilika. Programu bado ndiyo inayosimamia ruhusa, ukaguzi na miito yoyote ya
modeli. Maelezo ya chanzo kuhusu seva za nje hayathibitishi uoanifu
au usalama.

Ukipenda, chunguza [mwongozo wa seva za Microsoft](microsoft-mcp-servers.md), au
endelea na safari inayoongozwa hadi [Moduli ya 10: Jenga mitiririko ya kazi ya MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
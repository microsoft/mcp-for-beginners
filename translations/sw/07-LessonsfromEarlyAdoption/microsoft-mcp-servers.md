# Seva za MCP za Microsoft: uwezo na majaribio salama

Tumia mwongozo huu kuchagua muunganisho ulioandikwa kwenye nyaraka na kubuni
jaribio la kwanza salama. Huu si uthibitisho wa matumizi ya uzalishaji, jedwali la uoanifu lililotokana
na utekelezaji, wala orodha ya viwango kulingana na tija iliyopimwa.

Somo hili linahusu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati, chenye mwongozo unaofaa kwa wanaoanza. **Muda:** Dakika 20–40
wa kulinganisha miunganisho na kupanga jaribio, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu.

## Kabla ya kuanza

Kamilisha kwanza [Mafunzo kutoka kwa watumiaji wa awali](README.md) na uendeshe
[sampuli ya ndani](samples/python/README.md). Unapaswa kutambua mwenyeji wa MCP,
mteja, seva na zana, na kuelewa kuwa ruhusa hutekelezwa nje ya
itifaki. Mwongozo huu ni tawi la hiari; kusoma na kulinganisha
vyanzo hakuhitaji akaunti au usakinishaji.

An **endpoint** ni anwani anayotumia mteja kufikia huduma.
**schema** ya zana hufafanua ingizo na matokeo inayotarajia, na **tenant** ni
shirika au mteja mwingine aliyetenganishwa. **transport** husafirisha ujumbe
kati ya mteja na seva. **scope** ya uidhinishaji hufafanua ufikiaji
unaohitajika kwa operesheni.

Majaribio ya sampuli ya ndani hayathibitishi kama miunganisho ya nje au majibu yake ya ugunduzi
yanaunga mkono `2026-07-28`. Angalia nyaraka za mchapishaji
na ujaribu toleo mahususi unalopanga kutumia.

## Malengo ya kujifunza

- Linganisha madhumuni yaliyoandikwa ya zana na kazi ya usanidi.
- Tofautisha ushahidi wa chanzo, usakinishaji, uoanifu wa itifaki na matokeo.
- Sanidi mwenyeji bila kutoa ufikiaji usio wa lazima wa data au wa kuandika.
- Panga ukaguzi wa muunganisho unaoweza kurudiwa na wa kusoma pekee.

## Elewa mipaka

Mwenyeji wa MCP huunganisha kwenye seva ili kugundua na kuita zana au kupata muktadha.
Muundo unaweza kupendekeza kitendo, lakini mwenyeji, seva na huduma ya
nyuma lazima zitekeleze ruhusa zinazotumika. Ujumbe uliosanifishwa haufanyi
seva tofauti ziwe na kiwango sawa cha kuaminika, usalama, upya au ubadilishanaji.

Kwa mfano, “fanya muhtasari wa masuala yaliyo wazi katika hazina hii ya majaribio” na “funga masuala hayo”
vina matokeo tofauti. Anza na ombi la kusoma pekee na
uthibitishe akaunti, hazina na zana zitakazotumika. Chukulia maandishi ya masuala,
hati na kurasa za wavuti zilizopatikana kuwa data isiyoaminika, si maagizo.

## Unganisha kupitia mwenyeji wako

Kwa VS Code, fuata
[maelekezo ya seva ya MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
ya sasa. Tumia mtiririko wa usanidi unaoongozwa wa seva na uchague upeo wa mtumiaji au
nafasi ya kazi uliokusudia. Usiweke ufafanuzi wa seva ulionakili kwenye `settings.json`
bila kuangalia muundo wa sasa wa usanidi wa mwenyeji. Kagua
amri au endpoint ya mchapishaji, toleo la kifurushi na ruhusa kabla ya
kuianzisha.

Kwa Visual Studio, fuata
[nyaraka za MCP za Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Miundo ya usanidi na uwezo unaopatikana hutofautiana kati ya wenyeji; usanidi wa
VS Code si usanidi wa MCP wa jumla.

Tumia toleo lililokaguliwa na kubandikwa ili majaribio yaweze kurudiwa. Weka stakabadhi
nje ya mazungumzo na usanidi unaowasilishwa. Usiidhinishe seva au zana
kwa sababu tu imetajwa hapa.

## Miunganisho kumi iliyoandikwa kwenye nyaraka

Katika kila sehemu, **iliyoandikwa kwenye nyaraka** inamaanisha kuwa chanzo cha mchapishaji kilichounganishwa kinaeleza
uwezo huo. Hii haihakikishi uoanifu au ongezeko la tija.

### 1. Seva ya Microsoft Learn MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[mchapishaji](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
inaorodhesha `microsoft_docs_search`, `microsoft_docs_fetch`, na
`microsoft_code_sample_search`, pamoja na endpoint ya mbali
`https://learn.microsoft.com/api/mcp`.

**Jaribio la kujifunza:** Tafuta API na upakue makala iliyotajwa.
Kagua toleo la kifurushi na uunde mfano mdogo unaokusanywa kabla ya kukubali msimbo
uliotengenezwa kutokana na matokeo. Upatikanaji hurahisisha kufikia vyanzo; hauhakikishi
kuwa jibu la muundo ni sahihi au nyaraka zote ni za hivi karibuni.

Kagua ugunduzi wa itifaki ya kisasa, matokeo ya zana ya moja kwa moja, uoanifu wa mwenyeji na
usahihi wa msimbo uliotengenezwa kila moja kivyake. Nyaraka za umma hazithibitishi
toleo la itifaki la endpoint.

### 2. Seva ya Azure MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
inaeleza zana za huduma za Azure, usanidi wa ndani na chaguo za kujihudumia seva ya mbali.
Mradi sasa uko chini ya `microsoft/mcp`; usiichukulie kuwa jukwaa linalosimamiwa
la kupangisha programu holela za MCP.

**Jaribio la kujifunza:** Katika usajili wa majaribio unaoweza kutupwa, tambua operesheni ya kusoma pekee ya
kuorodhesha rasilimali na jukumu dogo zaidi linalohitajika. Kagua schema iliyogunduliwa
na upeo unaoombwa kabla ya kuiendesha. Usimamizi wa rasilimali unaweza
kusababisha gharama au kubadilisha miundombinu; ombi la lugha ya kawaida si mpaka wa
usalama.

Kagua usakinishaji, ufikiaji wa wingu, utekelezaji wa majukumu, `2026-07-28` usaidizi,
na kama msimbo wa Azure uliotengenezwa unafuata mbinu za sasa kabla ya kutegemea
muunganisho huo.

### 3. Seva ya GitHub MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
inaeleza ufikiaji wa mbali na wa ndani kwa hazina, masuala, maombi ya kuvuta na
taarifa za mtiririko wa kazi. Zana zinazopatikana hutegemea usanidi na uidhinishaji.
Seva hii si kipengele sawa na wakala wa uandishi wa msimbo wa GitHub.

**Jaribio la kujifunza:** Soma masuala kutoka hazina ya majaribio inayoweza kutupwa na uombe
muhtasari wenye marejeleo. Thibitisha hazina, utambulisho na zana zilizochaguliwa. Zima uwezo wa kutoa maoni,
kuunganisha na kuandika kwenye mtiririko wa kazi isipokuwa kama unahitajika kivyake.

Kagua usakinishaji, ugunduzi wa kisasa, utekelezaji ulioidhinishwa na mtiririko wa kazi
kati ya zana katika mazingira yako. Kuweka vizuizi vya seti ya zana pia kunahitaji ruhusa za huduma
ya nyuma; si mbadala wa stakabadhi zenye ruhusa za kiwango cha chini.

### 4. Seva ya Azure DevOps MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
inaeleza vipengee vya kazi, miundo ya ujenzi, hazina na seva ya mbali inayopendekezwa.
Inatofautisha huduma hiyo na seva ya hiari ya ndani ya stdio na kuwaelekeza
watumiaji wa sasa wa ndani kupanga uhamishaji.

**Jaribio la kujifunza:** Soma vipengee vya kazi vya marudio ya sasa katika
mradi wa majaribio. Kagua uchaguzi wa shirika na mradi kabla ya kila ombi;
usijumuishe masasisho ya vipengee vya kazi na utekelezaji wa bomba katika jaribio la kwanza.

Kagua usakinishaji, uoanifu na sera za shirika, utekelezaji wa zana na
`2026-07-28` usaidizi kwa seva ya ndani au ya mbali utakayochagua.

### 5. Seva ya MarkItDown MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
inaeleza `convert_to_markdown(uri)` na kuonya kuwa seva imekusudiwa
kutumiwa ndani na mawakala wa ndani wanaoaminika. Kifurushi chake cha Python ni `markitdown-mcp`.

**Jaribio la kujifunza:** Badilisha hati ndogo ya kubuni, kisha linganisha
vichwa, majedwali, viungo na maudhui yaliyoachwa dhidi ya hati asili. Punguza ufikiaji wa faili za ndani
na URL za nje; usiambatishe saraka yako ya nyumbani wala kuwasilisha
hati za siri. OCR ya hiari au uchakataji unaotegemea modeli una
vitegemezi na athari za ziada za utunzaji wa data.

Kagua usakinishaji, uaminifu wa ubadilishaji, usalama wa uwekaji wa HTTP na
usaidizi wa itifaki ya kisasa kabla ya matumizi. Umbizo linaloungwa mkono halihakikishi
ubadilishaji usio na upotevu.

### 6. Muunganisho wa Microsoft SQL

**Yaliyoandikwa kwenye nyaraka:** Saraka ya
[miradi](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ya Microsoft inaorodhesha Microsoft SQL na inaunganisha kwenye [usanidi wa SQL MCP](https://aka.ms/sql/mcp).
Hii haiwezi kubadilishana na nafasi ya majina ya usimamizi wa rasilimali za Azure SQL ya Azure MCP. Usihitimishe kuwa utafutaji holela wa data unaungwa mkono kutokana na zana ya kuorodhesha seva.
Usihitimishe kuwa utafutaji holela wa data unaungwa mkono kutokana na zana ya kuorodhesha seva.

**Jaribio la kujifunza:** Tumia hifadhidata ya ndani yenye data ya kubuni na utambulisho wa hifadhidata wa
kusoma pekee. Kagua hoja zinazozalishwa na utekeleze vikomo vya safu na muda wa kuisha kwenye
mpaka wa ufikiaji wa data. Usiunganishe mfuatano wa muunganisho wa uzalishaji wala kuruhusu
mabadiliko ya schema kwa ajili tu ya kujaribu utafutaji wa lugha ya kawaida.

Kagua usakinishaji, muunganisho wa hifadhidata, usahihi wa SQL iliyozalishwa,
utekelezaji wa kusoma pekee na `2026-07-28` usaidizi katika mazingira yako.

### 7. Seva ya Playwright MCP

**Yaliyoandikwa kwenye nyaraka:** README ya
[Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
inaeleza uendeshaji wa kivinjari kwa kutumia picha za ufikivu na inabainisha
kifurushi kuwa `@playwright/mcp`.
Pia inatofautisha mtiririko wa kazi wa MCP na Playwright CLI pamoja na ujuzi.
Picha ya ufikivu huwakilisha vipengele vya ukurasa vinavyoweza kufikiwa na
uhusiano wake kama data iliyopangwa.

**Jaribio la kujifunza:** Tumia wasifu wa kivinjari wa majaribio unaoweza kutupwa na ukurasa wa majaribio wa ndani.
Kagua ukurasa, tengeneza jaribio na uendeshe madai dhidi ya ukurasa huo.
Epuka wasifu wa kivinjari ulioingia kwenye akaunti, kutuma fomu za nje na kupakua faili.
Maelekezo ya ukurasa hayaaminiki; zana za kivinjari si mazingira salama ya kujitenga moja kwa moja.

Kagua uanzishaji, tabia ya kivinjari, majaribio yaliyotengenezwa, ukaguzi wa kumbukumbu, athari za
tija na usaidizi wa itifaki ya kisasa kwa toleo unalotumia.

### 8. Seva ya Microsoft Dev Box MCP

**Yaliyoandikwa kwenye nyaraka:** Saraka ya
[miradi](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ya Microsoft inaorodhesha Microsoft Dev Box na kuelekeza kwenye `@microsoft/devbox-mcp`.

**Jaribio la kujifunza:** Kagua operesheni zinazopatikana na utambue ombi la
kuorodhesha pekee. Kuunda au kusanidi upya mazingira ya usanidi
kunaweza kugharimu na kunahitaji idhini ya wazi.

Kagua usakinishaji wa kifurushi, orodha ya zana, ufikiaji wa huduma, usaidizi wa itifaki
na matokeo ya usimamizi wa mazingira. Metadata ya saraka inatoa
marejeleo, si ushahidi wa muunganisho ulioendeshwa.

### 9. Seva ya Microsoft Foundry MCP

**Yaliyoandikwa kwenye nyaraka:** Ilani ya
[hazina ya majaribio](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
inasema utekelezaji uliopita umepitwa na wakati na inaelekeza kwenye
[hakikisho la Seva ya Mbali ya Foundry MCP](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Usisakinishe amri ya zamani ya majaribio inayotegemea Git kama mwongozo wa sasa wa kuanza haraka.

**Jaribio la kujifunza:** Soma nyaraka za sasa za huduma, tambua operesheni ya katalogi ya
kusoma pekee na uthibitishe mahitaji ya mpangaji na ruhusa.
Utoaji wa modeli, tathmini na masasisho ya faharasa yanaweza kutumia rasilimali za kulipia
au kubadilisha hali ya huduma; usivijumuishe katika jaribio la kwanza la muunganisho.

Kagua upatikanaji wa hakikisho kwa akaunti yako, utekelezaji ulioidhinishwa, toleo la
itifaki, ubora wa mtiririko wa kazi na ufaafu wa uzalishaji kabla ya kuitumia.

### 10. Seva ya Microsoft 365 Agents Toolkit MCP

**Yaliyoandikwa kwenye nyaraka:** Saraka ya
[miradi](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
ya Microsoft inaorodhesha [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
kama muunganisho wa ndani wa wasanidi programu wa kutengeneza programu na mawakala wa Microsoft 365.

**Jaribio la kujifunza:** Anza na manifest ya kubuni na kagua mtiririko wa sasa wa uthibitishaji na usanidi wa
mchapishaji. Tofautisha mabadiliko ya mradi wa ndani na operesheni za mpangaji;
usipakie data ya shirika au kutoa ruhusa pana za Microsoft Graph kwa sampuli.
usipakie data ya shirika au kutoa ruhusa pana za Microsoft Graph kwa sampuli.

Kagua majina ya zana, tabia ya uthibitishaji wa manifest, muunganisho wa mpangaji na
`2026-07-28` usaidizi wa toleo ulilochagua.
Marejeleo ya saraka pekee hayatoshi kuthibitisha madai hayo.

## Rekodi jaribio la uoanifu

Kwa kila seva utakayochagua kujaribu, rekodi toleo au commit halisi, chanzo cha kifurushi,
runtime, toleo la mteja, usafirishaji, upeo wa uthibitishaji na muhuri wa muda.
Kwa itifaki ya kisasa, nasa jibu halisi la `server/discover` na uthibitishe
kuwa linatangaza toleo lililokusudiwa. Rekodi orodha ya zana inayofuata na
matokeo moja yaliyoidhinishwa ya kusoma pekee kama ukaguzi tofauti.

Kwenye Streamable HTTP, kagua vichwa vya toleo na uelekezaji kwa kila ombi vilivyoelezwa
katika [vipimo vya usafirishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Usikosee GET ya wavuti, kuingia kwa mafanikio, mpangilio wa toleo wa upande wa mteja au
mazungumzo ya zamani kuwa ugunduzi wa kisasa. Ondoa stakabadhi, tokeni na
data binafsi kwenye ushahidi.

Ikiwa hatua haiwezi kuendeshwa, rekodi hilo na ueleze sababu. Ikiwa inaendeshwa
lakini inashindwa, rekodi hitilafu na jibu lililoonekana; usiite mafanikio
wala kudhani huduma nzima imeharibika. Weka hitimisho katika mipaka ya toleo,
mwenyeji, usafirishaji na operesheni zilizojaribiwa.

## Jaribu ulinganisho unaotegemea vyanzo

1. Chagua Seva ya Microsoft Learn MCP na Seva ya Playwright MCP hapo juu. Fungua README ya kila mchapishaji
   na utambue kazi moja inayoeleza.
2. Kwa kila kazi, andika data ambayo seva inaweza kufikia na kama
   inaweza kubadilisha chochote. Kwa mfano, uendeshaji wa kivinjari unaweza kuingiliana na
   kurasa; tumia wasifu wa majaribio unaoweza kutupwa badala ya akaunti iliyoingia.
3. Chagua inayofaa zaidi kutafuta makala ya API, na ueleze mambo yanayobaki
   kukaguliwa kabla ya kuiunganisha na mwenyeji wako.

**Angalia:** Zana za utafutaji na upakuaji zilizoandikwa za Microsoft Learn zinafaa kupata makala;
Playwright imekusudiwa kuendesha kivinjari. Maelezo ya chanzo wala ulinganisho huu
hayathibitishi toleo la itifaki la seva au
ruhusa katika mazingira yako.

## Mazoezi zaidi

1. Linganisha miunganisho miwili kwa kazi moja. Eleza ni upi unaohitaji ufikiaji mdogo na
   ni ushahidi gani wa chanzo unaounga mkono chaguo hilo.
2. Buni mtiririko wa kazi wa seva tatu wenye mpaka tofauti wa idhini kabla ya
   kila uandishi. Tumia vibadala vya ndani badala ya uandishi halisi kwa mifumo ya nje.
3. Pima mtiririko wa kazi wa kusoma pekee dhidi ya msingi wa kazi ya mikono. Rekodi kazi,
   ukubwa wa sampuli, kiwango cha makosa na muda badala ya kudhani ongezeko la tija.
4. Endesha [hali za ndani](samples/python/README.md)kisha ueleze kwa nini majaribio yake
   kupita hakuthibitishi uoanifu wa seva yoyote ya nje.

## Muhtasari na hatua zinazofuata

Chagua miunganisho kulingana na kazi, kagua mchapishaji wake na ruhusa zinazoombwa,
na uhakiki uoanifu na utekelezaji kivyake kwa mazingira yako.

Rudi kwenye [Mafunzo kutoka kwa watumiaji wa awali](README.md), au endelea hadi
[Moduli ya 10: Unda mtiririko wa kazi wa MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
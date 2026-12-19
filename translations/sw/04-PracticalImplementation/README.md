# Utekelezaji wa vitendo

[![Jenga, jaribu na peleka programu za MCP](../../../translated_images/sw/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Tumia chanzo chenye matoleo hapa chini pale video inapoonyesha sintaksia ya SDK ya zamani.

Sura hii inageuza dhana za MCP kuwa zana, rasilimali, vidokezo na
wateja zinazofanya kazi. Anza na mfano wa ndani, jaribu tabia yake ya itifaki, kisha
zingatia vidhibiti vya ziada vinavyohitajika kwa upelekaji wa mbali.

Somo hili linahusu [vipimo vya MCP vya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Kiwango:** Cha kati. **Muda unaokadiriwa wa mazoezi:** Dakika 60–120,
bila kujumuisha usanidi, upakuaji na utoaji wa rasilimali za wingu.

## Kabla ya kuanza

Kamilisha masomo ya [majaribio](../03-GettingStarted/08-testing/README.md) na
[upelekaji](../03-GettingStarted/09-deployment/README.md) kwanza.
Unapaswa kuweza kuendesha seva ya ndani, kutumia mteja kuita zana, na
kueleza kwa nini ufikiaji wa mbali unahitaji uthibitishaji na uidhinishaji. Chagua
lugha moja unayoweza kusoma; huhitaji kusakinisha mazingira yote ya uendeshaji.

SDK **SDK** (kifurushi cha kutengeneza programu) ni seti ya maktaba za kutengeneza
programu. **stdio** (ingizo la kawaida/matokeo) huruhusu mteja kubadilishana ujumbe
na mchakato anaoanzisha. Akiba ya **akiba** huhifadhi matokeo ili yaweze kutumiwa tena;
metadata ya akiba humwambia mteja kama na kwa muda gani anaweza kuitumia tena. Lango
**lango** hukaa kati ya mteja na seva na linaweza kukagua au kuelekeza maombi ya
mtandao.

## Malengo ya kujifunza

Mwisho wa somo hili, utaweza:

- Kutumia SDK rasmi kutekeleza vipengele vya MCP.
- Kutafuta hitilafu na kujaribu mwingiliano halisi kati ya mteja na seva.
- Kutengeneza zana, rasilimali na vidokezo vinavyoweza kutumiwa tena.
- Kubuni mtiririko wa kazi unaounganisha zana kadhaa.
- Kueleza uwekaji wa kurasa, kushughulikia hitilafu na mipaka ya upelekaji wa mbali.

## Mazoezi: chagua mfano mmoja

1. Chagua safu moja na ufuate maagizo yake ya usanidi na majaribio. Python ni
   mahali pazuri pa kuanzia ukitaka kuona seva na mteja pamoja.
2. Tafuta zana moja iliyosajiliwa na ufuatilie ingizo lake kupitia mwito wa mteja
   na matokeo yake. Kisha tafuta rasilimali au kidokezo, ikiwa mfano huo unatoa mojawapo.
3. Fanya jaribio la ingizo batili katika majaribio ya mfano. Bainisha kama
   hitilafu hiyo ni kosa la uthibitishaji wa ingizo, kosa la zana, au tatizo la muunganisho.
4. Rudi hapa kwa zoezi na jaribio la maarifa lililo hapa chini.

Faili za README za mifano zinatumia amri za PowerShell; ziendeshe kutoka kwenye
saraka zilizoainishwa. Usanidi na vitegemezi hutofautiana kulingana na lugha.

| Mfano | Lengo la SDK | Lengo la mazingira ya uendeshaji | Lengo kuu |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK ya .NET `10.0.404` | Seva ya HTTP na uratibu wa ndani wa Aspire |
| [Java](samples/java/containerapp/README.md) | SDK ya Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Muunganisho wa Spring na mipaka ya watoa huduma |
| [JavaScript](samples/javascript/README.md) | Seva ya moduli/mteja `2.4.0` | Node.js `26.14.0` | Zana ya kukamilisha, kiolezo cha rasilimali, matukio |
| [TypeScript](samples/typescript/README.md) | Seva ya moduli/mteja `2.4.0` | Node.js `26.14.0` | Toleo sawia lenye aina na majaribio ya itifaki yanayotumiwa pamoja |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Zana, rasilimali, vidokezo, mteja kamili |
| [Uwekaji wa kurasa](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Kurasa za katalogi zenye mipaka na viashiria vilivyothibitishwa |
| [Akiba](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` na `cacheScope` vidokezo, hali za akiba, hifadhi zinazotumiwa pamoja |

Haya ni malengo ya uthibitishaji, si ahadi kwamba kila seva pangishi ya nje au
huduma inasaidia toleo hili. Matoleo ya SDK na matoleo ya itifaki ni
nambari tofauti za matoleo. Fuata usanidi na ushahidi wa kila mfano wenyewe.

Zana za kukamilisha za Node na Python hutumia `demo-model` na majibu ya kuigiza.
Hazipigi simu kwa mtoa huduma wala kuthibitisha ubora halisi wa modeli, muda wa kusubiri au
matumizi ya tokeni. Pale inapofaa, majaribio huingiza mipaka ya watoa huduma; simu za moja kwa moja za wingu
hubaki kuwa ukaguzi tofauti.

Marejeo rasmi:

- [Muhtasari wa SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK ya Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK ya TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK ya Python](https://github.com/modelcontextprotocol/python-sdk)
- [Vipimo vya sasa](https://modelcontextprotocol.io/specification/2026-07-28/)

## Tekeleza vipengele vya msingi vya seva

**Rasilimali** hutoa muktadha kupitia URI. Orodhesha rasilimali au violezo vya rasilimali,
kisha soma URI mahususi. Mfano wa Python hutoa `models://` na
`greeting://{name}` kiolezo. Ufikiaji wa rasilimali bado unahitaji uidhinishaji wakati
data si ya umma.

**Vidokezo** hutoa ujumbe unaoweza kutumiwa tena ambao programu inaweza kuwasilisha kwa
modeli. Kidokezo cha Python `review_code` huingiza msimbo uliotolewa kwenye ombi la
ukaguzi; hakiendeshi msimbo wala kufanya ukaguzi wenyewe.

**Zana** hutoa utendakazi unaoweza kuitwa pamoja na skima za ingizo. Modeli inaweza kupendekeza
mwito, lakini seva pangishi ndiyo hudhibiti utekelezaji, idhini ya mtumiaji na ufikiaji. Thibitisha
hoja, idhinisha kitendo kilichoombwa, na urudishe hitilafu inayoonekana iwapo
kitashindikana. Uthibitishaji wa skima pekee hauidhinishi kitendo.

Soma chanzo kilichounganishwa badala ya kunakili vipande vya zamani vya `.tool(...)`, uanzishaji,
au mwito wa kurudisha kutoka seva kwenda kwa mteja. Mifano ya Node hutumia usajili wa SDK wa moduli
na sehemu ya kuingilia ya kisasa `serveStdio` . Mteja wa Python hubandika
toleo hilo na hutuma ugunduzi waziwazi, hivyo kuepuka akiba ya ugunduzi bandia ya SDK yake iliyobandikwa.
akiba ya ugunduzi iliyobandikwa ya SDK yake.

## Jaribu tabia ya itifaki

Itifaki ya kisasa haitumii `initialize`,
`notifications/initialized`, au `Mcp-Session-Id`. Kila ombi hubeba metadata yake ya
toleo na mteja. Seva hutekeleza `server/discover`, hurudisha
metadata ya seva, na hukataa matoleo yasiyoungwa mkono.

Majaribio huanzisha wateja na seva halisi. Baadhi hubadilishana ujumbe kati ya
michakato kupitia stdio; mingine hutuma maombi ya HTTP kwa anwani ya loopback, ambayo
hubaki kwenye mashine yako mwenyewe. Baadhi ya majaribio pia hukagua ujumbe asilia,
ikiwemo aina ya matokeo na metadata ya akiba, badala ya kukagua tu mwonekano uliopangiliwa wa Inspector.
mwonekano uliopangiliwa wa Inspector pekee.

Seti ya majaribio ya pamoja ya Node husakinisha matoleo yote mawili ya lugha, huunda TypeScript,
na huendesha mara moja kutoka JavaScript. Seti ya majaribio ya Python pia huzindua programu za uwekaji wa kurasa
na akiba. Fuata README zake kwa amri kamili.

Usiweke kumbukumbu kwenye stdout kwa seva za stdio. Chunguza hitilafu kabla ya kujaribu tena;
kurudia uandishi bila ufunguo wa operesheni wa programu na upatanisho kunaweza
kurudia athari yake. Ufunguo wa operesheni ni kitambulisho ambacho programu
hutumia kutambua majaribio ya kurudia uandishi uleule; seva lazima ikague na kurekodi
ufunguo huo ili kinga hiyo ifanye kazi. Upatanisho humaanisha kuangalia kama
uandishi tayari umefanyika kabla ya kuamua hatua inayofuata. Kwa orodha
kubwa zaidi, fuata zoezi la [uwekaji wa kurasa](pagination/README.md).

## Usanidi wa CLI ya Inspector

Inspector ni zana ya hiari ya kutuma maombi kwa seva ya MCP; majaribio ya
mfano hayaihitaji. Fuata [maagizo ya kuunda kutoka chanzo](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
ili kuunda Inspector `2.18.0`, kisha weka njia ya CLI katika PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Rudi kwenye saraka ya mfano uliochagua na uendeshe amri zake za CLI zilizoandikwa.
Bainisha `--protocol-era modern`kila wakati: amri za muda mfupi hutumia chaguo-msingi la
urithi. `--connect-timeout 15000` huchukua milisekunde. Tumia chaguo moja la variadic
`--tool-arg` kwa `key=value` hoja kadhaa.

Hii huunda CLI, si programu ya wavuti shirikishi. Tumia tu
data ya mfano isiyo nyeti, na kagua vitegemezi kabla ya kutumia data ya faragha.

## Linda upelekaji wa mbali

Mifano ya ndani ya stdio hutegemea uzinduzi wa mchakato unaoaminika. Kuweka mmoja nyuma ya
kisikilizaji cha mtandao hakuongezi uthibitishaji au uidhinishaji moja kwa moja.
Kwa Streamable HTTP, kila ombi linahitaji `Mcp-Method` inayolingana na, pale
inapohitajika, `Mcp-Name` vichwa. Lango lazima lihifadhi mwili wa ombi na
metadata inayohitajika, lithibitishe au lipeleke changamoto inayofaa ya uthibitishaji, na
lisirejeshe kitambulisho cha kipindi kilichoondolewa au mtiririko wa `/sse` urithi.

Azure API Management ni mfano mmoja wa lango. Inaweza kutumia sera na
kupunguza viwango vya maombi, lakini seva bado lazima ihakikishe kuwa tokeni ilitolewa
kwa ajili yake na kwamba mpigaji anaruhusiwa kufanya operesheni iliyoombwa. Usipitishie
huduma ya chini kwa chini tokeni iliyokusudiwa rasilimali nyingine.
Ondoa vitambulisho vya siri na miili ya maombi nyeti kwenye kumbukumbu.

Tumia zoezi hili la upelekaji baada ya mfano wa ndani kufaulu:

1. Chagua mfano wa HTTP na uandike mlango, sehemu ya mwisho na mazingira ya uendeshaji yake halisi.
2. Fungasha chanzo cha sasa, si kiolezo cha nje cha urithi kinachodhaniwa kuwa
   kinaoana na itifaki. Hifadhi siri katika hifadhi ya siri ya jukwaa.
3. Sanidi HTTPS na uidhinishaji kabla ya kufungua ufikiaji wa umma. Hakikisha kwamba
   tokeni imekusudiwa seva hii na inatoa ruhusa ambazo
   mpigaji anahitaji tu.
4. Sanidi ushughulikiaji wa vichwa vya ombi vya lango/na ukubwa wa maombi wenye mipaka,
   muda wa utekelezaji na viwango.
5. Kutoka kwa mteja halisi wa SDK, thibitisha ugunduzi na operesheni iliyoruhusiwa kupitia
   lango. Pia thibitisha kwamba tokeni zilizokosekana, hadhira zisizo sahihi, ruhusa zisizotosha
   na vichwa vinavyokinzana vya jina la/mbinu vinakataliwa.
6. Jaribu usafishaji, ubadilishaji wa vitambulisho vya siri na ufuatiliaji bila kurekodi
   tokeni au maudhui ghafi ya faragha.

Mifano ya ndani haisanidi upelekaji wa mbali, mtoa huduma wa utambulisho
au sera ya lango. Thibitisha kila mojawapo kivyake kabla ya kufichua huduma.
Utoaji wa rasilimali unaweza kutoza gharama; tumia usajili wa majaribio na usafishe
rasilimali.

Tazama [vipimo vya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [masomo ya usalama](../02-Security/README.md) kabla ya kupeleka.

## Zoezi

Buni mtiririko wa kazi kwa tatizo katika eneo lako:

1. Tambua operesheni tatu au nne muhimu na ruhusa zinazohitajika.
2. Chora jinsi seva pangishi, mtoa huduma wa modeli, mteja wa MCP na seva zinavyoingiliana.
3. Tekeleza operesheni moja kwa kutumia muundo halisi wa SDK wa mfano unaoweza kuendeshwa.
4. Ongeza kidokezo kinachoeleza jinsi ya kuitumia bila kutoa mamlaka ya ziada.
5. Jaribu utekelezaji uliofaulu, ingizo batili, kunyimwa ruhusa na ombi lililorudiwa.
6. Amua ni hali gani inahitaji kitambulisho cha wazi, muda wa kuisha au ufunguo wa operesheni.

## Kagua uelewa wako

1. Kuna tofauti gani kati ya zana, rasilimali na kidokezo?
2. Kwa nini uthibitishaji wa skima pekee hauidhinishi mwito wa zana?
3. Mteja anapaswa kufanya nini na kishale cha uwekaji wa kurasa?

**Jibu:** Zana hutekeleza operesheni, rasilimali hutoa muktadha, na
kidokezo hutoa ujumbe unaoweza kutumiwa tena. Uidhinishaji huamua kando kama
mpigaji anaruhusiwa kufanya operesheni hiyo. Pitisha kishale bila kukibadilisha hadi
seva isiporudisha kishale kingine.

## Muhtasari na hatua zinazofuata

Umefuatilia operesheni ya MCP ya ndani na kuzingatia mabadiliko yanayotokea kwenye mpaka
wa mtandao. Endelea na mada ya [uwekaji wa kurasa](pagination/README.md) na
[akiba](caching/README.md) kwa mazoezi ya hiari yanayolenga mada hizo, kisha tumia yale
uliyojifunza katika
[mbinu bora](../08-BestPractices/README.md) na
[uchanganuzi wa mifano](../09-CaseStudy/README.md). Kwa tawi la hiari lenye kina zaidi, tazama
[mada za kina](../05-AdvancedTopics/README.md).

**Somo lililotangulia:** [Kuweka seva za MCP katika mazingira ya uzalishaji](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
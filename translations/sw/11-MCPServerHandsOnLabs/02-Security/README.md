# Usalama na matumizi ya wapangaji wengi

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Soma [mah requirements ya sasa ya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
na [mbinu bora za usalama](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
pamoja na [programu inayoweza kuendeshwa](../solution/README.md).
Tenga dakika 45–90, bila kujumuisha usanidi na upakuaji. Soma kwanza
[maabara ya usanifu](../01-Architecture/README.md) ; ukaguzi wa utenganishaji wa moja kwa moja pia unahitaji hifadhidata maalumu kutoka
maabara ya 04 [maabara ya 04](../04-Database/README.md).

## Malengo ya kujifunza

- Tekeleza na uhakiki RLS kwa ajili ya kutenganisha data ya wapangaji wengi.
- Buni uthibitishaji na uidhinishaji kwa kutumia Microsoft Entra ID.
- Sanidi ukataji wa kumbukumbu za ukaguzi kwa ulinzi unaofaa wa data.
- Tumia ulinzi wa kina katika programu na hifadhidata.
- Thibitisha vidhibiti kupitia majaribio ya utaratibu.
- Fuatilia matukio ya usalama na uweke utaratibu wa kukabiliana nayo.

## Weka mpaka wa uaminifu

Programu iliyotolewa ni **stdio-only**. Opereta wake wa ndani anayeaminika hutoa
`DATABASE_URL` na `ALLOWED_STORES`. Hoja za zana, majibu ya uwasilishaji wa taarifa,
metadata ya mteja, na maandishi ya bidhaa yaliyorejeshwa si ya kuaminiwa. Hakuna kati ya hivi kinachoweza kuongeza duka
kwenye orodha ya ruhusa ya mhusika mkuu. Tumia mchakato tofauti na kitambulisho cha hifadhidata chenye ruhusa chache
kwa kila mpaka wa usalama wa ndani.

`Principal.authorize` hutumika kwa kila operesheni ya zana kabla ya ufikiaji wa/mtoa huduma wa hifadhidata
. MRTR hupata tu chaguo la duka ambalo halipo; haitoi ruhusa ya ufikiaji kamwe.
Mpigaji anaweza kutuma jibu lolote la uwasilishaji wa taarifa, kwa hiyo uidhinishaji hutekelezwa
tena baada ya uteuzi. Hakuna mwito wa awali wa zana, jibu la ugunduzi, muunganisho,
au hali ya mwendelezo isiyoeleweka inayothibitisha utambulisho.

## Weka vidhibiti vya hifadhidata katika tabaka

Kagua [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) na
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Tumia akaunti ya kuingia wakati wa utekelezaji isiyo mmiliki wala msimamizi mkuu, ambayo hurithi `mcp_reader`,
   haina `BYPASSRLS`, na haina ruhusa ya kuandika au kuunda skima.
1. Washa na ulazimishe RLS kwenye kila jedwali linalomilikiwa na mpangaji, yakiwemo embeddings
   na vipengee vya mstari. Funguo za kigeni changamani zijumuishe ufunguo wa mpangaji.
1. Tumia sera za SELECT zenye mpangilio wa kushindwa kwa usalama pale mpangilio wa duka/tupu unapokosekana.
1. Fungua muamala wa kusoma pekee kabla ya kuweka muktadha kwa kutumia
   `set_config('app.store_id', $1, true)`.
1. Funga thamani za kila hoja ya swali. Toa operesheni zenye majina, si SQL ya mpigaji au vitambulishi holela vya
   jedwali au/safu wima.
1. Weka vikomo vya kipindi cha tarehe, idadi ya matokeo, ukubwa wa kundi la miunganisho, na muda wa utekelezaji.

Mpangilio maalumu wa PostgreSQL **si utaratibu wa uthibitishaji**. Mwenye
kitambulisho cha kuingia cha hifadhidata anaweza kuwa na uwezo wa kukiweka. Programu lazima ihifadhi kwa siri
kitambulisho chake cha hifadhidata, ikatae maduka yasiyoidhinishwa, na isitoe njia ya SQL
holela. Kwa ulinzi imara zaidi dhidi ya programu iliyoathiriwa, tumia
vitambulisho tofauti vya wapangaji,/hifadhidata, au ulinganishaji wa utambulisho unaotekelezwa na hifadhidata.

`FORCE ROW LEVEL SECURITY` haziwekei vizuizi wasimamizi wakuu au `BYPASSRLS` majukumu.
Utoaji na uingizaji wa data hutumia mamlaka tofauti ya opereta. Usiweke kamwe
vitambulisho hivyo kwenye usanidi wa mwenyeji wa MCP. Sampuli husoma majina ya wateja ya kubuni pekee; kuongeza PII kunahitaji ukaguzi wa uainishaji na uhifadhi wa data.
Majina ya wateja ya sampuli ni ya kubuni pekee; kuongeza PII kunahitaji ukaguzi wa uainishaji na uhifadhi wa data.

## Buni mpaka wa uidhinishaji wa HTTP ya mbali

Mhusika mkuu wa ndani pekee hatoshi kwa Azure Container Apps au seva ya pamoja ya HTTP.
OAuth hukasimu ufikiaji kwa kutumia tokeni; **mtoaji** huunda tokeni na
hadhira yake **hubainisha mpokeaji aliyekusudiwa. Proof Key for Code** Exchange
PKCE (huunganisha msimbo wa uidhinishaji na mteja aliyeuomba.) Ulaghai wa ombi la tovuti tofauti
CSRF (hudanganya kivinjari kutuma ombi lisilotakiwa;) ulaghai wa ombi la upande wa seva
SSRF (hudanganya seva ichukue lengwa lisilotakiwa. Ubadilishanaji wa DNS hubadilisha matokeo ya utatuzi wa majina ili kuelekeza) ombi kwenye anwani isiyokusudiwa. Usalama wa Tabaka la Usafirishaji
TLS
hulinda (trafiki ya mtandao. Kamilisha vidhibiti hivi kabla ya kuweka kituo wazi:) trafiki ya mtandao. Kamilisha vidhibiti hivi kabla ya kuweka kituo wazi:
trafiki ya mtandao. Kamilisha vidhibiti hivi kabla ya kuweka kituo wazi:

| Eneo | Muundo unaohitajika |
| --- | --- |
| Ugunduzi wa rasilimali iliyolindwa | Chapisha metadata ya RFC 9728 na `WWW-Authenticate` changamoto inayofaa; wateja hugundua metadata ya seva ya uidhinishaji inayoaminika kupitia RFC 8414 au ugunduzi wa OpenID Connect. |
| Mtiririko wa msimbo wa uidhinishaji | Tumia OAuth 2.1, PKCE yenye S256, ulinganifu halisi wa URI ya uelekezaji upya, ulinzi wa CSRF, na hali ya matumizi moja yenye muda mfupi wa kuishi. |
| Viashiria vya rasilimali | Jumuisha `resource` RFC 8707 |
| Uthibitishaji wa tokeni | Katika kila ombi, thibitisha sahihi,/algoriti, mtoaji anayeaminika, hadhira ya seva ya MCP, muda wa kuisha,/muda wa kuanza kutumika, na wigo mahususi wa operesheni; linganisha utambulisho uliothibitishwa na maduka upande wa seva. |
| Uthibitishaji wa jibu la mtoaji | Rekodi mtoaji tarajiwa aliyethibitishwa pamoja na ombi la PKCE. Linganisha kila `iss` kilichopo kwa usahihi, hata kwenye majibu ya hitilafu, kabla ya kutuma msimbo kwenye kituo cha tokeni. Kataa `iss` kisichokuwepo `authorization_response_iss_parameter_supported=true`ikiwa metadata inakitangaza; ikiwa hakijatangazwa na hakipo, spesifikesheni inaruhusu kuendelea. Usisanifishe mfuatano wa mtoaji. |
| Usajili wa mteja | Pendelea Hati za Metadata za Kitambulisho cha Mteja (CIMD) au usajili wa awali kama unavyotumika. Usajili wa Mteja wa Kihamasa umepitwa na wakati, na si chaguo-msingi la sampuli mpya. Chukulia metadata iliyochukuliwa kuwa isiyoaminika na jilinde dhidi ya SSRF na ubadilishanaji wa DNS. |
| Vitambulisho vya mifumo ya chini | Usipitishie tokeni ya ufikiaji ya MCP ya mteja hadi PostgreSQL au Foundry. Pata tokeni tofauti ya mfumo wa chini yenye wigo unaofaa/wa kitambulisho. |
| Mpaka wa mtandao | Tumia TLS, thibitisha Host na Origin dhidi ya orodha za ruhusa zilizo wazi, kataa origins zisizo halali, linda utatuzi wa DNS, na weka visikilizaji vya ndani kwenye loopback. Kukosekana kwa Origin si uthibitishaji. |
| Idhini na wigo | Omba ruhusa ya kiwango cha chini kabisa na ongeza ruhusa tu kwa operesheni ya sasa. Proksi inahitaji idhini ya mtumiaji kwa kila mteja kabla ya uidhinishaji wa wahusika wengine. |

Tumia usaidizi wa sasa wa SDK wa Streamable HTTP isiyo na hali, na wateja wa itifaki ya sasa
. Maombi ghafi ya HTTP yanahitaji vichwa vya uelekezaji vinavyolingana (`Mcp-Method`,
na `Mcp-Name` kwa operesheni zenye majina), metadata ya toleo, na Authorization kwenye
kila ombi. Usirejeshe utaratibu wa kuanzisha muunganisho, kitambulisho cha kipindi, kituo cha zamani cha SSE,
au mpangilio unaodumu wa `logging/setLevel` hali.

Somo hili linaeleza mpaka wa mbali; programu haina kithibitishaji cha tokeni
wala kituo cha wingu. Jaribu utangamano kati ya seva ya uidhinishaji, lango, na Entra
kwenye utumaji halisi, pamoja na majaribio hasi.

## Kagua na uthibitishe

Hifadhi matukio ya ukaguzi ya opereta kuhusu kunyimwa uidhinishaji, matokeo ya zana, muda,
na kitambulisho cha uhusiano kisicho nyeti. Zuia ufikiaji na muda wa uhifadhi.
Usiweke kwenye kumbukumbu tokeni za bearer, mifuatano ya muunganisho, hoja kamili, embeddings za bidhaa,
au data ya wateja. Ujumbe wa kumbukumbu ni ushahidi wa uchunguzi,
si uthibitisho kwamba ufikiaji ulizuiwa na PostgreSQL.

Tekeleza [majaribio ya nje ya mtandao](../solution/README.md#run-without-external-services)
ya maduka yaliyokataliwa na kughairi kwa MRTR. Tekeleza
[jaribio la hifadhidata ya moja kwa moja](../solution/README.md#verify-real-postgresql-isolation)
ili kujaribu RLS halisi, matumizi upya ya kundi la miunganisho, kurejesha muamala, na ruhusa za kusoma pekee. Mock hujaribu mkataba wa programu pekee; majaribio ya uchanganuzi wa SQL hujaribu sintaksia pekee.
Mock hujaribu mkataba wa programu pekee; majaribio ya uchanganuzi wa SQL hujaribu sintaksia pekee.

## Fanyia majaribio

Unda jedwali la vitisho lenye mpigaji wa zana asiyeaminika, mwenyeji aliyeathiriwa, maelezo hasidi ya bidhaa,
kitambulisho cha hifadhidata kilichovuja, na jukumu la opereta lililokosewa.
Kwa kila kimoja, bainisha kinga, ugunduzi, hatari iliyobaki, na mhusika anayewajibika.

Kwa uidhinishaji wa mbali, ongeza mipango ya majaribio hasi ya hadhira isiyo sahihi, tokeni iliyoisha muda wake, mtoaji asiyefaa,
tokeni iliyopo lakini yenye `iss`isiyolingana, isiyo na `iss`,
Origin isiyoaminika, ufikiaji wa duka uliofutwa, na kutumia upya kishikio kati ya wapangaji. Rekodi
hitilafu ya itifaki ya HTTP/inayotarajiwa na uthibitishe kwamba hakuna mwito wa mfumo wa chini uliotokea.

Kagua jedwali lako la vitisho: kitambulisho cha hifadhidata cha wakati wa utekelezaji kinapovuja ni hatari iliyobaki
kwa sababu mpangilio wa hifadhidata pekee hauithibitishi duka. Mwito wa zana uliokataliwa
haupaswi kufika kwenye hifadhi au mtoa huduma.

Wakati wa tukio, zuia ufikiaji, hifadhi ushahidi uliosafishwa, batilisha vitambulisho vilivyoathiriwa
na/vishikio kupitia utaratibu ulioidhinishwa, thibitisha mipaka ya wapangaji,
na ufuate [sera ya usalama](../../SECURITY.md)ya hazina hii. Usichapishe
maelezo ya udhaifu ambao haujafichuliwa hadharani.

## Ulichosoma

Uthibitishaji hubainisha anayepiga; uidhinishaji huweka mipaka ya operesheni;
RLS hutoa udhibiti wa ziada wa hifadhidata.
[Iliyotangulia: usanifu](../01-Architecture/README.md) |
[Inayofuata: usanidi wa mazingira](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
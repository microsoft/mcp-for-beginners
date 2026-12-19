# Mikakati ya uwekaji

Somo hili linalenga [maelezo ya MCP ya 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tumia CPython **3.13.17**, **mcp 2.3.0**, na Inspector ya hiari **2.18.0**.
Hatua hii huweka kwenye kifurushi [programu ya ndani inayoshirikiwa](../solution/README.md), kisha
hufafanua zoezi tofauti la kukubali uwekaji wa mbali.
Tenga dakika 45–90, bila kujumuisha usanidi na utoaji wa rasilimali. Soma
[majaribio](../08-Testing/README.md) kwanza. Kujenga picha ya hiari kunahitaji
Docker; ufikiaji halisi wa hifadhidata unahitaji maabara ya 04. Uwekaji wa mbali ni zoezi la usanifu
linalohitaji utekelezaji wa ziada na rasilimali za Azure zilizoidhinishwa.

## Malengo ya kujifunza

- Weka seva kwenye kifurushi kwa kutumia muundo wa kontena wa hatua nyingi.
- Panga uwekaji wa Azure Container Apps kwa kutumia mtandao salama.
- Sanidi upatikanaji na urejeshaji wa PostgreSQL.
- Buni mifereji ya uwekaji na hatua za kuidhinisha uendelezaji.
- Ongeza ukubwa kulingana na vikomo vya rasilimali vilivyopimwa.
- Fuatilia uwekaji na ujizoeze kurejesha toleo la awali.

## Weka programu ya stdio kwenye kifurushi

Soma [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) na
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Muundo huu hutumia CPython 3.13.17,
husakinisha vitegemezi vya moja kwa moja vilivyowekwa matoleo maalum katika mazingira pepe ya hatua ya ujenzi,
na kunakili msimbo wa wakati wa utekelezaji pekee kwenye picha ya mwisho isiyo ya root. Huondoa `.env`,
faili za majaribio, akiba na mazingira pepe ya ndani.

Kutoka `solution`, kwenye mashine ambayo umechagua kusakinisha Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Amri ya pili ni mchakato wa stdio unaosubiri mteja wa MCP. Hauchapishi
mlango wala kuunda huduma ya HTTP. Acha mwenyeji unaooana uuzindue
`docker run --rm --interactive` pamoja na uelekezaji wa mazingira, au utume maombi kwake
kupitia mteja wa majaribio. Usitumie pseudo-TTY, ambayo inaweza kuharibu uundaji wa fremu za stdio.

Njia ya hifadhidata lazima iweze kufikiwa **kutoka kwenye kontena**; kontena
`localhost` si kisikilizaji cha PostgreSQL cha mwenyeji. Tumia muunganisho wa faragha ulioidhinishwa
na usanidi sahihi wa TLS. Usifichue hifadhidata inayoshirikiwa kwenye
miingiliano yote ili tu kufanya mfano huu uunganishe.

sales/schema/Zana za ukaguzi wa afya za schema hazihitaji vitambulisho vya mtoa huduma. Utafutaji wa Container
unahitaji pia kitambulisho cha Entra kisichoingiliana na mtumiaji kilichoidhinishwa, au
utambulisho unaosimamiwa kwenye mwenyeji unaofaa. Kuingia kwa Azure CLI kwenye mashine ya msanidi programu
hakupatikani moja kwa moja ndani ya picha. Usiwahi kupachika vitambulisho kwenye tabaka.

Jenga, endesha na changanua kontena katika mazingira yako. Dockerfile iliyo sahihi kisintaksia
haithibitishi kuwa picha ya msingi, wheel za binary au mtandao wa kontena
zitafanya kazi kwenye kila jukwaa.

## Buni uwekaji wa mbali wa Container Apps

Azure Container Apps inatarajia mzigo wa kazi wenye kisikilizaji cha ingress; mchakato wa stdio/si seva ya mtandao. Usisambaze picha hii nyuma ya ingress ya umma na
kuiita endpoint ya MCP inayofanya kazi.
Ingress **ndiyo njia ambayo maombi ya mtandao** huingia kwenye huduma;
kisikilizaji **hukubali maombi hayo kwenye mlango.** Kwa zoezi la kiendelezi cha mbali, kwanza tekeleza na ujaribu mpaka wa

uidhinishaji wa HTTP
[Tumia programu ya sasa ya Streamable HTTP isiyo na hali ya SDK rasmi pamoja na utambulisho unaohusishwa na kila ombi.](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Weka metadata ya uidhinishaji iwe wazi kama inavyohitajika, linda njia za zana,
na uthibitishe Host
na Origin katika tabaka linalofaa. Usitumie mshikamano wa muunganisho,/kidakuzi cha kipindi au mpangaji wa instance nzima kubeba mamlaka.
Kwa kutumia zana za Azure zilizoidhinishwa na kiolezo cha miundombinu kilichokaguliwa:

Chagua usajili unaokusudiwa,

1. kikundi cha rasilimali, eneo, mtandao wa faragha,/hifadhi ya picha na bajeti. Kagua mabadiliko yaliyopendekezwa kabla ya kuunda rasilimali.
   Jenga
1. na uchanganue picha kwa ajili ya kiendelezi cha HTTP kilichothibitishwa; rekodi digest yake isiyobadilika, utatuzi wa vitegemezi, toleo la msimbo chanzo na ushahidi wa itifaki./Toa PostgreSQL Flexible Server kwa kutumia muunganisho wa faragha na TLS,
   wezesha toleo lililoidhinishwa la kiendelezi cha pgvector, na tenga utambulisho wa utoaji,
1. uingizaji na muda wa utekelezaji wa kusoma pekee.
   Sanidi utambulisho unaosimamiwa kwa ufikiaji wa Azure OpenAI na marejeleo ya siri kwa
   vitambulisho vingine vyovyote vilivyosalia. Usihifadhi mifuatano ya muunganisho kwenye udhibiti wa msimbo chanzo.
1. Sanidi kisikilizaji cha Container Apps,
   mlango lengwa, sera bayana ya ingress,
1. muda wa kusubiri wa maombi, vikomo vya rasilimali na metadata ya seva ya uidhinishaji./Sambaza kwenye mazingira ya majaribio yenye vizuizi na utekeleze majaribio ya itifaki, tokeni,
   Origin,
1. Host, utenganishaji wa wapangaji, kughairi na hitilafu za vitegemezi.
   Endeleza toleo jipya tu baada ya ukaguzi huo kufaulu; hifadhi picha ya awali na/usanidi
1. kwa ajili ya kurejesha toleo la awali. Ondoa rasilimali za zoezi zisizotumika kwa kutumia utaratibu ulioidhinishwa./Hizi ni kazi zinazoongozwa na mwendeshaji, si amri za utoaji rasilimali zilizotekelezwa wala kiolezo cha miundombinu kilicho tayari kwa uzalishaji.
   Hakuna rasilimali ya Azure wala uwekaji unaotozwa gharama unaoundwa na majaribio ya maabara ya msingi.

Weka kikomo cha upanuzi na upatikanaji
Pima jumla ya idadi ya miunganisho inayowezekana kuwa
idadi ya nakala mara kiwango cha juu cha pool

## ukiacha nafasi ya ziada kwa usimamizi, uhamishaji na uingizaji. Ongeza ukubwa kulingana

na kazi sambamba zilizopimwa, kusubiri kwa pool, muda wa kusubiri na kiwango cha juu cha mtoa huduma, si **idadi ya CPU pekee. Epuka mawimbi ya majaribio ya kurudia baada ya mtoa huduma kuweka kikomo au hifadhidata kushindwa.**,
Washa upatikanaji wa juu wa PostgreSQL unaohitajika na shirika
HA
urejeshaji wa hatua maalum kwa wakati,

dirisha la matengenezo na muda wa kuhifadhi nakala rudufu. Jaribu urejeshaji na kubadilisha mfumo wa kushughulikia hitilafu kwa kutumia (kiwango halisi cha huduma; upatikanaji wa HA hauhakikishi usahihi wa programu.),
Miamala ya programu ya kusoma pekee bado inahitaji sera salama za majaribio ya kurudia na
kughairi.
Fafanua bomba la uwekaji
Tumia CI kusakinisha
na kujaribu programu, kuchanganua usanidi wa SQL, kujenga na kuchanganua

## picha

na kuchapisha kifaa kisichobadilika. Weka uwekaji katika hatua iliyolindwa/yenye idhini bayana ya mazingira, utambulisho wenye wigo mdogo na vigezo vya kurejesha toleo la awali./Usipe siri zilizolindwa kwa kazi zinazoendesha msimbo usioaminika.
Baada ya uwekaji, fuatilia kiwango cha hitilafu za zana, muda wa kusubiri wa p95, kusubiri kwa pool ya hifadhidata,
kudhibitiwa kwa kasi na mtoa huduma, na kunyimwa kwa sababu ya kutengwa kwa hifadhi. Thibitisha tena toleo la itifaki
kwenye ingress halisi; jaribio la ndani la SDK halithibitishi tabia ya lango.

Fanya zoezi
Andika rekodi ya kukubali uwekaji wa mazingira ya majaribio: toleo la msimbo chanzo, digest ya picha, mipangilio ya huduma, mtoaji wa uthibitishaji
hadhira

## wigo, jukumu la hifadhidata, nakala

na vikomo vya miunganisho, majaribio hasi yaliyotekelezwa, ushahidi wa urejeshaji na
mhusika anayewajibika kwa kurejesha toleo la awali. Usieleze uwekaji kuwa uko tayari kwa uzalishaji hadi ukaguzi unaohitajika/ukamilike./Jipime: picha iliyotolewa hutumia stdio na haina
kisikilizaji cha HTTP. Ingress ya umma pekee haiwezi kuibadilisha kuwa seva ya MCP iliyothibitishwa.
Hiari: endesha mwito huo huo kwenye nakala mbili halisi
Endesha mwito huo huo kwenye nakala mbili halisi

dakika 45–60
huanzisha michakato miwili tofauti ya seva nyuma ya proksi ya mzunguko, ikiwa na hifadhi moja inayoshirikiwa. Unaanzisha upya nakala katikati ya mfuatano, unajaribu tena kwa usalama ukitumia ufunguo wa operesheni, unafuatilia ufuatiliaji mmoja wa W3C kwenye nakala zote mbili, na kubadilisha hesabu zilizopimwa kuwa vipengele vya gharama. Kiolezo cha Azure Container Apps ni cha hiari na kina kikomo cha bajeti; ukaguzi unaopimwa hufanyika ndani ya mashine ya ndani.

## Ulichojifunza

[Kuweka kwenye kifurushi, kuhudumia kupitia mtandao, uthibitishaji na shughuli za wingu ni](two-replicas/README.md) (kazi tofauti.)
Iliyotangulia: Muunganisho wa VS Code
Inayofuata: ufuatiliaji
Inayofuata: ufuatiliaji
Inayofuata: ufuatiliaji
Inayofuata: ufuatiliaji

## Inayofuata: ufuatiliaji

Inayofuata: ufuatiliaji
Inayofuata: ufuatiliaji [Iliyotangulia: Muunganisho wa VS Code](../09-VS-Code/README.md) |
[Inayofuata: ufuatiliaji](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
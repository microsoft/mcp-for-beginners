# Panga uwekaji wa MCP unaolindwa na OAuth ukitumia Azure

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps huendesha kontena; Azure API Management (APIM) ndiyo
lango lililo mbele ya endpoint yake ya MCP.

**Hatua ya 5 · Mahiri · Inakadiriwa dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na utoaji wa rasilimali za wingu. Kamilisha kwanza [usalama wa Moduli 02](../../02-Security/README.md),
somo la [OAuth ya ndani](README.md), na [Moduli 09](../../09-CaseStudy/README.md).
APIM ni lango linaloweza kuthibitisha utambulisho na kuelekeza maombi kabla hayajafika
kwenye mfumo wako wa nyuma; haichukui nafasi ya ukaguzi wa uidhinishaji wa mfumo huo.
Ushirikishaji wa rasilimali kati ya asili tofauti (CORS) hudhibiti asili za kivinjari ambazo zinaweza kusoma
majibu; si mbadala wa uidhinishaji.
OpenID Connect (OIDC) ni safu ya utambulisho iliyojengwa juu ya OAuth.

> [!IMPORTANT]
> Kiambatisho hiki ni orodha hakiki ya usanifu wa uwekaji, si Azure
> utaratibu wa uwekaji uliojaribiwa. Onyesho la ndani lisilobadilishwa haliko
> tayari kwa ufikiaji wa umma. Hakuna Container App, sera ya APIM, utambulisho wa nje
> wa mtoa huduma au vitambulisho vya wingu vilivyojaribiwa katika majaribio ya ndani.

## Mambo utakayojifunza

- Tambua rasilimali ya MCP inayopatikana kwa umma na mtoaji wa seva ya uidhinishaji.
- Eleza ukaguzi unaohitajika kwenye lango na mfumo wa nyuma.
- Panga majaribio ya kukubalika kabla ya kusema kuwa usambazaji uko tayari kwa uzalishaji.

## Matoleo lengwa na chanzo kilichojaribiwa

| Kipengele | Lengo |
|---|---|
| Vipimo vya MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Tazama [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.18.0 |
| Node.js ya Inspector | 26.14.0 |

Anza na [usanidi wa ndani na maagizo ya Inspector](README.md). Kwa kweli,
utekelezaji, badala ya mfano wa pili wa usanidi, ndio rejeleo:

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) husajili
  zana ya salamu na orodha za kuruhusu za Host ya loopback/orodha za kuruhusu za Origin.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  hutenganisha vichujio vya seva ya uidhinishaji na seva ya rasilimali, huchapisha
  metadata ya rasilimali iliyolindwa, na huthibitisha mtoaji, hadhira ya rasilimali na upeo.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) hufafanua
  mtoaji wa ndani, rasilimali na mlango.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  hujaribu utoaji wa tokeni za ndani, metadata, simu za MCP zilizothibitishwa na
  hali za kukataa usafirishaji.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  hukagua usanidi wa mteja na hukataa watoaji na hadhira zisizo sahihi za JWT.

Majaribio hayo hayathibitishi kwamba lango huhifadhi tabia ileile.
Zoezi hili halitoi sera ya APIM inayoweza kutumwa.

## Chagua rasilimali ya umma na mtoaji

Mtoa **tokeni** hubainisha seva ya uidhinishaji inayosaini tokeni.
Hadhira **ya rasilimali** hubainisha API ambayo tokeni inaweza kufikia. Kitambulisho cha mteja
hubainisha programu inayoita; si hadhira ya rasilimali ya MCP.

Kwa mfano, zifuatazo ni vishikilia nafasi vya usanifu, si endpoint zilizowekwa:

| Mpangilio | Mfano | Makubaliano yanayohitajika |
|---|---|---|
| Rasilimali ya MCP ya umma | `https://mcp.example.com/mcp` | ya mteja `resource` kigezo, hadhira ya JWT, ukaguzi wa hadhira ya APIM na ukaguzi wa hadhira wa mfumo wa nyuma |
| Mtoaji wa seva ya uidhinishaji | `https://login.example.com/tenant` | Metadata ya mtoa huduma, mtoaji wa JWT, uaminifu wa APIM na uaminifu wa mfumo wa nyuma |
| Ruhusa inayohitajika | `mcp.access` | Ruhusa za tokeni na sheria za uidhinishaji za lango zote mbili na/mfumo wa nyuma |
| Metadata ya rasilimali iliyolindwa | URL ya HTTPS ya umma inayotangazwa na changamoto ya MCP | Sehemu ya metadata `resource` ndiyo rasilimali ya MCP ya umma; `authorization_servers` hutaja mtoaji anayeaminika |

Tumia URI ya rasilimali ya MCP ya umma kama audience hata APIM inapofikia jina tofauti la mpangishaji wa backend ya faragha.
Hakikisha thamani hizi zinafanana badala ya
kudhoofisha uthibitishaji ili kukubali kitambulisho cha mteja au tokeni ya API nyingine isiyohusiana.

Sampuli hutumia grant ya client-credentials ya ndani, sajili ya wateja iliyo kwenye kumbukumbu
na funguo za kusaini zinazozalishwa wakati wa kuanzisha programu. Kubadilisha `DEMO_OAUTH_ISSUER` au
`DEMO_OAUTH_RESOURCE` hubadilisha anwani za onyesho; haiunganishi na mtoa huduma wa nje wa
utambulisho, haihifadhi funguo au kusanidi uaminifu wa mazingira ya uzalishaji.

Kwa matumizi ya uzalishaji, tekeleza na uthibitishe ujumuishaji mahususi wa seva ya uidhinishaji
wenye mzunguko endelevu wa funguo na usimamizi wa vitambulisho kabla ya
kuiweka kwenye matumizi. Wateja wasilianifu wanahitaji mtiririko wa msimbo wa uidhinishaji wa OAuth 2.1 wenye
PKCE, uthibitishaji wa mtoaji wa jibu la uidhinishaji, na masharti ya sasa ya usajili wa mteja,
ukipendelea CIMD badala ya DCR iliyoacha kutumika. Onyesho la ndani la mashine-kwa-mashine
halitekelezi mitiririko hiyo wasilianifu. Fuata
[masharti ya sasa ya uidhinishaji wa MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Andaa mpaka wa programu ya kontena

Tumia programu ya kontena inayojitegemea kwa seva hii maalum ya Java. Kuhosti kontena
hakuongezi wala kuboresha uidhinishaji wa MCP kiotomatiki.

1. Jenga na uthibitishe mradi ndani ya kifaa kwa kutumia [README](README.md), kisha
   jenga [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) katika mazingira yenye Docker. Uendeshaji wa kontena
   haujashughulikiwa na majaribio ya Maven ya ndani.
2. Panga mlango lengwa wa ingress kuwa **8081**, unaolingana na sampuli hii. Chaguo-msingi lake
   `SERVER_ADDRESS=127.0.0.1` haliwezi kufikiwa kupitia usambazaji wa milango ya kontena.
   Kufunga ndani ya kontena kwa kutumia `SERVER_ADDRESS=0.0.0.0` ni muhimu kwa
   ingress lakini hakufanyi programu iwe tayari kutumiwa na umma.
3. Hifadhi kithibitishaji cha kichwa cha SDK. Badilisha orodha zake za kuruhusu za matumizi ya ndani pekee kwa
   thamani za backend zilizokaguliwa na zilizoainishwa wazi/za Host za gateway na Origins za kivinjari zilizoidhinishwa
   kwa topolojia iliyochaguliwa. Usiondoe uthibitishaji au kutumia
   wildcards zisizo na vizuizi ili kufanya uelekezaji ufanye kazi. Amini vichwa vilivyopitishwa pekee kutoka kwa
   gateway unayoidhibiti.
4. Pendelea backend ya faragha inayoweza kufikiwa na APIM, au zuia ingress ya backend kwenye
   mtandao wa gateway uliokusudiwa. Usifanye Container App iweze kufikiwa hadharani
   kwa sababu tu ya kurahisisha usanidi wa gateway.
5. Hitaji HTTPS kwenye mpaka wa umma na uthibitishe vyeti vya TLS vya backend.
   Hifadhi vitambulisho katika siri zinazosimamiwa au Key Vault, si kwenye tabaka za picha,
   amri au faili za msimbo wa chanzo.
6. Tatua masuala ya uhifadhi wa funguo na ujumuishaji wa mtoa huduma kabla ya kuongeza nakala.
   Funguo za kutia saini za kila mchakato katika onyesho ambalo halijabadilishwa si huduma ya utambulisho inayoshirikiwa
   na hubadilika linapoanzishwa upya.

Kwa chaguo zinazotumika za upangishaji na ingress, angalia
[MCP kwenye Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
na [ingress ya Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Sanidi mpaka wa APIM

Tumia APIM kulinda na kuelekeza endpoint iliyopo ya MCP HTTP. Usidhani
kwamba kuwezesha kipengele cha MCP kinachosimamiwa huboresha itifaki ya backend.

**Thibitisha katika mipaka yote miwili.** Sanidi sera inayofaa ya uthibitishaji wa tokeni
ili kukagua sahihi inayoaminika, mtoaji, muda wa kuisha, audience ya MCP ya umma
na ruhusa inayohitajika kabla ya kuelekeza maombi ya zana. Linganisha muundo halisi wa madai ya scope au ruhusa ya programu wa mtoa huduma.
halisi. Washa uthibitishaji wa JWT ya mfumo wa nyuma na
uthibitishaji wa ruhusa hata APIM inapothibitisha ombi hilohilo.

ya APIM `validate-jwt` sera inaweza kutumia ugunduzi wa OpenID Connect wa mtoa huduma
hati ya kutafuta funguo za kusaini. Tumia metadata halisi zinazoungwa mkono na mtoa huduma
na usanidi wa mzunguko wa funguo. Onyesho hili haliwashi ugunduzi wa OIDC:
usidhani `/.well-known/openid-configuration` ipo, wala usichanganye
ugunduzi wa seva ya uidhinishaji na metadata za rasilimali zilizolindwa za MCP.

**Hakikisha ugunduzi unapatikana.** Elekeza metadata ya rasilimali iliyolindwa bila
kuhitaji tokeni ya ufikiaji ambayo wateja wanajaribu kupata. Hifadhi changamoto ya 401
`WWW-Authenticate` na `resource_metadata` URL yake. Changamoto
na metadata lazima ziwe na URL za HTTPS za umma zinazoweza kufikiwa, si anwani za loopback au
anwani za kontena za faragha. Ikiwa APIM itakataa ombi kabla halijafika
kwenye backend, 401 yenyewe ya APIM lazima itoe changamoto ya metadata inayofaa.
Weka ugunduzi wa seva ya uidhinishaji na endpoint za tokeni nje ya
sharti la tokeni ya ufikiaji la njia ya zana ya MCP; endpoint ya tokeni bado inahitaji
uthibitishaji wa mteja wa mtoa huduma wake.

Onyesho la ndani lililounganishwa hutengeneza changamoto yake ya metadata kutoka kwa mtoaji wake wa ndani
kwa sababu majukumu yote mawili yanatumia asili moja. Kutenganisha seva ya uidhinishaji
na rasilimali ya MCP kunahitaji kurekebisha mantiki hiyo na kuijaribu kupitia
lango; kubadilisha sifa za anwani pekee hakutoshi.

**Hifadhi itifaki.** Pitisha POST `/mcp`, mwili wa JSON ukiwemo
kwa kila ombi `_meta`, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name`, na
vichwa vinavyohitajika vya mazungumzo ya maudhui. Hifadhi hitilafu za JSON-RPC na utiririshaji wa
majibu ya POST bila kubadilisha HTML ya kuingia, kuweka maendeleo kwenye akiba hadi
kukamilika, au kuweka muda wa kuisha usiofaa. Usiongeze makubaliano ya kuanzisha,
kichwa cha kipindi au usafirishaji wa GET unaoweza kuendelezwa tena. Usihifadhi kwenye akiba ya pamoja matokeo ya MCP yaliyothibitishwa kwa utambulisho
kati ya wateja.

**Usipitishie tokeni zisizohusiana.** Tokeni ileile ya bearer iliyofungamanishwa na rasilimali ya MCP
inaweza kupita kupitia APIM hadi kwenye backend yake ya MCP, ambako inathibitishwa tena.
Huo ni uelekezaji wa kupitisha kupitia lango kwa rasilimali moja ya kimantiki, si ruhusa ya kukubali
tokeni iliyotolewa kwa API nyingine au kuipitisha kwa huduma ya chini. Pata
sifa za uthibitishaji zilizoidhinishwa kando na kuelekezwa ipasavyo kwa miito ya huduma za chini.
Usiwahi kuzima uthibitishaji wa backend au kubadilisha ukaguzi wa hadhira ili kufanya tokeni
ikubalike.

Angalia [kulinda ufikiaji wa MCP katika APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
na [marejeleo ya sera ya validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Orodha ya ukaguzi wa kukubali usambazaji

Endesha ukaguzi huu dhidi ya lango la umma na urekodi amri halisi
na matokeo kabla ya kueleza kuwa upelekaji unafanya kazi:

- Kutokuwepo kwa tokeni husababisha jibu la 401 lenye metadata ya rasilimali iliyolindwa inayoweza kufikiwa
  ya changamoto; metadata hutambua rasilimali ya umma na mtoaji anayeaminika.
- Mtoaji asiye sahihi, hadhira isiyo sahihi, ruhusa zisizofaa, tokeni zilizoisha muda wake na saini zisizo sahihi
  hukatalwa na APIM na backend. Hakuna njia mbadala inayoruka ukaguzi.
- Mteja aliyeidhinishwa wa itifaki ya sasa hutambua seva, huorodhesha na kuita
  `hello`, na hupokea salamu inayotarajiwa kupitia APIM.
- Majibu ghafi huhifadhi `resultType`; matoleo yasiyotumika hukataliwa;
  Origin/Ulinzi wa Host na tabia ya POST pekee hubaki kufanya kazi.
- Utiririshaji, pale unapotumika, huhifadhi maendeleo na kukamilika. Uhifadhi wa akiba wa lango,
  CORS, sera za hitilafu na muda wa kuisha havibadilishi mkataba wa MCP.
- Majaribio ya kuwasha upya, kuzungusha funguo za kusaini na nakala za replica huhifadhi tabia inayokusudiwa ya
  uidhinishaji bila kufichua tokeni kwenye kumbukumbu za logi.

Matokeo ya Java ya ndani na Inspector yanatumika kwa sampuli ya ndani pekee; hayatoi
uthibitisho wa tabia ya uwekaji wa Azure. Thibitisha rasilimali za Azure, uelekezaji, sera,
uaminifu wa mtoa huduma na gharama za uwekaji kwa kulinganisha na uwekaji wako uliosanidiwa.

## Ukaguzi na hatua inayofuata

Ikiwa lango linathibitisha tokeni, je, mfumo wa nyuma unaweza kuruka ukaguzi wake wa hadhira na
ukaguzi wa ruhusa? Hapana. Tekeleza na uthibitishe uidhinishaji katika mipaka yote miwili.
Kiambatisho hiki ni zoezi la usanifu, si mwongozo wa utekelezaji. Rudi kwenye
[orodha ya mada za kina](../README.md) ili kuchagua mada nyingine ya Hatua ya 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
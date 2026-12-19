# Linda programu ya juu ya MCP kwa usalama

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Mifano ya Python hutumia **3.13.17** na `mcp` **2.3.0**. Sampuli ya Java iliyolindwa
hutumia Java **25.0.5.1+2**, Spring AI **2.1.0**, na MCP Java SDK **2.2.0**.
Tazama [matoleo yaliyobainishwa ya Python](../../../../05-AdvancedTopics/requirements.txt) na
[sampuli ya OAuth](../mcp-oauth2-demo/README.md) kwa usanidi kamili.

**Hatua ya 5 · Ya Juu · Muda unaokadiriwa dakika 60–120**, bila kujumuisha usanidi, upakuaji,
na utoaji wa huduma za wingu. Kamilisha kwanza [usalama wa Moduli 02](../../02-Security/README.md),
[uthibitishaji rahisi](../../03-GettingStarted/11-simple-auth/README.md),
na [OAuth](../mcp-oauth2-demo/README.md) na
[Entra ID](../mcp-security-entra/README.md) masomo katika Hatua ya 3.

Uamuzi wa uidhinishaji huamua kama mteja aliyethibitishwa anaweza kutekeleza
operesheni. Ridhaa hurekodi ruhusa kutoka kwa mtu; haichukui nafasi ya
ukaguzi wa uidhinishaji wa upande wa seva. Ughushi wa ombi la upande wa seva (SSRF) hutokea
wakati mshambuliaji anapoifanya seva kupata anwani ya mtandao isiyokusudiwa.
Ughushi wa ombi la tovuti tofauti (CSRF) hudanganya kivinjari kutuma ombi lisilotakiwa
kwa kutumia vitambulisho vilivyopo vya mtumiaji.
Ombi linalohusisha safari nyingi za kwenda na kurudi (MRTR) huruhusu seva kuomba ingizo kabla mteja
hajaribu tena operesheni kwa jibu.

## Malengo ya kujifunza

- Tenganisha uthibitishaji, uidhinishaji, ridhaa na usalama wa modeli.
- Tumia mahitaji ya sasa ya ugunduzi wa OAuth na tokeni zinazofungamanishwa na rasilimali.
- Zuia tabia ya naibu aliyechanganyikiwa, upitishaji wa tokeni, SSRF na matumizi mabaya ya handle.
- Weka mipaka kwa utekelezaji wa zana na uchukulie maagizo yaliyopatikana kama data isiyoaminika.
- Panga ufuatiliaji wa kiutendaji na vidhibiti vya mnyororo wa ugavi bila kutia chumvi kuhusu kiwango cha ufunikaji.

## Tambua mipaka ya uaminifu

MCP host ina vipengele vya mteja vinavyowasiliana na seva. Modeli inaweza
kupendekeza mwito wa zana, lakini host na seva hubaki kuwajibika kwa sera.
Maelezo ya zana, vidokezo na ufafanuzi wa matokeo si uidhinishaji.
Thibitisha utambulisho wa anayeita, kagua ruhusa za operesheni, thibitisha uhalali wa
hoja zake, pata ridhaa inayohitajika, kisha tu utekeleze.

Kwa stdio, mwenyeji huanzisha mchakato wa ndani na hutoa vitambulisho vya uthibitishaji kupitia
mazingira yake au utaratibu wake wa siri. Mitiririko ya OAuth ya HTTP si utaratibu wa stdio
wa uthibitishaji. Mchakato wa ndani bado unahitaji kutengwa kwa mfumo wa faili,
upendeleo wa kiwango cha chini, na usanidi wa uzinduzi uliokaguliwa.

## Orodha hakiki ya uidhinishaji wa HTTP

Tumia kwa kufuata kanuni
[vipimo vya uidhinishaji](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
pamoja na
[mbinu bora za usalama](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Mpaka | Tabia ya lazima ya utekelezaji |
| --- | --- |
| Ugunduzi wa rasilimali | Metadata ya RFC 9728 na changamoto ya 401 ya umma |
| Ugunduzi wa mtoaji | Thibitisha RFC 8414/metadata ya mtoaji wa OpenID Connect |
| Mtiririko wa kivinjari | PKCE S256, state, na URI za kuelekeza upya zilizosajiliwa sawasawa |
| Kulenga tokeni | RFC 8707 `resource` kwa rasilimali ya MCP iliyoidhinishwa |
| Jibu la uidhinishaji | Funga kwa mtoaji anayetazamiwa; thibitisha iliyopo `iss` |
| Iliyotangazwa `iss` usaidizi | Kataa isiyokuwepo `iss` wakati usaidizi umetangazwa |
| Uthibitishaji wa tokeni | Sahihi, mtoaji, hadhira, muda wa kuisha, scopes au majukumu |
| Uhifadhi wa kitambulisho | Tenga vitambulisho kulingana na mtoaji wa seva ya uidhinishaji |
| Usajili wa mteja | CIMD au usajili wa awali; DCR imepitwa na wakati |

Tumia mtiririko wa msimbo wa uidhinishaji wenye PKCE S256 kwa wateja shirikishi. Tuma
RFC 8707 `resource` katika maombi ya uidhinishaji na ya tokeni yote mawili. Rekodi
mtoaji anayetarajiwa pamoja na muamala wa PKCE na ulinganishe jibu lolote lililopo
`iss` kwa kulinganisha mfuatano halisi kabla ya kukomboa msimbo. Ikiwa metadata itaweka
`authorization_response_iss_parameter_supported: true`, kataa kutokuwepo kwa
`iss` pia. Thibitisha tokeni na ruhusa mahususi kwa operesheni katika kila
ombi la rasilimali, si wakati wa ugunduzi pekee.

Pendelea Hati za Metadata za Kitambulisho cha Mteja (CIMD) ikiwa zinaungwa mkono, au
usajili wa mapema. Usitumie tena vitambulisho vya mteja baada ya mabadiliko ya mtoa huduma.

CIMD haifanyi metadata za HTTPS za kiholela kuwa salama. Weka kikomo kwa ukubwa wa data inayopakuliwa na muda wa kupakua,
thibitisha uelekezaji upya, tatua anwani za lengwa na uzithibitishe tena, na zuia
anwani za faragha, loopback, link-local, na lengwa za metadata ya wingu isipokuwa
zimeidhinishwa na sera tofauti ya maendeleo ya ndani. Tumia vidhibiti vilevile vya SSRF
kwa metadata ya rasilimali, metadata ya mtoaji, na upakuaji wa URL unaoanzishwa na zana.

Wateja wa umma hawawezi kuhifadhi siri ya mteja. Wateja wa siri lazima walinde
vitambulisho vyao, ikiwezekana kupitia utambulisho unaodhibitiwa au hifadhi salama ya
vitambulisho. Usitumie uwezo wa modeli kurudia siri kama uthibitishaji.

## Hakuna upitishaji wa token

Seva ya MCP lazima ikatae tokeni ambazo hazikutolewa kwa hadhira ya rasilimali yake yenyewe.
Usikubali tokeni iliyokusudiwa kwa Microsoft Graph au Foundry na kuipeleka mbele
bila kuibadilisha. Pata hati tofauti ya uthibitishaji ya mfumo wa chini kupitia ubadilishanaji ulioidhinishwa
waziwazi, mtiririko uliokasimiwa, au utambulisho wa mzigo wa kazi. Tekeleza uidhinishaji wa operesheni ya MCP na uidhinishaji wa API ya mfumo wa chini.
Uidhinishaji wa API ya mfumo wa chini.

Unapotenda kama proksi ya OAuth, pata **idhini kwa kila mteja kabla ya** kuanzisha
mtiririko wa upande wa juu. Funga idhini kwa mtumiaji, kitambulisho cha mteja, scopes na URI kamili ya
kuelekeza upya. Kuki iliyopo ya idhini ya mtoa huduma wa upande wa juu haiidhinishi
mteja mpya wa MCP aliyesajiliwa. Tumia ulinzi wa CSRF, hali ya matumizi ya mara moja, vidakuzi salama
na vidhibiti vya kuzuia kuwekwa kwenye fremu kwa idhini ya kivinjari.

## Kutokuwa na hali hakumaanishi kutokuwa na ruhusa

Hakuna sesheni ya itifaki wala mchakato wa kuanzisha mawasiliano katika kiini cha sasa.
Kila ombi hubeba toleo na uwezo katika `_meta`; uelekezaji wa HTTP hutumia
`Mcp-Method` na `Mcp-Name` panapohitajika. Sehemu hizi ni metadata zisizoaminika,
si utambulisho. Usiwahi kutoa idhini kwa kutegemea jina la mteja, ID ya muunganisho, au iliyokumbukwa
sesheni.

Huu [mfano wa muktadha](../../../../05-AdvancedTopics/samples/advanced_server.py) unaonyesha waziwazi
vishikio vilivyotolewa na seva, vyenye muda wa kuisha, ubatilishaji na ukaguzi wa mmiliki. Ufungamanisho wake na mtumiaji wa OS
unahusu stdio ya ndani pekee. Seva ya mbali lazima iunganishe vishikio na
mtambulisho uliothibitishwa na iidhinishe upya kila matumizi kwa kutumia hifadhi ya pamoja. Kukisia
kuwa vigumu pekee si idhini.

MRTR `requestState` inadhibitiwa na mshambulizi inaporejeshwa na mteja.
Linda hali inayoathiri mantiki ya biashara kwa kuifunga kwa uadilifu, mhusika mkuu, operesheni,
kigezo na muda wa kuisha. Tekeleza upande wa seva udhibiti wa matumizi mara moja tu kwa
vitendo vya mara moja. Usichukulie uombaji wa fomu kuwa mbadala wa
uthibitishaji au idhini ya athari ya upande.

## Vidhibiti vya usafiri wa ndani

Hii [seva ya majaribio ya HTTP](../../../../05-AdvancedTopics/samples/http_server.py) husikiliza kwenye `127.0.0.1`
na kuwezesha orodha za kuruhusu Host na Origin zilizoainishwa wazi. Hufichua hesabu pekee
na **si** mwisho salama wa huduma ya uzalishaji. Ukaguzi wa Loopback na Origin
hupunguza hatari ya kufungwa upya kwa DNS; hauchukui nafasi ya uthibitishaji.

Tumia [salamu ya OAuth](../mcp-oauth2-demo/README.md) kwa mtiririko wa ndani uliolindwa wa
mashine-kwa-mashine. Majaribio yake hukagua utoaji halisi wa tokeni, kukataliwa kwa
rasilimali isiyo sahihi, ukaguzi wa mtoaji na hadhira, na miito ya zana za SDK rasmi.
Si seva ya uidhinishaji ya uzalishaji wala utekelezaji wa kuingia kupitia kivinjari.

## Usalama wa modeli na zana

Chukulia vijisehemu vya utafutaji, nyaraka, matokeo ya zana na hoja za wakala kama
data isiyoaminika. Tenganisha maagizo, hifadhi chanzo, ruhusu tu
zana na maeneo lengwa yaliyoidhinishwa, na uhitaji idhini ya wazi kwa vitendo nyeti.
Weka mipaka ya ukubwa wa ingizo, ukubwa wa matokeo, idadi ya kazi zinazotekelezwa kwa wakati mmoja, muda wa utekelezaji na gharama ya mtoa huduma.
Tumia utenganishaji wa michakato/kontena kwa mizigo ya kazi inayoweza kutekelezwa; usitoe
ganda la amri lisilo na vizuizi au zana ya kuandika faili kama mfano kwa wanaoanza.

Microsoft Prompt Shields na Azure AI Content Safety zinaweza kuongeza viashiria vya
utambuzi; si uthibitisho dhidi ya uingizaji wa prompt au mpaka wa uidhinishaji
mahitaji ya matokeo chanya ya uongo, matokeo hasi ya uongo, hitilafu za huduma na uhifadhi wa data
kabla ya kuviwasha. Hakuna muunganisho hai wa Content Safety unao
daiwa hapa.

## Ufuatiliaji na mnyororo wa ugavi

Andika kumbukumbu za stdio kwenye stderr na utumie OpenTelemetry au telemetry iliyoidhinishwa ya
pipeline ya deployments. Ficha tokeni, funguo za API katika query-string, taarifa binafsi
na maudhui, pamoja na vighairi ghafi vya watoa huduma. Rekodi majina ya shughuli, misimbo ya hali salama
muda, vitambulishi vya uhusiano, na maamuzi ya sera. Zuia
ufikiaji wa telemetry na uweke muda wa kuhifadhi kwa uangalifu.

Funga matoleo ya vitegemezi, kagua matoleo ya upstream, endesha uchanganuzi wa vitegemezi asilia,
na uhifadhi faili za lock zilizojaribiwa pale mfumo wa ikolojia unapozitumia. Jaribio la kitengo linalofaulu
halithibitishi kiwango cha uchanganuzi wa vitegemezi. Kagua matokeo ya usalama yaliyoripotiwa
kupitia mchakato wa usalama wa faragha wa hazina.

## Mazoezi na ushahidi

Kutoka `05-AdvancedTopics`, endesha:

```powershell
python -m pytest tests -q
```

Kagua majaribio mahususi ya vishikizo vya wamiliki wasio sahihi/na vilivyoisha muda wake, Host isiyo sahihi na
Origin, hitilafu za toleo la itifaki, hitilafu za watoa huduma, na idhini ya wazi ya Foundry.
Endesha majaribio tofauti ya sampuli ya Java kutoka kwenye saraka yake kama ilivyoelezwa.
Hizi ni ukaguzi wa tabia, si jaribio la kupenya wala idhini ya usalama.
Ukaguzi huu haujaribu Entra ya moja kwa moja, OAuth ya nje, uwekaji wa Azure, au
miito ya huduma za usalama; hizo zinahitaji rasilimali na hati tambulishi zilizosanidiwa.

## Kagua na ufanye muhtasari

Je, tokeni ya OAuth ya API nyingine inatosha kuita rasilimali hii ya MCP? Hapana.
Thibitisha hadhira iliyokusudiwa ya tokeni na ruhusa ya kila operesheni.
Metadata ya ugunduzi na handle iliyotolewa na mteja si uthibitisho wa utambulisho.

## Nini kinachofuata

**Iliyotangulia:** [upanuzi](../mcp-scaling/README.md) ·
**Inayofuata:** [utafutaji wa wavuti](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
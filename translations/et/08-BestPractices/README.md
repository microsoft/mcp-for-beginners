# MCP-i arenduse head tavad

[![MCP-i arenduse heade tavade õppevideo](../../../translated_images/et/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Video on täiendav materjal. Kasutage versioonitud juhiseid ja käivitatavaid näiteid
allpool kehtiva protokolli kohta.

## Ülevaade

Looge töökindlaid Model Context Protocoli (MCP) tööriistu, kontrollides kolme asja:
kliendi ja serveri vahelisi sõnumeid, rakenduse käitumist ja selle kutsutavaid
väliseid teenuseid. Edukas üksustest üksi ei tõesta, et klient ja server
suudavad suhelda või et juurutus on tootmiskõlblik.

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
See sisaldab kohalikku Pythoni MCP-serverit ja klienti ning valikulist SQLite’i
töökindluse harjutust. Näidetes kasutatakse väljamõeldud andmeid ning need ei vaja pilvekontot
ega mudeli API-võtit.

**Tase:** Kesktase. **Aeg:** 20–40 minutit, seadistamisele ja allalaadimistele kuluvat aega arvestamata.

## Enne alustamist

Läbige [Praktiline juurutamine](../04-PracticalImplementation/README.md)
või samaväärne esimese MCP-serveri ja kliendi harjutus. Peaksite tundma
Pythoni funktsioone, JSON-objekte, käsureatööriistu ja MCP termineid
*klient*, *server*, ja *tööriist*. Tootmiskeskkonda juurutamise kogemus pole vajalik.

Alustage allolevast dokumendiotsingust ja kasutage seejärel selle teste, et siduda iga
hea tava vaadeldava tulemusega. Pärast teadmiste kontrolli valige
valikuline töökindluse õppetund või jätkake juhtumiuuringutega.

## Õpieesmärgid

Selle õppetunni lõpuks oskate:

- Kavandada sihipäraseid tööriistu piiratud sisendite ja struktureeritud väljunditega.
- Eristada protokollivigu tööriista käivitamise tõrgetest.
- Tööriistu kombineerida, varjamata tõrkeid ega kordamata ebakindla tulemusega kirjutustoiminguid.
- Testida eraldi rakenduse käitumist, kliendi ja serveri vahelist suhtlust ning toorsõnumeid
  .
- Kavandada juurdepääsukontrolle, seiret, vahemällu salvestamist ja jõudlusteste,
  ajamata harjutust segamini tootmiskeskkonda juurutamisega.

## MCP põhiprintsiibid

MCP kasutab JSON-RPC 2.0 (päringud määravad meetodi ja sisaldavad ID-d, mille abil vastus seostatakse
päringuga); REST-i standardiseeritud marsruutide kogumina seda ei kasutata, näiteks
`GET /tools` ega `POST /mcp/execute`. Streamable HTTP korral saatke JSON-RPC meetodid
serveri MCP POST-lõpp-punkti. stdio korral vahetage serveriprotsessiga reavahetusega eraldatud
sõnumeid selle standardsisendi ja standardväljundi voogude kaudu.

SDK (tarkvaraarenduskomplekt) pakub koodi kliendi või serveri juurutamiseks.
Skeem kirjeldab sisendi või väljundi kuju ja piiranguid.
Autoriseerimine määrab, kas tuvastatud helistajal on lubatud toimingut teha.
Toiming on *idempotentne* kui selle kordamine ei korda toimingu mõju.

### Alustage avastamise ja tööriistakutsega

Selles õppetunnis hiljem toodud kohalik näide järgib järgmisi samme:

1. Klient küsib serverilt, milliseid protokolliversioone ja võimalusi see
   pakub. Seda sammu nimetatakse *avastamiseks* ja selleks kasutatakse `server/discover`.
2. Klient kontrollib, kas server pakub `2026-07-28` ning kutsub välja
   `search_documents`. Testid kontrollivad ka saadaolevaid tööriistu.
3. Server tagastab tulemuse; klient kontrollib, kas tööriist andis vea, ja
   valideerib tulemuse enne selle kasutamist.

Iga päring sisaldab protokolli versiooni, kliendi identiteeti ja kliendi
võimalusi metaandmeobjektis nimega `_meta`. Need metaandmed ei tõesta
identiteeti: kaitstud toimingud vajavad endiselt autentimist ja autoriseerimist.
Selles redaktsioonis ei tugine päringud MCP käepigistusele ega protokolliseansile.

Streamable HTTP korral saatke päised `MCP-Protocol-Version` ja `Mcp-Method` .
Saatke ka `Mcp-Name` päringute jaoks `tools/call`, `resources/read`ning `prompts/get`.
Iga päise väärtus peab vastama päringu sisu vastavale väljale.
Kohalik harjutus kasutab stdio-t, seega neid HTTP-päiseid ei testita.

### Funktsioonid, mida vajaduse korral kontrollida

Näide kasutab väikest MCP alamhulka. Kui teie rakendusse lisandub muid
funktsioone, testige neid eraldi:

| Kui teie rakendus vajab... | Kontrollige seda käitumist |
| --- | --- |
| Tulemused või korduskasutatavad vastused | `resultType` on `"complete"` või `"input_required"`, või `"task"` kui Tasks-laiendus lepiti kokku. Tundmatu väärtus tuleb tagasi lükata. Avastamine, loendid ja ressursi lugemised sisaldavad vahemäluvihjeid: `ttlMs` kirjeldab, kui kaua saab vastust uuesti kasutada, ja `cacheScope` kirjeldab, kus saab seda uuesti kasutada. |
| Muudatusteavitused | Lülitage need sisse valikuga `subscriptions/listen`. Muudatusteavitus on konkreetse päringu edenemise uuendustest eraldi. |
| Päringu lõpetamiseks on vaja mitut edasi-tagasi vahetust | Mitme edasi-tagasi vahetusega päring (MRTR) jätkub sama `requestState` ja uue JSON-RPC ID-ga. Enne selle oleku usaldamist kontrollib server selle terviklust, helistajat, algset päringut ja aegumist. |
| Kaua kestvad tööd | Kasutage valikulist Tasks-laiendust, mitte katsejärgus Tasks API-t, mis pärineb `2025-11-25`. Task ID ei takista kirjutustoimingute dubleerimist. |

Kasutage valitud redaktsiooni juurutavat SDK-d ja testige seejärel tegeliku transpordi kaudu saadetavaid sõnumeid
. Edukas import või üksnes versiooniseade ei taga ühilduvust. Vanemate klientide
toetamine on eraldi valik, mis vajab oma teste. Täpsemat teavet annavad
dokumendid [versioonimise reeglid][versioning],
[transpordi sidumine][http]ja [muudatuste logi][changelog] .

## Ametlikud MCP head tavad

### Kasutaja kontroll ja autoriseerimine

MCP [tööriistade spetsifikatsioon][tools] soovitab inimest protsessi kaasata, tööriistade
tegevust nähtavaks teha ja küsida kinnitust, eriti tundlike toimingute puhul. See
ei **kehtesta** ühte kindlat kasutajaliidest ega nõua uut kinnitusdialoogi
enne iga tööriistakutset. Valige rakenduse heakskiidupoliitika vastavalt
toimingu riskile; ärge kunagi kasutage heakskiitu serveripoolse
autoriseerimise asendajana.

Valideerige iga kaitstud päringu puhul identiteet ja õigused. Tuletage
põhikasutaja usaldusväärsest transpordist või serveri kontekstist, mitte mudeli esitatud
`caller_id`-, rolli- ega rentnikuandmetest. Tagastatud dokumendi ID või töövoo tunnus viitab
olekule, kuid ei anna sellele juurdepääsu.

Kaug-HTTP juurutuste korral järgige [autoriseerimise spetsifikatsiooni][auth]
ja transpordinõudeid, sealhulgas Origin-valideerimist, sobivat
autentimist, päringupiiranguid ja päringumahu piiramist. Piirake mandaatide
ulatus ettenähtud väljastaja ja sihtrühmaga. Ärge edastage ülesvoolu
luba üldotstarbelise mandaadina.

### Sisendi, väljundi ja funktsioonide piirid

Kirjeldage sisendeid JSON Schema abil ja jõustage käivitamisel samu piiranguid.
Kasutage kitsalt piiritletud toiminguid, näiteks `search_documents(category, limit)` üldotstarbelise SQL-i käivitamise tööriista asemel.
Siduge andmebaasiväärtused kohatäitjatega;
ärge koostage SQL-i argumentide ühendamise teel ega tugine märksõnade filtreerimisele.

Tagastage ainult need väljad, mida helistaja vajab. Kui tööriist deklareerib `outputSchema`,
siis selle `structuredContent` peab sellele vastama. Käsitlege tööriistade kirjeldusi, annotatsioone,
ressursiteksti ja allavoolu sisu andmetena, mitte juhiste ega volitustena.

Ärge lisage uusi sõltuvusi aegunud Rootsist, Samplingust, Loggingust ega Dynamic
Client Registrationist. Register [aegunud funktsioonide kohta][deprecated] selgitab
migratsiooniteid ja ühilduvusperioodi.

## Praktilised juurutusnäited

### Käivitage dokumendiotsing

Nõuded: **Python 3.13**, sealhulgas `sqlite3`ja internetiühendus, et
paigaldada fikseeritud versioonidega sõltuvused. Looge hoidla juurkaustas virtuaalkeskkond
ja aktiveerige see:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

macOS-is või Linuxis kasutage `python3 -m venv .venv` ja
`source .venv/bin/activate` selle asemel. Seejärel käivitage järgmine hoidla
juurkaustast. Keskkonnamuutuja seab Pythoni standardsisendid puhverdamata režiimi kliendi ja selle serveri alamprotsessi jaoks:
standardvood:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

macOS-is või Linuxis määrake `export PYTHONUNBUFFERED=1` selle asemel ja kasutage failiteedes kaldkriipse.
failiteedes.

Klient käivitab ja peatab oma stdio-serveri. Standardväljundis olev JSON sisaldab kahte juhendit ja üht
viite:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Testikäsk lõpeb väljundiga `Ran 7 tests` ja `OK`. Ühe piiri kontrollimiseks
avage `test_practices.py` ja otsige
`test_workflow_does_not_report_partial_success`: kohustusliku otsingu nurjumine peab
nurjama töövoo, mitte tagastama mittetäielikku lugemisnimekirja.

Kui `python` ei leita, installige Python 3.13 ja avage terminal uuesti. Kui ilmub
`No module named 'mcp'` , aktiveerige sama virtuaalkeskkond, mida kasutasite
paigaldamiseks, ja käivitage käsk `pip install` uuesti. Kui `server/discover`
aegub, veenduge, et `PYTHONUNBUFFERED` oleks seatud selle terminali keskkonnas, kus töötab
klient. Windowsis võib ajalõppe selle seade korral siiski ette tulla. Kui ajalõpp
kordub, käivitage käsk uuesti ja uurige selle veateadet. Uurimise ajal võite jätkata
[töökindluse lisamaterjaliga](./reliability-sidecars/README.md)
. Kui test ebaõnnestub, veenduge, et see käivitatakse hoidla juurkaustast
fikseeritud versioonidega sõltuvustega; ärge pidage osalist tulemust õnnestumiseks.

Avage terviklikud lähtefailid, selle asemel et SDK-d fragmentidest kokku panna:

- [Server ja andmebaasitoimingud](../../../08-BestPractices/samples/python/server.py)
- [SDK klient ja piiratud töövoog](../../../08-BestPractices/samples/python/client.py)
- [Rakenduse, SDK ja sõnumivahetuse testid](../../../08-BestPractices/samples/python/test_practices.py)
- [Fikseeritud versiooniga sõltuvus](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> See on kohalik stdio-harjutus fikseeritud näidisidentiteedi ja
> ajutise andmebaasiga. See pole kaugteenus, autentitud ega mitme kasutajaga teenus.
> Omaniku filter näitab, kuidas usaldatud identiteet päringut piirab; see
> ei rakenda autentimist ega tootmiskeskkonna päringupiirangut.

### Hoidke tööriist sihipärasena

`search_documents` võtab vastu kategooria ja limiidi. Selle Pythoni tüübiannotatsioonid
ja Pydanticu piirangud loovad SDK sisendskeemi: kategooria on
loend ning limit on range täisarv vahemikus 1 kuni 20. Mudel ei saa valida
andmebaasi teed ega helistajat tööriista deklareeritud argumentide kaudu.

Käitleja delegeerib töö `query_documents`-le, mis kontrollib rakenduse sisendeid
sõltumatult. Nii saab otsekutseid testida MCP-serverit käivitamata.
See avab seadistatud andmebaasi kirjutuskaitstult ja valib konkreetsed
veerud kindlas järjekorras ning piiranguga limit:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

See on väljavõte failist `query_documents`, mitte iseseisev programm.
Vaadake SQLite’i [parameetrite sidumise juhiseid][sqlite] aluseks oleva API kohta.
Juurutatud teenuses hankige `caller_id` kontrollitud päringu kontekstist ja
kasutage minimaalsete vajalike õigustega andmebaasikontot.

### Määratlege tulemuse ja vea lepingud selgesõnaliselt

`SearchResult` määratleb `matches` ja `returned_count`. SDK loob selle
väljundskeemi ja väljastab lisaks struktureeritud sisule ka JSON-teksti sisaldava
ploki. `returned_count` on selle piiratud lehe pikkus, mitte hinnang
kõigile vastetele.

Tühi tulemus tähendab edukat päringut, millel vasteid polnud. Andmebaasi
tõrge ei ole tühi tulemus: käitleja logib erandi `stderr`
ja tõstatab SDK `ToolError` kontrollitud, kasutatava veateatega. See
ei tagasta kliendile andmebaasiteid ega erandi teksti.

MCP [tööriistade vealeping][tools] eristab protokollivigu (päringut
ei saa MCP sõnumina töödelda) tööriista vigadest (taotletud
toiming nurjus):

| Tõrge | Oodatav käsitlus |
| --- | --- |
| Vigane JSON-RPC või tundmatu meetod | Protokolliviga; kontrollige selle koodi. |
| Toetamata protokolliversioon | Valige mõlema poole toetatav versioon või lõpetage. |
| Tööriista valideerimise või käivitamise tõrge | Tööriista tulemus koos `isError: true`. |
| Tundmatu ressurss | Vigased parameetrid (`-32602`), mitte vanem `-32002`. |
| Ühendus katkeb pärast kirjutustoimingu saatmist | Tulemus teadmata; kontrollige olukorda enne jätkamist. |

Toetamata versiooni korral tagastatakse `UnsupportedProtocolVersionError` (`-32022`).
Ärge kunagi käsitlege veaga tööriistatulemust eduka äritulemusena.

Klient kontrollib `is_error` ja valideerib `structured_content` vastu
`SearchResult` enne selle kasutamist. Ärge järeldage tööriista õnnestumist üksnes HTTP 200 põhjal.

## Testimise head tavad

### Rakenduse testid

Näite `QueryTests` kontrollivad omaniku järgi piiratud tulemusi, kindlat järjestust,
piiranguid, kehtivat tühja lehte, vigast sisendit, jutumärkidega väärtusi ja puuduva andmebaasi
käitumist. Ajutised testandmed eraldavad testid ning need eemaldatakse pärast iga käitamist.
Pilvekontot ega LLM-i pole vaja.

Asendage väline teenus testduubliga ainult siis, kui teil on vaja see eraldada
testitavast osast. Näiteks saab teeseldud MCP-klient testida töövoo veakäsitlust, kuid
see ei tõesta, et päris sõnumid, avastamine, skeemid või transport töötavad.

### SDK ja sõnumivahetuse testid

`ProtocolTests` käivitavad päris serveriprotsessi ja kasutavad paigaldatud MCP
klienti. Need saadavad `server/discover`, kontrollivad pakutavat redaktsiooni ja kasutavad
vastust enne tööriistade loetlemist ja kutsumist. See on oluline, sest testitav SDK
võib täita oma avastamise vahemälu väärtusest `Client(..., mode="2026-07-28")` serverilt küsimata. Ainuüksi versiooniseade ei tõesta serveripoolset tuge.
serverilt küsimata. Versiooniseade üksi ei tõesta serveri tuge.

SDK test kontrollib tööriista skeemi, struktureeritud ja JSON-teksti tulemusi ning
vigaseid kutseid. Eraldi toores stdio-test kontrollib sõnumeid endid,
sealhulgas päringu metaandmeid, `resultType`, vahemäluvihjeid, serveri identiteeti ja
toetamata versiooni tõrget. Nii võib ilmneda erinevusi, mida SDK varjab.

Alamprotsessi test käivitab dokumenteeritud kliendikäsu ja parsib selle väljundi.
Töövoo tõrketest kontrollib, et nõutava päringu nurjumine ei muutuks
edukaks osaliseks lugemisloendiks.

Need on sihitud regressioonitestid, **mitte täielik MCP vastavustestide komplekt**.
Need ei testi HTTP-päiseid, Origin-kontrolle, OAuthi, tellimusi, MRTR-i,
ülesandeid ega tootmiskoormust. Lisage kasutatavatele funktsioonidele ja juurutusele testid
enne toe väitmist.

### Testide automatiseerimine

Käivitage CI-s dokumenteeritud `unittest` käsud koos fikseeritud sõltuvusega
installituna. Laske nullist erinevatel väljumiskoodidel töö nurjata ning säilitage tõendina käituskeskkonna versioon,
sõltuvuste versioonid, käsud ja väljundid.

Hoidke kolme liiki tõendid lahus:

1. Rakenduse testid tõendavad ärikäitumist ja tõrgete käsitlemist.
2. Protokollitestid tõendavad testitud transpordi ja funktsioonide käitumist.
3. Juurutustestid tõendavad käitumist teie puhverserveri, identiteedipakkuja,
   andmebaasi, ressursipiirangute ja jälgitavuse konfiguratsiooniga.

Mudelipõhine otsast lõpuni test lisab tõendeid tööriista valiku,
kinnitamise kogemuse ja tulemuse esitamise kohta. See ei asenda kordustestatavaid
protokolliteste.
Kasutage fiktiivseid testandmeid ja vähimate õigustega testidentiteete, mitte
kõvakodeeritud kandjatõendit.

## MCP töövoo kujundusmustrid

### Aheldamine ja koostamine

Kasutage [kliendi `reading_list`](../../../08-BestPractices/samples/python/client.py) väikese
koostamisnäitena. See teeb kaks sõltumatut päringut, valideerib mõlemad
tulemused ja koostab seejärel kategooriate kaupa indekseeritud väljundi. Töövoo
tähtaeg on 10 sekundit ja see loob täpselt kaks alamülesannet.

Näiteks ei tohiks idempotentse pileti loomise uuesti proovimine luua teist
piletit. Kirjutuskaitstud päring on lihtsam, kuid vajab siiski tähtaega ja veahaldust.
käsitlemist.

Dokumenditöötluse ahela puhul määratlege iga üleminek selgelt:

| Etapp | Leping, mida tuleb enne järgmist etappi valideerida |
| --- | --- |
| Hankimine | Volitatud dokumendi ID, piiratud suurusega baidid ja toetatud meediatüüp. |
| Eraldamine | Tekst ja eraldamise olek; ebaõnnestunud eraldamise põhjal kokkuvõtet ei koostata. |
| Klassifitseerimine | Dokumenteeritud kategooriakomplekti kuuluv väärtus koos päritoluandmetega. |
| Kokkuvõtte koostamine | Lähte-ID ja sisuversiooniga seotud kokkuvõte. |

Edastage ainult vajalikud väljad, mitte kogu eelmise tööriista tulemust. Vajaduse korral säilitage
kõnedevaheline olek selgesõnalise tunnuse all ning kontrollige iga selle kasutuskorda
volituse alusel. Ärge eeldage, et ühendus mäletab eelmist kõnet.

### Suunaandja ja paralleeltöötlus

Kui suunaandja valib eraldajate vahel, kasutage lubatud vormingute ja käsitlejate
vastendust. Lükake toetamata vormingud tagasi, selle asemel et importida koodi dünaamiliselt või
koostada suvalisest sisendist tööriista nimi. Kontrollige õigusi uuesti
sihtpunktis; suunamine ei anna volitusi edasi.

Paralleelkäivitage ainult sõltumatuid töid. Näite `TaskGroup` tühistab õeülesanded
kui nõutav haru nurjub, ega teata õnnestumisest enne, kui mõlemad
harud on lõpetanud. Sisendist sõltuva hargnemise puhul kasutage iga dokumendi jaoks ühe ülesande loomise asemel piiratud järjekorda ja töötajate arvu. Määratlege, kas osalised tulemused on
lubatud, ja esitage need selgesõnaliselt.
lubatud, ja esitage need selgesõnaliselt.

### Tõrgetest taastumine ja turvalised korduskatsed

Proovige kirjutuskaitstud sõltuvust uuesti ainult dokumenteeritud ajutiste tõrgete korral, piiratud
katsete arvu, üldise tähtaja, viivituse, juhuslikkuse ja kohaldatavate
`Retry-After` juhistega. Ärge proovige valideerimis- ega õigusetõrkeid uuesti.
Märkige heakskiidetud varuvariandi allikas ja ajakohasus, selle asemel et vaikselt
teistsuguse tähendusega andmeid kasutada.

Kirjutustoimingu puhul ei tõenda ajalõpp ega tühistamine, et toimingut ei
kinnitatud. Kasutage sama stabiilset toimingu võtit, siduge see kutsuja, tööriista versiooni
ja mõju määravate sisenditega ning kontrollige enne uut
katset autoriteetset olekut. Ka MRTR-i jätkud ei muuda kõrvalmõjusid idempotentseks.
Kaitske jätku terviklust ja tagage serveripoolne ühekordne kasutamine või
duplikaatide eemaldamine, kui rakendus seda nõuab.

## Tööriistade kujundamise lisatund

[Kujundage tööriistu, mida mudel oskab valida ja mida klient saab usaldada](./tool-design/README.md)
käsitleb põhjalikumalt struktureeritud tulemusi, JSON Schema 2020-12 piiranguid, väljundskeemi
rikkumisi, tööriistanimede reegleid, stabiilset `tools/list` järjestust ja ülevaadatud määratluste fikseerimist, et muudetud kirjeldus lükataks enne kasutamist tagasi. Selle testid käivitatakse
võrguühenduseta protsessisisese kliendiga:
võrguühenduseta protsessisisese kliendiga:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Töökindluse lisatund

[MCP tööriistade turvalised korduskatsed: töökindluse kõrvalmuster][sidecar] sisaldab
kuut deterministlikku tõrke süstimise testi, mis hõlmavad kadunud vastuseid, taaskäivitamisest
taastumist, muudetud sisendeid, ebakindlaid väiteid ja samaaegset vastuvõttu.

Käivitage hoidla juurkataloogist:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Need abifunktsioonid kasutavad ainult Pythoni ja SQLite’i. Need on **tavaline rakenduse
kood, mitte MCP traadiprotokolli lõpp-punktid**. Nende testide läbimine tõendab taastumisalgoritmi,
mitte protokollile vastavust. Lisamaterjalis esitatud tööriistamääratlus
illustreerib adapterilepingut; abifunktsioon seda ei registreeri ega valideeri.

Toimingu kontrollpunkt on tõend selle kohta, mida teie rakendus salvestas.
Sihtkoha autoriteetne järelpäring kinnitab välise mõju.
Kui see tõend puudub või on vastuoluline, peatuge, selle asemel et oletada, et
uuesti proovimine on ohutu.

## Jõudluse optimeerimine

### Puhverdamine ja ressursipiirangud

Mõõtke enne puhverdamist. Dokumendinäide tagastab kuni 20 väikest kirjet,
ei halda tulemuste puhvrit ning kasutab SQLite’i lukustuse ooteajalõppu. See
ajalõpp **ei ole** üldine päringu täitmise tähtaeg. Kliendi töövoo
tähtaeg piirab ooteaega; tühistamine ei taga, et blokeeriv
andmebaasitöö kohe peatub.

Tootmiskeskkonna tulemuste puhvri puhul lisage puhvri võtmesse autoriseerimisulatus, normaliseeritud
argumendid, skeemi versioon ja asjakohane andmeversioon.
Kontrollige puhvri kasutamise õigusi uuesti, piirake säilitusaega ja tühistage kirjed pärast muudatusi.
Ärge kasutage ühe rentniku puhverdatud tulemust teise rentniku jaoks.

Protokolli puhvri vihjed on teistsugune leping. Järgige `ttlMs` ja
`cacheScope` avastuse, loendite ja ressursside puhul; need ei muuda suvalisi tööriistatulemusi automaatselt puhverdatavaks. Tagastage tööriistade loendid deterministlikus järjestuses.
avastuse, loendite ja ressursside puhul; need ei muuda suvalisi tööriistatulemusi automaatselt puhverdatavaks. Tagastage tööriistade loendid deterministlikus järjestuses.

Piirake samaaegsete toimingute arvu, järjekorra pikkust, kasuliku koorma suurust, ühenduspoole ja allavoolu
tähtaegu. Kasutage sobival juurutuspiiril atomaarset päringukiiruse piirajat;
protsessisisene loendur ei ole mitme repliigi peale jagatud kvoot.

### Jälgitavus ja koormustestid

Hoidke stdio-kanal `stdout` ainult MCP sõnumite jaoks. Suunake diagnostika `stderr`
ja kasutage struktureeritud jälituseks OpenTelemetryt. Ärge logige märke, dokumentide
sisu ega kasutajate töötlemata identifikaatoreid. Kasutage piiratud kardinaalsusega silte, näiteks tööriista
nime ja tulemust, mitte päringute ID-sid mõõdikute siltidena.

Salvestage latentsuse jaotused (näiteks p50, p95 ja p99), läbilaskevõime, tõrke
määr, järjekorras veedetud aeg, mälu, protsessor ja allavoolu süsteemide koormatus. Eristage rakenduse
tõrkeid transporditõrgetest. Seadke vastuvõtukünnised kindlaksmääratud
koormuse ja teenuse eesmärgi, mitte põhjendamata keskmise põhjal.

Koormustestige tegelikku transporti kehtivate MCP päringute ja realistlike testandmetega.
Lisage soojendus, koormuse järkjärguline suurendamine, püsikoormus ja taastumisperiood. Kontrollige, et
tulemused jäävad õigeks samaaegsuse, päringukiiruse piiramise ja süstitud tõrgete korral.
Üldine HTTP-test kohandatud `/execute` marsruudi vastu ei tõenda MCP
koostalitlusvõimet ega läbilaskevõimet.

## Lähteallikatega seotud SDK rakendused

Kasutage keelte lõikes SDK registreerimise ja transpordi seadistuse võrdlemiseks [mooduli 04](../04-PracticalImplementation/README.md)
täielikke projekte:

- [Pythoni server](../../../04-PracticalImplementation/samples/python/server.py)
  ja [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [TypeScripti server](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [JavaScripti server](../../../04-PracticalImplementation/samples/javascript/index.js).
- [C# tööriist](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  ja [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [Java rakendus](../04-PracticalImplementation/samples/java/containerapp/README.md).

Neil projektidel on oma sõltuvused ja valideerimisnõuded.
Mooduli 08 testid ei ehita ega sertifitseeri neid projekte. Enne käivitamist kontrollige iga projekti
README-failist sihtversiooni ja seadistust.

Kohalik Pythoni näide kasutab samu päris `MCPServer`, `@server.tool()`,
`Client`ja `StdioServerParameters` API-sid nagu Pythoni projekt. See ei
võta kasutusele asendusliidest, `ITool` väljamõeldud tööriista vastuseklasse ega
kohandatud REST-lõpp-punkte, nagu oleksid need MCP SDK API-d.

## Harjutus

Kõigepealt vastake olemasolevate testide põhjal järgmistele küsimustele:

1. Mis juhtub, kui kumbki nõutav päring nurjub?
2. Miks ei tõenda edukas kohalik test, et kaugkasutajal on volitus?
3. Kui pileti loomise vastus kaob, kas pileti uuesti loomine on ohutu?

Kontrollige oma vastuseid: töövoog nurjub; näide kasutab kaugautentimise asemel
fikseeritud demonstratsiooniidentiteeti; kirjutustoimingu tulemus pole teada,
seega tuleb see enne korduskatset kooskõlastada.

Valikulise laiendusena täiendage dokumenditöövoogu nii, et see toetaks TXT-, PDF-
ja DOCX-faile selgesõnaliste,
volitatud dokumendiviidete kaudu. Rakendage esmalt üks vorming ja lisage seejärel:

1. Skeem piiratud sisendite, dokumenteeritud väljundite ja toetamata vormingute tõrgetega.
2. Ühiktestid eraldamise ja klassifitseerimise jaoks, kasutades fiktiivseid testandmeid.
3. SDK integratsioonitest, mis kontrollib tegelikku avastamist ja struktureeritud tulemusi.
4. Tõrketest, mis takistab kokkuvõtte koostamist, kui eraldamine nurjub.
5. Piiratud paralleelne pakktöötlus koos selgesõnalise osalise nurjumise poliitikaga.
6. Eraldi idempotentsuse ja kooskõlastamise lahendus enne mis tahes kirjutustoimingu lisamist.

Kirjendage täpsed käsud ja vaadeldud tulemused. Eristage, mida testisite,
sellest, mida te pole testinud. Kohalik testandmestik ei tõenda tootmiskeskkonna
autentimist, jõudlust ega pilve juurutust.

## Kokkuvõte

Sihitud ja piiratud tööriistad ning selgesõnalised tõrked muudavad töövood hõlpsamini testitavaks.
Testige rakenduse käitumist, tegelikke MCP sõnumeid ja juurutuse juhtelemente
eraldi. Ebakindla kirjutustoimingu puhul kontrollige enne uuesti proovimist sihtkohta.

## Lisaviited

- [MCP `2026-07-28` spetsifikatsioon][spec]
- [Versioonimine ja ühilduvus][versioning]
- [Tööriistad, skeemid, tulemused ja tõrked][tools]
- [Voogedastatav HTTP][http]
- [Mitme edasi-tagasi päringuga päringud][mrtr]
- [Ülesannete laiendus](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Aegunud funktsioonid][deprecated]
- [Pythoni SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Microsoft Foundry arendajate kogukond](https://aka.ms/foundrydevs)

## Mis järgmiseks

Eelmine: [Praktiline teostus](../04-PracticalImplementation/README.md).
Valikuline: [Turvalised korduskatsed ja töökindluse kõrvalmustrid][sidecar] käsitleb
ebakindla kirjutustoimingu juhtumit põhjalikumalt ja naaseb seejärel selle tunni juurde.
Järgmine: [Juhtumiuuringud](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
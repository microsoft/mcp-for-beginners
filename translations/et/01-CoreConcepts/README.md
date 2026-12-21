# MCP põhikontseptsioonid: hostid, kliendid ja serverid

**Eelmine:** [MCP sissejuhatus](../00-Introduction/README.md) ·
**Järgmine:** [Versioon 2026-07-28](./mcp-2026-07-28.md)

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![MCP põhikontseptsioonid](../../../translated_images/et/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Valikulise õppevideo vaatamiseks klõpsake ülaloleval pildil. Video võib käsitleda
varasemat protokolliversiooni; praeguse päringumudeli kohta lugege seda õppetundi.

Protokoll [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
pakub rakendustele standardset viisi väliste tööriistade ja
andmetega ühenduse loomiseks. Suur keelemudel (LLM) võib soovitada tööriista kasutamist, kuid
rakendus otsustab, kas päring saata ja mida jagada.

**Eeltingimus:** Lugege [sissejuhatust](../00-Introduction/README.md). Programmeerimiskeskkonda, kontot ega varasemat MCP-kogemust
kontseptuaalse harjutuse jaoks vaja ei ole.
Kontseptuaalse harjutuse jaoks pole neid vaja.

**Eeldatav ajakulu:** 20–40 minutit, seadistamise ja allalaadimisteta. Lugege läbi
arhitektuur, serveri primitiivid, teabevoog ja peamised järeldused, seejärel
tehke harjutus. Protokolli üksikasjad ja keelespetsiifiline kood on
valikuline teatmematerjal; pöörduge nende juurde pärast esimest serveriõppetundi.

## Olulised terminid

- **Protokoll:** kokkulepitud reeglid sõnumite vahetamiseks.
- **Host:** kasutatav rakendus. Selle **klient** saadab MCP-sõnumeid
  **serverile**, programmile, mis pakub võimalusi.
- **Transport:** sõnumite edastamise viis. Standardne sisend/väljund (stdio) ühendab
  kohalikud protsessid; Streamable HTTP edastab sõnumeid HTTP kaudu.
- **JSON-RPC:** JSON-vormingus päringute ja vastuste vorming. A
  **skeem** kirjeldab andmete, näiteks tööriista sisendite struktuuri ja piiranguid.
- **Võimekus:** toetatud funktsioon. **Avastamine** võimaldab kliendil teada saada, mida
  server toetab; **URI** on ressursi identifikaator.
- **Mitme edasi-tagasi päringuga päring (MRTR):** päring, mille puhul server tagastab
  sisendit vajava tulemuse ja klient võib soovitud sisendiga uuesti proovida.

## Peamised õpieesmärgid

Selle õppetunni lõpuks oskate:

- mõista MCP kliendi-serveri arhitektuuri.
- määratleda hostide, klientide ja serverite rolle ning kohustusi.
- analüüsida põhifunktsioone, mis muudavad MCP paindlikuks integratsioonikihiks.
- saada teada, kuidas teave MCP ökosüsteemis liigub.
- kirjeldada ohutut tööriistapäringut ja kontrollida näite abil oma arusaamist.

## MCP arhitektuur: põhjalikum ülevaade

MCP ökosüsteem põhineb klient-server-mudelil. See modulaarne struktuur võimaldab tehisintellektirakendustel tõhusalt suhelda tööriistade, andmebaaside, API-de ja kontekstiressurssidega. Vaatame selle arhitektuuri põhikomponente lähemalt.

MCP põhineb klient-server-arhitektuuril, kus hostrakendus saab ühenduda mitme serveriga:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **MCP hostid**: Programmid, nagu VSCode, Claude Desktop, IDE-d või tehisintellekti tööriistad, mis soovivad MCP kaudu andmetele juurde pääseda
- **MCP kliendid**: Protokolli komponendid, mis hoiavad ühte loogilist suhet
  serveriga; MCP `2026-07-28` päringud ei sõltu ühest püsivast
  ühendusest ega seansist
- **MCP serverid**: Kerged programmid, millest igaüks pakub standardiseeritud Model Context Protocoli kaudu konkreetseid võimekusi
- **Kohalikud andmeallikad**: Teie arvuti failid, andmebaasid ja teenused, millele MCP serverid saavad turvaliselt juurde pääseda
- **Kaugteenused**: Internetis kättesaadavad välissüsteemid, millega MCP serverid saavad API-de kaudu ühendust luua.

MCP spetsifikatsioon on arenev standard, mis kasutab kuupäevapõhist versioonimist
(vormingus YYYY-MM-DD). Praegune stabiilne protokolliversioon on **2026-07-28**
(kontrollitud 3. detsembril 2026). Vaadake
[protokolli spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Praegune väljalase:** MCP `2026-07-28` muudab protokolli olekuta protokolliks
> transpordikihis, eemaldades `initialize` käepigistuse ja protokollitaseme
> seansi ID-d. Samuti kehtestab see ametlikult laienduste raamistiku ning märgib aegunuks
> Rootsi, Samplingi ja Logimise, asendades need uuemate mustritega. Vaadake
> [Mis MCP-s muutus: spetsifikatsioon 2026-07-28](./mcp-2026-07-28.md)
> selgituse ja migreerimisjuhiste saamiseks. Allpool olevad valikulised koodinäited
> on mõeldud versioonile `2026-07-28`; väljalaske õppetunnis kirjeldatakse ajaloolist võrdlust.

### 1. Hostid

Model Context Protocoli (MCP), **hostid** on tehisintellektirakendused, mis on peamine kasutajaliides, mille kaudu kasutajad protokolliga suhtlevad. Hostid koordineerivad spetsiaalsete klientide kaudu mitut MCP serverit, luues iga serveri jaoks ühe loogilise kliendisuhte. Hostide näited:

- **Tehisintellektirakendused**: Claude Desktop, Visual Studio Code, Claude Code
- **Arenduskeskkonnad**: MCP-integratsiooniga IDE-d ja koodiredaktorid  
- **Kohandatud rakendused**: Eriotstarbelised tehisintellekti agendid ja tööriistad

**Hostid** on rakendused, mis koordineerivad tehisintellekti mudelitega suhtlemist. Need:

- **Korraldavad tehisintellekti mudelite tööd**: Käivitavad LLM-e või suhtlevad nendega vastuste genereerimiseks ja tehisintellekti töövoogude koordineerimiseks
- **Haldavad kliendisuhteid**: Loovad ja haldavad iga kasutatava MCP
  serveri jaoks ühe MCP kliendi
- **Juhivad kasutajaliidest**: Haldavad vestluse kulgu, kasutajasuhtlust ja vastuste esitamist  
- **Tagavad turvalisuse**: Juhivad õigusi, turvapiiranguid ja autentimist
- **Haldavad kasutaja nõusolekut**: Haldavad kasutaja heakskiitu andmete jagamiseks ja tööriistade käivitamiseks

### 2. Kliendid

**Kliendid** on hosti loodud protokollikomponendid konkreetsete MCP
serverite jaoks. See on loogiline üks-ühele suhe, mitte nõue püsiva
võrguühenduse jaoks. MCP-s `2026-07-28`on iga päring
iseseisev ja seda võib käsitleda mis tahes serveri eksemplar.

**Kliendid** on hostrakenduse ühenduskomponendid. Need:

- **Protokolli side**: Saadavad JSON-RPC 2.0 päringuid, näiteks `tools/call`, `resources/read`, ja `prompts/get`; kasutaja vestlussõnum ei ole ise MCP päring
- **Võimekuste avastamine**: Kasutavad `server/discover` serveri toetatud
  protokolliversioonide, võimekuste ja laienduste tuvastamiseks
- **Tööriistade käivitamine**: Saadavad hosti lubatud tööriistakutseid ja tagastavad nende tulemused hostile
- **Reaalajas uuendused**: Lubavad toetatud muudatusteavitused funktsiooniga `subscriptions/listen`
- **Vastuste töötlemine**: Dekodeerivad protokolli tulemusi; host otsustab, mis jõuab mudeli ja kasutajaliideseni

### 3. Serverid

**Serverid** on programmid, mis pakuvad MCP klientidele konteksti, tööriistu ja võimekusi. Need võivad töötada kohapeal (hostiga samas arvutis) või kaugserveris (välisplatvormidel)ning vastutavad kliendi päringute käsitlemise ja struktureeritud vastuste andmise eest. Serverid pakuvad standardiseeritud Model Context Protocoli kaudu konkreetseid funktsioone.

**Serverid** on teenused, mis pakuvad konteksti ja võimekusi. Need:

- **Funktsioonide registreerimine**: Registreerivad ja teevad klientidele kättesaadavaks saadaolevad primitiivid (ressursid, viibad, tööriistad) klientidele
- **Päringute töötlemine**: Võtavad vastu ja täidavad klientide tööriistakutseid, ressursipäringuid ja viibapäringuid
- **Konteksti pakkumine**: Pakuvad kontekstiinfot ja andmeid mudeli vastuste täiustamiseks
- **Olekute haldamine**: Hoiavad rakenduse olekut eksplitsiitsete käepidemete abil, mis edastatakse
  vajaduse korral päringutes; MCP-s `2026-07-28` pole protokollitaseme seansse
- **Reaalajas teavitused**: Saadavad muudatusteavitusi ainult klientidele, kes on selleks valiku teinud funktsiooni kaudu `subscriptions/listen`; päringuga seotud edenemisteave jääb algse päringu vastusvoogu

Servereid võib arendada igaüks, et laiendada mudelite võimekusi erifunktsioonidega; need toetavad nii kohalikku kui ka kaugjuurutust.

### 4. Serveri primitiivid

Model Context Protocoli (MCP) serverid pakuvad kolme põhilist **primitiivi** mis määratlevad klientide, hostide ja keelemudelite vahelise rikkaliku suhtluse põhielemendid. Need primitiivid määravad protokolli kaudu kättesaadavate kontekstiinfo ja toimingute tüübid.

MCP serverid võivad pakkuda kolme põhilist primitiivi mis tahes kombinatsiooni:

#### Ressursid

**Ressursid** on andmeallikad, mis pakuvad tehisintellektirakendustele kontekstiinfot. Need esindavad staatilist või dünaamilist sisu, mis võib parandada mudeli arusaamist ja otsustusvõimet:

- **Kontekstiandmed**: Struktureeritud teave ja kontekst tehisintellekti mudelitele kasutamiseks
- **Teadmuskogud**: Dokumendihoidlad, artiklid, juhendid ja uurimistööd
- **Kohalikud andmeallikad**: Failid, andmebaasid ja kohaliku süsteemi teave  
- **Välised andmed**: API vastused, veebiteenused ja kaugsüsteemide andmed
- **Dünaamiline sisu**: Reaalajas andmed, mis muutuvad väliste tingimuste põhjal

Ressursid identifitseeritakse URI-de abil ja neid saab avastada meetoditega `resources/list` ning pärida meetoditega `resources/read` :

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Need URI-d on näitlikud identifikaatorid, mitte päringud neile süsteemidele juurdepääsuks.
Parameetritega ressursse reklaamitakse funktsiooni kaudu `resources/templates/list`.
Host valib, millise ressursisisu mudeli konteksti lisada.

#### Viibad

**Viibad** on korduvkasutatavad mallid, mis aitavad keelemudelitega suhtlust struktureerida. Need pakuvad standardseid suhtlusmustreid ja mallipõhiseid töövooge:

- **Mallipõhine suhtlus**: Eelstruktureeritud sõnumid ja vestluse alustused
- **Töövoomallid**: Levinud ülesannete ja suhtluse standardiseeritud järjestused
- **Väheste näidetega näited**: Näidetel põhinevad mudeli juhendamise mallid
- **Hosti valitud juhised**: Mallid, mille host võib lisada mudeli konteksti; need ei võimalda serveril hosti süsteemijuhiseid asendada
- **Dünaamilised mallid**: Parameetritega viibad, mis kohanduvad konkreetse kontekstiga

Viibad toetavad muutujate asendamist ning neid saab avastada funktsiooniga `prompts/list` ja pärida funktsiooniga `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

See on näitlik mallitekst, mitte MCP juhtsõnum ega kohustuslik
asendussüntaks. Server rakendab argumentide asendamise; kasutaja
valib viiba tavaliselt hosti kaudu.

#### Tööriistad

**Tööriistad** on käivitatavad funktsioonid, mida mudel võib teha ettepaneku kasutada. Host rakendab poliitika- ja nõusolekukontrolle, seejärel saadab selle MCP klient kutse serverile. Tööriistad esindavad MCP ökosüsteemi „tegusõnu“:

- **Käivitatavad funktsioonid**: Eraldi toimingud, mida mudelid saavad konkreetsete parameetritega käivitada
- **Välissüsteemidega integreerimine**: API-kutsed, andmebaasipäringud, failitoimingud, arvutused
- **Ainulaadne identiteet**: Igal tööriistal on eraldi nimi, kirjeldus ja parameetrite skeem
- **Struktureeritud sisend/väljund/väljund**: Tööriistad võtavad vastu valideeritud parameetreid ja tagastavad struktureeritud, tüübistatud vastuseid
- **Toiminguvõimalused**: Võimaldavad mudelitel teha reaalseid toiminguid ja hankida ajakohaseid andmeid

Tööriistad määratletakse parameetrite valideerimiseks JSON Schema abil ning avastatakse funktsiooniga `tools/list` ja käivitatakse funktsiooniga `tools/call`. Tööriistad võivad sisaldada ka **ikoone** täiendavate metaandmetena kasutajaliidese paremaks esitamiseks.

**Tööriistade märkused**: Tööriistad toetavad käitumuslikke märkusi (nt `readOnlyHint`, `destructiveHint`) mis kirjeldavad kavandatud käitumist. Need on ebausaldusväärsed vihjed, mitte load ega tõendid ohutuse kohta.

See kontseptuaalne tööriistamääratlus on protokolliandmed, mitte SDK registreerimiskutse:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

Server valideerib argumente ja rakendab oma
teostuses puuduvatele argumentidele vaikeväärtused; JSON Schema `default` annotatsioon väärtusi ei lisa.
MCP tööriistade kohandamisel mudelipakkuja jaoks säilitage täielik
`inputSchema`skeem, sealhulgas `$defs`, viited ja kompositsioonivõtmesõnad. Ärge
koostage seda ümber üksnes `properties` ja `required`põhjal. Kui pakkuja ei
toeta mõnda skeemi funktsiooni, teatage sellest piirangust, selle asemel et piirangud vaikselt eemaldada.
Säilitage serveripoolne valideerimine ka siis, kui host valideerib samuti.
Vaadake lõplikke [tööriista skeemi reegleid](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Kliendi primitiivid

Model Context Protocoli (MCP), **kliendid** võivad pakkuda primitiive, mis võimaldavad serveritel küsida hostrakenduselt lisavõimekusi. Need kliendipoolsed primitiivid võimaldavad luua rikkalikumaid ja interaktiivsemaid serverirakendusi, mis saavad kasutada tehisintellekti mudelite võimalusi ning kasutajasuhtlust.

### Sampling

> **MCP-s aegunud `2026-07-28`:** Sampling on ühilduvuse tagamiseks endiselt saadaval, kuid uued teostused peaksid integreeruma otse LLM-i
> pakkuja API-ga. Selle võib eemaldada esimeses spetsifikatsiooniversioonis, mis
> avaldatakse 28. juulil 2027 või hiljem. Vaadake
> lisateabe saamiseks
> [Mis MCP-s muutus: spetsifikatsioon 2026-07-28](./mcp-2026-07-28.md).

**Sampling** võimaldab serveritel küsida kliendi tehisintellektirakenduselt keelemudeli lõpetusi. See primitiiv võimaldab serveritel kasutada LLM-i võimalusi ilma oma mudelisõltuvusi lisamata:

- **Mudelist sõltumatu juurdepääs**: Serverid saavad küsida lõpetusi LLM-i SDK-sid kaasamata või mudelijuurdepääsu haldamata
- **Päringupõhine tehisintellekt**: Server võib toetatud kliendipäringu käsitlemise ajal küsida lõpetust, arvestades hosti poliitikat
- **Rekursiivsed LLM-i päringud**: Toetab keerukaid stsenaariume, kus serverid vajavad töötlemiseks tehisintellekti abi
- **Dünaamilise sisu loomine**: Võimaldab serveritel luua hosti mudeli abil kontekstipõhiseid vastuseid
- **Tööriistakutsete tugi**: Serverid võivad lisada `tools` ja `toolChoice` parameetrid, et võimaldada kliendi mudelil Samplingu käigus tööriistu käivitada

Selles versioonis sisaldab ühilduvuse tagamiseks kasutatav Sampling `sampling/createMessage` ühes
päringus `InputRequiredResult`; see ei ole sõltumatu serverilt kliendile suunatud RPC.

### Roots

> **MCP-s aegunud `2026-07-28`:** Roots on ühilduvuse tagamiseks endiselt saadaval, kuid uued teostused peaksid edastama katalooge või faile funktsiooni kaudu
> .
> tööriistaparameetrid, ressursi URI-d või serveri konfiguratsioon. Juured sobivad
> eemaldamiseks esimeses spetsifikatsiooni redaktsioonis, mis avaldatakse 28. juulil
> 2027 või hiljem. Vaadake
> [Mis on MCP-s muutunud: 2026-07-28 spetsifikatsioon](./mcp-2026-07-28.md).

**Juured** annavad klientidele standardiseeritud viisi serverite jaoks oluliste failisüsteemi
asukohtade tuvastamiseks:

- **Failisüsteemi vihjed**: Tuvastage päringuga seotud kataloogid ja failid
- **Autorisatsioonist eraldi**: Need ei anna juurdepääsu ega kehtesta turvapiiri
- **Päringupõhine võimalus**: Kliendid annavad päringu metaandmetes teada, et toetavad juuri
- **URI-põhine tuvastamine**: Juured kasutavad `file://` URI-sid ligipääsetavate kataloogide ja failide tuvastamiseks

MCP-s `2026-07-28`taotleb server `roots/list` toetatud kliendipäringu töötlemise ajal järgmise
`InputRequiredResult` ning klient
tagastab juured, kui ta algset päringut uuesti proovib.

### Kasutajalt teabe küsimine

**Kasutajalt teabe küsimine** võimaldab serveritel kliendiliidese kaudu kasutajatelt lisateavet või kinnitust küsida:

- **Kasutaja sisendi päringud**: Serverid saavad tööriista käivitamiseks vajaduse korral lisateavet küsida
- **Kinnitusdialoogid**: Küsige kasutajalt tundlike või oluliste toimingute jaoks heakskiitu
- **Interaktiivsed töövood**: Võimaldage serveritel luua kasutajaga samm-sammulisi interaktsioone
- **Parameetrite dünaamiline kogumine**: Koguge tööriista käivitamise ajal puuduvaid või valikulisi parameetreid

Kasutajalt teabe küsimine kasutab `elicitation/create` meetodit objektis
`InputRequiredResult` kasutaja sisendi kogumiseks kliendi liidese kaudu.
Host peab asjakohase kasutajalt teabe küsimise võimaluse deklareerima. Kasutaja võib keelduda
või tühistada ning server ei tohi eeldada, et päringut proovitakse uuesti. Vormi kaudu teabe küsimisel
ei tohi koguda paroole, tokeneid ega muid tundlikke mandaate.

**URL-režiimis teabe küsimine**: Serverid saavad taotleda veebipõhist suhtlust väljaspool põhiprotokolli.
Host kuvab sihtkoha kasutajale ülevaatamiseks; selle suhtluse lõpuleviimine
ei anna iseenesest luba teha sellega mitteseotud tööriistatoimingut. Selles
redaktsioonis saab klient tulemuse teada algset päringut uuesti proovides, mitte
meetodi kaudu `notifications/elicitation/complete`.

### Logimine

> **MCP-s aegunud `2026-07-28`:** Logimine on endiselt saadaval
> ühilduvuse tagamiseks, kuid uued teostused peaksid kasutama `stderr` stdio korral ja
> struktureeritud jälgitavuse jaoks OpenTelemetryt. Logimine sobib eemaldamiseks
> esimeses spetsifikatsiooni redaktsioonis, mis avaldatakse 28. juulil 2027 või hiljem. Vaadake
> [Mis on MCP-s muutunud: 2026-07-28 spetsifikatsioon](./mcp-2026-07-28.md).

**Logimine** võimaldab serveritel saata klientidele struktureeritud logiteateid silumiseks, jälgimiseks ja töö käigu nähtavuse tagamiseks:

- **Silumise tugi**: Võimaldage serveritel anda tõrkeotsingu jaoks üksikasjalikke käitusloge
- **Töö jälgimine**: Saatke klientidele olekuuuendusi ja jõudlusmõõdikuid
- **Vigadest teatamine**: Esitage üksikasjalik veakontekst ja diagnostikateave
- **Auditijäljed**: Koostage serveri toimingute ja otsuste põhjalikud logid

Ühilduvuse tagamiseks kasutatav logimine nõuab `io.modelcontextprotocol/logLevel` algse
päringu `_meta`sees; ilma selleta ei tohi server väljastada
`notifications/message`. `logging/setLevel` eemaldati. Ärge kunagi kirjutage diagnostika
loge stdio-serveri standardväljundisse, mis on reserveeritud protokolliteadete jaoks.

## Teabevoog MCP-s

Model Context Protocol (MCP) määratleb struktureeritud teabevoo hostide, klientide, serverite ja mudelite vahel. Selle voo mõistmine aitab selgitada, kuidas kasutaja päringuid töödeldakse ning kuidas välised tööriistad ja andmed mudeli vastustesse kaasatakse.

- **Host loob kliendi**
  Host loob serveri jaoks protokollikliendi, kasutades stdio-t või Streamable HTTP-d, mis on kaks standardset transpordiviisi. Kohandatud transpordiviisid vajavad selgesõnalist kokkulepet; WebSocket ei ole standardne MCP transpordiviis.

- **Versiooni ja võimaluste tuvastamine**
  Klient võib kutsuda `server/discover` serveri toetatud versioonide ja võimaluste väljaselgitamiseks. Iga päring sisaldab oma versiooni ja kliendi võimalusi `_meta`; ükski lähtestamise käepigistus ei loo seanssi.

- **Kasutaja päring**  
  Kasutaja suhtleb hostiga (näiteks sisestab viiba või käsu). Host koordineerib mudelivestlust; MCP klient ei asenda hosti ega kutsu mudelit selle nimel.

- **Ressursi või tööriista kasutamine**  
  - Klient võib küsida serverilt täiendavat konteksti või ressursse (näiteks faile, andmebaasikirjeid või teadmistebaasi artikleid) et täiendada mudeli arusaamist.
  - Kui mudel pakub tööriista kasutamist (näiteks andmete toomiseks või arvutuse tegemiseks), kontrollib host enne, kui klient saadab serverile tööriista nime ja argumendid, õigusi ja vajaduse korral nõutavat heakskiitu.

- **Serveri täitmine**  
  Server võtab ressursi- või tööriistapäringu vastu, teeb vajalikud toimingud (näiteks käivitab funktsiooni, esitab andmebaasipäringu või hangib faili)ning tagastab tulemused kliendile struktureeritud kujul.

- **Vastuse koostamine**  
  Klient tagastab protokolli tulemuse hostile. Host käsitleb serveri sisu ebausaldusväärsete andmetena ja otsustab, mida mudeliga suhtlusse kaasata.

- **Tulemuse esitamine**  
  Host esitab kasutajale mudeli vastuse ning asjakohased tööriista- või ressursitulemused. MCP ei standardiseeri mudelipakkuja API-t ega hosti kasutajaliidest.

See voog võimaldab MCP-l toetada täiustatud, interaktiivseid ja kontekstitundlikke tehisintellektirakendusi, ühendades sujuvalt mudelid väliste tööriistade ja andmeallikatega.

## Protokolli arhitektuur ja kihid

MCP koosneb kahest eraldi arhitektuurikihist, mis moodustavad üheskoos tervikliku suhtlusraamistiku:

### Andmekiht

kiht **Andmekiht** rakendab MCP põhiprotokolli, kasutades alusena **JSON-RPC 2.0** . See kiht määratleb sõnumite struktuuri, semantika ja suhtlusmustrid:

#### Põhikomponendid

- **JSON-RPC 2.0 protokoll**: Kogu suhtlus kasutab meetodikutsete, vastuste ja teavituste jaoks standardset JSON-RPC 2.0 sõnumivormingut
- **Versioonimine ja tuvastamine**: Deklareerib protokolli versiooni ja kliendi võimalused igas päringus; `server/discover` annab teada serveri toe
- **Serveri primitiivid**: Võimaldab serveritel pakkuda tööriistade, ressursside ja viipade kaudu põhifunktsioone
- **Kliendipoolne sisend**: Kasutab kasutajalt teabe küsimiseks MRTR-i (lisasisendi küsimine); Sampling ja Roots on endiselt aegunud ühilduvusfunktsioonid
- **Teavitused**: Eraldab valikulised muudatuste tellimused päringutega seotud edenemisest

#### Põhifunktsioonid

- **Protokolli versiooni läbirääkimine**: Kasutab kuupäevapõhist versioonimist (YYYY-MM-DD) ühilduvuse tagamiseks
- **Võimaluste tuvastamine**: Kliendid saavad serveri võimalused tuvastada ja deklareerida igas päringus enda omad
- **Selgesõnaline rakenduse olek**: Olekut käsitletakse tavaliste argumentide, näiteks serveri loodud ostukorvi tunnuse kaudu, mitte peidetud protokolliseansside abil; tunnus ei asenda kunagi autoriseerimist

### Transpordikiht

kiht **Transpordikiht** haldab MCP osalejate vahelisi sidekanaleid, sõnumite raamimist ja autentimist:

#### Toetatud transpordimehhanismid

1. **STDIO-transport**:
   - Kasutab protsessidevaheliseks otsekommunikatsiooniks standardse sisendi peal reavahetusega eraldatud JSON-RPC-d/ja standardväljundi peal
   - Sobib samas masinas töötavatele kohalikele protsessidele, kus HTTP kuulajat pole
   - Kasutatakse tavaliselt kohalike MCP-serverite teostustes

2. **Streamable HTTP-transport**:
   - Kasutab kliendi ja serveri sõnumite edastamiseks HTTP POST-i  
   - Tagastab kas JSON-i või päringupõhise Server-Sent Events-i (SSE) vastuse, HTTP kaudu edastatava sündmuste voo; HTTP kliendid peavad toetama mõlemat
   - Võimaldab serveritega suhelda kaugvõrkude kaudu
   - Kasutab kaitstud kaugserverite jaoks MCP OAuthi autoriseerimisspetsifikatsiooni
   - Eraldiseisvat GET-sündmusvoogu pole; valikuliselt tellitud muudatused kasutavad POST-i `subscriptions/listen` vastusevoogu

#### Transpordi abstraktsioon

Transpordikiht lahutab suhtluse üksikasjad andmekihist, võimaldades kasutada kõigi transpordimehhanismide puhul sama JSON-RPC 2.0 sõnumivormingut. See abstraktsioon võimaldab rakendustel sujuvalt kohalike ja kaugserverite vahel lülituda.

### Turvalisuse kaalutlused

MCP teostused peavad ohutu, usaldusväärse ja turvalise suhtluse tagamiseks kõigis protokollitoimingutes järgima mitut olulist turvapõhimõtet:

- **Kasutaja nõusolek ja kontroll**: Enne andmetele juurdepääsu või toimingute tegemist peavad kasutajad andma selgesõnalise nõusoleku. Neil peab olema selge kontroll selle üle, milliseid andmeid jagatakse ja millised toimingud on lubatud; tegevuste ülevaatamiseks ja heakskiitmiseks tuleb pakkuda intuitiivseid kasutajaliideseid.

- **Andmete privaatsus**: Kasutajaandmeid tohib avaldada üksnes selgesõnalise nõusoleku korral ning neid tuleb kaitsta asjakohaste juurdepääsukontrollidega. MCP teostused peavad kaitsma loata andmeedastuse eest ja tagama privaatsuse säilimise kogu suhtluse vältel.

- **Tööriistade ohutus**: Tehke kättesaadavad tööriistad ja nende käivitamine nähtavaks, võimaldage kasutajatel need keelata ning küsige tundlike või oluliste toimingute jaoks kinnitust. MCP ei nõua iga kutse jaoks eraldi kinnitusdialoogi. Serveripoolne autoriseerimine on endiselt kohustuslik ka siis, kui host on kutse heaks kiitnud.

Need on teostamisega seotud kohustused, mitte pelgalt
MCP kasutamisega kaasnevad garantiid. HTTP korral valideerige `Origin`, siduge kohaliku arenduse kuulajad aadressiga
loopback ning autentige kaitstud päringud. Vaadake
[transporditurbe nõudeid](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Koodinäited: põhikomponendid

Need terviklikud stdio-serverid pakuvad välja `add` tööriista. Arvutusnäide on
deterministlik: ilma ilmaennustuse API, mandaatide või mudelipakkuja kontota.
Iga SDK tegeleb raamimise, tuvastamise, päringupõhiste metaandmete ja tulemuste ümbristega.
Kasutage MCP jaoks konfigureeritud klienti `2026-07-28`, mitte `initialize`ainult -klienti.
Need on näidisteostused, mitte kontseptuaalse
harjutuse eeltingimused. Juhendatud seadistuse jaoks käivitage selle asemel
[esimese serveri õppetund](../03-GettingStarted/01-first-server/README.md) ;
see sisaldab keskkonda ja testimise töövoogu.

### .NET: atribuudid ja sõltuvussüstimine

Looge .NET SDK 10 abil konsooliprojekt ja lisage fikseeritud versiooniga paketid:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Asendage `Program.cs` järgmisega:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Koostage käsuga `dotnet build`. Seadistage MCP klient käivitama `dotnet` koos
kompileeritud `ConceptsServer.dll` asukohaga argumendina. Kasutage kompileeritud DLL-i,
mitte `dotnet run` , et järgu väljund ei saaks standardväljundit rikkuda.
Atribuudid kirjeldavad tööriista; .NET-i üldine host registreerib selle ja haldab
serveriprotsessi sulgemist. See .NET-i hostimisabstraktsioon ei ole õppetunnis
varem kirjeldatud tehisintellekti host.
Selgesõnaline protokolliversioon lükkab tagasi pärandlähtestamise.

Allikad: [C# SDK v2.4.0 kiirkäivituse juhend](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
ja [protokolliversiooni valik](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: tänapäevased serverifunktsioonid

Java SDK eraldab tänapäevase protokolli osadeks
`io.modelcontextprotocol.modern`. Tööriistafunktsioon pakub nii loenditoimingut
kui ka nime järgi otsingut; transport teenindab protokolli ilma lähtestamise
käepigistuseta.

JDK 25 ja Maveni abil looge tühi projektikataloog ja paigutage sinna see
`pom.xml` fail:

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Looge projektis kataloogid `src/main/java` ja salvestage see failina
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Kompileerige klass ja kopeerige selle käitusaegsed sõltuvused:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Seadistage klient käivitama `java` argumentidega `-cp`,
`target/classes;target/dependency/*`ja `AddServer`, kasutades projekti
töökataloogina. Linuxis ja macOS-is kasutage klassitee eraldajana `:` asemel
`;` . Funktsioon valideerib argumendid enne
käitleja käivitamist. Hoidke protsessi elus käsuga `start().block()` kuni standardne sisend sulgub.

Raamistikupõhise Java projekti ja järgujuhiste jaoks kasutage
[esimese serveri Java lahendust](../03-GettingStarted/01-first-server/solution/java/README.md).
Allikad: [tänapäevase stdio-serveri näidis](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
ja [valideeritud tööriistafunktsioon](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: tüübivihjed ja dekoraatorid

Kasutage Python 3.13.17 ja ametlikku `mcp` paketti, mitte eraldi
kolmanda osapoole `fastmcp` paketti:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Käivitage paigalduskäsk pip-i uuema versiooniga, mis toetab `--python`, või
aktiveerige `.venv` ja käivitage `python -m pip install "mcp==2.3.0"`.
Salvestage see failina `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Seadistage klient käivitama virtuaalkeskkonna Pythoni interpretaator
absoluutse `server.py` asukohaga. Tüübivihjed loovad argumentide skeemi;
dekoraator registreerib funktsiooni. See server toetab tänapäevaseid päringuid;
SDK toetab ka pärandkliente, seega seadistage õppetundi kontrollides klient selgesõnaliselt kasutama
`2026-07-28` tänapäevast režiimi

Allikas: [Python SDK v2.3.0 minimaalne server](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
ja [serveri teostus](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: skeemid ja serveritehas

Kasutage Node.js 26.14.0. Tühjas kataloogis paigaldage modulaarne serveri
pakett ja Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Salvestage see failina `server.mjs` (; `.mjs` laiend võimaldab ES-mooduleid):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Seadistage klient käivitama `node` absoluutse `server.mjs` asukohaga.
`registerTool` seob valideeritud skeemi selle teostusega.
`serveStdio` valib tänapäevase teenindusrežiimi; serveri otse ühendamine
`StdioServerTransport` on selles SDK-s pärandlahendus, isegi kui konfigureeritud on
versioon. `legacy: "reject"` hoiab ära juhusliku tagasilanguse.

Allikad: [TypeScripti SDK v2.4.0 registreerimisnäited](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
ja [kaasaegne stdio-sisenemispunkt](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Proovi sama toimingut eri keeltes

Kui oled juba kaasaegse kliendi seadistanud, saada `server/discover`, seejärel `tools/list`ja kutsu välja `add`
argumendiga `{"a": 2, "b": 3}`. Tulemus peaks kujutama `5`. SDK-d võivad mähkida
primitiivse tulemuse erinevalt, seega kontrolli `content` ning võimaluse korral ka
`structuredContent` selle asemel, et eeldada, et kõik SDK-d tagastavad identse teksti.
Saada ka mittenumbriline argument ja veendu, et see põhjustab vea, mitte ei anna
edukat summat. Kontrolli avastamisel toetatud versioone ja tegeliku päringu
metaandmeid: pelgalt töötav protsess ei tõesta, millist protokolli see teenindab.

Kõik neli tekstisisest serverit kasutavad stdio-d ja ootavad kliendi sisendit; nende käivitamisel
tavalises terminalis ei ilmu vestlusvastust. Hoia stdout ainult MCP-sõnumite jaoks
ja kasuta diagnostikaks stderr-i. Kui klient ei saa
serverit käivitada, kontrolli käivitatavat faili ning skripti või DLL-i absoluutset teed, selle töökataloogi
ja installitud SDK versiooni. Kui avastamine nurjub, kontrolli, et
klient kasutaks `2026-07-28` mitte vanemat lähtestamise käepigistust.
Kontrolli serveri stderr-i, selle asemel et eeldada, et töötav protsess
vastab. Juhendatud kliendi kohta vaata
[kliendi õppetundi](../03-GettingStarted/02-client/README.md).

## Turvalisus ja autoriseerimine

MCP sisaldab mitut sisseehitatud mõistet ja mehhanismi turvalisuse ning autoriseerimise haldamiseks kogu protokollis:

1. **Tööriistade kasutusõiguste haldamine**:  
  Kliendid saavad iga päringu või töövoo jaoks määrata, milliseid tööriistu mudel kasutada tohib.
  See vähendab mudelile juhusliku kokkupuute ohtu, kuid ei ole serveripoolne juurdepääsu
  kontroll. Server peab helistaja iga päringu puhul eraldi autoriseerima.

2. **Autentimine**:  
  Kaitstud kaugserverid järgivad MCP OAuthi autoriseerimisspetsifikatsiooni.
  Valideeri kandja-tõendeid kavandatud ressursi jaoks ning erista
  autentimist (kes helistab) autoriseerimisest (mida tal on lubatud teha).

3. **Valideerimine**:  
  Iga tööriist määratleb eeldatavad tüübid ja piirangud ning server peab argumendid
  enne täitmist valideerima. Ainult skeemi valideerimine ei hoia ära süstimist:
  kasuta parameetritega andmebaasipäringuid, turvalisi alamprotsesside API-sid ja selgelt määratletud teede
  piire.

4. **Päringumäära piiramine**:  
  Väärkasutuse vältimiseks ja serveriressursside õiglase kasutamise tagamiseks saavad MCP-serverid
  rakendada tööriistakutsete ja ressurssidele juurdepääsu päringumäära piiranguid. Piiranguid saab
  rakendada kasutaja, mandaadi, toimingu või kogu süsteemi tasandil.

Neid mehhanisme kombineerides pakub MCP turvalise aluse keelemudelite integreerimiseks väliste tööriistade ja andmeallikatega ning annab samal ajal kasutajatele ja arendajatele juurdepääsu ja kasutuse üle üksikasjaliku kontrolli.

## Protokollisõnumid ja suhtlusvoog

MCP-suhtluses kasutatakse struktureeritud **JSON-RPC 2.0** sõnumeid, et võimaldada hostide, klientide ja serverite selget ning usaldusväärset suhtlust. Protokoll määratleb eri tüüpi toimingute jaoks kindlad sõnumimustrid:

### Põhisõnumite tüübid

#### Päringu metaandmed ja avastamine

- **Päringupõhised metaandmed**: Iga `2026-07-28` päring on iseseisev.
  Protokolli versioon ja kliendi võimalused jaotises `_meta` on nõutavad. Kliendi
  identiteet (`clientInfo`) on SHOULD-taseme soovitus: selle kursuse näidetes saadetakse see
  tavapäraselt ja aktsepteeritakse ka ilma selleta päringuid. Kõik kolm on kliendi enda deklareeritud
  väited, mitte autentimine; ära kunagi autoriseeri päringut nende alusel. Seda
  sammu `identity-is-optional` 3.17 juhtmeprotokolli transkriptsioonis
  [kontrollib](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  .
- **`server/discover` Päring**: Hangib toetatud protokolliversioonid, serveri
  identiteedi, võimalused ja laiendused, kui klient neid vajab.
- **Streamable HTTP päised**: HTTP-päringud sisaldavad `MCP-Protocol-Version` ja
  `Mcp-Method`; `tools/call`, `resources/read`, samuti sisaldavad need `prompts/get` , mis vastab päringu keha
  `Mcp-Name`või ressursi `name` väärtusele. `uri`Protokolli päis
  peab vastama päringu keha versiooni metaandmetele.

Käepigistuse `initialize`/`notifications/initialized` ja protokollitaseme seansi ID-d kuuluvad
protokolli varasemate versioonide juurde ega kuulu MCP-sse `2026-07-28`.

#### Avastamissõnumid

- **`tools/list` Päring**: Avastab serveris saadaolevad tööriistad
- **`resources/list` Päring**: Loetleb saadaolevad ressursid (andmeallikad)
- **`prompts/list` Päring**: Hangib saadaolevad viibamallid

#### Täitmissõnumid

- **`tools/call` Päring**: Käivitab konkreetse tööriista etteantud parameetritega
- **`resources/read` Päring**: Hangib konkreetse ressursi sisu
- **`prompts/get` Päring**: Hangib valikuliste parameetritega viibamalli

#### Kliendipoolsed sisendipäringud

- **`elicitation/create`**: Server küsib kasutajalt kliendi kaudu sisendit
  liidest, töötledes samal ajal kliendi päringut.
- **`sampling/createMessage`**: Aegunud serveripäring LLM-i lõpetamiseks.
- **`roots/list`**: Aegunud serveripäring kliendi failisüsteemi juurkataloogide jaoks.

Versiooni `2026-07-28`korral kasutavad serverilt kliendile suunatud sisendipäringud mitme edasi-tagasi päringuga
`InputRequiredResult` mustrit, selle asemel et tugineda püsivale seansile.

#### Teavitussõnumid

Muudatusteatised nõuavad toetatud `subscriptions/listen` päringut, millel on
vastav lubamisfilter ja kinnitus. Neid ei edastata
kõigile ühendatud klientidele:

- **`notifications/tools/list_changed`**: Server teavitab klienti tööriistade muudatustest
- **`notifications/resources/list_changed`**: Server teavitab klienti ressursside muudatustest  
- **`notifications/prompts/list_changed`**: Server teavitab klienti viipade muudatustest

Päringuga seotud `notifications/progress` nõuab kliendilt edenemistõendit
ning jääb seotuks algse päringuga, mitte
muudatuste tellimise vooga. Lõpetatud vahemällu salvestatavad avastamis-, loendi- ja
ressursi lugemise tulemused nõuavad `ttlMs` ja `cacheScope`; kasuta reklaamitud
värskusreegleid ning eralda privaatsed vahemälud autoriseerimiskonteksti, mitte pelgalt
kasutaja järgi. Ära salvesta vahemällu MRTR-i vahetulemusi ega korduspäringute tulemusi, mis sisaldavad
`inputResponses` või `requestState`. Vaata
[tellimusi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
ja [vahemällu salvestamist](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Sõnumi struktuur

Kõik MCP-sõnumid järgivad JSON-RPC 2.0 vormingut ja sisaldavad järgmist:

- **Päringusõnumid**: Sisaldavad `id` ja `method`; kaasaegsed MCP-päringud nõuavad ka `params._meta`, kuigi JSON-RPC põhispetsifikatsioonis on see `params` valikuline
- **Vastussõnumid**: Sisaldavad `id` ja kas `result` või `error`  
- **Teavitussõnumid**: Sisaldavad `method` ja valikuline `params` (puudub `id` ning vastust ei oodata)

Edukad tulemiobjektid nõuavad samuti `resultType`: `"complete"` lõpptulemuse korral või
MRTR-i vahetulemuse korral. Puuduv `"input_required"` käsitle kui
`resultType` ainult varasema protokolliversiooni serverilt saadud väärtust `"complete"` ; 2026-07-28 server PEAB selle saatma. Klient PEAB käsitlema
tundmatut väärtust vigasena. Protokollivead
`resultType` kasutavad JSON-RPC
-i; tööriista täitmise tõrge võib selle asemel olla lõpetatud `error`tööriistatulemus, millel on
. Ära käsitle kumbagi eduka väljundina. `isError: true`Selline struktureeritud suhtlus tagab usaldusväärse, jälgitava ja laiendatava koostöö ning toetab täiustatud stsenaariume, näiteks reaalajas uuendusi, tööriistade aheldamist ja töökindlat veakäsitlust.

Ülesannete laiendus

### MCP-s

, Tasks on ametlik laiendus, mitte eksperimentaalne `2026-07-28`põhifunktsioon. See kasutab ümber kujundatud
elutsüklit ning `tasks/get`, `tasks/update`eemaldati. Eksperimentaalne
`tasks/cancel` Tasks API ei ühildu selle laiendusega tagasiühilduvalt. Vaata `tasks/list` MCP muudatused: 2026-07-28 spetsifikatsioon
`2025-11-25` Tasks
[pakuvad edasilükatud tulemuste hankimiseks ja oleku jälgimiseks püsivaid täitmise ümbriseid:](./mcp-2026-07-28.md).

**Pikaajalised toimingud** Kulukate arvutuste, töövoogude automatiseerimise ja paketttöötluse jälgimine
Edasilükatud tulemused

- **Küsitle ülesande olekut ja hangi tulemused, kui toimingud on lõpetatud**: Oleku jälgimine
- **Jälgi ülesande edenemist määratletud elutsükli olekute kaudu**: Mitmeetapilised toimingud
- **Toeta keerukaid töövooge, mis hõlmavad mitut suhtlusvooru**: Tasks pakendab standardsed MCP-päringud, et võimaldada asünkroonseid täitmismustreid toimingute jaoks, mida ei saa kohe lõpule viia.
- **Põhipunktid**: Arhitektuur

MCP kasutab klient-serveri arhitektuuri, kus hostid haldavad mitut serveriühendust klientidega

## Osalejad

- **Ökosüsteem hõlmab hoste**: tehisintellektirakendusi
- **, kliente**: protokolliühendusi (ja servereid)võimekuse pakkujaid (Transpordimehhanismid)Suhtlus toetab stdio-t (kohalikku)
- **ja Streamable**: HTTP-d (kaugühenduse) puhul; eraldiseisev GET-sündmuste voog on eemaldatud
  Põhiprimitiivid (Serverid pakuvad tööriistu); `2026-07-28` käivitatavaid funktsioone
- **, ressursse**: andmeallikaid (ja viipasid)malle (Kliendiprimitiivid)Elicitation võimaldab küsida kasutajalt sisendit, Sampling ja (Roots on säilitatud ainult aegunud ühilduvusfunktsioonidena)
- **Laiendused**: Ametlik Tasks-laiendus pakub pikaajaliste toimingute jaoks püsiva täitmise
  ümbriseid
- **Protokolli alus**: Põhineb JSON-RPC 2.0-l ja kasutab kuupäevapõhist versioonimist
  praegune:
- **Reaalajavõimalused**: Toetab lubamisega muudatuste tellimusi ja päringupõhiseid edenemisteatisi
  (Turvalisus esikohal `2026-07-28`)
- **Selgesõnaline kasutaja nõusolek, andmete privaatsuse kaitse ja turvaline transport on põhinõuded**: Harjutus
- **Harjuta ilma midagi installimata:**: Kasutaja palub assistendil liita 2 ja 3. Tuvasta selles stsenaariumis host, klient, server,

## tööriist, sisend ja tulemus.

Nimeta üks toiming, mida host peaks tegema enne olulise tagajärjega tööriistakutset.

1. Kavanda oma valdkonnas kasulik tööriist. Kirjuta selle nimi, sisendparameetrid,
   oodatav väljund ja olukord, kus mudel võiks selle kasutamist soovitada.
2. Kontrolli oma vastust
3. Assistendi rakendus on host, selle MCP-komponent
   on klient ja kalkulaatoriprogramm on server. Selle

**tööriist:** võtab vastu
ja `add` ning tagastab
. Host peaks toimingut näitama ja küsima kinnitust `2` siis, kui see on tundlik või oluliste tagajärgedega; server peab `3` päringu siiski autoriseerima. Sinu enda tööriista vastus võib olla teistsugune. `5`Järgmisena
Jätka
2026-07-28 redaktsiooniga

---

## et mõista

praegust päringumudelit ja tunda ära vanemad näited. Seejärel loo [esimene server](./mcp-2026-07-28.md) .
Turvalisuse õppetund
[järgneb sissejuhatavale praktilisele](../03-GettingStarted/01-first-server/README.md)õppejärjestusele.
[Järgmine](../02-Security/README.md) Vt
kursusejada.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
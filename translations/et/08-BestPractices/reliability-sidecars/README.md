# MCP-tööriistade turvalised korduskatsed: töökindluse külgkomponendi muster

Puuduv vastus ei tähenda, et toiming jäi tegemata. Klienditoe pileti tööriist
võib pileti luua `T-0001` ja seejärel ühenduse kaotada enne, kui klient näeb
tulemust. Kui klient proovib pimesi uuesti, võib see luua `T-0002`.

See õppetund näitab, kuidas seda ebakindlat tulemust ära tunda, kavandatud toimingu jaoks üht püsivat
identifikaatorit kasutada ja enne uuesti proovimist piletisüsteemi kontrollida.
Kaasas olev Pythoni harjutus töötab kohalikult standardteegi
ja SQLite’iga.

> See õppetund lähtub järgmisest spetsifikatsioonist: [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tase:** Kesktase. **Aeg:** 60–120 minutit, seadistamisele ja allalaadimisele kuluvat aega arvestamata.
See valikuline haru eeldab, et oled läbinud [MCP arenduse head tavad](../README.md);
dokumendiotsingu osa. Peaksid oskama lugeda Pythonit,
käivitada käske ning ära tunda MCP-tööriistu ja JSON-objekte. Pilvekontot
ega mudeli API-võtit pole vaja.

## Õpieesmärgid

Pärast seda õppetundi oskad:

- Selgitada, miks kadunud vastus ei tõesta, et kirjutustoiming nurjus.
- Eristada toiminguvõtit päringu-, ülesande- või pileti-ID-st.
- Kasutada kaasasolevaid teste, et võrrelda pimedat korduskatset kaitstud korduskatsega.
- Otsustada, millal tulemus kokku viia ja millal korduskatse asemel peatuda.
- Eristada ülesannete, tellimuste ja edenemise protokollipõhist taastamist
  enda külgkomponendi taastamisest.

## Miks tähendab ajalõpp „tulemus teadmata“

Oletame, et klient kutsub `create_support_ticket` toiminguvõtmega
`op-login-ticket-0001`. Toiminguvõti on ühe
kavandatud toimingu püsiv identifikaator, mida kasutatakse uuesti, kui toimingut tuleb korrata:

```mermaid
sequenceDiagram
    participant Client
    participant Tool as MCP tool
    participant Store as Operation store
    participant Tickets as Ticket system

    Client->>Tool: Create (op-login-ticket-0001)
    Tool->>Store: Claim key
    Store-->>Tool: Claimed
    Tool->>Tickets: Create ticket
    Tickets-->>Tool: Committed T-0001
    Tool--xClient: Reply lost
    Client->>Tool: Retry same key
    Tool->>Store: Read claim
    Tool->>Tickets: Find by key
    Tickets-->>Tool: Found T-0001
    Tool->>Store: Save verified result
    Tool-->>Client: Return T-0001
```

Ühendus katkeb pärast pileti salvestamist, kuid enne tulemuse saabumist.
Klient teab ainult seda, et vastus puudub. Ta ei tea, kas
pilet puudub. Toiminguvõtme taaskasutamine võimaldab tööriistal leida ja tagastada
`T-0001` selle asemel et uut luua `T-0002`.

## Mida teeb töökindluse külgkomponent

Töökindluse külgkomponent on rakenduskood, mis hoiab tööriista ümber taasteteavet.
See võib olla teek, vahevara, andmebaasil põhinev teenus või lihtsalt
tööriista teostuse osa. See ei pea olema eraldi protsess
ega ole MCP protokolli funktsioon.

Külgkomponendil on neli ülesannet:

1. salvestada kavandatud toiming enne välissüsteemi kutsumist;
2. lubada seda toimingut endale võtta ainult ühel töötajal;
3. jätta meelde piisavalt olekuteavet, et pärast krahhi taastuda; ja
4. ebakindla tulemuse korral kontrollida välissüsteemi.

MCP-s `2026-07-28`, puudub MCP-l
protokollitaseme seanss, nii et toiminguvõti on tavaline tööriistaargument,
mida toetab püsiv rakenduse olek. Sama muster toimib ka varasemate
MCP versioonidega.

## Neli ID-d, mis lahendavad eri probleeme

Need identifikaatorid on omavahel seotud, kuid neid ei saa üksteise asemel kasutada:

| Identifikaator | Mida see identifitseerib | Kas säilib korduskatsel? |
| --- | --- | --- |
| JSON-RPC ID | Üht päringut ja vastust | Ei; kasuta uut päringu ID-d |
| MCP ülesande ID | Üht pikaajalist ülesannet | Jah; säilita see küsitluseks |
| Toiminguvõti | Üht kavandatud toimingut | Jah; kasuta seda sama toimingu puhul uuesti |
| Pileti ID | Salvestatud tulemust | Jah; tagasta see pärast kontrollimist |

Edenemisteavitused ja jälgimiskontekst aitavad päringut jälgida.
Tühistamine palub tööl peatuda. Ükski neist ei takista topeltpiletit.

## Lisa kaitse

Loo toiminguvõti enne esimest tööriistakutset ja salvesta see koos
töövooga. Iga katse sama kavandatud pileti loomiseks kasutab sama võtit:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Teise kavandatud pileti jaoks loo uus võti. Tootmiskeskkonnas loo läbipaistmatu,
äraarvamatu väärtus, selle asemel et panna võtmesse kliendiandmeid.

Siin on pakutud MCP-tööriista definitsioon abifunktsiooni ümber loodud adapteri jaoks.
Allolev harjutus kutsub tavalisi Pythoni meetodeid: see ei registreeri seda
definitsiooni, valideeri neid skeeme ega paku MCP traadiprotokolli lõpp-punkti.

```json
{
  "name": "create_support_ticket",
  "title": "Create support ticket",
  "description": "Creates or recovers one support ticket for an operation key.",
  "inputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "operation_key": {
        "type": "string",
        "minLength": 16,
        "maxLength": 128,
        "description": "Stable key reused for the same intended action."
      },
      "title": {
        "type": "string",
        "minLength": 1,
        "maxLength": 200
      }
    },
    "required": ["operation_key", "title"],
    "additionalProperties": false
  },
  "outputSchema": {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
      "ticket_id": {
        "type": "string"
      },
      "operation_key": {
        "type": "string"
      },
      "status": {
        "type": "string",
        "const": "verified"
      }
    },
    "required": ["ticket_id", "operation_key", "status"],
    "additionalProperties": false
  }
}
```

Autenditud helistaja identiteet pärineb serveri kontekstist, mitte
mudeli antud tööriistasisendist. Piira iga salvestatud toiming järgmisega:

- see helistaja, rentnik või teenusekonto;
- tööriista nimi ja versioon; ning
- normaliseeritud sisendite räsi, mis määratleb välise toimingu.

Sisendi räsi vastab lihtsale küsimusele: „Kas see korduskatse küsib sama
piletit?“ Kui võti kuulub juba teise pealkirja juurde, lükka kutse tagasi.
Varasema tulemuse tagastamine muudetud sisendi korral peidaks lepinguvea.

Salvesta hõive ühe aatomilise andmebaasitoiminguga. „Aatomiline“ tähendab, et kaks töötajat
ei saa mõlemad näha tühja kirjet ega mõlemad omanikuks saada. Protsessisisene
lukk ei piisa, kui korduskatse võib jõuda teise serveri eksemplarini.

Töövoog loob võtme, kui toiming on `planned`. Seejärel salvestab näidis
järgmised olekud:

- `claimed`: üks töötaja on toimingu reserveerinud;
- `completed`: piletisüsteem tagastas tulemuse; ja
- `verified`: piletisüsteemist lugemine kinnitab tulemuse.

Krahhi korral võib salvestatud olekuks jääda `claimed` isegi pärast pileti
loomist. Käsitle iga mitteterminalset hõivet ebakindlana, kuni välised tõendid
selle lahendavad. Ära eelda, et `claimed` tähendab „midagi ei juhtunud“.

## Taastu enne korduskatset

Kui tööriistakutse nurjub, tee enne uue välise
kirjutustoimingu saatmist kindlaks, mida tead:

```mermaid
flowchart TD
    A[Tool call failed] --> B{Before the external call?}
    B -- Yes --> C[Fix the cause; retry only when appropriate]
    B -- No or unsure --> D[Check the ticket system]
    D --> E{What was found?}
    E -- One match --> F[Verify and return it]
    E -- Proven absent --> G{Is another attempt safe?}
    G -- Yes --> H[Retry with the same key]
    G -- No --> I[Stop for review]
    E -- Unknown/conflict --> I
```

Valideerimise nurjumine enne piletiteenuse API kutsumist on teadaolev nurjumine.
Ära korda sama vigase sisendiga katset: paranda see kõigepealt. Kui parandus muudab
kavandatud piletit, loo uue toimingu jaoks uus võti.

Kui päring võis piletisüsteemi jõuda, vii see kõigepealt kooskõlla.
Kooskõlla viimine tähendab salvestatud hõive võrdlemist autoriteetse pileti
kirjega. Tagasta olemasolev pilet, kui leitakse täpselt üks sobiv kirje.
Proovi uuesti ainult siis, kui pileti puudumine on kindel ja allavoolu leping
tagab, et uus katse on ohutu.

„Ei leitud“ ei ole alati kindel tulemus. Lõpuks kooskõlastuvusega
otsingut pakkuv teenusepakkuja võib vajada piiratud ooteaega ja uut kontrolli. Kui süsteemi ei saa
otsida, tulemused on vastuolulised või korduskatset ei saa turvaliselt deduplikeerida,
peatu ja teata `outcome unknown`. Seda nimetatakse vahel
„turvaliseks sulgumiseks“: töövoog keeldub oletamast.

## Tõendid, ülesanded ja tühistamine

Tööriista vastus ütleb, mida tööriist teatas. Salvestatud kontrollpunkt ütleb, mida
töövoog talletas. Kõige tugevamad tõendid pärinevad tulemust haldavast
süsteemist: selles näites piletisüsteemist tehtud lugemine, mis leiab täpselt ühe
sobiva pileti.

Sobita tõendid riskiga. Väikese riskiga teavituse puhul võib piisata
teenusepakkuja sõnumi ID-st. Maksed, juurutused ja hävitavad toimingud võivad
vajada teenusepakkuja oleku, pearaamatu või käsitsi ülevaatuse tõendeid.

MCP Tasks laiendus täiendab seda mustrit pikaajaliste tööde puhul. Ülesande
ID võimaldab kliendil pärast ühenduse katkemist küsitlemist jätkata, kuid see ei identifitseeri
piletit ega väldi selle dubleerimist. Kui Tasks on kasutusel, seostuvad identiteedid
järgmiselt:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Tühistamine on koostööaldis, mitte tagasipööramine. Pilet võidakse siiski luua
pärast tühistamise kinnitamist, seega vajab ebakindel tulemus endiselt
kooskõlla viimist.

## Taastu iga ootamisviisi korral

Külgkomponent vastab ühele küsimusele: kas mu kirjutustoiming läks läbi? MCP 2026-07-28 annab
kliendile töö ootamiseks veel kolm võimalust ning igaühe tõrked on erinevad. Ükski neist
ei vasta sellele küsimusele sinu eest:

| Muster | MCP mehhanism | Kasutatav voog | Kes selle käivitab | Mis juhtub tõrke korral | Mida klient järgmisena teeb | Harjutus |
| --- | --- | --- | --- | --- | --- | --- |
| **Küsi hiljem uuesti** | Tasks laiendus, `io.modelcontextprotocol/tasks`: beetalaiendus, mille kasutamisega liitud, mitte protokolli põhiosa. Kutse tagastab küsitlemiseks ülesande ID `tasks/get`. | Ühtki voogu ei hoita avatuna. Iga küsitlus on eraldi päring. | Klient deklareerib laienduse. Server otsustab iga päringu puhul, kas tagastada ülesanne. | A `tasks/cancel` kinnitatakse ajal, mil ülesanne on endiselt `working`. | Hoia ülesande ID toiminguvõtme kõrval. Pärast tühistamist vii asi enne uut kirjutustoimingut kooskõlla. | [Tasks-harjutus](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Anna teada, kui kataloog muutub** | Põhiosa `subscriptions/listen`. | Kuulamispäringu pikaajaline vastusevoog. | Klient, nimetades teavitustüübid, mida ta soovib. | Voog lõpeb ilma tulemuseta. Selle maasoleku ajal tehtud muudatust uuesti ei edastata. | Kuula uuesti uue päringu ID-ga ja loe seejärel uuesti kirjet, millest sõltud. | [Tellimuste harjutus](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Anna teada, kuidas selle päringuga läheb** | Põhiosa `notifications/progress` päringu jaoks `progressToken`. | Selle päringu vastusevoog. | Klient, saates `progressToken`. Server otsustab, kas sellest teada anda. | Vastus kaob pärast kirjutustoimingu käivitamist. | Saada uus päring uue päringu ID-ga ja kasuta **sama** toiminguvõtit. | [Tellimuste harjutus](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Hoia need kaks kihti lahus:

- **Protokollimehhanismid** määravad, millist päringut, voogu või käepidet järgmisena kasutad.
  Kadunud vastust ei saa jätkata: „Katkenud vastusevoog kaotab lennus oleva
  päringu; kliendid **PEAVAD** selle uue päringuna uuesti esitama, kasutades uut päringu
  ID-d“ ([muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Et pärast kuulamisvoo katkemist muutuste saamist jätkata, avad uue voo
  ja ülesande ID võimaldab uuesti küsitleda.
- **Kohalik külgkomponendi taastamine** on inseneritava: toiminguvõti,
  aatomiline hõive, kooskõlla viimine süsteemi põhiandmetega ning peatumine, kui
  tulemus on teadmata. Ainult see kiht väldib korduskatsega uue
  `T-0002`loomist. See töötab sinu koodis, olenemata protokolli käitumisest.

Allolevad jäljed pärinevad laboriharjutuste tegelikest käivitustest mälusiseste transpordikihtide kaudu, seega
ei näita need tegelikku võrguühenduse katkemist. Reaalajas voogedastuse
[õppetund](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
näitab iga jälge tervikuna koos nende salvestamise ja kontrollimise käskudega.
Iga väljavõte näitab ühel real üht sõnumit: `->` kliendilt serverile suunatud sõnumi puhul, `<-`
serverilt kliendile suunatud sõnumi puhul, `XX` testi vahendaja poolt kõrvale jäetud vastuse puhul ja `#` selle puhul, mida
kliendirakendus nägi. Väljavõtetest on välja jäetud `jsonrpc`, päringu metaandmed ja
mõned tulemuse väljad; selles õppetunnis on loetletud kõik väljajätted.

### Tühistamise kinnitus ei pööra toimingut tagasi

Failist [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kus `<taskId>` peidab juhusliku ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Mida see näitab:** server kinnitas tühistamise, kuid järgmine küsitlus näitas endiselt
. `working`Ülesannete
[spetsifikatsioon](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
ütleb, et olek "**VÕIB** jääda `working` (või mõneks muuks mitteterminaalseks olekuks)
pärast kinnitust ning **VÕIB** lõpuks jõuda mõne muu lõppolekuni kui
`cancelled` kui töö jõudis lõpetada enne, kui tühistamine mõjus.“ Kui
see töö oleks olnud pileti kirjutamine, tuleks tulemus ikkagi kooskõlla viia.

### Maha jäänud muudatust uuesti ei edastata

Failist [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
pärast seda, kui ühendus `A`kuulamisvoog `listen-1` katkes:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Mida see näitab:** uuel vool on uus ID ja uus kinnitus, kuid
ühtegi muudatust, mis jõustus ajal, mil ükski voog polnud avatud, näeb ainult lugemise kaudu.
Käsitle teavitust vihjena süsteemi põhiandmete lugemiseks, mitte muudatuste
logina.

### Kadunud vastuse korral kasuta sama toiminguvõtit

Failist [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
kus testi vahendaja jätab võtmega päringu vastuse saatmata `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Mida see näitab:** see on `T-0001` lugu päris MCP-sõnumites. Kirjutustoiming
toimus enne vastuse kadumist. Korduskatse on uus päring (ID-ga 4) ja sama
toiminguvõtmega, nii et server tagastab algse tulemuse, selle asemel et lisada
teist ülesannet. `-32001` on Pythoni SDK enda ajalõpukood, mitte spetsifikatsiooni viga.

## Käivita tõrgete sisestamise harjutus

Näidis kasutab kaht SQLite-faili: üks esindab toimingute salvestit ja
teine välist piletisüsteemi. Mõlemat faili hõlmavat tehingut pole.
Tõrge sisestatakse pärast pileti salvestamist, kuid enne seda, kui
külgkomponent lõpetamise salvestab.

Pythoni otsemeetod aktsepteerib `caller_id` autenditud serveri konteksti aseainena. Ära lisa
seda `caller_id` mudeli juhitava MCP sisendi
skeemi.

Enne testide käivitamist ennusta tulemust:

| Tee | Tulemus pärast korduskatset | Piletite arv |
| --- | --- | --- |
| Pime korduskatse | Loob `T-0002` pärast vastuse kadumist `T-0001` | 2 |
| Kaitstud korduskatse | Leiab ja tagastab `T-0001` | 1 |

Installige Python 3.13 koos selle standardse `sqlite3` mooduliga. Hoidla
juurkaustas käivitage:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windowsis toimivad samad käsud PowerShellis; vajaduse korral asendage
`python` käsuga `py -3.13`. Käsk lõpeb `Ran 6 tests` ja `OK`.
See loob ajutised SQLite-failid ja eemaldab need pärast teste.

Kui Pythonit ei leita, installige Python 3.13 ja avage terminal uuesti. Kui
käsk annab veateate `No module named 'sqlite3'`, kasutage Pythoni installi, mis
sisaldab SQLite'i. Kui teste ei leita, kontrollige, kas teie praegune kataloog on
`08-BestPractices/reliability-sidecars/python` ja käivitage käsk uuesti.

Kuus testi näitavad, et:

1. pime korduskatse loob duplikaadi;
2. vastuse kadumine koos taaskäivitusega taastab püsiva nõude põhjal ühe pileti;
3. kontrollitud korduskatse kasutab salvestatud tulemust uuesti;
4. muutunud sisend või vastuolulised välised tõendid lükatakse tagasi;
5. olemasolev nõue ilma väliste tõenditeta peatub turvaliselt; ja
6. samaaegsed nõuded lubavad ühe omaniku, ilma et kontrollitud tulemus halveneks.

Ava näidis:

- [Pythoni teostus](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministlikud testid](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Jälgi `test_guarded_retry_reconciles_after_response_loss` testfailis:
tuvasta, kus esimene kutse kaotab oma vastuse, kus taaskäivitatud sidecar
kasutab võtit uuesti ning piletiarvu ja lõppoleku kontrollid. Võrdle
seda `test_naive_retry_repeats_a_committed_effect`-ga. Seejärel selgita, miks uus
võti sama toimingu jaoks nurjaks kaitse.

Kontrolli oma selgitust: esimene kutse jätab püsiva `claimed` kirje
pärast pileti loomist. Taaskäivitatud sidecar leiab pileti sama võtme abil, tagastab
tagastab `T-0001`ja salvestab `verified`; piletiarv jääb
üheks. Uus võti tähistab teistsugust toimingut ega saa seda nõuet taastada.

Nüüd jälgi `test_existing_claim_without_evidence_does_not_repeat_effect` ja
`test_same_key_with_different_input_is_rejected`Igaühe kohta pane kirja
salvestatud olek või muutunud sisend, esile kutsutud erind ja see, kas luuakse teine
pilet. Võrdle märkmeid kontrollidega: ebakindel nõue
põhjustab `OperationInProgress`, muutunud sisend põhjustab `OperationKeyConflict`,
ja kumbki juhtum ei õigusta uue pileti loomist. Konflikti test kontrollib ka
et mittevastavad välised tõendid põhjustavad `ReconciliationConflict`.

Lõpuks visanda, kuidas sinu enda kirjutustoiming võiks otsida sihtkoha
kirjet toimingu võtme järgi. Kui sihtkoht ei suuda kindlaks teha, kas
see toimingu sooritas, kirjelda, kuidas annad operaatorile ebakindla tulemuse teada,
selle asemel et oletada.

Näidis jätab aegunud nõuete rendiperioodid tahtlikult välja. Tootmise ülevõtu
poliitika vajab piiratud kestusega rendiperioodi, aatomilist omandi üleandmist ja uut välist
kontrolli enne täitmist.

## Valikuline kogukonna teostus

Agent Enhancer Utilities on selle
rakendustaseme mustri üks kogukondlik teostus. Selle planeerija valib taastamisviisi, samal ajal kui selle
kontrollpunkt salvestab nõude ja ebakindla tulemuse olekud. Domeenitööriist või MCP
server teeb ja kontrollib endiselt tegelikku toimingut. See teenus ei kuulu
MCP spetsifikatsiooni ega ole selle õppetunni jaoks nõutav.

| Õppetunni mõiste | Agent Enhancer komponent | Oluline piirang |
| --- | --- | --- |
| Taasteplaan | `workflow-guard-planner` | Ei kutsu domeenitööriista |
| Nõue ja taastamine | `workflow-checkpoint` | `external_proof` jääb `false` |
| Sidecari täpne kordusesitus | `lab.invoke_tool` | Kasutab eraldi idempotentsusvõtit |
| Kontrolli tegelikku toimingut | Sihtkoha otsing/tagasiloetud andmed | Domeeni MCP vastutab selle eest |

Ühe sidecar-kutse täpseks korduskatseks `lab.invoke_tool` aktsepteerib välist
`idempotency_key`võti tähistab sidecar-kutset; see ei ole
äritoimingu `operation_key` võti, mida pileti jaoks kasutatakse.

Märgistatud avalik leping ja valikuline võrguühendusega näide on saadaval
siin:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planeerija ja näidis-domeeni näide](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Need lingid illustreerivad rakendustaseme mustrit. Need ei väida, et
hostitud teenus vastab MCP-le `2026-07-28`, ja kontrollpunkti olekut ei loeta kunagi
pileti väliseks tõendiks.

## Tootmiskeskkonna kontrollnimekiri

- [ ] Loo ja salvesta toimingu võti enne esimest välist katset.
- [ ] Seo võti kutsuja, tööriista versiooni ja normaliseeritud sisendi räsiga.
- [ ] Lükka olemasoleva võtme puhul muutunud sisend tagasi.
- [ ] Luba üks omanik aatomilise ühiskasutatava salvestusruumi toiminguga.
- [ ] Edasta võti allavoolu teenusepakkujale, kui see toetab idempotentsust.
- [ ] Lepita ebakindlad tulemused kokku enne uut kirjutustoimingut.
- [ ] Säilita kontrollitud tulemused ja tõendid kogu korduskatsete akna vältel.
- [ ] Peatu ülevaatuseks, kui välist tulemust ei saa turvaliselt kindlaks teha.

## Kokkuvõte ja järgmised sammud

Ajalõpp jätab kirjutustoimingu tulemuse teadmata. Hoia toimingu võti muutumatuna,
kontrolli sihtkoha kirjet ja peatu, kui tõendid puuduvad või on
vastuolulised. Kohalik näidis demonstreerib rakendustaseme taastumist, mitte MCP
lõpp-punkti ega täielikku tootmisteostust.

Eelmine: [MCP arenduse head tavad](../README.md).
Järgmine: [Juhtumiuuringud](../../09-CaseStudy/README.md).

## Viited

- [MCP spetsifikatsioon `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` tööriistajuhised](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks laiendus](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` tellimused](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` tühistamine](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 spetsifikatsioon](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
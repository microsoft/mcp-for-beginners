# Töödelda reaalajaandmeid MCP kaudu

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivitatavad näited kasutavad Pythonit **3.13.17** ja `mcp` **2.3.0** failist
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. etapp · edasijõudnuile · eeldatav kestus 60–120 minutit**, ilma seadistamise, allalaadimise
ja pilvetaristu ettevalmistamiseta. Läbi tuleb teha [Moodul 09](../../09-CaseStudy/README.md)
ja ette valmistada [kohalik testkeskkond](../README.md#run-and-validate).
Maakler on teenus, mis võtab rakenduste vahel vastu ja edastab sündmusi.
Pulsari tellimus määrab, kuidas tarbijad sõnumeid jagavad ja kinnitavad.
Serveri saadetud sündmused (SSE) võimaldavad serveril saata sündmusi HTTP kaudu.

## Õpieesmärgid

- Eristada maakleri andmevoogu MCP vastusevoost.
- Töödelda piiratud sündmuste kogumit päringupõhise edenemisteabega.
- Rakendada tagasisurvet, tühistamist, järjestamist ja taasesituse reegleid.
- Valida ülesande tunnuse, tellimuse ja päringu edenemisteabe vahel ning
  taastuda iga variandi tõrke korral.
- Kujundada Kafka/ja Pulsari integratsioon koostalitlusvõimelise MCP lõpp-punkti taga.

## Näite käivitamine

Alustage failiga `stream_observations` failis
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). See töötleb 1–10
sünteetilist vaatlust, teatab pärast igaüht edenemisest ja tagastab lõpliku
struktureeritud tulemuse. Sünteetilised väärtused on selgesõnalised testandmed, mitte
tootmiskeskkonna varuvariant maakleri tõrke korral.

Kataloogist `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

SDK kaudu tehtav test kontrollib vaatluste järjekorda ja kolme
edenemisteadet ning kontrollib lõplikku `resultType: "complete"`.
Kliendi väljundist otsige tulemust, mis sisaldab kolme vaatlust ja mille
järjestusväärtused on `0`, `1`ning `2`. Kui Pythoni importimine ebaõnnestub, aktiveerige
keskkond [mooduli seadistusjuhiste](../README.md#run-and-validate).
Järjekorra [adapter](../../../../05-AdvancedTopics/samples/queue_transport.py) näitab piiratud mahuga
ühe sõnumiga järjekordi ja deterministlikku transpordi puhastamist.

## Kolm eri voogu

| Voog | Eesmärk | Elutsükkel |
| --- | --- | --- |
| Maakleri teema | Püsivad sündmused ja kontrollpunktid | MCP-st sõltumatu |
| Tööriista vastuse/edenemisteave | Teavitab ühe toimingu käigust | See päring |
| `subscriptions/listen` | Lubatud muudatusteavitused | Üks POST-voog |

Ärge saatke suvalist telemeetriat MCP ressursimuudatusteavitustena ega jätke
tööriista päringut määramata ajaks avatuks üldise maakleritellimusena. Pakkuge
rakendusele sobivaid piiratud päringuid, hetktõmmiseid või serveri loodud kursoritunnuseid.
Tunnused peavad aeguma, olema tühistatavad ja iga kasutuskorra ajal autoriseeritud.

MCP-l pole kogu ühendust hõlmavat lähtestamist ega protokolliseanssi. Katkenud
vastusevoo korral läheb käimasolev päring kaotsi; praegune Streamable HTTP ei
jätka SSE sündmuste ID-de ega `Last-Event-ID`kaudu. Rakenduse kursor võib
võimaldada tahtlikku taasesitust, kuid see ei tähenda transpordi jätkatavust.

## Küsi hiljem uuesti, anna muudatusest teada või ütle, kuidas läheb

Kui klient ei saa lihtsalt vastust ära oodata, esitab ta ühe kolmest
küsimusest. MCP 2026-07-28 vastab igale neist eri mehhanismiga ja igaühel
on erinev tõrkeviis. Valige mehhanism küsimuse, mitte sõna
„voogedastus” järgi:

| Muster | MCP mehhanism | Kasutatav voog | Kes algatab | Mis juhtub tõrke korral | Mida klient järgmisena teeb | Praktikum |
| --- | --- | --- | --- | --- | --- | --- |
| **Küsi hiljem uuesti** | Tasks-laiendus, `io.modelcontextprotocol/tasks`. See on beetalaiendus, mille kasutamiseks tuleb sellega liituda; see pole põhiprotokolli osa. Väljakutse tagastab ülesande tunnuse; seejärel kasutate `tasks/get`, `tasks/update`ja `tasks/cancel`. | ühtegi voogu ei hoita avatuna. Iga küsitlus on lühike päring oma vastusega. | Klient annab laienduse kasutamisest teada. Server otsustab iga päringu puhul, kas tagastada tunnus. | Teise kutsuja `tasks/get` saab vastuseks `-32602`. `tasks/cancel` kinnitatakse ülesande endiselt `working`. | Salvestage ülesande ID püsivalt ja küsitlege aadressil `pollIntervalMs` kuni ülesanne jõuab lõppolekusse. | [Tasks-praktikum](../mcp-tasks/README.md#run-the-lab) |
| **Anna mulle teada, kui kataloog muutub** | Põhiprotokoll `subscriptions/listen`, koos filtritega, näiteks `toolsListChanged` või `resourceSubscriptions`, kinnitus ning tellimuse ID-ga märgistatud teavitused. | Kuulamispäringu enda pikaajaline vastusevoog. | Klient, nimetades soovitud teavituste tüübid. | Voog lõpeb ilma `subscriptions/listen` tulemuseta. Katkestuse ajal tehtud muudatust ei taasesitata. | Alustage kuulamist uuesti uue päringu ID-ga, oodake uut kinnitust ja lugege seejärel vajalik teave uuesti. | [Tellimuste praktikum](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Ütle, kuidas selle päringuga läheb** | Põhiprotokoll `notifications/progress`, mis seotakse `progressToken` abil päringuga, mille klient saatis `_meta`. | Selle ühe päringu vastusevoog. | Klient, saates `progressToken`. Server otsustab, kas edenemisest teatada. | Vastus läheb kaotsi pärast seda, kui edenemine jõudis tasemeni 2/2. Voogu ei jätkata ega vastust uuesti edastata. | Tulemi teadasaamiseks lugege see uuesti või saatke uue päringu ID-ga uus päring. Kirjutamisel saatke toimingu võti. | [Tellimuste praktikum, päringu voog](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Neid võib koos kasutada. Tellimuste praktikum hoiab kuulamisvoo avatuna,
samal ajal kui see kutsub edenemisest teatavat tööriista; klient eristab need kaks
järgmise abil: `subscriptionId` ja `progressToken`.

### Jälgede salvestamine ja kontrollimine

Kõik alltoodud tõrkejäljed pärinevad laborite enda serverikoodi tegelikust käivitamisest,
mitte käsitsi koostatud näitest. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) käivitab
iga stsenaariumi eraldi Pythoni protsessis, salvestab kõik sõnumid ja tekitab
ühe tõrke. Käivitage `05-AdvancedTopics/mcp-realtimestreaming/traces`abil järgmist:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` käivitab mõlemad praktikumid uuesti ja võrdleb uut salvestist salvestatud
testandmetega. See kuvab `Checked 3 fixtures: a fresh capture of each lab matches.`
Käivitage skript ilma suvandita `--check` et pärast praktikumi muutumist testandmed üle kirjutada.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) loeb ainult salvestatud testandmeid, seega
ei vaja võrguühendust. See lõpetab töö sõnumiga `Ran 19 tests` ja `OK`, kusjuures iga test on
nimetatud kontrollitava väite järgi, näiteks
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Iga väljavõte on lühendatud kujule, kus igas reas on üks sõnum:

- `->` tähistab kliendilt serverile saadetud sõnumit, `<-` serverilt kliendile saadetud sõnumit ning `XX` serveri
  sõnumit, mille testvahendus jättis edastamata.
- `#` read näitavad, mida kliendirakendus nägi, või millise sammu praktikum tegi.
- Väljavõtetest on välja jäetud `jsonrpc`, päringupõhine `_meta` (protokolli versioon,
  kliendi teave ja võimalused), vahemälu vihjed, TTL-id, ülesannete ajatemplid,
  `isError: false`, sisu `type`ja ressursi `uri` ning `mimeType` lugemistulemustes. Samuti on välja jäetud
  ja `server/discover` vahetused. Alles on jäetud `tools/list`
  ja tellimuse ID. Testandmetes `progressToken` on kõik sõnumid ning
  kontrollib iga väljavõtte rida nende vastu. `test_readme_excerpts_come_from_the_fixtures`
  Tõrkejälg: küsi hiljem uuesti

### Allikas:

tasks-ask-again-later.json [salvestatud](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
Pythoni Tasks-praktikumist [mälusisese Streamable HTTP kaudu. Iga](../mcp-tasks/solution/python/README.md)
ja `->` paar koosneb ühest POST-päringust ja selle `<-` HTTP-vastusest. Alice ja Bob on eraldi kliendid, kellel on oma kandjatõendid,
seega algab kummagi päringu ID väärtusest 1;
asendab juhusliku ülesande ID ja testandmed ei salvesta `server/discover`. `<taskId>`
päist. `Authorization`
Mida see näitab

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**ülesande tunnus pole autentimisvahend ja tühistamise:** kinnitus ei tähenda töö lõppu. Bobi päring lükatakse tagasi ja Alice'i ülesanne
jääb olekusse
kuni hilisem küsitlus näitab olekut `working` Vastuses `cancelled`.

kirjeldab `tasks/get` vastust ennast, `resultType: "complete"` aga
kirjeldab ülesannet. Need reeglid pärinevad `status` Tasks-spetsifikatsioonist
[Ülesande tühistamine](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [„Edu korral](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  PEAB server **kinnitama päringu tühja** tulemusega.” Ülesande vaadeldav olek
  VÕIB "**pärast kinnitust jääda olekusse** või mõnda muusse `working` (mittelõplikku olekusse
  .” „Tühistamine on) koostööpõhine
  **Päring annab märku kavatsusest ja server otsustab, kas**: ning millal sellele vastata.”
  Turvalisusega seotud kaalutlused
- [„Serverid](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  PEAVAD **iga** ülesandega seotud päringu puhul kontrollima autentimist ja autoriseerimist, et veenduda kliendi õiguses ülesandele juurde pääseda.”
  Ülesannete küsitlemine
  „Kliendid
- [PEAKSID](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  salvestama ülesannete ID-d püsivalt, et küsitlemist saaks **pärast krahhi või taaskäivitamist jätkata.”** Kui tegemist on „kehtetu või olematu
  ”-ga, siis spetsifikatsiooni

protokollivead `taskId`ütlevad: „Serverid
[PEAVAD](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
tagastama selle vea juhul, kui tegemist on **”-ga, see tähendab** . `tasks/get`Spetsifikatsioon ei määra viga teise kutsuja ülesande kohta. Sama `-32602`tagastamine on praktikumi
tava
`-32602` , et kutsuja ei saaks
[teada, kas kellegi teise ülesanne on olemas. Spetsifikatsioon lubab kliendil ka küsitlemise lõpetada, kui ta kutsub esile](../mcp-tasks/README.md#practice-in-this-lab). Kui tulemus on teie jaoks oluline, jätkake
küsitlemist: töö võib endiselt lõppeda olekus
Tõrkejälg: anna mulle teada, kui kataloog muutub `tasks/cancel`Allikas:
subscriptions-catalog-changes.json `completed`.

### salvestatud

Tellimuste praktikumist
[ametliku SDK mälusiseste voogude kaudu, mis edastavad samu sõnumeid kui](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
stdio. [, ja](../../03-GettingStarted/19-subscriptions/README.md)
on kolm kliendiühendust ühe serveri ja ühe tahvliga. Päringute ID-d pärinevad SDK-lt ning neid pole muudetud.
Mida see näitab `A`, `writer`uus kuulamisvoog saab uue ID ja uue `B` kinnituse, kuid mitte vahele jäänud muudatust. Klient saab muudatusest teada
ainult tahvlit uuesti lugedes, mille versioon muutus 0-lt 1-le.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Need reeglid pärinevad:** Tellimuste
lehelt:
`Missed during disconnect` Kinnitus
„Server

PEAB
[saatma](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
esimese sõnumina

- [mis sisaldab tellimuse ID-d](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  jaotises **Sujuv sulgemine** kui transport sulgub ilma lõpetamistulemuseta, „tähendab see ootamatut ühenduse katkemist, mida klient `notifications/subscriptions/acknowledged` VÕIB
  käsitleda ajendina uuesti `_meta` ühenduse loomiseks.” Stdio puhul „klient
  `io.modelcontextprotocol/subscriptionId`".
- [PEAB](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  tellimuste uuesti loomiseks
  uuesti saatma — server ei säilita tellimuste olekut ühenduste katkestuste vahel.” **Uues voos ei edastata vahele jäänud muudatust uuesti, seega saab klient järje peale, lugedes teabe uuesti pärast** uut kinnitust. Praktikum tellib ühe ressursi uuendused. Ka
  filtrid kasutavad sama kuulamisvoogu, kinnitust ja taastumist, kuid seda siin jäljes ei katsetata. **Tõrkejälg: ütle, kuidas selle päringuga läheb** Allikas: `subscriptions/listen` progress-request-status.json
  salvestatud tellimuste praktikumi
  ja

tööriistadest samade mälusiseste voogude kaudu. Ühendusel
on kuulamisvoog juba
avatud. Vahendus jätab edastamata kaks vastust: `toolsListChanged`, `promptsListChanged`tulemus pärast
`resourcesListChanged` mõlemat edenemisteavitust ning vastus võtmega päringule
. Seejärel teatab SDK ühe sekundi pikkuse ajalõpu korral

### Mida see näitab

edenemine jõudis tasemeni 2/2, kuid vastus ei saabunud, nii et [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
jälg `import_tasks` tööriistad `add_task` üle
sama mälusiseste voogude. Ühenduses `C` on juba kuulamisvoog
`listen-1` avatud. Vahendus jätab edastamata kaks vastust: `import_tasks` tulemus pärast
mõlemat edenemisteavitust ning vastus võtmega `add_task`päringule. SDK
ühe sekundi pikkune ajalõpp teatab seejärel `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Mida see näitab:** edenemine jõudis tasemeni 2/2, kuid vastus ei saabunud, mistõttu
edenemisteade andis kliendile teada, et töö käib, mitte seda, kuidas see lõppes. Klient
saab teada impordi tulemuse päringut lugedes ning proovib kirjutamist uuesti uue päringuna
(päringu ID-ga 4, mitte 3) sama toimingu võtmega, mida server teist korda ei rakenda
korda.

Need reeglid pärinevad spetsifikatsioonist:

- [Muudatuste logi, oluline muudatus 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Päringupõhised teavitused, näiteks `notifications/progress` ja
  `notifications/message` edastatakse jätkuvalt selle
  päringu vastusevoos, millega need seotud on, mitte `subscriptions/listen` voos.”
- [Muudatuste logi, oluline muudatus 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Katkise vastusevoo korral läheb pooleliolev päring kaotsi; kliendid **PEAVAD**
  saatma selle uuesti uue päringuna, millel on uus päringu ID.”
- [Edenemine](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Edenemisteavitused **PEAVAD** pärast lõpetamist lõppema.”
- [Tühistamine](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio puhul: „Klient **PEAB** saatma `notifications/cancelled`
  teavituse, mis viitab päringu ID-le.” Streamable HTTP puhul: „SSE
  vastusevoo sulgemine on tühistamissignaal.”

Nendes mälusisestes voogudes jagavad kuulamise uuendus ja edenemine, nagu stdio puhulgi,
ühte kanalit; `subscriptionId` ning `progressToken` hoiavad need lahus. Streamable HTTP korral liiguks
edenemine `tools/call` POST-päringu enda SSE
vastusevoos. `-32001` on Python SDK aegumiskoodi väärtus, mitte spetsifikatsiooni viga:
muudatuste logi jätab `-32000` väärtuse `-32019` rakenduse määrata. Väärtuse
`operation_key` argument on labori inseneritava, mitte protokolli
funktsioon; vt [töökindluse lisakomponendid](../../08-BestPractices/reliability-sidecars/README.md).

## Ühenda Kafka või Pulsar tööriista taha

Jäta standardne MCP-server avalikuks liideseks ja kasuta sisemiselt sõnumimaakleri
tarbijat. Kafka puhul määra teemade/partitsioonide autoriseerimine,
tarbijarühma omand, nihete kinnitamine ja duplikaatide käsitlemine. Pulsari puhul
määra tellimuse tüüp, kinnitused, negatiivsed kinnitused ja
uuestiedastuse reeglid. Ära luba mudeli etteantud teemal või tellimusel
lubatud loendist mööda minna.

Piira sisemiste järjekordade suurust ja kasuta piiramatu mälu asemel tagasisurvet.
Edasta tähtajad ja tühistamised ning sulge tarbijad elutsükli
puhastamisel. Hoia vastuvõtu kinnitus edukast töötlemisest lahus.
Salvesta turvaline kontrollpunkt alles siis, kui rakenduse invariandid on täidetud.
MCP ega sõnumimaakler ei taga automaatselt kõrvalmõju täpselt ühekordset rakendamist.

Asjade interneti puhul kasuta sündmuse aega ja arvesta hilinenud näitudega. Finants- või töökorralduslike
otsuste puhul ära samasta väikest latentsust õigsusega; määra aegunud andmete ja
järjestusest väljas andmete käsitlemise reeglid. Analüütika puhul eralda taasesituse/tagasitäitmise töökoormused
interaktiivsetest päringutest ja kaitse ühiseid kvoote.

## Piirangute katsetamine ja tõendusmaterjal

Asenda sünteetiliste vaatluste tootja enda hallatava sõnumimaakleriga, säilitades
piiratud tööriistaliidese. Katseta duplikaat- ja järjestusest väljas sündmusi, tarbija
tõrkeid, aegunud kursorit, tühistamist ja täis sisemist järjekorda. Mõõda
nii sündmuste otspunktidevahelist vanust kui ka päringute latentsust.

Kohalik näide katsetab MCP piiri; see ei tõenda reaalajas
Kafka/või Pulsari ühenduvust, püsivat taasesitust, pilves juurutamist, läbilaskevõimet ega
täielikku sündmuste töötlemise platvormi. Katseta neid ettevalmistatud sõnumimaakleritega.

Tõrkejälgedes kasutatakse mälusiseseid transpordiviise ja võltskella. Need ei näita
päris võrguühenduse katkemist, Streamable HTTP vastusevoo osalist katkemist
edenemise ajal ega C# Tasksi laborit.

## Kontroll ja kokkuvõte

Kas ühe tööriistakutse edenemisvoog on püsiv sõnumimaakleri tellimus?
Ei. See kuulub selle päringu juurde; püsiv taasesitus ja kontrollpunktid on eraldi
rakenduse ja sõnumimaakleri teemad. Kohalik näide töötleb piiratud
sünteetilist andmepaketti, mitte reaalajas sündmusi.

Server kinnitas sinu `tasks/cancel`. Kas töö on peatunud? Mitte
tingimata. Tühistamine on koostööpõhine, seega jätka küsitlemist, kui tulemus
on oluline. Ja kui kuulamisvoog katkeb, alusta uuesti kuulamist ja loe uuesti: uus
voog ei taasesita seda, millest ilma jäid.

## Järgmisena

**Eelmine:** [veebiotsing](../web-search-mcp/README.md) ·
**Järgmine:** [veebiotsing reaalajas](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
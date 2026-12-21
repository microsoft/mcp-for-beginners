# Apdorokite realiojo laiko duomenis per MCP

> Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Vykdomuose pavyzdžiuose naudojama Python **3.13.17** ir `mcp` **2.3.0** iš
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatyta trukmė – 60–120 minučių**, neįskaitant sąrankos, atsisiuntimų
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Tarpininkas yra paslauga, kuri priima įvykius ir paskirsto juos programoms.
Pulsar prenumerata apibrėžia, kaip vartotojai dalijasi pranešimais ir patvirtina jų gavimą.
Serverio siunčiami įvykiai (SSE) yra būdas serveriui siųsti įvykius per HTTP.

## Mokymosi tikslai

- Atskirkite tarpininko duomenų srautų perdavimą nuo MCP atsakymų srauto.
- Apdorokite riboto dydžio įvykių paketą su konkrečiai užklausai skirta eigos informacija.
- Taikykite srauto valdymo, atšaukimo, tvarkos ir pakartojimo strategijas.
- Pasirinkite užduoties rankenėlę, prenumeratą ar užklausos eigos informaciją ir
  atsigaukite po kiekvieno iš jų nesėkmės.
- Sukurkite Kafka/Pulsar integraciją, veikiančią per sąveikų MCP galinį tašką.

## Paleiskite pavyzdį

Pradėkite nuo `stream_observations` faile
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Jis apdoroja 1–10
sintetinių stebėjimų, po kiekvieno pateikia eigos informaciją ir grąžina galutinį
struktūrizuotą rezultatą. Sintetinės reikšmės yra aiškiai apibrėžti testiniai duomenys, o ne
atsarginis variantas gamybinėje aplinkoje sugedus tarpininkui.

Iš `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testas iškviečia funkciją per oficialųjį SDK, patikrina stebėjimų tvarką ir tris
eigos atnaujinimus, taip pat patikrina galutinį `resultType: "complete"`.
Kliento išvestyje ieškokite rezultato, kuriame yra trys stebėjimai su
sekos reikšmėmis `0`, `1`ir `2`. Jei nepavyksta importuoti Python modulio, aktyvinkite
aplinką iš [modulio sąrankos](../README.md#run-and-validate).
Eilės [adapteris](../../../../05-AdvancedTopics/samples/queue_transport.py) iliustruoja riboto dydžio
vieno pranešimo eiles ir deterministinį transporto išteklių išvalymą.

## Trys skirtingi srautai

| Srautas | Paskirtis | Trukmė |
| --- | --- | --- |
| Tarpininko tema | Patvarūs įvykiai ir kontroliniai taškai | Nepriklauso nuo MCP |
| Įrankio atsakymo/eigos informacija | Pranešti apie vienos operacijos eigą | Ta užklausa |
| `subscriptions/listen` | Pasirenkami pakeitimų pranešimai | Vienas POST srautas |

Nesiųskite savavališkos telemetrijos kaip MCP išteklių pakeitimų pranešimų ir nelaikykite
įrankio užklausos atvertos amžinai kaip bendros tarpininko prenumeratos. Pateikite ribotas
užklausas, momentines kopijas arba serverio sugeneruotas žymeklių rankenėles, tinkamas
programai. Rankenėlės turi galioti ribotą laiką, būti atšaukiamos, o jų prieigos teisės turi būti tikrinamos kiekvieną kartą jas naudojant.

MCP neturi visam ryšiui bendro inicijavimo ar protokolo seanso. Nutrūkus
atsakymų srautui, prarandama tuo metu vykdoma užklausa; dabartinė Streamable HTTP neatkuria srauto pagal SSE įvykių ID ir
arba `Last-Event-ID`. Programos žymeklis gali
palaikyti sąmoningą pakartojimą, tačiau tai nėra transporto lygmens tęsiamumas.

## Paklausk vėliau, pasakyk, kai pasikeis, arba papasakok, kaip sekasi

Kai klientas negali tiesiog laukti atsakymo, jis užduoda vieną iš trijų
klausimų. MCP 2026-07-28 į kiekvieną jų atsako skirtingu mechanizmu, ir kiekvienas
iš jų sugenda skirtingai. Rinkitės pagal užduodamą klausimą, o ne pagal žodį
„srautinis perdavimas“:

| Šablonas | MCP mechanizmas | Naudojamas srautas | Kas jį pradeda | Kas nutinka nesėkmės atveju | Ką klientas daro toliau | Praktinis darbas |
| --- | --- | --- | --- | --- | --- | --- |
| **Paklausti vėliau** | Užduočių plėtinys, `io.modelcontextprotocol/tasks`. Tai beta versijos plėtinys, kurį reikia pasirinkti, o ne pagrindinio protokolo dalis. Iškvietimas grąžina užduoties rankenėlę; tada naudojate `tasks/get`, `tasks/update`ir `tasks/cancel`. | Nėra palaikomo atviro srauto. Kiekviena apklausa yra trumpa užklausa su atskiru atsakymu. | Klientas nurodo plėtinį. Serveris kiekvienai užklausai atskirai nusprendžia, ar grąžinti rankenėlę. | Kito iškvietėjo `tasks/get` gauna `-32602`. `tasks/cancel` patvirtinamas, kol užduotis vis dar `working`. | Išsaugokite užduoties ID patvariojoje saugykloje ir apklauskite kas `pollIntervalMs` iki užduotis pasiekia galutinę būseną. | [Praktinis darbas su Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Pranešti, kai pasikeis katalogas** | Pagrindinės funkcijos `subscriptions/listen`, su filtrais, pavyzdžiui, `toolsListChanged` arba `resourceSubscriptions`, patvirtinimu ir prenumeratos ID pažymėtais pranešimais. | Ilgalaikis pačios klausymosi užklausos atsakymų srautas. | Klientas, nurodydamas norimų pranešimų tipus. | Srautas baigiasi be `subscriptions/listen` rezultato. Jam neveikiant atlikti pakeitimai neatkuriami. | Pradėkite klausytis iš naujo su nauju užklausos ID, palaukite naujo patvirtinimo, tada iš naujo perskaitykite tai, nuo ko priklausote. | [Praktinis darbas su prenumeratomis](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Pranešti, kaip vyksta ši užklausa** | Pagrindinės funkcijos `notifications/progress`, susiejamos su `progressToken` kurį užklausa išsiuntė naudodama `_meta`. | Vienos konkrečios užklausos atsakymų srautas. | Klientas, išsiųsdamas `progressToken`. Serveris nusprendžia, ar teikti pranešimus. | Atsakymas prarandamas, kai eigos informacija jau pasiekė 2 iš 2. Srautas neatnaujinamas ir atsakymas nepateikiamas iš naujo. | Iš naujo perskaitykite, kad sužinotumėte rezultatą, arba siųskite naują užklausą su nauju užklausos ID. Rašymo operacijai nurodykite operacijos raktą. | [Praktinis darbas su prenumeratomis, iškvietimų srautas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Galite juos naudoti kartu. Praktiniame darbe su prenumeratomis klausymosi srautas paliekamas atviras,
o tuo pat metu iškviečiamas įrankis, teikiantis eigos informaciją; klientas šiuos du dalykus atskiria
pagal `subscriptionId` ir `progressToken`.

### Užfiksuokite ir patikrinkite pėdsakus

Kiekvienas toliau pateiktas nesėkmės pėdsakas gautas realiai paleidus pačių praktinių darbų serverio kodą,
o ne parašytas ranka. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) paleidžia
kiekvieną scenarijų atskirame Python procese, įrašo kiekvieną pranešimą ir sukelia
vieną nesėkmę. Paleiskite `05-AdvancedTopics/mcp-realtimestreaming/traces`, kad:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` iš naujo paleistumėte abu praktinius darbus ir palygintumėte naują fiksuotą išklotinę su išsaugotais
testiniais duomenimis. Jis išveda `Checked 3 fixtures: a fresh capture of each lab matches.`
Paleiskite scenarijų be `--check` kad po praktinio darbo pakeitimų perrašytumėte testinius duomenis.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) nuskaito tik išsaugotus testinius duomenis, todėl
jam nereikia tinklo. Pabaigoje pateikiami `Ran 19 tests` ir `OK`, o kiekvienas testas
pavadintas pagal tikrinamą teiginį, pavyzdžiui,
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Kiekviena ištrauka sutrumpinta iki vienos eilutės kiekvienam pranešimui:

- `->` reiškia iš kliento į serverį, `<-` reiškia iš serverio į klientą, o `XX` yra serverio
  pranešimas, kurį bandomasis tarpinis serveris atmetė.
- `#` eilutės rodo, ką matė kliento programa, arba kurį veiksmą atliko praktinis darbas.
- Ištraukose nėra `jsonrpc`, t. y. kiekvienai užklausai skirtos `_meta` (protokolo versijos,
  kliento informacijos ir galimybių), talpyklos užuominų, TTL, užduočių laiko žymų,
  `isError: false`, turinio `type`, taip pat ištekliaus `uri` ir `mimeType` skaitymo rezultatų
  . Jose taip pat nėra `server/discover` ir `tools/list`
  apsikeitimo pranešimais. Jose palikti `progressToken` ir prenumeratos ID. Testiniuose duomenyse
  yra visi pranešimai, o `test_readme_excerpts_come_from_the_fixtures`
  pagal juos tikrinama kiekviena ištraukos eilutė.

### Nesėkmės pėdsakas: paklausti vėliau

Šaltinis: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
užfiksuotas iš [Python praktinio darbo su Tasks](../mcp-tasks/solution/python/README.md)
per Streamable HTTP atmintyje. Kiekviena `->` ir `<-` pora yra vienas POST ir jo
HTTP atsakymas. Alice ir Bob yra atskiri klientai, turintys savus bearer
žetonus, todėl kiekvienas jų pradeda nuo užklausos ID 1, o `server/discover`. `<taskId>`
pakeičia atsitiktinį užduoties ID; testiniuose duomenyse niekada nefiksuojama `Authorization`
antraštė.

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

**Ką tai rodo:** užduoties rankenėlė nėra prisijungimo duomuo, o atšaukimo
patvirtinimas nereiškia, kad darbas baigtas. Bobui atsisakoma, o Alice užduotis
lieka būsenoje `working` iki vėlesnė apklausa parodo `cancelled`.

Atsakyme `tasks/get` , `resultType: "complete"` apibūdina patį atsakymą,
o `status` apibūdina užduotį. Šios taisyklės pateiktos
[Tasks specifikacijoje](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Užduoties atšaukimas](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „Sėkmės atveju serveris **PRIVALO** patvirtinti užklausą tuščiu
  rezultatu.“ Stebima užduoties būsena "**GALI** likti `working` (arba kita
  negalutine būsena) po patvirtinimo.“ „Atšaukimas yra
  **kooperacinis**: Užklausa signalizuoja ketinimą, o serveris nusprendžia, ar
  ir kada į jį atsižvelgti.“
- [Saugumo aspektai](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Serveriai **PRIVALO** atlikti autentifikavimo ir prieigos teisių patikras kiekvienoje su užduotimi
  susijusioje užklausoje, kad įsitikintų, jog klientas turi teisę pasiekti
  užduotį.“
- [Užduoties apklausa](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Klientai **TURĖTŲ** išsaugoti užduočių ID patvariojoje saugykloje, kad apklausą būtų galima
  tęsti po gedimo arba paleidimo iš naujo.“

Jei nurodoma „Netinkamas arba neegzistuojantis `taskId`“, specifikacijoje pateikiamos
[protokolo klaidos](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
teigiama: „Serveriai **PRIVALO** grąžinti šią klaidą, kai `tasks/get`“, t. y. `-32602`. Specifikacijoje
neapibrėžta klaida, skirta kito iškvietėjo užduočiai. Grąžinti tą pačią
`-32602` klaidą yra šio praktinio darbo
[praktika](../mcp-tasks/README.md#practice-in-this-lab), todėl iškvietėjas negali
sužinoti, ar egzistuoja kieno nors kito užduotis. Specifikacija taip pat leidžia klientui nustoti
apklausti, kai jis iškviečia `tasks/cancel`. Jei jums svarbus rezultatas, toliau
apklauskite: darbas vis tiek gali būti užbaigtas kaip `completed`.

### Nesėkmės pėdsakas: pranešti, kai pasikeis katalogas

Šaltinis:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
užfiksuotas iš [praktinio darbo su prenumeratomis](../../03-GettingStarted/19-subscriptions/README.md)
naudojant oficialiojo SDK atminties srautus, kuriais perduodami tie patys pranešimai kaip ir
stdio. `A`, `writer`, o `B` yra trys kliento ryšiai su vienu serveriu ir
viena lenta. Užklausų ID yra paties SDK sugeneruoti ir niekas neužmaskuota.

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

**Ką tai rodo:** naujas klausymosi srautas gauna naują ID ir naują
patvirtinimą, tačiau ne praleistą pakeitimą. Klientas apie
`Missed during disconnect` jį sužino tik iš naujo perskaitęs lentą, kurios versija pasikeitė iš
0 į 1.

Šios taisyklės pateiktos
[Prenumeratų](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
puslapyje:

- [Patvirtinimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Serveris **PRIVALO** siųsti `notifications/subscriptions/acknowledged` kaip
  pirmąjį pranešimą, kuriame nurodytas prenumeratos ID, `_meta` pagal
  `io.modelcontextprotocol/subscriptionId`".
- [Grakštus uždarymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  Transporto uždarymas negavus užbaigimo rezultato „reiškia
  netikėtą atsijungimą, kurį klientas **GALI** laikyti priežastimi
  prisijungti iš naujo.“ Naudojant stdio, „klientas **PRIVALO** išsiųsti iš naujo `subscriptions/listen` kad
  atkurtų prenumeratas – serveris neišsaugo prenumeratos būsenos
  po pakartotinio prisijungimo.“

Naujame sraute praleistas pakeitimas nepateikiamas iš naujo, todėl klientas pasiveja perskaitydamas duomenis po
naujo patvirtinimo. Praktiniame darbe prenumeruojami vieno ištekliaus atnaujinimai. Ištekliaus
ir `toolsListChanged`, `promptsListChanged`, o
`resourcesListChanged` filtrai naudoja tą patį klausymosi srautą, patvirtinimą ir
atkūrimą, tačiau šiame pėdsake jie netikrinami.

### Nesėkmės pėdsakas: pranešti, kaip vyksta ši užklausa

Šaltinis: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
užfiksuotas iš praktinio darbo su prenumeratomis `import_tasks` ir `add_task` įrankių per
tuos pačius atminties srautus. Ryšys `C` jau turi atvirą klausymosi srautą
`listen-1` . Tarpinis serveris atmeta du atsakymus: `import_tasks` rezultatą po
abiejų eigos pranešimų ir atsakymą į raktu pažymėtą `add_task`. SDK
vienos sekundės skirtasis laikas tada pateikia `-32001`.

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

**Ką tai rodo:** eigos informacija pasiekė 2 iš 2, tačiau atsakymas taip ir neatėjo, todėl
eigos pranešimas klientui parodė, kad darbas vyksta, bet ne kaip jis baigėsi. Klientas
sužino importavimo rezultatą jį perskaitęs, o rašymo užklausą pakartoja kaip naują užklausą
(ID 4, o ne 3) su tuo pačiu operacijos raktu, kurio serveris neapdoroja
du kartus.

Šios taisyklės pateiktos specifikacijoje:

- [Pakeitimų žurnalas, esminis pakeitimas 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Užklausos apimties pranešimai, pavyzdžiui, `notifications/progress` ir
  `notifications/message` toliau siunčiami
  užklausos, su kuria jie susiję, atsako srautu, o ne `subscriptions/listen` srautu.“
- [Pakeitimų žurnalas, esminis pakeitimas 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Sugedus atsako srautui, prarandama vykdoma užklausa; klientai **PRIVALO**
  pateikti ją iš naujo kaip naują užklausą su nauju užklausos ID.“
- [Eiga](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Eigos pranešimai **PRIVALO** liautis siunčiami užklausai pasibaigus.“
- [Atšaukimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  naudojant stdio, „Klientas **PRIVALO** siųsti `notifications/cancelled`
  pranešimą, kuriame nurodomas užklausos ID.“ Naudojant Streamable HTTP, „uždarius
  SSE atsako srautą, užklausa atšaukiama.“

Šiuose atmintyje esančiuose srautuose, kaip ir naudojant stdio, klausymosi atnaujinimas ir eigos pranešimai
naudoja tą patį kanalą; `subscriptionId` o `progressToken` juos reikia atskirti. Naudojant
Streamable HTTP, eigos pranešimai būtų siunčiami `tools/call` paties POST SSE
atsako srautu. `-32001` yra Python SDK skirtojo laiko kodas, o ne specifikacijos klaida:
pakeitimų žurnale palikta `-32000` palikti `-32019` įgyvendinimo nuožiūrai. Pats
`operation_key` argumentas yra laboratorinio darbo inžinerinė praktika, o ne protokolo
funkcija; žr. [patikimumo papildomus modulius](../../08-BestPractices/reliability-sidecars/README.md).

## Prijunkite Kafka arba Pulsar prie įrankio

Palikite standartinį MCP serverį viešąja sąsaja, o viduje naudokite tarpininką
vartotojams. Kafka atveju apibrėžkite temų/skaidinių autorizavimą,
vartotojų grupių nuosavybę, poslinkių patvirtinimą ir dublikatų tvarkymą. Pulsar atveju
apibrėžkite prenumeratos tipą, patvirtinimus, neigiamus patvirtinimus ir
pakartotinio pristatymo politiką. Neleiskite modeliui pateikta tema ar prenumerata apeiti
leidžiamų reikšmių sąrašo.

Apribokite vidinių eilių dydį ir naudokite apkrovos valdymą, o ne neribotą atmintį.
Perduokite terminus ir atšaukimą, o gyvavimo ciklo
valymo metu uždarykite vartotojus. Atskirai žymėkite gavimo patvirtinimą ir sėkmingą apdorojimą.
Saugų kontrolinį tašką užfiksuokite tik tada, kai įvykdyta jūsų programos invarianto sąlyga.
Nei MCP, nei tarpininkas automatiškai negarantuoja, kad šalutinis poveikis bus įvykdytas lygiai vieną kartą.

IoT sistemose naudokite įvykio laiką ir toleruokite vėluojančius rodmenis. Priimant finansinius ar operacinius
sprendimus, nelaikykite mažos delsos teisingumo įrodymu; apibrėžkite pasenusių duomenų ir
ne eilės tvarka gautų duomenų tvarkymo politiką. Analitikoje atskirkite pakartotinį apdorojimą/ir istorinių duomenų užpildymo užduotis nuo
interaktyvių užklausų ir apsaugokite bendras kvotas.

## Ribų tikrinimas ir įrodymai

Vietoj sintetinių stebėjimų duomenų generatoriaus naudokite savo valdomą tarpininką, išlaikydami
apribotą įrankio sąsają. Išbandykite pasikartojančius ir ne eilės tvarka gautus įvykius, vartotojo
gedimą, pasibaigusį žymeklį, atšaukimą ir pilną vidinę eilę. Matuokite
ne tik užklausos delsą, bet ir įvykių amžių nuo pradžios iki pabaigos.

Vietinis pavyzdys išbando MCP sąsają, bet neįrodo veikiančio
Kafka/ar Pulsar ryšio, patvaraus pakartotinio apdorojimo, diegimo debesijoje, našumo ar
visavertės įvykių apdorojimo platformos veikimo. Tai išbandykite naudodami paruoštus tarpininkus.

Gedimų pėdsakai sukurti naudojant atmintyje esančius transportus ir netikrą laikrodį. Jie neparodo
tikro tinklo nutrūkimo, dalinio Streamable HTTP atsako srauto nutrūkimo
eigos metu ar C# užduočių laboratorinio darbo.

## Patikrinimas ir apibendrinimas

Ar vieno įrankio iškvietimo eigos srautas yra patvari tarpininko prenumerata?
Ne. Jis priklauso tai užklausai; patvarus pakartotinis apdorojimas ir kontroliniai taškai yra atskiri
programos ir tarpininko klausimai. Vietinis pavyzdys apdoroja ribotą
sintetinį paketą, o ne tiesioginius įvykius.

Serveris patvirtino jūsų `tasks/cancel`. Ar darbas sustojo? Nebūtinai.
Atšaukimas yra bendradarbiavimo principu veikiantis procesas, todėl, jei svarbus rezultatas, toliau klauskite apie būseną.
O jei jūsų klausymosi srautas nutrūktų, klausykitės iš naujo ir dar kartą perskaitykite: naujas
srautas neatkurs to, ką praleidote.

## Kas toliau

**Ankstesnis:** [paieška žiniatinklyje](../web-search-mcp/README.md) ·
**Kitas:** [paieška žiniatinklyje realiuoju laiku](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
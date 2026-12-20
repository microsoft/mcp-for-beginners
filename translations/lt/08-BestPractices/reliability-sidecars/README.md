# Saugūs MCP įrankių pakartotiniai bandymai: patikimumo pagalbinio komponento šablonas

Negautas atsakymas nereiškia, kad veiksmas neatliktas. Pagalbos užklausų įrankis
gali sukurti užklausą `T-0001` ir tada prarasti ryšį, kol klientas dar negavo
rezultato. Jei klientas aklai bandys dar kartą, jis gali sukurti `T-0002`.

Šioje pamokoje parodoma, kaip atpažinti tokį neaiškų rezultatą, išlaikyti vieną nekintantį
numatyto veiksmo identifikatorių ir prieš bandant dar kartą patikrinti užklausų sistemą.
Pridedamas Python pratimas vykdomas vietoje, naudojant standartinę biblioteką
ir SQLite.

> Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 60–120 minučių, neįskaitant paruošimo ir atsisiuntimų.
Ši pasirenkama dalis papildo [MCP kūrimo gerąją praktiką](../README.md);
ir pirmiausia užbaigia dokumentų paiešką. Turėtumėte mokėti skaityti Python kodą,
vykdyti komandas ir atpažinti MCP įrankius bei JSON objektus. Debesijos paskyros
arba modelio API rakto nereikia.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Paaiškinti, kodėl prarastas atsakymas neįrodo, kad įrašymo veiksmas nepavyko.
- Atskirti operacijos raktą nuo užklausos, užduoties ar bilieto ID.
- Naudodami pateiktus testus palyginti aklą pakartotinį bandymą su apsaugotu bandymu.
- Nuspręsti, kada sutikrinti rezultatą, o kada sustoti, užuot bandžius dar kartą.
- Atskirti protokolo atkūrimo mechanizmus, taikomus užduotims, prenumeratoms ir eigai, nuo
  savo pagalbinio komponento atkūrimo mechanizmų.

## Kodėl skirtasis laikas reiškia „rezultatas nežinomas“

Tarkime, klientas iškviečia `create_support_ticket` su operacijos raktu
`op-login-ticket-0001`. Operacijos raktas yra nekintantis vieno
numatyto veiksmo identifikatorius, naudojamas pakartotinai, jei tą veiksmą reikia atlikti dar kartą:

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

Ryšys nutrūksta po to, kai bilietas įrašomas, bet prieš gaunant rezultatą.
Klientas žino tik tiek, kad atsakymo nėra. Jis nežino, ar
bilieto nėra. Pakartotinai naudojant operacijos raktą, įrankis gali surasti ir grąžinti
`T-0001` užuot sukūręs `T-0002`.

## Ką daro patikimumo pagalbinis komponentas

Patikimumo pagalbinis komponentas – tai programos kodas, kuris aplink
įrankį išsaugo atkūrimo būseną. Tai gali būti biblioteka, tarpinė programinė įranga, duomenų bazę naudojanti paslauga arba tiesiog
įrankio įgyvendinimo dalis. Tai nebūtinai atskiras procesas,
ir tai nėra MCP protokolo funkcija.

Pagalbinis komponentas atlieka keturias užduotis:

1. prieš kviesdamas išorinę sistemą išsaugo numatytą veiksmą;
2. leidžia tik vienam darbuotojui perimti tą veiksmą;
3. išsaugo pakankamai būsenos, kad būtų galima atkurti veikimą po gedimo; ir
4. esant neaiškiam rezultatui patikrina išorinę sistemą.

MCP `2026-07-28`atveju
protokolo lygmens sesijos nėra, todėl operacijos raktas yra įprastas įrankio argumentas,
kurį palaiko patvari programos būsena. Tas pats šablonas veikia ir su ankstesnėmis
MCP versijomis.

## Keturi ID, sprendžiantys skirtingas problemas

Šie identifikatoriai susiję, bet nėra tarpusavyje pakeičiami:

| Identifikatorius | Ką jis identifikuoja | Ar išlieka pakartojus bandymą? |
| --- | --- | --- |
| JSON-RPC ID | Vieną užklausą ir atsakymą | Ne; naudokite naują užklausos ID |
| MCP užduoties ID | Vieną ilgai vykdomą užduotį | Taip; palikite jį apklausoms |
| Operacijos raktas | Vieną numatytą veiksmą | Taip; tam veiksmui naudokite jį pakartotinai |
| Bilieto ID | Išsaugotą rezultatą | Taip; grąžinkite jį patikrinę |

Eigos pranešimai ir sekimo kontekstas padeda stebėti užklausą.
Atšaukimu prašoma sustabdyti darbą. Nė vienas iš jų neapsaugo nuo pasikartojančio bilieto sukūrimo.

## Sukurkite apsaugą

Prieš pirmą įrankio iškvietimą sukurkite operacijos raktą ir išsaugokite jį kartu su
darbo eiga. Kiekvienam bandymui sukurti tą patį numatytą bilietą naudojamas tas pats raktas:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Kitam numatytam bilietui reikia naujo rakto. Gamybinėje aplinkoje generuokite nepermatomą,
sunkiai atspėjamą reikšmę, o ne įtraukite į raktą kliento duomenis.

Štai siūlomas MCP įrankio aprašas, skirtas pagalbinio įrankio adapteriui.
Toliau pateiktame pratime kviečiami įprasti Python metodai: šis aprašas neregistruojamas,
šios schemos netikrinamos ir MCP ryšio sąsaja neatskleidžiama.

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

Autentifikuoto skambintojo tapatybė gaunama iš serverio konteksto, o ne iš
modelio pateiktos įrankio įvesties. Kiekvieną išsaugotą operaciją susiekite su:

- tuo skambintoju, nuomininku arba paslaugos paskyra;
- įrankio pavadinimu ir versija; ir
- normalizuotų įvesčių, apibrėžiančių išorinį veiksmą, maiša.

Įvesčių maiša atsako į paprastą klausimą: „Ar šiuo pakartotiniu bandymu prašoma sukurti tą patį
bilietą?“ Jei raktas jau susietas su kitu pavadinimu, atmeskite iškvietimą.
Grąžinus ankstesnį rezultatą, kai įvestis pasikeitė, būtų paslėpta sutarties klaida.

Išsaugokite užraktą atlikdami vieną atominę duomenų bazės operaciją. „Atominė“ reiškia, kad du darbuotojai
negali abu pastebėti tuščio įrašo ir abu tapti jo savininkais. Vietinio proceso
užrakto nepakanka, kai pakartotinį bandymą gali gauti kitas serverio egzempliorius.

Darbo eiga sukuria raktą tuo metu, kai veiksmas yra `planned`. Tada pavyzdyje
išsaugomos šios būsenos:

- `claimed`: vienas darbuotojas rezervavo operaciją;
- `completed`: bilietų sistema grąžino rezultatą; ir
- `verified`: skaitant iš bilietų sistemos rezultatas patvirtinamas.

Dėl gedimo išsaugota būsena gali likti `claimed` net ir po to, kai bilietas buvo
sukurtas. Kiekvieną neterminalinį užraktą laikykite neapibrėžtu, kol jį išspręs išoriniai įrodymai.
Nemanykite, kad `claimed` reiškia „nieko neįvyko“.

## Atkurkite būseną prieš bandydami dar kartą

Kai įrankio iškvietimas nepavyksta, prieš siųsdami kitą išorinį įrašymo veiksmą nustatykite, kas žinoma:
ką žinote:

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

Patikra, nepavykusi prieš iškviečiant bilietų API, reiškia aiškiai žinomą nesėkmę.
Nekartokite bandymo su ta pačia netinkama įvestimi: pirmiausia ją pataisykite. Jei pataisius pasikeičia
numatytas bilietas, sukurkite naują raktą tam naujam veiksmui.

Jei užklausa galėjo pasiekti bilietų sistemą, pirmiausia sutikrinkite rezultatą.
Sutikrinimas – tai išsaugoto užrakto palyginimas su autoritetingu bilieto
įrašu. Grąžinkite esamą bilietą, jei randamas tiksliai vienas atitinkantis įrašas.
Bandykite dar kartą tik tada, kai tikrai nustatyta, kad bilieto nėra, o žemesnio lygmens sutartis
užtikrina, kad kitas bandymas yra saugus.

„Nerasta“ ne visada reiškia galutinį atsakymą. Jei teikėjo paieška užtikrina tik eventualų
nuoseklumą, gali reikėti trumpai palaukti ir patikrinti dar kartą. Jei sistemoje negalima atlikti
paieškos, gaunami prieštaringi rezultatai arba negalima saugiai pašalinti kito
bandymo dublikatų, sustokite ir praneškite `outcome unknown`. Toks sustojimas kartais vadinamas
„saugiu užsidarymu“: darbo eiga atsisako spėlioti.

## Įrodymai, užduotys ir atšaukimas

Įrankio atsakyme nurodoma, ką pranešė įrankis. Išsaugotame kontroliniame taške nurodoma, ką
užfiksavo darbo eiga. Patikimiausi įrodymai gaunami iš rezultatą valdančios
sistemos: šiame pavyzdyje – iš bilietų sistemos, kurioje randamas tiksliai vienas
atitinkantis bilietas.

Įrodymus rinkite atsižvelgdami į riziką. Mažos rizikos pranešimui gali pakakti teikėjo
pranešimo ID. Mokėjimams, diegimams ir naikinamiesiems veiksmams gali
reikėti teikėjo būsenos, apskaitos žurnalo arba rankinės peržiūros įrodymų.

MCP Tasks plėtinys papildo šį šabloną, kai darbas vykdomas ilgai. Užduoties
ID leidžia klientui po ryšio nutrūkimo tęsti apklausas, bet jis neidentifikuoja
ir nepašalina paties bilieto dublikatų. Kai naudojamas Tasks, identifikatoriai susiejami
taip:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Atšaukimas yra bendradarbiavimu pagrįstas veiksmas, o ne atšaukimas į pradinę būseną. Bilietas vis tiek gali būti sukurtas
net ir patvirtinus atšaukimą, todėl neaiškų rezultatą vis tiek reikia
sutikrinti.

## Atkurkite būseną po kiekvieno laukimo būdo

Pagalbinis komponentas atsako į vieną klausimą: ar mano įrašymo veiksmas įvyko? MCP 2026-07-28 suteikia
klientui dar tris laukimo būdus, kurių kiekvienas sutrinka skirtingai. Nė vienas
iš jų pats neatsako į šį klausimą:

| Šablonas | MCP mechanizmas | Naudojamas srautas | Kas jį paleidžia | Kas nutinka sutrikus | Ką klientas daro toliau | Praktinis darbas |
| --- | --- | --- | --- | --- | --- | --- |
| **Paklausti dar kartą vėliau** | Tasks plėtinys, `io.modelcontextprotocol/tasks`: pasirenkamas Beta plėtinys, o ne pagrindinio protokolo dalis. Iškvietus grąžinamas užduoties ID, kurį galima apklausti naudojant `tasks/get`. | Nėra palaikomo atviro ryšio. Kiekviena apklausa yra atskira užklausa. | Klientas deklaruoja plėtinį. Serveris kiekvienai užklausai atskirai nusprendžia, ar grąžinti užduotį. | A `tasks/cancel` patvirtinamas, kol užduotis vis dar `working`. | Užduoties ID laikykite kartu su operacijos raktu. Atšaukę, prieš vėl įrašydami, sutikrinkite rezultatą. | [Užduočių praktinis darbas](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Pranešk, kai pasikeis katalogas** | Pagrindinis protokolas `subscriptions/listen`. | Ilgalaikis klausymosi užklausos atsakymų srautas. | Klientas, nurodydamas, kokių tipų pranešimų jis nori. | Srautas baigiasi nepateikus rezultato. Kol jis neveikė, atlikti pakeitimai neatkuriami. | Pradėkite klausytis iš naujo su nauju užklausos ID, tada iš naujo perskaitykite reikalingą įrašą. | [Prenumeratų praktinis darbas](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Pranešk, kaip vyksta ši užklausa** | Pagrindinis protokolas `notifications/progress` užklausai `progressToken`. | Šios užklausos atsakymų srautas. | Klientas, siųsdamas `progressToken`. Serveris nusprendžia, ar pranešti. | Atsakymas prarandamas įrašymo veiksmui jau įvykus. | Siųskite naują užklausą su nauju užklausos ID ir **tuo pačiu** operacijos raktu. | [Prenumeratų praktinis darbas](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Atskirkite šiuos du sluoksnius:

- **Protokolo mechanizmai** nustato, kurią užklausą, srautą ar identifikatorių naudoti toliau.
  Prarasto atsakymo tęsti negalima: „Nutrūkus atsakymo srautui, prarandama vykdoma
  užklausa; klientai **PRIVALO** pakartotinai išsiųsti ją kaip naują užklausą su nauju užklausos
  ID“ ([pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Kad nutrūkus klausymosi srautui ir toliau gautumėte pakeitimus, atidarote naują srautą,
  o naudodami užduoties ID galite vėl atlikti apklausą.
- **Vietinis atkūrimas naudojant pagalbinį komponentą** yra inžinerinė praktika: operacijos raktas,
  atominis užraktas, sutikrinimas su įrašų sistema ir sustojimas, kai
  rezultatas nežinomas. Tik šis sluoksnis apsaugo nuo pakartotinio bandymo, kuris sukurtų
  `T-0002`. Jis vykdomas jūsų kode, nepaisant to, ką daro protokolas.

Toliau pateikti pėdsakai gauti iš tikrų praktinių darbų paleidimų naudojant atmintyje veikiančius transportus, todėl
juose nematyti tikro tinklo ryšio nutrūkimo. Pamokoje apie
[srautinį perdavimą realiuoju laiku](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
kiekvienas iš jų parodytas visas, kartu su komandomis, kuriomis jie užfiksuojami ir patikrinami.
Kiekvienoje ištraukoje kiekviena eilutė atitinka vieną pranešimą: `->` kliento į serverį, `<-`
serverio į klientą, `XX` bandomojo tarpininko atmestą atsakymą ir `#` tai, ką
matė kliento programa. Ištraukose neparodyta `jsonrpc`, užklausos metaduomenys ir
kai kurie rezultato laukai; toje pamokoje išvardyti visi praleisti elementai.

### Atšaukimo patvirtinimas nereiškia grąžinimo į pradinę būseną

Iš [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
kur `<taskId>` paslepia atsitiktinį ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Ką tai parodo:** serveris patvirtino atšaukimą, bet per kitą apklausą vis tiek buvo
rodoma `working`.
[Tasks specifikacijoje](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
nurodyta, kad būsena "**GALI** likti `working` (arba būti kita neterminaline būsena)
po patvirtinimo, o **GALI** galiausiai pasiekti kitą terminalinę būseną nei
`cancelled` jei darbas buvo baigtas anksčiau, nei atšaukimas galėjo įsigalioti.“ Jei
tas darbas būtų bilieto įrašymas, vis tiek reikėtų sutikrinti rezultatą.

### Praleistas pakeitimas neatkuriamas

Iš [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
kai nutrūko ryšys, `A`klausymosi srautui `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ką tai parodo:** naujasis srautas turi naują ID ir naują patvirtinimą, tačiau
pakeitimas, įvykęs tuo metu, kai srautas nebuvo atidarytas, gaunamas tik perskaičius įrašą.
Pranešimą laikykite užuomina perskaityti įrašų sistemą, o ne pakeitimų
žurnalu.

### Prarastam atsakymui reikia to paties operacijos rakto

Iš [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
kur bandomasis tarpininkas atmeta atsakymą į raktu susietą `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Ką tai parodo:** tai `T-0001` istorija, pateikta tikrais MCP pranešimais. Įrašymo veiksmas
įvyko prieš prarandant atsakymą. Pakartotinis bandymas yra nauja užklausa su (ID 4) ir tuo pačiu
operacijos raktu, todėl serveris grąžina pradinį rezultatą, užuot pridėjęs
antrą užduotį. `-32001` yra Python SDK skirtasis laikas, o ne specifikacijos klaida.

## Atlikite gedimų įterpimo pratimą

Pavyzdyje naudojami du SQLite failai: vienas vaizduoja operacijų saugyklą, o
kitas – išorinę bilietų sistemą. Bendra abiem failams transakcija nevykdoma.
Gedimas įterpiamas po to, kai bilietas įrašomas, bet prieš
pagalbiniam komponentui užfiksuojant užbaigimą.

Tiesioginis Python metodas priima `caller_id` kaip autentifikuoto
serverio konteksto pakaitalą. Neįtraukite `caller_id` į modelio valdomą MCP įvesties
schemą.

Prieš paleisdami testus nuspėkite rezultatą:

| Kelias | Rezultatas po pakartotinio bandymo | Bilietų skaičius |
| --- | --- | --- |
| Aklas pakartotinis bandymas | Sukuriama `T-0002` praradus atsakymą po `T-0001` | 2 |
| Apsaugotas pakartotinis bandymas | Randa ir grąžina `T-0001` | 1 |

Įdiekite Python 3.13 su jo standartiniu `sqlite3` moduliu. Iš saugyklos
šakninio katalogo paleiskite:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Sistemoje „Windows“ tos pačios komandos veikia „PowerShell“; jei reikia, pakeiskite
`python` į `py -3.13`. Komanda baigiama `Ran 6 tests` ir `OK`.
Ji sukuria laikinus SQLite failus ir pašalina juos atlikus testus.

Jei Python nerandamas, įdiekite Python 3.13 ir iš naujo atidarykite terminalą. Jei
komanda pateikia `No module named 'sqlite3'`, naudokite Python diegimą, kuriame
yra SQLite. Jei testų nerandama, patikrinkite, ar dabartinis katalogas yra
`08-BestPractices/reliability-sidecars/python` ir paleiskite komandą iš naujo.

Šie šeši testai parodo, kad:

1. aklas pakartotinis bandymas sukuria dublikatą;
2. praradus atsakymą ir paleidus iš naujo, iš patvaraus rezervavimo atkuriamas vienas bilietas;
3. patikrintas pakartotinis bandymas pakartotinai naudoja išsaugotą rezultatą;
4. atmesti pakeisti įvesties duomenys arba prieštaraujantys išoriniai įrodymai;
5. esamas rezervavimas be išorinių įrodymų saugiai sustabdomas; ir
6. lygiagretūs rezervavimai leidžia turėti vieną savininką, nepanaikindami patikrinto rezultato.

Atidarykite pavyzdį:

- [Python realizacija](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministiniai testai](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Atsekite `test_guarded_retry_reconciles_after_response_loss` testų faile:
nustatykite, kur pirmasis iškvietimas praranda atsakymą, kur paleistas iš naujo šalutinis procesas
pakartotinai naudoja raktą ir kur yra bilietų skaičiaus bei galutinės būsenos patikros. Palyginkite
jį su `test_naive_retry_repeats_a_committed_effect`. Tada paaiškinkite, kodėl naujas
raktas tam pačiam veiksmui panaikintų apsaugą.

Patikrinkite savo paaiškinimą: pirmasis iškvietimas palieka patvarų `claimed` įrašą
sukūrus bilietą. Paleistas iš naujo šalutinis procesas randa bilietą pagal
tą patį raktą, grąžina `T-0001`ir užregistruoja `verified`; bilietų skaičius lieka
vienas. Naujas raktas nurodo kitą operaciją ir negali atkurti to rezervavimo.

Dabar atsekite `test_existing_claim_without_evidence_does_not_repeat_effect` ir
`test_same_key_with_different_input_is_rejected`. Kiekvienu atveju užrašykite
išsaugotą būseną arba pakeistus įvesties duomenis, iškeltą išimtį ir tai, ar sukuriamas antras
bilietas. Palyginkite savo užrašus su patikromis: dėl neapibrėžto rezervavimo
iškeliama `OperationInProgress`, dėl pakeistų įvesties duomenų iškeliama `OperationKeyConflict`,
ir nė vienu atveju nėra pagrindo kurti dar vieną bilietą. Konflikto testas taip pat
patikrina, ar nesutampantys išoriniai įrodymai sukelia `ReconciliationConflict`.

Galiausiai apmąstykite, kaip jūsų pačių įrašymo operacija galėtų surasti paskirties vietos
įrašą pagal operacijos raktą. Jei paskirties vieta negali nustatyti, ar ji
atliko veiksmą, aprašykite, kaip pranešite operatoriui apie neapibrėžtą rezultatą, užuot
spėję.

Pavyzdyje sąmoningai nenaudojamos pasenusių rezervavimų nuomos. Perėmimo
politikai gamybinėje sistemoje reikia ribotos trukmės nuomos, atominio nuosavybės perdavimo ir dar vienos išorinės
patikros prieš vykdant veiksmą.

## Pasirenkama bendruomenės realizacija

„Agent Enhancer Utilities“ yra viena bendruomenės realizacija, įgyvendinanti šį
taikomojo lygmens šabloną. Jos planavimo komponentas parenka atkūrimo būdą, o kontrolinio taško
įraše fiksuojamos rezervavimo ir neapibrėžto rezultato būsenos. Domeno įrankis arba MCP
serveris vis tiek atlieka ir patikrina tikrąjį veiksmą. Ši paslauga nėra
MCP specifikacijos dalis ir šiai pamokai nėra būtina.

| Pamokos sąvoka | „Agent Enhancer“ dalis | Svarbus apribojimas |
| --- | --- | --- |
| Atkūrimo planas | `workflow-guard-planner` | Domeno įrankio nekviečia |
| Rezervavimas ir atkūrimas | `workflow-checkpoint` | `external_proof` lieka `false` |
| Tikslus pakartojimas iš šalutinio proceso | `lab.invoke_tool` | Naudoja atskirą idempotentiškumo raktą |
| Patikrinti tikrąjį veiksmą | Paieška paskirties vietoje/nuskaitymas atgal | Jį valdo domeno MCP |

Tiksliai pakartojant vieną šalutinio proceso iškvietimą, `lab.invoke_tool` priima išorinį
`idempotency_key`. Šis raktas identifikuoja šalutinio proceso iškvietimą; tai nėra
verslo `operation_key` raktas, naudojamas bilietui.

Pažymėtą viešąją sutartį ir pasirenkamą pavyzdį su tinklu rasite
čia:

- [„Reliability Sidecar Contract v1“](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Planavimo komponento ir imitacinio domeno pavyzdys](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Šios nuorodos iliustruoja taikomojo lygmens šabloną. Jos nereiškia, kad
priglobta paslauga atitinka MCP `2026-07-28`, o kontrolinio taško būsena niekada nelaikoma
išoriniu bilieto įrodymu.

## Gamybinės sistemos kontrolinis sąrašas

- [ ] Sukurkite ir išsaugokite operacijos raktą prieš pirmąjį išorinį bandymą.
- [ ] Susiekite raktą su kviečiančiuoju, įrankio versija ir normalizuotos įvesties maiša.
- [ ] Atmeskite pakeistus įvesties duomenis, pateiktus su esamu raktu.
- [ ] Atominio bendros saugyklos veiksmo pagalba priskirkite vieną savininką.
- [ ] Jei tolesnės grandies teikėjas palaiko idempotentiškumą, perduokite jam raktą.
- [ ] Prieš atlikdami kitą įrašymo veiksmą, suderinkite neapibrėžtus rezultatus.
- [ ] Visą pakartotinių bandymų laikotarpį saugokite patikrintus rezultatus ir įrodymus.
- [ ] Jei išorinio rezultato negalima saugiai nustatyti, sustokite ir perduokite peržiūrai.

## Santrauka ir tolesni veiksmai

Dėl skirtojo laiko pabaigos įrašymo veiksmo rezultatas lieka nežinomas. Išlaikykite tą patį operacijos raktą,
patikrinkite paskirties vietos įrašą ir sustokite, jei trūksta įrodymų arba jie
prieštarauja vieni kitiems. Vietinis pavyzdys parodo taikomojo lygmens atkūrimą, o ne MCP
galinį punktą ar išsamią gamybinę realizaciją.

Ankstesnis: [MCP kūrimo geriausia praktika](../README.md).
Kitas: [Atvejų analizės](../../09-CaseStudy/README.md).

## Nuorodos

- [MCP specifikacija `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` įrankių gairės](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP užduočių plėtinys](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` prenumeratos](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` atšaukimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 specifikacija](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Procesează date în timp real prin MCP

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exemplele executabile folosesc Python **3.13.17** și `mcp` **2.3.0** din
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată 60–120 de minute**, fără configurare, descărcări,
și configurarea serviciilor cloud. Finalizează [Modulul 09](../../09-CaseStudy/README.md)
și pregătește [mediul local de testare](../README.md#run-and-validate).
Un broker este un serviciu care primește și distribuie evenimente între aplicații.
O abonare Pulsar definește modul în care consumatorii partajează și confirmă mesajele.
Evenimentele trimise de server (SSE) sunt o modalitate prin care un server trimite evenimente prin HTTP.

## Obiective de învățare

- Deosebește transmiterea în flux a datelor prin broker de transmiterea în flux a răspunsurilor MCP.
- Procesează un lot limitat de evenimente cu progres asociat cererii.
- Aplică politici de control al presiunii, anulare, ordonare și redare.
- Alege între un handle de activitate, o abonare și progresul cererii și
  recuperează-te după eșecul fiecăruia.
- Proiectează o integrare Kafka/Pulsar în spatele unui endpoint MCP interoperabil.

## Rulează exemplul

Începe cu `stream_observations` din
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Procesează 1–10
observații sintetice, raportează progresul după fiecare și returnează un rezultat
structurat, final. Valorile sintetice sunt date de test explicite, nu o rezervă
de producție în cazul în care brokerul eșuează.

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testul apelează prin SDK-ul oficial, verifică ordinea observațiilor și cele
trei actualizări de progres și verifică rezultatul `resultType: "complete"`.
În ieșirea clientului, caută un rezultat care conține trei observații cu valori
de secvență `0`, `1`, și `2`. Dacă importul Python eșuează, activează
mediul din [configurarea modulului](../README.md#run-and-validate).
Adaptorul [pentru coadă](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrează cozi limitate de
un singur mesaj și curățarea deterministă a transportului.

## Trei fluxuri diferite

| Flux | Scop | Durată de viață |
| --- | --- | --- |
| Subiectul brokerului | Evenimente durabile și puncte de control | Independent de MCP |
| Răspunsul instrumentului/progres | Raportează activitatea pentru o singură operațiune | Acea cerere |
| `subscriptions/listen` | Notificări de modificare activate explicit | Un flux POST |

Nu trimite telemetrie arbitrară ca notificări MCP de modificare a resurselor și nu menține
o cerere de instrument deschisă la nesfârșit ca abonare generică la broker. Expune
interogări limitate, instantanee sau handle-uri de cursor emise de server, potrivite
pentru aplicație. Handle-urile trebuie să expire, să poată fi revocate și să fie autorizate la fiecare utilizare.

MCP nu are inițializare la nivel de conexiune și nici sesiune de protocol. Un
flux de răspuns întrerupt pierde cererea în curs; HTTP Streamable actual nu
reia fluxul prin ID-uri de eveniment SSE sau prin `Last-Event-ID`. Un cursor al aplicației poate
permite redarea intenționată, dar nu asigură reluarea transportului.

## Întreabă din nou mai târziu, spune-mi când se modifică sau spune-mi cum decurge

Când un client nu poate pur și simplu să aștepte un răspuns, pune una dintre trei
întrebări. MCP 2026-07-28 răspunde fiecăreia printr-un mecanism diferit, iar fiecare
eșuează în mod diferit. Alege în funcție de întrebarea pe care o pui, nu de cuvântul
„transmitere în flux”:

| Model | Mecanism MCP | Flux utilizat | Cine îl inițiază | Ce se întâmplă la eșec | Ce face clientul în continuare | Laborator |
| --- | --- | --- | --- | --- | --- | --- |
| **Întreabă din nou mai târziu** | Extensia Tasks, `io.modelcontextprotocol/tasks`Este o extensie Beta la care trebuie să te înscrii; nu face parte din protocolul de bază. Un apel returnează un handle de activitate; apoi folosești `tasks/get`, `tasks/update`și `tasks/cancel`. | Niciunul nu rămâne deschis. Fiecare interogare este o cerere scurtă, cu propriul răspuns. | Clientul declară extensia. Serverul decide, pentru fiecare cerere, dacă returnează un handle. | Al altui apelant `tasks/get` primește `-32602`. Un `tasks/cancel` este confirmat în timp ce activitatea încă `working`. | Păstrează ID-ul activității în stocare durabilă și interoghează la intervale de `pollIntervalMs` până când activitatea ajunge la o stare terminală. | [Laboratorul Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Spune-mi când se modifică catalogul** | De bază `subscriptions/listen`, cu filtre precum `toolsListChanged` sau `resourceSubscriptions`, o confirmare și notificări etichetate cu ID-ul abonării. | Fluxul de răspuns de lungă durată al cererii de ascultare. | Clientul, indicând tipurile de notificări dorite. | Fluxul se încheie fără un rezultat `subscriptions/listen` . O modificare efectuată cât timp era întrerupt nu este redată. | Ascultă din nou cu un ID de cerere nou, așteaptă noua confirmare, apoi recitește informațiile de care depinzi. | [Laboratorul Abonări](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Spune-mi cum decurge această cerere** | De bază `notifications/progress`, corelată cu `progressToken` pe care cererea l-a trimis în `_meta`. | Fluxul de răspuns al acelei cereri. | Clientul, trimițând un `progressToken`. Serverul decide dacă raportează. | Răspunsul se pierde după ce progresul a ajuns la 2 din 2. Nimic nu reia fluxul și nu retransmite răspunsul. | Recitește pentru a afla rezultatul sau trimite o cerere nouă cu un ID de cerere nou. Include o cheie de operațiune la scriere. | [Laboratorul Abonări, fluxul de apel](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Le poți folosi împreună. Laboratorul Abonări menține deschis un flux de ascultare
în timp ce apelează un instrument care raportează progresul, iar clientul distinge cele două
prin `subscriptionId` și `progressToken`.

### Capturează și verifică urmele

Fiecare urmă de eșec de mai jos provine dintr-o rulare reală a codului serverelor din laboratoare,
nu dintr-un exemplu scris de mână. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) rulează
fiecare scenariu într-un proces Python separat, înregistrează fiecare mesaj și injectează
un eșec. Din `05-AdvancedTopics/mcp-realtimestreaming/traces`, rulează:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` rulează din nou ambele laboratoare și compară o captură nouă cu
datele de test salvate. Afișează `Checked 3 fixtures: a fresh capture of each lab matches.`
Rulează scriptul fără `--check` pentru a rescrie datele de test după modificarea unui laborator.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) citește doar datele de test salvate, așa că
nu necesită rețea. Se încheie cu `Ran 19 tests` și `OK`, iar fiecare test este
numit după afirmația pe care o verifică, cum ar fi
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Fiecare fragment este condensat la un singur rând pentru fiecare mesaj:

- `->` indică mesajele de la client la server, `<-` indică mesajele de la server la client, iar `XX` indică un mesaj de la server
  pe care releul de test l-a eliminat.
- `#` rândurile arată ce a văzut aplicația clientului sau un pas efectuat de laborator.
- Fragmentele omit `jsonrpc`, versiunea de protocol specifică cererii, `_meta` (informațiile despre client și capabilitățile
  acestuia), indiciile de cache, TTL-urile, marcajele temporale ale activităților,
  `isError: false`conținutul `type`și `uri` unei resurse și `mimeType` din
  rezultatele de citire. Omit și schimburile `server/discover` și `tools/list`
  . Păstrează `progressToken` și ID-ul abonării. Datele de test
  conțin fiecare mesaj, iar `test_readme_excerpts_come_from_the_fixtures`
  verifică fiecare rând al fragmentelor în raport cu acestea.

### Urmă de eșec: întreabă din nou mai târziu

Sursă: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturată din [laboratorul Tasks în Python](../mcp-tasks/solution/python/README.md)
prin HTTP Streamable în memorie. Fiecare pereche de `->` și `<-` reprezintă o cerere POST și răspunsul său
HTTP. Alice și Bob sunt clienți separați, cu propriile tokenuri bearer,
așa că fiecare începe cu ID-ul cererii 1, iar `server/discover`. `<taskId>`
înlocuiește ID-ul aleatoriu al activității; fixture-ul nu înregistrează niciodată `Authorization`
antetul.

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

**Ce arată:** un handle de activitate nu este o acreditare, iar o confirmare de anulare
nu înseamnă că activitatea s-a încheiat. Cererea lui Bob este refuzată, iar activitatea lui Alice
rămâne în starea `working` până când o interogare ulterioară indică `cancelled`.

Într-un răspuns de tip `tasks/get` , `resultType: "complete"` descrie răspunsul în sine,
iar `status` descrie activitatea. Aceste reguli provin din
[specificația Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Anularea activității](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „La succes, serverul **TREBUIE** să confirme cererea cu un rezultat
  gol.” Starea observabilă a activității "**POATE** să rămână `working` (sau să fie o altă
  stare neterminală) după confirmare.” „Anularea este
  **cooperativă**: Cererea semnalează intenția, iar serverul decide dacă
  și când să o respecte.”
- [Considerații de securitate](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Serverele **TREBUIE** să efectueze verificări de autentificare și autorizare pentru fiecare cerere
  legată de activitate, pentru a se asigura că clientul are permisiunea de a accesa
  activitatea.”
- [Interogarea activității](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Clienții **AR TREBUI** să păstreze ID-urile activităților în stocare durabilă, astfel încât interogarea să poată
  fi reluată după o cădere sau o repornire.”

Pentru o activitate „Invalid or nonexistent `taskId`”, specificația, în secțiunea
[erori de protocol,](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
spune: „Serverele **TREBUIE** să returneze această eroare pentru `tasks/get`”, adică `-32602`. Specificația
nu definește o eroare pentru activitatea altui apelant. Returnarea aceleiași
`-32602` erori este
[practica laboratorului](../mcp-tasks/README.md#practice-in-this-lab), astfel încât apelantul să nu poată
afla dacă activitatea altcuiva există. Specificația permite și clientului să oprească
interogarea după ce apelează `tasks/cancel`. Dacă rezultatul contează pentru tine, continuă
să interoghezi: activitatea se poate încheia în continuare cu starea `completed`.

### Urmă de eșec: spune-mi când se modifică catalogul

Sursă:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturată din [laboratorul Abonări](../../03-GettingStarted/19-subscriptions/README.md)
prin fluxurile în memorie ale SDK-ului oficial, care transportă aceleași mesaje ca
stdio. `A`, `writer`, iar `B` reprezintă trei conexiuni de client la un singur server și
un singur panou. ID-urile cererilor provin din SDK și nu sunt mascate.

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

**Ce arată:** noul flux de ascultare primește un ID nou și o nouă
confirmare, dar nu și modificarea ratată. Clientul află despre
`Missed during disconnect` aceasta doar recitind panoul, care a trecut de la
revizia 0 la revizia 1.

Aceste reguli provin din pagina
[Abonări](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Confirmare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Serverul **TREBUIE** să trimită `notifications/subscriptions/acknowledged` ca
  primul mesaj care conține ID-ul abonării în `_meta` în cadrul
  `io.modelcontextprotocol/subscriptionId`".
- [Închiderea ordonată](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  un transport care se închide fără rezultatul de finalizare „indică o
  deconectare neașteptată, pe care clientul **POATE** să o considere un motiv pentru a
  se reconecta.” În cazul stdio, „clientul **TREBUIE** să retrimită `subscriptions/listen` pentru a
  restabili abonările — serverul nu păstrează nicio stare a abonărilor
  între reconectări.”

Nimic din noul flux nu retransmite modificarea ratată, așa că recitirea după
noua confirmare este modalitatea prin care clientul recuperează modificările. Laboratorul se abonează la actualizările unei singure
resurse. Filtrele `toolsListChanged`, `promptsListChanged`, precum și
`resourcesListChanged` folosesc același flux de ascultare, aceeași confirmare și aceeași
recuperare, dar această urmă nu le testează.

### Urmă de eșec: spune-mi cum decurge această cerere

Sursă: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
capturată din instrumentele `import_tasks` și `add_task` laboratorului Abonări prin
aceleași fluxuri în memorie. Conexiunea `C` are deja deschis fluxul de ascultare
`listen-1` . Releul elimină două răspunsuri: `import_tasks` rezultatul de după
ambele notificări de progres și răspunsul la o cerere `add_task`cu cheie. Apoi
timeout-ul de o secundă al SDK-ului raportează `-32001`.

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

**Ce arată:** progresul a ajuns la 2 din 2, dar răspunsul nu a sosit niciodată, așa că
progresul i-a spus clientului că se lucra, nu cum s-a încheiat. Clientul
află rezultatul importului citind și reîncearcă scrierea ca o solicitare nouă
(ID 4, nu 3) cu aceeași cheie de operație, pe care serverul nu o aplică
de două ori.

Aceste reguli provin din specificație:

- [Jurnal de modificări, modificarea majoră 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Notificările asociate solicitării, precum `notifications/progress` și
  `notifications/message` continuă să circule pe fluxul de răspuns al
  solicitării la care se referă, nu pe `subscriptions/listen` flux.”
- [Jurnal de modificări, modificarea majoră 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Dacă fluxul de răspuns se întrerupe, solicitarea aflată în curs se pierde; clienții **TREBUIE**
  să o trimită din nou ca solicitare nouă, cu un ID de solicitare nou.”
- [Progres](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Notificările de progres **TREBUIE** să se oprească după finalizare.”
- [Anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pe stdio, „Clientul **TREBUIE** să trimită o `notifications/cancelled`
  notificare care face referire la ID-ul solicitării.” În Streamable HTTP, „Închiderea
  fluxului de răspuns SSE este semnalul de anulare.”

Pe aceste fluxuri în memorie, la fel ca pe stdio, actualizarea listen și progresul
partajează un singur canal; `subscriptionId` și `progressToken` menține-le separate. În
Streamable HTTP, progresul ar circula pe fluxul SSE al propriului `tools/call` POST.
de răspuns. `-32001` este codul de timeout al SDK-ului Python, nu o eroare de specificație:
jurnalul de modificări lasă `-32000` la latitudinea `-32019` implementării. Argumentul
`operation_key` este o practică inginerească a laboratorului, nu o caracteristică a protocolului
; consultă [componente auxiliare pentru fiabilitate](../../08-BestPractices/reliability-sidecars/README.md).

## Conectează Kafka sau Pulsar în spatele unui instrument

Păstrează serverul MCP standard ca interfață publică și folosește intern un broker
Pentru Kafka, definește autorizarea pentru partițiile subiectului,/proprietatea grupului de consumatori, confirmarea offseturilor și gestionarea duplicatelor. Pentru Pulsar,
definește tipul de abonament, confirmările, confirmările negative și
politica de retrimitere. Nu folosi un subiect sau un abonament furnizat de model pentru a ocoli
o listă de elemente permise.
Limitează cozile interne și folosește controlul presiunii în locul unei memorii nelimitate.

Propagă termenele-limită și anularea și închide consumatorii în etapa de curățare
a ciclului de viață. Separă confirmarea recepției de procesarea reușită.
Înregistrează un punct de control sigur numai după ce invariantul aplicației este satisfăcut.
Nici MCP, nici un broker nu garantează automat executarea exact o singură dată a unui efect secundar.
Pentru IoT, folosește timpul evenimentului și acceptă citirile întârziate. Pentru decizii financiare sau operaționale,

nu echivala latența scăzută cu corectitudinea; definește politici pentru datele învechite și
pentru cele sosite în ordine greșită. Pentru analiză, separă sarcinile de reluare
și de/completare retroactivă de
solicitările interactive și protejează cotele partajate.

## Testarea limitelor și dovezi

Înlocuiește generatorul sintetic de observații cu un broker pe care îl controlezi, păstrând
interfața limitată a instrumentului. Testează evenimentele duplicate și sosite în ordine greșită, defectarea consumatorului,
un cursor expirat, anularea și o coadă internă plină. Măsoară
vechimea evenimentului de la un capăt la altul, precum și latența solicitării.

Exemplul local testează limita MCP; nu demonstrează conectivitate live la
Kafka,/Pulsar, reluare durabilă, implementare în cloud, debit sau o
platformă completă de procesare a evenimentelor. Testează-le cu brokeri configurați.

Traseele de defectare folosesc transporturi în memorie și un ceas fictiv. Ele nu demonstrează
o întrerupere reală a rețelei, întreruperea unui flux de răspuns Streamable HTTP în mijlocul
progresului sau laboratorul C# Tasks.

## Verificare și recapitulare

Este fluxul de progres al unui apel de instrument o abonare durabilă la broker?
Nu. Aparține solicitării respective; reluarea durabilă și punctele de control sunt preocupări separate
ale aplicației și ale brokerului. Exemplul local procesează un lot sintetic limitat,
nu evenimente live.

Un server a confirmat `tasks/cancel`. S-a oprit activitatea? Nu
neapărat. Anularea este cooperativă, așa că continuă să verifici dacă rezultatul
contează. Iar dacă fluxul listen se întrerupe, reconectează-te și citește din nou: noul
flux nu va reda ceea ce ai ratat.

## Ce urmează

**Anterior:** [căutare pe web](../web-search-mcp/README.md) ·
**Următorul:** [căutare web în timp real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
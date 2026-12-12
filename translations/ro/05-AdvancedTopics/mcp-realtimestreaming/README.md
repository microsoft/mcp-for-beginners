# Procesează date în timp real prin MCP

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exemplele executabile folosesc Python **3.13.17** și `mcp` **2.3.0** din
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avansat · Durată estimată: 60–120 de minute**, fără configurare, descărcări,
și furnizarea resurselor cloud. Parcurge mai întâi [Modulul 09](../../09-CaseStudy/README.md)
și pregătește [mediul local de testare](../README.md#run-and-validate).
Un broker este un serviciu care primește și distribuie evenimente între aplicații.
O abonare Pulsar definește modul în care consumatorii partajează și confirmă mesajele.
Evenimentele trimise de server (SSE) sunt o modalitate prin care un server trimite evenimente prin HTTP.

## Obiective de învățare

- Deosebește transmiterea în flux a datelor prin broker de transmiterea în flux a răspunsurilor MCP.
- Procesează un lot limitat de evenimente, cu progres asociat cererii.
- Aplică politici de control al presiunii, anulare, ordonare și reluare.
- Alege între un identificator de activitate, o abonare și progresul cererii și
  recuperează-te după eșecul fiecăruia.
- Proiectează o integrare Kafka/Pulsar în spatele unui endpoint MCP interoperabil.

## Rulează exemplul

Începe cu `stream_observations` din
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Procesează între 1 și 10
observații sintetice, raportează progresul după fiecare și returnează un rezultat
structurat final. Valorile sintetice sunt date de test explicite, nu o soluție de
rezervă pentru producție în cazul în care brokerul se defectează.

Din `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testul folosește SDK-ul oficial, verifică ordinea observațiilor și cele
trei actualizări de progres și verifică rezultatul `resultType: "complete"`.
În rezultatul clientului, caută un rezultat care conține trei observații cu valorile
secvenței `0`, `1`, și `2`. Dacă importul Python eșuează, activează
mediul din [configurarea modulului](../README.md#run-and-validate).
Adaptorul [de coadă](../../../../05-AdvancedTopics/samples/queue_transport.py) demonstrează cozi limitate, cu
un singur mesaj, și curățarea deterministă a transportului.

## Trei fluxuri diferite

| Flux | Scop | Durată de viață |
| --- | --- | --- |
| Subiectul brokerului | Evenimente durabile și puncte de control | Independent de MCP |
| Răspunsul instrumentului/progres | Raportează activitatea pentru o operație | Acea cerere |
| `subscriptions/listen` | Notificări privind modificările, cu înscriere explicită | Un singur flux POST |

Nu trimite telemetrie arbitrară ca notificări de modificare a resurselor MCP și nu menține
o cerere de instrument deschisă la nesfârșit ca abonare generică la broker. Expune
interogări, instantanee sau identificatori de cursor generați de server, potrivite pentru
aplicație. Identificatorii trebuie să expire, să poată fi revocați și să fie autorizați la fiecare utilizare.

MCP nu are inițializare la nivelul întregii conexiuni sau sesiune de protocol. Un
flux de răspuns întrerupt pierde cererea în curs; Streamable HTTP actual nu
reia fluxul prin ID-uri de eveniment SSE sau `Last-Event-ID`. Un cursor la nivelul aplicației poate
permite reluarea deliberată, dar nu oferă reluarea transportului.

## Întreabă din nou mai târziu, anunță-mă când se schimbă sau spune-mi cum merge

Când un client nu poate pur și simplu să aștepte un răspuns, pune una dintre trei
întrebări. MCP 2026-07-28 răspunde fiecăreia printr-un mecanism diferit, iar fiecare
eșuează în mod diferit. Alege în funcție de întrebarea pe care o pui, nu de cuvântul
„transmitere în flux”:

| Model | Mecanism MCP | Fluxul folosit | Cine îl inițiază | Ce se întâmplă la o defecțiune | Ce face clientul în continuare | Laborator |
| --- | --- | --- | --- | --- | --- | --- |
| **Întreabă din nou mai târziu** | Extensia Tasks, `io.modelcontextprotocol/tasks`. Este o extensie Beta pe care o activezi opțional, nu face parte din protocolul de bază. Un apel returnează un identificator de activitate; apoi folosești `tasks/get`, `tasks/update`, și `tasks/cancel`. | Niciun flux menținut deschis. Fiecare sondare este o cerere scurtă, cu propriul răspuns. | Clientul declară extensia. Serverul decide, pentru fiecare cerere, dacă returnează un identificator. | Operația altui apelant `tasks/get` primește `-32602`. Un `tasks/cancel` este confirmat cât timp activitatea este încă `working`. | Păstrează ID-ul activității în stocare durabilă și interoghează la intervale de `pollIntervalMs` până când activitatea ajunge la o stare terminală. | [Laboratorul Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Anunță-mă când se schimbă catalogul** | De bază `subscriptions/listen`, cu filtre precum `toolsListChanged` sau `resourceSubscriptions`, o confirmare și notificări etichetate cu ID-ul abonării. | Fluxul de răspuns de lungă durată al propriei cereri de ascultare. | Clientul, indicând tipurile de notificări dorite. | Fluxul se încheie fără un `subscriptions/listen` rezultat. O modificare efectuată cât timp fluxul era întrerupt nu este reluată. | Ascultă din nou cu un ID de cerere nou, așteaptă noua confirmare, apoi recitește datele de care depinzi. | [Laboratorul Abonări](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Spune-mi cum merge această cerere** | De bază `notifications/progress`, asociat cu `progressToken` pe care cererea l-a trimis în `_meta`. | Fluxul de răspuns al acelei cereri. | Clientul, trimițând un `progressToken`. Serverul decide dacă raportează progresul. | Răspunsul se pierde după ce progresul a ajuns la 2 din 2. Nimic nu reia fluxul sau retransmite răspunsul. | Recitește pentru a afla rezultatul sau trimite o cerere nouă cu un ID nou. La o scriere, trimite o cheie de operație. | [Laboratorul Abonări, fluxul apelului](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Le poți folosi împreună. Laboratorul abonărilor menține deschis un flux de ascultare
în timp ce apelează un instrument care raportează progresul, iar clientul distinge cele două
prin `subscriptionId` și `progressToken`.

### Înregistrează și verifică urmele

Fiecare urmă de eșec de mai jos provine dintr-o rulare reală a codului de server propriu laboratoarelor,
nu dintr-un exemplu redactat manual. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) rulează
fiecare scenariu într-un proces Python separat, înregistrează fiecare mesaj și injectează
o defecțiune. Din `05-AdvancedTopics/mcp-realtimestreaming/traces`, rulează:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` rulează din nou ambele laboratoare și compară o captură nouă cu datele de
test salvate. Afișează `Checked 3 fixtures: a fresh capture of each lab matches.`
Rulează scriptul fără `--check` pentru a rescrie datele de test după modificarea unui laborator.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) citește doar datele de test salvate, așadar
nu necesită rețea. Se încheie cu `Ran 19 tests` și `OK`, iar fiecare test este
denumit după afirmația pe care o verifică, de exemplu
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Fiecare extras este condensat la un singur rând pentru fiecare mesaj:

- `->` înseamnă client către server, `<-` înseamnă server către client, iar `XX` este un mesaj de la server
  pe care releul de test l-a eliminat.
- `#` rândurile arată ce a văzut aplicația clientului sau un pas efectuat de laborator.
- Extrasele omit `jsonrpc`, `_meta` (versiunea de protocol a fiecărei cereri,
  informațiile și capabilitățile clientului), indicii de cache, TTL-uri, marcaje temporale ale activităților,
  `isError: false`, conținutul `type`și `uri` și `mimeType` ale unei resurse din
  rezultatele citirii. De asemenea, omit schimburile `server/discover` și `tools/list`
  . Păstrează `progressToken` și ID-ul abonării. Datele de test
  conțin toate mesajele, iar `test_readme_excerpts_come_from_the_fixtures`
  verifică fiecare linie extrasă în raport cu acestea.

### Urmă de eșec: întreabă din nou mai târziu

Sursă: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
capturată din [laboratorul Python Tasks](../mcp-tasks/solution/python/README.md)
prin Streamable HTTP în memorie. Fiecare pereche `->` și `<-` este o cerere POST și răspunsul ei
HTTP. Alice și Bob sunt clienți separați, cu propriile tokenuri bearer,
așadar fiecare începe cu ID-ul de cerere 1; `server/discover`. `<taskId>`
înlocuiește ID-ul aleatoriu al activității, iar captura nu înregistrează antetul `Authorization`
.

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

**Ce arată:** un identificator de activitate nu este o acreditare, iar confirmarea anulării
nu înseamnă că activitatea s-a încheiat. Cererea lui Bob este refuzată, iar activitatea lui Alice
rămâne `working` până când o sondare ulterioară indică `cancelled`.

Într-un răspuns `tasks/get` , `resultType: "complete"` descrie răspunsul propriu-zis,
iar `status` descrie activitatea. Aceste reguli provin din
[specificația Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Anularea activității](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  „La succes, serverul **TREBUIE** să confirme cererea cu un rezultat
  gol.” Starea observabilă a activității "**POATE** rămâne `working` (sau poate fi într-o altă
  stare neterminală) după confirmare.” „Anularea este
  **cooperativă**: Cererea semnalează intenția, iar serverul decide dacă
  și când să o onoreze.”
- [Considerații de securitate](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  „Serverele **TREBUIE** să efectueze verificări de autentificare și autorizare pentru fiecare cerere
  asociată activității, pentru a se asigura că clientul are permisiunea de a accesa
  activitatea.”
- [Sondarea activității](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  „Clienții **AR TREBUI SĂ** păstreze ID-urile activităților în stocare durabilă, astfel încât sondarea să poată
  fi reluată după o cădere sau repornire.”

Pentru o activitate „nevalidă sau inexistentă `taskId`”,
[erorile de protocol din specificație](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
spun: „Serverele **TREBUIE** să returneze această eroare pentru `tasks/get`”, adică `-32602`. Specificația
nu definește o eroare pentru activitatea altui apelant. Returnarea aceleiași
`-32602` erori este practica
[laboratorului](../mcp-tasks/README.md#practice-in-this-lab), astfel încât apelantul nu poate
afla dacă activitatea altcuiva există. Specificația permite, de asemenea, clientului să înceteze
sondarea după ce apelează `tasks/cancel`. Dacă rezultatul este important pentru tine, continuă
sondarea: activitatea se poate încheia în continuare ca `completed`.

### Urmă de eșec: anunță-mă când se schimbă catalogul

Sursă:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
capturată din [laboratorul abonărilor](../../03-GettingStarted/19-subscriptions/README.md)
prin fluxurile în memorie ale SDK-ului oficial, care transmit aceleași mesaje ca
stdio. `A`, `writer`, iar `B` sunt trei conexiuni de client la un singur server și
un singur panou. ID-urile cererilor sunt cele generate de SDK și nimic nu este mascat.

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
`Missed during disconnect` modificare doar recitind panoul, care a trecut de la
revizia 0 la revizia 1.

Aceste reguli provin din pagina
[Abonări](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Confirmare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  „Serverul **TREBUIE** să trimită `notifications/subscriptions/acknowledged` drept
  primul mesaj care conține ID-ul abonării, în `_meta` în
  `io.modelcontextprotocol/subscriptionId`".
- [Închidere controlată](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  un transport care se închide fără rezultatul de finalizare „indică o
  deconectare neașteptată, pe care clientul **POATE** să o trateze ca pe un semnal pentru
  reconectare.” În cazul stdio, „clientul **TREBUIE** să retrimită `subscriptions/listen` pentru a
  restabili abonările — serverul nu păstrează starea abonării
  între reconectări.”

Nimic din noul flux nu retransmite modificarea ratată, așadar recitirea după
noua confirmare este modul în care clientul se pune la zi. Laboratorul se abonează la actualizările unei singure
resurse. Filtrele `toolsListChanged`, `promptsListChanged`, iar
`resourcesListChanged` folosesc același flux de ascultare, confirmare și
recuperare, însă această urmă nu le testează.

### Urmă de eșec: spune-mi cum merge această cerere

Sursă: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
capturată din instrumentele `import_tasks` și `add_task` laboratorului abonărilor prin
aceleași fluxuri în memorie. Conexiunea `C` are deja deschis fluxul de ascultare
`listen-1` . Releul elimină două răspunsuri: rezultatul `import_tasks` după
ambele notificări de progres și răspunsul la un apel `add_task`cu cheie. Apoi,
depășirea timpului de așteptare de o secundă a SDK-ului raportează `-32001`.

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
fluxul de progres îi comunica clientului că se lucra, nu cum s-a încheiat. Clientul
află rezultatul importului citind și reîncearcă scrierea ca o solicitare nouă
(ID 4, nu 3) cu aceeași cheie de operație, pe care serverul nu o aplică
de două ori.

Aceste reguli provin din specificație:

- [Jurnalul modificărilor, schimbarea majoră 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Notificările asociate unei solicitări, precum `notifications/progress` și
  `notifications/message` continuă să circule prin fluxul de răspuns al
  solicitării la care se referă, nu prin `subscriptions/listen` flux.”
- [Jurnalul modificărilor, schimbarea majoră 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  „Un flux de răspuns întrerupt pierde solicitarea aflată în curs; clienții **TREBUIE**
  să o trimită din nou ca solicitare nouă, cu un ID de solicitare nou.”
- [Progres](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  „Notificările de progres **TREBUIE** să înceteze după finalizare.”
- [Anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pe stdio, „Clientul **TREBUIE** să trimită o `notifications/cancelled`
  notificare care face referire la ID-ul solicitării.” În cazul Streamable HTTP, „Închiderea fluxului de răspuns
  SSE este semnalul de anulare.”

În cazul acestor fluxuri din memorie, la fel ca pe stdio, actualizarea de ascultare și progresul
folosesc același canal; `subscriptionId` și `progressToken` tratează-le separat. În
Streamable HTTP, progresul ar circula prin propriul flux SSE al `tools/call` POST-ului.
de răspuns. `-32001` este codul de timeout al SDK-ului Python, nu o eroare din specificație:
jurnalul modificărilor lasă `-32000` la latitudinea `-32019` implementării. Argumentul
`operation_key` este o practică inginerească a laboratorului, nu o caracteristică a protocolului
; consultă [componentele auxiliare de fiabilitate](../../08-BestPractices/reliability-sidecars/README.md).

## Conectează Kafka sau Pulsar în spatele unui instrument

Păstrează serverul MCP standard ca interfață publică și folosește intern un broker
topicuri și partiții,/autorizarea,
gestionarea apartenenței la grupurile de consumatori, confirmarea offseturilor și tratarea duplicatelor. Pentru Pulsar,
definește tipul de abonare, confirmările, confirmările negative și
politica de retrimitere. Nu folosi un topic sau un abonament furnizat de model pentru a ocoli
o listă de permisiuni.

Limitează cozile interne și folosește controlul presiunii, nu memorie nelimitată.
Propagă termenele-limită și anularea și închide consumatorii în cadrul
curățării ciclului de viață. Separă confirmarea recepției de procesarea cu succes.
Înregistrează un punct de control sigur numai după ce invariantul aplicației este satisfăcut.
Nici MCP, nici un broker nu garantează automat executarea exact o singură dată a unui efect secundar.

Pentru IoT, folosește timpul evenimentului și tolerează citirile întârziate. Pentru decizii financiare sau operaționale,
nu echivala latența redusă cu corectitudinea; definește politici pentru datele învechite și
reluare/completare retroactivă a datelor pentru sarcini de
solicitările interactive și protejează cotele comune.

## Testează și documentează limitele

Înlocuiește producătorul sintetic de observații cu un broker pe care îl controlezi, păstrând
interfața limitată a instrumentului. Testează evenimentele duplicate și în ordine greșită, defectarea consumatorului,
un cursor expirat, anularea și o coadă internă plină. Măsoară
și vechimea evenimentelor de la un capăt la altul, pe lângă latența solicitărilor.

Exemplul local testează limita MCP; nu demonstrează conectivitate activă la
Kafka/sau Pulsar, reluare durabilă, implementare în cloud, debit sau o
platformă completă de procesare a evenimentelor. Testează-le cu brokeri configurați.

Urmele de erori folosesc transporturi în memorie și un ceas fals. Ele nu ilustrează
o deconectare reală a rețelei, întreruperea la jumătate a unui flux de răspuns Streamable HTTP
în timpul progresului sau laboratorul C# Laboratorul Tasks.

## Verificare și recapitulare

Este fluxul de progres al unui apel de instrument o abonare durabilă la broker?
Nu. Aparține solicitării respective; reluarea durabilă și punctele de control sunt preocupări distincte
ale aplicației și brokerului. Exemplul local procesează un lot sintetic limitat,
nu evenimente în timp real.

Un server a confirmat primirea solicitării tale `tasks/cancel`. S-a oprit lucrul? Nu
neapărat. Anularea este cooperativă, așa că continuă să interoghezi dacă rezultatul
contează. Iar dacă fluxul tău de ascultare se întrerupe, ascultă din nou și recitește: noul
flux nu va reda ceea ce ai ratat.

## Ce urmează

**Anterior:** [căutare pe web](../web-search-mcp/README.md) ·
**Următorul:** [căutare web în timp real](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
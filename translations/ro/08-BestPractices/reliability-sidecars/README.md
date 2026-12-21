# Reîncercări sigure pentru instrumentele MCP: un model de tip sidecar pentru fiabilitate

Lipsa unui răspuns nu înseamnă că acțiunea nu a avut loc. Un instrument pentru tichete de asistență
poate crea un tichet `T-0001` și apoi își poate pierde conexiunea înainte ca clientul să vadă
rezultatul. Dacă clientul reîncearcă fără verificări, poate crea `T-0002`.

Această lecție arată cum să recunoști acel rezultat incert, să păstrezi o identitate stabilă
pentru acțiunea intenționată și să verifici sistemul de tichete înainte de a încerca
din nou. Exercițiul Python însoțitor rulează local cu biblioteca standard
și SQLite.

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 60–120 de minute, fără a include configurarea și descărcările.
Această ramură opțională urmează [cele mai bune practici de dezvoltare MCP](../README.md);
finalizați mai întâi căutarea în documente. Ar trebui să vă descurcați să citiți Python,
să rulați comenzi și să recunoașteți instrumente MCP și obiecte JSON. Nu este necesar un cont cloud
sau o cheie API pentru un model.

## Obiective de învățare

După această lecție, veți putea:

- Să explicați de ce pierderea unui răspuns nu dovedește că o operație de scriere a eșuat.
- Să deosebiți o cheie de operație de un ID de cerere, de activitate sau de tichet.
- Să folosiți testele furnizate pentru a compara o reîncercare oarbă cu una protejată.
- Să decideți când să reconciliați un rezultat și când să vă opriți în loc să reîncercați.
- Să distingeți recuperarea la nivel de protocol pentru activități, abonamente și progres de
  propria recuperare prin sidecar.

## De ce un timeout înseamnă „rezultat necunoscut”

Să presupunem că clientul apelează `create_support_ticket` cu cheia de operație
`op-login-ticket-0001`. O cheie de operație este un identificator stabil pentru o singură
acțiune intenționată, reutilizat dacă acțiunea trebuie reîncercată:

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

Conexiunea eșuează după ce tichetul este înregistrat, dar înainte să sosească rezultatul.
Clientul știe doar că lipsește răspunsul. Nu știe dacă lipsește
tichetul. Reutilizarea cheii de operație îi permite instrumentului să găsească și să returneze
`T-0001` în loc să creeze `T-0002`.

## Ce face un sidecar de fiabilitate

Un sidecar de fiabilitate este cod de aplicație care păstrează starea de recuperare asociată unui
instrument. Poate fi o bibliotecă, un middleware, un serviciu cu bază de date sau pur și simplu
o parte a implementării instrumentului. Nu trebuie să fie un proces separat
și nu este o funcționalitate a protocolului MCP.

Sidecarul are patru responsabilități:

1. să salveze acțiunea intenționată înainte de a apela sistemul extern;
2. să permită unui singur lucrător să revendice acțiunea;
3. să păstreze suficientă stare pentru recuperarea după o cădere; și
4. să verifice sistemul extern atunci când rezultatul este incert.

În MCP `2026-07-28`, MCP nu are o sesiune la nivel de
protocol, așa că cheia de operație este un argument obișnuit al instrumentului,
susținut de starea persistentă a aplicației. Același model funcționează și cu versiunile
anterioare de MCP.

## Patru ID-uri care rezolvă probleme diferite

Acești identificatori au legătură între ei, dar nu sunt interschimbabili:

| Identificator | Ce identifică | Se păstrează la o reîncercare? |
| --- | --- | --- |
| ID JSON-RPC | O cerere și un răspuns | Nu; folosiți un ID de cerere nou |
| ID de activitate MCP | O activitate de lungă durată | Da; păstrați-l pentru interogări |
| Cheie de operație | O acțiune intenționată | Da; reutilizați-o pentru acea acțiune |
| ID de tichet | Rezultatul stocat | Da; returnați-l după verificare |

Notificările de progres și contextul de urmărire vă ajută să observați o cerere.
Anularea solicită oprirea lucrului. Niciuna dintre acestea nu împiedică crearea unui tichet duplicat.

## Construiți protecția

Creați cheia de operație înainte de primul apel al instrumentului și salvați-o împreună cu
fluxul de lucru. Fiecare încercare de a crea același tichet intenționat folosește aceeași cheie:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Un tichet intenționat diferit primește o cheie nouă. În producție, generați o valoare opacă,
imposibil de ghicit, în loc să includeți date despre clienți în cheie.

Iată o definiție propusă pentru un instrument MCP, pentru un adaptor construit în jurul funcției auxiliare.
Exercițiul de mai jos apelează metode Python obișnuite: nu înregistrează această
definiție, nu validează aceste scheme și nu expune un endpoint MCP pe fir.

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

Identitatea apelantului autentificat provine din contextul serverului, nu din
datele de intrare ale instrumentului furnizate de model. Asociați fiecare operație stocată cu:

- apelantul, entitatea găzduită sau contul de serviciu respectiv;
- numele și versiunea instrumentului; și
- o valoare hash a intrărilor normalizate care definesc acțiunea externă.

Hash-ul intrărilor răspunde la o întrebare simplă: „Această reîncercare solicită același
tichet?” Dacă cheia este deja asociată cu un alt titlu, respingeți apelul.
Returnarea unui rezultat anterior pentru date de intrare modificate ar ascunde o eroare de contract.

Salvați revendicarea cu o singură operație atomică asupra bazei de date. „Atomică” înseamnă că doi lucrători
nu pot observa amândoi o înregistrare goală și deveni amândoi proprietarii ei. O blocare locală a procesului
nu este suficientă când o altă instanță de server poate primi reîncercarea.

Fluxul de lucru creează cheia când acțiunea este `planned`. Exemplul apoi
persistă aceste stări:

- `claimed`: un lucrător a rezervat operația;
- `completed`: sistemul de tichete a returnat un rezultat; și
- `verified`: o citire din sistemul de tichete confirmă rezultatul.

O cădere poate lăsa starea stocată la `claimed` chiar și după ce tichetul a fost
creat. Tratați orice revendicare neterminată ca incertă până când dovezile externe clarifică situația. Nu presupuneți că
înseamnă „nu s-a întâmplat nimic”. `claimed` înseamnă „nu s-a întâmplat nimic”.

## Recuperați înainte de a reîncerca

Când un apel al instrumentului eșuează, stabiliți ce se știe înainte de a trimite o altă operație de
scriere externă:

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

O validare care eșuează înainte de apelarea API-ului pentru tichete este o eroare cunoscută.
Nu reîncercați aceleași date de intrare invalide: corectați-le mai întâi. Dacă modificarea schimbă
tichetul intenționat, creați o cheie nouă pentru acea acțiune nouă.

Dacă este posibil ca cererea să fi ajuns la sistemul de tichete, reconciliați mai întâi.
Reconcilierea înseamnă compararea revendicării salvate cu înregistrarea de tichet
autoritativă. Returnați tichetul existent dacă se găsește exact o înregistrare care corespunde.
Reîncercați numai când se confirmă cu certitudine că tichetul lipsește, iar contractul sistemului din aval
face ca o nouă încercare să fie sigură.

„Nu a fost găsit” nu este întotdeauna o concluzie certă. Un furnizor cu o căutare cu
consistență eventuală poate necesita o așteptare limitată și o nouă verificare. Dacă sistemul nu poate fi
căutat, oferă rezultate contradictorii sau nu poate deduplica în siguranță o altă
încercare, opriți-vă și raportați `outcome unknown`. Uneori, oprirea în acest punct se numește
„eșuare în mod închis”: fluxul de lucru refuză să ghicească.

## Dovezi, activități și anulare

Un răspuns al instrumentului spune ce a raportat instrumentul. Un punct de control stocat arată ce a
înregistrat fluxul de lucru. Cele mai solide dovezi provin din sistemul care deține
rezultatul: în acest exemplu, o citire din sistemul de tichete care găsește exact un
tichet corespunzător.

Adaptați dovezile la risc. ID-ul unui mesaj de la furnizor poate fi suficient pentru o notificare
cu risc redus. Plățile, implementările și acțiunile distructive pot necesita dovezi din starea furnizorului, registru contabil sau revizuire manuală.
pot necesita dovezi din starea furnizorului, registru contabil sau revizuire manuală.

Extensia MCP Tasks completează acest model pentru lucrul de lungă durată. Un ID de activitate
permite clientului să reia interogarea după o deconectare, dar nu identifică și nu
deduplică tichetul în sine. Când se folosesc Tasks, identitățile se leagă
astfel:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Anularea este cooperativă, nu o revenire în starea anterioară. Tichetul poate fi creat în continuare
după confirmarea anulării, așa că un rezultat incert necesită în continuare
reconciliere.

## Recuperarea în funcție de modul de așteptare

Un sidecar răspunde la o întrebare: a avut loc scrierea mea? MCP 2026-07-28 oferă
clientului alte trei modalități de a aștepta lucrul, iar fiecare eșuează diferit. Niciuna
nu răspunde în locul dvs. la această întrebare:

| Model | Mecanism MCP | Fluxul folosit | Cine îl inițiază | Ce se întâmplă la o eroare | Ce face clientul în continuare | Laborator |
| --- | --- | --- | --- | --- | --- | --- |
| **Întreabă din nou mai târziu** | Extensia Tasks, `io.modelcontextprotocol/tasks`: o extensie Beta la care optați, nu parte a protocolului de bază. Un apel returnează un ID de activitate pentru interogare cu `tasks/get`. | Niciun flux menținut deschis. Fiecare interogare este o cerere separată. | Clientul declară extensia. Serverul decide, pentru fiecare cerere, dacă returnează o activitate. | Un `tasks/cancel` este confirmat cât timp activitatea este încă `working`. | Păstrați ID-ul activității alături de cheia de operație. După anulare, reconciliați înainte de a scrie din nou. | [Laboratorul Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Anunță-mă când se schimbă catalogul** | De bază `subscriptions/listen`. | Fluxul de răspuns de lungă durată al cererii de ascultare. | Clientul, specificând tipurile de notificări dorite. | Fluxul se încheie fără rezultat. O modificare făcută cât timp fluxul era oprit nu este retransmisă. | Începeți din nou ascultarea cu un ID de cerere nou, apoi recitiți înregistrarea de care depindeți. | [Laboratorul Abonamente](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Anunță-mă cum progresează această cerere** | De bază `notifications/progress` pentru cererea `progressToken`. | Fluxul de răspuns al acelei cereri. | Clientul, trimițând un `progressToken`. Serverul decide dacă raportează. | Răspunsul se pierde după ce operația de scriere a fost executată. | Trimiteți o cerere nouă cu un ID de cerere nou și **aceeași** cheie de operație. | [Laboratorul Abonamente](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Păstrați distincte cele două niveluri:

- **Mecanismele protocolului** stabilesc ce cerere, flux sau handle folosiți în continuare.
  Un răspuns pierdut nu poate fi reluat: „Un flux de răspuns întrerupt pierde cererea
  în curs; clienții **TREBUIE** să o trimită din nou ca pe o cerere nouă cu un ID de cerere nou
  ” ([jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Pentru a continua să primiți modificări după întreruperea fluxului de ascultare, deschideți unul nou,
  iar cu un ID de activitate puteți interoga din nou.
- **Recuperarea locală prin sidecar** este o practică de inginerie: cheia de operație,
  revendicarea atomică, reconcilierea cu sistemul oficial de evidență și oprirea când
  rezultatul este necunoscut. Numai acest nivel împiedică o reîncercare să creeze
  `T-0002`. Acesta rulează în codul dvs., indiferent de comportamentul protocolului.

Urmele de mai jos provin din rulări reale ale laboratoarelor, prin transporturi în memorie, așa că
nu arată o întrerupere reală a rețelei. Lecția despre
[transmiterea în timp real](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
le prezintă integral, împreună cu comenzile care le capturează și le verifică.
Fiecare extras arată câte o linie pentru fiecare mesaj, cu `->` pentru client către server, `<-`
pentru server către client, `XX` pentru un răspuns eliminat de releul de testare și `#` pentru ceea ce
a văzut aplicația clientului. Extrasele omit `jsonrpc`, metadatele cererii și
unele câmpuri ale rezultatului; lecția respectivă enumeră toate omisiunile.

### Confirmarea anulării nu înseamnă revenire în starea anterioară

Din [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
unde `<taskId>` maschează un ID aleatoriu:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Ce arată:** serverul a confirmat anularea, iar următoarea interogare a afișat în continuare
starea `working`. Specificația
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
spune că starea "**POATE** rămâne `working` (sau poate avea o altă stare neterminală)
după confirmare, și **POATE** ajunge în cele din urmă la o stare terminală diferită de
`cancelled` dacă activitatea s-a încheiat înainte ca anularea să intre în vigoare.” Dacă
activitatea respectivă ar fi scrierea unui tichet, tot ar trebui să reconciliați.

### O modificare ratată nu este retransmisă

Din [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
după ce fluxul de ascultare al conexiunii `A`s-a `listen-1` întrerupt:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ce arată:** noul flux are un ID nou și o confirmare nouă, dar
scrierea efectuată cât timp nu era deschis niciun flux ajunge doar prin citire.
Tratați o notificare ca pe un indiciu de a citi sistemul oficial de evidență, nu ca pe un
jurnal al modificărilor.

### Un răspuns pierdut necesită aceeași cheie de operație

Din [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
unde releul de testare elimină răspunsul la o cerere cu cheie `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Ce arată:** aceasta este povestea `T-0001` în mesaje MCP reale. Operația de scriere
a fost executată înainte de pierderea răspunsului. Reîncercarea este o cerere nouă (cu ID-ul 4) și aceeași
cheie de operație, astfel încât serverul returnează rezultatul inițial în loc să adauge o
a doua activitate. `-32001` este codul de timeout propriu al SDK-ului Python, nu o eroare de specificație.

## Rulați exercițiul de injectare a erorilor

Exemplul folosește două fișiere SQLite: unul reprezintă depozitul de operații, iar
celălalt reprezintă sistemul extern de tichete. Nu există o tranzacție care să se extindă la
ambele fișiere. Eroarea este injectată după confirmarea tichetului, dar înainte ca
sidecarul să înregistreze finalizarea.

Metoda Python directă acceptă `caller_id` ca înlocuitor pentru contextul autentificat al
serverului. Nu adăugați `caller_id` la schema de intrare MCP controlată de model
.

Prevedeți rezultatul înainte de a rula testele:

| Cale | Rezultatul după reîncercare | Numărul de tichete |
| --- | --- | --- |
| Reîncercare oarbă | Creează `T-0002` după pierderea răspunsului pentru `T-0001` | 2 |
| Reîncercare protejată | Găsește și returnează `T-0001` | 1 |

Instalați Python 3.13 cu modulul standard `sqlite3` inclus. Din rădăcina depozitului
rulați:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

În Windows, aceleași comenzi funcționează în PowerShell; dacă este necesar, înlocuiți
`python` cu `py -3.13`. Comanda se încheie cu `Ran 6 tests` și `OK`.
Creează fișiere SQLite temporare și le șterge după teste.

Dacă Python nu este găsit, instalați Python 3.13 și redeschideți terminalul. Dacă
comanda raportează `No module named 'sqlite3'`, folosiți o instalare Python care
include SQLite. Dacă nu sunt găsite teste, verificați dacă directorul curent este
`08-BestPractices/reliability-sidecars/python` și rulați din nou comanda.

Cele șase teste arată că:

1. o reîncercare oarbă creează un duplicat;
2. pierderea răspunsului și repornirea recuperează un tichet dintr-o revendicare persistentă;
3. o reîncercare verificată reutilizează rezultatul salvat;
4. datele de intrare modificate sau dovezile externe contradictorii sunt respinse;
5. o revendicare existentă fără dovezi externe se oprește în siguranță; și
6. revendicările concurente permit un singur proprietar, fără a anula un rezultat verificat.

Deschideți exemplul:

- [Implementarea în Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Teste deterministe](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Urmăriți `test_guarded_retry_reconciles_after_response_loss` în fișierul de testare:
identificați locul în care primul apel își pierde răspunsul, locul în care sidecar-ul repornit
reutilizează cheia și aserțiunile pentru numărul de tichete și starea finală. Comparați
acest lucru cu `test_naive_retry_repeats_a_committed_effect`. Apoi explicați de ce o cheie nouă
pentru aceeași acțiune ar anula protecția.

Verificați-vă explicația: primul apel lasă o înregistrare `claimed` persistentă
după crearea tichetului. Sidecar-ul repornit găsește tichetul folosind aceeași
cheie, returnează `T-0001`rezultatul și înregistrează `verified`; numărul de tichete rămâne
unu. O cheie nouă identifică o operațiune diferită și nu poate recupera revendicarea respectivă.

Acum urmăriți `test_existing_claim_without_evidence_does_not_repeat_effect` și
`test_same_key_with_different_input_is_rejected`. Pentru fiecare, notați
starea stocată sau datele de intrare modificate, excepția generată și dacă se creează un al doilea
tichet. Comparați notițele cu aserțiunile: o revendicare incertă
generează `OperationInProgress`, iar datele de intrare modificate generează `OperationKeyConflict`,
; niciunul dintre cazuri nu justifică crearea unui alt tichet. Testul de conflict verifică, de asemenea, dacă
dovezile externe neconcordante generează `ReconciliationConflict`.

În cele din urmă, schițați cum ar putea propria operațiune de scriere să caute înregistrarea destinației
folosind o cheie de operațiune. Dacă destinația nu poate stabili dacă a
efectuat acțiunea, descrieți cum veți comunica operatorului rezultatul incert, în loc să ghiciți.
operatorului în loc să ghiciți.

Exemplul omite intenționat închirierile pentru revendicările învechite. O politică de preluare în producție
necesită o închiriere cu durată limitată, un transfer atomic al proprietății și o nouă
verificare externă înainte de executare.

## Implementare comunitară opțională

Agent Enhancer Utilities este o implementare comunitară a acestui
tipar la nivel de aplicație. Planificatorul său selectează o abordare de recuperare, iar
punctul său de control înregistrează stările de revendicare și de rezultat incert. Instrumentul de domeniu sau serverul MCP
execută și verifică în continuare acțiunea reală. Acest serviciu nu face
parte din specificația MCP și nu este necesar pentru această lecție.

| Conceptul lecției | Componenta Agent Enhancer | Limită importantă |
| --- | --- | --- |
| Plan de recuperare | `workflow-guard-planner` | Nu apelează instrumentul de domeniu |
| Revendicare și recuperare | `workflow-checkpoint` | `external_proof` rămân `false` |
| Reluare exactă din sidecar | `lab.invoke_tool` | Folosește o cheie de idempotență separată |
| Verificarea acțiunii reale | Căutare la destinație/citire de verificare | Este gestionată de MCP-ul domeniului |

Pentru reîncercarea exactă a unui singur apel sidecar, `lab.invoke_tool` acceptă o cheie exterioară
`idempotency_key`. Această cheie identifică invocarea sidecar-ului; nu este cheia
de afaceri `operation_key` folosită pentru tichet.

Contractul public etichetat și un exemplu opțional conectat în rețea sunt disponibile
aici:

- [Contractul Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Exemplu de planificator și domeniu simulat](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Aceste linkuri ilustrează tiparul aplicației. Ele nu afirmă că serviciul
găzduit respectă MCP `2026-07-28`, iar starea punctului de control nu constituie niciodată
o dovadă externă a tichetului.

## Listă de verificare pentru producție

- [ ] Creați și salvați cheia operațiunii înainte de prima încercare externă.
- [ ] Asociați cheia cu apelantul, versiunea instrumentului și hash-ul normalizat al datelor de intrare.
- [ ] Respingeți datele de intrare modificate pentru o cheie existentă.
- [ ] Atribuiți atomic un singur proprietar printr-o operațiune asupra unui depozit partajat.
- [ ] Transmiteți cheia furnizorului din aval atunci când acesta acceptă idempotența.
- [ ] Reconciliați rezultatele incerte înaintea unei noi scrieri.
- [ ] Păstrați rezultatele verificate și dovezile pe întreaga perioadă de reîncercare.
- [ ] Opriți-vă pentru verificare atunci când rezultatul extern nu poate fi stabilit în siguranță.

## Rezumat și pașii următori

Un timeout lasă rezultatul unei scrieri necunoscut. Păstrați stabilă cheia operațiunii,
verificați înregistrarea destinației și opriți-vă dacă lipsesc dovezile sau
acestea sunt contradictorii. Exemplul local demonstrează recuperarea la nivel de aplicație, nu un
punct final MCP sau o implementare completă pentru producție.

Anterior: [Bune practici pentru dezvoltarea MCP](../README.md).
Următorul: [Studii de caz](../../09-CaseStudy/README.md).

## Referințe

- [Specificația MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` îndrumări privind instrumentele](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extensia MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` abonamente](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specificația JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
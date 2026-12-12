# Reîncercări sigure pentru instrumentele MCP: un tipar de sidecar pentru fiabilitate

Lipsa unui răspuns nu înseamnă că acțiunea nu a avut loc. Un instrument pentru tichete de asistență
poate crea un tichet `T-0001` și apoi își poate pierde conexiunea înainte ca clientul să vadă
rezultatul. Dacă clientul reîncearcă fără discernământ, poate crea `T-0002`.

Această lecție arată cum să recunoști acel rezultat incert, să păstrezi o singură
identitate stabilă pentru acțiunea intenționată și să verifici sistemul de tichete înainte de a încerca
din nou. Exercițiul Python aferent rulează local, folosind biblioteca standard
și SQLite.

> Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivel:** Intermediar. **Durată:** 60–120 de minute, fără a include configurarea și descărcările.
Această ramură opțională urmează [cele mai bune practici de dezvoltare MCP](../README.md);
și presupune că ai terminat mai întâi căutarea în documentație. Ar trebui să poți citi Python,
să rulezi comenzi și să recunoști instrumentele MCP și obiectele JSON. Nu este necesar niciun cont în cloud
sau nicio cheie API pentru modele.

## Obiective de învățare

După această lecție, vei putea:

- Să explici de ce pierderea unui răspuns nu dovedește că o operație de scriere a eșuat.
- Să deosebești o cheie de operație de un ID de solicitare, de sarcină sau de tichet.
- Să folosești testele furnizate pentru a compara o reîncercare fără discernământ cu una protejată.
- Să decizi când să reconciliezi un rezultat și când să te oprești în loc să reîncerci.
- Să deosebești recuperarea la nivel de protocol pentru sarcini, abonamente și progres de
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

Conexiunea se întrerupe după ce tichetul este înregistrat, dar înainte de sosirea rezultatului.
Clientul știe doar că răspunsul lipsește. Nu știe dacă
tichetul lipsește. Reutilizarea cheii de operație permite instrumentului să găsească și să returneze
`T-0001` în loc să creeze `T-0002`.

## Ce face un sidecar de fiabilitate

Un sidecar de fiabilitate este un cod la nivel de aplicație care păstrează starea de recuperare asociată unui
instrument. Poate fi o bibliotecă, un middleware, un serviciu cu bază de date sau pur și simplu
o parte din implementarea instrumentului. Nu trebuie să fie un proces separat
și nu este o funcționalitate a protocolului MCP.

Sidecarul are patru sarcini:

1. să salveze acțiunea intenționată înainte de a apela sistemul extern;
2. să permită unui singur lucrător să revendice acea acțiune;
3. să păstreze suficientă stare pentru recuperarea după o cădere; și
4. să verifice sistemul extern atunci când rezultatul este incert.

În MCP `2026-07-28`MCP nu are o sesiune la nivel de protocol, așa că cheia de operație este un argument obișnuit al instrumentului
susținut de starea durabilă a aplicației. Același tipar funcționează și cu versiuni anterioare
ale MCP.
De asemenea, același tipar funcționează și cu versiuni anterioare ale MCP.

## Patru ID-uri care rezolvă probleme diferite

Acești identificatori au legătură între ei, dar nu sunt interschimbabili:

| Identificator | Ce identifică | Se păstrează la o reîncercare? |
| --- | --- | --- |
| ID JSON-RPC | O singură solicitare și un singur răspuns | Nu; folosește un ID nou pentru solicitare |
| ID de sarcină MCP | O singură sarcină de lungă durată | Da; păstrează-l pentru interogare |
| Cheie de operație | O singură acțiune intenționată | Da; reutilizeaz-o pentru acea acțiune |
| ID de tichet | Rezultatul stocat | Da; returnează-l după verificare |

Notificările de progres și contextul de urmărire te ajută să observi o solicitare.
Anularea cere oprirea lucrului. Niciuna dintre acestea nu împiedică crearea unui tichet duplicat.

## Construiește mecanismul de protecție

Creează cheia de operație înainte de primul apel al instrumentului și salveaz-o împreună cu
fluxul de lucru. Fiecare încercare de a crea același tichet intenționat folosește aceeași cheie:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Un tichet intenționat diferit primește o cheie nouă. În producție, generează o valoare opacă,
imposibil de ghicit, în loc să incluzi datele clientului în cheie.

Iată o definiție propusă pentru un instrument MCP, ca adaptor în jurul funcției ajutătoare.
Exercițiul de mai jos apelează metode Python obișnuite: nu înregistrează această definiție,
nu validează aceste scheme și nu expune un endpoint MCP pe fir.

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
datele de intrare ale instrumentului furnizate de model. Limitează fiecare operație stocată la:

- acel apelant, locatar sau cont de serviciu;
- numele și versiunea instrumentului; și
- o valoare hash a intrărilor normalizate care definesc acțiunea externă.

Hashul intrărilor răspunde la o întrebare simplă: „Această reîncercare solicită același
tichet?” Dacă cheia este deja asociată unui alt titlu, respinge apelul.
Returnarea unui rezultat anterior pentru date de intrare modificate ar ascunde o eroare de contract.

Salvează revendicarea printr-o singură operație atomică asupra bazei de date. „Atomic” înseamnă că doi lucrători
nu pot observa amândoi o înregistrare goală și deveni amândoi proprietari. O blocare locală la nivel de proces
nu este suficientă dacă o altă instanță a serverului poate primi reîncercarea.

Fluxul de lucru creează cheia în timp ce acțiunea este `planned`. Apoi, exemplul
persistă aceste stări:

- `claimed`: un lucrător a rezervat operația;
- `completed`: sistemul de tichete a returnat un rezultat; și
- `verified`: o citire din sistemul de tichete confirmă rezultatul.

O cădere poate lăsa starea stocată la `claimed` chiar și după ce tichetul a fost
creat. Consideră fiecare revendicare neterminală ca fiind incertă până când dovezile externe clarifică situația.
Nu presupune că `claimed` înseamnă „nu s-a întâmplat nimic”.

## Recuperează înainte de a reîncerca

Când apelul unui instrument eșuează, stabilește ce se știe înainte de a trimite o altă
operație de scriere externă:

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

O validare care eșuează înainte de apelarea API-ului tichetelor este un eșec cunoscut.
Nu reîncerca aceleași date de intrare invalide: corectează-le mai întâi. Dacă modificarea schimbă
tichetul intenționat, creează o cheie nouă pentru acea acțiune nouă.

Dacă este posibil ca solicitarea să fi ajuns la sistemul de tichete, reconciliază mai întâi.
Reconcilierea înseamnă compararea revendicării salvate cu înregistrarea autoritativă a tichetului.
Returnează tichetul existent dacă găsești exact o înregistrare corespunzătoare.
Reîncearcă numai când absența tichetului este certă, iar contractul sistemului din aval
permite o nouă încercare în siguranță.

„Nu a fost găsit” nu este întotdeauna concludent. Un furnizor cu căutare cu consistență eventuală
poate necesita o așteptare limitată și o nouă verificare. Dacă sistemul nu poate fi
căutat, oferă rezultate contradictorii sau nu poate deduplica în siguranță o altă
încercare, oprește-te și raportează `outcome unknown`. Uneori, oprirea în acest punct se numește
„eșec închis”: fluxul de lucru refuză să ghicească.

## Dovezi, Tasks și anularea

Un răspuns al instrumentului arată ce a raportat instrumentul. Un punct de control stocat arată ce a
înregistrat fluxul de lucru. Cele mai puternice dovezi provin din sistemul care deține
rezultatul: în acest exemplu, o citire din sistemul de tichete care găsește exact un
tichet corespunzător.

Adaptează dovezile la risc. Un ID de mesaj al furnizorului poate fi suficient pentru o notificare
cu risc redus. Plățile, implementările și acțiunile distructive pot
necesita dovezi privind starea furnizorului, registrul contabil sau o verificare manuală.

Extensia MCP Tasks completează acest tipar pentru lucrări de lungă durată. Un ID de sarcină
permite clientului să reia interogarea după o deconectare, dar nu identifică
și nu deduplică tichetul în sine. Când se folosește Tasks, identitățile se leagă
astfel:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Anularea este cooperativă, nu o revenire asupra operației. Tichetul poate fi creat în continuare
după confirmarea anulării, așa că un rezultat incert necesită în continuare
reconciliere.

## Recuperează-te după fiecare mod de așteptare

Un sidecar răspunde la o singură întrebare: s-a efectuat scrierea mea? MCP 2026-07-28 oferă
clientului alte trei modalități de a aștepta lucrul, fiecare cu un mod de eșec diferit. Niciuna
nu răspunde în locul tău la această întrebare:

| Tipar | Mecanism MCP | Fluxul folosit | Cine îl inițiază | Ce se întâmplă la eșec | Ce face clientul în continuare | Laborator |
| --- | --- | --- | --- | --- | --- | --- |
| **Întreabă din nou mai târziu** | Extensia Tasks, `io.modelcontextprotocol/tasks`: o extensie Beta pe care o activezi explicit, nu parte din protocolul de bază. Un apel returnează un ID de sarcină, pe care îl interoghezi cu `tasks/get`. | Niciun flux nu rămâne deschis. Fiecare interogare este o solicitare separată. | Clientul declară extensia. Serverul decide, pentru fiecare solicitare, dacă returnează o sarcină. | Un `tasks/cancel` este confirmat cât timp sarcina este încă `working`. | Păstrează ID-ul sarcinii alături de cheia de operație. După anulare, reconciliază înainte de a scrie din nou. | [Laboratorul Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Anunță-mă când se schimbă catalogul** | De bază `subscriptions/listen`. | Fluxul de răspuns de lungă durată al solicitării de ascultare. | Clientul, specificând tipurile de notificări dorite. | Fluxul se încheie fără rezultat. O modificare făcută cât timp era întrerupt nu este redată ulterior. | Ascultă din nou cu un ID nou pentru solicitare, apoi citește din nou înregistrarea de care depinzi. | [Laboratorul de abonamente](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Spune-mi cum decurge această solicitare** | De bază `notifications/progress` pentru solicitare `progressToken`. | Fluxul de răspuns al solicitării respective. | Clientul, trimițând un `progressToken`. Serverul decide dacă raportează. | Răspunsul se pierde după executarea operației de scriere. | Trimite o solicitare nouă cu un ID nou pentru solicitare și cu aceeași **aceeași** cheie de operație. | [Laboratorul de abonamente](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Păstrează distincte cele două niveluri:

- **Mecanismele de protocol** stabilesc ce solicitare, flux sau identificator folosești în continuare.
  Un răspuns pierdut nu poate fi reluat: „Întreruperea unui flux de răspuns pierde solicitarea
  aflată în curs; clienții **TREBUIE SĂ** o retrimită ca solicitare nouă, cu un ID nou pentru solicitare
  ” ([jurnalul modificărilor](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Pentru a continua să primești modificări după întreruperea unui flux de ascultare, deschizi unul nou,
  iar un ID de sarcină îți permite să reiei interogarea.
- **Recuperarea locală prin sidecar** este o practică de inginerie: cheia de operație,
  revendicarea atomică, reconcilierea cu sistemul de evidență și oprirea când
  rezultatul este necunoscut. Numai acest nivel împiedică o reîncercare să creeze
  `T-0002`. Rulează în codul tău, indiferent de comportamentul protocolului.

Urmele de mai jos provin din rulări reale ale laboratoarelor, pe transporturi în memorie, așa că
nu arată o întrerupere reală a rețelei. Lecția despre
[transmiterea în timp real](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
le prezintă pe toate în întregime, împreună cu comenzile care le capturează și le verifică.
Fiecare fragment prezintă câte un rând pentru fiecare mesaj, folosind `->` pentru client către server, `<-`
pentru server către client, `XX` pentru un răspuns eliminat de releul de testare și `#` pentru ceea ce
a văzut aplicația client. Fragmentele omit `jsonrpc`, metadatele solicitării și
unele câmpuri ale rezultatului; lecția respectivă enumeră toate omisiunile.

### Confirmarea anulării nu înseamnă revenirea asupra operației

Din [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
unde `<taskId>` maschează un ID aleatoriu:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Ce demonstrează:** serverul a confirmat anularea, iar următoarea interogare a arătat în continuare
starea `working`. Specificația
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
spune că starea "**POATE** să rămână `working` (sau să devină o altă stare neterminală)
după confirmare, iar **POATE** să ajungă în cele din urmă la o stare terminală diferită de
`cancelled` dacă lucrul s-a încheiat înainte ca anularea să poată avea efect.” Dacă
lucrul respectiv ar fi fost scrierea unui tichet, tot ar trebui să reconciliezi.

### O modificare omisă nu este redată ulterior

Din [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
după ce fluxul de ascultare al lui `A`s-a deconectat `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Ce demonstrează:** noul flux are un ID nou și o confirmare nouă, dar
scrierea efectuată cât timp nu era deschis niciun flux este vizibilă doar prin citire.
Tratează o notificare ca pe un indiciu de a citi sistemul de evidență, nu ca pe un jurnal
de modificări.

### Un răspuns pierdut necesită aceeași cheie de operație

Din [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
unde releul de testare elimină răspunsul la un `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Ce demonstrează:** aceasta este povestea `T-0001` redată prin mesaje MCP reale. Scrierea
a fost executată înainte ca răspunsul să se piardă. Reîncercarea este o solicitare nouă, cu ID-ul (4) și aceeași
cheie de operație, așa că serverul returnează rezultatul original în loc să adauge o
a doua sarcină. `-32001` este codul propriu de timeout al SDK-ului Python, nu o eroare a specificației.

## Rulează exercițiul de injectare a erorilor

Exemplul folosește două fișiere SQLite: unul reprezintă magazinul de operații, iar
celălalt reprezintă sistemul extern de tichete. Nu există nicio tranzacție care să acopere
ambele fișiere. Eșecul este injectat după ce tichetul este înregistrat, dar înainte ca
sidecarul să înregistreze finalizarea.

Metoda Python directă acceptă `caller_id` ca substitut pentru contextul autentificat al
serverului. Nu adăuga `caller_id` la schema de intrare MCP controlată de model
.

Anticipează rezultatul înainte de a rula testele:

| Cale | Rezultat după reîncercare | Număr de tichete |
| --- | --- | --- |
| Reîncercare fără discernământ | Creează `T-0002` după pierderea răspunsului pentru `T-0001` | 2 |
| Reîncercare protejată | Găsește și returnează `T-0001` | 1 |

Instalați Python 3.13 cu modulul său standard `sqlite3` modul. Din rădăcina depozitului
rulați:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

În Windows, aceleași comenzi funcționează în PowerShell; dacă este necesar, înlocuiți
`python` cu `py -3.13`. Comanda se încheie cu `Ran 6 tests` și `OK`.
Creează fișiere SQLite temporare și le elimină după teste.

Dacă Python nu este găsit, instalați Python 3.13 și redeschideți terminalul. Dacă
comanda raportează `No module named 'sqlite3'`, folosiți o instalare Python care
include SQLite. Dacă nu sunt găsite teste, verificați dacă directorul curent este
`08-BestPractices/reliability-sidecars/python` și rulați din nou comanda.

Cele șase teste arată că:

1. o reîncercare oarbă creează un duplicat;
2. pierderea răspunsului, urmată de o repornire, recuperează un tichet dintr-o revendicare persistentă;
3. o reîncercare verificată reutilizează rezultatul salvat;
4. datele de intrare modificate sau dovezile externe contradictorii sunt respinse;
5. o revendicare existentă, fără dovezi externe, se oprește în siguranță; și
6. revendicările concurente admit un singur proprietar fără a regresa un rezultat verificat.

Deschideți exemplul:

- [Implementare Python](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Teste deterministe](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Urmăriți `test_guarded_retry_reconciles_after_response_loss` în fișierul de test:
identificați unde primul apel își pierde răspunsul, unde sidecar-ul repornit
reutilizează cheia și aserțiunile privind numărul de tichete și starea finală. Comparați
acest lucru cu `test_naive_retry_repeats_a_committed_effect`. Apoi explicați de ce o nouă
cheie pentru aceeași acțiune ar anula protecția.

Verificați-vă explicația: primul apel lasă o înregistrare `claimed` persistentă
după crearea tichetului. Sidecar-ul repornit găsește tichetul folosind
aceeași cheie, returnează `T-0001`, și înregistrează `verified`; numărul de tichete rămâne
unu. O cheie nouă identifică o operațiune diferită și nu poate recupera acea revendicare.

Acum urmăriți `test_existing_claim_without_evidence_does_not_repeat_effect` și
`test_same_key_with_different_input_is_rejected`. Pentru fiecare, notați
starea stocată sau datele de intrare modificate, excepția generată și dacă se creează un al doilea
tichet. Comparați notițele cu aserțiunile: o revendicare incertă
generează `OperationInProgress`, datele de intrare modificate generează `OperationKeyConflict`,
și niciunul dintre cazuri nu justifică crearea unui alt tichet. Testul de conflict verifică și
că dovezile externe care nu corespund generează `ReconciliationConflict`.

În cele din urmă, schițați cum ar putea operația voastră de scriere să caute înregistrarea
destinației folosind o cheie de operațiune. Dacă destinația nu poate stabili dacă
a efectuat acțiunea, descrieți cum veți comunica rezultatul incert unui
operator, în loc să ghiciți.

Exemplul omite în mod intenționat lease-urile revendicărilor învechite. O politică de preluare în producție
necesită un lease cu durată limitată, transfer atomic al proprietății și o altă
verificare externă înainte de executare.

## Implementare opțională a comunității

Agent Enhancer Utilities este o implementare comunitară a acestui
model la nivel de aplicație. Planificatorul său selectează o abordare de recuperare, iar
punctul său de control înregistrează stările revendicării și ale rezultatului incert. Instrumentul de domeniu sau serverul MCP
execută și verifică în continuare acțiunea reală. Acest serviciu nu face
parte din specificația MCP și nu este necesar pentru această lecție.

| Conceptul lecției | Componenta Agent Enhancer | Limitare importantă |
| --- | --- | --- |
| Plan de recuperare | `workflow-guard-planner` | Nu apelează instrumentul de domeniu |
| Revocare și recuperare | `workflow-checkpoint` | `external_proof` rămâne `false` |
| Reluare exactă a sidecar-ului | `lab.invoke_tool` | Folosește o cheie de idempotență separată |
| Verificarea acțiunii reale | Căutare în destinație/citirea valorii | Este gestionată de MCP-ul de domeniu |

Pentru o reîncercare exactă a unui singur apel sidecar, `lab.invoke_tool` acceptă o cheie externă
`idempotency_key`. Acea cheie identifică invocarea sidecar-ului; nu este cheia de
idempotență pentru operațiunea `operation_key` folosită pentru tichet.

Contractul public cu etichete și un exemplu opțional în rețea sunt disponibile
aici:

- [Contractul Reliability Sidecar v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Exemplu de planificator și domeniu simulat](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Aceste linkuri ilustrează modelul la nivel de aplicație. Ele nu susțin că
serviciul găzduit este conform cu MCP `2026-07-28`, iar starea punctului de control nu este niciodată considerată o dovadă externă
aferentă tichetului.

## Listă de verificare pentru producție

- [ ] Creați și salvați cheia de operațiune înainte de prima încercare externă.
- [ ] Asociați cheia cu apelantul, versiunea instrumentului și hash-ul normalizat al datelor de intrare.
- [ ] Respingeți datele de intrare modificate pentru o cheie existentă.
- [ ] Admiteți un singur proprietar printr-o operațiune atomică în depozitul partajat.
- [ ] Transmiteți cheia furnizorului din aval atunci când acesta acceptă idempotența.
- [ ] Reconciliați rezultatele incerte înainte de o altă scriere.
- [ ] Păstrați rezultatele verificate și dovezile pe toată durata ferestrei de reîncercare.
- [ ] Opriți-vă pentru verificare atunci când rezultatul extern nu poate fi stabilit în siguranță.

## Rezumat și pașii următori

Un timeout lasă rezultatul unei scrieri necunoscut. Păstrați stabilă cheia de operațiune,
verificați înregistrarea destinației și opriți-vă dacă dovezile lipsesc sau sunt
contradictorii. Exemplul local demonstrează recuperarea la nivel de aplicație, nu un endpoint MCP
sau o implementare completă pentru producție.

Anterior: [Bune practici pentru dezvoltarea MCP](../README.md).
Următorul: [Studii de caz](../../09-CaseStudy/README.md).

## Referințe

- [Specificația MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP `2026-07-28` îndrumări pentru instrumente](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Extensia MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP `2026-07-28` abonamente](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP `2026-07-28` anulare](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP `2026-07-28` jurnal de modificări](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specificația JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
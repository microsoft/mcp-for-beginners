# Extensia Tasks: returnați o sarcină, nu o promisiune

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unele apeluri de instrument durează mai mult decât ar trebui să aștepte un client. Cu extensia Tasks,
un server poate răspunde cu un `tools/call` în loc de
un rezultat. Clientul salvează identificatorul sarcinii, se deconectează și întreabă din nou mai târziu.
Poate întreba din nou chiar și după repornire.

Gândiți-vă la o sarcină ca la un tichet de garderobă. Predați haina și primiți un
tichet în loc să așteptați la tejghea. Puteți pleca, apoi reveni doar cu
tichetul și să întrebați dacă haina este gata. Totuși, tichetul nu dovedește că
haina vă aparține, așa că angajatul verifică în continuare cine sunteți.

> [!IMPORTANT]
> Tasks este o **extensie**, oficială MCP, nu face parte din protocolul de bază. Pagina
> [prezentare generală a extensiilor](https://modelcontextprotocol.io/extensions/overview)
> o listează ca fiind **Beta**, în curs de integrare în Core (verificată la 2026-12-04; pagina
> nu indică o dată pentru această etapă). Clienții și serverele o folosesc numai după ce
> au negociat-o. Python SDK 2.3.0 nu are o implementare Tasks încorporată.
> Singurele sale tipuri de sarcini sunt cele experimentale mai vechi din 2025-11-25. Acest laborator
> implementează pe cont propriu contractul de comunicație al extensiei, folosind
> mecanismele SDK pentru extensii: `Extension` și `MethodBinding` pe server, iar `ClientExtension`
> și `ResultClaim` pe client.

## Obiective de învățare

- Activați opțiunea `io.modelcontextprotocol/tasks` pentru fiecare solicitare și demonstrați că un
  server nu folosește niciodată Tasks pentru un client care nu a activat-o.
- Gestionați ambele forme de rezultat pentru un singur instrument: un rezultat `CallToolResult` imediat
  și un rezultat `CreateTaskResult` cu `resultType: "task"`.
- Salvați identificatorul unei sarcini, reporniți clientul și serverul și interogați același
  identificator până la finalizare cu `tasks/get`.
- Respectați valoarea de `pollIntervalMs`recomandată de server și folosiți o întârziere progresivă
  cu variație aleatorie dacă serverul nu recomandă una.
- Răspundeți unei solicitări de intrare primite în timpul sarcinii cu `tasks/update`.
- Citiți rezultatele și erorile terminale și tratați `tasks/cancel` ca pe o solicitare,
  nu ca pe o garanție.
- Refuzați accesul la identificatorul unei sarcini unui alt apelant.
- Aplicați regulile generale de negociere a extensiilor din SEP-2133 oricărei
  extensii, nu doar Tasks.

## Cerințe preliminare

Parcurgeți lecțiile despre [solicitări fără stare](../../03-GettingStarted/17-stateless-core/README.md),
[solicitări cu mai multe schimburi](../../03-GettingStarted/18-multi-round-trip/README.md),
și [funcționalități avansate ale protocolului](../mcp-protocol-features/README.md). Lecția despre
solicitări cu mai multe schimburi explică `inputRequests` și `inputResponses`, pe care
le reutilizează Tasks.

| Limbaj | Runtime | SDK fixat | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |

Nu sunt necesare resurse cloud sau acreditări pentru modele. Demonstrația folosește transportul
stdio. Testele rulează serverul și prin Streamable HTTP, în memorie, cu doi
apelanti demo. Alocați aproximativ 60–75 de minute.

## Când să folosiți o sarcină

Mai multe funcționalități MCP se ocupă de situații de tipul „durează ceva timp”. Ele răspund la întrebări
diferite.

| Mecanism | Întrebarea la care răspunde | Cât durează |
| --- | --- | --- |
| Notificări de progres | „Cum decurge această solicitare?” | Numai cât timp fluxul de răspuns al solicitării este deschis. Consultați [funcționalitățile avansate ale protocolului](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonamente | „Anunțați-mă când se schimbă catalogul.” | Numai cât timp un `subscriptions/listen` flux este deschis. Consultați [abonamentele](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Voi întreba din nou mai târziu.” | Serverul păstrează starea sarcinii, astfel încât aceasta supraviețuiește deconectării până la expirarea TTL-ului. |
| Cheie de idempotență sau cheie de operațiune | „Ați făcut deja acest lucru?” | Atât timp cât aplicația o stochează. Este o alegere de proiectare a aplicației, nu o funcționalitate MCP. |

O cheie de idempotență împiedică repetarea unui efect secundar când un apel este reîncercat. Un ID de
lucrare pe care un instrument îl returnează ca text este doar conținut într-un rezultat obișnuit. În ambele
cazuri, un client MCP generic nu poate interoga rezultatul, iar serverul nu
returnează `resultType: "task"`. Cu Tasks, protocolul definește chiar
identificatorul, metoda de interogare, schimbul de date de intrare și stările terminale, astfel încât
orice client care acceptă extensia poate urmări sarcina.

## Negocierea unei extensii

Aceleași reguli se aplică tuturor extensiilor, indiferent pe care o folosiți. Pagina despre
[versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
spune:

- Identificatorii extensiilor **TREBUIE** să respecte regulile de denumire a `_meta` cheilor, cu un prefix
  obligatoriu. Un identificator precum `tasks` nu este valid de unul singur.
- Dacă una dintre părți acceptă o extensie, iar cealaltă nu, partea care o acceptă
  TREBUIE **fie să revină la comportamentul protocolului de bază, fie să respingă** solicitarea cu o eroare adecvată.
  Extensiile
- AR TREBUI **să documenteze comportamentul alternativ așteptat.** SEP-2133

[adaugă că](https://modelcontextprotocol.io/seps/2133-extensions) prefixul furnizorului
AR TREBUI **să fie un nume de domeniu inversat, precum** sau
`io.modelcontextprotocol` . Extensiile oficiale folosesc prefixul `com.example`.
`io.modelcontextprotocol` În 2026-07-28 nu există o negociere inițială, așa că negocierea are loc la fiecare solicitare.

Un client declară extensia în câmpul
al solicitării. Serverul anunță același identificator în `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

câmpul `capabilities.extensions` din
răspunsul `server/discover` său. Valoarea `{}` înseamnă „acceptată, fără setări”.

Acest laborator documentează comportamentul alternativ astfel:

| Clientul nu declară Tasks și apelează... | Serverul... | Motiv |
| --- | --- | --- |
| `generate_report` | Rulează raportul sincron și returnează un rezultat obișnuit, complet. | Revenirea la comportamentul de bază este posibilă, deci serverul funcționează în mod degradat. |
| `generate_report` cu `require_approval: true` | Returnează eroarea `-32021` cu `data.requiredCapabilities.extensions`. | Aprobarea în timpul execuției necesită o sarcină, așa că serverul trebuie să respingă solicitarea. |
| `tasks/get`, `tasks/update`, sau `tasks/cancel` | returnează eroarea `-32021`. | Specificația Tasks impune acest lucru pentru clienții care nu au declarat extensia. |

SDK-ul aplică, de asemenea, regula prefixului. Definirea unei subclase `Extension` a
cu un identificator fără prefix generează o eroare `TypeError` de îndată ce Python citește
clasa.

## Cum funcționează o sarcină

```mermaid
sequenceDiagram
    autonumber
    participant C1 as Client, first run
    participant S as Server
    participant DB as SQLite task store
    participant C2 as Client, after restart

    C1->>S: tools/call generate_report, _meta declares io.modelcontextprotocol/tasks
    S->>DB: Insert the task and its owner, then commit
    S-->>C1: resultType task, taskId, status working, pollIntervalMs 250
    C1->>C1: Save handle.json and exit
    C2->>S: tasks/get with taskId, Mcp-Name header set to taskId
    S->>DB: Load the task for this caller only
    S-->>C2: status input_required, inputRequests approval-1
    C2->>S: tasks/update with inputResponses approval-1
    S-->>C2: Empty acknowledgment
    C2->>S: tasks/get with taskId
    S-->>C2: status completed, result holds the CallToolResult
```

O sarcină se află întotdeauna într-una dintre cele cinci stări.

| Stare | Terminală | Ce `tasks/get` include |
| --- | --- | --- |
| `working` | Nu | `pollIntervalMs` când serverul recomandă una |
| `input_required` | Nu | `inputRequests`, păstrând fiecare solicitare în așteptare |
| `completed` | Da | `result`, rezultatul solicitării originale, chiar și când aceasta are `isError: true` |
| `failed` | Da | `error`, eroarea JSON-RPC care a încheiat sarcina |
| `cancelled` | Da | Nimic în plus |

## Rularea laboratorului

Configurați [soluția Python](solution/python/README.md), apoi rulați această comandă din
`solution/python`:

```powershell
python -W error client.py
```

Clientul pornește trei procese de server separate prin stdio. Toate trei folosesc
același fișier SQLite. Veți vedea un rezultat similar cu acesta:

```text
1. Call without opting in to Tasks
2. Call with Tasks, save the handle, and disconnect
3. New client and new server process resume from the saved handle
  input requested (approval-1): Publish the report on 'quarterly incidents'? -> approve
{
  "protocolVersion": "2026-07-28",
  "withoutExtension": {
    "resultType": "complete",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  },
  "approvalWithoutExtension": {
    "code": -32021,
    "message": "Client did not declare required extension 'io.modelcontextprotocol/tasks'"
  },
  "handle": {
    "resultType": "task",
    "status": "working"
  },
  "resumed": {
    "status": "completed",
    "text": "Report on quarterly incidents: 3 findings, 0 blockers."
  }
}
```

| Rezultat | Ce arată |
| --- | --- |
| `protocolVersion` | Clientul și serverul au folosit 2026-07-28. |
| `withoutExtension` | Fără activarea extensiei, același instrument a returnat un rezultat obișnuit. Nu s-a creat nicio sarcină. |
| `approvalWithoutExtension` | Un apel care nu poate fi finalizat fără o sarcină a fost respins cu `-32021`. |
| `handle` | După activarea extensiei, serverul a returnat identificatorul unei sarcini. Clientul l-a salvat și s-a deconectat. |
| `input requested` | Un client nou, conectat la un proces de server nou, a interogat identificatorul salvat și a constatat că sarcina necesita aprobare. |
| `resumed` | După aprobare, sarcina s-a încheiat cu același text al raportului. |

### Citirea urmei de comunicație

O rulare prin Streamable HTTP este salvată în
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Aceasta arată opt schimburi: `server/discover`, `tools/call` care returnează o
sarcină, patru `tasks/get` interogări, o `tasks/update`și `tasks/get`.
rezultatul final `io.modelcontextprotocol/protocolVersion: 2026-07-28`
Fiecare solicitare conține `_meta`în `<taskId>`. ID-urile sarcinilor sunt înlocuite cu
. Iată interogarea care găsește

```json
{
  "request": {
    "headers": {
      "mcp-protocol-version": "2026-07-28",
      "mcp-method": "tasks/get",
      "mcp-name": "<taskId>"
    },
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "method": "tasks/get",
      "params": {
        "taskId": "<taskId>",
        "_meta": {
          "io.modelcontextprotocol/protocolVersion": "2026-07-28",
          "io.modelcontextprotocol/clientInfo": { "name": "mcp", "version": "0.1.0" },
          "io.modelcontextprotocol/clientCapabilities": {
            "extensions": { "io.modelcontextprotocol/tasks": {} }
          }
        }
      }
    }
  },
  "response": {
    "status": 200,
    "body": {
      "jsonrpc": "2.0",
      "id": 6,
      "result": {
        "resultType": "complete",
        "taskId": "<taskId>",
        "status": "input_required",
        "statusMessage": "Waiting for approval to publish.",
        "pollIntervalMs": 1000,
        "inputRequests": {
          "approval-1": {
            "method": "elicitation/create",
            "params": { "mode": "form", "message": "Publish the report on 'quarterly incidents'?" }
          }
        }
      }
    }
  }
}
```

sarcina în așteptarea datelor de intrare: `createdAt`, `ttlMs`Acest extras omite câteva câmpuri, precum
, `requestedSchema`câmpul `_meta`al solicitării de elicitation și
`tasks/get` câmpul `resultType: "complete"`al serverului. Observați că rezultatul `CreateTaskResult`
folosește `tools/call` . Numai `"task"`.

solicitarea de `python -W error wire_trace.py --check`
folosește `solution/python`.

## .

Verificarea urmei comise se face rulând
[din](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
Înțelegerea regulilor

| Aceste reguli provin din | specificația Tasks | cu excepția cazurilor în care tabelul indică altceva. Cuvintele-cheie corespund exact celor din specificație. | Regulă |
| --- | --- | --- | --- |
| Cuvânt-cheie `CreateTaskResult` Unde apare în laborator | **Sursă** | `intercept_tool_call` Un server returnează | [unui client care nu a inclus extensia în acea solicitare][spec-negotiation] |
| NU TREBUIE `CreateTaskResult` verifică mai întâi extensiile declarate în solicitare. | **Negocierea capabilităților** | `word_count` Un server returnează `generate_report` la discreția sa, pentru fiecare solicitare | [POATE][spec-negotiation] |
| răspunde întotdeauna imediat. `CallToolResult` returnează o sarcină. `CreateTaskResult` | **Negocierea capabilităților** | `TasksClientExtension` Un client care declară extensia este pregătit să gestioneze fie `resultType: "task"`. | [fie][spec-negotiation] |
| TREBUIE `-32021` declară | **Negocierea capabilităților** | `require_approval` Un server care nu poate servi un client care nu declară extensia fără o sarcină returnează | [și indică extensia][spec-negotiation] |
| `resultType` TREBUIE `"task"` fără activarea extensiei `CreateTaskResult` Negocierea capabilităților | **este**, **activată pentru** | și niciodată pentru alt rezultat `"task"`. `tasks/*` TREBUIE `"complete"`. | [NU TREBUIE][spec-polymorphic] |
| Identificatoarele folosesc `CreateTaskResult` rezultatele folosesc | **Rezultate polimorfe** | Un server returnează | [numai după crearea durabilă a sarcinii][spec-creation] |
| NU TREBUIE `pollIntervalMs`Tranzacția de inserare SQLite este confirmată înainte ca identificatorul să fie returnat. | **Crearea sarcinilor**, **Clienții respectă** | `TaskClient.wait` , care se poate schimba pe parcursul unei sarcini | [AR TREBUI][spec-polling] |
| POATE | **folosește cel mai recent interval: 250 ms în timpul execuției și 1000 ms în așteptarea datelor de intrare.** | `save_handle` Interogarea sarcinilor `load_handle` | [Clienții persistă ID-urile sarcinilor, astfel încât interogarea să poată fi reluată după o repornire][spec-polling] |
| AR TREBUI `input_required`, `inputRequests` și | **Interogarea sarcinilor** | `tasks/get` Pentru `approval-1` conține fiecare solicitare în așteptare | [TREBUIE][spec-polling] |
| returnează `inputRequests` până când primește răspuns. | **Interogarea sarcinilor** | Clienții tratează fiecare intrare `decline_all`ca pe solicitarea autonomă echivalentă | [TREBUIE][spec-update] |
| Politica implicită de răspuns, `inputRequests` , refuză orice lucru pe care o persoană nu l-a verificat. | **Solicitări de actualizare a sarcinilor** | `approval-1` Fiecare | [cheie este unică pe toată durata de viață a sarcinii][spec-update] |
| Un server confirmă `tasks/update` cu un rezultat gol și ignoră cheile care nu sunt în așteptare | **TREBUIE**, **AR TREBUI** | Cheile necunoscute și repetate sunt confirmate, dar nu au niciun efect. | [Solicitări de actualizare a sarcinii][spec-update] |
| Anularea folosește `tasks/cancel`niciodată `notifications/cancelled` | **NU TREBUIE** | `TaskClient.cancel` | [Anularea sarcinii][spec-cancel] |
| După confirmarea anulării, starea poate rămâne `working` și se poate încheia într-o stare diferită de `cancelled` | **POATE** | O sarcină în curs se oprește la pasul următor. O sarcină finalizată rămâne `completed`. | [Anularea sarcinii][spec-cancel] |
| `failed` nu este folosit niciodată pentru un rezultat al unui instrument cu `isError: true`. O sarcină eșuată include `error`și ar trebui să includă `statusMessage` | **NU TREBUIE**, **TREBUIE**, **AR TREBUI** | O aprobare refuzată este `completed` cu `isError`. O eroare a rendererului este `failed` cu `-32603`. | [Erori de execuție a sarcinii][spec-exec-errors] |
| În cazul Streamable HTTP, clientul setează `Mcp-Name` la `params.taskId` pentru `tasks/get`, `tasks/update`, iar `tasks/cancel` | **TREBUIE** | Modelele de solicitare setează `name_param = "taskId"`, astfel încât SDK-ul completează antetul. | [Antete de rutare][spec-routing] |
| Un `taskId` nevalid sau necunoscut returnează `-32602` | **TREBUIE** pentru `tasks/get`, **AR TREBUI** pentru actualizare și anulare | Toate cele trei metode returnează `-32602` „Nu s-a putut prelua sarcina: Sarcina nu a fost găsită”. | [Erori de protocol][spec-protocol-errors] |
| Un client care nu declară extensia și trimite `tasks/get`, `tasks/update`sau `tasks/cancel` primește `-32021` | **TREBUIE** | `_load` apelează metoda `require_client_extension`. | [Erori de protocol][spec-protocol-errors] |
| ID-urile sarcinilor au suficientă entropie încât o terță parte să nu le poată ghici | **TREBUIE** | `secrets.token_urlsafe(32)` | [Considerații de securitate][spec-security] |
| Un server autentifică și autorizează fiecare solicitare de sarcină | **TREBUIE** | Fiecare sarcină este stocată împreună cu proprietarul său și este încărcată numai pentru acel proprietar. | [Considerații de securitate][spec-security] |
| După TTL, un server poate marca o sarcină ca `failed` și o poate șterge | **POATE** | Laboratorul șterge o sarcină expirată și returnează `-32602` „Sarcina a expirat”. | [Interogarea periodică a sarcinii][spec-polling] |
| În cazul HTTP, un server respinge un `Mcp-Name` antet care nu corespunde corpului, cu HTTP 400 și `-32020` | **TREBUIE** (de bază) | `check_routing_header` | [Validarea serverului Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Exercițiu practic în acest laborator

Aceste alegeri nu sunt cerințe ale specificației. Sunt practici de inginerie care
fac laboratorul mai sigur sau mai ușor de urmat.

- **Aceeași eroare pentru sarcina altui apelant.** Specificația impune o
  verificare a autorizării pentru fiecare solicitare de sarcină, dar nu definește o eroare pentru un
  apelant neautorizat. Laboratorul returnează aceeași eroare `-32602` „Sarcina nu a fost găsită” ca și
  pentru o sarcină inexistentă, astfel încât un apelant nu poate afla dacă sarcina altcuiva
  există.
- **Interval de așteptare cu variație aleatorie.** Când serverul sugerează un interval, clientul
  așteaptă acel interval plus o variație aleatorie de până la 10%, ceea ce distribuie solicitările mai uniform între mulți
  clienți. Dacă nu există nicio sugestie, intervalul de așteptare crește de la 1 secundă până la maximum 30 de
  secunde.
- **`Mcp-Name` validarea pentru `tasks/*`.** Tabelul antetelor de bază enumeră
  `Mcp-Name` numai pentru `tools/call`, `resources/read`, și `prompts/get`, iar
  SDK-ul verifică doar acele metode. Deoarece specificația Tasks impune clienților să
  trimită `Mcp-Name` pentru rutare, laboratorul aplică regula de validare a serverului de bază
  și la `tasks/*` astfel încât routerul și serverul să nu fie niciodată în dezacord cu privire la
  sarcina vizată de o solicitare.
- **Un lucrător leneș.** Raportul simulat avansează cu un pas de fiecare dată când
  sarcina este încărcată, în funcție de ceas. Astfel, testele rămân deterministe.
  Un server real execută lucrările în fundal sau într-o coadă.
- **Stocare SQLite.** SQLite este suficient pentru a demonstra că o sarcină supraviețuiește unei
  reporniri. O implementare cu mai multe instanțe de server are nevoie de stocare partajată,
  sau de rutare după `Mcp-Name` către instanța care deține sarcina.
- **Un principal local în stdio.** Stdio nu are autentificare, așadar fiecare
  sarcină stdio aparține utilizatorului local. Prin HTTP, sarcinile aparțin apelantului
  autentificat.
- **Tokenuri demo fixe.** Testele HTTP acceptă `alice-token` și
  `bob-token`. Un server real validează tokenurile emise de un server
  de autorizare.

> [!WARNING]
> Un ID de sarcină nu dovedește că apelantul are dreptul să vadă sarcina. Specificația
> permite unui server să trateze ID-urile sarcinilor ca tokenuri de tip bearer pentru starea stocată de acesta, dar
> impune în continuare verificarea autentificării și autorizării pentru fiecare
> solicitare de sarcină. Asociați fiecare sarcină cu apelantul care a creat-o.

## Înțelegerea serverului

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definește o singură clasă de extensie.
`intercept_tool_call` se execută înaintea gestionării obișnuite a instrumentelor de către SDK, astfel încât poate
alege forma rezultatului:

```python
if not client_declared_tasks(ctx):
    if arguments.require_approval:
        # Mid-flight approval needs a task, so reject with -32021.
        require_client_extension(ctx, TASKS_EXTENSION)
    # Graceful degradation: run synchronously and return a core result.
    return await call_next(ctx)
record = self._create(principal_of(ctx), arguments)
return {"resultType": "task", **self._task_view(record)}
```

`methods()` înregistrează `tasks/get`, `tasks/update`, iar `tasks/cancel` ca
`MethodBinding` obiecte pe care SDK-ul le oferă numai pentru versiunea de protocol
2026-07-28. Fiecare metodă pentru sarcini încarcă sarcina în același mod, în ordinea următoare:

1. Verifică dacă `Mcp-Name` corespunde cu `params.taskId` în HTTP.
2. Verifică dacă această solicitare a declarat extensia.
3. Încarcă sarcina numai pentru apelantul căruia îi aparține.
4. Șterge sarcina și returnează o eroare dacă TTL-ul acesteia a expirat.
5. Avansează lucrarea simulată până la ora curentă.

`tasks/cancel` înregistrează doar intenția. O sarcină în curs se oprește la următoarea
limită de pas. O sarcină care așteaptă date de intrare nu are nicio lucrare în desfășurare, așa că este
anulată imediat. O sarcină care s-a încheiat deja își păstrează starea terminală.

Laboratorul nu implementează `tasks/result` sau `tasks/list`. Acestea aparțin
API-ului experimental mai vechi pentru sarcini și nu există în extensie.

## Înțelegerea clientului

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) vă oferă două modalități de a folosi o sarcină.

- **Transparentă.** `TasksClientExtension` declară extensia și revendică
  rezultatele cu `resultType: "task"`. `Client.call_tool` apoi interoghează periodic sarcina
  în locul dumneavoastră și returnează rezultatul final `CallToolResult`, astfel încât codul dumneavoastră arată la fel
  ca un apel care nu a folosit o sarcină.
- **Explicită.** `session.call_tool(..., allow_claimed=True)` returnează
  identificatorul brut. Salvați-l, apoi transmiteți-l mai târziu către `TaskClient.wait`, care interoghează periodic, răspunde
  o singură dată la fiecare solicitare de date de intrare și returnează starea terminală.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` transformă o sarcină terminală în ceea ce `tools/call` ar fi
returnat. Generează `MCPError` pentru `failed` și `TaskCancelledError` pentru
`cancelled`.

> [!NOTE]
> Demonstrația aprobă automat solicitarea de date de intrare, astfel încât poate rula fără
> dumneavoastră. Într-o aplicație gazdă reală, afișați solicitarea de obținere a datelor unei persoane, la fel cum ați face pentru o solicitare
> directă `elicitation/create` . O sarcină nu este un canal cu un nivel mai ridicat de încredere.

## Verificarea comportamentului

Din [`solution/python`](solution/python/README.md), rulați cele 21 de teste din
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Majoritatea testelor verifică și un caz negativ, astfel încât eșuează din motivul corect dacă
comportamentul se defectează.

| Test | Ce demonstrează |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Fără activare explicită, apelul returnează un rezultat complet, iar depozitul de sarcini rămâne gol. Același apel, cu activarea explicită, creează o sarcină. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, iar `tasks/cancel` de la un client care nu a declarat extensia returnează `-32021` și indică extensia. Anularea respinsă nu are niciun efect. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Un apel care nu poate rula fără o sarcină este respins și nu se creează nicio sarcină. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anunță extensia la 2026-07-28. Un identificator fără prefix este refuzat. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un client care a activat extensia explicit primește un rezultat imediat de la `word_count` și o sarcină de la `generate_report`. Argumentele nevalide returnează o eroare de instrument, nu o sarcină. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returnează rezultatul final al unei sarcini. |
| `test_task_survives_client_and_server_restart` | Un server nou și un client nou, folosind același fișier SQLite, reiau identificatorul salvat până la finalizare. Identificatorul salvat nu conține informații despre proprietar. Un depozit gol returnează „Sarcina nu a fost găsită”. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Cu variația aleatorie dezactivată și un ceas fictiv, clientul așteaptă exact intervalele sugerate (250 ms, apoi 1000 ms în timp ce așteaptă date de intrare). Fiecare `tasks/*` solicitare include ID-ul sarcinii în `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Practică: variația aleatorie doar adaugă timp și rămâne sub 10%. Fără o sugestie, intervalul se dublează până la 30 de secunde. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un `Mcp-Name` lipsă sau incorect returnează HTTP 400 și `-32020`. Cel corect returnează sarcina. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` răspunde la `approval-1`, iar sarcina se reia și se încheie. Cheile necunoscute și repetate sunt ignorate. |
| `test_declined_input_completes_with_tool_error_not_failed` | O aprobare refuzată se încheie cu starea `completed` cu `isError: true`, nu cu `failed`. |
| `test_completed_task_carries_the_tool_result` | O sarcină finalizată conține rezultatul instrumentului. O sarcină în curs nu are încă un rezultat. |
| `test_failed_task_carries_the_json_rpc_error` | O sarcină eșuată conține `-32603` și un mesaj de stare. `final_result` generează acea eroare. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | După confirmarea anulării, sarcina este în continuare `working`. Ea este `cancelled` doar după pasul următor. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Anularea unei sarcini încheiate o lasă în starea `completed`. O sarcină care așteaptă date de intrare este anulată imediat. |
| `test_different_principal_is_denied_the_handle` | Un alt apelant, chiar dacă are ID-ul corect al sarcinii, primește „Sarcina nu a fost găsită” de la toate cele trei metode pentru sarcini. Sarcina proprietarului se încheie în continuare. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID-urile necunoscute sau expirate ale sarcinilor returnează `-32602`, iar o sarcină expirată este ștearsă. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Urmărirea confirmată a trimis 2026-07-28 în fiecare solicitare. O versiune retrogradată sau absența unui `Mcp-Name` este detectată. |
| `test_fresh_capture_matches_the_committed_trace` | O captură nouă corespunde urmăririi confirmate. |
| `test_documented_client_resumes_in_new_processes` | `client.py` rulează în procese subprocess reale, afișează raportul prezentat mai sus și elimină directorul de stare. |

## Depanare

| Simptom | Cauză și soluție |
| --- | --- |
| `-32021` „Clientul nu a declarat extensia necesară” | Solicitarea nu a declarat `io.modelcontextprotocol/tasks`. Transmiteți `extensions=[TasksClientExtension()]` către `Client`. Declarația este specifică fiecărei solicitări, așadar fiecare solicitare pentru o sarcină trebuie să o includă. |
| `-32602` „Nu s-a putut prelua sarcina: Sarcina nu a fost găsită” | ID-ul este incorect, sarcina aparține altui apelant sau serverul a fost pornit cu un alt `--db` fișier. |
| `-32602` „Nu s-a putut prelua sarcina: Sarcina a expirat” | TTL-ul de 15 minute al sarcinii a expirat. Porniți o sarcină nouă. |
| HTTP 400 cu `-32020` | `Mcp-Name` nu corespunde cu `params.taskId`. Trimiteți modelele de solicitare pentru sarcini din `client.py`, care setează antetul în locul dumneavoastră. |
| `UnexpectedClaimedResult` | Ați apelat `session.call_tool` pentru un rezultat al unei sarcini fără `allow_claimed=True`. Folosiți `Client.call_tool`, sau transmiteți `allow_claimed=True` și gestionați singur identificatorul. |
| `test_fresh_capture_matches_the_committed_trace` eșuează după o actualizare a SDK-ului | Trasa înregistrează numele și versiunea clientului SDK. Regenereaz-o cu `python -W error wire_trace.py` și examinează diferențele. |

## Ce înlocuiește

Specificația din 2025-11-25 avea un element experimental
[utilitar pentru sarcini](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
în protocolul de bază. Acesta folosea un `task` parametru în cerere, o metodă
`tasks/result` blocantă și `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) a mutat
sarcinile în această extensie și a schimbat designul:

- Serverul decide, pentru fiecare cerere, dacă returnează o sarcină. Clientul doar
  declară că poate gestiona una.
- `tasks/get` returnează rezultatul final direct, așa că nu există `tasks/result`.
- Nu există `tasks/list`, astfel încât un apelant nu poate descoperi sarcinile altui apelant
  în așteptare.
- Datele de intrare pe parcursul execuției folosesc `inputRequests` și `tasks/update`, aceleași structuri
  ca cererile cu mai multe schimburi.

Extensia nu este compatibilă la nivel de protocol cu versiunea experimentală. Nu
copia `tasks/result` sau `tasks/list` exemple mai vechi într-o implementare actuală. Serverul acestui laborator răspunde la ambele metode cu
Metoda `-32601` nu a fost
găsită.

Acest laborator este continuarea practică a paragrafului despre Tasks din
[funcționalitățile avansate ale protocolului](../mcp-protocol-features/README.md#logging-and-extensions),
care omite în mod intenționat Tasks. Pentru alte extensii Beta, consultă
[Extensii Beta](../mcp-beta-extensions/README.md).

## Limitări

Aceste aspecte nu au fost testate. Consideră-le **NEVERIFICATE**.

- Alte limbaje. Aici este documentată doar soluția Python.
- OAuth real, TLS și ascultători de rețea. Testele HTTP folosesc un
  transport ASGI în memorie și tokenuri demonstrative fixe.
- `notifications/tasks` prin `subscriptions/listen`. Un server **POATE** transmite
  astfel starea sarcinii, dar acest laborator folosește doar interogarea periodică.
- Limitarea de către server a frecvenței de interogare a clienților care interoghează mai des decât
  `pollIntervalMs`.
- Rutarea după `Mcp-Name` între mai multe instanțe ale serverului.
- Răspunsurile `-32601` pentru `tasks/result` și `tasks/list` au fost verificate
  printr-o cerere manuală, nu printr-un test.

## Proveniența surselor

- [Prezentarea generală a extensiei Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  și [prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview),
  care indică etapa Beta. Etapele sunt definite de
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- specificația și schema Tasks, fixate la `modelcontextprotocol/ext-tasks`
  commitul `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  și
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: extensia Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  și [SEP-2133: extensii](https://modelcontextprotocol.io/seps/2133-extensions).
- Pagini Core din 2026-07-28:
  [negocierea extensiilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [codurile de eroare](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  și [validarea serverului Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (pachet instalat): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` gestionarea),
  `mcp/server/request_state.py` (`authenticated_principal`)și
  `mcp_types/_types.py` (tipurile de sarcini disponibile doar în versiunea din 2025-11-25).

Revino la [traseul de învățare al modulului](../README.md#lessons-and-sample-projects).

[spec-negotiation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#capability-negotiation
[spec-polymorphic]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#polymorphic-results
[spec-creation]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-creation
[spec-polling]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling
[spec-update]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-update-requests
[spec-cancel]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation
[spec-exec-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-execution-errors
[spec-routing]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#streamable-http-routing-headers
[spec-protocol-errors]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors
[spec-security]: https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
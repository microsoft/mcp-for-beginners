# Extensia Tasks: returnează o sarcină, nu o promisiune

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unele apeluri de instrumente durează mai mult decât ar trebui să aștepte un client. Cu extensia Tasks,
un server poate răspunde cu un `tools/call` în loc de
un rezultat. Clientul salvează acel identificator, se deconectează și întreabă din nou mai târziu.
Poate întreba din nou chiar și după repornire.

Gândește-te la o sarcină ca la un tichet de garderobă. Îți lași haina și primești un
tichet în loc să aștepți la ghișeu. Poți pleca, te poți întoarce doar cu
tichetul și poți întreba dacă haina este gata. Totuși, tichetul nu dovedește că
haina este a ta, așa că angajatul verifică în continuare cine ești.

> [!IMPORTANT]
> Tasks este o **extensie**, oficială MCP, nu face parte din protocolul de bază. Pagina de
> [prezentare generală a extensiilor](https://modelcontextprotocol.io/extensions/overview)
> o listează ca fiind **Beta**, în curs de integrare în Core (verificat la 2026-12-04; pagina
> nu precizează o dată pentru această etapă). Clienții și serverele o folosesc numai după ce
> o negociază. SDK-ul Python 2.3.0 nu include o implementare Tasks.
> Singurele sale tipuri de sarcini sunt cele experimentale mai vechi din 2025-11-25. Acest laborator
> implementează direct contractul de comunicație al extensiei, folosind punctele de extensie
> ale SDK-ului: `Extension` și `MethodBinding` pe server, precum și `ClientExtension`
> și `ResultClaim` pe client.

## Obiective de învățare

- Activează opțiunea `io.modelcontextprotocol/tasks` pentru fiecare cerere și demonstrează că un
  server nu folosește Tasks pentru un client care nu a activat opțiunea.
- Gestionează ambele forme de rezultat pentru un singur instrument: un rezultat `CallToolResult` imediat
  și o sarcină `CreateTaskResult` cu `resultType: "task"`.
- Salvează un identificator de sarcină, repornește clientul și serverul, apoi interoghează același
  identificator până la finalizare cu `tasks/get`.
- Respectă intervalul de interogare sugerat de server `pollIntervalMs`și folosește backoff
  cu jitter atunci când serverul nu sugerează un interval.
- Răspunde la o solicitare de intrare în cursul unei sarcini cu `tasks/update`.
- Citește rezultatele și erorile terminale și tratează `tasks/cancel` ca pe o cerere,
  nu ca pe o garanție.
- Refuză un identificator de sarcină unui alt apelant.
- Aplică regulile generale de negociere a extensiilor din SEP-2133 oricărei
  extensii, nu doar Tasks.

## Cerințe preliminare

Finalizează [cererile fără stare](../../03-GettingStarted/17-stateless-core/README.md),
[cererile cu mai multe schimburi](../../03-GettingStarted/18-multi-round-trip/README.md),
și [funcționalitățile avansate ale protocolului](../mcp-protocol-features/README.md). Lecția despre
cererile cu mai multe schimburi explică `inputRequests` și `inputResponses`, elemente reutilizate de
Tasks.

| Limbaj | Mediu de execuție | SDK fixat | Instrucțiuni |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Soluție Python](solution/python/README.md) |

Nu sunt necesare resurse cloud sau acreditări pentru modele. Demonstrația folosește transportul
stdio. Testele rulează serverul și prin HTTP Streamable, în memorie, cu
doi apelanți demonstrativi. Rezervă aproximativ 60–75 de minute.

## Când să folosești o sarcină

Mai multe funcționalități MCP tratează situația „asta durează”. Ele răspund la întrebări
diferite.

| Mecanism | Întrebarea la care răspunde | Cât timp persistă |
| --- | --- | --- |
| Notificări de progres | „Cum decurge această cerere?” | Numai cât timp fluxul de răspuns al cererii este deschis. Vezi [funcționalitățile avansate ale protocolului](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Abonamente | „Anunță-mă când se modifică catalogul.” | Numai cât timp un `subscriptions/listen` flux este deschis. Vezi [abonamentele](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Voi întreba din nou mai târziu.” | Serverul păstrează starea sarcinii, astfel încât aceasta supraviețuiește unei deconectări, până la expirarea TTL-ului. |
| Cheie de idempotență sau cheie de operație | „Ai făcut deja acest lucru?” | Atât timp cât aplicația ta o stochează. Este o alegere de proiectare a aplicației, nu o funcționalitate MCP. |

O cheie de idempotență împiedică un apel reîncercat să repete un efect secundar. Un ID de
lucrare returnat de un instrument sub formă de text este doar conținut într-un rezultat obișnuit. În ambele
cazuri, un client MCP generic nu poate interoga rezultatul, iar serverul nu
returnează `resultType: "task"`. Cu Tasks, protocolul definește chiar
identificatorul, metoda de interogare, schimbul de intrări și stările terminale, astfel încât
orice client care acceptă extensia poate urmări sarcina.

## Negocierea unei extensii

Extensiile respectă aceleași reguli, indiferent de extensia folosită. Pagina de
[gestionare a versiunilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
precizează:

- Identificatorii extensiilor **TREBUIE** să respecte regulile de denumire a `_meta` cheilor, cu un prefix
  obligatoriu. Un identificator precum `tasks` nu este valid de unul singur.
- Dacă o parte acceptă o extensie, iar cealaltă nu, partea care o acceptă
  TREBUIE **fie să revină la comportamentul protocolului de bază, fie să respingă** cererea cu o eroare corespunzătoare.
  Extensiile
- AR TREBUI **să documenteze comportamentul de rezervă așteptat.** SEP-2133

[adaugă că](https://modelcontextprotocol.io/seps/2133-extensions) prefixul furnizorului
AR TREBUI **să fie un nume de domeniu inversat, precum** sau
`io.modelcontextprotocol` . Extensiile oficiale folosesc prefixul `com.example`.
`io.modelcontextprotocol` În 2026-07-28 nu există o negociere inițială, așa că negocierea are loc la fiecare cerere.

Un client declară extensia în câmpul
al cererii. Serverul anunță același identificator sub `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

în `capabilities.extensions` rezultatul
său. Valoarea `server/discover` înseamnă „acceptată, fără setări”. `{}` Acest laborator documentează comportamentul de rezervă astfel:

Clientul nu declară Tasks și apelează...

| Serverul... | Motivul | Execută raportul sincron și returnează un rezultat obișnuit, complet. |
| --- | --- | --- |
| `generate_report` | Revenirea la comportamentul de bază este posibilă, astfel că serverul funcționează și în mod degradat. | cu |
| `generate_report` Returnează eroarea `require_approval: true` | cu `-32021` Aprobarea în timpul execuției necesită o sarcină, așa că serverul trebuie să respingă cererea. `data.requiredCapabilities.extensions`. | sau |
| `tasks/get`, `tasks/update`Returnează eroarea `tasks/cancel` | Specificația Tasks impune acest lucru pentru clienții care nu au declarat extensia. `-32021`. | SDK-ul aplică și regula prefixului. Definirea unei subclase |

cu `Extension` un identificator fără prefix ridică o excepție
imediat ce Python citește `TypeError` clasa.
Cum funcționează o sarcină

## O sarcină se află întotdeauna într-una dintre cele cinci stări.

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

Stare

| Terminală | Ce | include `tasks/get` Nu |
| --- | --- | --- |
| `working` | când serverul sugerează un interval | `pollIntervalMs` Nu |
| `input_required` | , păstrând fiecare cerere în așteptare | `inputRequests`Da |
| `completed` | , rezultatul cererii inițiale, chiar și atunci când are | `result`Da `isError: true` |
| `failed` | , eroarea JSON-RPC care a încheiat sarcina | `error`Da |
| `cancelled` | Nimic în plus | Rulează laboratorul |

## Configurează

soluția Python [, apoi rulează această comandă din](solution/python/README.md)Clientul pornește trei procese de server separate prin stdio. Toate trei folosesc
`solution/python`:

```powershell
python -W error client.py
```

același fișier SQLite. Vei vedea o ieșire de acest tip:
Ieșire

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

| Ce arată | Clientul și serverul au folosit 2026-07-28. |
| --- | --- |
| `protocolVersion` | Fără activare, același instrument a returnat un rezultat obișnuit. Nu a fost creată nicio sarcină. |
| `withoutExtension` | Un apel care nu se poate încheia fără o sarcină a fost respins cu |
| `approvalWithoutExtension` | După activare, serverul a returnat un identificator de sarcină. Clientul l-a salvat și s-a deconectat. `-32021`. |
| `handle` | Un client nou, conectat la un proces de server nou, a interogat identificatorul salvat și a descoperit că sarcina necesita aprobare. |
| `input requested` | După aprobare, sarcina s-a încheiat cu același text al raportului. |
| `resumed` | Citește urma comunicațiilor |

### O execuție prin HTTP Streamable este salvată în

Aceasta arată opt schimburi:
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
, cererea `server/discover`care returnează o `tools/call` sarcină, patru
interogări, o `tasks/get` , apoi `tasks/update`rezultatul final `tasks/get`.
Fiecare cerere conține `io.modelcontextprotocol/protocolVersion: 2026-07-28`
în `_meta`. ID-urile sarcinilor sunt înlocuite cu `<taskId>`. Iată interogarea care găsește
sarcina în așteptarea unei intrări:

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

Acest fragment omite câteva câmpuri, precum `createdAt`, `ttlMs`, câmpul
al solicitării de elicitare `requestedSchema`și câmpul serverului `_meta`. Observă că
`tasks/get` rezultatul folosește `resultType: "complete"`. Numai `CreateTaskResult`
din `tools/call` folosește `"task"`.

Pentru a verifica urma salvată în depozit, rulează `python -W error wire_trace.py --check`
din `solution/python`.

## Cunoaște regulile

Aceste reguli provin din
[specificația Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
dacă tabelul nu precizează altfel. Cuvintele-cheie corespund exact specificației.

| Regulă | Cuvânt-cheie | Unde apare în laborator | Sursă |
| --- | --- | --- | --- |
| Un server returnează `CreateTaskResult` unui client care nu a inclus extensia în acea cerere | **NU TREBUIE** | `intercept_tool_call` verifică mai întâi extensiile declarate în cerere. | [Negocierea capabilităților][spec-negotiation] |
| Un server returnează `CreateTaskResult` la propria discreție, pentru fiecare cerere | **POATE** | `word_count` răspunde întotdeauna imediat. `generate_report` returnează o sarcină. | [Negocierea capabilităților][spec-negotiation] |
| Un client care declară extensia este pregătit să gestioneze fie `CallToolResult` fie `CreateTaskResult` | **TREBUIE** | `TasksClientExtension` declară `resultType: "task"`. | [Negocierea capabilităților][spec-negotiation] |
| Un server care nu poate servi un client care nu declară extensia fără o sarcină returnează `-32021` și numește extensia | **TREBUIE** | `require_approval` fără activare | [Negocierea capabilităților][spec-negotiation] |
| `resultType` este `"task"` activată `CreateTaskResult` și niciodată pentru vreun alt rezultat | **TREBUIE**, **NU TREBUIE** | Identificatorii folosesc `"task"`. `tasks/*` rezultatele folosesc `"complete"`. | [Rezultate polimorfe][spec-polymorphic] |
| Un server returnează `CreateTaskResult` numai după ce sarcina a fost creată în mod durabil | **NU TREBUIE** | Tranzacția de inserare în SQLite este confirmată înainte de returnarea identificatorului. | [Crearea sarcinii][spec-creation] |
| Clienții respectă `pollIntervalMs`, care se poate modifica pe parcursul unei sarcini | **AR TREBUI**, **POATE** | `TaskClient.wait` folosește cel mai recent interval: 250 ms în timpul procesării, 1000 ms în așteptarea unei intrări. | [Interogarea sarcinilor][spec-polling] |
| Clienții păstrează ID-urile sarcinilor pentru ca interogarea să poată continua după o repornire | **AR TREBUI** | `save_handle` și `load_handle` | [Interogarea sarcinilor][spec-polling] |
| Pentru `input_required`, `inputRequests` conține fiecare cerere în așteptare | **TREBUIE** | `tasks/get` returnează `approval-1` până când primește un răspuns. | [Interogarea sarcinilor][spec-polling] |
| Clienții tratează fiecare intrare `inputRequests` ca pe cererea independentă echivalentă | **TREBUIE** | Politica implicită de răspuns, `decline_all`, refuză orice lucru pe care o persoană nu l-a verificat. | [Cereri de actualizare a sarcinilor][spec-update] |
| Fiecare cheie `inputRequests` este unică pe toată durata de viață a sarcinii | **TREBUIE** | `approval-1` este emisă o singură dată. Clientul răspunde o singură dată pentru fiecare cheie. | [Cereri de actualizare a sarcinilor][spec-update] |
| Un server confirmă `tasks/update` cu un rezultat gol și ignoră cheile care nu sunt în așteptare | **TREBUIE**, **AR TREBUI** | Cheile necunoscute și repetate sunt confirmate, dar nu au niciun efect. | [solicitări de actualizare a sarcinii][spec-update] |
| Anularea folosește `tasks/cancel`, niciodată `notifications/cancelled` | **NU TREBUIE** | `TaskClient.cancel` | [anularea sarcinii][spec-cancel] |
| După confirmarea anulării, starea poate rămâne `working` și se poate încheia într-o stare diferită de `cancelled` | **POATE** | O sarcină în curs se oprește la următorul pas. O sarcină finalizată rămâne `completed`. | [anularea sarcinii][spec-cancel] |
| `failed` nu este folosit niciodată pentru un rezultat de instrument cu `isError: true`. O sarcină eșuată include `error`, și ar trebui să includă `statusMessage` | **NU TREBUIE**, **TREBUIE**, **AR TREBUI** | O aprobare refuzată este `completed` cu `isError`. O eroare a rendererului este `failed` cu `-32603`. | [erori de execuție a sarcinii][spec-exec-errors] |
| În cazul Streamable HTTP, clientul setează `Mcp-Name` la `params.taskId` pentru `tasks/get`, `tasks/update`, iar `tasks/cancel` | **TREBUIE** | Modelele de solicitare setează `name_param = "taskId"`, astfel încât SDK-ul completează antetul. | [antete de rutare][spec-routing] |
| Un `taskId` invalid sau necunoscut returnează `-32602` | **TREBUIE** pentru `tasks/get`, **AR TREBUI** pentru actualizare și anulare | Toate cele trei metode returnează `-32602` "Failed to retrieve task: Task not found". | [erori de protocol][spec-protocol-errors] |
| Un client care nu declară extensia și trimite `tasks/get`, `tasks/update`, sau `tasks/cancel` primește `-32021` | **TREBUIE** | `_load` apelează metoda `require_client_extension`. | [erori de protocol][spec-protocol-errors] |
| ID-urile sarcinilor au suficientă entropie pentru ca o terță parte să nu le poată ghici | **TREBUIE** | `secrets.token_urlsafe(32)` | [considerații de securitate][spec-security] |
| Un server autentifică și autorizează fiecare solicitare privind o sarcină | **TREBUIE** | Fiecare sarcină este stocată împreună cu proprietarul său și încărcată numai pentru acel proprietar. | [considerații de securitate][spec-security] |
| După expirarea TTL-ului, un server poate marca o sarcină ca `failed` și o poate șterge | **POATE** | Laboratorul șterge o sarcină expirată și returnează `-32602` "Task has expired". | [interogarea periodică a sarcinilor][spec-polling] |
| În cazul HTTP, un server respinge un antet `Mcp-Name` care nu corespunde corpului, cu HTTP 400, și `-32020` | **TREBUIE** (de bază) | `check_routing_header` | [validarea serverului Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Exercițiu practic în acest laborator

Aceste opțiuni nu sunt cerințe ale specificației. Sunt practici de inginerie care
fac laboratorul mai sigur sau mai ușor de parcurs.

- **Aceeași eroare pentru sarcina altui apelant.** Specificația impune o verificare a
  autorizării pentru fiecare solicitare privind o sarcină, dar nu definește o eroare pentru un
  apelant greșit. Laboratorul returnează aceeași eroare `-32602` "Task not found" ca
  pentru o sarcină inexistentă, astfel încât apelantul nu poate afla dacă sarcina altcuiva
  există.
- **Interval de așteptare cu variație aleatorie.** Când serverul sugerează un interval, clientul
  așteaptă atât, plus o variație aleatorie de până la 10%, ceea ce distribuie solicitările mai uniform între numeroșii
  clienți. Fără o sugestie, intervalul crește de la 1 secundă până la cel mult 30 de
  secunde.
- **`Mcp-Name` validarea pentru `tasks/*`.** Tabelul antetelor de bază listează
  `Mcp-Name` numai pentru `tools/call`, `resources/read`, și `prompts/get`, iar
  SDK-ul verifică numai aceste metode. Deoarece specificația Tasks le cere clienților
  să trimită `Mcp-Name` pentru rutare, laboratorul aplică regula de validare a serverului de bază
  și pentru `tasks/*` , astfel încât un router și serverul să nu aibă niciodată opinii diferite despre
  sarcina la care se referă o solicitare.
- **Un lucrător leneș.** Raportul simulat avansează cu un pas de fiecare dată când
  sarcina este încărcată, în funcție de ceas. Astfel, testele rămân deterministe.
  Un server real execută lucrul în fundal sau într-o coadă.
- **Stocare SQLite.** SQLite este suficient pentru a demonstra că o sarcină supraviețuiește unei
  reporniri. O implementare cu mai multe instanțe de server necesită stocare partajată
  sau rutare după `Mcp-Name` către instanța care deține sarcina.
- **Un principal local pentru stdio.** Stdio nu are autentificare, așa că fiecare sarcină
  stdio aparține utilizatorului local. Prin HTTP, sarcinile aparțin apelantului
  autentificat.
- **Tokenuri demonstrative fixe.** Testele HTTP acceptă `alice-token` și
  `bob-token`. Un server real validează tokenurile emise de un server
  de autorizare.

> [!WARNING]
> Un ID de sarcină nu dovedește că apelantul are permisiunea de a vedea sarcina. Specificația
> permite unui server să trateze ID-urile sarcinilor drept tokenuri bearer pentru starea stocată de acesta, însă
> impune în continuare autentificarea și autorizarea pentru fiecare solicitare privind o sarcină.
> Asociați fiecare sarcină cu apelantul care a creat-o.

## Înțelegerea serverului

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definește o singură clasă de extensie.
`intercept_tool_call` se execută înaintea gestionării normale a instrumentelor de către SDK, astfel încât poate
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

`methods()` înregistrează `tasks/get`, `tasks/update`, iar `tasks/cancel` drept
`MethodBinding` obiecte pe care SDK-ul le oferă numai pentru versiunea de protocol
2026-07-28. Fiecare metodă pentru sarcini încarcă sarcina în același mod, în această ordine:

1. Verifică dacă `Mcp-Name` corespunde cu `params.taskId` în HTTP.
2. Verifică dacă solicitarea a declarat această extensie.
3. Încarcă sarcina numai pentru apelantul căruia îi aparține.
4. Șterge sarcina și returnează o eroare dacă TTL-ul ei a expirat.
5. Avansează lucrul simulat până la momentul actual.

`tasks/cancel` înregistrează doar intenția. O sarcină în curs se oprește la următoarea
limită de pas. O sarcină care așteaptă intrare nu are lucru în desfășurare, așa că este
anulată imediat. O sarcină care s-a încheiat deja își păstrează starea terminală.

Laboratorul nu implementează `tasks/result` sau `tasks/list`. Acestea aparțin
API-ului experimental mai vechi pentru sarcini și nu există în extensie.

## Înțelegerea clientului

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) îți oferă două modalități de a folosi o sarcină.

- **Transparentă.** `TasksClientExtension` declară extensia și obține
  rezultate cu `resultType: "task"`. `Client.call_tool` apoi interoghează sarcina periodic
  pentru tine și returnează `CallToolResult`final, astfel încât codul tău arată la fel
  ca un apel care nu a folosit o sarcină.
- **Explicită.** `session.call_tool(..., allow_claimed=True)` returnează identificatorul brut
  . Salvează-l, apoi transmite-l ulterior către `TaskClient.wait`, care interoghează periodic, răspunde
  o singură dată la fiecare solicitare de intrare și returnează starea terminală.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` transformă o sarcină terminală în ceea ce `tools/call` ar fi
returnat. Ridică `MCPError` pentru `failed` și `TaskCancelledError` pentru
`cancelled`.

> [!NOTE]
> Demonstrația aprobă automat solicitarea de intrare, astfel încât poate rula fără
> tine. Într-o aplicație reală, afișează solicitarea de elicitare unei persoane, așa cum ai face și pentru o
> solicitare `elicitation/create` directă. O sarcină nu este un canal cu un nivel de încredere mai ridicat.

## Verificarea comportamentului

Din [`solution/python`](solution/python/README.md), rulează cele 21 de teste din
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Majoritatea testelor verifică și un caz negativ, astfel încât eșuează din motivul corect dacă
comportamentul se modifică.

| Test | Ce demonstrează |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Fără înscriere, apelul returnează un rezultat complet, iar magazia de sarcini rămâne goală. Același apel cu înscriere creează o sarcină. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, iar `tasks/cancel` de la un client care nu declară extensia returnează `-32021` și numesc extensia. Anularea respinsă nu are niciun efect. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Un apel care nu poate rula fără o sarcină este respins și nu se creează nicio sarcină. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` anunță extensia la 2026-07-28. Un identificator fără prefix este refuzat. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Un client înscris primește un rezultat imediat de la `word_count` și o sarcină de la `generate_report`. Argumentele nevalide returnează o eroare de instrument, nu o sarcină. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` returnează rezultatul final al unei sarcini. |
| `test_task_survives_client_and_server_restart` | Un server nou și un client nou, folosind același fișier SQLite, reiau identificatorul salvat până la finalizare. Identificatorul salvat nu conține proprietarul. O magazie goală returnează "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Cu variația aleatorie dezactivată și un ceas simulat, clientul așteaptă exact intervalele sugerate (250 ms, apoi 1000 ms în timp ce așteaptă intrare). Fiecare `tasks/*` solicitare include ID-ul sarcinii în `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Practică: variația aleatorie doar adaugă timp și rămâne sub 10%. Fără o sugestie, întârzierea se dublează până la 30 de secunde. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Un antet `Mcp-Name` greșit sau lipsă returnează HTTP 400 și `-32020`. Cel corect returnează sarcina. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` răspunde la `approval-1`, iar sarcina se reia și se finalizează. Cheile necunoscute și repetate sunt ignorate. |
| `test_declined_input_completes_with_tool_error_not_failed` | O aprobare refuzată se încheie ca `completed` cu `isError: true`, nu ca `failed`. |
| `test_completed_task_carries_the_tool_result` | O sarcină finalizată conține rezultatul instrumentului. O sarcină în curs nu are încă un rezultat. |
| `test_failed_task_carries_the_json_rpc_error` | O sarcină eșuată conține `-32603` și un mesaj de stare. `final_result` o ridică. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | După confirmarea anulării, sarcina este încă `working`. Se `cancelled` abia după pasul următor. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Anularea unei sarcini încheiate o lasă `completed`. O sarcină care așteaptă intrare este anulată imediat. |
| `test_different_principal_is_denied_the_handle` | Un alt apelant, cu ID-ul corect al sarcinii, primește "Task not found" de la toate cele trei metode pentru sarcini. Sarcina proprietarului se finalizează în continuare. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | ID-urile de sarcină necunoscute sau expirate returnează `-32602`, iar o sarcină expirată este ștearsă. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Urma de execuție confirmată a trimis 2026-07-28 la fiecare solicitare. O versiune retrogradată sau lipsa unui `Mcp-Name` este detectată. |
| `test_fresh_capture_matches_the_committed_trace` | O captură nouă corespunde urmei de execuție confirmate. |
| `test_documented_client_resumes_in_new_processes` | `client.py` rulează în procese secundare reale, afișează raportul prezentat mai sus și elimină directorul său de stare. |

## Depanare

| Simptom | Cauză și remediere |
| --- | --- |
| `-32021` "Client did not declare required extension" | Solicitarea nu a declarat `io.modelcontextprotocol/tasks`. Transmite `extensions=[TasksClientExtension()]` către `Client`. Declarația este specifică fiecărei solicitări, deci fiecare solicitare privind o sarcină trebuie să o includă. |
| `-32602` "Failed to retrieve task: Task not found" | ID-ul este greșit, sarcina aparține altui apelant sau serverul a fost pornit cu un alt `--db` fișier. |
| `-32602` "Failed to retrieve task: Task has expired" | TTL-ul de 15 minute al sarcinii a expirat. Pornește o sarcină nouă. |
| HTTP 400 cu `-32020` | `Mcp-Name` nu corespunde cu `params.taskId`. Trimite modelele de solicitare pentru sarcini din `client.py`, care setează antetul în locul tău. |
| `UnexpectedClaimedResult` | Ai apelat `session.call_tool` pe un rezultat al unei sarcini fără `allow_claimed=True`. Folosește `Client.call_tool`, sau transmite `allow_claimed=True` și gestionează tu însuți identificatorul. |
| `test_fresh_capture_matches_the_committed_trace` eșuează după o actualizare a SDK-ului | Jurnalul înregistrează numele și versiunea clientului SDK. Regenerează-l folosind `python -W error wire_trace.py` și examinează diferența. |

## Ce înlocuiește aceasta

Specificația din 2025-11-25 includea un utilitar experimental
[utilitarul tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
în protocolul de bază. Folosea un `task` parametru în cerere, o metodă blocantă
`tasks/result` și `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) a mutat
tasks în această extensie și a modificat designul:

- Serverul decide, pentru fiecare cerere, dacă returnează o sarcină. Clientul doar
  declară că poate gestiona una.
- `tasks/get` returnează rezultatul final direct, așa că nu există `tasks/result`.
- Nu există `tasks/list`, așadar un apelant nu poate descoperi sarcinile altui apelant
  sarcini.
- Datele de intrare pe parcurs folosesc `inputRequests` și `tasks/update`, aceleași forme
  ca în cererile cu mai multe runde.

Extensia nu este compatibilă la nivel de protocol cu versiunea experimentală. Nu
copia exemple mai vechi `tasks/result` sau `tasks/list` într-o implementare actuală. Serverul acestui laborator răspunde la ambele metode cu
implementare. Serverul acestui laborator răspunde la ambele metode cu `-32601` Metoda
nu a fost găsită.

Acest laborator este continuarea practică a paragrafului Tasks din
[funcționalitățile avansate ale protocolului](../mcp-protocol-features/README.md#logging-and-extensions),
care evită în mod intenționat să promoveze Tasks. Pentru alte extensii Beta, consultă
[extensiile Beta](../mcp-beta-extensions/README.md).

## Limitări

Aceste aspecte nu au fost testate. Consideră-le **NEVERIFICATE**.

- Alte limbaje. Aici este documentată doar soluția Python.
- OAuth real, TLS și ascultători de rețea. Testele HTTP folosesc un
  transport ASGI în memorie și tokenuri demonstrative fixe.
- `notifications/tasks` prin `subscriptions/listen`. Un server **POATE** transmite
  starea sarcinii în acest mod, însă acest laborator doar interoghează periodic.
- Limitarea ratei la nivel de server pentru clienții care interoghează mai des decât
  `pollIntervalMs`.
- Rutarea după `Mcp-Name` pe mai multe instanțe ale serverului.
- Răspunsurile `-32601` pentru `tasks/result` și `tasks/list` au fost verificate
  printr-o cerere manuală, nu cu un test.

## Proveniența surselor

- [Prezentarea generală a extensiei Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  și [prezentarea generală a extensiilor](https://modelcontextprotocol.io/extensions/overview),
  care indică etapa Beta. Etapele sunt definite de
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specificația și schema Tasks, fixate la `modelcontextprotocol/ext-tasks`
  commitul `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  și
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: extensia Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  și [SEP-2133: extensiile](https://modelcontextprotocol.io/seps/2133-extensions).
- Pagini Core din 2026-07-28:
  [negocierea extensiilor](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [codurile de eroare](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  și [validarea serverului Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (distribuția wheel instalată): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` gestionarea),
  `mcp/server/request_state.py` (`authenticated_principal`)și
  `mcp_types/_types.py` (tipurile de sarcini specifice doar versiunii din 2025-11-25).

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
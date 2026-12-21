# Razširitev Tasks: vrni opravilo, ne obljube

Ta lekcija je namenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Nekateri klici orodij trajajo dlje, kot bi moral odjemalec čakati. Z razširitvijo Tasks
lahko strežnik odgovori z `tools/call` namesto z
rezultatom. Odjemalec shrani ta ročaj, prekine povezavo in pozneje znova pošlje zahtevo.
To lahko stori tudi po ponovnem zagonu.

Opravilo si predstavljajte kot listek iz garderobe. Oddate plašč in dobite
listek, namesto da bi čakali pri pultu. Lahko odidete, se vrnete samo z
listkom in vprašate, ali je plašč pripravljen. Vendar listek ne dokazuje, da
je plašč vaš, zato uslužbenec še vedno preveri, kdo ste.

> [!IMPORTANT]
> Tasks je uradna **razširitev**, in ni del osnovnega protokola. V
> [pregledu razširitev](https://modelcontextprotocol.io/extensions/overview)
> je navedena kot **beta**, na poti v jedro (preverjeno 4. 12. 2026; stran
> ne navaja datuma za to stopnjo). Odjemalci in strežniki jo uporabljajo šele po
> dogovoru o njeni uporabi. Python SDK 2.3.0 nima vgrajene implementacije Tasks.
> Podpira samo starejše eksperimentalne vrste opravil iz različice 2025-11-25. Ta laboratorijska vaja
> sama implementira pogodbo razširitve na ravni prenosa, pri čemer uporablja razširitvene
> kavlje SDK-ja: `Extension` in `MethodBinding` na strežniku ter `ClientExtension`
> in `ResultClaim` na odjemalcu.

## Učni cilji

- Omogočite uporabo `io.modelcontextprotocol/tasks` za vsako zahtevo in pokažite, da
  strežnik nikoli ne uporablja Tasks za odjemalca, ki uporabe ni omogočil.
- Obravnavajte obe obliki rezultata enega orodja: takojšnji `CallToolResult` rezultat
  in `CreateTaskResult` opravilo z `resultType: "task"`.
- Shranite ročaj opravila, znova zaženite odjemalca in strežnik ter z istim
  ročajem preverjajte stanje do zaključka z uporabo `tasks/get`.
- Upoštevajte strežnikov predlagani `pollIntervalMs`interval in uporabite eksponentno podaljševanje čakalnega časa
  z naključnim odmikom, kadar ga strežnik ne predlaga.
- Odgovorite na zahtevo opravila za vnos med izvajanjem z uporabo `tasks/update`.
- Preberite končne rezultate in napake ter obravnavajte `tasks/cancel` kot zahtevo,
  ne pa kot zagotovilo.
- Zavrnite ročaj opravila drugemu klicatelju.
- Uporabite splošna pravila pogajanja o razširitvah iz SEP-2133 za katero koli
  razširitev, ne samo za Tasks.

## Pogoji

Opravite lekcije o [zahtevah brez stanja](../../03-GettingStarted/17-stateless-core/README.md),
[zahtevah z več izmenjavami](../../03-GettingStarted/18-multi-round-trip/README.md),
in [naprednih funkcijah protokola](../mcp-protocol-features/README.md). Lekcija o
zahtevah z več izmenjavami pojasnjuje `inputRequests` in `inputResponses`, ki ju
znova uporablja Tasks.

| Jezik | Izvajalno okolje | Zaklenjena različica SDK-ja | Navodila |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Rešitev v Pythonu](solution/python/README.md) |

Ne potrebujete virov v oblaku ali poverilnic za modele. Predstavitev uporablja
prenos stdio. Preizkusi izvajajo strežnik tudi prek Streamable HTTP, v
pomnilniku, z dvema predstavitvenima klicateljema. Namenite ji približno 60 do 75 minut.

## Kdaj uporabiti opravilo

Več funkcij MCP obravnava primer »to traja nekaj časa«. Odgovarjajo na različna
vprašanja.

| Mehanizem | Na katero vprašanje odgovarja | Kako dolgo traja |
| --- | --- | --- |
| Obvestila o napredku | »Kako poteka ta zahteva?« | Samo dokler je tok odgovora na zahtevo odprt. Oglejte si [napredne funkcije protokola](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Naročnine | »Obvesti me, ko se katalog spremeni.« | Samo dokler je odprt `subscriptions/listen` tok. Oglejte si [naročnine](../../03-GettingStarted/19-subscriptions/README.md). |
| Opravila | »Pozneje bom znova vprašal.« | Strežnik hrani stanje opravila, zato se ohrani tudi po prekinitvi povezave, dokler ne poteče njegov TTL. |
| Ključ idempotentnosti ali ključ operacije | »Ali ste to že izvedli?« | Dokler ga hrani vaša aplikacija. To je odločitev pri zasnovi aplikacije, ne funkcija MCP. |

Ključ idempotentnosti prepreči, da bi ponovljeni klic znova izvedel stranski učinek. ID opravila,
ki ga orodje vrne kot besedilo, je zgolj vsebina običajnega rezultata. V obeh
primerih generični odjemalec MCP ne more preverjati izida, strežnik pa nikoli ne
vrne `resultType: "task"`. Pri Tasks protokol sam določa
ročaj, način preverjanja stanja, izmenjavo vnosov in končna stanja, zato lahko
vsak odjemalec, ki podpira razširitev, spremlja opravilo.

## Dogovor o uporabi razširitve

Za razširitve veljajo enaka pravila ne glede na to, katero uporabljate. Stran
[o različicah](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
pravi:

- Identifikatorji razširitev **MORAJO** upoštevati `_meta` pravila poimenovanja ključev in imeti
  obvezno predpono. Samostojen identifikator, kot je `tasks` ni veljaven.
- Če ena stran podpira razširitev, druga pa ne, mora stran, ki jo podpira,
  bodisi **MORATI** preiti nazaj na vedenje osnovnega protokola bodisi zavrniti
  zahtevo z ustrezno napako.
- Razširitve **NAJ** dokumentirajo pričakovano nadomestno vedenje.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) določa še, da
NAJ BO predpona ponudnika **obrnjeno** ime domene, na primer
`io.modelcontextprotocol` ali `com.example`. Uradne razširitve uporabljajo
`io.modelcontextprotocol` predpono.

V različici 2026-07-28 ni rokovanja, zato se dogovor sklene pri vsaki zahtevi.
Odjemalec navede razširitev v polju zahteve `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Strežnik oglašuje isti identifikator v polju `capabilities.extensions` v
svojem `server/discover` rezultatu. Vrednost `{}` pomeni »podprto, brez nastavitev«.

Ta laboratorijska vaja dokumentira nadomestno vedenje takole:

| Odjemalec ne navede Tasks in pokliče ... | Strežnik ... | Razlog |
| --- | --- | --- |
| `generate_report` | Poročilo izvede sinhrono in vrne običajen, dokončan rezultat. | Prehod nazaj na osnovno vedenje deluje, zato se strežnik prilagodi brez težav. |
| `generate_report` z `require_approval: true` | vrne napako `-32021` z `data.requiredCapabilities.extensions`. | Odobritev med izvajanjem zahteva opravilo, zato mora strežnik zahtevo zavrniti. |
| `tasks/get`, `tasks/update`, ali `tasks/cancel` | vrne napako `-32021`. | Specifikacija Tasks to zahteva za odjemalce, ki razširitve niso navedli. |

SDK uveljavlja tudi pravilo o predponi. Če določite `Extension` podrazred z
identifikatorjem brez predpone, se sproži izjema `TypeError` takoj, ko Python prebere
razred.

## Delovanje opravila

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

Opravilo je vedno v enem od petih stanj.

| Stanje | Končno | Kaj `tasks/get` vsebuje |
| --- | --- | --- |
| `working` | Ne | `pollIntervalMs` kadar ga predlaga strežnik |
| `input_required` | Ne | `inputRequests`, ki vsebuje vse nerešene zahteve |
| `completed` | Da | `result`, rezultat prvotne zahteve, tudi če vsebuje `isError: true` |
| `failed` | Da | `error`, napako JSON-RPC, zaradi katere se je opravilo končalo |
| `cancelled` | Da | Nič dodatnega |

## Izvedite laboratorijsko vajo

Nastavite [rešitev v Pythonu](solution/python/README.md)in nato to zaženite iz
`solution/python`:

```powershell
python -W error client.py
```

Odjemalec prek stdio zažene tri ločene strežniške procese. Vsi trije uporabljajo
isto datoteko SQLite. Izpis bo podoben temu:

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

| Izpis | Kaj prikazuje |
| --- | --- |
| `protocolVersion` | Odjemalec in strežnik sta uporabila 2026-07-28. |
| `withoutExtension` | Brez omogočene uporabe je isti klic orodja vrnil običajen rezultat. Opravilo ni bilo ustvarjeno. |
| `approvalWithoutExtension` | Klic, ki ga brez opravila ni mogoče dokončati, je bil zavrnjen z napako `-32021`. |
| `handle` | Po omogočitvi uporabe je strežnik vrnil ročaj opravila. Odjemalec ga je shranil in prekinil povezavo. |
| `input requested` | Nov odjemalec, povezan z novim strežniškim procesom, je preveril shranjeni ročaj in ugotovil, da opravilo čaka na odobritev. |
| `resumed` | Po odobritvi se je opravilo končalo z enakim besedilom poročila. |

### Preberite sled komunikacije

Izvedba prek Streamable HTTP je shranjena v
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Prikazuje osem izmenjav: `server/discover`, `tools/call` ki vrne
opravilo, štiri `tasks/get` poizvedbe, `tasks/update`in končni `tasks/get`.
Vsaka zahteva vsebuje `io.modelcontextprotocol/protocolVersion: 2026-07-28`
v `_meta`. ID-ji opravil so zamenjani z `<taskId>`. Tukaj je poizvedba, pri kateri se ugotovi, da
opravilo čaka na vnos:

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

Ta odlomek izpušča nekaj polj, na primer `createdAt`, `ttlMs`,
polje `requestedSchema`in strežnikovo polje `_meta`. Opazite, da
`tasks/get` rezultat uporablja `resultType: "complete"`. Samo polje `CreateTaskResult`
iz `tools/call` uporablja `"task"`.

Če želite preveriti potrjeno sled, zaženite `python -W error wire_trace.py --check`
iz `solution/python`.

## Poznajte pravila

Ta pravila izhajajo iz
[specifikacije Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, razen če tabela določa drugače. Ključne besede se natančno ujemajo s specifikacijo.

| Pravilo | Ključna beseda | Kje ga vidite v laboratorijski vaji | Vir |
| --- | --- | --- | --- |
| Strežnik vrne `CreateTaskResult` odjemalcu, ki v tej zahtevi ni vključil razširitve | **NE SME** | `intercept_tool_call` najprej preveri deklarirane razširitve zahteve. | [Dogovor o zmožnostih][spec-negotiation] |
| Strežnik vrne `CreateTaskResult` po lastni presoji za posamezno zahtevo | **LAHKO** | `word_count` vedno odgovori takoj. `generate_report` vrne opravilo. | [Dogovor o zmožnostih][spec-negotiation] |
| Odjemalec, ki je razširitev navedel, je pripravljen obravnavati tako `CallToolResult` kot tudi `CreateTaskResult` | **MORA** | `TasksClientExtension` navaja `resultType: "task"`. | [Dogovor o zmožnostih][spec-negotiation] |
| Strežnik, ki zahteve odjemalca brez omogočene uporabe ne more izpolniti brez opravila, vrne `-32021` in navede razširitev | **MORA** | `require_approval` brez omogočene uporabe | [Dogovor o zmožnostih][spec-negotiation] |
| `resultType` je `"task"` vklopljen `CreateTaskResult` in nikoli pri nobenem drugem rezultatu | **MORA**, **NE SME** | Ročaji uporabljajo `"task"`. `tasks/*` rezultati pa uporabljajo `"complete"`. | [Polimorfni rezultati][spec-polymorphic] |
| Strežnik vrne `CreateTaskResult` šele po trajni ustvaritvi opravila | **NE SME** | Vstavitev v SQLite se potrdi pred vrnitvijo ročaja. | [Ustvarjanje opravila][spec-creation] |
| Odjemalci upoštevajo `pollIntervalMs`, ki se lahko med opravilom spremeni | **NAJ**, **LAHKO** | `TaskClient.wait` uporabi najnovejši interval: 250 ms med delom, 1000 ms med čakanjem na vnos. | [Preverjanje stanja opravila][spec-polling] |
| Odjemalci shranijo ID-je opravil, da se lahko preverjanje stanja nadaljuje po ponovnem zagonu | **NAJ** | `save_handle` in `load_handle` | [Preverjanje stanja opravila][spec-polling] |
| Za `input_required`, `inputRequests` vsebuje vse nerešene zahteve | **MORA** | `tasks/get` vrne `approval-1` dokler ni nanj odgovorjeno. | [Preverjanje stanja opravila][spec-polling] |
| Odjemalci obravnavajo vsak vnos `inputRequests` kot enakovredno samostojno zahtevo | **MORAJO** | Privzeti pravilnik odgovorov, `decline_all`, zavrne vse, česar oseba še ni pregledala. | [Zahteve za posodobitev opravila][spec-update] |
| Vsak ključ `inputRequests` je enoličen v celotnem življenjskem obdobju opravila | **MORA BITI** | `approval-1` se izda enkrat. Odjemalec na vsak ključ odgovori enkrat. | [Zahteve za posodobitev opravila][spec-update] |
| Strežnik potrdi `tasks/update` s praznim rezultatom in prezre ključe, ki niso čakajoči | **MORA**, **MORALA BI** | Neznani in ponovljeni ključi so potrjeni, vendar nimajo učinka. | [Zahteve za posodobitev opravila][spec-update] |
| Preklic uporablja `tasks/cancel`, nikoli `notifications/cancelled` | **NE SME** | `TaskClient.cancel` | [Preklic opravila][spec-cancel] |
| Po potrditvi preklica lahko stanje ostane `working` in se lahko konča v stanju, ki ni `cancelled` | **LAHKO** | Opravilo v teku se ustavi pri naslednjem koraku. Dokončano opravilo ostane `completed`. | [Preklic opravila][spec-cancel] |
| `failed` se nikoli ne uporabi za rezultat orodja z `isError: true`. Neuspešno opravilo vključuje `error`, vključevati pa bi moralo `statusMessage` | **NE SME**, **MORA**, **MORALA BI** | Zavrnjena odobritev ima stanje `completed` z `isError`. Napaka upodabljalnika ima stanje `failed` z `-32603`. | [Napake pri izvajanju opravil][spec-exec-errors] |
| Pri Streamable HTTP odjemalec nastavi `Mcp-Name` na `params.taskId` za `tasks/get`, `tasks/update`, in `tasks/cancel` | **MORA** | Modeli zahtev nastavijo `name_param = "taskId"`, zato SDK sam izpolni glavo. | [Glave za usmerjanje][spec-routing] |
| Neveljaven ali neznan `taskId` vrne `-32602` | **MORA** za `tasks/get`, **MORALA BI** za posodobitev in preklic | Vse tri metode vrnejo `-32602` »Pridobivanje opravila ni uspelo: opravilo ni bilo najdeno«. | [Napake protokola][spec-protocol-errors] |
| Odjemalec, ki ne deklarira razširitve, a pošlje `tasks/get`, `tasks/update`, ali `tasks/cancel` dobi `-32021` | **MORA** | `_load` pokliče SDK-jevo `require_client_extension`. | [Napake protokola][spec-protocol-errors] |
| ID-ji opravil vsebujejo dovolj entropije, da jih tretja oseba ne more uganiti | **MORA** | `secrets.token_urlsafe(32)` | [Varnostni vidiki][spec-security] |
| Strežnik preveri pristnost in pooblastila za vsako zahtevo za opravilo | **MORA** | Vsako opravilo je shranjeno skupaj s svojim lastnikom in naloženo samo za tega lastnika. | [Varnostni vidiki][spec-security] |
| Po poteku TTL lahko strežnik opravilo označi kot `failed` in ga izbriše | **LAHKO** | Laboratorijska vaja izbriše poteklo opravilo in vrne `-32602` »Opravilo je poteklo«. | [Anketiranje opravil][spec-polling] |
| Pri HTTP strežnik zavrne `Mcp-Name` glavo, ki se ne ujema s telesom, z odgovorom HTTP 400, in `-32020` | **MORA** (jedra) | `check_routing_header` | [Preverjanje Streamable HTTP strežnika](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Vaja v tej laboratorijski nalogi

Te izbire niso zahteve specifikacije. Gre za inženirske prakse, zaradi katerih je
laboratorijska vaja varnejša ali lažja za sledenje.

- **Enaka napaka za opravilo drugega klicatelja.** Specifikacija zahteva
  preverjanje pooblastil pri vsaki zahtevi za opravilo, vendar ne določa napake za
  napačnega klicatelja. Laboratorijska vaja vrne enako napako `-32602` »Opravilo ni bilo najdeno« kot
  za neobstoječe opravilo, tako da klicatelj ne more izvedeti, ali opravilo nekoga drugega
  obstaja.
- **Čakanje z naključnim odmikom.** Ko strežnik predlaga interval, odjemalec
  čaka toliko časa in doda do 10 % naključnega odmika, kar razporedi obremenitev med številne
  odjemalce. Če predloga ni, čakalni čas podaljšuje od 1 sekunde do največ 30
  sekund.
- **`Mcp-Name` preverjanje za `tasks/*`.** Tabela glav jedra navaja
  `Mcp-Name` samo za `tools/call`, `resources/read`, in `prompts/get`, in
  SDK preverja samo te metode. Ker specifikacija Tasks zahteva, da odjemalci
  pošljejo `Mcp-Name` za usmerjanje, laboratorijska vaja za
  uporabi tudi `tasks/*` pravilo preverjanja strežnika jedra, da se usmerjevalnik in strežnik nikoli ne razhajata glede
  tega, za katero opravilo gre pri zahtevi.
- **Leni izvajalnik.** Simulirano poročilo napreduje za en korak vsakič, ko se
  opravilo naloži, glede na uro. Tako so testi deterministični.
  Pravi strežnik izvaja delo v ozadju ali v čakalni vrsti.
- **Shramba SQLite.** SQLite zadostuje za dokaz, da opravilo preživi
  ponovni zagon. Namestitev z več strežniškimi primerki potrebuje skupno shrambo
  ali usmerjanje na `Mcp-Name` primerek, v katerem je shranjeno opravilo.
- **Lokalni principal pri stdio.** Stdio nima preverjanja pristnosti, zato vsako opravilo prek
  stdio pripada lokalnemu uporabniku. Pri HTTP opravila pripadajo
  preverjenemu klicatelju.
- **Vnaprej določeni predstavitveni žetoni.** Testi HTTP sprejemajo `alice-token` in
  `bob-token`. Pravi strežnik preveri žetone, ki jih izda
  strežnik za avtorizacijo.

> [!WARNING]
> ID opravila ni dokaz, da ima klicatelj pravico videti opravilo. Specifikacija
> strežniku dovoljuje, da ID-je opravil obravnava kot nosilne žetone za lastno shranjeno stanje, vendar
> še vedno zahteva preverjanje pristnosti in pooblastil pri vsaki zahtevi za opravilo.
> Vsako opravilo povežite s klicateljem, ki ga je ustvaril.

## Razumevanje strežnika

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) določa en razred razširitve.
`intercept_tool_call` se izvede pred običajno obravnavo orodij v SDK-ju, zato lahko
izbere obliko rezultata:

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

`methods()` registrira `tasks/get`, `tasks/update`, in `tasks/cancel` kot
`MethodBinding` objekte, ki jih SDK ponuja samo pri različici protokola
2026-07-28. Vsaka metoda opravila naloži opravilo na enak način in v tem vrstnem redu:

1. Preveri, ali se `Mcp-Name` ujema z `params.taskId` pri HTTP.
2. Preveri, ali je ta zahteva deklarirala razširitev.
3. Naloži opravilo samo za klicatelja, ki mu pripada.
4. Izbriše opravilo in vrne napako, če je njegov TTL potekel.
5. Napreduje simulirano delo do trenutnega časa.

`tasks/cancel` zabeleži samo namero. Opravilo v teku se ustavi na naslednji
meji koraka. Opravilo, ki čaka na vnos, nima nobenega dela v teku, zato se
prekliče takoj. Opravilo, ki se je že končalo, ohrani svoje končno stanje.

Laboratorijska vaja ne implementira `tasks/result` ali `tasks/list`. Spadata v
starejši eksperimentalni API za opravila in ne obstajata v tej razširitvi.

## Razumevanje odjemalca

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) ponuja dva načina uporabe opravila.

- **Prosojni način.** `TasksClientExtension` deklarira razširitev in prevzame
  rezultate z `resultType: "task"`. `Client.call_tool` nato pa namesto vas preverja stanje opravila
  in vrne končni `CallToolResult`, zato je vaša koda videti enako
  kot klic, pri katerem opravilo ni bilo uporabljeno.
- **Izrecni način.** `session.call_tool(..., allow_claimed=True)` vrne surovo
  ročico. Shranite jo, nato pa jo pozneje posredujte metodi `TaskClient.wait`, ki preverja stanje, enkrat odgovori
  na vsako zahtevo za vnos in vrne končno stanje.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` pretvori končno opravilo v tisto, kar bi `tools/call` vrnil
Povzroči napako `MCPError` za `failed` in `TaskCancelledError` za
`cancelled`.

> [!NOTE]
> Predstavitvena različica samodejno odobri zahtevo za vnos, da lahko deluje brez
> vas. V resničnem gostitelju prikažite poziv za vnos osebi, tako kot bi to storili pri
> neposredni `elicitation/create` zahtevi. Opravilo ni kanal z višjo stopnjo zaupanja.

## Preverjanje delovanja

V imeniku [`solution/python`](solution/python/README.md), zaženite 21 testov v
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Večina testov preveri tudi negativni primer, zato ob napaki delovanja spodletijo iz pravega razloga.
delovanje se pokvari.

| Test | Kaj dokazuje |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Brez izrecne vključitve klic vrne popoln rezultat, shramba opravil pa ostane prazna. Enak klic z izrecno vključitvijo ustvari eno opravilo. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, in `tasks/cancel` od odjemalca, ki ni deklariral razširitve, vrneta `-32021` in navedeta razširitev. Zavrnjeni preklic nima učinka. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Klic, ki ga ni mogoče izvesti brez opravila, je zavrnjen in opravilo ni ustvarjeno. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` oglašuje razširitev pri različici 2026-07-28. Identifikator brez predpone je zavrnjen. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Odjemalec z izrecno vključitvijo takoj prejme rezultat od `word_count` in opravilo od `generate_report`. Neveljavni argumenti vrnejo napako orodja, ne pa opravila. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` vrne končni rezultat opravila. |
| `test_task_survives_client_and_server_restart` | Nov strežnik in nov odjemalec v isti datoteki SQLite nadaljujeta shranjeno ročico do zaključka. Shranjena ročica ne vsebuje lastnika. Prazna shramba vrne »Opravilo ni bilo najdeno«. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Ko je naključni odmik izklopljen in uporabljena lažna ura, odjemalec počaka natanko toliko, kot določajo predlagani intervali (250 ms, nato 1000 ms med čakanjem na vnos). Vsaka `tasks/*` zahteva vsebuje ID opravila v `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praksa: naključni odmik samo podaljša čakanje in ostane pod 10 %. Brez predloga se čakalni čas podvaja do 30 sekund. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Napačen ali manjkajoč `Mcp-Name` vrne HTTP 400 in `-32020`. Pravilen vrne opravilo. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` odgovori na `approval-1`, opravilo pa se nadaljuje in zaključi. Neznani in ponovljeni ključi so prezrti. |
| `test_declined_input_completes_with_tool_error_not_failed` | Zavrnjena odobritev se konča kot `completed` z `isError: true`, ne pa kot `failed`. |
| `test_completed_task_carries_the_tool_result` | Dokončano opravilo vsebuje rezultat orodja. Opravilo v teku še nima rezultata. |
| `test_failed_task_carries_the_json_rpc_error` | Neuspešno opravilo vsebuje `-32603` in sporočilo o stanju. `final_result` sproži to napako. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po potrditvi preklica je opravilo še vedno `working`. Preklic se izvede `cancelled` šele po njegovem naslednjem koraku. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Preklic končanega opravila ga pusti `completed`. Opravilo, ki čaka na vnos, se prekliče takoj. |
| `test_different_principal_is_denied_the_handle` | Drug klicatelj s pravilnim ID-jem opravila pri vseh treh metodah opravila prejme »Opravilo ni bilo najdeno«. Opravilo lastnika se vseeno dokonča. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Neznani in pretečeni ID-ji opravil vrnejo `-32602`, pretečeno opravilo pa se izbriše. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Zapisani sled je pri vsaki zahtevi poslal različico 2026-07-28. Zazna se `Mcp-Name` znižana različica ali manjkajoča vrednost. |
| `test_fresh_capture_matches_the_committed_trace` | Nov zajem se ujema z zapisano sledjo. |
| `test_documented_client_resumes_in_new_processes` | `client.py` se izvaja v resničnih podprocesih, izpiše prej prikazano poročilo in odstrani svoj imenik stanja. |

## Odpravljanje težav

| Simptom | Vzrok in rešitev |
| --- | --- |
| `-32021` »Odjemalec ni deklariral zahtevane razširitve« | Zahteva ni deklarirala `io.modelcontextprotocol/tasks`. Posredujte `extensions=[TasksClientExtension()]` v `Client`. Deklaracija velja za posamezno zahtevo, zato jo mora vključevati vsaka zahteva za opravilo. |
| `-32602` »Pridobivanje opravila ni uspelo: opravilo ni bilo najdeno« | ID je napačen, opravilo pripada drugemu klicatelju ali pa je bil strežnik zagnan z drugo `--db` datoteko. |
| `-32602` »Pridobivanje opravila ni uspelo: opravilo je poteklo« | Potekel je 15-minutni TTL opravila. Začnite novo opravilo. |
| HTTP 400 z napako `-32020` | `Mcp-Name` se ne ujema z `params.taskId`. Pošljite modele zahtev za opravilo iz `client.py`, ki vam samodejno nastavijo glavo. |
| `UnexpectedClaimedResult` | Poklicali ste `session.call_tool` na rezultatu opravila brez `allow_claimed=True`. Uporabite `Client.call_tool`, ali pa posredujte `allow_claimed=True` in sami obravnavajte ročico. |
| `test_fresh_capture_matches_the_committed_trace` odpove po nadgradnji SDK-ja | Sled beleži ime in različico odjemalca SDK. Znova jo ustvarite z `python -W error wire_trace.py` in preglejte razlike. |

## Kaj to nadomešča

Specifikacija z dne 2025-11-25 je vsebovala eksperimentalni
[pripomoček tasks](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
v osnovnem protokolu. Uporabljal je `task` parameter v zahtevi, blokirno
`tasks/result` metodo in `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) je premaknil
opravila v to razširitev in spremenil zasnovo:

- Strežnik za vsako zahtevo posebej odloči, ali bo vrnil opravilo. Odjemalec samo
  navede, da ga lahko obravnava.
- `tasks/get` vrne končni rezultat neposredno, zato ni `tasks/result`.
- Ni `tasks/list`, zato en klicatelj ne more odkriti opravil drugega
  klicatelja.
- Vhod med izvajanjem uporablja `inputRequests` in `tasks/update`, enaki obliki
  kot zahteve z več izmenjavami.

Razširitev ni združljiva z eksperimentalno različico na ravni žičnega protokola. Ne
kopirajte starejših `tasks/result` ali `tasks/list` primerov v trenutno
izvedbo. Strežnik tega laboratorija za obe metodi odgovori z napako `-32601` Metoda
ni najdena.

Ta laboratorij je praktično nadaljevanje odstavka o opravilih v razdelku
[napredne funkcije protokola](../mcp-protocol-features/README.md#logging-and-extensions),
ki namerno ne oglašuje opravil. Za druge razširitve Beta glejte razdelek
[Razširitve Beta](../mcp-beta-extensions/README.md).

## Omejitve

Ti deli niso bili preizkušeni. Obravnavajte jih kot **NEPREVERJENO**.

- Drugi jeziki. Tu je dokumentirana samo rešitev v Pythonu.
- Pravi OAuth, TLS in omrežni poslušalniki. Preizkusi HTTP uporabljajo pomnilniški
  transport ASGI in vnaprej določene predstavitvene žetone.
- `notifications/tasks` več kot `subscriptions/listen`. Strežnik **LAHKO** pošlje
  stanje opravila na ta način, vendar ta laboratorij uporablja samo preverjanje stanja.
- Omejevanje hitrosti na strani strežnika za odjemalce, ki stanje preverjajo pogosteje kot
  `pollIntervalMs`.
- Usmerjanje po `Mcp-Name` med več primerki strežnika.
- Odgovori `-32601` za `tasks/result` in `tasks/list` so bili preverjeni
  z ročno zahtevo, ne s preizkusom.

## Izvorno poreklo

- [Pregled razširitve Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  in [pregled razširitev](https://modelcontextprotocol.io/extensions/overview),
  ki določa fazo Beta. Faze so opredeljene v
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specifikacija Tasks in shema, pripeti na `modelcontextprotocol/ext-tasks`
  objavo `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ter
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: razširitev Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  in [SEP-2133: razširitve](https://modelcontextprotocol.io/seps/2133-extensions).
- Strani osnovnega protokola z dne 2026-07-28:
  [pogajanje o razširitvah](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kode napak](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  in [preverjanje strežnika Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (nameščeni paket wheel): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` obravnava),
  `mcp/server/request_state.py` (`authenticated_principal`), in
  `mcp_types/_types.py` (vrste opravil, značilne samo za 2025-11-25).

Nazaj na [učni načrt za modul](../README.md#lessons-and-sample-projects).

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
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
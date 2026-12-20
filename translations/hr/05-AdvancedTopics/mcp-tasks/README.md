# Proširenje Tasks: vrati zadatak, a ne Promise

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Neki pozivi alata traju dulje nego što bi klijent trebao čekati. Uz proširenje Tasks
poslužitelj može odgovoriti na `tools/call` poziv
ručkom zadatka umjesto rezultatom. Klijent sprema tu ručku, prekida vezu i ponovno pita poslije.
Može pitati i nakon ponovnog pokretanja.

Zamislite zadatak kao listić u garderobi. Predate kaput i dobijete
listić umjesto da čekate za pultom. Možete otići, vratiti se samo s
listićem i pitati je li vaš kaput spreman. No listić ne dokazuje da
je kaput vaš, pa djelatnik i dalje provjerava tko ste.

> [!IMPORTANT]
> Tasks je službeno MCP **proširenje**, koje nije dio osnovnog protokola. U
> [pregledu proširenja](https://modelcontextprotocol.io/extensions/overview)
> navedeno je kao **Beta**, na putu prema osnovnom protokolu (provjereno 2026-12-04; na stranici
> nije naveden datum prelaska u tu fazu). Klijenti i poslužitelji upotrebljavaju ga tek nakon što
> dogovore podršku. Python SDK 2.3.0 nema ugrađenu implementaciju Tasks.
> Podržava samo starije eksperimentalne vrste zadataka iz verzije 2025-11-25. Ova vježba
> sama implementira ugovor proširenja za prijenos podataka, koristeći SDK-ove
> kuke proširenja: `Extension` i `MethodBinding` na poslužitelju te `ClientExtension`
> i `ResultClaim` na klijentu.

## Ciljevi učenja

- Uključiti podršku za `io.modelcontextprotocol/tasks` po zahtjevu i pokazati da
  poslužitelj nikad ne upotrebljava Tasks za klijenta koji nije uključio podršku.
- Obraditi oba oblika rezultata za jedan alat: neposredni `CallToolResult` rezultat
  i `CreateTaskResult` zadatak s `resultType: "task"`.
- Spremiti ručku zadatka, ponovno pokrenuti klijent i poslužitelj te anketirati istu
  ručku do dovršetka uz `tasks/get`.
- Poštovati predloženo čekanje poslužitelja `pollIntervalMs`i upotrijebiti eksponencijalno čekanje
  s nasumičnim odstupanjem ako poslužitelj ne predloži interval.
- Odgovoriti na zahtjev za unos tijekom izvođenja zadatka pomoću `tasks/update`.
- Pročitati završne rezultate i pogreške te tretirati `tasks/cancel` kao zahtjev,
  a ne kao jamstvo.
- Odbiti ručku zadatka drugom pozivatelju.
- Primijeniti opća pravila pregovaranja o proširenjima iz SEP-2133 na bilo koje
  proširenje, ne samo Tasks.

## Preduvjeti

Dovršite lekcije o [zahtjevima bez stanja](../../03-GettingStarted/17-stateless-core/README.md),
[zahtjevima s više razmjena](../../03-GettingStarted/18-multi-round-trip/README.md),
i [naprednim značajkama protokola](../mcp-protocol-features/README.md). Lekcija o
zahtjevima s više razmjena objašnjava `inputRequests` i `inputResponses`, koje
Tasks ponovno upotrebljava.

| Jezik | Okruženje izvođenja | Zaključana verzija SDK-a | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [rješenje u Pythonu](solution/python/README.md) |

Nisu potrebni resursi u oblaku ni vjerodajnice modela. Demonstracija upotrebljava
prijenos stdio. Testovi također pokreću poslužitelj preko Streamable HTTP-a, u
memoriji, s dvama demonstracijskim pozivateljima. Odvojite oko 60 do 75 minuta.

## Kada upotrijebiti zadatak

Nekoliko značajki MCP-a bavi se pitanjem „ovo traje dugo”. Svaka od njih odgovara na drugo
pitanje.

| Mehanizam | Na koje pitanje odgovara | Koliko dugo traje |
| --- | --- | --- |
| Obavijesti o napretku | „Kako napreduje ovaj zahtjev?” | Samo dok je tok odgovora na zahtjev otvoren. Pogledajte [napredne značajke protokola](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Pretplate | „Obavijesti me kad se katalog promijeni.” | Samo dok je `subscriptions/listen` tok otvoren. Pogledajte [pretplate](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Pitat ću ponovno poslije.” | Poslužitelj čuva stanje zadatka, pa ono opstaje i nakon prekida veze, sve dok ne istekne TTL. |
| Ključ za idempotentnost ili ključ operacije | „Jeste li to već učinili?” | Dokle god ga aplikacija pohranjuje. To je odluka o dizajnu aplikacije, a ne značajka MCP-a. |

Ključ za idempotentnost sprječava da ponovljeni poziv ponovi sporedni učinak. ID posla
koji alat vraća kao tekst samo je sadržaj u običnom rezultatu. U oba
slučaja generički MCP klijent ne može anketirati ishod, a poslužitelj nikad
ne vraća `resultType: "task"`. Uz Tasks sam protokol definira
ručku, metodu anketiranja, razmjenu unosa i završna stanja, pa
svaki klijent koji podržava proširenje može pratiti zadatak.

## Dogovaranje proširenja

Za sva proširenja vrijede ista pravila, neovisno o tome koje upotrebljavate. Stranica o
[verzioniranju](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
navodi:

- Identifikatori proširenja **MORAJU** slijediti pravila imenovanja `_meta` ključeva, uz
  obvezni prefiks. Sam identifikator, primjerice `tasks` , nije valjan.
- Ako jedna strana podržava proširenje, a druga ne, strana koja ga podržava
  MORA **ili se vratiti ponašanju osnovnog protokola ili odbiti** zahtjev odgovarajućom pogreškom.
  Proširenja
- TREBALA BI **dokumentirati očekivano rezervno ponašanje.** SEP-2133

[dodaje da](https://modelcontextprotocol.io/seps/2133-extensions) prefiks dobavljača
TREBAO BI **biti obrnuti naziv domene, primjerice** ili
`io.modelcontextprotocol` . Službena proširenja upotrebljavaju prefiks `com.example`.
`io.modelcontextprotocol` U verziji 2026-07-28 nema rukovanja uspostavom veze, pa se pregovaranje odvija pri svakom zahtjevu.

Klijent u polju
zahtjeva navodi proširenje. `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Poslužitelj oglašava isti identifikator u polju `capabilities.extensions` u
svom `server/discover` rezultatu. Vrijednost `{}` znači „podržano, bez postavki”.

Ova vježba dokumentira rezervno ponašanje na sljedeći način:

| Klijent ne navodi Tasks i poziva... | Poslužitelj... | Zašto |
| --- | --- | --- |
| `generate_report` | Pokreće izvješće sinkrono i vraća običan, dovršen rezultat. | Povratak na ponašanje osnovnog protokola funkcionira, pa se poslužitelj prilagođeno ponaša. |
| `generate_report` s `require_approval: true` | vraća pogrešku `-32021` s `data.requiredCapabilities.extensions`. | Odobrenje tijekom izvođenja zahtijeva zadatak, pa poslužitelj mora odbiti zahtjev. |
| `tasks/get`, `tasks/update`ili `tasks/cancel` | vraća pogrešku `-32021`. | Specifikacija Tasks zahtijeva to za klijente koji nisu naveli proširenje. |

SDK također provodi pravilo prefiksa. Definiranje `Extension` podklase
s identifikatorom bez prefiksa izaziva `TypeError` čim Python pročita
klasu.

## Kako zadatak funkcionira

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

Zadatak je uvijek u jednom od pet stanja.

| Status | Završno | Što `tasks/get` obuhvaća |
| --- | --- | --- |
| `working` | Ne | `pollIntervalMs` kad ga poslužitelj predloži |
| `input_required` | Ne | `inputRequests`, obuhvaćajući svaki neriješeni zahtjev |
| `completed` | Da | `result`, rezultat izvornog zahtjeva, čak i ako ima `isError: true` |
| `failed` | Da | `error`, JSON-RPC pogrešku kojom je zadatak završio |
| `cancelled` | Da | Ništa dodatno |

## Pokrenite vježbu

Pripremite [rješenje u Pythonu](solution/python/README.md), a zatim pokrenite ovo iz
`solution/python`:

```powershell
python -W error client.py
```

Klijent pokreće tri zasebna procesa poslužitelja preko stdio-a. Sva tri upotrebljavaju
istu SQLite datoteku. Vidjet ćete izlaz nalik ovome:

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

| Izlaz | Što prikazuje |
| --- | --- |
| `protocolVersion` | Klijent i poslužitelj upotrijebili su 2026-07-28. |
| `withoutExtension` | Bez uključivanja podrške isti alat vratio je običan rezultat. Nije stvoren zadatak. |
| `approvalWithoutExtension` | Poziv koji se ne može dovršiti bez zadatka odbijen je s `-32021`. |
| `handle` | Nakon uključivanja podrške poslužitelj je vratio ručku zadatka. Klijent ju je spremio i prekinuo vezu. |
| `input requested` | Novi klijent, povezan s novim procesom poslužitelja, anketirao je spremljenu ručku i utvrdio da zadatak čeka odobrenje. |
| `resumed` | Nakon odobrenja zadatak je dovršen s istim tekstom izvješća. |

### Pročitajte trag komunikacije

Izvođenje preko Streamable HTTP-a spremljeno je u
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Prikazuje osam razmjena: `server/discover`, `tools/call` koja vraća
zadatak, četiri `tasks/get` anketiranja, `tasks/update`i završni `tasks/get`.
Svaki zahtjev sadrži `io.modelcontextprotocol/protocolVersion: 2026-07-28`
u `_meta`. ID-ovi zadataka zamijenjeni su s `<taskId>`. Evo anketiranja pri kojem se utvrđuje da
zadatak čeka unos:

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

U ovom izvatku izostavljeno je nekoliko polja, kao što su `createdAt`, `ttlMs`,
polje `requestedSchema`i polje poslužitelja `_meta`. Primijetite da
`tasks/get` rezultat upotrebljava `resultType: "complete"`. Samo `CreateTaskResult`
iz `tools/call` upotrebljava `"task"`.

Da biste provjerili predani trag, pokrenite `python -W error wire_trace.py --check`
iz `solution/python`.

## Poznavanje pravila

Ta pravila potječu iz
[specifikacije Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
osim ako tablica ne navodi drukčije. Ključne riječi točno odgovaraju onima iz specifikacije.

| Pravilo | Ključna riječ | Gdje se pojavljuje u vježbi | Izvor |
| --- | --- | --- | --- |
| Poslužitelj vraća `CreateTaskResult` klijentu koji u tom zahtjevu nije naveo proširenje | **NE SMIJE** | `intercept_tool_call` najprije provjerava navedena proširenja zahtjeva. | [Dogovaranje mogućnosti][spec-negotiation] |
| Poslužitelj vraća `CreateTaskResult` prema vlastitoj procjeni, za svaki zahtjev | **MOŽE** | `word_count` uvijek odgovara odmah. `generate_report` vraća zadatak. | [Dogovaranje mogućnosti][spec-negotiation] |
| Klijent koji je naveo proširenje spreman je obraditi i `CallToolResult` i `CreateTaskResult` | **MORA** | `TasksClientExtension` navodi `resultType: "task"`. | [Dogovaranje mogućnosti][spec-negotiation] |
| Poslužitelj koji ne može obraditi zahtjev klijenta koji nije naveo proširenje bez zadatka vraća `-32021` i navodi proširenje | **MORA** | `require_approval` bez uključivanja podrške | [Dogovaranje mogućnosti][spec-negotiation] |
| `resultType` je `"task"` na `CreateTaskResult` i nikad ni na jednom drugom rezultatu | **MORA**, **NE SMIJE** | Ručke upotrebljavaju `"task"`. `tasks/*` rezultati upotrebljavaju `"complete"`. | [Polimorfni rezultati][spec-polymorphic] |
| Poslužitelj vraća `CreateTaskResult` tek nakon što se zadatak trajno stvori | **NE SMIJE** | Umetanje u SQLite potvrđuje se prije vraćanja ručke. | [Stvaranje zadatka][spec-creation] |
| Klijenti poštuju `pollIntervalMs`, koji se može promijeniti tijekom zadatka | **TREBALI BI**, **MOGU** | `TaskClient.wait` upotrebljava najnoviji interval: 250 ms tijekom rada, 1000 ms dok se čeka unos. | [Anketiranje zadataka][spec-polling] |
| Klijenti pohranjuju ID-ove zadataka kako bi nakon ponovnog pokretanja mogli nastaviti anketiranje | **TREBALI BI** | `save_handle` i `load_handle` | [Anketiranje zadataka][spec-polling] |
| Za `input_required`, `inputRequests` sadrži svaki neriješeni zahtjev | **MORA** | `tasks/get` vraća `approval-1` dok se na njega ne odgovori. | [Anketiranje zadataka][spec-polling] |
| Klijenti tretiraju svaki unos `inputRequests` kao odgovarajući samostalni zahtjev | **MORA** | Zadana pravila odgovaranja, `decline_all`, odbijaju sve što osoba nije pregledala. | [Zahtjevi za ažuriranje zadatka][spec-update] |
| Svaki ključ `inputRequests` jedinstven je tijekom cijelog trajanja zadatka | **MORA** | `approval-1` izdaje se jednom. Klijent odgovara na svaki ključ samo jedanput. | [Zahtjevi za ažuriranje zadatka][spec-update] |
| Poslužitelj potvrđuje `tasks/update` praznim rezultatom i zanemaruje ključeve koji nisu na čekanju | **MORA**, **TREBAO BI** | Nepoznati ključevi i ponovljeni ključevi potvrđuju se, ali nemaju učinka. | [Zahtjevi za ažuriranje zadatka][spec-update] |
| Otkazivanje upotrebljava `tasks/cancel`, nikad `notifications/cancelled` | **NE SMIJE** | `TaskClient.cancel` | [Otkazivanje zadatka][spec-cancel] |
| Nakon potvrde otkazivanja status može ostati `working` i može završiti u stanju koje nije `cancelled` | **MOŽE** | Zadatak u tijeku zaustavlja se na sljedećem koraku. Dovršeni zadatak ostaje `completed`. | [Otkazivanje zadatka][spec-cancel] |
| `failed` nikad se ne upotrebljava za rezultat alata s `isError: true`. Neuspjeli zadatak uključuje `error`, a trebao bi uključivati `statusMessage` | **NE SMIJE**, **MORA**, **TREBAO BI** | Odbijeno odobrenje ima status `completed` s `isError`. Pogreška prikazivača ima status `failed` s `-32603`. | [Pogreške pri izvršavanju zadatka][spec-exec-errors] |
| Kod Streamable HTTP-a klijent postavlja `Mcp-Name` na `params.taskId` za `tasks/get`, `tasks/update`, a `tasks/cancel` | **MORA** | Modeli zahtjeva postavljaju `name_param = "taskId"`, pa SDK popunjava zaglavlje. | [Zaglavlja za usmjeravanje][spec-routing] |
| Nevažeći ili nepoznati `taskId` vraća `-32602` | **MORA** za `tasks/get`, **TREBAO BI** za ažuriranje i otkazivanje | Sve tri metode vraćaju `-32602` "Failed to retrieve task: Task not found". | [Pogreške protokola][spec-protocol-errors] |
| Klijent koji nije deklarirao proširenje, a šalje `tasks/get`, `tasks/update`, ili `tasks/cancel` dobiva `-32021` | **MORA** | `_load` poziva SDK-ov `require_client_extension`. | [Pogreške protokola][spec-protocol-errors] |
| ID-jevi zadataka imaju dovoljno entropije da ih treća strana ne može pogoditi | **MORA** | `secrets.token_urlsafe(32)` | [Sigurnosna razmatranja][spec-security] |
| Poslužitelj provjerava autentičnost i autorizaciju za svaki zahtjev zadatka | **MORA** | Svaki se zadatak pohranjuje zajedno s vlasnikom i učitava samo za tog vlasnika. | [Sigurnosna razmatranja][spec-security] |
| Nakon isteka TTL-a poslužitelj može označiti zadatak kao `failed` i izbrisati ga | **MOŽE** | Laboratorijska vježba briše istekli zadatak i vraća `-32602` "Task has expired". | [Dohvaćanje statusa zadatka][spec-polling] |
| Kod HTTP-a poslužitelj odbija `Mcp-Name` zaglavlje koje se ne podudara s tijelom, uz HTTP 400 i `-32020` | **MORA** (osnovnog protokola) | `check_routing_header` | [Provjera valjanosti poslužitelja Streamable HTTP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Vježba u ovoj laboratorijskoj vježbi

Ovi odabiri nisu zahtjevi specifikacije. To su inženjerske prakse koje
laboratorij čine sigurnijim ili jednostavnijim za praćenje.

- **Ista pogreška za zadatak drugog pozivatelja.** Specifikacija zahtijeva
  provjeru autorizacije za svaki zahtjev zadatka, ali ne definira pogrešku za
  pogrešnog pozivatelja. Laboratorijska vježba vraća istu pogrešku `-32602` "Task not found" kao i
  za zadatak koji nedostaje, pa pozivatelj ne može saznati postoji li
  zadatak nekog drugog.
- **Odmor s nasumičnim odstupanjem.** Kad poslužitelj predloži interval, klijent
  čeka toliko dugo uz dodatno nasumično odstupanje do 10 %, što raspoređuje
  zahtjeve brojnih klijenata. Ako prijedloga nema, vrijeme čekanja raste od 1 sekunde do najviše 30
  sekundi.
- **`Mcp-Name` provjeru valjanosti za `tasks/*`.** Tablica zaglavlja osnovnog protokola navodi
  `Mcp-Name` samo za `tools/call`, `resources/read`, i `prompts/get`, a
  SDK provjerava samo te metode. Budući da specifikacija Tasks zahtijeva od klijenata da
  šalju `Mcp-Name` za usmjeravanje, laboratorijska vježba primjenjuje pravilo provjere valjanosti poslužitelja osnovnog protokola
  i na `tasks/*` , tako da se usmjerivač i poslužitelj nikad ne razilaze oko toga
  na koji se zadatak zahtjev odnosi.
- **Lijeni radnik.** Simulirano izvješće napreduje za jedan korak svaki put kad se
  zadatak učita, ovisno o vremenu. Tako testovi ostaju deterministički.
  Pravi poslužitelj izvršava posao u pozadini ili u redu čekanja.
- **Pohrana SQLite.** SQLite je dovoljan da se dokaže kako zadatak preživljava
  ponovno pokretanje. Uvođenje u produkciju s više instanci poslužitelja zahtijeva zajedničku pohranu
  ili usmjeravanje prema `Mcp-Name` instanci na kojoj se nalazi zadatak.
- **Lokalni principal na stdio-u.** Stdio nema provjeru autentičnosti, pa svaki
  stdio zadatak pripada lokalnom korisniku. Preko HTTP-a zadaci pripadaju
  autoriziranom pozivatelju.
- **Fiksni demonstracijski tokeni.** HTTP testovi prihvaćaju `alice-token` i
  `bob-token`. Pravi poslužitelj provjerava tokene koje izdaje autorizacijski poslužitelj.
  izdaje.

> [!WARNING]
> ID zadatka ne dokazuje da je pozivatelj ovlašten vidjeti taj zadatak. Specifikacija
> dopušta poslužitelju da ID-jeve zadataka smatra tokenima nositelja za vlastito pohranjeno stanje, ali
> i dalje zahtijeva provjeru autentičnosti i autorizacije za svaki zahtjev
> zadatka. Povežite svaki zadatak s pozivateljem koji ga je stvorio.

## Razumijevanje poslužitelja

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) definira jednu klasu proširenja.
`intercept_tool_call` izvršava se prije uobičajene obrade alata u SDK-u, pa može
odabrati oblik rezultata:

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

`methods()` registrira `tasks/get`, `tasks/update`, a `tasks/cancel` kao
`MethodBinding` objekte koje SDK poslužuje samo za verziju protokola
2026-07-28. Svaka metoda zadatka učitava zadatak na isti način, ovim redoslijedom:

1. Provjerite podudara li se `Mcp-Name` s `params.taskId` preko HTTP-a.
2. Provjerite je li ovaj zahtjev deklarirao proširenje.
3. Učitajte zadatak samo za pozivatelja koji je njegov vlasnik.
4. Izbrišite zadatak i vratite pogrešku ako je istekao njegov TTL.
5. Pomaknite simulirani rad naprijed do trenutačnog vremena.

`tasks/cancel` bilježi samo namjeru. Zadatak u tijeku zaustavlja se na granici sljedećeg
koraka. Zadatak koji čeka unos nema posla u tijeku, pa se odmah
otkazuje. Zadatak koji je već završio zadržava završno stanje.

Laboratorijska vježba ne implementira `tasks/result` ni `tasks/list`. Oni pripadaju
starijem eksperimentalnom API-ju zadataka i ne postoje u ovom proširenju.

## Razumijevanje klijenta

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) nudi dva načina rada sa zadatkom.

- **Transparentni način.** `TasksClientExtension` deklarira proširenje i traži
  rezultate pomoću `resultType: "task"`. `Client.call_tool` zatim dohvaća status zadatka
  umjesto vas i vraća konačni `CallToolResult`, pa vaš kod izgleda isto
  kao poziv koji nije upotrijebio zadatak.
- **Eksplicitni način.** `session.call_tool(..., allow_claimed=True)` vraća neobrađeni
  objekt. Spremite ga, a poslije ga proslijedite u `TaskClient.wait`, koji dohvaća status, odgovara
  na svaki zahtjev za unos jednom i vraća završno stanje.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` pretvara završeni zadatak u ono što bi `tools/call` inače
vratilo. Podiže pogrešku `MCPError` za `failed` i `TaskCancelledError` za
`cancelled`.

> [!NOTE]
> Demonstracija automatski odobrava zahtjev za unos kako bi se mogla pokrenuti bez
> vas. U pravom okruženju prikažite zahtjev za elicitation osobi, kao što biste prikazali i
> izravni `elicitation/create` zahtjev. Zadatak nije kanal s višom razinom povjerenja.

## Provjera ponašanja

U direktoriju [`solution/python`](solution/python/README.md), pokrenite 21 test u
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Većina testova provjerava i negativni slučaj, pa ne prolaze bez razloga ako
se ponašanje naruši.

| Test | Što dokazuje |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Bez izričitog pristanka poziv vraća potpun rezultat, a pohrana zadataka ostaje prazna. Isti poziv uz izričit pristanak stvara jedan zadatak. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, a `tasks/cancel` klijent koji nije deklarirao proširenje dobivaju `-32021` i navode proširenje. Odbijeno otkazivanje nema učinka. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Poziv koji se ne može izvršiti bez zadatka odbija se i zadatak se ne stvara. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` oglašava proširenje za 2026-07-28. Identifikator bez prefiksa odbija se. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klijent s izričitim pristankom odmah dobiva rezultat iz `word_count` i zadatak iz `generate_report`. Nevažeći argumenti vraćaju pogrešku alata, a ne zadatak. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` vraća konačni rezultat zadatka. |
| `test_task_survives_client_and_server_restart` | Novi poslužitelj i novi klijent na istoj SQLite datoteci nastavljaju spremljeni objekt do dovršetka. Spremljeni objekt ne sadrži vlasnika. Prazna pohrana vraća "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Kad je nasumično odstupanje isključeno, a sat lažan, klijent čeka točno predložene intervale (250 ms, zatim 1000 ms dok čeka unos). Svaki `tasks/*` zahtjev sadrži ID zadatka u zaglavlju `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praksa: nasumično odstupanje samo produljuje čekanje i ostaje ispod 10 %. Bez prijedloga, vrijeme čekanja udvostručuje se do 30 sekundi. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Pogrešan ili nedostajući `Mcp-Name` vraća HTTP 400 i `-32020`. Ispravno zaglavlje vraća zadatak. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` odgovara na `approval-1`, a zadatak se nastavlja i dovršava. Nepoznati i ponovljeni ključevi zanemaruju se. |
| `test_declined_input_completes_with_tool_error_not_failed` | Odbijeno odobrenje završava sa statusom `completed` s `isError: true`, a ne `failed`. |
| `test_completed_task_carries_the_tool_result` | Dovršeni zadatak sadrži rezultat alata. Zadatak u tijeku još nema rezultat. |
| `test_failed_task_carries_the_json_rpc_error` | Neuspjeli zadatak sadrži `-32603` i poruku o statusu. `final_result` podiže je. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Nakon potvrde otkazivanja zadatak je i dalje u stanju `working`. Otkazuje se `cancelled` tek nakon sljedećeg koraka. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Otkazivanje dovršenog zadatka ostavlja ga u stanju `completed`. Zadatak koji čeka unos otkazuje se odmah. |
| `test_different_principal_is_denied_the_handle` | Drugi pozivatelj s ispravnim ID-jem zadatka dobiva "Task not found" od sve tri metode zadatka. Zadatak vlasnika i dalje se dovršava. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Nepoznati i istekli ID-jevi zadataka vraćaju `-32602`, a istekli zadatak briše se. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Potvrđeni zapis poslao je 2026-07-28 u svakom zahtjevu. Otkriva se vraćanje na stariju verziju ili nedostajući `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Novo snimanje odgovara potvrđenom zapisu. |
| `test_documented_client_resumes_in_new_processes` | `client.py` izvršava se u stvarnim podprocesima, ispisuje ranije prikazano izvješće i uklanja svoj direktorij stanja. |

## Otklanjanje poteškoća

| Simptom | Uzrok i rješenje |
| --- | --- |
| `-32021` "Client did not declare required extension" | Zahtjev nije deklarirao `io.modelcontextprotocol/tasks`. Proslijedite `extensions=[TasksClientExtension()]` u `Client`. Deklaracija vrijedi za pojedini zahtjev, pa je potrebno uključiti je u svaki zahtjev zadatka. |
| `-32602` "Failed to retrieve task: Task not found" | ID nije točan, zadatak pripada drugom pozivatelju ili je poslužitelj pokrenut s drugom `--db` datotekom. |
| `-32602` "Failed to retrieve task: Task has expired" | Istekao je 15-minutni TTL zadatka. Pokrenite novi zadatak. |
| HTTP 400 s `-32020` | `Mcp-Name` ne podudara se s `params.taskId`. Šaljite modele zahtjeva zadatka iz `client.py`, koji vam postavljaju zaglavlje. |
| `UnexpectedClaimedResult` | Pozvali ste `session.call_tool` za rezultat zadatka bez `allow_claimed=True`. Upotrijebite `Client.call_tool`, ili proslijedite `allow_claimed=True` i sami obradite objekt. |
| `test_fresh_capture_matches_the_committed_trace` ne uspijeva nakon nadogradnje SDK-a | Zapis bilježi naziv i verziju klijenta SDK-a. Ponovno ga generirajte pomoću `python -W error wire_trace.py` i pregledajte razlike. |

## Što ovo zamjenjuje

Specifikacija od 2025-11-25 imala je eksperimentalni
[uslužni program za zadatke](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
u osnovnom protokolu. Koristio je `task` parametar u zahtjevu, blokirajuću
`tasks/result` metodu i `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) premjestio je
zadatke u ovo proširenje i promijenio dizajn:

- Poslužitelj za svaki zahtjev odlučuje hoće li vratiti zadatak. Klijent samo
  navodi da može obraditi zadatak.
- `tasks/get` vraća konačni rezultat izravno, pa nema `tasks/result`.
- Nema `tasks/list`, pa jedan pozivatelj ne može otkriti tuđe
  zadatke.
- Unos tijekom izvođenja koristi `inputRequests` i `tasks/update`, iste oblike
  kao zahtjevi s više razmjena.

Proširenje nije kompatibilno na razini žice s eksperimentalnom verzijom. Nemojte
kopirati starije `tasks/result` ni `tasks/list` primjere u trenutačnu
implementaciju. Poslužitelj u ovom laboratoriju na obje metode odgovara porukom `-32601` Method
not found.

Ovaj je laboratorij praktični nastavak odlomka Tasks u
[naprednim značajkama protokola](../mcp-protocol-features/README.md#logging-and-extensions),
koji namjerno ne oglašava Tasks. O ostalim beta proširenjima pogledajte
[Beta proširenja](../mcp-beta-extensions/README.md).

## Ograničenja

Ovi dijelovi nisu testirani. Smatrajte ih **NEPROVJERENIMA**.

- Drugi jezici. Ovdje je dokumentirano samo rješenje u Pythonu.
- Pravi OAuth, TLS i mrežni slušatelji. HTTP testovi koriste memorijski
  ASGI transport i fiksne demo tokene.
- `notifications/tasks` putem `subscriptions/listen`Poslužitelj **MAY** slati
  status zadatka na taj način, ali ovaj laboratorij samo periodično provjerava status.
- Ograničavanje učestalosti zahtjeva na strani poslužitelja za klijente koji provjeravaju češće nego
  `pollIntervalMs`.
- Usmjeravanje prema `Mcp-Name` na više instanci poslužitelja.
- Odgovori `-32601` odgovori za `tasks/result` i `tasks/list` provjereni su
  ručnim zahtjevom, a ne testom.

## Podrijetlo izvora

- [Pregled proširenja Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
  i [pregled proširenja](https://modelcontextprotocol.io/extensions/overview),
  koji navodi beta fazu. Faze su definirane u
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Specifikacija Tasks i shema, fiksirane na `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  i
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: proširenje Tasks](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  i [SEP-2133: proširenja](https://modelcontextprotocol.io/seps/2133-extensions).
- Stranice osnovnog protokola od 2026-07-28:
  [pregovaranje o proširenjima](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [kodovi pogrešaka](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  i [provjera Streamable HTTP poslužitelja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (instaliranog wheel paketa): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` rukovanje),
  `mcp/server/request_state.py` (`authenticated_principal`), i
  `mcp_types/_types.py` (vrste zadataka dostupne samo u verziji od 2025-11-25).

Povratak na [put učenja modula](../README.md#lessons-and-sample-projects).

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
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
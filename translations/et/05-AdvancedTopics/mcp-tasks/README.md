# Ülesannete laiendus: tagasta lubaduse asemel ülesanne

See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Mõned tööriistakutsed võtavad kauem, kui klient peaks ootama. Ülesannete
laiendusega saab server vastata `tools/call` asemel ülesande tunnusega
tulemuse. Klient salvestab selle tunnuse, katkestab ühenduse ja küsib hiljem uuesti.
Ta saab seda teha ka pärast taaskäivitamist.

Mõtle ülesandest nagu garderoobipiletist. Annad oma mantli ära ja saad
leti ääres ootamise asemel pileti. Võid lahkuda, tulla tagasi ainult
piletiga ja küsida, kas mantel on valmis. Pilet ei tõesta siiski, et
mantel kuulub sulle, seega kontrollib teenindaja ikkagi sinu isikut.

> [!IMPORTANT]
> Tasks on ametlik MCP **laiendus**, ega kuulu põhiprotokolli. Lehel
> [Laienduste ülevaade](https://modelcontextprotocol.io/extensions/overview)
> on see loetletud kui **beetaetapp**, teel tuumaosaks (kontrollitud 2026-12-04; lehel
> ei ole selle etapi kuupäeva). Kliendid ja serverid kasutavad seda ainult pärast
> selle läbirääkimist. Python SDK 2.3.0-l pole sisseehitatud Tasks-implementatsiooni.
> Selle ainsad ülesandetüübid on vanemad 2025-11-25 eksperimentaalsed tüübid. See labor
> rakendab laienduse juhtmeta lepingut ise, kasutades SDK laienduse
> konksukohti: `Extension` ja `MethodBinding` serveris ning `ClientExtension`
> ja `ResultClaim` kliendis.

## Õpieesmärgid

- Lülita sisse `io.modelcontextprotocol/tasks` päringupõhiselt ja näita, et
  server ei kasuta Tasksit kliendi puhul, kes pole seda sisse lülitanud.
- Käsitle ühe tööriista mõlemat tulemusekuju: kohest `CallToolResult` tulemust
  ja `CreateTaskResult` tulemust koos `resultType: "task"`.
- Salvesta ülesande tunnus, taaskäivita klient ja server ning küsi sama
  tunnuse olekut kuni lõpuleviimiseni, kasutades `tasks/get`.
- Järgi serveri soovitatud `pollIntervalMs`intervalli ja kasuta varuvariandina eksponentsiaalset viivitust
  juhuslikkusega, kui server intervalli ei soovita.
- Vasta ülesande käigus esitatud sisendipäringule, kasutades `tasks/update`.
- Loe lõpptulemusi ja tõrkeid ning käsitle `tasks/cancel` päringuna,
  mitte garantiina.
- Keela ülesande tunnus teisele kutsujale.
- Rakenda SEP-2133 üldisi laienduste läbirääkimise reegleid igale
  laiendusele, mitte ainult Tasksile.

## Eeltingimused

Läbi [olekuvabad päringud](../../03-GettingStarted/17-stateless-core/README.md),
[mitme edasi-tagasi vooruga päringud](../../03-GettingStarted/18-multi-round-trip/README.md),
ja [protokolli täpsemad funktsioonid](../mcp-protocol-features/README.md). Õppetund
mitme edasi-tagasi vooru kohta selgitab `inputRequests` ja `inputResponses`, mida
Tasks uuesti kasutab.

| Keel | Käituskeskkond | Lukustatud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |

Pilveressursse ega mudeli mandaate pole vaja. Demo kasutab
stdio-transporti. Testid käivitavad serveri ka Streamable HTTP kaudu, mälus,
kahe demokutsujaga. Arvesta umbes 60–75 minutiga.

## Tea, millal ülesannet kasutada

Mitmed MCP funktsioonid käsitlevad olukorda „see võtab aega“. Need vastavad eri
küsimustele.

| Mehhanism | Küsimus, millele see vastab | Kui kaua see kestab |
| --- | --- | --- |
| Edenemisteavitused | „Kuidas selle päringuga läheb?“ | Ainult seni, kuni päringu vastusevoog on avatud. Vt [protokolli täpsemad funktsioonid](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Tellimused | „Anna mulle teada, kui kataloog muutub.“ | Ainult seni, kuni `subscriptions/listen` voog on avatud. Vt [tellimused](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Küsin hiljem uuesti.“ | Server hoiab ülesande olekut, nii et see säilib ühenduse katkemisel kuni TTL-i lõppemiseni. |
| Idempotentsusvõti või toiminguvõti | „Kas sa tegid selle juba ära?“ | Nii kaua, kui rakendus seda salvestab. See on rakenduse kujundusotsus, mitte MCP funktsioon. |

Idempotentsusvõti takistab uuesti proovitud kutsungil kõrvalmõju kordamast. Töö
ID, mille tööriist tekstina tagastab, on tavalise tulemuse sisu. Mõlemal
juhul ei saa üldine MCP klient tulemust küsida ning server ei
tagasta `resultType: "task"`. Tasksiga määratleb protokoll ise
tunnuse, küsitlemismeetodi, sisendivahetuse ja lõppolekud, nii et
iga laiendust toetav klient saab ülesannet jälgida.

## Lepi laienduse kasutamises kokku

Laiendustele kehtivad samad reeglid, olenemata sellest, millist neist kasutad. Leht
[Versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
ütleb järgmist:

- Laienduste tunnused **PEAVAD** järgima `_meta` võtmete nimetamise reegleid ja sisaldama
  kohustuslikku eesliidet. Tunnus nagu `tasks` üksinda ei kehti.
- Kui üks osapool toetab laiendust ja teine mitte, peab toetav
  osapool **PEAB** kas taastuma põhiprotokolli käitumisele või lükkama
  päringu sobiva veaga tagasi.
- Laiendused **PEAKSID** dokumenteerima eeldatava varukäitumise.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) lisab, et
tootja eesliide **PEAKS** olema pööratud domeeninimi, näiteks
`io.modelcontextprotocol` või `com.example`. Ametlikud laiendused kasutavad
`io.modelcontextprotocol` eesliidet.

2026-07-28 versioonis pole käepigistust, seega peetakse läbirääkimisi iga päringu puhul.
Klient deklareerib laienduse päringu `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Server reklaamib sama tunnust välja all `capabilities.extensions` oma
tulemuses. Väärtus `server/discover` tähendab `{}` „toetatud, seadeid pole“.

See labor kirjeldab varukäitumist järgmiselt:

| Klient ei deklareeri Tasksit ja kutsub... | Server... | Miks |
| --- | --- | --- |
| `generate_report` | Käivitab aruande sünkroonselt ja tagastab tavalise lõpetatud tulemuse. | Põhiprotokolli käitumisele naasmine toimib, nii et server jätkab lihtsustatud režiimis. |
| `generate_report` abil `require_approval: true` | Tagastab vea `-32021` abil `data.requiredCapabilities.extensions`. | Käimasoleva heakskiidu jaoks on ülesannet vaja, seega peab server päringu tagasi lükkama. |
| `tasks/get`, `tasks/update`või `tasks/cancel` | Tagastab vea `-32021`. | Tasksi spetsifikatsioon nõuab seda klientide puhul, kes laiendust ei deklareerinud. |

SDK jõustab ka eesliite reegli. Määratledes `Extension` alamklassi, millel on
eesliiteta tunnus, tekib `TypeError` niipea, kui Python loeb
klassi.

## Kuidas ülesanne töötab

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

Ülesanne on alati ühes viiest olekust.

| Olek | Lõppolek | Mis `tasks/get` sisaldub |
| --- | --- | --- |
| `working` | Ei | `pollIntervalMs` kui server seda soovitab |
| `input_required` | Ei | `inputRequests`, mis hoiab kõiki pooleliolevaid päringuid |
| `completed` | Jah | `result`, algse päringu tulemus, isegi kui sellel on `isError: true` |
| `failed` | Jah | `error`, ülesande lõpetanud JSON-RPC tõrge |
| `cancelled` | Jah | Pole midagi lisaks |

## Käivita labor

Seadista [Pythoni lahendus](solution/python/README.md)ja käivita seejärel see käsk
`solution/python`:

```powershell
python -W error client.py
```

Klient käivitab stdio kaudu kolm eraldi serveriprotsessi. Kõik kolm kasutavad
sama SQLite-faili. Näed umbes sellist väljundit:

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

| Väljund | Mida see näitab |
| --- | --- |
| `protocolVersion` | Klient ja server kasutasid versiooni 2026-07-28. |
| `withoutExtension` | Ilma sisse lülitamata tagastas sama tööriist tavalise tulemuse. Ülesannet ei loodud. |
| `approvalWithoutExtension` | Kutse, mida ei saa ilma ülesandeta lõpule viia, lükati tagasi veaga `-32021`. |
| `handle` | Pärast sisselülitamist tagastas server ülesande tunnuse. Klient salvestas selle ja katkestas ühenduse. |
| `input requested` | Uus klient, mis suhtles uue serveriprotsessiga, küsis salvestatud tunnuse olekut ja leidis, et ülesanne vajas heakskiitu. |
| `resumed` | Pärast heakskiitu lõppes ülesanne sama aruandetekstiga. |

### Loe sideprotokolli jälge

Streamable HTTP kaudu tehtud käivitus on salvestatud faili
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
See näitab kaheksat vahetust: `server/discover`, `tools/call` mis tagastab
ülesande, neli `tasks/get` küsitlust, `tasks/update`ja viimast `tasks/get`.
Iga päring sisaldab `io.modelcontextprotocol/protocolVersion: 2026-07-28`
väljal `_meta`. Ülesannete ID-d on asendatud väärtusega `<taskId>`. Siin on küsitlus, mille käigus leitakse
sisendit ootav ülesanne:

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

Sellest väljavõttest on mõned väljad välja jäetud, näiteks `createdAt`, `ttlMs`, esilekutsumise
ID `requestedSchema`ja serveri `_meta`. Pane tähele, et
`tasks/get` tulemuses kasutatakse `resultType: "complete"`. Ainult `CreateTaskResult`
alates `tools/call` kasutab `"task"`.

Salvestatud jälje kontrollimiseks käivita `python -W error wire_trace.py --check`
kataloogist `solution/python`.

## Tea reegleid

Need reeglid pärinevad
[Tasksi spetsifikatsioonist](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
kui tabelis pole märgitud teisiti. Märksõnad vastavad täpselt spetsifikatsioonile.

| Reegel | Märksõna | Kus seda laboris näed | Allikas |
| --- | --- | --- | --- |
| Server tagastab `CreateTaskResult` kliendile, kes ei lisanud laiendust selle päringu juurde | **MUST NOT** | `intercept_tool_call` kontrollib kõigepealt päringu deklareeritud laiendusi. | [Võimekuste läbirääkimine][spec-negotiation] |
| Server tagastab `CreateTaskResult` oma äranägemisel, iga päringu puhul eraldi | **MAY** | `word_count` vastab alati kohe. `generate_report` tagastab ülesande. | [Võimekuste läbirääkimine][spec-negotiation] |
| Laienduse deklareerinud klient on valmis käsitlema mõlemat varianti: `CallToolResult` või `CreateTaskResult` | **MUST** | `TasksClientExtension` väidab `resultType: "task"`. | [Võimekuste läbirääkimine][spec-negotiation] |
| Server, mis ei saa teenindada ülesannet mittevajavat klienti ilma ülesandeta, tagastab `-32021` ja nimetab laienduse | **MUST** | `require_approval` ilma sisselülitamiseta | [Võimekuste läbirääkimine][spec-negotiation] |
| `resultType` on `"task"` alati `CreateTaskResult` ja mitte kunagi üheski muus tulemuses | **MUST**, **MUST NOT** | Tunnused kasutavad `"task"`. `tasks/*` tulemused kasutavad `"complete"`. | [Polümorfsed tulemused][spec-polymorphic] |
| Server tagastab `CreateTaskResult` alles pärast ülesande püsivalt loomist | **MUST NOT** | SQLite'i lisamistoiming kinnitatakse enne tunnuse tagastamist. | [Ülesande loomine][spec-creation] |
| Kliendid järgivad väärtust `pollIntervalMs`, mis võib ülesande ajal muutuda | **SHOULD**, **MAY** | `TaskClient.wait` kasutab uusimat intervalli: töötamise ajal 250 ms, sisendi ootamise ajal 1000 ms. | [Ülesande küsitlemine][spec-polling] |
| Kliendid salvestavad ülesannete ID-d, et küsitlemist saaks pärast taaskäivitamist jätkata | **SHOULD** | `save_handle` ja `load_handle` | [Ülesande küsitlemine][spec-polling] |
| jaoks `input_required`, `inputRequests` sisaldab kõiki pooleliolevaid päringuid | **MUST** | `tasks/get` tagastab `approval-1` kuni sellele vastatakse. | [Ülesande küsitlemine][spec-polling] |
| Kliendid käsitlevad iga `inputRequests` kirjet samaväärselt vastava eraldiseisva päringuga | **MUST** | Vaikimisi vastamispoliitika `decline_all`, keeldub kõigest, mida inimene pole üle vaadanud. | [Ülesande uuendamise päringud][spec-update] |
| Iga `inputRequests` võti on ülesande eluea jooksul kordumatu | **MUST** | `approval-1` väljastatakse üks kord. Klient vastab igale võtmele üks kord. | [Ülesande uuendamise päringud][spec-update] |
| Server kinnitab `tasks/update` tühja tulemusega ja eirab võtmeid, mis pole ootel | **PEAB**, **PEAKS** | Tundmatud ja korduvad võtmed kinnitatakse, kuid neil pole mõju. | [Ülesande uuendamise päringud][spec-update] |
| Tühistamiseks kasutatakse `tasks/cancel`, mitte kunagi `notifications/cancelled` | **EI TOHI** | `TaskClient.cancel` | [Ülesande tühistamine][spec-cancel] |
| Pärast tühistamise kinnitust võib olek jääda `working` ja võib lõppeda muus olekus kui `cancelled` | **VÕIB** | Töötav ülesanne peatub järgmises etapis. Lõpetatud ülesanne jääb `completed`. | [Ülesande tühistamine][spec-cancel] |
| `failed` ei kasutata kunagi tööriista tulemuse puhul, millel on `isError: true`. Ebaõnnestunud ülesanne sisaldab `error`ja peaks sisaldama `statusMessage` | **EI TOHI**, **PEAB**, **PEAKS** | Tagasilükatud heakskiit on `completed` koos `isError`. Renderdaja tõrge on `failed` koos `-32603`. | [Ülesande käivitamise vead][spec-exec-errors] |
| Streamable HTTP korral määrab klient `Mcp-Name` väärtuseks `params.taskId` jaoks `tasks/get`, `tasks/update`, ja `tasks/cancel` | **PEAB** | Päringu mudelid määravad `name_param = "taskId"`, seega täidab SDK päise ise. | [Marsruutimise päised][spec-routing] |
| Vigane või tundmatu `taskId` tagastab `-32602` | **PEAB** jaoks `tasks/get`, **PEAKS** uuendamise ja tühistamise jaoks | Kõik kolm meetodit tagastavad `-32602` "Ülesande hankimine ebaõnnestus: ülesannet ei leitud". | [Protokolli vead][spec-protocol-errors] |
| Klient, kes pole laiendust deklareerinud, kuid saadab `tasks/get`, `tasks/update`või `tasks/cancel` saab `-32021` | **PEAB** | `_load` väljakutseid SDK `require_client_extension`. | [Protokolli vead][spec-protocol-errors] |
| Ülesande ID-d sisaldavad piisavalt entroopiat, et kolmas osapool neid ära arvata ei saaks | **PEAB** | `secrets.token_urlsafe(32)` | [Turvalisusega seotud kaalutlused][spec-security] |
| Server autentib ja autoriseerib iga ülesandepäringu | **PEAB** | Iga ülesanne salvestatakse koos selle omanikuga ja laaditakse ainult selle omaniku jaoks. | [Turvalisusega seotud kaalutlused][spec-security] |
| Pärast TTL-i möödumist võib server märkida ülesande `failed` ja selle kustutada | **VÕIB** | Labor kustutab aegunud ülesande ja tagastab `-32602` "Ülesanne on aegunud". | [Ülesande küsitlemine][spec-polling] |
| HTTP korral lükkab server tagasi `Mcp-Name` päise, mis ei ühti päringu sisuga, HTTP 400 veaga, ja `-32020` | **PEAB** (tuuma) | `check_routing_header` | [Streamable HTTP serveri valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praktiline töö laboris

Need valikud pole spetsifikatsiooni nõuded. Need on inseneritavad, mis
muudavad labori turvalisemaks või hõlpsamini järgitavaks.

- **Sama viga teise helistaja ülesande puhul.** Spetsifikatsioon nõuab
  iga ülesandepäringu puhul autoriseerimise kontrollimist, kuid ei määra viga
  vale helistaja jaoks. Labor tagastab sama `-32602` "Ülesannet ei leitud" vea nagu
  puuduva ülesande korral, nii et helistaja ei saa teada, kas kellegi teise ülesanne
  on olemas.
- **Viivituse suurendamine koos juhusliku kõikumisega.** Kui server soovitab intervalli, siis klient
  ootab selle aja ning lisaks kuni 10% juhuslikku kõikumist, mis hajutab paljude
  klientide päringuid. Kui soovitust pole, suurendab klient viivituse 1 sekundilt kuni 30
  sekundini.
- **`Mcp-Name` valideerimine meetoditele `tasks/*`.** Tuuma päiste tabel loetleb
  `Mcp-Name` ainult `tools/call`, `resources/read`jaoks, `prompts/get`jaoks ning
  SDK kontrollib ainult neid meetodeid. Kuna ülesannete spetsifikatsioon nõuab klientidelt
  saatmist `Mcp-Name` marsruutimiseks, rakendab labor tuuma serveri valideerimise
  reeglit ka `tasks/*` jaoks, et ruuter ja server ei oleks kunagi eri meelt selle suhtes,
  millise ülesandega päring seotud on.
- **Laisa töötleja.** Simuleeritud aruanne edeneb iga kord ühe etapi võrra, kui
  ülesanne laaditakse, lähtudes kellast. Nii jäävad testid deterministlikuks.
  Päris server käivitab töö taustal või järjekorras.
- **SQLite'i salvestus.** SQLite'ist piisab tõendamaks, et ülesanne jääb alles ka pärast
  taaskäivitamist. Mitme serveri eksemplariga juurutus vajab jagatud salvestusruumi
  või marsruutimist `Mcp-Name` selle eksemplarini, kus ülesannet hoitakse.
- **Kohalik isikukasutaja stdio korral.** Stdio puhul autentimist pole, seega kuulub iga
  stdio ülesanne kohalikule kasutajale. HTTP korral kuuluvad ülesanded
  autenditud helistajale.
- **Fikseeritud demotõendid.** HTTP-testid aktsepteerivad `alice-token` ja
  `bob-token`. Päris server kontrollib autoriseerimisserveri
  väljastatud tõendeid.

> [!WARNING]
> Ülesande ID ei tõenda, et helistajal on õigus ülesannet näha. Spetsifikatsioon
> lubab serveril käsitada ülesande ID-sid enda salvestatud oleku kandjatõenditena, kuid
> nõuab siiski iga ülesandepäringu puhul autentimise ja autoriseerimise kontrolli.
> Seo iga ülesanne selle loonud helistajaga.

## Serveri mõistmine

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) määratleb ühe laiendusklassi.
`intercept_tool_call` käivitub enne SDK tavapärast tööriistakäsitlust, nii et see saab
valida tulemuse kuju:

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

`methods()` registreerib `tasks/get`, `tasks/update`, ja `tasks/cancel` objektidena
`MethodBinding` mida SDK teenindab ainult protokolliversiooniga
2026-07-28. Iga ülesandemeetod laadib ülesande samal viisil ja järgmises järjekorras:

1. Kontrolli, et `Mcp-Name` vastab `params.taskId` HTTP korral.
2. Kontrolli, et see päring deklareeris laienduse.
3. Laadi ülesanne ainult selle omanikule kuuluva kasutaja jaoks.
4. Kustuta ülesanne ja tagasta viga, kui selle TTL on möödunud.
5. Edenda simuleeritud tööd praeguse ajani.

`tasks/cancel` salvestab ainult kavatsuse. Töötav ülesanne peatub järgmise
etapi piiril. Sisendit ootaval ülesandel pole töös olevat tegevust, seega tühistatakse see
kohe. Juba lõppenud ülesanne säilitab oma lõppoleku.

Labor ei rakenda `tasks/result` ega `tasks/list`. Need kuuluvad
vanemasse eksperimentaalsesse ülesannete API-sse ja neid laienduses pole.

## Kliendi mõistmine

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) annab ülesande kasutamiseks kaks võimalust.

- **Läbipaistev.** `TasksClientExtension` deklareerib laienduse ja käsitleb
  tulemusi koos `resultType: "task"`. `Client.call_tool` ning küsitleb seejärel ülesannet
  sinu eest ja tagastab lõpliku `CallToolResult`, nii et sinu kood näeb välja samasugune
  nagu ülesannet mittekasutanud väljakutse.
- **Selgesõnaline.** `session.call_tool(..., allow_claimed=True)` tagastab toore
  käepideme. Salvesta see ja anna hiljem edasi funktsioonile `TaskClient.wait`, mis küsitleb, vastab
  igale sisendpäringule ühe korra ja tagastab lõppoleku.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` teisendab terminalse ülesande selliseks, nagu `tools/call` oleks
tagastanud. See tekitab vea `MCPError` jaoks `failed` ning `TaskCancelledError` jaoks
`cancelled`.

> [!NOTE]
> Demo kiidab sisendpäringu automaatselt heaks, et seda saaks käivitada ilma
> sinuta. Päris hostis näita päringut inimesele, nagu teeksid ka
> otsese `elicitation/create` päringu puhul. Ülesanne pole suurema usaldustasemega kanal.

## Käitumise kontrollimine

Käivita [`solution/python`](solution/python/README.md)21 testi failis
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Enamik teste kontrollib ka negatiivset juhtumit, nii et need ebaõnnestuvad õigel põhjusel, kui
käitumine muutub valeks.

| Test | Mida see tõestab |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Ilma lubamiseta tagastab väljakutse täieliku tulemuse ja ülesannete salvesti jääb tühjaks. Sama lubamisega väljakutse loob ühe ülesande. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, ning `tasks/cancel` deklareerimata kliendilt tagastavad `-32021` ja nimetavad laienduse. Tagasilükatud tühistamine ei avalda mõju. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Väljakutse, mida ei saa ilma ülesandeta käivitada, lükatakse tagasi ja ülesannet ei looda. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` reklaamib laiendust versiooniga 2026-07-28. Prefiksita identifikaator lükatakse tagasi. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Lubamise andnud klient saab funktsioonilt kohe tulemuse `word_count` ja funktsioonilt ülesande `generate_report`. Vigased argumendid tagastavad tööriista vea, mitte ülesande. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` tagastab ülesande lõpliku tulemuse. |
| `test_task_survives_client_and_server_restart` | Uus server ja uus klient jätkavad samas SQLite'i failis salvestatud käepidet kuni lõpuni. Salvestatud käepide ei sisalda omanikku. Tühi salvesti tagastab "Ülesannet ei leitud". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Kui juhuslik kõikumine on välja lülitatud ja kasutatakse võltskella, ootab klient täpselt soovitatud intervallid (250 ms ja sisendi ootamise ajal 1000 ms). Iga `tasks/*` päring sisaldab päises oma ülesande ID-d `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praktika: juhuslik kõikumine lisab ainult aega ja jääb alla 10%. Ilma soovituseta kahekordistub viivitus kuni 30 sekundini. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Vale või puuduv `Mcp-Name` tagastab HTTP 400 ja `-32020`. Õige päisega päring tagastab ülesande. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` vastab `approval-1`ning ülesanne jätkub ja jõuab lõpule. Tundmatuid ja korduvaid võtmeid eiratakse. |
| `test_declined_input_completes_with_tool_error_not_failed` | Tagasilükatud heakskiit lõpeb olekus `completed` koos `isError: true`mitte olekus `failed`. |
| `test_completed_task_carries_the_tool_result` | Lõpetatud ülesanne sisaldab tööriista tulemust. Töötaval ülesandel pole tulemust veel. |
| `test_failed_task_carries_the_json_rpc_error` | Ebaõnnestunud ülesanne sisaldab `-32603` ja olekuteadet. `final_result` tekitab selle vea. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Pärast tühistamise kinnitust on ülesanne endiselt `working`. See on `cancelled` alles pärast järgmist etappi. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Lõpetatud ülesande tühistamisel jääb see olekusse `completed`. Sisendit ootav ülesanne tühistatakse kohe. |
| `test_different_principal_is_denied_the_handle` | Teine helistaja, kellel on õige ülesande ID, saab kõigilt kolmelt ülesandemeetodilt vastuse "Ülesannet ei leitud". Omaniku ülesanne jõuab siiski lõpule. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Tundmatud ja aegunud ülesande ID-d tagastavad `-32602`, ja aegunud ülesanne kustutatakse. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Salvestatud päringujälg saatis iga päringuga versiooni 2026-07-28. Alandatud versioon või puuduv `Mcp-Name` tuvastatakse. |
| `test_fresh_capture_matches_the_committed_trace` | Värske salvestus vastab salvestatud päringujäljele. |
| `test_documented_client_resumes_in_new_processes` | `client.py` käivitub päris alamprotsessides, prindib eespool näidatud aruande ja eemaldab oma olekukataloogi. |

## Tõrkeotsing

| Sümptom | Põhjus ja lahendus |
| --- | --- |
| `-32021` "Klient ei deklareerinud nõutavat laiendust" | Päringus polnud deklareeritud `io.modelcontextprotocol/tasks`. Edasta `extensions=[TasksClientExtension()]` funktsioonile `Client`. Deklaratsioon kehtib päringupõhiselt, seega peab iga ülesandepäring selle sisaldama. |
| `-32602` "Ülesande hankimine ebaõnnestus: ülesannet ei leitud" | ID on vale, ülesanne kuulub teisele helistajale või server käivitati teise `--db` failiga. |
| `-32602` "Ülesande hankimine ebaõnnestus: ülesanne on aegunud" | Ülesande 15-minutiline TTL sai läbi. Alusta uut ülesannet. |
| HTTP 400 veaga ja päisega `-32020` | `Mcp-Name` ei ühti `params.taskId`. Saada ülesandepäringu mudelid failist `client.py`, mis määravad päise sinu eest. |
| `UnexpectedClaimedResult` | Kutsusid välja `session.call_tool` ülesande tulemusega, millel puudub `allow_claimed=True`. Kasuta `Client.call_tool`, või edasta `allow_claimed=True` ja töötle käepidet ise. |
| `test_fresh_capture_matches_the_committed_trace` ebaõnnestub pärast SDK uuendamist | Jälg salvestab SDK kliendi nime ja versiooni. Genereeri see uuesti käsuga `python -W error wire_trace.py` ja vaata muudatused üle. |

## Mida see asendab

2025-11-25 spetsifikatsioonis oli eksperimentaalne
[ülesannete utiliit](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
põhiprotokollis. See kasutas `task` päringu parameetrit ja blokeerivat
`tasks/result` meetodit ning `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) viis
ülesanded sellesse laiendusse ja muutis kujundust:

- Server otsustab iga päringu puhul, kas tagastada ülesanne. Klient üksnes
  annab teada, et suudab seda käsitleda.
- `tasks/get` tagastab lõpptulemuse otse, seega pole `tasks/result`.
- Puudub `tasks/list`, mistõttu üks kutsuja ei saa teise kutsuja
  ülesandeid avastada.
- Poolelioleva ülesande sisend kasutab `inputRequests` ja `tasks/update`, samu kujusid
  nagu mitme edasi-tagasi päringuga päringud.

Laiendus ei ühildu eksperimentaalse versiooniga traaditasemel. Ära
kopeeri vanemaid `tasks/result` ega `tasks/list` näiteid praegusesse
teostusse. Selle labori server vastab mõlema meetodi korral `-32601` meetodit
ei leitud.

See labor on praktiline jätk ülesannete lõigule dokumendis
[protokolli täpsemad funktsioonid](../mcp-protocol-features/README.md#logging-and-extensions),
mis teadlikult ülesandeid ei reklaami. Teiste beetalaienduste kohta vaata
[beetalaienduste ülevaadet](../mcp-beta-extensions/README.md).

## Piirangud

Neid osi ei katsetatud. Käsitle neid kui **KONTROLLIMATA**.

- Muud keeled. Siin on dokumenteeritud ainult Pythoni lahendus.
- Päris OAuth, TLS ja võrgukuulajad. HTTP-testid kasutavad mälusisest
  ASGI-transporti ja fikseeritud demo-tõendeid.
- `notifications/tasks` üle `subscriptions/listen`. Server **VÕIB** edastada
  ülesande oleku sel viisil, kuid selles laboris kasutatakse ainult küsitlemist.
- Serveripoolne päringukiiruse piiramine klientidele, kes küsitlevad sagedamini kui
  `pollIntervalMs`.
- Mitme serveri eksemplari vahel suunamine `Mcp-Name` alusel.
- Päringud `-32601` vastused päringutele `tasks/result` ja `tasks/list` kontrolliti
  käsitsi päringuga, mitte testiga.

## Allikate päritolu

- [Ülesannete laienduse ülevaade](https://modelcontextprotocol.io/extensions/tasks/overview)
  ja [laienduste ülevaade,](https://modelcontextprotocol.io/extensions/overview),
  mis määratleb beetastaatuse. Etapid on määratletud dokumendis
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- ülesannete spetsifikatsioon ja skeem, mis on seotud `modelcontextprotocol/ext-tasks`
  versiooniga `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ning
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: ülesannete laiendus](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ja [SEP-2133: laiendused](https://modelcontextprotocol.io/seps/2133-extensions).
- Core'i 2026-07-28 lehed:
  [laienduse läbirääkimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [veakoodid](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ja [Streamable HTTP serveri valideerimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (paigaldatud wheel-paketi): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` käsitlemine),
  `mcp/server/request_state.py` (`authenticated_principal`), ning
  `mcp_types/_types.py` (ainult 2025-11-25 spetsifikatsioonis esinevad ülesandetüübid).

Tagasi [mooduli õpiteele](../README.md#lessons-and-sample-projects).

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
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
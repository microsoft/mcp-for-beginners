# Tasks plėtinys: grąžinkite užduotį, o ne pažadą

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kai kurių įrankių iškvietimų klientas neturėtų laukti iki pabaigos. Naudodamas Tasks
plėtinį, serveris gali atsakyti `tools/call` užduoties nuoroda, o ne
rezultatu. Klientas išsaugo šią nuorodą, atsijungia ir vėliau vėl pateikia užklausą.
Jis gali pateikti užklausą net ir paleidęs iš naujo.

Įsivaizduokite užduotį kaip rūbinės žetoną. Atiduodate paltą ir gaunate
žetoną, užuot laukę prie langelio. Galite išeiti, grįžti turėdami tik
žetoną ir paklausti, ar paltas jau paruoštas. Tačiau žetonas neįrodo, kad
paltas priklauso jums, todėl darbuotojas vis tiek patikrina, kas esate.

> [!IMPORTANT]
> Tasks yra oficialus MCP **plėtinys**, ir nepriklauso pagrindiniam protokolui. Plėtinių
> [apžvalgoje](https://modelcontextprotocol.io/extensions/overview)
> jis nurodytas kaip **beta versija**, pakeliui į pagrindinį protokolą (patikrinta 2026-12-04; puslapyje
> nenurodyta, kada pasiekiamas šis etapas). Klientai ir serveriai jį naudoja tik
> susiderinę dėl jo. Python SDK 2.3.0 neturi integruoto Tasks palaikymo.
> Jame yra tik senesni eksperimentiniai 2025-11-25 užduočių tipai. Šioje praktinėje užduotyje
> plėtinio laidų protokolo sutartis įgyvendinama tiesiogiai, naudojant SDK plėtinių
> kablius: `Extension` ir `MethodBinding` serveryje, o `ClientExtension`
> ir `ResultClaim` kliente.

## Mokymosi tikslai

- Pasirinktinai įjungti `io.modelcontextprotocol/tasks` kiekvienai užklausai ir parodyti, kad
  serveris niekada nenaudoja Tasks klientui, kuris jo neįjungė.
- Apdoroti abiejų formų vieno įrankio rezultatus: iškart pateikiamą `CallToolResult` rezultatą ir
  užduotį `CreateTaskResult` su `resultType: "task"`.
- Išsaugoti užduoties nuorodą, iš naujo paleisti klientą ir serverį, tada apklausti tą pačią
  nuorodą, kol užduotis bus baigta, naudojant `tasks/get`.
- Laikytis serverio siūlomo `pollIntervalMs`intervalo, o jei serveris jo nenurodo, taikyti didėjantį laukimo intervalą
  su atsitiktine paklaida.
- Atsakyti į užduoties vykdymo metu pateiktą įvesties užklausą, naudojant `tasks/update`.
- Perskaityti galutinius rezultatus ir klaidas, o `tasks/cancel` laikyti užklausos
  dalis, o ne garantija.
- Neleisti kitam iškvietėjui naudoti užduoties nuorodos.
- Taikyti bendrąsias plėtinių derinimo taisykles iš SEP-2133 bet kuriam
  plėtiniui, ne tik Tasks.

## Būtinos žinios

Užbaikite pamokas apie [būsenos neturinčias užklausas](../../03-GettingStarted/17-stateless-core/README.md),
[kelis užklausos ir atsakymo ciklus](../../03-GettingStarted/18-multi-round-trip/README.md),
ir [pažangias protokolo funkcijas](../mcp-protocol-features/README.md). Pamokoje apie
kelis užklausos ir atsakymo ciklus aiškinami `inputRequests` ir `inputResponses`, kuriuos
pakartotinai naudoja Tasks.

| Kalba | Aplinka | Fiksuota SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |

Nereikia debesijos išteklių ar modelio prieigos duomenų. Demonstracijoje naudojamas
stdio transportas. Testai taip pat paleidžia serverį per Streamable HTTP, atmintyje,
su dviem demonstraciniais iškvietėjais. Skirkite maždaug 60–75 minutes.

## Kada naudoti užduotį

Kelios MCP funkcijos skirtos atvejams, kai „tai užtrunka“. Jos atsako į skirtingus
klausimus.

| Mechanizmas | Kokį klausimą jis atsako | Kiek laiko galioja |
| --- | --- | --- |
| Eigos pranešimai | „Kaip sekasi vykdyti šią užklausą?“ | Tik kol atidarytas užklausos atsakymo srautas. Žr. [pažangias protokolo funkcijas](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Prenumeratos | „Praneškite, kai pasikeis katalogas.“ | Tik kol atidarytas `subscriptions/listen` srautas. Žr. [prenumeratas](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | „Paklausiu vėliau.“ | Serveris saugo užduoties būseną, todėl ji išlieka atsijungus, kol baigiasi jos TTL. |
| Idempotentiškumo raktas arba operacijos raktas | „Ar tai jau atlikote?“ | Tiek, kiek jį saugo jūsų programa. Tai programos projektavimo sprendimas, o ne MCP funkcija. |

Idempotentiškumo raktas neleidžia pakartotinai išsiųstam iškvietimui dar kartą atlikti šalutinio poveikio. Įrankio grąžintas
tekstu pateiktas darbo ID tėra įprasto rezultato turinys. Abiem
atvejais bendrosios paskirties MCP klientas negali apklausti, kuo viskas baigėsi, o serveris niekada
negrąžina `resultType: "task"`. Naudojant Tasks, pačiame protokole apibrėžiamas
nuorodos formatas, apklausos metodas, apsikeitimas įvestimi ir galutinės būsenos, todėl
bet kuris šį plėtinį palaikantis klientas gali sekti užduoties eigą.

## Derinti plėtinį

Visiems plėtiniams taikomos tos pačios taisyklės. Puslapyje apie
[versijų valdymą](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
rašoma:

- Plėtinių identifikatoriai **PRIVALO** atitikti `_meta` raktų vardų suteikimo taisykles ir turėti
  privalomą prefiksą. Toks identifikatorius kaip `tasks` pats savaime negalioja.
- Jei viena šalis palaiko plėtinį, o kita – ne, jį palaikanti
  šalis **PRIVALO** grįžti prie pagrindinio protokolo veikimo arba atmesti
  užklausą pateikdama atitinkamą klaidą.
- Plėtiniams **REKOMENDUOJAMA** aprašyti numatytą atsarginį veikimo būdą.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) papildo, kad
tiekėjo prefiksas **REKOMENDUOJAMA** būtų atvirkštinis domeno vardas, pavyzdžiui,
`io.modelcontextprotocol` arba `com.example`. Oficialiuose plėtiniuose naudojamas prefiksas
`io.modelcontextprotocol` .

2026-07-28 versijoje suderinimo procedūros nėra, todėl dėl plėtinio susitariama kiekvienoje užklausoje.
Klientas užklausoje nurodo plėtinį `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Serveris tą patį identifikatorių nurodo lauke `capabilities.extensions` savo
rezultate `server/discover` . Reikšmė `{}` reiškia „palaikoma, nustatymų nėra“.

Šioje praktinėje užduotyje atsarginis veikimas aprašomas taip:

| Klientas nenurodo Tasks ir iškviečia... | Serveris... | Priežastis |
| --- | --- | --- |
| `generate_report` | Ataskaita vykdoma sinchroniškai ir grąžinamas įprastas užbaigtas rezultatas. | Grįžus prie pagrindinio protokolo veikimo serveris prisitaiko prie kliento galimybių. |
| `generate_report` su `require_approval: true` | Grąžina klaidą `-32021` su `data.requiredCapabilities.extensions`. | Norint patvirtinimo vykdymo metu, būtina užduotis, todėl serveris privalo atmesti užklausą. |
| `tasks/get`, `tasks/update`, arba `tasks/cancel` | Grąžina klaidą `-32021`. | Tasks specifikacija to reikalauja, jei klientas nenurodė plėtinio. |

SDK taip pat užtikrina prefikso taisyklės laikymąsi. Apibrėžus `Extension` poklasį, kurio
identifikatorius neturi prefikso, gaunama `TypeError` vos Python nuskaito
klasę.

## Kaip veikia užduotis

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

Užduotis visada būna vienos iš penkių būsenų.

| Būsena | Galutinė | Kas `tasks/get` įtraukta |
| --- | --- | --- |
| `working` | Ne | `pollIntervalMs` kai serveris jį pasiūlo |
| `input_required` | Ne | `inputRequests`, kuriame laikomos visos nebaigtos užklausos |
| `completed` | Taip | `result`, pradinės užklausos rezultatas, net jei jame yra `isError: true` |
| `failed` | Taip | `error`, JSON-RPC klaida, dėl kurios užduotis baigėsi |
| `cancelled` | Taip | Nieko papildomo |

## Atlikite praktinę užduotį

Paruoškite [Python sprendimą](solution/python/README.md), tada paleiskite tai iš
`solution/python`:

```powershell
python -W error client.py
```

Klientas per stdio paleidžia tris atskirus serverio procesus. Visi trys naudoja
tą patį SQLite failą. Pamatysite maždaug tokį išvesties pavyzdį:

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

| Išvestis | Ką tai rodo |
| --- | --- |
| `protocolVersion` | Klientas ir serveris naudojo 2026-07-28 versiją. |
| `withoutExtension` | Neįjungus plėtinio, tas pats įrankis grąžino įprastą rezultatą. Užduotis nebuvo sukurta. |
| `approvalWithoutExtension` | Iškvietimas, kurio neįmanoma užbaigti be užduoties, buvo atmestas su klaida `-32021`. |
| `handle` | Įjungus plėtinį, serveris grąžino užduoties nuorodą. Klientas ją išsaugojo ir atsijungė. |
| `input requested` | Naujas klientas, prisijungęs prie naujo serverio proceso, apklausė išsaugotą nuorodą ir sužinojo, kad užduočiai reikia patvirtinimo. |
| `resumed` | Patvirtinus užduotis buvo baigta ir grąžino tą patį ataskaitos tekstą. |

### Peržiūrėkite protokolo seką

Streamable HTTP vykdymo sekos pavyzdys išsaugotas faile
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Jame pateikiami aštuoni apsikeitimai: `server/discover`, `tools/call` užklausos, kuri grąžina
užduotį, keturios `tasks/get` apklausos, `tasks/update`ir galutinis `tasks/get`.
Kiekvienoje užklausoje yra `io.modelcontextprotocol/protocolVersion: 2026-07-28`
lauke `_meta`. Užduočių ID pakeisti į `<taskId>`. Štai apklausos pavyzdys, kuriame nustatoma, kad
užduotis laukia įvesties:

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

Šiame fragmente praleisti keli laukai, pavyzdžiui, `createdAt`, `ttlMs`, patikslinimo
ID `requestedSchema`ir serverio `_meta`. Atkreipkite dėmesį, kad
`tasks/get` rezultate naudojama `resultType: "complete"`. Tik `CreateTaskResult`
iš `tools/call` naudoja `"task"`.

Norėdami patikrinti į sekimo failą įrašytą seką, paleiskite `python -W error wire_trace.py --check`
iš `solution/python`.

## Žinokite taisykles

Šios taisyklės pateiktos
[Tasks specifikacijoje](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, nebent lentelėje nurodyta kitaip. Raktiniai žodžiai tiksliai atitinka specifikaciją.

| Taisyklė | Raktinis žodis | Kur tai matyti praktinėje užduotyje | Šaltinis |
| --- | --- | --- | --- |
| Serveris grąžina `CreateTaskResult` klientui, kuris šioje užklausoje nenurodė plėtinio | **PRIVALOMA NE** | `intercept_tool_call` Pirmiausia tikrinama, kokius plėtinius užklausoje nurodė klientas. | [Galimybių derinimas][spec-negotiation] |
| Serveris grąžina `CreateTaskResult` savo nuožiūra, kiekvienai užklausai atskirai | **GALI** | `word_count` visada atsako iškart. `generate_report` grąžina užduotį. | [Galimybių derinimas][spec-negotiation] |
| Plėtinį nurodęs klientas pasirengęs apdoroti ir `CallToolResult` arba `CreateTaskResult` | **PRIVALO** | `TasksClientExtension` teigia `resultType: "task"`. | [Galimybių derinimas][spec-negotiation] |
| Serveris, negalintis aptarnauti užduoties nenurodžiusio kliento be užduoties, grąžina `-32021` ir įvardija plėtinį | **PRIVALO** | `require_approval` jo neįjungus | [Galimybių derinimas][spec-negotiation] |
| `resultType` yra `"task"` lauke `CreateTaskResult` ir niekada neįtraukiama į jokį kitą rezultatą | **PRIVALO**, **PRIVALOMA NE** | Nuorodose naudojamas `"task"`. `tasks/*` rezultatuose naudojama `"complete"`. | [Polimorfiniai rezultatai][spec-polymorphic] |
| Serveris grąžina `CreateTaskResult` tik tada, kai užduotis patikimai sukurta | **PRIVALOMA NE** | SQLite įrašas patvirtinamas prieš grąžinant nuorodą. | [Užduoties kūrimas][spec-creation] |
| Klientai laikosi `pollIntervalMs`, kuris užduoties vykdymo metu gali keistis | **REKOMENDUOJAMA**, **GALI** | `TaskClient.wait` naudojamas naujausias intervalas: 250 ms vykdant užduotį, 1000 ms laukiant įvesties. | [Užduoties apklausa][spec-polling] |
| Klientai išsaugo užduočių ID, kad po paleidimo iš naujo galėtų tęsti apklausą | **REKOMENDUOJAMA** | `save_handle` ir `load_handle` | [Užduoties apklausa][spec-polling] |
| Kiekviename `input_required`, `inputRequests` laikomos visos nebaigtos užklausos | **PRIVALO** | `tasks/get` grąžina `approval-1` iki atsakymo į ją. | [Užduoties apklausa][spec-polling] |
| Klientai kiekvieną `inputRequests` įrašą traktuoja taip pat, kaip atitinkamą atskirą užklausą | **PRIVALO** | Numatytoji atsakymo politika `decline_all`, atmeta viską, ko žmogus neperžiūrėjo. | [Užduoties atnaujinimo užklausos][spec-update] |
| Kiekvienas `inputRequests` raktas per visą užduoties gyvavimo laiką yra unikalus | **PRIVALO** | `approval-1` sukuriamas tik kartą. Klientas į kiekvieną raktą atsako tik kartą. | [Užduoties atnaujinimo užklausos][spec-update] |
| Serveris patvirtina `tasks/update` tuščiu rezultatu ir ignoruoja raktus, kurie nėra laukiantys | **MUST**, **SHOULD** | Nežinomi ir pasikartojantys raktai patvirtinami, bet neturi jokio poveikio. | [Užduoties atnaujinimo užklausos][spec-update] |
| Atšaukimui naudojamas `tasks/cancel`, niekada ne `notifications/cancelled` | **MUST NOT** | `TaskClient.cancel` | [Užduoties atšaukimas][spec-cancel] |
| Po atšaukimo patvirtinimo būsena gali likti `working` ir gali baigtis kita būsena nei `cancelled` | **MAY** | Vykdoma užduotis sustoja atlikusi kitą žingsnį. Užbaigta užduotis lieka `completed`. | [Užduoties atšaukimas][spec-cancel] |
| `failed` niekada nenaudojama įrankio rezultatui su `isError: true`. Nepavykusios užduoties būsenoje yra `error`, taip pat turėtų būti `statusMessage` | **MUST NOT**, **MUST**, **SHOULD** | Atmestas patvirtinimas yra `completed` su `isError`. Atvaizdavimo programos klaida yra `failed` su `-32603`. | [Užduoties vykdymo klaidos][spec-exec-errors] |
| Naudojant Streamable HTTP, klientas nustato `Mcp-Name` į `params.taskId` skirta `tasks/get`, `tasks/update`, o `tasks/cancel` | **MUST** | Užklausų modeliuose nustatoma `name_param = "taskId"`, todėl SDK užpildo antraštę. | [Maršrutizavimo antraštės][spec-routing] |
| Netinkamas arba nežinomas `taskId` grąžina `-32602` | **MUST** skirta `tasks/get`, **SHOULD** atnaujinimui ir atšaukimui | Visi trys metodai grąžina `-32602` „Nepavyko gauti užduoties: užduotis nerasta“. | [Protokolo klaidos][spec-protocol-errors] |
| Klientas, nedeklaravęs plėtinio, kuris siunčia `tasks/get`, `tasks/update`arba `tasks/cancel` gauna `-32021` | **MUST** | `_load` iškviečia SDK `require_client_extension`. | [Protokolo klaidos][spec-protocol-errors] |
| Užduočių ID turi pakankamai entropijos, kad trečiajai šaliai būtų neįmanoma jų atspėti | **MUST** | `secrets.token_urlsafe(32)` | [Saugumo aspektai][spec-security] |
| Serveris autentifikuoja ir autorizuoja kiekvieną užduoties užklausą | **MUST** | Kiekviena užduotis saugoma kartu su jos savininku ir įkeliama tik tam savininkui. | [Saugumo aspektai][spec-security] |
| Pasibaigus TTL, serveris gali pažymėti užduotį kaip `failed` ir ją ištrinti | **MAY** | Laboratorinio darbo pavyzdyje ištrinama pasibaigusio galiojimo užduotis ir grąžinama `-32602` „Užduoties galiojimo laikas baigėsi“. | [Užduočių apklausa][spec-polling] |
| Naudojant HTTP, serveris atmeta `Mcp-Name` antraštę, kuri neatitinka užklausos turinio, ir grąžina HTTP 400 su `-32020` | **MUST** (pagrindinės dalies) | `check_routing_header` | [Streamable HTTP serverio patvirtinimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Praktika šiame laboratoriniame darbe

Šie pasirinkimai nėra specifikacijos reikalavimai. Tai inžinerinė praktika, kuri
padaro laboratorinį darbą saugesnį arba lengviau suprantamą.

- **Ta pati klaida kito skambintojo užduočiai.** Specifikacija reikalauja
  kiekvienos užduoties užklausos autorizavimo patikros, bet nenurodo klaidos, kurią reikėtų grąžinti
  netinkamam skambintojui. Laboratorinio darbo pavyzdyje grąžinama ta pati `-32602` „Užduotis nerasta“ klaida kaip ir
  nerastos užduoties atveju, todėl skambintojas negali sužinoti, ar kieno nors kito užduotis
  egzistuoja.
- **Eksponentinis delsos didinimas su atsitiktine paklaida.** Kai serveris nurodo intervalą, klientas
  laukia nurodytą laiką ir dar iki 10 % atsitiktinės paklaidos, kad daugelio
  klientų užklausos pasiskirstytų laike. Jei intervalas nenurodytas, delsa didinama nuo 1 sekundės iki daugiausia 30
  sekundžių.
- **`Mcp-Name` patvirtinimas `tasks/*`.** Pagrindinės dalies antraščių lentelėje nurodyta
  `Mcp-Name` tik metodams `tools/call`, `resources/read`, ir `prompts/get`, o
  SDK tikrina tik tuos metodus. Kadangi užduočių specifikacija reikalauja, kad klientai
  siųstų `Mcp-Name` maršrutizavimui, laboratoriniame darbe pagrindinės dalies serverio patvirtinimo
  taisyklė taikoma `tasks/*` ir, kad maršrutizatorius ir serveris niekada nesutartų skirtingai dėl to,
  kurios užduoties užklausa skirta.
- **Tingusis vykdytojas.** Imituojama ataskaita kiekvieną kartą atnaujinama vienu žingsniu, kai
  užduotis įkeliama, atsižvelgiant į laikrodį. Taip testai išlieka deterministiniai.
  Tikrame serveryje darbas vykdomas fone arba eilėje.
- **SQLite saugykla.** SQLite pakanka įrodyti, kad užduotis išlieka po serverio
  paleidimo iš naujo. Diegimui su keliais serverio egzemplioriais reikia bendros saugyklos
  arba maršrutizavimo pagal `Mcp-Name` į egzempliorių, kuriame saugoma užduotis.
- **Vietinis naudotojas naudojant stdio.** stdio neturi autentifikavimo, todėl kiekviena
  stdio užduotis priklauso vietiniam naudotojui. Naudojant HTTP, užduotys priklauso
  autentifikuotam skambintojui.
- **Fiksuoti demonstraciniai prieigos raktai.** HTTP testai priima `alice-token` ir
  `bob-token`. Tikras serveris patikrina prieigos raktus, kuriuos
  išduoda autorizavimo serveris.

> [!WARNING]
> Užduoties ID neįrodo, kad skambintojui leidžiama matyti užduotį. Specifikacija
> leidžia serveriui laikyti užduočių ID prieigos raktais į savo saugomą būseną, tačiau
> vis tiek reikalaujama autentifikavimo ir autorizavimo patikros kiekvienai užduoties
> užklausai. Susiekite kiekvieną užduotį su ją sukūrusiu skambintoju.

## Susipažinkite su serveriu

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) apibrėžia vieną plėtinio klasę.
`intercept_tool_call` vykdoma prieš įprastą SDK įrankių apdorojimą, todėl gali
parinkti rezultato formą:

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

`methods()` užregistruoja `tasks/get`, `tasks/update`, o `tasks/cancel` kaip
`MethodBinding` objektus, kuriuos SDK teikia tik naudojant protokolo versiją
2026-07-28. Visi užduočių metodai įkelia užduotį vienoda tvarka:

1. Patikrinkite, ar `Mcp-Name` atitinka `params.taskId` naudojant HTTP.
2. Patikrinkite, ar ši užklausa deklaravo plėtinį.
3. Įkelkite užduotį tik ją turinčiam skambintojui.
4. Jei baigėsi užduoties TTL, ją ištrinkite ir grąžinkite klaidą.
5. Atnaujinkite imituojamą darbą iki dabartinio laiko.

`tasks/cancel` tik užregistruoja ketinimą. Vykdoma užduotis sustoja pasiekusi kitą
žingsnio ribą. Laukianti įvesties užduotis neturi vykdomo darbo, todėl ji
atšaukiama iškart. Jau pasibaigusios užduoties galutinė būsena nekeičiama.

Laboratoriniame darbe neįgyvendinami `tasks/result` arba `tasks/list`. Jie priklauso
senesnei eksperimentinei užduočių API ir šiame plėtinyje jų nėra.

## Susipažinkite su klientu

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) suteikia du būdus užduočiai naudoti.

- **Skaidrusis.** `TasksClientExtension` deklaruoja plėtinį ir laukia
  rezultatų su `resultType: "task"`. `Client.call_tool` tada apklausia užduotį
  už jus ir grąžina galutinį `CallToolResult`, todėl jūsų kodas atrodo taip pat
  kaip iškvietimas, kuriame užduotis nenaudojama.
- **Aiškusis.** `session.call_tool(..., allow_claimed=True)` grąžina neapdorotą
  deskriptorių. Išsaugokite jį, o vėliau perduokite `TaskClient.wait`, kuris apklausia užduotį, vieną kartą atsako į
  kiekvieną įvesties užklausą ir grąžina galutinę būseną.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` paverčia galutinę užduoties būseną tuo, ką `tools/call` būtų grąžinęs
iškelia `MCPError` jei `failed` ir `TaskCancelledError` jei
`cancelled`.

> [!NOTE]
> Demonstracinėje versijoje įvesties užklausa patvirtinama automatiškai, kad viskas veiktų be
> jūsų įsikišimo. Tikroje prieglobos aplinkoje pateikite duomenų išgavimo užklausą asmeniui, kaip pateiktumėte ir
> tiesioginę `elicitation/create` užklausą. Užduotis nėra aukštesnio pasitikėjimo kanalas.

## Patikrinkite veikimą

Kataloge [`solution/python`](solution/python/README.md)paleiskite 21 testą iš
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Dauguma testų taip pat tikrina neigiamą atvejį, todėl, sutrikus veikimui, jie nepraeina dėl tinkamos priežasties.
veikimas sutrinka.

| Testas | Ką įrodo |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Be įjungimo iškvietimas grąžina visą rezultatą, o užduočių saugykla lieka tuščia. Tas pats iškvietimas su įjungimu sukuria vieną užduotį. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, o `tasks/cancel` kliento, kuris nedeklaravo plėtinio, užklausos grąžina `-32021` ir nurodo plėtinį. Atmestas atšaukimas neturi poveikio. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Iškvietimas, kurio negalima vykdyti be užduoties, atmetamas ir užduotis nesukuriama. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` skelbia, kad plėtinys palaikomas nuo 2026-07-28. Nepriešdėlinis identifikatorius atmetamas. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Klientas, įjungęs plėtinį, gauna tiesioginį rezultatą iš `word_count` ir užduotį iš `generate_report`. Netinkami argumentai grąžina įrankio klaidą, o ne užduotį. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` grąžina galutinį užduoties rezultatą. |
| `test_task_survives_client_and_server_restart` | Naujas serveris ir naujas klientas tame pačiame SQLite faile atnaujina išsaugotą deskriptorių ir užbaigia užduotį. Išsaugotame deskriptoriuje nėra savininko. Tuščia saugykla grąžina „Užduotis nerasta“. |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Išjungus atsitiktinę paklaidą ir naudojant netikrą laikrodį, klientas laukia tiksliai nurodytus intervalus (250 ms, tada 1000 ms, kol laukiama įvesties). Kiekvienoje `tasks/*` užklausoje užduoties ID perduodamas per `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Praktika: atsitiktinė paklaida tik pailgina laukimą ir neviršija 10 %. Jei intervalas nenurodytas, delsa dvigubinama iki 30 sekundžių. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Netinkamas arba trūkstamas `Mcp-Name` grąžina HTTP 400 ir `-32020`. Teisinga antraštė grąžina užduotį. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` atsako į `approval-1`, o užduotis tęsiama ir užbaigiama. Nežinomi ir pasikartojantys raktai ignoruojami. |
| `test_declined_input_completes_with_tool_error_not_failed` | Atmestas patvirtinimas baigiasi būsena `completed` su `isError: true`, o ne `failed`. |
| `test_completed_task_carries_the_tool_result` | Užbaigta užduotis turi įrankio rezultatą. Vykdoma užduotis rezultato dar neturi. |
| `test_failed_task_carries_the_json_rpc_error` | Nepavykusios užduoties būsenoje yra `-32603` ir būsenos pranešimas. `final_result` jį iškelia. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Po atšaukimo patvirtinimo užduotis vis dar yra `working`. Ji `cancelled` atšaukiama tik atlikusi kitą žingsnį. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Atšaukus užbaigtą užduotį, jos būsena lieka `completed`. Laukianti įvesties užduotis atšaukiama iškart. |
| `test_different_principal_is_denied_the_handle` | Kitas skambintojas, turintis teisingą užduoties ID, iš visų trijų užduoties metodų gauna „Užduotis nerasta“. Savininko užduotis vis tiek užbaigiama. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Nežinomi ir pasibaigusio galiojimo užduočių ID grąžina `-32602`, o pasibaigusio galiojimo užduotis ištrinama. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Įrašytoje užklausų sekoje kiekvienoje užklausoje buvo nurodyta 2026-07-28 versija. Nustatoma, jei naudojama senesnė versija arba trūksta `Mcp-Name` . |
| `test_fresh_capture_matches_the_committed_trace` | Naujas įrašas sutampa su įrašyta seka. |
| `test_documented_client_resumes_in_new_processes` | `client.py` veikia tikruose antriniuose procesuose, išveda anksčiau pateiktą ataskaitą ir pašalina savo būsenos katalogą. |

## Trikčių šalinimas

| Požymis | Priežastis ir sprendimas |
| --- | --- |
| `-32021` „Klientas nedeklaravo reikiamo plėtinio“ | Užklausoje nebuvo deklaruotas `io.modelcontextprotocol/tasks`. Perduokite `extensions=[TasksClientExtension()]` į `Client`. Deklaracija pateikiama kiekvienai užklausai atskirai, todėl ją būtina įtraukti į kiekvieną užklausą dėl užduoties. |
| `-32602` „Nepavyko gauti užduoties: užduotis nerasta“ | ID neteisingas, užduotis priklauso kitam skambintojui arba serveris paleistas naudojant kitą `--db` failą. |
| `-32602` „Nepavyko gauti užduoties: užduoties galiojimo laikas baigėsi“ | Baigėsi užduoties 15 minučių TTL. Pradėkite naują užduotį. |
| HTTP 400 su `-32020` | `Mcp-Name` neatitinka `params.taskId`. Siųskite užklausų modelius iš `client.py`, kurie nustato antraštę už jus. |
| `UnexpectedClaimedResult` | Iškvietėte `session.call_tool` su užduoties rezultatu, neturėdami `allow_claimed=True`. Naudokite `Client.call_tool`, arba perduokite `allow_claimed=True` ir patys tvarkykite deskriptorių. |
| `test_fresh_capture_matches_the_committed_trace` neveikia atnaujinus SDK | Pėdsake įrašytas SDK kliento pavadinimas ir versija. Sugeneruokite jį iš naujo naudodami `python -W error wire_trace.py` ir peržiūrėkite skirtumą. |

## Ką tai pakeičia

2025-11-25 specifikacijoje buvo eksperimentinė
[užduočių paslaugų programa](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
pagrindiniame protokole. Joje buvo naudojamas `task` užklausos parametras, blokuojantis
`tasks/result` metodas ir `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) perkėlė
užduotis į šį plėtinį ir pakeitė dizainą:

- Serveris kiekvienos užklausos atveju nusprendžia, ar grąžinti užduotį. Klientas tik
  nurodo, kad gali ją apdoroti.
- `tasks/get` grąžina galutinį rezultatą tiesiogiai, todėl nereikia `tasks/result`.
- Nėra `tasks/list`, todėl vienas iškvietėjas negali sužinoti apie kito iškvietėjo
  užduotis.
- Vykdomai užduočiai pateikiami duomenys naudojant `inputRequests` ir `tasks/update`, tokius pačius formatus
  kaip ir kelių apsikeitimų užklausose.

Šis plėtinys nėra suderinamas laidu su eksperimentine versija. Nekopijuokite senesnių
pavyzdžių iš `tasks/result` ar `tasks/list` pavyzdžių į dabartinę realizaciją. Šios praktinės užduoties serveris į abu metodus atsako
įgyvendinime. Šios praktinės užduoties serveris į abu metodus atsako klaida `-32601` Method
nerastas.

Ši praktinė užduotis – praktinis tęsinys protokolo galimybių skyriaus pastraipai apie užduotis
[išplėstinės protokolo funkcijos](../mcp-protocol-features/README.md#logging-and-extensions),
kurioje sąmoningai nepateikiama informacijos apie užduotis. Apie kitus Beta plėtinius žr.
[Beta plėtiniai](../mcp-beta-extensions/README.md).

## Apribojimai

Šios dalys nebuvo išbandytos. Laikykite jas **NEPATIKRINTOMIS**.

- Kitos kalbos. Čia dokumentuotas tik Python sprendimas.
- Tikras OAuth, TLS ir tinklo klausytojai. HTTP testuose naudojamas atmintyje veikiantis
  ASGI transportas ir fiksuoti demonstraciniai prieigos raktai.
- `notifications/tasks` per `subscriptions/listen`. Serveris **GALI** siųsti
  užduoties būseną tokiu būdu, tačiau šioje praktinėje užduotyje naudojama tik apklausa.
- Serverio atliekamas klientų, kurie apklausia dažniau nei
  `pollIntervalMs`.
- Maršrutizavimas pagal `Mcp-Name` kelis serverio egzempliorius.
- Atsakymai `-32601` atsakymų į `tasks/result` ir `tasks/list` buvo patikrinti
  rankine užklausa, o ne testu.

## Šaltinių kilmė

- [Užduočių plėtinio apžvalga](https://modelcontextprotocol.io/extensions/tasks/overview)
  ir [plėtinių apžvalga](https://modelcontextprotocol.io/extensions/overview),
  kurioje nurodomas Beta etapas. Etapai apibrėžti dokumente
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Užduočių specifikacija ir schema, prisegta prie `modelcontextprotocol/ext-tasks`
  pateikto pakeitimo `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  ir
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Užduočių plėtinys](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ir [SEP-2133: Plėtiniai](https://modelcontextprotocol.io/seps/2133-extensions).
- Pagrindinio protokolo 2026-07-28 puslapiai:
  [plėtinių suderinimo](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [klaidų kodai](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  ir [„Streamable HTTP“ serverio tikrinimas](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (įdiegtas paketas): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` apdorojimas),
  `mcp/server/request_state.py` (`authenticated_principal`)ir
  `mcp_types/_types.py` (tik 2025-11-25 specifikacijoje apibrėžti užduočių tipai).

Grįžti į [modulio mokymosi kelią](../README.md#lessons-and-sample-projects).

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
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
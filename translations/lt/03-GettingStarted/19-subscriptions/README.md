# Prenumeratos ir pakeitimų įvykiai

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Išmokite sužinoti apie pakeitimus, užuot nuolat tikrinę. Klientas atidaro
`subscriptions/listen` srautą, nurodo, kokie pakeitimai jam rūpi, ir iš naujo gauna
duomenis tik tada, kai serveris praneša apie pakeitimą. Taip pat sužinosite, ką daryti, kai
srautas baigiasi, nes praleisti įvykiai niekada neatkuriami.

Prenumerata panaši į pranešimą apie pristatymą. Nuolat netikrinate
savo durų. Laukiate žinutės, tada einate pasiimti siuntos. Jei jūsų
telefonas buvo išjungtas, jam vėl įsijungus vieną kartą patikrinate prie durų.

## Mokymosi tikslai

- Atidaryti `subscriptions/listen` srautą su pranešimų filtru.
- Patikrinti patvirtintą filtrą ir prenumeratos ID.
- Iš naujo gauti išteklių, kai ateina `ResourceUpdated` įvykis, ir suprasti, kodėl
  SDK pirmiausia pašalina talpykloje esančią kopiją.
- Atskirti tvarkingą uždarymą nuo nutrūkusio srauto.
- Vėl klausytis ir iš naujo gauti duomenis pasibaigus bet kuriam srautui.
- Atskirti klausymosi srautą nuo atskiro iškvietimo, kuriuo pranešama apie eigą,
  naudojant įrašytą perdavimo seką.
- Pakartoti rašymo užklausą, kurios atsakymas buvo prarastas, jos neįvykdant du kartus; tam naudoti
  programos lygmens operacijos raktą.

## Būtinos žinios

Užbaikite [kliento pamoką](../02-client/README.md) ir
[būsenos neturinčias užklausas](../17-stateless-core/README.md).
[Talpyklos laboratorijoje](../../04-PracticalImplementation/caching/README.md) paaiškinami
`ttlMs` ir `cache_mode`, kuriuos naudosite šioje pamokoje.

| Kalba | Vykdymo aplinka | Fiksuota SDK versija | Instrukcijos |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python sprendimas](solution/python/README.md) |

Debesijos išteklių ar modelio prisijungimo duomenų nereikia. Laboratorijoje naudojamas tik stdio
perdavimas. TypeScript ir C# versijos čia neįgyvendintos; jų
nebuvimas nereiškia, kad SDK turi apribojimų.

## Kaip veikia prenumerata

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server
    C->>S: subscriptions/listen (id: listen-1, resourceSubscriptions: [board://tasks])
    S-->>C: notifications/subscriptions/acknowledged (subscriptionId: listen-1)
    C->>S: tools/call add_task
    S-->>C: notifications/resources/updated (subscriptionId: listen-1)
    S-->>C: tools/call result
    C->>S: resources/read board://tasks
    S-->>C: fresh board
    Note over S: Server shuts down or drains
    S-->>C: subscriptions/listen result (resultType: complete)
```

Klientas pasirenka norimus įvykius naudodamas šiuos filtro laukus. Visi laukai
neprivalomi; jei laukas nenurodomas, atitinkamas įvykis negaunamas.

| Filtro laukas | Kliento gaunamas įvykis |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` nurodytiems URI |

Specifikacijoje [apie prenumeratas](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
nustatytos šios taisyklės:

- Serveris **negali** siųsti pranešimo tipo, kurio klientas neprašė.
- Serveris **privalo** pirmiausia išsiųsti `notifications/subscriptions/acknowledged` .
  Filtras yra serverio sutartas palaikyti poaibis. Klientas **turėtų**
  palyginti jį su tuo, ko prašė.
- Kiekviename srauto pranešime yra
  `io.modelcontextprotocol/subscriptionId` laukas `_meta`. Jo reikšmė yra
  užklausos JSON-RPC ID. Naudodami stdio, klientai `subscriptions/listen` gali naudoti ją pranešimams susieti su savo prenumerata.
  **privalo** naudoti jį pranešimams susieti su savo prenumerata.
- Klientas **gali** vienu metu turėti kelias prenumeratas.
- Prenumeratą pats užbaigiantis serveris **turėtų** atsakyti į pradinę
  `subscriptions/listen` užklausą pateikdamas `complete` rezultatą. Tai tvarkingas
  uždarymas.
- Naudodamas stdio, po prisijungimo iš naujo klientas **privalo** išsiųsti užklausą
  `subscriptions/listen` dar kartą. Serveris nesaugo prenumeratos būsenos.

## Atlikite laboratorinį darbą

Vadovaukitės [Python sprendimo README](solution/python/README.md)instrukcijomis. Klientas
paleidžia serverį kaip antrinį procesą, tada:

1. Nuskaito tuščią lentą.
2. Klausosi `board://tasks`.
3. Prideda užduotį, laukia įvykio ir dar kartą nuskaito lentą.
4. Iškviečia `import_tasks` su eigos grįžtamojo ryšio funkcija, kol klausymosi srautas lieka
   atviras. Eigos pranešimai ateina kartu su iškvietimu, o vienas pakeitimo įvykis – klausymosi
   srautu.
5. Iškviečia `drain_subscriptions`, todėl serveris tvarkingai uždaro kiekvieną
   atvirą srautą, kaip galėtų daryti diegimo metu.
6. Prideda kitą užduotį, kol niekas nesiklauso.
7. Vėl pradeda klausytis, tada du kartus nuskaito lentą: kartą iš talpyklos, o kartą
   naudodamas `cache_mode="refresh"`.

Numatoma išvestis, sutraukus tarpus. Lentos `revision` yra jos užduočių
skaičius:

```json
{
  "initial_board": {"revision": 0, "tasks": []},
  "first_listen": {
    "subscription_id": "listen-1",
    "honored": {"resourceSubscriptions": ["board://tasks"]}
  },
  "event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_event": {"revision": 1, "tasks": ["Draft the lesson"]},
  "import_progress": [[1.0, 2.0], [2.0, 2.0]],
  "import_event": {"type": "ResourceUpdated", "uri": "board://tasks"},
  "board_after_import": 3,
  "events_after_close": [],
  "first_stream_end": "graceful",
  "second_listen": {"subscription_id": "listen-2"},
  "cached_board_revision": 3,
  "refetched_board": {
    "revision": 4,
    "tasks": ["Draft the lesson", "Edit", "Publish", "Review the lesson"]
  }
}
```

| Išvestis | Ką tai rodo |
| --- | --- |
| `honored` | Serveris sutiko su visu filtru. Palyginkite jį su savo užklausa. |
| `board_after_event` | Lentos `ttlMs` trukmė yra 60 sekundžių, tačiau skaitymo metu gauti nauji duomenys. SDK pašalino lentoje talpykloje buvusią kopiją prieš pateikdamas jums įvykį. |
| `import_progress` | `[done, total]` siejamos su `notifications/progress`. Jos priklauso `import_tasks` iškvietimui, o ne prenumeratai. |
| `import_event` | Paketu pateikus užklausas, klausymosi srautu gautas vienas pakeitimo įvykis. |
| `first_stream_end` | Ciklas baigėsi be klaidos, vadinasi, serveris tyčia uždarė srautą. |
| `cached_board_revision` | Ketvirtoji užduotis pridėta, kai niekas nesiklausė. Įvykio negauta, todėl talpykloje vis dar yra 3-ioji versija. |
| `refetched_board` | Vėl pradėjus klausytis, iš naujo gauti duomenys atskleidžia praleistą pakeitimą. |

## Atskirkite klausymosi srautą nuo iškvietimo srauto

Prenumerata ir iškvietimas, pranešantis apie eigą, yra atskiros užklausos, ir kiekviena
turi savus pranešimus. Nesupainiokite jų:

| Ką norite sužinoti | Kokią užklausą pateikti | Ką nurodo pranešimai |
| --- | --- | --- |
| „Praneškite man, kai pasikeis lenta“ | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, lygus klausymosi užklausos ID |
| „Praneškite man, kaip vykdoma ši užklausa“ | Bet kuri užklausa su `_meta.progressToken` | `params.progressToken`, lygus tos užklausos siųstam žetonui |

Įrašykite tikrąjį srautą, kad tai pamatytumėte. `--record` paleidžia serverį už
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdliby proxy, kuris
kiekvieną pranešimą įrašo kaip atskirą JSON objektą:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Šioje įrašyto vykdymo ištraukoje matyti, kaip abu srautai persipina viename
stdio ryšyje; kiekvienas pranešimas pateiktas atskiroje eilutėje:

```text
client  id=listen-1  subscriptions/listen                      resourceSubscriptions=[board://tasks]
server               notifications/subscriptions/acknowledged  subscriptionId=listen-1
client  id=3         tools/call add_task
server               notifications/resources/updated           subscriptionId=listen-1
server  id=3         result
client  id=6         tools/call import_tasks                   progressToken=6
server               notifications/progress (1 of 2)           progressToken=6
server               notifications/progress (2 of 2)           progressToken=6
server               notifications/resources/updated           subscriptionId=listen-1
server  id=6         result
```

Tikrintuvas atmeta srautą, jei kuri nors užklausa, išskyrus `server/discover` , neturi
protokolo versijos `2026-07-28`, jei patvirtinime nėra prenumeratos ID, jei
atnaujinimas nesusietas su klausymosi užklausa, jei eigos pranešimo
iškvietimas pakartotinai naudoja klausymosi ID, jei eigos pranešime yra prenumeratos ID arba jei
iškvietimas niekada negrąžina rezultato. Visa seka dažnai baigiasi klaida
atviros `listen-2` užklausos atveju `-32000 Connection closed`: klientas uždarė
ryšį prieš užbaigdamas klausymąsi.

Įrašymo įrankis veikia su bet kuria kalba. Įterpkite jį prieš serverio komandą,
kurią paleidžia jūsų klientas:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Pakartokite prarastą rašymo užklausą nesukurdami dublikatų

2026-07-28 perdavimo būdai neleidžia tęsti po prarasto atsakymo. Kai atsakymas
neateina, klientas gali tik išsiųsti užklausą dar kartą, o pakartojimas yra **nauja
užklausa su nauju JSON-RPC ID**. Protokolas negali klientui pasakyti, ar
pirmasis bandymas jau buvo įvykdytas. Skaitymo užklausai tai nekenkia. Rašymo užklausa gali
pakeitimą pritaikyti du kartus.

`add_task` priima pasirenkamą `operation_key` 8–128 simbolių ilgio reikšmę. Klientas
sukuria vieną raktą kiekvienam numatytam pakeitimui ir siunčia tą patį raktą
kiekvieną kartą pakartodamas užklausą dėl to pakeitimo. Serveris įrašo kiekvieno rakto rezultatą. Pakartojus užklausą, grąžinamas
rezultatas `Already applied: <original message>` ir daugiau nerašoma bei
nebeskelbiama.

Testuose imituojamas prarastas atsakymas: įrašymo tarpinis serveris atmeta pirmąjį
`add_task` atsakymą, todėl klientas po vienos sekundės praranda ryšį ir gauna
`MCPError(-32001, "Request 'tools/call' timed out")`, o SDK išsiunčia
`notifications/cancelled`. Pakeitimas jau įvyko. Tada klientas pakartoja užklausą:

| Pakartojimas | Lenta po to | Perduoti atnaujinimai | Pakartojimo atsakymas |
| --- | --- | --- | --- |
| Su raktu `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Be rakto | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Python SDK sujungia vienodus dar neperskaitytus įvykius, todėl
> klausymosi srautas abiejuose bandymuose pateikė po vieną įvykį, **nors** serveris be rakto išsiuntė du įvykius. Laikykite įvykį ženklu, kad reikia iš naujo gauti duomenis, o ne pakeitimų žurnalu.
> Pakeitimus skaičiuokite pagal duomenis arba srautą, niekada – pagal pateiktus įvykius.
> Tai inžinerinė praktika, o ne protokolo taisyklės:

Pakartokite užklausas pasibaigus jų laikui arba nutrūkus ryšiui, naudodami tą patį raktą. Tyliai

- nekartokite autentifikavimo ar prieigos teisių klaidų. Įrankio rezultatas su
  reikšme reiškia, kad iškvietimas įvykdytas; aklai jo nekartokite.
  `isError: true` Atšaukimas yra užklausa, o ne garantija. Serveris gali užbaigti rašymą
- dar prieš gaudamas
  . `notifications/cancelled`.
- Šioje lentoje yra vienas naudotojas, todėl jos raktai galioja visai lentai. Tikroje paslaugoje raktai apibrėžiami pagal skambinantįjį ir įrankį,
  jų galiojimas baigiasi pasibaigus saugojimo laikotarpiui, o kiekvienas raktas
  saugomas toje pačioje operacijoje kaip ir įrašymas.

## Tvarkykite visus srauto pabaigos atvejus

Įvykiai niekada neatkuriami, todėl po bet kokio srauto pabaigos atliekami tie patys veiksmai: vėl klausykitės,
tada iš naujo gaukite visus reikalingus duomenis, apeidami talpykloje esančią kopiją. Skiriasi
tik būdas, kuriuo sužinote, kad srautas baigėsi.

| Kaip baigiasi | Ką daro Python SDK | Ką darote jūs |
| --- | --- | --- |
| Tvarkingas uždarymas: serveris siunčia `complete` rezultatą | Ciklas `async for` baigiasi įprastai | Kai būsite pasiruošę, vėl klausykitės ir iš naujo gaukite duomenis |
| Nutrūkęs srautas: ryšys sutrinka be rezultato | Ciklas iškelia `SubscriptionLost` | Jei reikia, vėl prisijunkite, klausykitės ir iš naujo gaukite duomenis |
| Jūsų kodas išeina iš `async with` bloko | SDK atšaukia `subscriptions/listen` užklausą | Nieko, nebent jums vis dar reikia įvykių |
| Daugiau nei 1 024 neperskaityti įvykiai | SDK užbaigia srautą kaip prarastą ir iškelia `SubscriptionLost` | Skaitykite įvykius nedelsdami; vėl klausykitės ir iš naujo gaukite duomenis |

Ne kartą nekvieskite `listen()` atsijungusiame kliente. Testas
[dropped-connection](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) parodo atkūrimo seką:
Pastebėkite

1. atvejį, kai serverio perdavimo išvestis užsidaro be `SubscriptionLost` galutinio
   rezultato. `subscriptions/listen` Palikite senosios prenumeratos ir kliento kontekstus, kad jų užduotys būtų išvalytos.
2. Atidarykite
3. naują perdavimą ir klientą **.**. Bendroje atsakymų talpykloje vis dar gali būti
   nauja atrodanti, bet pasenusi lenta; prisijungimas iš naujo jos neatnaujina.
4. Išsiųskite `subscriptions/listen` dar kartą ir patikrinkite naują patvirtinimą bei filtrą.
5. Nuskaitykite lentą naudodami `cache_mode="refresh"` , kad suderintumėte praleistus pakeitimus.
6. Vėlesnius įvykius tvarkykite įprastai. SDK pašalina atitinkamą įrašą prieš
   pateikdama jums kiekvieną įvykį, todėl šių skaitymų metu nereikia `refresh`.

Testas laiko lentą atmintyje, kol pakeičiamas ryšys. Jis uždaro
SDK atminties srauto perdavimą, kad būtų sugeneruotas EOF, užuot įterpęs
`SubscriptionLost` klaidą arba iškvietęs tvarkingo uždarymo įrankį pirmajame sraute.
Tada, kol ryšys nutrūkęs, atliekamas pakeitimas, įrodoma, kad praleistas įvykis
neatkuriamas, o atkūrus ryšį gaunamas naujas atnaujinimas. Tai deterministinis
perdavimo sutrikimo testas, o ne TCP gedimo ar antrinio proceso paleidimo iš naujo testas.

Gamybinė atkūrimo ciklo versija turėtų pranešti apie atsijungimą, taikyti ribotą
delsą su atsitiktine sklaida ir gerbti atšaukimą. Tyliai nekartokite autentifikavimo
ar prieigos teisių klaidų. Prieš pakartotinai naudodami bendrą talpyklą, iš naujo patvirtinkite
prieigos teisių kontekstą; [talpyklos skaidymas](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
lieka aktualus ir prisijungus iš naujo.

> [!TIP]
> Iš naujo gaukite duomenis *tik* patvirtinus naują srautą, o ne anksčiau. Kitaip pakeitimas, atliktas
> tarp duomenų gavimo ir patvirtinimo, būtų praleistas.

## Supraskite serverio veikimą

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) naudoja žemo lygmens `Server` sąsają, kad galėtų
išsaugoti nuorodą į klausymosi apdorojimo funkciją:

- `InMemorySubscriptionBus` perduoda įvykius viename procese. `add_task`
  paskelbia `ResourceUpdated(uri="board://tasks")` įvykius per ją pakeitęs
  lentą.
- `ListenHandler(bus)` aptarnauja `subscriptions/listen`. Ji siunčia
  patvirtinimą, filtruoja įvykius kiekvienam srautui ir pažymi kiekvieną kadrą
  prenumeratos ID. `drain_subscriptions` iškviečia savo `close()` metodą, kuris
  pradeda tvarkingai uždaryti visus srautus ir nelaukia, kol jie bus uždaryti.
- Lentos rezultatas turi `ttlMs: 60000`. Pristatyti atnaujinimo įvykiai pašalina kliento
  kopiją prieš jai baigiant galioti, tačiau praleisti įvykiai to padaryti negali. Iš naujo gaukite duomenis pradėję klausytis vėl.

`MCPServer` sukuria jums pranešimų magistralę ir apdorojimo funkciją. Skelbkite iš įrankio naudodami
`await ctx.notify_resource_updated(uri)` arba
`await ctx.notify_tools_changed()`. Perduokite `subscriptions=False` kad
`subscriptions/listen` išjungtumėte.

Lenta ir pranešimų magistralė saugomos atmintyje: iš naujo paleidus pavyzdžio antrinį procesą, prarandamos jo
užduotys. Jei po
serverio paleidimo iš naujo reikia atkurti būseną, naudokite nuolatinę programos saugyklą; vien prisijungus iš naujo duomenys netampa patvarūs.

Atmintyje esanti pranešimų magistralė pasiekia tik prie to paties proceso prisijungusius klientus. Jei
už apkrovos balansavimo priemonės paleidžiate kelias replikas, perduokite `MCPServer` arba
`ListenHandler` paslaugą, `SubscriptionBus` pagrįstą bendra publikavimo ir prenumeravimo
paslauga, kad kiekviena replika gautų visus įvykius.

## Patikrinkite veikimą

Iš [`solution/python`](solution/python/README.md)vykdykite 14 testų faile
`test_subscriptions.py`. Juose naudojami tikri SDK klientai ir tikrinama, kad:

- Patvirtinime pateikiamas prenumeratos ID ir prašytas filtras.
- Atnaujinimo įvykis pašalina lentą iš talpyklos, todėl kito skaitymo metu užklausa pasiekia serverį.
- Jei prenumeratos nėra, talpykloje esanti lenta lieka pasenusi, kol baigiasi jos TTL
  arba ją atnaujinate.
- Įvykis pasiekia tik tuos srautus, kurių filtras jį atitinka.
- Tvarkingai uždarius ryšį, ciklas baigiasi be klaidos; pradėjus klausytis antrą kartą gaunamas naujas
  ID, o iš naujo užklausus duomenis pateikiamas praleistas pakeitimas.
- Transporto EOF sukelia išimtį `SubscriptionLost`. Naujas klientas ir transportas
  pradeda klausytis iš naujo su nauju ID, atnaujina vis dar talpykloje esančią lentą, negauna praleistų įvykių pakartojimo
  ir įprastai gauna vėlesnius atnaujinimus.
- Eigos pranešimas iš `import_tasks` perduoda iškvietimo eigos žetoną ir neturi
  prenumeratos ID, o pakeitimo įvykis atkeliauja klausymo srautu.
- Pakartotinai bandant po prarasto atsakymo, naudojamas naujas JSON-RPC ID. Su operacijos raktu
  lentoje yra viena užduotis, o per tinklą perduodamas vienas atnaujinimas. Be rakto
  lentoje yra dvi užduotys, o per tinklą perduodami du atnaujinimai.
- Sekos tikrintuvas atmeta su užklausa nesusietą atnaujinimą, eigos pranešimą su
  prenumeratos ID ir užklausą, kurioje nurodyta `2025-11-25`.
- `add_task` atmeta tuščią pavadinimą ir trumpesnį nei aštuonių
  simbolių operacijos raktą; `import_tasks` atmeta tuščią paketą.
- Dokumentuotas klientas išveda anksčiau pateiktą rezultatą, o jo įrašytas
  stdio pėdsakas tikrintuvą pereina sėkmingai.

## Ką tai pakeičia

`subscriptions/listen` pakeičia `resources/subscribe`,
`resources/unsubscribe`ir atskirą HTTP GET įvykių srautą. Naudojant HTTP,
kiekviena klausymo užklausa gauna atskirą atsakymo srautą, o klientas atšaukia užklausą jį
uždarydamas. Ryšyje, kuriame suderinta ankstesnė protokolo versija,
Python SDK iškelia išimtį `ListenNotSupportedError` ir nurodo senesnę
`subscribe_resource()` API. Žr.
[2026-07-28 pakeitimų žurnalą](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ir [kas pasikeitė 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Šaltinių kilmė

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`ir
  `src/mcp/server/mcpserver/context.py`.
- Transporto praradimo atvejo bandyme naudojama
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [prenumeratų specifikacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Grįžkite į [modulio mokymosi kelią](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
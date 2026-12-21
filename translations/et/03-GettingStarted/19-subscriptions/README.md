# Tellimused ja muudatuste sündmused

See õppetund lähtub [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Õpi muudatustest teada saama nende päringutega kontrollimise asemel. Klient avab
`subscriptions/listen` voo, ütleb, millised muudatused teda huvitavad, ja hangib uuesti
andmed ainult siis, kui server teatab muudatusest. Samuti saad teada, mida teha, kui
voog lõpeb, sest vahele jäänud sündmusi uuesti ei edastata.

Mõtle tellimusest kui kohaletoimetamise teavitusest. Sa ei kontrolli pidevalt
oma ukseesist. Ootad sõnumit ja lähed siis pakile järele. Kui su
telefon oli välja lülitatud, kontrollid koju jõudes ühe korra ukseesist.

## Õpieesmärgid

- Ava `subscriptions/listen` voog teavituste filtriga.
- Kontrolli kinnitatud filtrit ja tellimuse ID-d.
- Hangi ressurss uuesti, kui saabub `ResourceUpdated` sündmus, ja mõista, miks
  SDK eemaldab esmalt vahemällu salvestatud koopia.
- Tee vahet sujuval sulgemisel ja ootamatult katkenud vool.
- Alusta uuesti kuulamist ja hangi andmed pärast voolu lõppemist uuesti.
- Tee salvestatud juhtmetaseme jälje abil vahet kuulamisvoolul ja eraldi päringul, mis annab teada edenemisest,
  kasutades salvestatud juhtmetaseme jälge.
- Proovi päringut, mille vastus läks kaotsi, uuesti teha seda kaks korda rakendamata, kasutades
  rakendustaseme toiminguvõtit.

## Eeltingimused

Läbi [kliendi õppetund](../02-client/README.md) ja
[olekupäringud](../17-stateless-core/README.md).
[vahemälu labor](../../04-PracticalImplementation/caching/README.md) selgitab
`ttlMs` ja `cache_mode`, mida selles õppetunnis kasutatakse.

| Keel | Käituskeskkond | Kinnitatud SDK | Juhised |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Pythoni lahendus](solution/python/README.md) |

Pilveressursse ega mudeli mandaate pole vaja. Labor kasutab ainult stdio
transporti. TypeScripti ja C# versioone siin ei rakendata; nende
puudumine ei tõenda SDK piirangut.

## Kuidas tellimus töötab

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

Klient valib nende filtriväljade abil, milliseid sündmusi ta soovib. Kõik väljad on
valikulised; välja ärajätmine tähendab, et sa seda tüüpi sündmust ei saa.

| Filtriväli | Sündmus, mille klient saab |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` loetletud URI-de puhul |

Dokumendis [subscriptions specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
on need reeglid sätestatud:

- Server **ei tohi** saata teavituse tüüpi, mida klient ei taotlenud.
- Server **peab** esmalt saatma `notifications/subscriptions/acknowledged` selle.
  Filter on nende tingimuste alamhulk, mida server nõustus järgima. Klient **peaks**
  seda oma päringuga võrdlema.
- Iga voo sõnum sisaldab välja
  `io.modelcontextprotocol/subscriptionId` väljas `_meta`. Selle väärtus on päringu
  JSON-RPC ID. Stdio puhul peavad kliendid `subscriptions/listen` päringu ID-d kasutama teavituste sidumiseks tellimusega.
  **peavad** seda kasutama teavituste sidumiseks tellimusega.
- Klient **võib** hoida korraga mitut tellimust.
- Server, mis lõpetab tellimuse ise, **peaks** vastama algsele
  `subscriptions/listen` päringule `complete` tulemusega. See on sujuv
  sulgemine.
- Pärast taasühendamist peab klient stdio puhul **uuesti saatma** päringu.
  `subscriptions/listen` Server ei säilita tellimuse olekut.

## Labori läbimine

Järgi [Pythoni lahenduse README-faili](solution/python/README.md). Klient
käivitab serveri alamprotsessina ja seejärel:

1. Loeb tühja mängulaua.
2. Jääb kuulama `board://tasks`.
3. ülesannete uuendusi, lisab ülesande, ootab sündmust ja loeb mängulaua uuesti.
4. Kutsub `import_tasks` edenemise tagasikutsega, samal ajal kui kuulamisvoog jääb
   avatuks. Edenemisteave saabub koos päringuga; kuulamisvoogu saabub üks muudatuse sündmus.
   kuulamisvoogu.
5. Kutsub `drain_subscriptions`välja, mis paneb serveri kõik
   avatud vood sujuvalt sulgema, nagu võib juhtuda juurutamise ajal.
6. Lisab veel ühe ülesande ajal, mil keegi ei kuula.
7. Alustab uuesti kuulamist ja loeb seejärel mängulauda kaks korda: üks kord vahemälust ja üks kord
   seda kasutades `cache_mode="refresh"`.

Oodatav väljund, mille tühikud on koondatud. Mängulaua `revision` on selle ülesannete
arv:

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

| Väljund | Mida see näitab |
| --- | --- |
| `honored` | Server nõustus kogu filtriga. Võrdle seda oma päringuga. |
| `board_after_event` | Mängulaua `ttlMs` on 60 sekundit, kuid lugemine tagastas värsked andmed. SDK eemaldas vahemällu salvestatud mängulaua enne sündmuse üleandmist. |
| `import_progress` | `[done, total]` päringu vastuse `notifications/progress`paarid. Need kuuluvad `import_tasks` päringule, mitte tellimusele. |
| `import_event` | Partii tekitas kuulamisvoos ühe muudatuse sündmuse. |
| `first_stream_end` | Tsükkel lõppes veata, seega sulges server voo sihilikult. |
| `cached_board_revision` | Neljas ülesanne lisati ajal, mil keegi ei kuulanud. Sündmust ei saabunud, seega on vahemälus endiselt redaktsioon 3. |
| `refetched_board` | Pärast uuesti kuulama hakkamist andmete uuesti hankimine tagastab vahele jäänud muudatuse. |

## Tee vahet kuulamisvool ja päringuvool

Tellimus ja edenemisest teatav päring on eraldi päringud ning kummalgi
on oma sõnumid. Ära aja neid segamini:

| Tahad teada | Küsi nii | Sõnumid sisaldavad |
| --- | --- | --- |
| „Teata mulle, kui mängulaud muutub” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, mis võrdub kuulamispäringu ID-ga |
| „Teata mulle, kuidas see päring edeneb” | Iga päring, millel on `_meta.progressToken` | `params.progressToken`, mis võrdub selle päringu saadetud märgiga |

Salvesta tegelik liiklus ja vaata seda. `--record` käivitab serveri
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py)stdio-puhverserveri kaudu, mis
kirjutab iga sõnumi eraldi JSON-objektina:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

See salvestatud käivituse väljavõte näitab, kuidas kaks voogu ühel stdio-ühendusel põimuvad; sõnumid on koondatud nii, et igaühele jääb üks rida:
iga sõnumi kohta üks rida:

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

Kontrollija märgib jälje vigaseks, kui mõnel muul päringul kui `server/discover` puudub
protokolliversioon `2026-07-28`, kinnitusel puudub tellimuse ID,
uuendus pole seotud kuulamispäringuga, edenemisest teatav
päring kasutab kuulamispäringu ID-d uuesti, edenemissõnum sisaldab tellimuse ID-d või
päring ei tagasta kunagi tulemust. Täieliku jälje viimane rida on sageli avatud
päringu `listen-2` viga: `-32000 Connection closed`klient sulges
ühenduse, lõpetamata esmalt kuulamist.

Salvesti töötab iga keelega. Lisa see serveri käsu ette, mille
su klient käivitab:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Proovi kaotsiläinud kirjutustoimingut uuesti teha seda dubleerimata

2026-07-28 transpordid ei jätka katkestatud vastuse edastamist. Kui vastus kunagi
ei saabu, saab klient päringu ainult uuesti saata ning korduspäring on **uus
päring uue JSON-RPC ID-ga**. Protokoll ei saa kliendile öelda, kas
esimene katse juba käivitati. Lugemispäringu puhul pole see probleem. Kirjutustoimingu puhul võib muudatuse
rakendada kaks korda.

`add_task` võtab vastu valikulise `operation_key` võtme pikkusega 8–128 märki. Klient
loob iga kavandatud muudatuse jaoks ühe võtme ja saadab sama võtme selle muudatuse
iga korduskatsel. Server salvestab iga võtme tulemuse. Korduspäring tagastab
sama tulemuse `Already applied: <original message>` ega kirjuta ega
avalda uuesti.

Testid simuleerivad kaotsiläinud vastust: salvestav vahendaja jätab esimese
`add_task` vastuse edastamata, mistõttu aegub kliendipoolne ooteaeg ühe sekundi järel ja ilmub
`MCPError(-32001, "Request 'tools/call' timed out")`, ning SDK saadab
`notifications/cancelled`. Kirjutustoiming on juba toimunud. Seejärel proovib klient uuesti:

| Korduspäring | Mängulaud pärast seda | Juhtmel edastatud uuendused | Korduspäringu vastus |
| --- | --- | --- | --- |
| Võtmega `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Ilma võtmeta | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Pythoni SDK ühendab veel lugemata identsed sündmused, nii et
> kuulamisvoog väljastas ühe sündmuse mõlemal **juhul** , kuigi server saatis võtmeta kaks sündmust. Käsitle sündmust vihjena andmete uuesti hankimiseks, mitte muudatuste logina.
> Loenda muudatusi andmete või juhtmel edastatu põhjal, mitte väljastatud sündmuste põhjal.
> Need on tehnilised tavad, mitte protokollireeglid:

Need on tehnilised tavad, mitte protokollireeglid:

- Proovi aegunud päringuid ja katkenud ühendusi uuesti sama võtmega. Ära proovi vaikimisi uuesti autentimise või autoriseerimise tõrke korral.
  Tööriista tulemus, mis sisaldab
  `isError: true` tähendab, et päring käivitati; ära proovi seda pimesi uuesti teha.
- Tühistamine on päring, mitte garantii. Server võib kirjutustoimingu lõpetada
  enne tühistamisteate saabumist `notifications/cancelled`.
- Sellel mängulaual on üks kasutaja, seega kehtivad võtmed kogu mängulaua ulatuses. Päris teenus seob võtmed helistaja ja tööriistaga, aegub need pärast säilitustähtaega ning
  salvestab iga võtme kirjutustoiminguga samas tehingus.
  salvestab iga võtme kirjutustoiminguga samas tehingus.

## Käsitle voo kõiki lõppemisviise

Sündmusi kunagi uuesti ei edastata, seega viib iga lõpp sama taastumiseni: alusta uuesti kuulamist, seejärel hangi vajalikud andmed uuesti, möödudes vahemällu salvestatud koopiast. Ainus
erinevus seisneb selles, kuidas saad teada voo lõppemisest.
erinevus seisneb selles, kuidas saad teada voo lõppemisest.

| Kuidas see lõpeb | Mida Pythoni SDK teeb | Mida sina teed |
| --- | --- | --- |
| Sujuv sulgemine: server saadab `complete` tulemuse | Tsükkel `async for` lõpeb tavapäraselt | Kui oled valmis, alusta uuesti kuulamist ja hangi andmed uuesti |
| Katkenud voog: ühendus katkeb ilma tulemuseta | Tsükkel tekitab erandi `SubscriptionLost` | Vajaduse korral loo ühendus uuesti, alusta uuesti kuulamist ja hangi andmed uuesti |
| Sinu kood väljub `async with` plokist | SDK tühistab `subscriptions/listen` päringu | Mitte midagi, välja arvatud juhul, kui vajad endiselt sündmusi |
| Üle 1024 lugemata sündmuse | SDK lõpetab voo, märgib selle kadunuks ja tekitab erandi `SubscriptionLost` | Loe sündmusi viivitamata; alusta uuesti kuulamist ja hangi andmed uuesti |

Ära kutsu korduvalt `listen()` välja, kui klient on ühenduseta. Test
[katkenud ühenduse kohta](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) näitab
taastumisjärjestust:

1. Märka `SubscriptionLost` seda, kui serveri transpordiväljund sulgub ilma
   lõpliku `subscriptions/listen` tulemuseta.
2. Välju vana tellimuse ja kliendi kontekstidest, et nende ülesanded saaksid koristatud.
3. Ava **uus transport ja klient**. Ühine vastusevahemälu võib endiselt sisaldada
   värskena näivat, kuid aegunud mängulauda; uuesti ühendamine ei muuda seda ajakohaseks.
4. Saada `subscriptions/listen` uuesti ning kontrolli uut kinnitust ja filtrit.
5. Loe mängulauda, kasutades `cache_mode="refresh"` vahele jäänud muudatuste kooskõlastamiseks.
6. Käsitle järgnevaid sündmusi tavapäraselt. SDK eemaldab vastava kirje enne sündmuse üleandmist, seega ei vaja need lugemised
   seda `refresh`.

Test hoiab mängulauda mälus, asendades samal ajal ühenduse. See sulgeb
SDK mälupõhise voo transpordi, et tekitada EOF, selle asemel et lisada
`SubscriptionLost` või kutsuda esimesel vool sujuva sulgemise tööriista.
Seejärel teeb see ühenduse katkemise ajal muudatuse, tõendab, et vahele jäänud sündmust uuesti ei edastata,
ning saab pärast taastumist uue uuenduse. See on deterministlik transpordi kadumise test, mitte TCP-tõrke või alamprotsessi taaskäivitamise test.
See on deterministlik transpordi kadumise test, mitte TCP-tõrke või alamprotsessi taaskäivitamise test.

Tootmiskeskkonna taastetsükkel peaks ühenduse katkemisest teada andma ning kasutama piiratud
juhusliku viivitusega korduskatseid ja järgima tühistamist. Ära proovi vaikimisi uuesti autentimise või autoriseerimise tõrke korral.
Kontrolli enne ühise vahemälu taaskasutamist autoriseerimiskonteksti kehtivust;
vahemälu [jaotamine](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
kehtib ka pärast uuesti ühendamist.

> [!TIP]
> Hangi andmed uuesti *pärast* uue voo kinnitamist, mitte enne seda. Muidu võib kinnitamise ja andmete uuesti hankimise vahel tehtud muudatus
> märkamata jääda.

## Tutvu serveriga

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) kasutab madalama taseme `Server` liidest, et saaks
säilitada viite oma kuulamiskäsitlejale:

- `InMemorySubscriptionBus` kannab sündmused ühe protsessi sees. `add_task`
  avaldab `ResourceUpdated(uri="board://tasks")` selle kaudu sündmused pärast
  mängulaua muutmist.
- `ListenHandler(bus)` teenindab `subscriptions/listen`. See saadab
  kinnituse, filtreerib sündmused iga voo jaoks eraldi ja lisab igale kaadrile
  tellimuse ID. `drain_subscriptions` kutsub oma `close()` meetodit, mis
  alustab kõigi voogude sujuvat sulgemist ega oota nende lõppemist.
- Tahvli tulemil on `ttlMs: 60000`. Edastatud uuendussündmused eemaldavad kliendi
  koopia enne aegumist, kuid vahelejäänud sündmused seda teha ei saa. Pärast uuesti kuulama asumist värskenda andmeid.

`MCPServer` loob sinu eest siini ja sündmusekäitleja. Avalda sündmusi tööriistast, kasutades
`await ctx.notify_resource_updated(uri)` või
`await ctx.notify_tools_changed()`. Anna `subscriptions=False` ette, et
`subscriptions/listen` välja lülitada.

Tahvel ja siin on mälus: näite alamprotsessi taaskäivitamine kaotab selle
ülesanded. Kui pead pärast serveri
taaskäivitamist oleku taastama, kasuta püsivat rakenduse salvestusruumi; pelgalt uuesti ühendamine ei muuda andmeid püsivaks.

Mälus olev siin edastab sündmusi ainult sama protsessiga ühendatud klientidele. Kui
käivitad koormusjaoturi taga mitu koopiat, anna `MCPServer` või
`ListenHandler` edasi `SubscriptionBus` ühise avaldamise-tellimise
teenuse toega, et iga koopia näeks kõiki sündmusi.

## Käitumise kontrollimine

Kaustas [`solution/python`](solution/python/README.md), käivita failis 14 testi
`test_subscriptions.py`. Need kasutavad päris SDK kliente ja kontrollivad järgmist:

- Kinnitus sisaldab tellimuse ID-d ja taotletud filtrit.
- Uuendussündmus eemaldab tahvli vahemällu salvestatud versiooni, nii et järgmine lugemine jõuab serverini.
- Ilma tellimuseta jääb tahvli vahemällu salvestatud versioon aegunuks, kuni selle TTL aegub
  või andmed värskendatakse.
- Sündmus jõuab ainult nende voogudeni, mille filter sellele vastab.
- Korralik sulgemine lõpetab tsükli veata; teisel kuulamiskorral saadakse uus
  ID ning uuesti päringut tehes saadakse vahelejäänud muudatus.
- Transpordi EOF põhjustab `SubscriptionLost`. Uus klient ja transport
  alustavad uuesti kuulamist värske ID-ga, värskendavad endiselt vahemällu salvestatud tahvlit, ei saa vahelejäänud sündmusi uuesti
  kätte ning saavad järgnevad uuendused tavapäraselt.
- Käsu `import_tasks` edenemisteade kannab päringu edenemistokenit ega
  tellimuse ID-d, samal ajal kui muudatuse sündmus saabub kuulamisvoogu.
- Kaduma läinud vastuse järel tehtav korduskatse kasutab uut JSON-RPC ID-d. Operatsioonivõtme korral sisaldab
  tahvel üht ülesannet ja sõnumiedastus üht uuendust. Ilma võtmeta sisaldab
  tahvel kahte ülesannet ja sõnumiedastus kahte uuendust.
- Jälje kontrollija lükkab tagasi sidumata uuenduse, edenemisteate, mis sisaldab
  tellimuse ID-d, ning päringu, milles on määratud `2025-11-25`.
- `add_task` lükkab tagasi tühja pealkirja ja vähem kui kaheksast märgist koosneva operatsioonivõtme;
  samuti lükkab `import_tasks` tagasi tühja kogumi.
- Dokumenteeritud klient väljastab eespool näidatud väljundi ning selle salvestatud
  stdio-jälg läbib kontrollija kontrolli.

## Mida see asendab

`subscriptions/listen` asendab `resources/subscribe`,
`resources/unsubscribe`ning eraldiseisva HTTP GET-i sündmustevoo. HTTP puhul
saab iga kuulamispäring oma vastusevoo ja klient katkestab selle voo sulgemisega. Ühenduse korral, mille puhul lepiti kokku varasem protokolliversioon,
tõstab Python SDK
erindi `ListenNotSupportedError` ning suunab sind vanema
`subscribe_resource()` API juurde. Vt
[2026-07-28 muudatuste logi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
ja [mis muutus versioonis 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md).

## Lähteandmete päritolu

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`ja
  `src/mcp/server/mcpserver/context.py`.
- Transpordi kadumise testjuht kasutab
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Tellimuste spetsifikatsiooni](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

Tagasi [mooduli õpiteele](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
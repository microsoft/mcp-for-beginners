# Obdelava podatkov v realnem času prek MCP

> Ta lekcija obravnava [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Izvedljivi primeri uporabljajo Python **3.13.17** in `mcp` **2.3.0** iz
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stopnja 5 · Napredno · Ocenjenih 60–120 minut**, brez priprave okolja, prenosov
in zagotavljanja virov v oblaku. Dokončajte [Modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Posrednik je storitev, ki prejema dogodke in jih posreduje med aplikacijami.
Naročnina Pulsar določa, kako si odjemalci delijo sporočila in potrjujejo njihov prejem.
Dogodki, posredovani s strežnika (SSE) so način, kako strežnik pošilja dogodke prek HTTP.

## Učni cilji

- Razlikovati med pretakanjem podatkov posrednika in pretakanjem odgovorov MCP.
- Obdelati omejen paket dogodkov z napredkom, vezanim na zahtevo.
- Uporabiti pravilnike za nadzor pretoka, preklic, vrstni red in ponovno predvajanje.
- Izbrati med ročico opravila, naročnino in napredkom zahteve ter
  obravnavati napake pri vsakem od njih.
- Zasnovati integracijo s Kafko/in Pulsarjem za interoperabilno končno točko MCP.

## Zagon primera

Začnite z `stream_observations` v
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Obdela 1–10
sintetičnih opazovanj, po vsakem sporoči napredek in vrne končni
strukturirani rezultat. Sintetične vrednosti so izrecni testni podatki, ne
nadomestna rešitev za produkcijsko okolje v primeru izpada posrednika.

Iz `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Test pokliče uradni SDK, preveri vrstni red opazovanj in tri
posodobitve napredka ter preveri končni `resultType: "complete"`.
V izhodu odjemalca poiščite rezultat, ki vsebuje tri opazovanja z
vrednostmi zaporedja `0`, `1`in `2`. Če uvoz Pythona ne uspe, aktivirajte
okolje iz [nastavitev modula](../README.md#run-and-validate).
Prilagojevalnik [čakalne vrste](../../../../05-AdvancedTopics/samples/queue_transport.py) prikazuje omejene
čakalne vrste z enim sporočilom in deterministično čiščenje prenosa.

## Tri različne vrste tokov

| Tok | Namen | Življenjska doba |
| --- | --- | --- |
| Tema posrednika | Trajni dogodki in kontrolne točke | Neodvisno od MCP |
| Odgovor orodja/napredek | Poročanje o delu za eno operacijo | Ta zahteva |
| `subscriptions/listen` | Obvestila o spremembah, če so omogočena | En tok POST |

Samovoljnih telemetričnih podatkov ne pošiljajte kot obvestil MCP o spremembah virov in
ne puščajte zahteve orodja odprte v nedogled kot splošne naročnine na posrednika. Izpostavite omejene
poizvedbe, posnetke stanja ali ročice kazalcev, ki jih izda strežnik in so primerne za
aplikacijo. Ročice morajo poteči, biti preklicljive in zahtevati avtorizacijo ob vsaki uporabi.

MCP nima inicializacije ali protokolarne seje, skupne za celotno povezavo. Če se
tok odgovora prekine, se izgubi zahteva, ki je še v teku; trenutni Streamable HTTP ne omogoča
nadaljevanja prek ID-jev dogodkov SSE ali `Last-Event-ID`. Kazalec aplikacije lahko
podpira namerno ponovno predvajanje, vendar to ne pomeni, da je prenos mogoče nadaljevati.

## Vprašaj pozneje, povej mi, ko se spremeni, ali povej mi, kako napreduje

Ko odjemalec ne more preprosto čakati na odgovor, zastavlja eno od treh
vprašanj. MCP 2026-07-28 za vsako ponuja drugačen mehanizem, vsak
pa odpove na drugačen način. Izberite glede na vprašanje, ki ga zastavljate, ne glede na besedo
»pretakanje«:

| Vzorec | Mehanizem MCP | Tok, ki ga uporablja | Kdo ga začne | Kaj se zgodi ob napaki | Kaj odjemalec naredi nato | Vaja |
| --- | --- | --- | --- | --- | --- | --- |
| **Vprašaj pozneje** | Razširitev Tasks, `io.modelcontextprotocol/tasks`. Gre za razširitev Beta, ki jo morate izrecno omogočiti; ni del osnovnega protokola. Klic vrne ročico opravila; nato uporabite `tasks/get`, `tasks/update`, in `tasks/cancel`. | Noben tok ne ostane odprt. Vsako preverjanje stanja je kratka zahteva z lastnim odgovorom. | Odjemalec navede razširitev. Strežnik za vsako zahtevo posebej odloči, ali bo vrnil ročico. | Klic drugega uporabnika `tasks/get` vrne `-32602`. `tasks/cancel` je potrjen, medtem ko je opravilo še vedno `working`. | ID opravila shranite v trajno shrambo in stanje preverjajte v razmikih `pollIntervalMs` dokler opravilo ne doseže končnega stanja. | [Vaja Tasks](../mcp-tasks/README.md#run-the-lab) |
| **Povej mi, ko se katalog spremeni** | Osnovni protokol `subscriptions/listen`, s filtri, kot sta `toolsListChanged` ali `resourceSubscriptions`, potrditvijo in obvestili z oznako ID-ja naročnine. | Lasten dolgotrajni odzivni tok zahteve za poslušanje. | Odjemalec, ki navede želene vrste obvestil. | Tok se konča brez `subscriptions/listen` rezultata. Sprememba, do katere je prišlo med prekinitvijo, se ne predvaja znova. | Znova začnite poslušati z novim ID-jem zahteve, počakajte na novo potrditev in nato znova preberite podatke, od katerih ste odvisni. | [Vaja z naročninami](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Povej mi, kako napreduje ta zahteva** | Osnovni protokol `notifications/progress`, povezan z `progressToken` ki ga je zahteva poslala v `_meta`. | Odzivni tok te posamezne zahteve. | Odjemalec, ki pošlje `progressToken`. Strežnik odloči, ali bo poročal o napredku. | Odgovor se izgubi, potem ko napredek doseže 2 od 2. Nič ne nadaljuje toka ali znova dostavi odgovora. | Znova preberite podatke, da ugotovite izid, ali pošljite novo zahtevo z novim ID-jem zahteve. Pri pisanju pošljite ključ operacije. | [Vaja z naročninami, tok klica](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Uporabite jih lahko skupaj. Vaja z naročninami ohranja odprt tok poslušanja
med klicem orodja, ki poroča o napredku, odjemalec pa oba toka razlikuje
po `subscriptionId` in `progressToken`.

### Zajem in preverjanje sledi

Vsaka spodnja sled napake izvira iz dejanskega zagona lastne strežniške kode vaj,
ne iz ročno sestavljenega primera. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) zažene
vsak scenarij v ločenem procesu Pythona, zabeleži vsako sporočilo in sproži
eno napako. Iz `05-AdvancedTopics/mcp-realtimestreaming/traces`, zaženite:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` znova zažene obe vaji in primerja nov zajem s shranjenimi
testnimi podatki. Izpiše `Checked 3 fixtures: a fresh capture of each lab matches.`
Skript zaženite brez `--check` za posodobitev testnih podatkov po spremembi vaje.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) bere samo shranjene testne podatke, zato
ne potrebuje omrežja. Konča se z `Ran 19 tests` in `OK`, vsak test pa je
poimenovan po trditvi, ki jo preverja, na primer
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Vsak izsek je strnjen v eno vrstico na sporočilo:

- `->` pomeni odjemalec proti strežniku, `<-` strežnik proti odjemalcu, `XX` pa je strežniško
  sporočilo, ki ga je preizkusni posrednik zavrgel.
- `#` vrstice prikazujejo, kaj je videla aplikacija odjemalca, ali korak, ki ga je izvedla vaja.
- V izsekih ni `jsonrpc`, različice protokola za posamezno zahtevo, `_meta` (podatkov o odjemalcu in zmogljivostih
  odjemalca), namigov za predpomnjenje, TTL-jev, časovnih žigov opravil,
  `isError: false`podatkov `type`in `uri` vira `mimeType` v
  rezultatih branja. Izpuščene so tudi `server/discover` izmenjave `tools/list`
  . Ohranijo pa `progressToken` in ID naročnine. Testni podatki
  vsebujejo vsa sporočila, `test_readme_excerpts_come_from_the_fixtures`
  pa preveri vsako vrstico izseka glede na te podatke.

### Sled napake: vprašaj pozneje

Vir: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
zajeto iz [vaje Python Tasks](../mcp-tasks/solution/python/README.md)
prek Streamable HTTP v pomnilniku. Vsak par `->` in `<-` je ena zahteva POST in njen
odgovor HTTP. Alice in Bob sta ločena odjemalca z lastnima žetonoma za preverjanje pristnosti
zato vsak začne z ID-jem zahteve 1, `server/discover`. `<taskId>`
zamenja naključni ID opravila, testni podatki pa nikoli ne zabeležijo `Authorization`
glave.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Kaj prikazuje:** ročica opravila ni poverilnica, potrditev preklica pa ne pomeni, da je delo končano. Bobu je dostop zavrnjen, Aliceino opravilo pa ostane
aktivno
dokler poznejše preverjanje stanja ne pokaže `working` končnega stanja `cancelled`.

V `tasks/get` odgovoru `resultType: "complete"` opisuje sam odgovor,
pa `status` opisuje opravilo. Ta pravila izhajajo iz specifikacije
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Preklic opravila](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  »Ob uspehu strežnik **MORA** potrditi zahtevo s praznim
  rezultatom.« Opazno stanje opravila "**LAHKO** ostane `working` (ali v katerem drugem
  nekončnem stanju) po potrditvi.« »Preklic je
  **kooperativen**: Zahteva sporoča namen, strežnik pa odloči, ali
  in kdaj mu bo ugodil.«
- [Varnostni vidiki](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  »Strežniki **MORAJO** pri vsaki zahtevi, povezani z opravilom,
  preveriti preverjanje pristnosti in avtorizacijo ter zagotoviti, da ima odjemalec dovoljenje za dostop do
  opravila.«
- [Preverjanje stanja opravila](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  »Odjemalci **NAJ** ID-je opravil shranijo v trajno shrambo, da se lahko preverjanje stanja
  nadaljuje po sesutju ali ponovnem zagonu.«

«Invalid or nonexistent `taskId`« specifikacija v razdelku
[napake protokola](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
navaja: »Strežniki **MORAJO** vrniti to napako za `tasks/get`«, kar pomeni `-32602`.
Specifikacija ne določa napake za opravilo drugega klicatelja. Vračanje iste
`-32602` napake je praksa
[te vaje](../mcp-tasks/README.md#practice-in-this-lab), da klicatelj ne more
ugotoviti, ali opravilo nekoga drugega obstaja. Specifikacija odjemalcu prav tako dovoljuje, da preneha preverjati stanje po klicu
. Če vam je izid pomemben, nadaljujte `tasks/cancel`s preverjanjem stanja: delo se lahko še vedno konča kot
dokončano `completed`.

### Sled napake: povej mi, ko se katalog spremeni

Vir:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
zajeto iz [vaje z naročninami](../../03-GettingStarted/19-subscriptions/README.md)
prek tokov SDK-ja v pomnilniku, ki prenašajo ista sporočila kot
stdio. `A`, `writer`, in `B` so tri povezave odjemalcev z enim strežnikom in
eno tablo. ID-je zahtev določi sam SDK in nič ni zakrito.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Kaj prikazuje:** nov tok poslušanja dobi nov ID in novo
potrditev, ne pa tudi zamujene spremembe. Odjemalec za spremembo izve
`Missed during disconnect` šele s ponovnim branjem table, ki se je premaknila z
revizije 0 na revizijo 1.

Ta pravila izhajajo s strani
[Subscriptions](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Potrditev](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  »Strežnik **MORA** poslati `notifications/subscriptions/acknowledged` kot
  prvo sporočilo, ki nosi ID naročnine, v `_meta` razdelku
  `io.modelcontextprotocol/subscriptionId`".
- [Urejeno zapiranje](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  transport, ki se zapre brez končnega rezultata, »pomeni
  nepričakovano prekinitev povezave, ki jo odjemalec **LAHKO** obravnava kot sprožilec za
  ponovno povezavo.« Pri stdio »mora odjemalec **PONOVNO** poslati `subscriptions/listen` za
  ponovno vzpostavitev naročnin — strežnik med ponovnimi povezavami ne ohranja stanja naročnin.«
  «

Novi tok zamujene spremembe ne dostavi znova, zato odjemalec dohiti dogajanje tako, da po
novi potrditvi znova prebere podatke. Vaja se naroči na posodobitve enega
vira. `toolsListChanged`, `promptsListChanged`Filtri
`resourcesListChanged` uporabljajo isti tok poslušanja, potrditev in
obnovitev, vendar ta sled teh možnosti ne preizkuša.

### Sled napake: povej mi, kako napreduje ta zahteva

Vir: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
zajeto iz vaj z naročninami za `import_tasks` in `add_task` orodja prek
istih tokov v pomnilniku. Povezava `C` že ima odprt tok poslušanja. Posrednik zavrže dva odgovora:
`listen-1` rezultat po `import_tasks` obeh obvestilih o napredku in odgovor na oštevilčeno
zahtevo. SDK-jev `add_task`sekundni časovni limit nato sporoči
napako `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Kaj prikazuje:** napredek je dosegel 2 od 2, vendar odgovor nikoli ni prispel, zato
napredek je odjemalcu povedal, da delo poteka, ne pa, kako se je končalo. Odjemalec
izid uvoza izve z branjem, zapis pa ponovi kot novo zahtevo z
(ID-jem 4, ne 3) z istim ključem operacije, ki ga strežnik ne uporabi
dvakrat.

Ta pravila izhajajo iz specifikacije:

- [Dnevnik sprememb, večja sprememba 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  »Obvestila, vezana na zahtevo, kot sta `notifications/progress` in
  `notifications/message` še naprej potekajo po odzivnem toku
  zahteve, na katero se nanašajo, ne pa po `subscriptions/listen` toku.«
- [Dnevnik sprememb, večja sprememba 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  »Če se odzivni tok prekine, se zahteva v izvajanju izgubi; odjemalci **MORAJO**
  jo znova poslati kot novo zahtevo z novim ID-jem zahteve.«
- [Napredek](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  »Obvestila o napredku **SE MORAJO** ustaviti po zaključku.«
- [Preklic](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  pri stdio: »Odjemalec **MORA** poslati `notifications/cancelled`
  obvestilo, ki se sklicuje na ID zahteve.« Pri Streamable HTTP je »zaprtje
  odzivnega toka SSE signal za preklic.«

V teh tokovih v pomnilniku, tako kot pri stdio, si posodobitev poslušanja in napredek
delita en kanal; `subscriptionId` in `progressToken` ju ohranita ločena. Pri
Streamable HTTP bi napredek potoval po lastnem toku SSE zahteve `tools/call` POST.
odzivnem toku `-32001` je koda za časovno omejitev v Python SDK, ne napaka v specifikaciji:
dnevnik sprememb prepušča `-32000` do `-32019` opredelitvi implementacije. Argument
`operation_key` je inženirska praksa laboratorija, ne funkcija protokola; glejte
funkcijo; glejte [dodatne komponente za zanesljivost](../../08-BestPractices/reliability-sidecars/README.md).

## Povežite Kafka ali Pulsar za orodjem

Standardni strežnik MCP ohranite kot javni vmesnik, posrednika pa uporabite kot
notranjega porabnika. Za Kafka določite teme/avtorizacijo particij,
lastništvo skupin porabnikov, potrjevanje odmikov in obravnavo dvojnikov. Za Pulsar
določite vrsto naročnine, potrditve, negativne potrditve in
politiko ponovne dostave. Ne dovolite, da model določi temo ali naročnino in tako zaobide
seznam dovoljenih.

Omejite notranje čakalne vrste in namesto neomejene porabe pomnilnika uporabite povratni pritisk.
Posredujte roke in preklic ter med čiščenjem ob zaključku življenjskega cikla
zaprite porabnike. Ločite potrditev prejema od uspešne obdelave.
Varno kontrolno točko zabeležite šele, ko je izpolnjen invariant vaše aplikacije.
MCP niti posrednik samodejno ne zagotavljata učinka natanko enkrat.

Pri IoT uporabite čas dogodka in upoštevajte možnost poznih odčitkov. Pri finančnih ali operativnih
odločitvah majhne zakasnitve ne enačite s pravilnostjo; določite pravilnike za zastarele podatke in
dogodke zunaj vrstnega reda. Pri analitiki ločite obremenitve za ponovno predvajanje/in dopolnjevanje za nazaj od
interaktivnih zahtev ter zaščitite skupne kvote.

## Preizkusite omejitve in zberite dokaze

Sintetični vir opazovanj zamenjajte s posrednikom, ki ga upravljate sami, pri tem pa ohranite
omejeni vmesnik orodja. Preizkusite podvojene dogodke in dogodke zunaj vrstnega reda, odpoved porabnika,
potekel kazalec, preklic in polno notranjo čakalno vrsto. Izmerite
tudi starost dogodka od začetka do konca, ne le zakasnitve zahteve.

Lokalni primer preizkuša mejo MCP; ne dokazuje delujoče povezljivosti s
Kafka/ali Pulsar, trajnega ponovnega predvajanja, uvedbe v oblak, prepustnosti ali
celovite platforme za obdelavo dogodkov. To preizkusite z vzpostavljenimi posredniki.

Sledi napak uporabljajo prenose v pomnilniku in lažno uro. Ne prikazujejo
dejanske prekinitve omrežja, delne prekinitve odzivnega toka Streamable HTTP
med napredovanjem ali laboratorija C# Tasks lab.

## Preverjanje in povzetek

Ali je tok napredka enega klica orodja trajna naročnina na posrednika?
Ne. Pripada tej zahtevi; trajno ponovno predvajanje in kontrolne točke so ločene
skrbi aplikacije in posrednika. Lokalni primer obdela omejen
sintetični paket, ne dogodkov v živo.

Strežnik je potrdil `tasks/cancel`. Ali se je delo ustavilo? Ne
nujno. Preklic je sodelovalen, zato nadaljujte s preverjanjem, če je izid
pomemben. Če se tok poslušanja prekine, ga znova odprite in znova preberite: novi
tok ne bo znova poslal zamujenega.

## Kaj sledi

**Prejšnje:** [spletno iskanje](../web-search-mcp/README.md) ·
**Naslednje:** [spletno iskanje v realnem času](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
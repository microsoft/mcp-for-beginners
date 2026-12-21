# Varni ponovni poskusi za orodja MCP: vzorec stranskega sistema za zanesljivost

Manjkajoč odgovor ne pomeni, da manjka tudi dejanje. Orodje za podporne zahtevke
lahko ustvari zahtevek `T-0001` in nato izgubi povezavo, preden odjemalec vidi
rezultat. Če odjemalec slepo ponovi klic, lahko ustvari `T-0002`.

Ta lekcija pokaže, kako prepoznati tak negotov izid, ohraniti enolično
identiteto za predvideno dejanje in pred ponovnim poskusom preveriti sistem
za zahtevke. Priložena vaja v Pythonu se izvaja lokalno s standardno knjižnico
in SQLite.

> Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Čas:** 60–120 minut, brez časa za namestitev in prenose.
Ta izbirna veja sledi [dobrim praksam razvoja MCP](../README.md);
najprej dokončajte iskanje po dokumentaciji. Znati morate brati Python,
izvajati ukaze ter prepoznavati orodja MCP in objekte JSON. Račun v oblaku
ali ključ API-ja modela nista potrebna.

## Učni cilji

Po tej lekciji boste znali:

- Pojasniti, zakaj izgubljeni odgovor ne dokazuje, da zapis ni uspel.
- Razlikovati ključ operacije od ID-ja zahteve, opravila ali zahtevka.
- S priloženimi testi primerjati slepi ponovni poskus z varovanim ponovnim poskusom.
- Odločiti se, kdaj uskladiti rezultat in kdaj se ustaviti namesto ponavljanja.
- Razlikovati obnovitev protokola za opravila, naročnine in napredek od
  obnovitve v lastnem stranskem sistemu.

## Zakaj časovna omejitev pomeni »izid ni znan«

Predpostavimo, da odjemalec pokliče `create_support_ticket` s ključem operacije
`op-login-ticket-0001`. Ključ operacije je stabilen identifikator za eno
predvideno dejanje, ki se znova uporabi, če je treba dejanje ponoviti:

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

Povezava odpove po tem, ko je zahtevek shranjen, vendar še preden prispe rezultat.
Odjemalec ve samo, da odgovor manjka. Ne ve pa, ali manjka tudi
zahtevek. Če znova uporabi ključ operacije, lahko orodje poišče in vrne
`T-0001` namesto ustvarjanja `T-0002`.

## Kaj počne stranski sistem za zanesljivost

Stranski sistem za zanesljivost je aplikacijska koda, ki ob orodju hrani stanje
za obnovitev. Lahko je knjižnica, vmesna programska oprema, storitev, podprta z bazo podatkov, ali preprosto
del izvedbe orodja. Ni nujno, da gre za ločen proces,
in ni funkcija protokola MCP.

Stranski sistem ima štiri naloge:

1. pred klicem zunanjega sistema shrani predvideno dejanje;
2. dovoli, da dejanje prevzame samo en izvajalec;
3. si zapomni dovolj stanja za obnovitev po sesutju; in
4. ob negotovem izidu preveri zunanji sistem.

V MCP `2026-07-28`, MCP nima
seje na ravni protokola, zato je ključ operacije običajen argument orodja,
podprt z obstojnim stanjem aplikacije. Isti vzorec deluje tudi v starejših
različicah MCP.

## Štirje ID-ji za različne namene

Ti identifikatorji so povezani, vendar niso medsebojno zamenljivi:

| Identifikator | Kaj identificira | Se ohrani pri ponovnem poskusu? |
| --- | --- | --- |
| ID JSON-RPC | Eno zahtevo in odgovor | Ne; uporabite nov ID zahteve |
| ID opravila MCP | Eno dolgotrajno opravilo | Da; ohranite ga za preverjanje stanja |
| Ključ operacije | Eno predvideno dejanje | Da; znova ga uporabite za to dejanje |
| ID zahtevka | Shranjeni rezultat | Da; vrnite ga po preverjanju |

Obvestila o napredku in kontekst sledenja pomagajo opazovati zahtevo.
Preklic zahteva, da se delo ustavi. Noben od teh mehanizmov ne prepreči podvojenega zahtevka.

## Vzpostavite zaščito

Ključ operacije ustvarite pred prvim klicem orodja in ga shranite skupaj z
delovnim tokom. Pri vsakem poskusu ustvarjanja istega predvidenega zahtevka uporabite isti ključ:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Za drug predvideni zahtevek ustvarite nov ključ. V produkciji ustvarite neprozorno,
neugibljivo vrednost, namesto da bi v ključ vstavili podatke o stranki.

Tukaj je predlagana definicija orodja MCP za prilagojevalnik, ki uporablja pomožno funkcijo.
Spodnja vaja kliče običajne metode Pythona: te definicije ne registrira,
ne preverja teh shem in ne izpostavlja končne točke MCP za prenos sporočil.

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

Identiteta preverjenega klicatelja izhaja iz konteksta strežnika, ne iz
vnosa orodja, ki ga poda model. Vsako shranjeno operacijo omejite na:

- tega klicatelja, najemnika ali storitveni račun;
- ime in različico orodja; in
- zgoščeno vrednost normaliziranih vhodnih podatkov, ki določajo zunanje dejanje.

Zgoščena vrednost vhoda odgovarja na preprosto vprašanje: »Ali ta ponovni poskus zahteva isti
zahtevek?« Če ključ že pripada drugemu naslovu, klic zavrnite.
Vrnitev prejšnjega rezultata za spremenjeni vhod bi prikrila napako v pogodbi.

Zahtevek shranite z eno samo atomsko operacijo baze podatkov. »Atomsko« pomeni, da dva izvajalca
ne moreta hkrati opaziti praznega zapisa in oba postati njegova lastnika. Zaklep, lokalen za proces,
ne zadostuje, če lahko ponovni poskus prejme drug primerek strežnika.

Delovni tok ustvari ključ, ko je dejanje `planned`. Vzorec nato
shrani ta stanja:

- `claimed`: en izvajalec si je rezerviral operacijo;
- `completed`: sistem za zahtevke je vrnil rezultat; in
- `verified`: branje iz sistema za zahtevke potrdi rezultat.

Po sesutju je lahko shranjeno stanje še vedno `claimed` tudi po tem, ko je bil zahtevek
ustvarjen. Vsak nezaključen zahtevek obravnavajte kot negotov, dokler ga ne razjasnijo zunanji dokazi. Ne predpostavljajte, da
pomeni »nič se ni zgodilo«. `claimed` pomeni »nič se ni zgodilo«.

## Pred ponovnim poskusom obnovite stanje

Ko klic orodja spodleti, pred pošiljanjem novega zunanjega zapisa ugotovite, kaj je znano:
Če preverjanje ne uspe, še preden je poklican API za zahtevke, gre za znano napako.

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

Ne ponavljajte istega neveljavnega vhoda: najprej ga popravite. Če popravek spremeni
predvideni zahtevek, za to novo dejanje ustvarite nov ključ.
Če je zahteva morda dosegla sistem za zahtevke, najprej uskladite stanje.

Uskladitev pomeni primerjavo shranjenega zahtevka z avtoritativnim zapisom
zahtevka. Vrnite obstoječi zahtevek, če najdete natanko en ujemajoč se zapis.
Poskus ponovite le, če je zanesljivo ugotovljeno, da zahtevka ni, in če pogodba nadaljnjega sistema
zagotavlja varnost novega poskusa.
»Ni najdeno« ni vedno zanesljiv dokaz. Ponudnik z iskanjem, ki zagotavlja le končno

doslednost, lahko potrebuje omejeno čakanje in ponovno preverjanje. Če sistema ni mogoče
preiskati, če daje nasprotujoče si rezultate ali če ni mogoče varno odpraviti podvojitve pri novem
poskusu, se ustavite in sporočite
. Takšna ustavitev se včasih imenuje `outcome unknown`»varno zapiranje«: delovni tok noče ugibati.
»varno zapiranje«: delovni tok noče ugibati.

## Dokazi, opravila in preklic

Odgovor orodja pove, kaj je orodje sporočilo. Shranjena kontrolna točka pove, kaj je
zabeležil delovni tok. Najmočnejši dokaz prihaja iz sistema, ki je lastnik
rezultata: v tem primeru iz branja sistema za zahtevke, ki najde natanko en
ustrezen zahtevek.

Dokaz prilagodite tveganju. ID sporočila ponudnika lahko zadostuje za
obvestilo z majhnim tveganjem. Za plačila, uvajanja in uničevalna dejanja boste morda
potrebovali dokaz o stanju pri ponudniku, v glavni knjigi ali ročni pregled.

Razširitev MCP Tasks dopolnjuje ta vzorec pri dolgotrajnem delu. ID opravila
omogoča odjemalcu, da po prekinitvi nadaljuje preverjanje stanja, vendar ne identificira
in ne odstranjuje dvojnikov samega zahtevka. Ko uporabljate Tasks, so identitete
povezane takole:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Preklic je sodelovalen, ne pa povrnitev sprememb. Zahtevek je lahko ustvarjen
tudi po potrditvi preklica, zato je treba negotov izid še vedno
uskladiti.

## Obnovitev glede na način čakanja

Stranski sistem odgovarja na eno vprašanje: ali je bil moj zapis izveden? MCP 2026-07-28 odjemalcu ponuja še tri
načine čakanja na delo, pri čemer vsak odpove drugače. Nobeden od njih
ne odgovori na to vprašanje namesto vas:

| Vzorec | Mehanizem MCP | Uporabljeni tok | Kdo ga zažene | Kaj se zgodi ob napaki | Kaj odjemalec naredi naslednje | Vaja |
| --- | --- | --- | --- | --- | --- | --- |
| **Vprašaj znova pozneje** | Razširitev Tasks, `io.modelcontextprotocol/tasks`: izbirna razširitev Beta, ki jo omogočite sami, ne pa jedro protokola. Klic vrne ID opravila, ki ga lahko preverjate z `tasks/get`. | Noben tok ne ostane odprt. Vsako preverjanje stanja je ločena zahteva. | Odjemalec navede razširitev. Strežnik za vsako zahtevo posebej odloči, ali bo vrnil opravilo. | Zahteva za `tasks/cancel` je potrjena, ko je opravilo še vedno `working`. | ID opravila hranite skupaj s ključem operacije. Po preklicu pred novim zapisom uskladite stanje. | [Vaja Tasks](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Obvesti me, ko se katalog spremeni** | Jedro `subscriptions/listen`. | Dolgotrajni odzivni tok zahteve za poslušanje. | Odjemalec, ki navede vrste obvestil, ki jih želi prejemati. | Tok se konča brez rezultata. Sprememba, ki nastane med prekinitvijo, se ne predvaja znova. | Znova začnite poslušati z novim ID-jem zahteve, nato pa znova preberite zapis, od katerega ste odvisni. | [Vaja z naročninami](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Povej mi, kako napreduje ta zahteva** | Jedro `notifications/progress` za zahtevo `progressToken`. | Odzivni tok te zahteve. | Odjemalec, ki pošlje `progressToken`. Strežnik se odloči, ali bo poročal. | Odgovor se izgubi po izvedbi zapisa. | Pošljite novo zahtevo z novim ID-jem zahteve in **istim** ključem operacije. | [Vaja z naročninami](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Obe plasti naj ostaneta ločeni:

- **Mehanizmi protokola** določajo, katero zahtevo, tok ali ročico uporabite naslednjič.
  Izgubljenega odgovora ni mogoče nadaljevati: »Prekinjen odzivni tok povzroči izgubo zahteve v teku; odjemalci
  JO **MORAJO** znova poslati kot novo zahtevo z novim ID-jem zahteve
  « ([dnevnik sprememb](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Če želite po prekinitvi toka poslušanja še naprej prejemati spremembe, odprete novega,
  ID opravila pa vam omogoča, da znova preverite stanje.
- **Lokalna obnovitev stranskega sistema** je inženirska praksa: ključ operacije,
  atomski zahtevek, uskladitev z avtoritativnim sistemom in ustavitev, kadar
  izid ni znan. Samo ta plast prepreči, da bi ponovni poskus ustvaril
  `T-0002`. Izvaja se v vaši kodi, ne glede na delovanje protokola.

Spodnji sledi izvirata iz dejanskih zagonov vaj prek prenosov v pomnilniku, zato
ne prikazujeta prave prekinitve omrežne povezave. Lekcija o
[pretakanju v realnem času](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
vsako prikaže v celoti, skupaj z ukazi za zajem in preverjanje.
Vsak izsek prikazuje eno vrstico na sporočilo, pri čemer `->` označuje smer od odjemalca do strežnika, `<-`
smer od strežnika do odjemalca, `XX` odgovor, ki ga je posredovalni testni sistem zavrgel, in `#` to, kar je
videla odjemalska aplikacija. Izseki izpuščajo `jsonrpc`, metapodatke zahteve in
nekatera polja rezultatov; lekcija navaja vse izpuščene dele.

### Potrditev preklica ne povrne sprememb

Iz datoteke [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
v kateri `<taskId>` zakrije naključni ID:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Kaj prikazuje:** strežnik je potrdil preklic, vendar je naslednje preverjanje stanja še vedno
pokazalo `working`. Specifikacija
[Tasks](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
določa, da stanje "**LAHKO** ostane `working` (ali kakšno drugo nezaključno stanje)
po potrditvi, in **LAHKO** sčasoma doseže končno stanje, ki ni
`cancelled` , če je bilo delo končano, preden je preklic lahko začel učinkovati.« Če bi
šlo za zapis zahtevka, bi še vedno morali uskladiti stanje.

### Zamujena sprememba se ne predvaja znova

Iz datoteke [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
po tem, ko se je povezava `A`prekinila med tokom poslušanja `listen-1` :

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Kaj prikazuje:** novi tok ima nov ID in novo potrditev, vendar
zapis, ki je bil izveden, ko ni bil odprt noben tok, prispe samo z branjem.
Obvestilo obravnavajte kot namig za branje avtoritativnega sistema, ne pa kot
dnevnik sprememb.

### Za izgubljeni odgovor uporabite isti ključ operacije

Iz datoteke [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
v kateri testni posredovalnik zavrže odgovor na zahtevo s ključem `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Kaj prikazuje:** to je `T-0001` primer v resničnih sporočilih MCP. Zapis
je bil izveden, preden se je odgovor izgubil. Ponovni poskus je nova zahteva z (ID-jem 4) in istim
ključem operacije, zato strežnik vrne prvotni izid, namesto da bi dodal
drugo opravilo. `-32001` je lastna koda časovne omejitve SDK-ja Python, ne napaka specifikacije.

## Izvedite vajo z vbrizgavanjem napak

Vzorec uporablja dve datoteki SQLite: ena predstavlja shrambo operacij, druga pa
zunanji sistem za zahtevke. Transakcija ne zajema obeh datotek.
Napaka se vbrizga po potrditvi zahtevka, vendar preden stranski sistem
zabeleži dokončanje.

Neposredna metoda Python sprejme `caller_id` kot nadomestek za preverjeni
kontekst strežnika. Ne dodajajte `caller_id` v shemo vhoda MCP, ki jo nadzoruje model
.

Pred izvajanjem testov napovejte rezultat:

| Pot | Rezultat po ponovnem poskusu | Število zahtevkov |
| --- | --- | --- |
| Slepi ponovni poskus | Ustvari `T-0002` po izgubi odgovora za `T-0001` | 2 |
| Zaščiten ponovni poskus | Poišče in vrne `T-0001` | 1 |

Namestite Python 3.13 z njegovim standardnim `sqlite3` modulom. V korenski mapi repozitorija
zaženite:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

V sistemu Windows isti ukazi delujejo v lupini PowerShell; po potrebi zamenjajte
`python` z `py -3.13`. Ukaz se konča z `Ran 6 tests` in `OK`.
Ustvari začasne datoteke SQLite in jih po preizkusih odstrani.

Če Python ni najden, namestite Python 3.13 in znova odprite terminal. Če ukaz
sporoči `No module named 'sqlite3'`, uporabite namestitev Pythona, ki
vključuje SQLite. Če preizkusi niso najdeni, preverite, ali je trenutna mapa
`08-BestPractices/reliability-sidecars/python` in znova zaženite ukaz.

Šest preizkusov pokaže, da:

1. slepi ponovni poskus ustvari dvojnik;
2. izguba odziva in ponovni zagon iz trajnega zahtevka obnovita eno vstopnico;
3. preverjeni ponovni poskus znova uporabi shranjeni rezultat;
4. spremenjeni vhodni podatki ali nasprotujoči si zunanji dokazi so zavrnjeni;
5. obstoječi zahtevek brez zunanjih dokazov se varno ustavi; in
6. sočasni zahtevki dodelijo lastništvo enemu udeležencu, ne da bi poslabšali preverjeni rezultat.

Odprite vzorec:

- [Implementacija v Pythonu](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministični preizkusi](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Sledite `test_guarded_retry_reconciles_after_response_loss` v datoteki s preizkusi:
ugotovite, kje prvi klic izgubi svoj odziv, kje znova zagnani stranski proces
znova uporabi ključ ter poiščite trditve o številu vstopnic in končnem stanju. Primerjajte
ga z `test_naive_retry_repeats_a_committed_effect`. Nato pojasnite, zakaj bi nov
ključ za isto dejanje izničil zaščito.

Preverite svojo razlago: prvi klic po ustvarjanju vstopnice pusti trajen `claimed` zapis
. Znova zagnani stranski proces najde vstopnico z istim
ključem, vrne `T-0001`in zabeleži `verified`; število vstopnic ostane
ena. Nov ključ označuje drugo operacijo in ne more obnoviti tega zahtevka.

Zdaj sledite `test_existing_claim_without_evidence_does_not_repeat_effect` in
`test_same_key_with_different_input_is_rejected`. Za vsakega zapišite
shranjeno stanje ali spremenjene vhodne podatke, sproženo izjemo in to, ali je ustvarjena druga
vstopnica. Primerjajte svoje zapiske s trditvami: negotov zahtevek
sproži `OperationInProgress`, spremenjeni vhodni podatki sprožijo `OperationKeyConflict`,
in noben primer ne upravičuje ustvarjanja dodatne vstopnice. Preizkus spora preveri tudi, ali neusklajeni zunanji dokazi sprožijo
. `ReconciliationConflict`.

Na koncu skicirajte, kako bi lahko vaša lastna operacija pisanja poiskala
zapis na ciljnem sistemu z uporabo ključa operacije. Če ciljni sistem ne more ugotoviti, ali je
dejanje izvedel, opišite, kako boste negotov izid sporočili
upravljavcu, namesto da bi ugibali.

Vzorec namerno izpušča zakupa za zastarele zahtevke. Politika prevzema v produkcijskem okolju
potrebuje časovno omejen zakup, atomski prenos lastništva in dodatno zunanje
preverjanje pred izvedbo.

## Izbirna skupnostna implementacija

Agent Enhancer Utilities je ena od skupnostnih implementacij tega
vzorca na ravni aplikacije. Njegov načrtovalnik izbere pristop za obnovitev, njegova
kontrolna točka pa beleži stanja zahtevkov in negotovih rezultatov. Orodje domene ali strežnik MCP
še vedno izvede in preveri dejansko dejanje. Ta storitev ni del
specifikacije MCP in za to lekcijo ni potrebna.

| Koncept lekcije | Komponenta Agent Enhancer | Pomembna omejitev |
| --- | --- | --- |
| Načrt obnovitve | `workflow-guard-planner` | Ne kliče orodja domene |
| Zahtevek in obnovitev | `workflow-checkpoint` | `external_proof` ostane `false` |
| Natančno ponovno predvajanje stranskega procesa | `lab.invoke_tool` | Uporablja ločen ključ idempotentnosti |
| Preveri dejansko dejanje | Iskanje na ciljnem sistemu/branje nazaj | Upravlja ga MCP domene |

Za natančen ponovni poskus enega klica stranskega procesa `lab.invoke_tool` sprejme zunanji
`idempotency_key`. Ta ključ označuje klic stranskega procesa; ni
poslovni ključ idempotentnosti, `operation_key` ki se uporablja za vstopnico.

Označena javna pogodba in izbirni primer z omrežno povezavo sta na voljo
tukaj:

- [Pogodba za stranski proces za zanesljivost v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Primer načrtovalnika in navidezne domene](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Te povezave prikazujejo vzorec za aplikacije. Ne trdijo, da je
gostovana storitev skladna z MCP `2026-07-28`, stanje kontrolne točke pa nikoli ne šteje
kot zunanji dokaz o vstopnici.

## Kontrolni seznam za produkcijsko okolje

- [ ] Ustvarite in shranite ključ operacije pred prvim poskusom zunanjega klica.
- [ ] Ključ povežite s klicateljem, različico orodja in zgoščeno vrednostjo normaliziranih vhodnih podatkov.
- [ ] Zavrnite spremenjene vhodne podatke, če je ključ že uporabljen.
- [ ] Z atomsko operacijo v skupni shrambi dodelite lastništvo enemu udeležencu.
- [ ] Ključ posredujte ponudniku v nadaljnji obdelavi, če podpira idempotentnost.
- [ ] Pred naslednjim zapisom razrešite negotove izide.
- [ ] Preverjene rezultate in dokaze hranite skozi celotno obdobje ponovnih poskusov.
- [ ] Ustavite se in zahtevajte pregled, kadar zunanjega izida ni mogoče varno ugotoviti.

## Povzetek in naslednji koraki

Po poteku časovne omejitve je izid zapisa neznan. Ključ operacije ohranite nespremenjen,
preverite zapis na ciljnem sistemu in se ustavite, če dokazov ni ali si
nasprotujejo. Lokalni vzorec prikazuje obnovitev na ravni aplikacije, ne pa končne točke MCP
ali celovite implementacije za produkcijsko okolje.

Prejšnje: [Najboljše prakse pri razvoju MCP](../README.md).
Naslednje: [Študije primerov](../../09-CaseStudy/README.md).

## Viri

- [Specifikacija MCP `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [Smernice MCP za `2026-07-28` orodja](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [Razširitev MCP Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Naročnine `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [Preklic `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [Dnevnik sprememb `2026-07-28` specifikacija JSON-RPC 2.0](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Specifikacija JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
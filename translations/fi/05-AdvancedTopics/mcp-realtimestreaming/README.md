# Käsittele reaaliaikaisia tietoja MCP&#58;n kautta

> Tämä oppitunti perustuu versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Suoritettavat esimerkit käyttävät Pythonia **3.13.17** ja `mcp` **2.3.0** tiedostosta
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Vaihe 5 · Edistynyt · Arvioitu kesto 60–120 minuuttia**, ilman asennusta, latauksia
ja pilvipalveluiden käyttöönottoa&#46; Suorita ensin [Moduuli 09](../../09-CaseStudy/README.md)
ja valmistele [paikallinen testiympäristö](../README.md#run-and-validate).
Välittäjä on palvelu, joka vastaanottaa ja jakaa tapahtumia sovellusten välillä&#46;
Pulsar&#45;tilaus määrittää, miten kuluttajat jakavat viestit ja kuittaavat ne&#46;
Palvelimelta lähetettävät tapahtumat (SSE) ovat tapa, jolla palvelin lähettää tapahtumia HTTP&#58;n kautta&#46;

## Oppimistavoitteet

- Erota välittäjän tietovirta MCP&#45;vastausten virrasta&#46;
- Käsittele rajattu tapahtumaerä pyyntökohtaisen edistymisen avulla&#46;
- Sovella takapainetta, peruutusta, järjestystä ja uudelleentoiston käytäntöjä&#46;
- Valitse tehtävätunnisteen, tilauksen ja pyynnön edistymisen välillä sekä
  palauta toiminta kunkin virheestä&#46;
- Suunnittele Kafka&#45;/tai Pulsar&#45;integraatio yhteentoimivan MCP&#45;päätepisteen taakse&#46;

## Suorita esimerkki

Aloita tiedostosta `stream_observations` tiedostossa
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)&#46; Se käsittelee 1–10
synteettistä havaintoa, raportoi edistymisestä jokaisen jälkeen ja palauttaa lopuksi
rakenteisen tuloksen&#46; Synteettiset arvot ovat nimenomaisia testiarvoja, eivät
tuotantokäytössä käytettävä vararatkaisu välittäjän vikatilanteessa&#46;

Komennolla `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

testi kutsuu virallisen SDK&#58;n kautta, tarkistaa havaintojen järjestyksen ja
kolme edistymispäivitystä sekä tarkistaa lopullisen `resultType: "complete"`.
Etsi asiakkaan tulosteesta tulos, joka sisältää kolme havaintoa, joiden
sekvenssiarvot ovat `0`, `1`, ja `2`&#46; Jos Python&#45;tuonti epäonnistuu, aktivoi
ympäristö [moduulin asennusohjeiden](../README.md#run-and-validate).
Jono&#45; [sovitin](../../../../05-AdvancedTopics/samples/queue_transport.py) havainnollistaa rajattuja
yhden viestin jonoja ja determinististä siirtokerroksen siivousta&#46;

## Kolme erilaista virtaa

| Virta | Tarkoitus | Kesto |
| --- | --- | --- |
| Välittäjän aihe | Pysyvät tapahtumat ja tarkistuspisteet | MCP&#58;stä riippumaton |
| Työkalun vastaus/edistyminen | Raportoi yhden toiminnon työskentelystä | Kyseinen pyyntö |
| `subscriptions/listen` | Käyttöönotetut muutosten ilmoitukset | Yksi POST&#45;virta |

Älä lähetä mielivaltaista telemetriaa MCP&#58;n resurssimuutosilmoituksina äläkä pidä
työkalupyyntöä avoinna ikuisesti yleisenä välittäjätilauksena&#46; Tarjoa sen sijaan rajattuja
kyselyitä, tilannekuvia tai palvelimen luomia kohdistinkahvoja, jotka sopivat
sovellukseen&#46; Kahvojen on vanhennuttava, oltava peruutettavissa ja niiden käyttö on valtuutettava joka kerta&#46;

MCP&#58;ssä ei ole koko yhteyden kattavaa alustusta tai protokollaistuntoa&#46; Katkennut
vastausvirta hukkaa keskeneräisen pyynnön; nykyinen Streamable HTTP ei jatka virtaa
SSE&#45;tapahtumien tunnisteiden tai `Last-Event-ID`avulla&#46; Sovelluksen kohdistin voi
tukea tarkoituksellista uudelleentoistoa, mutta se ei mahdollista siirtokerroksen jatkamista&#46;

## Kysy myöhemmin uudelleen, kerro kun se muuttuu tai kerro, miten sillä menee

Kun asiakas ei voi vain odottaa vastausta, se esittää yhden kolmesta
kysymyksestä&#46; MCP 2026&#45;07&#45;28 vastaa kuhunkin eri mekanismilla, ja jokainen
niistä vikaantuu eri tavalla&#46; Valitse mekanismi esittämäsi kysymyksen, älä sanan
&#34;virtautus&#34; perusteella&#58;

| Malli | MCP&#45;mekanismi | Käytettävä virta | Käynnistäjä | Mitä vikatilanteessa tapahtuu | Mitä asiakas tekee seuraavaksi | Harjoitus |
| --- | --- | --- | --- | --- | --- | --- |
| **Kysy myöhemmin uudelleen** | Tasks&#45;laajennus, `io.modelcontextprotocol/tasks`&#46; Se on käyttöön otettava Beta&#45;laajennus, ei protokollan ydinosa&#46; Kutsu palauttaa tehtävätunnisteen; sen jälkeen käytät `tasks/get`, `tasks/update`&#58;tä ja `tasks/cancel`. | Avoimia virtoja ei ole&#46; Jokainen kysely on lyhyt pyyntö, jolla on oma vastauksensa&#46; | Asiakas ilmoittaa käyttävänsä laajennusta&#46; Palvelin päättää pyyntökohtaisesti, palauttaako se tunnisteen&#46; | Toisen kutsujan `tasks/get` saa vastaukseksi `-32602`&#46; `tasks/cancel` kuitataan tehtävän ollessa yhä `working`. | Tallenna tehtävän tunniste pysyvään tallennustilaan ja kysy tilaa `pollIntervalMs` väliajoin, kunnes tehtävä saavuttaa päätetilan&#46; | [Tasks&#45;harjoitus](../mcp-tasks/README.md#run-the-lab) |
| **Kerro, kun luettelo muuttuu** | Ydinosa&#58; `subscriptions/listen`, ja suodattimet, kuten `toolsListChanged` tai `resourceSubscriptions`, kuittaus sekä tilauksen tunnisteella merkityt ilmoitukset&#46; | Kuuntelupyynnön oma pitkäikäinen vastausvirta&#46; | Asiakas nimeämällä haluamansa ilmoitustyypit&#46; | Virta päättyy ilman `subscriptions/listen` tulosta&#46; Käyttökatkon aikana tapahtunutta muutosta ei toisteta&#46; | Aloita kuuntelu uudella pyynnön tunnisteella, odota uutta kuittausta ja lue sitten uudelleen tarvitsemasi tiedot&#46; | [Tilausharjoitus](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Kerro, miten tämän pyynnön käsittely etenee** | Ydinosa&#58; `notifications/progress`, joka vastaa pyynnön lähettämään `progressToken` tunnisteeseen, kohdassa `_meta`. | Kyseisen yksittäisen pyynnön vastausvirta&#46; | Asiakas lähettämällä `progressToken`&#46; Palvelin päättää, raportoiko se edistymisestä&#46; | Vastaus katoaa edistymisen päästyä tasolle 2/2&#46; Mikään ei jatka virtaa eikä toimita vastausta uudelleen&#46; | Lue tulos uudelleen tai lähetä uusi pyyntö uudella pyynnön tunnisteella&#46; Lisää kirjoitustoimintoon toimintotunniste&#46; | [Tilausharjoitus, kutsuvirta](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Voit käyttää niitä yhdessä&#46; Tilausharjoituksessa kuunteluvirta pysyy avoinna
samalla, kun se kutsuu edistymisestä raportoivaa työkalua, ja asiakas erottaa nämä kaksi
toisistaan tunnisteilla `subscriptionId` ja `progressToken`.

### Tallenna jäljet ja tarkista ne

Kukin alla oleva virhejälki on peräisin harjoitusten oman palvelinkoodin todellisesta suorituksesta,
ei käsin kirjoitetusta esimerkistä&#46; [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) suorittaa
kunkin skenaarion erillisessä Python&#45;prosessissa, tallentaa jokaisen viestin ja aiheuttaa
yhden virheen&#46; Suorita komento `05-AdvancedTopics/mcp-realtimestreaming/traces`, jotta voit tallentaa&#58;

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` suorittaa molemmat harjoitukset uudelleen ja vertaa uutta tallennetta tallennettuihin
testitiedostoihin&#46; Se tulostaa `Checked 3 fixtures: a fresh capture of each lab matches.`
Suorita komentosarja ilman valitsinta `--check` päivittääksesi testitiedostot harjoituksen muuttuessa&#46;
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) lukee vain tallennettuja testitiedostoja, joten se
ei tarvitse verkkoyhteyttä&#46; Se päättyy tulokseen `Ran 19 tests` ja `OK`, ja jokainen testi on
nimetty tarkistamansa väitteen mukaan, kuten
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Kukin ote on tiivistetty siten, että viestiä kohti on yksi rivi&#58;

- `->` tarkoittaa asiakkaalta palvelimelle, `<-` palvelimelta asiakkaalle ja `XX` on palvelimen
  viesti, jonka testirele pudotti&#46;
- `#` rivit näyttävät, mitä asiakassovellus näki tai minkä vaiheen harjoitus suoritti&#46;
- Otteista on jätetty pois `jsonrpc`, pyyntökohtainen `_meta` (protokollaversio,
  asiakkaan tiedot ja ominaisuudet), välimuistivihjeet, TTL&#45;arvot, tehtävän aikaleimat,
  `isError: false`, sisältö `type`sekä resurssin `uri` ja `mimeType` lukutuloksissa&#46; Niistä on jätetty pois myös
  &#45; ja `server/discover` &#45;vaihdot&#46; Mukana ovat `tools/list`
  ja tilaustunniste&#46; Testitiedostoissa `progressToken` ovat kaikki viestit, ja
  tarkistaa jokaisen otteen rivin niitä vasten&#46; `test_readme_excerpts_come_from_the_fixtures`
  Virhejälki&#58; kysy myöhemmin uudelleen

### Lähde&#58;

tasks&#45;ask&#45;again&#45;later&#46;json [tallennettu lähteestä](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
Pythonin Tasks&#45;harjoitus [muistinsisäisen Streamable HTTP&#58;n kautta&#46; Jokainen](../mcp-tasks/solution/python/README.md)
&#45; ja `->` &#45;pari muodostaa yhden POST&#45;pyynnön ja sen `<-` HTTP&#45;vastauksen&#46; Alice ja Bob ovat erillisiä asiakkaita, joilla on omat bearer&#45;tunnisteensa,
joten kummankin pyynnön tunniste alkaa arvosta 1, ja
korvaa satunnaisen tehtävätunnisteen; testitiedosto ei koskaan tallenna `server/discover`. `<taskId>`
otsaketta&#46; `Authorization`
Mitä tämä osoittaa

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

**tehtävätunniste ei ole tunnistetieto, eikä peruutuksen:** kuittaus tarkoita työn päättymistä&#46; Bobin pyyntö evätään, ja Alicen tehtävä
pysyy tilassa
, kunnes myöhempi kysely näyttää tilan `working` Kun kyseessä on `cancelled`.

vastaus, `tasks/get` kuvaa itse vastausta, `resultType: "complete"` ja
kuvaa tehtävää&#46; Nämä säännöt ovat peräisin `status` Tasks&#45;määrityksestä
[Tehtävän peruuttaminen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [&#34;Palvelimen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  ON **kuitattava pyyntö tyhjällä** tuloksella, jos se onnistuu&#46;&#34; Tehtävän havaittava tila
  VOI "**pysyä tilassa** tai jossakin muussa `working` (ei&#45;päätetilassa
  kuittauksen jälkeen&#46;&#34; &#34;Peruuttaminen on) yhteistyöhön perustuvaa&#46;
  **Pyyntö ilmaisee aikeen, ja palvelin päättää,**: noudattaako se sitä ja milloin&#46;&#34;
  Turvallisuusnäkökohdat
- [&#34;Palvelinten](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  ON **tarkistettava todennus ja valtuutus jokaisessa** tehtävään liittyvässä pyynnössä sen varmistamiseksi, että asiakkaalla on oikeus
  käyttää tehtävää&#46;&#34;
  Tehtävän tilan kysely
- [&#34;Asiakkaiden](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  TULISI **tallentaa tehtävätunnisteet pysyvään tallennustilaan, jotta tilan kyselyä voi** jatkaa kaatumisen tai uudelleenkäynnistyksen jälkeen&#46;&#34;
  Jos kyseessä on &#34;virheellinen tai olematon

&#34;, määrityksen `taskId`protokollavirheissä
[sanotaan&#58; &#34;Palvelinten](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
ON **palautettava tämä virhe tilanteessa** &#34;, eli `tasks/get`&#46; `-32602`Määrityksessä ei määritellä virhettä toisen kutsujan tehtävälle&#46; Saman
palauttaminen on harjoituksen
`-32602` käytäntö
[, jotta kutsuja ei voi](../mcp-tasks/README.md#practice-in-this-lab)saada selville, onko jonkun muun tehtävä olemassa&#46; Määritys sallii asiakkaan myös lopettaa
tilan kyselyn, kun se kutsuu toimintoa
&#46; Jos tuloksella on sinulle merkitystä, jatka `tasks/cancel`tilan kyselyä&#58; työ voi yhä valmistua tilaan
Virhejälki&#58; kerro, kun luettelo muuttuu `completed`.

### Lähde&#58;

subscriptions&#45;catalog&#45;changes&#46;json
[tallennettu lähteestä](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
tilausharjoitus [virallisen SDK&#58;n muistinsisäisten virtojen kautta, jotka kuljettavat samat viestit kuin](../../03-GettingStarted/19-subscriptions/README.md)
stdio&#46;
, ja `A`, `writer`ovat kolme asiakasyhteyttä samaan palvelimeen ja `B` yksi taulu&#46; Pyynnön tunnisteet ovat SDK&#58;n omia, eikä mitään ole peitetty&#46;
Mitä tämä osoittaa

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

**uusi kuunteluvirta saa uuden tunnisteen ja uuden:** kuittauksen, mutta ei väliin jäänyttä muutosta&#46; Asiakas saa tiedon
muutoksesta vain lukemalla taulun uudelleen; sen versio vaihtui arvosta
`Missed during disconnect` 0 arvoon 1&#46;
Nämä säännöt ovat peräisin sivulta

Subscriptions
[&#58;](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
Kuittaus

- [&#34;Palvelimen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  ON **lähetettävä** tilauksen tunnisteen sisältävänä `notifications/subscriptions/acknowledged` ensimmäisenä viestinä kohdassa
  Hallitseva sulkeminen `_meta` kuljetus, joka sulkeutuu ilman valmistumisvastausta, &#34;ilmaisee odottamattoman
  `io.modelcontextprotocol/subscriptionId`".
- [katkeamisen, jonka asiakas VOI käsitellä aiheena](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  yhdistää uudelleen&#46;&#34; stdio&#45;yhteydessä &#34;asiakkaan
  ON **lähetettävä uudelleen** tilausten uudelleenmuodostamiseksi – palvelin ei säilytä tilaustietoja
  yhteyksien katkeamisen yli&#46;&#34; **Uusi virta ei toimita väliin jäänyttä muutosta uudelleen, joten asiakas pääsee ajan tasalle lukemalla tiedot uudelleen** uuden kuittauksen jälkeen&#46; Harjoitus tilaa yhden resurssin päivitykset&#46; Käytössä ovat `subscriptions/listen` samat
  , ja
  suodattimet käyttävät samaa kuunteluvirtaa, kuittausta ja palautumista, mutta tässä jäljessä niitä ei testata&#46;

Virhejälki&#58; kerro, miten tämän pyynnön käsittely etenee
Lähde&#58;
progress&#45;request&#45;status&#46;json `toolsListChanged`, `promptsListChanged`tallennettu tilausharjoituksen
`resourcesListChanged` &#45; ja
työkaluista

### samoissa muistinsisäisissä virroissa&#46; Yhteydellä

on jo avoin kuunteluvirta [&#46; Rele pudottaa kaksi vastausta&#58;](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
tulos `import_tasks` molempien edistymisilmoitusten jälkeen ja avaimella varustetun `add_task` vastauksen&#46; SDK&#58;n
yhden sekunnin aikakatkaisu ilmoittaa sitten virheestä `C` Mitä tämä osoittaa
`listen-1` edistyminen saavutti tason 2/2, mutta vastaus ei koskaan saapunut, joten `import_tasks` Tämä ominaisuus näyttää edistymisen arvossa 2/2, mutta vastaus ei koskaan saapunut, joten
tämä pyyntö ei saanut vastausta&#46; `add_task`Mitä tämä osoittaa
edistyminen saavutti 2/2, mutta vastaus ei koskaan saapunut, joten `-32001`.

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

**Tuloksena on, että:** edistyminen saavutti tason 2/2, mutta vastaus ei koskaan saapunut, joten
Edistyminen kertoi asiakkaalle, että työ oli käynnissä, ei sitä, miten se päättyi. Asiakas
saa tietää tuonnin tuloksen lukemalla ja yrittää kirjoitusta uudelleen uutena pyyntönä
(ID 4, ei 3) samalla toimintoavaimella, jota palvelin ei sovella
kahdesti.

Nämä säännöt ovat peräisin määrityksestä:

- [Muutosloki, merkittävä muutos 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Pyyntökohtaiset ilmoitukset, kuten `notifications/progress` ja
  `notifications/message` kulkevat edelleen niiden
  pyyntöjen vastausvirrassa, joihin ne liittyvät, eivätkä `subscriptions/listen` virrassa".
- [Muutosloki, merkittävä muutos 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  "Rikkinäinen vastausvirta kadottaa käynnissä olevan pyynnön; asiakkaiden **MUST**
  lähettää se uudelleen uutena pyyntönä ja uudella pyyntötunnuksella".
- [Edistyminen](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  "Edistymisilmoitusten **MUST** lakata valmistumisen jälkeen".
- [Peruutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  stdio:ssa: "Asiakkaan **MUST** lähettää `notifications/cancelled`
  ilmoitus, jossa viitataan pyyntötunnukseen." Streamable HTTP:ssä "SSE-vastausvirran sulkeminen
  on peruutussignaali."

Näissä muistissa olevissa virroissa, kuten stdio:ssa, kuuntelun päivitys ja edistyminen
jakavat saman kanavan; `subscriptionId` ja `progressToken` pidä ne erillään. Streamable HTTP:ssä
edistyminen kulkisi `tools/call` POST-pyynnön omassa SSE
vastausvirrassa. `-32001` on Python SDK:n aikakatkaisukoodia, ei määrityksen virhe:
muutosloki jättää `-32000` määriteltäväksi `-32019` toteutuksessa. Tämä
`operation_key` perustelu on laboratorion tekninen käytäntö, ei protokollan
ominaisuus; katso [luotettavuuden tukipalvelut](../../08-BestPractices/reliability-sidecars/README.md).

## Yhdistä Kafka tai Pulsar työkalun taustajärjestelmäksi

Pidä tavallinen MCP-palvelin julkisena rajapintana ja käytä välittäjän
kuluttajaa sisäisesti. Määritä Kafkassa aiheen/osioiden käyttöoikeudet,
kuluttajaryhmän omistajuus, offsetien commitit ja kaksoiskappaleiden käsittely. Määritä Pulsarissa
tilauksen tyyppi, kuittaukset, kielteiset kuittaukset ja
uudelleenjakelukäytäntö. Älä anna mallin toimittaman aiheen tai tilauksen avulla ohittaa
sallittujen arvojen luetteloa.

Rajaa sisäisten jonojen koko ja käytä vastapainetta rajattoman muistin käytön sijaan.
Välitä määräajat ja peruutukset eteenpäin ja sulje kuluttajat elinkaaren
siivouksen yhteydessä. Erota vastaanoton kuittaus onnistuneesta käsittelystä.
Tallenna turvallinen tarkistuspiste vasta, kun sovelluksesi invariantti täyttyy.
MCP tai välittäjä ei kumpikaan takaa automaattisesti sivuvaikutuksen täsmälleen kerran tapahtuvaa suorittamista.

IoT:ssä käytä tapahtuma-aikaa ja varaudu myöhässä saapuviin lukemiin. Taloudellisissa tai operatiivisissa
päätöksissä älä rinnasta pientä viivettä oikeellisuuteen; määritä vanhentuneen datan ja
epäjärjestyksessä saapuvien tapahtumien käsittelykäytännöt. Analytiikassa erota uudelleentoiston/täydennystyökuormat
vuorovaikutteisista pyynnöistä ja suojaa yhteisiä kiintiöitä.

## Rajoitusten testaus ja todisteet

Korvaa synteettinen havaintojen tuottaja hallitsemallasi välittäjällä ja pidä
työkalurajapinta rajattuna. Testaa kaksoiskappaleet ja epäjärjestyksessä saapuvat tapahtumat, kuluttajan
vikaantuminen, vanhentunut kursori, peruutus ja täysi sisäinen jono. Mittaa
tapahtuman ikää päästä päähän sekä pyyntöjen viivettä.

Paikallinen esimerkki testaa MCP-rajaa; se ei osoita toimivaa
Kafka- tai/Pulsar-yhteyttä, kestävää uudelleentoistoa, pilvikäyttöönottoa, läpimenoa tai
täydellistä tapahtumankäsittelyalustaa. Testaa nämä käyttöönotetuilla välittäjillä.

Virhejäljitykset käyttävät muistissa olevia siirtoja ja valeaikakelloa. Ne eivät kuvaa
todellista verkkokatkoa, Streamable HTTP -vastausvirran katkeamista kesken
edistymisen tai C# Tasks-laboratoriota.

## Tarkistus ja yhteenveto

Onko yhden työkalukutsun edistymisvirta välittäjän pysyvä tilaus?
Ei. Se kuuluu kyseiseen pyyntöön; pysyvä uudelleentoisto ja tarkistuspisteet ovat erillisiä
sovelluksen ja välittäjän huolenaiheita. Paikallinen esimerkki käsittelee rajatun
synteettisen erän, ei reaaliaikaisia tapahtumia.

Palvelin kuittasi `tasks/cancel`pyyntösi. Onko työ pysähtynyt? Ei
välttämättä. Peruutus on yhteistyöhön perustuvaa, joten jatka kyselyä, jos tuloksella
on merkitystä. Ja jos kuunteluvirtasi katkeaa, kuuntele uudelleen ja lue tiedot uudelleen: uusi
virta ei toista sitä, mitä et saanut.

## Seuraavaksi

**Edellinen:** [verkkohaku](../web-search-mcp/README.md) ·
**Seuraava:** [reaaliaikainen verkkohaku](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Tilaukset ja muutostapahtumat

Tämä oppitunti kohdistuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opi kuulemaan muutoksista sen sijaan, että kyselet niitä jatkuvasti. Asiakas avaa
`subscriptions/listen` virran, kertoo, mistä muutoksista se on kiinnostunut, ja hakee uudelleen
tietoja vain, kun palvelin ilmoittaa muutoksesta. Opit myös, mitä tehdä, kun
virta päättyy, koska väliin jääneitä tapahtumia ei koskaan toisteta.

Ajattele tilausta toimitusilmoituksena. Et tarkista jatkuvasti
oveltasi. Odotat viestiä ja haet sitten paketin. Jos puhelimesi oli
pois päältä, tarkistat oven edustan kerran, kun se on taas päällä.

## Oppimistavoitteet

- Avaa `subscriptions/listen` virta ilmoitussuodattimella.
- Tarkista vahvistettu suodatin ja tilauksen tunniste.
- Hae resurssi uudelleen, kun `ResourceUpdated` tapahtuma saapuu, ja ymmärrä, miksi
  SDK poistaa välimuistissa olevan kopion ensin.
- Erota hallittu sulkeminen katkenneesta virrasta.
- Aloita kuuntelu uudelleen ja hae tiedot uudestaan virran päätyttyä.
- Erota kuunteluvirta erillisestä edistymisestä ilmoittavasta kutsusta
  tallennetun verkkoliikennejäljityksen avulla.
- Yritä uudelleen kirjoitusta, jonka vastaus katosi, soveltamatta sitä kahdesti, käyttämällä
  sovellustason toimintotunnistetta.

## Edellytykset

Suorita ensin [asiakasoppitunti](../02-client/README.md) ja
[tilattomat pyynnöt](../17-stateless-core/README.md).
[Välimuistiharjoitus](../../04-PracticalImplementation/caching/README.md) selittää
`ttlMs` ja `cache_mode`, joita tässä oppitunnissa käytetään.

| Kieli | Suoritusaika | Kiinnitetty SDK-versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |

Pilviresursseja tai mallin tunnistetietoja ei tarvita. Harjoituksessa käytetään vain stdio-
siirtoa. TypeScript- ja C-# versioita ei ole toteutettu tässä; niiden
puuttuminen ei osoita SDK:n rajoitusta.

## Tilauksen toiminta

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

Asiakas valitsee haluamansa tapahtumat näillä suodatinkentillä. Kaikki ovat
valinnaisia; pois jätetyn kentän tapahtumia ei vastaanoteta.

| Suodatinkenttä | Asiakkaan vastaanottama tapahtuma |
| --- | --- |
| `toolsListChanged` | `notifications/tools/list_changed` |
| `promptsListChanged` | `notifications/prompts/list_changed` |
| `resourcesListChanged` | `notifications/resources/list_changed` |
| `resourceSubscriptions` | `notifications/resources/updated` lueteltuja URI-osoitteita varten |

Tilausten [määritys](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
asettaa seuraavat säännöt:

- Palvelin **ei saa** lähettää ilmoitustyyppiä, jota asiakas ei pyytänyt.
- Palvelimen **on** lähetettävä `notifications/subscriptions/acknowledged` ensin.
  Sen suodatin on palvelimen hyväksymä osajoukko. Asiakkaan **tulisi**
  verrata sitä pyytämäänsä suodattimeen.
- Jokainen virran viesti sisältää
  `io.modelcontextprotocol/subscriptionId` kentän `_meta`. Sen arvo on
  pyynnön JSON-RPC-tunniste. stdio-siirrossa asiakkaiden `subscriptions/listen` asiakkaat
  **on** käytettävä sitä ilmoitusten yhdistämiseen tilaukseensa.
- Asiakkaalla **voi** olla useita tilauksia samanaikaisesti.
- Tilauksen itse päättävän palvelimen **tulisi** vastata alkuperäiseen
  `subscriptions/listen` pyyntöön `complete` tuloksella. Se on hallittu
  sulkeminen.
- stdio-siirrossa asiakkaan **on** lähetettävä
  `subscriptions/listen` pyyntö uudelleen yhteyden muodostamisen jälkeen. Palvelin ei säilytä tilaustietoja.

## Suorita harjoitus

Noudata [Python-ratkaisun README-tiedoston](solution/python/README.md)ohjeita. Asiakas
käynnistää palvelimen aliprosessina ja sitten:

1. Lukee tyhjän taulun.
2. Kuuntelee päivityksiä aiheesta `board://tasks`.
3. Lisää tehtävän, odottaa tapahtumaa ja lukee taulun uudelleen.
4. Kutsuu työkalua `import_tasks` edistymisen seurantafunktion kanssa, kun kuunteluvirta pysyy
   avoimena. Edistyminen saapuu kutsun mukana; yksi muutostapahtuma saapuu
   kuunteluvirrassa.
5. Kutsuu työkalua `drain_subscriptions`, joka sulkee palvelimella hallitusti kaikki
   avoimet virrat, kuten palvelin voisi tehdä käyttöönoton aikana.
6. Lisää toisen tehtävän, kun kukaan ei kuuntele.
7. Aloittaa kuuntelun uudelleen ja lukee sitten taulun kahdesti: kerran välimuistista ja kerran
   käyttäen `cache_mode="refresh"`.

Odotettu tuloste, jossa tyhjeet on tiivistetty. Taulun `revision` on sen tehtävien
määrä:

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

| Tuloste | Mitä se osoittaa |
| --- | --- |
| `honored` | Palvelin hyväksyi koko suodattimen. Vertaa sitä pyyntöösi. |
| `board_after_event` | Taulun `ttlMs` on 60 sekuntia, mutta luku palautti tuoreet tiedot. SDK poisti taulun välimuistissa olevan kopion ennen tapahtuman luovuttamista. |
| `import_progress` | `[done, total]` parit kuuluvat kutsulle `notifications/progress`. Ne liittyvät `import_tasks` kutsuun, eivät tilaukseen. |
| `import_event` | Erä tuotti yhden muutostapahtuman kuunteluvirrassa. |
| `first_stream_end` | Silmukka päättyi virheettä, joten palvelin sulki virran tarkoituksella. |
| `cached_board_revision` | Neljäs tehtävä lisättiin, kun kukaan ei kuunnellut. Tapahtumaa ei saapunut, joten välimuistissa on yhä versio 3. |
| `refetched_board` | Uudelleen hakeminen kuuntelun alettua palauttaa väliin jääneen muutoksen. |

## Erota kuunteluvirta kutsuvirrasta

Tilaus ja edistymisestä ilmoittava kutsu ovat erillisiä pyyntöjä, ja kummallakin
on omat viestinsä. Älä sekoita niitä keskenään:

| Haluat tietää | Lähetä pyyntö käyttäen | Viestien sisältämät tiedot |
| --- | --- | --- |
| ”Ilmoita, kun taulu muuttuu” | `subscriptions/listen` | `_meta["io.modelcontextprotocol/subscriptionId"]`, sama kuin kuuntelupyynnön tunniste |
| ”Kerro, miten tämän pyynnön käsittely etenee” | Minkä tahansa pyynnön kanssa, jossa on `_meta.progressToken` | `params.progressToken`, sama kuin kyseisen pyynnön lähettämä tunniste |

Tallenna todellinen liikenne nähdäksesi sen. `--record` käynnistää palvelimen taustalla
[`wire_recorder.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py), stdio-välityspalvelimen, joka
kirjoittaa jokaisesta viestistä yhden JSON-objektin:

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Tämä ote tallennetusta suorituksesta näyttää kahden virran lomittuvan samalla
stdio-yhteydellä; tulosteessa on tiivistettynä yksi rivi viestiä kohti:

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

Tarkistin hylkää jäljityksen, jos jokin muu pyyntö kuin `server/discover` ei sisällä
protokollaversiota `2026-07-28`, jos kuittauksesta puuttuu tilauksen tunniste, jos
päivitystä ei yhdistetä kuuntelupyyntöön, jos edistymisestä ilmoittava
kutsu käyttää uudelleen kuuntelun tunnistetta, jos edistyminen sisältää tilauksen tunnisteen tai jos
kutsu ei koskaan palauta tulosta. Koko jäljityksen viimeinen rivi on usein virhe
avoimelle `listen-2` pyynnölle, koska `-32000 Connection closed`asiakas sulki
yhteyden päättämättä ensin kuuntelua.

Tallennin toimii kaikilla kielillä. Lisää se palvelinkomennon eteen, jonka
asiakas käynnistää:

```powershell
python wire_recorder.py --out trace.jsonl -- <your server command>
```

## Yritä kadonnutta kirjoitusta uudelleen luomatta kaksoiskappaletta

Siirtotavat 2026-07-28 eivät jatka kadonneen vastauksen käsittelyä. Jos vastausta ei koskaan
saavu, asiakas voi vain lähettää pyynnön uudelleen, ja uudelleenyritys on **uusi
pyyntö, jolla on uusi JSON-RPC-tunniste**. Protokolla ei voi kertoa asiakkaalle, suoritettiinko
ensimmäinen yritys jo. Lukupyynnössä se ei haittaa. Kirjoituspyynnössä muutos voidaan
tehdä kahdesti.

`add_task` hyväksyy valinnaisen `operation_key` 8–128 merkin tunnisteen. Asiakas
luo tunnisteen jokaiselle aiotulle muutokselle ja lähettää saman tunnisteen
jokaisella kyseisen muutoksen uudelleenyrityksellä. Palvelin tallentaa kunkin tunnisteen tuloksen. Toisto
palauttaa `Already applied: <original message>` eikä kirjoita tai
julkaise uudelleen.

Testit simuloivat kadonnutta vastausta: tallentava välityspalvelin pudottaa ensimmäisen
`add_task` vastauksen, joten asiakkaan aikakatkaisu tapahtuu sekunnin kuluttua ja SDK lähettää
`MCPError(-32001, "Request 'tools/call' timed out")`aikakatkaisuvirheen
`notifications/cancelled`uudelleen. Kirjoitus ehti jo tapahtua. Asiakas yrittää sitten uudelleen:

| Uudelleenyritys | Taulu sen jälkeen | Verkossa näkyvät päivitykset | Uudelleenyrityksen vastaus |
| --- | --- | --- | --- |
| Tunnisteen kanssa `operation_key` | `["Ship"]` | 1 | `Already applied: Added task 1: Ship` |
| Ilman tunnistetta | `["Ship", "Ship"]` | 2 | `Added task 2: Ship` |

> [!NOTE]
> Pythonin SDK yhdistää keskenään samanlaiset tapahtumat, joita et ole vielä lukenut, joten
> kuunteluvirta antoi yhden tapahtuman **molemmilla** suorituskerroilla, vaikka palvelin lähetti kaksi ilman tunnistetta.
> Käsittele tapahtumaa vihjeenä tietojen uudelleen hakemiseen, älä muutoslokina.
> Laske muutokset tiedoista tai verkkoliikenteestä, älä annetuista tapahtumista.

Nämä ovat suunnittelukäytäntöjä, eivät protokollasääntöjä:

- Yritä aikakatkaisuja ja katkenneita yhteyksiä uudelleen samalla tunnisteella. Älä yritä huomaamatta uudelleen todennus- tai käyttöoikeusvirheitä. Työkalun tulos, jossa on
  tarkoittaa, että kutsu suoritettiin; älä yritä sitä sokkona uudelleen.
  `isError: true` Peruutus on pyyntö, ei takuu. Palvelin voi suorittaa kirjoituksen
- ennen kuin se vastaanottaa
  peruutuspyynnön. `notifications/cancelled`.
- Tässä taulussa on yksi käyttäjä, joten tunnisteet koskevat koko taulua. Oikea palvelu rajaa tunnisteet
  kutsujan ja työkalun mukaan, vanhentaa ne säilytysajan jälkeen ja
  tallentaa kunkin tunnisteen samaan tapahtumaan kirjoituksen kanssa.

## Käsittele kaikki tavat, joilla virta voi päättyä

Tapahtumia ei koskaan toisteta, joten jokaisesta päättymisestä seuraa sama palautuminen: aloita kuuntelu
uudelleen ja hae sitten tarvitsemasi tiedot uudestaan ohittaen välimuistissa olevan kopion. Ero
on vain siinä, miten saat tietää virran päättyneen.

| Päättymistapa | Pythonin SDK:n toiminta | Mitä sinä teet |
| --- | --- | --- |
| Hallittu sulkeminen: palvelin lähettää `complete` tuloksen | Silmukka `async for` päättyy normaalisti | Aloita kuuntelu uudelleen, kun olet valmis, ja hae tiedot sitten uudestaan |
| Katkennut virta: yhteys katkeaa ilman tulosta | Silmukka nostaa `SubscriptionLost` | virheen |
| Yhteyden katketessa muodostetaan tarvittaessa yhteys uudelleen, aloitetaan kuuntelu ja haetaan tiedot uudestaan `async with` lohkon | SDK peruuttaa `subscriptions/listen` pyynnön | Ei mitään, ellei tapahtumien vastaanottamista vielä tarvita |
| Yli 1 024 lukematonta tapahtumaa | SDK päättää virran menetettynä ja nostaa `SubscriptionLost` | lue tapahtumat ajoissa; aloita kuuntelu uudelleen ja hae tiedot uudestaan |

Älä kutsu toistuvasti `listen()` katkenneella asiakasohjelmalla. Testi, jossa
[yhteys katkeaa](../../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) havainnollistaa
palautumisjärjestystä:

1. Havaitse `SubscriptionLost` kun palvelimen siirtotuloste sulkeutuu ilman
   viimeistä `subscriptions/listen` tulosta.
2. Poistu vanhoista tilaus- ja asiakaskonteksteista, jotta niiden tehtävät siivotaan.
3. Avaa **uusi siirtoyhteys ja asiakas**. Jaetussa vastausvälimuistissa voi yhä olla
   tuoreelta näyttävä mutta vanhentunut taulu; yhteyden muodostaminen uudelleen ei tee siitä ajantasaista.
4. Lähetä pyyntö `subscriptions/listen` uudelleen ja tarkista uusi kuittaus ja suodatin.
5. Lue taulu käyttäen `cache_mode="refresh"` kadonneiden muutosten täsmäyttämiseksi.
6. Käsittele myöhemmät tapahtumat tavalliseen tapaan. SDK poistaa vastaavan välimuistimerkinnän ennen
   kunkin tapahtuman luovuttamista, joten näiden lukujen yhteydessä ei tarvita `refresh`.

Testi pitää taulun muistissa yhteyttä vaihdettaessa. Se sulkee
SDK:n muistivirran siirtoyhteyden EOF-merkin tuottamiseksi sen sijaan, että lisäisi keinotekoisesti
`SubscriptionLost` virheen tai kutsuisi ensimmäisen virran hallitun tyhjennyksen työkalua.
Sitten tehdään muutos yhteyden ollessa poikki, osoitetaan, ettei väliin jäänyttä tapahtumaa
toisteta, ja vastaanotetaan uusi päivitys palautumisen jälkeen. Tämä on deterministinen
siirtoyhteyden katkeamistesti, ei TCP-virhe- tai aliprosessin uudelleenkäynnistystesti.

Tuotantokäytössä palautumissilmukan tulisi ilmoittaa yhteyden katkeamisesta, käyttää rajattua
viivettä satunnaisella vaihtelulla ja noudattaa peruutusta. Älä yritä huomaamatta uudelleen todennus-
tai käyttöoikeusvirheitä. Vahvista valtuutuskonteksti uudelleen ennen jaetun välimuistin uudelleenkäyttöä;
välimuistin [osiointi](../../04-PracticalImplementation/caching/README.md#share-a-cache-store-safely)
on yhä tarpeen yhteyden muodostamisen jälkeen.

> [!TIP]
> Hae tiedot uudelleen *sen* jälkeen, kun uusi virta on kuitattu, älä ennen sitä. Muuten kuittauksen ja uudelleen haun
> välillä tehty muutos jäisi huomaamatta.

## Tutustu palvelimen toimintaan

[`server.py`](../../../../03-GettingStarted/19-subscriptions/solution/python/server.py) käyttää matalan tason `Server` rajapintaa, jotta se voi
säilyttää viitteen kuuntelukäsittelijäänsä:

- `InMemorySubscriptionBus` välittää tapahtumia yhden prosessin sisällä. `add_task`
  julkaisee tapahtumia `ResourceUpdated(uri="board://tasks")` sen kautta sen jälkeen, kun
  taulu muuttuu.
- `ListenHandler(bus)` palvelee `subscriptions/listen`pyyntöjä. Se lähettää
  kuittauksen, suodattaa tapahtumat virroittain ja merkitsee jokaisen kehyksen
  tilauksen tunnisteella. `drain_subscriptions` kutsuu `close()` metodiaan, joka
  aloittaa kaikkien virtojen hallitun sulkemisen odottamatta niiden päättymistä.
- Taulun tuloksessa on `ttlMs: 60000`. Toimitetut päivitystapahtumat poistavat asiakkaan välimuistissa olevan
  kopion ennen sen vanhenemista, mutta ohitetut tapahtumat eivät voi tehdä niin. Päivitä tiedot kuuntelun aloittamisen jälkeen.

`MCPServer` luo puolestasi väylän ja käsittelijän. Julkaise työkalusta komennolla
`await ctx.notify_resource_updated(uri)` tai
`await ctx.notify_tools_changed()`. Välitä `subscriptions=False` kytkeäksesi
`subscriptions/listen` pois päältä.

Taulu ja väylä ovat muistissa: esimerkin aliprosessin uudelleenkäynnistäminen hukkaa sen
tehtävät. Käytä pysyvää sovellustallennusta, jos haluat palauttaa tilan palvelimen
uudelleenkäynnistyksen jälkeen; pelkkä uudelleenyhdistäminen ei tee tiedoista pysyviä.

Muistissa oleva väylä välittää viestit vain saman prosessin kautta yhdistettyihin asiakkaisiin. Jos
suoritat useita replikoita kuormantasaajan takana, välitä `MCPServer` tai
`ListenHandler` käytä `SubscriptionBus` jaetun julkaisu-tilauspalvelun taustalla olevaa
palvelua, jotta jokainen replika näkee jokaisen tapahtuman.

## Varmista toiminta

Suorita hakemistossa [`solution/python`](solution/python/README.md)14 testiä tiedostosta
`test_subscriptions.py`. Ne käyttävät oikeita SDK-asiakkaita ja varmistavat, että:

- Kuittaus sisältää tilauksen tunnuksen ja pyydetyn suodattimen.
- Päivitystapahtuma poistaa taulun välimuistista, joten seuraava lukukerta tavoittaa palvelimen.
- Ilman tilausta välimuistissa oleva taulu pysyy vanhentuneena, kunnes sen TTL umpeutuu
  tai päivität sen.
- Tapahtuma saavuttaa vain ne virrat, joiden suodatin vastaa sitä.
- Hallittu sulkeminen päättää silmukan virheettä; toinen kuuntelu saa uuden
  tunnuksen, ja tietojen uudelleenhakeminen palauttaa ohitetun muutoksen.
- Siirtokerroksen EOF aiheuttaa virheen `SubscriptionLost`. Uusi asiakas ja siirtokerros
  aloittavat kuuntelun uudelleen uudella tunnuksella, päivittävät yhä välimuistissa olevan taulun, eivät saa ohitettujen tapahtumien toistoa
  ja vastaanottavat myöhemmät päivitykset normaalisti.
- Komennosta `import_tasks` saatu edistymistieto sisältää kutsun edistymistunnisteen mutta ei
  tilauksen tunnusta, ja sen muutos tapahtuma saapuu kuunteluvirtaan.
- Kadonneen vastauksen jälkeisessä uudelleenyrityksessä käytetään uutta JSON-RPC-tunnusta. Toimintoavaimen kanssa
  taulussa on yksi tehtävä ja siirrossa kulkee yksi päivitys. Ilman avainta
  taulussa on kaksi tehtävää ja siirrossa kulkee kaksi päivitystä.
- Jäljityksen tarkistin hylkää korreloimattoman päivityksen ja edistymistiedon, joka sisältää
  tilauksen tunnuksen, sekä pyynnön, jossa määritetään `2025-11-25`.
- `add_task` hylkää tyhjän otsikon ja alle kahdeksan merkkiä pitkän toimintoavaimen;
  hylkää tyhjän erän. `import_tasks` Dokumentoitu asiakas tulostaa aiemmin näytetyn tulosteen, ja sen tallennettu
- stdio-jäljitys läpäisee tarkistuksen.
  Mitä tämä korvaa

## korvaa

`subscriptions/listen` , sekä erillisen HTTP GET -tapahtumavirran. HTTP:ssä `resources/subscribe`,
`resources/unsubscribe`jokainen kuuntelupyyntö saa oman vastausvirtansa, ja asiakas peruuttaa kuuntelun
sulkemalla sen. Jos yhteydessä on neuvoteltu aiempi protokollaversio,
Python SDK antaa virheen
ja ohjaa käyttämään vanhempaa `ListenNotSupportedError` API:a. Katso
`subscribe_resource()` muutoslokia
[ja](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
mitä muuttui 2026-07-28 [Lähteiden alkuperä](../../01-CoreConcepts/mcp-2026-07-28.md).

## , sekä

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/subscriptions.py`,
  `src/mcp/client/subscriptions.py`, `src/mcp/client/client.py`Siirtokatkoksen testitapaus käyttää
  `src/mcp/server/mcpserver/context.py`.
- Subscriptions-määritystä
  `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/shared/memory.py`.
- [Palaa takaisin](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions).

moduulin oppimispolulle [.](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
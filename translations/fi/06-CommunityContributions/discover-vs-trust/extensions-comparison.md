# Taitojen, palvelinkorttien ja tapahtumien vertailu

> Tässä oppitunnissa käsitellään määritystä [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Taidot, palvelinkortit ja tapahtumat ovat MCP:n virallisia laajennuksia. Kaikki kolme ovat
beetavaiheessa **Beta**: "Käyttö on tervetullutta. Rikkovat muutokset dokumentoidaan." Jokaista
on helppo luulla joksikin, mitä se ei ole, eikä mikään niistä anna lupaa
tehdä mitään. Tällä sivulla kerrotaan, mitä kukin niistä määrittelee, miten sen työnkulku
toimii ja mitä se ei todista.

Ajattele hotellia. Taito on painettu toimintaohje, jonka vastaanotto ojentaa
sinulle ja johon on merkitty, mistä vastaanotosta sait sen. Palvelinkortti on kyltti
ulkona. Tapahtuma on vastaanoton soitto huoneeseesi paketin saavuttua. Lukisit
ohjeen ennen sen noudattamista, tarkistaisit kyltin vastaanotossa olevalta henkilöltä
ja päättäisit silti itse, menetkö alas hakemaan pakettia.

Laajennukset eivät ole oletusarvoisesti käytössä. Palvelin ilmoittaa laajennuksesta
`server/discover`, ja asiakas käyttää sitä vasta otettuaan sen käyttöön ja nähtyään
Tässä laboratoriossa kiinnitetty Python SDK -versio, `mcp==2.3.0`, ei tue mitään näistä kolmesta sisäänrakennetusti: sen lähdekoodista ei löydy
haku `skills/list`,
`skills/get`, `events/list`, `events/poll`eikä `server-card`. Siksi
tämän sivun ainoa suoritettava osuus on valinnainen palvelinkorttiosio, jonka laboratorio
toteuttaa itse.

## Yleiskatsaus

| | Taidot | Palvelinkortit | Tapahtumat |
| --- | --- | --- | --- |
| **Laajennus** | `io.modelcontextprotocol/skills` | MCP-palvelinkortti, mediatyyppi `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Vaihe** | Beta, määränpäätä ei vielä ilmoitettu | Beta, määränpäätä ei vielä ilmoitettu | Beta, määränpäätä ei vielä ilmoitettu |
| **Laajennusten yleiskatsauksessa Beta-merkintä alkaen** | 2026-10-29 (määrityskin siirtyi `specification/beta/` samana päivänä) | 2026-10-29 | 2026-11-20 (määritys lisättiin Beta-vaiheessa 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), hyväksytty. Avattu 2026-04-23, yhdistetty 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), hyväksytty. Avattu 2026-01-21, yhdistetty 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), hyväksytty. Avattu 2026-10-05, yhdistetty 2026-11-19. |
| **Mitä se määrittelee** | Agent Skills -taitojen tarjoaminen MCP:n kautta: `skills/list`, `skills/get`, valinnainen `resources/directory/read`, ja taitomerkintä, jossa on etuosa sekä tiedostotiivisteiden luettelo. Tiedostot luetaan käyttämällä `resources/read`. | JSON-asiakirja, joka kuvaa yhden palvelimen identiteetin ja yhteystiedot ennen yhteyden muodostamista; se haetaan AI Catalogista osoitteessa `/.well-known/ai-catalog.json` | Ylävirran tapahtumien tilaaminen argumenteilla: `events/list`, sen jälkeen kysely (`events/poll`), push-ilmoitus (`events/stream`)tai webhook (`events/subscribe`) toimitus jatkettavalla kursorilla |
| **Kuka tarjoaa sen** | Yhdistetty MCP-palvelin MCP-yhteytesi kautta | Palvelimen ylläpitäjä HTTP-alkuperässä. Luettelo voi viitata myös muiden verkkotunnusten kortteihin. | Yhdistetty MCP-palvelin, joka välittää tapahtumia ylävirran järjestelmästä, kuten sähköpostista tai häiriönhallinnasta |
| **Milloin luet sen** | Sen jälkeen, kun `server/discover` on ilmoittanut laajennuksesta, kun isäntä kokoaa taitoluetteloaan tai malli tai käyttäjä valitsee taidon | Ennen yhteyden muodostamista etä-HTTP-palvelimeen esimerkiksi yhteyden määrittämistä varten | Sen jälkeen, kun `server/discover` on ilmoittanut laajennuksesta, kun tilaat tapahtumia ja aina tapahtuman saapuessa |
| **Mitä se ei todista** | Että taito on turvallinen tai sen on kirjoittanut se, joksi sitä luulet. Tiivisteet todistavat, että tiedosto vastaa merkintää, eivät sitä, että kumpaankaan voi luottaa. Taidon nimi ei kerro tekijästä eikä takaa hyväksyntää. | Mitään auktoritatiivista. Asiakkaat EIVÄT SAA käsitellä kortin sisältöä auktoritatiivisena tietoturva- tai käyttöoikeuksien hallintaa koskevissa päätöksissä. Laajennustuki voi vaihdella käyttäjäkohtaisesti. Kortissa ei luetella työkaluja. | Että sisältökuorma on totta tai turvallinen. Sisältökuormat ovat epäluotettuja, kuten työkalujen tulokset. Tapahtuman vastaanottaminen ei koskaan anna agentille lupaa toimia. |
| **Ei sama kuin** | Toimittajan taidot, kuten [taidot Microsoft Foundry -agenteissa (esiversio)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), jotka luot ja versioit kyseisessä tuotteessa. Paikalliset tiedostojärjestelmän taidot, joita isännät EIVÄT SAA antaa MCP:n tarjoaman taidon jäljitellä. Työkalu, joka suoritetaan palvelimella sen sijaan, että se ohjaisi mallia. | Rekisteri `server.json`, johon julkaisija lähettää kohteen MCP Registryyn todennetun nimiavaruuden alla. `server/discover`, joka on reaaliaikainen ja yhteyskohtainen. Käyttäjäkohtainen luettelo työkaluista, joita saat käyttää. | `notifications/tools/list_changed` ja muut `list_changed` perheen jäsenet, jotka ilmoittavat vain luettelon muuttumisesta eivätkä sisällä argumentteja, sisältökuormaa tai kursoria. `notifications/resources/updated`. Tehtävät, jotka seuraavat asiakkaan itse käynnistämää toimintoa. |
| **Tuki `mcp==2.3.0`** | Ei ole | Ei ole. Tämä laboratorio hakee ja validoi kortit omalla koodillaan. | Ei ole |
| **Tässä laboratoriossa** | Verrataan, ei suoriteta | Valinnainen [Beta-osio](README.md#elective-check-a-server-card-against-serverdiscover) | Verrataan, ei suoriteta |

Rekisterimerkintä, palvelinkortti, `server/discover`, ja `tools/list`
rinnakkain, katso
[Neljä tapaa tutustua palvelimeen](README.md#four-ways-to-learn-about-a-server).

## Alkuperään sidottu taitojen etsintä

Taidon identiteetti muodostuu sen palvelimen isännältä saamasta tunnisteesta, joka tarjosi taidon, sekä taidon URI:sta.
Molemmat palvelimet voivat tarjota taidon
`skill://refunds/SKILL.md`, mutta kyseessä on kaksi toisistaan riippumatonta taitoa.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Palvelin ilmoittaa `resources` ja `io.modelcontextprotocol/skills` osoitteessa
   `server/discover`. Asiakkaat kutsuvat `skills/list` ja `skills/get` vasta sen jälkeen, kun
   ne ovat nähneet kyseisen ilmoituksen.
2. `skills/list` palauttaa kunkin taidon etuosan sekä sen tiedostojen täydellisen luettelon, johon kuuluvat SHA-256-tiivisteet ja koot. Jos isännällä on vain URI,
   palauttaa kyseisen merkinnän. Tuntematon URI palauttaa
   `skills/get` Kun isäntä lukee luetellun tiedoston, sen ON TARKISTETTAVA koko ja tiiviste, eikä se `-32602`.
3. SAA käyttää sisältöä, joka ei täsmää. Sen ON myös verrattava
   etuosaa merkintään.
   `SKILL.md` Isäntien ON liitettävä taitosisältöön tieto alkuperäpalvelimesta siinä vaiheessa, kun se
4. siirtyy mallin kontekstiin, ja niiden ON tunnistettava palvelimet isännän määrittämällä tunnisteella,
   ei tunnisteella
   Jos isäntä tallentaa hyväksynnän, sen ON sidottava se jokaiseen `serverInfo.name`.
5. ja `uri` merkinnässä. Jos joukko muuttuu, hyväksyntä kumoutuu, ja
   `digest` isännän ON pyydettävä hyväksyntä uudelleen ennen lataamista tai suorittamista.
   Löytäminen ei ole lupa. Isäntien ON käsiteltävä taitosisältöä epäluotettavana syötteenä

eikä niitä SAA pitää muuta kontekstia auktoritatiivisempana. Isännän puoleinen koodin
suorittaminen ja
kenttä edellyttävät nimenomaista taitokohtaista hyväksyntää. Määritys `allowed-tools` sallii isäntien asettaa itse lataamisen hyväksynnän taakse; tässä laboratoriossa
käytäntönä on tehdä niin ja pyytää hyväksyntä uudelleen aina, kun luettelo muuttuu.
Taito-osiossa

testataan [jokainen numeroitu vaihe tallennettuja tilannekuvia vasten, jotka ovat tiedostossa](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
Tässä laboratoriossa ei ole käytössä reaaliaikaista
`SkillsElectiveTests` palvelinta.
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Julkisen palvelinkortin hakeminen `skills/list` Verkkotunnustason etsintää tekevien asiakkaiden PITÄISI kokeilla

## Palvelinkortin merkinnässä on oltava

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. ,
   `/.well-known/ai-catalog.json`.
2. sekä `identifier`kenttä `type` , ja täsmälleen toinen seuraavista:
   `application/mcp-server-card+json`tai `url` Asiakkaan PITÄISI lähettää `data`.
3. kun se `Accept: application/mcp-server-card+json` hakee kortin. Palvelin SAA isännöidä korttiaan osoitteessa
   Tuotannossa isännöityjen korttien ON käytettävä HTTPS:ää. HTTP on tarkoitettu vain paikalliseen kehitykseen
   `<streamable-http-url>/server-card`.
4. minkä vuoksi tämä osio käyttää edelleen
   Asiakkaiden PITÄISI tarkistaa kortin väitteet aktiivista yhteyttä vasten ja `127.0.0.1`.
5. suosia ajonaikaisia arvoja, jos ne poikkeavat kortista. Asiakkaat EIVÄT SAA käsitellä kortin
   sisältöä auktoritatiivisena tietoturva- tai käyttöoikeuksien hallintaa koskevissa päätöksissä.
   Löytäminen ei ole lupa. Kortti on julkinen, etukäteen annettu kuvaus. Se

ei luettele työkaluja, ei ole käyttäjäkohtainen, ja laajennustuesta
sovitaan käyttäen
Ylävirran tapahtumien toimitus `server/discover`.

## Tässä sekvenssissä näytetään tapahtumien toimitus kyselyllä. Push- ja webhook-toimituksissa käytetään samaa

tapahtuman muotoa.
Asiakas EI SAA lähettää

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. pyyntöjä palvelimelle, joka ei ole `events/*` ilmoittanut laajennuksesta.
   kuvaa kunkin tapahtumatyypin. Asiakas tilaa tapahtumat nimellä
2. `events/list` ja argumenteilla, ja
   kursori tarkoittaa ”aloita tästä hetkestä”. `null` Jokainen tapahtuma on
3. . Asiakas `{eventId, name, timestamp, data, cursor}`tallentaa kursorin ja jatkaa siitä.
   tarkoittaa, että tapahtumia on saattanut jäädä välistä. Asiakkaiden PITÄISI käsitellä
4. `truncated: true` sitä katkoksena ja tallentaa uusi kursori.
   Sisältökuormia ON käsiteltävä yhtä varovasti kuin työkalujen tuloksia, ja
5. asiakkaiden PITÄISI puhdistaa tai eristää ne ennen kuin ne saavuttavat mallin.
   Löytäminen ei ole lupa. Tapahtuman vastaanottaminen ei anna agentille lupaa

toimia. Tapahtuman jälkeiset työkalukutsut kulkevat normaalin MCP-valtuutuksen kautta ja
tämän laboratorion kaltaisessa isännässä saman työkalujen hyväksyntäportin kautta.
Nämä kolme työnkulkua ovat beetavaiheessa ja valinnaisia. Niitä ei tarvita laboratorion

> [!NOTE]
> suorittamiseen. Tarkista
> laajennusten yleiskatsauksesta [niiden nykyinen vaihe ennen kuin alat rakentaa niiden varaan.](https://modelcontextprotocol.io/extensions/overview)
> Lähteiden alkuperätiedot

## Vaiheet ja niiden päivämäärät:

Laajennusten yleiskatsaus

- [vaihemerkintöjen ja Beta-kuvauksen lähde. Sen historiassa](https://modelcontextprotocol.io/extensions/overview),
  päivämäärätään merkinnät:
  `modelcontextprotocol/modelcontextprotocol` 2026-10-29, Skills ja Server
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (Cards
  sekä) 2026-11-20, Events `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (”Siirrä Skills-määritys määrityksen).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  beetavaiheeseen/SEP-3392/ (”Lisää Events-laajennuksen määritys Beta-vaiheessa”, 2026-11-19.)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  SEP:n pull requestien päivämäärät ovat peräisin GitHubista:
- ja
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  Työnkulut ja säännöt: [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Skills:

- yleiskatsaus
  [ja](https://modelcontextprotocol.io/extensions/skills/overview) ominaisuuksien neuvottelu, rivit 35–67, taitojen URI:t, rivit 196–205, eheys, rivit 476–512,
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (tietoturvanäkökohdat, rivit 921–958
  Server Cards:).
- SEP-2127
  [ja](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) tunnettu URI, rivit 20–31, luettelomerkinnät, rivit 33–43, asiakkaan työnkulku, rivit 102–126,
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (yhdenmukaisuus, rivit 146–179, isännöity sijainti, rivit 181–200, siirtoturvallisuus
  rivit 287–290
  Events:).
- yleiskatsaus
  [ja](https://modelcontextprotocol.io/extensions/events/overview) johdanto, rivit 11–17, varamenettely, rivi 78, kyselykursori, rivi 281, aukot, rivi 689,
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (epäluotetut sisältökuormat, rivit 823–831, valtuutus, rivit 837–843
  Toimittajan taidot:).
- Taitojen käyttäminen Microsoft Foundry -agenttien kanssa
  [esiversio (Ei ole VARMISTETTU, voiko kyseinen ominaisuus käyttää MCP:n tarjoamia taitoja.)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  SDK-tuki: asennetusta
- paketista tehty haku yllä mainittujen menetelmien `mcp==2.3.0` nimille ja laajennustunnisteille ei tuottanut osumia.
  Palaa takaisin

laboratorioon [tai](README.md) yhteisön tekemiin parannuksiin [.](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
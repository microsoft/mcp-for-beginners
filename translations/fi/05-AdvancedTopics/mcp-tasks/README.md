# Tasks-laajennus: palauta tehtävä, älä lupausta

Tämä oppitunti perustuu määritykseen [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Joidenkin työkalukutsujen suorittaminen kestää kauemmin kuin asiakkaan kannattaa odottaa. Tasks-
laajennuksen avulla palvelin voi vastata `tools/call` tehtäväkahvalla tuloksen sijaan
. Asiakas tallentaa kahvan, katkaisee yhteyden ja kysyy myöhemmin uudelleen.
Se voi kysyä uudelleen myös uudelleenkäynnistyksen jälkeen.

Ajattele tehtävää narikkalappuna. Annat takkisi ja saat
lapun sen sijaan, että odottaisit tiskillä. Voit lähteä, palata myöhemmin pelkän
lapun kanssa ja kysyä, onko takkisi valmis. Lappu ei kuitenkaan todista, että
takki on sinun, joten virkailija tarkistaa silti henkilöllisyytesi.

> [!IMPORTANT]
> Tasks on virallinen MCP- **laajennus**, , eikä osa ydinprotokollaa. Laajennusten
> [yleiskatsauksessa](https://modelcontextprotocol.io/extensions/overview)
> se on merkitty tilaan **Beta**, matkalla osaksi ydintä (tarkistettu 2026-12-04; sivulla
> ei anneta päivämäärää kyseiselle vaiheelle). Asiakkaat ja palvelimet käyttävät sitä vasta
> neuvoteltuaan siitä. Python SDK 2.3.0:ssa ei ole sisäänrakennettua Tasks-toteutusta.
> Sen ainoat tehtävätyypit ovat vanhemmat, kokeelliset 2025-11-25-tyypit. Tämä harjoitus
> toteuttaa laajennuksen viestimuotosopimuksen itse SDK:n laajennus-
> koukkujen avulla: `Extension` ja `MethodBinding` palvelimella sekä `ClientExtension`
> ja `ResultClaim` asiakkaalla.

## Oppimistavoitteet

- Ota käyttöön `io.modelcontextprotocol/tasks` pyyntökohtaisesti ja osoita, ettei
  palvelin koskaan käytä Tasks-toimintoa asiakkaalle, joka ei ole ottanut sitä käyttöön.
- Käsittele yhden työkalun molemmat tulosmuodot: välitön `CallToolResult` tulos ja
  tehtävä `CreateTaskResult` sekä `resultType: "task"`.
- Tallenna tehtäväkahva, käynnistä asiakas ja palvelin uudelleen ja pollaa samaa
  kahvaa valmistumiseen asti käyttäen `tasks/get`.
- Noudata palvelimen ehdottamaa `pollIntervalMs`arvoa ja käytä eksponentiaalista viivettä ja satunnaisvaihtelua
  jos palvelin ei ehdota sellaista.
- Vastaa tehtävän suorituksen aikana esittämään syötepyyntöön käyttämällä `tasks/update`.
- Lue päätetilat ja virheet ja käsittele `tasks/cancel` pyyntönä
  eikä takuuna.
- Estä tehtäväkahvan käyttö toiselta kutsujalta.
- Sovella SEP-2133:n yleisiä laajennusten neuvottelusääntöjä mihin tahansa
  laajennukseen, ei vain Tasksiin.

## Edellytykset

Suorita ensin [tilattomia pyyntöjä](../../03-GettingStarted/17-stateless-core/README.md),
[monen edestakaisen viestin pyyntöjä](../../03-GettingStarted/18-multi-round-trip/README.md),
ja [edistyneitä protokollaominaisuuksia](../mcp-protocol-features/README.md).
Monen edestakaisen viestin oppitunnissa selitetään `inputRequests` ja `inputResponses`, joita
Tasks käyttää uudelleen.

| Kieli | Suoritusympäristö | Lukittu SDK-versio | Ohjeet |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python-ratkaisu](solution/python/README.md) |

Pilviresursseja tai mallien tunnistetietoja ei tarvita. Esittely käyttää
stdio-siirtotapaa. Testit suorittavat palvelimen myös Streamable HTTP:n yli
muistissa kahden esittelykutsujan kanssa. Varaa aikaa noin 60–75 minuuttia.

## Milloin tehtävää kannattaa käyttää

Useat MCP-ominaisuudet käsittelevät tilannetta "tämä kestää jonkin aikaa". Ne vastaavat eri
kysymyksiin.

| Mekanismi | Mihin kysymykseen se vastaa | Kuinka kauan se kestää |
| --- | --- | --- |
| Edistymisilmoitukset | "Miten tämän pyynnön käsittely etenee?" | Vain niin kauan kuin pyynnön vastausvirta on avoinna. Katso [edistyneitä protokollaominaisuuksia](../mcp-protocol-features/README.md#progress-and-cancellation). |
| Tilaukset | "Ilmoita minulle, kun luettelo muuttuu." | Vain niin kauan kuin `subscriptions/listen` virta on avoinna. Katso [tilauksia](../../03-GettingStarted/19-subscriptions/README.md). |
| Tasks | "Kysyn myöhemmin uudelleen." | Palvelin säilyttää tehtävän tilan, joten se säilyy yhteyden katketessa TTL-ajan päättymiseen asti. |
| Idempotenssiavain tai toimintoavain | "Suorititko tämän jo?" | Niin kauan kuin sovelluksesi tallentaa sen. Se on sovelluksen suunnitteluratkaisu, ei MCP-ominaisuus. |

Idempotenssiavain estää uudelleenyritystä toistamasta sivuvaikutusta. Työtehtävän
ID, jonka työkalu palauttaa tekstinä, on vain sisältöä tavallisessa tuloksessa. Kummassakin
tapauksessa yleinen MCP-asiakas ei voi pollata lopputulosta, eikä palvelin koskaan
palauta `resultType: "task"`. Tasks-toiminnossa protokolla määrittää itse
kahvan, pollausmenetelmän, syötteiden vaihdon ja päätetilat, joten
kaikki laajennusta tukevat asiakkaat voivat seurata tehtävää.

## Laajennuksesta neuvotteleminen

Laajennuksiin sovelletaan samoja sääntöjä riippumatta siitä, mitä laajennusta käytät. Versiointia käsittelevä
[sivu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation)
sanoo:

- Laajennustunnisteiden **TÄYTYY** noudattaa `_meta` avainten nimeämissääntöjä ja sisältää
  pakollisen etuliitteen. Tunniste, kuten `tasks` ei sellaisenaan ole kelvollinen.
- Jos toinen osapuoli tukee laajennusta ja toinen ei, tukeva
  osapuoli **TÄYTYY** joko palata ydinprotokollan toimintaan tai hylätä
  pyyntö asianmukaisella virheellä.
- Laajennusten **TULISI** kuvata odotettu varatoimintansa.

[SEP-2133](https://modelcontextprotocol.io/seps/2133-extensions) lisää tähän, että
toimittajan etuliitteen **TULISI** olla verkkotunnus käänteisessä järjestyksessä, kuten
`io.modelcontextprotocol` tai `com.example`. Viralliset laajennukset käyttävät
`io.modelcontextprotocol` etuliitettä.

Versiossa 2026-07-28 ei ole kättelyä, joten neuvottelu tapahtuu jokaisessa pyynnössä.
Asiakas ilmoittaa laajennuksen pyynnön `_meta`:

```json
"_meta": {
  "io.modelcontextprotocol/protocolVersion": "2026-07-28",
  "io.modelcontextprotocol/clientCapabilities": {
    "extensions": { "io.modelcontextprotocol/tasks": {} }
  }
}
```

Palvelin ilmoittaa saman tunnisteen avaimen alla `capabilities.extensions` omassa
tuloksessaan. Arvo `server/discover` tarkoittaa "tuettu, ei asetuksia". `{}` Tämä harjoitus dokumentoi varatoiminnan näin:

Asiakas ei ilmoita Tasks-laajennusta ja kutsuu...

| Palvelin... | Miksi | Suorittaa raportin synkronisesti ja palauttaa tavallisen, valmiin tuloksen. |
| --- | --- | --- |
| `generate_report` | Ydinprotokollan toimintaan palaaminen onnistuu, joten palvelin mukautuu tilanteeseen. | komennolla |
| `generate_report` Palauttaa virheen `require_approval: true` | komennolla `-32021` Kesken tehtävän tarvittava hyväksyntä edellyttää tehtävää, joten palvelimen on hylättävä pyyntö. `data.requiredCapabilities.extensions`. | tai |
| `tasks/get`, `tasks/update`Palauttaa virheen `tasks/cancel` | Tasks-määritys edellyttää tätä asiakkailta, jotka eivät ilmoittaneet laajennusta. `-32021`. | SDK valvoo myös etuliitesääntöä. Määriteltäessä |

aliluokkaa, jonka `Extension` tunnisteessa on
etuliite, Python antaa `TypeError` heti, kun se lukee
luokan.

## Tehtävän toiminta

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

Tehtävä on aina yhdessä viidestä tilasta.

| Tila | Päätetila | Mitä `tasks/get` sisältää |
| --- | --- | --- |
| `working` | Ei | `pollIntervalMs` jos palvelin ehdottaa sellaisen |
| `input_required` | Ei | `inputRequests`, joka sisältää kaikki keskeneräiset pyynnöt |
| `completed` | Kyllä | `result`, alkuperäisen pyynnön tuloksen, vaikka sillä olisi `isError: true` |
| `failed` | Kyllä | `error`, tehtävän päättäneen JSON-RPC-virheen |
| `cancelled` | Kyllä | Ei mitään ylimääräistä |

## Suorita harjoitus

Määritä [Python-ratkaisu](solution/python/README.md)ja suorita sitten tämä komento hakemistosta
`solution/python`:

```powershell
python -W error client.py
```

Asiakas käynnistää kolme erillistä palvelinprosessia stdio-yhteyden kautta. Kaikki kolme käyttävät
samaa SQLite-tiedostoa. Tuloste näyttää tältä:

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

| Tuloste | Mitä se osoittaa |
| --- | --- |
| `protocolVersion` | Asiakas ja palvelin käyttivät versiota 2026-07-28. |
| `withoutExtension` | Ilman käyttöönottoa sama työkalu palautti tavallisen tuloksen. Tehtävää ei luotu. |
| `approvalWithoutExtension` | Kutsu, jota ei voi suorittaa loppuun ilman tehtävää, hylättiin virheellä `-32021`. |
| `handle` | Käyttöönoton jälkeen palvelin palautti tehtäväkahvan. Asiakas tallensi sen ja katkaisi yhteyden. |
| `input requested` | Uusi asiakas, joka keskusteli uuden palvelinprosessin kanssa, pollasi tallennettua kahvaa ja havaitsi tehtävän tarvitsevan hyväksyntää. |
| `resumed` | Hyväksynnän jälkeen tehtävä valmistui ja palautti saman raporttitekstin. |

### Tarkastele viestiliikenteen jäljitystä

Streamable HTTP:n kautta tehty suoritus on tallennettu tiedostoon
[`fixtures/wire-trace-2026-07-28.json`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/fixtures/wire-trace-2026-07-28.json).
Siinä näkyy kahdeksan vaihtoa: `server/discover`, `tools/call` joka palauttaa
tehtävän, neljä `tasks/get` pollauspyyntöä, yksi `tasks/update`ja lopullinen `tasks/get`.
Jokainen pyyntö sisältää `io.modelcontextprotocol/protocolVersion: 2026-07-28`
kohdassa `_meta`. Tehtävä-ID:t on korvattu tunnisteella `<taskId>`. Tässä on pollaus, jossa tehtävän havaitaan odottavan syötettä:
Tästä katkelmasta on jätetty pois muutamia kenttiä, kuten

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

, `createdAt`, `ttlMs`pyynnön
sisältö `requestedSchema`ja palvelimen `_meta`. Huomaa, että
`tasks/get` tulos käyttää `resultType: "complete"`. Vain `CreateTaskResult`
kohdasta `tools/call` käyttää `"task"`.

Tarkista tallennettu jäljitys suorittamalla `python -W error wire_trace.py --check`
hakemistosta `solution/python`.

## Tunne säännöt

Nämä säännöt perustuvat
[Tasks-määritykseen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
, ellei taulukossa toisin mainita. Avainsanat vastaavat täsmälleen määrityksen avainsanoja.

| Sääntö | Avainsana | Missä se näkyy harjoituksessa | Lähde |
| --- | --- | --- | --- |
| Palvelin palauttaa `CreateTaskResult` asiakkaalle, joka ei sisällyttänyt laajennusta kyseiseen pyyntöön | **EI SAA** | `intercept_tool_call` tarkistaa ensin pyynnössä ilmoitetut laajennukset. | [Ominaisuuksista neuvotteleminen][spec-negotiation] |
| Palvelin palauttaa `CreateTaskResult` harkintansa mukaan, pyyntökohtaisesti | **VOI** | `word_count` vastaa aina välittömästi. `generate_report` palauttaa tehtävän. | [Ominaisuuksista neuvotteleminen][spec-negotiation] |
| Laajennuksen ilmoittava asiakas on valmis käsittelemään joko `CallToolResult` tai `CreateTaskResult` | **TÄYTYY** | `TasksClientExtension` väittää `resultType: "task"`. | [Ominaisuuksista neuvotteleminen][spec-negotiation] |
| Palvelin, joka ei voi palvella laajennusta ilmoittamatonta asiakasta ilman tehtävää, palauttaa `-32021` ja nimeää laajennuksen | **TÄYTYY** | `require_approval` ilman käyttöönottoa | [Ominaisuuksista neuvotteleminen][spec-negotiation] |
| `resultType` on `"task"` kohdassa `CreateTaskResult` eikä koskaan missään muussa tuloksessa | **TÄYTYY**, **EI SAA** | Kahvat käyttävät `"task"`. `tasks/*` tulokset käyttävät `"complete"`. | [Polymorfiset tulokset][spec-polymorphic] |
| Palvelin palauttaa `CreateTaskResult` vasta, kun tehtävä on luotu pysyvästi | **EI SAA** | SQLite-lisäys vahvistetaan ennen kahvan palauttamista. | [Tehtävän luominen][spec-creation] |
| Asiakkaat noudattavat `pollIntervalMs`arvoa, joka voi muuttua tehtävän aikana | **TULISI**, **VOI** | `TaskClient.wait` käyttää uusinta aikaväliä: 250 ms työn aikana ja 1000 ms syötettä odotettaessa. | [Tehtävän pollaus][spec-polling] |
| Asiakkaat tallentavat tehtävä-ID:t, jotta pollaus voi jatkua uudelleenkäynnistyksen jälkeen | **TULISI** | `save_handle` ja `load_handle` | [Tehtävän pollaus][spec-polling] |
| Kullekin `input_required`, `inputRequests` sisältää kaikki keskeneräiset pyynnöt | **TÄYTYY** | `tasks/get` palauttaa `approval-1` kunnes siihen vastataan. | [Tehtävän pollaus][spec-polling] |
| Asiakkaat käsittelevät jokaisen `inputRequests` merkinnän kuten vastaavan erillisen pyynnön | **TÄYTYY** | Oletusarvoinen vastauskäytäntö `decline_all`kieltäytyy kaikesta, mitä ihminen ei ole tarkistanut. | [Tehtävän päivityspyynnöt][spec-update] |
| Jokaisen `inputRequests` avaimen on oltava yksilöllinen tehtävän koko elinkaaren ajan | **TÄYTYY** | `approval-1` annetaan vain kerran. Asiakas vastaa kuhunkin avaimeen kerran. | [Tehtävän päivityspyynnöt][spec-update] |
| Palvelin kuittaa `tasks/update` tyhjällä tuloksella ja sivuuttaa avaimet, joille ei ole avoimia pyyntöjä | **PITÄÄ**, **PITÄISI** | Tuntemattomat ja toistetut avaimet kuitataan, mutta niillä ei ole vaikutusta. | [Tehtävän päivityspyynnöt][spec-update] |
| Peruutuksessa käytetään `tasks/cancel`, ei koskaan `notifications/cancelled` | **EI SAA** | `TaskClient.cancel` | [Tehtävän peruutus][spec-cancel] |
| Peruutuskuittauksen jälkeen tila voi pysyä `working` ja päätyä muuhun tilaan kuin `cancelled` | **VOI** | Käynnissä oleva tehtävä pysähtyy seuraavassa vaiheessaan. Valmis tehtävä pysyy `completed`. | [Tehtävän peruutus][spec-cancel] |
| `failed` ei koskaan käytetä työkalun tulokselle, jonka `isError: true`. Epäonnistunut tehtävä sisältää `error`, ja sen pitäisi sisältää `statusMessage` | **EI SAA**, **PITÄÄ**, **PITÄISI** | Hylätty hyväksyntä on `completed` tilassa `isError`. Renderöintivirhe on `failed` tilassa `-32603`. | [Tehtävän suorituksen virheet][spec-exec-errors] |
| Streamable HTTP -yhteydessä asiakas asettaa `Mcp-Name` arvoon `params.taskId` kohdetta varten `tasks/get`, `tasks/update`, ja `tasks/cancel` | **PITÄÄ** | Pyyntömallit asettavat `name_param = "taskId"`, joten SDK täyttää otsakkeen. | [Reititysotsakkeet][spec-routing] |
| Virheellinen tai tuntematon `taskId` palauttaa `-32602` | **PITÄÄ** kohteelle `tasks/get`, **PITÄISI** päivitykselle ja peruutukselle | Kaikki kolme menetelmää palauttavat `-32602` "Failed to retrieve task: Task not found". | [Protokollavirheet][spec-protocol-errors] |
| Asiakas, joka ei ole ilmoittanut laajennuksesta, mutta lähettää `tasks/get`, `tasks/update`, tai `tasks/cancel` saa `-32021` | **PITÄÄ** | `_load` kutsuu SDK:n `require_client_extension`. | [Protokollavirheet][spec-protocol-errors] |
| Tehtävätunnisteissa on niin paljon entropiaa, ettei ulkopuolinen voi arvata niitä | **PITÄÄ** | `secrets.token_urlsafe(32)` | [Tietoturvanäkökohdat][spec-security] |
| Palvelin todentaa ja valtuuttaa jokaisen tehtäväpyynnön | **PITÄÄ** | Jokainen tehtävä tallennetaan omistajansa kanssa, ja se ladataan vain kyseiselle omistajalle. | [Tietoturvanäkökohdat][spec-security] |
| TTL-ajan kuluttua palvelin voi merkitä tehtävän `failed` ja poistaa sen | **VOI** | Labra poistaa vanhentuneen tehtävän ja palauttaa `-32602` "Task has expired". | [Tehtävän kysely][spec-polling] |
| HTTP-yhteydessä palvelin hylkää `Mcp-Name` otsakkeen, joka ei vastaa runkoa, HTTP 400 -virheellä ja `-32020` | **PITÄÄ** (ytimen) | `check_routing_header` | [Streamable HTTP -palvelimen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation) |

### Harjoittele tässä laboratoriossa

Nämä valinnat eivät ole määrityksen vaatimuksia. Ne ovat teknisiä käytäntöjä, jotka
tekevät laboratoriosta turvallisemman tai helpommin seurattavan.

- **Sama virhe toisen kutsujan tehtävästä.** Määritys edellyttää
  valtuutuksen tarkistamista jokaisessa tehtäväpyynnössä, mutta ei määrittele virhettä
  väärälle kutsujalle. Labra palauttaa saman `-32602` "Task not found" -virheen kuin
  puuttuvasta tehtävästä, joten kutsuja ei voi päätellä, onko jonkun toisen tehtävä
  olemassa.
- **Viiveen kasvattaminen satunnaisuudella.** Kun palvelin ehdottaa aikaväliä, asiakas
  odottaa sen ajan ja lisäksi enintään 10 %:n satunnaisen viiveen, mikä hajauttaa useiden
  asiakkaiden pyyntöjä. Ilman ehdotusta viive kasvaa yhdestä sekunnista enintään 30
  sekuntiin.
- **`Mcp-Name` validointi kohteelle `tasks/*`.** Ytimen otsaketaulukossa luetellaan
  `Mcp-Name` vain kohteelle `tools/call`, `resources/read`, ja `prompts/get`, ja
  SDK tarkistaa vain nämä menetelmät. Koska Tasks-määritys edellyttää asiakkaiden
  lähettävän `Mcp-Name` reititystä varten, labra soveltaa ytimen palvelinvalidoinnin
  sääntöä myös `tasks/*` , jotta reititin ja palvelin eivät ole eri mieltä siitä,
  mihin tehtävään pyyntö kohdistuu.
- **Laiska työntekijä.** Simuloitu raportti etenee yhden vaiheen joka kerta, kun
  tehtävä ladataan, kellonajan perusteella. Näin testit pysyvät deterministisinä.
  Oikea palvelin suorittaa työn taustalla tai jonossa.
- **SQLite-tallennus.** SQLite riittää osoittamaan, että tehtävä säilyy palvelimen
  uudelleenkäynnistyksen jälkeen. Useita palvelininstansseja sisältävä käyttöönotto tarvitsee jaetun tallennustilan
  tai reitityksen `Mcp-Name` tehtävän sisältävään instanssiin.
- **Paikallinen pääkäyttäjä stdio-yhteydessä.** Stdio-yhteydessä ei ole todennusta, joten jokainen
  stdio-tehtävä kuuluu paikalliselle käyttäjälle. HTTP-yhteydessä tehtävät kuuluvat
  todennetulle kutsujalle.
- **Kiinteät esittelytunnukset.** HTTP-testit hyväksyvät tunnukset `alice-token` ja
  `bob-token`. Oikea palvelin tarkistaa valtuutuspalvelimen
  myöntämät tunnukset.

> [!WARNING]
> Tehtävätunniste ei todista, että kutsujalla on oikeus nähdä tehtävä. Määritys
> sallii palvelimen käsitellä tehtävätunnisteita hallussapitotunnuksina omaan tallennettuun tilaansa, mutta
> edellyttää silti todennuksen ja valtuutuksen tarkistamista jokaisessa tehtävä-
> pyynnössä. Sido jokainen tehtävä sen luoneeseen kutsujaan.

## Palvelimen toiminnan ymmärtäminen

[`server.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/server.py) määrittelee yhden laajennusluokan.
`intercept_tool_call` suoritetaan ennen SDK:n normaalia työkalunkäsittelyä, joten se voi
valita tuloksen muodon:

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

`methods()` rekisteröi `tasks/get`, `tasks/update`, ja `tasks/cancel` objekteina, joita SDK tarjoaa vain protokollaversiossa
`MethodBinding` protokollaversiossa
2026-07-28. Jokainen tehtävämenetelmä lataa tehtävän samalla tavalla tässä järjestyksessä:

1. Tarkista, että `Mcp-Name` vastaa arvoa `params.taskId` HTTP-yhteydessä.
2. Tarkista, että tämä pyyntö ilmoitti laajennuksesta.
3. Lataa tehtävä vain sen omistavalle kutsujalle.
4. Poista tehtävä ja palauta virhe, jos sen TTL-aika on kulunut.
5. Vie simuloitu työ nykyhetkeen.

`tasks/cancel` tallentaa vain aikeen. Käynnissä oleva tehtävä pysähtyy seuraavalla
vaiherajalla. Syötettä odottavalla tehtävällä ei ole keskeneräistä työtä, joten se
peruutetaan heti. Jo päättynyt tehtävä säilyttää päätetyn tilansa.

Labra ei toteuta `tasks/result` eikä `tasks/list`. Ne kuuluvat
vanhempaan kokeelliseen Tasks-rajapintaan, eivätkä ne ole osa laajennusta.

## Asiakkaan toiminnan ymmärtäminen

[`client.py`](../../../../05-AdvancedTopics/mcp-tasks/solution/python/client.py) tarjoaa kaksi tapaa käyttää tehtävää.

- **Läpinäkyvä.** `TasksClientExtension` ilmoittaa laajennuksesta ja pyytää
  tuloksia menetelmällä `resultType: "task"`. `Client.call_tool` ja kyselee sitten tehtävän tilaa
  puolestasi sekä palauttaa lopullisen `CallToolResult`, joten koodisi näyttää samalta
  kuin kutsu, jossa ei käytetä tehtävää.
- **Eksplisiittinen.** `session.call_tool(..., allow_claimed=True)` palauttaa raaka-
  kahvan. Tallenna se ja välitä se myöhemmin menetelmälle `TaskClient.wait`, joka kyselee tilaa, vastaa
  jokaiseen syötepyyntöön kerran ja palauttaa lopputilan.

```python
handle = await first.session.call_tool("generate_report", arguments, allow_claimed=True)
save_handle(handle_file, handle)
# ...later, in a new process...
saved = load_handle(handle_file)
state = await TaskClient(second.session, answer=approve_and_show).wait(saved)
```

`final_result` muuntaa päättyneen tehtävän sellaiseksi tulokseksi, jonka `tools/call` olisi
palauttanut. Se nostaa `MCPError` virheen kohteelle `failed` ja `TaskCancelledError` virheen kohteelle
`cancelled`.

> [!NOTE]
> Esittely hyväksyy syötepyynnön automaattisesti, jotta se voi suorittua ilman
> sinua. Oikeassa ympäristössä näytä syötteen pyyntö ihmiselle aivan kuten näyttäisit
> suoran `elicitation/create` pyynnön. Tehtävä ei ole luotetumpi kanava.

## Käyttäytymisen varmistaminen

Suorita hakemistossa [`solution/python`](solution/python/README.md), testit 21
`test_tasks.py`:

```powershell
python -W error -m unittest -v test_tasks
```

Useimmat testit tarkistavat myös kielteisen tapauksen, joten ne epäonnistuvat oikeasta syystä, jos
toiminta rikkoutuu.

| Testi | Mitä se todistaa |
| --- | --- |
| `test_without_opt_in_same_call_returns_complete_result_and_creates_no_task` | Ilman käyttöönottoa kutsu palauttaa täydellisen tuloksen ja tehtäväsäilö pysyy tyhjänä. Sama käyttöönoton sisältävä kutsu luo yhden tehtävän. |
| `test_tasks_methods_without_negotiation_are_rejected_with_32021` | `tasks/get`, `tasks/update`, ja `tasks/cancel` asiakkaalta, joka ei ilmoita laajennuksesta, palauttavat `-32021` ja ilmoittavat laajennuksen nimen. Hylätyllä peruutuksella ei ole vaikutusta. |
| `test_call_that_needs_a_task_is_rejected_with_32021_without_opt_in` | Kutsu, jota ei voi suorittaa ilman tehtävää, hylätään eikä tehtävää luoda. |
| `test_server_advertises_tasks_and_identifiers_need_a_vendor_prefix` | `server/discover` mainostaa laajennusta versiossa 2026-07-28. Etuliitteetön tunniste hylätään. |
| `test_opted_in_client_gets_immediate_result_for_fast_tool_and_task_for_long_tool` | Laajennukseen suostunut asiakas saa heti tuloksen menetelmästä `word_count` ja tehtävän menetelmästä `generate_report`. Virheelliset argumentit palauttavat työkalun virheen, eivät tehtävää. |
| `test_call_tool_resolves_a_task_transparently` | `Client.call_tool` palauttaa tehtävän lopullisen tuloksen. |
| `test_task_survives_client_and_server_restart` | Uusi palvelin ja uusi asiakas jatkavat samalla SQLite-tiedostolla tallennetun kahvan avulla tehtävän suorituksen loppuun. Tallennettu kahva ei sisällä omistajaa. Tyhjä säilö palauttaa "Task not found". |
| `test_poll_loop_honours_suggested_interval_and_sends_task_id_in_mcp_name` | Kun satunnaisviive ei ole käytössä ja kello on vale, asiakas odottaa täsmälleen ehdotetut aikavälit (250 ms ja sitten 1000 ms syötettä odotettaessa). Jokainen `tasks/*` pyyntö sisältää tehtävätunnisteensa otsakkeessa `Mcp-Name`. |
| `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Käytäntö: satunnaisviive ainoastaan lisää aikaa ja pysyy alle 10 %:ssa. Ilman ehdotusta viive kaksinkertaistuu enintään 30 sekuntiin. |
| `test_tasks_request_with_wrong_mcp_name_is_rejected_with_32020` | Väärä tai puuttuva `Mcp-Name` palauttaa HTTP 400 -virheen ja `-32020`. Oikea otsake palauttaa tehtävän. |
| `test_tasks_update_supplies_requested_input_and_task_resumes` | `tasks/update` vastaa `approval-1`, ja tehtävä jatkuu ja valmistuu. Tuntemattomat ja toistetut avaimet sivuutetaan. |
| `test_declined_input_completes_with_tool_error_not_failed` | Hylätty hyväksyntä päättyy tilaan `completed` ja sisältää `isError: true`, ei tilaa `failed`. |
| `test_completed_task_carries_the_tool_result` | Valmis tehtävä sisältää työkalun tuloksen. Käynnissä olevalla tehtävällä ei vielä ole tulosta. |
| `test_failed_task_carries_the_json_rpc_error` | Epäonnistunut tehtävä sisältää `-32603` ja tilaviestinnän. `final_result` nostaa sen. |
| `test_cancel_is_intent_and_task_stops_at_next_step` | Peruutuskuittauksen jälkeen tehtävä on edelleen tilassa `working`. Se on `cancelled` vasta seuraavan vaiheen jälkeen. |
| `test_cancel_after_completion_keeps_completed_and_waiting_task_cancels_at_once` | Valmiin tehtävän peruuttaminen jättää sen tilaan `completed`. Syötettä odottava tehtävä peruutetaan heti. |
| `test_different_principal_is_denied_the_handle` | Toinen kutsuja, jolla on oikea tehtävätunniste, saa kaikista kolmesta tehtävämenetelmästä vastauksen "Task not found". Omistajan tehtävä valmistuu silti. |
| `test_unknown_and_expired_task_ids_are_invalid_params` | Tuntemattomat ja vanhentuneet tehtävätunnisteet palauttavat `-32602`, ja vanhentunut tehtävä poistetaan. |
| `test_committed_trace_proves_a_2026_07_28_tasks_run` | Tallennettu jälki lähetti version 2026-07-28 jokaisessa pyynnössä. Alemman version käyttö tai puuttuva `Mcp-Name` havaitaan. |
| `test_fresh_capture_matches_the_committed_trace` | Uusi tallenne vastaa tallennettua jälkeä. |
| `test_documented_client_resumes_in_new_processes` | `client.py` suoritetaan oikeissa aliprosesseissa, tulostaa aiemmin näytetyn raportin ja poistaa tilahakemistonsa. |

## Vianmääritys

| Oire | Syy ja korjaus |
| --- | --- |
| `-32021` "Client did not declare required extension" | Pyyntö ei ilmoittanut `io.modelcontextprotocol/tasks`. Välitä `extensions=[TasksClientExtension()]` kohteelle `Client`. Ilmoitus tehdään pyyntökohtaisesti, joten jokaisen tehtäväpyynnön on sisällettävä se. |
| `-32602` "Failed to retrieve task: Task not found" | Tunniste on väärä, tehtävä kuuluu toiselle kutsujalle tai palvelin käynnistettiin eri `--db` tiedostolla. |
| `-32602` "Failed to retrieve task: Task has expired" | Tehtävän 15 minuutin TTL-aika on kulunut. Aloita uusi tehtävä. |
| HTTP 400 ja `-32020` | `Mcp-Name` ei vastaa arvoa `params.taskId`. Lähetä tehtäväpyyntömallit kohteesta `client.py`, joka asettaa otsakkeen puolestasi. |
| `UnexpectedClaimedResult` | Kutsuit menetelmää `session.call_tool` tehtävän tulokselle ilman `allow_claimed=True`. Käytä menetelmää `Client.call_tool`, tai välitä `allow_claimed=True` ja käsittele kahva itse. |
| `test_fresh_capture_matches_the_committed_trace` epäonnistuu SDK-päivityksen jälkeen | Jälki tallentaa SDK:n asiakasnimen ja version. Luo se uudelleen komennolla `python -W error wire_trace.py` ja tarkista diff. |

## Mitä tämä korvaa

Vuoden 2025-11-25 määrityksessä oli kokeellinen
[tehtäväapuohjelma](https://modelcontextprotocol.io/specification/2025-11-25/basic/utilities/tasks)
ydinprotokollassa. Se käytti `task` pyynnön parametria ja estävää
`tasks/result` menetelmää sekä `tasks/list`.
[SEP-2663](https://modelcontextprotocol.io/seps/2663-tasks-extension) siirsi
tehtävät tähän laajennukseen ja muutti suunnittelua:

- Palvelin päättää pyyntökohtaisesti, palauttaako se tehtävän. Asiakas vain
  ilmoittaa osaavansa käsitellä sellaisen.
- `tasks/get` palauttaa lopullisen tuloksen suoraan, joten `tasks/result`.
- Ei ole `tasks/list`, joten yksi kutsuja ei voi löytää toisen kutsujan
  tehtäviä.
- Kesken tehtävän annettava syöte käyttää `inputRequests` ja `tasks/update`, samoja rakenteita
  kuin monen edestakaisen viestin pyynnöissä.

Laajennus ei ole yhteensopiva kokeellisen version kanssa siirtotasolla. Älä
kopioi vanhempia `tasks/result` tai `tasks/list` esimerkkejä nykyiseen
toteutukseen. Tämän harjoituksen palvelin vastaa molempiin menetelmiin virheellä `-32601` Method
not found.

Tämä harjoitus jatkaa käytännössä kohdassa
[protokollan edistyneet ominaisuudet](../mcp-protocol-features/README.md#logging-and-extensions),
olevaa Tehtävät-kappaletta, jossa Tehtäviä ei tarkoituksella mainita. Katso muita Beta-laajennuksia kohdasta
[Beta-laajennukset](../mcp-beta-extensions/README.md).

## Rajoitukset

Näitä osia ei testattu. Käsittele niitä tilassa **VARMENTAMATON**.

- Muut kielet. Tässä dokumentoidaan vain Python-ratkaisu.
- Oikea OAuth, TLS ja verkkokuuntelijat. HTTP-testit käyttävät muistissa toimivaa
  ASGI-siirtoa ja kiinteitä demotunnuksia.
- `notifications/tasks` protokollan `subscriptions/listen`. Palvelin **VOI** työntää
  tehtävän tilan tällä tavalla, mutta tässä harjoituksessa käytetään vain kyselyitä.
- Palvelinpuolen nopeusrajoitus asiakkaille, jotka tekevät kyselyitä tiheämmin kuin
  `pollIntervalMs`.
- Reititys `Mcp-Name` usean palvelininstanssin välillä.
- Vastaukset `-32601` kohdille `tasks/result` ja `tasks/list` tarkistettiin
  manuaalisella pyynnöllä, ei testillä.

## Lähteiden alkuperä

- [Tehtävälaajennuksen yleiskatsaus](https://modelcontextprotocol.io/extensions/tasks/overview)
  ja [laajennusten yleiskatsaus,](https://modelcontextprotocol.io/extensions/overview),
  joka kertoo Beta-vaiheen. Vaiheet määritellään asiakirjassa
  [SEP-3392](https://modelcontextprotocol.io/seps/3392-extension-lifecycle).
- Tehtävien määritys ja skeema, lukittu versioon `modelcontextprotocol/ext-tasks`
  commit `cc9aaac1047a9440b07486e38f37060bbebeef4c`:
  [`specification/2026-07-28/tasks.md`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md)
  sekä
  [`schema/2026-07-28/schema.ts`](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/schema/2026-07-28/schema.ts).
- [SEP-2663: Tehtävälaajennus](https://modelcontextprotocol.io/seps/2663-tasks-extension)
  ja [SEP-2133: Laajennukset](https://modelcontextprotocol.io/seps/2133-extensions).
- Core-version 2026-07-28 sivut:
  [laajennusten neuvottelu](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning#extension-negotiation),
  [virhekoodit](https://modelcontextprotocol.io/specification/2026-07-28/basic/index),
  sekä [Streamable HTTP -palvelimen validointi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#server-validation).
- `mcp==2.3.0` (asennettu wheel-paketti): `mcp/server/extension.py` (`MethodBinding`,
  `Extension`, `intercept_tool_call`), `mcp/client/extension.py`
  (`ResultClaim`, `ClientExtension`), `mcp/server/mcpserver/server.py`
  (`require_client_extension`), `mcp/shared/inbound.py` (`Mcp-Name` käsittely),
  `mcp/server/request_state.py` (`authenticated_principal`), ja
  `mcp_types/_types.py` (vain vuoden 2025-11-25 versiossa olevat tehtävätyypit).

Palaa kohtaan [moduulin oppimispolku](../README.md#lessons-and-sample-projects).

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
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Turvalliset MCP-työkalujen uudelleenyritykset: luotettavuuden sivuvaunukuvio

Puuttuva vastaus ei tarkoita, että toiminto olisi jäänyt tekemättä. Tukipyyntötyökalu
voi luoda tukipyynnön `T-0001` ja menettää sitten yhteyden ennen kuin asiakas näkee
tuloksen. Jos asiakas yrittää sokeasti uudelleen, se saattaa luoda `T-0002`.

Tässä oppitunnissa opit tunnistamaan epävarman lopputuloksen, pitämään aiotulle toiminnolle yhden vakaan
tunnisteen ja tarkistamaan tukipyyntöjärjestelmän ennen uutta yritystä.
Mukana oleva Python-harjoitus toimii paikallisesti vakiokirjaston
ja SQLiten avulla.

> Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Taso:** Keskitaso. **Kesto:** 60–120 minuuttia, asennukseen ja latauksiin kuluvaa aikaa lukuun ottamatta.
Tämä valinnainen haara seuraa [MCP-kehityksen parhaita käytäntöjä](../README.md);
ja niiden dokumenttihaku on suoritettu ensin. Sinun tulisi osata lukea Pythonia,
suorittaa komentoja sekä tunnistaa MCP-työkalut ja JSON-objektit. Pilvitiliä
tai mallin API-avainta ei tarvita.

## Oppimistavoitteet

Tämän oppitunnin jälkeen osaat:

- Selittää, miksi kadonnut vastaus ei todista kirjoitusoperaation epäonnistuneen.
- Erottaa operaatioavaimen pyyntö-, tehtävä- tai tukipyyntötunnuksesta.
- Verrata annetuilla testeillä sokeaa ja suojattua uudelleenyritystä.
- Päättää, milloin tulos täsmäytetään ja milloin uudelleen yrittämisen sijaan pysähdytään.
- Erottaa tehtävien, tilausten ja etenemisen protokollapalautumisen
  oman sivuvaunusi palautumisesta.

## Miksi aikakatkaisu tarkoittaa ”lopputulos tuntematon”

Oletetaan, että asiakas kutsuu `create_support_ticket` operaatioavaimella
`op-login-ticket-0001`. Operaatioavain on yhden
aiotun toiminnon vakaa tunniste, jota käytetään uudelleen, jos toiminto on yritettävä uudelleen:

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

Yhteys katkeaa sen jälkeen, kun tukipyyntö on tallennettu, mutta ennen tuloksen saapumista.
Asiakas tietää vain, että vastaus puuttuu. Se ei tiedä, puuttuuko
tukipyyntö. Operaatioavaimen uudelleenkäyttö antaa työkalulle mahdollisuuden löytää ja palauttaa
`T-0001` sen sijaan, että se loisi `T-0002`.

## Mitä luotettavuuden sivuvaunu tekee

Luotettavuuden sivuvaunu on sovelluskoodia, joka ylläpitää palautumistilaa
työkalun ympärillä. Se voi olla kirjasto, väliohjelmisto, tietokantapohjainen palvelu tai yksinkertaisesti
osa työkalun toteutusta. Sen ei tarvitse olla erillinen prosessi,
eikä se ole MCP-protokollan ominaisuus.

Sivuvaunulla on neljä tehtävää:

1. tallenna aiottu toiminto ennen ulkoisen järjestelmän kutsumista;
2. anna vain yhden työntekijän varata kyseinen toiminto;
3. tallenna palautumiseen tarvittava tila kaatumisen varalta; ja
4. tarkista ulkoinen järjestelmä, kun lopputulos on epävarma.

MCP:ssä `2026-07-28`, MCP:llä ei ole
protokollatason istuntoa, joten operaatioavain on tavallinen työkalun argumentti,
joka perustuu pysyvään sovellustilaan. Sama kuvio toimii myös aiempien
MCP-versioiden kanssa.

## Neljä tunnistetta, jotka ratkaisevat eri ongelmia

Nämä tunnisteet liittyvät toisiinsa, mutta ne eivät ole keskenään vaihdettavissa:

| Tunniste | Mitä se yksilöi | Säilyykö uudelleenyrityksessä? |
| --- | --- | --- |
| JSON-RPC-tunnus | Yhden pyynnön ja vastauksen | Ei; käytä uutta pyyntötunnusta |
| MCP-tehtävätunnus | Yhden pitkäkestoisen tehtävän | Kyllä; säilytä se kyselyjä varten |
| Operaatioavain | Yhden aiotun toiminnon | Kyllä; käytä sitä uudelleen kyseisessä toiminnossa |
| Tukipyyntötunnus | Tallennetun tuloksen | Kyllä; palauta se tarkistuksen jälkeen |

Edistymisilmoitukset ja jäljityskonteksti auttavat pyynnön havainnoinnissa.
Peruutus pyytää työtä pysähtymään. Mikään näistä ei estä kaksoistukipyynnön luomista.

## Rakenna suojaus

Luo operaatioavain ennen ensimmäistä työkalukutsua ja tallenna se
työnkulun yhteyteen. Kaikissa saman aiotun tukipyynnön luomisyrityksissä käytetään samaa avainta:

```json
{
  "operation_key": "op-login-ticket-0001",
  "title": "Cannot sign in"
}
```

Eri aiottu tukipyyntö saa uuden avaimen. Tuotannossa luo läpinäkymätön,
vaikeasti arvattava arvo sen sijaan, että sisällyttäisit avaimeen asiakastietoja.

Tässä on ehdotettu MCP-työkalumäärittely apuohjelman ympärille rakennetulle sovittimelle.
Alla oleva harjoitus kutsuu tavallisia Python-metodeja: se ei rekisteröi tätä
määrittelyä, validoi näitä skeemoja eikä tarjoa MCP:n siirtotason päätepistettä.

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

Tunnistetun kutsujan identiteetti tulee palvelimen kontekstista, ei
mallin toimittamista työkalun syötteistä. Rajaa kunkin tallennetun operaation laajuus seuraavasti:

- kyseinen kutsuja, vuokraaja tai palvelutili;
- työkalun nimi ja versio; ja
- ulkoisen toiminnon määrittävien normalisoitujen syötteiden tiiviste.

Syötetiiviste vastaa yksinkertaiseen kysymykseen: ”Pyydetäänkö tässä uudelleenyrityksessä samaa
tukipyyntöä?” Jos avain kuuluu jo eri otsikolle, hylkää kutsu.
Aiemman tuloksen palauttaminen muuttuneelle syötteelle peittäisi sopimusvirheen.

Tallenna varaus yhdellä atomisella tietokantaoperaatiolla. ”Atominen” tarkoittaa, etteivät kaksi työntekijää
voi molemmat havaita tyhjää tietuetta ja ryhtyä sen omistajiksi. Prosessin sisäinen
lukko ei riitä, jos toinen palvelininstanssi voi vastaanottaa uudelleenyrityksen.

Työnkulku luo avaimen, kun toiminto on `planned`. Esimerkki tallentaa sitten
seuraavat tilat:

- `claimed`: yksi työntekijä on varannut operaation;
- `completed`: tukipyyntöjärjestelmä palautti tuloksen; ja
- `verified`: tukipyyntöjärjestelmästä tehty luku vahvistaa tuloksen.

Kaatuminen voi jättää tallennetun tilan arvoon `claimed` vaikka tukipyyntö olisi jo
luotu. Käsittele jokaista päättämätöntä varausta epävarmana, kunnes ulkoinen näyttö
ratkaisee tilanteen. Älä oleta, että `claimed` tarkoittaa ”mitään ei tapahtunut”.

## Palauta tila ennen uudelleenyritystä

Kun työkalukutsu epäonnistuu, selvitä, mitä tiedetään, ennen kuin lähetät uuden ulkoisen
kirjoitusoperaation:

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

Tukipyyntö-API:n kutsua edeltävä validointivirhe on tunnettu epäonnistuminen.
Älä yritä samoilla virheellisillä syötteillä uudelleen: korjaa ne ensin. Jos korjaus muuttaa
aiottua tukipyyntöä, luo uudelle toiminnolle uusi avain.

Jos pyyntö on saattanut saapua tukipyyntöjärjestelmään, täsmäytä tilanne ensin.
Täsmäyttäminen tarkoittaa tallennetun varauksen vertaamista auktoritatiiviseen tukipyyntö
tietueeseen. Palauta olemassa oleva tukipyyntö, jos löytyy täsmälleen yksi vastaava tietue.
Yritä uudelleen vain, kun tukipyynnön puuttuminen on varmistettu ja jatkojärjestelmän sopimus
tekee uudesta yrityksestä turvallisen.

”Ei löytynyt” ei aina ole ratkaiseva tulos. Lopulta yhtenäistyvää
hakua käyttävä palveluntarjoaja saattaa vaatia rajattua odotusaikaa ja uutta tarkistusta. Jos järjestelmää ei voi
hakea, se antaa ristiriitaisia tuloksia tai ei pysty turvallisesti estämään uuden
yrityksen kaksoiskappaletta, pysähdy ja ilmoita `outcome unknown`. Tätä pysähtymistä kutsutaan joskus
”suljetuksi virhetilaksi”: työnkulku kieltäytyy arvaamasta.

## Näyttö, tehtävät ja peruutus

Työkalun vastaus kertoo, mitä työkalu ilmoitti. Tallennettu tarkistuspiste kertoo, mitä
työnkulku tallensi. Vahvin näyttö tulee tuloksen omistavalta
järjestelmältä: tässä esimerkissä tukipyyntöjärjestelmästä tehdyltä luvulta, joka löytää täsmälleen yhden
vastaavan tukipyynnön.

Sovita näyttö riskiin. Palveluntarjoajan viestitunnus voi riittää
pienen riskin ilmoitukselle. Maksut, käyttöönotot ja tuhoavat toiminnot saattavat
vaatia palveluntarjoajan tilan, kirjanpidon tai manuaalisen tarkistuksen.

MCP Tasks -laajennus täydentää tätä mallia pitkäkestoisessa työssä. Tehtävä
tunnuksen avulla asiakas voi jatkaa kyselyjä yhteyden katkeamisen jälkeen, mutta se ei yksilöi
itse tukipyyntöä eikä estä sen kaksoiskappaleita. Kun Tasks-laajennusta käytetään, tunnisteet yhdistyvät
näin:

```text
operation key -> Task ID -> ticket ID -> verification evidence
```

Peruutus on yhteistyötä, ei palautustoiminto. Tukipyyntö voidaan silti luoda
peruutuksen vahvistamisen jälkeen, joten epävarma tulos on yhä
täsmäytettävä.

## Palautuminen eri odotustavoissa

Sivuvaunu vastaa yhteen kysymykseen: tapahtuiko kirjoitusoperaationi? MCP 2026-07-28 tarjoaa
asiakkaalle kolme muuta tapaa odottaa työtä, ja jokainen niistä epäonnistuu eri tavalla. Mikään
niistä ei vastaa kysymykseen puolestasi:

| Malli | MCP-mekanismi | Käytettävä tietovirta | Kuka aloittaa sen | Mitä virhetilanteessa tapahtuu | Mitä asiakas tekee seuraavaksi | Harjoitus |
| --- | --- | --- | --- | --- | --- | --- |
| **Kysy myöhemmin uudelleen** | Tasks-laajennus, `io.modelcontextprotocol/tasks`: Beta-laajennus, jonka otat käyttöön erikseen, ei protokollan ydinosa. Kutsu palauttaa kyselyissä käytettävän tehtävätunnuksen `tasks/get`. | Mitään ei pidetä avoinna. Jokainen kysely on oma pyyntönsä. | Asiakas ilmoittaa laajennuksen käytöstä. Palvelin päättää kunkin pyynnön kohdalla, palauttaako se tehtävän. | A `tasks/cancel` vahvistetaan, kun tehtävä on yhä `working`. | Säilytä tehtävätunnus operaatioavaimen rinnalla. Peruuttamisen jälkeen täsmäytä tilanne ennen uutta kirjoitusoperaatiota. | [Tasks-harjoitus](../../05-AdvancedTopics/mcp-tasks/README.md#run-the-lab) |
| **Ilmoita, kun luettelo muuttuu** | Ydinosa `subscriptions/listen`. | Kuuntelupyynnön pitkäkestoinen vastausvirta. | Asiakas nimeämällä haluamansa ilmoitustyypit. | Virta päättyy ilman tulosta. Sen ollessa poissa tehtyä muutosta ei toisteta. | Aloita kuuntelu uudelleen uudella pyyntötunnuksella ja lue sitten uudelleen tarvitsemasi tietue. | [Tilausharjoitus](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Kerro, miten tämä pyyntö etenee** | Ydinosa `notifications/progress` pyyntöä varten `progressToken`. | Kyseisen pyynnön vastausvirta. | Asiakas lähettämällä `progressToken`. Palvelin päättää, raportoiko se. | Vastaus katoaa kirjoitusoperaation suorituksen jälkeen. | Lähetä uusi pyyntö uudella pyyntötunnuksella ja käytä **samaa** operaatioavainta. | [Tilausharjoitus](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Pidä nämä kaksi tasoa erillään:

- **Protokollamekanismit** määrittävät, mitä pyyntöä, virtaa tai tunnistetta käytät seuraavaksi.
  Kadonnutta vastausta ei voi jatkaa: ”Rikkoutunut vastausvirta kadottaa käynnissä olevan
  pyynnön; asiakkaiden **TÄYTYY** lähettää se uudelleen uutena pyyntönä, jolla on uusi pyyntö
  tunnus” ([muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes)).
  Jotta muutosten vastaanottaminen jatkuu kuunteluvirran katkeamisen jälkeen, avaat uuden virran,
  ja tehtävätunnuksella voit jatkaa kyselyjä.
- **Paikallinen palautuminen sivuvaunussa** on tekninen käytäntö: operaatioavain,
  atominen varaus, täsmäyttäminen ensisijaisen tietolähteen kanssa ja pysähtyminen, kun
  lopputulos on tuntematon. Vain tämä taso estää uudelleenyritystä luomasta
  `T-0002`. Se toimii omassa koodissasi protokollasta riippumatta.

Alla olevat jäljet ovat peräisin labrojen todellisista suorituksista muistinsisäisillä siirtokerroksilla, joten
ne eivät näytä todellista verkkokatkosta. Oppitunnissa
[reaaliaikaisesta tietovirran käsittelystä](../../05-AdvancedTopics/mcp-realtimestreaming/README.md#ask-again-later-tell-me-when-it-changes-or-tell-me-how-its-going)
kukin näytetään kokonaan sekä komennoilla, joilla ne tallennetaan ja tarkistetaan.
Kussakin katkelmassa on yksi rivi viestiä kohden: `->` asiakkaalta palvelimelle, `<-`
palvelimelta asiakkaalle, `XX` testivälittäjän pudottama vastaus ja `#` se, mitä
asiakassovellus näki. Katkelmista on jätetty pois `jsonrpc`, pyyntöjen metatiedot ja
joitakin tuloskenttiä; kyseisessä oppitunnissa luetellaan kaikki poisjätöt.

### Peruutuksen kuittaus ei ole palautus

Tiedostosta [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
jossa `<taskId>` peittää satunnaisen tunnuksen:

```text
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
```

**Mitä se näyttää:** palvelin kuittasi peruutuksen, mutta seuraavassa kyselyssä näkyi yhä
tila `working`.
[Tasks-määrityksessä](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation)
sanotaan, että tila "**VOI** pysyä `working` (tai olla jokin muu ei-päättävä tila)
kuittauksen jälkeen ja **VOI** lopulta siirtyä johonkin muuhun päättävään tilaan kuin
`cancelled` jos työ valmistui ennen kuin peruutus ehti vaikuttaa.” Jos
kyseessä olisi ollut tukipyynnön kirjoitusoperaatio, tilanne pitäisi silti täsmäyttää.

### Väliin jäänyttä muutosta ei toisteta

Tiedostosta [subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
yhteyden jälkeen, kun `A`kuunteluvirta `listen-1` katkesi:

```text
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Mitä se näyttää:** uudella virralla on uusi tunnus ja uusi kuittaus, mutta
yhteyden ollessa suljettuna tapahtunut kirjoitusoperaatio tulee esiin vasta luvun kautta.
Käsittele ilmoitusta vihjeenä lukea ensisijaista tietolähdettä, äläkä muutos
lokina.

### Kadonnut vastaus vaatii saman operaatioavaimen

Tiedostosta [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
jossa testivälittäjä pudottaa avaimelliseen pyyntöön lähetetyn vastauksen `add_task`:

```text
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Mitä se näyttää:** tämä on `T-0001` tarina oikeissa MCP-viesteissä. Kirjoitusoperaatio
suoritettiin ennen vastauksen katoamista. Uudelleenyritys on uusi pyyntö, jonka (tunnus on 4) ja jossa käytetään samaa
operaatioavainta, joten palvelin palauttaa alkuperäisen tuloksen uuden
tehtävän lisäämisen sijaan. `-32001` on Python SDK:n oma aikakatkaisukoodi, ei määritysvirhe.

## Suorita vian injektointiharjoitus

Esimerkissä käytetään kahta SQLite-tiedostoa: toinen edustaa operaatiovarastoa ja
toinen ulkoista tukipyyntöjärjestelmää. Tiedostojen välillä ei ole
transaktiota. Virhe tuotetaan sen jälkeen, kun tukipyyntö on tallennettu, mutta ennen kuin
sivuvaunu tallentaa suorituksen valmiiksi.

Suora Python-metodi hyväksyy `caller_id` arvon todennetun
palvelinkontekstin korvikkeena. Älä lisää `caller_id` sitä mallin hallitseman MCP-syötteen
skeemaan.

Ennusta tulos ennen testien suorittamista:

| Polku | Tulos uudelleenyrityksen jälkeen | Tukipyyntöjen määrä |
| --- | --- | --- |
| Sokea uudelleenyritys | Luo `T-0002` vastaus katoaa, minkä jälkeen `T-0001` | 2 |
| Suojattu uudelleenyritys | Etsii ja palauttaa `T-0001` | 1 |

Asenna Python 3.13 ja sen vakiomoduuli `sqlite3` moduuli. Tietovaraston
juuresta suorita:

```bash
cd 08-BestPractices/reliability-sidecars/python
python -m unittest discover -p "test_*.py" -v
```

Windowsissa samat komennot toimivat PowerShellissä; tarvittaessa korvaa
`python` komennolla `py -3.13`. Komento päättyy merkkiin `Ran 6 tests` ja `OK`.
Se luo väliaikaisia SQLite-tiedostoja ja poistaa ne testien jälkeen.

Jos Pythonia ei löydy, asenna Python 3.13 ja avaa pääte uudelleen. Jos
komento ilmoittaa `No module named 'sqlite3'`, käytä Python-asennusta, joka
sisältää SQLiten. Jos testejä ei löydy, tarkista, että nykyinen hakemistosi on
`08-BestPractices/reliability-sidecars/python` ja suorita komento uudelleen.

Kuusi testiä osoittavat, että:

1. sokea uudelleenyritys luo kaksoiskappaleen;
2. vastauksen katoaminen ja uudelleenkäynnistys palauttavat yhden lipun pysyvän varauksen avulla;
3. vahvistettu uudelleenyritys käyttää tallennettua tulosta uudelleen;
4. muuttunut syöte tai ristiriitainen ulkoinen näyttö hylätään;
5. olemassa oleva varaus ilman ulkoista näyttöä pysähtyy turvallisesti; ja
6. samanaikaisista varauksista vain yksi saa omistajuuden eikä vahvistettua tulosta heikennetä.

Avaa esimerkki:

- [Python-toteutus](../../../../08-BestPractices/reliability-sidecars/python/reliability_sidecar.py)
- [Deterministiset testit](../../../../08-BestPractices/reliability-sidecars/python/test_reliability_sidecar.py)

Jäljitä `test_guarded_retry_reconciles_after_response_loss` testitiedostossa:
selvitä, missä ensimmäinen kutsu kadottaa vastauksensa ja missä uudelleenkäynnistetty sidecar
käyttää avainta uudelleen, sekä tarkastele lipun lukumäärää ja lopputilaa koskevia väitteitä. Vertaa
sitä tähän `test_naive_retry_repeats_a_committed_effect`. Selitä sitten, miksi uusi
avain samalle toiminnolle kumoaisi suojauksen.

Tarkista selityksesi: ensimmäinen kutsu jättää pysyvän `claimed` tietueen
lipun luomisen jälkeen. Uudelleenkäynnistetty sidecar löytää lipun
samalla avaimella, palauttaa `T-0001`ja kirjaa `verified`; lippujen määrä pysyy arvossa
yksi. Uusi avain yksilöi eri toiminnon eikä sillä voi palauttaa kyseistä varausta.

Jäljitä nyt `test_existing_claim_without_evidence_does_not_repeat_effect` ja
`test_same_key_with_different_input_is_rejected`Kirjaa kummankin kohdalla
tallennettu tila tai muuttunut syöte, nostettu poikkeus ja se, luodaanko toinen
lippu. Vertaa muistiinpanojasi väitteisiin: epävarma varaus
aiheuttaa poikkeuksen `OperationInProgress`, muuttunut syöte aiheuttaa poikkeuksen `OperationKeyConflict`,
eikä kumpikaan tapaus oikeuta luomaan uutta lippua. Ristiriitatesti tarkistaa myös, että
ristiriitainen ulkoinen näyttö aiheuttaa poikkeuksen `ReconciliationConflict`.

Piirrä lopuksi luonnos siitä, miten oma kirjoitustoimintosi voisi hakea kohteen
tietueen toimintokohtaisella avaimella. Jos kohde ei pysty selvittämään, onko se
vahvistanut toiminnon, kuvaile, miten tuot epävarman tuloksen käyttäjän
tietoon sen sijaan, että arvailisit.

Esimerkistä on tarkoituksella jätetty pois vanhentuneiden varausten vuokra-ajat. Tuotannon haltuunottokäytäntö
tarvitsee rajatun vuokra-ajan, atomisen omistajuuden siirron ja uuden ulkoisen
tarkistuksen ennen suoritusta.

## Valinnainen yhteisötoteutus

Agent Enhancer Utilities on yksi yhteisön toteutus tästä
sovellustason mallista. Sen suunnittelija valitsee palautumistavan, kun taas sen
tarkistuspiste tallentaa varaus- ja epävarman tuloksen tilat. Verkkotunnuksen työkalu tai MCP
-palvelin suorittaa ja vahvistaa silti varsinaisen toiminnon. Tämä palvelu ei ole
osa MCP-määritystä, eikä sitä tarvita tässä oppitunnissa.

| Oppitunnin käsite | Agent Enhancerin osa | Tärkeä rajoitus |
| --- | --- | --- |
| Palautumissuunnitelma | `workflow-guard-planner` | Ei kutsu verkkotunnuksen työkalua |
| Varaus ja palautuminen | `workflow-checkpoint` | `external_proof` säilyy `false` |
| Sidecarin täsmällinen uudelleentoisto | `lab.invoke_tool` | Käyttää erillistä idempotenssiavainta |
| Vahvista varsinainen toiminto | Kohdehaku/takaisinluku | Verkkotunnuksen MCP vastaa siitä |

Yhden sidecar-kutsun täsmällistä uudelleenyritystä varten `lab.invoke_tool` hyväksyy ulomman
`idempotency_key`. Tämä avain yksilöi sidecar-kutsun; se ei ole
lipulle käytetty liiketoiminnan `operation_key` idempotenssiavain

Merkitty julkinen sopimus ja valinnainen verkotettu esimerkki ovat saatavilla
täällä:

- [Reliability Sidecar Contract v1](https://github.com/artiehinz/Agent-Enhancer-Utilities/blob/v1.6.0/docs/RELIABILITY_SIDECAR_CONTRACT_V1.md)
- [Suunnittelijan ja valemalliverkkotunnuksen esimerkki](https://github.com/artiehinz/Agent-Enhancer-Utilities/tree/v1.6.0/examples/reliability-sidecar)

Nämä linkit havainnollistavat sovellusmallia. Niissä ei väitetä, että
isännöity palvelu noudattaa MCP:tä `2026-07-28`, eikä tarkistuspisteen tilaa koskaan pidetä
ulkoisena näyttönä lipusta.

## Tuotannon tarkistuslista

- [ ] Luo ja tallenna toimintoavain ennen ensimmäistä ulkoista yritystä.
- [ ] Sido avain kutsujaan, työkalun versioon ja normalisoidun syötteen tiivisteeseen.
- [ ] Hylkää muuttunut syöte, jos avain on jo käytössä.
- [ ] Salli vain yksi omistaja atomisella jaetun tallennustilan operaatiolla.
- [ ] Välitä avain jatkopalveluntarjoajalle, jos se tukee idempotenssia.
- [ ] Selvitä epävarmat tulokset ennen uutta kirjoitustoimintoa.
- [ ] Säilytä vahvistetut tulokset ja näyttö koko uudelleenyritysikkunan ajan.
- [ ] Keskeytä ja pyydä tarkistusta, jos ulkoista tulosta ei voida selvittää turvallisesti.

## Yhteenveto ja seuraavat vaiheet

Aikakatkaisu jättää kirjoitustoiminnon tuloksen tuntemattomaksi. Pidä toimintoavain muuttumattomana,
tarkista kohteen tietue ja keskeytä, jos näyttö puuttuu tai on
ristiriitainen. Paikallinen esimerkki havainnollistaa sovellustason palautumista, ei MCP-
päätepistettä tai täydellistä tuotantototeutusta.

Edellinen: [MCP-kehityksen parhaat käytännöt](../README.md).
Seuraava: [Tapaustutkimukset](../../09-CaseStudy/README.md).

## Viitteet

- [MCP-määritys `2026-07-28`](https://modelcontextprotocol.io/specification/2026-07-28)
- [MCP:n `2026-07-28` työkaluohjeet](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- [MCP Tasks -laajennus](https://modelcontextprotocol.io/extensions/tasks/overview)
- [MCP:n `2026-07-28` tilaukset](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
- [MCP:n `2026-07-28` peruutus](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation)
- [MCP:n `2026-07-28` muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [JSON-RPC 2.0 -määritys](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
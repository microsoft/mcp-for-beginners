# Java-siirtymäkortti

> Tämä oppitunti kohdistuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käytä tätä korttia siirtääksesi Java MCP -vertaisohjelman versiosta
versioon 2026-07-28. Kortti kattaa vain keskeisten ominaisuuksien vastaavuuden, eikä siinä ole laajennusharjoituksia.

## Valitse kirjasto

- **Virallinen SDK.** Käytä MCP Java SDK 2.2.0:aa (`io.modelcontextprotocol.sdk:mcp`).
  Vuoden 2026-07-28 API on `io.modelcontextprotocol.modern.server` (entry
  point `McpServer`) ja `io.modelcontextprotocol.modern.client` (entry point
  `McpClient`). Vanha `io.modelcontextprotocol.server` ja
  `io.modelcontextprotocol.client` paketit ovat ennallaan ja käyttävät edelleen
  vanhempia versioita. Valitset protokollan valitsemalla paketin. Katso
  [version 2.2.0 julkaisutiedot](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
  ja
  [modernin palvelimen opas](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md).
- **Spring AI 2.1.0.** Valitse moderni protokolla nimenomaisesti. Ilman
  asetusta palvelin tai yhteys käyttää vanhaa protokollaa:
  - Palvelin: `spring.ai.mcp.server.protocol=MODERN`. Katso
    [MCP 2026-07-28 (”modernit”) palvelimet](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-modern-server-boot-starter-docs.adoc).
  - Asiakas: aseta `protocol: MODERN` jokaiselle
    `spring.ai.mcp.client.streamable-http.connections.<name>` entrylle. Katso
    [MCP 2026-07-28 (”modernit”) yhteydet](https://github.com/spring-projects/spring-ai/blob/v2.1.0/spring-ai-docs/src/main/antora/modules/ROOT/pages/api/mcp/mcp-client-boot-starter-docs.adoc).
- **LangChain4j** ei ole virallinen MCP SDK. SDK:n
  [SDK-luettelossa](https://modelcontextprotocol.io/docs/sdk) mainitaan
  `modelcontextprotocol/java-sdk` Javaa varten. LangChain4j-esimerkki ei osoita
  vuoden 2026-07-28 vaatimustenmukaisuutta.

## Vanha tilaton ei ole heinäkuun tilaton

SDK:n vanha tilaton palvelin (`McpStatelessSyncServer` kanssa
`HttpServletStatelessServerTransport`) käyttää versiota 2025-11-25 tai vanhempia
versioita. Sen käyttäminen ilman istuntoja ei tee siitä vuoden 2026-07-28 palvelinta.
Version 2.2.0 julkaisutiedoissa uusi protokolla sijoitetaan omaan pakettiinsa, jotta
tämä ”moderni, tilaton” protokolla voidaan erottaa ”vanhasta, tilattomasta”
toteutuksesta.

## Mikä muuttuu

- Kättelyä ei ole `initialize` . Moderni palvelin hylkää `initialize`
  virheellisen version virheellä. Asiakkaat kutsuvat `server/discover`tai lähettävät
  pyynnön suoraan.
- Jokainen pyyntö sisältää protokollaversion, asiakkaan ominaisuudet ja asiakkaan
  tiedot kentässä `_meta`. Puuttuva kuori aiheuttaa Invalid Params -virheen (`-32602`), ja
  virheellinen versio aiheuttaa `-32022`.
- Otsaketta ei ole `Mcp-Session-Id` . Tila tallennetaan palvelimen myöntämiin kahvoihin
  jotka on sidottu kutsujaan.
- HTTP-asiakkaat lähettävät `Mcp-Method` ja `Mcp-Name`, ja palvelin tarkistaa ne
  pyynnön runkoa vasten (`-32020` ristiriitatilanteessa).
- Palvelimen aloittamat pyynnöt korvataan monivaiheisilla pyynnöillä:
  palvelin palauttaa tuloksen, jossa on `resultType: "input_required"`Roots,
  näytteistys ja lokitus ovat
  [vanhentuneita](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
  Katso
  [muutoslokia](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Taso ja laajennukset

Java on tasolla 2 [SDK-luettelossa](https://modelcontextprotocol.io/docs/sdk).
SDK-tasojen [sivulla](https://modelcontextprotocol.io/community/sdk-tiers) sanotaan, että
tason 2 SDK:ita ”ylläpidetään aktiivisesti, ja niiden tavoitteena on tukea kaikkia määrityksiä”. Taso ei koskaan takaa laajennusten tukea: samalla sivulla sanotaan, että
protokollalaajennuksia, kuten Tasksia, ”ei edellytetä millään tasolla”. Java SDK
2.2.0:n kohdalla Tasks on merkitty kohtaan ”Ei vielä tuettu”
palvelimen
[osalta](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported)
ja kohdassa ”Laajennukset, mukaan lukien Tasks”
[asiakkaan](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported).
Älä väitä tämän kortin perusteella, että Java tukee laajennuksia.

## Suorita vastaavuustarkistus

Javan siirros versiosta
[tilattoman ydintunnin](../../17-stateless-core/solution/java/README.md) suorittaa
samat kielestä riippumattomat testit kuin Python-, TypeScript- ja C-# ratkaisut.
Käytä Temurin JDK 25.0.5.1+2:ta, Maven 3.9.x:ää ja Python 3.13.17:ää. Suorita komennot
`03-GettingStarted\17-stateless-core\solution\java`:

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
```

Odotettu tulos:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokollatesti:** `Ran 5 tests` ja `OK`.
- **litteraattitesti:** `Ran 1 test` ja `OK`. Testi toistaa jaetun tietoliikennelitteraatin kaikki yhdeksän vaihetta
  .

Näillä tarkistuksilla testataan ominaisuuksien selvittäminen, pyyntökohtainen kuori ja versiovirheet,
välimuistivihjeet kiinteässä työkalujärjestyksessä sekä kutsujaan sidottu kahva
kahden replikan välillä. Niillä ei testata monivaiheisia pyyntöjä,
`subscriptions/listen`, resursseja tai mitään laajennuksia.

## Suorita vanhan vertaisohjelman harjoitus

Tämä [Javan vanhan vertaisohjelman harjoitus](../solution/java/README.md) yhdistää SDK 2.2.0:n
modernit ja vanhat asiakkaat samoihin jäädytettyihin Python-vertaisohjelmiin kuin Python-
ratkaisuun ja tarkistaa tiedonsiirron. Käytä samaa JDK:ta ja Mavenia sekä Python 3.10:tä tai
sitä uudempaa versiota käyttäen `python`. Suorita komennot
`03-GettingStarted\20-migrate-legacy-peer\solution\java`:

```powershell
mvn -B -ntp verify
```

Odotettu tulos `Tests run: 19, Failures: 0, Errors: 0, Skipped: 0`. Testeissä
havaittiin SDK 2.2.0:sta seuraavaa:

- **Automaattista palautusta ei ole.** Moderni asiakas ei koskaan lähetä
  `initialize`, ja vanha asiakas lähettää sen aina. Paketin valitseminen tarkoittaa aikakauden
  valitsemista, joten ratkaisu siirtyy vanhaan protokollaan vain, jos valitset sen itse.
- **Moderni asiakas ei tunnustele protokollaa itsenäisesti.** Kutsu `discover()` ensin.
  Ilman sitä `tools/call` pyyntö vuoden 2025-11-25 vertaisohjelmalle onnistuu virheettä,
  koska asiakas käsittelee puuttuvan `resultType` arvon täydellisenä. Vain jäljityksen
  tarkistin havaitsee tämän.
- **Moderni asiakas ei tarkista `structuredContent`** suhteessa
  `outputSchema`arvoon. Ratkaisu tarkistaa sen SDK:n
  `JsonSchemaValidator`avulla. Vanha asiakas tarkistaa sen vain, kun kutsut
  `enableCallToolSchemaCaching(true)`.
- **HTTP 401- ja 403-vastaukset palautetaan `McpHttpStatusException`** vastauksina, joissa on tilakoodi,
  otsakkeet ja runko, joten `WWW-Authenticate` haaste säilyy. Ratkaisu
  ei koskaan lähetä `initialize` niiden jälkeen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Tilaton ydin Java-kielellä

> Tämä oppitunti perustuu [MCP-määritykseen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tutustu palveluiden löytämiseen, pyyntökohtaisiin metatietoihin, eksplisiittisiin kahvoihin ja replikoiden väliseen
valtuutukseen virallisen MCP Java SDK:n avulla. Lue
[oppitunti ja vain paikalliseen käyttöön tarkoitettu identiteettivaroitus](../../README.md) ennen HTTP-tilan käynnistämistä
tilassa.

Tämä toteutus käyttää vain SDK:n modernia APIa, `io.modelcontextprotocol.modern`. Se
ei käytä vanhoja `io.modelcontextprotocol.server` eikä
`io.modelcontextprotocol.client` paketteja tai Springiä. Se toimii kuten Pythonin,
TypeScriptin ja C:n# ratkaisut ja läpäisee samat kielestä riippumattomat testit.

## Edellytykset ja käyttöönotto

Käytä Eclipse Temurin JDK 25.0.5.1+2:ta, Apache Maven 3.9.x:ää ja Python 3.13.17:ää
vakiokirjaston testiajureita varten. Tässä hakemistossa:

```powershell
mvn -B -ntp clean verify
```

Tämä kääntyy komennolla `--release 25`, suorittaa kolme JUnit-testiä ja rakentaa kaksi
suoritettavaa JAR-tiedostoa: `target\server.jar` ja `target\client.jar`. Käännös käsittelee
varoitukset virheinä.

Versiot ovat:

- `io.modelcontextprotocol.sdk:mcp` 2.2.0 (`mcp-core` sekä Jackson 3:n JSON
  muunnin).
- `tomcat-embed-core` 11.0.29, säilökontti, jossa SDK toimii
  `HttpServletMcpTransport`.
- `slf4j-simple` 2.0.20, joka kirjaa viestit stderr-virtaan, jotta STDIO pysyy puhtaana.
- JUnit 6.1.3.

SDK tuo mukanaan `reactor-core` 3.9.0-RC1:n, joka on versio, jonka
`mcp-core` 2.2.0 määrittää. Tämä esimerkki ei ohita sitä.

Lähdetiedostot ovat hakemistossa `src\main\java\com\microsoft\mcp\sample\stateless\`:

- `BasketTools.java` sisältää kaksi työkalua ja yhteisen korikaupan:
  palvelimen myöntämät kahvat, jotka on sidottu kutsujaan, 300 sekunnin vanhenemisaika ja
  100 korin raja.
- `StatelessServer.java` käynnistää yhden SDK:n `McpServer` STDIO-tilassa tai, kun käytössä on `--http`
  käynnistää kaksi Tomcat-replikaa yhdyskäytävän takana.
- `LocalBoundary.java` on servlet-suodatin, joka tarkistaa Origin- ja Host-otsakkeet sekä
  opetustunnisteet. Se välittää kutsujan SDK:lle siirtokerroksen
  kontekstin kautta.
- `Gateway.java` on vuorotteluun perustuva HTTP-yhdyskäytävä, joka lisää `X-Replica` otsakkeen
  jokaiseen vastaukseen.
- `StatelessClient.java` on SDK-asiakas: palveluiden löytö, tuetun version puuttumisen
  koetin, välimuistivihjeet ja kahva, jonka käyttö jatkuu toisessa replikaassa.

## Suorittaminen

```powershell
java -jar target\client.jar
```

Asiakas käynnistää `target\server.jar` STDIO-tilassa ja tulostaa:

```text
Discovered 2026-07-28: complete
Unsupported version rejected: -32022
Cache hints: ttlMs=0, cacheScope=private
Created on stdio; continued on stdio
Documents: guide
```

Asiakas lukitsee revisioversion ja suorittaa varsinaisen palveluiden löytämisen ilman vanhaa
varamekanismia.

HTTP:tä varten jätä tämä palvelin käyntiin:

```powershell
java -jar target\server.jar --http
```

Se tulostaa `{"url":"http://127.0.0.1:8017/mcp"}`. Valitse `--port 0` vapaa portti käyttämällä
. Avaa toinen pääte:

```powershell
java -jar target\client.jar --url http://127.0.0.1:8017/mcp
```

Tuloksena pitäisi olla `Created on A; continued on B` (tai `B` sen jälkeen `A`) ja
`Documents: guide`. Pysäytä palvelin näppäinyhdistelmällä Ctrl+C.

## Varmistus

```powershell
mvn -B -ntp clean verify
python -W error ..\..\test_protocol.py -- java -jar target\server.jar
python -W error ..\..\test_transcript.py -- java -jar target\server.jar
$inspector = "@modelcontextprotocol/inspector@2.18.0"
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/list java -jar target\server.jar
npx --yes $inspector --cli --protocol-era modern --transport stdio `
  --method tools/call --tool-name create_basket java -jar target\server.jar
```

Odotetut tulokset:

- **Maven:** `Tests run: 3, Failures: 0, Errors: 0, Skipped: 0`.
- **protokollatesti:** viisi läpäistyä testiä.
- **litterointitesti:** yksi läpäisty testi, joka toistaa kaikki yhdeksän vaihetta
  yhteisestä siirtoprotokollan litteroinnista.
- **Inspector:** kaksi lueteltua työkalua tässä järjestyksessä: `create_basket` sitten
  `add_document`.

Testit käynnistävät ja pysäyttävät omat palvelimensa. API:n lähteet ja näytön
rajoitukset kuvataan [oppitunnissa](../../README.md#inspector-and-source-provenance).

## Mitä Java SDK tekee tässä ja mitä se ei tee

SDK hoitaa protokollan ytimen. Tässä esimerkissä sitä käytetään seuraaviin:

- `server/discover` ja pyyntökohtaiseen `_meta` vaippaan. Pyyntö, josta puuttuu
  `_meta` saa vastaukseksi Invalid Params (`-32602`). Tukemattomasta versiosta vastataan
  `-32022`ilmoituksella, jossa luetellaan tuetut versiot `data.supported`.
- Välimuistivihjeet. `ToolsFeature.ofSync` oletusarvot `tools/list` ovat `ttlMs=0` ja
  `cacheScope=private`. Tietovarasto palauttaa työkalut kiinteässä järjestyksessä.
- Sen tarkistaminen, että `Mcp-Method` ja `Mcp-Name` otsakkeet vastaavat runkoa ja että ristiriitatilanteessa palautetaan
  `-32020` .
- Työkalujen argumenttien ja rakenteisten tulosten tarkistaminen kunkin työkalun syöte-
  ja tulosskeemaa vasten.
- Host-otsakkeen tarkistukset käyttämällä `DefaultServerTransportSecurityValidator`.
- HTTP-tilassa ei ole istunto-otsaketta. Jokainen pyyntö käsitellään itsenäisesti, joten
  yhdyskäytävä voi lähettää sen kumpaan tahansa replikaaseen.

Esimerkki toteuttaa joitakin asioita itse, eikä kaikkia ominaisuuksia ole toteutettu:

- **Origin-validointi.** Oppitunti hyväksyy vain `http` Origin-osoitteet kohteille
  `localhost` tai `127.0.0.1`; tyhjistä ja ei-silmukkaliikenneosoitteista tulevista Origin-otsakkeista vastataan 403-virheellä.
- **Kutsujan identiteetti.** Bearer-tokenin ja kutsujan välinen määritys on esimerkkikoodia, ja se
  hyväksyy vain kaksi dokumentoitua paikalliseen opetuskäyttöön tarkoitettua tunnistetta. SDK tarjoaa
  `contextExtractor` koukun, joka välittää kutsujan työkaluille. STDIO-tilassa ei ole
  otsakkeita, joten kutsuja on `local-process`.
- **Tukemattoman version koetin.** SDK-asiakas lähettää aina oman protokolla-
  versionsa. Asiakas muodostaa `1900-01-01` pyyntövaipan käsin ja
  lähettää sen SDK:n siirtokerroksen `exchange` metodilla.
- **Replikat ja yhdyskäytävä.** Molemmat replikat toimivat yhdessä JVM:ssä ja käyttävät samaa korien
  tietovarastoa sekä avainta, jolla monen edestakaisen viestin pyyntötila sinetöidään. Erillisten
  prosessien muodostama palvelinkokonaisuus tarvitsisi tietokannan ja määritetyn yhteisen avaimen. Yhdyskäytävä
  on esimerkkikoodia, ei osa SDK:ta.
- **Ei testattu.** Monen edestakaisen viestin pyynnöt (`input_required`),
  `subscriptions/listen`, ja resurssit ovat SDK:n tukemia, mutta niitä ei käytetä
  tässä oppitunnissa, joten testit eivät tarkista niitä.
- **Ei tuettu.** Java SDK 2.2.0 ei tue Tasks-laajennusta
  ([palvelin](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md#not-yet-supported),
  [asiakas](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#not-yet-supported)).
  Tämä esimerkki ei väitä tukevansa laajennusta.
- **API:n vakaus.** Moderni API voi muuttua pienversioiden välillä ennen versiota 3.0.
- **Väliaikaishakemistot.** Tomcat luo tyhjiä väliaikaishakemistoja hakemistoon
  `%TEMP%\mcp-for-beginners-17-java`. Voit poistaa ne suorituksen jälkeen.

## Muutokset siirryttäessä

Nämä muutokset koskevat Java-palvelinta, joka on kirjoitettu versiota 2025-11-25 varten.
Lähteet:
[Java SDK 2.2.0:n julkaisutiedot](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0),
[MUUTOSLOKI](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/CHANGELOG.md),
[MCP-palvelin (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/server-modern.md),
[MCP-asiakas (2026-07-28)](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md),
ja [määrityksen muutosloki](https://modelcontextprotocol.io/specification/2026-07-28/changelog).
Katso 2.x-sarjan API-muutokset tiedostosta
[MIGRATION-2.0.md](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/MIGRATION-2.0.md).

- **API:n valinta.** Versiota 2025-11-25 vastaavan aikakauden palvelimessa käytetään vanhaa
  `io.modelcontextprotocol.server.McpServer`. Tämä palvelin käyttää
  `io.modelcontextprotocol.modern.server.McpServer`. Protokolla valitaan
  valitsemalla paketti; mitään ei vaihdeta automaattisesti.
- **Kättely.** Tämä `initialize` ja `notifications/initialized` -vaihto
  on poistunut. Moderni palvelin hylkää `initialize` pyynnön tukemattoman version
  virheellä. Asiakkaat kutsuvat `server/discover`tai lähettävät pyynnön suoraan.
- **Ominaisuudet ja versio.** Ne neuvoteltiin kerran yhteyttä kohden. Nyt
  jokainen pyyntö sisältää ne `_meta`
  (`io.modelcontextprotocol/protocolVersion`, `clientCapabilities`ja
  `clientInfo`).
- **Istunnot.** Ei ole `Mcp-Session-Id` -otsaketta eikä istuntokohtaista tilaa.
  Palvelin ei lähetä istunto-otsaketta. Tila tallennetaan palvelimen myöntämiin kahvoihin,
  jotka on sidottu kutsujaan.
- **HTTP-otsakkeet.** Asiakkaat lähettävät `Mcp-Method` ja `Mcp-Name`, ja palvelin
  tarkistaa ne pyyntörungosta.
- **Luettelot.** Palvelimelle rekisteröidyt määritykset korvataan
  toteuttamillasi tietovarastoilla, kuten `McpSyncToolRepository`, joihin liittyy välimuisti-
  vihjeitä.
- **Palvelimelta asiakkaalle suuntautuvat pyynnöt.** Otantaa, tietojen pyytämistä, juuria ja ping-toimintoa
  korvaavat `input_required` tulokset. Juuritoiminto, otanta ja lokikirjaus ovat
  vanhentuneita.

Vanha tilaton vaihtoehto (`McpStatelessSyncServer` ja
`HttpServletStatelessServerTransport`) ei ole vuoden 2026-07-28 protokolla. Se puhuu edelleen
versiota 2025-11-25 ja sitä vanhempia revisioita. Version 2.2.0 julkaisutiedoissa sanotaan, että moderni
paketti on olemassa ”erottamaan tämä moderni, tilaton protokolla
vanhasta, tilattomasta toteutuksesta”. Jos käytät Spring AI 2.1.0:aa, valitse
`MODERN` tila nimenomaisesti; vanha oletusarvo ei tee palvelimesta vaatimustenmukaista
2026-07-28.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
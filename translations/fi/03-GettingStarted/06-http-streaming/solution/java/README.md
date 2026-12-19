# MCP-laskennan edistymisen suoratoisto HTTP:n kautta

Tämä oppitunti perustuu määrityksen versioon [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käynnistä Java-palvelin ja asiakas, jotka suoratoistavat laskennan edistymistä HTTP:n kautta.

## Edellytykset

Käytä Java 25 LTS:ää (Temurin 25.0.5.1+2), Maven 3.9.16:ta ja Spring Boot 4.1.2:ta,
Spring AI 2.1.0:aa ja MCP Java SDK 2.2.0:aa.
Tutustu ensin [Streamable HTTP -oppituntiin](../../README.md) ensin.

## Mitä opit

- Tarjoa aritmetiikkaa oikeana MCP-työkaluna Streamable HTTP:n kautta.
- Lähetä edistymisilmoituksia ennen laskennan valmistumista.
- Käsittele suoratoistettu edistyminen ja lopputulos virallisella SDK:lla.
- Palauta virheellisten toimintojen yhteydessä eksplisiittiset työkaluvirheet.

**Huomautus vanhasta toteutuksesta:** Aiempi tilapäinen `GET /calculate` -esittely on
korvattu `POST /mcp`. SSE kehystää edelleen suoratoistettavan POST-vastauksen; se
ei ole erillinen vanha siirtotapa eikä uudelleen käynnistettävä GET-yhteys.

## Käyttöönotto

Siirry `calculator-server` -hakemistoon:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Palvelin kuuntelee osoitteessa `127.0.0.1:8080` ja sallii vain loopback-osoitteisiin viittaavat Host- ja Origin-otsakkeet
. Se ei edellytä istuntoa tai alustusvaiheen kättelyä.
Tässä paikallisessa esimerkissä ei ole todennusta; älä aseta sitä julkisesti saataville.

Suorita toisessa päätteessä hakemistosta `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Käytä macOS:ssä ja Linuxissa arvoa `/` JAR-tiedostopolkujen yhteydessä.

## Suoratoiston toiminta

`CalculatorController.calculate` on `@McpTool` -metodi. Sen
`McpSyncNotifier` parametri kehottaa Spring AI:ta suoratoistamaan vastauksen.
`notifier.progress` lähettää edistymisilmoituksia ennen kuin työkalu palauttaa
lopullisen MCP-tuloksen. SDK käsittelee HTTP-kehystyksen ja pyyntöjen metatiedot.

Asiakas etsii palvelimen ja kutsuu seuraavaa:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Näet `Calculating: 7.0 mul 5.0`, `Calculation complete`, ja lopuksi
työkalutuloksen, joka sisältää `35.0`. Jokainen tulos sisältää `resultType`.

## Toiminnot ja virheet

Työkalu `calculate` vaatii numeerisen arvon `a`, numeerisen arvon `b`ja `op` merkkijonon:
`add`, `sub`, `mul`, tai `div`. Nollalla jakaminen ja tuntemattomat toiminnot aiheuttavat
työkaluvirheitä onnistuneen `NaN`.

## Testit

`mvn clean verify` palvelimessa käynnistää satunnaisen paikallisen portin ja suorittaa
virallisen SDK-asiakkaan. Se tarkistaa palvelimen löytämisen, työkaluluettelon ja kaikki neljä toimintoa,
edistymistapahtumien järjestyksen, virhetilanteet sekä tyhjät resurssi-/ja kehoteluettelot.
Tunnistetietoja tai ulkoisia palveluita ei tarvita.

Kun palvelin on käynnissä, tarkastele työkalua komentoriviltä:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Eksplisiittinen protokollaversio välttää Inspectorin vanhemman oletusversion tilapäisille
kohteille. Työkalun lopullinen sisältö on `35.0`.

Asiakas käyttää `127.0.0.1:8080` kiinteänä päätepisteenään. Jos portti 8080 on
varattu, pysäytä toinen palvelu, jos se on sinun hallinnassasi, ja käynnistä sitten palvelin. Pysäytä
sovellukset niiden omissa päätteissä painamalla Ctrl+C.

## Vianmääritys

Jos asiakas ei saa yhteyttä, tarkista, että palvelin on käynnissä osoitteessa
`127.0.0.1:8080`. Jos Maven-komentoja ei löydy, asenna Maven 3.9.16 ja
tarkista, että se löytyy polusta.

## Testaa ymmärrystäsi

Milloin asiakas vastaanottaa edistymisilmoituksia? Pyynnön aikana,
ennen lopullista työkalutulosta.

## Yhteenveto

Palvelin suoratoistaa edistymisilmoituksia ennen työkalutuloksen palauttamista.

## Seuraavaksi

Jatka tutustumalla työkaluun [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
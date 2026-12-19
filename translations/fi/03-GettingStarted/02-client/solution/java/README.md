# MCP Java -laskinasiakas

Tässä oppitunnissa käytetään määritystä [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Virallinen MCP Java SDK 2.2.0 on hallinnoitu Spring AI 2.1.0:n kautta,
ja käytössä on Spring Boot 4.1.2.

## Mitä opit

- Etsi palvelin ja luettele sen työkalut.
- Kutsu kutakin laskintyökalua tyypitetyillä SDK:n pyyntöjen muodostajilla.
- Lähetä itsenäisiä HTTP-pyyntöjä ilman istuntoa tai käynnistyskättelyä.

## Edellytykset

- Java 25 LTS, esimerkiksi Temurin 25.0.5.1+2.
- Maven 3.9.16 tai mukana tuleva Maven-kääre.
- Luvun 1 [laskinpalvelin](../../../01-first-server/solution/java/README.md)
  käynnissä osoitteessa `http://127.0.0.1:8080/mcp` käyttäen `spring.ai.mcp.server.protocol=MODERN`.
- Tutustu [ensimmäiseen asiakasoppituntiin](../../README.md).

## Rakenna ja testaa

Suorita tässä hakemistossa:

```powershell
.\mvnw.cmd clean verify
```

Käytä macOS:ssa tai Linuxissa komentoa `./mvnw clean verify`.

## Suorita

Pidä laskinpalvelin käynnissä toisessa pääteikkunassa:

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Asiakas tulostaa palvelun löytämisen, työkaluluettelon sekä yhteenlaskun,
vähennyslaskun, kertolaskun, jakolaskun, potenssiin korotuksen, neliöjuuren ja jakojäännöksen tulokset,
itseisarvon ja ohjeen. Esimerkiksi yhteenlasku palauttaa `5.00 + 3.00 = 8.00`.
Desimaalierotin määräytyy aluekohtaisten asetusten mukaan.

## Miten pyynnöt toimivat

`SDKClient.java` käyttää virallisen SDK:n moderneja paketteja:

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Luo synkroninen asiakas ja etsi palvelin:

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Kutsu työkalua:

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

SDK lisää pyyntökohtaiset versio- ja ominaisuusmetatiedot sekä
`MCP-Protocol-Version`, `Mcp-Method` ja `Mcp-Name` HTTP-otsakkeet.
Palvelin palauttaa tulokset seuraavilla tiedoilla: `resultType: "complete"` ja välimuistin metatiedoilla
palvelun löytämistä ja luetteloiden noutamista varten.

## Vianmääritys

Jos yhteys hylätään, käynnistä ensin luvun 1 palvelin. Jos palvelun löytäminen
epäonnistuu, varmista, että se käyttää Spring AI 2.1.0:aa ja `MODERN`, ei vanhaa istuntopohjaista
siirtotapaa. Tämä asiakas ei käynnistä upotettua palvelinta.

## Testaa ymmärrystäsi

Miksi laskinpalvelin käynnistetään erikseen? Tämä asiakas muodostaa yhteyden sen
Streamable HTTP -päätepisteeseen sen sijaan, että käynnistäisi palvelinprosessin.

## Yhteenveto

Asiakas löytää käynnissä olevan HTTP-palvelimen ja kutsuu sen laskintyökaluja.

## Seuraavaksi

Jatka [LLM-asiakasoppitunnilla](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
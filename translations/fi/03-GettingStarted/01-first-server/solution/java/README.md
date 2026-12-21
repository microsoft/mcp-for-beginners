# MCP-peruslaskinpalvelu

> [!NOTE]
> Tämä oppitunti perustuu versioon [MCP-määritys 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Se käyttää Spring Boot 4.1.2:ta, Spring AI 2.1.0:aa, MCP Java SDK 2.2.0:aa ja Java 25 LTS:ää.
> Kuljetus `MODERN` -kuljetus käsittelee itsenäiset POST-pyynnöt osoitteessa `/mcp`.

Tämä palvelu tarjoaa peruslaskutoimituksia Model Context Protocolin kautta (MCP) käyttäen Spring Bootia ja WebFluxin Streamable HTTP -kuljetusta. Se on suunniteltu yksinkertaiseksi esimerkiksi MCP-toteutuksia opetteleville aloittelijoille.

## Mitä opit

Rakenna paikallinen HTTP-palvelin ja etsi tai kutsu sen laskintyökaluja.

Lisätietoja on [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) -viitedokumentaatiossa.


## Palvelun käyttäminen

Palvelu tarjoaa seuraavat työkalut MCP-protokollan kautta:

- `add(a, b)`: Lisää kaksi lukua yhteen
- `subtract(a, b)`: Vähennä toinen luku ensimmäisestä
- `multiply(a, b)`: Kerro kaksi lukua keskenään
- `divide(a, b)`: Jaa ensimmäinen luku toisella (nollan tarkistuksella)
- `power(base, exponent)`: Laske luvun potenssi
- `squareRoot(number)`: Laske neliöjuuri (negatiivisen luvun tarkistuksella)
- `modulus(a, b)`: Laske jakolaskun jakojäännös
- `absolute(number)`: Laske itseisarvo
- `help()`: Luettele käytettävissä olevat laskutoimitukset

## Edellytykset

- Java 25 LTS (JDK), esimerkiksi [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Mukana toimitettava Maven-kääre lataa Maven 3.9.16:n.
- [Node.js 26.14.0 LTS](https://nodejs.org/) palvelimen testaamiseen `npx`,
  MCP Inspectorilla.

Suorita alla olevat komennot tästä hakemistosta.

## Riippuvuudet

Projekti edellyttää seuraavia keskeisiä riippuvuuksia:

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Kuljetus valitaan tiedostossa `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Palvelin kuuntelee osoitteessa `127.0.0.1`. Sen SDK-otsakkeiden validoija sallii vain loopback-osoitteet
Host- ja Origin-arvoina. Se ei edellytä istuntoa eikä alustuksen
kättelyä: jokainen pyyntö sisältää protokollaversion ja ominaisuudet.
Tämä paikallinen esimerkki ei todenna kutsujia; älä aseta sitä julkisesti saataville.

## Projektin koonti

Kokoa projekti Maven-käärettä käyttäen:

```bash
./mvnw clean verify
```

Käytä Windowsissa komentoa `.\mvnw.cmd clean verify`. Testit käynnistävät satunnaisen paikallisen portin,
käyttävät virallista SDK-asiakasohjelmaa kaikkien yhdeksän työkalun löytämiseen ja kutsumiseen sekä tarkistavat
siirtotason tulostyypit, välimuistikäytännön, versiovirheen ja Origin-otsakkeen hylkäämisen.

## Palvelimen käynnistäminen

### Käytä Java-komentoa

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Palvelin kuuntelee osoitteessa `127.0.0.1:8080`. Pidä se käynnissä testauksen ajan,
sillä Inspector muodostaa siihen HTTP-yhteyden. Tarkista se komennolla
`curl http://127.0.0.1:8080/health`; vastaus sisältää `"status":"UP"`.

### MCP Inspectorin käyttäminen

MCP Inspector on hyödyllinen työkalu MCP-palveluiden kanssa asioimiseen. Näin käytät sitä tämän laskinpalvelun kanssa:

1. **Asenna ja käynnistä MCP Inspector** uudessa pääteikkunassa:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Avaa verkkokäyttöliittymä** napsauttamalla sovelluksen näyttämää URL-osoitetta (yleensä http://localhost:6274)

3. **Määritä yhteys**:
   - Aseta siirtotyypiksi ”Streamable HTTP”
   - Aseta URL-osoitteeksi käynnissä olevan palvelimesi MCP-päätepiste:
     `http://127.0.0.1:8080/mcp`
   - Napsauta ”Connect”

4. **Käytä työkaluja**:
   - Näytä käytettävissä olevat laskutoimitukset napsauttamalla ”List Tools”
   - Valitse työkalu ja suorita toiminto napsauttamalla ”Run Tool”

Tämä vanha Inspector 0.10.2 -kuvakaappaus havainnollistaa työkalukutsua. Siinä näkyy
vanhentunut HTTP+SSE-siirtotapa, ei yllä mainitut nykyiset yhteysasetukset.

![Aiempi Inspector-näkymä, jossa näkyvät jakolaskun syötteet ja onnistunut tulos 0.50.](../../../../../../translated_images/fi/tool.40e180a7b0d0fe20.webp)

### MCP Inspectorin käyttö komentorivitilassa

Kun palvelin on käynnissä, voit testata sitä myös komentoriviltä:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Tuloksen `add` teksti on `5.00 + 3.00 = 8.00`. Inspectorin tulosteen muut kentät
voivat vaihdella.

Anna `--protocol-era modern` nimenomaisesti: Inspectorin tilapäiskohteet
käyttävät muuten oletuksena vanhempaa protokollaversiota. Inspector normalisoi komentorivitulosteensa;
palvelimen raakavastaus sisältää myös kentän `resultType: "complete"`, jota
automaattiset siirtotestit kattavat.

## Vianmääritys

Jos asiakasohjelma ei saa yhteyttä, tarkista, että palvelin on käynnissä portissa 8080.
Jos kiinnitettyä Inspector-pakettia ei löydy npm-rekisteristäsi, käytä
[lähdekoodista koontiohjeita](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
vain komentorivikäyttöön.

## Testaa osaamisesi

Miksi Java-palvelin on pidettävä käynnissä Inspectorin käytön aikana? Inspector muodostaa yhteyden
palvelimen olemassa olevaan HTTP-päätepisteeseen sen sijaan, että käynnistäisi palvelimen.

## Yhteenveto

Paikallinen palvelin tarjoaa laskintyökaluja Streamable HTTP:n kautta.

## Seuraavaksi

Jatka aiheeseen [ensimmäinen asiakasohjelmasi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
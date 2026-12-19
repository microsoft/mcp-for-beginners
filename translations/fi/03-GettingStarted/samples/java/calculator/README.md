# Peruslaskimen MCP-palvelu

> [!NOTE]
> Tämä oppitunti perustuu [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Käytä Java 25 LTS:ää (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ja LangChain4j 1.24.1.
> Kuljetus `MODERN` käsittelee itsenäisiä POST-pyyntöjä osoitteessa `/mcp`.

Tämä palvelu tarjoaa peruslaskutoimituksia Model Context Protocol -protokollan kautta (MCP) käyttämällä Spring Bootia ja WebFluxin Streamable HTTP -kuljetusta. Se on suunniteltu yksinkertaiseksi esimerkiksi aloittelijoille, jotka tutustuvat MCP-toteutuksiin.

Lisätietoja on kohdassa [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) viitedokumentaatio.

## Mitä opit

Rakenna paikallinen laskinpalvelin, etsi sen työkalut ja erota toisistaan
offline-protokollatesti ja malliin perustuva asiakas.

## Edellytykset

Tutustu [ensimmäisen palvelimen oppituntiin](../../../01-first-server/README.md) ja
asenna Java 25. Mukana toimitettu Maven-wrapper lataa Mavenin tarvittaessa.
Inspector vaatii Node.js 26.14.0:n; valinnainen malliasiakas tarvitsee myös
Microsoft Foundry -käyttöönoton ja tunnistetiedot.

## Yleiskatsaus

Palvelu esittelee seuraavat ominaisuudet:
- Streamable HTTP -kuljetuksen tuki (`/mcp` päätepiste)
- Spring AI:n automaattinen työkalujen rekisteröinti `@Tool` annotaatiolla
- Peruslaskutoimitukset:
  - Yhteen-, vähennys-, kerto- ja jakolasku
  - Potenssilasku ja neliöjuuri
  - Jakojäännös (jäännös) ja itseisarvo
  - Ohjetoiminto toimintojen kuvauksia varten

## Palvelun käyttäminen

Palvelu tarjoaa seuraavat API-päätepisteet MCP-protokollan kautta:

- `add(a, b)`: Lisää kaksi lukua yhteen
- `subtract(a, b)`: Vähennä toinen luku ensimmäisestä
- `multiply(a, b)`: Kerro kaksi lukua keskenään
- `divide(a, b)`: Jaa ensimmäinen luku toisella (nollan tarkistuksella)
- `power(base, exponent)`: Laske luvun potenssi
- `squareRoot(number)`: Laske neliöjuuri (negatiivisen luvun tarkistuksella)
- `modulus(a, b)`: Laske jakolaskun jakojäännös
- `absolute(number)`: Laske itseisarvo
- `help()`: Hae tietoja käytettävissä olevista toiminnoista

## Testiasiakas

Yksinkertainen testiasiakas sisältyy `com.microsoft.mcp.sample.client` pakettiin. Luokka `SDKClient` esittelee laskinpalvelun käytettävissä olevat toiminnot.

## LangChain4j-asiakkaan käyttäminen

Projektiin sisältyy LangChain4j-esimerkkiasiakas tiedostossa
`com.microsoft.mcp.sample.client.LangChain4jClient` joka havainnollistaa, miten
laskinpalvelu integroidaan Microsoft Foundry -malliin.

### Edellytykset

1. Luo Microsoft Foundry -resurssi ja ota käyttöön aktiivinen malli, kuten
   `gpt-5.1`.
2. Määritä mallin päätepiste, API-avain ja käyttöönoton nimi:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Käytä PowerShellissä seuraavaa:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Tarkista
   [Microsoft Foundry -mallien käytöstäpoistoaikataulu](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   ennen käyttöönoton valitsemista.
4. Varmista, että laskinpalvelin on käynnissä osoitteessa `localhost:8080`.

### LangChain4j-asiakkaan suorittaminen

Tämä esimerkki havainnollistaa seuraavaa:
- Yhdistäminen laskimen MCP-palvelimeen Streamable HTTP -kuljetuksen kautta (`http://localhost:8080/mcp`)
- LangChain4j:n käyttäminen laskintoimintoja hyödyntävän chatbotin luomiseen
- Integrointi käyttöön otetun Microsoft Foundry -mallin kanssa

Asiakas lähettää seuraavat esimerkkikyselyt toimintojen havainnollistamiseksi:
1. Kahden luvun summan laskeminen
2. Luvun neliöjuuren laskeminen
3. Tietojen hakeminen käytettävissä olevista laskintoiminnoista

Kun palvelin on käynnissä, avaa toinen pääte tässä projektihakemistossa ja
suorita asiakas. Asiakas sijaitsee testilähteissä, joten se tarvitsee testien
luokkapolun:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Käytä PowerShellissä seuraavaa:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Tarkastele konsolin tulosteesta, miten malli käyttää laskintyökaluja.
Vastaukset riippuvat käyttöön otetusta mallista. Asiakas kirjaa pyynnöt ja
vastaukset, joten älä jaa lokeja, jotka sisältävät arkaluonteisia tietoja.

### Microsoft Foundry -mallin määritys

LangChain4j-asiakas käyttää Microsoft Foundryn tarjoamaa Azure OpenAI v1 -yhteensopivaa päätepistettä:
Microsoft Foundry:

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` täytyy vastata mallille annettua nimeä, joka voi poiketa taustalla olevan
mallin nimestä.

## Riippuvuudet

Projekti edellyttää seuraavia keskeisiä riippuvuuksia:

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Palvelin siirtyy käyttämään Streamable HTTP -kuljetusta kohdassa `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projektin koonti

Kokoa projekti Mavenilla:
```bash
./mvnw clean verify
```

Suorita Windowsissa `.\mvnw.cmd clean verify`. Testit käynnistävät satunnaisen loopback-
portin ja käyttävät MCP Java SDK 2.2.0:aa ja LangChain4j 1.24.1:tä kaikkien
laskintyökalujen etsimiseen ja kutsumiseen.
Pilvipalvelun tunnistetietoja ei tarvita. Microsoft Foundry -palvelun reaaliaikaiset
kutsut ovat erillinen vaihe, joka edellyttää tunnistetietoja.

Palvelin sitoutuu osoitteeseen `127.0.0.1` ja tarkistaa Host- ja Origin-otsakkeet loopback-sallittujen luetteloita vasten. Jokaisella pyynnöllä on oma versionsa ja ominaisuutensa.
Jokaisella pyynnöllä on oma versionsa ja ominaisuutensa.

## Palvelimen käynnistäminen

### Käytä Javaa

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Käytä MCP Inspectoria

MCP Inspector on hyödyllinen työkalu MCP-palvelujen kanssa toimimiseen. Voit käyttää sitä tämän laskinpalvelun kanssa seuraavasti:

1. **Asenna ja käynnistä MCP Inspector** uuteen pääteikkunaan:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Avaa verkkokäyttöliittymä** napsauttamalla sovelluksen näyttämää URL-osoitetta (yleensä http://localhost:6274)

3. **Määritä yhteys**:
   - Aseta kuljetustyypiksi "Streamable HTTP"
   - Aseta URL-osoitteeksi käynnissä olevan palvelimesi MCP-päätepiste: `http://127.0.0.1:8080/mcp`
   - Napsauta "Connect"

4. **Käytä työkaluja**:
   - Näytä käytettävissä olevat laskintoiminnot napsauttamalla "List Tools"
   - Valitse työkalu ja suorita toiminto napsauttamalla "Run Tool"

Seuraava historiallinen Inspector v0.10.2 -kuvakaappaus havainnollistaa vain `divide`
tulosta. Sen SSE-kuljetus ja `/sse` URL-osoite eivät vastaa yllä kuvattua nykyistä määritystä.

![Vanhempi Inspector näyttää jakolaskun 1 ÷ 2 ja onnistuneen tuloksen 0,50.](../../../../../../translated_images/fi/tool.c75a0b2380efcf1a.webp)

Voit tarkistaa nykyisen protokollan toiminnan toistettavasti komentoriviltä määrittämällä protokollan aikakauden erikseen:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Työkalu palauttaa `5.00 + 3.00 = 8.00`. Muutoin Inspectorin tilapäiset kohteet
käyttävät oletuksena vanhempaa protokollan aikakautta.

### Dockerin käyttäminen

Projekti sisältää Dockerfile-tiedoston konttikäyttöönottoa varten:

1. **Rakenna Docker-kuva**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Suorita Docker-kontti**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Tämä tekee seuraavaa:
- Rakentaa monivaiheisen Docker-kuvan Maven 3.9.16:lla ja Eclipse Temurin 25:llä
- Luo optimoidun konttikuvan
- Avaa palvelun porttiin 8080
- Käynnistää MCP-laskinpalvelun kontin sisällä

Palveluun pääsee osoitteessa `http://localhost:8080` kun kontti on käynnissä.
`SERVER_ADDRESS` sallii konttiportin välityksen; julkaistu isäntäportti
pysyy vain loopback-käytössä. Tarkista sallitut luettelot ja valtuutus ennen
käyttöönottoa muualla kuin paikallisesti. Kontin suoritus on erillinen Maven-testeistä.

## Vianmääritys

### Yleisiä malliyhteyden ongelmia

1. **Todennusvirheet**: Varmista, että `AZURE_OPENAI_API_KEY` kuuluu resurssiin, jonka tunnistaa
   tunnisteella `AZURE_OPENAI_ENDPOINT`.
2. **Käyttöönottoa ei löydy**: Varmista, että `AZURE_OPENAI_DEPLOYMENT` vastaa täsmälleen
   Microsoft Foundryssa määritettyä käyttöönoton nimeä.
3. **Nopeusrajoitus**: Tarkista käyttöönoton kiintiö ja yritä uudelleen palvelun
   ilmoittaman ajan kuluttua.
4. **Laskinyhteyden muodostaminen epäonnistui**: Varmista, että palvelin on käynnissä portissa
   8080. LangChain4j-asiakas käyttää `localhost`, kun taas palvelin kuuntelee portissa
   IPv4-loopback-osoite (`127.0.0.1`). Jos `localhost` ratkeaa koneellasi IPv6-osoitteeksi, määritä Java käyttämään IPv4:ää ensisijaisesti ennen Maven-asiakkaan käynnistämistä:
   Jos

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Käytä POSIX-komentotulkissa seuraavaa:
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` sen sijaan.

Lisäohjeita on seuraavissa dokumentaatioissa:
[LangChain4j-dokumentaatio](https://github.com/langchain4j/langchain4j) ja
[Microsoft Foundry -dokumentaatio](https://learn.microsoft.com/azure/ai-foundry/).

## Testaa ymmärryksesi

Edellyttääkö paikallisesti läpäisty testi käytössä olevaa mallia? Ei. Maven-testit
käyttävät paikallisia testitietoja; reaaliaikaiset mallikutsut edellyttävät erikseen tunnistetietoja ja käyttöönottoa.

## Yhteenveto

Laskin tarjoaa aritmeettisia työkaluja paikallisen Streamable HTTP:n kautta. Offline-
testit testaavat MCP-palvelua erillään valinnaisesta malliasiakkaasta.

## Seuraavaksi

Jatka oppaaseen [ensimmäisestä asiakkaastasi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
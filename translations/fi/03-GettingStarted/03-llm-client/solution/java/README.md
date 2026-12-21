# Laskin-LLM-asiakas

> [!NOTE]
> Tässä oppitunnissa käytetään [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Se käyttää LangChain4j 1.24.1:tä ja Spring Boot 4.1.2:ta. Asiakas valitsee nimenomaisesti
> `2026-07-28`, joten se ei koskaan siirry huomaamatta käyttämään vanhaa kättelyä.
> Käynnistä luvun 1 palvelin, joka käyttää Spring AI 2.1.0:n `MODERN` siirtoa.

Java-sovellus, joka havainnollistaa, miten LangChain4j:llä muodostetaan yhteys MCP:n (Model Context Protocol) laskinpalveluun MiniMaxin OpenAI-yhteensopivan API:n kautta.
LLM on suuri kielimalli. Työkalumäärittely kertoo mallille, mitkä
toiminnot ovat käytettävissä ja mitä argumentteja ne hyväksyvät.

## Mitä opit

Yhdistä malli laskinpalvelimeen ja tarkastele sen vastauksia.

## Edellytykset

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (tai käytä mukana toimitettua Maven-käärettä)
- MiniMax API -avain
- Luvussa 1 oleva [laskinpalvelin](../../../01-first-server/solution/java/README.md)
  käynnissä osoitteessa `http://127.0.0.1:8080/mcp`

Suorita komennot tästä hakemistosta. Palveluntarjoajalle tehtävistä pyynnöistä voi aiheutua kuluja.
Esimerkkikehotteet ja työkalumäärittelyt lähetetään MiniMaxille; käytä
arkaluonteisia tietoja sisältämättömiä esimerkkejä, jos muokkaat niitä.

Tarkista jokaisen mallin ehdottaman työkalukutsun näytetty nimi ja argumentit.
Kirjoita `y` hyväksyäksesi sen; mikä tahansa muu vastaus tai suorittaminen ilman vuorovaikutteista
konsolia hylkää kutsun. Hyväksyntä ei takaa, että työkalu on turvallinen.

## Hanki API-avain

Tämä sovellus käyttää MiniMaxin OpenAI-yhteensopivaa API:a. Hanki avain ja päätepiste seuraavasti:

### 1. Valitse päätepiste
1. Käytä `https://api.minimax.io/v1` globaalissa päätepisteessä
2. Käytä `https://api.minimaxi.com/v1` Kiinan päätepisteessä

### 2. Luo API-avain
1. Luo MiniMax API -avain MiniMax-tililtäsi
2. Säilytä avain turvallisessa paikassa

### 3. Aseta ympäristömuuttujat

#### Windowsissa (Komentokehote):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Windowsissa (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### macOS:ssä/Linuxissa:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Asennus ja käyttöönotto

1. **Kloonaa projekti tai siirry sen hakemistoon**

2. **Asenna riippuvuudet**:
   ```cmd
   mvnw clean install
   ```
   macOS:ssä/Linuxissa:
   ```bash
   ./mvnw clean install
   ```
   Tai jos Maven on asennettu järjestelmänlaajuisesti:
   ```cmd
   mvn clean install
   ```

3. **Määritä ympäristömuuttujat** (katso yllä oleva osio ”API-avaimen hankkiminen”)

4. **Käynnistä MCP-laskinpalvelu**:
   Käynnistä linkitetty laskinpalvelin ennen asiakasta. Sen Streamable HTTP
   päätepiste on `http://127.0.0.1:8080/mcp`.

## Suorita sovellus

Windowsissa:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

macOS:ssä/Linuxissa:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Sovelluksen toiminta

Sovellus havainnollistaa kolmea tärkeintä vuorovaikutusta laskinpalvelun kanssa:

1. **Yhteenlasku**: Laskee lukujen 24.5 ja 17.3 summan
2. **Neliöjuuri**: Laskee luvun 144 neliöjuuren
3. **Ohje**: Näyttää käytettävissä olevat laskintoiminnot

## Odotettu tuloste

Kun suoritus onnistuu, tulosteen pitäisi olla suunnilleen tällainen:
Mallin sanamuoto ja työkalujen valinnat voivat vaihdella.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Vianmääritys

### Yleisiä ongelmia

1. **"OPENAI_API_KEY ympäristömuuttujaa ei ole asetettu"**
   - Aseta `OPENAI_API_KEY` samassa päätteessä, jossa suoritat sovelluksen.
   - Jos avaat uuden päätteen, aseta muuttuja uudelleen ennen sovelluksen suorittamista.

2. **Yhteys evätty osoitteeseen `127.0.0.1:8080`**
   - Varmista, että MCP-laskinpalvelu on käynnissä portissa 8080
   - Tarkista, käyttääkö jokin toinen palvelu porttia 8080

3. **"Todennus epäonnistui"**
   - Varmista, että API-avaimesi on kelvollinen
   - Tarkista, että `OPENAI_BASE_URL` vastaa päätepistettä, jota aioit käyttää

4. **Maven-koontivirheet**
   - Varmista, että käytössäsi on Java 25 LTS: `java -version`
   - Kokeile koonnin puhdistamista: `mvnw clean`

### Virheenkorjaus

Ota virheenkorjauslokitus käyttöön lisäämällä seuraava JVM-argumentti suorituskomentoon:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Lokit voivat sisältää pyyntötietoja; käytä esimerkkejä, jotka eivät sisällä arkaluonteisia tietoja, ja tarkista lokit
ennen niiden jakamista.

## Määritykset

Sovellus on määritetty seuraavasti:

- Käytä oletusarvoisesti `MiniMax-M3.1-Flash` ; aseta `MINIMAX_MODEL_ID=MiniMax-M3` käyttääksesi
  toista nykyistä mallia
- Säilytä nimenomaisesti määritetyt vanhat tai mukautetut `MINIMAX_MODEL_ID` arvot;
  saatavuus riippuu päätepisteestäsi
- Yhdistä osoitteeseen `OPENAI_BASE_URL` kun se on asetettu; muussa tapauksessa käytä `https://api.minimaxi.com/v1` kun `MINIMAX_REGION=cn_zh`, tai `https://api.minimax.io/v1` oletusarvoisesti
- Muodosta yhteys MCP-palveluun osoitteessa `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Käytä pyynnöissä 60 sekunnin aikakatkaisua

## Riippuvuudet

Projektissa käytetyt keskeiset riippuvuudet:
- **LangChain4j**: Tekoälyintegraatioon ja työkalujen hallintaan
- **LangChain4j MCP**: Model Context Protocol -tukeen
- **LangChain4j OpenAI official**: MiniMaxin OpenAI-yhteensopivan API:n integrointiin
- **Spring Boot**: Sovelluskehykseksi ja riippuvuuksien injektointiin

## Testaa ilman pilvipalvelun tunnistetietoja

Suorita `mvn clean verify` ajaa mallipyyntötestit paikallisia valekohteita vasten,
sekä nykyisen protokollan MCP-testin, joka käyttää testifixturea ja testaa tuotantokäytössä olevaa asiakasohjelman
tehdasta. MiniMaxille tai Azurelle ei lähetetä pyyntöjä. Mallin reaaliaikainen käyttö edellyttää omia
tunnistetietoja, eikä offline-testikokonaisuus osoita niiden toimivuutta.

## Lisenssi

Katso repositorion [lisenssi](../../../../../../LICENSE) lisätietoja varten.

## Testaa ymmärryksesi

Todistaako offline-testi, että palveluntarjoajan tunnistetietosi toimivat? Ei. Reaaliaikaiset kutsut
edellyttävät omia tunnistetietojasi ja käytettävissä olevaa käyttöönottoa.

## Yhteenveto

Asiakas yhdistää mallin laskintyökaluihin, jotka MCP-palvelin tarjoaa.

## Seuraavaksi

Jatka tutustumalla siihen, miten [palvelinta käytetään VS Codessa.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
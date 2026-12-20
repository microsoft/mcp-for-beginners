# Osnovna usluga MCP-a za kalkulator

> [!NOTE]
> Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Koristite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 i LangChain4j 1.24.1.
> Prijenos `MODERN` obrađuje neovisne POST zahtjeve na `/mcp`.

Ova usluga pruža osnovne operacije kalkulatora putem protokola Model Context Protocol (MCP) koristeći Spring Boot s prijenosom WebFlux Streamable HTTP. Zamišljena je kao jednostavan primjer za početnike koji uče o implementacijama MCP-a.

Za više informacija pogledajte [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) referentnu dokumentaciju.

## Što ćete naučiti

Izraditi lokalni poslužitelj kalkulatora, otkriti njegove alate i razlikovati
test protokola izvan mreže od klijenta povezanog s modelom.

## Preduvjeti

Proučite lekciju [Prvi poslužitelj](../../../01-first-server/README.md) i
instalirajte Java 25. Priloženi Maven omotač prema potrebi preuzima Maven.
Za Inspector je potreban Node.js 26.14.0; za neobavezni klijent modela potreban je i
Microsoft Foundry implementacija modela i vjerodajnice.

## Pregled

Usluga prikazuje:
- Podršku za prijenos Streamable HTTP (`/mcp` krajnja točka)
- Automatsku registraciju alata pomoću anotacije `@Tool` Spring AI-ja
- Osnovne funkcije kalkulatora:
  - Zbrajanje, oduzimanje, množenje, dijeljenje
  - Potenciranje i kvadratni korijen
  - Modulo (ostatak) i apsolutnu vrijednost
  - Funkciju pomoći s opisima operacija

## Korištenje usluge

Usluga putem protokola MCP izlaže sljedeće krajnje točke API-ja:

- `add(a, b)`: Zbroj dvaju brojeva
- `subtract(a, b)`: Oduzimanje drugog broja od prvoga
- `multiply(a, b)`: Množenje dvaju brojeva
- `divide(a, b)`: Dijeljenje prvog broja drugim (uz provjeru dijeljenja nulom)
- `power(base, exponent)`: Potenciranje broja
- `squareRoot(number)`: Izračun kvadratnog korijena (uz provjeru negativnog broja)
- `modulus(a, b)`: Izračun ostatka pri dijeljenju
- `absolute(number)`: Izračun apsolutne vrijednosti
- `help()`: Dohvaćanje informacija o dostupnim operacijama

## Klijent za testiranje

Uključeni su jednostavan klijent za testiranje u paketu `com.microsoft.mcp.sample.client` klase. Klasa `SDKClient` prikazuje dostupne operacije usluge kalkulatora.

## Korištenje klijenta LangChain4j

Projekt uključuje primjer klijenta LangChain4j u
`com.microsoft.mcp.sample.client.LangChain4jClient` koji pokazuje kako
integrirati uslugu kalkulatora s modelom Microsoft Foundry.

### Preduvjeti

1. Izradite resurs Microsoft Foundry i implementirajte aktivan model, primjerice
   `gpt-5.1`.
2. Postavite krajnju točku modela, API ključ i naziv implementacije:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   U PowerShellu upotrijebite:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Provjerite
   [raspored povlačenja modela Microsoft Foundry iz upotrebe](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   prije odabira implementacije.
4. Provjerite radi li poslužitelj kalkulatora na `localhost:8080`.

### Pokretanje klijenta LangChain4j

Ovaj primjer prikazuje:
- Povezivanje s MCP poslužiteljem kalkulatora putem prijenosa Streamable HTTP (`http://localhost:8080/mcp`)
- Korištenje LangChain4jja za izradu robota za čavrljanje koji upotrebljava operacije kalkulatora
- Integraciju s implementiranim modelom Microsoft Foundry

Klijent šalje sljedeće ogledne upite kako bi prikazao funkcionalnost:
1. Izračun zbroja dvaju brojeva
2. Izračun kvadratnog korijena broja
3. Dohvaćanje informacija pomoći o dostupnim operacijama kalkulatora

Dok je poslužitelj pokrenut, otvorite drugi terminal u direktoriju ovog projekta i
pokrenite klijenta. Klijent se nalazi u izvorima testova, pa mu je potreban
classpath testova:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

U PowerShellu upotrijebite:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Pogledajte izlaz konzole da biste vidjeli kako model upotrebljava alate kalkulatora.
Odgovori ovise o implementiranom modelu. Klijent bilježi zahtjeve i
odgovore, stoga nemojte dijeliti zapisnike koji sadrže osjetljive podatke.

### Konfiguracija modela Microsoft Foundry

Klijent LangChain4j upotrebljava krajnju točku kompatibilnu s Azure OpenAI v1 koju izlaže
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

`AZURE_OPENAI_DEPLOYMENT` mora odgovarati nazivu dodijeljenom modelu prilikom
implementacije, koji se može razlikovati od naziva temeljnog modela.

## Ovisnosti

Projekt zahtijeva sljedeće ključne ovisnosti:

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

Poslužitelj prelazi na prijenos Streamable HTTP u `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Izrada projekta

Izradite projekt pomoću Mavena:
```bash
./mvnw clean verify
```

U sustavu Windows pokrenite `.\mvnw.cmd clean verify`. Testovi pokreću slučajni povratni
port i upotrebljavaju MCP Java SDK 2.2.0 i LangChain4j 1.24.1 za otkrivanje i pozivanje
svakog alata kalkulatora.
Vjerodajnice za oblak nisu potrebne. Aktivni pozivi Microsoft Foundryja ostaju
zaseban korak za koji su potrebne vjerodajnice.

Poslužitelj se veže na `127.0.0.1` i provjerava zaglavlja Host i Origin u odnosu na popise dopuštenih povratnih adresa. Svaki zahtjev sadrži vlastitu verziju i mogućnosti.
Svaki zahtjev nosi vlastitu verziju i mogućnosti.

## Pokretanje poslužitelja

### Upotrijebite Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Upotreba MCP Inspectora

MCP Inspector koristan je alat za interakciju s uslugama MCP-a. Da biste ga upotrijebili s ovom uslugom kalkulatora:

1. **Instalirajte i pokrenite MCP Inspector** u novom prozoru terminala:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otvorite web-sučelje** klikom na URL koji prikazuje aplikacija (obično http://localhost:6274)

3. **Konfigurirajte vezu**:
   - Postavite vrstu prijenosa na „Streamable HTTP”
   - Postavite URL na MCP krajnju točku pokrenutog poslužitelja: `http://127.0.0.1:8080/mcp`
   - Kliknite „Connect”

4. **Upotrijebite alate**:
   - Kliknite „List Tools” da biste vidjeli dostupne operacije kalkulatora
   - Odaberite alat i kliknite „Run Tool” da biste izvršili operaciju

Sljedeća povijesna snimka zaslona Inspectora v0.10.2 prikazuje samo `divide`
rezultat. Njezin SSE prijenos i `/sse` URL nisu dio trenutačne postavke opisane iznad.

![Starija verzija Inspectora prikazuje dijeljenje 1 s 2 s uspješnim rezultatom 0,50.](../../../../../../translated_images/hr/tool.c75a0b2380efcf1a.webp)

Za determinističku provjeru trenutačnog protokola putem CLI-ja izričito navedite razdoblje protokola:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Alat vraća `5.00 + 3.00 = 8.00`. Ciljevi Inspectora uneseni ad hoc inače
prema zadanim postavkama koriste starije razdoblje protokola.

### Upotreba Dockera

Projekt uključuje Dockerfile za implementaciju u spremniku:

1. **Izradite Dockerovu sliku**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Pokrenite Dockerov spremnik**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Time će se:
- Izraditi višestupanjska Dockerova slika s Mavenom 3.9.16 i Eclipse Temurinom 25
- Izraditi optimizirana slika spremnika
- Izložiti usluga na priključku 8080
- Pokrenuti usluga MCP kalkulatora unutar spremnika

Usluzi možete pristupiti na adresi `http://localhost:8080` nakon pokretanja spremnika.
`SERVER_ADDRESS` omogućuje prosljeđivanje priključka spremnika; objavljeni priključak računala
ostaje dostupan samo putem povratne adrese. Prije svake implementacije izvan lokalnog računala pregledajte popise dopuštenih adresa i autorizaciju.
Pokretanje u spremniku odvojeno je od Mavenovih testova.

## Otklanjanje poteškoća

### Uobičajeni problemi s povezivanjem modela

1. **Pogreške pri autentifikaciji**: Provjerite pripada li `AZURE_OPENAI_API_KEY` resursu koji je identificiran s
   Vrijednost `AZURE_OPENAI_ENDPOINT`.
2. **Implementacija nije pronađena**: Provjerite odgovara li `AZURE_OPENAI_DEPLOYMENT` točno
   nazivu implementacije u Microsoft Foundryju.
3. **Ograničavanje brzine zahtjeva**: Provjerite kvotu implementacije i pokušajte ponovno nakon intervala
   koji je vratila usluga.
4. **Veza s kalkulatorom odbijena**: Provjerite radi li poslužitelj na priključku
   8080. Klijent LangChain4j upotrebljava `localhost`, dok poslužitelj sluša na
   povratnoj IPv4 adresi (`127.0.0.1`). Ako se `localhost` na vašem računalu razrješava u IPv6
   adresu, konfigurirajte Java da daje prednost IPv4 adresama prije pokretanja Mavenova klijenta:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   U POSIX ljusci upotrijebite
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` umjesto toga.

Za dodatnu pomoć pogledajte dokumentaciju
[LangChain4j](https://github.com/langchain4j/langchain4j) i
[Microsoft Foundryja](https://learn.microsoft.com/azure/ai-foundry/).

## Provjerite svoje razumijevanje

Je li za prolazak lokalnog testa potrebna aktivna implementacija modela? Nije. Mavenovi testovi
upotrebljavaju lokalne testne podatke; za aktivne pozive modela potrebne su zasebne vjerodajnice i implementacija.

## Sažetak

Kalkulator izlaže aritmetičke alate putem lokalnog prijenosa Streamable HTTP. Testovi izvan mreže
provjeravaju uslugu MCP odvojeno od neobaveznog klijenta modela.

## Što slijedi

Nastavite s lekcijom [Vaš prvi klijent](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
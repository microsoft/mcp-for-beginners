# Lihtne kalkulaatori MCP-teenus

> [!NOTE]
> See õppetund põhineb [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Kasutage Java 25 LTS-i (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 ja LangChain4j 1.24.1.
> Transport `MODERN` teenindab aadressil sõltumatuid POST-päringuid `/mcp`.

See teenus pakub Spring Booti ja WebFlux Streamable HTTP transpordi kaudu Model Context Protocoli (MCP) abil lihtsaid kalkulaatoritoiminguid. See on mõeldud lihtsaks näiteks algajatele, kes õpivad tundma MCP teostusi.

Lisateavet leiate [MCP Server Boot Starteri](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) teatmematerjalist.

## Mida õpite

Loote kohaliku kalkulaatoriserveri, avastate selle tööriistad ja eristate
võrguühenduseta protokollitesti mudelipõhisest kliendist.

## Eeltingimused

Tutvuge [esimese serveri õppetunniga](../../../01-first-server/README.md) ja
installige Java 25. Kaasasolev Maveni ümbris laadib vajaduse korral alla Maveni.
Inspector vajab Node.js-i versiooni 26.14.0; valikuline mudeliklient vajab ka
Microsoft Foundry juurutust ja mandaate.

## Ülevaade

Teenus tutvustab järgmist:
- Streamable HTTP transpordi tugi (`/mcp` lõpp-punkt)
- Spring AI `@Tool` annotatsioonide abil tööriistade automaatne registreerimine
- Lihtsad kalkulaatorifunktsioonid:
  - liitmine, lahutamine, korrutamine ja jagamine
  - astendamine ja ruutjuur
  - moodul (jääk) ja absoluutväärtus
  - Abifunktsioon toimingute kirjelduste kuvamiseks

## Teenuse kasutamine

Teenus pakub MCP-protokolli kaudu järgmisi API lõpp-punkte:

- `add(a, b)`: kahe arvu liitmine
- `subtract(a, b)`: teise arvu lahutamine esimesest
- `multiply(a, b)`: kahe arvu korrutamine
- `divide(a, b)`: esimese arvu jagamine teisega (koos nulliga jagamise kontrolliga)
- `power(base, exponent)`: arvu astendamine
- `squareRoot(number)`: arvu ruutjuure leidmine (koos negatiivse arvu kontrolliga)
- `modulus(a, b)`: jagamisel tekkiva jäägi leidmine
- `absolute(number)`: absoluutväärtuse leidmine
- `help()`: teabe hankimine saadaolevate toimingute kohta

## Testklient

Lihtne testklient on kaasas `com.microsoft.mcp.sample.client` paketis. Klass `SDKClient` näitab kalkulaatoriteenuse saadaolevaid toiminguid.

## LangChain4j kliendi kasutamine

Projekt sisaldab LangChain4j näidisklienti failis
`com.microsoft.mcp.sample.client.LangChain4jClient` , mis demonstreerib, kuidas
integreerida kalkulaatoriteenus Microsoft Foundry mudeliga.

### Eeltingimused

1. Looge Microsoft Foundry ressurss ja juurutage aktiivne mudel, näiteks
   `gpt-5.1`.
2. Määrake mudeli lõpp-punkt, API-võti ja juurutuse nimi:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Kasutage PowerShellis järgmist käsku:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Kontrollige
   [Microsoft Foundry mudelite kasutuselt kõrvaldamise ajakava](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   enne juurutuse valimist.
4. Veenduge, et kalkulaatoriserver töötab aadressil `localhost:8080`.

### LangChain4j kliendi käivitamine

See näide tutvustab järgmist:
- Ühenduse loomine kalkulaatori MCP-serveriga Streamable HTTP transpordi kaudu (`http://localhost:8080/mcp`)
- LangChain4j kasutamine kalkulaatoritoiminguid kasutava vestlusroboti loomiseks
- Ühendamine juurutatud Microsoft Foundry mudeliga

Klient saadab funktsionaalsuse demonstreerimiseks järgmised näidispäringud:
1. Kahe arvu summa arvutamine
2. Arvu ruutjuure leidmine
3. Teabe hankimine saadaolevate kalkulaatoritoimingute kohta

Kui server töötab, avage selle projekti kaustas teine terminal ja
käivitage klient. Klient asub testi lähtekoodis, seega vajab testide
klassiteed:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Kasutage PowerShellis järgmist käsku:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Vaadake konsooliväljundist, kuidas mudel kalkulaatoritööriistu kasutab.
Vastused sõltuvad juurutatud mudelist. Klient logib päringud ja
vastused, seega ärge jagage tundlikku teavet sisaldavaid logisid.

### Microsoft Foundry mudeli konfigureerimine

LangChain4j klient kasutab Azure OpenAI v1-ga ühilduvat lõpp-punkti, mida pakub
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

`AZURE_OPENAI_DEPLOYMENT` peab vastama mudelile määratud nimele, kui mudel
juurutati; see nimi võib erineda aluseks oleva mudeli nimest.

## Sõltuvused

Projekt vajab järgmisi põhisõltuvusi:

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

Server lülitub Streamable HTTP transpordile failis `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Projekti järk

Koostage projekt Maveniga:
```bash
./mvnw clean verify
```

Windowsis käivitage `.\mvnw.cmd clean verify`. Testid käivituvad juhuslikul loopback-pordil
ning kasutavad MCP Java SDK 2.2.0 ja LangChain4j 1.24.1, et avastada ja käivitada
kõik kalkulaatoritööriistad.
Pilvemandaate pole vaja. Microsoft Foundry reaalajas päringute tegemine on
eraldi samm, mis nõuab mandaate.

Server seostub aadressiga `127.0.0.1` ning kontrollib Host- ja Origin-päiseid lubatud loopback-aadresside loendi alusel. Iga päring sisaldab oma versiooni ja võimalusi.
Iga päring sisaldab oma versiooni ja võimalusi.

## Serveri käivitamine

### Kasutage Java-t

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Kasutage MCP Inspectorit

MCP Inspector on kasulik tööriist MCP-teenustega suhtlemiseks. Kalkulaatoriteenusega kasutamiseks tehke järgmist:

1. **Installige ja käivitage MCP Inspector** uues terminaliaknas:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Avage veebiliides** klõpsates rakenduse kuvatud URL-il (tavaliselt http://localhost:6274)

3. **Konfigureerige ühendus**:
   - Valige transporditüübiks „Streamable HTTP“
   - Määrake URL-iks töötava serveri MCP lõpp-punkt: `http://127.0.0.1:8080/mcp`
   - Klõpsake „Connect“

4. **Kasutage tööriistu**:
   - Saadaolevate kalkulaatoritoimingute nägemiseks klõpsake „List Tools“
   - Valige tööriist ja klõpsake toimingu käivitamiseks „Run Tool“

Järgmine ajalooline Inspector v0.10.2 ekraanipilt näitab ainult `divide`
tulemust. Selle SSE-transport ja `/sse` URL ei kuulu eespool kirjeldatud praeguse seadistuse juurde.

![Vanem Inspector, kus jagatakse 1 kahega ja tulemuseks kuvatakse edukalt 0.50.](../../../../../../translated_images/et/tool.c75a0b2380efcf1a.webp)

Praeguse protokolli deterministlikuks CLI-kontrolliks määrake protokolli ajastu selgesõnaliselt:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Tööriist tagastab `5.00 + 3.00 = 8.00`. Muul juhul kasutavad Inspectoris käsitsi määratud sihtmärgid
vaikimisi vanemat protokolliajastut.

### Dockeri kasutamine

Projekt sisaldab konteineris juurutamiseks Dockerfile'i:

1. **Looge Dockeri tõmmis**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Käivitage Dockeri konteiner**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

See teeb järgmist:
- Loob mitmeetapilise Dockeri tõmmise, kasutades Maven 3.9.16 ja Eclipse Temurin 25
- Loob optimeeritud konteineritõmmise
- Avab teenuse pordis 8080
- Käivitab konteineris kalkulaatori MCP-teenuse

Teenusele pääsete juurde aadressil `http://localhost:8080` kui konteiner töötab.
`SERVER_ADDRESS` võimaldab konteineri pordi edastamist; avaldatud hostiport
jääb kättesaadavaks ainult loopback-aadressilt. Enne võrguväliseid juurutusi vaadake üle lubatud aadresside loendid ja autoriseerimine. Konteineri käivitamine erineb Maveni testidest.
Konteineri käivitamine erineb Maveni testidest.

## Tõrkeotsing

### Levinud mudeliga ühenduse probleemid

1. **Autentimisvead**: Veenduge, et `AZURE_OPENAI_API_KEY` kuulub
   ressursile, mille tunnuseks on `AZURE_OPENAI_ENDPOINT`.
2. **Juurutust ei leitud**: Veenduge, et `AZURE_OPENAI_DEPLOYMENT` ühtib täpselt
   Microsoft Foundry juurutuse nimega.
3. **Päringupiirangu ületamine**: Vaadake juurutuse kvooti ja proovige uuesti pärast teenuse
   tagastatud ajavahemiku möödumist.
4. **Kalkulaatoriga ühenduse loomine ebaõnnestus**: Veenduge, et server töötab pordis
   8080. LangChain4j klient kasutab `localhost`, samas kui server kuulab aadressil
   IPv4 loopback-aadress (`127.0.0.1`). Kui `localhost` lahendub teie arvutis IPv6-aadressiks,
   seadistage Java enne Maveni kliendi käivitamist eelistama IPv4-aadressi:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   POSIX-i kestakeskkonnas kasutage
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` selle asemel.

Lisateavet leiate
[LangChain4j dokumentatsioonist](https://github.com/langchain4j/langchain4j) ja
[Microsoft Foundry dokumentatsioonist](https://learn.microsoft.com/azure/ai-foundry/).

## Kontrollige oma arusaamist

Kas edukas kohalik test eeldab reaalajas mudeli juurutust? Ei. Maveni testid
kasutavad kohalikke testandmeid; reaalajas mudelikutsed vajavad eraldi mandaate ja juurutust.

## Kokkuvõte

Kalkulaator pakub kohaliku Streamable HTTP kaudu aritmeetikatoiminguid. Võrguühenduseta
testid kontrollivad MCP-teenust valikulisest mudelikliendist eraldi.

## Järgmised sammud

Jätkake õppetunniga [esimese kliendi loomise kohta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
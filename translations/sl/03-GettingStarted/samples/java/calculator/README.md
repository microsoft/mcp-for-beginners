# Osnovna storitev kalkulatorja MCP

> [!NOTE]
> Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Uporabite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 in LangChain4j 1.24.1.
> Prenos `MODERN` obravnava neodvisne zahteve POST na `/mcp`.

Ta storitev zagotavlja osnovne operacije kalkulatorja prek protokola Model Context Protocol (MCP) z uporabo Spring Boota s transportom WebFlux Streamable HTTP. Zasnovana je kot preprost primer za začetnike, ki se učijo o implementacijah MCP.

Za več informacij glejte [zagonski program MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) z referenčno dokumentacijo.

## Kaj se boste naučili

Izdelajte lokalni strežnik kalkulatorja, odkrijte njegova orodja in razlikujte med
preskusom protokola brez povezave in odjemalcem, ki uporablja model.

## Predpogoji

Oglejte si lekcijo [o prvem strežniku](../../../01-first-server/README.md) in
namestite Java 25. Priloženi ovoj Maven po potrebi prenese Maven.
Inspector zahteva Node.js 26.14.0; izbirni odjemalec modela potrebuje tudi
uvedbo in poverilnice za Microsoft Foundry.

## Pregled

Storitev prikazuje:
- Podporo transportu Streamable HTTP (`/mcp` končno točko)
- Samodejno registracijo orodij z uporabo `@Tool` opombe Spring AI
- Osnovne funkcije kalkulatorja:
  - Seštevanje, odštevanje, množenje in deljenje
  - Potenciranje in kvadratni koren
  - Modul (ostanek) in absolutna vrednost
  - Pomožno funkcijo z opisi operacij

## Uporaba storitve

Storitev prek protokola MCP izpostavlja naslednje končne točke API-ja:

- `add(a, b)`: Sešteje dve števili
- `subtract(a, b)`: Odšteje drugo število od prvega
- `multiply(a, b)`: Pomnoži dve števili
- `divide(a, b)`: Deli prvo število z drugim (s preverjanjem deljenja z nič)
- `power(base, exponent)`: Izračuna potenco števila
- `squareRoot(number)`: Izračuna kvadratni koren (s preverjanjem negativnega števila)
- `modulus(a, b)`: Izračuna ostanek pri deljenju
- `absolute(number)`: Izračuna absolutno vrednost
- `help()`: Pridobi informacije o razpoložljivih operacijah

## Odjemalec za preskušanje

Preprost odjemalec za preskušanje je vključen v paket `com.microsoft.mcp.sample.client` . Razred `SDKClient` prikazuje razpoložljive operacije storitve kalkulatorja.

## Uporaba odjemalca LangChain4j

Projekt vključuje vzorčnega odjemalca LangChain4j v datoteki
`com.microsoft.mcp.sample.client.LangChain4jClient` , ki prikazuje, kako
integrirati storitev kalkulatorja z modelom Microsoft Foundry.

### Predpogoji

1. Ustvarite vir Microsoft Foundry in uvedite aktiven model, na primer
   `gpt-5.1`.
2. Nastavite končno točko modela, ključ API-ja in ime uvedbe:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   V PowerShellu uporabite:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Pred izbiro uvedbe preverite
   [urnik umika modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   .
4. Prepričajte se, da strežnik kalkulatorja deluje na `localhost:8080`.

### Zagon odjemalca LangChain4j

Ta primer prikazuje:
- Povezovanje s strežnikom kalkulatorja MCP prek transporta Streamable HTTP (`http://localhost:8080/mcp`)
- Uporabo LangChain4j za izdelavo klepetalnega bota, ki uporablja operacije kalkulatorja
- Integracijo z uvedenim modelom Microsoft Foundry

Odjemalec pošlje naslednje vzorčne poizvedbe za prikaz delovanja:
1. Izračun vsote dveh števil
2. Iskanje kvadratnega korena števila
3. Pridobivanje pomoči o razpoložljivih operacijah kalkulatorja

Ko strežnik deluje, odprite drugi terminal v tem imeniku projekta in
zaženite odjemalca. Odjemalec je v testnih virih, zato potrebuje
testno pot do razredov:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

V PowerShellu uporabite:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

V izpisu konzole preverite, kako model uporablja orodja kalkulatorja.
Odgovori so odvisni od uvedenega modela. Odjemalec beleži zahteve in
odgovore, zato ne delite dnevnikov z občutljivimi podatki.

### Konfiguracija modela Microsoft Foundry

Odjemalec LangChain4j uporablja končno točko, združljivo z Azure OpenAI v1, ki jo izpostavlja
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

`AZURE_OPENAI_DEPLOYMENT` se mora ujemati z imenom, dodeljenim ob uvedbi modela
, ki se lahko razlikuje od imena osnovnega modela.

## Odvisnosti

Projekt zahteva naslednje ključne odvisnosti:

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

Strežnik preklopi na transport Streamable HTTP v `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Gradnja projekta

Projekt zgradite z Mavenom:
```bash
./mvnw clean verify
```

V sistemu Windows zaženite `.\mvnw.cmd clean verify`. Preskusi zaženejo strežnik na naključnih vratih vmesnika povratne zanke
in uporabljajo MCP Java SDK 2.2.0 ter LangChain4j 1.24.1 za odkrivanje in klicanje
vseh orodij kalkulatorja.
Poverilnice za oblak niso potrebne. Klici Microsoft Foundry v živo ostajajo
ločen korak, za katerega so potrebne poverilnice.

Strežnik se veže na `127.0.0.1` in preverja glave Host in Origin glede na sezname dovoljenih vrednosti za
povratno zanko. Vsaka zahteva vsebuje svojo različico in zmogljivosti.

## Zagon strežnika

### Uporabite Javo

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Uporaba MCP Inspectorja

MCP Inspector je uporabno orodje za interakcijo s storitvami MCP. Uporabite ga s to storitvijo kalkulatorja tako:

1. **Namestite in zaženite MCP Inspector** v novem oknu terminala:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Odprite spletni uporabniški vmesnik** tako, da kliknete URL, ki ga prikaže aplikacija (običajno http://localhost:6274)

3. **Konfigurirajte povezavo**:
   - Za vrsto prenosa izberite »Streamable HTTP«
   - Za URL nastavite končno točko MCP delujočega strežnika: `http://127.0.0.1:8080/mcp`
   - Kliknite »Connect«

4. **Uporaba orodij**:
   - Kliknite »List Tools«, da si ogledate razpoložljive operacije kalkulatorja
   - Izberite orodje in kliknite »Run Tool«, da izvedete operacijo

Naslednji zgodovinski posnetek zaslona Inspectorja v0.10.2 prikazuje le `divide`
rezultat. Njegov prenos SSE in `/sse` URL nista del zgoraj opisane trenutne nastavitve.

![Starejši Inspector prikazuje deljenje 1 z 2 z uspešnim rezultatom 0,50.](../../../../../../translated_images/sl/tool.c75a0b2380efcf1a.webp)

Za deterministično preverjanje trenutnega protokola v ukazni vrstici izrecno podajte obdobje protokola:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Orodje vrne `5.00 + 3.00 = 8.00`. Cilji Inspectorja, podani sproti, sicer
privzeto uporabljajo starejše obdobje protokola.

### Uporaba Dockerja

Projekt vključuje Dockerfile za uvedbo v vsebniku:

1. **Zgradite sliko Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Zaženite vsebnik Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

S tem boste:
- Zgradili večstopenjsko sliko Docker z Mavenom 3.9.16 in Eclipse Temurin 25
- Ustvarili optimizirano sliko vsebnika
- Izpostavili storitev na vratih 8080
- Zagnali storitev kalkulatorja MCP v vsebniku

Do storitve lahko dostopate na `http://localhost:8080` ko se vsebnik zažene.
`SERVER_ADDRESS` omogoča posredovanje vrat vsebnika; objavljena vrata gostitelja
ostanejo omejena na povratno zanko. Pred uvedbo zunaj lokalnega okolja preglejte
sezname dovoljenih vrednosti in avtorizacijo. Izvajanje vsebnika je ločeno od testov Maven.

## Odpravljanje težav

### Pogoste težave s povezavo z modelom

1. **Napake pri preverjanju pristnosti**: Preverite, ali `AZURE_OPENAI_API_KEY` pripada viru
   z identifikatorjem `AZURE_OPENAI_ENDPOINT`.
2. **Uvedbe ni mogoče najti**: Preverite, ali se `AZURE_OPENAI_DEPLOYMENT` natančno ujema z
   imenom uvedbe v Microsoft Foundry.
3. **Omejevanje hitrosti**: Preverite kvoto uvedbe in poskusite znova po intervalu, ki ga
   navede storitev.
4. **Povezava s kalkulatorjem je zavrnjena**: Preverite, ali strežnik deluje na vratih
   8080. Odjemalec LangChain4j uporablja `localhost`, medtem ko strežnik posluša na
   naslovu IPv4 povratne zanke (`127.0.0.1`). Če se `localhost` v vašem računalniku razreši v naslov IPv6,
   pred zagonom odjemalca Maven nastavite Javo tako, da daje prednost IPv4:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   V lupini POSIX uporabite
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` namesto tega.

Za dodatno pomoč glejte
[dokumentacijo LangChain4j](https://github.com/langchain4j/langchain4j) in
[dokumentacijo Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Preverjanje razumevanja

Ali uspešen lokalni preskus zahteva uvedbo modela v živo? Ne. Preskusi Maven
uporabljajo lokalne pripravljene podatke; klici modela v živo zahtevajo ločene poverilnice in uvedbo.

## Povzetek

Kalkulator prek lokalnega transporta Streamable HTTP izpostavlja aritmetična orodja. Preskusi brez povezave
preizkušajo storitev MCP ločeno od izbirnega odjemalca modela.

## Kaj sledi

Nadaljujte z lekcijo [o svojem prvem odjemalcu](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
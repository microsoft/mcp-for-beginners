# Základná služba kalkulačky MCP

> [!NOTE]
> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Použite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 a LangChain4j 1.24.1.
> Transport `MODERN` obsluhuje nezávislé požiadavky POST na `/mcp`.

Táto služba poskytuje základné operácie kalkulačky prostredníctvom Model Context Protocol (MCP) pomocou Spring Boot a prenosu Streamable HTTP vo WebFlux. Je navrhnutá ako jednoduchý príklad pre začiatočníkov, ktorí sa učia o implementáciách MCP.

Ďalšie informácie nájdete v [referenčnej dokumentácii MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Čo sa naučíte

Vytvoríte lokálny server kalkulačky, zistíte, aké nástroje ponúka, a rozlíšite
offline test protokolu od klienta využívajúceho model.

## Predpoklady

Pozrite si lekciu [o prvom serveri](../../../01-first-server/README.md) a
nainštalujte Java 25. Priložený Maven wrapper v prípade potreby stiahne Maven.
Inspector vyžaduje Node.js 26.14.0; voliteľný klient využívajúci model potrebuje aj nasadenie
Microsoft Foundry a prihlasovacie údaje.

## Prehľad

Služba predstavuje:
- Podporu prenosu Streamable HTTP (`/mcp` koncového bodu)
- Automatickú registráciu nástrojov pomocou `@Tool` anotácií Spring AI
- Základné funkcie kalkulačky:
  - Sčítanie, odčítanie, násobenie a delenie
  - Umocňovanie a druhá odmocnina
  - Modulo (zvyšok) a absolútna hodnota
  - Funkciu pomocníka s opisom operácií

## Používanie služby

Služba prostredníctvom protokolu MCP sprístupňuje nasledujúce koncové body API:

- `add(a, b)`: Sčíta dve čísla
- `subtract(a, b)`: Odčíta druhé číslo od prvého
- `multiply(a, b)`: Vynásobí dve čísla
- `divide(a, b)`: Vydelí prvé číslo druhým (s kontrolou delenia nulou)
- `power(base, exponent)`: Vypočíta mocninu čísla
- `squareRoot(number)`: Vypočíta druhú odmocninu (s kontrolou záporného čísla)
- `modulus(a, b)`: Vypočíta zvyšok po delení
- `absolute(number)`: Vypočíta absolútnu hodnotu
- `help()`: Získa informácie o dostupných operáciách

## Testovací klient

Jednoduchý testovací klient je súčasťou `com.microsoft.mcp.sample.client` balíka. Trieda `SDKClient` predstavuje dostupné operácie služby kalkulačky.

## Používanie klienta LangChain4j

Projekt obsahuje príklad klienta LangChain4j v súbore
`com.microsoft.mcp.sample.client.LangChain4jClient` ktorý ukazuje, ako
integrovať službu kalkulačky s modelom Microsoft Foundry.

### Predpoklady

1. Vytvorte zdroj Microsoft Foundry a nasaďte aktívny model, napríklad
   `gpt-5.1`.
2. Nastavte koncový bod modelu, kľúč API a názov nasadenia:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   V PowerShelli použite:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Pred výberom nasadenia si overte
   [harmonogram vyraďovania modelov Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   .
4. Skontrolujte, či server kalkulačky beží na `localhost:8080`.

### Spustenie klienta LangChain4j

Tento príklad ukazuje:
- Pripojenie k serveru kalkulačky MCP prostredníctvom prenosu Streamable HTTP (`http://localhost:8080/mcp`)
- Použitie LangChain4j na vytvorenie chatbota využívajúceho operácie kalkulačky
- Integráciu s nasadeným modelom Microsoft Foundry

Klient na ukážku funkčnosti odosiela nasledujúce vzorové požiadavky:
1. Výpočet súčtu dvoch čísel
2. Výpočet druhej odmocniny čísla
3. Získanie informácií pomocníka o dostupných operáciách kalkulačky

Keď server beží, otvorte v tomto adresári projektu druhý terminál a
spustite klienta. Klient sa nachádza v testovacích zdrojových súboroch, preto potrebuje
testovaciu classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

V PowerShelli použite:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Pozrite si výstup konzoly a zistite, ako model používa nástroje kalkulačky.
Odpovede závisia od nasadeného modelu. Klient zaznamenáva požiadavky a
odpovede, preto nezdieľajte záznamy obsahujúce citlivé informácie.

### Konfigurácia modelu Microsoft Foundry

Klient LangChain4j používa koncový bod kompatibilný s Azure OpenAI v1, ktorý sprístupňuje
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

`AZURE_OPENAI_DEPLOYMENT` sa musí zhodovať s názvom priradeným pri nasadení modelu,
ktorý sa môže líšiť od názvu základného modelu.

## Závislosti

Projekt vyžaduje nasledujúce kľúčové závislosti:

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

Server v súbore `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Zostavenie projektu

Zostavte projekt pomocou Maven:
```bash
./mvnw clean verify
```

V systéme Windows spustite `.\mvnw.cmd clean verify`. Testy spúšťajú server na náhodnom porte loopback
a na zisťovanie a volanie všetkých nástrojov kalkulačky používajú MCP Java SDK 2.2.0 a LangChain4j 1.24.1.
prepnúť na prenos Streamable HTTP.
Cloudové prihlasovacie údaje nie sú potrebné. Volanie Microsoft Foundry v reálnom čase zostáva
samostatným krokom vyžadujúcim prihlasovacie údaje.

Server počúva na adrese `127.0.0.1` a overuje hlavičky Host a Origin podľa zoznamov povolených adries
loopback. Každá požiadavka obsahuje vlastnú verziu a možnosti.

## Spustenie servera

### Použite Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Použitie MCP Inspector

MCP Inspector je užitočný nástroj na interakciu so službami MCP. Ak ho chcete použiť s touto službou kalkulačky:

1. **Nainštalujte a spustite MCP Inspector** v novom okne terminálu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otvorte webové rozhranie** kliknutím na URL zobrazenú aplikáciou (zvyčajne http://localhost:6274)

3. **Nakonfigurujte pripojenie**:
   - Nastavte typ prenosu na „Streamable HTTP“
   - Nastavte URL na koncový bod MCP spusteného servera: `http://127.0.0.1:8080/mcp`
   - Kliknite na „Connect“

4. **Použite nástroje**:
   - Kliknutím na „List Tools“ zobrazíte dostupné operácie kalkulačky
   - Vyberte nástroj a kliknutím na „Run Tool“ vykonajte operáciu

Nasledujúca historická snímka obrazovky aplikácie Inspector v0.10.2 zobrazuje iba `divide`
výsledok. Jej prenos SSE a `/sse` URL nie sú súčasným nastavením uvedeným vyššie.

![Staršia verzia Inspectoru zobrazujúca delenie 1 číslom 2 s úspešným výsledkom 0,50.](../../../../../../translated_images/sk/tool.c75a0b2380efcf1a.webp)

Ak chcete deterministicky overiť aktuálny protokol cez CLI, zadajte explicitne obdobie protokolu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Nástroj vráti `5.00 + 3.00 = 8.00`. Cieľové adresy Inspectoru zadané ad hoc sa inak
predvolene riadia starším obdobím protokolu.

### Použitie Dockeru

Projekt obsahuje súbor Dockerfile na nasadenie v kontajneri:

1. **Zostavte obraz Docker**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Spustite kontajner Docker**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Týmto sa:
- Zostaví viacstupňový obraz Docker s Maven 3.9.16 a Eclipse Temurin 25
- Vytvorí optimalizovaný obraz kontajnera
- Sprístupní služba na porte 8080
- Spustí služba kalkulačky MCP v kontajneri

K službe sa dostanete na adrese `http://localhost:8080` po spustení kontajnera.
`SERVER_ADDRESS` umožňuje presmerovanie portov kontajnera; zverejnený port hostiteľa
zostáva dostupný iba cez loopback. Pred akýmkoľvek nasadením mimo lokálneho prostredia skontrolujte zoznamy povolených adries a autorizáciu. Spustenie v kontajneri je oddelené od testov Maven.
Kontajner sa spúšťa nezávisle od testov Maven.

## Riešenie problémov

### Bežné problémy s pripojením k modelu

1. **Chyby overenia**: Skontrolujte, či `AZURE_OPENAI_API_KEY` patrí k zdroju
   identifikovanému pomocou `AZURE_OPENAI_ENDPOINT`.
2. **Nasadenie sa nenašlo**: Skontrolujte, či `AZURE_OPENAI_DEPLOYMENT` sa presne zhoduje s
   názvom nasadenia v Microsoft Foundry.
3. **Obmedzenie počtu požiadaviek**: Skontrolujte kvótu nasadenia a po uplynutí intervalu
   vráteného službou to skúste znova.
4. **Pripojenie ku kalkulačke odmietnuté**: Skontrolujte, či server beží na porte
   8080. Klient LangChain4j používa `localhost`, zatiaľ čo server počúva na
   slučke IPv4 (`127.0.0.1`). Ak sa `localhost` na vašom počítači prekladá na IPv6, pred spustením klienta Maven nastavte Javu tak, aby uprednostňovala IPv4:
   Ak sa

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   V prostredí POSIX použite
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` namiesto toho.

Ďalšiu pomoc nájdete v dokumentácii
[LangChain4j](https://github.com/langchain4j/langchain4j) a v dokumentácii
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Overte si svoje vedomosti

Vyžaduje úspešný lokálny test živé nasadenie modelu? Nie. Testy Maven
používajú lokálne testovacie dáta; volania živého modelu vyžadujú samostatné prihlasovacie údaje a nasadenie.

## Zhrnutie

Kalkulačka sprístupňuje aritmetické nástroje cez lokálny prenos Streamable HTTP. Offline
testy skúšajú službu MCP nezávisle od voliteľného klienta modelu.

## Čo ďalej

Pokračujte lekciou [o svojom prvom klientovi](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
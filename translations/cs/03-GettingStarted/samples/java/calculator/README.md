# Služba MCP základní kalkulačky

> [!NOTE]
> Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Použijte Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 a LangChain4j 1.24.1.
> Přenos `MODERN` obsluhuje nezávislé požadavky POST na `/mcp`.

Tato služba poskytuje základní operace kalkulačky prostřednictvím protokolu Model Context Protocol (MCP) pomocí Spring Boot a přenosu WebFlux Streamable HTTP. Je navržena jako jednoduchý příklad pro začátečníky, kteří se seznamují s implementacemi MCP.

Další informace najdete v dokumentaci [Boot Starteru pro servery MCP](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Co se naučíte

Vytvoříte místní server kalkulačky, zjistíte, jaké nástroje nabízí, a rozlišíte
offline test protokolu od klienta využívajícího model.

## Předpoklady

Projděte si lekci [První server](../../../01-first-server/README.md) a
nainstalujte Java 25. Přiložený Maven wrapper podle potřeby stáhne Maven.
Inspector vyžaduje Node.js 26.14.0; volitelný klient modelu potřebuje také nasazení v
Microsoft Foundry a přihlašovací údaje.

## Přehled

Služba představuje:
- Podporu přenosu Streamable HTTP (`/mcp` koncový bod)
- Automatickou registraci nástrojů pomocí `@Tool` anotací Spring AI
- Základní funkce kalkulačky:
  - Sčítání, odčítání, násobení a dělení
  - Umocňování a druhá odmocnina
  - Modulo (zbytek) a absolutní hodnota
  - Funkce nápovědy s popisy operací

## Použití služby

Služba zpřístupňuje prostřednictvím protokolu MCP následující koncové body API:

- `add(a, b)`: Sečte dvě čísla
- `subtract(a, b)`: Odečte druhé číslo od prvního
- `multiply(a, b)`: Vynásobí dvě čísla
- `divide(a, b)`: Vydělí první číslo druhým (s kontrolou dělení nulou)
- `power(base, exponent)`: Vypočítá mocninu čísla
- `squareRoot(number)`: Vypočítá druhou odmocninu (s kontrolou záporného čísla)
- `modulus(a, b)`: Vypočítá zbytek po dělení
- `absolute(number)`: Vypočítá absolutní hodnotu
- `help()`: Získá informace o dostupných operacích

## Testovací klient

Jednoduchý testovací klient je součástí balíčku `com.microsoft.mcp.sample.client` . Třída `SDKClient` předvádí dostupné operace služby kalkulačky.

## Použití klienta LangChain4j

Projekt obsahuje ukázkového klienta LangChain4j v souboru
`com.microsoft.mcp.sample.client.LangChain4jClient` , který ukazuje, jak
integrovat službu kalkulačky s modelem Microsoft Foundry.

### Předpoklady

1. Vytvořte prostředek Microsoft Foundry a nasaďte aktivní model, například
   `gpt-5.1`.
2. Nastavte koncový bod modelu, klíč API a název nasazení:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   V PowerShellu použijte:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Před výběrem nasazení si ověřte
   [harmonogram vyřazování modelů Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   .
4. Zajistěte, aby server kalkulačky běžel na adrese `localhost:8080`.

### Spuštění klienta LangChain4j

Tento příklad ukazuje:
- Připojení k serveru MCP kalkulačky prostřednictvím přenosu Streamable HTTP (`http://localhost:8080/mcp`)
- Použití LangChain4j k vytvoření chatovacího robota využívajícího operace kalkulačky
- Integraci s nasazeným modelem Microsoft Foundry

Klient odešle následující ukázkové dotazy, které předvádějí funkčnost:
1. Výpočet součtu dvou čísel
2. Výpočet druhé odmocniny čísla
3. Získání nápovědy k dostupným operacím kalkulačky

Když server běží, otevřete v tomto adresáři projektu druhý terminál a
spusťte klienta. Klient se nachází v testovacích zdrojových souborech, takže potřebuje
testovací classpath:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

V PowerShellu použijte:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

V konzolovém výstupu se podívejte, jak model používá nástroje kalkulačky.
Odpovědi závisejí na nasazeném modelu. Klient zaznamenává požadavky a
odpovědi, proto nesdílejte protokoly obsahující citlivé informace.

### Konfigurace modelu Microsoft Foundry

Klient LangChain4j používá koncový bod kompatibilní s Azure OpenAI v1, který zpřístupňuje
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

`AZURE_OPENAI_DEPLOYMENT` musí odpovídat názvu přiřazenému při nasazení modelu,
který se může lišit od názvu základního modelu.

## Závislosti

Projekt vyžaduje následující klíčové závislosti:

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

Server přechází na přenos Streamable HTTP v `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Sestavení projektu

Sestavte projekt pomocí Mavenu:
```bash
./mvnw clean verify
```

V systému Windows spusťte `.\mvnw.cmd clean verify`. Testy spouštějí službu na náhodném portu
zpětné smyčky a pomocí MCP Java SDK 2.2.0 a LangChain4j 1.24.1 zjišťují a volají
všechny nástroje kalkulačky.
Nejsou potřeba žádné cloudové přihlašovací údaje. Živá volání Microsoft Foundry jsou
samostatným krokem, který vyžaduje přihlašovací údaje.

Server naslouchá na adrese `127.0.0.1` a ověřuje hlavičky Host a Origin podle seznamů povolených adres zpětné smyčky. Každý požadavek obsahuje vlastní verzi a možnosti.
Každý požadavek přenáší vlastní verzi a možnosti.

## Spuštění serveru

### Použití Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Použití MCP Inspectoru

MCP Inspector je užitečný nástroj pro interakci se službami MCP. Chcete-li jej použít s touto službou kalkulačky:

1. **Nainstalujte a spusťte MCP Inspector** v novém okně terminálu:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otevřete webové rozhraní** kliknutím na adresu URL zobrazenou aplikací (obvykle http://localhost:6274)

3. **Nakonfigurujte připojení**:
   - Nastavte typ přenosu na „Streamable HTTP“
   - Nastavte URL na koncový bod MCP spuštěného serveru: `http://127.0.0.1:8080/mcp`
   - Klikněte na „Connect“

4. **Použijte nástroje**:
   - Kliknutím na „List Tools“ zobrazíte dostupné operace kalkulačky
   - Vyberte nástroj a kliknutím na „Run Tool“ spusťte operaci

Následující historický snímek obrazovky Inspectoru v0.10.2 ilustruje pouze `divide`
výsledek. Jeho přenos SSE a adresa URL `/sse` neodpovídají výše uvedenému aktuálnímu nastavení.

![Starší Inspector zobrazuje dělení 1 číslem 2 s úspěšným výsledkem 0,50.](../../../../../../translated_images/cs/tool.c75a0b2380efcf1a.webp)

Pro deterministickou kontrolu aktuálního protokolu z příkazového řádku výslovně určete jeho éru:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Nástroj vrátí `5.00 + 3.00 = 8.00`. Cíle Inspectoru zadané ad hoc jinak
ve výchozím nastavení používají starší éru protokolu.

### Použití Dockeru

Projekt obsahuje soubor Dockerfile pro nasazení v kontejneru:

1. **Sestavte obraz Dockeru**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Spusťte kontejner Dockeru**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Tím se:
- Sestaví vícestupňový obraz Dockeru s Mavenem 3.9.16 a Eclipse Temurin 25
- Vytvoří optimalizovaný obraz kontejneru
- Zpřístupní služba na portu 8080
- Spustí služba MCP kalkulačky uvnitř kontejneru

Ke službě se dostanete na adrese `http://localhost:8080` po spuštění kontejneru.
`SERVER_ADDRESS` umožňuje přesměrování portu kontejneru; zveřejněný port hostitele
zůstává dostupný pouze přes zpětnou smyčku. Před nasazením mimo místní prostředí zkontrolujte seznamy povolených adres a autorizaci. Spuštění v kontejneru je oddělené od testů Mavenu.
Nasazení mimo místní prostředí. Spuštění v kontejneru je oddělené od testů Mavenu.

## Řešení problémů

### Běžné problémy s připojením k modelu

1. **Chyby ověřování**: Ověřte, že `AZURE_OPENAI_API_KEY` patří k prostředku
   určenému pomocí `AZURE_OPENAI_ENDPOINT`.
2. **Nasazení nebylo nalezeno**: Ověřte, že `AZURE_OPENAI_DEPLOYMENT` přesně odpovídá
   názvu nasazení v Microsoft Foundry.
3. **Omezení rychlosti požadavků**: Zkontrolujte kvótu nasazení a opakujte požadavek po uplynutí intervalu
   uvedeného službou.
4. **Připojení ke kalkulačce odmítnuto**: Ověřte, že server běží na portu
   8080. Klient LangChain4j používá `localhost`, zatímco server naslouchá na
   adrese zpětné smyčky IPv4 (`127.0.0.1`). Pokud se `localhost` na vašem počítači překládá na IPv6,
   před spuštěním klienta Mavenu nakonfigurujte Javu tak, aby upřednostňovala IPv4:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   V prostředí POSIX použijte
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` místo toho.

Další nápovědu najdete v dokumentaci
[LangChain4j](https://github.com/langchain4j/langchain4j) a v dokumentaci
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Ověřte své znalosti

Vyžaduje úspěšný místní test aktivní nasazení modelu? Ne. Testy Mavenu
používají místní testovací data; živá volání modelu vyžadují samostatné přihlašovací údaje a nasazení.

## Shrnutí

Kalkulačka zpřístupňuje aritmetické nástroje prostřednictvím místního přenosu Streamable HTTP. Offline
testy ověřují službu MCP nezávisle na volitelném klientovi modelu.

## Co dál

Pokračujte lekcí [První klient](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Podstawowa usługa kalkulatora MCP

> [!NOTE]
> Ta lekcja jest zgodna ze specyfikacją [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Użyj Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 i LangChain4j 1.24.1.
> Transport `MODERN` obsługuje niezależne żądania POST pod adresem `/mcp`.

Ta usługa udostępnia podstawowe operacje kalkulatora za pośrednictwem protokołu Model Context Protocol (MCP) przy użyciu Spring Boot z transportem Streamable HTTP WebFlux. To prosty przykład dla początkujących, którzy chcą poznać implementacje MCP.

Więcej informacji można znaleźć w dokumentacji referencyjnej [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) .

## Czego się nauczysz

Zbuduj lokalny serwer kalkulatora, odkryj jego narzędzia i odróżnij
test protokołu w trybie offline od klienta korzystającego z modelu.

## Wymagania wstępne

Zapoznaj się z [lekcją o pierwszym serwerze](../../../01-first-server/README.md) oraz
zainstaluj Java 25. Dołączony Maven Wrapper pobiera Maven w razie potrzeby.
Inspector wymaga Node.js 26.14.0; opcjonalny klient modelu wymaga również
wdrożenia Microsoft Foundry i danych uwierzytelniających.

## Omówienie

Usługa prezentuje:
- Obsługę transportu Streamable HTTP (`/mcp` punkt końcowy)
- Automatyczną rejestrację narzędzi za pomocą `@Tool` adnotacji Spring AI
- Podstawowe funkcje kalkulatora:
  - Dodawanie, odejmowanie, mnożenie i dzielenie
  - Potęgowanie i pierwiastek kwadratowy
  - Modulo (reszta) oraz wartość bezwzględna
  - Funkcję pomocy zawierającą opisy operacji

## Korzystanie z usługi

Usługa udostępnia następujące punkty końcowe API za pośrednictwem protokołu MCP:

- `add(a, b)`: Dodaje do siebie dwie liczby
- `subtract(a, b)`: Odejmowanie drugiej liczby od pierwszej
- `multiply(a, b)`: Mnożenie dwóch liczb
- `divide(a, b)`: Dzielenie pierwszej liczby przez drugą (z kontrolą dzielenia przez zero)
- `power(base, exponent)`: Obliczanie potęgi liczby
- `squareRoot(number)`: Obliczanie pierwiastka kwadratowego (z kontrolą liczb ujemnych)
- `modulus(a, b)`: Obliczanie reszty z dzielenia
- `absolute(number)`: Obliczanie wartości bezwzględnej
- `help()`: Pobieranie informacji o dostępnych operacjach

## Klient testowy

Dołączono prostego klienta testowego w pakiecie `com.microsoft.mcp.sample.client` . Klasa `SDKClient` prezentuje dostępne operacje usługi kalkulatora.

## Korzystanie z klienta LangChain4j

Projekt zawiera przykładowego klienta LangChain4j w pliku
`com.microsoft.mcp.sample.client.LangChain4jClient` , który pokazuje, jak
zintegrować usługę kalkulatora z modelem Microsoft Foundry.

### Wymagania wstępne

1. Utwórz zasób Microsoft Foundry i wdróż aktywny model, na przykład
   `gpt-5.1`.
2. Ustaw punkt końcowy modelu, klucz API i nazwę wdrożenia:

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   W programie PowerShell użyj polecenia:

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Sprawdź
   [harmonogram wycofywania modeli Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   przed wyborem wdrożenia.
4. Upewnij się, że serwer kalkulatora działa pod adresem `localhost:8080`.

### Uruchamianie klienta LangChain4j

Ten przykład pokazuje:
- Łączenie się z serwerem kalkulatora MCP za pośrednictwem transportu Streamable HTTP (`http://localhost:8080/mcp`)
- Używanie LangChain4j do tworzenia chatbota wykorzystującego operacje kalkulatora
- Integrację z wdrożonym modelem Microsoft Foundry

Klient wysyła następujące przykładowe zapytania, aby zademonstrować działanie:
1. Obliczanie sumy dwóch liczb
2. Obliczanie pierwiastka kwadratowego z liczby
3. Pobieranie informacji pomocy o dostępnych operacjach kalkulatora

Gdy serwer działa, otwórz drugi terminal w tym katalogu projektu i
uruchom klienta. Klient znajduje się w źródłach testowych, więc potrzebuje
ścieżki klas testowych:

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

W programie PowerShell użyj polecenia:

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Sprawdź dane wyjściowe konsoli, aby zobaczyć, jak model korzysta z narzędzi kalkulatora.
Odpowiedzi zależą od wdrożonego modelu. Klient rejestruje żądania i
odpowiedzi, dlatego nie udostępniaj dzienników zawierających poufne informacje.

### Konfiguracja modelu Microsoft Foundry

Klient LangChain4j korzysta z punktu końcowego zgodnego z Azure OpenAI v1, udostępnianego przez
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

`AZURE_OPENAI_DEPLOYMENT` musi być zgodna z nazwą przypisaną podczas wdrażania modelu,
która może różnić się od nazwy modelu bazowego.

## Zależności

Projekt wymaga następujących kluczowych zależności:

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

Serwer przełącza się na transport Streamable HTTP w `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Budowanie projektu

Zbuduj projekt za pomocą Maven:
```bash
./mvnw clean verify
```

W systemie Windows uruchom `.\mvnw.cmd clean verify`. Testy uruchamiają losowy port
loopback i używają MCP Java SDK 2.2.0 oraz LangChain4j 1.24.1 do wykrywania i wywoływania
wszystkich narzędzi kalkulatora.
Dane uwierzytelniające do chmury nie są potrzebne. Rzeczywiste wywołania Microsoft Foundry to
oddzielny krok wymagający danych uwierzytelniających.

Serwer nasłuchuje na adresie `127.0.0.1` i weryfikuje nagłówki Host oraz Origin względem list dozwolonych adresów loopback. Każde żądanie zawiera własną wersję i zestaw możliwości.
Każde żądanie zawiera własną wersję i zestaw możliwości.

## Uruchamianie serwera

### Użyj Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Użyj MCP Inspector

MCP Inspector to przydatne narzędzie do interakcji z usługami MCP. Aby użyć go z tą usługą kalkulatora:

1. **Zainstaluj i uruchom MCP Inspector** w nowym oknie terminala:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otwórz interfejs WWW** klikając adres URL wyświetlony przez aplikację (zazwyczaj http://localhost:6274)

3. **Skonfiguruj połączenie**:
   - Ustaw typ transportu na „Streamable HTTP”
   - Ustaw URL na punkt końcowy MCP działającego serwera: `http://127.0.0.1:8080/mcp`
   - Kliknij „Connect”

4. **Użyj narzędzi**:
   - Kliknij „List Tools”, aby wyświetlić dostępne operacje kalkulatora
   - Wybierz narzędzie i kliknij „Run Tool”, aby wykonać operację

Poniższy historyczny zrzut ekranu z Inspector v0.10.2 przedstawia wyłącznie `divide`
wynik. Jego transport SSE i adres URL `/sse` nie są zgodne z obecnymi ustawieniami powyżej.

![Starsza wersja Inspector pokazująca dzielenie 1 przez 2 z poprawnym wynikiem 0,50.](../../../../../../translated_images/pl/tool.c75a0b2380efcf1a.webp)

Aby przeprowadzić deterministyczny test CLI z użyciem bieżącego protokołu, jawnie podaj jego wersję:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

Narzędzie zwraca `5.00 + 3.00 = 8.00`. W przeciwnym razie doraźnie skonfigurowane cele Inspector
domyślnie używają starszej wersji protokołu.

### Używanie Dockera

Projekt zawiera plik Dockerfile do wdrażania w kontenerze:

1. **Zbuduj obraz Dockera**:
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Uruchom kontener Dockera**:
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Spowoduje to:
- Zbudowanie wieloetapowego obrazu Dockera z Maven 3.9.16 i Eclipse Temurin 25
- Utworzenie zoptymalizowanego obrazu kontenera
- Udostępnienie usługi na porcie 8080
- Uruchomienie usługi kalkulatora MCP w kontenerze

Dostęp do usługi można uzyskać pod adresem `http://localhost:8080` po uruchomieniu kontenera.
`SERVER_ADDRESS` umożliwia przekierowanie portu kontenera; opublikowany port hosta
pozostaje dostępny wyłącznie przez loopback. Przed wdrożeniem poza komputerem lokalnym sprawdź listy dozwolonych adresów i autoryzację.
Uruchamianie w kontenerze jest odrębne od testów Maven.

## Rozwiązywanie problemów

### Typowe problemy z połączeniem z modelem

1. **Błędy uwierzytelniania**: Sprawdź, czy `AZURE_OPENAI_API_KEY` należy do zasobu
   wskazanego przez `AZURE_OPENAI_ENDPOINT`.
2. **Nie znaleziono wdrożenia**: Sprawdź, czy `AZURE_OPENAI_DEPLOYMENT` dokładnie odpowiada
   nazwie wdrożenia w Microsoft Foundry.
3. **Ograniczanie liczby żądań**: Sprawdź limit przydziału wdrożenia i ponów próbę po upływie czasu
   podanego przez usługę.
4. **Odmowa połączenia z kalkulatorem**: Upewnij się, że serwer działa na porcie
   8080. Klient LangChain4j korzysta z `localhost`, natomiast serwer nasłuchuje na
   adresie IPv4 loopback (`127.0.0.1`). Jeśli `localhost` na Twoim komputerze jest rozpoznawany jako IPv6,
   skonfiguruj Javę tak, aby preferowała IPv4, zanim uruchomisz klienta Maven:

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   W powłoce POSIX użyj
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` zamiast tego.

Więcej informacji znajdziesz w dokumentacji
[LangChain4j](https://github.com/langchain4j/langchain4j) oraz w dokumentacji
[Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Sprawdź, czy wszystko rozumiesz

Czy poprawne przejście testu lokalnego wymaga aktywnego wdrożenia modelu? Nie. Testy Maven
korzystają z lokalnych atrap; wywołania modelu na żywo wymagają osobnych danych uwierzytelniających i wdrożenia.

## Podsumowanie

Kalkulator udostępnia narzędzia arytmetyczne przez lokalny transport Streamable HTTP. Testy
offline sprawdzają usługę MCP niezależnie od opcjonalnego klienta modelu.

## Co dalej

Przejdź dalej do [pierwszego klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
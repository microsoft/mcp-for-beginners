# Podstawowa usługa MCP kalkulatora

> [!NOTE]
> Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Wykorzystuje Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 i Java 25 LTS.
> Transport `MODERN` obsługuje niezależne żądania POST pod adresem `/mcp`.

Ta usługa udostępnia podstawowe operacje kalkulatora za pośrednictwem Model Context Protocol (MCP) przy użyciu Spring Boot i transportu WebFlux Streamable HTTP. To prosty przykład dla początkujących poznających implementacje MCP.

## Czego się nauczysz

Zbuduj lokalny serwer HTTP i odkrywaj narzędzia kalkulatora lub je wywołuj.

Więcej informacji znajdziesz w [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html) dokumentacji referencyjnej.


## Korzystanie z usługi

Usługa udostępnia za pośrednictwem protokołu MCP następujące narzędzia:

- `add(a, b)`: Dodaj do siebie dwie liczby
- `subtract(a, b)`: Odejmij drugą liczbę od pierwszej
- `multiply(a, b)`: Pomnóż dwie liczby
- `divide(a, b)`: Podziel pierwszą liczbę przez drugą (z kontrolą dzielenia przez zero)
- `power(base, exponent)`: Oblicz potęgę liczby
- `squareRoot(number)`: Oblicz pierwiastek kwadratowy (z kontrolą liczb ujemnych)
- `modulus(a, b)`: Oblicz resztę z dzielenia
- `absolute(number)`: Oblicz wartość bezwzględną
- `help()`: Wyświetl dostępne operacje kalkulatora

## Wymagania wstępne

- Java 25 LTS (JDK), na przykład [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Dołączony Maven wrapper pobiera Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) do `npx`, aby przetestować serwer
  za pomocą MCP Inspector.

Uruchom poniższe polecenia z tego katalogu.

## Zależności

Projekt wymaga następujących kluczowych zależności:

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

Transport jest wybierany w `src/main/resources/application.properties`:

```properties
spring.ai.mcp.server.protocol=MODERN
```

Serwer nasłuchuje pod adresem `127.0.0.1`. Walidator nagłówków SDK dopuszcza wyłącznie wartości Host i Origin
z adresu pętli zwrotnej. Nie wymaga sesji ani uzgadniania
inicjalizacji: każde żądanie zawiera wersję i możliwości.
Ten lokalny przykład nie uwierzytelnia wywołujących; nie udostępniaj go publicznie.

## Budowanie projektu

Zbuduj projekt za pomocą Maven wrappera:

```bash
./mvnw clean verify
```

W systemie Windows użyj `.\mvnw.cmd clean verify`. Testy uruchamiają serwer na losowym porcie lokalnym,
używają oficjalnego klienta SDK do wyszukania i wywołania wszystkich dziewięciu narzędzi oraz sprawdzają
typy wyników na poziomie protokołu, zasady buforowania, niezgodność wersji i odrzucanie żądań z Origin.

## Uruchamianie serwera

### Użyj Javy

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Serwer nasłuchuje na `127.0.0.1:8080`. Pozostaw go uruchomionego podczas testowania,
ponieważ Inspector łączy się z nim przez HTTP. Sprawdź go za pomocą
`curl http://127.0.0.1:8080/health`; odpowiedź zawiera `"status":"UP"`.

### Korzystanie z MCP Inspector

MCP Inspector to przydatne narzędzie do interakcji z usługami MCP. Aby użyć go z tą usługą kalkulatora:

1. **Zainstaluj i uruchom MCP Inspector** w nowym oknie terminala:
   ```bash
   npx @modelcontextprotocol/inspector@2.18.0
   ```

2. **Otwórz interfejs webowy** klikając adres URL wyświetlony przez aplikację (zazwyczaj http://localhost:6274)

3. **Skonfiguruj połączenie**:
   - Ustaw typ transportu na „Streamable HTTP”
   - Ustaw URL działającego punktu końcowego MCP serwera:
     `http://127.0.0.1:8080/mcp`
   - Kliknij „Connect”

4. **Użyj narzędzi**:
   - Kliknij „List Tools”, aby zobaczyć dostępne operacje kalkulatora
   - Wybierz narzędzie i kliknij „Run Tool”, aby wykonać operację

Ten zrzut ekranu z historycznej wersji Inspector 0.10.2 ilustruje wywołanie narzędzia. Pokazuje
przestarzały transport HTTP+SSE, a nie aktualne ustawienia połączenia przedstawione powyżej.

![Wcześniejsza wersja Inspector pokazująca dane wejściowe dzielenia i pomyślny wynik 0.50.](../../../../../../translated_images/pl/tool.40e180a7b0d0fe20.webp)

### Korzystanie z MCP Inspector w trybie CLI

Gdy serwer jest uruchomiony, możesz go również przetestować z wiersza poleceń:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Tekst `add` wyniku to `5.00 + 3.00 = 8.00`. Pozostałe pola w danych wyjściowych
Inspector mogą się różnić.

Podaj `--protocol-era modern` jawnie: cele Inspector określane doraźnie w przeciwnym razie
domyślnie korzystają ze starszej wersji protokołu. Inspector normalizuje dane wyjściowe CLI;
surowa odpowiedź serwera zawiera również `resultType: "complete"`, co sprawdzają
automatyczne testy protokołu.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer działa na porcie 8080.
Jeśli przypiętego pakietu Inspector nie ma w Twoim rejestrze npm, skorzystaj z
[instrukcji budowania ze źródeł](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
jako alternatywy dostępnej wyłącznie z wiersza poleceń.

## Sprawdź swoją wiedzę

Dlaczego podczas korzystania z Inspector należy pozostawić serwer Java uruchomiony? Inspector łączy się z
istniejącym punktem końcowym HTTP serwera, zamiast uruchamiać serwer.

## Podsumowanie

Lokalny serwer udostępnia narzędzia kalkulatora przez Streamable HTTP.

## Co dalej

Przejdź do [swojego pierwszego klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
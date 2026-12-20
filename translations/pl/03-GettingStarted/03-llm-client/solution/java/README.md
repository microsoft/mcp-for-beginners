# Klient LLM Calculator

> [!NOTE]
> Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Używa LangChain4j 1.24.1 i Spring Boot 4.1.2. Klient jawnie wybiera
> `2026-07-28`, więc nigdy po cichu nie przełącza się na starszy mechanizm uzgadniania.
> Uruchom serwer z rozdziału 1, korzystający ze Spring AI 2.1.0 i `MODERN` transportu.

Aplikacja Java demonstrująca, jak używać LangChain4j do łączenia się z usługą kalkulatora MCP ((Model Context Protocol)) za pośrednictwem zgodnego z OpenAI API MiniMax.
LLM to duży model językowy. Definicja narzędzia informuje model, jakie
operacje są dostępne i jakie argumenty przyjmują.

## Czego się nauczysz

Podłącz model do serwera kalkulatora i sprawdź jego odpowiedzi.

## Wymagania wstępne

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (lub dołączony wrapper Maven)
- Klucz API MiniMax
- Serwer [kalkulatora](../../../01-first-server/solution/java/README.md)
  działający pod adresem `http://127.0.0.1:8080/mcp`

Uruchamiaj polecenia z tego katalogu. Żądania do dostawcy mogą wiązać się z opłatami.
Przykładowe prompty i definicje narzędzi są wysyłane do MiniMax; jeśli je zmienisz, używaj
niewrażliwych danych przykładowych.

Przy każdym wywołaniu narzędzia zaproponowanym przez model sprawdź wyświetloną nazwę i argumenty.
Wpisz `y` aby zatwierdzić wywołanie; każda inna odpowiedź lub uruchomienie bez interaktywnej
konsoli spowoduje odrzucenie wywołania. Zatwierdzenie nie gwarantuje, że narzędzie jest bezpieczne.

## Uzyskiwanie klucza API

Ta aplikacja korzysta ze zgodnego z OpenAI API MiniMax. Wykonaj poniższe kroki, aby uzyskać klucz i punkt końcowy:

### 1. Wybierz punkt końcowy
1. Użyj `https://api.minimax.io/v1` dla globalnego punktu końcowego
2. Użyj `https://api.minimaxi.com/v1` dla punktu końcowego w Chinach

### 2. Utwórz klucz API
1. Utwórz klucz API MiniMax na swoim koncie MiniMax
2. Przechowuj klucz w bezpiecznym miejscu

### 3. Ustaw zmienne środowiskowe

#### W systemie Windows (Wiersz polecenia):
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### W systemie Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### W systemie macOS/Linux:
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Konfiguracja i instalacja

1. **Sklonuj repozytorium lub przejdź do katalogu projektu**

2. **Zainstaluj zależności**:
   ```cmd
   mvnw clean install
   ```
   W systemie macOS/Linux:
   ```bash
   ./mvnw clean install
   ```
   Lub, jeśli masz globalnie zainstalowany Maven:
   ```cmd
   mvn clean install
   ```

3. **Skonfiguruj zmienne środowiskowe** (zobacz sekcję „Uzyskiwanie klucza API” powyżej)

4. **Uruchom usługę kalkulatora MCP**:
   Uruchom połączony serwer kalkulatora przed klientem. Jego punkt końcowy
   korzystający z transportu Streamable HTTP to `http://127.0.0.1:8080/mcp`.

## Uruchamianie aplikacji

W systemie Windows:

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

W systemie macOS/Linux:

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Działanie aplikacji

Aplikacja demonstruje trzy główne interakcje z usługą kalkulatora:

1. **Dodawanie**: Oblicza sumę 24.5 i 17.3
2. **Pierwiastek kwadratowy**: Oblicza pierwiastek kwadratowy z 144
3. **Pomoc**: Wyświetla dostępne funkcje kalkulatora

## Oczekiwany wynik

Po pomyślnym uruchomieniu powinny pojawić się wyniki podobne do poniższych:
Sformułowania modelu i wybór narzędzi mogą się różnić.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Rozwiązywanie problemów

### Typowe problemy

1. **"OPENAI_API_KEY nie jest ustawiona"**
   - Ustaw `OPENAI_API_KEY` w tym samym terminalu, w którym uruchamiasz aplikację.
   - Jeśli otworzysz nowy terminal, ustaw ją ponownie przed uruchomieniem aplikacji.

2. **Odmowa połączenia z `127.0.0.1:8080`**
   - Upewnij się, że usługa kalkulatora MCP działa na porcie 8080
   - Sprawdź, czy inna usługa nie korzysta z portu 8080

3. **"Uwierzytelnianie nie powiodło się"**
   - Sprawdź, czy klucz API jest prawidłowy
   - Sprawdź, czy `OPENAI_BASE_URL` odpowiada punktowi końcowemu, którego chcesz użyć

4. **Błędy kompilacji Maven**
   - Upewnij się, że używasz Java 25 LTS: `java -version`
   - Spróbuj wyczyścić kompilację: `mvnw clean`

### Debugowanie

Aby włączyć rejestrowanie debugowania, dodaj poniższy argument JVM podczas uruchamiania:
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Dzienniki mogą zawierać dane żądań; używaj niewrażliwych danych przykładowych i sprawdź je
przed udostępnieniem.

## Konfiguracja

Aplikacja jest skonfigurowana tak, aby:

- domyślnie używać `MiniMax-M3.1-Flash` ; ustaw `MINIMAX_MODEL_ID=MiniMax-M3` dla
  innego aktualnego modelu
- Zachować jawnie skonfigurowane starsze lub niestandardowe `MINIMAX_MODEL_ID` wartości;
  dostępność zależy od punktu końcowego
- Połączyć się z `OPENAI_BASE_URL` gdy jest ustawiony; w przeciwnym razie użyć `https://api.minimaxi.com/v1` gdy `MINIMAX_REGION=cn_zh`, albo `https://api.minimax.io/v1` domyślnie
- Połączyć się z usługą MCP pod adresem `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Używać 60-sekundowego limitu czasu dla żądań

## Zależności

Najważniejsze zależności użyte w tym projekcie:
- **LangChain4j**: Do integracji AI i zarządzania narzędziami
- **LangChain4j MCP**: Do obsługi Model Context Protocol
- **LangChain4j OpenAI official**: Do integracji ze zgodnym z OpenAI API MiniMax
- **Spring Boot**: Do obsługi frameworka aplikacji i wstrzykiwania zależności

## Testowanie bez poświadczeń dostawcy usług w chmurze

Uruchom `mvn clean verify` aby wykonać testy żądań do modelu z użyciem lokalnych atrap,
a także test atrapy MCP zgodnej z aktualnym protokołem, który sprawdza fabrykę
klienta używaną w środowisku produkcyjnym. Nie są wysyłane żadne żądania do MiniMax ani Azure. Wywołania modelu na żywo wymagają własnych
poświadczeń i nie są weryfikowane przez zestaw testów offline.

## Licencja

Informacje o licencji znajdują się w [licencji](../../../../../../LICENSE) repozytorium.

## Sprawdź swoją wiedzę

Czy test offline dowodzi, że poświadczenia dostawcy działają? Nie. Wywołania na żywo
wymagają własnych poświadczeń i dostępnego wdrożenia.

## Podsumowanie

Klient łączy model z narzędziami kalkulatora udostępnianymi przez serwer MCP.

## Co dalej

Przejdź do [korzystania z serwera w VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
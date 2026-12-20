# Strumieniowanie postępów obliczeń MCP przez HTTP

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom serwer i klienta Java, które strumieniują postęp obliczeń przez HTTP.

## Wymagania wstępne

Użyj Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 i MCP Java SDK 2.2.0.
Najpierw zapoznaj się z [lekcją Streamable HTTP](../../README.md) .

## Czego się nauczysz

- Udostępniać działania arytmetyczne jako rzeczywiste narzędzie MCP przez Streamable HTTP.
- Wysyłać powiadomienia o postępie przed zakończeniem obliczeń.
- Odbierać strumieniowane postępy i wynik końcowy przy użyciu oficjalnego SDK.
- Zwracać jawne błędy narzędzia dla nieprawidłowych operacji.

**Uwaga dotycząca starszej wersji:** Wcześniejsza demonstracja ad hoc `GET /calculate` demonstracja SSE została
zastąpiona przez `POST /mcp`.
SSE nadal oprawia strumieniowaną odpowiedź POST; nie jest osobnym starszym transportem ani wznawialnym połączeniem GET.

## Konfiguracja

W katalogu `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Serwer nasłuchuje na `127.0.0.1:8080` i zezwala wyłącznie na nagłówki Host i Origin wskazujące interfejs loopback
. Nie wymaga sesji ani uzgadniania inicjalizacji.
Ten lokalny przykład nie ma uwierzytelniania; nie udostępniaj go publicznie.

W drugim terminalu, w katalogu `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

W systemach macOS i Linux użyj `/` w ścieżkach do plików JAR.

## Jak działa strumieniowanie

`CalculatorController.calculate` jest `@McpTool` metodą. Jej
`McpSyncNotifier` emituje powiadomienia o postępie przed zwróceniem przez narzędzie
`notifier.progress` końcowego wyniku MCP. SDK obsługuje ramkowanie HTTP i metadane żądania.
Końcowego wyniku MCP. SDK obsługuje ramkowanie HTTP i metadane żądania.

Klient wykrywa serwer i wywołuje:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Zobaczysz `Calculating: 7.0 mul 5.0`, `Calculation complete`, a także końcowy
wynik narzędzia zawierający `35.0`. Każdy wynik zawiera `resultType`.

## Operacje i błędy

Narzędzie `calculate` wymaga wartości numerycznej `a`, numerycznej `b`oraz `op` jako ciąg znaków:
`add`, `sub`, `mul`, lub `div`. Dzielenie przez zero i nieznane operacje powodują
błędy narzędzia zamiast pomyślnego `NaN`.

## Testy

`mvn clean verify` w serwerze uruchamia losowy lokalny port i wykonuje klienta
korzystającego z oficjalnego SDK. Sprawdza wykrywanie, listę narzędzi, wszystkie cztery operacje,
uporządkowane zdarzenia postępu, przypadki błędów i puste listy zasobów/i promptów.
Nie są potrzebne dane logowania ani usługi zewnętrzne.

Gdy serwer działa, sprawdź narzędzie z wiersza poleceń:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Jawne wskazanie wersji protokołu pozwala uniknąć starszej wartości domyślnej Inspectora dla ad hoc
celów. Końcowa zawartość narzędzia to `35.0`.

Klient używa `127.0.0.1:8080` jako stałego punktu końcowego. Jeśli port 8080 jest
zajęty, zatrzymaj inną usługę, jeśli należy do ciebie, a następnie uruchom serwer. Zatrzymaj
aplikacje za pomocą Ctrl+C w terminalach, w których zostały uruchomione.

## Rozwiązywanie problemów

Jeśli klient nie może się połączyć, sprawdź, czy serwer działa na
`127.0.0.1:8080`. Jeśli polecenia Maven nie są dostępne, zainstaluj Maven 3.9.16 i
sprawdź, czy znajduje się w ścieżce.

## Sprawdź swoją wiedzę

Kiedy klient otrzymuje powiadomienia o postępie? W trakcie żądania,
przed końcowym wynikiem narzędzia.

## Podsumowanie

Serwer strumieniuje powiadomienia o postępie przed zwróceniem wyniku narzędzia.

## Co dalej

Kontynuuj, korzystając z [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
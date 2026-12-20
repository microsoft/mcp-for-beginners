# Podstawowa usługa kalkulatora MCP

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) i oficjalnym# SDK 2.4.1.

Ta usługa udostępnia podstawowe operacje kalkulatora za pośrednictwem Model Context Protocol (MCP). Została zaprojektowana jako prosty przykład dla początkujących, którzy poznają implementacje MCP.

Więcej informacji znajdziesz w [SDK# C](https://github.com/modelcontextprotocol/csharp-sdk)

## Czego się nauczysz

Połącz hosta z lokalnym kalkulatorem i sprawdź wynik działania narzędzia.

## Wymagania wstępne i testy automatyczne

Użyj [SDK .NET 10 w wersji 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowiska uruchomieniowego w wersji 10.0.15). W przypadku pełnej kopii repozytorium postępuj zgodnie z instrukcjami dotyczącymi testowania [aplikacji .NET](../../tests/dotnet/README.md) aby skompilować przykład i uruchomić testy jednostkowe operacji arytmetycznych oraz rygorystyczny `2026-07-28` test dymny stdio.
Zapoznaj się z [lekcją o pierwszym serwerze](../../01-first-server/README.md).

SDK obsługuje wykrywanie, metadane poszczególnych żądań i opakowania wyników. Test dymny wywołuje każde narzędzie i sprawdza, czy dzielenie przez zero zwraca błąd narzędzia.

## Funkcje

Ta usługa kalkulatora oferuje następujące możliwości:

1. **Podstawowe działania arytmetyczne**:
   - Dodawanie dwóch liczb
   - Odejmowanie jednej liczby od drugiej
   - Mnożenie dwóch liczb
   - Dzielenie jednej liczby przez drugą (z kontrolą dzielenia przez zero)

## Konfiguracja

W przypadku nowej sesji Copilot postępuj zgodnie z instrukcjami z [lekcji VS Code](../../04-vscode/README.md)
aby dodać serwer **Command (stdio)** . Użyj `dotnet run --project` a następnie
bezwzględnej ścieżki do `03-GettingStarted/samples/csharp/src/calculator.csproj`
w swojej kopii repozytorium. Jeśli ścieżka zawiera spacje, ujmij ją w cudzysłów.

Poniższa konfiguracja zarządzana przez edytor jest przeznaczona dla przestarzałego środowiska
Local. Jego promptu wejściowego nie można przekazać do Copilot. Przed ponownym użyciem zapoznaj się z
[dokumentacją konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
.

1. **Konfigurowanie starszego serwera MCP**:
   - Otwórz obszar roboczy w VS Code.
   - Utwórz `.vscode/mcp.json` plik w folderze obszaru roboczego, aby skonfigurować serwery MCP. Przykładowa konfiguracja:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Pojawi się prośba o podanie katalogu głównego repozytorium GitHub, który można pobrać za pomocą polecenia `git rev-parse --show-toplevel`.

## Korzystanie z usługi

Usługa udostępnia za pośrednictwem protokołu MCP następujące punkty końcowe API:

- `add(numberA, numberB)`: Dodaj do siebie dwie liczby
- `subtract(numberA, numberB)`: Odejmij drugą liczbę od pierwszej
- `multiply(numberA, numberB)`: Pomnóż dwie liczby
- `divide(numberA, numberB)`: Podziel pierwszą liczbę przez drugą (z kontrolą dzielenia przez zero)
- `is_prime(number)`: Sprawdź, czy liczba jest pierwsza

## Testowanie za pomocą Copilot Chat w VS Code

1. Wypróbuj wysłanie żądania do usługi za pomocą protokołu MCP. Możesz na przykład poprosić:
   - „Dodaj 5 i 3”
   - „Odejmij 10 od 4”
   - „Pomnóż 6 i 7”
   - „Podziel 8 przez 2”
   - „Czy 37854 jest liczbą pierwszą?”
2. Wybierz w Copilot narzędzia skonfigurowanego serwera kalkulatora. Sprawdź
   szczegóły wywołania narzędzia i wynik, aby potwierdzić, że narzędzie zostało uruchomione.


## Wersja kontenerowa

Poprzednie rozwiązanie sprawdza się doskonale, gdy masz zainstalowane SDK .NET i wszystkie zależności są dostępne. Jeśli jednak chcesz udostępnić rozwiązanie innym lub uruchomić je w innym środowisku, możesz skorzystać z wersji kontenerowej.

1. Uruchom Docker i upewnij się, że działa.
1. W terminalu przejdź do folderu `03-GettingStarted\samples\csharp\src` 
1. Aby utworzyć lokalny obraz Docker dla usługi kalkulatora, uruchom:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Opublikowanie obrazu jest opcjonalne i wymaga rejestru oraz odpowiednich uprawnień.
Lokalny przykład nie wymaga przesyłania obrazu.

## Korzystanie z wersji Docker z konfiguracją starszego typu

Poniższy `servers` i `envFile` przykład jest zarządzany przez edytor i nie stanowi
natywnej konfiguracji Copilot. W przypadku nowej sesji Copilot dodaj polecenie
`docker run --rm -i mcp-calculator` za pomocą **MCP: Add Server** zamiast tego.

1. W pliku `.vscode/mcp.json` zastąp konfigurację serwera poniższą:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Flaga `--rm` usuwa kontener po jego zatrzymaniu, a flaga `-i` pozostawia
   otwarte standardowe wejście dla komunikatów MCP. Ostatni argument to lokalny obraz.

## Testowanie wersji Docker

W starszej konfiguracji zarządzanej przez edytor uruchom serwer za pomocą jego
**Start** . W sesji Copilot użyj zamiast tego skonfigurowanego polecenia.
Następnie poproś kalkulator o wykonanie działania i sprawdź wynik narzędzia.

## Rozwiązywanie problemów

Jeśli serwer się nie uruchamia, sprawdź ścieżkę do projektu i wybrane SDK .NET.
W przypadku opcji kontenerowej sprawdź, czy Docker działa i czy lokalny obraz
został pomyślnie utworzony.

## Sprawdź swoją wiedzę

Dlaczego polecenie Docker używa `-i`? Dzięki temu standardowe wejście pozostaje otwarte dla
komunikatów MCP.

## Podsumowanie

Lokalny kalkulator udostępnia za pośrednictwem stdio narzędzia do działań arytmetycznych i sprawdzania liczb pierwszych.

## Co dalej

Przejdź do [lekcji o pierwszym kliencie](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
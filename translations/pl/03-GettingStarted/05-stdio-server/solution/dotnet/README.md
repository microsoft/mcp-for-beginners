# Serwer MCP stdio — rozwiązanie .NET

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) z oficjalnym C# SDK 2.4.1.

## Omówienie

To rozwiązanie komunikuje się za pośrednictwem standardowego wejścia i wyjścia, zamiast uruchamiać nasłuchiwanie HTTP. SDK obsługuje wykrywanie, metadane wersji i możliwości dla każdego żądania oraz `resultType` pola.

## Czego się nauczysz

Uruchom serwer stdio i sprawdź jego cztery narzędzia.

## Wymagania wstępne

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowisko wykonawcze 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) dla Inspector 2.18.0
- Podstawowa znajomość wstrzykiwania zależności w .NET
- Zapoznaj się z [lekcją o stdio](../../README.md).

## Instrukcje konfiguracji

Uruchom te polecenia z tego katalogu.

### Krok 1: Przywróć zależności

```bash
dotnet restore
```

### Krok 2: Zbuduj projekt

```bash
dotnet build
```

## Uruchamianie serwera

Serwer stdio działa inaczej niż poprzedni serwer oparty na HTTP. Zamiast uruchamiać serwer WWW, komunikuje się przez stdin/stdout:

```bash
dotnet run
```

**Ważne**: Serwer będzie wyglądał na zawieszony — to normalne! Czeka na komunikaty JSON-RPC ze stdin.
Serwer zapisuje podane nazwy i liczby do stderr. Używaj niesensytywnych
przykładów i sprawdzaj dzienniki przed ich udostępnieniem.

## Testowanie serwera

W przypadku testów automatycznych postępuj zgodnie z [instrukcjami testowania .NET](../../../tests/dotnet/README.md) z pełnego klonu repozytorium. Ustalają one wersję protokołu `2026-07-28` i sprawdzają wykrywanie oraz działanie wszystkich czterech narzędzi.

### Metoda 1: Użycie MCP Inspector (Zalecane)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Ta metoda pozwoli:
1. Uruchomić serwer jako podproces
2. Otworzyć interfejs internetowy do testowania
3. Interaktywnie testować wszystkie narzędzia serwera

### Metoda 2: Bezpośrednie testowanie z wiersza poleceń

Wyświetl listę narzędzi bez otwierania interaktywnego interfejsu:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Jeśli rejestr npm nie zawiera przypiętej wersji Inspector,
[instrukcje testowania .NET](../../../tests/dotnet/README.md) wyjaśniają, jak
zbudować go ze źródeł. Zachowaj `--protocol-era modern` aby uniknąć przestarzałej
wartości domyślnej CLI.

### Dostępne narzędzia

Serwer udostępnia następujące narzędzia:

- **add_numbers(a, b)**: Dodaje do siebie dwie liczby
- **multiply_numbers(a, b)**: Mnoży dwie liczby
- **get_greeting(name)**: Tworzy spersonalizowane powitanie
- **get_server_info()**: Pobiera informacje o serwerze

Metody C# nazywają się `AddNumbers`, `MultiplyNumbers`, i tak dalej; MCP C# SDK udostępnia je w snake_case, więc używaj tych nazw podczas wywoływania narzędzi.

### Testowanie z Claude Desktop

Aby używać tego serwera z Claude Desktop, dodaj tę konfigurację do `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Najpierw zbuduj projekt i użyj bezwzględnej ścieżki do skompilowanego pliku DLL, ponieważ Claude
Desktop nie uruchamia serwera z tego folderu. Dzięki temu dane wyjściowe kompilacji
nie trafią do strumienia protokołu stdio.

## Struktura projektu

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Wybór transportu

Ta aplikacja konsolowa używa `Host.CreateApplicationBuilder()` oraz `WithStdioServerTransport()`. W przypadku usługi sieciowej użyj osobnego przykładu [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), który korzysta z ASP.NET Core i `app.MapMcp()`.

**Uwaga dotycząca starszego rozwiązania:** HTTP+SSE jest przestarzały. Streamable HTTP jest nadal obsługiwany; nie jest tym samym transportem co przestarzałe podejście HTTP+SSE.

## Funkcje programistyczne

- **Wstrzykiwanie zależności**: Pełna obsługa DI dla usług i rejestrowania
- **Rejestrowanie strukturalne**: Prawidłowe rejestrowanie do stderr z użyciem `ILogger<T>`
- **Atrybuty narzędzi**: Przejrzysta definicja narzędzi z użyciem `[McpServerTool]` atrybutów
- **Obsługa asynchroniczna**: Wszystkie narzędzia obsługują operacje asynchroniczne
- **Obsługa błędów**: Elegancka obsługa błędów i rejestrowanie

## Wskazówki dotyczące programowania

- Używaj `ILogger` do rejestrowania (nigdy nie zapisuj bezpośrednio do stdout)
- Zbuduj projekt za pomocą `dotnet build` przed testowaniem
- Testuj za pomocą Inspector, aby debugować wizualnie
- Wszystkie wpisy dziennika trafiają do stderr: `Program.cs` ustawia `LogToStandardErrorThreshold = LogLevel.Trace` w rejestratorze konsoli, którego domyślnym miejscem docelowym jest stdout
- Serwer obsługuje sygnały poprawnego zamknięcia

To rozwiązanie demonstruje transport stdio z użyciem .NET i aktualnej
specyfikacji MCP.

## Rozwiązywanie problemów

Jeśli Inspector nie może uruchomić serwera, sprawdź, czy `dotnet build` zakończyło się pomyślnie oraz czy
skompilowany plik DLL znajduje się we wskazanej wyżej ścieżce.

## Sprawdź swoją wiedzę

Dlaczego dzienniki serwera powinny trafiać do stderr? stdout przenosi komunikaty MCP do klienta.

## Podsumowanie

Serwer obsługuje wywołania narzędzi przez stdio bez otwierania portu HTTP.

## Co dalej

Przejdź dalej do [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
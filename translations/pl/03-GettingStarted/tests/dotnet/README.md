# Przetestuj lokalnie przykłady .NET

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Korzysta z oficjalnego C# SDK 2.4.1.

## Czego się nauczysz

Skorzystaj z tego opcjonalnego materiału pośredniego wraz z
[Testowaniem i debugowaniem](../../08-testing/README.md).
Jest to część szacowanego czasu 45–90 minut na tę lekcję, bez konfiguracji.
Zbudujesz przykłady, uruchomisz lokalny test obejmujący pięć serwerów i odróżnisz
wynik narzędzia od testu działającego modelu.

## Wymagania wstępne

Ukończ [pierwszy serwer .NET](../../01-first-server/solution/dotnet/README.md).
Aby odświeżyć wiedzę o klientach, narzędziach i transportach, zobacz
[Podstawowe pojęcia](../../../01-CoreConcepts/README.md).
Użyj pełnego klonu repozytorium, programu PowerShell 7 i
[.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(środowiska uruchomieniowego 10.0.15). Samo środowisko uruchomieniowe nie wystarczy do zbudowania przykładów.

Jeśli SDK nie znajduje się w `PATH`, ustaw `DOTNET_HOST_PATH` na jego `dotnet`
plik wykonywalny, a `DOTNET_ROOT` na jego katalog instalacyjny.

## Jak działa test

A *test dymny* sprawdza od początku do końca kilka podstawowych operacji. Ten test uruchamia
skompilowane zestawy Debug (pliki DLL), wykrywa funkcje każdego serwera i
wywołuje jego narzędzia. Lokalny zamiennik odpowiada na żądanie modelu; nie są potrzebne
poświadczenia do chmury.

## Budowanie i uruchamianie

### Krok 1: Zbuduj przykłady

W katalogu głównym repozytorium uruchom ten blok PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Krok 2: Uruchom test dymny

W tym samym terminalu uruchom:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Ostatnie dwa wiersze pomyślnego uruchomienia to:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Jeśli PowerShell nie może znaleźć SDK, uruchom `& $dotnet --list-sdks` i poszukaj
`10.0.404`. Jeśli brakuje pliku DLL, ponownie wykonaj krok 1 w katalogu głównym repozytorium:
program uruchamiający szuka `bin/Debug/net10.0`, a nie kompilacji Release.

## Co obejmują testy

Klient żąda `2026-07-28` bez przechodzenia na starszą wersję.
Używa `server/discover` do poznania możliwości każdego serwera, `tools/list`
do wyświetlenia listy jego narzędzi, a `tools/call` do wywołania każdego z nich. Testy sprawdzają również
typy wyników, informacje o pamięci podręcznej, powtarzalność kolejności i nieobsługiwany
błąd wersji (`-32022`). Żądania HTTP zawierają własne informacje o routingu;
nie wymagają starszego uzgadniania inicjalizacji ani nagłówka sesji.

Testy jednostkowe arytmetyki sprawdzają bezpośrednio kalkulator, w tym liczby pierwsze
i dzielenie przez zero. Podstawowy klient musi wypisać `Result: Sum 4`. W przypadku
klienta modelu zamiennik żąda wywołania `add`; bez interaktywnej zgody
klient odrzuca wywołanie, zanim wyśle je do serwera MCP.

Program uruchamiający kompiluje również właściwy `02-client/client_example_csharp.cs`
w tymczasowym projekcie i uruchamia go z rzeczywistym serwerem stdio.

Trzy kontrole kontraktowe ustalają zachowanie SDK, które może się zmienić przy aktualizacji wersji.
Każda uruchamia serwer i klienta w jednym procesie oraz odczytuje przesyłany przez sieć JSON:

- **Utrwalenie protokołu.** Klient z `McpClientOptions.ProtocolVersion` ustawionym na
  `2026-07-28` wysyła tę wersję w każdym żądaniu w polu `_meta`. W przypadku serwera
  obsługującego wyłącznie `2025-11-25`kończy się niepowodzeniem zamiast przejść na
  `initialize`.
- **Opcjonalne wyjście strukturalne.** A `null` element, którego wymaga schemat wyjściowy narzędzia,
  jest zapisywany jako `null`, a wynik skalarny `null` zostaje
  zaakceptowany. Schemat, który nie dopuszcza `null` go odrzuca.
- **Adnotowana zawartość.** Zawartość `annotations` (odbiorcy i priorytet) oraz
  odnośnika do zasobu `icons` przechodzą test round-trip. Nieznana rola odbiorcy jest odrzucana.

Kontrole wartości null i adnotacji kończą się niepowodzeniem w C# SDK 2.4.0, które pomijało
wymagane `null` elementy i zwracało `-32603` dla adnotowanej zawartości. Wersja
2.4.1 naprawia oba problemy.

Te serwery udostępniają narzędzia, a nie zasoby ani prompty. Zestaw testów nie
sprawdza wywołań działających usług chmurowych, Dockera, wdrażania, edytorów interaktywnych ani natywnego
kompilowania z wyprzedzeniem (tworzenia samodzielnego pliku wykonywalnego).
Nie są wymagane poświadczenia ani płatne usługi.

## Kontrole Inspector CLI

Aby samodzielnie sprawdzić pojedynczy wynik, użyj Node.js 26.14.0 LTS i
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Ten opcjonalny krok jest niezależny od testów SDK.

Przekaż `--protocol-era modern` do przetestowania protokołu z tej lekcji. Uruchom
skompilowany plik DLL zamiast `dotnet run` , aby dane wyjściowe kompilacji nie pojawiały się
w połączeniu. Jeśli rejestr nie zawiera przypiętej wersji Inspector,
użyj odpowiadającego jej wydania źródłowego, a nie starszej wersji.

Postępuj zgodnie z [przewodnikiem kompilowania Inspector ze źródeł](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
aż do sprawdzenia wersji. W tej sesji PowerShell `$inspector` zawiera
bezwzględną ścieżkę do zbudowanego pliku CLI. Wróć do katalogu głównego tego repozytorium,
a następnie wyświetl listę narzędzi pierwszego serwera i wywołaj `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Lista zawiera `add`; wywołanie zwraca tekst `Sum 6`. W przypadku HTTP najpierw uruchom przykład
HTTP i zastąp argumenty pliku wykonywalnego i DLL przez
`http://127.0.0.1:3001/mcp --transport http`. Użyj nazwy narzędzia `add_numbers`;
jego tekstem wynikowym jest `6`. Dane wyjściowe JSON CLI opakowują dane narzędzia w `result`.
Te polecenia nie sprawdzają interaktywnego interfejsu Inspector.

## Skanowanie natywnych zależności

Aby sprawdzić projekty i pakiety, od których zależą, użyj tej samej
sesji PowerShell co w kroku 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Odczytaj zarówno wynik skanera, jak i jego kod zakończenia. Pomyślne polecenie może
nadal zgłaszać podatne pakiety; niedostępne źródło informacji o lukach nie oznacza
czystego skanowania.

## Sprawdź swoją wiedzę

Dlaczego pozorowane wywołanie modelu nie uruchamia narzędzia? Test działa bez
interaktywnej zgody, więc klient odrzuca proponowane wywołanie.

## Podsumowanie i następny krok

Lokalne kontrole łączą rzeczywistego klienta z przykładami bez wywoływania działającego
modelu. Wróć do [Testowania i debugowania](../../08-testing/README.md) , aby
wybrać kontrolę dla własnego serwera.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
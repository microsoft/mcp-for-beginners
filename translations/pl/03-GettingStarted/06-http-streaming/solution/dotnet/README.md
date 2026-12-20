# .NET Streamable HTTP server

Ta lekcja jest zgodna ze specyfikacją [MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) i oficjalnym C# SDK 2.4.1.

Uruchom lokalny serwer kalkulatora przez Streamable HTTP.

## Czego się nauczysz

Wykrywać narzędzie dodawania na serwerze HTTP i wywoływać je.

## Wymagania wstępne

Użyj [zestawu .NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (i środowiska uruchomieniowego 10.0.15) oraz [Node.js 26.14.0 LTS](https://nodejs.org/) (do Inspector 2.18.0).
Uruchom poniższe polecenia z tego katalogu.
Zapoznaj się z [lekcją Streamable HTTP](../../README.md).

SDK obsługuje bezstanowe żądania z `server/discover`, metadanymi wersji i możliwości dla każdego żądania oraz polami `resultType` . Bieżący klienci HTTP wysyłają `Mcp-Method` oraz, w przypadku wywołań narzędzi, `Mcp-Name`. Nie ma uzgadniania inicjalizacji ani sesji protokołu.

## -1- Instalowanie zależności

```bash
dotnet restore
```

## -2- Uruchamianie przykładu

```bash
dotnet run
```

Serwer nasłuchuje domyślnie na `127.0.0.1:3001` i udostępnia MCP przez Streamable
HTTP pod adresem `/mcp`. Domyślna lista dozwolonych hostów zezwala wyłącznie na nazwy loopback i
adresy. Żądania bez nagłówka `Origin` są akceptowane; podany nagłówek
`Origin` musi dokładnie odpowiadać schematowi i adresowi żądania. To lokalne
demo nie ma uwierzytelniania. Dodaj HTTPS i autoryzację oraz skonfiguruj
`AllowedHosts` dla nazwy hosta używanej we wdrożeniu, zanim udostępnisz je zdalnie.

## -3- Testowanie przykładu

Zanim uruchomisz poniższe polecenie, otwórz osobny terminal, aby (upewnić się, że serwer nadal działa).

Gdy serwer działa w jednym terminalu, otwórz kolejny i uruchom następujące polecenie:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Powinien uruchomić się serwer WWW z interfejsem wizualnym, który umożliwia przetestowanie przykładu.

> Wybierz **Streamable HTTP** jako typ transportu i ustaw adres URL na `http://127.0.0.1:3001/mcp`.

Po połączeniu z serwerem: 

- spróbuj wyświetlić listę narzędzi i uruchom `add_numbers`, podając argumenty 2 i 4. Wynik powinien wynosić 6.

> [!NOTE]
> Metoda C# jest wywoływana jako `AddNumbers`; pakiet MCP C# SDK publikuje ją w snake_case w postaci `add_numbers`.

### Testowanie w trybie CLI

Możesz uruchomić go bezpośrednio w trybie CLI, wykonując następujące polecenie:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Lista powinna zawierać `add_numbers` z danymi wejściowymi typu integer `a` i `b`. Pełne
odpowiedzi zawierają również `resultType`, `ttlMs`, a także `cacheScope`.

Aby wywołać narzędzie, wpisz:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Wynik działania narzędzia powinien zawierać `3`.

> [!TIP]
> Więcej informacji o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatyczny test protokołu

W pełnej kopii repozytorium postępuj zgodnie z [instrukcjami testowania .NET](../../../tests/dotnet/README.md). Zestaw testów sprawdza wykrywanie, listowanie, `add_numbers`błędy nieobsługiwanej wersji, nagłówki metadanych HTTP, brak sesji protokołu oraz odrzucanie niezaufanych źródeł, hostów spoza listy i samodzielnych strumieni GET.

Jeśli rejestr npm nie zawiera przypiętej wersji Inspector, podane
instrukcje testowania opisują, jak zbudować go ze źródeł. Zachowaj
`--protocol-era modern` aby uniknąć przestarzałej wartości domyślnej CLI.

## Rozwiązywanie problemów

Jeśli Inspector nie może się połączyć, sprawdź, czy serwer działa na porcie 3001 i
czy wybrano Streamable HTTP oraz podany wyżej punkt końcowy.

## Sprawdź swoją wiedzę

Czy to demo działające na loopback uwierzytelnia wywołujących? Nie. Dodaj odpowiednią autoryzację
i zabezpieczenia wdrożenia, zanim udostępnisz je zdalnie.

## Podsumowanie

Lokalny serwer obsługuje wywołania narzędzia kalkulatora przez Streamable HTTP.

## Co dalej

Przejdź dalej do [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
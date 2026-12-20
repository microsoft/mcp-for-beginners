# .NET — pierwszy serwer

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) i oficjalnym C# SDK 2.4.1.

Uruchom lokalny serwer .NET udostępniający narzędzie dodawania.

## Czego się nauczysz

Uruchom serwer przez stdio i sprawdź jego narzędzie.

## Wymagania wstępne

Użyj [zestawu SDK .NET 10 w wersji 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (środowiska uruchomieniowego 10.0.15). W przypadku Inspector 2.18.0 zainstaluj [Node.js 26.14.0 LTS](https://nodejs.org/).
Uruchom poniższe polecenia z tego katalogu.
Zapoznaj się z [lekcją „Pierwszy serwer”](../../README.md).

SDK obsługuje `server/discover`, metadane wersji i możliwości dla każdego żądania oraz `resultType` pola. Test automatyczny przypina wersję protokołu, aby nie mogła po cichu wrócić do starszego uzgadniania.

## -1- Zainstaluj zależności

```bash
dotnet restore
```

## -2- Uruchom przykład

```bash
dotnet run
```

Serwer korzysta z transportu stdio: oczekuje na klienta na stdin, a komunikaty dziennika zapisuje na stderr. Naciśnij `Ctrl+C` aby go zatrzymać.

## -3- Przetestuj przykład

Inspector uruchamia własną kopię serwera, więc nie musisz pozostawiać uruchomionego serwera z kroku 2. Wykonaj następujące polecenie:

Najpierw skompiluj serwer, a następnie uruchom skompilowany program, aby przywracanie pakietów lub komunikaty kompilacji nie zakłócały protokołu:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Powinno to uruchomić serwer WWW z interfejsem wizualnym umożliwiającym przetestowanie przykładu.

Po połączeniu serwera wypróbuj wyświetlanie listy narzędzi i uruchom `add`z argumentami 2 i 4 — w wyniku powinno pojawić się `Sum 6` .

### Testowanie w trybie CLI

Możesz uruchomić go bezpośrednio w trybie CLI, wykonując następujące polecenie:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Lista powinna zawierać `add` oraz jego argumenty typu całkowitego `a` i `b`. Pełne
odpowiedzi zawierają pola protokołu, takie jak `resultType`, `ttlMs`oraz
`cacheScope`. Dzienniki serwera mogą również pojawiać się na stderr.

> [!NOTE]
> Metoda C# jest wywoływana `Add`, ale MCP C# SDK publikuje nazwy narzędzi w snake_case, dlatego narzędzie jest wywoływane jako `add`.

Aby wywołać narzędzie, wpisz:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Wynik narzędzia powinien zawierać `Sum 3`.

> [!TIP]
> Więcej informacji o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Automatyczny test protokołu

W pełnym klonie repozytorium wykonaj instrukcje z [instrukcji testowania .NET](../../../tests/dotnet/README.md). Kompilują one ten serwer i sprawdzają wykrywanie, listowanie narzędzi, `add`oraz odrzucanie nieobsługiwanej wersji protokołu.

Jeśli rejestr npm nie zawiera przypiętego wydania Inspector, w podlinkowanych
instrukcjach testowania wyjaśniono, jak skompilować go ze źródeł. Pozostaw
`--protocol-era modern` aby uniknąć domyślnego, starszego trybu CLI.

## Rozwiązywanie problemów

Jeśli Inspector nie może uruchomić serwera, sprawdź, czy `dotnet build` zakończono
i czy skompilowany plik DLL znajduje się we wskazanej powyżej ścieżce.

## Sprawdź swoją wiedzę

Dlaczego należy skompilować serwer przed uruchomieniem Inspector? Uruchomienie skompilowanego serwera pozwala uniknąć
umieszczania komunikatów kompilacji w strumieniu protokołu stdio.

## Podsumowanie

Inspector uruchamia serwer i wywołuje jego narzędzie dodawania przez stdio.

## Co dalej

Przejdź do [pierwszego klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
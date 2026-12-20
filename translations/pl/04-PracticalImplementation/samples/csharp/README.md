# C# kalkulator przez HTTP

Ta lekcja jest zgodna z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) oraz oficjalnym# SDK 2.4.1.

Użyj [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) oraz pełnego klonu repozytorium. SDK to zestaw narzędzi i
bibliotek do tworzenia oprogramowania. Test automatyczny korzysta z pomocnika współdzielonego z
Modułem 03, dlatego samo skopiowanie tego katalogu nie wystarczy.

To jedna z możliwości w ramach [praktycznej lekcji implementacji](../../README.md),
szacowanej na 60–120 minut, nie licząc konfiguracji i pobierania. Najpierw ukończ lekcję
[pierwszego serwera](../../../03-GettingStarted/01-first-server/README.md) i
naucz się uruchamiać projekt .NET.
Uruchomisz kalkulator przez HTTP, wywołasz jego narzędzia i określisz
dodatkowe zabezpieczenia wymagane przy zdalnym dostępie.

W przeciwieństwie do serwera uruchamianego za pomocą standardowego wejścia/i wyjścia (`stdio`), ten przykład
nasłuchuje lokalnie przez HTTP. Transport sieciowy sam w sobie nie sprawia, że serwer jest
bezpieczny do udostępnienia zdalnie.

Ten `src/Calculator` projekt ponownie wykorzystuje narzędzia arytmetyczne z wcześniejszego przykładu
i dodaje `next_five_prime_numbers`. Korzysta z `ModelContextProtocol.AspNetCore`
do obsługi żądań HTTP. Pomocnicza funkcja sprawdzająca liczby pierwsze jest prywatna, a nie
udostępniona jako narzędzie. Narzędzie do liczb pierwszych przyjmuje liczby początkowe do 1 000 000;
większe wartości powodują błąd narzędzia. W przypadku wartości ujemnych wyszukiwanie rozpoczyna się od 2.
Każde żądanie sprawdza najwyżej 1000 kandydatów i obsługuje anulowanie, więc
skrajne wartości wejściowe nie mogą spowodować nieograniczonego wyszukiwania.

Projekty [Aspire](https://aspire.dev/get-started/what-is-aspire/) orkiestrują
lokalny serwer i udostępniają pulpit nawigacyjny. Aspire nie jest wymagane
do bezpośredniego uruchomienia kalkulatora.

Mechanizm wykrywania pozwala klientowi poznać możliwości serwera. SDK obsługuje
wykrywanie i niezależne żądania: każde żądanie zawiera szczegóły protokołu oraz
wymagane nagłówki `Mcp-Method`/`Mcp-Name` HTTP. Nagłówek to informacja
dołączona do żądania HTTP. Bieżący protokół nie ustanawia sesji na poziomie
połączenia.

## Kompilowanie i testowanie bez Azure

W katalogu głównym repozytorium:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Testy sprawdzają działania arytmetyczne i korzystają z oficjalnego klienta SDK przez HTTP loopback,
który działa wyłącznie na Twoim komputerze. Wykrywają serwer, wyświetlają listę wszystkich
narzędzi i wywołują je, a także sprawdzają błędy i nagłówki HTTP. Sprawdzają również pola pamięci podręcznej, które
określają, czy klient może ponownie użyć wyniku. Serwer nie udostępnia
zasobów ani promptów.

Zestaw testów uruchamia bezpośrednio `Calculator` i następnie uruchamia Aspire AppHost, po czym
powtarza testy pod przypisanym mu adresem HTTP.

Jeśli używasz przenośnego SDK, ustaw `DOTNET_HOST_PATH` na jego plik wykonywalny, `DOTNET_ROOT` na jego katalog instalacyjny, a następnie dodaj ten katalog na początku zmiennej `PATH`bieżącego procesu. Procesy potomne Aspire wywołują `dotnet`; `DOTNET_ROOT` samo w sobie nie wskazuje pliku wykonywalnego SDK. Nie zmieniaj ustawień `PATH`.

obowiązujących na całym komputerze. Oczekiwane podsumowanie:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Aby uruchomić sam kalkulator bez Aspire, użyj w tym katalogu następującego polecenia:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Domyślny adres to `http://127.0.0.1:5058/mcp`. Serwer akceptuje tylko skonfigurowane lokalne nazwy hostów i adresy
. Nagłówek `Origin` identyfikuje
schemat, host i port strony, z której zainicjowano żądanie przeglądarki. Żądanie
może nie zawierać nagłówka `Origin`; jeśli go zawiera, musi on odpowiadać schematowi i
adresowi żądania. To niezabezpieczona, lokalna demonstracja. Przed wdrożeniem zdalnym dodaj
uwierzytelnianie oraz
odpowiednią politykę origin. Ustaw `AllowedHosts` na nazwę hosta używaną we wdrożeniu,
a nie `*`.

Pozostaw terminal otwarty podczas testowania i naciśnij Ctrl+C, aby zatrzymać serwer. Jeśli
port jest zajęty, zatrzymaj inny proces lub skonfiguruj inny
port loopback, a następnie użyj tego samego portu w kliencie. Jeśli kompilacja zgłasza
błąd SDK, sprawdź `dotnet --list-sdks` czy zainstalowano wymagane SDK.

## Uruchamianie serwera lokalnie

1. W terminalu przejdź do katalogu `04-PracticalImplementation/samples/csharp` .
1. Uruchom następujące polecenie, aby wystartować serwer:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` nie wymaga certyfikatu HTTPS. Aby zamiast niego użyć domyślnego `https` profilu, najpierw zaufaj certyfikatowi deweloperskiemu .NET za pomocą `dotnet dev-certs https --trust`.

1. Otwórz pulpit nawigacyjny Aspire, korzystając z łącza logowania wyświetlonego w terminalu.
   Na liście **Zasoby** zanotuj adres URL punktu końcowego dla `calc-mcp`. Port
   może różnić się od portu samodzielnego serwera.

   ![Zrzut ekranu pulpitu nawigacyjnego Aspire przedstawiający działający kalkulator i jego punkt końcowy.](../../../../../translated_images/pl/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Testowanie Streamable HTTP za pomocą MCP Inspector

Użyj [Node.js 26.14.0](https://nodejs.org/) oraz
[CLI Inspector skompilowanego ze źródeł](../../README.md#inspector-cli-setup). Gdy
samodzielny kalkulator jest uruchomiony, otwórz drugie okno terminala PowerShell, ustaw
`INSPECTOR_CLI` zgodnie z opisem w konfiguracji i uruchom:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Lista zawiera pięć narzędzi; wywołanie narzędzia liczb pierwszych zwraca `[11,13,17,19,23]`.
Użyj rzeczywistego punktu końcowego z pulpitu nawigacyjnego i dodaj `/mcp` na końcu, jeśli testujesz Aspire
. Jeśli połączenie nie powiedzie się, sprawdź, czy serwer działa i czy
port jest zgodny.

## Testowanie za pomocą GitHub Copilot Chat w VS Code

Gdy samodzielny serwer działa, wybierz w VS Code środowisko Copilot.
Uruchom polecenie **Chat: Open Customizations**, wybierz **MCP Servers**, a następnie **Add Server**.
Wybierz serwer HTTP i wpisz `http://127.0.0.1:5058/mcp`. Gdy pojawi się taka możliwość, wybierz
katalog główny obszaru roboczego `.mcp.json` jako lokalizację lub **Global** >
**Copilot Global** dla konfiguracji osobistej.

Możesz też dodać ten wpis do obiektu `mcpServers` w pliku
`.mcp.json` w katalogu głównym obszaru roboczego albo w konfiguracji użytkownika Copilot. Zachowaj istniejące wpisy;
zobacz [dokumentację konfiguracji](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
zawierającą lokalizacje plików i instrukcje konfiguracji:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Starszy plik `.vscode/mcp.json` używa formatu zarządzanego przez edytor `servers` dla
zgodności lokalnej; kwalifikujące się definicje mogą zostać przekazane do Copilot, ale
środowisko Copilot nie odczytuje tego pliku bezpośrednio.

Na czacie poproś o „3 liczby pierwsze po 6780” i, jeśli pojawi się monit, zatwierdź wywołanie narzędzia.
Sprawdź zwrócone wartości: narzędzie zwraca pięć liczb pierwszych, więc
asystent musi wybrać trzy pierwsze. Jeśli narzędzie jest niedostępne, sprawdź,
czy serwer działa, i sprawdź jego stan w sekcji **MCP Servers**.
Samo dodanie konfiguracji nie potwierdza, że wywołanie narzędzia działa.
Możesz też poprosić o siedem liczb pierwszych po 111 albo zapytać, jak podzielić 24 lizaki
równo między troje dzieci, a następnie sprawdzić, których narzędzi używa asystent.

## Rozważ wdrożenie na platformie Azure

Testy lokalne nie wdrażają aplikacji na platformie Azure ani nie wykonują rzeczywistych wywołań usług chmurowych. Wdrożenie
może wiązać się z opłatami. Zanim udostępnisz tę demonstrację publicznie, skonfiguruj
uwierzytelnianie i osobno zweryfikuj działanie w chmurze.

Dołączony plik `azure.yaml` opisuje wdrożenie do Azure Container Apps, ale
lokalny przykład nie zapewnia zdalnego uwierzytelniania ani autoryzacji.
Nie publikuj go bez zmian ani nie używaj przykładowego adresu URL wdrożenia jako własnego. Postępuj zgodnie z
listą kontrolną [wdrażania zdalnego](../../README.md#secure-a-remote-deployment),
skonfiguruj i zweryfikuj mechanizmy kontroli dostępu oraz zaplanuj usuwanie zasobów przed ich
utworzeniem.

## Co dalej?

**Sprawdź:** Czy adres HTTP upoważnia wywołującego do korzystania z tych narzędzi? Nie.
HTTP przenosi żądania; serwer dostępny zdalnie musi również
uwierzytelniać wywołujących i autoryzować ich działania.

Serwer HTTP udostępnia lokalnie narzędzia arytmetyczne; samo HTTP nie zabezpiecza
ich przed zdalnymi użytkownikami. Wróć do [ćwiczenia z lekcji](../../README.md#exercise)
lub przejdź do [najlepszych praktyk.](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Sprawdź serwery warsztatowe

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector to opcjonalny klient do wyświetlania i wywoływania
funkcji serwera. Używaj go podczas [ćwiczeń 2–4](../README.md#learning-path) po
zainstalowaniu środowiska Python modułu. Potrzebne są Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git oraz dostęp do repozytorium źródłowego i npm.
Utrzymuj Inspector oddzielnie od zależności środowiska wykonawczego serwerów Python.
Ta procedura korzysta z oficjalnego źródła o niezmiennej wersji
`20660ba5501e9a2637f46301782fdb4c595cad7e`, oznaczonej tagiem `2.18.0`.

Ta kompilacja ze źródeł pozwala uniezależnić się od dostępności odpowiedniego
pakietu Inspector w rejestrze. Jeśli przegląd zależności lub instalacja się nie powiedzie, rozwiąż
problem przed kontynuowaniem, zamiast zastępować Inspector starszą wersją.

## Zbuduj oficjalny CLI

Uruchom polecenia w PowerShell z katalogu Module 10. Jeśli ścieżka do kopii repozytorium w Windows
zbliża się do limitu długości, użyj krótszej ścieżki:

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

Oczekiwany wynik to `2.18.0`. Wersja źródła pozostaje niezmieniona. Jawne lokalne
nadpisania zależności zachowują przypięcie warsztatu do niezmiennego oficjalnego źródła cross-spawn
7.1.1 oraz przypięcie shell-quote, a także aktualizują minimatch. Aktualizacja pliku blokady o ograniczonym zakresie
zapisuje informacje o integralności tych artefaktów przed `npm ci`; zachowaj
powstały lokalny plik blokady. Instalacja nie uruchamia skryptów cyklu życia; kompilacja jest
osobnym, sprawdzonym krokiem. Nie uruchamiaj `npm audit fix` ani nie osłabiaj kontroli integralności
tylko po to, by konfiguracja się powiodła. Nieudany lub niedostępny audyt wymaga analizy, a nie deklarowania
braku problemów. Użyj zatwierdzonego rejestru npm, jeśli oficjalny rejestr jest
niedostępny.

## Przetestuj wszystkie trzy ćwiczenia przez stdio

Ustaw `$python` na [środowisko walidacyjne modułu](../README.md#install-and-test-the-complete-module).
Uruchom polecenia z Module 10, a nie z tego `inspector` katalogu dokumentacji:

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

Współczesna wersja używa `server/discover`, a nie `initialize`. Oczekuj, że wynik
przeglądarki będzie zawierał `MCP browser lesson`, a wynik pogodowy będzie wskazywał
syntetyczne dane pogodowe dla Seattle. Inspector normalizuje wyniki CLI i może pominąć w kopercie protokołu pole
`resultType: "complete"`; testy real-SDK weryfikują to pole w surowej odpowiedzi. Przykład
Git/edytora
celowo wyświetla narzędzia bez przyznawania im możliwości wywoływania skutków ubocznych. Jego
[izolowane testy](../lab4/code/github_mcp_server/README.md#debug-and-test)
sprawdzają faktyczne klonowanie tymczasowego zestawu testowego i przechwytują uruchomienie edytora.

## Przetestuj Streamable HTTP

Uruchamiaj po jednym serwerze za pomocą opisanego w jego dokumentacji polecenia `http` . W innym
terminalu wróć do Module 10 i ponownie ustaw `$inspector` oraz `$modern` , a następnie
uruchom:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Powtórz dla serwerów przeglądarki, pogody i Git/edytora. Zatrzymaj każdy proces nasłuchujący
przed ponownym użyciem jego portu. Sprawdź nagłówki routingu i metadane w
[testach HTTP real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); sama odpowiedź HTTP 200
nie potwierdza zgodności z protokołem.

## Opcjonalny interfejs WWW i debugowanie wizualne

Powyższa kompilacja zawierająca tylko CLI nie obejmuje interfejsu WWW ani programu uruchamiającego. Aby zbudować je
z tego samego zweryfikowanego źródła, zainstaluj ich podprojekty i uruchom oryginalne
skrypty kompilacji:

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Otwórz pełny lokalny adres URL wyświetlony przez Inspector, wraz z tokenem. Zachowaj
token i proxy jako prywatne, połącz się z punktem końcowym
interfejsu loopback, wyświetl dostępne funkcje i wywołaj narzędzie testowe. Nie wyłączaj
uwierzytelniania Inspector ani nie udostępniaj proxy publicznie.

Nadpisania dla interfejsu WWW są niezależne od nadpisań w katalogu głównym, ponieważ npm traktuje
ten katalog jako oddzielny projekt. Jeśli opcjonalny interfejs jest niedostępny,
użyj powyższych poleceń CLI. Po zakończeniu zatrzymaj program uruchamiający i serwer.

## Rozwiązywanie problemów

- Jeśli wersja źródła jest inna, przerwij i sprawdź tag oraz źródło sieciowe.
- Jeśli instalacja lub audyt się nie powiedzie, przeanalizuj zgłoszony błąd zależności lub rejestru
  ; nie pomijaj kontroli.
- Jeśli klient nie może połączyć się przez HTTP, sprawdź, czy serwer działa pod
  podanym adresem URL oraz czy żaden inny proces nie zajmuje portu.

Wróć do [ćwiczenia 2](../lab2/README.md), [ćwiczenia 3](../lab3/README.md)lub
[ćwiczenia 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
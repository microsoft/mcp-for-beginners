# Przykład agenta przeglądarkowego

Użyj CPython **3.13.17**, MCP SDK **2.3.0**, Playwright **1.65.2**,
OpenAI SDK **3.59.0**, i opcjonalnego debugpy **1.8.22**.
Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Serwer opakowuje Playwright bezpośrednio, zamiast uruchamiać zewnętrzny, nieprzypięty
serwer MCP.

To uruchamialny odpowiednik [Laboratorium 2](../README.md). Uruchamia serwer MCP
dla dołączonej strony i klienta wywołującego jego jedyne narzędzie tylko do odczytu.
Zainstaluj Python 3.13.17 przed uruchomieniem poniższych poleceń.

## Instalacja i uruchamianie

W tym katalogu w PowerShell:

```powershell
python -m venv "$env:TEMP\mcp10-browser"
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python .\agent.py
```

Domyślna konfiguracja niewymagająca poświadczeń korzysta ze stdio. Jawnie wykrywa serwer,
wyświetla protokół `2026-07-28`, a następnie zwraca podsumowanie strony zawierające tytuł
`MCP browser lesson` oraz trzy nagłówki. Chromium przechodzi do
`https://lesson.invalid/`, ale Playwright obsługuje to żądanie, korzystając z
`lesson.html`; wszystkie pozostałe żądania sieciowe są przerywane.

W przypadku uv ustaw `UV_PROJECT_ENVIRONMENT` na krótką, przeznaczoną do tego ścieżkę
`$env:TEMP\mcp10-browser-uv` przed synchronizacją. Uruchom te polecenia:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python agent.py
```

Zobacz
[uwagi dotyczące konfiguracji i platform modułu](../../README.md#install-and-test-the-complete-module).

## Użyj Streamable HTTP

W jednym terminalu wróć do katalogu tego przykładu i ustaw `$python` na
interpreter środowiska, które utworzono. W przypadku pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

W przypadku uv ustaw środowisko projektu na tę samą ścieżkę, której użyto dla `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Uruchom serwer:

```powershell
& $python .\browser_server.py http
```

W drugim terminalu wróć do katalogu tego przykładu i ustaw `$python` na
interpreter środowiska, które utworzono. W przypadku pip:

```powershell
$python = "$env:TEMP\mcp10-browser\Scripts\python.exe"
```

W przypadku uv ustaw środowisko projektu na tę samą ścieżkę, której użyto dla `uv sync`:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-browser-uv"
$python = "$env:UV_PROJECT_ENVIRONMENT\Scripts\python.exe"
```

Następnie uruchom klienta w jednym z tych środowisk:

```powershell
& $python .\agent.py --url http://127.0.0.1:3001/mcp
```

`PORT` zmienia jednocześnie konfigurację nasłuchiwania i listę dozwolonych wartości Host/Origin. Zaktualizuj również
adres URL klienta. Serwer wiąże się tylko z interfejsem loopback; nie udostępniaj publicznie tego
nieuwierzytelnionego serwera edukacyjnego. Po zakończeniu zatrzymaj go za pomocą Ctrl+C.

## Opcjonalne wnioskowanie w Microsoft Foundry

Użyj istniejącego wdrożenia obsługującego narzędzia. Punktem końcowym musi być bazowy adres URL zasobu HTTPS,
a nie adres URL projektu ani adres URL zakończony już na `/openai/v1/`.
Ustaw poświadczenia w terminalu lub zatwierdzonym menedżerze sekretów, nigdy w kodzie
źródłowym. Na przykład:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com"
$env:AZURE_OPENAI_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
# Set AZURE_OPENAI_API_KEY through your approved secret-injection mechanism.
$question = "Inspect the lesson page and summarize its headings."
& $python .\agent.py --model --question $question
```

To włącza płatne wnioskowanie. Klient wywołuje
[interfejs API v1 chat-completions](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
z nazwą wdrożenia, wywołaniami asynchronicznymi, bez automatycznych ponowień wnioskowania
oraz ograniczoną pętlą narzędzi. Nie korzysta z MCP Sampling ani wycofanego punktu końcowego GitHub Models
. Zgłaszaj błędy dostawcy zamiast zastępować brakujące poświadczenia
lub niedostępne wdrożenia zakodowanym na stałe modelem.

## Sprawdzanie, debugowanie i testowanie

Użyj [wspólnych instrukcji Inspector](../../inspector/README.md) z
`browser_server.py stdio` lub punktem końcowym HTTP. Wywołaj `inspect_lesson_page`
z `{}`. Brak Chromium powoduje błąd narzędzia: uruchom polecenie instalacji przeglądarki
zamiast zakładać, że przeglądarka systemowa jest zgodna.

W przypadku punktów przerwania w Pythonie wybierz to środowisko wirtualne w VS Code i
uruchom skrypt za pomocą Python Debugger albo wykonaj:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\browser_server.py http
```

Dołącz debuger do portu 5678 i połącz klienta osobno.
Nie ma wstępnie skonfigurowanego profilu debugowania Toolkit.

We wszystkich testach utwórz [środowisko walidacyjne w katalogu głównym modułu](../../README.md#install-and-test-the-complete-module),
a następnie uruchom z katalogu modułu:

```powershell
& $python -m pytest -q tests
```

Obejmuje to rzeczywiste uruchamianie przeglądarki, nowoczesne wykrywanie przez stdio,/HTTP i metadane protokołu
, typowane komunikaty narzędzi dostawcy oraz nieprawidłowe wywołania dostawcy. Testy na żywo
wnioskowania Foundry i hostów wizualnych wymagają osobnej interaktywnej walidacji.

## Rozwiązywanie problemów

- Jeśli narzędzie przeglądarki zgłasza brak Chromium, uruchom
  `& $python -m playwright install chromium` w tym samym środowisku.
- Jeśli połączenie HTTP nie powiedzie się, najpierw uruchom serwer, sprawdź adres URL i port,
  a następnie zatrzymaj każdy inny serwer korzystający z tego portu.
- Jeśli `server/discover` przekroczy limit czasu, sprawdź wybraną wersję Pythona i
  środowisko oraz poszukaj błędów serwera. Przekroczenie limitu czasu oznacza, że wykrywanie nie
  zakończyło się; nie uznawaj tego za udane uruchomienie ani nie używaj po cichu starszego
  protokołu. Jeśli stdio nadal jest niedostępne, wypróbuj lokalne
  [kroki dotyczące Streamable HTTP](#use-streamable-http) zamiast tego.
- Jeśli `--model` zgłasza brakujące zmienne środowiskowe, ustaw trzy
  `AZURE_OPENAI_...` wartości opisane powyżej. Sprawdź dostęp do wdrożenia i
  szczegóły błędów dostawcy zamiast umieszczać poświadczenia w plikach źródłowych.

Wróć do [Laboratorium 2](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
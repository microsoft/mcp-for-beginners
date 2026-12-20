# Niskopoziomowy serwer Python stdio

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Poznaj serwer, który obsługuje żądania narzędzi MCP za pośrednictwem standardowego wejścia i wyjścia.
Host uruchamia serwer jako podproces i wymienia komunikaty JSON-RPC
(ustrukturyzowane żądania i odpowiedzi) za pośrednictwem tych strumieni.

## Czego się nauczysz

Używać niskopoziomowych procedur obsługi do wyświetlania narzędzi i weryfikowania wywołań.

## Wymagania wstępne

Użyj CPythona **3.13.17** oraz **mcp==2.3.0**.

## Konfiguracja i uruchamianie

W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

W systemie macOS lub Linux aktywuj środowisko poleceniem `source .venv/bin/activate`.
Serwer oczekuje na dane wejściowe ze stdin. Połącz się z nim za pomocą nowoczesnego hosta MCP, używając
interpretera Python z tego środowiska oraz bezwzględnej ścieżki do `server.py`.
Dane diagnostyczne zapisuj na stderr: stdout przenosi wyłącznie komunikaty JSON-RPC.
Serwer zapisuje podane nazwy i liczby na stderr. Używaj niepoufnych
przykładowych wartości i sprawdzaj dzienniki przed ich udostępnieniem.

## Czego się nauczysz

Niskopoziomowy `Server` obsługuje `on_list_tools` oraz `on_call_tool` procedury obsługi,
a nie przestarzałe dekoratory. Udostępnia `add`, `multiply`, `get_greeting`, a także
`get_server_info`. W przeciwieństwie do `MCPServer`niskopoziomowa procedura obsługi musi weryfikować
argumenty; ten przykład sprawdza każde wywołanie względem zadeklarowanego dla niego schematu JSON Schema.
Schemat opisuje oczekiwane nazwy i typy argumentów.
Nieprawidłowe argumenty i nieznane narzędzia powodują zwrócenie jawnych błędów.
Na przykład wywołanie `add` z argumentem `{"a": 5, "b": 3}` zwraca tekst `8`.

Uruchom [wspólne testy Python](../../../tests/python/README.md) z głównego katalogu
repozytorium. Wykrywają one rzeczywisty podproces, wywołują każde narzędzie i
sprawdzają metadane wyników w nowym formacie oraz błędy nieobsługiwanych wersji.

Wzorzec źródłowy: [oficjalny przewodnik po niskopoziomowym serwerze](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Wypróbuj serwer

Po zainstalowaniu wspólnych wymagań testowych uruchom to polecenie z głównego
katalogu repozytorium, w tym samym środowisku Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Wybrane testy powinny się powieść. Uruchamiają one własny podproces serwera, więc
po zakończeniu zatrzymaj serwer w pierwszym terminalu.

## Rozwiązywanie problemów

Jeśli importy kończą się błędem, aktywuj środowisko zawierające przykład i wspólne
wymagania testowe. Jeśli wykrywanie przekracza limit czasu w systemie Windows, spróbuj ustawić
`PYTHONUNBUFFERED=1` w terminalu testowym przed ponownym uruchomieniem polecenia.
W PowerShell ustaw ją poleceniem `$env:PYTHONUNBUFFERED = "1"`.

## Sprawdź swoją wiedzę

Co musi zrobić ta niskopoziomowa procedura obsługi z argumentami narzędzia? Zweryfikować je względem
zadeklarowanego schematu przed uruchomieniem narzędzia.

## Podsumowanie

Serwer weryfikuje dane wejściowe narzędzi i wymienia komunikaty MCP przez stdio.

## Co dalej

Przejdź dalej do [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
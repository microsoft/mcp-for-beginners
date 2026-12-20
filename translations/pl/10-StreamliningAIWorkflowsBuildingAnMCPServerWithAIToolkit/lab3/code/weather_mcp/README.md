# Serwer MCP z danymi pogodowymi

Poznaj typowane narzędzia, zasoby i prompty.
Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj CPython **3.13.17**, SDK MCP **2.3.0**, opcjonalnego debugpy **1.8.22**,
i opcjonalnego Inspectora **2.18.0**. Dane pogodowe są deterministycznym zestawem testowym,
a nie aktualną prognozą; konto w zewnętrznym serwisie pogodowym nie jest potrzebne.

To działający odpowiednik towarzyszący [Laboratorium 3](../../README.md). Narzędzie wykonuje
zapytanie o pogodę, zasób objaśnia zestaw testowy, a prompt dostarcza
wielokrotnego użytku żądanie dla modelu.

## Instalacja i uruchomienie

W PowerShellu, z tego katalogu:

```powershell
python -m venv "$env:TEMP\mcp10-weather"
$python = "$env:TEMP\mcp10-weather\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Pozostaw serwer uruchomiony. Jego punkt końcowy to `http://127.0.0.1:3001/mcp`.
Zamiast tego, aby użyć stdio, uruchom `& $python .\src\__init__.py stdio` za pomocą klienta MCP
; standardowe wyjście jest zarezerwowane dla komunikatów protokołu. Zatrzymaj serwer HTTP, naciskając
Ctrl+C po zakończeniu.

W przypadku uv ustaw `UV_PROJECT_ENVIRONMENT` na krótką, osobną ścieżkę, na przykład
`$env:TEMP\mcp10-weather-uv`. Aby użyć zatwierdzonego rozwiązania zależności przechodnich, uruchom
`uv sync --frozen --extra dev
--python 3.13.17`, a następnie `uv run --frozen python src/__init__.py http`.
Zobacz [uwagi dotyczące konfiguracji i platform modułu](../../../README.md#install-and-test-the-complete-module).

## Ćwiczenie wszystkich możliwości

Postępuj zgodnie z instrukcjami [wspólnej konfiguracji Inspector](../../../inspector/README.md) zamiast
instalować stary pakiet zależności Inspector 2.0. Jest on opcjonalny i nie należy
do zależności wykonawczych serwera.

| Operacja | Dane wejściowe | Oczekiwany wynik |
| --- | --- | --- |
| `server/discover` | Bez argumentów | Zawiera `2026-07-28` i tożsamość serwera |
| `tools/list` | Bez argumentów | `get_weather` ze schematami danych wejściowych i wyjściowych |
| `tools/call` | `get_weather`, Seattle | `temperature_c: 21`, `condition: Sunny`, i źródło danych syntetycznych |
| `resources/read` | `weather://guide` | Objaśnia dane zestawu testowego |
| `prompts/get` | `weather_report`, Seattle | Zastrzeżenie dotyczące danych syntetycznych |

Przed odczytem wyświetl listę zasobów i promptów. Puste lokalizacje zwracają
wynik narzędzia z `isError: true`; brakujące zasoby powodują błąd JSON-RPC
`-32602`. SDK dostarcza wymagane `resultType`, metadane tożsamości oraz
wskazówki dotyczące buforowania bez własnej serializacji protokołu.

W przypadku Agent Builder ręcznie dodaj lokalny punkt końcowy Streamable HTTP i
wybierz dostępne wdrożenie. Nie jest dostarczana `.aitk` konfiguracja ani automatyczne
połączenie. Agent hostowany w chmurze nie ma dostępu do serwera działającego na loopbacku.

## Debugowanie i testowanie

Zatrzymaj istniejący proces nasłuchujący, wybierz to środowisko w VS Code i uruchom:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

Dołącz Python Debugger do `127.0.0.1:5678`, ustaw punkt przerwania w `get_weather`,
i połącz osobno Inspector. Nie ma wstępnie skonfigurowanego profilu
uruchamiania złożonego. Do automatycznej weryfikacji zainstaluj środowisko testowe
[w katalogu głównym modułu](../../../README.md#install-and-test-the-complete-module),
, a następnie uruchom z katalogu modułu:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Testy sprawdzają narzędzie pogodowe, zasób i prompt za pośrednictwem rzeczywistego SDK.
Debugowanie wizualne i połączenia z Agent Builder wymagają interaktywnego sprawdzenia.

## Bezpieczna konfiguracja HTTP

Ustaw `PORT` przed uruchomieniem, aby wybrać inny port, i zaktualizuj URL klienta.
Serwer akceptuje wyłącznie odpowiadające mu nagłówki Host/i Origin dla loopbacku. Nie ma
uwierzytelniania: nie udostępniaj go przez tunel ani publicznie.
Informacje o autoryzacji produkcyjnej, TLS, izolacji i uprawnieniach poszczególnych użytkowników znajdziesz w
sekcji [granica wdrożenia](../../../README.md#connect-and-deploy-safely).

## Rozwiązywanie problemów

- Jeśli serwer nie może rozpocząć nasłuchiwania, ponieważ port 3001 jest zajęty, zatrzymaj inny
  serwer lub ustaw `PORT` i zaktualizuj URL klienta.
- Jeśli Inspector nie może się połączyć, sprawdź, czy serwer działa i czy
  wybrano HTTP dla adresu loopback lub stdio dla polecenia Python.
- Jeśli narzędzie zgłasza nieprawidłową lokalizację, podaj niepusty ciąg o długości najwyżej
  120 znaków. Brakujący zasób jest błędem protokołu, a nie danymi pogodowymi.

Wróć do [Laboratorium 3](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
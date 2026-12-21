# Praktyczny serwer i klient w Pythonie

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython `3.13.17`, oficjalnego `mcp` SDK `2.3.0`i pytest `9.2.0`.
To jedna z opcji w ramach [praktycznej lekcji implementacji](../../README.md):
przeznacz 60–120 minut na lekcję, nie licząc konfiguracji i pobierania plików. Powinieneś
umieć uruchamiać programy w Pythonie oraz rozumieć narzędzia i zasoby.
Uruchomisz klienta, prześledzisz wywołanie narzędzia i odróżnisz prompt od
odpowiedzi modelu.
SDK to biblioteka do tworzenia aplikacji MCP. Szablon zasobu
opisuje rodzinę adresów zasobów, takich jak `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) udostępnia te funkcje:

| Rodzaj | Nazwa lub URI | Cel |
| --- | --- | --- |
| Narzędzie | `completion` | Zwróć symulowaną odpowiedź z `demo-model` |
| Narzędzie | `add` | Dodaj dwie liczby całkowite |
| Zasób | `models://` | Opisz lokalny model demonstracyjny |
| Szablon zasobu | `greeting://{name}` | Zwróć spersonalizowane powitanie |
| Prompt | `review_code` | Utwórz prompt do przeglądu kodu |

Żaden dostawca modelu nie jest kontaktowany. Parametry temperatury i liczby tokenów są
przykładowymi danymi wejściowymi, a nie dowodem rzeczywistego generowania ani użycia modelu.
Tokeny to fragmenty tekstu używane przez model; temperatura zwykle wpływa na
różnorodność odpowiedzi modelu. Żadne z tych ustawień nie zmienia tej symulacji.

## Instalacja i uruchamianie

W tym katalogu, używając docelowego interpretera Pythona:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) uruchamia i zamyka własny podproces serwera, używając
tego samego interpretera Pythona. Nie uruchamiaj innego serwera w osobnym terminalu.
Wyświetla JSON zawierający wykrytą wersję, nazwy narzędzi, sumę `12`,
symulowane uzupełnienie, opis modelu, powitanie i prompt do przeglądu kodu.
Na przykład znajdź `"sum": "12"` oraz `"greeting": "Hello, MCP Explorer!"`.

Jeśli aktywacja jest zablokowana, uruchom
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
a następnie `.\.venv\Scripts\python.exe client.py` bez aktywacji. Do poniższych testów użyj tego
samego interpretera. Jeśli import się nie powiedzie, sprawdź, czy instalacja
powiodła się dla interpretera uruchamiającego klienta.

**Ograniczenie w systemie Windows:** Podczas testów z Pythonem wykrywanie przekroczyło limit czasu
`3.13.14` i `mcp` `2.3.0`. Powyższe ustawienie sprawia, że klient nie buforuje danych, ale
SDK nie przekazuje `PYTHONUNBUFFERED` do podprocesu serwera. Aby wyłączyć buforowanie w
tym procesie, jawnie skonfiguruj `env={"PYTHONUNBUFFERED": "1"}` w
`StdioServerParameters` albo dodaj `-u` przed skryptem serwera w argumentach Pythona.
Żadna z tych zmian nie jest sprawdzonym rozwiązaniem problemów z przekroczeniem limitu czasu podczas stronicowania.

Aby umożliwić innemu klientowi stdio uruchomienie serwera, skonfiguruj `python server.py`.
Bezpośrednie uruchomienie tego polecenia powoduje oczekiwanie na komunikaty MCP przez standardowe
wejście/wyjście ((stdio)). Dzienniki serwera są wysyłane na standardowe wyjście błędów ((stderr)), nigdy na
standardowe wyjście ((stdout)), które przenosi komunikaty protokołu. W tym przykładzie nie ma zdalnego
nasłuchiwania ani OAuth. OAuth to platforma umożliwiająca przyznawanie dostępu do
usług.

## Poznaj wykrywanie funkcji w bieżącym protokole

Wykrywanie pozwala klientowi poznać możliwości serwera. Klient wybiera
`mode="2026-07-28"` aby nie użyć po cichu starszej
wersji. W SDK `2.3.0`wybranie wersji wstępnie wypełnia również lokalny wynik wykrywania
funkcji. Samo wywołanie `session.discover()` może zwrócić ten zapisany wynik
bez wysyłania zapytania do serwera. Aby sprawdzić rzeczywisty serwer, klient wysyła
`session.send_discover`, weryfikuje odpowiedź i sprawdza oferowaną wersję,
a następnie korzysta z tej odpowiedzi.

Kolejne żądania zawierają wersję protokołu i metadane klienta, czyli
informacje identyfikujące klienta. W tym nowoczesnym przepływie nie ma `initialize` /
`notifications/initialized` wymiany.

## Uruchom testy

```powershell
python -m pytest -q tests
```

Pięć testów uruchamia prawdziwe serwery SDK, sprawdza wszystkie funkcje, odrzuca
nieobsługiwane modele i nieprawidłowe argumenty, uruchamia obu opisanych klientów
oraz weryfikuje metadane wyników surowego stdio i błędy nieobsługiwanej wersji.
Zestaw testów obejmuje również
[serwer i klienta stronicowania](../../pagination/README.md), w tym wszystkie
strony, nieaktualne i nieprawidłowe kursory oraz brakujące zasoby.

## Sprawdź serwer

Skorzystaj z [konfiguracji Inspector CLI](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Pozostaw aktywne środowisko wirtualne, aby Inspector uruchomił ten sam interpreter
i zainstalowane SDK.

## Sprawdź i kontynuuj

Znajdź `add` w [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) i jego wywołanie w [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Dlaczego `review_code` samo w sobie nie jest przeglądem kodu? Zwraca prompt; nie
wywołuje modelu.

Klient wykrywa serwer i korzysta z jego narzędzi, zasobów oraz promptu.
Odpowiedź z uzupełnieniem jest symulowana, a nie wygenerowana przez model. Wróć do
ćwiczenia z [lekcji](../../README.md#exercise) lub wypróbuj
[stronicowanie](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
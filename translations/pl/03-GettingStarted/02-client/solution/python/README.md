# Klient MCP w Pythonie

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom klienta, który uruchamia lokalny serwer MCP i komunikuje się z nim.

## Czego się nauczysz

Odkrywać możliwości serwera, odczytywać zasób i wywoływać narzędzie.

## Wymagania wstępne

Użyj CPythona **3.13.17** oraz **mcp==2.3.0**.

## Konfiguracja i uruchomienie

Z tego katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

W systemie macOS lub Linux aktywuj środowisko za pomocą `source .venv/bin/activate`.
Klient uruchamia `server.py` przez stdio za pomocą `sys.executable`, wykrywa
serwer, wyświetla listę narzędzi i zasobów, odczytuje `greeting://World`i wywołuje
`add(1, 7)`. Wynik działania narzędzia to `{"result": 8}`.
Stdio oznacza, że procesy wymieniają komunikaty za pośrednictwem standardowego wejścia i wyjścia;
`sys.executable` wskazuje interpreter Pythona uruchamiający klienta.

## Czego się nauczysz

`Client(..., mode="2026-07-28")` zapobiega automatycznemu przejściu na starszy
uzgadnianie połączenia (początkową wymianę służącą negocjacji protokołu). Tryb przypięty buforuje
syntetyczny wynik wykrywania: wartość wygenerowaną
lokalnie, a nie otrzymaną z serwera. W rezultacie
`session.discover()` może zwrócić wynik bez kontaktowania się z serwerem. Klient
jawnie używa `send_discover("2026-07-28")`, weryfikuje `DiscoverResult`i
wykorzystuje zwrócony wynik w kolejnych żądaniach.
Obiekty typowanych wyników udostępniają `.tools`, `.resources`, a `.resource_templates`;
nie są zwykłymi listami.

W katalogu głównym repozytorium uruchom
[wspólne testy Pythona](../../../tests/python/README.md).
Testy uruchamiają również klienta z innego katalogu roboczego.

Opcjonalne ćwiczenie z lokalnym wyszukiwaniem kodu opisano w
[wyszukiwaniu kodu przez stdio](./code-lookup/README.md). Pokazuje ono różnicę
między wyborem folderu, uprawnieniami procesu a udostępnianiem danych modelowi.

Wzorzec źródłowy: [transportach klienta oficjalnego SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Rozwiązywanie problemów

Jeśli klient nie może zaimportować `mcp`, aktywuj środowisko, w którym zainstalowano
wymagania. Jeśli wykrywanie się nie powiedzie, sprawdź komunikaty o błędach i upewnij się, że
pliki klienta i serwera znajdują się w tym katalogu rozwiązania.

## Sprawdź swoją wiedzę

Dlaczego ten klient wysyła jawne żądanie wykrywania? Sam tryb przypięty może
zwrócić buforowany, syntetyczny wynik zamiast kontaktować się z serwerem.

## Podsumowanie

Klient uruchamia serwer, wykrywa jego możliwości i wywołuje narzędzie.

## Co dalej

Przejdź do lekcji o [kliencie LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
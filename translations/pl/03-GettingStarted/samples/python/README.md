# Przykład kalkulatora MCP w Pythonie

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Użyj CPythona **3.13.17** oraz **mcp==2.3.0**.

Ten opcjonalny przykład towarzyszy lekcji [Twój pierwszy serwer](../../01-first-server/README.md).
Nie
wymaga usługi AI ani klucza API.

## Czego się nauczysz

Uruchom lokalny kalkulator i sprawdź, jak zgłasza nieprawidłowe dzielenie.

## Wymagania wstępne

Zapoznaj się z powyższą lekcją o pierwszym serwerze i użyj CPythona 3.13.17 z
SDK MCP dla Pythona.

## Konfiguracja i uruchamianie

Z tego katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

W systemie macOS lub Linux aktywuj środowisko za pomocą `source .venv/bin/activate`.
Serwer oczekuje na dane JSON-RPC na standardowym wejściu. Skonfiguruj nowoczesnego hosta MCP, podając
wykonywalny plik Pythona z tego środowiska oraz bezwzględną ścieżkę do skryptu.
To normalne, że proces czeka na klienta, zamiast wyświetlać stronę internetową.
Naciśnij Ctrl+C, aby go zatrzymać.

## Czego się nauczysz i co sprawdzisz

SDK generuje schematy dla `add`, `subtract`, `multiply`, oraz `divide`.
Każdy schemat opisuje oczekiwane dane wejściowe narzędzia. W przypadku stdio klient i
serwer komunikują się za pośrednictwem standardowego wejścia i wyjścia.
Dzielenie przez zero zwraca `isError: true`; nie jest to ciąg znaków, który wygląda na poprawny wynik.
Przykład korzysta z natywnego mechanizmu wykrywania i metadanych SDK, a nie z własnych
opakowań strumieni, które wstrzykują wersje lub przepisują odpowiedzi błędów.

Z katalogu głównego repozytorium:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Zobacz [wspólną macierz testów](../../tests/python/README.md) obejmującą komunikację protokołu
i ograniczenia. `test_calculator.py` działa również niezależnie z pytest.

## Rozwiązywanie problemów

Jeśli Python nie może zaimportować `mcp`, aktywuj środowisko wirtualne i zainstaluj
`requirements.txt` z katalogu tego przykładu. Jeśli brakuje `pytest` , zainstaluj
wymagania testowe podane powyżej. Host powinien uruchamiać serwer jako podproces
stdio, a nie łączyć się z portem HTTP.

Wzorzec źródłowy: [oficjalne narzędzia SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Sprawdź swoją wiedzę

Co się dzieje, gdy dzielnik wynosi zero? Narzędzie zwraca wynik błędu.

## Podsumowanie

Lokalny serwer udostępnia cztery narzędzia arytmetyczne i odrzuca dzielenie przez zero.

## Co dalej

Przejdź do [swojego pierwszego klienta](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
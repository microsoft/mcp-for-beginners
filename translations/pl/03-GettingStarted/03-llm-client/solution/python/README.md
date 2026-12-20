# Połącz model z narzędziami MCP

Ta lekcja jest zgodna z [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Połącz model z lokalnym kalkulatorem MCP za pomocą klienta Python.

## Czego się nauczysz

Pozwól modelowi wybrać narzędzie i zwrócić jego wynik, aby wykorzystać go w odpowiedzi końcowej.

## Wymagania wstępne

Użyj CPythona **3.13.17**, **mcp==2.3.0**, oraz **openai==3.44.0**.
Potrzebujesz dostawcy zgodnego z OpenAI i skonfigurowanego modelu.
Zapoznaj się z [przykładem klienta Python](../../../02-client/solution/python/README.md)
dotyczącym wyszukiwania i standardowych strumieni wejścia/wyjścia (standardowe wejście i wyjście).

## Konfiguracja i uruchomienie

W tym katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

W systemie macOS lub Linux użyj `source .venv/bin/activate` i
`[ -e .env ] || cp .env.example .env`. Krok kopiowania zachowuje istniejący
`.env` plik.
Uzupełnij `OPENAI_BASE_URL`, `OPENAI_API_KEY`oraz `OPENAI_MODEL` w `.env`.
Użyj punktu końcowego zgodnego z OpenAI, na przykład punktu końcowego zasobu Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`oraz nazwy wdrożonego modelu.
Nigdy nie zatwierdzaj do repozytorium `.env` ani nie wysyłaj poświadczeń dostawcy do serwera MCP.
Chroń ten plik; żądania do dostawcy mogą wiązać się z opłatami.
Dostawca otrzymuje prompt, opisy narzędzi i wyniki ich działania. Używaj
przykładów niezawierających danych wrażliwych i zapoznaj się z zasadami dostawcy dotyczącymi przetwarzania danych.

```powershell
python client.py
```

Sprawdź proponowaną nazwę narzędzia i argumenty, a następnie wpisz `y` aby zatwierdzić
wywołanie. Odmowa lub brak interaktywnego wejścia powoduje bezpieczne przerwanie działania bez wywołania
narzędzia. Klient wyświetla końcową odpowiedź modelu w `Add 2 to 20`. Poprawny
wynik obliczenia to `22`, ale sformułowanie odpowiedzi i zachowanie modelu mogą się różnić.

Klient uruchamia `server.py` za pośrednictwem stdio, jawnie wyszukuje nowoczesny
serwer, udostępnia modelowi schematy narzędzi, pyta o zgodę przed wykonaniem wybranego narzędzia MCP
i zwraca wynik działania narzędzia dostawcy, aby ten wygenerował odpowiedź końcową.
Nieznane nazwy narzędzi i nieprawidłowe argumenty JSON powodują jawny błąd.

## Rozwiązywanie problemów

Jeśli brakuje wymaganej `OPENAI_` zmiennej, sprawdź, czy w tym `.env` katalogu znajduje się plik
zawierający punkt końcowy, klucz API i nazwę wdrożonego modelu. Jeśli
dostawca odrzuca żądanie, sprawdź te wartości oraz
dostępność wdrożenia, nie udostępniając swojego klucza.

## Czego się nauczysz i co sprawdzisz

Model wybiera narzędzie, a klient MCP je wykonuje. Schemat narzędzia opisuje
jego parametry wejściowe. Zachowanie oryginalnego wywołania narzędzia przez asystenta i jego
`tool_call_id` (identyfikatora łączącego wynik z wywołaniem) w konwersacji z dostawcą
pozwala modelowi wykorzystać wynik zamiast go zgadywać.

Uruchom [wspólne testy języka Python](../../../tests/python/README.md) z
katalogu głównego repozytorium. Makieta dostawcy działająca offline wysyła żądania `add(2, 20)` za pośrednictwem
klienta rzeczywistego SDK i sprawdza, czy `22` wynik wraca do dostawcy.
Wykonanie na żywo w chmurze wymaga poświadczeń dostawcy i wdrożonego modelu.

Wzorzec źródłowy: [oficjalny klient SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Sprawdź swoją wiedzę

Który komponent wykonuje wybrane przez model narzędzie? Klient MCP wywołuje serwer MCP,
a następnie zwraca wynik modelowi.

## Podsumowanie

Klient wykonuje wybrane przez model narzędzie i zwraca jego wynik modelowi.

## Co dalej

Kontynuuj, [korzystając z serwera w VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
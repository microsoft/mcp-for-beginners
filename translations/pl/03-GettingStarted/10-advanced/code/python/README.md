# Rejestrowanie narzędzi Pythona za pomocą schematów

Ta lekcja jest zgodna ze specyfikacją [specyfikacja MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uruchom niskopoziomowy serwer Pythona, który opisuje i weryfikuje argumenty narzędzia.
Schemat opisuje oczekiwane nazwy i typy argumentów.

## Czego się nauczysz

Zarejestruj narzędzie ze schematem i wywołaj je z klienta MCP.

## Wymagania wstępne

Użyj implementacji CPython **3.13.17** oraz **mcp==2.3.0**.

## Konfiguracja i uruchomienie

Z tego katalogu:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

W systemie macOS lub Linux aktywuj środowisko poleceniem `source .venv/bin/activate`.
Klient uruchamia niskopoziomowy serwer stdio i wywołuje `add(5, 3)`.
Wynik wymienia narzędzie `add` i zawartość wyniku zawiera `8.0`.

## Czego się nauczysz

`tools/schema.py` definiuje model wejściowy za pomocą Pydantic, biblioteki do walidacji danych w
Pythonie;
`tools/add.py` łączy schemat z jego obsługą. Serwer udostępnia
kompletny `model_json_schema()` zamiast ręcznie odtwarzać schemat powodujący utratę informacji.
Rejestruje elementy SDK `on_*` i zwraca błędy narzędzia dla nieprawidłowych danych wejściowych.

Uruchom [wspólne testy Pythona](../../../tests/python/README.md) z katalogu
głównego repozytorium. Sprawdzają wykrywanie narzędzi, poprawne i nieprawidłowe wywołania, stabilność listy
oraz uruchamianie klienta poza tym katalogiem.

Wzorzec źródłowy: [oficjalny przewodnik po niskopoziomowym serwerze](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Rozwiązywanie problemów

Jeśli Python nie może zaimportować `mcp` ani `pydantic`, aktywuj środowisko wirtualne i
uruchom ponownie `python -m pip install -r requirements.txt` z tego katalogu.

## Sprawdź swoją wiedzę

Dlaczego należy podać kompletny schemat danych wejściowych? Informuje on klientów, jakie argumenty narzędzie
akceptuje, i umożliwia walidację.

## Podsumowanie

Serwer weryfikuje argumenty narzędzia na podstawie schematu i obsługuje każde wywołanie.

## Co dalej

Wróć do [zaawansowanej lekcji o serwerze](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
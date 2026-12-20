# Pierwszy serwer MCP w Pythonie

Ta lekcja jest zgodna ze specyfikacją [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zbuduj lokalny serwer udostępniający narzędzia arytmetyczne i zasób powitalny.
Serwer używa standardowego wejścia i wyjścia (stdio) do wymiany ustrukturyzowanych
komunikatów JSON-RPC z klientem.

## Czego się nauczysz

Uruchom serwer stdio i połącz klienta z jego narzędziami i zasobem.

## Wymagania wstępne

Użyj CPythona **3.13.17** i oficjalnego SDK Pythona **mcp==2.3.0**.

## Konfiguracja i uruchamianie

W tym katalogu utwórz i aktywuj środowisko wirtualne:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

W systemie macOS lub Linux aktywuj je za pomocą `source .venv/bin/activate` zamiast tego.
Serwer czeka na komunikaty JSON-RPC na stdin; bezczynny terminal jest normalnym widokiem.
Naciśnij Ctrl+C, aby go zatrzymać. Aby wypróbować przykładowego klienta, otwórz drugi terminal,
aktywuj to samo środowisko wirtualne i uruchom polecenie z tego katalogu:

```sh
python ../../../02-client/client_example_python.py
```

Klient uruchamia własny serwer, wykrywa go i wywołuje `add` oraz `subtract`,
a także odczytuje `greeting://World`. Jego dane wyjściowe zawierają wyniki `8` oraz `6` i
powitanie `Hello, World!`. Ścieżkę do serwera ustala niezależnie od bieżącego
katalogu. Po zakończeniu osobno zatrzymaj pierwszy serwer.

## Czego się nauczysz

`MCPServer` wyprowadza schematy narzędzi z podpowiedzi typów i rejestruje dynamiczny
szablon zasobu. Schemat opisuje oczekiwane dane wejściowe narzędzia; szablon zasobu
zawiera zmienną, taką jak `{name}` w `greeting://{name}`. Podpowiedź typu
na przykład `a: int`, deklaruje oczekiwany typ wartości w Pythonie. SDK obsługuje
wykrywanie, metadane żądania (informacje towarzyszące żądaniu)oraz błędy.
Nie jest potrzebny niestandardowy adapter strumienia protokołu ani uzgadnianie inicjalizacji.

Z głównego katalogu repozytorium postępuj zgodnie z instrukcjami
[dotyczącymi testów w Pythonie](../../../tests/python/README.md).
Testy sprawdzają rzeczywisty serwer stdio, oba narzędzia, szablon zasobu,
nieprawidłowe argumenty, deterministyczne listy, wskazówki dotyczące pamięci podręcznej i nieobsługiwane wersje.

Wzorzec źródłowy: [oficjalne pierwsze kroki z SDK](https://py.sdk.modelcontextprotocol.io/get-started/first-steps/).

## Rozwiązywanie problemów

Jeśli klient nie może zaimportować `mcp`, aktywuj środowisko, w którym zainstalowano
wymagane pakiety. Bezczynny serwer to normalne zjawisko, dopóki klient
nie wyśle żądania przez stdio.

## Sprawdź swoją wiedzę

Czy przykładowy klient potrzebuje serwera uruchomionego w pierwszym terminalu?
Nie. Uruchamia własny proces serwera.

## Podsumowanie

Serwer udostępnia przez stdio narzędzia arytmetyczne i zasób powitalny.

## Co dalej

Kontynuuj, tworząc [swojego pierwszego klienta](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
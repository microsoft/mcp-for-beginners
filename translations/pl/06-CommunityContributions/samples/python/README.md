# Lokalny przykład wkładu dotyczącego CSV

Ta lekcja jest zgodna ze specyfikacją [MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średniozaawansowany. **Szacowany czas:** 45–90 minut, bez konfiguracji i
pobierania zależności.

Ten serwer przygotowany na potrzeby programu nauczania wykorzystuje oficjalny pakiet SDK Python, aby zademonstrować
przydatny wkład, który nie wymaga bazy danych, modelu, klucza API ani usługi sieciowej.
Wykorzystuje `mcp==2.3.0` oraz CPython `3.13.17`. Minimalna wymagana wersja Pythona dla pakietu SDK
to 3.10; inne środowiska uruchomieniowe nie zostały w pełni sprawdzone na potrzeby tego przykładu.

## Co zrobisz

Uruchomisz klienta, który uruchamia lokalny serwer, wykrywa jego narzędzie i prosi je o
podsumowanie, filtrowanie i konwersję CSV (wartości rozdzielonych przecinkami) tekstu. Następnie zmienisz
filtr klienta i przewidzisz wynik. Potrzebna jest podstawowa znajomość Pythona, JSON-a,
terminala i wywoływania narzędzi MCP, którą zdobędziesz z
[lekcji społeczności](../../README.md).

Potrzebujesz lokalnej kopii tego repozytorium, CPythona `3.13.17`, terminala
oraz dostępu do sieci, aby zainstalować przypięte pakiety. Nie potrzebujesz konta ani klucza API.
Używaj danych syntetycznych: nie umieszczaj osobistych ani poufnych danych CSV w
przykładowym kodzie, publicznych zgłoszeniach ani dziennikach.

## Konfiguracja i uruchomienie

W katalogu głównym repozytorium przejdź do katalogu przykładu i utwórz odizolowane
środowisko Python. Instalacja pakietów wymaga dostępu do sieci; uruchomienie
przykładu — nie.

W Windows PowerShell, przy wybranym interpreterze CPython w `PATH`:

```powershell
Set-Location 06-CommunityContributions\samples\python
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe client.py
```

W systemie macOS lub Linux:

```bash
cd 06-CommunityContributions/samples/python
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
.venv/bin/python -m pytest -q
.venv/bin/python client.py
```

Przed kontynuowaniem sprawdź wyświetloną wersję. Testy i klient działały w
systemie Linux z CPythonem `3.13.17`. Dokładne kroki tworzenia nowego środowiska wirtualnego i
CPythona `3.13.17` w systemach macOS i Windows są **NIEZWERYFIKOWANE** ponieważ nie zostały
uruchomione. W systemie Windows z CPythonem `3.13.14`występowały sporadyczne przekroczenia limitu czasu wykrywania i
zamykania; nie muszą one oznaczać błędu konfiguracji.
Aby używać wyłącznie środowiska uruchomieniowego, zainstaluj `requirements.txt` zamiast tego; polecenie testowe
wymaga `requirements-test.txt`.

Klient uruchamia `csv_server.py` przy użyciu tego samego interpretera, wysyła rzeczywiste
`server/discover`, sprawdza i przyjmuje wynik, wyświetla narzędzie i wywołuje wszystkie
trzy operacje. Korzysta z przypiętej, nowoczesnej wersji; nie przechodzi na
starszy uścisk dłoni inicjalizacji. Błędy są propagowane, a nie wyświetlane
jako pomyślne wyniki. Serwer zapisuje komunikaty protokołu wyłącznie na stdout;
diagnostyka pakietu SDK trafia na stderr.

Dane wyjściowe JSON obejmują `protocol: "2026-07-28"`, narzędzie o nazwie
`csv_processor`, podsumowanie zawierające `rowCount: 2`, filtrowanie zwracające Grace z
Nowego Jorku oraz dwa przekonwertowane rekordy. `supported_versions` to rzeczywista
lista narzędzi udostępniana przez serwer, a nie wpisane na sztywno założenie, że obsługuje on
tylko jedną wersję.

## Wypróbuj inny filtr

1. Otwórz `client.py` w edytorze tekstu. Znajdź `filter_value="York"` i zmień
   `York` na `London`. Zapisz plik.
2. W katalogu przykładu ponownie uruchom klienta, używając tego samego interpretera:
   `.\.venv\Scripts\python.exe client.py` w PowerShell albo
   `.venv/bin/python client.py` w systemie macOS/lub Linux.
3. W `results.filter`oczekuj, że `filteredRowCount` będzie mieć wartość `1` a `data` wartość
   będzie obejmować Adę z Londynu zamiast Grace z Nowego Jorku. Podsumowanie i
   konwersja nadal będą zawierać oba rekordy.
4. Przywróć `London` wartość `York` i zapisz plik. Ponownie uruchom klienta i testy, aby
   przywrócić i sprawdzić pierwotny przykład.

Dlaczego filtr dopasował Londyn? Sprawdza, czy wartość filtra występuje
jako rozróżniający wielkość liter dosłowny podciąg w polu `city` .

## Rozwiązywanie problemów

- **Wersja Pythona jest inna lub nie znaleziono polecenia:** zainstaluj CPythona
  `3.13.17` i upewnij się, że interpreter z numerem wersji znajduje się w ścieżce terminala.
  Odtwórz środowisko wirtualne przy użyciu tego interpretera.
- **Instalacja pakietu nie powiodła się:** sprawdź dostęp do sieci i ponownie uruchom polecenie instalacji
  z tego katalogu. Wymagania testów również instalują pakiet SDK.
- **`No module named mcp` lub `pytest`:** użyj Pythona ze środowiska wirtualnego
  pokazanego powyżej i zainstaluj `requirements-test.txt` w tym środowisku.
- **`server/discover` przekracza limit czasu:** sprawdź, czy środowisko wirtualne korzysta z
  udokumentowanej wersji Pythona i zależności, a następnie ponów próbę. Klient czeka
  dziesięć sekund na odpowiedź; powolne uruchamianie serwera może przekroczyć ten limit.
- **Błąd dotyczący nagłówków CSV lub liczby pól w wierszu:** podaj niepuste, unikatowe nagłówki
  i taką samą liczbę pól w każdym wierszu. Zobacz ograniczenia poniżej.
- **Klient lub testy nie działają po eksperymencie z filtrem:** przywróć `York` w
  `client.py`; test klienta opisanego w dokumentacji oczekuje pierwotnego przykładu.

## Kontrakt narzędzia

Wszystkie wywołania wymagają `csv_data` (tekstu CSV) oraz `operation`.

| Operacja | Dodatkowe argumenty | Wynik strukturalny |
| --- | --- | --- |
| `summary` | Brak | Kolumny, liczba rekordów i pierwszych pięć przykładowych wierszy |
| `filter` | `filter_column`, `filter_value` | Liczby rekordów i pasujące rekordy |
| `convert` | Brak | `columns`, `rowCount`, wszystkie wiersze w `data` |

Pola podsumowania to `columns`, `columnCount`, `rowCount`oraz `sampleRows`.
Pola filtrowania to `originalRowCount`, `filteredRowCount`oraz `data`.

Filtrowanie polega na dopasowaniu **dosłownego podciągu** z rozróżnianiem wielkości liter, a nie wyrażenia
regularnego. Pusta wartość filtra pasuje do każdego wiersza. Argumenty filtrowania w
innej operacji powodują błędy. Konwersja zachowuje wartości jako ciągi znaków,
w tym identyfikatory, takie jak `"001"`. Plik CSV zawierający wyłącznie nagłówki jest prawidłowy i zwraca
brak wierszy danych.

Serwer akceptuje maksymalnie 16 384 bajty UTF-8, 100 wierszy danych i 32 kolumny.
Nagłówki muszą być niepuste i unikatowe, a każdy rekord musi mieć tyle samo pól, co
nagłówek. Obsługiwane są cytowane przecinki i znaki nowej linii. Puste rekordy bez pól
są odrzucane jako niezgodne z wymaganą szerokością. Brakujące dane wejściowe, nieobsługiwane operacje,
nieprawidłowy CSV i przekroczenie limitów powodują widoczne wyniki błędów narzędzia.

Serwer nie akceptuje adresów URL, nie otwiera plików, nie oblicza formuł ani nie ustala
typów danych liczbowych. Konwersja zwraca rekordy zgodne z JSON-em; nie
eksportuje arkusza kalkulacyjnego. Są to ograniczenia na poziomie aplikacji, a nie
limity rozmiaru wiadomości ani częstotliwości na poziomie transportu. Host nadal powinien ograniczać przychodzące wiadomości,
współbieżność i łączne zasoby procesów. To lokalne ćwiczenie nie
demonstruje zdalnego wdrażania HTTP, uwierzytelniania, publikowania w rejestrze
ani integracji z interfejsem hosta.

## Testy

`python -m pytest -q` sprawdzają działanie zainstalowanego oficjalnego pakietu SDK za pomocą rzeczywistego podprocesu
stdio, a nie transportu zastępczego. Obejmują wykrywanie, wygenerowany schemat
danych wejściowych, wszystkie trzy operacje, filtrowanie dosłowne, cytowane pola, zachowane
wartości tekstowe, puste wyniki, nieprawidłowe dane wejściowe, dokładne limity i ich
przekroczenia oraz klienta opisanego w dokumentacji. Test surowego protokołu weryfikuje nowoczesne
metadane, kompletne obwiednie wyników oraz odrzucanie nieobsługiwanych wersji
bez wysyłania `initialize`.

Nie ma etapu kompilacji ani/budowania dla tych plików źródłowych Pythona. Instalacja,
importy, testy i kompleksowe uruchomienie klienta to odpowiednie wykonywalne
kontrole; nie jest to kompilacja dystrybucji pakietu.

## Materiały źródłowe

Obsługa CSV to kod przygotowany na potrzeby programu nauczania, a nie wbudowana standardowa biblioteka MCP.
Informacje o użytych tu interfejsach API pakietu SDK znajdziesz w:

- [`README.md`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/README.md):
  `MCPServer`, `@mcp.tool()`, schematach wyprowadzanych z typów i oficjalnej nazwie pakietu.
- [`src/mcp/server/mcpserver/server.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py):
  rejestracji narzędzi i obsłudze stdio.
- [`src/mcp/server/mcpserver/exceptions.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/exceptions.py):
  `ToolError` widocznych błędów aplikacji.
- [`src/mcp/client/client.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py):
  przypiętym trybie klienta i typowanym wykrywaniu/listowaniu/wyników wywołań.
- [`src/mcp/client/session.py`](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py):
  `send_discover` oraz `adopt`.

Dokumentacja protokołu:
[wersjonowanie MCP i zgodność](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

## Najważniejsze wnioski

Klient wykrywa lokalne narzędzie i wywołuje je, przekazując tekst CSV. Serwer
zwraca ustrukturyzowane wyniki, zachowuje ciągi znaków i odrzuca nieprawidłowe dane wejściowe.

## Co dalej

Wróć do [lekcji społeczności](../../README.md), lub przejdź dalej do
[Lekcji z wczesnego wdrażania](../../../07-LessonsfromEarlyAdoption/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
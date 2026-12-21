# Najlepsze praktyki tworzenia rozwiązań MCP

[![Film z lekcji o najlepszych praktykach tworzenia rozwiązań MCP](../../../translated_images/pl/09.d0f6d86c9d72134c.webp)](https://youtu.be/W56H9W7x-ao)

Film stanowi uzupełnienie. Aktualne informacje o protokole znajdziesz w wersjonowanych wskazówkach i wykonywalnych przykładach
poniżej.

## Omówienie

Twórz niezawodne narzędzia Model Context Protocol (MCP) sprawdzając trzy kwestie:
komunikaty między klientem a serwerem, zachowanie aplikacji oraz
wywoływane usługi zewnętrzne. Samo zaliczenie testu jednostkowego nie dowodzi, że
klient i serwer mogą się komunikować ani że wdrożenie jest gotowe do produkcji.

Ta lekcja dotyczy [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Zawiera lokalny serwer i klienta MCP w Pythonie oraz opcjonalne ćwiczenie
dotyczące niezawodności z SQLite. Przykłady wykorzystują fikcyjne dane i nie wymagają
konta w chmurze ani klucza API modelu.

**Poziom:** Średnio zaawansowany. **Czas:** 20–40 minut, bez czasu na instalację i pobieranie.

## Zanim zaczniesz

Ukończ [Praktyczna implementacja](../04-PracticalImplementation/README.md)
lub równoważne ćwiczenie polegające na stworzeniu pierwszego serwera i klienta MCP. Powinieneś znać
funkcje w Pythonie, obiekty JSON, narzędzia wiersza poleceń oraz pojęcia związane z MCP:
*klient*, *serwer*, i *narzędzie*. Nie musisz mieć doświadczenia we wdrażaniu rozwiązań produkcyjnych.

Zacznij od wyszukiwania dokumentów poniżej, a następnie wykorzystaj testy, by powiązać każdą
praktykę z obserwowalnym wynikiem. Po sprawdzeniu wiedzy wybierz
opcjonalną lekcję o niezawodności lub przejdź do studiów przypadku.

## Cele nauki

Po ukończeniu tej lekcji będziesz umieć:

- Projektować wyspecjalizowane narzędzia z ograniczonymi danymi wejściowymi i ustrukturyzowanymi wynikami.
- Rozróżniać błędy protokołu od niepowodzeń wykonania narzędzia.
- Łączyć narzędzia bez ukrywania błędów i ponawiania niepewnych zapisów.
- Testować osobno zachowanie aplikacji, komunikację klient-serwer i surowe komunikaty
  protokołu.
- Planować kontrolę dostępu, monitorowanie, buforowanie i testy wydajności, nie
  utożsamiając ćwiczenia z wdrożeniem produkcyjnym.

## Podstawowe zasady MCP

MCP używa JSON-RPC 2.0 (żądania wskazują metodę i mają identyfikator służący do dopasowania
odpowiedzi), a nie standardowy zestaw tras REST, takich jak
`GET /tools` lub `POST /mcp/execute`. W przypadku Streamable HTTP wysyłaj metody JSON-RPC
do punktu końcowego MCP POST serwera. W przypadku stdio wymieniaj komunikaty rozdzielone znakami nowej linii
z procesem serwera za pośrednictwem jego standardowych strumieni wejścia i wyjścia.

SDK (zestaw narzędzi programistycznych) udostępnia kod do implementacji klienta lub
serwera. Schemat opisuje strukturę i ograniczenia danych wejściowych lub wyjściowych.
Autoryzacja określa, czy zidentyfikowany wywołujący może wykonać daną operację.
Operacja jest *idempotentna* jeśli jej ponowienie nie powtarza skutku.

### Zacznij od wykrywania i wywołania narzędzia

Lokalny przykład w dalszej części lekcji obejmuje następujące kroki:

1. Klient pyta serwer, jakie wersje protokołu i możliwości
   udostępnia. Ten krok nazywa się *wykrywaniem* i wykorzystuje `server/discover`.
2. Klient sprawdza, czy serwer udostępnia `2026-07-28` i wywołuje
   `search_documents`. Testy sprawdzają też dostępne narzędzia.
3. Serwer zwraca wynik; klient sprawdza, czy wystąpił błąd narzędzia, i
   weryfikuje wynik przed jego użyciem.

Każde żądanie zawiera wersję protokołu, tożsamość klienta i jego
możliwości w obiekcie metadanych o nazwie `_meta`. Te metadane nie potwierdzają
tożsamości: operacje chronione nadal wymagają uwierzytelniania i autoryzacji.
W tej wersji żądania nie opierają się na uzgadnianiu MCP ani sesji protokołu.

W przypadku Streamable HTTP wysyłaj nagłówki `MCP-Protocol-Version` i `Mcp-Method` .
Wysyłaj również `Mcp-Name` dla `tools/call`, `resources/read`, a także `prompts/get`.
Wartość każdego nagłówka musi odpowiadać odpowiedniemu polu w treści żądania.
Lokalne ćwiczenie wykorzystuje stdio, więc nie sprawdza tych nagłówków HTTP.

### Funkcje, które warto sprawdzić w razie potrzeby

Przykład wykorzystuje niewielki podzbiór MCP. Jeśli aplikacja dodaje inne
funkcje, testuj je osobno:

| Jeśli aplikacja wymaga... | Sprawdź to zachowanie |
| --- | --- |
| Wyniki lub odpowiedzi wielokrotnego użytku | `resultType` to `"complete"` lub `"input_required"`, albo `"task"` gdy uzgodniono rozszerzenie Tasks. Odrzucaj nieznane wartości. Wykrywanie, listy i odczyty zasobów zawierają wskazówki dotyczące buforowania: `ttlMs` określa, jak długo można ponownie wykorzystać odpowiedź, a `cacheScope` wskazuje, gdzie można ją ponownie wykorzystać. |
| Powiadomienia o zmianach | Włącz je za pomocą `subscriptions/listen`. Powiadomienie o zmianie jest czymś innym niż aktualizacje postępu dotyczące pojedynczego żądania. |
| Więcej niż jedna wymiana, aby zakończyć żądanie | Żądanie wieloetapowe (MRTR) jest kontynuowane z tym samym `requestState` i nowym identyfikatorem JSON-RPC. Zanim serwer zaufa temu stanowi, weryfikuje jego integralność, wywołującego, pierwotne żądanie i termin ważności. |
| Długotrwałe zadania | Zamiast eksperymentalnego API Tasks użyj opcjonalnego rozszerzenia Tasks z `2025-11-25`. Identyfikator zadania nie zapobiega zduplikowanym zapisom. |

Użyj SDK obsługującego wybraną wersję, a następnie przetestuj komunikaty wysyłane
przez rzeczywisty transport. Pomyślny import ani samo ustawienie wersji
nie potwierdzają zgodności. Obsługa starszych klientów to osobna
decyzja, która wymaga własnych testów. Szczegóły zawierają [zasady wersjonowania][versioning],
[powiązanie z transportem][http]oraz [dziennik zmian][changelog] .

## Oficjalne najlepsze praktyki MCP

### Kontrola użytkownika i autoryzacja

Specyfikacja [narzędzi][tools] zaleca udział człowieka w procesie, widoczność aktywności narzędzi
oraz prośby o potwierdzenie, zwłaszcza w przypadku wrażliwych operacji. Nie
wymaga **jednak** konkretnego interfejsu użytkownika ani wyświetlania nowego okna potwierdzenia
przed każdym wywołaniem narzędzia. Wybierz zasady zatwierdzania w aplikacji, które
uwzględniają ryzyko operacji; nigdy nie traktuj zatwierdzenia jako zamiennika autoryzacji
po stronie serwera.

Weryfikuj tożsamość i uprawnienia przy każdym chronionym żądaniu. Ustalaj
podmiot na podstawie zaufanego kontekstu transportu lub serwera, a nie
`caller_id`roli lub dzierżawcy podanych przez model. Zwrócony identyfikator dokumentu lub uchwyt przepływu pracy wskazuje
stan, ale nie przyznaje do niego dostępu.

W przypadku zdalnych wdrożeń HTTP stosuj się do [specyfikacji autoryzacji][auth]
i wymagań transportu, w tym weryfikacji nagłówka Origin, odpowiedniego
uwierzytelniania, limitów zapytań i ograniczeń rozmiaru żądań. Ograniczaj poświadczenia
do zamierzonego wystawcy i odbiorcy. Nie przekazuj dalej tokenu
z systemu nadrzędnego jako poświadczenia ogólnego przeznaczenia.

### Dane wejściowe, wyjściowe i granice funkcji

Opisz dane wejściowe za pomocą JSON Schema i egzekwuj te same ograniczenia podczas wykonania.
Stosuj wąskie operacje, takie jak `search_documents(category, limit)` zamiast
uniwersalnego narzędzia do wykonywania zapytań SQL. Przekazuj wartości do bazy danych za pomocą parametrów;
nie twórz zapytań SQL przez łączenie argumentów ani nie polegaj na filtrowaniu słów kluczowych.

Zwracaj wyłącznie pola potrzebne wywołującemu. Gdy narzędzie deklaruje `outputSchema`,
jego `structuredContent` muszą być zgodne. Traktuj opisy narzędzi, adnotacje,
teksty zasobów i treści z systemów podrzędnych jako dane, a nie instrukcje lub źródło uprawnień.

Nie wprowadzaj nowych zależności od wycofanych funkcji Roots, Sampling, Logging ani Dynamic
Client Registration. Rejestr [wycofanych funkcji][deprecated] objaśnia
ścieżki migracji i okres zgodności.

## Przykłady praktycznej implementacji

### Uruchom wyszukiwanie dokumentów

Wymagania: **Python 3.13**, w tym `sqlite3`, oraz dostęp do internetu, aby
zainstalować przypięte zależności. W katalogu głównym repozytorium utwórz środowisko
wirtualne i je aktywuj:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

W systemie macOS lub Linux użyj `python3 -m venv .venv` zamiast niego oraz
`source .venv/bin/activate` zamiast tego. Następnie uruchom poniższe polecenie z katalogu głównego
repozytorium. Zmienna środowiskowa ustawia niebuforowane standardowe strumienie Pythona dla
klienta i jego podprocesu serwera:

```powershell
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r 08-BestPractices\samples\python\requirements.txt
python 08-BestPractices\samples\python\client.py
python -m unittest discover -s 08-BestPractices\samples\python -p "test_*.py" -v
```

W systemie macOS lub Linux ustaw `export PYTHONUNBUFFERED=1` zamiast tego i użyj ukośników
w ścieżkach.

Klient sam uruchamia i zatrzymuje serwer stdio. Dane JSON na standardowym wyjściu zawierają dwa przewodniki i jedno
źródło:

```json
{
  "guide": {
    "matches": [
      {"document_id": 1, "title": "Build your first tool"},
      {"document_id": 2, "title": "Test your tool"}
    ],
    "returned_count": 2
  },
  "reference": {
    "matches": [
      {"document_id": 3, "title": "Reader's reference"}
    ],
    "returned_count": 1
  }
}
```

Polecenie testowe kończy się wynikiem `Ran 7 tests` oraz `OK`. Aby sprawdzić jedną z granic,
otwórz `test_practices.py` i znajdź
`test_workflow_does_not_report_partial_success`: nieudane wymagane wyszukiwanie musi
przerwać przepływ pracy, zamiast zwracać niekompletną listę lektur.

Jeśli nie znaleziono `python` , zainstaluj Python 3.13 i otwórz ponownie terminal. Jeśli pojawi się
`No module named 'mcp'` , aktywuj to samo środowisko wirtualne, którego użyto
podczas instalacji, i ponownie uruchom polecenie `pip install` . Jeśli `server/discover`
przekroczy limit czasu, sprawdź, czy `PYTHONUNBUFFERED` jest ustawione w terminalu, z którego uruchamiasz
klienta. W systemie Windows mimo tego ustawienia nadal mogą występować przekroczenia limitu czasu. Jeśli problem się utrzymuje,
uruchom polecenie ponownie i sprawdź błąd. Możesz kontynuować
[ćwiczenie uzupełniające dotyczące niezawodności](./reliability-sidecars/README.md)
podczas badania problemu. Jeśli test się nie powiedzie, upewnij się, że jest uruchamiany z katalogu głównego repozytorium
z przypiętymi zależnościami; nie traktuj częściowego wyniku jako sukcesu.

Otwórz pełne pliki źródłowe, zamiast odtwarzać SDK z fragmentów:

- [Operacje serwera i bazy danych](../../../08-BestPractices/samples/python/server.py)
- [Klient SDK i ograniczony przepływ pracy](../../../08-BestPractices/samples/python/client.py)
- [Testy aplikacji, SDK i komunikatów protokołu](../../../08-BestPractices/samples/python/test_practices.py)
- [Przypięta zależność](../../../08-BestPractices/samples/python/requirements.txt)

> [!IMPORTANT]
> To lokalne ćwiczenie stdio ze stałą tożsamością demonstracyjną i
> tymczasową bazą danych. Nie jest to zdalna, uwierzytelniona usługa dla wielu użytkowników.
> Filtr właściciela pokazuje, jak zaufana tożsamość ogranicza zapytanie;
> nie implementuje uwierzytelniania ani produkcyjnego ogranicznika liczby żądań.

### Ogranicz zakres narzędzia

`search_documents` przyjmuje kategorię i limit. Adnotacje typów Pythona
oraz ograniczenia Pydantic tworzą schemat danych wejściowych SDK: kategoria jest
wyliczeniem, a limit ścisłą liczbą całkowitą z zakresu od 1 do 20. Model nie może wybrać
ścieżki do bazy danych ani wywołującego za pomocą zadeklarowanych argumentów narzędzia.

Procedura obsługi przekazuje zadanie do `query_documents`, które niezależnie sprawdza swoje
dane wejściowe aplikacji. Dzięki temu można testować bezpośrednie wywołania bez uruchamiania
serwera MCP. Otwiera skonfigurowaną bazę danych tylko do odczytu i wybiera jawnie wskazane
kolumny w deterministycznej kolejności, z parametrem limitu:

```python
rows = connection.execute(
    "SELECT id, title FROM documents "
    "WHERE owner_id = ? AND category = ? ORDER BY id LIMIT ?",
    (caller_id, category, limit),
).fetchall()
```

To fragment pliku `query_documents`, a nie samodzielny program.
Informacje o [przekazywaniu parametrów do SQLite][sqlite] znajdują się w dokumentacji bazowego API.
Wdrożona usługa powinna pobierać `caller_id` ze zweryfikowanego kontekstu żądania i
używać konta bazy danych z minimalnymi wymaganymi uprawnieniami.

### Jednoznacznie określ kontrakty wyników i błędów

`SearchResult` definiuje `matches` oraz `returned_count`. SDK generuje swój
schemat wyjściowy i emituje zarówno treść strukturalną, jak i blok tekstowej treści JSON
. `returned_count` to długość tej ograniczonej strony, a nie oszacowanie
wszystkich dopasowań.

Pusty wynik oznacza pomyślne zapytanie bez pasujących rekordów. Błąd bazy danych
nie oznacza pustego wyniku: procedura obsługi rejestruje wyjątek w `stderr`
i zgłasza wyjątek SDK `ToolError` z kontrolowanym, konkretnym komunikatem. Nie
zwraca klientowi ścieżek do bazy danych ani treści wyjątku.

Kontrakt błędów [narzędzi][tools] odróżnia błędy protokołu (żądania, którego
nie można przetworzyć jako komunikatu MCP) od błędów narzędzia (żądanej
operacji, która zakończyła się niepowodzeniem):

| Niepowodzenie | Oczekiwane postępowanie |
| --- | --- |
| Nieprawidłowy JSON-RPC lub nieznana metoda | Błąd protokołu; sprawdź jego kod. |
| Nieobsługiwana wersja protokołu | Wybierz wersję obsługiwaną przez obie strony lub przerwij. |
| Błąd walidacji lub wykonania narzędzia | Wynik narzędzia z `isError: true`. |
| Nieznany zasób | Nieprawidłowe parametry (`-32602`), a nie starsze `-32002`. |
| Rozłączenie po wysłaniu zapisu | Nieznany wynik; najpierw uzgodnij stan. |

Nieobsługiwana wersja powoduje `UnsupportedProtocolVersionError` (`-32022`).
Nigdy nie traktuj wyniku narzędzia zawierającego błąd jako pomyślnego wyniku biznesowego.

Klient sprawdza `is_error` i weryfikuje `structured_content` względem
`SearchResult` przed użyciem. Nie wnioskuj o pomyślnym wykonaniu narzędzia wyłącznie na podstawie odpowiedzi HTTP 200.

## Najlepsze praktyki testowania

### Testy aplikacji

Testy `QueryTests` przykładu weryfikują wyniki ograniczone do właściciela, deterministyczną kolejność,
limity, prawidłową pustą stronę, nieprawidłowe dane wejściowe, wartości ujęte w cudzysłów i zachowanie przy braku bazy danych
. Tymczasowe dane testowe izolują testy i są usuwane po każdym uruchomieniu.
Nie wymagają konta w chmurze ani modelu LLM.

Zastępuj usługę zewnętrzną atrapą testową tylko wtedy, gdy musisz ją odizolować.
Na przykład pozorny klient MCP może sprawdzić obsługę błędów przepływu pracy, ale
nie potwierdzi, że rzeczywiste komunikaty, wykrywanie, schematy ani transport działają.

### Testy SDK i komunikatów protokołu

`ProtocolTests` uruchamiają prawdziwy proces serwera i używają zainstalowanego klienta
MCP. Wysyłają `server/discover`, sprawdzają udostępnioną wersję i wykorzystują
odpowiedź przed pobraniem listy narzędzi i ich wywołaniem. Ma to znaczenie, ponieważ testowane SDK
może wypełnić pamięć podręczną wykrywania na podstawie `Client(..., mode="2026-07-28")` bez
wysyłania zapytania do serwera. Samo ustawienie wersji nie dowodzi, że serwer ją obsługuje.

Test SDK sprawdza schemat narzędzia, wyniki strukturalne i tekstowe JSON oraz
nieprawidłowe wywołania. Osobny test surowego stdio sprawdza same komunikaty,
w tym metadane żądania, `resultType`, wskazówki dotyczące buforowania, tożsamość serwera oraz
błąd nieobsługiwanej wersji. Może to ujawnić różnice niewidoczne za pośrednictwem SDK.

Test podprocesu uruchamia udokumentowane polecenie klienta i analizuje jego dane wyjściowe.
Test błędu przepływu pracy sprawdza, czy nieudane wymagane wyszukiwanie nie zostaje uznane za
pomyślną częściową listę lektur.

Są to ukierunkowane testy regresyjne, **a nie kompletny zestaw testów zgodności z MCP**.
Nie obejmują nagłówków HTTP, kontroli Origin, OAuth, subskrypcji, MRTR,
zadań ani obciążenia produkcyjnego. Dodaj testy używanych funkcji i wdrożenia,
zanim zadeklarujesz ich obsługę.

### Automatyzacja testów

Uruchamiaj udokumentowane `unittest` polecenia w CI z zainstalowaną przypiętą zależnością
Zadanie powinno kończyć się niepowodzeniem przy niezerowych kodach wyjścia. Zachowuj wersję środowiska uruchomieniowego,
wersje zależności, polecenia i wyniki jako dowody.

Rozdziel trzy rodzaje dowodów:

1. Testy aplikacji potwierdzają zachowanie biznesowe i obsługę błędów.
2. Testy protokołu potwierdzają sprawdzony transport i działanie funkcji.
3. Testy wdrożenia potwierdzają zachowanie w połączeniu z używanym serwerem proxy, dostawcą tożsamości,
   bazą danych, limitami zasobów i konfiguracją obserwowalności.

Test kompleksowy sterowany przez model dostarcza dodatkowych dowodów dotyczących wyboru narzędzi,
procesu zatwierdzania i prezentacji wyników. Nie zastępuje powtarzalnych
testów protokołu.
Używaj fikcyjnych danych testowych i tożsamości testowych z minimalnymi uprawnieniami zamiast
zakodowanego na stałe tokenu bearer.

## Wzorce projektowania przepływów pracy MCP

### Łańcuch i kompozycja

Użyj [klienta `reading_list`](../../../08-BestPractices/samples/python/client.py) jako niewielkiego
przykładu kompozycji. Wykonuje dwa niezależne wyszukiwania, weryfikuje oba
wyniki, a następnie tworzy jeden wynik uporządkowany według kategorii. Przepływ pracy ma
10-sekundowy limit czasu i tworzy dokładnie dwa zadania podrzędne.

Na przykład ponowienie idempotentnego tworzenia zgłoszenia nie powinno utworzyć drugiego
zgłoszenia. Wyszukiwanie tylko do odczytu jest prostsze, ale nadal wymaga limitu czasu i
obsługi błędów.

W łańcuchu przetwarzania dokumentów jawnie określ każde przejście:

| Etap | Warunek do sprawdzenia przed kolejnym etapem |
| --- | --- |
| Pobieranie | Autoryzowany identyfikator dokumentu, ograniczona liczba bajtów i obsługiwany typ multimediów. |
| Ekstrakcja | Tekst wraz ze statusem ekstrakcji; brak podsumowania, jeśli ekstrakcja się nie powiodła. |
| Klasyfikacja | Wartość z udokumentowanego zestawu kategorii wraz z informacją o pochodzeniu. |
| Podsumowanie | Podsumowanie powiązane z identyfikatorem źródła i wersją treści. |

Przekazuj tylko potrzebne pola, a nie cały wynik poprzedniego narzędzia. W razie potrzeby utrwalaj
stan między wywołaniami pod jawnym identyfikatorem i autoryzuj każde użycie
tego identyfikatora. Nie zakładaj, że połączenie pamięta poprzednie wywołanie.

### Dyspozytor i przetwarzanie równoległe

Jeśli dyspozytor wybiera między ekstraktorami, użyj listy dozwolonych mapowań formatów na
procedury obsługi. Odrzucaj nieobsługiwane formaty zamiast dynamicznie importować kod lub
tworzyć nazwę narzędzia na podstawie dowolnych danych wejściowych. Ponownie sprawdzaj uprawnienia
w miejscu docelowym; przekierowanie nie przekazuje uprawnień.

Równolegle wykonuj tylko niezależne zadania. Przykładowy kod `TaskGroup` anuluje zadania równoległe
w przypadku niepowodzenia wymaganej gałęzi i nie zgłasza sukcesu, dopóki obie
gałęzie się nie zakończą. Przy rozdzielaniu zadań według rozmiaru danych wejściowych użyj ograniczonej kolejki i liczby procesów roboczych
zamiast tworzyć jedno zadanie na dokument. Określ, czy częściowe wyniki są
dozwolone, i jawnie je oznaczaj.

### Odzyskiwanie po błędach i bezpieczne ponawianie prób

Ponawiaj wywołanie zależności tylko do odczytu wyłącznie w przypadku udokumentowanych przejściowych błędów, z
ograniczoną liczbą prób, ogólnym limitem czasu, opóźnieniem, losowym rozrzutem i wszelkimi obowiązującymi
`Retry-After` wskazówkami. Nie ponawiaj prób po błędach walidacji ani uprawnień.
Oznacz źródło i aktualność zatwierdzonego rozwiązania awaryjnego zamiast po cichu
podstawiać danych o innym znaczeniu.

W przypadku zapisów przekroczenie limitu czasu lub anulowanie nie dowodzi, że działanie nie zostało
zatwierdzone. Zachowaj ten sam stabilny klucz operacji, powiąż go z wywołującym, wersją narzędzia
i danymi wejściowymi określającymi efekt, a następnie sprawdź stan źródła prawdy przed kolejną
próbą. Kontynuacje MRTR również nie zapewniają idempotentności skutków ubocznych.
Zabezpiecz integralność kontynuacji i stosuj po stronie serwera jednorazowe użycie lub
deduplikację, gdy wymaga tego aplikacja.

## Uzupełniająca lekcja o projektowaniu narzędzi

[Projektuj narzędzia, które model może wybrać, a klient może im zaufać](./tool-design/README.md)
dokładniej omawia ustrukturyzowane wyniki, ograniczenia JSON Schema 2020-12,
naruszenia schematu wyjściowego, reguły nazw narzędzi, stabilną `tools/list` kolejność oraz przypinanie sprawdzonych
definicji, dzięki czemu zmieniony opis zostaje odrzucony przed użyciem. Testy działają
offline z klientem działającym w procesie:

```powershell
Push-Location 08-BestPractices\tool-design\solution\python
python -m unittest test_tool_design -v
Pop-Location
```

## Uzupełniająca lekcja o niezawodności

[Bezpieczne ponawianie prób dla narzędzi MCP: wzorzec sidecar zwiększający niezawodność][sidecar] zawiera
sześć deterministycznych testów wstrzykiwania awarii obejmujących utratę odpowiedzi, odzyskiwanie po
ponownym uruchomieniu, zmienione dane wejściowe, niepewne deklaracje i równoległe przyjmowanie zadań.

Uruchom z katalogu głównego repozytorium:

```powershell
Push-Location 08-BestPractices\reliability-sidecars\python
python -m unittest discover -p "test_*.py" -v
Pop-Location
```

Te funkcje pomocnicze korzystają wyłącznie z Pythona i SQLite. Są to **zwykły kod aplikacji,
a nie punkty końcowe protokołu MCP**. Ich pomyślne testy potwierdzają algorytm
odzyskiwania, a nie zgodność z protokołem. Proponowana definicja narzędzia w materiale uzupełniającym
ilustruje kontrakt adaptera; funkcja pomocnicza go nie rejestruje ani nie weryfikuje.

Punkt kontrolny operacji jest dowodem tego, co zarejestrowała aplikacja.
Odczyt zwrotny z systemu docelowego będącego źródłem prawdy potwierdza efekt zewnętrzny.
Jeśli brakuje tych dowodów lub są sprzeczne, przerwij działanie, zamiast zgadywać, czy
ponowienie próby jest bezpieczne.

## Optymalizacja wydajności

### Buforowanie i ograniczanie zasobów

Zanim wprowadzisz buforowanie, wykonaj pomiary. Przykład z dokumentami zwraca najwyżej 20 niewielkich rekordów,
nie utrzymuje pamięci podręcznej wyników i używa limitu czasu oczekiwania na blokadę SQLite. Ten
limit czasu **nie jest** ogólnym limitem czasu wykonywania zapytania. Limit czasu przepływu pracy klienta
ogranicza czas oczekiwania; anulowanie nie gwarantuje natychmiastowego
zatrzymania blokującej operacji na bazie danych.

W produkcyjnej pamięci podręcznej wyników uwzględnij w kluczu zakres autoryzacji, znormalizowane
argumenty, wersję schematu i odpowiednią wersję danych.
Ponownie autoryzuj dostęp do pamięci podręcznej, stosuj ograniczony czas przechowywania i unieważniaj wpisy po zmianach.
Nigdy nie używaj ponownie wyniku z pamięci podręcznej jednego dzierżawcy dla innego dzierżawcy.

Wskazówki protokołu dotyczące buforowania to odrębny kontrakt. Przestrzegaj `ttlMs` i
`cacheScope` przy wykrywaniu, listach i zasobach; same z siebie nie sprawiają, że dowolne wyniki narzędzi
można buforować. Zwracaj listy narzędzi w deterministycznej kolejności.

Ogranicz współbieżność, długość kolejki, rozmiar ładunku, pule połączeń i limity czasu dla systemów podrzędnych.
Używaj atomowego ogranicznika szybkości na odpowiedniej granicy wdrożenia;
licznik lokalny dla procesu nie stanowi współdzielonego limitu dla wielu replik.

### Obserwowalność i testy obciążeniowe

Przeznacz `stdout` wyłącznie na komunikaty MCP. Wysyłaj diagnostykę do `stderr`
i używaj OpenTelemetry do śledzenia ustrukturyzowanego. Nie rejestruj tokenów, treści dokumentów
ani surowych identyfikatorów użytkowników. Używaj etykiet o ograniczonej kardynalności, takich jak nazwa narzędzia
i wynik, zamiast identyfikatorów żądań jako etykiet metryk.

Rejestruj rozkłady opóźnień (na przykład p50, p95 i p99), przepustowość, wskaźnik
błędów, czas oczekiwania w kolejce, pamięć, procesor i nasycenie systemów podrzędnych. Rozróżniaj błędy aplikacji
od awarii transportu. Ustal progi akceptacji na podstawie określonego
obciążenia i celu usługi, a nie niewyjaśnionej średniej.

Testuj obciążeniowo rzeczywisty transport, używając prawidłowych żądań MCP i realistycznych danych testowych.
Uwzględnij rozgrzewkę, narastanie obciążenia, obciążenie ustalone i okres odzyskiwania. Sprawdź, czy
wyniki pozostają poprawne przy współbieżności, ograniczaniu szybkości i wstrzykniętych awariach.
Ogólny test HTTP dla niestandardowej `/execute` trasy nie potwierdza interoperacyjności MCP
ani wydajności.

## Implementacje SDK z odnośnikami do źródeł

Użyj kompletnych projektów z [Modułu 04](../04-PracticalImplementation/README.md)
do porównania rejestracji SDK i konfiguracji transportu w różnych językach:

- [serwer w Pythonie](../../../04-PracticalImplementation/samples/python/server.py)
  i [klient](../../../04-PracticalImplementation/samples/python/client.py).
- [serwer w TypeScript](../../../04-PracticalImplementation/samples/typescript/src/index.ts).
- [serwer w JavaScript](../../../04-PracticalImplementation/samples/javascript/index.js).
- [aplikacja w C# narzędzie](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Tools/CalculatorTool.cs)
  i [host](../../../04-PracticalImplementation/samples/csharp/src/Calculator/Program.cs).
- [aplikacja w Javie](../04-PracticalImplementation/samples/java/containerapp/README.md).

Te projekty mają własne zależności i wymagania walidacyjne.
Testy z Modułu 08 nie budują tych projektów ani nie poświadczają ich poprawności. Przed uruchomieniem sprawdź
plik README każdego projektu, aby poznać docelową wersję i instrukcję konfiguracji.

Lokalny przykład w Pythonie korzysta z tych samych rzeczywistych interfejsów API `MCPServer`, `@server.tool()`,
`Client`, a także `StdioServerParameters` co projekt w Pythonie. Nie
wprowadza zastępczego `ITool` interfejsu, wymyślonych klas odpowiedzi narzędzi ani
niestandardowych punktów końcowych REST przedstawianych jako interfejsy API SDK MCP.

## Ćwiczenie

Najpierw odpowiedz na poniższe pytania, korzystając z istniejących testów:

1. Co się dzieje, gdy którekolwiek z wymaganych wyszukiwań kończy się niepowodzeniem?
2. Dlaczego pomyślny test lokalny nie dowodzi, że zdalny użytkownik jest autoryzowany?
3. Jeśli odpowiedź na utworzenie zgłoszenia zostanie utracona, czy bezpiecznie jest utworzyć zgłoszenie ponownie?

Sprawdź odpowiedzi: przepływ pracy kończy się niepowodzeniem; przykład używa stałej tożsamości demonstracyjnej
zamiast zdalnego uwierzytelniania; a wynik operacji zapisu jest nieznany,
więc przed ponowieniem próby należy go uzgodnić ze stanem systemu.

Jako opcjonalne rozszerzenie zmodyfikuj przepływ pracy z dokumentami tak, by przyjmował pliki TXT, PDF
i DOCX za pośrednictwem jawnych,
autoryzowanych odwołań do dokumentów. Najpierw zaimplementuj jeden format, a następnie dodaj:

1. Schemat z ograniczonymi danymi wejściowymi, udokumentowanymi danymi wyjściowymi i błędami nieobsługiwanych formatów.
2. Testy jednostkowe ekstrakcji i klasyfikacji z fikcyjnymi danymi testowymi.
3. Test integracyjny SDK sprawdzający rzeczywiste wykrywanie i ustrukturyzowane wyniki.
4. Test błędu, który uniemożliwia podsumowanie po nieudanej ekstrakcji.
5. Ograniczoną równoległą partię z jawną polityką obsługi częściowych niepowodzeń.
6. Oddzielny projekt idempotentności i uzgadniania przed dodaniem jakichkolwiek zapisów.

Zapisz dokładne polecenia i zaobserwowane wyniki. Rozróżnij to, co przetestowano, od
tego, czego nie przetestowano. Lokalne dane testowe nie potwierdzają produkcyjnego
uwierzytelniania, wydajności ani wdrożenia w chmurze.

## Podsumowanie

Ukierunkowane narzędzia o ograniczonym zakresie i jawne błędy ułatwiają testowanie przepływów pracy.
Testuj oddzielnie zachowanie aplikacji, rzeczywiste komunikaty MCP i mechanizmy kontrolne wdrożenia.
W przypadku niepewnego zapisu sprawdź stan w systemie docelowym przed ponowieniem próby.

## Dodatkowe materiały

- [Specyfikacja `2026-07-28` MCP][spec]
- [Wersjonowanie i zgodność][versioning]
- [Narzędzia, schematy, wyniki i błędy][tools]
- [Streamable HTTP][http]
- [Żądania wieloetapowe][mrtr]
- [Rozszerzenie Tasks](https://modelcontextprotocol.io/extensions/tasks/overview)
- [Przestarzałe funkcje][deprecated]
- [SDK Pythona](https://github.com/modelcontextprotocol/python-sdk)
- [Społeczność deweloperów Microsoft Foundry](https://aka.ms/foundrydevs)

## Co dalej

Poprzednia lekcja: [Praktyczna implementacja](../04-PracticalImplementation/README.md).
Opcjonalnie: [Bezpieczne ponawianie prób i sidecary zwiększające niezawodność][sidecar] dokładniej omawia przypadek
niepewnego zapisu i wraca do tej lekcji.
Następna lekcja: [Studia przypadków](../09-CaseStudy/README.md).

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[versioning]: https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning
[changelog]: https://modelcontextprotocol.io/specification/2026-07-28/changelog
[tools]: https://modelcontextprotocol.io/specification/2026-07-28/server/tools
[http]: https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http
[mrtr]: https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[deprecated]: https://modelcontextprotocol.io/specification/2026-07-28/deprecated
[sqlite]: https://docs.python.org/3.13/library/sqlite3.html#sqlite3-placeholders
[sidecar]: ./reliability-sidecars/README.md

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
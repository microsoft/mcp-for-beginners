# Paginacja i duże zbiory wyników

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Poziom:** Średnio zaawansowany. **Szacowany czas:** 45–90 minut, bez uwzględnienia konfiguracji
i pobierania. Użyj CPythona `3.13.17` oraz oficjalnego `mcp` SDK `2.3.0`.

Przed rozpoczęciem ukończ [praktyczną implementację](../README.md) lub
swobodnie uruchamiać klienta i serwer Pythona za pośrednictwem standardowego wejścia/i wyjścia
(`stdio`). Kursor to zakładka dostarczana przez serwer, wskazująca następną stronę;
nieprzezroczysty kursor to taki, który klient traktuje jako nieinterpretowaną wartość.

Dowiedz się, jak zwracać ograniczone strony, przekazywać nieprzezroczysty kursor, zachowywać stabilną kolejność
i odrzucać nieprawidłowe kursory. Działający
[serwer](../../../../04-PracticalImplementation/pagination/server.py) i [klient](../../../../04-PracticalImplementation/pagination/client.py) korzystają z oficjalnego SDK.

## Dlaczego stosować paginację?

Zwrócenie całej bazy danych lub katalogu może wyczerpać pamięć, opóźnić pierwszą
przydatną odpowiedź i przekroczyć limit kontekstu lub żądania klienta. Pobieraj i
przetwarzaj po jednej ograniczonej stronie.

MCP obsługuje paginację kursorową dla `tools/list`, `resources/list`,
`prompts/list`i `resources/templates/list`. Strona zawiera wpisy oraz,
jeśli istnieje kolejna strona, `nextCursor`. Klient wysyła tę samą wartość jako
`cursor` w następnym żądaniu. Brak wartości lub wartość null `nextCursor` kończy przeglądanie.

```mermaid
sequenceDiagram
    participant Client
    participant Server
    Client->>Server: resources/list, no cursor
    Server-->>Client: Items 001-004, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 005-008, nextCursor
    Client->>Server: resources/list, cursor from previous page
    Server-->>Client: Items 009-012, no nextCursor
```

## Uruchom kompletny przykład

W tym katalogu użyj Pythona `3.13.17`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r ..\samples\python\requirements-test.txt
python client.py
python -m pytest -q ..\samples\python\tests
```

Klient uruchamia własny podproces i wyświetla nazwy wszystkich dwunastu elementów w formacie JSON.
Zestaw testów obejmuje ten katalog, fixture z pustym kursorem, laboratorium buforowania
i praktyczny przykład w Pythonie.
Szukaj `"items": ["Item 001", ... "Item 012"]` i
`"supported_versions"` zawierającego `2026-07-28`. Dokładny JSON jest wyświetlany w
jednym wierszu. Aby przerwać wcześniej, naciśnij Ctrl+C.

Jeśli PowerShell blokuje aktywację, użyj bezpośrednio interpretera:
`.\.venv\Scripts\python.exe -m pip install -r ..\samples\python\requirements-test.txt`,
następnie `.\.venv\Scripts\python.exe client.py` i
`.\.venv\Scripts\python.exe -m pytest -q ..\samples\python\tests` po
instalacji. Jeśli import się nie powiedzie, sprawdź, czy polecenie instalacji powiodło się
w aktywnym środowisku.

**Rozwiązywanie problemów w systemie Windows:** Wyszukiwanie może zakończyć się przekroczeniem limitu czasu, nawet gdy
`PYTHONUNBUFFERED=1`. Jeśli klient lub testy przekraczają limit czasu podczas oczekiwania na
`server/discover`, sprawdź wersje Pythona i `mcp` , zapisz błąd
i nie zakładaj, że katalog został w całości przejrzany.

Katalog jest publiczny, niezmienny i celowo niewielki: zawiera dwanaście zasobów
udostępnianych na stronach po cztery. Nie pokazuje wydajności bazy danych ani
autoryzacji. Oba punkty końcowe to lokalne procesy stdio, a nie usługi zdalne.

## Poznaj implementację

### Funkcje zwrotne serwera

[server.py](../../../../04-PracticalImplementation/pagination/server.py) korzysta z niskopoziomowego SDK `on_list_resources` funkcji zwrotnej
ponieważ musi jawnie kontrolować stronicowanie. Funkcja zwrotna to funkcja, którą
SDK wywołuje po otrzymaniu żądania. Ta funkcja otrzymuje parametry
paginacji i zwraca `ListResourcesResult`. SDK dodaje
metadane i wskazówki dotyczące buforowania serwera: private oznacza, że wynik nie jest przeznaczony do wspólnej pamięci podręcznej,
a zerowy czas ważności oznacza, że nie należy używać go ponownie jako świeżego wyniku.

Serwer rozpoznaje wyłącznie dokładne zakładki, które może wystawić dla wersji
katalogu `v1`. Nigdy nie zamienia dowolnych danych wejściowych na niezweryfikowany indeks listy.
Pusty, nieprawidłowy, wykraczający poza zakres lub nieaktualny kursor powoduje zwrócenie `-32602`
(`Invalid Params`), zamiast cichego rozpoczęcia od pierwszej strony. Ten
serwer nigdy nie wystawia `""`, więc pusty kursor jest tutaj po prostu takim, którego serwer nie
wystawił. Inny serwer może wystawić `""` jako prawdziwy kursor; zobacz
[Rozróżnianie pustego kursora od jego pominięcia](#tell-an-empty-cursor-from-an-omitted-one).
`resources/read` rozwiązuje wyłącznie URI obecne w tym samym katalogu; nieznany
element również powoduje zwrócenie `-32602`.

Tekstowa reprezentacja tych zakładek nie jest interfejsem API dla klienta. Klienci
nie mogą jej analizować, zwiększać ani tworzyć własnych zakładek.

### Przeglądanie po stronie klienta

[client.py](../../../../04-PracticalImplementation/pagination/client.py) wybiera bieżący protokół i wysyła
`server/discover` , aby sprawdzić, jakie możliwości obsługuje serwer. Po wybraniu wersji SDK przechowuje także
wstępnie wypełniony wynik wykrywania. Sam ten lokalny wynik
nie dowodzi, że serwer otrzymał żądanie, dlatego klient sprawdza i
wykorzystuje rzeczywistą odpowiedź.

Następnie przeglądanie przebiega tak:

1. Zażądaj pierwszej strony bez kursora.
2. Przetwórz zwrócone wpisy i odczytaj ich zasoby.
3. Przekaż `next_cursor` bez zmian.
4. Zakończ tylko wtedy, gdy nie ma następnego kursora. Warunek `cursor is None`sprawdza obecność, więc
   kursor będący pustym ciągiem znaków pozwala kontynuować przeglądanie.
5. Odrzuć powtórzony kursor zamiast zapętlać się bez końca.

Pomocnik `iter_pages(client)` w [client.py](../../../../04-PracticalImplementation/pagination/client.py) realizuje kroki 1,
3, 4 i 5 oraz zwraca po jednej stronie naraz.

Ten niewielki przykład gromadzi nazwy dwunastu elementów, aby ułatwić odczyt wyników.
W przypadku dużych zbiorów przetwarzaj lub zwracaj każdą stronę w pętli, zamiast
zachowywać wszystkie wpisy. Ogranicz też całkowitą liczbę stron, czas wykonania i odczyty
zasobów przez dalsze etapy, stosownie do budżetu aplikacji.

## Rozróżnianie pustego kursora od jego pominięcia

Żądanie bez `cursor` prosi o pierwszą stronę. Żądanie z
`cursor: ""` prosi o stronę wskazaną przez serwer pustym ciągiem znaków.
To różne żądania, więc należy traktować je inaczej.

Specyfikacja [paginacji](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination)
mówi:

- Klienci **MUSZĄ** traktować kursory jako nieprzezroczyste tokeny.
- Pusty ciąg znaków jest prawidłowym kursorem, dlatego **NIE WOLNO** traktować go jako
  końca wyników.
- Klienci **POWINNI** traktować brak `nextCursor` jako koniec wyników.
- Nieprawidłowe kursory **POWINNY** powodować błąd o kodzie `-32602`.
- Klienci **NIE MOGĄ** zakładać stałego rozmiaru strony.

Specyfikacja [buforowania](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
dodaje, że serwery **MUSZĄ** stosować te same `cacheScope` do wszystkich stron odpowiedzi
dla danego żądania listy.

Ćwiczenie: w Pythonie porównaj kursor z `None`. `if not cursor` i
`if cursor:` oba warianty traktują `""` jako „brak kolejnych stron”, więc przeglądanie kończy się zbyt wcześnie
i po cichu pomija resztę listy. W TypeScript porównuj z
`undefined` zamiast sprawdzać wartość logiczną.

Testy [paginacji](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) korzystają z niewielkiego
serwera testowego, którego pierwsza `nextCursor` ma wartość `""`. Każdy przypadek jest sprawdzany
osobno:

| Test | Żądanie | Co potwierdza |
| --- | --- | --- |
| `test_omitted_cursor_requests_the_first_page` | Brak kursora | Serwer zwraca pierwszą stronę, a jej `nextCursor` ma wartość `""`, co oznacza, że są kolejne wyniki. |
| `test_empty_cursor_requests_the_page_it_names` | `cursor: ""` | Serwer zwraca drugą stronę, a nie pierwszą. |
| `test_traversal_continues_past_an_empty_cursor` | `iter_pages` | Przeglądanie wysyła najpierw brak kursora, następnie `""`, potem `page-3`, zwraca wszystkie pięć elementów, a każda strona ma ten sam `ttlMs` i `cacheScope`. |
| `test_empty_cursor_is_never_served_the_cached_first_page` | Pierwsza strona z buforowaniem, następnie `cursor: ""` | Klient SDK buforował wyłącznie stronę bez kursora. Żądanie `""` nadal dotarło do serwera. |

Aby samodzielnie sprawdzić testy, zmień `if cursor is None` w `iter_pages` na
`if not cursor` i uruchom je. Test przeglądania nie przejdzie, ponieważ pobierana jest tylko pierwsza
strona. Następnie cofnij zmianę.

## Wybierz strategię obsługi kursorów

| Dane | Odpowiednie podejście | Ważne ograniczenie |
| --- | --- | --- |
| Niezmienny katalog | Dokładne zakładki z wersją | Odrzucaj nieaktualne wersje |
| Zmieniana tabela | Stabilny klucz i dodatkowy klucz rozstrzygający | Określ zachowanie przy wstawianiu/i usuwaniu |
| Raport migawkowy, utrwalony w określonym momencie | Identyfikator migawki i ostatni klucz | Wygasaj zachowane migawki |
| Prywatne zapytanie | Stan zabezpieczony i powiązany z wywołującym | Ponownie autoryzuj każdą stronę |

Jeśli wiersze mają tę samą wartość sortowania, klucz rozstrzygający to dodatkowa, unikatowa wartość,
na przykład identyfikator elementu, która zapewnia ich spójną kolejność.

Nieprzezroczystość nie oznacza szyfrowania ani niemożności odgadnięcia. Kursor nie jest uwierzytelnieniem
ani uprawnieniem do odczytu elementu. Base64 przedstawia dane jako tekst i można je łatwo
zdekodować; nie jest to szyfrowanie. Samo Base64 nie zapewnia ani integralności, ani
poufności. W przypadku wrażliwych danych powiąż wszelki stan kursora ze zweryfikowanym
wywołującym, zapytaniem, kolejnością sortowania, wersją zbioru danych i terminem wygaśnięcia. Odrzucaj zmanipulowany lub
przeterminowany stan i nie umieszczaj w kursorach sekretów.

W przypadku baz danych stosuj sortowanie, filtrowanie i limity stron u źródła danych.
Wczytanie wszystkich wierszy, a następnie ich podział nie rozwiązuje problemu presji na pamięć.
Nie zakładaj, że kolejność iteracji katalogu jest stabilna między żądaniami stron.

## Weryfikacja działania

Testy [protokołu](../../../../04-PracticalImplementation/samples/python/tests/test_protocol.py) korzystają z rzeczywistych klientów SDK
i podprocesów. Weryfikują, czy:

- Wszystkie trzy strony mają ograniczony rozmiar, są uporządkowane, kompletne i nie nakładają się na siebie.
- Ostatnia strona nie ma kursora kontynuacji.
- Powtórne żądanie pierwszej strony daje deterministyczny wynik.
- Nieprawidłowe i nieaktualne kursory kończą się błędem zamiast stroną wyglądającą na poprawną.
- Wymienione zasoby można odczytać; odczyt nieznanych zasobów kończy się niepowodzeniem.
- Obecne są aktualne typy wyników i pola buforowania.

Testy [paginacji](../../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) osobno sprawdzają
pominięty kursor i kursor będący pustym ciągiem znaków, zgodnie z opisem w sekcji
[Rozróżnianie pustego kursora od jego pominięcia](#tell-an-empty-cursor-from-an-omitted-one).
W tym katalogu uruchom oba pliki:

```powershell
python -m pytest -q -p no:cacheprovider `
  ..\samples\python\tests\test_protocol.py ..\samples\python\tests\test_pagination.py
```

Po wykonaniu konfiguracji [Inspector CLI](../README.md#inspector-cli-setup), uruchom:

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method resources/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method resources/read --uri catalog://items/012 --protocol-era modern
```

Polecenie wyświetlania listy w Inspectorze może automatycznie podążać za kursorami i pokazać wszystkie
dwanaście wpisów. Użyj testów SDK, aby sprawdzić poszczególne strony zawierające po cztery wpisy.

## Kontynuuj naukę

**Zastanów się:** Dlaczego klient musi przekazać `nextCursor` bez zmian? Serwer
określa znaczenie zakładki; jej utworzenie lub zmiana może wskazać
niewłaściwą stronę albo spowodować błąd nieprawidłowego kursora.

Przeglądnąłeś trzy ograniczone strony i dowiedziałeś się, że kursor nie jest
uprawnieniem do autoryzacji. Wróć do sekcji [praktyczna implementacja](../README.md)lub
przejdź dalej do [najlepszych praktyk](../../08-BestPractices/README.md) i
[studiów przypadków](../../09-CaseStudy/README.md). Aby lepiej poznać zarządzanie kontekstem,
zobacz opcjonalną lekcję [inżynieria kontekstu](../../05-AdvancedTopics/mcp-contextengineering/README.md) .

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
# Podstawowe pojęcia architektury

Ta lekcja jest zgodna ze [specyfikacją MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPython **3.13.17**, **mcp 2.3.0**, i opcjonalnego Inspectora **2.18.0**.
To lekcja o architekturze dla [wspólnej aplikacji](../solution/README.md),
a nie drugiego samodzielnego serwera.
Przeznacz 45–90 minut, nie licząc konfiguracji i pobierania. Najpierw przeczytaj
[wprowadzenie](../00-Introduction/README.md) ; ćwiczenie offline
wymaga również [konfiguracji rozwiązania](../solution/README.md#run-without-external-services).

## Cele nauki

- Przeanalizuj warstwy protokołu, logiki biznesowej, danych i infrastruktury.
- Wyjaśnij odpowiedzialność każdego komponentu.
- Zaprojektuj relacyjny schemat obsługujący wielu dzierżawców.
- Zaimplementuj zarządzanie pulą i cyklem życia zasobów.
- Zastosuj wzorce obsługi błędów i logowania.
- Oceń kompromisy architektoniczne.

## Prześledź graf zależności

| Plik | Odpowiedzialność | Przeczytaj, aby poznać |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, narzędzia, kontrole podmiotu, MRTR | Granice żądań |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Ustawienia, protokoły repozytorium i modułu osadzającego, rzeczywiste adaptery | Cykl życia zasobów i SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Tabele sprzedaży detalicznej, klucze, RLS i indeksy | Integralność danych |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Oficjalny klient, jawne wykrywanie i wywołania | Przepływ protokołu po stronie hosta |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Tworzenie osadzeń wyłącznie przez operatora | Rozdzielenie uprawnień do odczytu i zapisu |

`create_server(repository, embedder, principal)` łączy oficjalny SDK z
wstrzykniętymi zależnościami zewnętrznymi. W środowisku produkcyjnym tworzone są rzeczywiste adaptery w
`dependencies`; atrapami posługują się testy w pakiecie testowym. Nie istnieje produkcyjna
zmienna środowiskowa, która wyłącza zabezpieczenia lub zastępuje bazę danych atrapami danych.

Podczas zamykania aplikacji produkcyjny cykl życia otwiera pulę i klienta HTTP jednokrotnie, a następnie je zamyka.
Każda operacja na bazie danych pobiera własne połączenie i transakcję.
Nigdy nie przechowuj pobranego połączenia, wyboru sklepu ani tokenu okaziciela w
globalnym dla procesu obiekcie „bieżącego użytkownika”.

## Oddziel cykl życia transportu od uprawnień

Żądania MCP 2026-07-28 są samodzielne. Ponowne użycie połączenia HTTP lub potoku stdio
nie uwierzytelnia nowej operacji. Podmiot lokalnego procesu jest
ustalany przez zaufanego operatora, natomiast każde wywołanie narzędzia przekazuje swój sklep i
parametry zapytania.

W przypadku zdalnej obsługi wielu użytkowników wyznacz podmiot na podstawie tokenu weryfikowanego przy
**każdym żądaniu HTTP**, a następnie użyj tego podmiotu przypisanego do żądania w tej samej granicy
usługi. Nie pozwól, by `ALLOWED_STORES` był kontrolowany przez klienta, ani nie używaj przekazanego nagłówka
jako tożsamości bez chronionej, uwierzytelnionej umowy z bramą.

W przypadku tych ograniczonych zapytań nie jest potrzebny uchwyt aplikacji używany w wielu wywołaniach. Jeśli
dodasz stronicowanie lub zadanie raportowe, uchwyt powinien być jawny, nieprzejrzysty, krótkotrwały,
odwoływalny i powiązany z uwierzytelnionym wywołującym, dzierżawcą, operacją oraz
znormalizowanymi argumentami. Ponownie autoryzuj każde wyszukanie. Uchwyt nie jest
poświadczeniem okaziciela ani uprawnieniem do zmiany sklepu.

## Zaprojektuj warstwę bazy danych

Każda tabela należąca do dzierżawcy zawiera `store_id`. Złożone klucze obce uniemożliwiają
pozycji zamówienia w jednym sklepie wskazywanie produktu lub sprzedaży z innego sklepu.
Zapytania zawierają jawny warunek dotyczący sklepu **i** korzystają z RLS jako dodatkowej warstwy ochrony.

`PostgresRepository.connection` otwiera `transaction(readonly=True)` i wywołuje
`set_config('app.store_id', $1, true)`. Ostateczne `true` sprawia, że kontekst jest
lokalny dla transakcji. Zatwierdzenie, wycofanie i anulowanie muszą zwalniać
połączenie, nie pozostawiając sklepu poprzedniego wywołującego przypisanego do kolejnego.

Rola środowiska wykonawczego nie jest właścicielem tabel, superużytkownikiem ani `BYPASSRLS` rolą. Ma wyłącznie uprawnienia
SELECT. Pula ogranicza liczbę równoczesnych połączeń do pięciu i
wymusza dziesięciosekundowy limit czasu wykonywania polecenia/statement. Są to przykładowe limity,
a nie uniwersalne zalecenia dotyczące doboru rozmiaru.

## Dobierz użyteczne błędy i telemetrię

Oczekiwane błędy danych wejściowych, autoryzacji i zależności zwracaj jako błędy narzędzia,
a nie jako puste, pomyślne raporty. Szczegóły/dostawcy bazy danych umieszczaj w diagnostyce operatora
wyłącznie jako zanonimizowane typy błędów. Nazwy narzędzi i czas wykonania to
bezpieczne etykiety operacyjne; surowe monity, wartości SQL, tokeny i wiersze z danymi klientów
nimi nie są.

Narzędzie raportujące zapisuje zanonimizowaną liczbę wierszy na stderr za pośrednictwem modułu
`logging` . Nie wysyła powiadomień MCP o logach: logowanie protokołu
(`logging/setLevel`, `notifications/message`) jest przestarzałe w wersji 2026-07-28, dlatego
przykład nie korzysta z przestarzałej funkcji pomocniczej logowania SDK. Żądanie, które
podaje klucz metadanych `io.modelcontextprotocol/logLevel` nadal nie otrzymuje powiadomienia protokołu o logu.
Logi operatora pozostają na stderr, aby stdout nadal zawierał komunikaty MCP
JSON-RPC.

## Ćwiczenie

Uruchom [zestaw testów offline](../solution/README.md#run-without-external-services).
Prześledź w kodzie źródłowym i testach jeden pomyślny raport oraz jeden błąd bazy danych.
Następnie narysuj własną granicę warstw dla zdalnego, uwierzytelnionego tokenem
podmiotu, nie zmieniając interfejsu repozytorium.

Porównaj projekt RLS ze wspólnym schematem z osobnymi bazami danych dla każdego dzierżawcy. Omów
liczbę połączeń, migracje, odzyskiwanie kopii zapasowych, błędy operatorów i zasięg
skutków awarii. Wyjaśnij, dlaczego wymuszanie skanowania indeksów lub zwiększanie puli bez pomiarów
może pogorszyć wydajność.

Sprawdź swoją odpowiedź: ustawienie sklepu lokalne dla transakcji przestaje obowiązywać po jej zakończeniu,
a pula może ponownie wykorzystać połączenie. Osobna baza danych dla każdego dzierżawcy zapewnia
inną granicę izolacji, ale wymaga dodatkowej pracy związanej z udostępnianiem zasobów i migracjami.

## Czego się nauczyłeś

Współdziel infrastrukturę, nie domyślne uprawnienia użytkowników.
[Poprzednia: wprowadzenie](../00-Introduction/README.md) |
[Następna: bezpieczeństwo i obsługa wielu dzierżawców](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
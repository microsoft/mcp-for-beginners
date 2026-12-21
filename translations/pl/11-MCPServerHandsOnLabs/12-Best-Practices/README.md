# Najlepsze praktyki i optymalizacja

Ta lekcja jest przeznaczona dla [specyfikacji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Użyj CPythona **3.13.17**, **mcp 2.3.0**, oraz opcjonalnego Inspectora **2.18.0**.
Ukończ [wspólne rozwiązanie](../solution/README.md) przed projektem końcowym.
Zarezerwuj 45–90 minut, nie licząc konfiguracji i przygotowania środowiska. Najpierw przejrzyj poprzednie
laboratoria. Zadania związane z pobieraniem danych na żywo, bazą danych, pakowaniem i chmurą wymagają
odpowiednich opcjonalnych zależności.

## Cele nauki

- Stosuj optymalizacje wydajności oparte na pomiarach.
- Zabezpiecz granice aplikacji, tożsamości, sieci i bazy danych.
- Projektuj skalowalne wzorce wdrażania.
- Ustal procedury monitorowania, konserwacji i odzyskiwania.
- Kontroluj koszty, nie ukrywając błędów.
- Współtwórz odtwarzalne usprawnienia dla społeczności MCP.

## Optymalizuj na podstawie danych

Podczas strojenia zachowaj granice nazwanych zapytań i dzierżawców. Zacznij od
planów zapytań, czasu oczekiwania na połączenie z puli i opóźnień dostawcy na znanym zbiorze danych. Zachowaj dokładne
wyniki i izolację dzierżawców przy porównywaniu indeksu, pamięci podręcznej lub zmiany rankingu.

Nie wyłączaj globalnie skanowania sekwencyjnego, nie ustawiaj uprzywilejowanych ustawień serwera podczas
zwykłego pobierania połączeń z puli ani nie zwiększaj limitów puli wyłącznie na podstawie liczby rdzeni procesora. Uwzględnij
każdą replikę, proces pozyskiwania danych, zadanie konserwacyjne i limit systemu zewnętrznego.
Limity czasu i anulowanie muszą wycofywać transakcje i zwalniać połączenia.

Pamięć podręczna tworzy nową granicę danych. Kluczuj wyniki według dzierżawcy, istotnej dla autoryzacji
tożsamości/i wersji polityki, argumentów zapytania oraz wersji modelu/korpusu, stosownie do przypadku.
Ogranicz rozmiar i czas życia pamięci podręcznej. Unieważnianie jest konieczne przy cofnięciu uprawnień i aktualizacji danych.
Aplikacja demonstracyjna celowo nie używa globalnej dla procesu pamięci podręcznej wyników/osadzeń,
aby ukryta pamięć podręczna nie mogła ujawnić wyników jednego magazynu innemu.

## Zachowaj model bezpieczeństwa

Przejrzyj [laboratorium bezpieczeństwa](../02-Security/README.md) przed udostępnieniem jakiegokolwiek punktu końcowego sieciowego
. Lista kontrolna dla środowiska produkcyjnego obejmuje aktualne metadane OAuth/PKCE/zasobu
wskaźniki, dokładną walidację odpowiedzi wystawcy, kontrolę odbiorców, zakaz
przekazywania tokenów, ochronę Host/Origin/i DNS, zasadę najmniejszych uprawnień, parametryzowane zapytania SQL,
klucze bezpieczne dla dzierżawców oraz rzeczywiste testy negatywne RLS.

Żaden model/ani argument narzędzia nie przyznaje dostępu do magazynu. Uchwyt kontynuacji musi być
jawny, powiązany z wywołującym, ograniczony zakresem, wygasający i możliwy do unieważnienia; autoryzację należy
ponownie sprawdzać przy każdym użyciu. Nigdy nie traktuj requestState, mechanizmu discovery, ustawienia bazy danych
ani trwałego połączenia jako danych uwierzytelniających tożsamość.

Oddziel tożsamości używane w środowisku wykonawczym, pozyskiwaniu danych, migracji, tworzeniu kopii zapasowych i wdrażaniu.
Rotuj dane uwierzytelniające zgodnie z zatwierdzoną procedurą operatora i sprawdź, czy stare
dane uwierzytelniające/i uchwyty przestały działać. Nie rotuj rzeczywistych danych uwierzytelniających ani nie osłabiaj
ustawień bezpieczeństwa w ramach domyślnego polecenia testowego samouczka.

## Zaplanuj niezawodne operacje

Wdrażaj niezmienne artefakty wraz z rewizją źródła, rozwiązanymi zależnościami,
dowodami wykonanych testów i znanymi brakami. Po aktualizacji SDK ponownie sprawdź zachowanie protokołu:
mechanizm discovery, wymagane typy wyników, błędy wersji, MRTR i metadane żądania
to obserwowalne zachowanie, a nie tylko pole wyboru wersji pakietu.

Utrzymuj przetestowaną procedurę tworzenia kopii zapasowej/i odtwarzania, plan przełączenia awaryjnego oraz artefakt wycofania zmian,
właściciela dyżuru, politykę przechowywania i ograniczoną politykę ponawiania prób. Uwzględnij budżet na logi,
pamięć bazy danych,/indeksy, osadzenia, sieć i niewykorzystane zasoby. Błąd dostawcy
nie uprawnia do zwrócenia zmyślonych osadzeń ani do twierdzenia, że wynik jest pusty, ale
pomyślny.

Wdrożenie w chmurze, współpraca z hostem i cele poziomu usług wymagają
kontroli w odpowiednim środowisku.

## Ocena projektu końcowego

| Zadanie | Dowód spełnienia kryterium |
| --- | --- |
| Uruchom oficjalnego klienta | Aktualne discovery oraz ustrukturyzowany raport z oczekiwaną liczbą rekordów początkowych |
| Zademonstruj MRTR | Runda pytań bez pracy z bazą danych; obsługa akceptacji i anulowania |
| Odrzuć nieautoryzowany magazyn | Brak wywołania/dostawcy repozytorium oraz jawny błąd |
| Zweryfikuj wiązanie parametrów SQL/kontekstu | Testy kontraktowe offline oraz rzeczywisty test RLS z pulą jednego połączenia |
| Porównaj pobieranie danych | Autoryzowane wyniki semantyczne/i hybrydowe oraz zmierzony zestaw trafności oparty na rzeczywistych osadzeniach |
| Dostrój zapytanie | Plany/przed i po zmianie, ta sama poprawność, realistyczne dane o opóźnieniach |
| Spakuj aplikację | Sprawdzona zawartość obrazu, środowisko wykonawcze bez uprawnień roota, brak osadzonych danych uwierzytelniających |
| Zaprojektuj zdalne wdrożenie | Przetestowane tokeny/Origin/i granica dzierżawcy przed udostępnieniem usługi w sieci |
| Przećwicz operacje | Wynik odtwarzania, kryteria wycofania zmian, właściciel alertów i zredagowana telemetria |

Ukończ wszystkie mające zastosowanie kontrole, zanim uznasz projekt końcowy za ukończony.
Samo zaliczenie zestawu testów offline nie potwierdza zachowania na żywo w bazie danych/ani w chmurze
ani gotowości do pracy w środowisku produkcyjnym.

## Współtwórz odpowiedzialnie

Zgłaszaj zmiany wraz z minimalnym przykładem odtwarzającym problem, aktualną wersją SDK,/rewizją specyfikacji i jawnymi
poleceniami testowymi oraz źródłem każdego przykładu. Skorzystaj z repozytoryjnego
[przewodnika dla współtwórców](../../CONTRIBUTING.md) oraz
[polityki bezpieczeństwa](../../SECURITY.md) aby wybrać odpowiedni kanał zgłoszenia.

W dalszej pracy dodaj jeden ograniczony raport biznesowy albo oceń inną
strategię pobierania danych. Nie rozszerzaj serwera o dowolne zapytania SQL tylko po to, by
zwiększyć elastyczność demonstracji.

## Czego się nauczysz

Cały proces łączy aktualne mechanizmy MCP, jawnie określone uprawnienia, spójny
model bazy danych, rzeczywiste adaptery pobierania danych i operacje oparte na dowodach.
[Poprzednia: monitorowanie](../11-Monitoring/README.md) |
[Następna: moduł 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
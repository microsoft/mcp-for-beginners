<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Raport z usuwania niezgodności w programie nauczania MCP

## Werdykt i zakres

**Stan zaktualizowany 3 grudnia 2026 r. na podstawie `main` w
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Opisane poniżej PR-y migracyjne
(#od 1277 do #1302) oraz PR-y dotyczące ścieżki dla początkujących (#od 1318 do #1332) zostały
scalone z `main`; podczas weryfikacji statusu nie było otwartych żadnych innych PR-ów. Przykłady pierwszej strony są przeznaczone dla MCP
przykłady są przeznaczone dla MCP `2026-07-28`z natywnymi dowodami działania offline dla
poniższych zakresów. To **nie jest poświadczenie bezpieczeństwa ani certyfikacja każdego
SDK, wdrożenia, integracji zewnętrznej czy fragmentu dokumentacji**.

Pierwotny audyt rozpoczął się od `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Połączona
wersja rewizji walidacji źródła to
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Dowody dla poszczególnych modułów poniżej
zebrano na podstawie tych rewizji sprzed scalenia i mają **charakter historyczny**; aktualne
dowody dostępne publicznie znajdują się w [CI, pokryciu aktualizacji i
odtwarzaniu](#ci-update-coverage-and-reproduction). Ten raport zastępuje
twierdzenia dotyczące statusu migracji zawarte w datowanym [audycie historycznym](AUDIT_REPORT.md); nie
zmienia oryginalnych wyników tego audytu.

Moduły **od 00 do 12** zostały objęte zakresem. Wygenerowane `translations/` oraz
`translated_images/` nie były edytowane ani liczone jako programy pierwszej strony.
Surowe, uwierzytelnione eksporty danych o bezpieczeństwie, pełny rejestr alertów, dowody bezpieczeństwa źródeł
oraz szczegółowe dzienniki poleceń pozostają w zastrzeżonych artefaktach sesji, a nie w
tym publicznym repozytorium.

## Oficjalna baza odniesienia

Oficjalne wydanie/źródła specyfikacji sprawdzono 2–3 grudnia 2026 r. Pełna
historia wydań specyfikacji nie zawierała nowszej stabilnej wersji ani
nowszej wersji RC. Starsza wersja `2026-07-28-RC` nie jest wersją końcową.

| Komponent                            | Zaobserwowana wersja docelowa                                          | Oficjalne dowody                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, wersja końcowa                                      | [Specyfikacja][spec], [wydanie][spec-release], [dziennik zmian][spec-changelog]                |
| SDK Pythona                           | `mcp==2.3.0`                                             | [Wydanie][python-release]                                                                  |
| SDK TypeScript                       | klient modułowy/serwer/rdzeń `2.4.0`; adapter Node `2.1.2` | [Wydanie][typescript-release]                                                              |
| Starszy monolityczny pakiet TypeScript | `@modelcontextprotocol/sdk` wydanie `1.32.2`             | [Wydanie][legacy-typescript-release]; nie jest to monolityczne SDK `2.4.0`                         |
| SDK# C                               | `ModelContextProtocol` `2.4.0`                           | [Wydanie][csharp-release]                                                                  |
| SDK Javy / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rusta                             | `rmcp` `3.12.1`                                          | [Wydanie][rust-release]                                                                    |
| Go                                   | Nie dotyczy                                           | Brak śledzonego kodu źródłowego Go ani `go.mod` w zakresie                                                  |
| MCP Inspector                        | oficjalne wydanie źródłowe `2.17.0`                         | [Wydanie][inspector-release]; uruchomienie ze źródeł, a nie udana instalacja artefaktu npm |
| Bezpieczeństwo / autoryzacja             | Rewizja `2026-07-28`                                    | [Wytyczne dotyczące bezpieczeństwa][security-spec], [autoryzacja][authorization-spec]                    |

Testowane łańcuchy narzędzi obejmowały Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
środowisko uruchomieniowe `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`oraz Rust `1.100.1`.
Są to **testowane wersje**, a nie dowód, że działa każde zadeklarowane minimalne środowisko uruchomieniowe
Narzędzia i środowiska były odizolowane; nie zmieniono globalnych środowisk uruchomieniowych, poświadczeń,
ustawień bezpieczeństwa ani weryfikacji certyfikatów.

## Historyczny zrzut alertów bezpieczeństwa i lokalna ocena ich stosowalności

> **Zrzut historyczny, nie bieżący stan alertów.** Wszystkie informacje w tej sekcji
> zebrano 3 grudnia 2026 r., w przybliżeniu między 02:00 a 02:32 UTC, przed
> scaleniem PR-ów migracyjnych. Bieżącego stanu alertów nie sprawdzono ponownie na potrzeby tego
> raportu i nie jest on tu określany. Scalone zmiany nie dowodzą, że jakikolwiek
> alert GitHub został zamknięty. Upoważniony opiekun powinien sprawdzić kartę Security
> i ponownie uruchomić zapytania stronicowane (zobacz [pozostałe działania
> operatora](#documentation-and-remaining-operator-work)).

Końcowe stronicowane pobranie danych przez API z **3 grudnia 2026 r., około 02:00
UTC**, początkowo zwróciło te same **185 identyfikatorów rekordów** co pierwotne
pobranie. Zebrano wszystkie strony. Co ważne, punkt końcowy, do którego wysłano zapytanie z
`state=open` uwzględniał **jeden rekord, który już 23 października oznaczono jako naprawiony**. Niezależne
powtórne zapytanie potwierdziło tę rozbieżność. Po zliczeniu rzeczywistych stanów rekordów otrzymano
wynik **184 otwarte alerty**, zamiast 185. Eksport historyczny zachowano
bez cichego usuwania naprawionego rekordu. Końcowe zapytanie o **02:32 UTC**
zwróciło **182 otwarte rekordy oraz ten wcześniej naprawiony rekord**. Bezpośrednie odczyty
poszczególnych rekordów przez API potwierdziły, że pozostałe dwa krytyczne rekordy, nieaktualne już w chwili kontroli bazowej, zostały oznaczone jako naprawione
o 02:28 UTC. Żadnego zamknięcia nie przypisuje się PR-om migracyjnym, które wówczas nadal
nie były scalone.

| Ważność  | Wcześniej otwarte | Końcowo otwarte | Nowo poza pierwotnym zakresem lokalnie | Nieaktualne w bazie, naprawione podczas audytu | Nadal w pierwotnym zakresie lokalnie |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Krytyczny  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Wysoki      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Średni    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Niski       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Łącznie** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Są to **liczby instancji alertów**, a nie unikatowych komunikatów ani potwierdzonych ścieżek wykorzystania
Lokalne uzgodnienie porównało zakres podany dla każdego komunikatu z pierwotnymi
i zatwierdzonymi plikami blokad integracji:

- **75** instancji dotyczyło zachowanych pakietów spoza ich pierwotnych zakresów.
- **98** instancji dotyczyło pakietów nieobecnych w ponownie wygenerowanych drzewach zależności.
- **9** instancji dotyczyło usuniętych, przestarzałych manifestów zależności dołączonych do pakietu.
- **2 rekordy, początkowo otwarte,** były już wyczyszczone w bazie i zostały
  oznaczone przez GitHub jako naprawione podczas zrzutu.
- **1 dodatkowy naprawiony rekord** również był już wyczyszczony w bazie.

Brak nie jest wynikiem testu: dowody dotyczące programów zastępczych zapisano
osobno. Lokalne porównanie zakresów nie jest ponownym skanowaniem wszystkich komunikatów, odrzuceniem alertu
ani jego zamknięciem w GitHub. Liczniki banerów po wypchnięciu zmian były zgodne z odpowiednimi
rzeczywistymi stanami otwartymi, a nie z nieprzefiltrowaną liczbą zwróconych wierszy.

| Źródło lub ustawienie                  | Zaobserwowany wynik (zrzut)                   | Pozostałe działanie                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Otwarte alerty Dependabot / odrzucone        | `182` / `0`; zwrócono jeden dodatkowy naprawiony rekord | Uruchomić ponownie zapytanie stronicowane i sprawdzić stany po scaleniu PR-ów                  |
| Otwarte alerty skanowania kodu          | `0`                                          | Nie wyciągać wniosków o pełnej konfiguracji skanera na podstawie pustej listy                            |
| Rekomendacje repozytorium              | `0`                                          | Nie dowodzi to braku nieujawnionych wad                                               |
| Alerty skanowania sekretów             | **NIEZWERYFIKOWANE**, HTTP `404`                   | Administrator musi ustalić, czy dostęp jest niedostępny, czy skanowanie jest wyłączone                  |
| Otwarte PR-y utworzone przez Dependabot       | `0`                                          | PR-y naprawcze przygotowano ręcznie, nie były to PR-y bota                                   |
| Konfiguracja domyślnego ustawienia CodeQL | **NIEZWERYFIKOWANE**, HTTP `403`                   | Administrator musi sprawdzić obowiązujące ustawienia                                             |
| Aktualizacje zabezpieczeń / ustawienia alertów | **NIEZWERYFIKOWANE**, HTTP `404`                   | Nie zmieniono żadnych ustawień                                                                  |
| Prywatne zgłaszanie                  | API zwróciło `enabled: false`                | Postępować zgodnie z [SECURITY.md](SECURITY.md) i MSRC; nie włączać alternatywy bez zgody |

Prywatny **Rejestr 185 alertów** zawiera wszystkie 182 rekordy otwarte w chwili
zrzutu oraz trzy rekordy naprawione już w bazie. Zawiera źródłowy/identyfikator,
GHSA,/CVE, CVSS, pakiet,/ekosystem, manifest i wiersze bazowe, próbkę, zakres, którego dotyczy problem,
pierwszą naprawioną wersję, relację zależności, status PR-a bota, wiek w UTC,
bazowe i/bieżące wersje, stan GitHub, grupę naprawczą i sposób rozstrzygnięcia. Brakujące dane API
są wyraźnie oznaczone jako **NIEZWERYFIKOWANE**. Trzech rekordów już naprawionych w bazie nie przypisuje się
tym zmianom i nie zostały odrzucone. Żadnego bieżącego zamknięcia nie przypisuje się
tej pracy.

### Grupy naprawy zależności

Wszystkie osiem poniższych PR-ów scalono z `main` 3 grudnia 2026 r.

| Zakres                     | Nowo objęte pierwotne instancje | PR dotyczący bezpieczeństwa     | Bieżąca migracja |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Moduł 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Moduł 03, w tym Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Moduł 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Moduł 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Pełna migracja modułu 04 (#1301) zastępuje minimalną aktualizację starszej zależności
aktualizację (#1282); scalono oba PR-y. Liczby instancji dotyczą uzgodnienia z pierwotnymi zakresami,
opisanego w powyższym zrzucie, i nie są bieżącą liczbą alertów.

## Rejestr śledzenia migracji i natywnego uruchamiania

Wszystkie PR-y w tej tabeli scalono z `main` (3 grudnia 2026 r.). Lokalne
dowody zebrano dla kodu źródłowego każdego PR-a sprzed scalenia, a nie dla `main`; późniejsze
uruchomienie w środowisku hostowanym z `main` opisano w sekcji [CI, pokrycie aktualizacji i
odtwarzanie](#ci-update-coverage-and-reproduction). **ZALICZONY** oznacza, że wskazana
kontrola lokalna przeszła pomyślnie na zapisanej dla niej wersji źródła. Atrapy dostawcy sprawdzają integrację SDK,
ale nie dowodzą dostępu do działającego dostawcy. Wspólne zestawy testów i nakładające się
natywne/testy MCP Inspector nie powinny być sumowane jako niezależne liczby aplikacji
.

| Moduł | Działanie i dowody                                                                                                                                                                                                                   | Scalony PR       | Wyraźne ograniczenie                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Poprawiono hosta,/klienta,/role modeli, wykrywanie, MRTR, federację i twierdzenia dotyczące kontroli danych; przeszły cztery lokalne kontrole odwołań i ograniczony lint Markdown                                                                                           | [#1293][pr1293] | Trzy diagramy sprawdzono w źródle, ale nie wyrenderowano                                                                                  |
| 01     | Zastąpiono zmyślone/przestarzałe API czterech języków; C#/kompilacja Javy, Python/ładowanie JS/kontrola składni zaliczona; 36 ograniczonych wymian rzeczywistych danych; końcowe kontrole schematu JSON                                                                                | [#1302][pr1302] | Przykłady w tekście przetestowano osobno; nie certyfikowano pełnej zgodności z upstreamem                                                    |
| 02     | Aktualne OAuth/lekcje dotyczące bezpieczeństwa i chroniony przykład oficjalnego SDK; czysta instalacja npm/kompilacja, 21 testów, osobna lista chronionego Inspector/dwa wywołania                                                                                      | [#1284][pr1284] | Przeglądarka/dostawca/CIMD/integracja chmurowa i końcowe odświeżenie danych o rekomendacjach pozostają niezweryfikowane                                          |
| 03     | Przywrócono wszystkie 14 katalogów głównych npm; 13 kompilacji oraz kontrola składni JS, sześć ukierunkowanych zestawów testów i 14 centralnych kontroli protokołu; siedem kompilacji .NET/wspólny test dymny; sześć katalogów głównych Javy/19 testów; sześć natywnych grup Rusta; 46 kontroli Pythona                              | [#1289][pr1289] | Wystąpiło jedno przekroczenie limitu czasu przy uruchamianiu procesu potomnego Pythona; ponowne pełne uruchomienie bez zmian zakończyło się pomyślnie; działające modele/tożsamość/edytor/wdrożenie niezweryfikowane |
| 04     | JS/TS: cztery rzeczywiste testy protokołu; Python/pięć testów stronicowania i obaj udokumentowani klienci; samodzielny test dymny HTTP .NET i zarządzany przez Aspire; trzy testy Javy i czysta weryfikacja; osiem operacji Inspector                                | [#1301][pr1301] | Dane o ukończeniu są jawnie symulowane; wdrożenie w chmurze i końcowe odświeżenie audytu npm pozostają niezweryfikowane                              |
| 05     | Zastąpiono starsze kanały komunikacji jawnymi, aktualnymi przepływami, wywołaniami wykonywanymi przez dostawcę i wykonywalnymi przykładami; 31 kontroli Pythona, cztery testy Javy, kontrole notebooka offline i pięć operacji Inspector                                      | [#1285][pr1285] | Azure na żywo/Foundry/wyszukiwanie/pośrednicy/jakość i skan NVD niezweryfikowane                                                             |
| 06     | Zastąpiono wymyślone API standardowej biblioteki/do obsługi zgłoszeń ograniczonym serwerem rzeczywistych plików CSV; sześć testów, udokumentowany klient oraz lista Inspector/i przechodzi kontrolę filtrowania                                                                                   | [#1296][pr1296] | Brak dostępu do adresów URL/ani plików; publikowanie i inne platformy niezweryfikowane                                                                 |
| 07     | Zastąpiono nieobsługiwane interfejsy API/statystyki/twierdzenia o zgodności z trzema syntetycznymi scenariuszami opartymi na kodzie źródłowym; dziewięć testów, lista klientów i Inspectora/przebieg wywołania z utratą części dziesiętnej                                                                  | [#1298][pr1298] | Brak potwierdzonej trafności klinicznej i połączenia z działającym systemem EHR/finansowego/dostawcy; obsługa zmian po stronie serwera zewnętrznego nie została zweryfikowana                          |
| 08     | Zastąpiono niekompletny pseudokod aktualnym wyszukiwaniem dokumentów i przepływem pracy klienta; siedem nowych testów, sześć zachowanych testów sidecaru SQLite i lista Inspectora/przebieg wywołania wyszukiwania                                                               | [#1297][pr1297] | Sidecar to zwykły pomocnik Pythona, a nie punkt końcowy MCP                                                                     |
| 09     | Usunięto Chainlit/Semantic Kernel `mcp<2` przeszkodę; bieżący domyślny transport stdio/HTTP oraz ograniczony interfejs CLI do planów nauki; 11 testów unittest, kompilacja i udokumentowane polecenia działają poprawnie                                                           | [#1286][pr1286] | Publiczny punkt końcowy Learn odrzucił nowoczesne wykrywanie; opcjonalna, jawna zgodność ze starszym protokołem jest osobną kwestią                        |
| 10     | Ujednolicono laboratoria bieżącego SDK i usunięto przestarzałe, dołączone drzewa Inspectora; 17 testów w środowiskach pip z blokadą skrótów i uv z zamrożonymi zależnościami; rzeczywiste nasłuchujące procesy, Chromium, tymczasowe repozytorium Git i przechwycone uruchomienie edytora; weryfikacja CLI i rzeczywistego GUI Inspectora | [#1290][pr1290] | Wnioskowanie na żywo, uwierzytelniony Toolkit/interfejs Copilot, zewnętrzne klonowanie i rzeczywiste GUI edytora niezweryfikowane                             |
| 11     | Dodano jedną kanoniczną bazę danych/aplikację RAG dla 13 lekcji; 39 testów zaliczonych, jeden test pominięty z powodu działającej bazy danych; test regresyjny rzeczywistego wykrywania i kontrole narzędzi Inspectora                                                                                 | [#1283][pr1283] | Działający PostgreSQL/RLS, tożsamość, osadzenia, wdrożenie i obciążenie niezweryfikowane                                                     |
| 12     | Poprawiono konfigurację narzędzi i zgodność/granice bezpieczeństwa; cele lokalne i zewnętrzne zaliczone; istniejące testy kalkulatora i surowe testy nowoczesnego protokołu zaliczone                                                                                   | [#1288][pr1288] | Bieżący interfejs aplikacji/OAuth/kroki chmurowe niewykonane                                                                                 |

Ograniczony, aktualny wykaz uzupełnia pierwotne 77 katalogów kandydatów
o nowo wprowadzone współdzielone zestawy i przykłady zastępcze. Osobno rejestruje
zadeklarowane zależności, przetestowane środowiska uruchomieniowe i zaobserwowane zachowanie
protokołu. Lekcje dokumentacyjne, zbiorcze katalogi główne, notatniki, pomocniki, klienci i
usunięte pakiety uruchomieniowe nie są wykazywane jako niezależnie działające serwery.
Deklaracje bieżącego SDK i pliki blokad zachowano dla odtwarzalności w odniesieniu do
zarejestrowanych dowodów natywnych, a nie jako trwałe gwarancje zgodności. Usunięto
stare `mcp<2` ograniczenie domyślne modułu 09. Żadna zachowana deklaracja
nie blokuje poprawki pierwotnych zakresów alertów; wniosek ten nie zastępuje
zablokowanych, nowych skanów porad bezpieczeństwa. Wewnętrzny wykaz decyzji dotyczących przypięć
odróżnia rzeczywiste deklaracje SDK od szerokiego wyszukiwania nazw projektów lub
właściwości.

## Zmiany protokołu i wytycznych bezpieczeństwa

| Wymaganie             | Zaimplementowano lub sprawdzono                                                                                                             | Ograniczenie                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Bezstanowy rdzeń          | Rzeczywiste wykrywanie; żądanie `_meta`, tożsamość serwera, pełne wyniki; bez starszego uzgadniania/nagłówek sesji w testowanych nowoczesnych ścieżkach        | Nie jest to wyczerpujący zestaw testów zgodności z SDK dostawcy                                                            |
| Transport               | Natywni klienci stdio i Streamable HTTP/serwery; nowoczesny routing HTTP/kontrole wyników                                                  | Serwer proxy produkcyjny, przeglądarka, wdrożenie i zasady origin wymagają walidacji specyficznej dla danego środowiska              |
| MRTR                    | Rzeczywiste rozwiązywanie danych wejściowych przez klienta/integracja dostawcy, typowane odpowiedzi i chroniony stan w odpowiednich przykładach                 | Integralność nie oznacza jednorazowego użycia ani idempotentności efektów; dokładne, autoryzowane ponowienie może powtórzyć efekt |
| Dowody wykrywania      | Klienci Pythona jawnie wysyłają żądanie wykrywania, weryfikują `DiscoverResult`, a następnie je przyjmują                                                   | Tylko wymuszony tryb `discover()` może zwrócić syntetyczne dane z pamięci podręcznej i nie stanowi dowodu komunikacji przewodowej                       |
| Zachowanie/pamięci podręcznej wyników   | Surowe testy obejmują `resultType`, pola pamięci podręcznej, tożsamość serwera, deterministyczne wyliczanie i nieprawidłowe/brakujące dane wejściowe w nazwanych zestawach       | Normalizacja Inspectora nie stanowi dowodu dla każdego surowego pola                                                 |
| Paginacja              | Niemutowalny katalog 12 zasobów, strony po cztery elementy, walidacja kursora, czytelne wpisy i nieaktualne/błędy nieprawidłowego kursora                  | Brak twierdzenia o semantyce migawki dla wielu autorów w środowisku produkcyjnym                                                      |
| Przestarzałe funkcje     | Sampling/Roots/Rozróżnienie logowania, bieżące zamienniki, subskrypcje wymagające jawnego włączenia/oznaczanie rozszerzeń progress i Tasks                | Brak twierdzenia, że wdrożono lub sprawdzono każde opcjonalne rozszerzenie                                            |
| OAuth i autoryzacja | Obowiązki serwera zasobów i klienta/dostawcy, odbiorca/wystawca/kontrole zakresu uprawnień, brak przekazywania tokenu, CIMD/PKCE/wytyczne SSRF | Interaktywna integracja z wystawcą i produkcyjne mechanizmy kontroli wielu dzierżawców niezweryfikowane                              |
| Zaufanie i skutki uboczne  | Autoryzacja powiązana z wywołującym, ograniczone dane wejściowe, minimalne uprawnienia, niezaufana zawartość narzędzi i wytyczne dotyczące uzgadniania                      | Brak ogólnego twierdzenia, że uchwyty, adnotacje lub filtry treści wymuszają autoryzację                         |

Wyszukiwanie przestarzałych wzorców w śledzonych źródłach dało **19** wyniki, sklasyfikowane zamiast bezrefleksyjnego usunięcia: cztery prawidłowe wywołania C
stdio-builder, sześć asercji potwierdzających brak nagłówków# sesji, jedna wbudowana asercja metody próbkowania MRTR, inicjalizacja
generatora kluczy RSA i siedem użyć
testów klasy SDK/. Nie potwierdzają one zachowania starszego protokołu przesyłania danych. Porównania historyczne, `ClientSession`
jawne zewnętrzne tryby zgodności, aliasy CLI i objaśnienia przestarzałych funkcji
pozostają celowo oznaczone.
A focused independent static review of changed production trust boundaries

reported
no new high-confidence source vulnerabilities in its reviewed **scope
It was not a baseline-wide, runtime, dependency, deployment, or formal**. security assessment. Restricted evidence retains SDK edge-case limitations; no
sensitive finding was published as a public advisory.
A focused independent static review of changed production trust boundaries

## Dowody skanowania i luki

| Kontrola                           | Bieżące dowody                                                                                                              | Zastrzeżenie                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Pierwotne zakresy alertów GitHub    | Wszystkie 185 pierwotnych identyfikatorów uzgodniono ze stanem na 3 grudnia: 182 otwarte i trzy naprawione, nieaktualne już w stanie bazowym; lokalnie wyczyszczono 182       | Dane historyczne, nie bieżący stan alertów; nie obejmują nowych porad bezpieczeństwa ani zamknięć przypisanych tej pracy         |
| Audyty npm                      | Kilka audytów o określonym zakresie zakończono pomyślnie; kilka końcowych odświeżeń zwróciło HTTP `429`; zachowano informacje o bezpośrednich błędach TLS punktu końcowego            | **NIEZWERYFIKOWANE** w przypadku niepowodzenia; wcześniejsze grafy obejmujące wyłącznie bezpieczeństwo nie są wynikami audytu nowoczesnej migracji             |
| NuGet                           | Dwanaście skanów projektów nie wykazało znanych luk w kontrolach skompilowanych komponentów właścicielskich                                           | Nie stanowi dowodu bezpieczeństwa wszystkich aplikacji                                                                        |
| Cargo                           | Sześć natywnych audytów zakończyło się pomyślnie po naprawach; zachowano ostrzeżenia informacyjne o utrzymaniu                                       | Trafienia porad bezpieczeństwa i liczby instancji alertów GitHub to różne miary                                     |
| Java dependency-check           | Baza danych NVD/Dostęp do API niekompletny                                                                                            | **NIEZWERYFIKOWANE**, nie jest to czysty skan                                                                             |
| Python                          | Zachowano wcześniejsze dowody natywnego audytu; nowe środowiska z przypiętymi wersjami odtwarzają zależności i przechodzą testy `pip check`                                  | Zgodność zależności nie jest skanowaniem podatności; wcześniejsze wyniki nie potwierdzają bezpieczeństwa każdego końcowego środowiska |
| Opcjonalna kompilacja źródeł Inspectora | Jawne nadpisania modułu 10: audyty katalogu głównego, web i launcher zakończyły się wynikiem zero; odświeżenie osobnego podprojektu CLI nie powiodło się `429`/TLS | Wydanie źródeł, publikacja npm, CLI, GUI i audyt całego drzewa to odrębne twierdzenia                           |
| CodeQL                          | Kontrole PR modułu 03 przeszły pięć analiz językowych; przebieg [`main` pod adresem `5fea3b7`][main-codeql] przeszedł wszystkie sześć (dodaje Actions)   | Zaobserwowane przebiegi nie dowodzą konfiguracji w całym repozytorium; ustawienia konfiguracji domyślnej są **NIEZWERYFIKOWANE**       |
| Sekrety                         | Końcowy skan zredagowanego drzewa roboczego wykrył jeden niezmieniony, wygasły token JWT laboratorium; brak potwierdzonych aktywnych poświadczeń; API niedostępne         | Nie jest to skan sprawdzający ważność aktywnych poświadczeń ani pełną historię; nie wykonano rotacji ani przepisywania historii                      |

Kontrole CLI Inspectora korzystały z oficjalnego commitu źródłowego
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Wersję `2.17.0` ustalono na podstawie tego źródła. Zgodność z publikacją npm pozostawała niedostępna.
Moduł 10 dokumentuje wąskie, odtwarzalne nadpisania opcjonalnych narzędzi oraz osobne
potwierdzenie GUI; te wyniki nie poświadczają stanu niezmienionego drzewa CLI używanego w innych miejscach.
CI, zakres aktualizacji i odtwarzanie

## PR

[dodał natywną walidację z filtrowaniem ścieżek, wykrywanie manifestów, #1281][pr1281] zależności współdzielonych zestawów oraz zakres Dependabot. Został scalony z
Bieżące dowody z CI
`main`.

### Na `main`

commicie `main` , który obejmuje wszystkie `5fea3b7f8d0919dd089a52c916daa0c89d44602c`PR-y migracyjne i ścieżki dla początkujących:
Przebieg walidacji

- próbki [zdarzenie push;][main-ci] (definicja przepływu pracy [zakończyła się powodzeniem: zaliczono 29 z 29 zadań
  zakończyło się powodzeniem](.github/workflows/samples-ci.yml)) **Obejmują one zadanie wyboru oraz
  28 natywnych jednostek wykonawczych**. 6 Cargo, 8 Maven, 3 npm, 2 NuGet i 9 pip **. Żadnego nie pominięto.**
  (Przebieg)CodeQL
- przeszedł wszystkie [sześć][main-codeql] zadań analizy: Rust, **Actions, Python, JavaScript** TypeScript, Java
  Kotlin i C/. GitHub zgłosił/zdarzenie jako#; efektywna konfiguracja domyślna pozostaje
  NIEZWERYFIKOWANA `dynamic`zobacz
  **tabelę ustawień** (Lokalne ponowne uruchomienie na tym samym commicie zaliczyło [regresje infrastruktury](#historical-security-alert-snapshot-and-local-applicability)).
- wcześniejsza migawka poniżej wykazała 49 **50** . Pełny raport wyboru ponownie
  (wykrył)wpisy katalogów ekosystemów
  obejmujące **71** śledzone/pliki manifestów i blokad, **99** jednostki wykonywalne oraz
  elementy objęte **28** współdzielonym zestawem. **43** Późniejsze PR-y dotyczące ścieżki dla początkujących to w większości dokumentacja, ale cztery z nich
  1329 i

zmieniły również notatniki, kod lub testy, a
(#1323, #1325, #PR #1332) 1332 zmienił rejestr przykładów. Zmiany te wprowadzono po dowodach modułu
zebranych przed scaleniem; udany przebieg hostowany na #obejmuje je.
Ten przebieg nie potwierdza dostępu do działających usług dostawców, działania narzędzi graficznych ani `main` technologii asystujących, prywatności plików tokenów w systemie Windows ani każdego przykładu
dokumentacji wbudowanego kodu.
Moduły 00, 01 i 12 nie mają hostowanej jednostki wykonawczej; ich dowodami są
wcześniejsze lokalne i wbudowane kontrole opisane powyżej, a nie hostowana macierz.
Dowody historyczne sprzed scaleniа
We wcześniejszej zintegrowanej migawce źródłowej

### pierwotne kandydaty audytu zachowują jawne klasyfikacje.

Wykryte wpisy katalogów ekosystemów (`a76d99d1…`):

- **77** obejmują
- **71** śledzone pliki manifestów/i blokad. **99** Natywne jednostki wykonawcze obejmują siebie oraz
  elementy
- **28** współdzielonego zestawu; żaden z tych 71 wpisów nie został po cichu pominięty. **43** Regresje infrastruktury zaliczono, w tym rzeczywisty zakres pliku YAML Dependabot,
  samodzielnego klienta
- **49** paginację
  routing pomocnika i śledzone ścieżki/rozwiązania./Ponownie wygenerowany statyczny wykaz wykrył
  deklaracje zależności i
- przeanalizowane **72** pliki Pythona. Parsowanie składni nie oznacza wykonania programu.
  Liczby wykorzystują różne, jawne mianowniki. Współdzielony zestaw nie jest powielany **96** dla każdego projektu produkcyjnego. Przykłady wbudowane w Markdown nie są wszystkie wykonywane przez

przepływ pracy; osobnych dowodów dla czterech języków modułu 01 nie należy
przedstawiać jako pokrycia hostowanej macierzy.
Dokładne tablice argumentów instalacji
kompilacji

i testów dla poszczególnych jednostek są utrzymywane w/rejestrze przykładów/i opisane w
[dokumentacji programu uruchamiającego](../../.github/samples.json) . Brakujące polecenia, niezerowe
[kody wyjścia i brak wykrytych testów powodują niepowodzenie, a nie pominięcie.](.github/scripts/README.md)Powyższe polecenie tworzy lokalny raport wyboru; nie należy zatwierdzać wygenerowanych dzienników
ani uwierzytelnionych eksportów. Kompilacja składni Pythona nie jest kompilacją pakietu,

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

a poprawne działanie selektora nie oznacza pomyślnego przejścia macierzy aplikacji.
Pierwszy
przebieg integracyjny

nie powiódł się z powodu niepoprawnej ścieżki rozwiązania modułu 04 [i brakujących wcześniejszych manifestów modułu 08][initial-ci] 10. Dodano je w ramach
ich migracji. Drugi przebieg potwierdził błąd ścieżki rozwiązania. Został on/poprawiony w PR
1281; dodano test regresyjny, który nie przechodzi przed poprawką. Pozostałe 28 zadań
drugiego przebiegu zakończyło się powodzeniem, w tym zamienniki modułu 08 #10.
Drugi/przebieg ze skorygowanym połączonym źródłem
zweryfikował wersję sprzed scaleniа [SUKCES, zaliczono 29 z 29 zadań][final-ci] Obejmowały one zadanie wykrywania
`a76d99d1…`: **i infrastruktury oraz wszystkie**. 28 natywnych jednostek wykonawczych
Żadne zadanie nie było **w toku, anulowane, nieudane ani pominięte w chwili odczytu wyniku końcowego. Nadal obowiązują udokumentowane**. pominięcia przypadków testowych, takie jak przypadek działającej bazy danych; pomyślne zadania nie
potwierdzają pokrycia integracji na żywo ani każdego przykładu wbudowanego w dokumentację.
Historia integracji
PR-y modułów przygotowano jako natywne serie i niezależne PR-y, a następnie scalono

### z

3 grudnia 2026 r. Zachowano wcześniejszą kolejność przeglądu
do `main` odniesienia:
Natywna seria

- następnie **1287**: [#1278][pr1278] Natywna seria [#1284][pr1284].
- , następnie **1299**: [#1279][pr1279], [#1289][pr1289]Zestaw .NET modułu 04 korzysta z pomocnika modułu 03. [#1301][pr1301];
  Natywna seria
- następnie **1300**: [#1277][pr1277] Pozostałe PR-y modułów były niezależne. Aktualizacje dokumentacji historycznej w katalogu głównym [#1290][pr1290].
- znajdują się w
  ; ten raport i infrastruktura CI znajdują się w [#1280][pr1280]Bazowa seria
  [#1281][pr1281].

kolejność/główka/kolejkowe zabezpieczenia sprawdzono przed rejestracją, a dokładne/warunki końcowe zweryfikowano po niej. Rejestracja serii
nie **scaliła** sama z siebie PR-ów, nie włączyła automatycznego scalania ani nie odrzuciła alertów, nie zmieniła baz innych właścicieli i nie zmodyfikowała
PR-ów
ustawień. Kolejne scalenia są odnotowane w historii PR-ów.

## Dokumentacja i pozostałe prace operatora

Pierwotnie potwierdzone brakujące lokalne odwołania i wycofane adresy docelowe zostały
naprawione lub usunięte w PR-ach odpowiednich modułów. Linki zastępcze
sprawdzono, a nie zgadywano. Ograniczone dostępem/warunkowe adresy docelowe pozostają
wyraźnie oznaczone jako niezweryfikowane. Dowody z ograniczonego lintowania nie potwierdzają
czystości całego repozytorium: zachowane uwagi dotyczące formatowania, zwłaszcza długie wiersze w modułach 01/02/04 oraz
niektóre zaawansowane materiały, zostały ujawnione w poszczególnych PR-ach. Pełna
kontrola linków Markdown przed scaleniem rozwiązała problem **818 lokalnych odwołań** w **174
dokumentach**. Spośród **449 zewnętrznych adresów docelowych**, **441** zwróciło powodzenie; osiem pozostaje
niezweryfikowanych z powodu odmów/odpowiedzi warunkowych, limitów czasu sieci lub dwóch
stron nawigacji społecznościowej GitHuba zwracających anonimowy HTTP 404. Nie poświadczono kotwic, surowego HTML-a, adresów URL czasu działania ani zachowania interfejsu użytkownika po zalogowaniu. Oddzielna kontrola wyłącznie lokalna
nad angielskimi dokumentami
w ramach tej aktualizacji (poza `translations/` i
`translated_images/`) wykryła **1 520 lokalnych odwołań do plików** w **dokumentach**
i nie wykryła żadnego faktycznie brakującego celu; jedyna oflagowana pozycja to fałszywy alarm dotyczący bloku kodu
w `03-GettingStarted/10-advanced/README.md`. Zastosowano inną
metodę liczenia niż w powyższych danych historycznych, więc tych dwóch zestawów nie można
porównywać; linków zewnętrznych nie sprawdzono ponownie, więc nadal pozostają **NIEZWERYFIKOWANE**
dla stanu po scaleniu.

Każdy zmieniony angielski plik źródłowy Markdown wymaga ponownego tłumaczenia po przeglądzie. Każdy
PR modułu i ścieżki dla początkujących wymienia dokładne ścieżki źródłowe; ograniczony
końcowy `retranslation-paths.json` zawiera sumę dla PR-ów migracyjnych. Ta
aktualizacja zmienia również `README.md`, `changelog.md` i `REMEDIATION_REPORT.md`.
Nie edytuj ręcznie wygenerowanych tłumaczeń. W `main` commicie `5fea3b7`, żaden commit
nie zmienił `translations/` od 2 grudnia 2026 r., więc przetłumaczone kopie są opóźnione względem
Śledzony jest tylko `samples-ci.yml` w
`.github/workflows/`; proces tłumaczeniowy Co-op Translator, który `AGENTS.md` odwołuje się do
nie znajduje się w tym checkoutcie. Opiekunowie muszą potwierdzić utrzymywany
proces Co-op Translator, a nie zakładać, że regeneracja została uruchomiona.

Pozostałe działania wymagają upoważnionego opiekuna lub zatwierdzonego środowiska:

1. Po scaleniu PR-ów ponownie uruchom wszystkie stronicowane eksporty alertów oraz nowe
   skany natywnych porad bezpieczeństwa i porównaj je z powyższym historycznym zrzutem danych.
   Nie uznawaj scalonych poprawek za zamknięte alerty. Uzgodnij trzy
   nieaktualne względem punktu odniesienia rekordy przed odrzuceniem któregokolwiek.
2. Potwierdź skanowanie sekretów, ochronę przed wypychaniem, ustawienia aktualizacji zabezpieczeń i
   rzeczywisty zakres CodeQL. W przypadku poufnych zgłoszeń postępuj zgodnie z procedurą MSRC.
3. Ukończ testy działającego wystawcy/PKCE/CIMD, bazy danych/RLS, modelu, chmurowego/proxy, interfejsu użytkownika i
   wdrożenia, korzystając z zatwierdzonych zasobów i danych uwierzytelniających. Nie traktuj atrap
   ani lokalnych testowych elementów loopback jako tych integracji.
4. Zbadaj ograniczenia upstreamowych SDK i zablokowane dowody ze skanera, a także zweryfikuj
   pełny zestaw testów zgodności, zanim zadeklarujesz pełną zgodność.
5. Wygeneruj ponownie tłumaczenia za pomocą utrzymywanego procesu i potwierdź, że
   został uruchomiony, ponieważ scalone zmiany w angielskiej wersji nie zostały jeszcze odzwierciedlone.

**Podsumowanie:** zmiany migracyjne i dotyczące ścieżki dla początkujących zostały scalone z
`main`. W `5fea3b7`hostowanej walidacji Sample (29 z 29 zadań) i CodeQL
(sześć z sześciu analiz) zakończyło się powodzeniem, przykłady dydaktyczne pierwszej strony mają aktualne
działające zamienniki offline, a pozostałe luki są udokumentowane. Aktualny
stan karty Security nie został ponownie sprawdzony na potrzeby tego raportu: 182 otwarte alerty
z historycznego zrzutu danych poprzedzają scalenia i nie są aktualną liczbą.
Pełna certyfikacja wdrożenia, skanera i protokołu nie została **potwierdzona**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
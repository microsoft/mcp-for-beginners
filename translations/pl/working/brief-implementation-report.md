# Raport z wdrożenia: analiza luk produkcyjnych

Ta lekcja obejmuje [specyfikację MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Data raportu:** 2026-12-05.
**Brief:** „MCP dla początkujących: czego wciąż brakuje obecnemu kursowi, by nadawał się do produkcji”,
audytowany `063e064` względem stabilnej rewizji 2026-07-28.
**Podstawa gałęzi:** `063e06425d9eebc2074ab2c85810ecd13ea32140`.
**Zakres:** angielskie źródła w modułach 00–12, dokumenty główne i CI. Nie zmieniono żadnego pliku w
`translations/` ani w `translated_images/` .

> [!NOTE]
> Ten raport zastępuje stwierdzenia o nierozwiązanych lukach w
> [inwentaryzacji migracji z 2026-07-28](mcp-2026-07-28-migration.md) w miejscach, w których te dwa dokumenty
> są rozbieżne. Inwentaryzacja pozostaje niezmieniona jako datowana historia audytu.

## Jak czytać wyniki

**Brakująca bramka klienta/serwera została już zaimplementowana.** Uzgodnienie planu
z 5 grudnia wykazało, że pierwotna bramka sprawdzała wyłącznie serwery. Dalsze prace
dodały wszystkie 32 wymagane scenariusze klienta ze upstreamu oraz klienta negatywnego, zachowując
dowody. Wszystkie 36 wierszy macierzy ma status OK według kryteriów/uruchomieniowych
podanych poniżej, ale nie stanowi to certyfikacji gotowości do produkcji. Naprawiono pięć kanonicznych
błędów serwera; **29 pozostałych jawnie oznaczono jako niezaimplementowane
w zakresie lekcji**.

- **Przetestowano** oznacza, że test umieszczony w repozytorium sprawdza dane zachowanie i zakończył się powodzeniem w
  poniższym środowisku.
- **Nauczane** oznacza, że lekcja wyjaśnia regułę, ale żaden przykład z kursu nie ma
  wykonywalnej implementacji. Podano przyczynę.
- **NIEZWERYFIKOWANE** oznacza, że kontrola nie została uruchomiona; podano przyczynę.
- Status OK w macierzy luk oznacza, że wykonano zalecane w briefie działanie, a jego
  test lub testy zakończyły się powodzeniem. Nie certyfikuje to każdej
  implementacji w kursie.

## Środowisko

| Narzędzie | Używana wersja | Cel repozytorium |
| --- | --- | --- |
| Python | 3.13.14 | 3.13.17 (niedostępny na maszynie kompilacyjnej; dokładna poprawka NIEZWERYFIKOWANA) |
| `mcp` (SDK Python) | 2.3.0 | 2.3.0 |
| pytest | 9.2.0 | 9.2.0 |
| Node.js | 26.14.0 | 26.14.0 |
| SDK .NET | 10.0.404 | 10.0.404 |
| `ModelContextProtocol` (C#) | 2.4.1 | 2.4.1 |
| Java (Temurin) / Maven | 25.0.5.1 / 3.9.11 | 25.0.5.1+2 |
| Rust (`rustc`, `cargo`) / `rmcp` | 1.100.1 / 3.12.1 | 1.100.1 / 3.12.1 |
| Zgodność z upstreamem | `@modelcontextprotocol/conformance@0.2.0-alpha.12` w `c37eec8` | Zobacz [przypiętą wersję zgodności](#open-decisions-and-defaults) |

Wszystkie lokalne uruchomienia wykonano w systemie Windows 11. Przywracanie pakietów korzystało z wewnętrznego serwera lustrzanego, dlatego
przywracanie z publicznego npm lub PyPI jest NIEZWERYFIKOWANE.

Powyższe środowisko lokalne różni się od
[zaobserwowanych uruchomień GitHub Actions](#observed-github-actions).
[Datowane obserwacje zdalne](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
wykorzystały tego samego klienta Python, bez poświadczeń i wywołań narzędzi.

## Odtworzenie sekcji 10

| Polecenie | Wynik |
| --- | --- |
| `python ./03-GettingStarted/17-stateless-core/test_protocol.py -- python ./03-GettingStarted/17-stateless-core/solution/python/server.py` | 5 testów OK, w tym akceptacja Origin localhost/127.0.0.1 i odrzucenie Origin zewnętrznego |
| `python ./03-GettingStarted/18-multi-round-trip/test_protocol.py -- python ./03-GettingStarted/18-multi-round-trip/solution/python/server.py` | 5 testów OK |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/samples/python/test_calculator.py ./03-GettingStarted/tests/python/test_mrtr.py` | 8 zaliczonych |
| `python -m pytest -q -p no:cacheprovider ./03-GettingStarted/tests/python/test_protocol.py` | 18 zaliczonych |
| `python -m pytest -q -p no:cacheprovider ./06-CommunityContributions/samples/python/test_csv_server.py` | 6 zaliczonych |

Wszystkie pięć poleceń uruchomiono ponownie 5 grudnia po zmianach dotyczących obserwacji zdalnych.
Po zmianie dotyczącej Origin loopback ponownie uruchomiono testy protokołu 3.17 oraz oba
uruchomienia serwera upstream: serwer lekcyjny ma 29 znanych, 0 nieoczekiwanych i 0 nieaktualnych
kontroli bazowych, a test referencyjny przechodzi wszystkie 37 wymaganych scenariuszy
bez wartości bazowych. Rozszerzony zestaw migracyjny osobno zaliczył **25 testów,
21 podtestów**; ; pięć testów obserwacyjnych korzysta wyłącznie z loopbacku lub zamrożonych ramek.

Sonda gotowości HTTP 3.18 nie przekracza już limitu czasu przy pierwszym uruchomieniu po zimnym starcie. Poprawka
znajduje się w [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py);
żadne asercje nie zostały osłabione.

### Przykładowe zestawy CI i językowe

Przykładowy program uruchamiający jest dostępny [`samples_ci.py`](../../../.github/scripts/samples_ci.py), a steruje nim
plik [`samples.json`](../../../.github/samples.json). Jego własne testy jednostkowe przechodzą (55 OK,
w tym wybór trybu offline zestawu migracyjnego po zmianie zdalnego zapisu).
Są to wyniki poszczególnych zestawów, a nie wskaźnik zaliczenia całego kursu.

| Ekosystem | Wynik | Nie uruchomiono — przyczyna |
| --- | --- | --- |
| npm (TypeScript) | Zaliczone | Brak |
| pip (Python) | Zaliczone | `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit` NIEZWERYFIKOWANE (wymaga hosta AI Toolkit). Polecenie zestawu modułu 05 przechodzi (33 zaliczone), ale instalacja w CI jest NIEZWERYFIKOWANA, ponieważ serwer lustrzany ma nieaktualną wersję `openai==3.61.0`, czyli przypiętą wersję upstreamu Dependabot |
| NuGet (.NET) | Zaliczone | Brak |
| Maven (Java) | Zaliczone | Brak |
| Cargo (Rust) | Zaliczone | `03-llm-client` i `06-http-streaming` serwer HTTP wymagają kompilatora C dla `ring`/`aws-lc-sys`; na tej maszynie NIEZWERYFIKOWANE |
| Zgodność z upstreamem | Dalsze lokalne uruchomienia: 32 wymagane scenariusze klienta zaliczone (402 kontrole); zaliczono 37 wymaganych scenariuszy serwera testowego; obie kontrole negatywne zakończyły się dokładnie zgodnie z oczekiwaniami; serwer kanoniczny ma 29 znanych, 0 nieoczekiwanych i 0 nieaktualnych błędów | Wcześniejsze GitHub Actions pod adresem `def2bac38` obejmowały tylko serwery i 34 kanoniczne błędy; nie potwierdzają dalszych prac |

Samo `pytest` w `05-AdvancedTopics` służyło wcześniej do rekurencyjnego zbierania folderów laboratoryjnych,
przez co `client.py` i `server.py` nazwy wchodziły w konflikt.
[`05-AdvancedTopics/pytest.ini`](../../../05-AdvancedTopics/pytest.ini) ogranicza je teraz
do zestawu testów modułu, zgodnie z poleceniem CI. Laboratoria zachowują własne
`unittest` polecenia.

### Zaobserwowane GitHub Actions

Uruchomienie [testu zgodności](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520711)
zakończyło się powodzeniem **2026-12-05 o 01:58:02 UTC** dla
`def2bac38bfe60a1c4e59e6d28f708eaef134846`. W dziennikach widać:

- Serwer kanoniczny: 34 znane błędy bazowe, 0 nieoczekiwanych, 0 nieaktualnych.
- Serwer testowy: brak niezaliczonych wymaganych kontroli.
- Test negatywny: kod wyjścia 1 dokładnie dla trzech oczekiwanych kontroli wersji.

Uruchomienie [przykładowego CI](https://github.com/microsoft/mcp-for-beginners/actions/runs/47464520813)
dla tej samej rewizji zakończyło się powodzeniem **2026-12-05 o 02:08:12 UTC**:
wszystkie **58 zadań** zakończyło się powodzeniem (wybór oraz 57 przykładowych zadań). Obejmuje to
testy uwierzytelniania TypeScript, sterowniki przewodowe, zestawy Python,/kontrakty .NET i zestawy Java/Rust.
Przepływ pracy uruchomiono na `ubuntu-24.04`; pięć zadań językowych lekcji 3.20, w tym
nowe testy obserwacji zdalnych w trybie offline, zakończyło się powodzeniem. Są to wyniki
zadań przepływu pracy, a nie wskaźnik zaliczenia przypadków testowych w całym kursie.

Te uruchomienia zastępują wcześniejsze dowody pod adresem `da9ffd081`, w tym
wcześniejszą uwagę raportu o oczekującej weryfikacji w systemie Linux. Potwierdzają wyłącznie wskazaną rewizję;
ani zadanie oczekujące w kolejce, ani zaliczenie wcześniejszej rewizji nie poświadcza nowszego zatwierdzenia.

### Dalsze prace nad zgodnością, 5 grudnia

Nowa [bramka klienta](../.github/conformance/README.md#sdk-client-and-negative-client)
nie ma wartości bazowych błędów. Wszystkie 32 wymagane scenariusze przechodzą, w tym
przypadki z negatywnym wystawcą, podnoszenie poziomu zakresu, metadane, odwzorowanie nagłówków i MRTR.
Siedem dodatkowych scenariuszy informacyjnych jest jawnie nieobsługiwanych przez ten
sterownik, a ich błędy upstreamu są osobno zachowane.

Klient z brakującymi metadanymi kończy się niepowodzeniem wyłącznie w teście
`request-metadata:sep-2575-client-populates-meta`. Siedem testów programu uruchamiającego obejmuje
brakujące wyniki, nieoczekiwane powodzenia i błędne niepowodzenia. Dwa testy z rzeczywistą bramą
obejmują naprawiony strumień subskrypcji i metadane tożsamości. Wszystkie pięć
poleceń z §10 zachowuje zarejestrowane wyniki zaliczenia po wprowadzonych zmianach.

Liczba błędów w kanonicznej wartości bazowej spadła z 34 do 29 po naprawieniu buforowanych
odpowiedzi listen, dodaniu metadanych wersji repliki i dopuszczeniu Origin ograniczonego do loopbacku
w portach językowych HTTP 3.17.
Każdy pozostały wpis oznaczono jako `not implemented in lesson scope`;
przykład koszyka z dwoma narzędziami nie udostępnia możliwości serwera testowego upstreamu.
Niezależnie od tego pełny test referencyjny przechodzi wszystkie 37 wymaganych scenariuszy serwera
bez wartości bazowej. Wynik testu nie certyfikuje przykładowej implementacji z lekcji.

Przypięty `json-schema-ref-no-deref` mock klienta wymaga jawnego
wybrania starszego cyklu życia. Jego zaliczenie dowodzi bezpiecznej obsługi, `$ref` a nie obsługi przewodowej z lipca
. Sterownik odnotowuje ten wyjątek wraz z pozostałymi dowodami dotyczącymi komunikacji przewodowej.

## Zaktualizowana macierz luk

Każdy wiersz zachowuje sformułowanie briefu dotyczące danego obszaru. Numery wierszy w briefie odnoszą
się do zatwierdzenia poddanego audytowi.

| Obszar specyfikacji | Poprzednio | Obecnie | Dowody | Pozostałe kwestie lub blokada |
| --- | --- | --- | --- | --- |
| Nowoczesna koperta żądania i błędy wersji | OK | OK | Opisana koperta w [pierwszym serwerze](../03-GettingStarted/01-first-server/README.md); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) testuje `-32022` wraz z `supported`/`requested` | Brak |
| Czy klient musi najpierw przeprowadzić rozpoznanie? | NIEPOPRAWNIE | OK | [Inspektor](../03-GettingStarted/13-mcp-inspector/README.md) teraz mówi „ten klient najpierw przeprowadza rozpoznanie” i pokazuje dwa prawidłowe pierwsze żądania; [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) wysyła `tools/list` jako pierwsze nowoczesne żądanie w pięciu językach | Brak |
| Pola tożsamości a uwierzytelnianie | NIESPÓJNE | OK | [Bezpieczeństwo](../02-Security/README.md) i [Podstawowe pojęcia](../01-CoreConcepts/README.md) są zgodne: tożsamość jest zaleceniem SHOULD i konwencją przykładową. [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py) `test_identity_comes_from_token_not_client_info_or_headers` | Brak |
| Zgodność stdio i mechanizm awaryjny | POWIERZCHOWNE | OK | Zamrożone elementy równorzędne w [lekcji 3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) (25 testów, w tym zabezpieczenia obserwacji zdalnych) oraz porty TypeScript, C#, Rust i Java. Błędy uprawnień są oddzielone od mechanizmu awaryjnego | Zdalne obserwacje nie potwierdzają obsługi lipcowej wersji hostowanej |
| Brak sesji; uchwyty nadawane przez serwer | OK | OK | Sformułowanie „bilet roszczenia” w [3.17](../03-GettingStarted/17-stateless-core/README.md); uchwyt klienta A jest odrzucany dla klienta B w [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Brak |
| Wymagane nagłówki HTTP i przestarzałe GET | OK | OK | Przypadki negatywne nagłówków ponownie wykorzystane w [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py), w tym `test_tools_list_without_mcp_name_passes` | Brak |
| Odwzorowywanie parametrów niestandardowych i zasady bramy | POWIERZCHOWNE | OK | [Laboratorium bramy](../05-AdvancedTopics/mcp-gateway-policy/README.md): opisane, niepoufne `region`, prawidłowe/nieprawidłowe adnotacje, niezgodność treści; Python (44 testy) i [TypeScript](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) (27) | Opcjonalna zasada APIM nie jest stosowana do działającej bramy (NIEZWERYFIKOWANE; brak płatnych zasobów) |
| Utracona odpowiedź SSE, ponowienia | POWIERZCHOWNE | OK | Testy utraconej odpowiedzi bramy (nowy identyfikator żądania nie powtarza zapisu); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py); [ślady czasu rzeczywistego](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Ślady czasu rzeczywistego korzystają z transportów w pamięci |
| Subskrypcje a powiadomienia o żądaniach | POWIERZCHOWNE | OK | [Lekcja 3.19](../03-GettingStarted/19-subscriptions/README.md): potwierdzenie, filtr, identyfikator subskrypcji, przerwanie i ponowne nasłuchiwanie, `test_graceful_close_then_relisten_and_refetch`; [rejestrator komunikacji przewodowej](../../../03-GettingStarted/19-subscriptions/solution/python/wire_recorder.py) | tylko Python |
| Pola pamięci podręcznej i stabilna kolejność narzędzi | OK | OK | Kontrole 3.17; [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py) | Brak |
| Prywatna pamięć podręczna, stronicowanie, ekonomika pamięci podręcznej promptów | POWIERZCHOWNE | OK | [Laboratorium buforowania](../04-PracticalImplementation/caching/README.md); [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py) (13: zimne/ciepłe/wygasłe liczniki, różne kursory, zmiana klienta, jedno `listChanged` unieważnienie, MRTR nigdy nie jest buforowane, stabilność prefiksu promptu mierzona osobno); [Port TypeScript](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) (8) | Stabilność prefiksu promptu jest mierzona w bajtach, a nie trafieniami w pamięć podręczną dostawcy |
| Błędy zasobów i zarezerwowanych zakresów | OK | OK | Skrócona ściąga błędów w [przewodniku z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) obejmuje `-32021`, stary serwer `-32002` i zarezerwowany zakres | Brak |
| Usunięte metody i przestarzałe logowanie | OK | OK | Informacja o poziomach logowania na karcie referencyjnej; `ping` i `logging/setLevel` zwraca `404` z `-32601` w [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) | Brak |
| Propagacja śledzenia przez przeskok MCP | SHALLOW | OK | W3C `traceparent`/`tracestate`/`baggage` asercje w testach bramy; skorelowane ślady w dwóch procesach w [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Nie uruchomiono backendu eksportera |
| MRTR i `resultType` | OK | OK | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) odrzuca nieznaną wartość i ogranicza znaczenie „brak oznacza kompletność” do wcześniejszych peerów | Brak |
| Elicytacja w trybie URL | SHALLOW | OK | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) (22): dokładny cel, zgoda, brak wstępnego pobierania, brak sekretu w ramkach, ponowienie w celu uzyskania wyniku, brak `elicitation/complete`; zgodność z Javą [`UrlClientTest`](../../../03-GettingStarted/18-multi-round-trip/solution/java/src/test/java/com/microsoft/mcp/sample/mrtr/UrlClientTest.java) | Nie uruchomiono przeglądarki; celem jest fixture loopback |
| Roots/Sampling jako pojęcia zgodności | OK | OK | [3.14](../03-GettingStarted/14-sampling/README.md) zachowuje swój URL i przekierowanie; [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) zaczyna od jawnych argumentów; [5.6](../05-AdvancedTopics/mcp-sampling/README.md) to „Bezpośrednie wywołanie modelu” | Brak |
| Ogólna negocjacja rozszerzeń | SHALLOW | OK | To samo żądanie z rozszerzeniem i bez niego w [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py) i [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py); mechanizm awaryjny EMA w przypadku braku obsługi | Brak |
| Polityka wydawania rozszerzeń | OUTDATED | OK | Experimental, Beta i Stable oraz obsługa na poziomie pakietu, przewodu i hosta w [przewodniku z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brak |
| Async Tasks | SHALLOW | OK | [laboratorium Tasks](../05-AdvancedTopics/mcp-tasks/README.md): włączenie opcjonalne, natychmiastowe wykonanie lub zadanie, restart, odpytywanie z losowym odstępem, `tasks/update`, wynik końcowy, zamiar anulowania, niewłaściwy wywołujący; Python (21 testów) i C# [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | specyfikacja Tasks przypięta do `ext-tasks@cc9aaac`; brak laboratorium Tasks dla TypeScript i Rust |
| MCP Apps | OK | OK | Porównanie hosta bez interfejsu użytkownika w [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Brak |
| Zarządzane uwierzytelnianie dla przedsiębiorstw i rozszerzenie M2M | MISSING | OK | [opcjonalny moduł dla przedsiębiorstw](../05-AdvancedTopics/mcp-enterprise-auth/README.md): siedem transkryptów HTTP, Python (33 testy) i TypeScript (13); trzy odrębne grupy odbiorców, odrzucanie niewłaściwej grupy odbiorców i mechanizm awaryjny na wypadek braku obsługi | Tylko lokalni wystawcy: rzeczywiste Entra i Okta, asercje SAML oraz `server/discover` w fixture są UNVERIFIED |
| Skills, Server Cards, Events | MISSING | OK | [Strona porównawcza](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) z etapem i datą; jeden ograniczony moduł opcjonalny w [`mcp-beta-extensions`](../05-AdvancedTopics/mcp-beta-extensions/README.md) (17 testach); kontrole kart i umiejętności w [`test_discover_vs_trust.py`](../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py) | Umiejętności są testowane wyłącznie po stronie hosta |
| OAuth, metadane zasobów, CIMD/DCR | OK | OK | Kolejność rejestracji podana w [Zabezpieczenia](../02-Security/README.md); test awaryjny DCR pozostaje | Brak |
| Kontrole pomylenia RFC 9207 | OK | OK | Lekcja odsyła do `flow.test.ts` przypadku i wymienia trzech wystawców | Brak |
| Zakresy i podwyższenie poziomu uwierzytelnienia | SHALLOW | OK | Suma zakresów, ograniczona liczba ponowień, odmowa zachowuje istniejący dostęp: testy podwyższenia poziomu uwierzytelnienia w bramie | Brak przepływu przeglądarkowego PKCE (UNVERIFIED) |
| Tokeny odświeżania i wykrywanie wystawcy na podstawie ścieżki | SHALLOW | OK | Kolejność wykrywania wystawcy ze ścieżką i odrzucony token odświeżania w testach dla przedsiębiorstw; żadne z nich nie rozszerza dostępu | Brak |
| Przekazywanie tokenów, deputy, SSRF, kradzież uchwytu | OK | OK | „Przejęcie uchwytu stanu” dla nowoczesnych endpointów w [Zabezpieczenia](../02-Security/README.md) | Brak |
| Zatruwanie narzędzi, wstrzyknięte dane wyjściowe narzędzia, łańcuch dostaw | SHALLOW | OK | Bramka offline w [odkrywanie a zaufanie](../06-CommunityContributions/discover-vs-trust/README.md): zmieniony opis wymaga ponownej zgody, dane wyjściowe pozostają danymi; kontrole projektowania narzędzi | Brak |
| Rejestr/wykrywanie/publikowanie | SHALLOW | OK | Lokalnie `server.json` zweryfikowane względem przypiętego schematu; uzgodniona tożsamość pakietu i przestrzeń nazw; brak publicznego zgłoszenia | Brak |
| Inspector, kontrakty i regresja | SHALLOW | OK | [`conformance.yml`](../../../.github/workflows/conformance.yml) obejmuje teraz 32 wymagane scenariusze klienta SDK i 37 wymaganych scenariuszy serwera fixture, zachowane zapisy przewodowe oraz kontrole negatywne z dokładnymi błędami dla obu ról; [wyniki dalszych działań](#conformance-follow-up-december-5) | Serwer kanoniczny zachowuje 29 kontroli oznaczonych jako `not implemented in lesson scope`; poprawny wynik fixture nie stanowi jego certyfikacji. Jeden mock klienta z upstreamu jest wyraźnie przestarzały; siedem scenariuszy informacyjnych nie jest obsługiwanych przez ten sterownik. Inspector 2.17.0 pozostaje UNVERIFIED |
| Skalowanie, serverless i koszty/opóźnienie | SHALLOW | OK | [Laboratorium z dwiema replikami](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md): oddzielne procesy, współdzielony magazyn, odtworzona replika, opóźnienie i skorelowane ślady (7 testów) | Wdrożenie ACA jest opcjonalnym modułem dodatkowym i nie zostało uruchomione (UNVERIFIED; płatne) |
| Projektowanie narzędzi i ustrukturyzowane wyniki | SHALLOW | OK | [Projektowanie narzędzi](../08-BestPractices/tool-design/README.md) (37 testów): dane wyjściowe w postaci tablic i wartości skalarnych, błąd schematu, ograniczona kompozycja, tylko lokalnie `$ref` | Wybór narzędzia przez model korzysta z deterministycznego stubu, a nie działającego modelu |
| Pusty kursor paginacji | OK | OK | Puste i pominięte kursory testowane osobno w [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py) | Brak |
| Migracja między językami | INCONSISTENT | OK | Jeden [wspólny transkrypt przewodowy](../../../03-GettingStarted/17-stateless-core/wire-transcript.json); [kart](../../../03-GettingStarted/20-migrate-legacy-peer/cards) na język; [macierz możliwości](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) z [datowanymi zrzutami Learn](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) i oczekiwaną nieobsługiwaną nowoczesną sondą | Go i Ruby to wyłącznie materiały referencyjne; hostowane rewizje Foundry pozostają UNVERIFIED |
| Wskazówki dla współtwórców i aktualność materiałów dowodowych | OUTDATED | OK | [AGENTS.md](../AGENTS.md) używa zakresu 00–12, wiersza C# 2.4.1 i jawnej reguły zastępowania | Brak |

## Pokrycie listy kontrolnej wymagań normatywnych

| Pozycja listy kontrolnej | Lekcja | Test | Wynik |
| --- | --- | --- | --- |
| M1 Brak sesji; uchwyty nie są uprawnieniami | [3.17](../03-GettingStarted/17-stateless-core/README.md), [Zabezpieczenia](../02-Security/README.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py) (odmowa dostępu wywołującemu B do uchwytu wywołującego A); [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Przetestowano |
| M2 Bez initialize; dla każdego żądania `_meta`; `-32022` | [3.17](../03-GettingStarted/17-stateless-core/README.md), [pierwszy serwer](../03-GettingStarted/01-first-server/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py); [`test_transcript.py`](../../../03-GettingStarted/17-stateless-core/test_transcript.py) | Przetestowano |
| M3 `server/discover`; reguły sondowania stdio | [3.20](../03-GettingStarted/20-migrate-legacy-peer/README.md), [3.13](../03-GettingStarted/13-mcp-inspector/README.md) | [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) i porty | Przetestowano |
| M4 `subscriptions/listen` | [3.19](../03-GettingStarted/19-subscriptions/README.md) | [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Przetestowano (Python) |
| M5 Brak `ping`/`logging/setLevel`; dla każdego żądania `logLevel` | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_advanced.py`](../../../05-AdvancedTopics/tests/test_advanced.py); [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Przetestowano |
| M6 Tasks włączane opcjonalnie; pobranie/aktualizacji/anulowanie | [laboratorium Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`SelfTest.cs`](../../../05-AdvancedTopics/mcp-tasks/solution/csharp/SelfTest.cs) | Przetestowano |
| M7 MRTR `input_required`, nowy identyfikator, nieprzezroczysty i ograniczony stan | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_protocol.py`](../../../03-GettingStarted/18-multi-round-trip/test_protocol.py); [`test_mrtr.py`](../../../03-GettingStarted/tests/python/test_mrtr.py) | Przetestowano |
| M8 `resultType`; nieznane wartości odrzucane; brak dopuszczalny wyłącznie dla starszych peerów | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_result_type.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_result_type.py) | Przetestowano |
| M9 Brak wznawiania SSE; nowy identyfikator; bezpieczeństwo ponownego odtwarzania na poziomie aplikacji | [laboratorium bramy](../05-AdvancedTopics/mcp-gateway-policy/README.md), [sidecary](../08-BestPractices/reliability-sidecars/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_subscriptions.py`](../../../03-GettingStarted/19-subscriptions/solution/python/test_subscriptions.py) | Przetestowano |
| m1 Negocjacja rozszerzeń | [laboratorium Tasks](../05-AdvancedTopics/mcp-tasks/README.md), [opcjonalny moduł Beta](../05-AdvancedTopics/mcp-beta-extensions/README.md) | [`test_tasks.py`](../../../05-AdvancedTopics/mcp-tasks/solution/python/test_tasks.py); [`test_events.py`](../../../05-AdvancedTopics/mcp-beta-extensions/solution/python/test_events.py) | Przetestowano |
| m2 Klucze śledzenia W3C w `_meta` | [laboratorium bramy](../05-AdvancedTopics/mcp-gateway-policy/README.md), [dwie repliki](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`test_two_replicas.py`](../../../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/solution/python/test_two_replicas.py) | Przetestowano |
| m3 Deterministyczna `tools/list` kolejność | [3.17](../03-GettingStarted/17-stateless-core/README.md) | [`test_protocol.py`](../../../03-GettingStarted/17-stateless-core/test_protocol.py) | Przetestowano |
| m4 `Mcp-Method`, `Mcp-Name`, `Mcp-Param-*`; `400`/`-32020`; nie dane uwierzytelniające | [laboratorium bramy](../05-AdvancedTopics/mcp-gateway-policy/README.md) | [`test_gateway.py`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/python/test_gateway.py); [`gateway.test.ts`](../../../05-AdvancedTopics/mcp-gateway-policy/solution/typescript/test/gateway.test.ts) | Przetestowano |
| m5 `ttlMs`/`cacheScope`; prywatne pamięci podręczne; TTL to nie odpytywanie | [laboratorium buforowania](../04-PracticalImplementation/caching/README.md) | [`test_caching.py`](../../../04-PracticalImplementation/samples/python/tests/test_caching.py); [`cache.test.ts`](../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Przetestowano |
| m6 Brakujący zasób `-32602`; akceptuj starsze wersje `-32002` | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py); [`test_migration.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/test_migration.py) | `-32602` przetestowano; akceptowanie `-32002` jest omawiane (brak fixture starszego serwera zasobów) |
| m7 RFC 9207 `iss` | [Zabezpieczenia](../02-Security/README.md) | `02-Security/samples/cimd-dcr-auth/test/flow.test.ts`; testy dla przedsiębiorstw | Przetestowano |
| m8 DCR `application_type` | [Zabezpieczenia](../02-Security/README.md), [transkrypt 07 dla przedsiębiorstw](../05-AdvancedTopics/mcp-enterprise-auth/transcripts/07-client-registration.md) | `cimd-dcr-auth` test DCR; [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Przetestowano |
| m9 Dane uwierzytelniające powiązane z wystawcą | [Zabezpieczenia](../02-Security/README.md) | `flow.test.ts`; testy Python i TypeScript dla przedsiębiorstw | Przetestowano |
| m10 JSON Schema 2020-12; dowolna wartość JSON; bez sieci `$ref`; ograniczone składanie | [Projektowanie narzędzi](../08-BestPractices/tool-design/README.md) | [`test_tool_design.py`](../../../08-BestPractices/tool-design/solution/python/test_tool_design.py); testy schematu wyjściowego 3.20 | Przetestowano |
| m11 Nie `elicitation/complete`; tryb URL dla danych wrażliwych | [3.18](../03-GettingStarted/18-multi-round-trip/README.md) | [`test_url_mode.py`](../../../03-GettingStarted/18-multi-round-trip/solution/python/test_url_mode.py) | Przetestowano |
| Przydzielanie błędów | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | `-32020` brama, `-32021` Zadania, `-32022` 3.17 | Przetestowano; uczy się zasady „nigdy nie emituj `-32002` ani `-32042`” |
| D1 Korzenie, próbkowanie, logowanie protokołu | [3.14](../03-GettingStarted/14-sampling/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md), [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Przetestowano zamienniki: jawna odmowa uchwytu w `test_advanced.py`; dla każdego żądania `logLevel` w [`test_protocol.py`](../../../03-GettingStarted/tests/python/test_protocol.py) | Przetestowano zamienniki; uczy się daty kwalifikowalności 2027-07-28, a nie obietnicy usunięcia |
| D2 Stary HTTP+SSE | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Starsze nieoprawione `404` w `05-AdvancedTopics/tests/conftest.py` | Przetestowano |
| D3 Próbkowanie `includeContext` | [5.6](../05-AdvancedTopics/mcp-sampling/README.md) | Brak | Uczy się, że obecnie żadna próbka nie wysyła Sampling |
| D4 DCR wyłącznie dla zgodności | [Bezpieczeństwo](../02-Security/README.md) | Zachowano test awaryjny DCR | Przetestowano |
| PR 2710 ograniczenia liczbowe | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brak | Uczy się poprawki generatora schematów, która nie wpływa na środowisko uruchomieniowe |
| Cykl życia SEP-2596, proces SEP-1850 | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md) | Brak | Przedstawione jako proces, a nie RPC |
| Tokeny odświeżania SEP-2207 | [Opcjonalny temat dla przedsiębiorstw](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Odrzucony test tokena odświeżania | Przetestowano |
| Gromadzenie zakresów SEP-2350 | [Laboratorium bramy](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Testy podwyższenia uprawnień | Przetestowano |
| Kolejność metadanych AS SEP-2351 | [Opcjonalny temat dla przedsiębiorstw](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Test wystawcy ze ścieżką | Przetestowano |
| PR 2463 lista = autoryzowany zbiór, może być pusty | [przewodnik z 2026-07-28](../01-CoreConcepts/mcp-2026-07-28.md), [laboratorium buforowania](../04-PracticalImplementation/caching/README.md) | Przełączenie wywołującego w `test_caching.py` | Przedstawiono; testowane są listy poszczególnych wywołujących, ale nie pusta lista autoryzowana |
| Stronicowanie: pusty kursor, jeden zakres, losowy/czas ponawiania | [Stronicowanie](../04-PracticalImplementation/pagination/README.md) | [`test_pagination.py`](../../../04-PracticalImplementation/samples/python/tests/test_pagination.py); `test_poll_delay_adds_bounded_jitter_and_backs_off_without_a_suggestion` | Przetestowano |
| Anulowanie i ramkowanie HTTP | [Funkcje protokołu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_http_request_contract_and_boundary` (`404` + `-32601`, `202` pusty) | Przetestowano |
| Zachowywanie połączenia SSE, `X-Accel-Buffering: no` | [Funkcje protokołu](../05-AdvancedTopics/mcp-protocol-features/README.md) | `test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json` | Przetestowano |
| Cykl życia stdio, zamykanie, unikatowość identyfikatorów żądań | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [w czasie rzeczywistym](../05-AdvancedTopics/mcp-realtimestreaming/README.md) | testy zamknięcia stdin; test identyfikatora żądania w [`test_traces.py`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | Przetestowano |
| Brak sekretów w formularzach; Roots nie egzekwują zasad; uzupełnianie ograniczone do 100 | [3.18](../03-GettingStarted/18-multi-round-trip/README.md), [5.4](../05-AdvancedTopics/mcp-root-contexts/README.md) | Testy sekretów w ramce w `test_url_mode.py` | Formularze przetestowano; limit 100 omówiono (żaden przykład kursowy nie implementuje uzupełniania) |
| SEP-2484 jest bramką SEP | [README zgodności](../.github/conformance/README.md) | Brak | Omówiono |
| Rozszerzenie: Apps (Stabilne) | [3.15](../03-GettingStarted/15-mcp-apps/README.md) | Istniejący projekt hosta Apps | Omówiono w porównaniu hosta bez interfejsu użytkownika |
| Rozszerzenie: EMA, poświadczenia klienta (Stabilne) | [Opcjonalny temat dla przedsiębiorstw](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | [`test_enterprise_auth.py`](../../../05-AdvancedTopics/mcp-enterprise-auth/solution/python/test_enterprise_auth.py) | Przetestowano (lokalni wystawcy) |
| Rozszerzenie: Tasks (Beta) | [Laboratorium Tasks](../05-AdvancedTopics/mcp-tasks/README.md) | `Mcp-Name` to identyfikator zadania; anulowanie nie oznacza ukończenia | Przetestowano |
| Rozszerzenie: Skills, Server Cards, Events (Beta) | [Strona porównawcza](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | `test_discover_vs_trust.py`; `test_events.py` | Przetestowano (opcjonalny temat) |
| Rozszerzenie: eksperymentalne | [Strona porównawcza](../06-CommunityContributions/discover-vs-trust/extensions-comparison.md) | Brak | Omówiono: przypinanie rewizji, tylko tematy opcjonalne |

## Podsumowanie zmian

| Krótki rozdział | Element | Co się zmieniło | Pliki | Testy | Wynik |
| --- | --- | --- | --- | --- | --- |
| §1, §6.1 | Luka 1: prywatne buforowanie | Klient pamięci podręcznej z dwoma podmiotami; jedno `listChanged` unieważnienie; MRTR nigdy nie jest buforowany | [`caching/`](../04-PracticalImplementation/caching/README.md) | `test_caching.py` (13), `cache.test.ts` (8) | Zaliczone |
| §1, §6.2 | Luka 2: nasłuchiwanie i odzyskiwanie | Lekcja 3.19 z dwoma zarejestrowanymi strumieniami, ponownym nasłuchiwaniem i kluczem operacji | [`19-subscriptions/`](../03-GettingStarted/19-subscriptions/README.md) | `test_subscriptions.py` (14) | Zaliczone |
| §1, §6.3 | Luka 3: trwałe Tasks | Laboratorium Tasks w Pythonie i C# (Pakiet Tasks 2.4.1) | [`mcp-tasks/`](../05-AdvancedTopics/mcp-tasks/README.md) | `test_tasks.py` (21), `SelfTest.cs` | Zaliczone |
| §1, §6.5 | Luka 4: brama | `x-mcp-header` odzwierciedlanie, uwierzytelnione zasady, podwyższanie uprawnień i ślad W3C | [`mcp-gateway-policy/`](../05-AdvancedTopics/mcp-gateway-policy/README.md) | Python 44, TypeScript 27 | Zaliczone |
| §1, §6.7 | Luka 5: bramka migracji | Lekcja 3.20 z zamrożonymi równorzędnymi elementami w pięciu językach | [`20-migrate-legacy-peer/`](../03-GettingStarted/20-migrate-legacy-peer/README.md) | Python 25; TypeScript 30; C# 7; Rust 13; Java 19 | Zaliczone |
| §2 | Karty migracji SDK | Karty TypeScript, Python, C#, Rust i Java; Go/Notatka referencyjna Ruby; uwagi o poziomach i narzędziach | [`cards/`](../../../03-GettingStarted/20-migrate-legacy-peer/cards) | Zestawy testów lekcji 3.20 | Zaliczone |
| §2, §4 | C# 2.4.1 | Przypięte wersje zmieniono z 2.4.0 po testach regresyjnych; dodano pakiet Tasks | `.csproj` pliki w modułach 03–05 | Zestawy testów NuGet | Zaliczone |
| §3 | Wiersze macierzy luk | Wszystkie 36 wierszy ma teraz status OK z uwagami o pozostałych kwestiach | Zobacz [macierz luk](#updated-gap-matrix) | Zgodnie z wykazem | Zaliczone |
| §4 | Sonda gotowości 3.18 | Sonda czeka na rzeczywistą odpowiedź; nie osłabiono żadnego asercji | [`readiness.py`](../../../03-GettingStarted/18-multi-round-trip/readiness.py) | Uruchomienie §10 | Zaliczone |
| §4 | Zgodność Java i Rust | Java 3.17 tylko z podstawowymi funkcjami/przypadki testowe 3.18 i port Java 3.20 dla starszego równorzędnego elementu; Rust 3.17 z wyborem Discover | `17-stateless-core/solution/{java,rust}`, `18-multi-round-trip/solution/java`, `20-migrate-legacy-peer/solution/java` | Zestawy testów Maven i Cargo | Zaliczone |
| §4 | Zastrzeżenia dotyczące hostingu | Strony Foundry informują, że rewizja hostowanego punktu końcowego nie jest poświadczona | [`16-foundry-toolbox`](../03-GettingStarted/16-foundry-toolbox/README.md), [`mcp-foundry-toolbox`](../05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Brak (tekst) | Gotowe |
| §5 | 3.14, 5.4, 5.6, 3.2, 3.13 | Wycofano stare etykiety nawigacyjne, zachowano adresy URL; przepisano zdania dotyczące cyklu życia | Pliki README lekcji | Brak (tekst) | Gotowe |
| §5 | Realtime i sidecary | „Zapytaj ponownie później”, „powiadom mnie o zmianie”, „informuj mnie o postępach” obok siebie, po jednym śladzie błędu dla każdej opcji | [`traces/`](../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) | `test_traces.py` (20) | Zaliczone |
| §6.4 | Zgoda w trybie URL | Tryb formularza a tryb URL, dokładne miejsce docelowe, zgoda, brak wstępnego pobierania, ponowienie w razie braku wyniku | `18-multi-round-trip/solution/{python,java}` | `test_url_mode.py` (22), `UrlClientTest` | Zaliczone |
| §6.6 | Discover nie oznacza zaufania | Rejestr, Server Cards, `server/discover` i `tools/list` porównane; lokalne `server.json` | [`discover-vs-trust/`](../06-CommunityContributions/discover-vs-trust/README.md) | `test_discover_vs_trust.py` (37) | Zaliczone |
| §6.8 | Opcjonalny temat dla przedsiębiorstw | Delegowanie użytkownika, M2M, EMA ID-JAG, trzech odbiorców, rozwiązanie awaryjne | [`mcp-enterprise-auth/`](../05-AdvancedTopics/mcp-enterprise-auth/README.md) | Python 33, TypeScript 13 | Zaliczone |
| §6.9 | Dwie repliki | Oddzielne procesy, współdzielony magazyn, odtworzona replika, opóźnienia i ślady | [`two-replicas/`](../11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | `test_two_replicas.py` (7) | Zaliczone; ACA NIEZWERYFIKOWANE |
| §3 | Projektowanie narzędzi | Wyniki strukturalne i bezpieczeństwo schematów | [`tool-design/`](../08-BestPractices/tool-design/README.md) | `test_tool_design.py` (37) | Zaliczone |
| §3 | Rozszerzenia beta | Porównanie oznaczone etapami i jeden opcjonalny temat Events | [`mcp-beta-extensions/`](../05-AdvancedTopics/mcp-beta-extensions/README.md) | `test_events.py` (17) | Zaliczone |
| §3, §7 | Bramka zgodności | Przypięte zestawy testów klienta i serwera; kontrole negatywne; strumieniowanie/tożsamości/naprawa źródła w kanonicznym serwerze | [`conformance.yml`](../../../.github/workflows/conformance.yml), [`client.py`](../../../.github/conformance/client.py), [brama](../../../03-GettingStarted/17-stateless-core/solution/python/server.py) | 32 scenariusze klienta, 37 scenariuszy serwera-fixture, obie kontrole negatywne i testy regresyjne bramy | Fixture przechodzi bez problemów; przykład lekcji zachowuje 29 jawnie określonych kontroli bazowych |
| §7 Później | Datowane zdalne obserwacje | Zarejestrowano odrzuconą sondę zdalnego wykrywania z lipca oraz niezależnie wybrane połączenie starszej wersji, które wynegocjowało 2025-06-18; bez poświadczeń i wywołań narzędzi | [`remote-observations/`](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md), [`observe_learn.py`](../../../03-GettingStarted/20-migrate-legacy-peer/solution/python/observe_learn.py) | Pięć `RemoteObservationTests` w zestawie 25 testów migracji; tylko lokalne równorzędne elementy i zachowane ramki | Zaliczone; bez twierdzenia o zdalnej obsłudze z lipca |
| §8 | Pokrycie | Każdy element listy kontrolnej ma przypisanie | Zobacz [pokrycie](#coverage-of-the-normative-checklist) | Zgodnie z wykazem | Gotowe |
| §0.7 | Wytyczne dla współtwórców | Zakres 00–12, tabela SDK z datami, zasada zastępowania | [AGENTS.md](../AGENTS.md), [dziennik zmian](../changelog.md) | Brak (tekst) | Gotowe |
| §10 | Poprawka zestawu kolekcji | Nieoprawione `pytest` w module 05 uruchamia tylko zestaw testów modułu | [`pytest.ini`](../../../05-AdvancedTopics/pytest.ini) | 33 zaliczone | Zaliczone |

## Kryteria ukończenia mapy drogowej

| Etap | Kryterium ukończenia | Stan |
| --- | --- | --- |
| Teraz | Na ścieżce ucznia nie ma twierdzenia o uniwersalnym uzgadnianiu ani o pierwszym wywołaniu | Spełniono: przepisano lekcje Inspectora i klienta; współdzielony zapis transkrypcji wysyła `tools/list` pierwsze |
| Teraz | Test pamięci podręcznej kończy się niepowodzeniem, gdy klucze są współdzielone między podmiotami | Spełniono: `test_caching.py` testy partycjonowania i przełączania wywołującego |
| Teraz | CI wskazuje dokładną wersję upstream, rewizję i scenariusz; negatywny fixture powoduje niepowodzenie zadania | Spełniono: `conformance.yml` przypina wersję, rewizję i zestaw wymagań; `broken_server.py` kończy się niepowodzeniem `sep-2575`. [Dowody z GitHub Actions](#observed-github-actions) w podanej rewizji |
| Teraz | Oceniono poprawkę .NET | Spełniono: sprawdzono 2.4.1 i zaktualizowano przypięte wersje |
| Następnie | Zarejestrowano dwa oddzielne strumienie | Spełniono: rejestrator przewodowy 3.19 |
| Następnie | Zadanie przetrwa ponowne uruchomienie klienta; zadania nie są używane bez wyraźnego włączenia | Spełniono: `test_tasks.py` |
| Następnie | Nagłówek/spójność treści i tożsamość zweryfikowano | Spełniono: testy bramy |
| Następnie | Żaden test nie wymaga poświadczeń produkcyjnych | Spełniono: użyto wyłącznie lokalnych wystawców, lokalnych peerów i zamrożonych danych |
| Później | Macierz możliwości z dowodami lub uzasadnieniem UNVERIFIED dla każdej komórki | Spełniono: [macierz możliwości](../03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md) |
| Później | Datowane obserwacje zdalne | Spełniono dla publicznego endpointu Learn: [datowane w UTC ramki i odtworzenie](../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) oddzielają oczekiwane nieobsługiwane sondowanie lipcowe od katalogu z 2025-06-18. Foundry i hosty interaktywne pozostają UNVERIFIED |
| Później | Ponownie sprawdzić rozszerzenia Beta i cel na marzec 2027 po publikacji | Odłożono do czasu pojawienia się oznaczonej stabilnej wersji, zgodnie z wymaganiami briefu |

### Uzgodniona akceptacja implementacji

Bramka testów dymnych serwera w fazie Teraz nie wyczerpywała zaleceń z §3. Dalsze prace dostarczają
klienta SDK uwzględniającego scenariusze, wszystkie 32 wymagane scenariusze klienta,
oddzielne zadanie CI klienta i zachowane wyniki. Ograniczenia zgodności
[ograniczenia zgodności](../.github/conformance/README.md#read-the-results-with-care)
nadal oddzielają pełne pokrycie fixture od kanonicznego serwera zestawu testowego oraz
nieobsługiwane scenariusze informacyjne od wymaganych niepowodzeń.

Wcześniej otwarte pozycje implementacji uzgodniono z odpowiednimi commitami
i dowodami wykonania. Śledzenie tłumaczeń wykluczono na prośbę użytkownika,
ponieważ tłumaczenia są generowane automatycznie.

## Otwarte decyzje i wartości domyślne

Opiekunowie powinni potwierdzić te wartości domyślne.

1. **Wymagana bramka interoperacyjności:** Python i TypeScript. Kanonicznym
   celem zgodności jest serwer Python z lekcji 3.17.
2. **Gwarantowane rozszerzenia:** Apps (Stable) i Tasks (Beta). Wszystko inne jest
   opcjonalne.
3. **Płatne wdrożenie w chmurze:** opcjonalne, nie jest ocenianym wynikiem.
4. **Brak gwarancji dla każdej komórki:** Ograniczenia rozszerzeń Javy, dwa zastrzeżenia dotyczące hostowanych środowisk
   oraz brakujący moduł Go są wymienione w macierzy możliwości.
5. **Przypięta wersja zgodności:** w briefie wskazano v0.1.16, które poprzedza lipcowy
   zestaw wymagań. Bramka przypina wersję `0.2.0-alpha.12` do `c37eec8` z
   `--requirements 2026-07-28`. Zastąp ją pierwszą stabilną wersją, która
   zawiera lipcowy zestaw.

### Uwagi dla opiekunów

- TypeScript, C# i Rust `Auto` wracają do `initialize` po stdio
  `-32010`. Laboratoria zabezpieczają przed takim obniżeniem; to zabezpieczenie jest praktyką, a nie
  regułą specyfikacji. Nie zgłoszono jeszcze żadnego zgłoszenia do projektu upstream.
- Wewnętrzne proxy npm pojawia się w adresach URL niektórych plików `resolved` blokad.
- Przykłady Aspire i Foundry nadal pobierają przechodnio starsze pakiety MCP.
- `openai==3.61.0` (przypięcie Dependabot do wersji upstream) nie znajdowało się w
  lustrze maszyny kompilacyjnej; nie udało się lokalnie odtworzyć instalacji CI modułu 05.
- markdownlint (reguły domyślne) nie zgłasza nowych naruszeń reguł w porównaniu z bazowym
  commitem, poza długością wiersza (MD013, istniejącą regułą bazową,) oraz jednym MD034 w
  `08-BestPractices/tool-design/README.md`. Ten nieopatrzony etykietą adres e-mail pozostawiono celowo:
  `test_lesson_readme_lists_every_fixture_request` sprawdza, czy README
  zawiera dosłownie każde żądanie fixture.

## Pozycje UNVERIFIED

| Pozycja | Uzasadnienie |
| --- | --- |
| Lokalne uruchomienia Windows w Pythonie 3.13.17 | Lokalnie dostępna była tylko wersja 3.13.14; zaobserwowany przepływ pracy Linux jest skonfigurowany dla wersji 3.13.17 |
| Przywracanie pakietów z publicznych npm i PyPI | Pakiety przywracano z użyciem wewnętrznego lustra |
| Scenariusze informacyjne bramki klienta | Siedem niezaimplementowanych rozszerzeń/przypadków po wydaniu pozostawiono jako nieobsługiwane; nie są oceniane dla lipcowego wydania. Wymagane scenariusze są wykonywane |
| Inspector 2.17.0 | Wymaga interaktywnej sesji przeglądarki |
| Zasady APIM | Nie zastosowano; wymagałoby to płatnej bramy |
| Wdrożenie ACA z dwiema replikami | Opcjonalne płatne zadanie do wyboru |
| Prawdziwe Entra lub Okta, SAML, przepływ przeglądarkowy PKCE | Z założenia używane są wyłącznie lokalne wystawcy |
| Lokalne przykłady Rust w systemie Windows wymagające kompilatora C | Na lokalnej maszynie nie ma kompilatora; zadania CI tych przykładów przeszły w systemie Linux przy podanej wersji |
| Integracja hosta AI Toolkit w module 10 | Jego przykładowe zadanie CI w trybie offline zakończyło się powodzeniem; nie testuje to rzeczywistego hosta AI Toolkit |
| Hostowane wersje Foundry i interoperacyjność z hostem interaktywnym | Datowana obserwacja zdalna obejmuje tylko publiczny endpoint Learn i klienta SDK Python; nie użyto endpointu dzierżawcy, rzeczywistych poświadczeń, Inspector ani VS Code |
| Java 3.20: Spring AI `protocol: MODERN`; `-32022`, `-32020`, `-32021` od rzeczywistego peera | Zestaw testów używa bezpośrednio SDK; żaden zamrożony peer nie wysyła tych błędów, więc do ich obsługi użyto transportu zastępczego |
| Specyfikacja Tasks wykraczająca poza `ext-tasks@cc9aaac` | Rozszerzenie Beta może ulec zmianie |
| Tasks w TypeScript lub Rust; Rust 3.18; subskrypcje inne niż Python | Poza wymaganymi w briefie językami |

## Dalsze prace nad tłumaczeniami

Wykluczono na prośbę użytkownika: tłumaczenia są generowane automatycznie.
Nie zmieniono przetłumaczonych plików ani konfiguracji tłumaczeń.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
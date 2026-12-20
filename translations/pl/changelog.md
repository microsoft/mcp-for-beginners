# Dziennik zmian: program nauczania MCP dla początkujących

Ten dokument stanowi zapis wszystkich istotnych zmian wprowadzonych w programie nauczania Model Context Protocol (MCP) dla początkujących. Zmiany są opisane w odwrotnej kolejności chronologicznej (od najnowszych).

## 10 grudnia 2026

### Odświeżenie narzędzi, przykładów modeli i zależności

- Dodano opcjonalne [ćwiczenie z lokalnym wyszukiwaniem kodu](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  z użyciem tymczasowego repozytorium oraz klienta i serwera Python korzystających ze standardowego wejścia/wyjścia. Wyjaśnia ono
  uprawnienia procesów, lokalne pamięci podręczne i ujawnianie danych modelu.
- Zaktualizowano aktualne wskazówki dotyczące Inspector oraz polecenia do uruchamiania, aby korzystały z poprawionej wersji
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  Wcześniejsze wydanie 2.17.0 jest objęte
  [ostrzeżeniem upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Historyczne zapisy walidacji zachowują wersje, które sprawdzały.
- Zastąpiono przykłady przestarzałych modeli w konfiguracji Foundry Toolbox
  oraz [lekcji bezpośredniego generowania](./05-AdvancedTopics/mcp-sampling/README.md)
  wersjami `gpt-5.6-sol`. Przykład generowania korzysta z parametru reasoning effort w Responses API
  zamiast temperature i wyjaśnia limity tokenów wyjściowych.
- Zaktualizowano zależności OpenAI, httpx2 i Azure Identity w objętych zmianami przykładach.
  Moduł 10 sprawdza teraz spójność pliku blokady i waliduje instalacje w trybie zamrożonym `uv` oraz
  z kontrolą skrótów `pip` w CI.
- Przypięto `httpx2` zależność modułu 11 `2.17.1`do wersji
  , zgodnej z udokumentowanym środowiskiem uruchomieniowym Python 3.13, oraz dodano `aiohttp`, wymaganą przez asynchroniczną usługę Azure Identity.
- Naprawiono [C# odsyłacze w lekcji dotyczącej klienta](./03-GettingStarted/02-client/README.md)
  do oficjalnych przykładów promptów i zasobów.

## 5 grudnia 2026

### Rozwiązanie problemów wykrytych podczas przygotowań do publikacji

- Zaktualizowano niezmienny `cross-spawn` override do upstreamowego wydania 7.1.1
  commitu i odświeżono objęte zmianami pliki blokady npm, aby uwzględnić
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Zastępuje to wcześniejsze działanie zaradcze dla wersji 7.1.0 w związku z nowo opublikowanym ostrzeżeniem;
  datowany zapis migracji pozostaje bez zmian.
- Usunięto niezatwierdzone właściwości baggage przed przekazaniem żądań dostawcy dalej,
  a także odrzucono wiele metod uwierzytelniania klienta w obu lokalnych
  punktach końcowych tokenów. Testy regresyjne w Pythonie i TypeScript obejmują te poprawki.
- Odświeżono szablon zgłaszania problemów bezpieczeństwa firmy Microsoft i ignorowane lokalne
  warianty środowisk, zagnieżdżone wyniki kompilacji oraz pamięci podręczne pytest, zachowując
  szablony środowisk.
- Usunięto z kontroli wersji trzy wygenerowane pliki MCP Apps. Instrukcje
  przykładu nakazują teraz zbudować pakiet interfejsu użytkownika przed uruchomieniem; czysta kompilacja i
  test zasobów oparty na SDK odtwarzają wymagane pliki wynikowe.
- Poprawiono aktualne podsumowania zgodności, zaktualizowano dowody z CI przykładowego kodu w README
  do najnowszego przebiegu 37/37 gałęzi głównej i zastąpiono dwa nieaktualne cele odznak Watch
  i Star. Wcześniejsze datowane wyniki audytów pozostają bez zmian.

### Ukończenie bramki zgodności klienta/i serwera

- Dodano sterownik SDK Python działający wyłącznie przez loopback dla wszystkich 32 wymaganych scenariuszy klienta upstream,
  bez punktu odniesienia dla błędów; zachowano też zapisy komunikacji dla każdego scenariusza.
- Dodano negatywny test klienta, który musi zakończyć się niepowodzeniem dokładnie przy sprawdzaniu brakujących metadanych.
  Testy runnera odrzucają brakujące dowody, nieoczekiwane powodzenia i niezwiązane niepowodzenia.
- Naprawiono buforowanie odpowiedzi na subskrypcję przez kanoniczną bramę Python i dodano
  metadane identyfikujące replikę. Cztery testy przechodzą teraz pomyślnie, zmniejszając punkt odniesienia z
  34 do 30; pozostałe luki są jawnie wskazane, więc nie twierdzimy, że pełna zgodność została osiągnięta.
- Późniejsza poprawka dotycząca loopback-Origin zmniejsza ten punkt odniesienia do 29 testów,
  z których każdy jest oznaczony jako `not implemented in lesson scope`. Oddzielny test
  referencyjny przechodzi 37/37 wymaganych scenariuszy serwera bez punktu odniesienia; jego
  wynik nie potwierdza zgodności przykładu lekcji basket.
- Zaktualizowano [dokumentację bramki](./.github/conformance/README.md), lekcję dotyczącą testów
  macierz możliwości i raport z implementacji. Zastępuje to
  wcześniejsze twierdzenie o bramce obejmującej wyłącznie serwer; historyczne wyniki pozostają w historii Git.

### Zachowanie datowanych dowodów interoperacyjności zdalnej

- Dodano [obserwacje komunikacji z Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  odrzuconą próbę wykrywania z lipca oraz osobne, jawne połączenie ze starszą wersją,
  które uzgodniło wersję 2025-06-18 i wyświetliło narzędzia. Bez wywołań narzędzi ani poświadczeń.
- Dodano opcjonalny obserwator i pięć testów offline, które wykrywają ciche obniżenie wersji,
  oddzielają błędy autoryzacji i nie pozwalają opisywać starszego katalogu jako
  dowodu z lipca. CI przykładów ponownie uruchamia też te testy po zmianie przechwyconych danych.
- Zaktualizowano macierz możliwości i raport z implementacji, zachowując
  zastrzeżenia dotyczące hostowanych punktów końcowych Foundry oraz obserwację z 3 grudnia.

## 4 grudnia 2026

### Usunięcie luk produkcyjnych z dokumentu decyzyjnego

- Dodano praktyczne laboratoria, każde z lokalnymi atrapami i testami negatywnymi:
  - [Trwałe zadania](./05-AdvancedTopics/mcp-tasks/README.md): opcjonalny wybór,
    trwałe uchwyty, `tasks/update` dane wejściowe, zamiar anulowania i odmowa dostępu
    innemu wywołującemu.
  - [Zasady bramy](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    trasowanie i `Mcp-Param-*` sprawdzanie nagłówków względem treści, podwyższanie zakresu uprawnień
    oraz kontekst śledzenia W3C.
  - [Moduł fakultatywny dotyczący uwierzytelniania w przedsiębiorstwie](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegowanie użytkownika, poświadczenia klienta i wymiana EMA ID-JAG z
    trzema odrębnymi odbiorcami.
  - [Odkrywanie nie oznacza zaufania](./06-CommunityContributions/discover-vs-trust/README.md):
    lokalna `server.json` walidacja, rozszerzenia Beta oznaczone według etapu oraz
    moduł fakultatywny Skills porównujący zaufaną umiejętność ze zmienioną.
  - [Migracja uczestnika z listopada](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    stare i nowe ślady, błąd przy cichym obniżeniu wersji oraz karta migracji
    dla każdego języka. Rozwiązania w Pythonie, TypeScript, C#, Rust i Javie obsługują
    te same przypięte wersje uczestników, korzystając z własnego SDK; każde z nich dowodzi, że błąd
    uprawnień nigdy nie wybiera starszej wersji.
  - [Dwie rzeczywiste repliki](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    oraz [projektowanie narzędzi](./08-BestPractices/tool-design/README.md).
- Rozszerzono istniejące lekcje:
  - 3.18 dodaje przepływ zgody w trybie URL.
  - 3.19 dodaje deduplikację na poziomie aplikacji i rejestrator komunikacji.
  - 5.4 stawia teraz na pierwszym miejscu jawne argumenty, URI zasobów i autoryzację.
  - 5.6 zmienia nazwę na „Bezpośrednie wywołanie modelu”.
  - Zdania o cyklu życia w 3.2 i 3.13 nie twierdzą już, że pierwsze żądanie jest zawsze
    takie samo.
- Przeniesiono lekcję dotyczącą bezstanowego rdzenia do Javy i Rusta, a lekcję dotyczącą wielu rund komunikacji
  do Javy. Wszystkie pięć języków odtwarza teraz jeden wspólny zapis komunikacji w
  CI przykładów.
- Ustalono, że metoda TypeScript SDK 2.4.0 `serveStdio` przestaje sprawdzać wersję protokołu
  po pierwszym nowoczesnym żądaniu. Przykład bezstanowego rdzenia w TypeScript
  dodaje oznaczone sprawdzanie dla każdego żądania, które zwraca `-32022`, a
  [karta migracji TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  wyjaśnia dlaczego.
- Zaktualizowano przykłady i testy C# z wersji `ModelContextProtocol` 2.4.0 do 2.4.1.
- Dodano przypięty do wersji
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`workflow zgodności upstream. Uruchamia on serwer z lekcji 3.17
  względem zarejestrowanego punktu odniesienia znanych błędów, wymaga, aby serwer testowy
  przeszedł wszystkie wymagane scenariusze, i wymaga, aby celowo uszkodzony
  serwer nie przeszedł kontroli wersji.
- Zaktualizowano `AGENTS.md`: zakres 00–12, datowaną macierz SDK oraz
  rozróżnienie między wynikami Inspector, przywracania pakietów i zgodności.
- Dodano porty TypeScript
  [laboratorium buforowania](./04-PracticalImplementation/caching/typescript/README.md),
  oraz [laboratorium zasad bramy](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  i podstawową część
  [modułu fakultatywnego dotyczącego uwierzytelniania w przedsiębiorstwie](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Każde z nich jest uruchamiane w CI przykładów.
- Dodano przechwycone ślady do [strumieniowania w czasie rzeczywistym](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  i [elementów pomocniczych dotyczących niezawodności](./08-BestPractices/reliability-sidecars/README.md):
  „zapytaj ponownie później”, „powiadom mnie, gdy katalog się zmieni” i „powiedz mi, jak przebiega to
  żądanie” — obok siebie, z jednym śladem błędu dla każdego.
- Dodano [macierz możliwości](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  wskazującą dowody lub powód statusu UNVERIFIED dla każdej komórki języka.

### Dodanie laboratoriów dotyczących subskrypcji i buforowania

- Dodano [lekcję 3.19](./03-GettingStarted/19-subscriptions/README.md) w
  Pythonie: `subscriptions/listen` strumień z filtrem zasobów,
  potwierdzony filtr i identyfikator subskrypcji, usuwanie wpisów z pamięci podręcznej przy `ResourceUpdated`,
  poprawnym zamknięciu serwera oraz ponowne nasłuchiwanie i pobranie danych, ponieważ pominięte
  zdarzenia nie są odtwarzane. Osiem testów SDK jest uruchamianych w CI, w tym testy nagłego EOF transportu,
  nowego połączenia, uzgadniania nieaktualnej pamięci podręcznej i aktualizacji po odzyskaniu działania.
- Dodano [laboratorium buforowania](./04-PracticalImplementation/caching/README.md) do
  modułu 4: `ttlMs` oraz `cacheScope` wskazówki, `use`/`refresh`/`bypass` tryby pamięci podręcznej,
  usuwanie nieaktualnych kursorów i partycjonowane współdzielone magazyny. Prywatne partycje pamięci podręcznej
  uwzględniają zweryfikowane poświadczenia i efektywny kontekst autoryzacji,
  a nie tylko identyfikator użytkownika. Testy regresyjne obejmują ograniczenie zakresów, rotację tokenów,
  zmiany zasad i zmiany dzierżawcy dla tego samego podmiotu.
- Poprawiono dziennik komunikatów Inspector (przykład oparty najpierw na wykrywaniu, a nie obowiązkowe
  uzgadnianie), wskazówki dotyczące klienta `ping` i wykrywania, wymagania
  lekcji o bezpieczeństwie `_meta` oraz elementy wzmacniające OAuth, a także
  sformułowania dotyczące odzyskiwania subskrypcji i etapów rozszerzeń w przewodniku z 2026-07-28.
  Najlepsze praktyki wymieniają teraz `task` typ wyniku z rozszerzenia Tasks.

### Przekazywanie żądań porcjowanych przez nową bramę

- Naprawiono błąd, przez który brama TypeScript z lekcji 3.17 zwracała HTTP 500 dla prawidłowych żądań porcjowanych,
  usuwając nagłówek transfer-encoding przychodzącego żądania przed przekazaniem dalej
  jego buforowanej treści. Testy między replikami wysyłają teraz żądania porcjowane bezpośrednio
  przez bramę każdego języka, bez rejestratora testowego.

### Poprawka zależności uruchamiającej procesy w nowych przykładach

- Przypięto przechodnią zależność obu nowych przykładów TypeScript `cross-spawn` do
  zweryfikowanego upstreamowego commitu wydania 7.1.0, zgodnie z istniejącymi przykładami.
  Rozwiązuje to problem [wstrzykiwania poleceń do plików wsadowych Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  oraz [wstrzykiwania argumentów w Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  bez zmiany przypiętych wersji MCP SDK.

### Dodanie przykładów elicitation z wieloma rundami komunikacji

- Dodano [lekcję 3.18](./03-GettingStarted/18-multi-round-trip/README.md) w
  Pythonie, TypeScript i C#: wybór niepoufnych ustawień stylu z jawnymi
  decyzjami użytkownika, chronionym stanem, nowymi identyfikatorami ponowień i dokładnym odtworzeniem stanu.
- Dodano testy możliwości, akceptacji,/odmowy,/anulowania, nieprawidłowych danych wejściowych, manipulacji i wygaśnięcia,
  powiązania argumentów/wywołującego oraz odtwarzania, korzystające z rzeczywistych serwerów SDK i
  klientów. Wersja podglądowa jest tylko do odczytu; ochrona stanu nie wymusza jednorazowego użycia.
- Dodano odsyłacze do nowych lekcji dotyczących elicitation i jawnego kontekstu w
  [uwadze o zastąpieniu Sampling](./03-GettingStarted/14-sampling/README.md).
  Przykłady korzystające bezpośrednio z dostawcy pozostają zalecanym zamiennikiem generowania.

### Dodanie nowoczesnych przykładów bezstanowych

- Dodano [lekcję 3.17](./03-GettingStarted/17-stateless-core/README.md) w Pythonie,
  TypeScript i C#: rzeczywiste wykrywanie, niezależne metadane żądań, jawne
  uchwyty koszyka powiązane z wywołującym, dokumenty z listy dozwolonych oraz dwóch odbiorców SDK
  za bramą działającą w trybie round-robin.
- Dodano testy komunikacji i klienta SDK dotyczące kontynuacji między replikami, własności,
  spójności nagłówków, błędów wersji i wskazówek prywatnej pamięci podręcznej. Przykład używa
  tożsamości szkoleniowych loopback i współdzielonego magazynu działającego w procesie, a nie produkcyjnego
  uwierzytelniania ani rozproszonej trwałości danych.

### Poprawka podatnych zależności dotenv

- Zaktualizowano rozwiązania klienta modelu Python i uwierzytelniania o ograniczonym zakresie z wersji
  `python-dotenv==1.2.1` do `1.2.2`, pierwszego poprawionego wydania dla
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  Ostrzeżenie dotyczy podążania za dowiązaniami symbolicznymi podczas `.env` zapisywania zmian; te
  przykłady wczytują pliki środowiskowe zamiast wywoływać podatne interfejsy zapisu.
- Pozostałe dwa alerty dotenv odnosiły się do manifestów lekcji 3.14 usuniętych w
  warstwie usuwania. GitHub zgłasza teraz alerty 1602/i 1603 jako naprawione po wprowadzeniu usunięć
  do gałęzi domyślnej; nie zostały ręcznie odrzucone.

### Usunięcie nieprawidłowych, samodzielnych przykładów MCP

- Usunięto osierocony wpis klienta Rust: jego przestarzały cykl życia i nieistniejąca
  ścieżka do sąsiedniego przykładu zostały zastąpione działającym
  [nowoczesnym klientem Rust](./03-GettingStarted/02-client/solution/rust/README.md).
- Usunięto samodzielny kod Sampling z lekcji 3.14, zadanie produktowe i
  zduplikowane porównanie z bezpośrednim dostawcą. Sampling pozostaje przestarzałe nawet
  w MRTR; [informacje o jego zamiennikach](./03-GettingStarted/14-sampling/README.md)
  prowadzą do klientów korzystających bezpośrednio z dostawcy, bezpośredniego generowania i aktualnego elicitation.
- Zaktualizowano nawigację i skład zestawu przykładowego. Integralność kontynuacji,
  wygaśnięcia i powiązanie żądania/z wywołującym oraz kontrole ponownego odtworzenia pozostają w
  wyłącznie testowym zestawie dla elicitation; nie jest potrzebny żaden przestarzały ładunek Sampling.
- Zachowano [lekcję o zmianach](./01-CoreConcepts/mcp-2026-07-28.md),
  lekcje modułu 05 dotyczące jawnego kontekstu i bezpośredniego generowania oraz historyczne
  wpisy poniżej. Nie zmieniono wersji SDK ani nie dodano nowych przykładów do programu nauczania.
- Nie edytowano plików tłumaczeń. Dokładne usunięcia, zastępcze odnośniki,
  ograniczenia walidacji i źródła ponownego generowania opisano w
  [rejestrze migracji](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audyt migracji przykładów MCP z 2026-07-28

Audyt każdego przykładu pod kątem [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
wykazał, że repozytorium już korzysta z docelowych SDK, więc migracja jest niewielka. Pełny
wykaz i wyniki znajdują się w
[roboczym pliku/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Serwer laboratoriów baz danych (`11-MCPServerHandsOnLabs/solution`)** nie korzysta już z
  przestarzałej funkcji pomocniczej SDK do logowania protokołu. Narzędzie raportujące zapisuje oczyszczoną
  liczbę wierszy na stderr za pomocą modułu `logging` Python, ponieważ możliwość
  Logging jest przestarzała w specyfikacji z 2026-07-28. Zaktualizowano testy przewodowe i angielski tekst laboratorium, aby to odzwierciedlały, a teraz cały zestaw testów przechodzi przy
  ostrzeżeniach o przestarzałych funkcjach traktowanych jako błędy.
  W
- **serwerze TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  opis pakietu wskazuje teraz specyfikację z 2026-07-28 zamiast z 2025-11-25.
  Kod już używał nowoczesnego `serveStdio` punktu wejścia.
- Nie zmieniono wersji SDK; istniejące przypięte wersje już odpowiadają aktualnym celom.

## 3 grudnia 2026 r.

Wpisy z tego dnia są wymienione od najnowszego.

### Zakres obsługi Microsoft Foundry Toolbox (fazy 1–3)

Scalone 3 grudnia 2026 r. jako trzy nakładające się PR-y:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (faza 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (faza 2) oraz
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (faza 3),
każdy oparty na poprzednim.

- **Wyjaśniono różnice między Foundry Toolkit, Toolbox i mostem MCP** w lekcji 3.7 oraz
  lekcji 5.13. Dodano powiązane odnośnikami wpisy do glosariusza: Foundry Toolkit, Foundry
  Toolbox i most MCP, zwiększając liczbę haseł w
  [glosariuszu](./00-Introduction/glossary.md) do 45 (#1335).
- **Dodano opcjonalną lekcję 3.16,
  [Czym jest Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  oznaczoną jako *Opcjonalna – wymaga chmury*. Zawiera ona listę narzędzi toolboxa za pomocą MCP
  Inspector i klienta Python, wyjaśnia, że `require_approval=always`
  nie blokuje wywołania w punkcie końcowym, i obejmuje instrukcje czyszczenia. Testy
  offline znajdują się w `03-GettingStarted/tests/python/test_toolbox.py`; testów na żywo
  z rzeczywistym toolboxem nie przeprowadzono (#1336).
- **Dodano opcjonalną lekcję 5.18,
  [Agent hostowany z Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  oznaczoną jako *Opcjonalna – wymaga chmury*, z przykładami wyłącznie w Pythonie i .NET. Wywołujący
  pyta użytkownika przed użyciem każdego narzędzia wymagającego zatwierdzenia i odmawia, gdy nikt
  nie może odpowiedzieć. Lekcja omawia także przypinanie wersji, wyszukiwanie narzędzi i
  logowanie się w imieniu użytkownika, oznacza funkcje Preview i zawiera
  instrukcje czyszczenia. Testy zatwierdzania offline są uruchamiane w CI: (pytest dla Pythona oraz
  program testujący .NET); testów na żywo z rzeczywistym toolboxem nie przeprowadzono
  (#1337).
- **Obie lekcje wymieniono jako *Opcjonalne – wymagają chmury*** w głównym pliku README,
  przewodniku po nauce oraz listach lekcji modułów 03 i 05. Każdy wpis
  informuje, że lekcja wymaga płatnych (zasobów Azure). Rejestr walidacji przykładów
  (`.github/samples.json`) obejmuje teraz przykład w Pythonie z lekcji 3.16 i projekty .NET z lekcji
  5.18, a Dependabot sprawdza pakiety NuGet w ramach
  `05-AdvancedTopics`.
- **Walidacji gałęzi głównej:** Przy `main` rewizji `8c13e61`przebieg
  [walidacji przykładów](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  zakończył się pomyślnie dla wszystkich 31 zadań (jednego zadania wyboru i 30 zadań dotyczących projektów przykładowych). Obejmują one
  testy Pythona modułu 03, w tym testy z lekcji 3.16, oraz zadania w Pythonie i .NET z lekcji 5.18. Przebieg
  CodeQL
  [zakończył się pomyślnie dla wszystkich sześciu analiz językowych. Przebiegi walidacji przykładów dla dwóch wcześniejszych](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  rewizji scalających anulowano, ponieważ przepływ pracy anuluje trwający przebieg
  po nadejściu nowszego wypchnięcia zmian. Testy przykładów działają offline; żaden nie korzystał z działającego
  toolboxa, zasobów Azure ani wdrożonego modelu.
  Kompatybilność Toolbox z MCP
- nie została przetestowana w tym `2026-07-28` kursie. Zgłoszenie śledzące,
  , zostało
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)zamknięte z adnotacją, że walidacja jest omawiana z zespołem Toolbox.
  Nie odnotowano tutaj wyników testów kompatybilności.
  Zmiany w angielskim tekście źródłowym wymagają automatycznego ponownego tłumaczenia, w tym nowej
- lekcji i plików README przykładów. Nie edytowano wygenerowanych tłumaczeń ani
  przetłumaczonych obrazów.
  Początkująca ścieżka nauki i bieżący stan

### Scalone w PR-ach

do [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
, po jednym [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)PR-ze dla każdego obszaru. Była to głównie zmiana dokumentacji, ale w czterech PR-ach zmieniono również
kod, notatniki lub testy
wymienione poniżej (Przestawiono główny plik README).

- **na szybki start, cele nauki, pięcioetapową** ścieżkę nauki, szacowany poziom i czas oraz niezbędną wiedzę wstępną.
  Informacje o statusie opiekunów przeniesiono poza treści dla uczących się, do tego
  dziennika zmian i
  raportu naprawczego [Dodano glosariusz](./REMEDIATION_REPORT.md).
- **42 podstawowych pojęć w** i zaktualizowano
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) przewodnik po nauce
  o ścieżki nauki, w tym [ścieżkę szybką](./study_guide.md) 00, 01, 03.01, 03.02, 03.13, a następnie 02
  z szacunkowym czasem. (Zmieniono wszystkie 13 modułów) z myślą o początkujących, doprecyzowując cele,
- **wymagania wstępne i kolejne kroki. W PR-ze każdego modułu wymieniono zmienione angielskie (00-12)** źródła.
  Zmiany kodu i testów wprowadzono wraz z lekcjami
  Wywołania narzędzi sugerowane przez model wymagają teraz zatwierdzenia w rozwiązaniach korzystających z klienta LLM we wszystkich pięciu językach, a lekcja MCP Apps opisuje elementy sterujące
- **Rozwiązanie TypeScript z prostym uwierzytelnianiem obsługuje pliki tokenów w dedykowanym:**
  - module i zawiera testy tokenów
    Dodano test kalkulatora w Pythonie
    (#1332).
  - oraz test dokumentu laboratorium baz danych
    Zmieniono dwa notatniki modułu 05 (#1332).
  - oraz zaktualizowano rejestr walidacji przykładów
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) i jego testy
    Walidacja gałęzi głównej
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Przy (#1323) rewizji
    przebieg walidacji przykładów (`.github/samples.json`) zakończył się pomyślnie dla wszystkich 29 zadań (#1332).
- **jednego zadania wyboru i 28 zadań dotyczących projektów przykładowych:** , a przebieg `main` CodeQL `5fea3b7`zakończył się pomyślnie dla wszystkich sześciu analiz językowych. Te liczby dotyczą wyłącznie tych przepływów pracy.
  [Nie dowodzą, że działają wszystkie fragmenty kodu z lekcji, i nie obejmują dostawców działających na żywo, narzędzi graficznych ani technologii wspomagających, prywatności plików tokenów w systemie Windows](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  ani zamknięcia jakichkolwiek alertów bezpieczeństwa. (Zmiany w angielskim tekście źródłowym wymagają automatycznego ponownego tłumaczenia. Od 2 grudnia nie scalono żadnych zmian w tłumaczeniach, więc przetłumaczone kopie mogą nie uwzględniać tych)aktualizacji. Nie edytowano wygenerowanych tłumaczeń ani przetłumaczonych obrazów.
  [Migracja MCP 2026-07-28, zakres CI i aktualizacje zależności](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  Scalone 3 grudnia 2026 r. w PR-ach
  do
  Zmigrowano lekcje i przykłady pierwszej strony w modułach 00–12
  do MCP
- : żądań bezstanowych,
  metadanych żądań,
  oraz zaktualizowanych wytycznych dotyczących autoryzacji i bezpieczeństwa. PR-y

### modułów:

, oraz
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) Zastąpiono nieaktualne lub nieobsługiwane przykłady
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **wymyślone API, starsze** kanały komunikacji zapasowej oraz nieuzasadnione twierdzenia statystyczne i dotyczące zgodności
  `2026-07-28`wykonywalnymi, aktualnymi przykładami. `server/discover`Scalono aktualizacje zależności dla poszczególnych modułów
  `resultType`dla modułów 02, 03, 04 i
  , oraz [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11). Pełna migracja modułu 04 w
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **1301 zastępuje minimalną aktualizację** (1282.
  Dodano walidację przykładów i obsługę aktualizacji) w
  PR-ze
- **: rejestr przykładów, walidację natywną z filtrowaniem ścieżek, wykrywanie manifestów oraz** obsługę przez Dependabot. Dodano również
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)raport naprawczy
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))Brakujące polecenia, niezerowe kody zakończenia i brak wykrytych testów powodują niepowodzenie zamiast
  pominięcia. #Scalono aktualizacje dokumentów historycznych #w
- **PR-ze** Scalono rutynowe aktualizacje zależności
  [2.1.0 w #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)przykładzie uwierzytelniania CIMD
  DCR
  , Spring Boot starter parent 4.2.0 [oraz pydantic, httpx i python-dotenv](./REMEDIATION_REPORT.md).
  1314 do
  Scalone poprawki nie dowodzą, że alerty bezpieczeństwa GitHub są zamknięte.
- **Opiekunowie powinni potwierdzić stan alertów, skanowanie sekretów i skuteczne** ustawienia CodeQL, korzystając z uprawnień do karty Security. Szczegóły pozostają poza tym
  [publicznym plikiem. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Historyczna sytuacja wyjściowa i nawigacja po naprawach:** `@modelcontextprotocol/node` Oznaczono
  raport audytu/jako historyczny punkt odniesienia z 2 grudnia, (#1304)nie zmieniając jego pierwotnych liczebności ani wyników dotyczących przykładów. (#1313),
  Dodano odnośnik do (#raportu naprawczego #1317).
- dotyczącego późniejszych
  zmian, bieżącego zakresu weryfikacji i pozostałych przeszkód. Ten towarzyszący dokument scalono w
  PR-ze
  Doprecyzowano odpowiedzialność hosta, klienta, serwera i modelu w głównym pliku README oraz przewodniku po nauce. Same wersje SDK nie potwierdzają zgodności.

### Zapisano historyczny zrzut stronicowanych alertów Dependabot z początku 3 grudnia

- zwrócone rekordy, z których jeden był już naprawiony, [jako historyczny, a nie opisujący bieżący](./AUDIT_REPORT.md) stan alertów. Otwarte poprawki nie oznaczają, że alerty zostały faktycznie zamknięte; niedostępne ustawienia skanowania sekretów i bezpieczeństwa pozostają niezweryfikowane.
  2 grudnia 2026 r.
- Audyt walidacji i doprecyzowanie protokołu [Dodano datowany](./REMEDIATION_REPORT.md) raport audytu
  z punktem odniesienia opartym na oficjalnych źródłach, wykazem przykładów, zaobserwowanymi wynikami poleceń, lukami w pokryciu oraz
  priorytetowymi dalszymi pracami. To częściowy audyt, a nie potwierdzenie bezpieczeństwa
  [ani twierdzenie, że działają wszystkie przykłady. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Poprawiono przykład MRTR, wymagane pola wyniku i pamięci podręcznej,
  usunięcia transportów, wymagania dotyczące wykrywania oraz kontrole wystawcy w odpowiedziach autoryzacyjnych. Doprecyzowano ochronę integralności i powiązanie wywołującego dla odbijanego stanu.
- Odróżniono celowo zachowane przykłady starszego SDK od dostępności aktualnego SDK (185
  i poprawiono etykiety Tasks oraz SSE w przewodniku po nauce.) Zaktualizowano nawigację i skład zestawu przykładowego. Integralność kontynuacji,
  wygaśnięcia i powiązanie żądania
  z wywołującym oraz kontrole ponownego odtworzenia pozostają w

## wyłącznie testowym zestawie dla elicitation; nie jest potrzebny żaden przestarzały ładunek Sampling.

### Zachowano

- lekcję o zmianach [lekcje modułu 05 dotyczące jawnego kontekstu i bezpośredniego generowania oraz historyczne](./AUDIT_REPORT.md) wpisy poniżej. Nie zmieniono wersji SDK ani nie dodano nowych przykładów do programu nauczania.
  Nie edytowano plików tłumaczeń. Dokładne usunięcia, zastępcze odnośniki,
  ograniczenia walidacji i źródła ponownego generowania opisano w
  rejestrze migracji
- Audyt migracji przykładów MCP z 2026-07-28 `2026-07-28` Audyt każdego przykładu pod kątem
  specyfikacji MCP z 2026-07-28
  wykazał, że repozytorium już korzysta z docelowych SDK, więc migracja jest niewielka. Pełny
- wykaz i wyniki znajdują się w
  roboczym pliku mcp-2026-07-28-migration.md
- Przygotowano osobne poprawki zależności i kalkulatora, ograniczone do poszczególnych modułów; ich
  weryfikację i status scalania odnotowano w raporcie z audytu, a w przypadku
  późniejszej migracji — w [raporcie z działań naprawczych](./REMEDIATION_REPORT.md).
- Scalono również 2 grudnia: klient Python obsługuje teraz stronicowanie katalogu
  narzędzi ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  naprawiono nieprawidłowe odnośniki do zasobów Advanced Security
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), przykłady w Pythonie
  dostosowano do obsługiwanych wersji MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), a także
  wdrożono rutynowe aktualizacje zależności (#1257– #1269 oraz #1273–
  #1276).
- Angielskie zmiany źródłowe wymagają automatycznego ponownego tłumaczenia. Wygenerowane tłumaczenia
  i przetłumaczone obrazy nie były edytowane.

## 9 września 2026 r.

### Dostosowanie do finalnej specyfikacji MCP z 2026-07-28

Zaktualizowano angielski program nauczania, zastępując wytyczne dotyczące wersji `2025-11-25`
kandydującej i bazowej finalną `2026-07-28` specyfikacją MCP.

- **Zaktualizowano**: odniesienia do bieżącej wersji, odnośniki do specyfikacji, wytyczne dotyczące żądań bezstanowych,
  obsługę żądań, `server/discover`nagłówki Streamable HTTP oraz cykl życia rozszerzenia Tasks w 38 anglojęzycznych plikach dokumentacji.
  rozszerzenia w 38 anglojęzycznych plikach dokumentacji.
- **Poprawiono**: Elicitation korzysta teraz z `elicitation/create`, Sampling korzysta z
  `sampling/createMessage`, a `InputRequiredResult.resultType` korzysta z
  `"input_required"`.
- **Zastąpiono**: niezgodną z protokołem lekcję o stanie konwersacji Root Context lekcją o Roots,
  zgodną z protokołem i obejmującą informacyjne wskazówki dotyczące systemu plików,
  aktualny przepływ obejmujący wiele rund, granice bezpieczeństwa i opcje migracji.
- **Doprecyzowano**: Roots, Sampling, Logging i Dynamic Client Registration są
  przestarzałe w `2026-07-28`, a zalecane zamienniki i najwcześniejsza data
  usunięcia zostały udokumentowane.
- **Oznaczono**: przykłady, które nadal zależą od MCP `2025-11-25`, HTTP+SSE,
  uzgadniania inicjalizacji lub sesji protokołu, jako przykłady zgodności ze starszymi wersjami,
  zamiast przedstawiać je jako aktualne implementacje.
- **Wytyczne dotyczące bezpieczeństwa**: Zaktualizowano samodzielne przewodniki dotyczące bezpieczeństwa, zastępując
  usunięte identyfikatory sesji protokołu autoryzacją dla każdego żądania i jawnymi
  uchwytami stanu aplikacji. Dokumenty metadanych identyfikatora klienta są teraz
  preferowaną metodą rejestracji, a DCR opisano wyłącznie jako rozwiązanie zgodności.
- **Materiały uzupełniające**: Zaktualizowano przewodnik do nauki, listę kontrolną dla współtwórców,
  studium przypadku Publora i studium przypadku APIM. Instrukcja APIM zaleca teraz
  aktualny punkt końcowy Streamable HTTP `/mcp` zamiast przestarzałego `/sse`.
- **Kanoniczne odnośniki**: W angielskich plikach źródłowych Markdown zastąpiono wycofane i robocze adresy URL specyfikacji
  wersjonowanymi `2026-07-28` odnośnikami, zachowując jawne
  odnośniki do starszych wersji, jeśli przykład nadal jest przypisany do starszych narzędzi.
- **Stabilne nazwy plików**: Zmieniono nazwy przewodnika po finalnej specyfikacji i dwóch przewodników dotyczących bezpieczeństwa,
  usuwając z nich oznaczenia wersji kandydującej i sufiksy z rokiem, a następnie zaktualizowano wszystkie angielskie
  hiperłącza, aby wskazywały stabilne ścieżki.
- **Nowy przykład autoryzacji**: Dodano przetestowany serwer zasobów
  [MCP w TypeScript `2026-07-28` zasobów](./02-Security/samples/cimd-dcr-auth/README.md)
  porównujący preferowane dokumenty metadanych identyfikatora klienta z przestarzałym mechanizmem rezerwowym Dynamic
  Client Registration. Przykład obejmuje wykrywanie RFC 9728,
  weryfikację JWKS, zakresy dla poszczególnych narzędzi, dwanaście testów i instrukcję konfiguracji Auth0.
- **Zakres tłumaczenia**: Edytowano wyłącznie angielskie pliki źródłowe; wygenerowane
  tłumaczenia i przetłumaczone obrazy pozostały bez zmian, ponieważ są tłumaczone automatycznie.

## 29 lipca 2026 r.

### Nowy materiał uzupełniający do modułu 08: sidecary niezawodności i bezpieczne ponawianie prób

Dodano niezależną od dostawcy lekcję uzupełniającą dla narzędzi MCP wywołujących rzeczywiste
skutki uboczne, zgodną z finalną `2026-07-28` specyfikacją.

- **Nowość**: Lekcja uzupełniająca dotycząca [sidecara niezawodności][reliability-sidecar]
  wykorzystuje historię jednego zgłoszenia do pomocy technicznej, dwa diagramy Mermaid i przepływ decyzyjny dotyczący ponawiania prób,
  aby wyjaśnić stabilne klucze operacji, atomowe zapobieganie duplikatom,
  uzgadnianie stanu, dowody i granice rozszerzenia Tasks.
- **Nowość**: Ćwiczenie wstrzykiwania błędów z użyciem wyłącznie standardowej biblioteki Pythona i SQLite
  wykorzystuje oddzielne magazyny operacji i zgłoszeń, aby pokazać utratę odpowiedzi
  po zatwierdzeniu efektu zewnętrznego. Sześć deterministycznych testów obejmuje naiwne
  duplikowanie, odzyskiwanie po kontrolowanym restarcie, konflikty ładunku, buforowane wyniki,
  aktywne blokady i równoczesne zapobieganie duplikatom.
- **Zaktualizowano**: Moduł 08 zawiera teraz odnośnik do lekcji uzupełniającej, wskazuje
  finalny `2026-07-28` bezstanowy model żądań, odróżnia obserwowalność OpenTelemetry
  od przestarzałej funkcji rejestrowania MCP oraz ogranicza swój
  ogólny przykład ponawiania prób do operacji tylko do odczytu.
- **Opcjonalnie**: Lekcja pokazuje, jak jej przenośne koncepcje zastosowano w jednej oznaczonej wersją implementacji społecznościowej,
  nie włączając hostowanej usługi ani wywołania sieciowego do
  ćwiczenia.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 lipca 2026 r.

### Nowa lekcja: kandydat do wydania specyfikacji MCP 2026-07-28

Dodano omówienie nadchodzącego `2026-07-28` kandydata do wydania specyfikacji MCP (ogłoszonego 21 maja 2026 r.; finalne wydanie zaplanowano na 28 lipca 2026 r.), podsumowane na podstawie [oficjalnego wpisu na blogu z ogłoszeniem](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). Bazą programu nauczania pozostaje **specyfikacja MCP 2025-11-25** do czasu wydania nowej wersji, dlatego przedstawiono te informacje jako wytyczne na przyszłość, a nie aktualizację istniejących lekcji.

- **Nowość**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — pełna lekcja omawiająca bezstanowy rdzeń protokołu (usunięcie `initialize` uzgadniania oraz `Mcp-Session-Id`), nowe nagłówki `Mcp-Method`/`Mcp-Name` routingu, metadane `ttlMs`/`cacheScope` buforowania, W3C Trace Context w `_meta`, formalny framework Extensions, (MCP Apps i nowe rozszerzenie Tasks), sześć SEP-ów wzmacniających autoryzację, przestarzałość Roots i/Sampling,/Logging oraz przejście na pełną obsługę JSON Schema 2020-12 dla schematów narzędzi.
- **Zaktualizowano** odnośnikami do nowej lekcji i uwagami dotyczącymi przyszłych zmian:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): uwaga o wersji protokołu, sekcje Sampling,/Roots,/Logging,/Tasks i „Co dalej”
  - [02-Security/README.md](./02-Security/README.md): uwaga o wzmacnianiu autoryzacji
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): uwaga o transporcie bezstanowym
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): uwaga o przestarzałości Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): uwagi o przestarzałości Logging i rozszerzeniu Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): uwaga o bezstanowym/routingu sesji
  - [README.md](./README.md): uwaga „Patrząc w przyszłość” w sekcji specyfikacji oraz nowy `1.1` wpis w tabeli modułów programu nauczania
  - [study_guide.md](./study_guide.md): punkt dotyczący przyszłych zmian w przeglądzie Core Concepts i datowana notatka uzupełniająca
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): uwaga dotycząca `mcp-session-id` mapy transportu, przed opisem bezstanowego modelu żądań
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): uwaga w przeglądzie modułu dotycząca Root Contexts,/przestarzałości Sampling i rozszerzenia Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): uwaga o wzmacnianiu autoryzacji

## 24 czerwca 2026 r.

### Nowa lekcja: używanie MCP w aplikacji Copilot

- [sekcja Narzędzia](./12-tooling/README.md) Dodano sekcję narzędzi.
- [MCP w aplikacji Copilot](./12-tooling/01-copilot-app/README.md)

## 16 czerwca 2026 r.

### Dostosowanie do specyfikacji MCP i walidacja przykładów

Zweryfikowano zgodność programu nauczania z aktualną **specyfikacją MCP 2025-11-25** i najnowszymi oficjalnymi SDK, a następnie poprawiono pozostałe nieaktualne odniesienia do specyfikacji oraz potwierdzono, że podstawowe przykłady nadal się kompilują i działają.

#### Korekty wersji specyfikacji (2025-06-18 / 2025-03-26 → 2025-11-25)

Zaktualizowano angielskie treści, w których nadal twierdzono, że starsza wersja specyfikacji jest *bieżącym/najnowszym* standardem, i zmieniono odnośniki na kanoniczne `modelcontextprotocol.io` ścieżki do specyfikacji:
- **05-AdvancedTopics/mcp-security/README.md**: Zaktualizowano baner „Bieżący standard”, wprowadzenie, nagłówek podstawowych zasad bezpieczeństwa, nagłówek wymagań obowiązkowych, sekcję Microsoft Entra ID, odnośniki w sekcji References & Resources oraz końcową informację o bezpieczeństwie (8 odnośników) na 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Zaktualizowano odnośnik do specyfikacji w sekcji Additional Resources oraz baner „Bieżący standard”, ustawiając wersję 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Zastąpiono nieaktualny odnośnik do `2025-03-26` security-and-trust aktualną stroną z najlepszymi praktykami bezpieczeństwa dla wersji 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Zaktualizowano odnośnik do oficjalnej dokumentacji Sampling na wersję 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Zaktualizowano odniesienie do „bieżącej specyfikacji MCP” oraz odnośnik do specyfikacji w sekcji Additional Resources, ustawiając wersję 2025-11-25 (historyczne uwagi o wycofaniu SSE pozostawiono bez zmian, aby zachować dokładność)

#### Walidacja przykładów z użyciem aktualnych SDK

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` rozwiązano zależności `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` przeszło bez błędów typów — istniejące `McpServer`/`StdioServerTransport` interfejsy API pozostają prawidłowe
- **Python (03-GettingStarted/01-first-server/solution/python)**: Zweryfikowano w odizolowanym środowisku `.venv` z `mcp[cli]` (1.27.2); `py_compile` zakończyło się pomyślnie i `FastMCP.list_tools()` prawidłowo zwróciło `add` oraz `subtract` narzędzia
- Potwierdzono, że wszystkie przykładowe `@modelcontextprotocol/sdk` zakresy wersji (`>=1.26.0` / `^1.26.0` / `^1.27.0`) są poprawnie rozwiązywane do aktualnego `1.29.0` bez niezgodnych zmian w API

#### Dostosowanie przypiętych wersji zależności (uzupełnienie luk w wersjach)

Zaktualizowano nieaktualne przypięte wersje SDK, aby każdy przykład korzystał z aktualnego wydania MCP zgodnie z konwencją obowiązującą w całym repozytorium:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Zaktualizowano `@modelcontextprotocol/sdk` z `^1.8.0` → `>=1.26.0` i poprawiono nieaktualny opis `"updated for MCP 2025-06-18"` pakietu, ustawiając `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** i **lab4/code/github_mcp_server/pyproject.toml**: Zaktualizowano dokładnie przypiętą wersję `mcp==1.23.0` → `mcp>=1.26.0`; ponownie wygenerowano oba `uv.lock` pliki (`uv lock`) tak, aby pliki blokad rozwiązywały zależności do aktualnego `mcp 1.27.2` i pozostawały zgodne z manifestami

#### Analiza luk w programie nauczania — obsługa funkcji najnowszej specyfikacji

Zweryfikowano, że program nauczania obejmuje już wszystkie podstawowe elementy wprowadzone lub/rozszerzone w MCP 2025-11-25, więc nie pozostały żadne luki w treści:
- **Sampling**: lekcja 03-GettingStarted/14-sampling oraz 05-AdvancedTopics/mcp-sampling
- **Elicitation (w tym tryb URL)**: Omówiono w 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Omówiono w 00-Introduction, 01-CoreConcepts i 05-AdvancedTopics/mcp-root-contexts
- **Tasks (eksperymentalne, długotrwałe operacje)**: Omówiono w 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features
- **Adnotacje narzędzi** (`readOnlyHint` / `destructiveHint`): omówiono w 01-CoreConcepts i 05-AdvancedTopics/mcp-protocol-features

### Wzmocnienie bezpieczeństwa i usuwanie luk w zabezpieczeniach zależności

Przeprowadzono pełny przegląd bezpieczeństwa wszystkich manifestów zależności i przykładowego kodu źródłowego, a następnie usunięto wszystkie zgłoszone problemy npm oraz jedno znalezisko dotyczące kodu. Po naprawach `npm audit` raporty wykazały **0 luk w zabezpieczeniach** we wszystkich audytowanych katalogach.

#### Luki w zabezpieczeniach zależności npm (przechodnie) — naprawiono

Przeaudytowano wszystkie 15 zatwierdzonych plików `package-lock.json` zależności. Luki dotyczyły wyłącznie zależności przechodnich pobieranych przez narzędzie deweloperskie MCP Inspector, klienta OpenAI i MCP SDK; wszystkie zostały usunięte bez powodowania problemów w przykładach:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** i **lab3/code/weather_mcp/inspector**: Zaktualizowano `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), co usunęło z pakietu `ajv`, `brace-expansion`, `diff`, `path-to-regexp` oraz `ws` ostrzeżenia. Dodano wpis npm `overrides` wymuszający użycie poprawionej wersji `shell-quote@1.8.4` aby wyeliminować pozostałe krytyczne ostrzeżenie związane z `concurrently`; ponownie wygenerowano oba pliki blokady (obecnie 0 luk w zabezpieczeniach)
- **03-GettingStarted/samples/typescript**: `npm audit fix` zależność pośrednią `qs` (średniego) do poprawionej wersji
- **03-GettingStarted/samples/javascript**: `npm audit fix` zależność pośrednią `hono` (średniego) do poprawionej wersji
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` zależność pośrednią `form-data` (wysokiego) do poprawionej wersji
- **03-GettingStarted/11-simple-auth/solution/typescript**: Brakujący plik `package-lock.json` dzięki czemu projekt można odtworzyć i poddać audytowi (0 luk w zabezpieczeniach)

#### Poprawka bezpieczeństwa w kodzie (OWASP A03: Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Usunięto `shell=True` z `open_in_vscode` narzędzia. Poprzednia implementacja `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` umożliwiała interpretowanie metaznaków powłoki w ścieżce folderu przez `cmd.exe` (wektor wstrzyknięcia poleceń). Teraz uruchamia rozpoznany `Code.exe` bezpośrednio, przekazując folder jako argument — bez powłoki — co zapewnia równoważne działanie w bezpieczny sposób

#### Audyt zależności Pythona

- Przeprowadzono audyt wszystkich zestawów wymagań Pythona za pomocą `pip-audit`. `05-AdvancedTopics` i `03-GettingStarted/samples/python` zgłosiło **brak znanych luk w zabezpieczeniach** (ich `mcp` / `httpx` / `pydantic` / `python-dotenv` zakresy wersji wskazują na aktualne, poprawione wydania)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` wskazało zależność pośrednią **`werkzeug` 3.1.1** z trzema ostrzeżeniami dotyczącymi `safe_join` ataku DoS za pomocą nazw urządzeń systemu Windows — `CVE-2025-66221`, `CVE-2026-21860`, a `CVE-2026-27199` (wszystkie naprawiono w wersji 3.1.6). Dodano jawne przypięcie wersji `werkzeug>=3.1.6` aby używana była poprawiona wersja; sprawdzono, czy ograniczenie jest poprawnie rozwiązywane przez `chainlit` / `mcp` / `semantic-kernel` zestaw

### Zmiana nazw produktów

Zaktualizowano całą zawartość programu nauczania, aby uwzględnić zmianę nazw produktów Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Zaktualizowano link do społeczności na Discordzie
- **AGENTS.md**: Zaktualizowano wzmiankę o serwerze Discord
- **README.md**: Zaktualizowano odniesienia do ekosystemu technologicznego
- **study_guide.md**: Zaktualizowano odniesienia do studium przypadku
- **05-AdvancedTopics/README.md**: Zaktualizowano tytuł i opis modułu 5.13
- **05-AdvancedTopics/mcp-integration/README.md**: Zaktualizowano nagłówek sekcji i opis
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Zaktualizowano pełny tytuł i treść modułu
- **05-AdvancedTopics/mcp-security-entra/README.md**: Zaktualizowano link do powiązanej sekcji
- **07-LessonsfromEarlyAdoption/README.md**: Zaktualizowano odniesienia do studium przypadku
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Zaktualizowano nagłówek sekcji 9, plakietki i możliwości
- **08-BestPractices/README.md**: Zaktualizowano link do społeczności na Discordzie
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Zaktualizowano odniesienie do kanału Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Zaktualizowano odniesienie do wdrożenia modelu
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Zaktualizowano tabelę usług AI
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Zaktualizowano odniesienia do zasobów

#### AI Toolkit / AITK → rozszerzenie Microsoft Foundry Toolkit dla VS Code
- **README.md**: Zaktualizowano główne odniesienia w programie nauczania
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Zaktualizowano tytuł modułu, wprowadzenie i wszystkie nagłówki
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Zaktualizowano tytuł, cele nauki, instrukcje konfiguracji i zasoby
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Zaktualizowano tytuł, cele nauki, tabelę hostów MCP i odsyłacze
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Zaktualizowano tytuł, plakietki, wymagania wstępne i zasoby
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Zaktualizowano odniesienia do Agent Builder i link do opinii
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Zaktualizowano wymagania wstępne i odniesienia do rozszerzeń

---

## 11 kwietnia 2026 r.

### Nowa lekcja, poprawki dokumentacji i aktualizacje zależności

#### Dodano nowe treści do programu nauczania

**Moduł 05 — zaawansowane zagadnienia**
- **Lekcja 5.17: Adwersarialne rozumowanie wieloagentowe z MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nowy, obszerny przewodnik omawiający wzorzec adwersarialnej debaty dla systemów wieloagentowych
  - Diagram architektury Mermaid: dwóch agentów → wspólny serwer MCP → transkrypcja debaty → sędzia → werdykt
  - Wspólny serwer narzędzi MCP (`web_search` + `run_python`) zaimplementowany w Pythonie i TypeScript
  - Przeciwstawne prompty systemowe (ZA / PRZECIW / Sędzia) z jawnymi wymaganiami dotyczącymi używania narzędzi
  - Koordynator debaty w Pythonie, TypeScript i C# zarządzający rundami i przekazywaniem argumentów
  - Integracja `ClientSession` koordynatora z rzeczywistymi wywołaniami narzędzi
  - Tabela przypadków użycia (wykrywanie halucynacji, modelowanie zagrożeń, przegląd projektów API, weryfikacja faktów, wybór technologii)
  - Zagadnienia bezpieczeństwa: izolowane wykonywanie, walidacja wywołań narzędzi, ograniczanie liczby żądań, rejestrowanie audytowe
  - Ustrukturyzowane ćwiczenie z trzema praktycznymi scenariuszami (przegląd kodu, decyzja architektoniczna, moderacja treści)

#### Poprawki dokumentacji

**Moduł 03 — wprowadzenie**
- **05-stdio-server/README.md**: Naprawiono niekompletny przykład serwera TypeScript stdio — dodano brakujące utworzenie instancji transportu (`new StdioServerTransport()`) i `server.connect(transport)` wywołanie, aby przykład odpowiadał przykładom w Pythonie i .NET w tej samej sekcji
- **14-sampling/README.md**: Poprawiono literówkę — skorygowano `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Aktualizacje programu nauczania

**Główny plik README.md**
- Dodano pozycję 5.17 (Adwersarialne rozumowanie wieloagentowe z MCP) do tabeli programu nauczania wraz z bezpośrednim linkiem do nowej lekcji

**05-AdvancedTopics/README.md**
- Dodano wiersz lekcji 5.17 do tabeli lekcji

**study_guide.md**
- Dodano temat adwersarialnego rozumowania wieloagentowego do mapy myśli i opisu tekstowego zaawansowanych zagadnień

#### Poprawki kodu i zabezpieczeń

**Moduł 05 — agenci adwersarialni (`mcp-adversarial-agents`)**
- **Poprawka zabezpieczeń — wstrzykiwanie poleceń**: Zastąpiono `execSync` interpolację powłoki przez `execFile` + `promisify` w narzędziu TypeScript `run_python` eliminując możliwość wstrzyknięcia poleceń (Kod sterowany przez LLM jest teraz przekazywany jako dosłowny element argv, bez udziału powłoki)
- **Integracja pętli narzędzi MCP**: Zaktualizowano koordynatora debaty w Pythonie, aby korzystał z `AsyncAnthropic` client (zamiast blokujących wywołań synchronicznych `Anthropic`), przekazywał aktywny `ClientSession` bezpośrednio do każdej tury agenta, pobierał definicje narzędzi za pomocą `session.list_tools()` w każdej turze i wykonywał bloki `tool_use` za pomocą `session.call_tool()` w pętli, aż model wygeneruje końcową odpowiedź tekstową

#### Aktualizacje zależności

- Zaktualizowano `hono` do wersji 4.12.12 w wielu pakietach (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Zaktualizowano `@hono/node-server` z wersji 1.19.11 do 1.19.13 w pakietach TypeScript
- Zaktualizowano `cryptography` z wersji 46.0.5 do 46.0.7 w pakietach Pythona (laboratoria 3 i 4 w 10-StreamliningAIWorkflows)
- Zaktualizowano `lodash` z wersji 4.17.23 do 4.18.1 w inspektorze 10-StreamliningAIWorkflows

#### Tłumaczenia

- Zsynchronizowano tłumaczenia na ponad 48 języków z najnowszymi zmianami źródłowymi (aktualizacja i18n)

---

## 5 lutego 2026 r.

### Walidacja całego repozytorium i usprawnienia nawigacji

#### Dodano nowe treści do programu nauczania

**Moduł 03 — wprowadzenie**
- **12-mcp-hosts/README.md**: Nowy, obszerny przewodnik konfiguracji hostów MCP
  - Przykłady konfiguracji Claude Desktop, VS Code, Cursor, Cline i Windsurf
  - Szablony konfiguracji JSON dla wszystkich głównych hostów
  - Tabela porównawcza typów transportu (stdio, SSE/HTTP, WebSocket)
  - Rozwiązywanie typowych problemów z połączeniem
  - Najlepsze praktyki zabezpieczania konfiguracji hostów

- **13-mcp-inspector/README.md**: Nowy przewodnik debugowania MCP Inspector
  - Metody instalacji (npx, globalny npm, instalacja ze źródeł)
  - Łączenie z serwerami przez stdio i HTTP/SSE
  - Testowanie przepływów pracy narzędzi, zasobów i promptów
  - Integracja MCP Inspector z VS Code
  - Typowe scenariusze debugowania wraz z rozwiązaniami

**Moduł 04 — praktyczne wdrożenie**
- **pagination/README.md**: Nowy przewodnik implementacji stronicowania
  - Wzorce stronicowania opartego na kursorach w Pythonie, TypeScript i Javie
  - Obsługa stronicowania po stronie klienta
  - Strategie projektowania kursorów (nieprzezroczyste a ustrukturyzowane)
  - Zalecenia dotyczące optymalizacji wydajności

**Moduł 05 — zaawansowane zagadnienia**
- **mcp-protocol-features/README.md**: Nowy, szczegółowy przegląd funkcji protokołu
  - Implementacja powiadomień o postępie
  - Wzorce anulowania żądań
  - Szablony zasobów ze wzorcami URI
  - Zarządzanie cyklem życia serwera
  - Sterowanie poziomem rejestrowania
  - Wzorce obsługi błędów z kodami JSON-RPC

#### Poprawki nawigacji (Zaktualizowano ponad 24 pliki)

**Pliki README modułów głównych**
 Teraz zawierają linki zarówno do pierwszej lekcji, JAK I następnego modułu

**Pliki pomocnicze 02-Security**
- We wszystkich 5 dodatkowych dokumentach dotyczących bezpieczeństwa dodano nawigację „Co dalej”:

**Pliki 09-CaseStudy**
- We wszystkich plikach studiów przypadków dodano nawigację sekwencyjną:

**Laboratoria 10-StreamliningAI**
Dodano sekcję „Co dalej” do przeglądu modułu 10 i modułu 11

#### Poprawki kodu i treści

**Aktualizacje SDK i zależności**
Naprawiono pustą wersję openai, ustawiając `^4.95.0`
Zaktualizowano SDK z wersji `^1.8.0` do `>=1.26.0`
Zaktualizowano przypięte wersje mcp na `>=1.26.0`

**Poprawki kodu**
Naprawiono nieprawidłowy model `gpt-4o-mini` na `gpt-4.1-mini`

**Poprawki treści**
Naprawiono nieprawidłowy link `READMEmd` → `README.md`, poprawiono nagłówek programu nauczania `Module 1-3` → `Module 0-3`, poprawiono ścieżkę uwzględniającą wielkość liter
Usunięto uszkodzoną, zduplikowaną treść studium przypadku 5

**Usprawnienia wskazówek dla początkujących**
Dodano odpowiednie wprowadzenie, cele nauki i wymagania wstępne dla początkujących

#### Aktualizacje programu nauczania

**Główny plik README.md**
- Dodano pozycje 3.12 (Hosty MCP), 3.13 (MCP Inspector), 4.1 (Stronicowanie), 5.16 (Funkcje protokołu) do tabeli programu nauczania

**Pliki README modułów**
Dodano lekcje 12 i 13 do listy lekcji
Dodano sekcję praktycznych przewodników z linkiem do stronicowania
Dodano lekcje 5.15 (Transport niestandardowy) i 5.16 (Funkcje protokołu)

**study_guide.md**
- Zaktualizowano mapę myśli, dodając wszystkie nowe tematy: konfiguracja hostów MCP, MCP Inspector, strategie stronicowania, szczegółowy przegląd funkcji protokołu

## 28 stycznia 2026 r.

### Przegląd zgodności ze specyfikacją MCP 2025-11-25

#### Rozszerzenie podstawowych pojęć (01-CoreConcepts/)
- **Nowa funkcja pierwotna klienta — Roots**: Dodano obszerną dokumentację funkcji pierwotnej Roots po stronie klienta, która umożliwia serwerom rozumienie granic systemu plików i uprawnień dostępu
- **Adnotacje narzędzi**: Dodano dokumentację adnotacji dotyczących zachowania narzędzi (`readOnlyHint`, `destructiveHint`) ułatwiających podejmowanie decyzji o ich wykonywaniu
- **Wywoływanie narzędzi w próbkowaniu**: Zaktualizowano dokumentację próbkowania, dodając `tools` i `toolChoice` parametry umożliwiające wywoływanie narzędzi przez model podczas żądań próbkowania
- **Pozyskiwanie danych w trybie URL**: Dodano dokumentację pozyskiwania danych opartego na adresach URL na potrzeby inicjowanych przez serwer interakcji z zewnętrzną siecią WWW
- **Zadania (Eksperymentalne)**: Dodano nową sekcję dokumentującą eksperymentalną funkcję Tasks, umożliwiającą trwałe opakowywanie wykonywania zadań i późniejsze pobieranie wyników
- **Obsługa ikon**: Odnotowano, że narzędzia, zasoby, szablony zasobów i prompty mogą teraz zawierać ikony jako dodatkowe metadane

#### Aktualizacje dokumentacji
- **README.md**: Dodano odniesienie do wersji 2025-11-25 specyfikacji MCP oraz objaśnienie wersjonowania opartego na datach
- **study_guide.md**: Zaktualizowano mapę programu nauczania, dodając Tasks i Tool Annotations do sekcji Core Concepts; zaktualizowano znacznik czasu dokumentu

#### Weryfikacja zgodności ze specyfikacją
- **Wersja protokołu**: Zweryfikowano, że wszystkie odniesienia w dokumentacji wskazują aktualną specyfikację MCP 2025-11-25
- **Zgodność architektury**: Potwierdzono architekturę dwuwarstwową (Warstwa danych + warstwa transportowa) dokładność dokumentacji
- **Dokumentacja elementów podstawowych**: Zweryfikowano elementy podstawowe serwera (Zasoby, prompty, narzędzia) oraz elementy podstawowe klienta (Sampling, Elicitation, Logging, Roots)
- **Mechanizmy transportu**: Zweryfikowano dokładność dokumentacji transportów STDIO i Streamable HTTP
- **Wskazówki dotyczące bezpieczeństwa**: Potwierdzono zgodność z aktualną dokumentacją najlepszych praktyk bezpieczeństwa MCP

#### Udokumentowane kluczowe funkcje MCP 2025-11-25
- **Odkrywanie OpenID Connect**: Odkrywanie serwera uwierzytelniania za pośrednictwem OIDC
- **Dokumenty metadanych identyfikatorów klienta OAuth**: Zalecany mechanizm rejestracji klientów
- **JSON Schema 2020-12**: Domyślny dialekt definicji schematów MCP
- **System poziomów SDK**: Sformalizowano wymagania dotyczące obsługi funkcji i utrzymania SDK
- **Struktura zarządzania**: Sformalizowano grupy robocze i grupy zainteresowań w strukturze zarządzania MCP

### Duża aktualizacja dokumentacji bezpieczeństwa (02-Security/)

#### Warsztaty MCP Security Summit (Sherpa) — integracja
- **Nowy zasób szkoleniowy w formie praktycznych warsztatów**: Dodano kompleksową integrację z [warsztatami MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) w całej dokumentacji bezpieczeństwa
- **Opis trasy wyprawy**: Udokumentowano pełną trasę od obozu do obozu, od Base Camp do Summit
- **Zgodność z OWASP**: Wszystkie wskazówki dotyczące bezpieczeństwa są teraz powiązane z ryzykami opisanymi w OWASP MCP Azure Security Guide

#### Integracja z OWASP MCP Top 10
- **Nowa sekcja**: Dodano do głównego pliku Security README tabelę OWASP MCP Top 10 Security Risks wraz ze środkami zaradczymi Azure
- **Dokumentacja oparta na ryzyku**: Zaktualizowano mcp-security-controls-2025.md, dodając odniesienia do ryzyk OWASP MCP dla każdej domeny bezpieczeństwa
- **Architektura referencyjna**: Dodano odnośnik do architektury referencyjnej OWASP MCP Azure Security Guide i wzorców implementacji

#### Zaktualizowane pliki dotyczące bezpieczeństwa
- **README.md**: Dodano omówienie warsztatów Sherpa, tabelę trasy wyprawy, podsumowanie ryzyk OWASP MCP Top 10 oraz sekcję szkoleń praktycznych
- **mcp-security-controls-2025.md**: Zaktualizowano nagłówek na luty 2026, dodano odniesienia do ryzyk OWASP (MCP01-MCP08), poprawiono niespójność wersji specyfikacji
- **mcp-security-best-practices-2025.md**: Dodano sekcję zasobów Sherpa i OWASP oraz zaktualizowano znacznik czasu
- **mcp-best-practices.md**: Dodano sekcję szkoleń praktycznych z odnośnikami do Sherpa i OWASP
- **azure-content-safety-implementation.md**: Dodano odniesienie do OWASP MCP06, zgodność z obozem 3 Sherpa oraz sekcję dodatkowych zasobów

#### Dodano odnośniki do nowych zasobów
- [Warsztaty MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Strony dotyczące poszczególnych ryzyk OWASP MCP (MCP01-MCP10)

### Dostosowanie całego programu nauczania do specyfikacji MCP 2025-11-25

#### Moduł 03 — Wprowadzenie
- **Dokumentacja SDK**: Dodano Go SDK do oficjalnej listy SDK; zaktualizowano wszystkie odniesienia do SDK, aby były zgodne ze specyfikacją MCP 2025-11-25
- **Doprecyzowanie transportu**: Zaktualizowano opisy transportów STDIO i HTTP Streaming, dodając jawne odniesienia do specyfikacji

#### Moduł 04 — Implementacja praktyczna
- **Aktualizacje SDK**: Dodano Go SDK; zaktualizowano listę SDK, dodając odniesienie do wersji specyfikacji
- **Specyfikacja autoryzacji**: Zaktualizowano odnośnik do specyfikacji autoryzacji MCP, aby wskazywał aktualną wersję 2025-11-25

#### Moduł 05 — Tematy zaawansowane
- **Nowe funkcje**: Dodano uwagę dotyczącą nowych funkcji specyfikacji MCP 2025-11-25 (Tasks, Tool Annotations, Elicitation w trybie URL, Roots)
- **Zasoby dotyczące bezpieczeństwa**: Dodano odnośniki do OWASP MCP Top 10 i warsztatów Sherpa wśród dodatkowych materiałów

#### Moduł 06 — Wkład społeczności
- **Lista SDK**: Dodano Swift i Rust SDK; zaktualizowano odnośnik do specyfikacji na wersję 2025-11-25
- **Odniesienie do specyfikacji**: Zaktualizowano odnośnik do specyfikacji MCP, aby prowadził bezpośrednio do jej adresu URL

#### Moduł 07 — Wnioski z wczesnego wdrażania
- **Aktualizacje zasobów**: Dodano odnośnik do specyfikacji MCP 2025-11-25 i OWASP MCP Top 10 wśród dodatkowych zasobów

#### Moduł 08 — Najlepsze praktyki
- **Wersja specyfikacji**: Zaktualizowano odniesienie do specyfikacji MCP na wersję 2025-11-25
- **Zasoby dotyczące bezpieczeństwa**: Dodano OWASP MCP Top 10 i warsztaty Sherpa wśród dodatkowych materiałów

#### Moduł 10 — Usprawnianie przepływów pracy AI
- **Aktualizacja plakietki**: Zmieniono plakietkę wersji MCP z wersji SDK (1.9.3) na wersję specyfikacji (2025-11-25)
- **Odnośniki do zasobów**: Zaktualizowano odnośnik do specyfikacji MCP; dodano OWASP MCP Top 10

#### Moduł 11 — Praktyczne laboratoria serwera MCP
- **Odniesienie do specyfikacji**: Zaktualizowano odnośnik do specyfikacji MCP na wersję 2025-11-25
- **Zasoby dotyczące bezpieczeństwa**: Dodano OWASP MCP Top 10 do oficjalnych zasobów

## 18 grudnia 2025

### Aktualizacja dokumentacji bezpieczeństwa — specyfikacja MCP 2025-11-25

#### Najlepsze praktyki bezpieczeństwa MCP (02-Security/mcp-best-practices.md) — aktualizacja wersji specyfikacji
- **Aktualizacja wersji protokołu**: Zaktualizowano, aby wskazywał najnowszą specyfikację MCP 2025-11-25 (opublikowaną 25 listopada 2025 r.)
  - Zaktualizowano wszystkie odniesienia do wersji specyfikacji z 2025-06-18 na 2025-11-25
  - Zaktualizowano daty w dokumentach z 18 sierpnia 2025 r. na 18 grudnia 2025 r.
  - Zweryfikowano, że wszystkie adresy URL specyfikacji prowadzą do aktualnej dokumentacji
- **Weryfikacja treści**: Kompleksowa weryfikacja najlepszych praktyk bezpieczeństwa pod kątem najnowszych standardów
  - **Rozwiązania zabezpieczeń firmy Microsoft**: Zweryfikowano aktualną terminologię i odnośniki dotyczące Prompt Shields (wcześniej „wykrywanie ryzyka jailbreaku”), Azure Content Safety, Microsoft Entra ID i Azure Key Vault
  - **Bezpieczeństwo OAuth 2.1**: Potwierdzono zgodność z najnowszymi najlepszymi praktykami bezpieczeństwa OAuth
  - **Standardy OWASP**: Zweryfikowano, że odniesienia do OWASP Top 10 for LLMs są aktualne
  - **Usługi Azure**: Zweryfikowano wszystkie odnośniki do dokumentacji Microsoft Azure i najlepszych praktyk
- **Zgodność ze standardami**: Potwierdzono aktualność wszystkich przywołanych standardów bezpieczeństwa
  - Ramy zarządzania ryzykiem AI NIST
  - ISO 27001:2022
  - Najlepsze praktyki bezpieczeństwa OAuth 2.1
  - Ramy bezpieczeństwa i zgodności Azure
- **Zasoby dotyczące implementacji**: Zweryfikowano wszystkie odnośniki i zasoby w przewodnikach implementacji
  - Wzorce uwierzytelniania Azure API Management
  - Przewodniki integracji z Microsoft Entra ID
  - Zarządzanie wpisami tajnymi w Azure Key Vault
  - Potoki DevSecOps i rozwiązania do monitorowania

### Zapewnianie jakości dokumentacji
- **Zgodność ze specyfikacją**: Zapewniono zgodność wszystkich obowiązkowych wymagań bezpieczeństwa MCP (MUSI/NIE MOŻE) z najnowszą specyfikacją
- **Aktualność zasobów**: Zweryfikowano wszystkie zewnętrzne odnośniki do dokumentacji Microsoft, standardów bezpieczeństwa i przewodników implementacji
- **Zakres najlepszych praktyk**: Potwierdzono kompleksowe omówienie uwierzytelniania, autoryzacji, zagrożeń specyficznych dla AI, bezpieczeństwa łańcucha dostaw i wzorców korporacyjnych

## 6 października 2025

### Rozbudowa sekcji Wprowadzenie — zaawansowane korzystanie z serwera i proste uwierzytelnianie

#### Zaawansowane korzystanie z serwera (03-GettingStarted/10-advanced)
- **Dodano nowy rozdział**: Przedstawiono kompleksowy przewodnik po zaawansowanym korzystaniu z serwerów MCP, obejmujący zarówno standardowe, jak i niskopoziomowe architektury serwerów.
  - **Serwer standardowy a niskopoziomowy**: Szczegółowe porównanie i przykłady kodu w Pythonie i TypeScript dla obu podejść.
  - **Projekt oparty na procedurach obsługi**: Objaśnienie zarządzania narzędziami/zasobami/i promptami w skalowalnych, elastycznych implementacjach serwerów.
  - **Wzorce praktyczne**: Przykłady z życia pokazujące, kiedy wzorce niskopoziomowych serwerów są przydatne w przypadku zaawansowanych funkcji i architektury.

#### Proste uwierzytelnianie (03-GettingStarted/11-simple-auth)
- **Dodano nowy rozdział**: Przewodnik krok po kroku dotyczący wdrażania prostego uwierzytelniania w serwerach MCP.
  - **Pojęcia związane z uwierzytelnianiem**: Jasne wyjaśnienie różnicy między uwierzytelnianiem a autoryzacją oraz sposobów obsługi poświadczeń.
  - **Podstawowa implementacja uwierzytelniania**: Wzorce uwierzytelniania oparte na oprogramowaniu pośredniczącym w Pythonie (Starlette) i TypeScript (Express), wraz z przykładami kodu.
  - **Przejście do zaawansowanych zagadnień bezpieczeństwa**: Wskazówki dotyczące rozpoczęcia od prostego uwierzytelniania i przejścia do OAuth 2.1 oraz RBAC, wraz z odniesieniami do zaawansowanych modułów bezpieczeństwa.

Te dodatki zawierają praktyczne, oparte na ćwiczeniach wskazówki dotyczące tworzenia bardziej niezawodnych, bezpiecznych i elastycznych implementacji serwerów MCP, łącząc podstawowe pojęcia z zaawansowanymi wzorcami produkcyjnymi.

## 29 września 2025

### Laboratoria integracji baz danych z serwerem MCP — kompleksowa praktyczna ścieżka nauki

#### 11-MCPServerHandsOnLabs — nowy, kompletny program nauczania dotyczący integracji baz danych
- **Kompletna ścieżka nauki obejmująca 13 laboratoriów**: Dodano kompleksowy praktyczny program nauczania dotyczący tworzenia gotowych do wdrożenia serwerów MCP z integracją bazy danych PostgreSQL
  - **Implementacja z życia wzięta**: Przykład zastosowania analityki Zava Retail prezentujący wzorce klasy korporacyjnej
  - **Ustrukturyzowana ścieżka nauki**:
    - **Laboratoria 00–03: Podstawy** — Wprowadzenie, podstawowa architektura, bezpieczeństwo i obsługa wielu dzierżawców, konfiguracja środowiska
    - **Laboratoria 04–06: Tworzenie serwera MCP** — Projekt bazy danych i schemat, implementacja serwera MCP, tworzenie narzędzi  
    - **Laboratoria 07–09: Funkcje zaawansowane** — Integracja wyszukiwania semantycznego, testowanie i debugowanie, integracja z VS Code
    - **Laboratoria 10–12: Produkcja i najlepsze praktyki** — Strategie wdrażania, monitorowanie i obserwowalność, najlepsze praktyki i optymalizacja
  - **Technologie korporacyjne**: Framework FastMCP, PostgreSQL z pgvector, osadzenia Azure OpenAI, Azure Container Apps, Application Insights
  - **Funkcje zaawansowane**: Zabezpieczenia na poziomie wierszy (RLS), wyszukiwanie semantyczne, dostęp do danych wielu dzierżawców, osadzenia wektorowe, monitorowanie w czasie rzeczywistym

#### Ujednolicenie terminologii — zmiana modułów na laboratoria
- **Kompleksowa aktualizacja dokumentacji**: Systematycznie zaktualizowano wszystkie pliki README w 11-MCPServerHandsOnLabs, zastępując termin „moduł” terminem „laboratorium”
  - **Nagłówki sekcji**: We wszystkich 13 laboratoriach zmieniono „Zakres tego modułu” na „Zakres tego laboratorium”
  - **Opisy treści**: W całej dokumentacji zmieniono „Ten moduł zapewnia…” na „To laboratorium zapewnia…”
  - **Cele nauki**: Zmieniono „Po ukończeniu tego modułu…” na „Po ukończeniu tego laboratorium…” 
  - **Odnośniki nawigacyjne**: We wszystkich odnośnikach i elementach nawigacji zmieniono „Moduł XX:” na „Laboratorium XX:”
  - **Śledzenie postępów**: Zmieniono „Po ukończeniu tego modułu…” na „Po ukończeniu tego laboratorium…”
  - **Zachowano odniesienia techniczne**: Zachowano odniesienia do modułów Python w plikach konfiguracyjnych (np. `"module": "mcp_server.main"`)

#### Ulepszenie przewodnika do nauki (study_guide.md)
- **Wizualna mapa programu nauczania**: Dodano nową sekcję „11. Laboratoria integracji baz danych” z kompleksową wizualizacją struktury laboratoriów
- **Struktura repozytorium**: Zaktualizowano z dziesięciu do jedenastu głównych sekcji, dodając szczegółowy opis 11-MCPServerHandsOnLabs
- **Wskazówki dotyczące ścieżki nauki**: Ulepszono wskazówki nawigacyjne, aby obejmowały sekcje 00–11
- **Zakres technologii**: Dodano szczegóły dotyczące integracji FastMCP, PostgreSQL i usług Azure
- **Efekty nauki**: Podkreślono tworzenie gotowych do wdrożenia serwerów, wzorce integracji baz danych i bezpieczeństwo klasy korporacyjnej

#### Ulepszenie struktury głównego pliku README
- **Terminologia oparta na laboratoriach**: Zaktualizowano główny plik README.md w 11-MCPServerHandsOnLabs, aby konsekwentnie stosował strukturę opartą na laboratoriach
- **Organizacja ścieżki nauki**: Jasna ścieżka od podstawowych pojęć przez zaawansowaną implementację aż po wdrożenie produkcyjne
- **Nacisk na praktyczne zastosowania**: Podkreślono praktyczną naukę opartą na ćwiczeniach oraz wzorce i technologie klasy korporacyjnej

### Ulepszenia jakości i spójności dokumentacji
- **Nacisk na naukę praktyczną**: W całej dokumentacji wzmocniono praktyczne podejście oparte na laboratoriach
- **Nacisk na wzorce korporacyjne**: Podkreślono implementacje gotowe do wdrożenia i kwestie bezpieczeństwa klasy korporacyjnej
- **Integracja technologii**: Kompleksowe omówienie nowoczesnych usług Azure i wzorców integracji AI
- **Postępy w nauce**: Jasna, uporządkowana ścieżka od podstawowych pojęć do wdrożenia produkcyjnego

## 26 września 2025

### Udoskonalenie studiów przypadków — integracja z GitHub MCP Registry

#### Studia przypadków (09-CaseStudy/) — nacisk na rozwój ekosystemu
- **README.md**: Znacznie rozszerzono o kompleksowe studium przypadku GitHub MCP Registry
  - **Studium przypadku GitHub MCP Registry**: Nowe, kompleksowe studium przypadku analizujące uruchomienie GitHub MCP Registry we wrześniu 2025 r.
    - **Analiza problemu**: Szczegółowa analiza wyzwań związanych z rozproszonym odkrywaniem i wdrażaniem serwerów MCP
    - **Architektura rozwiązania**: Podejście GitHub oparte na scentralizowanym rejestrze z instalacją w VS Code jednym kliknięciem
    - **Wpływ na działalność**: Mierzalna poprawa wdrażania nowych programistów i produktywności
    - **Wartość strategiczna**: Nacisk na modułowe wdrażanie agentów i interoperacyjność między narzędziami
    - **Rozwój ekosystemu**: Pozycjonowanie jako podstawowej platformy integracji agentowej
  - **Ulepszona struktura studiów przypadków**: Zaktualizowano wszystkie siedem studiów przypadków, stosując spójne formatowanie i kompleksowe opisy
    - Azure AI Travel Agents: nacisk na orkiestrację wielu agentów
    - Integracja z Azure DevOps: nacisk na automatyzację przepływów pracy
    - Pobieranie dokumentacji w czasie rzeczywistym: implementacja klienta konsolowego w Pythonie
    - Generator interaktywnego planu nauki: konwersacyjna aplikacja internetowa Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Kompleksowe podsumowanie**: Przepisana sekcja podsumowania, przedstawiająca siedem studiów przypadku obejmujących wiele wymiarów implementacji MCP
    - Integracja korporacyjna, orkiestracja wielu agentów, produktywność programistów
    - Kategoryzacja rozwoju ekosystemu i zastosowań edukacyjnych
    - Pogłębione omówienie wzorców architektonicznych, strategii implementacji i najlepszych praktyk
    - Podkreślenie MCP jako dojrzałego protokołu gotowego do użytku produkcyjnego

#### Aktualizacje przewodnika do nauki (study_guide.md)
- **Wizualna mapa programu nauczania**: Zaktualizowana mapa myśli, która uwzględnia GitHub MCP Registry w sekcji studiów przypadku
- **Opis studiów przypadku**: Ogólne opisy zastąpiono szczegółowym omówieniem siedmiu kompleksowych studiów przypadku
- **Struktura repozytorium**: Zaktualizowano sekcję 10, aby odzwierciedlała kompleksowy zakres studiów przypadku wraz ze szczegółami implementacji
- **Integracja dziennika zmian**: Dodano wpis z 26 września 2025 r. dokumentujący dodanie GitHub MCP Registry i rozszerzenie studiów przypadku
- **Aktualizacje dat**: Zaktualizowano znacznik czasu w stopce, aby odzwierciedlał najnowszą wersję (26 września 2025 r.)

### Ulepszenia jakości dokumentacji
- **Większa spójność**: Ujednolicono formatowanie i strukturę studiów przypadku we wszystkich siedmiu przykładach
- **Kompleksowy zakres**: Studia przypadku obejmują teraz scenariusze korporacyjne, związane z produktywnością programistów i rozwojem ekosystemu
- **Strategiczne pozycjonowanie**: Położono większy nacisk na MCP jako podstawową platformę wdrażania systemów agentowych
- **Integracja zasobów**: Zaktualizowano dodatkowe zasoby, dodając odnośnik do GitHub MCP Registry

## 15 września 2025 r.

### Rozszerzenie zaawansowanych zagadnień — niestandardowe transporty i inżynieria kontekstu

#### Niestandardowe transporty MCP (05-AdvancedTopics/mcp-transport/) — nowy zaawansowany przewodnik implementacji
- **README.md**: Kompletny przewodnik implementacji niestandardowych mechanizmów transportu MCP
  - **Transport Azure Event Grid**: Kompleksowa, bezserwerowa implementacja transportu sterowanego zdarzeniami
    - Przykłady w językach C#, TypeScript i Python z integracją Azure Functions
    - Wzorce architektury sterowanej zdarzeniami dla skalowalnych rozwiązań MCP
    - Odbiorniki webhooków i obsługa komunikatów oparta na wypychaniu
  - **Transport Azure Event Hubs**: Implementacja transportu strumieniowego o wysokiej przepustowości
    - Możliwości strumieniowania w czasie rzeczywistym na potrzeby scenariuszy wymagających niskich opóźnień
    - Strategie partycjonowania i zarządzanie punktami kontrolnymi
    - Grupowanie komunikatów i optymalizacja wydajności
  - **Wzorce integracji korporacyjnej**: Przykłady architektury gotowe do użycia produkcyjnego
    - Rozproszone przetwarzanie MCP w wielu instancjach Azure Functions
    - Hybrydowe architektury transportowe łączące różne typy transportu
    - Trwałość komunikatów, niezawodność i strategie obsługi błędów
  - **Zabezpieczenia i monitorowanie**: Integracja z Azure Key Vault i wzorce obserwowalności
    - Uwierzytelnianie z użyciem tożsamości zarządzanej i dostęp zgodny z zasadą najmniejszych uprawnień
    - Telemetria Application Insights i monitorowanie wydajności
    - Wyłączniki obwodu i wzorce odporności na błędy
  - **Struktury testowe**: Kompleksowe strategie testowania niestandardowych transportów
    - Testy jednostkowe z użyciem atrap i struktur mockujących
    - Testy integracyjne z użyciem Azure Test Containers
    - Testy wydajnościowe i obciążeniowe

#### Inżynieria kontekstu (05-AdvancedTopics/mcp-contextengineering/) — rozwijająca się dziedzina sztucznej inteligencji
- **README.md**: Kompleksowe omówienie inżynierii kontekstu jako rozwijającej się dziedziny
  - **Podstawowe zasady**: Pełne udostępnianie kontekstu, świadomość decyzji o działaniu i zarządzanie oknem kontekstu
  - **Zgodność z protokołem MCP**: Sposób, w jaki projekt MCP odpowiada na wyzwania inżynierii kontekstu
    - Ograniczenia okna kontekstu i strategie stopniowego ładowania
    - Określanie istotności i dynamiczne pobieranie kontekstu
    - Obsługa kontekstu multimodalnego i zagadnienia bezpieczeństwa
  - **Podejścia implementacyjne**: Architektury jednowątkowe a architektury wieloagentowe
    - Techniki dzielenia kontekstu na fragmenty i ustalania priorytetów
    - Strategie stopniowego ładowania i kompresji kontekstu
    - Warstwowe podejścia do kontekstu i optymalizacja pobierania
  - **Struktura pomiarów**: Nowe wskaźniki oceny skuteczności kontekstu
    - Wydajność danych wejściowych, efektywność, jakość i komfort użytkownika
    - Eksperymentalne podejścia do optymalizacji kontekstu
    - Analiza awarii i metody doskonalenia

#### Aktualizacje nawigacji w programie nauczania (README.md)
- **Ulepszona struktura modułów**: Zaktualizowano tabelę programu nauczania, dodając nowe zaawansowane zagadnienia
  - Dodano zagadnienie inżynierii kontekstu (5.14) i niestandardowych transportów (5.15) wpisy
  - Ujednolicone formatowanie i odnośniki nawigacyjne we wszystkich modułach
  - Zaktualizowano opisy, aby odzwierciedlały aktualny zakres treści

### Ulepszenia struktury katalogów
- **Ujednolicenie nazewnictwa**: Zmieniono nazwę „mcp transport” na „mcp-transport”, aby zachować spójność z innymi folderami zaawansowanych zagadnień
- **Organizacja treści**: Nazwy wszystkich folderów 05-AdvancedTopics są teraz zgodne z jednolitym wzorcem (mcp-[topic])

### Ulepszenia jakości dokumentacji
- **Zgodność ze specyfikacją MCP**: We wszystkich nowych treściach odwołano się do aktualnej specyfikacji MCP 2025-06-18
- **Przykłady w wielu językach**: Kompleksowe przykłady kodu w językach C#, TypeScript i Python
- **Nacisk na środowiska korporacyjne**: W całym materiale przedstawiono wzorce gotowe do użycia produkcyjnego i integrację z chmurą Azure
- **Dokumentacja wizualna**: Diagramy Mermaid do wizualizacji architektury i przepływów

## 18 sierpnia 2025 r.

### Kompleksowa aktualizacja dokumentacji — standardy MCP 2025-06-18

#### Najlepsze praktyki dotyczące bezpieczeństwa MCP (02-Security/) — kompleksowa modernizacja
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Całkowicie przepisano dokument, dostosowując go do specyfikacji MCP 2025-06-18
  - **Wymagania obowiązkowe**: Dodano wyraźne wymagania MUST/MUST NOT z oficjalnej specyfikacji wraz z czytelnymi oznaczeniami wizualnymi
  - **12 podstawowych praktyk bezpieczeństwa**: Listę 15 pozycji przekształcono w kompleksowy podział na domeny bezpieczeństwa
    - Bezpieczeństwo tokenów i uwierzytelnianie z integracją z zewnętrznym dostawcą tożsamości
    - Zarządzanie sesjami i bezpieczeństwo transportu z wymaganiami kryptograficznymi
    - Ochrona przed zagrożeniami specyficznymi dla AI z integracją Microsoft Prompt Shields
    - Kontrola dostępu i uprawnienia zgodne z zasadą najmniejszych uprawnień
    - Bezpieczeństwo treści i monitorowanie z integracją Azure Content Safety
    - Bezpieczeństwo łańcucha dostaw z kompleksową weryfikacją komponentów
    - Bezpieczeństwo OAuth i zapobieganie atakom typu confused deputy z implementacją PKCE
    - Reagowanie na incydenty i odzyskiwanie zautomatyzowanych możliwości
    - Zgodność i zarządzanie zgodne z wymogami regulacyjnymi
    - Zaawansowane mechanizmy kontroli bezpieczeństwa z architekturą zero trust
    - Integracja z ekosystemem zabezpieczeń Microsoft przy użyciu kompleksowych rozwiązań
    - Ciągły rozwój zabezpieczeń dzięki adaptacyjnym praktykom
  - **Rozwiązania zabezpieczeń Microsoft**: Ulepszone wskazówki dotyczące integracji z Prompt Shields, Azure Content Safety, Entra ID i GitHub Advanced Security
  - **Zasoby implementacyjne**: Kompleksowe odnośniki do zasobów pogrupowane według oficjalnej dokumentacji MCP, rozwiązań zabezpieczeń Microsoft, standardów bezpieczeństwa i przewodników implementacji

#### Zaawansowane mechanizmy kontroli bezpieczeństwa (02-Security/) — implementacja w środowisku korporacyjnym
- **MCP-SECURITY-CONTROLS-2025.md**: Całkowicie przebudowano dokument, dodając korporacyjne ramy bezpieczeństwa
  - **9 kompleksowych domen bezpieczeństwa**: Rozszerzono podstawowe mechanizmy kontroli do szczegółowych ram korporacyjnych
    - Zaawansowane uwierzytelnianie i autoryzacja z integracją Microsoft Entra ID
    - Bezpieczeństwo tokenów i mechanizmy zapobiegające przekazywaniu tokenów wraz z kompleksową walidacją
    - Mechanizmy ochrony sesji zapobiegające jej przejęciu
    - Mechanizmy ochrony specyficzne dla AI, zapobiegające wstrzykiwaniu promptów i zatruwaniu narzędzi
    - Zapobieganie atakom typu confused deputy z zabezpieczeniami serwera proxy OAuth
    - Bezpieczeństwo wykonywania narzędzi dzięki izolacji i środowiskom piaskownicy
    - Mechanizmy bezpieczeństwa łańcucha dostaw z weryfikacją zależności
    - Mechanizmy monitorowania i wykrywania z integracją SIEM
    - Reagowanie na incydenty i odzyskiwanie zautomatyzowanych możliwości
  - **Przykłady implementacji**: Dodano szczegółowe bloki konfiguracji YAML i przykłady kodu
  - **Integracja z rozwiązaniami Microsoft**: Kompleksowe omówienie usług zabezpieczeń Azure, GitHub Advanced Security i korporacyjnego zarządzania tożsamością

#### Bezpieczeństwo w zaawansowanych zagadnieniach (05-AdvancedTopics/mcp-security/) — implementacja gotowa do użycia produkcyjnego
- **README.md**: Całkowicie przepisano dokument z myślą o implementacji zabezpieczeń w środowisku korporacyjnym
  - **Zgodność z aktualną specyfikacją**: Zaktualizowano dokument do specyfikacji MCP 2025-06-18, uwzględniając obowiązkowe wymagania bezpieczeństwa
  - **Ulepszone uwierzytelnianie**: Integracja z Microsoft Entra ID wraz z kompleksowymi przykładami dla .NET i Java Spring Security
  - **Integracja zabezpieczeń AI**: Implementacja Microsoft Prompt Shields i Azure Content Safety ze szczegółowymi przykładami w Pythonie
  - **Zaawansowane ograniczanie zagrożeń**: Kompleksowe przykłady implementacji dotyczące
    - zapobiegania atakom typu confused deputy przy użyciu PKCE i weryfikacji zgody użytkownika
    - zapobiegania przekazywaniu tokenów przez weryfikację odbiorców i bezpieczne zarządzanie tokenami
    - zapobiegania przejęciu sesji za pomocą wiązania kryptograficznego i analizy behawioralnej
  - **Integracja zabezpieczeń w środowisku korporacyjnym**: Monitorowanie za pomocą Azure Application Insights, potoki wykrywania zagrożeń i bezpieczeństwo łańcucha dostaw
  - **Lista kontrolna implementacji**: Czytelne rozróżnienie obowiązkowych i zalecanych mechanizmów kontroli bezpieczeństwa oraz korzyści ekosystemu zabezpieczeń Microsoft

### Jakość dokumentacji i zgodność ze standardami
- **Odniesienia do specyfikacji**: Zaktualizowano wszystkie odniesienia do aktualnej specyfikacji MCP 2025-06-18
- **Ekosystem zabezpieczeń Microsoft**: Rozszerzono wskazówki dotyczące integracji w całej dokumentacji zabezpieczeń
- **Praktyczna implementacja**: Dodano szczegółowe przykłady kodu w językach .NET, Java i Python wraz ze wzorcami korporacyjnymi
- **Organizacja zasobów**: Kompleksowe kategoryzowanie oficjalnej dokumentacji, standardów bezpieczeństwa i przewodników implementacji
- **Oznaczenia wizualne**: Wyraźne rozróżnienie wymagań obowiązkowych i zalecanych praktyk


#### Podstawowe pojęcia (01-CoreConcepts/) — kompleksowa modernizacja
- **Aktualizacja wersji protokołu**: Zaktualizowano odniesienie do aktualnej specyfikacji MCP 2025-06-18 z wersjonowaniem opartym na dacie (format RRRR-MM-DD)
- **Doprecyzowanie architektury**: Ulepszono opisy hostów, klientów i serwerów, aby odzwierciedlały aktualne wzorce architektury MCP
  - Hosty zdefiniowano teraz jednoznacznie jako aplikacje AI koordynujące wiele połączeń klientów MCP
  - Klientów opisano jako łączniki protokołu utrzymujące relacje jeden do jednego z serwerami
  - Rozszerzono opis serwerów o scenariusze wdrożeń lokalnych i zdalnych
- **Przebudowa elementów podstawowych**: Całkowicie przebudowano podstawowe elementy serwera i klienta
  - Elementy podstawowe serwera: zasoby (źródła danych), prompty (szablony), narzędzia (funkcje wykonywalne) ze szczegółowymi objaśnieniami i przykładami
  - Elementy podstawowe klienta: próbkowanie (uzupełnienia LLM), pozyskiwanie danych (dane wejściowe użytkownika), rejestrowanie (debugowanie/monitorowanie)
  - Zaktualizowano opisy, uwzględniając obecne wzorce wykrywania (`*/list`), pobierania (`*/get`)i wykonywania (`*/call`) metod
- **Architektura protokołu**: Wprowadzono dwuwarstwowy model architektury
  - Warstwa danych: podstawa JSON-RPC 2.0 z zarządzaniem cyklem życia i elementami podstawowymi
  - Warstwa transportowa: STDIO (lokalny) i Streamable HTTP z SSE (zdalny) mechanizmy transportowe
- **Struktura zabezpieczeń**: Kompleksowe zasady bezpieczeństwa, obejmujące wyraźną zgodę użytkownika, ochronę prywatności danych, bezpieczeństwo wykonywania narzędzi i bezpieczeństwo warstwy transportowej
- **Wzorce komunikacji**: Zaktualizowano komunikaty protokołu, aby przedstawiały przepływy inicjowania, wykrywania, wykonywania i powiadamiania
- **Przykłady kodu**: Odświeżono przykłady w wielu językach (.NET, Java, Python, JavaScript) aby odzwierciedlały aktualne wzorce zestawów SDK MCP

#### Bezpieczeństwo (02-Security/) — kompleksowa przebudowa zabezpieczeń  
- **Zgodność ze standardami**: Pełna zgodność z wymaganiami bezpieczeństwa specyfikacji MCP 2025-06-18
- **Ewolucja uwierzytelniania**: Udokumentowano przejście od niestandardowych serwerów OAuth do delegowania zadań zewnętrznym dostawcom tożsamości (Microsoft Entra ID)
- **Analiza zagrożeń specyficznych dla AI**: Rozszerzono omówienie nowoczesnych wektorów ataków na AI
  - Szczegółowe scenariusze ataków polegających na wstrzykiwaniu promptów wraz z przykładami z rzeczywistego świata
  - Mechanizmy zatruwania narzędzi i wzorce ataków typu „rug pull”
  - Zatruwanie okna kontekstu i ataki powodujące dezorientację modelu
- **Rozwiązania zabezpieczeń AI firmy Microsoft**: Kompleksowe omówienie ekosystemu zabezpieczeń Microsoft
  - AI Prompt Shields z zaawansowanymi technikami wykrywania, wyróżniania i stosowania separatorów
  - Wzorce integracji Azure Content Safety
  - GitHub Advanced Security do ochrony łańcucha dostaw
- **Zaawansowane ograniczanie zagrożeń**: Szczegółowe mechanizmy kontroli bezpieczeństwa dotyczące
  - przejmowania sesji, wraz ze scenariuszami ataków specyficznych dla MCP i wymaganiami kryptograficznymi dotyczącymi identyfikatorów sesji
  - problemów confused deputy w scenariuszach proxy MCP, z uwzględnieniem wymogu wyraźnej zgody
  - luk związanych z przekazywaniem tokenów, z obowiązkowymi mechanizmami walidacji
- **Bezpieczeństwo łańcucha dostaw**: Rozszerzono omówienie łańcucha dostaw AI, obejmując modele podstawowe, usługi osadzania, dostawców kontekstu i interfejsy API firm trzecich
- **Podstawowe zabezpieczenia**: Ulepszono integrację ze wzorcami zabezpieczeń korporacyjnych, w tym architekturą zero trust i ekosystemem zabezpieczeń Microsoft
- **Organizacja zasobów**: Kompleksowe odnośniki do zasobów pogrupowane według typu (Oficjalna dokumentacja, standardy, badania, rozwiązania Microsoft, przewodniki implementacji)

### Ulepszenia jakości dokumentacji
- **Uporządkowane cele nauczania**: Ulepszono cele nauczania, formułując konkretne i możliwe do zrealizowania efekty 
- **Odsyłacze między sekcjami**: Dodano odnośniki między powiązanymi zagadnieniami dotyczącymi bezpieczeństwa i podstawowych pojęć
- **Aktualne informacje**: Zaktualizowano wszystkie daty i odnośniki do specyfikacji, aby odpowiadały aktualnym standardom
- **Wskazówki dotyczące implementacji**: W obu sekcjach dodano konkretne, możliwe do zastosowania wytyczne dotyczące implementacji

## 16 lipca 2025 r.

### Ulepszenia pliku README i nawigacji
- Całkowicie przeprojektowano nawigację po programie nauczania w pliku README.md
- Zastąpiono `<details>` znaczniki bardziej przystępnym układem opartym na tabeli
- Utworzono alternatywne układy w nowym folderze „alternative_layouts”
- Dodano przykłady nawigacji w formie kart, zakładek i akordeonu
- Zaktualizowano sekcję struktury repozytorium, uwzględniając wszystkie najnowsze pliki
- Ulepszono sekcję „Jak korzystać z tego programu nauczania”, dodając czytelne zalecenia
- Zaktualizowano odnośniki do specyfikacji MCP, aby prowadziły do poprawnych adresów URL
- Dodano sekcję poświęconą inżynierii kontekstu (5.14) do struktury programu nauczania

### Aktualizacje przewodnika do nauki
- Całkowicie zaktualizowano przewodnik do nauki, dostosowując go do bieżącej struktury repozytorium
- Dodano nowe sekcje dotyczące klientów i narzędzi MCP oraz popularnych serwerów MCP
- Zaktualizowano wizualną mapę programu nauczania, aby dokładnie odzwierciedlała wszystkie tematy
- Rozszerzono opisy zaawansowanych zagadnień, obejmując wszystkie obszary specjalistyczne
- Zaktualizowano sekcję studiów przypadku, aby odzwierciedlała rzeczywiste przykłady
- Dodano ten kompleksowy dziennik zmian

### Wkład społeczności (06-CommunityContributions/)
- Dodano szczegółowe informacje o serwerach MCP do generowania obrazów
- Dodano kompleksową sekcję dotyczącą korzystania z Claude w VSCode
- Dodano instrukcje konfiguracji i obsługi klienta terminalowego Cline
- Zaktualizowano sekcję klientów MCP, uwzględniając wszystkie popularne opcje
- Ulepszono przykłady kontrybucji, dodając dokładniejsze próbki kodu

### Zaawansowane zagadnienia (05-AdvancedTopics/)
- Uporządkowano wszystkie foldery zagadnień specjalistycznych, stosując spójne nazewnictwo
- Dodano materiały i przykłady dotyczące inżynierii kontekstu
- Dodano dokumentację integracji agentów Foundry
- Rozszerzono dokumentację integracji zabezpieczeń Entra ID

## 11 czerwca 2025 r.

### Utworzenie początkowe
- Wydano pierwszą wersję programu nauczania MCP for Beginners
- Utworzono podstawową strukturę wszystkich 10 głównych sekcji
- Dodano wizualną mapę programu nauczania ułatwiającą nawigację
- Dodano początkowe przykładowe projekty w wielu językach programowania

### Pierwsze kroki (03-GettingStarted/)
- Utworzono przykłady pierwszej implementacji serwera
- Dodano wskazówki dotyczące tworzenia klienta
- Uwzględniono instrukcje integracji z klientem LLM
- Dodano dokumentację integracji z VS Code
- Zaimplementowano zdarzenia wysyłane przez serwer (SSE) serwera

### Podstawowe pojęcia (01-CoreConcepts/)
- Dodano szczegółowe wyjaśnienie architektury klient-serwer
- Utworzono dokumentację kluczowych komponentów protokołu
- Udokumentowano wzorce komunikatów w MCP

## 23 maja 2025

### Struktura repozytorium
- Zainicjowano repozytorium z podstawową strukturą folderów
- Utworzono pliki README dla każdej głównej sekcji
- Skonfigurowano infrastrukturę tłumaczeń
- Dodano pliki graficzne i diagramy

### Dokumentacja
- Utworzono początkowy plik README.md z omówieniem programu nauczania
- Dodano CODE_OF_CONDUCT.md i SECURITY.md
- Skonfigurowano plik SUPPORT.md z instrukcjami uzyskiwania pomocy
- Utworzono wstępną strukturę przewodnika do nauki

## 15 kwietnia 2025

### Planowanie i struktura
- Wstępne planowanie programu nauczania MCP for Beginners
- Określono cele nauczania i grupę docelową
- Zarysowano strukturę programu nauczania obejmującą 10 sekcji
- Opracowano koncepcyjne ramy przykładów i studiów przypadku
- Utworzono początkowe przykłady prototypowe ilustrujące kluczowe pojęcia

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
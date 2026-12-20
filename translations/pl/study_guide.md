# Przewodnik po MCP dla początkujących

Przejdź przez pięć etapów: od zrozumienia MCP po tworzenie, zabezpieczanie i stosowanie
własnej integracji. Zacznij od [głównego pliku README](./README.md), skorzystaj z mapy
poniżej, aby zaplanować naukę, i miej pod ręką
[glosariusz](./00-Introduction/glossary.md) na wypadek nieznanych terminów.

Ta lekcja dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specyfikację oraz odnośniki do programu nauczania sprawdzono
3 grudnia 2026 r. Docelowa wersja dla lekcji nie gwarantuje, że każdy
zewnętrzny host lub usługa ją obsługuje; zapoznaj się z informacjami o zgodności w danej lekcji.

## Wybierz swoją ścieżkę

- **Jeśli dopiero poznajesz MCP:** Zacznij od [Zrozum](#stage-1-understand), a następnie ukończ
  [Twórz](#stage-2-build), [Zabezpieczaj](#stage-3-secure)i
  [Stosuj](#stage-4-apply) przed wyborem tematu [Pogłębiaj wiedzę](#stage-5-go-further) .
- **Opcjonalna szybka ścieżka:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Szacunkowo 180–345 minut (około 3–6 godzin), bez konfiguracji.** Ta ścieżka
  pomija lekcje z etapu Twórz; wróć do nich z [Etapu 2](#stage-2-build) zanim
  zaczniesz polegać na klientach LLM, integracjach z hostem lub zdalnych transportach.
- **Masz już utworzony serwer lokalny:** Sprawdź punkty kontrolne etapów Zrozum i Twórz,
  a następnie przejdź do etapu Zabezpieczaj. Wybierz jeden język, nie wszystkie implementacje.
- **Poznajesz temat bez dostępu do chmury:** Przejdź przez etap Zrozum oraz lokalne ćwiczenia z
  serwerem/i klientem w etapie Twórz. Ćwiczenia dotyczące dostawcy modelu, dostawcy tożsamości i
  wdrażania mają osobne wymagania wstępne; nie konfiguruj usług
  wyłącznie po to, by zapoznać się z programem.

## Zanim zaczniesz

Do etapu Zrozum nie jest potrzebna znajomość MCP ani konto w chmurze. W etapie Twórz przyda się umiejętność
edytowania pliku i uruchamiania polecenia w terminalu w jednym z obsługiwanych języków.
Skorzystaj z instrukcji [Pierwsze kroki](./03-GettingStarted/README.md) aby przygotować środowisko
uruchomieniowe, menedżer pakietów i edytor dla danego języka. Każdy plik README z przykładami zawiera własne
zależności i polecenia.

Host [host](./00-Introduction/glossary.md#host) zarządza dostępem do modelu i uprawnieniami;
jego [klienci](./00-Introduction/glossary.md#client) komunikują się z
[serwerami](./00-Introduction/glossary.md#server). Model może zaproponować
[wywołanie narzędzia](./00-Introduction/glossary.md#tool) , ale nie jest klientem MCP.
Zacznij od lokalnego kalkulatora, zanim połączysz się z prawdziwymi danymi lub narzędziami umożliwiającymi zapis.

**Poziomy opisują umiejętności wymagane na wejściu:** Poziom początkujący oznacza brak wcześniejszej pracy z MCP;
średniozaawansowany oznacza umiejętność tworzenia i sprawdzania lokalnego narzędzia; zaawansowany oznacza, że potrafisz
je również testować i wyjaśnić granice jego autoryzacji.

**Podane czasy to szacunki pomocne w planowaniu, a nie zmierzone czasy ukończenia.** Przeznacz
20–40 minut na lekturę dotyczącą koncepcji lub studium przypadku, 45–90 minut na typową
lekcję praktyczną i 60–120 minut na zaawansowaną integrację. Wyjątki
podano poniżej. Czasy nie obejmują instalacji środowiska uruchomieniowego, pobierania plików, konfiguracji chmury
ani rozwiązywania problemów. Indeksy nawigacyjne i alternatywne rozwiązania w innych językach
nie są dodatkowymi lekcjami na czas.

## Ścieżka nauki w pięciu etapach

| Etap | Cel | Gotowość do przejścia dalej, gdy potrafisz... |
| --- | --- | --- |
| [1. Zrozum](#stage-1-understand) | Wyjaśnić protokół i jego granice | Rozróżniać hosta, klienta, serwer, narzędzie, zasób i prompt. |
| [2. Twórz](#stage-2-build) | Uruchamiać i sprawdzać lokalny serwer oraz klienta | Wywołać narzędzie, sprawdzić jego argumenty i wynik oraz wyjaśnić transport. |
| [3. Zabezpieczaj](#stage-3-secure) | Chronić dostęp przed udostępnieniem integracji | Rozróżniać uwierzytelnianie od autoryzacji i odrzucić nieautoryzowaną operację. |
| [4. Stosuj](#stage-4-apply) | Testować i używać integracji w rzeczywistym scenariuszu | Zademonstrować poprawnie zaliczony test, wyjaśnić błąd i uzasadnić mechanizmy kontroli wdrożenia. |
| [5. Pogłębiaj wiedzę](#stage-5-go-further) | Wybrać specjalizację lub wnieść swój wkład | Ukończyć wybraną ścieżkę i udokumentować jej założenia oraz ograniczenia. |

Każda lekcja ma przypisany jeden **etap główny** poniżej. Numery folderów pozostają niezmienne:
kolejność nauki nie odpowiada po prostu kolejności katalogów. Pomocnicze przykłady i pliki README z rozwiązaniami
należą do tego samego etapu co lekcja nadrzędna. Z materiałów referencyjnych i
glosariusza można korzystać na każdym etapie.

## Etap 1: Zrozum

**Wymagania wstępne:** Brak doświadczenia z MCP. **Poziom:** Początkujący.
Czytaj w tej kolejności; traktuj glosariusz jako materiał pomocniczy, a nie tekst do zapamiętania.

| Kolejność | Lekcja | Szacowany czas |
| --- | --- | --- |
| 1 | [00 Wprowadzenie](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Podstawowe pojęcia](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specyfikacja z 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Punkt kontrolny:** Opisz, jak host używa klienta do wywołania serwera, i podaj
po jednym przykładzie [zasobu](./00-Introduction/glossary.md#resource),
[promptu](./00-Introduction/glossary.md#prompt)i narzędzia. Wyjaśnij, dlaczego opis narzędzia
nie daje uprawnień do jego uruchomienia. Następnie przejdź do etapu Twórz.

## Etap 2: Twórz

**Wymagania wstępne:** Zaliczenie punktu kontrolnego etapu Zrozum oraz skonfigurowane środowisko programistyczne.
**Poziom:** Początkujący. Zacznij od
[konfiguracji środowiska](./03-GettingStarted/README.md), a następnie postępuj zgodnie z główną kolejnością.
Klient LLM wymaga konfiguracji dostawcy opisanej w tej lekcji;
nie umieszczaj poświadczeń w plikach źródłowych.

| Kolejność | Lekcja | Szacowany czas |
| --- | --- | --- |
| 1 | [03.01 Twój pierwszy serwer](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klient](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Klient z LLM](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integracja z VS Code](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 Transport stdio](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Opcjonalnie | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Opcjonalnie | [03.12 Konfiguracja hostów MCP](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Opcjonalnie – wymagana chmura | [03.16 Czym jest Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, płatne zasoby) | 30–45 min |

W przypadku lekcji 03.02 [kompletne przykłady klienta](./03-GettingStarted/02-client/complete_examples.md)
są opcjonalnym materiałem pomocniczym, a nie kolejnym etapem podstawowej ścieżki.

Opcjonalne lekcje to ćwiczenia z alternatywnymi narzędziami/hosta, a nie wymagania wstępne
dla wszystkich późniejszych lekcji. Uwzględnij wymagania dotyczące edytora i konta podane w tych lekcjach.
Jeśli nie masz konta u dostawcy modelu, najpierw wykonaj ćwiczenia z lokalnym serwerem/i klientem
oraz transportem, a do ćwiczenia z LLM wróć później.

W przypadku Inspectora użyj poprawionej wersji 2.18.0 i wybierz nowoczesny protokół.
Jeśli w rejestrze nie ma tej wersji,
[przewodnik Inspectora](./03-GettingStarted/13-mcp-inspector/README.md) zawiera odnośnik do
alternatywnego interfejsu CLI zbudowanego ze źródeł. Nie używaj podatnej wersji 2.17.0.

**Punkt kontrolny:** Wykonaj wywołanie kalkulatora za pomocą klienta, sprawdź wynik
i wyjaśnij różnicę między [stdio](./00-Introduction/glossary.md#stdio) a
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Jeśli chcesz, już teraz przećwicz lokalne kontrole z lekcji [03.08 Testowanie](./03-GettingStarted/08-testing/README.md)
— jej etapem głównym jest Stosuj. Przykłady bez uwierzytelniania uruchamiaj lokalnie,
a następnie przejdź do etapu Zabezpieczaj, zanim użyjesz wrażliwych danych lub udostępnisz serwer.

## Etap 3: Zabezpieczaj

**Wymagania wstępne:** Zaliczenie punktu kontrolnego etapu Twórz. **Poziom:** Średniozaawansowany w przypadku ćwiczeń praktycznych;
omówienie zabezpieczeń jest przystępne dla początkujących. Poniżej podano
poziomy poszczególnych materiałów pomocniczych.
Przeczytaj omówienie, zanim dodasz poświadczenia do aplikacji.

| Kolejność | Lekcja | Szacowany czas |
| --- | --- | --- |
| 1 | [02 Omówienie zabezpieczeń](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Proste uwierzytelnianie](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Autoryzacja OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Ćwiczenie z Entra wymaga konfiguracji aplikacji/w dzierżawie opisanej w pliku
README. Jeśli nie masz odpowiedniego dostępu, zapoznaj się z projektem bez konfigurowania zasobów.
Podstawowe uwierzytelnianie ani samodzielna demonstracja
[JWT](./00-Introduction/glossary.md#json-web-token-jwt) nie zastępuje
przepływu autoryzacji MCP HTTP.

W razie potrzeby skorzystaj z poniższych materiałów pomocniczych; wszystkie należą do etapu Zabezpieczaj. Listy kontrolne dla przedsiębiorstw
to opcjonalne materiały referencyjne, a nie wymagania wstępne do uruchomienia pierwszego serwera lokalnego.

| Lektura lub ćwiczenie | Poziom | Szacowany czas |
| --- | --- | --- |
| [Najlepsze praktyki w zakresie bezpieczeństwa](./02-Security/mcp-security-best-practices.md) | Średniozaawansowany do zaawansowanego | 30 min |
| [Mechanizmy kontroli bezpieczeństwa](./02-Security/mcp-security-controls.md) | Zaawansowany | 40 min |
| [Skrócone zestawienie najlepszych praktyk](./02-Security/mcp-best-practices.md) | Średniozaawansowany | 30 min |
| [Podstawowe zagadnienia Azure Content Safety](./02-Security/azure-content-safety.md) | Początkujący do średniozaawansowanego | 20 min |
| [Implementacja Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (materiał referencyjny dotyczący projektu) | Średniozaawansowany | 20 min |
| [Porównanie CIMD i starszego DCR](./02-Security/samples/cimd-dcr-auth/README.md) | Zaawansowany | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) opisuje
metadane klienta; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
to wycofana alternatywa dla rejestracji.

**Punkt kontrolny:** Wyjaśnij różnicę między [uwierzytelnianiem](./00-Introduction/glossary.md#authentication)
a [autoryzacją](./00-Introduction/glossary.md#authorization), określ,
dla której usługi przeznaczony jest token dostępu, i zademonstruj odrzucenie
nieautoryzowanego żądania w lokalnym ćwiczeniu. Lekcje OAuth i Entra są
umieszczone tutaj, mimo że znajdują się w module 05. Wróć do nich przed lekcją
dotyczącą wdrażania oraz integracją z etapu Pogłębiaj wiedzę, która zależy od tożsamości.

## Etap 4: Stosuj

**Wymagania wstępne:** Zaliczenie punktu kontrolnego etapu Zabezpieczaj. **Poziom:** Średniozaawansowany.
Wróć do modułu 03, aby poznać testowanie i wdrażanie, a następnie zastosuj te umiejętności w
module 04, zapoznaj się z niezawodnością w module 08 i wybierz studium przypadku z modułu 09.
Wdrażanie wymaga spełnienia wymagań wstępnych dotyczących danej platformy, wskazanych w lekcji, i może
wiązać się z kosztami; projekt wdrożenia nie dowodzi, że środowisko jest gotowe.

| Kolejność | Lekcja | Szacowany czas |
| --- | --- | --- |
| 1 | [03.08 Testowanie](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Wdrażanie](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Implementacja praktyczna](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginacja](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Ćwiczenie opcjonalne | [04 Buforowanie](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Najlepsze praktyki](./08-BestPractices/README.md) | 20–40 min |
| Ćwiczenie opcjonalne | [08 Sidecary zwiększające niezawodność](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Ćwiczenie opcjonalne | [08 Projektowanie narzędzi](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Omówienie studiów przypadków](./09-CaseStudy/README.md) | 20–40 min |

Wybierz studium przypadku po podstawowych ćwiczeniach. To alternatywne propozycje, a nie
wymóg wdrożenia każdej wymienionej usługi:

| Studium przypadku | Szacowany czas |
| --- | --- |
| [Agenci podróży](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps i YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Pobieranie dokumentacji, plany nauki i integracja z edytorem](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Publikowanie w mediach społecznościowych](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Punkt kontrolny:** Uruchom kontrole dla wybranego przykładu, wyjaśnij jedną oczekiwaną
niepowodzenie oraz określ wymagania dotyczące usług zewnętrznych i uprawnień.
Przed udostępnieniem wróć do sekcji Bezpieczeństwo i ponownie przeprowadź testy po zmianach
konfiguracji. Przejdź do jednej ze ścieżek „Idź dalej”; nie musisz realizować wszystkich.

## Etap 5: Idź dalej

**Punkt wejścia:** Zastosuj punkt kontrolny oraz wymagania wstępne poniższej ścieżki.
Wybieraj tematy wspierające Twój cel, zamiast czytać wszystkie zaawansowane lekcje
w kolejności w katalogu. Indeks [zaawansowanych tematów](./05-AdvancedTopics/README.md)
i [indeks przykładów](./05-AdvancedTopics/samples/README.md) łączą lektury z
ich implementacjami. OAuth i Entra pozostają w ścieżce Bezpieczeństwo.

### Rozszerz swoją implementację

**Poziom:** Zaawansowany. Za punkt wyjścia wykorzystaj przetestowany serwer lokalny.
Tematy wymagające dostawcy potrzebują poświadczeń i zasobów wymienionych w każdej
lekcji; bezpośrednie generowanie przez dostawcę nie jest przestarzałą funkcją MCP Sampling.
Do ćwiczenia bezpośredniego generowania wybierz obsługiwane wdrożenie zgodne
z interfejsem API Responses i ustawieniami poziomu wnioskowania. Sprawdź wymagania wstępne lekcji i
koszty; testy lokalne nie wymagają konta w chmurze.

| Lekcja | Dodatkowe wymagania wstępne lub zakres | Szacowany czas |
| --- | --- | --- |
| [03.10 Zaawansowane użycie serwera](./03-GettingStarted/10-advanced/README.md) | Narzędzia, zasoby i monity | 60–120 min |
| [03.14 Zapytaj użytkownika lub model (przeniesiono)](./03-GettingStarted/14-sampling/README.md) | Pozostawiono dla starych zakładek; prowadzi do 3.18 (zapytaj użytkownika) oraz 5.6 lub 3.3 (zapytaj model) | 5 min |
| [03.15 Aplikacje MCP](./03-GettingStarted/15-mcp-apps/README.md) | Zgodny host z obsługą aplikacji | 60–120 min |
| [03.16 Czym jest Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (opcjonalnie – wymagana chmura) | Subskrypcja Azure i projekt Foundry z toolboxem (płatne zasoby) | 30–45 min |
| [03.17 Żądania bezstanowe i jawne uchwyty](./03-GettingStarted/17-stateless-core/README.md) | Pierwsze lekcje dotyczące serwera/i klienta; Python, TypeScript lub C# (Porty Java i Rust obejmują tylko podstawową wymianę); bez zależności od chmury | 45–60 min |
| [03.18 Wieloetapowe pobieranie danych od użytkownika](./03-GettingStarted/18-multi-round-trip/README.md) | Żądania bezstanowe; Python, TypeScript lub C#; lokalne dane wejściowe niewrażliwe; tryb URL w Pythonie, wraz z klientem Java zapewniającym zgodność trybu URL | 45–60 min |
| [03.19 Subskrypcje i zdarzenia zmian](./03-GettingStarted/19-subscriptions/README.md) | Żądania bezstanowe i laboratorium buforowania; tylko Python; bez zależności od chmury | 30–45 min |
| [03.20 Przeprowadź migrację peera z listopada i udowodnij, który protokół został użyty](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Żądania bezstanowe; laboratorium Python, z kartami migracji dla Python, TypeScript, C#, Java i Rust; bez zależności od chmury | 60–75 min |
| [05 Integracja z Azure](./05-AdvancedTopics/mcp-integration/README.md) | Konfiguracja Azure do pracy na żywo | 60–120 min |
| [05 Wielomodalność](./05-AdvancedTopics/mcp-multi-modality/README.md) | Obsługa wybranych mediów przez/dostawcę modeli | 60–120 min |
| [05 Dodatek: projektowanie wdrożenia OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (opcjonalnie) | [Lokalna lekcja OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) i [studia przypadków](./09-CaseStudy/README.md) | 60–120 min |
| [05 Jawny kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | Identyfikatory URI zasobów i autoryzacja | 60–120 min |
| [05 Routing](./05-AdvancedTopics/mcp-routing/README.md) | Obsługa żądań i schematy narzędzi | 60–120 min |
| [05 Bezpośrednie wywołanie modelu](./05-AdvancedTopics/mcp-sampling/README.md) | Jawna konfiguracja dostawcy modelu, limity kosztów i zgoda | 60–120 min |
| [05 Skalowanie](./05-AdvancedTopics/mcp-scaling/README.md) | Zastosuj lekcje dotyczące niezawodności i wdrażania | 60–120 min |
| [05 Wzmocnienie zabezpieczeń](./05-AdvancedTopics/mcp-security/README.md) | Najpierw wróć do sekcji Bezpieczeństwo | 60–120 min |
| [05 Przykład narzędzia wyszukiwania w sieci](./05-AdvancedTopics/web-search-mcp/README.md) | Poświadczenia SerpAPI do wyszukiwania na żywo | 60–120 min |
| [05 Przesyłanie strumieniowe w czasie rzeczywistym](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP i anulowanie | 60–120 min |
| [05 Wyszukiwanie w czasie rzeczywistym](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Przepływ pracy wyszukiwania i obsługa wyników | 60–120 min |
| [05 Integracja z agentem Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfiguracja Foundry do integracji na żywo | 60–120 min |
| [05 Inżynieria kontekstu](./05-AdvancedTopics/mcp-contextengineering/README.md) | Jawny kontekst i wyniki narzędzi | 60–120 min |
| [05 Własne transporty](./05-AdvancedTopics/mcp-transport/README.md) | Standardowe transporty i JSON-RPC | 60–120 min |
| [05 Funkcje protokołu](./05-AdvancedTopics/mcp-protocol-features/README.md) | Wykrywanie, metadane i błędy | 60–120 min |
| [05 Adwersarialne wnioskowanie wieloagentowe](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkiestracja agentów i ograniczony dostęp do narzędzi | 60–120 min |
| [05.18 Hostowany agent z Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (opcjonalnie – wymagana chmura) | Lekcja 03.16; subskrypcja Azure, projekt Foundry z toolboxem i wdrożony model (płatne zasoby); tylko Python lub .NET | 60–90 min |
| [05.19 Rozszerzenia beta: Skills, Server Cards i Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (do wyboru) | Funkcje protokołu; tylko Python; lokalne środowisko testowe Events w trybie poll | 45–60 min |
| [05.20 Rozszerzenie Tasks: zwróć zadanie, a nie obietnicę](./05-AdvancedTopics/mcp-tasks/README.md) | Funkcje protokołu; Python lub C#; lokalny magazyn zadań | 60–75 min |
| [05.21 Zasady bramy: autoryzuj żądanie faktycznie przekazywane przez bramę](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Żądania bezstanowe i podstawy OAuth; Python lub TypeScript; lokalny wystawca; opcjonalne zasady APIM nie są stosowane | 75–90 min |
| [05.22 Uwierzytelnianie dla przedsiębiorstw: kto wystawił ten token i dla kogo?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Podstawy OAuth i [lekcja dotycząca bezpieczeństwa](./02-Security/README.md); Python lub TypeScript; tylko lokalni wystawcy, bez dzierżawy Entra ani Okta | 60–90 min |

### Ucz się od społeczności

**Poziom:** Średnio zaawansowany. Przygotuj konkretne pytanie lub niewielką zmianę do omówienia.
Przeczytaj 06, a następnie 07; korzystaj z przewodnika po serwerach jako materiału referencyjnego, a nie jako potwierdzenia
każdej wymienionej integracji.

| Lekcja | Szacowany czas |
| --- | --- |
| [06 Współtworzenie społeczności](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Odkrycie nie oznacza zaufania](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Wnioski z wczesnego wdrażania](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Przewodnik Microsoft po serwerach MCP](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Zbuduj kompletny przepływ pracy

**Poziom:** Średnio zaawansowany. Postępuj zgodnie z
[wymaganiami wstępnymi modułu 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
dotyczącymi Python, Git, edytora i wybranej przeglądarki/oraz ćwiczeń z modelami.
Wykonaj te laboratoria po kolei:

| Laboratorium | Szacowany czas |
| --- | --- |
| [10.1 Poznaj modele i agentów](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Połącz agenta przeglądarki](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Zbuduj serwer pogodowy](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Zautomatyzuj przepływ pracy programistycznej](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Dodaj pobieranie danych z bazy danych

**Poziom:** Zaawansowany. Skorzystaj z
[omówienia laboratorium baz danych i RAG](./11-MCPServerHandsOnLabs/README.md)
aby wybrać ćwiczenia offline lub skonfigurować PostgreSQL/i pracę z Azure.
Poznaj [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
oraz [osadzenia](./00-Introduction/glossary.md#embedding) jako koncepcje aplikacyjne,
a nie dodatkowe prymitywy MCP. Wykonuj laboratoria po kolei; składają się na jedną aplikację.

| Laboratorium | Szacowany czas |
| --- | --- |
| [11.00 Wprowadzenie](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Architektura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Bezpieczeństwo](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Konfiguracja](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Baza danych](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 Serwer MCP](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Narzędzia](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Wyszukiwanie semantyczne](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testowanie](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Wdrażanie](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Do wyboru: dwie rzeczywiste repliki](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Monitorowanie](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Najlepsze praktyki](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Poznaj inny host

**Poziom:** Średnio zaawansowany. Skorzystaj z
[omówienia narzędzi](./12-tooling/README.md) i przed połączeniem serwera sprawdź obsługiwaną przez hosta
wersję protokołu oraz model uprawnień.

| Lekcja | Szacowany czas |
| --- | --- |
| [12.01 MCP w aplikacji GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Punkt kontrolny:** Wyjaśnij, co wnosi wybrana ścieżka, odtwórz jej lokalne
ćwiczenie, jeśli jest dostępne, i odróżnij lokalne środowiska testowe od zachowania
aktywnego dostawcy. Wróć do sekcji Testowanie i Bezpieczeństwo zawsze, gdy zmieniasz transporty,
poświadczenia, dostęp do danych lub skutki uboczne.

## Kontynuuj naukę

Skorzystaj ze [słownika](./00-Introduction/glossary.md) zawierającego definicje,
[oficjalnej dokumentacji MCP](https://modelcontextprotocol.io/) zawierającej informacje o protokole
oraz [organizacji MCP na GitHubie](https://github.com/modelcontextprotocol)
poświęconej rozwojowi zestawów SDK i specyfikacji.

Aby wnieść niewielką poprawkę, postępuj zgodnie z instrukcjami w sekcji
[Współtworzenie społeczności](./06-CommunityContributions/README.md).
Program nauczania zawiera przykłady specyficzne dla języków, ilustracje źródłowe i
automatycznie wygenerowane tłumaczenia; jako punkt wyjścia do zmiany źródła wykorzystaj lekcję w języku angielskim i jej przykładowy
plik README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->
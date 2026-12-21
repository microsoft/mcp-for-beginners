# Protokół kontekstu modelu (MCP) dla początkujących

![MCP dla początkujących](../../translated_images/pl/mcp-beginners.2ce2b317996369ff.webp) 

[![Kontrybutorzy GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Zgłoszenia GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Pull requesty GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Pull requesty mile widziane](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Lista MCP Toplist](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Obserwujący GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Forki GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Gwiazdy GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ten program nauczania typu open source przedstawia podstawy protokołu kontekstu modelu (MCP) za pomocą praktycznych przykładów w różnych językach: .NET (C#), Java, TypeScript, JavaScript, Rust i Python. Jest przeznaczony dla programistów i skupia się na praktycznych technikach tworzenia modułowych, skalowalnych i bezpiecznych przepływów pracy AI — od pierwszego serwera obsługującego żądania po wykrywanie, autoryzację, testowanie, wdrażanie, routing i skalowanie.

## Czego się nauczysz

- Wyjaśniać, czym są hosty, klienci i serwery MCP oraz jakie mają możliwości.
- Wyjaśniać, jak działa bezstanowy model MCP oparty na żądaniach: nie trzeba konfigurować sesji, serwery opisują siebie za pomocą `server/discover`, a każde żądanie zawiera własne metadane.
- Tworzyć i testować serwer MCP oraz łączyć się z klientem.
- Stosować dobre praktyki bezpieczeństwa w aplikacjach MCP.
- Korzystać z MCP w praktycznych projektach i poznawać zaawansowane wzorce.

## Szybki start

Potrzebna będzie podstawowa znajomość programowania, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), oraz [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), który obejmuje npm.

1. Sklonuj repozytorium i otwórz je w VS Code:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Aby pobrać repozytorium bez tłumaczeń, skorzystaj z instrukcji dotyczących sparse-checkout w sekcji [Obsługa wielu języków](#multi-language-support).
2. Zainstaluj i zbuduj [przykładowy serwer TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Uruchom `npm run inspector` zgodnie z opisem w przykładzie. Użyj poprawionej wersji Inspector 2.18.0, wybierz nowoczesny protokół, połącz się i wywołaj `add` za pomocą `1` oraz `2`; wynikiem powinno być `3`. Przewodnik [Inspector](./03-GettingStarted/13-mcp-inspector/README.md) opisuje to narzędzie oraz ostrzeżenie dotyczące bezpieczeństwa w wersji 2.17.0.

   Jeśli pakiet Inspector nie jest dostępny w Twoim rejestrze, skorzystaj z [instrukcji kompilacji ze źródeł](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), a następnie uruchom to polecenie z katalogu przykładu, zastępując `<inspector-cli-path>` ścieżką do skompilowanego pliku CLI:

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Przejdź dalej do [lekcji o pierwszym serwerze](./03-GettingStarted/01-first-server/README.md) i [ścieżki nauki](#your-learning-journey). Aby skorzystać z innego języka, wybierz [przykładowy kalkulator](#basic-mcp-calculator-samples), na przykład [kalkulator w Pythonie](./03-GettingStarted/samples/python/README.md).

## Wersja MCP

Ten program nauczania dotyczy [specyfikacji MCP z 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). W MCP wersje protokołu są oparte na datach; zobacz [wersjonowanie specyfikacji](https://modelcontextprotocol.io/specification/versioning) oraz [Co się zmieniło w MCP](./01-CoreConcepts/mcp-2026-07-28.md) , aby uzyskać szczegóły.

Wersja `2026-07-28` usuwa `initialize` uzgadnianie połączenia i `Mcp-Session-Id` sesję protokołu. Nie trzeba otwierać sesji przed wywołaniem narzędzia: każde żądanie zawiera wersję protokołu i możliwości klienta, a klient może najpierw wywołać `server/discover` , aby sprawdzić, co obsługuje serwer. Aplikacje nadal mogą przechowywać własny stan; MCP po prostu nie wymaga, by protokół go przenosił. Lekcje celowo zachowujące starsze działanie są oznaczone jako starsze.

## Bieżący stan

Na dzień 4 grudnia 2026 r. lekcje i przykłady pierwszej strony w modułach 00–12 są zgodne z MCP `2026-07-28`. Serwery zewnętrzne, hosty i dostawcy wspomniani w lekcjach mogą obsługiwać inne wersje.

- **Automatyczne testy:** Przepływ pracy [sprawdzania przykładów](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([definicji](../../.github/workflows/samples-ci.yml)) zakończył się powodzeniem w 60 zadaniach `main` w zatwierdzeniu `7977ad14`; pominięto jedno zadanie warunkowe. Obejmuje ono Rust, Java, JavaScript i TypeScript, .NET oraz Python. Niektóre zadania korzystają ze wspólnych zestawów testów obejmujących kilka przykładów. Późniejsze zmiany są sprawdzane w ramach własnych pull requestów.
- **Czego testy nie potwierdzają:** Testy uruchamiają kompilacje i testy w trybie offline. Nie uruchamiają każdego fragmentu kodu z lekcji ani nie sprawdzają działających modeli czy dostawców chmurowych, procesów logowania ani narzędzi graficznych. Wymagania wstępne każdej lekcji wskazują czynności wymagające własnych kont lub zasobów.
- **Szczegóły i historia:** Dziennik [zmian](./changelog.md) zawiera zmiany w programie nauczania uporządkowane według dat. Raport [dotyczący usuwania niezgodności](./REMEDIATION_REPORT.md) opisuje zakres weryfikacji i pozostałe braki, a [raport z audytu](./AUDIT_REPORT.md) przedstawia historyczny stan bazowy z 2 grudnia.
- **Tłumaczenia:** Ręcznie aktualizowane są tylko pliki angielskie. Przetłumaczone kopie są generowane automatycznie i mogą nie uwzględniać najnowszych zmian w wersji angielskiej.

## Ścieżka nauki

Przechodź przez kolejne etapy po kolei lub skorzystaj z tabeli programu nauczania, aby wybrać temat.

1. **Poznaj podstawy:** Zacznij od [wprowadzenia](./00-Introduction/README.md) i [podstawowych pojęć](./01-CoreConcepts/README.md).
2. **Twórz:** Utwórz [pierwszy serwer](./03-GettingStarted/01-first-server/README.md), [klienta](./03-GettingStarted/02-client/README.md), a także [klienta LLM](./03-GettingStarted/03-llm-client/README.md). Następnie poznaj [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md)oraz [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Opcjonalnie wypróbuj [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) i inne [hosty MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Zabezpiecz:** Poznaj [zagadnienia bezpieczeństwa](./02-Security/README.md), [prostą autoryzację](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)oraz [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Wykorzystaj wiedzę w praktyce:** Poznaj [testowanie](./03-GettingStarted/08-testing/README.md), [wdrażanie](./03-GettingStarted/09-deployment/README.md), [praktyczne zastosowania](./04-PracticalImplementation/README.md), [najlepsze praktyki](./08-BestPractices/README.md)oraz [studia przypadków](./09-CaseStudy/README.md).
5. **Rozwijaj umiejętności:** Wybierz spośród pozostałych tematów [zaawansowanych](./05-AdvancedTopics/README.md), [współtworzenia przez społeczność](./06-CommunityContributions/README.md), [lekcji o wczesnym wdrażaniu](./07-LessonsfromEarlyAdoption/README.md), [warsztatów](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ćwiczeń z bazami danych](./11-MCPServerHandsOnLabs/README.md)oraz [narzędzi](./12-tooling/README.md). Opcjonalnie poznaj [zaawansowane wykorzystanie serwerów](./03-GettingStarted/10-advanced/README.md), [elicytację MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)oraz [MCP Apps](./03-GettingStarted/15-mcp-apps/README.md).

## Pełny program nauczania

Podane czasy to przybliżone szacunki planistyczne, a nie zmierzone wartości; nie obejmują konfiguracji, pobierania ani udostępniania zasobów chmurowych. Indeksy ułatwiają nawigację i nie oznaczają dodatkowych lekcji z określonym czasem trwania. **Początkujący** zakłada brak doświadczenia z MCP; **średnio zaawansowany** zakłada umiejętność tworzenia lokalnego narzędzia; **zaawansowany** zakłada umiejętność zabezpieczenia i przetestowania takiego narzędzia. Każda lekcja zawiera własne wymagania wstępne.

| Moduł | Temat | Opis | Odnośnik | Poziom | Szacowany czas |
|--------|-------|-------------|------|-------|----------------|
| 00 | Wprowadzenie do MCP | Przegląd protokołu kontekstu modelu i jego znaczenia w potokach AI | [Czytaj więcej](./00-Introduction/README.md) | Początkujący | 20–40 min |
| 0.1 | Słowniczek MCP | Przystępne definicje hostów, klientów, serwerów, wykrywania, autoryzacji i innych podstawowych pojęć | [Słowniczek](./00-Introduction/glossary.md) | Początkujący | Informacje pomocnicze |
| 01 | Wyjaśnienie podstawowych pojęć MCP | Szczegółowe omówienie podstawowych pojęć MCP | [Czytaj więcej](./01-CoreConcepts/README.md) | Początkujący | 20–40 min |
| 1.1 | Co się zmieniło w MCP (2026-07-28) | Bezstanowy protokół, platforma rozszerzeń i wycofywane funkcje w bieżącej specyfikacji | [Przewodnik](./01-CoreConcepts/mcp-2026-07-28.md) | Początkujący | 20–40 min |
| 02 | Bezpieczeństwo w MCP | Zagrożenia bezpieczeństwa i najlepsze praktyki; korporacyjne listy kontrolne są opcjonalne | [Czytaj więcej](./02-Security/README.md) | Początkujący | 20–40 min |
| 2.1 | Autoryzacja CIMD i DCR | Porównanie preferowanej rejestracji CIMD z wycofywanym mechanizmem awaryjnym DCR przy użyciu chronionego serwera MCP | [Przykład](./02-Security/samples/cimd-dcr-auth/README.md) | Zaawansowany | 60–120 min |
| 03 | Pierwsze kroki z MCP | Konfiguracja środowiska, podstawowe serwery/klienci, integracja | [Czytaj więcej](./03-GettingStarted/README.md) | Początkujący | Nawigacja |
| 3.1 | Pierwszy serwer | Utwórz swój pierwszy serwer MCP | [Przewodnik](./03-GettingStarted/01-first-server/README.md) | Początkujący | 45–90 min |
| 3.2 | Pierwszy klient | Opracuj podstawowego klienta MCP | [Przewodnik](./03-GettingStarted/02-client/README.md) | Początkujący | 45–90 min |
| 3.3 | Klient z LLM | Integracja dużych modeli językowych | [Przewodnik](./03-GettingStarted/03-llm-client/README.md) | Początkujący | 45–90 min |
| 3.4 | Integracja z VS Code | Korzystanie z serwerów MCP w VS Code | [Przewodnik](./03-GettingStarted/04-vscode/README.md) | Początkujący | 45–90 min |
| 3.5 | Serwer stdio | Tworzenie serwerów korzystających z transportu stdio | [Przewodnik](./03-GettingStarted/05-stdio-server/README.md) | Początkujący | 45–90 min |
| 3.6 | Strumieniowanie HTTP | Implementacja strumieniowania HTTP w MCP | [Przewodnik](./03-GettingStarted/06-http-streaming/README.md) | Początkujący | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Korzystanie z Microsoft Foundry Toolkit z MCP | [Przewodnik](./03-GettingStarted/07-aitk/README.md) | Początkujący | 45–90 min |
| 3.8 | Testowanie | Testowanie implementacji serwera MCP | [Przewodnik](./03-GettingStarted/08-testing/README.md) | Średnio zaawansowany | 45–90 min |
| 3.9 | Wdrażanie | Wdrażanie serwerów MCP na środowisko produkcyjne | [Przewodnik](./03-GettingStarted/09-deployment/README.md) | Średnio zaawansowany | 60–120 min |
| 3.10 | Zaawansowane wykorzystanie serwerów | Korzystanie z zaawansowanych serwerów w celu użycia zaawansowanych funkcji i ulepszenia architektury | [Przewodnik](./03-GettingStarted/10-advanced/README.md) | Zaawansowany | 60–120 min |
| 3.11 | Prosta autoryzacja | Rozdział pokazujący autoryzację od podstaw oraz RBAC | [Przewodnik](./03-GettingStarted/11-simple-auth/README.md) | Średnio zaawansowany | 60–120 min |
| 3.12 | Hosty MCP | Konfiguracja Claude Desktop, Cursor, Cline i innych hostów MCP | [Przewodnik](./03-GettingStarted/12-mcp-hosts/README.md) | Początkujący | 45–90 min |
| 3.13 | MCP Inspector | Debugowanie i testowanie serwerów MCP za pomocą narzędzia Inspector | [Przewodnik](./03-GettingStarted/13-mcp-inspector/README.md) | Początkujący | 30–45 min |
| 3.14 | Zapytaj użytkownika lub model (przeniesiono) | Pozostawiono dla starych zakładek: pytanie użytkownika w 3.18, pytanie modelu w 5.6 lub 3.3 | [Co dalej](./03-GettingStarted/14-sampling/README.md) | Informacje pomocnicze | 5 min |
| 3.15 | MCP Apps | Tworzenie aplikacji MCP | [Przewodnik](./03-GettingStarted/15-mcp-apps/README.md) | Zaawansowany | 60–120 min |
| 3.16 | Czym jest Foundry Toolbox? | **Opcjonalne — wymagana chmura.** Wyświetlanie narzędzi w zestawie narzędzi Microsoft Foundry za pomocą MCP Inspector i Python; wymagany Azure (płatne zasoby) | [Przewodnik](./03-GettingStarted/16-foundry-toolbox/README.md) | Średnio zaawansowany | 30–45 min |
| 3.17 | Żądania bezstanowe i jawne uchwyty | Odkrywanie, metadane, koszyki powiązane z wywołującym i dwie repliki za routowaniem round-robin; Python, TypeScript, C#, a także porty podstawowej wymiany dla języków Java i Rust | [Przewodnik](./03-GettingStarted/17-stateless-core/README.md) | Średniozaawansowany | 45–60 min |
| 3.18 | Wprowadzanie danych przez użytkownika z wieloma rundami | Elicytacja, jawna zgoda, chroniony stan kontynuacji i bezpieczne ponawianie prób; tryb URL zadaje pytania w przeglądarce bez ujawniania poświadczeń; Python, TypeScript, C#, a także klient zgodny z trybem URL w języku Java | [Przewodnik](./03-GettingStarted/18-multi-round-trip/README.md) | Średniozaawansowany | 45–60 min |
| 3.19 | Subskrypcje i zdarzenia zmian | Nasłuchuj zmian, potwierdzaj ich odbiór, filtruj, ponownie nasłuchuj po przerwaniu strumienia i usuwaj duplikaty ponawianych prób za pomocą klucza operacji; Python | [Przewodnik](./03-GettingStarted/19-subscriptions/README.md) | Średniozaawansowany | 30–45 min |
| 3.20 | Migracja peera z listopada | Sprawdź stare i nowe peery, przełączaj się awaryjnie tylko wtedy, gdy jest to dozwolone, i nigdy w przypadku błędu autoryzacji; udowodnij śladem przewodowym, która wersja została uruchomiona; laboratorium w Pythonie z kartami migracji dla języków Python, TypeScript, C#, Java i Rust | [Przewodnik](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Zaawansowany | 60–75 min |
| 04 | Praktyczna implementacja | SDK, debugowanie, testowanie, wielokrotnego użytku szablony promptów | [Czytaj więcej](./04-PracticalImplementation/README.md) | Średniozaawansowany | 60–120 min |
| 4.1 | Paginacja | Obsługuj duże zbiory wyników za pomocą paginacji opartej na kursorze | [Przewodnik](./04-PracticalImplementation/pagination/README.md) | Średniozaawansowany | 45–90 min |
| 4.2 | Buforowanie | Buforuj katalog bez udostępniania danych dzierżawcy: `ttlMs`, `cacheScope`, prywatne pamięci podręczne dla każdego kontekstu autoryzacji i unieważnianie po zmianie | [Przewodnik](./04-PracticalImplementation/caching/README.md) | Średniozaawansowany | 30–45 min |
| 05 | Zaawansowane zagadnienia MCP | Multimodalna AI, skalowanie, zastosowania w przedsiębiorstwach | [Czytaj więcej](./05-AdvancedTopics/README.md) | Zaawansowany | Nawigacja |
| 5.1 | Integracja z Azure | Integracja MCP z Azure | [Przewodnik](./05-AdvancedTopics/mcp-integration/README.md) | Zaawansowany | 60–120 min |
| 5.2 | Multimodalność | Praca z wieloma modalnościami | [Przewodnik](./05-AdvancedTopics/mcp-multi-modality/README.md) | Zaawansowany | 60–120 min |
| 5.3 | Prezentacja OAuth2 | Implementacja uwierzytelniania OAuth2 | [Przewodnik](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Średniozaawansowany | 60–120 min |
| 5.4 | Jawny kontekst | Używaj argumentów, identyfikatorów URI zasobów i uchwytów generowanych przez serwer; starszy mechanizm Roots jest przestarzały w MCP `2026-07-28` | [Przewodnik](./05-AdvancedTopics/mcp-root-contexts/README.md) | Zaawansowany | 60–120 min |
| 5.5 | Routing | Strategie routingu MCP | [Przewodnik](./05-AdvancedTopics/mcp-routing/README.md) | Zaawansowany | 60–120 min |
| 5.6 | Bezpośrednie wywołanie modelu | Generuj za pomocą dostawcy modelu bezpośrednio, z limitami kosztów i oddzielną zgodą; starszy mechanizm Sampling jest przestarzały w MCP `2026-07-28` | [Przewodnik](./05-AdvancedTopics/mcp-sampling/README.md) | Zaawansowany | 60–120 min |
| 5.7 | Skalowanie | Skalowanie implementacji MCP | [Przewodnik](./05-AdvancedTopics/mcp-scaling/README.md) | Zaawansowany | 60–120 min |
| 5.8 | Bezpieczeństwo | Zaawansowane zagadnienia bezpieczeństwa | [Przewodnik](./05-AdvancedTopics/mcp-security/README.md) | Zaawansowany | 60–120 min |
| 5.9 | Wyszukiwanie w sieci | Implementacja funkcji wyszukiwania w sieci | [Przewodnik](./05-AdvancedTopics/web-search-mcp/README.md) | Zaawansowany | 60–120 min |
| 5.10 | Strumieniowanie w czasie rzeczywistym | Tworzenie funkcji strumieniowania w czasie rzeczywistym | [Przewodnik](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Zaawansowany | 60–120 min |
| 5.11 | Wyszukiwanie w czasie rzeczywistym | Implementacja wyszukiwania w czasie rzeczywistym | [Przewodnik](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Zaawansowany | 60–120 min |
| 5.12 | Uwierzytelnianie Entra ID | Uwierzytelnianie za pomocą Microsoft Entra ID | [Przewodnik](./05-AdvancedTopics/mcp-security-entra/README.md) | Średniozaawansowany | 60–120 min |
| 5.13 | Integracja z Foundry | Integracja z Microsoft Foundry | [Przewodnik](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Zaawansowany | 60–120 min |
| 5.14 | Inżynieria kontekstu | Techniki skutecznej inżynierii kontekstu | [Przewodnik](./05-AdvancedTopics/mcp-contextengineering/README.md) | Zaawansowany | 60–120 min |
| 5.15 | Niestandardowy transport MCP | Implementacje niestandardowego transportu | [Przewodnik](./05-AdvancedTopics/mcp-transport/README.md) | Zaawansowany | 60–120 min |
| 5.16 | Funkcje protokołu | Powiadomienia o postępie, anulowanie, szablony zasobów | [Przewodnik](./05-AdvancedTopics/mcp-protocol-features/README.md) | Zaawansowany | 60–120 min |
| 5.17 | Adwersarialne rozumowanie wieloagentowe | Dwaj agenci przedstawiają przeciwne stanowiska, korzystając ze współdzielonych narzędzi MCP; ocenia ich agent-sędzia | [Przewodnik](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Zaawansowany | 60–120 min |
| 5.18 | Hostowany agent z Foundry Toolbox | **Opcjonalnie – wymagane zasoby w chmurze.** Hostowany agent w Pythonie lub .NET korzystający z zestawu narzędzi Foundry, z kontrolą zatwierdzania po stronie wywołującego, przypinaniem wersji i wyszukiwaniem narzędzi; wymaga Azure (płatne zasoby) | [Przewodnik](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Zaawansowany | 60–90 min |
| 5.19 | Rozszerzenia beta | **Do wyboru.** Porównaj Skills, Server Cards i Events według etapów cyklu życia; uruchom lokalny testowy mechanizm Events w trybie odpytywania | [Przewodnik](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Zaawansowany | 45–60 min |
| 5.20 | Rozszerzenie Tasks | Zwracaj zadanie, a nie obietnicę: włącz je, odpytuj, podaj dane wejściowe, anuluj i wznów po ponownym uruchomieniu (Rozszerzenie beta); Python, C# | [Przewodnik](./05-AdvancedTopics/mcp-tasks/README.md) | Zaawansowany | 60–75 min |
| 5.21 | Zasady bramy | Autoryzuj żądanie, które brama faktycznie przekazuje dalej: sprawdzaj routing i `Mcp-Param-*` nagłówki względem treści, autoryzuj na podstawie tokenu, rozszerzaj zakresy uprawnień, propaguj kontekst śledzenia W3C i bezpiecznie ponawiaj utracone zapisy; Python, TypeScript; opcjonalnie zasady APIM | [Przewodnik](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Zaawansowany | 75–90 min |
| 5.22 | Uwierzytelnianie w przedsiębiorstwie (do wyboru) | Kto wystawił ten token i dla kogo? Porównaj delegowanie użytkownika, poświadczenia klienta (M2M) oraz wymianę Enterprise-Managed Authorization ID-JAG według wystawcy i odbiorcy, wyłącznie z lokalnymi wystawcami; Python, TypeScript | [Przewodnik](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Zaawansowany | 60–90 min |
| 06 | Wkład społeczności | Jak wnosić wkład w ekosystem MCP | [Przewodnik](./06-CommunityContributions/README.md) | Średniozaawansowany | 20–40 min |
| 6.1 | Odkrywanie to nie to samo co zaufanie | Weryfikuj wpis w rejestrze, przypinaj definicje narzędzi i oddzielaj odkrywanie od uprawnień | [Przewodnik](./06-CommunityContributions/discover-vs-trust/README.md) | Średniozaawansowany | 45–60 min |
| 07 | Wnioski z wczesnego wdrażania | Historie wdrożeń z rzeczywistego świata | [Przewodnik](./07-LessonsfromEarlyAdoption/README.md) | Średniozaawansowany | 20–40 min |
| 7.1 | Serwery MCP firmy Microsoft | Poznaj przykłady serwerów MCP firmy Microsoft | [Przewodnik](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Średniozaawansowany | 20–40 min |
| 08 | Najlepsze praktyki MCP | Wydajność, odporność na błędy, niezawodność | [Przewodnik](./08-BestPractices/README.md) | Średniozaawansowany | 20–40 min |
| 8.1 | Komponenty pomocnicze niezawodności | Poznaj wzorce niezawodności | [Przewodnik](./08-BestPractices/reliability-sidecars/README.md) | Średniozaawansowany | 60–120 min |
| 8.2 | Projektowanie narzędzi | Projektuj narzędzia, które model potrafi wybrać, a klient może im zaufać: ustrukturyzowane wyniki, ograniczenia schematów, przypięte definicje | [Przewodnik](./08-BestPractices/tool-design/README.md) | Średniozaawansowany | 60–90 min |
| 09 | Studia przypadków MCP | Przykłady praktycznych implementacji | [Przewodnik](./09-CaseStudy/README.md) | Średniozaawansowany | 20–40 min |
| 9.1 | Studium przypadku MCP dotyczące dokumentacji | Poznaj scenariusz serwera dokumentacji | [Przewodnik](./09-CaseStudy/docs-mcp/README.md) | Średniozaawansowany | 45–90 min |
| 10 | Warsztaty praktyczne | Tworzenie serwera MCP za pomocą Microsoft Foundry Toolkit | [Warsztaty](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Średniozaawansowany | Nawigacja |
| 10.1 | Modele i agenci | Poznaj modele i agentów | [Laboratorium 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Średniozaawansowany | 45–90 min |
| 10.2 | Agent przeglądarki | Połącz agenta przeglądarki | [Laboratorium 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Średniozaawansowany | 45–90 min |
| 10.3 | Serwer pogodowy | Zbuduj serwer pogodowy | [Laboratorium 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Średniozaawansowany | 45–90 min |
| 10.4 | Przepływ pracy programistycznej | Zautomatyzuj przepływ pracy z Git i edytorem | [Laboratorium 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Średniozaawansowany | 45–90 min |
| 11 | Integracja serwera MCP z bazą danych | Kompleksowa, praktyczna ścieżka nauki obejmująca 13 laboratoriów dotyczących integracji z PostgreSQL | [Laboratoria](./11-MCPServerHandsOnLabs/README.md) | Zaawansowany | Nawigacja |
| 11.1 | Wprowadzenie | Omówienie MCP z integracją bazy danych i przykładem zastosowania w analityce handlu detalicznego | [Laboratorium 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Zaawansowany | 45–90 min każde |
| 11.2 | Podstawowa architektura | Architektura serwera MCP, warstwy bazy danych i wzorce bezpieczeństwa | [Laboratorium 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Zaawansowany | 45–90 min każde |
| 11.3 | Bezpieczeństwo i obsługa wielu dzierżawców | Zabezpieczenia na poziomie wierszy, uwierzytelnianie i dostęp do danych dla wielu dzierżawców | [Laboratorium 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Zaawansowany | 45–90 min każde |
| 11.4 | Konfiguracja środowiska | Konfiguracja środowiska programistycznego, Dockera i zasobów Azure | [Laboratorium 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Zaawansowany | 45–90 min każde |
| 11.5 | Projektowanie bazy danych | Konfiguracja PostgreSQL, projekt schematu dla handlu detalicznego i przykładowe dane | [Laboratorium 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Zaawansowany | 45–90 min każde |
| 11.6 | Implementacja serwera MCP | Tworzenie serwera z integracją bazy danych | [Laboratorium 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Zaawansowany | 45–90 min każde |
| 11.7 | Tworzenie narzędzi | Tworzenie narzędzi do zapytań do bazy danych i introspekcji schematu | [Laboratorium 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Zaawansowany | 45–90 min każde |
| 11.8 | Wyszukiwanie semantyczne | Implementacja osadzeń wektorowych za pomocą Azure OpenAI i pgvector | [Laboratorium 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Zaawansowany | 45–90 min każde |
| 11.9 | Testowanie i debugowanie | Strategie testowania, narzędzia debugowania i metody walidacji | [Laboratorium 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Zaawansowany | 45–90 min każde |
| 11.10 | Integracja z VS Code | Konfiguracja integracji MCP z VS Code i korzystania z czatu AI | [Laboratorium 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Zaawansowany | 45–90 min każde |
| 11.11 | Strategie wdrażania | Wdrażanie w Dockerze, Azure Container Apps i zagadnienia związane ze skalowaniem | [Laboratorium 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Zaawansowany | 45–90 min każde |
| 11.11a | Dwie rzeczywiste repliki | **Do wyboru.** Wykonaj to samo wywołanie w dwóch procesach replik z współdzielonym magazynem, zrestartuj jeden z nich, bezpiecznie ponów próbę i skoreluj ślady; opcjonalny szablon Azure z ograniczonym budżetem | [Przewodnik](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Zaawansowany | 45–60 min |
| 11.12 | Monitorowanie | Application Insights, rejestrowanie, monitorowanie wydajności | [Laboratorium 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Zaawansowany | 45–90 min każde |
| 11.13 | Najlepsze praktyki | Optymalizacja wydajności, wzmacnianie zabezpieczeń i wskazówki dotyczące środowiska produkcyjnego | [Laboratorium 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Zaawansowany | 45–90 min każde |
| 12 | Narzędzia | Łączenie serwerów MCP z aplikacjami hostującymi | [Przewodnik](./12-tooling/README.md) | Średniozaawansowany | 20–40 min |
| 12.1 | Aplikacja Copilot | Korzystanie z serwerów MCP w aplikacji Copilot | [Przewodnik](./12-tooling/01-copilot-app/README.md) | Średniozaawansowany | 45–90 min |

## Projekty z przykładowym kodem

Wybierz na początek przykładowy kalkulator, a następnie poznaj praktyczne implementacje.

### Podstawowe przykłady kalkulatora MCP

| Język | Opis | Link |
|----------|-------------|------|
| C# | Przykładowy serwer MCP | [Wyświetl kod](./03-GettingStarted/samples/csharp/README.md) |
| Java | Kalkulator MCP | [Wyświetl kod](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Demo MCP | [Wyświetl kod](./03-GettingStarted/samples/javascript/README.md) |
| Python | Serwer MCP | [Wyświetl kod](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Przykład MCP | [Wyświetl kod](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Przykład MCP | [Wyświetl kod](./03-GettingStarted/samples/rust/README.md) |

### Zaawansowane implementacje MCP

| Język | Opis | Łącze |
|----------|-------------|------|
| C# | Zaawansowany przykład | [Wyświetl kod](./04-PracticalImplementation/samples/csharp/README.md) |
| Java ze Springiem | Przykład aplikacji kontenerowej | [Wyświetl kod](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Zaawansowany przykład | [Wyświetl kod](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Złożona implementacja | [Wyświetl kod](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Przykład kontenera | [Wyświetl kod](./04-PracticalImplementation/samples/typescript/README.md) |

## Niezbędne podstawy

MCP to protokół: wspólny zestaw reguł wymiany informacji. Host MCP **hostem** jest aplikacja zarządzająca interakcjami z modelem i tworząca klienta MCP **klienta** dla każdego **serwera** MCP, z którym się łączy. Każdy klient komunikuje się dokładnie z jednym serwerem. Serwery udostępniają możliwości, takie jak narzędzia, zasoby i prompt’y. Sam model nie jest klientem MCP.

## Pomoc i zasoby

- Skorzystaj z [przewodnika do nauki](./study_guide.md) z mapą wizualną i proponowanymi ścieżkami nauki, ze [słowniczka](./00-Introduction/glossary.md) zawierającego objaśnienia nieznanych terminów, oraz z [dziennika zmian](./changelog.md) z informacjami o aktualizacjach programu nauczania.
- Dołącz do [serwera Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) i porozmawiaj o MCP lub odwiedź [forum dla deweloperów Microsoft Foundry](https://aka.ms/foundry/forum) i podziel się opiniami o produkcie lub zgłoś błędy.
- Zapoznaj się z [dokumentacją MCP](https://modelcontextprotocol.io/) oraz [społecznością MCP](https://modelcontextprotocol.io/community/communication).

### Obsługa wielu języków

#### Tłumaczenia są utrzymywane za pomocą [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabski](../ar/README.md) | [Bengalski](../bn/README.md) | [Bułgarski](../bg/README.md) | [Birmański (Mjanma)](../my/README.md) | [Chiński (uproszczony)](../zh-CN/README.md) | [Chiński (tradycyjny, Hongkong)](../zh-HK/README.md) | [Chiński (tradycyjny, Makau)](../zh-MO/README.md) | [Chiński (tradycyjny, Tajwan)](../zh-TW/README.md) | [Chorwacki](../hr/README.md) | [Czeski](../cs/README.md) | [Duński](../da/README.md) | [Niderlandzki](../nl/README.md) | [Estoński](../et/README.md) | [Fiński](../fi/README.md) | [Francuski](../fr/README.md) | [Niemiecki](../de/README.md) | [Grecki](../el/README.md) | [Hebrajski](../he/README.md) | [Hindi](../hi/README.md) | [Węgierski](../hu/README.md) | [Indonezyjski](../id/README.md) | [Włoski](../it/README.md) | [Japoński](../ja/README.md) | [Kannada](../kn/README.md) | [Khmerski](../km/README.md) | [Koreański](../ko/README.md) | [Litewski](../lt/README.md) | [Malajski](../ms/README.md) | [Malajalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalski](../ne/README.md) | [Nigeryjski pidżyn](../pcm/README.md) | [Norweski](../no/README.md) | [Perski (Farsi)](../fa/README.md) | [Polski](./README.md) | [Portugalski (Brazylia)](../pt-BR/README.md) | [Portugalski (Portugalia)](../pt-PT/README.md) | [Pendżabski (Gurmukhi)](../pa/README.md) | [Rumuński](../ro/README.md) | [Rosyjski](../ru/README.md) | [Serbski (cyrylica)](../sr/README.md) | [Słowacki](../sk/README.md) | [Słoweński](../sl/README.md) | [Hiszpański](../es/README.md) | [Suahili](../sw/README.md) | [Szwedzki](../sv/README.md) | [Tagalski (Filipiński)](../tl/README.md) | [Tamilski](../ta/README.md) | [Telugu](../te/README.md) | [Tajski](../th/README.md) | [Turecki](../tr/README.md) | [Ukraiński](../uk/README.md) | [Urdu](../ur/README.md) | [Wietnamski](../vi/README.md)

> **Wolisz sklonować repozytorium lokalnie??**
>
> To repozytorium zawiera tłumaczenia na ponad 50 języków, co znacznie zwiększa rozmiar pobieranych danych. Aby sklonować repozytorium bez tłumaczeń, użyj rzadkiego pobierania (sparse checkout):
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Dzięki temu pobierzesz wszystko, czego potrzebujesz do ukończenia kursu, znacznie szybciej.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Wspieranie społeczności uczących się

Ten program nauczania staje się lepszy dzięki wkładowi osób uczących się, takich jak Ty! Niezależnie od tego, czy poprawiasz literówkę, proponujesz jaśniejsze objaśnienie, czy dodajesz nowy przykład, Twój wkład pomaga innym początkującym osiągnąć sukces.

Podziękowania dla Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) za udostępnienie przykładów kodu.

Proces wnoszenia wkładu został zaprojektowany tak, aby był przyjazny i wspierający. Większość wkładów wymaga podpisania umowy licencyjnej współautora (CLA), ale zautomatyzowane narzędzia sprawnie przeprowadzą Cię przez ten proces.

## 📜 Nauka oparta na otwartym kodzie źródłowym

Cały ten program nauczania jest dostępny na licencji MIT [LICENCJA](../../LICENSE), co oznacza, że możesz go swobodnie wykorzystywać, modyfikować i udostępniać. Wspiera to naszą misję upowszechniania wiedzy o MCP wśród deweloperów na całym świecie.
## 🤝 Zasady współtworzenia

Ten projekt zaprasza do wnoszenia wkładu i zgłaszania sugestii. Większość form wkładu wymaga zaakceptowania
Umowy licencyjnej współautora (CLA) potwierdzającej, że masz prawo udzielić nam i faktycznie udzielasz nam
praw do wykorzystania Twojego wkładu. Szczegółowe informacje znajdziesz na stronie <https://cla.opensource.microsoft.com>.

Gdy prześlesz pull request, bot CLA automatycznie ustali, czy musisz dostarczyć
umowę CLA, i odpowiednio oznaczy pull request (np. kontrolą stanu lub komentarzem). Wystarczy postępować zgodnie z instrukcjami
bota. Wystarczy zrobić to tylko raz we wszystkich repozytoriach korzystających z naszej umowy CLA.

Ten projekt przyjął [Kodeks postępowania dotyczący otwartego kodu źródłowego Microsoft](https://opensource.microsoft.com/codeofconduct/).
Więcej informacji znajdziesz w [FAQ dotyczącym Kodeksu postępowania](https://opensource.microsoft.com/codeofconduct/faq/) lub
napisz na adres [opencode@microsoft.com](mailto:opencode@microsoft.com) w razie dodatkowych pytań lub uwag.

---

*Chcesz rozpocząć przygodę z MCP? Zacznij od [Moduł 00 — Wprowadzenie do MCP](./00-Introduction/README.md) i postaw pierwsze kroki w świecie programowania z użyciem Model Context Protocol!*



## 🎒 Inne kursy
Nasz zespół tworzy też inne kursy! Sprawdź:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j dla początkujących](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js dla początkujących](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain dla początkujących](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agenci
[![AZD dla początkujących](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge AI dla początkujących](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP dla początkujących](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agenci AI dla początkujących](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria o generatywnej AI
[![Generatywna AI dla początkujących](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatywna AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Podstawowe kursy
[![Uczenie maszynowe dla początkujących](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Nauka o danych dla początkujących](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![AI dla początkujących](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cyberbezpieczeństwo dla początkujących](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Tworzenie stron internetowych dla początkujących](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT dla początkujących](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Tworzenie aplikacji XR dla początkujących](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Seria o Copilot
[![Copilot do programowania w duecie z AI](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot dla C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Przygoda z Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->